"""``deck-vocab`` — preview / curate / merge / build a matching vocab deck.

The deck is a **curated** artifact (``source: manual``): heavy lifting is done offline and
committed as data, then ``build`` assembles the artifact deterministically (no network, no
API key). The config's ``lang`` picks the source: ``zh`` (default) = wordfreq × CC-CEDICT;
``de``/``pl``/``tr`` = wordfreq × Wiktionary (kaikki.org), with inflected forms summed per lemma.

- **tag-corpus** (``de``/``pl``/``tr``): lemmatise a corpus sample → the ``lemma_counts`` file
  that ranking reads (surface → lemma counts in context). Needs spaCy/Stanza; run once.
- **preview** (default): rank candidates, report the clean/needs-LLM split. No writes.
- **curate**: write the needs-LLM chunk files for the audited adjudication pass. The pass
  itself is external; for ``de``/``pl``/``tr`` it writes ``chunk_NN.out.jsonl`` beside each chunk.
- **review-clean** (``de``/``pl``/``tr``): clean rows never reviewed → ``chunk_qa_NN.json``; the
  reviewer writes only changed rows to ``chunk_qa_NN.out.jsonl``.
- **merge** (``de``/``pl``/``tr``): clean rows + adjudicated rows → the committed
  ``*.curated.jsonl`` + ``*.audit.jsonl``.

Where a word's state lives (``de``/``pl``/``tr``): the committed audit is the durable record of
every adjudication, and the gitignored chunk outputs add to it — a newer adjudication of a
word replaces an older one (see :func:`_adjudications`). A clean row nobody has reviewed
is written with source ``kaikki-unreviewed``, so ``review-clean`` still queues it after a
merge.
- **etymology** (``de``/``pl``/``tr``): evidence for each non-cognate word → chunk files for the
  LLM pass; ``--etymology-merge`` folds ``chunk_NN.out.jsonl`` into the committed
  ``etymology`` file. See ``vocab_etymology``.
- **build**: assemble the committed ``*.curated.jsonl`` into the deck artifact. Verifies
  band-scoped gloss uniqueness + no duplicate words first.

See docs/design/vocab-pipeline.md.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Callable
from pathlib import Path

import yaml

from .deck_export import DEFAULT_DECKS_DIR, config_hash
from wordfreq import top_n_list, word_frequency

from . import vocab, vocab_etymology, vocab_families, vocab_ipa, vocab_ipa_rules, vocab_kaikki, vocab_lemmas
from . import vocab_arabic, vocab_swahili, vocab_verb_patterns

_DEFAULT_ARTIFACT = "vocab_chinese_common.json"


def _load_cfg(path: Path) -> tuple[dict, Path, Path]:
    cfg = yaml.safe_load(path.read_text(encoding="utf-8"))
    curated = path.parent / cfg["curated"]
    return cfg, curated, path


def _preview(cfg: dict, seed_deck: Path) -> None:
    vocab.fetch_cedict()
    cedict = vocab.load_cedict()
    exclude = {r.word for r in vocab.load_seed(seed_deck)} if seed_deck.exists() else set()
    cands = vocab.rank_candidates(cedict, exclude=exclude, target_n=cfg["target_n"])
    n_llm = sum(c.needs_llm for c in cands)
    print(f"CC-CEDICT entries : {len(cedict):,}")
    print(f"seed excluded     : {len(exclude)}")
    print(f"candidates        : {len(cands)} (target {cfg['target_n']})")
    print(f"  clean (no LLM)  : {len(cands) - n_llm} ({100*(len(cands)-n_llm)//max(len(cands),1)}%)")
    print(f"  needs LLM       : {n_llm} (polyphone ∪ multi-sense ∪ function-word)")


def _curate(cfg: dict, seed_deck: Path, out_dir: Path, chunk: int) -> None:
    vocab.fetch_cedict()
    cedict = vocab.load_cedict()
    exclude = {r.word for r in vocab.load_seed(seed_deck)} if seed_deck.exists() else set()
    cands = vocab.rank_candidates(cedict, exclude=exclude, target_n=cfg["target_n"])
    batch = vocab.llm_batch_records(cands)
    out_dir.mkdir(parents=True, exist_ok=True)
    for i in range(0, len(batch), chunk):
        (out_dir / f"chunk_{i//chunk:02d}.json").write_text(
            json.dumps(batch[i:i + chunk], ensure_ascii=False, indent=1), encoding="utf-8")
    n = -(-len(batch) // chunk)
    print(f"wrote {n} chunk files ({len(batch)} needs-LLM words) to {out_dir}")
    print("→ run the audited adjudication pass (per-word sense/reading/gloss + reason) over")
    print(f"  these chunks and write {cfg['curated']} + {cfg['audit']}, then `deck-vocab build`.")


# --- zh: words from a level list (HSK) ------------------------------------------
def _list_selection(cfg: dict, config_path: Path) -> vocab.ListSelection:
    """The config's `include` list words that the committed curated rows do not have yet."""
    inc = cfg["include"]
    vocab.fetch_cedict()
    have = {r.word for r in vocab.load_curated(config_path.parent / cfg["curated"])}
    return vocab.list_candidates(
        vocab.load_cedict(), vocab.load_word_list(config_path.parent / inc["list"]),
        exclude=have, ranks=vocab.wordfreq_ranks(), max_rank=inc["max_rank"],
        all_levels_upto=inc["all_levels_upto"])


def _zh_adjudications(cfg: dict, config_path: Path, chunk_dir: Path) -> dict[str, dict]:
    """hanzi -> adjudication: the committed audit first, then chunk outputs oldest file
    first, so the newest adjudication of a word wins."""
    audit = _audit_path(cfg, config_path)
    rows = vocab_kaikki.read_jsonl(audit) if audit.exists() else []
    files = sorted(chunk_dir.glob("chunk_*.out.jsonl"), key=lambda p: (p.stat().st_mtime, p.name)) \
        if chunk_dir.exists() else []
    for f in files:
        rows += vocab_kaikki.read_jsonl(f)
    return {d["hanzi"]: d for d in rows}


def _zh_list_preview(cfg: dict, config_path: Path) -> None:
    sel = _list_selection(cfg, config_path)
    n_llm = sum(c.needs_llm for c in sel.candidates)
    print(f"{cfg['include']['name']} words to add : {len(sel.candidates)}")
    print(f"  clean (no LLM)  : {len(sel.candidates) - n_llm}")
    print(f"  needs LLM       : {n_llm}")
    print(f"  not in CC-CEDICT: {len(sel.not_in_cedict)} {sel.not_in_cedict[:20]}")


def _zh_list_curate(cfg: dict, config_path: Path, out_dir: Path, chunk: int) -> None:
    """Needs-LLM list words -> `chunk_list_NN.json`; clean rows -> `chunk_list_qa_NN.json`
    for review. A reviewer writes a row to the `.out.jsonl` beside each file only for a
    word it changes or drops."""
    sel = _list_selection(cfg, config_path)
    done = _zh_adjudications(cfg, config_path, out_dir)
    todo = [c for c in sel.candidates if c.hanzi not in done]
    llm = vocab.llm_batch_records(todo)
    qa = [{"hanzi": c.hanzi, "freq_rank": c.freq_rank, "pinyin": r.hint, "gloss": r.gloss,
           "glosses": c.readings[0].glosses}
          for c in todo if not c.needs_llm for r in [vocab.clean_row(c)]]
    n = _write_chunks(out_dir, "chunk_list_", llm, chunk)
    m = _write_chunks(out_dir, "chunk_list_qa_", qa, chunk)
    print(f"wrote {n} adjudication files ({len(llm)} words) and {m} review files "
          f"({len(qa)} clean rows) to {out_dir}")


def _zh_list_merge(cfg: dict, config_path: Path, chunk_dir: Path) -> None:
    """Committed rows + list words (adjudicated or clean) -> curated + audit JSONL."""
    sel = _list_selection(cfg, config_path)
    curated = config_path.parent / cfg["curated"]
    existing = vocab_kaikki.read_jsonl(curated)
    adjudicated = _zh_adjudications(cfg, config_path, chunk_dir)
    rows, new_audit = vocab.merge_list_rows(existing, sel.candidates, adjudicated,
                                            vocab.wordfreq_ranks())
    audit_path = _audit_path(cfg, config_path)
    audit = vocab_kaikki.read_jsonl(audit_path) if audit_path.exists() else []
    known = {d["hanzi"] for d in audit}
    audit += [d for d in new_audit if d["hanzi"] not in known]
    vocab_kaikki.write_jsonl(curated, rows)
    vocab_kaikki.write_jsonl(audit_path, audit)
    dropped = sum(d["decision"] == "drop" for d in new_audit)
    print(f"merged {len(rows) - len(existing)} list words ({len(new_audit)} adjudicated, "
          f"{dropped} dropped) → {curated} ({len(rows)} rows)")


def _count_corpus(cfg: dict) -> None:
    """Count the config's corpora into its ``frequencies`` file (Swahili: no wordfreq list)."""
    freqs = vocab_swahili.count_corpora(cfg["corpora"])
    vocab_swahili.write_frequencies(Path(cfg["frequencies"]), freqs, cfg["surface_n"])
    print(f"wrote {cfg['frequencies']} ({min(len(freqs), cfg['surface_n']):,} of {len(freqs):,} words)")


def _tag_corpus(cfg: dict) -> None:
    """Lemmatise the config's corpus sample and write its ``lemma_counts`` file."""
    lc = cfg["lemma_corpus"]
    model_dir = Path(lc["model_dir"]) if lc.get("model_dir") else None
    counts = vocab_lemmas.tag_corpus(cfg["lang"], Path(lc["sentences"]), lc["sample"],
                                     lc.get("skip_chars", ""), model_dir)
    vocab_lemmas.write_counts(Path(cfg["lemma_counts"]), counts)


def _measured(cfg: dict, lex: vocab_kaikki.Lexicon) -> dict[str, dict[str, float]] | None:
    """Measured lemma shares from the config's ``lemma_counts`` file, if it names one.

    Prefix rows (Arabic ``CLITIC``) never enter the content split. With ``clitic_shares``
    each prefix also earns its rate per token of the surface (وقال → و). A surface used
    mostly with a ``skip_upos`` POS (a name) and no measured shares gets empty shares:
    it earns no lemma anything.
    """
    if not cfg.get("lemma_counts"):
        return None
    path = Path(cfg["lemma_counts"])
    if not path.exists():
        raise SystemExit(f"error: {path} is missing; run `deck-vocab --tag-corpus` first")
    counts = _read_counts(cfg, lex)
    if cfg["lang"] == "he":
        counts = vocab_kaikki.he_respell_counts(counts, lex)
    plain, clitic = vocab_arabic.split_clitic_counts(counts)
    measured = vocab_kaikki.measured_shares(
        plain, lex, unmeasured=cfg.get("unmeasured", ()),
        min_count_unlisted=cfg.get("measured_min_count_unlisted"))
    if cfg.get("clitic_shares"):
        measured = vocab_arabic.add_clitic_shares(measured, plain, clitic, set(lex.parts))
    skip = set(cfg.get("skip_upos", ()))
    if skip:
        raw = vocab_lemmas.read_counts(path)
        measured = {s: {} for s in vocab_lemmas.mostly_pos(raw, skip)} | measured
    if cfg["lang"] == "he":
        measured = vocab_kaikki.he_drop_proper(measured, counts)
    return measured


def _surfaces(spec: vocab_kaikki.LangSpec, n: int):
    """The top `n` wordfreq surfaces and their frequency function.

    Hebrew surfaces are normalised and merged (``he_surfaces``): wordfreq keeps
    gershayim and the ASCII double quote apart.
    """
    surfaces = top_n_list(spec.code, n)
    if spec.code == "he":
        return vocab_kaikki.he_surfaces(surfaces)
    return surfaces, word_frequency


def _kaikki_candidates(cfg: dict) -> list[vocab_kaikki.Candidate]:
    """Lemma candidates for a ``de``/``pl``/``tr`` config, ranked by summed form frequency.
    Hebrew (``he``) takes this path too, with its own surface normalisation.

    With ``lemma_headwords`` the lexicon keeps every tagger lemma (Turkish, Hebrew).
    """
    spec = vocab_kaikki.LANGS[cfg["lang"]]
    if cfg.get("frequencies"):
        own = vocab_swahili.read_frequencies(Path(cfg["frequencies"]))
        surfaces, freq = list(own), None
    else:
        surfaces, freq = _surfaces(spec, cfg["surface_n"])
    headwords = _tagger_headwords(cfg) if cfg.get("lemma_headwords") else ()
    lex = vocab_kaikki.cached_lexicon(spec, set(surfaces), cfg["surface_n"], headwords)
    if cfg.get("extra") and Path(cfg["extra"]).exists():
        vocab_kaikki.add_extra_words(lex, vocab_kaikki.read_jsonl(Path(cfg["extra"])), surfaces,
                                     cfg["lang"])
    if freq is None:
        freq = vocab_swahili.surface_frequency(own, lex)
    shares = None
    if cfg.get("case_counts"):
        non_noun = {s for s in surfaces
                    if (ls := lex.lemmas_for(s)) and not any(w[:1].isupper() for w in ls)}
        shares = vocab_kaikki.case_shares(Path(cfg["case_counts"]), non_noun)
    cands = vocab_kaikki.rank_lemmas(lex, spec, surfaces, cfg["target_n"], freq=freq,
                                     case_shares=shares, measured=_measured(cfg, lex))
    if cfg.get("tagger_pos"):
        _attach_tagger_pos(cands, cfg, lex)
    return cands


def _read_counts(cfg: dict, lex: vocab_kaikki.Lexicon | None = None):
    """The ``lemma_counts`` file. Rows with a POS in ``skip_upos`` are dropped (Arabic
    PROPN: بن in a name is not the noun "coffee"). With ``lemma_aliases`` and a lexicon,
    each tagger lemma that is no headword moves to its Wiktionary title (ثاني → ثان)."""
    counts = vocab_lemmas.read_counts(Path(cfg["lemma_counts"]))
    skip = set(cfg.get("skip_upos", ()))
    if skip:
        counts = {s: kept for s, by in counts.items()
                  if (kept := {k: n for k, n in by.items() if k[1] not in skip})}
    if cfg.get("lemma_aliases") and lex is not None:
        counts = vocab_arabic.resolve_lemmas(counts, set(lex.parts))
    return counts


def _tagger_headwords(cfg: dict) -> set[str]:
    """Tagger lemmas for ``lemma_headwords``, with their alias titles (``lemma_aliases``)."""
    heads = vocab_lemmas.count_lemmas(_read_counts(cfg))
    if cfg.get("lemma_aliases"):
        heads |= {a for h in heads for a in vocab_arabic.lemma_aliases(h)}
    return heads


def _attach_tagger_pos(cands: list[vocab_kaikki.Candidate], cfg: dict,
                       lex: vocab_kaikki.Lexicon | None = None) -> None:
    """Set each candidate's tagger POS shares from the ``lemma_counts`` file (homographs)."""
    pos = vocab_lemmas.lemma_pos_shares(_read_counts(cfg, lex))
    for c in cands:
        c.tagger_pos = pos.get(c.word, {})


def _kaikki_preview(cfg: dict) -> None:
    cands = _kaikki_candidates(cfg)
    n_llm = sum(c.needs_llm for c in cands)
    print(f"candidates        : {len(cands)} (target {cfg['target_n']}, "
          f"from top {cfg['surface_n']:,} surface forms)")
    print(f"  clean (no LLM)  : {len(cands) - n_llm} ({100*(len(cands)-n_llm)//max(len(cands),1)}%)")
    print(f"  needs LLM       : {n_llm} (function word ∪ multi-POS ∪ multi-sense ∪ aspect pair ∪ shared forms ∪ case twin)")
    for c in cands[:25]:
        flag = "LLM" if c.needs_llm else "   "
        print(f"  {c.freq_rank:5d} {flag} {c.word:<16} {c.parts[0]['hint']:<22} "
              f"{c.parts[0]['glosses'][0][:60]}")


def _chunk_dir(out: Path, cfg: dict) -> Path:
    return out / "vocab_chunks" / cfg.get("lang", "zh")


def _audit_path(cfg: dict, config_path: Path) -> Path:
    return config_path.parent / cfg["audit"]


def _adjudications(cfg: dict, config_path: Path, chunk_dir: Path) -> list[dict]:
    """Every adjudicated row, oldest first — a later row for a word replaces an earlier one.

    The committed audit comes first: it is the durable record and survives a fresh clone or
    a wiped chunk dir. Chunk outputs follow, oldest file first, so the newest adjudication
    of a word wins — not the one whose file name sorts last. Words adjudicated differently
    in two chunk outputs are reported with the file that won."""
    audit = _audit_path(cfg, config_path)
    rows = vocab_kaikki.read_jsonl(audit) if audit.exists() else []
    files = sorted(chunk_dir.glob("chunk_*.out.jsonl"), key=lambda p: (p.stat().st_mtime, p.name)) \
        if chunk_dir.exists() else []
    seen: dict[str, tuple[dict, str]] = {}
    replaced: dict[str, str] = {}
    for f in files:
        for d in vocab_kaikki.read_jsonl(f):
            prev = seen.get(d["word"])
            if prev and prev[0] != d:
                replaced[d["word"]] = f.name
            seen[d["word"]] = (d, f.name)
            rows.append(d)
    if replaced:
        sample = ", ".join(f"{w} ← {f}" for w, f in list(replaced.items())[:5])
        print(f"note: {len(replaced)} words re-adjudicated in a newer chunk output: {sample}")
    return rows


def _adjudicated(cfg: dict, config_path: Path, chunk_dir: Path) -> set[str]:
    """Words that already have an adjudicated row, committed or in a chunk output."""
    return {d["word"] for d in _adjudications(cfg, config_path, chunk_dir)}


def _qa_reviewed(chunk_dir: Path) -> set[str]:
    """Clean words a review pass has read: in a ``chunk_qa_NN.json`` whose output exists.
    The reviewer writes rows only for words it changes, so the input file is the record."""
    return {d["word"] for p in chunk_dir.glob("chunk_qa_*.json")
            if p.with_name(p.stem + ".out.jsonl").exists()
            for d in json.loads(p.read_text(encoding="utf-8"))} if chunk_dir.exists() else set()


def _curated_reviewed(curated: Path) -> set[str]:
    """Words in the committed curated file other than unreviewed clean rows."""
    if not curated.exists():
        return set()
    return {r["word"] for r in vocab_kaikki.read_jsonl(curated)
            if r.get("source") != vocab_kaikki.UNREVIEWED}


def _write_chunks(out_dir: Path, stem: str, records: list[dict], chunk: int) -> int:
    """Write `records` as `<stem>NN.json` files of `chunk` records; return the file count.

    An input file whose output exists is the record of what a reviewer read, so it is never
    overwritten: name the new files with `--batch`."""
    out_dir.mkdir(parents=True, exist_ok=True)
    names = [f"{stem}{i // chunk:02d}" for i in range(0, len(records), chunk)]
    if done := [n for n in names if (out_dir / f"{n}.out.jsonl").exists()]:
        raise SystemExit(f"error: {done[0]}.json is already answered; use --batch <name>")
    for i in range(0, len(records), chunk):
        (out_dir / f"{stem}{i//chunk:02d}.json").write_text(
            json.dumps(records[i:i + chunk], ensure_ascii=False, indent=1), encoding="utf-8")
    return -(-len(records) // chunk)


def _kaikki_curate(cfg: dict, config_path: Path, out_dir: Path, chunk: int,
                   batch_name: str | None) -> None:
    """Needs-LLM chunk files, minus words already adjudicated (so a deck can grow)."""
    done = _adjudicated(cfg, config_path, out_dir)
    batch = [vocab_kaikki.llm_record(c) for c in _kaikki_candidates(cfg)
             if c.needs_llm and c.word not in done]
    stem = f"chunk_{batch_name}_" if batch_name else "chunk_"
    n = _write_chunks(out_dir, stem, batch, chunk)
    print(f"wrote {n} chunk files ({len(batch)} needs-LLM words) to {out_dir}")
    print(f"→ adjudicate each chunk_NN.json per {cfg['policy']} into chunk_NN.out.jsonl,")
    print("  then `deck-vocab --merge` and `deck-vocab --build`.")


def _kaikki_review_clean(cfg: dict, config_path: Path, out_dir: Path, chunk: int,
                         batch_name: str | None = None) -> None:
    """Clean rows never reviewed (no reviewed curated row, not adjudicated) → `chunk_qa_NN`.

    The reviewer writes an adjudicated row to `chunk_qa_NN.out.jsonl` only for a row it
    changes (re-gloss or drop); that row overrides the clean row at `--merge`.
    """
    seen = _curated_reviewed(config_path.parent / cfg["curated"])
    seen |= _adjudicated(cfg, config_path, out_dir) | _qa_reviewed(out_dir)
    rows = []
    for c in _kaikki_candidates(cfg):
        if c.needs_llm or c.word in seen:
            continue
        r = vocab_kaikki.clean_row(c)
        rows.append({"word": r.word, "freq_rank": c.freq_rank, "hint": r.hint,
                     "gloss": r.gloss, "glosses": c.parts[0]["glosses"]})
    n = _write_chunks(out_dir, f"chunk_qa_{batch_name}_" if batch_name else "chunk_qa_", rows, chunk)
    print(f"wrote {n} review files ({len(rows)} clean rows) to {out_dir}")


def _kaikki_merge(cfg: dict, config_path: Path, chunk_dir: Path) -> None:
    adjudicated = _adjudications(cfg, config_path, chunk_dir)
    curated = config_path.parent / cfg["curated"]
    reviewed = _curated_reviewed(curated) | _qa_reviewed(chunk_dir)
    cands = _kaikki_candidates(cfg)
    rows, audit = vocab_kaikki.merge_curated(cands, adjudicated, reviewed)
    aside = sorted({d["word"] for d in adjudicated} - {c.word for c in cands})
    if aside:
        print(f"warning: {len(aside)} adjudicated words are past target_n and set aside: "
              f"{aside[:10]}")
    vocab_kaikki.write_jsonl(curated, [vocab_kaikki.row_record(r) for r in rows])
    vocab_kaikki.write_jsonl(_audit_path(cfg, config_path), audit)
    dropped = sum(d["decision"] == "drop" for d in audit)
    unreviewed = sum(r.source == vocab_kaikki.UNREVIEWED for r in rows)
    print(f"merged {len(rows)} rows ({len(audit)} adjudicated, {dropped} dropped, "
          f"{unreviewed} clean rows unreviewed) → {curated}")


def warn_unclassified(words: list[str], codes: list[str | None]) -> None:
    """Warn about words with no semantic class: the category filter cannot find them."""
    missing = [w for w, c in zip(words, codes) if c is None]
    if missing:
        print(f"warning: {len(missing)} word{'s' * (len(missing) > 1)} without a semantic class: "
              f"{', '.join(missing[:10])}")


def _word_table_extras(cfg: dict, config_path: Path, words: list[str]) -> dict[str, list]:
    """Display-only arrays for the quiz's word table, from the config's optional keys
    `pos` (LLM part of speech), `hsk` (level list), `strokes` (committed counts) and
    `semantic` (LLM semantic class of each word)."""
    base = config_path.parent
    extras = {}
    if cfg.get("pos"):
        extras["pos"] = vocab.load_pos(base / cfg["pos"], words)
    if cfg.get("hsk"):
        extras["hsk"] = vocab.hsk_levels(base / cfg["hsk"], words)
    if cfg.get("strokes"):
        extras["strokes"] = vocab.load_strokes(base / cfg["strokes"], words)
    if cfg.get("ipa"):
        extras["ipa"], extras["ipa_source"] = vocab_ipa.load_ipa(base / cfg["ipa"], words)
    if cfg.get("semantic"):
        # LLM-classified per semantic_classes.policy.md, which also names the codes.
        labels = vocab.semantic_labels(base / "semantic_classes.policy.md")
        extras["semantic"] = vocab.load_semantic(base / cfg["semantic"], words, labels)
    if cfg.get("etymology"):
        # Non-cognate words only: a cognate's English word already explains it.
        cognates = vocab.load_cognates(base / cfg["cognates"], words)
        extras["etymology"] = vocab_etymology.load_etymology(base / cfg["etymology"], words, cognates)
    return extras


def _non_cognates(cfg: dict, curated_path: Path, config_path: Path) -> list[vocab.CuratedRow]:
    """Curated rows whose word has no English cognate, in deck order."""
    rows = vocab.load_curated(curated_path)
    cognates = vocab.load_cognates(config_path.parent / cfg["cognates"], [r.word for r in rows])
    return [r for r, c in zip(rows, cognates) if c is None]


def _etymology_chunks(cfg: dict, curated_path: Path, config_path: Path, out: Path,
                      chunk: int) -> None:
    """Write LLM input chunks for non-cognate words that have no committed etymology row."""
    rows = vocab.load_curated(curated_path)
    deck = {r.word: r.gloss for r in rows}
    done = {d["word"] for d in vocab_etymology.read_jsonl(config_path.parent / cfg["etymology"])}
    todo = [r for r in _non_cognates(cfg, curated_path, config_path) if r.word not in done]
    lex = vocab_etymology.load_entries(vocab_kaikki.LANGS[cfg["lang"]].cache_path)
    if cfg["lang"] == "sw":
        vocab_etymology.add_infinitives(lex, [(r.word, r.hint, r.gloss) for r in rows])
    records = vocab_etymology.evidence([(r.word, r.hint, r.gloss) for r in todo], lex, deck)
    if cfg["lang"] in _ROOT_LANGS:
        roots = _ROOT_LANGS[cfg["lang"]][0](vocab_kaikki.LANGS[cfg["lang"]].cache_path)
        vocab_etymology.add_roots(records, roots, [(r.word, r.hint, r.gloss) for r in rows])
    if cfg["lang"] == "id":
        vocab_etymology.add_bases(records, lex, deck, vocab_ipa_rules.indonesian_roots)
    n = _write_chunks(out, "chunk_", records, chunk)
    print(f"wrote {n} chunks ({len(records)} words) → {out}")


def _etymology_merge(cfg: dict, curated_path: Path, config_path: Path, chunk_dir: Path) -> None:
    """Committed etymology rows + chunk outputs → the committed file, in deck order."""
    words = [r.word for r in _non_cognates(cfg, curated_path, config_path)]
    path = config_path.parent / cfg["etymology"]
    rows = vocab_etymology.merge_rows(path, chunk_dir, words)
    if cfg["lang"] in _ROOT_LANGS:
        _respell_roots(rows, cfg["lang"])
    vocab_etymology.write_rows(path, rows)
    print(f"merged {len(rows)}/{len(words)} non-cognate words → {path}")


#: Languages whose words are built on roots: (root loader, root letters → Latin).
_ROOT_LANGS = {"he": (vocab_etymology.load_he_roots, vocab_etymology.he_root_latin),
               "ar": (vocab_etymology.load_ar_roots, vocab_etymology.ar_root_latin)}


def _respell_roots(rows: list[dict], lang: str) -> None:
    """Give each line's root the one Latin spelling of Wiktionary's root letters (Hebrew: a
    sin the same in every line of its root); warn about lines whose root names other letters."""
    load, latin = _ROOT_LANGS[lang]
    roots = load(vocab_kaikki.LANGS[lang].cache_path)
    other = []
    for d in rows:
        d["ety"], ok = vocab_etymology.fix_root(d["ety"], roots.get(d["word"]), latin)
        if not ok:
            other.append(d["word"])
    if lang == "he":
        vocab_etymology.unify_sin(rows, roots)
    if other:
        print(f"warning: {len(other)} lines name another root than Wiktionary's: "
              + ", ".join(other[:20]), file=sys.stderr)


def _write_strokes(cfg: dict, curated_path: Path, config_path: Path) -> None:
    """Unihan (gitignored cache) → the committed per-word stroke file the build reads."""
    zip_path = Path(cfg.get("unihan", "cache/unihan/Unihan.zip"))
    if not zip_path.exists():
        raise SystemExit(f"{zip_path} missing — download "
                         "https://www.unicode.org/Public/UCD/latest/ucd/Unihan.zip there")
    words = [r.word for r in vocab.load_curated(curated_path)]
    out = config_path.parent / cfg["strokes"]
    vocab.write_strokes(out, words, vocab.unihan_strokes(zip_path))
    print(f"wrote {out} — {len(words)} words")


def _ipa_rule(lang: str, dump: Path, deck: dict[str, str]) -> Callable[[str, str], str | None]:
    """(word, hint) → IPA by spelling rule, for a language that has rules; else always None.
    `deck`: the Wiktionary IPA of the deck's words, which wins over a homograph's."""
    if lang == "sw":
        return vocab_ipa_rules.swahili_ipa
    if lang == "id":
        known = vocab_ipa.all_ipa(dump, lang) | deck
        return lambda word, _hint: vocab_ipa_rules.indonesian_ipa(word, known)
    return lambda _word, _hint: None


def _write_ipa(cfg: dict, curated_path: Path, config_path: Path) -> None:
    """Write the config's committed `ipa` file. Chinese: from each row's pinyin. Polish /
    German: Wiktionary's IPA from the cached kaikki dump, gaps filled from the committed
    `ipa_llm` file (`{word, ipa}` rows) with source `llm`. Arabic: by rule from the hint's
    reading (`vocab_ipa.arabic_ipa_row`), source `wiktionary` only where it agrees.
    Swahili / Indonesian: Wiktionary, then the LLM file, then the spelling rules (`translit`)."""
    rows = vocab.load_curated(curated_path)
    base = config_path.parent
    lang = cfg.get("lang")
    if lang is None:  # Chinese: the hint IS the pinyin
        out = [(r.word, ipa, "pinyin" if ipa else None)
               for r in rows for ipa in [vocab_ipa.pinyin_ipa(r.hint)]]
    else:
        dumps = sorted(Path(f"cache/kaikki_{lang}").glob("kaikki.org-dictionary-*.jsonl.gz"))
        if not dumps:
            raise SystemExit(f"no kaikki dump in cache/kaikki_{lang}/")
        entries = vocab_ipa.kaikki_entries(dumps[0], {r.word for r in rows})
        llm = {}
        if cfg.get("ipa_llm") and (base / cfg["ipa_llm"]).exists():
            for ln in (base / cfg["ipa_llm"]).read_text(encoding="utf-8").splitlines():
                if ln.strip():
                    d = json.loads(ln)
                    llm[d["word"]] = d["ipa"]
        by_rule = _ipa_rule(lang, dumps[0], {
            r.word: ipa for r in rows
            if (ipa := vocab_ipa.pick_ipa(entries.get(r.word, []), vocab_ipa.hint_kind(lang, r.hint), lang))})
        out = []
        for r in rows:
            if lang == "ar":
                ipa, src = vocab_ipa.arabic_ipa_row(entries.get(r.word, []), r.hint)
            else:
                found = vocab_ipa.reading_entries(lang, entries.get(r.word, []), r.hint)
                ipa = vocab_ipa.pick_ipa(found, vocab_ipa.hint_kind(lang, r.hint), lang)
                src = "wiktionary" if ipa else None
            if ipa is None and llm.get(r.word):
                ipa, src = llm[r.word], "llm"
            if ipa is None and (ipa := by_rule(r.word, r.hint)):
                src = "translit"
            out.append((r.word, ipa, src))
    vocab_ipa.write_ipa(base / cfg["ipa"], out)
    missing = [w for w, ipa, _ in out if not ipa]
    print(f"wrote {base / cfg['ipa']} — {len(out) - len(missing)}/{len(out)} words have IPA")
    if missing:
        print(f"  no IPA: {len(missing)} (first: {', '.join(missing[:15])})")


def _build(cfg: dict, curated_path: Path, config_path: Path, out_dir: Path) -> None:
    rows = vocab.load_curated(curated_path)
    words = [r.word for r in rows]
    assert len(set(words)) == len(words), "duplicate word → FSRS item_key collision"
    collisions = vocab.band_collisions(rows)
    assert not collisions, f"in-band gloss collisions (ambiguous rounds): {collisions[:10]}"
    if unreviewed := sum(r.source == vocab_kaikki.UNREVIEWED for r in rows):
        print(f"warning: {unreviewed} clean rows never reviewed — run --review-clean")
    # Kept out of the curated file on purpose: `config_hash` is over that file, and a
    # display-only field must not move it.
    cognates = kinds = None
    if cfg.get("cognates"):
        cognates_path = config_path.parent / cfg["cognates"]
        cognates = vocab.load_cognates(cognates_path, words)
        kinds = vocab.load_cognate_kinds(cognates_path, words)
    art = vocab.assemble_artifact(rows, cfg, f"manual/{config_path.name}",
                                  config_hash(curated_path), cognates=cognates,
                                  cognate_kinds=kinds, extras=_word_table_extras(cfg, config_path, words))
    if "semantic" in art:
        # Names for the quiz's filter options: only the classes this deck uses.
        labels = vocab.semantic_labels(config_path.parent / "semantic_classes.policy.md")
        warn_unclassified(words, art["semantic"])
        art["semantic_labels"] = vocab.used_semantic_labels(art["semantic"], labels)
    if cfg.get("verb_families"):
        base = config_path.parent
        names = vocab_families.load_names(base / cfg["verb_families"]["names"])
        entries = vocab_families.load_families(base / cfg["verb_families"]["rows"], names, words)
        art |= {"verb_family": entries, **vocab_families.used_names(entries, names)}
    if cfg.get("verb_patterns"):
        paths = {key: config_path.parent / name for key, name in cfg["verb_patterns"].items()}
        art |= vocab_verb_patterns.artifact_fields(
            paths["rows"], vocab_verb_patterns.load_names(paths["names"]), words)
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / cfg.get("artifact", _DEFAULT_ARTIFACT)
    out.write_text(json.dumps(art, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"built {out} — {len(rows)} words (source: manual, {len(rows)-cfg.get('seed_count',0)} beyond seed)")


def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(description="Preview/curate/merge/build a vocab matching deck.")
    p.add_argument("--config", type=Path, default=Path("configs/vocab/chinese_common.yaml"))
    p.add_argument("--seed-deck", type=Path,
                   default=Path("../memory-quiz-app/data/decks/vocab_chinese_common.json"),
                   help="existing deck to exclude as seed (preview/curate only)")
    p.add_argument("--out", type=Path, default=DEFAULT_DECKS_DIR)
    p.add_argument("--curate", action="store_true", help="prepare needs-LLM chunk files")
    p.add_argument("--merge", action="store_true",
                   help="de/pl/tr: clean rows + adjudicated chunk outputs → curated + audit JSONL")
    p.add_argument("--build", action="store_true", help="assemble artifact from committed curated rows")
    p.add_argument("--tag-corpus", action="store_true",
                   help="de/pl/tr: lemmatise the corpus sample → lemma_counts file")
    p.add_argument("--count-corpus", action="store_true",
                   help="sw: count the config's `corpora` → its `frequencies` file")
    p.add_argument("--batch", help="--curate, --review-clean: name new chunks chunk_[qa_]<batch>_NN")
    p.add_argument("--review-clean", action="store_true",
                   help="de/pl/tr: unreviewed clean rows → chunk_qa_NN.json review files")
    p.add_argument("--ipa", action="store_true",
                   help="write the config's `ipa` file (zh: from pinyin; de/pl/tr: Wiktionary + `ipa_llm`)")
    p.add_argument("--strokes", action="store_true",
                   help="zh: write the config's `strokes` file from cache/unihan/Unihan.zip")
    p.add_argument("--etymology", action="store_true",
                   help="de/pl/tr: non-cognate words → etymology evidence chunk files")
    p.add_argument("--etymology-merge", action="store_true",
                   help="de/pl/tr: etymology chunk outputs → the config's `etymology` file")
    p.add_argument("--chunk", type=int, default=100)
    args = p.parse_args(argv)

    cfg, curated, config_path = _load_cfg(args.config)
    kaikki = cfg.get("lang", "zh") in vocab_kaikki.LANGS
    if args.count_corpus:
        if "corpora" not in cfg:
            p.error("--count-corpus needs a config with `corpora`")
        _count_corpus(cfg)
    elif args.tag_corpus:
        if not kaikki:
            p.error("--tag-corpus is for de/pl/tr configs")
        _tag_corpus(cfg)
    elif (args.etymology or args.etymology_merge) and not (kaikki and cfg.get("etymology")):
        p.error("--etymology needs a de/pl/tr config with an `etymology` key")
    elif args.etymology:
        _etymology_chunks(cfg, curated, config_path, _chunk_dir(args.out, cfg) / "etymology",
                          args.chunk)
    elif args.etymology_merge:
        _etymology_merge(cfg, curated, config_path, _chunk_dir(args.out, cfg) / "etymology")
    elif args.ipa:
        _write_ipa(cfg, curated, config_path)
    elif args.strokes:
        _write_strokes(cfg, curated, config_path)
    elif args.build:
        _build(cfg, curated, config_path, args.out)
    elif args.merge and kaikki:
        _kaikki_merge(cfg, config_path, _chunk_dir(args.out, cfg))
    elif args.merge:
        if "include" not in cfg:
            p.error("--merge for zh needs an `include` word list in the config")
        _zh_list_merge(cfg, config_path, _chunk_dir(args.out, cfg))
    elif args.review_clean:
        if not kaikki:
            p.error("--review-clean is for de/pl/tr configs")
        _kaikki_review_clean(cfg, config_path, _chunk_dir(args.out, cfg), args.chunk, args.batch)
    elif args.curate and kaikki:
        _kaikki_curate(cfg, config_path, _chunk_dir(args.out, cfg), args.chunk, args.batch)
    elif args.curate and "include" in cfg:
        _zh_list_curate(cfg, config_path, _chunk_dir(args.out, cfg), args.chunk)
    elif args.curate:
        _curate(cfg, args.seed_deck, args.out / "vocab_chunks", args.chunk)
    elif kaikki:
        _kaikki_preview(cfg)
    elif "include" in cfg:
        _zh_list_preview(cfg, config_path)
    else:
        _preview(cfg, args.seed_deck)


if __name__ == "__main__":
    main()
