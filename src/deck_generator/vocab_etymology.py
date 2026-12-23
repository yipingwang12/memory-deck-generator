"""Etymology lines for the non-cognate words of a German/Polish vocab deck.

Flow: the cached kaikki dump → per-word evidence (Wiktionary prose, Proto- roots, the
parts Wiktionary names, two levels deep, each with a short gloss) → chunk files for an
LLM pass → committed `<lang>_common.etymology.jsonl` → artifact `etymology` (display
only, None for cognates). Rules: `configs/vocab/<lang>_common.etymology.policy.md`.

Offline: reads only the kaikki dump already in `cache/kaikki_<lang>/`.
"""
from __future__ import annotations

import gzip
import json
import re
from collections.abc import Callable
from dataclasses import dataclass, replace
from pathlib import Path

from .vocab_arabic import ar_norm
from .vocab_kaikki import he_norm

KINDS = ("parts", "derived", "borrowed", "inherited", "none")
SOURCES = ("wiktionary", "llm")
MAX_LEN = 160
GLOSS_CHARS = 70
PROSE_CHARS = 350   # Wiktionary prose given to the LLM; the tail is mostly 'Compare …' lists

# Modes inside an `ety`/`etymon` template whose arguments are the word's parts.
_PART_MODES = {"af", "affix", "surf", "deverbal", "compound", "com", "prefix", "suffix",
               "univerbation", "back-form", "bf"}
# Templates whose positional arguments (after the language) are parts.
_PART_TEMPLATES = {"af", "affix", "surf", "compound", "com", "prefix", "pre", "suffix", "suf",
                   "confix", "univerbation", "deverbal"}
_TREE = "Etymology tree"


@dataclass(frozen=True)
class Entry:
    """Compact etymology record for one kaikki entry."""
    pos: str
    text: str
    analyses: tuple[tuple[str, ...], ...]
    gloss: str


def prose(text: str) -> str:
    """The sentence part of a kaikki etymology, without the leading "Etymology tree" chain."""
    if not text.startswith(_TREE):
        return text.strip()
    # Tree lines are "<language> <form>", with no full stop except a `der.`-style marker.
    last = text.strip().splitlines()[-1].strip()
    is_sentence = last.endswith(".") and not re.search(r"(der|bor|inh)\.\??$", last)
    return last if is_sentence else ""


def tree_roots(text: str) -> list[str]:
    """The Proto- language lines of an etymology tree, oldest first, without `der.` markers."""
    if not text.startswith(_TREE):
        return []
    out = []
    for ln in text.splitlines()[1:]:
        ln = re.sub(r"(der|bor|inh)\.\??$", "", ln.strip()).strip()
        if ln.startswith("Proto-") and ln not in out:
            out.append(ln)
    return out


def _clean_part(arg: str) -> str:
    """`sam<id:self>` → `sam`."""
    return re.sub(r"<[^>]*>", "", arg).strip()


def _mark_affixes(name: str, parts: list[str]) -> list[str]:
    """Add the hyphen Wiktionary adds when it renders a bare affix.

    `{{prefix|de|er|scheinen}}` stores the prefix as "er"; looked up bare, it is the
    pronoun 'he'. prefix: the first part; suffix: the last; confix: both ends."""
    out = list(parts)
    if len(out) < 2:
        return out
    if name in ("prefix", "pre", "confix") and not out[0].endswith("-"):
        out[0] += "-"
    if name in ("suffix", "suf", "confix") and not out[-1].startswith("-"):
        out[-1] = "-" + out[-1]
    return out


def template_analyses(templates: list[dict]) -> list[list[str]]:
    """Every part list Wiktionary's templates give, in order, without duplicates."""
    out: list[list[str]] = []
    for t in templates:
        args = t.get("args", {})
        pos = [args[k] for k in sorted((k for k in args if k.isdigit()), key=int)]
        parts: list[str] = []
        if t.get("name") in _PART_TEMPLATES:
            parts = _mark_affixes(t["name"], [_clean_part(a) for a in pos[1:] if a])
        elif t.get("name") in ("ety", "etymon"):
            mode = None
            for a in pos[1:]:
                if a.startswith(":"):
                    mode = re.sub(r"<.*", "", a[1:])
                elif mode in _PART_MODES and ":" not in a.split("<")[0]:
                    parts.append(_clean_part(a))
        parts = [p for p in parts if p]
        if parts and parts not in out:
            out.append(parts)
    return out


def load_entries(dump: Path) -> dict[str, list[Entry]]:
    """Every entry of a kaikki dump, compacted, keyed by headword."""
    out: dict[str, list[Entry]] = {}
    with gzip.open(dump, "rt", encoding="utf-8") as f:
        for line in f:
            e = json.loads(line)
            senses = e.get("senses") or [{}]
            gloss = next((s["glosses"][0] for s in senses if s.get("glosses")), "")
            out.setdefault(e.get("word", ""), []).append(Entry(
                e.get("pos", ""), e.get("etymology_text") or "",
                tuple(tuple(a) for a in template_analyses(e.get("etymology_templates", []))),
                gloss))
    return out


_HE_ROOT_CATEGORY = re.compile(r"^Hebrew terms belonging to the root (\S+)$")
#: Deck words named as sharing a Hebrew word's root, at most.
MAX_ROOT_RELATIVES = 4


def _category_names(e: dict) -> list[str]:
    """Category names of an entry and of its senses."""
    cats = list(e.get("categories") or ())
    for s in e.get("senses") or ():
        cats += s.get("categories") or ()
    return [c if isinstance(c, str) else c.get("name", "") for c in cats]


def load_he_roots(dump: Path) -> dict[str, str]:
    """Headword → its root (unpointed, letters joined by maqaf), from Wiktionary's "Hebrew
    terms belonging to the root …" category on any entry of that spelling."""
    out: dict[str, str] = {}
    with gzip.open(dump, "rt", encoding="utf-8") as f:
        for line in f:
            e = json.loads(line)
            for name in _category_names(e):
                if m := _HE_ROOT_CATEGORY.match(name):
                    out.setdefault(he_norm(e.get("word", "")), "".join(
                        c for c in m.group(1) if c.isalpha() or c == "\u05be"))
    return out


_AR_ROOT_CATEGORY = re.compile(r"^Arabic terms belonging to the root (.+)$")
#: Arabic root letter → the hint scheme's Latin letter (hamza seats all ʔ).
_AR_ROOT_KEY = dict(zip("ءأإؤئآابتثجحخدذرزسشصضطظعغفقكلمنهويى", [
    "ʔ", "ʔ", "ʔ", "ʔ", "ʔ", "ʔ", "ʔ", "b", "t", "ṯ", "j", "ḥ", "ḵ", "d", "ḏ", "r", "z", "s",
    "š", "ṣ", "ḍ", "ṭ", "ẓ", "ʕ", "ḡ", "f", "q", "k", "l", "m", "n", "h", "w", "y", "y"]))


def load_ar_roots(dump: Path) -> dict[str, str]:
    """Headword → its root (letters joined by spaces), from Wiktionary's "Arabic terms
    belonging to the root …" category on any entry of that spelling."""
    out: dict[str, str] = {}
    with gzip.open(dump, "rt", encoding="utf-8") as f:
        for line in f:
            e = json.loads(line)
            for name in _category_names(e):
                if m := _AR_ROOT_CATEGORY.match(name):
                    out.setdefault(ar_norm(e.get("word", "")), m.group(1).strip())
    return out


def ar_root_latin(root: str) -> str:
    """Arabic root letters → the hint scheme, joined by hyphens: `ك ت ب` → `k-t-b`."""
    return "-".join(_AR_ROOT_KEY[c] for c in root if c in _AR_ROOT_KEY)


def add_roots(records: list[dict], roots: dict[str, str],
                 deck: list[tuple[str, str, str]]) -> None:
    """Give each record its `root` and up to `MAX_ROOT_RELATIVES` other deck words of the
    same root (`root_relatives`: word, hint, gloss), in deck order."""
    by_root: dict[str, list[tuple[str, str, str]]] = {}
    for row in deck:
        if root := roots.get(row[0]):
            by_root.setdefault(root, []).append(row)
    for rec in records:
        root = roots.get(rec["word"])
        rec["root"] = root
        rec["root_relatives"] = [
            {"word": w, "hint": h, "gloss": g}
            for w, h, g in by_root.get(root, []) if w != rec["word"]][:MAX_ROOT_RELATIVES]


#: One Latin key per Hebrew root letter, so no two roots read the same.
_HE_ROOT_KEY = dict(zip("אבגדהוזחטיכךלמםנןסעפףצץקרשת", [
    "ʾ", "v", "g", "d", "h", "w", "z", "ḥ", "ṭ", "y", "k", "k", "l", "m", "m", "n", "n",
    "s", "ʿ", "f", "f", "ts", "ts", "q", "r", "sh", "t"]))
#: Latin spellings the agents use for one root letter, folded to one class.
_LOOSE = {"kh": "k", "ḵ": "k", "q": "k", "ḥ": "k", "h": "k", "ṭ": "t", "ś": "s", "sh": "s",
          "š": "s", "b": "v", "w": "v", "p": "f", "ṣ": "s", "ts": "s", "'": "ʾ", "ʔ": "ʾ",
          "ʕ": "ʿ", "ṯ": "t", "th": "t", "ḏ": "d", "dh": "d", "ḍ": "d", "ẓ": "z", "ḡ": "g",
          "gh": "g", "x": "k"}
_ROOT_IN_LINE = re.compile(r"\broot ([^\s;,()‘-]+(?:-[^\s;,()‘-]+)+)")


def he_root_latin(root: str) -> str:
    """Hebrew root letters (joined by maqaf) → the one Latin spelling, e.g. `k-t-v`."""
    return "-".join(_HE_ROOT_KEY[c] for c in root if c in _HE_ROOT_KEY)


def _loose(latin: str) -> list[str]:
    return [_LOOSE.get(x, x) for x in latin.split("-")]


def fix_root(line: str, root: str | None, latin=None) -> tuple[str, bool]:
    """Respell the first `root x-y-z` of an etymology line from the root's letters, by
    `latin` (default `he_root_latin`). Returns the line and False when the line names
    other letters than the root has."""
    m = _ROOT_IN_LINE.search(line or "")
    if not m or not root:
        return line, True
    latin = (latin or he_root_latin)(root)
    if _loose(m.group(1)) != _loose(latin):
        return line, False
    # Wiktionary's letters lose the shin/sin dot: the line's own `s` marks a sin.
    latin = "-".join("ś" if k == "sh" and old in ("s", "ś") else k
                     for k, old in zip(latin.split("-"), m.group(1).split("-")))
    return line[:m.start(1)] + latin + line[m.end(1):], True


def unify_sin(rows: list[dict], roots: dict[str, str]) -> None:
    """Spell a root's ש as ś in every line once any line of that root spells it ś."""
    sin: dict[str, set[int]] = {}
    for d in rows:
        if (m := _ROOT_IN_LINE.search(d.get("ety") or "")) and (root := roots.get(d["word"])):
            sin.setdefault(root, set()).update(
                i for i, x in enumerate(m.group(1).split("-")) if x == "ś")
    for d in rows:
        m = _ROOT_IN_LINE.search(d.get("ety") or "")
        marks = sin.get(roots.get(d["word"], ""))
        if m and marks:
            parts = ["ś" if i in marks and x == "sh" else x
                     for i, x in enumerate(m.group(1).split("-"))]
            d["ety"] = d["ety"][:m.start(1)] + "-".join(parts) + d["ety"][m.end(1):]


def short_gloss(entries: list[Entry]) -> str:
    """First sense gloss of a word's first entry that has one, cut to GLOSS_CHARS."""
    g = next((e.gloss for e in entries if e.gloss), "")
    return g if len(g) <= GLOSS_CHARS else g[:GLOSS_CHARS].rstrip() + "…"


def _gloss(form: str, lex: dict[str, list[Entry]], deck: dict[str, str]) -> str:
    return deck.get(form) or short_gloss(lex.get(form, []))


def _analyses(form: str, lex: dict[str, list[Entry]]) -> list[tuple[str, ...]]:
    seen: list[tuple[str, ...]] = []
    for e in lex.get(form, []):
        for a in e.analyses:
            if a not in seen and form not in a:
                seen.append(a)
    return seen


def _part(form: str, lex: dict[str, list[Entry]], deck: dict[str, str], depth: int) -> dict:
    """One named part: its gloss, its prose, and (above depth 0) its own first analysis."""
    rec = {"form": form, "gloss": _gloss(form, lex, deck)}
    if depth > 0:
        texts = _texts(form, lex)
        rec["ety"] = texts[:1]
        found = _analyses(form, lex)
        rec["parts"] = [_part(p, lex, deck, depth - 1) for p in found[0]] if found else []
    return rec


def _texts(word: str, lex: dict[str, list[Entry]]) -> list[str]:
    out: list[str] = []
    for e in lex.get(word, []):
        p = prose(e.text)
        p = p if len(p) <= PROSE_CHARS else p[:PROSE_CHARS].rstrip() + "…"
        if p and p not in out:
            out.append(p)
    return out


def evidence(rows: list[tuple[str, str, str]], lex: dict[str, list[Entry]],
             deck: dict[str, str]) -> list[dict]:
    """LLM input per (word, hint, gloss): Wiktionary prose, Proto- roots, and parts.

    Parts come from the first analysis Wiktionary gives (alternatives listed under
    `alt`), followed one more level. `deck` maps a deck word to its deck gloss, which
    wins over Wiktionary's first sense.
    """
    out = []
    for word, hint, gloss in rows:
        entries = lex.get(word, [])
        roots: list[str] = []
        for e in entries:
            roots += [r for r in tree_roots(e.text) if r not in roots]
        found = _analyses(word, lex)
        rec = {"word": word, "hint": hint, "gloss": gloss, "ety": _texts(word, lex),
               "roots": roots,
               "parts": [_part(p, lex, deck, 1) for p in found[0]] if found else []}
        if len(found) > 1:
            rec["alt"] = [list(a) for a in found[1:]]
        out.append(rec)
    return out


def add_infinitives(lex: dict[str, list[Entry]], rows: list[tuple[str, str, str]]) -> None:
    """Index the verb entries of a Swahili stem under the infinitive that the deck teaches
    (`v. -soma`: kusoma). An entry with no etymology gets its gloss when that names the base
    ("Causative form of -ongoa: to lead")."""
    for word, hint, _ in rows:
        if m := re.match(r"v\. -([\w']+)", hint or ""):
            verbs = [e for e in lex.get(m[1], []) if e.pos == "verb"]
            if verbs:
                lex[word] = [e if e.text or " form of " not in e.gloss else replace(e, text=e.gloss)
                             for e in verbs]


def add_bases(records: list[dict], lex: dict[str, list[Entry]], deck: dict[str, str],
              roots: Callable[[str], list[str]]) -> None:
    """Give each record with no evidence the longest known word it can be built on, as `base`.
    `roots`: word → the words left when its affixes are removed."""
    for rec in records:
        if rec["ety"] or rec["parts"]:
            continue
        found = [r for r in roots(rec["word"]) if r != rec["word"] and (r in deck or r in lex)]
        if found:
            base = max(found, key=len)
            rec["base"] = {"form": base, "gloss": _gloss(base, lex, deck)}


# --- committed rows ----------------------------------------------------------------

def check_row(d: dict) -> None:
    """Raise ValueError when an etymology row breaks the file's contract."""
    w = d.get("word")
    if d.get("kind") not in KINDS:
        raise ValueError(f"unknown kind {d.get('kind')!r}: {w}")
    if d["kind"] == "none":
        if d.get("ety") is not None:
            raise ValueError(f"kind none must have ety null: {w}")
        return
    if not d.get("ety"):
        raise ValueError(f"no ety text for kind {d['kind']}: {w}")
    if len(d["ety"]) > MAX_LEN:
        raise ValueError(f"ety too long ({len(d['ety'])} > {MAX_LEN}): {w}")
    if d.get("src") not in SOURCES:
        raise ValueError(f"unknown src {d.get('src')!r}: {w}")


def read_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return [json.loads(ln) for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]


def merge_rows(committed: Path, chunk_dir: Path, words: list[str]) -> list[dict]:
    """Committed rows, then chunk outputs oldest file first (newest wins per word),
    validated and in deck order. Words no longer in the deck are dropped."""
    by_word = {d["word"]: d for d in read_jsonl(committed)}
    files = sorted(chunk_dir.glob("chunk_*.out.jsonl"),
                   key=lambda p: (p.stat().st_mtime, p.name)) if chunk_dir.exists() else []
    for f in files:
        for d in read_jsonl(f):
            by_word[d["word"]] = d
    rows = [by_word[w] for w in words if w in by_word]
    for d in rows:
        check_row(d)
    return rows


def write_rows(path: Path, rows: list[dict]) -> None:
    keys = ("word", "kind", "ety", "src")
    path.write_text("".join(json.dumps({k: d.get(k) for k in keys}, ensure_ascii=False) + "\n"
                            for d in rows), encoding="utf-8")


def load_etymology(path: Path, words: list[str], cognates: list[str | None]) -> list[str | None]:
    """Etymology line per deck word, in deck order; None for a cognate or kind `none`.

    Every non-cognate word needs a row; a cognate must have none (the English word
    already explains it)."""
    rows = {d["word"]: d for d in read_jsonl(path)}
    for d in rows.values():
        check_row(d)
    is_cog = dict(zip(words, (c is not None for c in cognates)))
    if bad := [w for w in rows if is_cog.get(w)]:
        raise ValueError(f"{len(bad)} etymology rows for cognate words: {bad[:10]}")
    if missing := [w for w in words if not is_cog[w] and w not in rows]:
        raise ValueError(f"{len(missing)} non-cognate words have no etymology row: {missing[:10]}")
    return [None if is_cog[w] else rows[w]["ety"] for w in words]
