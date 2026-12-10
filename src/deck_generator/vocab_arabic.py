"""Arabic rules for the vocab pipeline: one join key, Stanza token lemmas, head data, hint.

The card word is the unvocalised spelling, as in newspapers. Three sources must join on
it, and each writes Arabic differently:

- wordfreq applies NFKC, then removes marks of class Mn (harakat, shadda, sukun, tanwin,
  dagger alef) and tatweel. It keeps hamza letters, ta marbuta and alef maqsura, so
  أن / ان and على / علي are different surfaces.
- kaikki page titles are unvocalised. Head, table and form-of forms are vocalised.
- Stanza (PADT) lemmas are vocalised (قَال, ذٰلِكَ, اِسم).

`ar_norm` applies wordfreq's rule to all three. Use it for every join.

Stanza splits a written token into words: conjunction and preposition prefixes, the
future prefix and pronoun suffixes (وقال → و + قال, كتابه → كتاب + ه). The definite
article stays on its noun. `ar_token_lemma` gives the lemma of the content word.
"""
from __future__ import annotations

import re
import unicodedata

_ALEF_WASLA = str.maketrans({"ٱ": "ا"})
_TATWEEL = "ـ"
# Prefixes Stanza splits off a token: and, so, with, to, like, will.
_PROCLITICS = {"و", "ف", "ب", "ل", "ك", "س"}
# Pronoun suffixes (his, her, their, …, my, me, our). A free pronoun (هو) is a word.
_ENCLITICS = {"ه", "ها", "هم", "هما", "هن", "ك", "كم", "كما", "كن", "ي", "ني", "نا"}
_SKIP_UPOS = {"PUNCT", "SYM", "NUM", "X"}
#: POS of a count row that records a prefix, not the token's content word.
CLITIC = "CLITIC"


def ar_norm(text: str) -> str:
    """The join key of Arabic text: NFKC, no Mn marks, no tatweel, alef wasla → alef.

    This is wordfreq's rule. Alef wasla (ٱ) is a letter, not a mark, and only
    vocalised text has it: page titles write a plain alef.
    """
    text = unicodedata.normalize("NFKC", text)
    text = "".join(c for c in text if c != _TATWEEL and unicodedata.category(c) != "Mn")
    return text.translate(_ALEF_WASLA)


# --- kaikki entries ---------------------------------------------------------------
# Derivations, not inflections: a verbal noun (masdar) and a participle are words of
# their own (استخدام "use", مسؤول "responsible"), not forms of their verb.
_DERIVED_TAGS = {"noun-from-verb", "participle"}
_SOUND_SUFFIXES = ("ون", "ين", "ات")


def adapt_entry(entry: dict) -> dict:
    """A copy of a kaikki Arabic entry, ready for the shared parse in `vocab_kaikki`.

    The title, the table forms and the form-of targets get `ar_norm`, so they join the
    unvocalised surfaces. Head forms stay vocalised: `head_info` reads them. Form-of links
    for a verbal noun or a participle are removed (`_DERIVED_TAGS`). Their table forms go
    to `derived_forms`: they count for the verb only when they have no page of their own.
    """
    forms, derived = [], []
    senses = entry.get("senses") or ()
    own = [s for s in senses if s.get("glosses") and not _is_derived(s)]
    for f in entry.get("forms") or ():
        if "source" in f:
            f = {**f, "form": ar_norm(f["form"])}
            if _DERIVED_TAGS & set(f.get("tags") or ()):
                derived.append(f["form"])
                continue
        forms.append(f)
    return {**entry, "word": ar_norm(entry["word"]), "forms": forms, "derived_forms": derived,
            "senses": [_adapt_sense(s, word_of_its_own=not own) for s in senses]}


def _is_derived(sense: dict) -> bool:
    return bool(_DERIVED_TAGS & set(sense.get("tags") or ()))


def _adapt_sense(sense: dict, word_of_its_own: bool) -> dict:
    """A sense with normalised form-of/alt-of targets, or none for a derivation.

    When `word_of_its_own` (the entry has no other sense: تنفيذ is only "verbal noun of
    نَفَّذَ"), a derived sense loses its form-of tag, so the entry stays a lemma.
    The router sends such a gloss to the LLM (`vocab_kaikki.DERIVED_GLOSS`).
    """
    derived = _is_derived(sense)
    out = dict(sense)
    if derived and word_of_its_own:
        out["tags"] = [t for t in sense.get("tags") or () if t != "form-of"]
    for key in ("form_of", "alt_of"):
        if key in sense:
            out[key] = [] if derived else [{**r, "word": ar_norm(r.get("word", ""))}
                                           for r in sense[key]]
    return out


def is_broken_plural(singular: str, plural: str) -> bool:
    """True when `plural` is not a sound plural of `singular` (-ūn, -īn, -āt).

    A sound plural adds a suffix to the singular (مهندس → مهندسون, مطار → مطارات).
    A feminine singular drops its ta marbuta first (حكومة → حكومات), and an alef
    maqsura becomes ya (مستشفى → مستشفيات). A broken plural changes the stem
    (كتاب → كتب). It must be learned, so the hint shows it.
    """
    singular, plural = ar_norm(singular), ar_norm(plural)
    stems = {singular}
    if singular.endswith("ة"):
        stems.add(singular[:-1])
    if singular.endswith("ى"):
        stems.add(singular[:-1] + "ي")
    return not any(plural == s + suf for s in stems for suf in _SOUND_SUFFIXES)


def _head_forms(entry: dict) -> list[dict]:
    return [f for f in entry.get("forms") or () if "source" not in f]


def _tags(form: dict) -> set[str]:
    return set(form.get("tags") or ())


def _canonical(heads: list[dict]) -> dict | None:
    """The first canonical head form in Arabic script (an IPA-like Latin one may follow)."""
    return next((f for f in heads if "canonical" in _tags(f)
                 and any("ء" <= c <= "ي" for c in f["form"])), None)


def _verb_form(canonical: dict | None) -> str | None:
    """Roman numeral of the verb form from a `form-ii` tag: II, X, Iq (quadriliteral)."""
    for t in _tags(canonical) if canonical else ():
        m = re.fullmatch(r"form-([ivx]+)(q?)", t)
        if m:
            return m.group(1).upper() + m.group(2)
    return None


def _broken_plural(entry: dict, heads: list[dict]) -> str | None:
    """Transliteration of the first broken masculine or common plural head form."""
    return next((f["roman"] for f in heads
                 if "plural" in _tags(f) and "feminine" not in _tags(f)
                 and "canonical" not in _tags(f) and f.get("roman")
                 and is_broken_plural(entry["word"], f["form"])), None)


def head_info(entry: dict) -> dict:
    """Arabic head data of one kaikki entry, for the hint and to keep readings apart.

    `translit` (Wiktionary romanisation), `vocalized` (the canonical form: two readings
    of one spelling differ here), `broken_plural`, `verb_form` (I–X) and `nonpast`
    (its vowel is not predictable in form I: yaktubu, yaqūlu).
    """
    heads = _head_forms(entry)
    canonical = _canonical(heads)
    roman = next((f["form"] for f in heads if "romanization" in _tags(f)), None)
    nonpast = next((f.get("roman") for f in heads if _tags(f) == {"non-past"}), None)
    return {"translit": roman, "vocalized": canonical["form"] if canonical else None,
            "broken_plural": _broken_plural(entry, heads),
            "verb_form": _verb_form(canonical), "nonpast": nonpast}


def ar_hint(part: dict) -> str:
    """Hint line: POS + transliteration, a broken plural, a verb's form.

    `noun, kitāb, pl. kutub`, `v. kataba (I), yaktubu`, `v. ʔakkada (II)`, `prep. fī`.
    An abbreviation without a dot ("noun") takes a comma. Only form I shows the
    non-past: the vowels of a derived form follow from the form.
    """
    from .vocab_kaikki import _POS_ABBR
    abbr = _POS_ABBR.get(part["pos"], part["pos"])
    tr = part.get("translit")
    if not tr:
        return abbr
    hint = f"{abbr} {tr}" if abbr.endswith(".") else f"{abbr}, {tr}"
    if part.get("broken_plural"):
        return f"{hint}, pl. {part['broken_plural']}"
    if part["pos"] == "verb" and part.get("verb_form"):
        hint = f"{hint} ({part['verb_form']})"
        if part["verb_form"] == "I" and part.get("nonpast"):
            hint = f"{hint}, {part['nonpast']}"
    return hint


# --- tagger tokens ----------------------------------------------------------------
def _split_token(tok) -> tuple[list, list]:
    """A Stanza token's (prefix words, content words); one content word at least.

    Pronoun suffixes are dropped from the end, prefixes split off the start.
    """
    words = list(tok.words)
    while len(words) > 1 and words[-1].upos == "PRON" and ar_norm(words[-1].text) in _ENCLITICS:
        words.pop()
    n = 0
    while n < len(words) - 1 and ar_norm(words[n].text) in _PROCLITICS:
        n += 1
    return words[:n], words[n:]


def ar_main_word(tok):
    """The word of a Stanza token that carries the token's lemma."""
    return _split_token(tok)[1][0]


def ar_token_lemma(tok) -> str | None:
    """Unvocalised lemma of a Stanza Arabic token's content word, or None to skip it.

    Prefixes (و ف ب ل ك س) and pronoun suffixes are clitics: وقال → قال, كتابه → كتاب.
    When only a preposition and a suffix remain, the preposition is the word (بها → ب).
    Punctuation, numbers and foreign words (X) are skipped.
    """
    w = ar_main_word(tok)
    if w.upos in _SKIP_UPOS or not w.lemma:
        return None
    return ar_norm(w.lemma) or None


def ar_clitic_lemmas(tok) -> list[str]:
    """Unvocalised lemmas of a token's prefixes (وبالتالي → و, ب).

    Pronoun suffixes are left out: they are not the free pronoun (ه is not هو).
    """
    return [ar_norm(w.lemma) for w in _split_token(tok)[0] if w.lemma]


def ar_token_rows(tok) -> list[tuple[str, str | None, str]]:
    """Count rows of one token: (surface, content lemma, POS), then one row per prefix
    with the POS `CLITIC`. The surface is normalised. A None lemma is dropped later."""
    surface, main = ar_norm(tok.text), ar_main_word(tok)
    rows = [(surface, ar_token_lemma(tok), main.upos)]
    return rows + [(surface, lemma, CLITIC) for lemma in ar_clitic_lemmas(tok)]


# --- lemma aliases ----------------------------------------------------------------
def lemma_aliases(lemma: str) -> list[str]:
    """Titles a Stanza lemma may have in Wiktionary, in the order to try them.

    1. A defective (manqūṣ) word drops its final ya: ثاني → ثان (ثَانٍ), تحدي → تحد.
    2. A final ya and alef maqsura swap: حوالى → حوالي.
    3. Some titles keep the article: سبت → السبت.
    """
    out = []
    if lemma.endswith("ي") and len(lemma) > 2:
        out.append(lemma[:-1])
    if lemma[-1:] in ("ي", "ى"):
        out.append(lemma[:-1] + ("ى" if lemma.endswith("ي") else "ي"))
    if not lemma.startswith("ال"):
        out.append("ال" + lemma)
    return out


def resolve_lemmas(
    counts: dict[str, dict[tuple[str, str], int]], titles: set[str],
) -> dict[str, dict[tuple[str, str], int]]:
    """Counts with each tagger lemma that is no title moved to its first alias title.

    A lemma with no alias title stays as it is. `CLITIC` rows are not changed.
    """
    out: dict[str, dict[tuple[str, str], int]] = {}
    for s, by in counts.items():
        new = out.setdefault(s, {})
        for (lemma, pos), n in by.items():
            if pos != CLITIC and lemma not in titles:
                lemma = next((a for a in lemma_aliases(lemma) if a in titles), lemma)
            new[(lemma, pos)] = new.get((lemma, pos), 0) + n
    return out


# --- clitic shares ----------------------------------------------------------------


def split_clitic_counts(counts: dict[str, dict[tuple[str, str], int]]):
    """`read_counts` output → (content rows, surface → prefix lemma → count)."""
    plain: dict[str, dict[tuple[str, str], int]] = {}
    clitic: dict[str, dict[str, int]] = {}
    for s, by in counts.items():
        for (lemma, pos), n in by.items():
            if pos == CLITIC:
                clitic.setdefault(s, {})[lemma] = n
            else:
                plain.setdefault(s, {})[(lemma, pos)] = n
    return plain, clitic


def add_clitic_shares(
    measured: dict[str, dict[str, float]], plain: dict[str, dict[tuple[str, str], int]],
    clitic: dict[str, dict[str, int]], headwords: set[str],
) -> dict[str, dict[str, float]]:
    """Measured shares plus each prefix's rate per token of the surface.

    The content word keeps the whole token (وقال → قال). The prefix gets the token
    again (و), because a reader sees it each time: و, ب, ل, ف earn most of their
    frequency as prefixes. A prefix lemma must be a `headwords` entry. A surface
    with no measured shares gets nothing.
    """
    out = {s: dict(shares) for s, shares in measured.items()}
    for s, by in clitic.items():
        total = sum(plain.get(s, {}).values())
        if s not in out or not total:
            continue
        for lemma, n in by.items():
            if lemma in headwords:
                out[s][lemma] = out[s].get(lemma, 0.0) + n / total
    return out
