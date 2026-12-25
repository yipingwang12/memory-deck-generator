"""Verb patterns: the base, the affixes and the function of each verb in a vocab deck.

This is the general form of `vocab_families` (Polish). It has no fixed set of roles: each
language's names file (`*.verb_patterns.yaml`) lists its affixes, and optionally its roles and
kinds. The rows file (`*.verb_patterns.jsonl`) has one row per verb. The rules are in
`<lang>_common.verb_patterns.policy.md`. The output has the field names that the quiz's word
table reads for Polish, plus `verb_labels`. The data is display only: no card identity and no
`config_hash` depends on it.
"""

from __future__ import annotations

import json
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

import yaml


@dataclass(frozen=True)
class Names:
    """The names file: the filter labels, and name → gloss for each table."""
    labels: dict[str, str]
    affixes: dict[str, str]
    roles: dict[str, str]
    kinds: dict[str, str]
    families: dict[str, str]
    forms: dict[str, list[str]]  # affix → its spellings in the filter, when the file fixes them


def load_names(path: Path) -> Names:
    """Read the names file. `roles` and `kinds` are optional."""
    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    tables = {key: {str(name): (d or {}).get("gloss", "") for name, d in (raw.get(key) or {}).items()}
              for key in ("affixes", "roles", "kinds", "families")}
    forms = {str(name): d["forms"] for name, d in raw["affixes"].items() if (d or {}).get("forms")}
    return Names(raw["labels"], **tables, forms=forms)


def parts(base: str, affixes: list) -> str:
    """The verb from left to right: `ji- + tegemea + -sha`. `…` marks the place of the base in
    a two-part affix. An affix with no hyphen is a stem form and follows the base: `s-l-m · II`.
    An empty spelling (a bare root) adds nothing."""
    pieces = [piece for spelling, _ in affixes for piece in spelling.split("…") if piece]
    before = [p for p in pieces if p.endswith("-")]
    after = [p for p in pieces if p.startswith("-")]
    forms = [p for p in pieces if p not in before and p not in after]
    return " · ".join([" + ".join([*before, base, *after]), *forms])


def _check(row: dict, names: Names) -> None:
    """Raise if a row uses a name that the names file does not have."""
    word = row["word"]
    if not row["base"]:
        raise ValueError(f"no base: {word}")
    if bad := [name for _, name in row["affixes"] if name not in names.affixes]:
        raise ValueError(f"unknown affix {bad}: {word}")
    for field, known in (("role", names.roles), ("kind", names.kinds)):
        if row.get(field) is not None and row[field] not in known:
            raise ValueError(f"unknown {field} {row[field]!r}: {word}")


def _read_rows(path: Path, names: Names, words: list[str]) -> list[dict]:
    """The checked rows. A stale, repeated or bad row raises, and so does a base that two or
    more verbs share when the names file has no gloss for it."""
    rows = [json.loads(ln) for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    for row in rows:
        _check(row, names)
    seen = Counter(r["word"] for r in rows)
    if twice := [w for w, n in seen.items() if n > 1]:
        raise ValueError(f"listed twice: {twice}")
    if stale := sorted(seen.keys() - set(words)):
        raise ValueError(f"not in the deck: {stale}")
    shared = Counter(r["base"] for r in rows)
    if unnamed := sorted(b for b, n in shared.items() if n > 1 and b not in names.families):
        raise ValueError(f"no gloss for a shared base: {unnamed}")
    return rows


def _display(row: dict, shared: Counter) -> dict:
    """The entry that the quiz shows and filters on."""
    return {"family": row["base"] if shared[row["base"]] > 1 else None,
            "prefixes": [name for _, name in row["affixes"]],
            "parts": parts(row["base"], row["affixes"]),
            "role": row.get("role"), "kind": row.get("kind"), "clear": row["clear"]}


def load_patterns(path: Path, names: Names, words: list[str]) -> list[dict | None]:
    """One entry per deck word, in deck order; None for a word with no row."""
    rows = _read_rows(path, names, words)
    shared = Counter(r["base"] for r in rows)
    by_word = {r["word"]: _display(r, shared) for r in rows}
    return [by_word.get(w) for w in words]


def _spellings(rows: list[dict], names: Names) -> dict[str, dict]:
    """Each affix in use → its gloss and its spellings: those of the names file, or else those
    of the rows, most frequent first."""
    counts: dict[str, Counter] = {}
    for row in rows:
        for spelling, name in row["affixes"]:
            counts.setdefault(name, Counter())[spelling] += 1
    return {name: {"forms": names.forms.get(name) or [s for s, _ in counts[name].most_common()],
                   "gloss": gloss}
            for name, gloss in names.affixes.items() if name in counts}


def artifact_fields(path: Path, names: Names, words: list[str]) -> dict:
    """All verb fields of the artifact, with only the names that the deck uses."""
    rows = _read_rows(path, names, words)
    entries = load_patterns(path, names, words)
    used = {key: {e[key] for e in entries if e} for key in ("family", "role", "kind")}
    return {"verb_family": entries,
            "verb_families": {f: g for f, g in names.families.items() if f in used["family"]},
            "verb_prefixes": _spellings(rows, names),
            "verb_labels": {**names.labels,
                            "roles": {r: g for r, g in names.roles.items() if r in used["role"]},
                            "kinds": {k: g for k, g in names.kinds.items() if k in used["kind"]}}}
