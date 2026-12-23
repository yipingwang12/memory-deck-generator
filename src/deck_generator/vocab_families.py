"""Verb families: the prefixes and the base verb of each verb in a vocab deck.

Two committed files feed the quiz's word table. The rows file (`*.verb_families.jsonl`) has
one row per verb. The names file (`*.verb_families.yaml`) has the meaning of each prefix and
family. The rules are in `polish_common.verb_families.policy.md`. The data is display only:
no card identity and no `config_hash` depends on it.
"""

from __future__ import annotations

import json
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

import yaml

ROLES = ("aspect", "meaning")


@dataclass(frozen=True)
class Names:
    """The names file, with the lookups that the rows need."""
    prefixes: dict[str, dict]      # main spelling → {forms, gloss}
    families: dict[str, str]       # family name → gloss
    prefix_of: dict[str, str]      # each spelling → main spelling
    family_of: dict[str, str]      # each base verb → family name


def _invert(groups: dict[str, list[str]], what: str) -> dict[str, str]:
    """Member → group. A member of two groups raises."""
    out: dict[str, str] = {}
    for group, members in groups.items():
        for m in members:
            if m in out:
                raise ValueError(f"{m!r} is in two {what}: {out[m]!r} and {group!r}")
            out[m] = group
    return out


def load_names(path: Path) -> Names:
    """Read the names file. A family name lists its base verbs: `dać / dawać`."""
    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    prefixes = {p: {"forms": d.get("forms", [p]), "gloss": d.get("gloss", "")}
                for p, d in (raw["prefixes"] or {}).items()}
    families = {f: d.get("gloss", "") for f, d in (raw["families"] or {}).items()}
    return Names(prefixes, families,
                 _invert({p: d["forms"] for p, d in prefixes.items()}, "prefixes"),
                 _invert({f: f.split(" / ") for f in families}, "families"))


def _check(row: dict, names: Names) -> None:
    """Raise if a row breaks a rule of the policy file."""
    word = row["word"]
    if bad := [p for p in row["prefixes"] if p not in names.prefix_of]:
        raise ValueError(f"unknown prefix {bad}: {word}")
    if bool(row["base"]) == bool(row["source"]):
        raise ValueError(f"needs a base or a source, not both: {word}")
    if row["role"] not in (ROLES if row["prefixes"] else (None,)):
        raise ValueError(f"wrong role {row['role']!r}: {word}")


def _display(row: dict, names: Names) -> dict:
    """The entry the quiz shows and filters on."""
    return {"family": names.family_of.get(row["base"]),
            "prefixes": [names.prefix_of[p] for p in row["prefixes"]],
            "parts": " + ".join([*row["prefixes"], row["base"] or row["source"]]),
            "role": row["role"], "clear": row["clear"]}


def load_families(path: Path, names: Names, words: list[str]) -> list[dict | None]:
    """One entry per deck word, in deck order; None for a word with no row. A bad row raises,
    and so does a base that two or more verbs share when no family names it."""
    rows = [json.loads(ln) for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    for row in rows:
        _check(row, names)
    seen = Counter(r["word"] for r in rows)
    if twice := [w for w, n in seen.items() if n > 1]:
        raise ValueError(f"listed twice: {twice}")
    if stale := sorted(seen.keys() - set(words)):
        raise ValueError(f"not in the deck: {stale}")
    shared = Counter(r["base"] for r in rows if r["base"])
    if unnamed := sorted(b for b, n in shared.items() if n > 1 and b not in names.family_of):
        raise ValueError(f"no family for a shared base: {unnamed}")
    by_word = {r["word"]: _display(r, names) for r in rows}
    return [by_word.get(w) for w in words]


def used_names(entries: list[dict | None], names: Names) -> dict[str, dict]:
    """The artifact's name tables: only the families and prefixes that the deck uses."""
    families = {e["family"] for e in entries if e}
    prefixes = {p for e in entries if e for p in e["prefixes"]}
    return {"verb_families": {f: g for f, g in names.families.items() if f in families},
            "verb_prefixes": {p: d for p, d in names.prefixes.items() if p in prefixes}}
