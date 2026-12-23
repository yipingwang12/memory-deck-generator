"""Indonesian for the kaikki vocab pipeline: entry adapter, affix rules, hint.

wordfreq gives the frequencies. A verb's voices are one card: Wiktionary files membaca as
"active of baca" and dibaca as "passive of baca", so all three count for baca. A form
that Wiktionary does not list loses its clitics (bukunya → buku) or its passive prefix
(dilakukan → melakukan) by rule. No tagger is needed.
See docs/design/vocab-pipeline.md, "Swahili and Indonesian".
"""
from __future__ import annotations

import re
from collections.abc import Iterable, Iterator

_VOICE = re.compile(
    r"^(?:(?:ordinary |reflexive )?(?:active|passive)|passive reflexive|(?:emphatic|jussive|imperative)"
    r"(?:/(?:emphatic|jussive))?|superseded spelling|dated spelling|apheretic form)"
    r"(?: form)? of (\w+)\W*$")
_PARTICLES = ("lah", "kah", "pun", "tah")
_CLITICS = ("nya", "ku", "mu")
_PASSIVES = ("di", "ku", "kau")
#: First letter of the base → prefix, and whether the letter is lost (tulis → menulis).
_MEN = (("p", "mem", True), ("t", "men", True), ("k", "meng", True), ("s", "meny", True),
        ("b", "mem", False), ("f", "mem", False), ("v", "mem", False), ("d", "men", False),
        ("c", "men", False), ("j", "men", False), ("z", "men", False), ("g", "meng", False),
        ("h", "meng", False), ("a", "meng", False), ("e", "meng", False), ("i", "meng", False),
        ("o", "meng", False), ("u", "meng", False), ("l", "me", False), ("m", "me", False),
        ("n", "me", False), ("r", "me", False), ("w", "me", False), ("y", "me", False))


def active_forms(base: str) -> Iterator[str]:
    """The possible meN- forms of a base: tulis → menulis, mentulis; perbaiki → memperbaiki."""
    for letter, prefix, lost in _MEN:
        if base.startswith(letter):
            if lost:
                yield prefix + base[1:]
            yield {"meny": "men"}.get(prefix, prefix) + base
    yield "menge" + base


def _without_clitics(word: str) -> Iterator[str]:
    """`word`, then without a particle, then without a pronoun clitic."""
    yield word
    for p in _PARTICLES:
        if word.endswith(p) and len(word) > len(p) + 2:
            word = word[:-len(p)]
            yield word
            break
    for c in _CLITICS:
        if word.endswith(c) and len(word) > len(c) + 2:
            yield word[:-len(c)]
            break


def analyse(surface: str, forms: dict[str, set[str]]) -> set[str]:
    """Headwords for a surface that Wiktionary does not list. `forms`: listed surface →
    headwords. First without clitics, then as the bare
    base of a meN- verb, then as its passive."""
    for w in _without_clitics(surface):
        if w != surface and w in forms:
            return forms[w]
        if w.endswith(("kan", "i")):  # a bare base: miliki → memiliki
            for active in active_forms(w):
                if active in forms:
                    return forms[active]
        for p in _PASSIVES:
            base = w[len(p):]
            if not w.startswith(p) or len(base) < 3:
                continue
            for active in active_forms(base):
                if active in forms:
                    return forms[active]
            if base in forms:
                return forms[base]
    return set()


def _sense(sense: dict) -> dict:
    """A voice sense ("active of baca") gets its target, so it is a form and not a word."""
    m = _VOICE.match((sense.get("glosses") or [""])[0])
    if not m or sense.get("form_of") or sense.get("alt_of"):
        return sense
    return {**sense, "form_of": [{"word": m[1]}]}


def _headword(word: str, active: str | None) -> str:
    """The card for a verb page: a base in -kan is only used as an imperative and after a
    clitic, so the active form is the card (keluarkan → mengeluarkan), as in dictionaries."""
    return active if active and word.endswith("kan") and active.endswith(word[1:]) else word


def adapt_entry(entry: dict) -> dict:
    """One entry for the generic parse: voice senses are forms. A form in a verb's table
    counts for the verb only when it has no page of its own (mengajari is a word)."""
    derived = [f["form"] for f in entry.get("forms") or ()
               if ("source" in f or {"active", "passive", "plural"} & set(f.get("tags") or ()))
               and re.fullmatch(r"[a-z]+", f["form"])
               and not {"table-tags", "inflection-template"} & set(f.get("tags") or ())]
    active = next((f["form"] for f in entry.get("forms") or ()
                   if "active" in (f.get("tags") or ()) and f["form"].startswith("me")
                   and f["form"] != entry.get("word")), None)
    word = _headword(entry.get("word") or "", active if entry.get("pos") == "verb" else None)
    if word != entry.get("word"):
        derived, active = derived + [entry["word"]], None
    return {**entry, "word": word, "senses": [_sense(s) for s in entry.get("senses") or ()], "forms": [],
            "derived_forms": derived, "id_active": active}


def add_analysed_forms(forms: dict[str, set[str]], wanted: Iterable[str], known: set[str]) -> None:
    """Index each wanted surface that Wiktionary lists nowhere, by the affix rules."""
    for s, ws in forms.items():  # dikeluarkan "passive of keluarkan" → mengeluarkan
        if not ws & known:
            ws |= {a for w in tuple(ws) for a in active_forms(w) if a in known}
    listed = {s: ws & known for s, ws in forms.items() if ws & known}
    for s in wanted:
        if s not in listed and (heads := analyse(s, listed)):
            forms[s] |= heads


def id_hint(part: dict, abbr: str) -> str:
    """`v., act. membaca` when the card is not the active form itself, else the POS."""
    active = part.get("id_active")
    return f"{abbr}, act. {active}" if part["pos"] == "verb" and active else abbr
