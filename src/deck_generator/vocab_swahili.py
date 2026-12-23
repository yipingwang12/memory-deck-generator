"""Swahili for the kaikki vocab pipeline: entry adapter, verb analyser, corpus counts, hint.

wordfreq has no Swahili list and Stanza has no Swahili model. The frequencies come from
open corpora (`count_corpora`), and a rule-based analyser maps a verb form to its verb
(anampenda → kupenda). Wiktionary gives the plurals and the noun-class tables.

A verb card is the infinitive (kusoma). Wiktionary's page title is the stem (soma),
which can also be a noun. See docs/design/vocab-pipeline.md, "Swahili and Indonesian".
"""
from __future__ import annotations

import gzip
import itertools
import lzma
import re
from collections import Counter
from collections.abc import Iterable, Iterator
from pathlib import Path

WORD = re.compile(r"[^\W\d_]+(?:[-'][^\W\d_]+)*")
_LATIN = re.compile(r"[-'a-z ]+", re.IGNORECASE)
_INFINITIVE = re.compile(r"\(infinitive (\w+)\)")
_CLASS = re.compile(r"\bclass ([IVX]+)\b")
_INFLECTED = re.compile(r"\b(?:inflected (?:form )?of|subjunctive of)\s+-?(\S+)$")
_PASSIVE = re.compile(r"^Passive form of -?(\w+)\W*$")
_DERIVED = re.compile(r"^(?:Causative|Applicative|Stative|Reciprocal|Conversive) form of [^:]+")
#: A form with a meaning after the colon: "Passive form of -zaa: to be born".
_WITH_MEANING = re.compile(r"^(?:\w+ form|diminutive|augmentative|contraction) of [^:]+: *(?=\S)")
_ARABIC_CLASS = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6, "VII": 7, "VIII": 8,
                 "IX": 9, "X": 10, "XI": 11, "XV": 15, "XVI": 16, "XVII": 17, "XVIII": 18}

# --- verb analyser --------------------------------------------------------------
_SUBJ = "ni|tu|mw|wa|li|ya|ki|vi|zi|ku|pa|u|m|a|i"
_NEG = f"si|ha(?:{_SUBJ})|h(?:u|a)"
_REL = "ye|yo|lo|cho|vyo|zo|po|ko|mo|o"
_OBJ = "(?:ni|ku|kw|mw|mu|wa|tu|li|ya|ki|vi|zi|ji|pa|m|u|i)?"
#: (prefix pattern, ending change). The ending change is what the form does to a final -a.
_PATTERNS = [
    (re.compile(p + "$"), final) for p, final in (
        (rf"(?:{_SUBJ})(?:na|li|ta|taka|me|mesha|ka|ki|nge|ngali|singe|singali)(?:{_REL})?(?:ku|kw)?{_OBJ}", "a"),
        (rf"(?:{_SUBJ})si(?:{_REL}){_OBJ}", "a"),
        (rf"na(?:ku|kw)?{_OBJ}", "a"),
        (rf"(?:{_NEG})(?:ku|kw|ta|taku|takw|ja|jaku|nge|ngali){_OBJ}", "a"),
        (rf"(?:ku|kw)(?:to)?(?:ku|kw)?{_OBJ}", "a"),
        (r"hu", "a"),
        (rf"(?:{_NEG}){_OBJ}", "i"),
        (rf"(?:{_SUBJ})(?:si|ka)?{_OBJ}", "e"),
    )
]
#: Verbs of one syllable keep ku- after a tense; -pa takes an object instead.
_MONO_PREFIX = re.compile(r".*(?:ku|kw)$")
_VOWEL = re.compile(r"[aeiou]")


def _endings(tail: str) -> Iterator[tuple[str, str]]:
    """(stem in -a or as written, ending kind) readings of the end of a verb form."""
    yield tail, "a"
    if tail.endswith("i"):
        yield tail[:-1] + "a", "i"
    if tail.endswith("e"):
        yield tail[:-1] + "a", "e"
    if not tail.endswith("a"):  # an Arabic verb keeps its vowel: hafikiri, afikiri
        yield tail, "i"
        yield tail, "e"


def _base_stems(stem: str) -> Iterator[str]:
    """`stem`, then the stem a regular passive, applicative or causative is made from."""
    yield stem
    for suffix, base in (("liwa", "a"), ("lewa", "a"), ("iwa", "a"), ("ewa", "a"), ("wa", "a"),
                         ("iwa", "i"), ("iwa", "u"), ("ia", "a"), ("ea", "a"), ("isha", "a"),
                         ("esha", "a"), ("ana", "a")):
        if stem.endswith(suffix) and len(stem) - len(suffix) >= 2:
            yield stem[:-len(suffix)] + base


def _prefix_ok(prefix: str, stem: str, kind: str) -> bool:
    if len(_VOWEL.findall(stem)) < 2 and stem != "pa" and not _MONO_PREFIX.match(prefix):
        return False
    return any(final == kind and pat.match(prefix) for pat, final in _PATTERNS)


def analyse_verb(surface: str, stems: dict[str, str]) -> str | None:
    """The headword of the verb that `surface` is a form of, or None.

    `stems`: verb stem → headword. The longest known stem wins (fewest prefixes). A
    regular derived stem that Wiktionary lacks counts for its base, but only when no
    reading has a listed stem.
    """
    surface = re.sub(r"(?<=[ae])ni$", "", surface) if surface.endswith("eni") else surface
    readings = [(surface[:i], stem, kind) for i in range(1, len(surface) - 1)
                for stem, kind in _endings(surface[i:])]
    relative = re.fullmatch(rf"((?:{_SUBJ}).+[aeiu])(?:{_REL})", surface)
    if relative:  # general relative: asomaye "who reads"
        body = relative[1]
        readings += [(body[:i] + "", body[i:], "e") for i in range(1, len(body) - 1)]
    for derived in (False, True):
        for prefix, stem, kind in readings:
            for base in (list(_base_stems(stem))[1:] if derived else [stem]):
                if base in stems and _prefix_ok(prefix, stem, kind):
                    return stems[base]
    return None


# --- entry adapter --------------------------------------------------------------
def _infinitive(entry: dict) -> str:
    """The infinitive of a verb entry: from the head line, else ku- + stem."""
    for h in entry.get("head_templates") or ():
        if m := _INFINITIVE.search(h.get("expansion") or ""):
            return m[1]
    return "ku" + entry["word"]


def _is_stem_entry(entry: dict) -> bool:
    """A verb page for a stem (soma), not for an infinitive or one inflected form. Some
    basic verbs (-pa, -ita) have no infinitive on the head line, only the stem."""
    if entry.get("pos") != "verb":
        return False
    heads = [h.get("expansion") or "" for h in entry.get("head_templates") or ()]
    if any(_INFINITIVE.search(h) for h in heads):
        return True
    glosses = [(s.get("glosses") or [""])[0] for s in entry.get("senses") or ()]
    meaning = any(_WITH_MEANING.sub("", g).startswith("to ") or _DERIVED.match(g)
                  or _PASSIVE.match(g) for g in glosses)
    return meaning and any(h.startswith(f"-{entry['word']}") for h in heads)


def _sense(sense: dict) -> dict:
    """One sense, rewritten for the generic parse.

    "… inflected form of -ake" is a form, unless a sub-sense gives a meaning of its own
    (kwa: "by, with"). A form with a meaning after the colon (kuzaliwa "to be born",
    kikundi "a small group") is a word of its own, and so is every causative,
    applicative, stative and reciprocal.
    """
    s = dict(sense)
    glosses = list(s.get("glosses") or ())
    tags = set(s.get("tags") or ())
    if glosses and (m := _INFLECTED.search(glosses[0])):
        if len(glosses) > 1:
            glosses = glosses[1:]
        else:
            s["form_of"] = [{"word": m[1]}]
    elif glosses and (_WITH_MEANING.match(glosses[0]) or _DERIVED.match(glosses[0])):
        glosses = [_WITH_MEANING.sub("", glosses[0])] + glosses[1:]
        s["form_of"], s["alt_of"] = [], []
        tags -= {"form-of", "alt-of"}
    return {**s, "glosses": glosses, "tags": sorted(tags)}


def _forms(entry: dict, word: str) -> list[dict]:
    """Table forms and head plurals as index forms; "concord + -x" patterns are left out."""
    out = [{"form": entry["word"], "source": "stem"}] if word != entry["word"] else []
    for f in entry.get("forms") or ():
        tags = set(f.get("tags") or ())
        if " " in f["form"] or f["form"].startswith("-") or "canonical" in tags:
            continue
        if "source" in f or "plural" in tags or "infinitive" in tags:
            out.append({**f, "source": f.get("source", "head")})
    return out


def _passive_base(entry: dict) -> str | None:
    """The stem a passive entry only inflects (pendwa → penda), else None."""
    found = [_PASSIVE.match((s.get("glosses") or [""])[0]) for s in entry.get("senses") or ()]
    return found[0][1] if found and all(found) else None


def adapt_entries(entries: Iterable[dict]) -> tuple[list[dict], dict[str, str]]:
    """Entries for the generic parse, and the verb stems (stem → headword) for `analyse_verb`.

    A verb's `word` becomes its infinitive. A passive with no meaning of its own counts
    for its active verb. Entries in Arabic script (Ajami) are left out.
    """
    entries = [e for e in entries if e.get("word") and _LATIN.fullmatch(e["word"])]
    verbs = [e for e in entries if _is_stem_entry(e)]
    stems = {e["word"]: _infinitive(e) for e in verbs}
    passives = {e["word"]: b for e in verbs if (b := _passive_base(e)) in stems}
    for passive, base in passives.items():
        stems[passive] = stems[base]
    infinitives = {_infinitive(e) for e in verbs}
    out = []
    for e in entries:
        stem_entry = _is_stem_entry(e)
        if e.get("pos") == "verb" and not stem_entry and e["word"] in infinitives:
            continue
        if stem_entry and e["word"] in passives:
            continue
        word = stems[e["word"]] if stem_entry else e["word"]
        senses = [_sense(s) for s in e.get("senses") or ()]
        for s in senses:
            for key in ("form_of", "alt_of"):
                s[key] = [{**r, "word": _target(r["word"], e, stems)}
                          for r in s.get(key) or () if r.get("word")]
        out.append({**e, "word": word, "senses": senses, "forms": _forms(e, word),
                    "sw_head": _head(e, stem_entry)})
    _resolve_targets(out)
    return out, stems


def _resolve_targets(entries: list[dict]) -> None:
    """Follow a form-of target that is itself only a form (wataalamu → mtaalamu → mtaalam).
    A noun whose target has no page (mahusiano, "plural of husiano") becomes a word."""
    own = {e["word"] for e in entries
           if any(not (s["form_of"] or s["alt_of"]) for s in e["senses"])}
    links = {e["word"]: r["word"] for e in entries if e["word"] not in own
             for s in e["senses"] for r in s["form_of"] + s["alt_of"]}
    for e in entries:
        for s in e["senses"]:
            for key in ("form_of", "alt_of"):
                s[key] = [{**r, "word": links.get(r["word"], r["word"])
                           if r["word"] not in own else r["word"]} for r in s[key]]
            targets = s["form_of"] + s["alt_of"]
            if e.get("pos") == "noun" and targets and not any(r["word"] in own for r in targets):
                s["form_of"], s["alt_of"] = [], []
                s["tags"] = [t for t in s["tags"] if t not in ("form-of", "alt-of")]


def _target(word: str, entry: dict, stems: dict[str, str]) -> str:
    """A form-of target as a headword: a verb form points to the infinitive."""
    word = word.lstrip("-")
    return stems.get(word, word) if entry.get("pos") == "verb" else word


def _head(entry: dict, stem_entry: bool) -> dict:
    """Hint data: a verb's stem, a noun's class pair and plural, a declinable stem."""
    expansion = " ".join(h.get("expansion") or "" for h in entry.get("head_templates") or ())
    if stem_entry:
        return {"sw_stem": entry["word"]}
    if entry.get("pos") == "noun":
        classes = [_ARABIC_CLASS[c] for c in _CLASS.findall(expansion) if c in _ARABIC_CLASS]
        plural = next((f["form"] for f in entry.get("forms") or ()
                       if "plural" in (f.get("tags") or ()) and "source" not in f
                       and f["form"] != entry["word"]
                       and f["form"] not in _ARABIC_CLASS), None)
        return {"sw_classes": classes[:2], "plural": plural}
    return {"sw_stem": entry["word"]} if "declinable" in expansion.replace(
        "indeclinable", "") and f"-{entry['word']}" in expansion else {}


def sw_hint(part: dict, abbr: str) -> str:
    """`v. -soma`, `noun, cl. 7/8, pl. vitabu`, `adj., -zuri`, else the POS abbreviation."""
    if part["pos"] == "verb" and part.get("sw_stem"):
        return f"v. -{part['sw_stem']}"
    if part["pos"] == "noun" and part.get("sw_classes"):
        hint = f"{abbr}, cl. {'/'.join(map(str, part['sw_classes']))}"
        plural = part.get("plural")
        return f"{hint}, pl. {plural}" if plural else hint
    return f"{abbr}, -{part['sw_stem']}" if part.get("sw_stem") else abbr


def drop_verb_claims(forms: dict[str, set[str]], pos: dict[str, set[str]]) -> None:
    """A surface that a noun, adjective or other word lists is no conjugated verb form:
    wahalifu is the plural of mhalifu "criminal", though the table of kuhalifu has it too.
    `pos`: headword → its parts of speech."""
    for s, ws in forms.items():
        verbs = {w for w in ws if pos.get(w) == {"verb"} and w != s}
        if verbs and any(pos.get(w, set()) - {"verb"} for w in ws):
            ws -= verbs


def add_analysed_forms(forms: dict[str, set[str]], wanted: Iterable[str],
                       stems: dict[str, str], known: set[str]) -> None:
    """Index each wanted surface that Wiktionary lists nowhere: a locative noun (nyumbani)
    counts for its noun, any other form for the verb it is a form of."""
    listed = {s for s, ws in forms.items() if ws & known}
    for s in wanted:
        if s in listed:
            continue
        if s.endswith("ni") and s[:-2] in listed:
            forms[s] |= forms[s[:-2]]
        elif verb := analyse_verb(s, stems):
            forms[s].add(verb)


# --- corpus frequencies ---------------------------------------------------------
_APOSTROPHES = str.maketrans({"’": "'", "‘": "'", "ʼ": "'", "`": "'"})


def read_corpus(path: Path, stride: int = 1) -> Iterator[str]:
    """Lines of a text corpus (.txt.gz, .txt.xz) or the `text` column of a .parquet file;
    every `stride`-th line."""
    if path.suffix == ".parquet":
        import pyarrow.parquet as pq
        yield from pq.read_table(path, columns=["text"])["text"].to_pylist()[::stride]
        return
    with {".gz": gzip.open, ".xz": lzma.open}[path.suffix](path, "rt", encoding="utf-8") as f:
        yield from itertools.islice(f, 0, None, stride)


def _count_group(group: dict) -> tuple[Counter, Counter]:
    lines = (ln for p in group["files"] for ln in read_corpus(Path(p), group.get("stride", 1)))
    return count_words(lines)


def count_corpora(groups: list[dict]) -> dict[str, tuple[float, float]]:
    """Mean word frequencies over corpus groups (`files`, optional `stride`)."""
    return mean_frequencies([_count_group(g) for g in groups])


def count_words(lines: Iterable[str]) -> tuple[Counter, Counter]:
    """(uses in lowercase, uses with a capital) of each word, keyed in lowercase.

    The capital tells a name (Simba) from a word (simba "lion")."""
    low, cap = Counter(), Counter()
    for ln in lines:
        for w in WORD.findall(ln.translate(_APOSTROPHES)):
            (low if w.islower() else cap)[w.lower()] += 1
    return low, cap


def mean_frequencies(corpora: list[tuple[Counter, Counter]]) -> dict[str, tuple[float, float]]:
    """Word → (lowercase, capitalised) frequency, averaged so each corpus weighs the same."""
    totals = [sum(low.values()) + sum(cap.values()) for low, cap in corpora]
    words = set().union(*(low.keys() | cap.keys() for low, cap in corpora))
    n = len(corpora)
    return {w: (sum(low[w] / t for (low, _c), t in zip(corpora, totals)) / n,
                sum(cap[w] / t for (_l, cap), t in zip(corpora, totals)) / n) for w in words}


def write_frequencies(path: Path, freqs: dict[str, tuple[float, float]], top_n: int) -> None:
    """`word<TAB>lowercase<TAB>capitalised` rows, the `top_n` most frequent first."""
    top = sorted(freqs.items(), key=lambda kv: (-sum(kv[1]), kv[0]))[:top_n]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(f"{w}\t{a:.4g}\t{b:.4g}\n" for w, (a, b) in top), encoding="utf-8")


def surface_frequency(freqs: dict[str, tuple[float, float]], lex):
    """Frequency function for `rank_lemmas`. Uses with a capital are names (Simba), so they
    count only for a surface whose headwords all have a capital (Mungu, Kiswahili)."""
    def freq(surface: str, _lang: str) -> float:
        low, cap = freqs.get(surface, (0.0, 0.0))
        heads = lex.lemmas_for(surface)
        return low + cap if heads and all(w[:1].isupper() for w in heads) else low
    return freq


def read_frequencies(path: Path) -> dict[str, tuple[float, float]]:
    """The rows of `write_frequencies`, in rank order."""
    rows = (ln.split("\t") for ln in path.read_text(encoding="utf-8").splitlines())
    return {w: (float(a), float(b)) for w, a, b in rows}
