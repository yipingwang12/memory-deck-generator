"""Inflected-language vocab decks (German, Polish, Turkish, Hebrew, Arabic, Swahili,
Indonesian) from Wiktionary via kaikki.org.

Pipeline (see docs/design/vocab-pipeline.md, "Inflected languages"):
  wordfreq surface forms  →  lemmas (kaikki form index)  →  summed lemma frequency
  →  router  →  clean rows (first gloss)  +  needs-LLM chunks  →  merge  →  curated rows.

Chinese has one written form per word, so wordfreq ranks words directly. German and Polish
inflect: wordfreq counts "roku" and "rok" apart. This module maps each surface form to
its lemmas and adds the frequencies, then routes each lemma like the Chinese router does.
A form with several lemmas ("lat" → lata, lato) gives each lemma an equal share.

Everything here runs offline from the kaikki cache. Wiktionary text is CC-BY-SA 4.0.
"""
from __future__ import annotations

import dataclasses
import gzip
import json
import re
import shutil
import unicodedata
import urllib.request
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Iterable

from wordfreq import word_frequency

from . import vocab_arabic, vocab_indonesian, vocab_swahili
from .vocab import CuratedRow

_ROOT = Path(__file__).resolve().parents[2]
KAIKKI_LICENSE = (
    "CC-BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/) — Wiktionary via kaikki.org"
)
# Bump when the parse changes, so a stale derived lexicon cache is not used.
_LEXICON_VERSION = 11


@dataclass(frozen=True)
class LangSpec:
    """One kaikki language: wordfreq code + kaikki name."""
    code: str
    name: str

    @property
    def kaikki_url(self) -> str:
        return (f"https://kaikki.org/dictionary/{self.name}/"
                f"kaikki.org-dictionary-{self.name}.jsonl.gz")

    @property
    def cache_path(self) -> Path:
        return _ROOT / "cache" / f"kaikki_{self.code}" / f"kaikki.org-dictionary-{self.name}.jsonl.gz"


LANGS = {"de": LangSpec("de", "German"), "pl": LangSpec("pl", "Polish"),
         "tr": LangSpec("tr", "Turkish"), "he": LangSpec("he", "Hebrew")}
LANGS["ar"] = LangSpec("ar", "Arabic")
LANGS["sw"] = LangSpec("sw", "Swahili")
LANGS["id"] = LangSpec("id", "Indonesian")

KEEP_POS = {
    "noun", "verb", "adj", "adv", "pron", "det", "article", "prep", "postp", "conj",
    "particle", "num", "intj", "contraction",
}
# Parts of speech whose citation form claims its own surface in the frequency split:
# no inflection table (or, for numerals, a citation form far more frequent than any
# noun homograph — "vier" vs the noun "Vier").
CLAIM_POS = {"prep", "postp", "conj", "particle", "adv", "intj", "num"}
# Languages where every citation form claims its own surface: most nouns have one or two
# forms, so without the claim a rare verb with many forms takes them (Swahili simba "lion"
# / kusimba, Indonesian pohon "tree" / memohon).
_CITATION_CLAIMS = {"sw", "id"}
FUNCTION_POS = {"pron", "det", "article", "prep", "postp", "conj", "particle", "intj", "contraction"}
_POS_ABBR = {
    "noun": "noun", "verb": "v.", "adj": "adj.", "adv": "adv.", "pron": "pron.", "det": "det.",
    "article": "art.", "prep": "prep.", "postp": "postp.", "conj": "conj.", "particle": "part.",
    "num": "num.", "intj": "interj.", "contraction": "contr.",
}
_META_FORM_TAGS = {"table-tags", "inflection-template", "class", "auxiliary"}
# Senses with these tags are not the modern frequent use ("Middle" = Middle Polish).
_DROP_SENSE_TAGS = {"obsolete", "archaic", "dated", "dialectal", "Middle", "Old", "historical"}
_GENDERS = {"masculine": "m", "feminine": "f", "neuter": "n"}
_DE_ARTICLE = {"m": "der", "f": "die", "n": "das"}
# Turkish head forms: Wiktionary tags the aorist (gider) as present third-person singular.
_TR_AORIST = {"present", "singular", "third-person"}
_TR_ACCUSATIVE = {"accusative", "definite"}
_MAX_SENSES = 12
#: A gloss that names only the word's verb (Arabic verbal nouns and participles with no
#: sense of their own): the LLM must write the gloss.
DERIVED_GLOSS = re.compile(r"^(?:(?:verbal noun|(?:active |passive )?participle) of |"
    r"(?:Causative|Applicative|Stative|Reciprocal|Conversive) form of |"
    r"(?:plural|singular|alternative form|alternative spelling) of )")
_WORD = re.compile(r"[^\W\d_]+(?:-[^\W\d_]+)*")
# Hebrew also writes acronyms with gershayim (יו"ר) and borrowed sounds with a geresh
# (צ'יפס, ג'), both kept as ASCII by `he_norm`.
_HE_WORD = re.compile(r"[^\W\d_]+(?:[-\"'][^\W\d_]+)*'?")


def is_word(s: str, code: str) -> bool:
    """True if surface `s` can be a card: letters, joined by hyphens (and in Hebrew by
    gershayim or geresh, in Swahili also by the apostrophe of ng')."""
    pattern = {"he": _HE_WORD, "sw": vocab_swahili.WORD}.get(code, _WORD)
    return bool(pattern.fullmatch(s))


# Hebrew punctuation that wordfreq keeps apart from its ASCII look-alike: one form for joins.
_HE_PUNCT = str.maketrans({"\u05f4": '"', "\u05f3": "'"})
_HE_MAQAF = "\u05be-"


def he_norm(text: str) -> str:
    """One Hebrew spelling for every join (wordfreq surface, kaikki form, Stanza lemma).

    NFKC, then remove the marks (niqqud, dagesh, cantillation), as wordfreq does. Gershayim
    and geresh become ASCII " and ' (wordfreq keeps both kinds). A maqaf or hyphen at
    either end goes (kaikki writes construct forms as כְּתַב־). Final letters stay.
    """
    text = unicodedata.normalize("NFKC", text)
    text = "".join(c for c in text if unicodedata.category(c) != "Mn")
    return text.translate(_HE_PUNCT).strip(_HE_MAQAF).lower()


_HE_BINYANIM = {"pa": "pa'al", "ni": "nif'al", "nif": "nif'al", "pi": "pi'el", "pu": "pu'al",
                "hi": "hif'il", "hif": "hif'il", "hu": "huf'al", "huf": "huf'al",
                "ho": "huf'al", "hof": "huf'al", "hit": "hitpa'el"}
# A modern transliteration: Latin letters, acute stress marks, apostrophe, hyphen.
_HE_MODERN_TR = re.compile(r"[a-záéíóú' -]+")
# A sense that is a verb form though Wiktionary does not tag it form-of.
_HE_FORM_GLOSS = re.compile(r"^bare infinitive\b")
# Sense tags of a spelling that modern newspapers do not use.
_HE_OLD_SPELLING = {"misspelling", "Biblical", "Biblical-Hebrew"}
_HE_GENDERS = {("masculine",): "m", ("feminine",): "f", ("feminine", "masculine"): "mf"}


def _he_has_marks(text: str) -> bool:
    return any(unicodedata.category(c) == "Mn" for c in text)


def _he_form(f: dict) -> str:
    """The unpointed spelling of a kaikki Hebrew form: its link target, else the form
    with its marks removed (the link target is Wiktionary's full spelling)."""
    if f.get("links"):
        return he_norm(f["links"][0][1].split("#")[0])
    return he_norm(f["form"])


def _he_refs(refs: list[dict]) -> list[dict]:
    """Form-of/alt-of targets, normalised. When a sense names a target both unpointed
    and pointed (דיבר / דִּבֵּר), the unpointed one is the page title."""
    plain = [r for r in refs if r.get("word") and not _he_has_marks(r["word"])]
    return [{**r, "word": he_norm(r["word"])} for r in (plain or refs) if r.get("word")]


_HE_QUOTED = re.compile(r"“([^”]+)”")


def _he_phrase_meaning(refs: list[dict]) -> str | None:
    """The quoted meaning of an abbreviated phrase (two or more words), else None."""
    for r in refs:
        word = he_norm(r.get("word") or "")
        quoted = _HE_QUOTED.search(r.get("extra") or "")
        if quoted and re.search(r"[\s\-\u05be]", word):
            return quoted.group(1)
    return None


def _he_sense(s: dict) -> dict:
    """One Hebrew sense, rewritten for the generic parse.

    A defective spelling ("misspelling" tag) or an archaic or Biblical one loses its
    target: newspapers use the full modern spelling, so ספר is not a form of סיפר and
    הוא is not a form of היא. A form of a one-letter prefix (להם, of ל־) becomes a sense
    of its own: the prefix is no word to join. So does an alternative form of one (מן,
    of מִ־). A "bare infinitive of …" sense is a verb form. An abbreviation of a phrase
    (יו"ר, of יושב ראש) is a word of its own, glossed with the phrase's meaning.
    """
    s = dict(s)
    tags = set(s.get("tags") or ())
    if "abbreviation" in tags and (meaning := _he_phrase_meaning(s.get("alt_of") or [])):
        s["glosses"], s["alt_of"] = [meaning], []
        tags -= {"alt-of"}
    old = tags & (_HE_OLD_SPELLING | _DROP_SENSE_TAGS)
    s["alt_of"] = [] if old else _he_refs(s.get("alt_of") or [])
    s["form_of"] = _he_refs(s.get("form_of") or [])
    for key, tag in (("form_of", "form-of"), ("alt_of", "alt-of")):
        if s[key] and all(len(r["word"]) == 1 for r in s[key]):
            s[key] = []
            tags -= {tag}
    s["tags"] = sorted(tags)
    if _HE_FORM_GLOSS.match((s.get("glosses") or [""])[0]):
        s["tags"].append("form-of")
    return s


def _he_table_form(f: dict, pos: str) -> bool:
    """A table form the form index can use.

    A pointed form with no link is left out: without its marks it is a defective
    spelling (יְוַתֵּר → יותר, which is "more"). The table gives the full spelling as a
    separate unpointed row. An "error-unrecognized-form" row is kept only for a verb,
    where it is the infinitive (לכתוב).
    """
    tags = set(f.get("tags") or ())
    if "error-unrecognized-form" in tags and pos != "verb":
        return False
    return bool(f.get("links")) or not _he_has_marks(f["form"])


def _he_entry(e: dict) -> dict | None:
    """A kaikki Hebrew entry with every spelling normalised; None for a one-letter title
    (a letter name or a prefix, never a card). Table forms keep their tags. An entry
    that can be no card (a proper noun, a root, a letter) joins no form to a target:
    בית is not a form of the letter name בי״ת."""
    word = he_norm(e["word"])
    if len(word) <= 1:
        return None
    forms = []
    for f in e.get("forms") or ():
        tags = set(f.get("tags") or ())
        if "romanization" in tags or _META_FORM_TAGS & tags:
            forms.append(f)
        elif "source" not in f or _he_table_form(f, e.get("pos")):
            forms.append({**f, "form": _he_form(f)})
    senses = [_he_sense(s) for s in e.get("senses") or ()]
    if e.get("pos") not in KEEP_POS:
        senses = [{**s, "form_of": [], "alt_of": []} for s in senses]
    return {**e, "word": word, "forms": forms, "senses": senses}


def _he_fields(entry: dict) -> dict:
    """Hebrew part fields from the head forms: transliteration, gender, plural, binyan."""
    translit = canon = plural = None
    for f in entry.get("forms") or ():
        tags = set(f.get("tags") or ())
        if "source" in f:
            continue
        if "romanization" in tags and f["form"] != "-" and (
                translit is None or (not _HE_MODERN_TR.fullmatch(translit)
                                     and _HE_MODERN_TR.fullmatch(f["form"]))):
            translit = f["form"]
        if "canonical" in tags and canon is None:
            canon = tags
        if "plural" in tags and "canonical" not in tags and "construct" not in tags \
                and entry["pos"] == "noun" and plural is None:
            plural = f["form"]
    canon = canon or set()
    gender = _HE_GENDERS.get(tuple(sorted(canon & {"masculine", "feminine"})))
    args = next((h.get("args") or {} for h in entry.get("head_templates") or ()), {})
    binyan = _he_binyan(entry, args) if entry["pos"] == "verb" else None
    return {"translit": translit, "gender": gender, "plural": plural,
            "plural_only": "plural" in canon, "binyan": binyan}


def _he_binyan(entry: dict, args: dict) -> str | None:
    """The verb's binyan: the head template code, else a "construction-…" sense tag."""
    if args.get("1") in _HE_BINYANIM:
        return _HE_BINYANIM[args["1"]]
    tags = (t for s in entry.get("senses") or () for t in s.get("tags") or ())
    return next((t.split("-", 1)[1] for t in tags if t.startswith("construction-")), None)


def fetch_kaikki(spec: LangSpec) -> Path:
    """Download the language's kaikki extract into the cache if absent. Returns its path."""
    dest = spec.cache_path
    if dest.exists():
        return dest
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(".part")
    with urllib.request.urlopen(spec.kaikki_url) as r, tmp.open("wb") as f:  # noqa: S310
        shutil.copyfileobj(r, f)
    tmp.rename(dest)
    return dest


# --- lexicon --------------------------------------------------------------------
@dataclass
class Lexicon:
    """Lemma data + a surface-form index, limited to the wanted surface forms.

    `parts`: lemma word → one dict per part of speech
    (`pos`, `glosses`, `gender`, `plural`, `plural_only`, `aspect`, `partner`,
    `aorist`, `accusative`; Turkish head forms, the accusative only when its stem
    changes: renk → rengi, not göz → gözü; Hebrew `translit` and `binyan`).
    `forms`: lowercase surface form → lemma words it can be a form of.
    """
    parts: dict[str, list[dict]]
    forms: dict[str, list[str]]

    def lemmas_for(self, surface: str) -> list[str]:
        """Sorted lemma words that `surface` can be a form of (itself included)."""
        return sorted({w for w in self.forms.get(surface.lower(), ()) if w in self.parts})


_EQUIVALENT = re.compile(r"^(?:female|male) equivalent of ")


def _is_equivalent(sense: dict) -> bool:
    """A "female equivalent of pan" sense: Wiktionary files it as form-of, but pani is a
    word of its own, not an inflection of pan."""
    return bool(sense.get("glosses")) and bool(_EQUIVALENT.match(sense["glosses"][0]))


def _lemma_senses(senses: list[dict]) -> list[dict]:
    """Senses that define the word itself: no form-of/alt-of, no archaic tag."""
    own = [s for s in senses
           if s.get("glosses") and (_is_equivalent(s) or (
               not ({"form-of", "alt-of"} & set(s.get("tags") or ()))
               and not s.get("form_of") and not s.get("alt_of")))]
    return [s for s in own if not (_DROP_SENSE_TAGS & set(s.get("tags") or ()))]


def _new_part(entry: dict, senses: list[dict]) -> dict:
    """Compact part-of-speech record for one kaikki lemma entry."""
    tags = set(senses[0].get("tags") or ())
    gender = next((g for t, g in _GENDERS.items() if t in tags), None)
    aspect = "impf" if "imperfective" in tags else "pf" if "perfective" in tags else None
    plural = partner = aorist = accusative = None
    for f in entry.get("forms") or ():
        if "source" in f:
            continue
        ftags = set(f.get("tags") or ())
        if ftags == {"plural"} and plural is None:
            plural = f["form"]
        if ftags == _TR_AORIST and aorist is None:
            aorist = f["form"]
        if (ftags == _TR_ACCUSATIVE and accusative is None
                and not f["form"].startswith(entry["word"])):
            accusative = f["form"]
        if aspect == "impf" and ftags == {"perfective"} and partner is None:
            partner = f["form"]
        if aspect == "pf" and ftags == {"imperfective"} and partner is None:
            partner = f["form"]
    plural_only = gender is None and "plural" in tags and "singular" not in tags
    part = {"pos": entry["pos"], "glosses": [], "gender": gender, "plural": plural,
            "plural_only": plural_only, "aspect": aspect, "partner": partner,
            "aorist": aorist, "accusative": accusative}
    if entry.get("lang_code") == "ar":
        part.update(vocab_arabic.head_info(entry))
    if entry.get("lang_code") == "he":
        part.update(_he_fields(entry))
    if entry.get("lang_code") == "sw":
        part.update(entry["sw_head"])
    if entry.get("lang_code") == "id":
        part["id_active"] = entry["id_active"]
    return part


# Arabic head data (`vocab_arabic.head_info`). `vocalized` also keeps readings apart.
_AR_KEYS = ("translit", "vocalized", "broken_plural", "verb_form", "nonpast")


def _merge_part(parts: list[dict], new: dict, senses: list[dict]) -> None:
    """Add `senses` to the part with the same POS, or append `new` as a fresh part.

    An Arabic part also needs the same vocalised form: kataba and kattaba are two parts.
    A Hebrew part is one reading: the same POS with another transliteration is a
    homograph (סֵפֶר séfer "book", סַפָּר sapár "barber") and gets its own part.
    """
    part = next((p for p in parts if p["pos"] == new["pos"]
                 and p.get("vocalized") == new.get("vocalized")
                 and p.get("translit") == new.get("translit")), None)
    if part is None:
        parts.append(new)
        part = new
    else:
        for k in ("gender", "plural", "plural_only", "aspect", "partner", "aorist", "accusative",
                  "binyan", "sw_stem", "sw_classes", "id_active"):
            part[k] = part.get(k) or new.get(k)
        for k in _AR_KEYS:
            if k in new:
                part[k] = part.get(k) or new[k]
    for s in senses:
        g = " › ".join(s["glosses"])
        if g not in part["glosses"] and len(part["glosses"]) < _MAX_SENSES:
            part["glosses"].append(g)


def _form_pairs(entry: dict) -> Iterable[tuple[str, str]]:
    """(surface form, lemma) pairs one entry contributes to the form index.

    Single-token inflection-table forms of a lemma, and form-of/alt-of targets of a form
    entry. Head forms without a `source` (aspect partners, diminutives) are other words.
    Split forms ("fängt an", "der andere", "robi się") are skipped: crediting "fängt" to
    anfangen gives every particle verb its base verb's frequency (sieben → durchsieben).
    """
    word = entry["word"]
    for s in entry.get("senses") or ():
        if _is_equivalent(s):
            continue
        for ref in (s.get("form_of") or []) + (s.get("alt_of") or []):
            if ref.get("word"):
                yield word, ref["word"]
    for f in entry.get("forms") or ():
        if "source" not in f or _META_FORM_TAGS & set(f.get("tags") or ()):
            continue
        form = f["form"]
        if not form.startswith("-") and " " not in form:
            yield form, word


def _iter_entries(path: Path) -> Iterable[dict]:
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", encoding="utf-8") as f:
        for ln in f:
            yield json.loads(ln)


def _adapted_entries(path: Path) -> tuple[list[dict] | Iterable[dict], dict[str, str]]:
    """The extract's entries, adapted to the generic parse where the language needs it, and
    the Swahili verb stems (stem → headword; empty for the other languages)."""
    entries = _iter_entries(path)
    if path.name == LANGS["sw"].cache_path.name:
        return vocab_swahili.adapt_entries(entries)
    if path.name == LANGS["id"].cache_path.name:
        return (vocab_indonesian.adapt_entry(e) for e in entries), {}
    return entries, {}


def load_lexicon(path: Path, wanted: set[str], headwords: Iterable[str] = ()) -> Lexicon:
    """Parse a kaikki extract. Keep forms whose lowercase is in `wanted`, and their lemmas.

    `headwords` (tagger lemmas) are kept even when no wanted form reaches them: Turkish
    tables list few of the agglutinated forms the tagger maps to a lemma.
    Arabic entries are first adapted by `vocab_arabic.adapt_entry` (unvocalised keys).
    A `derived_forms` form (Arabic verbal noun, participle) counts for its verb only
    when it has no page of its own.
    """
    all_parts: dict[str, list[dict]] = {}
    forms: dict[str, set[str]] = defaultdict(set)
    derived: dict[str, set[str]] = defaultdict(set)
    entries, sw_stems = _adapted_entries(path)
    for e in entries:
        if e.get("lang_code") == "ar" and e.get("word"):
            e = vocab_arabic.adapt_entry(e)
        if e.get("lang_code") == "he" and (e := _he_entry(e)) is None:
            continue
        word, pos = e.get("word"), e.get("pos")
        if not word or " " in word:
            continue
        for form, lemma in _form_pairs(e):
            if form.lower() in wanted:
                forms[form.lower()].add(lemma)
        for form in e.get("derived_forms") or ():
            if form in wanted:
                derived[form].add(word)
        if pos not in KEEP_POS:
            continue
        senses = _lemma_senses(e.get("senses") or [])
        if not senses:
            continue
        _merge_part(all_parts.setdefault(word, []), _new_part(e, senses), senses)
        if word.lower() in wanted:
            forms[word.lower()].add(word)
    for form, ws in derived.items():
        if form not in all_parts:
            forms[form] |= ws
    if sw_stems:
        vocab_swahili.drop_verb_claims(
            forms, {w: {p["pos"] for p in ps} for w, ps in all_parts.items()})
        vocab_swahili.add_analysed_forms(forms, wanted, sw_stems, all_parts.keys())
    if path.name == LANGS["id"].cache_path.name:
        vocab_indonesian.add_analysed_forms(forms, wanted, all_parts.keys())
    reachable = {w for ws in forms.values() for w in ws if w in all_parts}
    reachable |= set(headwords) & all_parts.keys()
    return Lexicon(
        parts={w: all_parts[w] for w in sorted(reachable)},
        forms={f: sorted(ws & reachable) for f, ws in sorted(forms.items()) if ws & reachable},
    )


def cached_lexicon(
    spec: LangSpec, wanted: set[str], surface_n: int, headwords: Iterable[str] = (),
) -> Lexicon:
    """`load_lexicon` with a derived JSON cache beside the extract (a full parse takes minutes).

    With `headwords` the cache name gets `_hw<count>`, so a new count file re-parses.
    """
    headwords = sorted(set(headwords))
    tag = f"_hw{len(headwords)}" if headwords else ""
    cache = spec.cache_path.parent / f"lexicon_n{surface_n}_v{_LEXICON_VERSION}{tag}.json"
    if cache.exists():
        d = json.loads(cache.read_text(encoding="utf-8"))
        return Lexicon(d["parts"], d["forms"])
    lex = load_lexicon(fetch_kaikki(spec), wanted, headwords)
    cache.write_text(json.dumps({"parts": lex.parts, "forms": lex.forms}, ensure_ascii=False),
                     encoding="utf-8")
    return lex


def add_extra_words(lex: Lexicon, rows: Iterable[dict], wanted: Iterable[str], code: str) -> None:
    """Add committed words that Wiktionary lacks (`word`, `pos`, `gloss`, optional `forms`)
    and spellings of words it has (`form`, `word`), then map the wanted surfaces that are
    forms of them. Changes `lex`."""
    forms = defaultdict(set, {s: set(ws) for s, ws in lex.forms.items()})
    stems = {}
    for r in rows:
        w = r["word"]
        if "form" in r:
            if w not in lex.parts:
                raise ValueError(f"extra spelling {r['form']!r} names no known word: {w!r}")
            forms[r["form"]].add(w)
            continue
        if w in lex.parts:
            raise ValueError(f"extra word {w!r} is already in Wiktionary: delete its row")
        part = _new_part({"word": w, "pos": r["pos"]}, [{}])
        part["glosses"] = [r["gloss"]]
        part["curated"] = True
        if code == "sw" and r["pos"] == "verb":
            part["sw_stem"] = w[2:]
            stems[w[2:]] = w
        lex.parts[w] = [part]
        for s in (w.lower(), *r.get("forms", ())):
            forms[s].add(w)
    if code == "sw":
        vocab_swahili.add_analysed_forms(forms, wanted, stems, lex.parts.keys())
    if code == "id":
        vocab_indonesian.add_analysed_forms(forms, wanted, lex.parts.keys())
    lex.forms = {s: sorted(ws) for s, ws in forms.items()}


# --- capitalisation -------------------------------------------------------------
def case_shares(
    words_file: Path, non_noun_forms: set[str], min_count: int = 5,
) -> dict[str, float]:
    """Lowercase form → share of its uses that are capitalised as a noun.

    `words_file` is a case-preserving word list (Leipzig Corpora Collection
    `*-words.txt`: id, word, count). wordfreq lowercases, so German loses the capital
    that marks a noun: *Schulen* (schools) and *schulen* (to train) become one form.
    A capital also starts every sentence, so the raw capital rate is corrected by the
    baseline rate of `non_noun_forms` (forms that can be no noun): share =
    (raw − baseline) / (1 − baseline), clamped to [0, 1]. ALL-CAPS tokens are ignored.
    """
    cap: dict[str, int] = defaultdict(int)
    total: dict[str, int] = defaultdict(int)
    with words_file.open(encoding="utf-8") as f:
        for ln in f:
            parts = ln.rstrip("\n").split("\t")
            if len(parts) < 3 or not parts[1] or (parts[1].isupper() and len(parts[1]) > 1):
                continue
            w, n = parts[1], int(parts[2])
            total[w.lower()] += n
            if w[0].isupper():
                cap[w.lower()] += n
    base_cap = sum(cap[w] for w in non_noun_forms if w in total)
    base_total = sum(total[w] for w in non_noun_forms if w in total)
    base = base_cap / base_total if base_total else 0.0
    return {w: min(max((cap[w] / n - base) / (1 - base), 0.0), 1.0)
            for w, n in total.items() if n >= min_count}


# --- measured lemma shares ------------------------------------------------------
# Universal POS (tagger) → kaikki parts of speech it can match.
_UPOS_KAIKKI = {
    "NOUN": {"noun"}, "PROPN": {"name", "noun"}, "VERB": {"verb"}, "AUX": {"verb"},
    "ADJ": {"adj"}, "ADV": {"adv"}, "PRON": {"pron"}, "DET": {"det", "article", "pron"},
    "ADP": {"prep", "postp"}, "CCONJ": {"conj"}, "SCONJ": {"conj"}, "PART": {"particle"},
    "INTJ": {"intj"}, "NUM": {"num"},
}


# Tagger POS → kaikki POS of the surface's own headword that keeps the uses.
_OWN_HEADWORD_POS = {
    "ADJ": {"adj"}, "ADV": {"adv"}, "PRON": {"pron"},
}


def _headword(lex: Lexicon, surface: str, lemma: str, upos: str) -> str | None:
    """The kaikki headword for a tagger (lemma, POS), or None when the lexicon has none.

    1. The surface's own headword when exactly one has a POS in `_OWN_HEADWORD_POS`
       for the tagger's POS: the tagger reduces forms that Wiktionary keeps as words
       (später → spät, erste → erster, ona → on). Not for verbs: "jestem" (I am)
       is also an interjection headword ("present!"); see `unmeasured`.
    2. The exact lemma, even when the form index does not list it for `surface`
       (kaikki indexes one-token forms only: "fängt … an" → anfangen).
    3. A capitalised lemma to the one lowercase headword of the surface that matches
       it. Never the reverse: in German a capital marks a noun (erster ≠ Erster).
    """
    pos = _OWN_HEADWORD_POS.get(upos, set())
    own = [w for w in lex.lemmas_for(surface) if w.lower() == surface
           and any(p["pos"] in pos for p in lex.parts[w])]
    if len(own) == 1:
        return own[0]
    if lemma in lex.parts:
        return lemma
    if lemma[:1].isupper():
        low = [w for w in lex.lemmas_for(surface) if w == lemma.lower()]
        if len(low) == 1:
            return low[0]
    return None


def measured_shares(
    counts: dict[str, dict[tuple[str, str], int]], lex: Lexicon,
    min_count: int = 20, min_matched: float = 0.5, unmeasured: Iterable[str] = (),
    min_count_unlisted: int | None = None,
) -> dict[str, dict[str, float]]:
    """Surface → kaikki headword → share of its corpus uses, from tagger (lemma, POS) counts.

    A surface is left out (the heuristic split applies) when fewer than `min_count`
    uses map to headwords, or when less than `min_matched` of its uses do (the tagger
    disagrees with the lexicon: names, foreign words, lemmatiser errors), and when it is
    in `unmeasured`: a verb form used mostly as a formula (proszę "please", tagged as
    prosić "to ask"), which the tagger cannot tell from the verb.

    `min_count_unlisted` lowers `min_count` for a surface the lexicon lists under no
    lemma (a Hebrew token with a prefix clitic): without the tagger it is lost, so a
    few uses are still the best evidence.
    """
    out: dict[str, dict[str, float]] = {}
    skip = set(unmeasured)
    for s, by_lemma in counts.items():
        if s in skip:
            continue
        total = sum(by_lemma.values())
        matched: dict[str, int] = defaultdict(int)
        for (lemma, upos), n in by_lemma.items():
            if (w := _headword(lex, s, lemma, upos)) is not None:
                matched[w] += n
        n_matched = sum(matched.values())
        floor = (min_count_unlisted if min_count_unlisted is not None
                 and not lex.lemmas_for(s) else min_count)
        if n_matched < floor or n_matched < min_matched * total:
            continue
        out[s] = {w: n / n_matched for w, n in sorted(matched.items())}
    return out


# --- hint -----------------------------------------------------------------------
def make_hint(spec: LangSpec, part: dict) -> str:
    """The line shown below the word: article + plural (de noun), gender (pl noun),
    plural-only mark, aspect + partner (pl verb), aorist (tr verb), a changed accusative
    stem (tr noun: renk → rengi), transliteration + broken plural + verb form (ar),
    else a part-of-speech abbreviation."""
    if spec.code == "ar":
        return vocab_arabic.ar_hint(part)
    pos, g = part["pos"], part.get("gender")
    if spec.code == "he":
        return _he_hint(part)
    if spec.code == "sw":
        return vocab_swahili.sw_hint(part, _POS_ABBR.get(pos, pos))
    if spec.code == "id":
        return vocab_indonesian.id_hint(part, _POS_ABBR.get(pos, pos))
    if pos == "noun" and part.get("plural_only"):
        return "die (pl.)" if spec.code == "de" else "pl. only"
    if pos == "noun" and g and spec.code == "de":
        art = _DE_ARTICLE[g]
        return f"{art}, pl. {part['plural']}" if part.get("plural") else art
    if pos == "noun" and g and spec.code == "pl":
        return f"{g}."
    if spec.code == "tr":
        return _tr_hint(part)
    if pos == "verb" and part.get("aspect"):
        a = f"{part['aspect']}."
        return f"{a} ↔ {part['partner']}" if part.get("partner") else a
    return _POS_ABBR.get(pos, pos)


def _tr_hint(part: dict) -> str:
    """Turkish hint: the aorist of a verb (its vowel is not predictable: gider, alır), and
    the accusative of a noun whose stem changes in it (rengi, kalbi, şehri)."""
    pos, abbr = part["pos"], _POS_ABBR.get(part["pos"], part["pos"])
    if pos == "verb" and part.get("aorist"):
        return f"{abbr}, aor. {part['aorist']}"
    if pos == "noun" and part.get("accusative"):
        return f"{abbr}, acc. {part['accusative']}"
    return abbr


_HE_GENDER_HINT = {"m": "m.", "f": "f.", "mf": "m./f."}


def _he_hint(part: dict) -> str:
    """Hebrew hint: the transliteration (the card has no vowel marks), then the gender
    and unpointed plural of a noun, the binyan of a verb, else the POS abbreviation:
    `séfer, m., pl. ספרים`, `safár, v. (pa'al)`, `gadól, adj.`."""
    pos, abbr = part["pos"], _POS_ABBR.get(part["pos"], part["pos"])
    g = _HE_GENDER_HINT.get(part.get("gender") or "")
    if pos == "noun" and g and part.get("plural_only"):
        info = f"{g} pl."
    elif pos == "noun" and g:
        info = f"{g}, pl. {part['plural']}" if part.get("plural") else g
    elif pos == "verb" and part.get("binyan"):
        info = f"{abbr} ({part['binyan']})"
    else:
        info = abbr
    return f"{part['translit']}, {info}" if part.get("translit") else info


def he_surfaces(
    surfaces: Iterable[str], freq: Callable[[str, str], float] = word_frequency,
) -> tuple[list[str], Callable[[str, str], float]]:
    """wordfreq Hebrew surfaces, normalised with `he_norm` and merged in rank order.

    Returns the merged surfaces and a frequency function that adds the frequencies of
    every raw spelling of a surface (צה"ל + צה״ל).
    """
    total: dict[str, float] = {}
    for s in surfaces:
        n = he_norm(s)
        total[n] = total.get(n, 0.0) + freq(s, "he")
    return list(total), lambda s, _lang: total.get(s, 0.0)


def he_respell_counts(
    counts: dict[str, dict[tuple[str, str], int]], lex: Lexicon,
) -> dict[str, dict[tuple[str, str], int]]:
    """Tagger lemmas in another spelling → the Wiktionary headword.

    A lemma that is no headword moves to:
    1. the one headword it is a form of (Stanza's כול → כל, an excessive spelling);
    2. else the one headword of the surface itself that differs from it by one mater
       lectionis (Stanza's defective יכל → יכול). Only the surface's own headwords are
       candidates: בהן "in them" is one vav from בוהן "thumb", but no form of it.
    Other lemmas stay as they are.
    """
    out: dict[str, dict[tuple[str, str], int]] = {}
    for s, by in counts.items():
        new: dict[tuple[str, str], int] = {}
        for (lem, pos), n in by.items():
            key = (_he_respelled(lem, s, lex), pos)
            new[key] = new.get(key, 0) + n
        out[s] = new
    return out


def he_drop_proper(
    measured: dict[str, dict[str, float]], counts: dict[str, dict[tuple[str, str], int]],
) -> dict[str, dict[str, float]]:
    """Scale each measured surface's shares by its share of non-PROPN uses.

    A proper-noun use (תל in תל אביב, בית in בית שמש) is no use of the common word, and
    proper nouns are no cards. The scaled shares sum to less than 1, so `rank_lemmas`
    gives the headwords only the common-word part of the frequency.
    """
    out = {}
    for s, shares in measured.items():
        by = counts.get(s, {})
        total = sum(by.values())
        proper = sum(n for (_lem, pos), n in by.items() if pos == "PROPN")
        keep = 1 - proper / total if total else 1.0
        out[s] = {w: p * keep for w, p in shares.items()}
    return out


def _he_respelled(lemma: str, surface: str, lex: Lexicon) -> str:
    """The headword for tagger `lemma` of `surface` (see `he_respell_counts`)."""
    if lemma in lex.parts:
        return lemma
    ws = lex.lemmas_for(lemma)
    if len(ws) == 1:
        return ws[0]
    own = [w for w in lex.lemmas_for(surface) if he_mater_variant(w, lemma)]
    return own[0] if len(own) == 1 else lemma


def he_mater_variant(a: str, b: str) -> bool:
    """True when `a` and `b` differ by one ו or י after the first letter: the full and
    the defective spelling of one word (יכול / יכל, לעיתים / לעתים)."""
    if abs(len(a) - len(b)) != 1:
        return False
    long, short = (a, b) if len(a) > len(b) else (b, a)
    return any(long[i] in "וי" and long[:i] + long[i + 1:] == short
               for i in range(1, len(long) - 1))


# --- ranking + router -----------------------------------------------------------
@dataclass
class Candidate:
    """A ranked lemma with every part of speech the deck could show for it."""
    word: str
    freq_rank: int
    score: float
    parts: list[dict]  # [{pos, hint, glosses}]
    shared: float = 0.0  # fraction of score held as a minority share of shared forms
    evidence: list[dict] = field(default_factory=list)  # top shared forms
    case_twin: bool = False  # another lemma differs only by capitals (Essen/essen)
    noun_collision: list[str] = field(default_factory=list)  # nouns whose forms it borrows
    participle_of: list[str] = field(default_factory=list)  # verbs it is a participle of
    # Tagger POS → share of the lemma's corpus uses; None = no tagger data attached (ar).
    tagger_pos: dict[str, float] | None = None

    @property
    def shared_evidence(self) -> bool:
        return self.shared > _SHARED_LIMIT

    @property
    def functional(self) -> bool:
        return any(p["pos"] in FUNCTION_POS for p in self.parts)

    @property
    def multipos(self) -> bool:
        return len(self.parts) > 1

    @property
    def multisense(self) -> bool:
        return sum(len(p["glosses"]) for p in self.parts) > 3

    @property
    def aspect_pair(self) -> bool:
        return any("↔" in p["hint"] for p in self.parts)

    @property
    def needs_llm(self) -> bool:
        # An aspect pair shares one English gloss, so the LLM must tag it to keep the
        # pair apart in a matching round.
        return (self.functional or self.multipos or self.multisense or self.aspect_pair
                or self.shared_evidence or self.case_twin or bool(self.noun_collision)
                or bool(self.participle_of) or self.derived_gloss or self.unconfirmed)

    @property
    def unconfirmed(self) -> bool:
        """Tagger data is attached, but the tagger never read the word as itself: its rank
        may come from a name or a foreign word with the same spelling."""
        return self.tagger_pos == {}

    @property
    def derived_gloss(self) -> bool:
        return any(DERIVED_GLOSS.match(g) for p in self.parts for g in p["glosses"])


_SPLIT_ROUNDS = 3
_MAX_EVIDENCE = 5
# A lemma that earns more than this fraction of its score as a minority share (≤ half) of
# forms it shares with other lemmas may rank only by coincidence ("einen" = to unite,
# from the article's forms).
_SHARED_LIMIT = 0.5


def _split_frequencies(
    forms: list[tuple[list[str], float]], claims: list[list[bool]],
) -> list[list[float]]:
    """Each lemma's share of each form's frequency; a lemma's score is the sum of its shares.

    Round 0 splits a shared form evenly. Each later round splits it in proportion to
    what each lemma earns from its OTHER forms: "lat" goes to lato (latem, …) rather than
    splitting evenly with lata, when only lato has other evidence.

    `claims[i][j]` marks lemma j as the indeclinable citation of form i. Such a lemma has
    no other forms by nature, so it takes the full surface frequency as its evidence:
    "od" (from) keeps "od", which the rare noun oda also lists as its genitive plural.
    """
    shares = [[f / len(ls)] * len(ls) for ls, f in forms]
    for _ in range(_SPLIT_ROUNDS):
        score: dict[str, float] = defaultdict(float)
        for (ls, _f), sh in zip(forms, shares):
            for w, x in zip(ls, sh):
                score[w] += x
        new = []
        for (ls, f), sh, own in zip(forms, shares, claims):
            other = [f if o else max(score[w] - x, 0.0) for w, x, o in zip(ls, sh, own)]
            total = sum(other)
            new.append([f * o / total for o in other] if total else [f / len(ls)] * len(ls))
        shares = new
    return shares


# Parts of speech that seldom start a German sentence (verb-second order), so a capital
# on their form is a noun, not a sentence start, once the baseline is subtracted.
_RARELY_INITIAL_POS = {"verb", "adj", "num"}


def _rarely_initial(lex: Lexicon, w: str) -> bool:
    return all(p["pos"] in _RARELY_INITIAL_POS for p in lex.parts[w])


def _is_noun(lex: Lexicon, w: str) -> bool:
    return w[:1].isupper() and any(p["pos"] == "noun" for p in lex.parts[w])


def _is_verb(lex: Lexicon, w: str) -> bool:
    return w[:1].islower() and any(p["pos"] == "verb" for p in lex.parts[w])


def _is_letter(w: str) -> bool:
    """A single capital letter: a letter name or abbreviation (S., D), not a word."""
    return len(w) == 1 and w.isupper()


def _participle_of(lex: Lexicon, w: str) -> list[str]:
    """Verbs that list adjective `w` as one of their forms (a participle)."""
    if not any(p["pos"] == "adj" for p in lex.parts[w]):
        return []
    return [v for v in lex.lemmas_for(w) if v != w and _is_verb(lex, v)]


def _case_split_forms(
    lex: Lexicon, spec: LangSpec, surfaces: Iterable[str],
    freq: Callable[[str, str], float], shares: dict[str, float],
    measured: dict[str, dict[str, float]],
) -> tuple[list[tuple[str, list[str], float]], dict[int, dict[str, set[str]]]]:
    """Forms for the frequency split.

    A form with `measured` shares becomes one single-lemma form per lemma, so the
    split does not touch it. Else mixed-case forms are divided by case `shares`.
    Returns the forms and, per form index without case data, the lowercase verbs that
    share it with capitalised nouns (→ those nouns).
    """
    forms: list[tuple[str, list[str], float]] = []
    uncased: dict[int, dict[str, set[str]]] = {}
    for s in surfaces:
        if not is_word(s, spec.code):
            continue
        f = freq(s, spec.code)
        if s in measured:
            forms += [(s, [w], f * p) for w, p in measured[s].items()]
            continue
        ls = lex.lemmas_for(s)
        if not ls:
            continue
        cap = [w for w in ls if w[:1].isupper()]
        low = [w for w in ls if not w[:1].isupper()]
        if cap and low and s in shares and all(_rarely_initial(lex, w) for w in low):
            p = shares[s]
            forms += [(s, cap, f * p), (s, low, f * (1 - p))]
            continue
        nouns = {w for w in cap if _is_noun(lex, w)}
        verbs = [w for w in low if _is_verb(lex, w)]
        if nouns and verbs:
            uncased[len(forms)] = {v: nouns for v in verbs}
        forms.append((s, ls, f))
    return forms, uncased


def rank_lemmas(
    lex: Lexicon,
    spec: LangSpec,
    surfaces: Iterable[str],
    target_n: int,
    freq: Callable[[str, str], float] = word_frequency,
    exclude: Iterable[str] = (),
    case_shares: dict[str, float] | None = None,
    measured: dict[str, dict[str, float]] | None = None,
) -> list[Candidate]:
    """Lemmas ranked by summed surface-form frequency, minus `exclude`, capped at `target_n`.

    With `case_shares`, a form whose lemmas mix capitalised nouns and lowercase words is
    split first: the capitalised share goes to the capitalised lemmas, the rest to the
    others — only when the lowercase lemmas are verbs, adjectives or numerals. A function
    word, adverb or interjection starts sentences far above the baseline ("Aber …"), so
    its capitals say nothing about a noun twin. Without case data for such a form, a
    lowercase verb that earns most of its score from it is flagged `noun_collision`
    for the LLM to check.

    `measured` shares (from a lemmatised corpus, see `measured_shares`) come first: a
    form with them is split by them, and the case split and heuristic split do not
    apply to it.
    """
    forms, uncased = _case_split_forms(lex, spec, surfaces, freq, case_shares or {},
                                       measured or {})
    claims = [[w.lower() == s and (spec.code in _CITATION_CLAIMS
                                   or any(p["pos"] in CLAIM_POS for p in lex.parts[w]))
               for w in ls] for s, ls, _f in forms]
    shares = _split_frequencies([(ls, f) for _s, ls, f in forms], claims)
    score: dict[str, float] = defaultdict(float)
    shared: dict[str, float] = defaultdict(float)
    collided: dict[str, float] = defaultdict(float)
    partners: dict[str, set[str]] = defaultdict(set)
    evidence: dict[str, list[tuple[float, dict]]] = defaultdict(list)
    for i, ((s, ls, f), sh) in enumerate(zip(forms, shares)):
        for w, x in zip(ls, sh):
            score[w] += x
            if w in uncased.get(i, {}):
                collided[w] += x
                partners[w] |= uncased[i][w]
            if len(ls) > 1 and f and x / f <= 0.5:
                shared[w] += x
                also = [v for v in ls if v != w]
                evidence[w].append((x, {"form": s, "share": round(x / f, 2) if f else 0.0,
                                        "also": also}))
    lower_count: dict[str, int] = defaultdict(int)
    for w in score:
        lower_count[w.lower()] += 1
    skip = set(exclude)
    ranked = [w for w in sorted(score, key=lambda w: (-score[w], w))
              if w not in skip and score[w] > 0 and not _is_letter(w)]
    out = []
    for rank, w in enumerate(ranked[:target_n]):
        parts = [{"pos": p["pos"], "hint": make_hint(spec, p), "glosses": p["glosses"]}
                 | ({"curated": True} if p.get("curated") else {}) for p in lex.parts[w]]
        top = [e for _x, e in sorted(evidence[w], key=lambda t: -t[0])[:_MAX_EVIDENCE]]
        nc = sorted(partners[w]) if collided[w] / score[w] > _SHARED_LIMIT else []
        out.append(Candidate(w, rank, round(score[w], 12), parts,
                             round(shared[w] / score[w], 3), top,
                             lower_count[w.lower()] > 1, nc, _participle_of(lex, w)))
    return out


def clean_row(c: Candidate) -> CuratedRow:
    """First-sense row for a clean candidate (one POS, ≤3 senses). Not for needs_llm."""
    p = c.parts[0]
    if p.get("curated"):  # an extra word: its gloss is already written for the card
        return CuratedRow(c.word, p["hint"], p["glosses"][0], "extra")
    first = p["glosses"][0].split(" › ")[0]
    first = re.sub(r"\s*\[[^\]]*\]", "", first)
    gloss = re.sub(r"\s*\([^)]*\)", "", first).split(";")[0].strip().rstrip(":").strip()
    gloss = ", ".join(g.strip() for g in gloss.split(",") if g.strip())
    gloss = ", ".join(gloss.split(", ")[:2])
    return CuratedRow(c.word, p["hint"], gloss, "kaikki-first")


def llm_record(c: Candidate) -> dict:
    """Input record for the audited LLM pass — every POS and sense, so it picks the frequent one."""
    rec = {"word": c.word, "freq_rank": c.freq_rank, "parts": c.parts}
    if c.evidence:
        rec["evidence"] = c.evidence
    if c.case_twin:
        rec["case_twin"] = True
    if c.noun_collision:
        rec["noun_collision"] = c.noun_collision
    if c.participle_of:
        rec["participle_of"] = c.participle_of
    if c.tagger_pos:
        rec["tagger_pos"] = c.tagger_pos
    if c.unconfirmed:
        rec["unconfirmed"] = True
    return rec


# --- merge ----------------------------------------------------------------------
#: Curated ``source`` of a clean row no review pass has read yet.
UNREVIEWED = "kaikki-unreviewed"


def merge_curated(
    cands: list[Candidate], adjudicated: list[dict], reviewed: set[str] | None = None,
) -> tuple[list[CuratedRow], list[dict]]:
    """Clean rows + adjudicated rows in rank order → (curated rows, audit rows).

    Every needs-LLM candidate must have an adjudicated row. A clean candidate may have one
    too (a review pass that corrects a misleading first gloss); it then wins. A row for a
    word outside the candidates (a re-rank moved it past `target_n`) is set aside for
    when the deck grows. `decision: drop` rows go to the audit only. When several rows
    name one word, the last wins. With ``reviewed``, a clean row whose word it lacks gets
    source :data:`UNREVIEWED`.
    """
    by_word = {d["word"]: d for d in adjudicated}
    need = {c.word for c in cands if c.needs_llm}
    missing = sorted(need - set(by_word))
    if missing:
        raise ValueError(f"missing adjudication for {len(missing)} words: {missing[:10]}")
    rows, audit = [], []
    for c in cands:
        if c.word not in by_word:
            row = clean_row(c)
            if reviewed is not None and c.word not in reviewed:
                row = dataclasses.replace(row, source=UNREVIEWED)
            rows.append(row)
            continue
        d = by_word[c.word]
        audit.append(d)
        if d["decision"] != "drop":
            rows.append(CuratedRow(c.word, d["hint"], d["gloss"], "llm"))
    return rows, audit


def row_record(r: CuratedRow) -> dict:
    """Curated JSONL record for a non-Chinese row."""
    return {"word": r.word, "hint": r.hint, "gloss": r.gloss, "source": r.source}


def write_jsonl(path: Path, records: Iterable[dict]) -> None:
    path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records),
                    encoding="utf-8")


def read_jsonl(path: Path) -> list[dict]:
    return [json.loads(ln) for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
