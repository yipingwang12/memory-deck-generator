"""Chinese vocab deck — frequency-ranked expansion of the hand-authored matching deck.

Pipeline (see docs/design/vocab-pipeline.md):
  seed (existing 267, frozen)  +  wordfreq top-N  ⋈  CC-CEDICT  →  router  →  curated rows.

The *router* is deterministic: it splits candidates into `clean` (single reading, few
senses — CC-CEDICT's first gloss is trustworthy) and `needs_llm` (polyphone, multi-sense,
or function-word — where first-sense is unreliable, per the prototype: 被→"quilt", 更→gēng).
Only `needs_llm` rows go to the audited LLM adjudication in ``vocab_llm`` — everything here
runs offline with no API key.

The deck stays ``source: manual`` (protected from the full-export clear and the orchestrator
sync); this module is a deliberate curation tool, not a ``deck-export`` builder.

CC-CEDICT is CC-BY-SA 4.0 — attribution + share-alike required on the artifact.
"""
from __future__ import annotations

import json
import re
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path

from wordfreq import top_n_list

_ROOT = Path(__file__).resolve().parents[2]
CEDICT_CACHE = _ROOT / "cache" / "cedict_ts.u8"
CEDICT_URL = "https://www.mdbg.net/chinese/export/cedict/cedict_1_0_ts_utf-8_mdbg.txt.gz"
CEDICT_LICENSE = "CC-BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)"

# --- pinyin: CC-CEDICT numbered tones -> diacritics -----------------------------
_VOWELS = {"a": "āáǎà", "e": "ēéěè", "i": "īíǐì", "o": "ōóǒò", "u": "ūúǔù", "ü": "ǖǘǚǜ"}


def _tone_syllable(syl: str) -> str:
    m = re.match(r"^([a-zü:]+?)([1-5])$", syl.lower().replace("u:", "ü"))
    if not m:
        return syl
    body, tone = m.group(1), int(m.group(2))
    if tone == 5:
        return body
    if "a" in body:
        i = body.index("a")
    elif "e" in body:
        i = body.index("e")
    elif "ou" in body:
        i = body.index("o")
    else:
        vs = [j for j, c in enumerate(body) if c in "aeiouü"]
        if not vs:
            return body
        i = vs[-1]
    return body[:i] + _VOWELS[body[i]][tone - 1] + body[i + 1:]


def pinyin_marks(numbered: str) -> str:
    """`ni3 hao3` -> `nǐ hǎo`."""
    return " ".join(_tone_syllable(s) for s in numbered.split())


# --- CC-CEDICT ------------------------------------------------------------------
_LINE = re.compile(r"^(\S+) (\S+) \[([^\]]*)\] /(.*)/\s*$")


def fetch_cedict(dest: Path = CEDICT_CACHE) -> Path:
    """Download + gunzip CC-CEDICT into the cache if absent. Returns the cache path."""
    if dest.exists():
        return dest
    import gzip

    dest.parent.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(CEDICT_URL) as r:  # noqa: S310 — fixed trusted host
        data = gzip.decompress(r.read())
    dest.write_bytes(data)
    return dest


def load_cedict(path: Path = CEDICT_CACHE) -> dict[str, list[tuple[str, list[str]]]]:
    """simplified hanzi -> [(numbered_pinyin, [glosses]), ...] (one entry per reading)."""
    out: dict[str, list[tuple[str, list[str]]]] = {}
    for ln in path.read_text(encoding="utf-8").splitlines():
        if ln.startswith("#"):
            continue
        m = _LINE.match(ln)
        if not m:
            continue
        simp, pin, glosses = m.group(2), m.group(3), [g for g in m.group(4).split("/") if g]
        out.setdefault(simp, []).append((pin, glosses))
    return out


# --- rows -----------------------------------------------------------------------
@dataclass
class Reading:
    pinyin_numbered: str
    pinyin: str
    glosses: list[str]


@dataclass
class Candidate:
    hanzi: str
    freq_rank: int
    readings: list[Reading]
    polyphone: bool
    multisense: bool
    functional: bool

    @property
    def needs_llm(self) -> bool:
        return self.polyphone or self.multisense or self.functional


@dataclass
class CuratedRow:
    """One deck row: an FSRS-keyed word with its display hint, gloss and provenance.

    The hint is the line below the word: pinyin for Chinese, article + plural or
    aspect partner for German and Polish.
    """
    word: str
    hint: str
    gloss: str
    source: str  # "seed" | "cedict-first" | "kaikki-first" | "kaikki-unreviewed" | "llm"


# Function/grammatical gloss signals — CC-CEDICT's first sense is unreliable for these
# (the raw-join failures: 被 "quilt", 把 "to hold", 吗 "what?").
_FUNCTION_SIGNALS = (
    "particle", "classifier", "measure word", "used ", "prefix", "suffix",
    "auxiliary", "preposition", "conjunction", "pronoun", "grammatical",
    "(coll.)", "interjection",
)


def _looks_functional(glosses: list[str]) -> bool:
    joined = " ".join(glosses).lower()
    return any(sig in joined for sig in _FUNCTION_SIGNALS)


def _is_han(w: str) -> bool:
    return bool(w) and all("一" <= c <= "鿿" for c in w)


def load_seed(deck_path: Path) -> list[CuratedRow]:
    """Existing deck's rows, frozen verbatim (hanzi byte-identical → FSRS keys survive)."""
    d = json.loads(deck_path.read_text(encoding="utf-8"))
    return [
        CuratedRow(h, p, g, "seed")
        for h, p, g in zip(d["items"], d.get("pinyin") or d["hints"], d["labels"])
    ]


def _candidate(w: str, rank: int, cedict: dict[str, list[tuple[str, list[str]]]]) -> Candidate:
    """One routed candidate from the CC-CEDICT entries of `w`."""
    readings = [Reading(p, pinyin_marks(p), gl) for p, gl in cedict[w]]
    all_glosses = [g for r in readings for g in r.glosses]
    return Candidate(
        hanzi=w,
        freq_rank=rank,
        readings=readings,
        polyphone=len({r.pinyin_numbered for r in readings}) > 1,
        multisense=len(all_glosses) > 3,
        functional=_looks_functional(all_glosses),
    )


def rank_candidates(
    cedict: dict[str, list[tuple[str, list[str]]]],
    exclude: set[str],
    target_n: int,
) -> list[Candidate]:
    """wordfreq-ranked hanzi words in CC-CEDICT, minus `exclude`, capped at `target_n`."""
    out: list[Candidate] = []
    for rank, w in enumerate(top_n_list("zh", max(target_n * 3, 10000))):
        if w in exclude or not _is_han(w) or w not in cedict:
            continue
        out.append(_candidate(w, rank, cedict))
        if len(out) >= target_n:
            break
    return out


# --- word lists (HSK) -----------------------------------------------------------
UNRANKED = 10**7  # rank of a word that is not in the wordfreq list; sorts after all others
RANK_DEPTH = 300_000  # wordfreq list depth used to rank list words


def wordfreq_ranks(n: int = RANK_DEPTH) -> dict[str, int]:
    """Word -> 0-based wordfreq rank, for the top `n` Chinese words."""
    return {w: i for i, w in enumerate(top_n_list("zh", n))}


def load_word_list(path: Path) -> dict[str, int]:
    """A `word<TAB>level` list -> {word: level}. Lines that start with `#` and the
    `word` header line are not words."""
    out: dict[str, int] = {}
    for ln in path.read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#") or ln.startswith("word\t"):
            continue
        w, level = ln.split("\t")
        out.setdefault(w, int(level))
    return out


@dataclass
class ListSelection:
    """List words selected for the deck, and selected words that CC-CEDICT does not have."""
    candidates: list[Candidate]
    not_in_cedict: list[str]


def list_candidates(
    cedict: dict[str, list[tuple[str, list[str]]]],
    levels: dict[str, int],
    exclude: set[str],
    ranks: dict[str, int],
    max_rank: int,
    all_levels_upto: int,
) -> ListSelection:
    """List words not in `exclude` that rank inside `max_rank`, or whose level is at most
    `all_levels_upto` at any rank. Sorted by wordfreq rank (unranked words last)."""
    picked, missing = [], []
    for w, level in levels.items():
        rank = ranks.get(w, UNRANKED)
        if w in exclude or not _is_han(w) or (rank >= max_rank and level > all_levels_upto):
            continue
        if w not in cedict:
            missing.append(w)
            continue
        picked.append(_candidate(w, rank, cedict))
    picked.sort(key=lambda c: (c.freq_rank, c.hanzi))
    return ListSelection(picked, sorted(missing))


def merge_list_rows(
    existing: list[dict],
    candidates: list[Candidate],
    adjudicated: dict[str, dict],
    ranks: dict[str, int],
) -> tuple[list[dict], list[dict]]:
    """Insert list words into the committed rows in wordfreq-rank order.

    Existing rows are kept byte for byte and keep their relative order. A candidate with
    an adjudication takes it (a `drop` leaves it out); a clean candidate without one takes
    CC-CEDICT's first sense. Returns (all rows, audit rows for the new words).
    A needs-LLM candidate without an adjudication is an error: its first sense is not
    reliable."""
    unjudged = [c.hanzi for c in candidates if c.needs_llm and c.hanzi not in adjudicated]
    if unjudged:
        raise ValueError(f"{len(unjudged)} needs-LLM words have no adjudication: {unjudged[:10]}")
    new, audit = [], []
    for c in candidates:
        a = adjudicated.get(c.hanzi)
        if a is not None:
            audit.append(a)
            if a["decision"] == "drop":
                continue
            row = {"hanzi": c.hanzi, "pinyin": a["pinyin"], "gloss": a["gloss"], "source": "llm"}
        else:
            r = clean_row(c)
            row = {"hanzi": c.hanzi, "pinyin": r.hint, "gloss": r.gloss, "source": r.source}
        new.append((c.freq_rank, 1, row))
    old = [(ranks.get(d["hanzi"], UNRANKED), 0, d) for d in existing]
    merged = sorted(old + new, key=lambda t: (t[0], t[1]))  # stable: equal keys keep order
    return [d for _, _, d in merged], audit


def clean_row(c: Candidate) -> CuratedRow:
    """First-sense row for a `clean` candidate (single reading, ≤3 glosses). Not for needs_llm."""
    r = c.readings[0]
    gloss = re.sub(r"\s*\([^)]*\)", "", r.glosses[0]).split(";")[0].strip()
    return CuratedRow(c.hanzi, r.pinyin, gloss, "cedict-first")


def llm_batch_records(candidates: list[Candidate]) -> list[dict]:
    """Input records for the audited LLM pass — all senses, so it picks the frequent one."""
    return [
        {
            "hanzi": c.hanzi,
            "freq_rank": c.freq_rank,
            "readings": [
                {"pinyin": r.pinyin, "glosses": r.glosses} for r in c.readings
            ],
        }
        for c in candidates
        if c.needs_llm
    ]


FREQ_BAND_SIZE = 30  # mirrors memory-quiz-app matching.FREQ_BAND_SIZE (band-scoped uniqueness)


def load_curated(path: Path) -> list[CuratedRow]:
    """Committed curated rows — the deterministic `build` source of truth.

    Chinese rows use the keys `hanzi`/`pinyin`; other languages use `word`/`hint`.
    """
    rows = []
    for ln in path.read_text(encoding="utf-8").splitlines():
        if ln.strip():
            d = json.loads(ln)
            word = d["word"] if "word" in d else d["hanzi"]
            hint = d["hint"] if "hint" in d else d["pinyin"]
            rows.append(CuratedRow(word, hint, d["gloss"], d.get("source", "curated")))
    return rows


def band_collisions(rows: list[CuratedRow], window: int = FREQ_BAND_SIZE) -> list[tuple]:
    """Same-gloss pairs within `window` positions — the ambiguous-round surface. Empty = ok."""
    out = []
    for i, r in enumerate(rows):
        g = r.gloss.strip().lower()
        for j in range(max(0, i - window + 1), i):
            if rows[j].gloss.strip().lower() == g:
                out.append((rows[j].word, r.word, r.gloss))
                break
    return out


# --- artifact assembly ----------------------------------------------------------
COGNATE_KINDS = ("inherited", "borrowed")


def _cognate_rows(path: Path) -> dict[str, dict]:
    """Verdict rows by word. A row has `kind` (German: inherited / borrowed / null) or a
    `cognate` bool (Polish, borrowings only); a cognate must name its English word."""
    out = {}
    for ln in path.read_text(encoding="utf-8").splitlines():
        if not ln.strip():
            continue
        d = json.loads(ln)
        if "kind" in d and d["kind"] not in (*COGNATE_KINDS, None):
            raise ValueError(f"unknown cognate kind {d['kind']!r}: {d['word']}")
        is_cognate = d["kind"] is not None if "kind" in d else bool(d["cognate"])
        if is_cognate and not d.get("english"):
            raise ValueError(f"cognate without its English word: {d['word']}")
        out[d["word"]] = {"english": d["english"] if is_cognate else None,
                          "kind": d.get("kind")}
    return out


def _aligned_rows(path: Path, words: list[str]) -> list[dict]:
    verdicts = _cognate_rows(path)
    missing = [w for w in words if w not in verdicts]
    if missing:
        raise ValueError(f"{len(missing)} deck words have no cognate verdict: {missing[:10]}")
    return [verdicts[w] for w in words]


def load_cognates(path: Path, words: list[str]) -> list[str | None]:
    """English cognate per deck word (the English word, or None), in deck order.

    Rows are matched by word, so the file survives the deck growing — but every deck
    word must have a verdict, and a cognate row must name its English word.
    Rules: `configs/vocab/<lang>_common.cognates.policy.md`.
    """
    return [r["english"] for r in _aligned_rows(path, words)]


def load_cognate_kinds(path: Path, words: list[str]) -> list[str | None] | None:
    """Cognate kind per deck word, or None for a file that does not tell kinds apart."""
    first = next((ln for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()), "")
    if not first or "kind" not in json.loads(first):
        return None
    return [r["kind"] for r in _aligned_rows(path, words)]


POS_VALUES = ("noun", "verb", "adjective", "adverb", "measure", "other")


def load_pos(path: Path, words: list[str]) -> list[str]:
    """Part of speech per deck word, in deck order (`{word, pos}` rows, LLM-written per
    `<lang>_common.annotations.policy.md`). Every deck word needs a known value."""
    by_word = {}
    for ln in path.read_text(encoding="utf-8").splitlines():
        if ln.strip():
            d = json.loads(ln)
            if d["pos"] not in POS_VALUES:
                raise ValueError(f"unknown part of speech {d['pos']!r}: {d['word']}")
            by_word[d["word"]] = d["pos"]
    missing = [w for w in words if w not in by_word]
    if missing:
        raise ValueError(f"{len(missing)} deck words have no part of speech: {missing[:10]}")
    return [by_word[w] for w in words]


def hsk_levels(path: Path, words: list[str]) -> list[int | None]:
    """HSK 3.0 level per deck word (7 = levels 7-9), None for a word not on the list."""
    levels = load_word_list(path)
    return [levels.get(w) for w in words]


def unihan_strokes(zip_path: Path) -> dict[str, int]:
    """Character → total strokes from Unihan's `kTotalStrokes`. When it gives two values,
    the first is the simplified (G-source) count, which is the one the deck shows."""
    import zipfile
    out = {}
    text = zipfile.ZipFile(zip_path).read("Unihan_IRGSources.txt").decode("utf-8")
    for ln in text.splitlines():
        if "\tkTotalStrokes\t" in ln:
            cp, _, value = ln.split("\t")
            out[chr(int(cp[2:], 16))] = int(value.split()[0])
    return out


def word_strokes(word: str, table: dict[str, int]) -> int:
    """Strokes in a word: the sum over its characters."""
    unknown = [c for c in word if c not in table]
    if unknown:
        raise ValueError(f"no stroke count for {''.join(unknown)} in {word}")
    return sum(table[c] for c in word)


def write_strokes(path: Path, words: list[str], table: dict[str, int]) -> None:
    """Commit per-word stroke counts, so `build` runs without the Unihan download."""
    lines = ["# word<TAB>strokes — summed Unihan kTotalStrokes (Unicode License v3,"
             " https://www.unicode.org/license.txt). Regenerate: deck-vocab --strokes"]
    lines += [f"{w}\t{word_strokes(w, table)}" for w in words]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def load_strokes(path: Path, words: list[str]) -> list[int]:
    """Stroke count per deck word, in deck order."""
    counts = {}
    for ln in path.read_text(encoding="utf-8").splitlines():
        if ln.strip() and not ln.startswith("#"):
            w, n = ln.split("\t")
            counts[w] = int(n)
    missing = [w for w in words if w not in counts]
    if missing:
        raise ValueError(f"{len(missing)} deck words have no stroke count: {missing[:10]}")
    return [counts[w] for w in words]


# The first part of a semantic code. `func` holds the function words (prepositions, pronouns …).
_SEMANTIC_GROUP = r"(?:noun|verb|adj|adv|func)"
_CLASS_HEADING = re.compile(rf"^### ({_SEMANTIC_GROUP}\.\w+) — (.+)$")
_SUBCLASS_LINE = re.compile(rf"^- `({_SEMANTIC_GROUP}\.\w+\.\w+)`(?: — (.+))?$")


def semantic_labels(policy_path: Path) -> dict[str, str]:
    """Code → label from `semantic_classes.policy.md`: a class's heading text, a
    subclass's example list. The policy file is the one list of allowed codes."""
    labels = {}
    for ln in policy_path.read_text(encoding="utf-8").splitlines():
        if m := _CLASS_HEADING.match(ln):
            labels[m[1]] = m[2].strip()
        elif m := _SUBCLASS_LINE.match(ln):
            labels[m[1]] = (m[2] or "").strip()
    return labels


def load_semantic(path: Path, words: list[str], labels: dict[str, str]) -> list[str | None]:
    """Semantic class per deck word, in deck order. A word the file does
    not list, or lists as null, is None. An unknown code raises."""
    by_word = {}
    for ln in path.read_text(encoding="utf-8").splitlines():
        if ln.strip():
            d = json.loads(ln)
            code = d["sem"]
            # A subclass has three parts; a bare class (`noun.body`) is a label, not a code.
            if code is not None and (code.count(".") != 2 or code not in labels):
                raise ValueError(f"unknown semantic class {code!r}: {d['word']}")
            by_word[d["word"]] = code
    return [by_word.get(w) for w in words]


def used_semantic_labels(codes: list[str | None], labels: dict[str, str]) -> dict[str, str]:
    """Labels of the codes a deck uses, and of their classes — what the quiz needs to
    name its filter options, without the codes no word of this deck carries."""
    used = {c for c in codes if c}
    used |= {c.rsplit(".", 1)[0] for c in used}
    return {c: labels[c] for c in sorted(used)}


def assemble_artifact(
    rows: list[CuratedRow], cfg: dict, config_path: str, config_hash: str,
    cognates: list[str | None] | None = None,
    cognate_kinds: list[str | None] | None = None,
    extras: dict[str, list] | None = None,
) -> dict:
    """The exact envelope the quiz `deck_loader` reads for a vocab/matching deck.

    Keeps `source: manual`. The config can pin `config_path` (the quiz session key) and
    `license`, so a rebuild keeps the identity of the shipped artifact. Chinese keeps the
    hint array under `pinyin`; other languages put it under `hints`.

    Other languages also split identity from display: the quiz keys a card on its item
    string alone, so German "ich" (I) and Polish "ich" (their) would be one card. Their
    `items` are `<artifact stem>|<word>` and `words` is what the board shows. Chinese
    items stay the bare hanzi, which is what its review history is keyed on.
    """
    lang = cfg.get("lang", "zh")
    hint_key = "pinyin" if lang == "zh" else "hints"
    art = {
        "order": cfg.get("order", 300),
        "name": cfg["deck_name"],
        "deck_type": "vocab",
        "mode": "matching",
        "title": cfg.get("title", cfg["deck_name"]),
        "group": cfg.get("group", "Vocabulary"),
        "items": [r.word for r in rows],
        hint_key: [r.hint for r in rows],
        "labels": [r.gloss for r in rows],
        "poem_title": None,
        "config_path": cfg.get("config_path", config_path),
        "config_hash": config_hash,
        "source": "manual",
        "license": cfg.get("license", CEDICT_LICENSE),
    }
    if lang != "zh":
        stem = Path(cfg["artifact"]).stem
        art["items"] = [f"{stem}|{r.word}" for r in rows]
        art["words"] = [r.word for r in rows]
        art["lang"] = lang
    if cognates is not None:
        # Parallel to `items`: the English word a borrowing shares, or None. Display only —
        # the quiz word table filters on it; no card identity depends on it.
        art["cognates"] = cognates
    if cognate_kinds is not None:
        # German: inherited vs borrowed, parallel to `cognates`. Polish has none (borrowings only).
        art["cognate_kinds"] = cognate_kinds
    for key, values in (extras or {}).items():
        # Further display-only arrays parallel to `items` (pos, hsk, strokes, semantic).
        assert len(values) == len(rows), f"{key}: {len(values)} values for {len(rows)} words"
        art[key] = values
    return art
