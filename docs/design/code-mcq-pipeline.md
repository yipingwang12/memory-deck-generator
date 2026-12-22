# Design — Source-file MCQs (`deck-code-mcq`)

Summary: PRD §12. Authoring rules: [policy.md](../../configs/code/policy.md).

## Design and history

- Source: **one source file of a work repo**, read by an LLM session. One file is one deck.
- Output: a `deck_type: code` / `mode: text-mc` deck (`items` = `<source_id>|<qid>`), riding the quiz's existing single-choice loop.
- Curate-then-assemble like `deck-papers`, whose validation core it imports rather than copies: the quote check, shape guards, `qid` identity and claim-coverage all come from `papers.py`.

**Why it exists.** It is the answer to `code-drill`'s own finding: spotting a corrupted line proves a file was *read*, not that it is *understood*, and reading unfamiliar code for comprehension is slow and open-ended with nothing to show for it afterwards. A card set makes comprehension finite and reviewable — every function's purpose and contract, dense expressions, what each constant governs, how the file integrates with its neighbours. The two are complements, not rivals: the drill keeps eyes on every line of the repo, a deck is bought deliberately for a file worth understanding.

**Every function in the file must carry a card, or `build` fails.** This is the check that makes a deck a reading of the *file* rather than of its interesting parts, and it is derived — `defined_symbols` parses the file's AST, `covered_symbols` maps each quote back to its enclosing function — never asserted by the author. Nested helpers count: the closure inside a parsing loop is exactly what goes unread, and it is usually the hardest card in the deck. A card that quotes the wrong line therefore reports the right function as uncovered, which is the intended pressure.

**A file has no home section.** A paper drifting out of Results is a smell, so `deck-papers` warns on the mix; a file's structure, functions, expressions, constants and integration points are all first-class, so that check is switched off (`primary_section=None`, parameterised in `papers.py` rather than forked) and function coverage takes its place.

**The data never enters this repo.** Cards quote work-repo source verbatim, so the config, the three JSONL files and the artifact live in a gitignored directory under the consuming repo (`code-drill/decks/`, refused by its pre-commit hook), and `data/decks/code_*.json` is gitignored in the quiz. This repo holds the machinery and `configs/code/policy.md`; `--out` has no default that would ship a deck by accident. Authoring an LLM-read deck over a governed repo is a decision for the repo's owner, not a default — the `code-mcq` skill asks before reading.

**MCQs follow AI notes; changes force a full review** (2026-10-10). A file gets a deck iff code-drill's AI notes cover it as it is now: `build` refuses when the file's `code_ai_explanation_*.json` is absent from the deck dir or covers another version. Config `reviewed_sha256` = file version every card was checked against; a changed file refuses until every card is reviewed (obsolete → `drop`, new behaviour → new `qid`s) and it is reset. Artifact records it as `notes_sha256`; `code-drill next` lists files owing a deck or a review. Stems and choices are ASD-STE100: `build` refuses a sentence > 25 words (code span = 1 word). **Changes prune automatically** (2026-10-12): `--prune` drops cards whose quotes the changed file no longer holds — run by code-drill's `sync`; new functions still need cards before `--build` passes. **Pruned is not reviewed** (2026-11-10): prune used to mark the survivors reviewed, but a card whose quoted line survived can be false once the code around it changes. Prune now sets `pruned_sha256`; a deck pruned for the current file builds with a warning, the artifact keeps the old `notes_sha256`, and `code-drill next` lists the review owed until `reviewed_sha256` is reset by hand.

**One deck built** (2026-09-22): `snp-backbone-benchmark`'s `launch/exp3_common.py` — 39 cards from 41 extracted claims over 170 non-blank lines, 9/9 functions covered, 7 of them `gotcha` cards. Measured rate ~0.23 cards per line; the repo's 61 in-scope Python files would be ~1,650 cards, which is why the recommendation is the dozen highest-fan-in modules (~325 cards), not the repo. R is out of reach until the coverage check has an R parser.

## Traps

One **file** is one deck: what each function is for, what a dense expression evaluates to,
which constant governs what, how the parts integrate. Same curate-then-assemble contract as
`deck-papers`. Authoring rules: [configs/code/policy.md](../../configs/code/policy.md); procedure:
the `code-mcq` skill.

**This repo holds the machinery and the policy — never the cards.** A code card quotes
work-repo source, so the config, the three JSONL files and the artifact live in a *gitignored*
directory under the consuming repo (`code-drill/decks/`), which that repo's pre-commit hook also
refuses. `memory-quiz-app/data/decks/` is committed and deploys to fly.io; `data/decks/code_*.json`
is gitignored there so a local copy cannot be committed by accident.

What will bite you:

- **`build` fails without current AI notes** (`code_ai_explanation_*.json` for the file in the
  deck dir, same version) **or when the file changed since `reviewed_sha256`** — review every
  card, drop obsolete, add new, then reset it. Also refuses STE sentences > 25 words.
- **`--prune`** (run by code-drill's `sync` once the notes follow a changed file): drops kept
  cards whose quote the file no longer holds (`drop` in audit, off curated, qid retired), sets
  **`pruned_sha256`** to the file as now — never `reviewed_sha256`. A card whose quoted line
  survived can still be false, so a pruned deck builds (with a WARN) while the artifact keeps
  the old `notes_sha256` and `code-drill next` lists the review owed until a person resets
  `reviewed_sha256` (2026-11-10). Dropped rows' quotes are not re-verified for code
  (`verify_dropped=False`); papers still verify them. `source_file` points at code-drill's
  `targets/_latest/<repo>/<path>` snapshot — the latest version across branches.
- **`build` fails on a function with no card.** That check is what makes the deck a reading of
  the *file* rather than of its interesting parts. Coverage is computed by mapping each quote
  back to its enclosing function, so a card that quotes the wrong line reports the right
  function as uncovered — fix the quote.
- **A quote is matched line by line.** A quote spanning a `def` and the statement under it
  appears in no single line; whole-quote matching silently reported those functions uncovered.
- **Nested helpers count as functions.** The closure inside a parsing loop is exactly the thing
  that goes unread, and it is usually the deck's hardest card.
- **`source_id` must never change once a card has been studied** — not when the file moves.
  Moving the file is a new `path` and the same `source_id`.
- **`group: Code`**, never `Papers` — that string is the quiz's priority collection and its
  paper-intake key; reusing it enrols the deck in the daily gate and paper intake.
- **The quiz needed a branch.** `build_deck` dispatches on `deck_type` and raises on an unknown
  one; `code` rides the `paper`/`company` `text-mc` branch.
