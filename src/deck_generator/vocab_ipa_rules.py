"""Spelling → IPA for Swahili and Indonesian, whose spelling is close to one letter per sound.

The output copies Wiktionary's scheme, so a generated line reads like a sourced one. It fills
the words that Wiktionary does not transcribe (source `translit`, marked in the quiz).

Indonesian `e` is /ə/ or /e, ɛ/ and the spelling does not show which. It is /ə/ in every
prefix; in a root it comes from the root's own Wiktionary transcription. With no such root
the result is None, and the word goes to the committed LLM file.
"""

from __future__ import annotations

import re

# --- Swahili ------------------------------------------------------------------------------------

_SW_ONSETS = [  # longest first
    ("ng'", "ŋ"), ("mb", "ᵐb"), ("mv", "ᶬv"), ("nd", "ⁿd"), ("nj", "ⁿdʒ"), ("nz", "ⁿz"),
    ("ng", "ᵑɡ"), ("ny", "ɲ"), ("ch", "tʃ"), ("sh", "ʃ"), ("th", "θ"), ("dh", "ð"),
    ("gh", "ɣ"), ("kh", "x"), ("b", "ɓ"), ("d", "ɗ"), ("j", "ʄ"), ("g", "ɠ"), ("r", "ɾ"),
    ("y", "j"), *((c, c) for c in "fhklmnpstvwz")]
_SW_VOWELS = {"a": "ɑ", "e": "ɛ", "i": "i", "o": "ɔ", "u": "u"}


def _sw_units(word: str, class_m: bool) -> list[tuple[str, str]] | None:
    """(kind, IPA) per sound; kind is `C`, `V` or `N` (a nasal that is a syllable).
    `class_m`: the first m is a class prefix, so it is a syllable also before b and v.
    It is one too in a word with no other syllable to stress (mbwa)."""
    class_m = class_m or len(re.findall("[aeiou]", word)) == 1
    units: list[tuple[str, str]] = []
    i = 0
    while i < len(word):
        rest = word[i:]
        if rest[0] in _SW_VOWELS:
            ipa = _SW_VOWELS[rest[0]]
            if units and units[-1] == ("V", ipa):
                units[-1] = ("V", ipa + "ː")
            else:
                units.append(("V", ipa))
            i += 1
            continue
        if i == 0 and re.match(r"m[^aeiouwyb v]" if not class_m else r"m[^aeiouwy]", rest):
            units.append(("N", "m̩"))
            i += 1
            continue
        if i == 0 and re.match(r"n(ch|[nst])", rest):
            units.append(("N", "n̩"))
            i += 1
            continue
        for spell, ipa in _SW_ONSETS:
            if rest.startswith(spell):
                break
        else:
            return None
        i += len(spell)
        if word[i:i + 1] == "w" and word[i + 1:i + 2] in tuple(_SW_VOWELS):
            ipa += "ʷ"
            i += 1
        units.append(("C", ipa))
    return units


def _sw_syllables(units: list[tuple[str, str]]) -> list[str]:
    """Syllables: one consonant opens a syllable, an earlier one closes the syllable before."""
    out: list[str] = []
    pending: list[str] = []
    for kind, ipa in units:
        if kind == "C":
            pending.append(ipa)
            continue
        if out and len(pending) > 1:
            out[-1] += "".join(pending[:-1])
            pending = pending[-1:]
        out.append("".join(pending) + ipa)
        pending = []
    if out:
        out[-1] += "".join(pending)
    return out


def _stressed(syllables: list[str], at: int) -> str:
    """Join syllables with dots; the stress mark takes the place of the dot before it."""
    return "".join(("ˈ" if i == at else "." if i else "") + s for i, s in enumerate(syllables))


def swahili_ipa(word: str, hint: str) -> str | None:
    """IPA of a Swahili word: stress on the last syllable but one, or on a long last one.
    None for an abbreviation or a letter that Swahili does not use."""
    if word.isupper() and len(word) > 1:
        return None
    class_m = bool(re.search(r"cl\. (1|3)\b", hint or ""))
    parts = []
    for token in word.lower().replace("-", " ").split():
        units = _sw_units(token, class_m)
        syllables = _sw_syllables(units) if units else []
        if not syllables:
            return None
        if len(syllables) == 1:
            parts.append(("ˈ" if "ː" in syllables[0] else "") + syllables[0])
        else:
            at = len(syllables) - (1 if syllables[-1].endswith("ː") else 2)
            parts.append(_stressed(syllables, at))
    return "/" + " ".join(parts) + "/" if parts else None


# --- Indonesian ---------------------------------------------------------------------------------

_ID_CONSONANTS = [  # longest first
    ("ngg", "ŋɡ"), ("ng", "ŋ"), ("ny", "ɲ"), ("sy", "ʃ"), ("kh", "x"), ("c", "t͡ʃ"),
    ("j", "d͡ʒ"), ("y", "j"), ("g", "ɡ"), *((c, c) for c in "bdfhklmnprstvwz")]
_ID_DIPHTHONGS = {"ai": "ai̯", "au": "au̯", "oi": "oi̯"}
#: Spellings that Indonesian words do not have: an English word, not for these rules.
_FOREIGN = re.compile(r"sh|oo|(?<!^[ks])ee|ph|th|ck|ow|ew|q|x|ll|ss|tt|pp|ff|dd|[^aeiou]y$|ine$|ite$|[^a-z]")
_ROOT_E = re.compile("[əeɛ]")
#: Prefix spelling → first letters that the prefix removed from the root.
_ID_PREFIXES = (("memper", ("",)), ("diper", ("",)), ("keber", ("",)), ("pember", ("",)),
                ("menge", ("",)), ("menge", ("ke",)), ("menge", ("e",)),
                ("meng", ("", "k")), ("peng", ("", "k")), ("meny", ("s",)), ("peny", ("s",)),
                ("men", ("", "t")), ("pen", ("", "t")), ("mem", ("", "p")), ("pem", ("", "p")),
                ("ber", ("", "r")), ("ter", ("", "r")), ("per", ("", "r")), ("bel", ("",)),
                ("me", ("",)), ("pe", ("",)), ("ke", ("",)), ("se", ("",)), ("di", ("",)))
_ID_SUFFIXES = ("kannya", "annya", "nya", "kan", "an", "i", "lah")


def indonesian_roots(word: str, depth: int = 3) -> list[str]:
    """`word` and every root it can come from."""
    out, queue = [word], [word]
    for _ in range(depth):
        step = []
        for w in queue:
            step += [w[:-len(s)] for s in _ID_SUFFIXES if w.endswith(s) and len(w) - len(s) >= 3]
            step += [first + w[len(p):] for p, firsts in _ID_PREFIXES if w.startswith(p)
                     for first in firsts if len(w) - len(p) >= 2]
        queue = [w for w in dict.fromkeys(step) if w not in out]
        out += queue
    return out


def _id_e_sounds(word: str, known: dict[str, str]) -> list[str] | None:
    """The sound of each `e` in `word`: the root's own, then /ə/ for the prefixes before it."""
    total = word.count("e")
    if not total:
        return []
    # The longest root is the likeliest: menempatkan is tempat "place", not empat "four".
    # A short root with an e (er) is more often chance.
    for root in sorted((w for w in indonesian_roots(word) if w in known and (len(w) > 3 or "e" not in w)),
                       key=len, reverse=True):
        sounds = _ROOT_E.findall(known[root])
        if len(sounds) == root.count("e") <= total:
            return ["ə"] * (total - len(sounds)) + sounds
    return None


def _id_ends_in_suffix_i(word: str, known: dict[str, str]) -> bool:
    """True when a final -ai is a root in -a and the suffix -i (hargai), not a diphthong."""
    roots = indonesian_roots(word)
    return any(r in known for r in roots if r.endswith("a")) and not any(
        r in known for r in roots if r.endswith("ai"))


def indonesian_ipa(word: str, known: dict[str, str]) -> str | None:
    """IPA of an Indonesian word: stress on the last syllable but one, or on the last when
    that one has /ə/. `known`: word → Wiktionary IPA, the source of each root's `e`."""
    if word.isupper() or _FOREIGN.search(word.lower()):
        return None
    word = word.lower()
    sounds = _id_e_sounds(word, known)
    if sounds is None:
        return None
    units: list[tuple[str, str]] = []
    i = 0
    while i < len(word):
        rest = word[i:]
        if rest in _ID_DIPHTHONGS and units and not (
                rest == "ai" and _id_ends_in_suffix_i(word, known)):
            units.append(("V", _ID_DIPHTHONGS[rest]))
            break
        if rest[0] in "aiou":
            units.append(("V", rest[0]))
            i += 1
        elif rest[0] == "e":
            units.append(("V", sounds.pop(0)))
            i += 1
        else:
            spell, ipa = next(((s, p) for s, p in _ID_CONSONANTS if rest.startswith(s)))
            units.append(("C", ipa))
            i += len(spell)
    return "/" + _id_stress(units) + "/"


def _id_stress(units: list[tuple[str, str]]) -> str:
    """Join the sounds and put the stress mark before the consonant that opens its syllable.
    A first cluster (`pr-`) stays whole."""
    vowels = [i for i, (kind, _) in enumerate(units) if kind == "V"]
    if not vowels:
        return "".join(ipa for _, ipa in units)
    at = vowels[-2] if len(vowels) > 1 and units[vowels[-2]][1] != "ə" else vowels[-1]
    start = 0 if at == vowels[0] else at - 1 if units[at - 1][0] == "C" else at
    out = [ipa for _, ipa in units]
    if units[start][1] == "ŋɡ" and start:       # the ŋ closes the syllable before
        out[start] = "ŋˈɡ"
    else:
        out[start] = "ˈ" + out[start]
    return "".join(out)
