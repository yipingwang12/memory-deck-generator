"""IPA for the vocab decks' word table (display only, never in an item or `config_hash`).

Polish and German: the transcription Wiktionary gives (kaikki.org dump, already cached
for curation), taken from the entry whose part of speech matches the deck word's hint —
the first Polish entry for `w` is the LETTER's name. Words Wiktionary has no IPA for are
filled from a committed LLM file and keep the source `llm`.

Chinese: converted by rule from the deck's own pinyin into Wiktionary's Sinological IPA,
with citation tones as Chao numbers (no tone sandhi, so it agrees with the pinyin shown).
"""

from __future__ import annotations

import gzip
import json
import re
import unicodedata
from pathlib import Path

# --- Polish / German: Wiktionary --------------------------------------------------------------

#: First hint token → kaikki part of speech. Polish and German share the tags; German
#: nouns carry their article instead.
_HINT_KIND = {
    "m.": "noun", "f.": "noun", "n.": "noun", "pl.": "noun", "noun": "noun",
    "der": "noun", "die": "noun", "das": "noun", "der/das": "noun", "die/das": "noun",
    "der/die": "noun",
    "impf.": "verb", "pf.": "verb", "v.": "verb",
    "adj.": "adj", "adv.": "adv", "prep.": "prep", "postp.": "postp", "conj.": "conj",
    "pron.": "pron", "num.": "num", "part.": "particle", "interj.": "intj", "det.": "det",
    "art.": "article",
}

#: Entries that transcribe a symbol, not the word (the name of the letter `w`).
_NOT_WORDS = {"character", "letter", "symbol", "punct"}


def hint_kind(lang: str, hint: str) -> str | None:
    """The kaikki part of speech a deck hint names, or None. `lang` is kept for a later
    language whose tags differ."""
    first = (hint or "").split(maxsplit=1)
    return _HINT_KIND.get(first[0].rstrip(",;")) if first else None


#: Tags that mark a language's standard form. German Wiktionary tags the standard
#: `/zaɪ̯n/` "Germany" (sein) and full forms "standard" (zu /t͡suː/), leaving the
#: southern `/saɪ̯n/` and weak forms (`/t͡sə/`) untagged.
_STANDARD_TAGS = {"de": {"Germany", "standard", "Standard"}, "he": {"Modern-Israeli"}}
#: Languages whose untagged transcriptions are historical readings (Hebrew: Biblical,
#: Tiberian, Yemenite), so only the standard-tagged one is used.
_STANDARD_ONLY = {"he"}


def _first_ipa(entry: dict, lang: str | None = None) -> str | None:
    """An entry's best transcription: phonemic `/…/` with the language's standard tag,
    then untagged phonemic, then any phonemic, then any. Other tags mark a regional or
    colloquial variant. A `_STANDARD_ONLY` language takes the standard-tagged one or none."""
    sounds = [s for s in entry.get("sounds", []) if s.get("ipa")]
    standard = _STANDARD_TAGS.get(lang, set())
    if lang in _STANDARD_ONLY:
        sounds = [s for s in sounds if standard & set(s.get("tags") or ())]
    for ok in (lambda s: s["ipa"].startswith("/") and bool(standard & set(s.get("tags") or ())),
               lambda s: s["ipa"].startswith("/") and not s.get("tags"),
               lambda s: s["ipa"].startswith("/"),
               lambda s: True):
        for s in sounds:
            if ok(s):
                return s["ipa"]
    return None


def _plain_roman(text: str) -> str:
    """A transliteration without stress marks, apostrophes, hyphens or the letter e, for
    comparison: a vocal shva is written either way (m'diná, mediná)."""
    text = unicodedata.normalize("NFD", text.lower())
    return "".join(c for c in text if c.isalpha() and c != "e" and unicodedata.category(c) != "Mn")


def reading_entries(lang: str, entries: list[dict], hint: str) -> list[dict]:
    """Hebrew: only the entries whose romanization is the hint's transliteration (its first
    token), since one unvowelled spelling is several words (ספר: séfer, sapár, safár).
    Other languages: every entry."""
    if lang != "he":
        return entries
    want = _plain_roman((hint or "").split(",", 1)[0])
    return [e for e in entries
            if any("romanization" in (f.get("tags") or ()) and _plain_roman(f["form"]) == want
                   for f in e.get("forms") or ())]


def pick_ipa(entries: list[dict], kind: str | None, lang: str | None = None) -> str | None:
    """The IPA of the deck word: from an entry of the hint's part of speech when one has
    IPA, else from any entry that is a word (letter-name entries are never used)."""
    words = [e for e in entries if e.get("pos") not in _NOT_WORDS]
    ranked = [e for e in words if e.get("pos") == kind] + [e for e in words if e.get("pos") != kind]
    for e in ranked:
        if ipa := _first_ipa(e, lang):
            return ipa
    return None


def kaikki_entries(dump: Path, words: set[str]) -> dict[str, list[dict]]:
    """Entries (pos, sounds and romanizations) of the given headwords, from a kaikki
    `.jsonl.gz` dump."""
    out: dict[str, list[dict]] = {}
    with gzip.open(dump, "rt", encoding="utf-8") as fh:
        for ln in fh:
            d = json.loads(ln)
            if d.get("word") in words:
                roman = [f for f in d.get("forms") or () if "romanization" in (f.get("tags") or ())]
                out.setdefault(d["word"], []).append(
                    {"pos": d.get("pos"), "sounds": d.get("sounds", []), "forms": roman})
    return out


def all_ipa(dump: Path, lang: str) -> dict[str, str]:
    """Every word of a kaikki dump that has a transcription → its first one."""
    out: dict[str, str] = {}
    with gzip.open(dump, "rt", encoding="utf-8") as fh:
        for ln in fh:
            d = json.loads(ln)
            if d.get("pos") not in _NOT_WORDS and d.get("word") not in out and (ipa := _first_ipa(d, lang)):
                out[d["word"]] = ipa
    return out


# --- Committed file -----------------------------------------------------------------------------

def write_ipa(path: Path, rows: list[tuple[str, str | None, str | None]]) -> None:
    """`word<TAB>ipa<TAB>source` per deck word; a word with no IPA has empty fields."""
    lines = ["# word<TAB>ipa<TAB>source (wiktionary | llm | pinyin | translit). Regenerate: deck-vocab --ipa"]
    lines += [f"{w}\t{ipa or ''}\t{src or ''}" for w, ipa, src in rows]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def load_ipa(path: Path, words: list[str]) -> tuple[list[str | None], list[str | None]]:
    """(IPA, source) per deck word, in deck order; None for a word with no IPA."""
    found: dict[str, tuple[str, str]] = {}
    for ln in path.read_text(encoding="utf-8").splitlines():
        if ln.strip() and not ln.startswith("#"):
            w, ipa, src = ln.split("\t")
            if ipa:
                found[w] = (ipa, src)
    return ([found[w][0] if w in found else None for w in words],
            [found[w][1] if w in found else None for w in words])


# --- Chinese: pinyin → Sinological IPA ---------------------------------------------------------

_TONE_MARK = {"̄": 1, "́": 2, "̌": 3, "̀": 4}
_CHAO = {1: "⁵⁵", 2: "³⁵", 3: "²¹⁴", 4: "⁵¹", 5: ""}

_INITIALS = [  # longest first, so `zh` is never read as `z`
    ("zh", "ʈ͡ʂ"), ("ch", "ʈ͡ʂʰ"), ("sh", "ʂ"),
    ("b", "p"), ("p", "pʰ"), ("m", "m"), ("f", "f"), ("d", "t"), ("t", "tʰ"), ("n", "n"),
    ("l", "l"), ("g", "k"), ("k", "kʰ"), ("h", "x"), ("j", "t͡ɕ"), ("q", "t͡ɕʰ"), ("x", "ɕ"),
    ("r", "ʐ"), ("z", "t͡s"), ("c", "t͡sʰ"), ("s", "s"),
]

_FINALS = {
    "a": "a", "o": "ɔ", "e": "ɤ", "ê": "ɛ", "ai": "aɪ̯", "ei": "eɪ̯", "ao": "ɑʊ̯", "ou": "oʊ̯",
    "an": "an", "en": "ən", "ang": "ɑŋ", "eng": "ɤŋ", "ong": "ʊŋ", "er": "ɚ",
    "i": "i", "ia": "i̯a", "io": "i̯ɔ", "ie": "i̯ɛ", "iao": "i̯ɑʊ̯", "iu": "i̯oʊ̯", "ian": "i̯ɛn", "in": "in",
    "iang": "i̯ɑŋ", "ing": "iŋ", "iong": "i̯ʊŋ",
    "u": "u", "ua": "u̯a", "uo": "u̯ɔ", "uai": "u̯aɪ̯", "ui": "u̯eɪ̯", "uan": "u̯an", "un": "u̯ən",
    "uang": "u̯ɑŋ", "ueng": "u̯ɤŋ",
    "ü": "y", "üe": "y̯ɛ", "üan": "y̯ɛn", "ün": "yn",
}

#: Zero-initial spellings: `y`/`w` are spelling, not sounds.
_ZERO = {
    "yi": "i", "ya": "ia", "yo": "io", "ye": "ie", "yao": "iao", "you": "iu", "yan": "ian", "yin": "in",
    "yang": "iang", "ying": "ing", "yong": "iong", "yu": "ü", "yue": "üe", "yuan": "üan",
    "yun": "ün", "wu": "u", "wa": "ua", "wo": "uo", "wai": "uai", "wei": "ui", "wan": "uan",
    "wen": "un", "wang": "uang", "weng": "ueng",
}


#: Finals that are a whole syllable with no initial (`ài`, `ēn`, `ér`).
_BARE = {"a", "o", "e", "ê", "ai", "ei", "ao", "ou", "an", "en", "ang", "eng", "er"}


def _syllable(text: str) -> str | None:
    """One pinyin syllable (tone marks, `ü`, optional erhua `r`) → IPA, or None."""
    tone, letters = 5, []
    for ch in unicodedata.normalize("NFD", text.lower()):
        if ch in _TONE_MARK:
            tone = _TONE_MARK[ch]
        elif ch == "̈" and letters and letters[-1] == "u":
            letters[-1] = "ü"
        elif ch == "̂" and letters and letters[-1] == "e":
            letters[-1] = "ê"
        elif ch.isalpha():
            letters.append(ch)
    syl = "".join(letters)
    erhua = syl.endswith("r") and syl != "er"
    if erhua:
        syl = syl[:-1]
    initial, onset = "", ""
    if syl in _ZERO:
        final = _ZERO[syl]
    else:
        for spell, ipa in _INITIALS:
            if syl.startswith(spell):
                initial, onset = spell, ipa
                break
        final = syl[len(initial):]
        if initial in ("j", "q", "x") and final.startswith("u"):
            final = "ü" + final[1:]          # ju = jü
        if initial in ("b", "p", "m", "f") and final == "o":
            final = "uo"                     # bo = /pu̯ɔ/
    if final == "i" and initial in ("z", "c", "s"):
        rime = "z̩"
    elif final == "i" and initial in ("zh", "ch", "sh", "r"):
        rime = "ʐ̩"
    elif final in _FINALS:
        rime = _FINALS[final]
    else:
        return None
    if not initial and syl not in _ZERO and final not in _BARE:
        return None                          # `i`, `u`, `ü` never stand alone in pinyin
    if erhua:
        rime = rime.removesuffix("n").removesuffix("ɪ̯") + "ɻ"
    return onset + rime + _CHAO[tone]


def pinyin_ipa(pinyin: str) -> str | None:
    """A word's pinyin (space-separated syllables, as the deck stores it) → IPA, or None
    when any syllable is not pinyin (`K T V`)."""
    syllables: list[str] = []
    for s in pinyin.replace("'", " ").replace("·", " ").split():
        if s.lower() == "r" and syllables:
            syllables[-1] += "r"             # the deck writes 儿 apart: `nǎ r` = nǎr
        else:
            syllables.append(s)
    parts = [_syllable(s) for s in syllables]
    return None if not parts or None in parts else " ".join(parts)


#: Wiktionary's Arabic transliteration → IPA, one letter each way.
_AR_CONSONANTS = {
    "ʔ": "ʔ", "b": "b", "t": "t", "ṯ": "θ", "j": "d͡ʒ", "ḥ": "ħ", "ḵ": "x", "d": "d",
    "ḏ": "ð", "r": "r", "z": "z", "s": "s", "š": "ʃ", "ṣ": "sˤ", "ḍ": "dˤ", "ṭ": "tˤ",
    "ẓ": "ðˤ", "ʕ": "ʕ", "ḡ": "ɣ", "f": "f", "q": "q", "k": "k", "l": "l", "m": "m",
    "n": "n", "h": "h", "w": "w", "y": "j", "g": "ɡ", "p": "p", "v": "v"}
_AR_VOWELS = {"a": "a", "i": "i", "u": "u", "ā": "aː", "ī": "iː", "ū": "uː",
              "e": "e", "o": "o", "ē": "eː", "ō": "oː"}
_AR_TAGS = ("noun", "adj.", "v.", "adv.", "prep.", "conj.", "pron.", "part.", "num.", "interj.")


def arabic_reading(hint: str) -> str | None:
    """The transliteration an Arabic hint teaches: the word after its tag
    (`noun, kitāb, pl. kutub` → kitāb; `v. kataba (I), yaktubu` → kataba)."""
    rest = (hint or "").strip()
    for tag in _AR_TAGS:
        if rest.startswith(tag):
            rest = rest[len(tag):].lstrip(" ,")
            break
    word = re.split(r"[,(]", rest, maxsplit=1)[0].strip().strip("-")
    return word or None


def _ar_syllables(units: list[tuple[str, bool]]) -> str:
    """Join (IPA, is_vowel) units into syllables: the last consonant before a vowel opens
    its syllable, every other consonant closes the syllable before it. A word-initial
    cluster (a loan: ḡrām) opens the first syllable whole."""
    sylls: list[str] = []
    pending: list[str] = []
    for i, (ipa, vowel) in enumerate(units):
        if vowel:
            if sylls:
                *coda, onset = pending or [""]
                sylls[-1] += "".join(coda)
            else:
                onset = "".join(pending)
            sylls.append(onset + ipa)
            pending = []
        else:
            pending.append(ipa)
    if sylls:
        sylls[-1] += "".join(pending)
    return ".".join(sylls)


def arabic_ipa(reading: str) -> str | None:
    """Modern Standard Arabic IPA of one transliterated word, syllabified as Wiktionary
    writes it (`kitāb` → /ki.taːb/). A hamza is written ʔ in the reading; a vowel at the
    start without one (ism) stays bare, as Wiktionary has it. Hyphens are skipped."""
    text = unicodedata.normalize("NFC", reading or "").replace("'", "ʔ").replace("-", "")
    units: list[tuple[str, bool]] = []
    for c in text:
        if c in _AR_VOWELS:
            units.append((_AR_VOWELS[c], True))
        elif c in _AR_CONSONANTS:
            units.append((_AR_CONSONANTS[c], False))
        else:
            return None
    if not units:
        return None
    return "/" + _ar_syllables(units) + "/"


def arabic_ipa_row(entries: list[dict], hint: str) -> tuple[str | None, str | None]:
    """(IPA, source) of an Arabic deck word from its hint's reading. Source `wiktionary`
    when an entry of that reading has the same IPA; else `translit` (generated). Wiktionary
    is never taken alone: its IPA belongs to the page, so a noun can carry its verb's."""
    reading = arabic_reading(hint)
    ipa = arabic_ipa(reading) if reading else None
    if ipa is None:
        return None, None
    want = unicodedata.normalize("NFC", reading)
    confirmed = any(
        s.get("ipa") == ipa
        for e in entries
        if any("romanization" in (f.get("tags") or ())
               and unicodedata.normalize("NFC", f["form"]) == want for f in e.get("forms") or ())
        for s in e.get("sounds") or ())
    return ipa, "wiktionary" if confirmed else "translit"
