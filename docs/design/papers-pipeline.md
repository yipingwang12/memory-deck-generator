# Design — Paper MCQs (`deck-papers`)

Summary: PRD §10. Authoring rules: [policy.md](../../configs/papers/policy.md).

## Design and history

- Source: **a scientific paper, read by an LLM session** — the PDF directly, not via `doc2md`. One paper is one deck.
- Output: emits **directly to the quiz artifact seam** — a `deck_type: paper` / `mode: text-mc` deck (`items` = `<doi>|<qid>`, plus `stems`/`answers`/`choices`). Consumed by `memory-quiz-app`'s `text-mc` mode and its preview.
- Like `deck-vocab`, a **curate-then-assemble** pipeline: the deck stays `source: manual` (protected from the full-export clear + the orchestrator's sync), the cards are committed as data, and `build` assembles deterministically offline. Authoring rules live in `configs/papers/policy.md` — one shared policy, not one per paper.

**There is no oracle, and that is the design problem.** Every other pipeline can re-derive its content to check it: Wikidata can be re-queried, sympy proves a corruption non-equivalent, `check_against_deck` refuses to explain a deck today's fetch no longer reproduces. Nothing can re-derive a question. So the paper itself is the authority: every card carries the **verbatim sentence** supporting it, and `build` fails on any quote not found in the extracted source text. Both sides are normalised (NFKC, typographic quotes/dashes, whitespace) so a quote survives a PDF line break — nothing that could change *which* sentence matches.

**Identity is authored, not derived.** `<doi>|<qid>`, never the stem — a stem is reworded freely and keying on it would strand history the first time it was, the monarch-digits trap. `qid` is assigned once, is append-only, and leaves a hole when a card is dropped; an LLM re-run that renumbers from `q01` would restrand the deck, so reconciliation against the committed file happens *before* authoring.

**Density is measured, not capped.** The rule is one card per distinct finding — a long paper earns a long deck and a thin one a short deck, and truncating to a round number loses real findings. The extraction pass's `claims.jsonl` is committed as the denominator: `build` reports which findings carry no card and warns below 75% coverage, so *an incomplete extraction* — the actual failure mode, since it produces a small deck that looks fully covered — is visible. No per-card budget: since 2026-09-20 paper decks carry no `group_new_per_day` entry, so a long deck is a longer sitting. Intake is paced per **paper** instead — `study.json` `paper_intake`: 3 papers per 7 days, collection `Papers`. A separate check warns when more than about a third of a deck comes from outside Results.

**Quality checks that fail closed**: duplicate `qid`, answer not among the choices, wrong option count, duplicate or banned option (`none of the above` and friends), curated/audit disagreement. **Warnings** cover what only a human can adjudicate: answers running longer than their distractors (the artwork answer-shape lesson in prose), every answer sitting at one index in the curated file, a previously shipped `qid` that has disappeared.

**Committed data**: `configs/papers/<slug>.{yaml,claims.jsonl,curated.jsonl,audit.jsonl,source.sha256}`. The extracted `source.txt` is **gitignored** — third-party full text — so a fresh clone cannot rebuild a paper deck until it is re-extracted; the committed digest records which extraction the quotes were verified against.

**Extraction is part of the contract, not a preliminary.** Since every card is verified against `source.txt` character-for-character, a bad extraction fails cards that are themselves correct. Plain `pdftotext` is enough for a published two-column article, but an **in-press proof** carries a line number in both margins and interleaves them with the prose — *"the use of at least two 44 sequencing reads per UMI"* — so no quote survives. `scripts/extract_proof_pdf.py` crops by x-coordinate one column at a time, **measuring the column edges per page** from `pdftotext -bbox` word boxes rather than assuming them: a proof's front page carries a correspondence sidebar the body pages do not, and fixed offsets splice it into the abstract. It also strips the soft hyphens the typesetter leaves at line breaks, which `deck-papers`' `normalise` does not fold and which break any quote spanning one.

**Soft hyphens bite published PDFs too, in both directions.** A *Cell* article carried 190 and a *Nat Biotechnol* one 5; without `.replace('­\n','').replace('­','')` no quote crossing a hyphenated line break matches. But some typesetters encode a **real** hyphen as a soft one, so the same strip glues words together (`specificitypocket-spanning`, `transcriptomescale`). The join is unambiguous in the source text and harmless to `build`, which compares both sides identically — but a sentence containing one must not be quoted, because the card would display the glued word.

**26 decks, 976 cards** (2026-11-04). Four connectomics papers, 136 cards: MICrONS (functional connectomics, *Nature*, 57), Sheridan (local shape descriptors, *Nat Methods*, 30), Kornfeld (high-throughput volume EM, *Curr Opin Neurobiol* review, 31) and Januszewski (next-generation AI for connectomics, *Nat Methods* Comment, 18). Two lessons. **A downloaded PDF can carry its own corrigendum**: Kornfeld's appends the 2019 correction (the adult fly brain has ~100,000 neurons, not 250,000), so the deck asks the corrected number and labels those cards `corrigendum`. **`pdftotext` can map a Symbol-font µ to `mm`** — the hot-knife slab sentence reads "10 and 30 mm thick"; the quote stays verbatim and the card says µm, with the reason in the audit row. Sheridan drops two intro cards that were background cited from other papers (policy excludes it), leaving two documented uncovered claims; the review and the Comment read 100% non-Results, as Chen and Vo do.

**22 decks, 840 cards** (2026-11-03). The six newest — Yates (infant hippocampal encoding, *Science*), Brixi (genomic in-context learning, bioRxiv), Hu (thousandfold expansion microscopy, bioRxiv), Vo (expansion microscopy, *Nat Rev Methods Primers*), Onasch (dendritic gating of assemblies, *Neuron*) and Rabuffo (ion-exchange mean-field model, *eLife*), 264 cards — were authored in one pass from PDFs sitting in `cache/papers/`, renamed to slug form on the way in. Two lessons: **a quote may not survive the extraction even when the sentence does.** `pdftotext` splices a page number or a figure caption into the middle of a sentence (Brixi's `candidate` / `3` / `yield improved…`, Onasch's plasticity-rule sentence), so the fix is to quote the fragment on one side of the break rather than the whole sentence — and because `build` verifies **dropped** rows too for papers (`verify_dropped=True`), an unverifiable quote fails the build even on a card that does not ship. Three Onasch sentences are also broken by the typographic `‘‘on’’` quote marks that `normalise` does not fold, which is a reason to pick a different span, not to hand-edit the quote. Second, **a Primer is the Chen case again**: Vo has a section headed *Results*, but it covers data acquisition rather than findings, so every card is labelled `primer` and the composition check reads 100% non-Results — documented in the config, exactly as `chen2026_brain_scaling` documents its Perspective.

**16 decks, 576 cards** (2026-10-24). The four most recent — Hesse (binocular rivalry, bioRxiv), Chen (brain scaling, *Cell*), Kaiser (NRP evolution, *Nat Ecol Evol*), Reinkemeier (recordanelles, *Nat Biotechnol*), 170 cards — shipped with no quote failure on the first build, and the one structural warning left standing is documented in its config: **Chen is a Perspective and has no Results section**, so the composition check reads 100% non-Results. Every card is labelled `perspective` honestly rather than relabelled to silence the check — the check is about a research paper drifting out of its findings, which is not a claim that can be made about a review. The alternative, mislabelling sections, would corrupt the one field that says where a card came from. Hesse carries one deliberately uncovered claim: a Discussion restatement of the deck's first finding, dropped in the audit with its reason, per the policy's combine-near-duplicates rule.

**Shape warnings are the bulk of the authoring loop**, not the quote check. Across the four decks the quote check passed first time on all 170 cards, while `answer runs N.NNx its distractors` fired about 25 times, twice deck-wide. The fix is always paired — shorten the answer *and* lengthen the distractors — because the metric is a ratio against the mean. One mis-fix is worth recording: `qid`s are not contiguous (a dropped card leaves a hole), so a flagged `qid` cannot be mapped to a row by counting. Match on the answer text.

**Six decks built** (2026-09-20): one arXiv neuroscience paper and five from the *Journal of Molecular Diagnostics*, 153 cards. Two were revised the same day against `build`'s structural warnings: `dascoli2026_tribe` had every answer at choice index 0 in the curated file — harmless at display time, since the artifact reshuffles per card, but it biases authoring — and `lee2026_batch_effects` ran 48% non-Results. The second is the instructive one: dropping cards to fix composition would have pushed claim coverage under 75% and traded one warning for a worse one, and deleting claims to fix *that* would falsify the denominator the coverage check exists to protect. What fixed it was finding that two cards labelled `methods` had quotes sitting inside the Results section — the label was simply wrong — plus dropping four cards that were weak on their own merits (two operational parameters, one generic single-centre limitation, one answer inferable from its stem). The quiz's daily plan treats them as a priority collection with that per-paper intake rate — see `memory-quiz-app/PRD.md`.

First deck: d'Ascoli et al. 2026 (TRIBE v2, arXiv:2605.04326) — 24 cards from 25 extracted findings, 17 Results / 5 Methods / 1 Discussion / 1 Abstract.

## Files and traps

One paper = one deck, `source: manual`, the same curate-then-assemble contract as
`deck-vocab`. An LLM session reads the paper (**not** via doc2md — the Read tool takes PDFs
directly) and writes three committed files; `build` verifies and assembles.
Authoring rules: [configs/papers/policy.md](../../configs/papers/policy.md).

```
configs/papers/<slug>.yaml            config: doi, group, citation, file names
               <slug>.claims.jsonl    extraction pass — one row per finding, with its quote
               <slug>.curated.jsonl   the cards `build` consumes
               <slug>.audit.jsonl     per-card quote/section/type/reason/decision
               <slug>.source.txt      extracted paper text — GITIGNORED (third-party full text)
               <slug>.source.sha256   which extraction the quotes were verified against
```

What will bite you:

- **`qid` is an identity, never a number.** The item is `<doi>|<qid>`; the stem is reworded
  freely and must never key anything. Numbering is append-only — a deleted card leaves a hole,
  and an LLM re-run that renumbers from `q01` strands every card's history. Reconcile against
  the committed file BEFORE authoring.
- **The quote is the oracle.** `build` fails on any quote not found verbatim in the source
  text. Both sides are normalised (NFKC, curly quotes, dashes, whitespace) so a quote survives
  a PDF line break — nothing that changes which sentence matches.
- **A fresh clone cannot build**: `source.txt` is gitignored. Re-extract it
  (`pdftotext -layout`) or pass `--no-verify-quotes`, which turns off the only real check.
- **Density is not a range.** One card per distinct finding; `build` compares the deck against
  `claims.jsonl` and names findings with no card. An incomplete *extraction* produces a small
  deck that looks fully covered — that is where density is actually decided.
- **`group: Papers` on every paper deck** — it is `study.json`'s `priority_collection` entry
  and the `paper_intake` collection (3 papers / 7 days). Papers have no `group_new_per_day`
  budget since 2026-09-20. Varying the group per paper drops the deck out of both.
- The artifact is `source: manual`, so `deck-export`'s clear and the orchestrator's sync both
  preserve it and neither produces it. Copy it to the quiz repo by hand.
