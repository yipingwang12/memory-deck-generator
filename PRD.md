# PRD — memory-deck-generator

## Problem
Memorizing ordered lists (award laureates, poem lines, historical rulers) is hard. Acronym mnemonics help, but generating them from authoritative sources is tedious.

## Goal
Generate Excel acronym-tables and per-deck JSON artifacts from Wikipedia/Wikidata sources automatically, grouped by configurable time windows. The spaced-repetition **quiz app now lives in a separate repo** (`memory-quiz-app`, see its PRD); this repo is generator-only and emits `data/decks/*.json` consumed by the quiz via the orchestrator's Dagster `decks` asset.

Six pipelines are **curated rather than fetched** — `deck-vocab`, `deck-papers`, `deck-companies`, `deck-code-mcq`, `deck-counties` and `deck-grammar` — where the heavy lifting is an audited LLM pass (or, for grammar, a Wiktionary import checked against rules) done once and committed as data, and `build` assembles the artifact deterministically offline. Their decks are `source: manual`: `deck-export` has no config to rebuild them from, so the clear and the sync both preserve them.

### Refreshing decks (`deck-export`)

A bare run **clears the output directory** and rebuilds every deck — the clear runs only after every deck is built in memory, so a failed fetch leaves the old directory intact (2026-11-10) — authoritative, but it renumbers `order` and re-stamps `config_path` from the running checkout. Both are *identity*, not content: `config_path` keys the quiz's sessions table (`WHERE config_path=?`) and its artifact lookup; `order` sorts the deck list. Because the deck directory accumulates across runs, a fresh numbering agrees with neither — so re-deriving them during a partial refresh strands study history and shuffles the list. (Exporting from a git worktree stamps the *worktree* path in, which strands history once the worktree is removed.)

**`source: manual` artifacts are preserved through the clear.** Some decks the quiz consumes carry curated content (e.g. `memory-quiz-app`'s CC-CEDICT Chinese vocab deck for matching mode — produced out-of-band by `deck-vocab`, see Pipelines §8) and have **no config `deck-export` can rebuild from** — a full run would silently delete them. `export_decks` skips any artifact whose JSON carries `"source": "manual"` (`_is_manual`; unreadable/malformed → treated as generated, so a corrupt generated deck is still rebuilt). The orchestrator's Dagster `decks` sync applies the same guard when clearing the quiz repo's dir.

Use `--only <glob>` to refresh a subset: matching decks are rebuilt, everything else is left untouched and never fetched, and each rebuilt deck keeps the existing artifact's `order`/`config_path` while `items`/`labels`/`config_hash` update. `--reset-identity` opts out (e.g. after genuinely relocating the repo).

**Orphan warning.** Deleting a config removes the recipe but *not* the already-built artifact: `data/decks/` is gitignored build output, and `--only` deliberately skips the stale-clear above. The orphan then survives every targeted re-export, and the orchestrator's `decks` sync copies it into the quiz verbatim — so a deck removed on purpose can reappear weeks later. That happened: the Shakespeare sonnet decks were deleted 2026-07-15 (config *and* quiz artifact) and a `--only` artwork refresh on 2026-07-25 put them back in the quiz menu, byte-identical to their pre-deletion content. Every export now reports them (`find_orphan_artifacts`, comparing the output dir against `_discover_slots` — configs only, no network); fix by deleting the file **from the generator's output dir first**, so the next sync is a no-op rather than a re-copy. `source: manual` artifacts are never orphans, for the same reason the clear preserves them.

**Deck staleness is invisible.** `config_hash` covers the config bytes only, so a change to *generator behaviour* — e.g. the end-year transition rule — leaves every hash identical while the digits change. Decks do not self-report as stale; re-export after any generator change.

## Users
Personal / educational use. Single user driving batch runs via CLI.

## Pipelines

Each section states purpose, output, key rules and status. Design reasons, experiments and dated history go in the linked doc, not here.

### 1. Award Laureates (`deck-acronyms`)
- Source: Wikidata SPARQL (award Q-number)
- Output: year-chunked acronyms from laureate name initials
- Gap warning: emitted to stderr when `count_laureates()` (all P166 statements) differs from fetched count (those with P585 date qualifier). Computed before manual entry merging so it reflects Wikidata quality only.

| Field | Required | Default | Notes |
|---|---|---|---|
| `award_name` | yes | — | Used in output filename and warning messages |
| `wikidata_item` | yes | — | Q-number, e.g. `Q37922` |
| `chunk_years` | no | 5 | Years per acronym chunk |
| `chunk_start_year` | no | earliest entry year | First year of first chunk |
| `humans_only` | no | false | Adds `wdt:P31 wd:Q5` SPARQL filter; also applies to `count_laureates` |
| `first_letter_only_from` | no | null | Entries from this year onward use only first letter of first name token |
| `manual_entries` | no | [] | `[{year, name}]` — merged after SPARQL fetch; deduped by (year, name); for Wikidata coverage gaps |
| `exclude_entries` | no | [] | List of names — subtracted from `count_laureates` total to suppress gap warnings for known Wikidata errors |

### 2. Poetry Lines (`deck-poetry`)
- Source: Project Gutenberg (plain text, cached locally)
- Output: per-line acronyms (first letter of every word, particles included)
- `line_initials` includes all words (unlike `name_initials` which skips particles)
- `start_marker`/`end_marker`: any substring of the first/last line; robust to minor Gutenberg edition differences

Single poem config:
```yaml
poem_title: "Shakespeare Sonnet 18"
gutenberg_id: 1041
start_marker: "Shall I compare thee to a summer's day?"
end_marker: "So long lives this, and this gives life to thee."
```
Collection config: top-level `collection_title` + `poems` list, each with `poem_title`/`start_marker`/`end_marker`. Single sheet output with bold yellow title row per poem and blank row separators.

### 3. Monarch Reigns (`deck-monarchs`)
- Source: Wikidata SPARQL (position Q-numbers, optionally limited to noble houses). Output: one card per century, a string of transition digits (last digit of each year the throne changed hands).
- **Transition** = every accession year, plus any end year that is not itself an accession year (interregnum, terminal year, coronation lag).
- **One entry per reign, not per person**: statements that touch or overlap merge (a title change); a gap between them is a deposition, and both transitions count.
- **Item identity** is `<deck-stem>|<century>`, never the digit string: bare strings collide between realms. The digits ship in a parallel `digits` array.
- **Manual overrides are sourced**: `corrections:` patches a year, `exclude_people:` removes a person, `extra_cards:` adds a card that is not a century. `reason` and `source` are required, and stale entries are reported.
- **Reign tables** (`deck-monarch-tables`): one row per digit, as xlsx and as a JSON sidecar for the quiz preview. A table is refused when today's fetch no longer reproduces the shipped deck.
- **Quality gates** for a new deck: date coverage ≥ 70%, about 15 holders or fewer per century.
- Status: 37 decks. Best unbuilt candidate: Pope (`Q19546`).
- Config fields, the Wikidata survey, known data-quality gaps: [`docs/design/monarchs-pipeline.md`](docs/design/monarchs-pipeline.md).

### 4. Shakespeare Passages (`deck-shakespeare`)
- Source: Folger Digital Texts API (`folgerdigitaltexts.org`)
- Output: YAML catalogue + xlsx of monologue passages (character, play, line count, full text)
- Config: list of play codes (e.g. `Ham`, `Mac`) and `min_lines` threshold
- Caching: raw HTML responses cached locally under `cache/folger/`; segments under `cache/folger/segments/`
- Catalogue includes `meta` block with `total_passages` and `total_lines`
- Core 10-play config (`configs/shakespeare/core_plays.yaml`): Hamlet, Macbeth, King Lear, Othello, The Tempest, Romeo and Juliet, A Midsummer Night's Dream, The Merchant of Venice, Julius Caesar, Richard III — 163 passages, 4,673 lines

### 5. Monologue Archive Passages (`deck-monologue-archive`)
- Source: monologuearchive.com (static HTML, scraped with `requests`)
- Output: YAML catalogue + xlsx of monologue passages (playwright, play, character, type, lines)
- Config: list of `{slug, name}` entries — slug matches URL pattern `/{letter}/{slug}.html`
- Caching: author index pages under `cache/monologue_archive/`; individual passages under `cache/monologue_archive/passages/`
- Filters out external `list-group-item active` links that share the same CSS class as internal entries
- Core config (`configs/monologue_archive/core_playwrights.yaml`): Christopher Marlowe, Ben Jonson — 23 passages, 850 lines

### 6. Famous Artworks (`deck-artworks`) — *built* (5,552 works shipped)
- Source: Wikidata SPARQL, works with creator and image, ranked by sitelinks (fame proxy); also curated-QID and collection modes.
- Output: a two-card-per-work deck (`<QID>|title`, `<QID>|creator`) for the quiz's `image-mc` mode, WebP images, baked multiple-choice distractors, and a `sitelinks` array.
- Identity is the QID, so a new image or a corrected label never strands history.
- **Creator corrections** are sourced, like the monarch ones. One question never offers two spellings of one name.
- ⚠ **A plain `--refresh-metadata` drops shipped works** that upstream has reclassified. Use `--cache-only` for a re-export that must not change the work set.
- **In progress**: `keep_works:` block (branch `feat/artworks-keep-works`). Main open risk: image licensing.
- **Canon coverage** (2026-08-03): 1,083 works in the index of *Art: The Definitive Visual Guide* are absent from the deck.
- See [`docs/design/artworks-pipeline.md`](docs/design/artworks-pipeline.md) and the quiz's [`artwork-mc-mode.md`](../memory-quiz-app/docs/design/artwork-mc-mode.md).

### 7. Equations (`deck-equations`) — *built*
- Source: **hand-curated** LaTeX in `configs/equations/{statistics,physics,mathematics}.yaml` (an article's wikitext holds every `<math>` on the page with nothing marking *the* formula — that choice stays human). Corruptions, by contrast, are **generated**.
- Output: emits **directly to the quiz artifact seam** — a `deck_type: equations` / `mode: error-spot` deck with baked MathML and, per equation, a pool of **verified single-token corruptions** (`{id, i, to, type}`) plus `bad_pairs`. sympy *proves* each corruption non-equivalent (fails closed); `normalise.py` rewrites real notation (`P(A\mid B)`, `\operatorname{Var}`) into a sympy-parsable form **for verification only**. Consumed by `memory-quiz-app`'s `error-spot` mode.
- Split: one config → **two decks** (2-error / 1-error) by supportable error count (`classify`), disambiguated by `poem_title`. Key stability: item = canonical LaTeX, so retuning the engine, retiring a type, or an equation moving between decks never strands FSRS history.
- See [`docs/design/equations-pipeline.md`](docs/design/equations-pipeline.md).

### 8. Vocab — eight languages (`deck-vocab`) — *built* (41,161 words)
- Source: **wordfreq** ranking joined to **CC-CEDICT** (Chinese, CC-BY-SA 4.0) or **Wiktionary** via kaikki.org (the other seven). wordfreq has no Swahili, so that deck counts open corpora. Chinese also takes the HSK 3.0 lists.
- Output: the quiz's `matching` decks. `source: manual`; committed data, assembled offline and deterministically.
- Pipeline: rank → route each word to *clean* or *needs-LLM* → audited LLM adjudication → `--merge` → `build`. The committed audit is the durable record of every adjudication.
- **Glosses are unique per frequency band**, not deck-wide: a round shows words of one band only.
- **Identity**: `<deck stem>|<word>` (the bare word made German and Polish *ich* one card). `build` takes `config_path` and `license` from the config.
- Word-table data (cognates, IPA, semantic class, etymology line) is display only and never moves `config_hash`.
- Sizes: Chinese 7,711; Polish 4,920; Hebrew 4,861; Turkish 4,815; Indonesian 4,802; German 4,794; Swahili 4,736; Arabic 4,522.
- See [`docs/design/vocab-pipeline.md`](docs/design/vocab-pipeline.md) and the quiz's [`matching-mode.md`](../memory-quiz-app/docs/design/matching-mode.md).

### 9. Musical Themes (`deck-themes`) — *built* (899 cards over 6 decks)
- Source: the **MTD** (Musical Theme Dataset, AudioLabs Erlangen) — 2,067 themes digitised from Barlow & Morgenstern's *Dictionary of Musical Themes* (1948). A theme here is an **editorially-chosen theme**, not a mechanical incipit, which is what makes it a study unit at all; no other open source segments themes at this scale. The 2.6 GB archive is unpacked under `cache/mtd/` (gitignored); only `data_SCORE_XML` + `data_META` are read — the CSV note list merges ties and disagrees with the notation on 566 of the 2,067 themes.
- Output: emits **directly to the quiz artifact seam** — a `deck_type: themes` / `mode: notation-spot` deck plus **MEI asset files**, which `memory-quiz-app` engraves with Verovio at display time (a wrong note cannot be produced by editing engraved markup, so it is rendered rather than baked).
- Corruptions are pitch moves, accidentals, and rhythmic re-splits of an adjacent **pair** (a bar that no longer adds up would leak the answer through note spacing). Verification is **structural, not algebraic** — no sympy, no pool cache, no engine version — and fails closed on a no-op, a respelling, a changed measure total, or a claim/effect mismatch.
- Key stability: `item` is `MTD|<id>`, never the notation. MTD ships corrected encodings, so keying on notes would strand history the first time a wrong pitch was fixed upstream; redrawing the period bands moves a theme between decks with no effect on its FSRS history.
- **Selection is the design decision.** Beethoven alone is 27% of MTD and ten composers are 73%; uncapped, every fourth card is Beethoven and the deck teaches one catalogue. `max_per_composer: 40` takes 2,067 → 899.
- ⚠ **Licensing is unresolved and blocks publishing the derived MEI**: the archive LICENSE grants CC-BY to six folders and does **not** name `data_SCORE_XML`, the one this reads. Probably an oversight, but an oversight is not a grant — confirm with the authors.
- See [`docs/design/themes-pipeline.md`](docs/design/themes-pipeline.md) and the quiz's [`notation-mode.md`](../memory-quiz-app/docs/design/notation-mode.md).

### 10. Paper MCQs (`deck-papers`) — *built* (1,200 cards over 29 decks)
- Source: a scientific paper, read by an LLM session directly from the PDF. One paper is one deck.
- Output: a `deck_type: paper` / `mode: text-mc` deck, `source: manual`. Rules: `configs/papers/policy.md`.
- **The quote is the check.** Nothing can re-derive a question, so each card carries a verbatim sentence and `build` fails when the source text does not hold it.
- **Identity is authored**: `<doi>|<qid>`, append-only, never the stem.
- **Density is measured, not capped**: one card per distinct finding, with a warning below 75% coverage of `claims.jsonl`.
- `source.txt` is gitignored (third-party text), so a fresh clone must extract it again. Extraction quality decides whether quotes match.
- Intake: 3 papers per 7 days, set in the quiz's `study.json`.
- Design reasons, extraction traps, batch history: [`docs/design/papers-pipeline.md`](docs/design/papers-pipeline.md).

### 11. Company MCQs (`deck-companies`) — *built* (1,319 cards over 133 decks)
- Source: a dated research snapshot of one company, rendered from the dossier. One company is one deck.
- Output: a `deck_type: company` / `mode: text-mc` deck, `source: manual`. Rules: `configs/companies/policy.md`.
- **The source goes out of date.** Each audit row carries a `checked` date, and `--stale` reports cards past `recheck_months` (a warning, not a failure).
- **A volatile fact on a shipped card fails the build** (cash, revenue, headcount, runway, total raised). A single funding round is durable.
- **Density** is measured against durable facts only.
- **`group` is `Companies`, never `Papers`**, which would enrol the deck in the quiz's daily gate.
- **Memory scenes**: one anchor image per company, Major System pegs for numbers, one story per deck, one picture per scene. Default renderer: Gemini Lite.
- Status: 133 decks, 1,319 cards. Three grouped dossier entries have no cards yet.
- See [`docs/design/companies-pipeline.md`](docs/design/companies-pipeline.md) and [`docs/design/scene-images.md`](docs/design/scene-images.md).

### 11b. Person MCQs (CoevCon attendees) — *built* (2026-11-17/18)
- Source: one sourced dossier per person (`career_planning/research_notes/CoevCon attendees/`), from a 20-agent research pass over 33 speakers and 96 other attendees. One person is one deck.
- Rides `deck-companies` (`deck_type: person`, `artifact_prefix: people`); the quote check, volatility refusal and `checked` dates carry over unchanged. Data lives in the private `career_planning/coevcon_deck/`, never here.
- **Etymology pilot**: memory-scene anchors and place images come from the meaning of names (Norman → "north man" → VIKING), each with a cited source, instead of from sound. `person_mnemonics` enforces the sources and writes the etymology into the scene text the quiz shows. A test of whether meaning-based images beat sound-based ones before wider use.
- Built: 66 decks / 1,227 cards (4 organizers, 28 speakers, 34 attendees); every deck passes the check with no FAIL or WARN. Refused facts carry `cardable: false` plus a `reason` and leave the coverage denominator.
- Quiz: the `CoevCon` priority collection in its own window (Quiz CoevCon.app), uncapped (all cards new at once), local-only artifacts.

### 12. Source-file MCQs (`deck-code-mcq`) — *built*
- Source: one source file of a work repo, read by an LLM session. One file is one deck.
- Output: a `deck_type: code` / `mode: text-mc` deck. Rules: `configs/code/policy.md`; the checks come from `papers.py`.
- **Purpose**: `code-drill` proves that a file was read; a deck tests that it is understood.
- **Every function must carry a card, or `build` fails.** Coverage comes from the file's AST and from where each quote lands.
- **The data never enters this repo**: cards quote work-repo source, so they live in the gitignored `code-drill/decks/`.
- **A deck follows the file's AI notes.** A changed file must have every card reviewed before `reviewed_sha256` is reset; `--prune` removes dead cards but does not count as a review.
- Open: R files need an R parser for the coverage check.
- See [`docs/design/code-mcq-pipeline.md`](docs/design/code-mcq-pipeline.md).

### 13. County acronyms (`deck-counties`) — *built* (Michigan, 2026-10-11)
- Source: user's sheet acronym rows (one per atlas group) + global-geo-atlas `results/sheet_rows/<state>.facts.json` (seat, largest city, towns, group per county) + atlas county geometry.
- `curate STATE --rows TSV` → `configs/counties/<state>.yaml` (`align` DP splits each acronym into `[piece, name]` pairs); **hand-fix, commit** — re-curate overwrites. `build STATE` → 3 decks into the quiz repo:
  - `<stem>_pieces` (`county-acronym`, text-mc): one card per piece, `marks` = highlighted slice; distractors = names the piece fits → same initial → pool.
  - `<stem>_seats` (`county-seat`, text-mc): seat card per county + largest-city card when different.
  - `<stem>_map` (`county-map`, type-in): Pillow-rendered county map per group (red highlight, lossless WebP) → lowercase acronym.
- Items positional (`counties:MI|piece|g01|p03`) — inserting a piece shifts later identities.
- Michigan: 25 groups → 166 piece / 111 seat (83 seat + 28 largest) / 25 map cards. Hand fixes: Houghton Lake split, Oakland largest = Troy (atlas CSV has South Lyon 128,071), Mount Clemens / Greilickville spellings.
- Open: remaining 49 states (atlas draft rows exist for all).
- See [`docs/design/counties-pipeline.md`](docs/design/counties-pipeline.md).

### 14. Grammar tables (`deck-grammar`) — *built* (20 Latin decks, 1,892 cards, 2026-10-22)
- **Verbs** — one deck per conjugation class: Wheelock's models portō, moneō, dūcō, capiō, audiō; each irregular its own class — sum, possum, volō, eō, ferō, fīō, edō. Pages: indicative act/pass, subjunctive act/pass, imperative & non-finite (participles in dictionary form); active-only verbs 3 pages. 1,352 cards.
- **Nouns** — one deck per declension (Wheelock's models: porta, agricola; amīcus, fīlius, dōnum, puer, ager, vir; rēx, corpus, cīvis, urbs, mare, vīs; frūctus, cornū, domus; diēs, rēs). 229 cards.
- **Pronouns** — personal & reflexive (ego, tū, suī); demonstratives (hic, ille, iste, ipse, is, īdem); relative, interrogative & indefinite (quī, quis, aliquis, quīdam, quisque). 311 cards. Possessives wait with the adjectives.
- Source: Wiktionary via kaikki.org → `configs/grammar/latin_*.yaml`; second source = rules (conjugation and declension endings, Wheelock tables, compound pronouns derived from their bases). Build refuses any disagreement or absence. Each deviation from Wiktionary's first variant is a registry entry with a reason (choose / respell / exclude / anceps); Wiktionary's other variants stay valid and are never offered as wrong forms.
- Item = tag identity `<lang>:<word>|<tag>`, never the form. portō kept its config path and its first 36 items.
- See [`docs/design/grammar-pipeline.md`](docs/design/grammar-pipeline.md).

### 15. History dates (`deck-history-check`) — *grid complete* (432 of 432 cells, 74,312 dates, 2026-11-13)
- **World grid**: topic cells (region × theme × period) of dated events with Major System pegs and scenes, built by agents with the `history-cell` skill. **Complete**: 432 of 432 cells, 74,312 dates (2026-11-13). Next: the fix pass listed in `grid.md`.
- **City timelines**: one city × its own eras, same pegs and scenes, skill `city-timeline`. *In progress*: 109 cities, 658 eras, 98,592 cards (2026-12-24). Tiers 1–3 and Groups A–D are complete; Group E (29 cities and 11 groups of ruins) is approved, and its first five cities are built.
  - **Scope**: the area is one named unit of today's metropolitan area. IN = an explicit list of city subjects. OUT = acts of a higher government while it sits in the city.
  - **Three lists per era file**: `dates` (cards), `world_refs` (events a world cell already holds), `out_refs` (events the OUT rule leaves out, with a reason). No event is a card twice.
- `deck-history-check` checks pegs, scenes and references; `deck-history-dups` reports reworded duplicates. There is no quiz artifact yet.
- Rules: `configs/history/policy.md` (grid), `configs/history/cities.md` (cities). Waves and open items: `configs/history/grid.md`, [`docs/history/city-waves.md`](docs/history/city-waves.md). Design: [`docs/design/city-timelines.md`](docs/design/city-timelines.md).

### Exploration: vocabulary from dense texts (2026-12-24)
Learn deck words from coherent text instead of a list. Used for Polish: 23 poems cover 90.5% of the deck (`configs/vocab/poems/polish/`, Word file from `scripts/build_vocab_poems.py`). Undecided for the other languages.
- **Written poems work as a format**: three poems covered every target word (Chinese top 100, German top 300, German 3000–3100 without cognates). Their effect on recall is not tested.
- **Real literature is about as dense**: the *Duineser Elegien* bring one off-deck word per 8 words, against one target word per 7 in the 3000–3100 poem. They rank 10th of 22 literary texts for variety; *Der Tod in Venedig* ranks first.
- **Before any build**: compare recall from a poem with recall from the matching deck on similar word bands.

Method, full table and the poems: [docs/design/vocab-in-context.md](docs/design/vocab-in-context.md).

## Output
Excel `.xlsx` workbook, two sheets:
- Detail sheet — one row per entry with initials and chunk acronym highlighted on first row of each chunk
- Summary sheet — one row per chunk with acronym only

## Retention method — why acronym cueing

Design rationale for what this repo emits; the quiz that consumes it (display, scoring, FSRS, web/desktop/PWA surfaces) lives in [`memory-quiz-app`](../memory-quiz-app/PRD.md).

**Goal**: given an acronym line as cue, test recall of the full line, fast enough to scale to large texts (Bible ~31k verses, Homer ~15k lines).

| Method | Speed | Tests recall? | Notes |
|---|---|---|---|
| Full line typing | Slow | Yes, strongly | 50–80 keystrokes/line; impractical at scale |
| Self-rating (think → reveal → rate) | 1 keypress | Yes, if honest | Anki's default; relies on user not fooling themselves |
| First-word typing | Fast | Yes, adequately | First word strongly predicts line recall |
| Multiple choice | 1 keypress | Weakly (recognition) | Poor retention signal |
| **Blindman's bluff** (selected) | 1 keypress | Yes, objectively | Below |

**Blindman's bluff**: first letter of each word shown, rest underscored, one random non-pinned letter revealed — correct 80–90% of the time, wrong 10–20%; words of 5+ alpha chars also pin every 4th position as an anchor. Task: name the word carrying the wrong letter, if any. Single keypress, no self-rating honesty problem, forces letter-level recall, scales to any text size. Its weakness is that 80–90% of trials are clean, so "always answer none" scores well without recall — hence asymmetric health costs (miss 3, false alarm 1) and distractors that are plausible rather than visually obvious.

**Distractor letter sources**, by relevance: visual confusion matrices (Bouma 1971, Townsend 1971 — b/d, m/n, rn/m) > phonetic similarity (subvocalised poetry) > OCR error corpora (machine, not human, vision) > keyboard adjacency (distractors are generated, not typed).

**Prior work**: no known tool combines acronym cueing with adversarial partial-letter reveal. Nearest: vanishing cues (Glisky et al., 1986 — structurally the reverse); error-detection reading tasks (comprehension, not recall); signal detection theory (the 80/20 setup is formally yes/no detection — d′/criterion would give rigorous per-card scoring); retrieval-practice/testing-effect literature (supports forced recall).


## Non-goals
- Quiz UI, scoring, SRS (all in `memory-quiz-app`)
- Theme *segmentation* — MTD's 2,067 are taken as given; finding themes in a full score is a research problem, not this repo's
- Automatic publishing / sharing
- Non-English **sources**, except German Wikisource poetry (Rilke, *Duineser Elegien*). Chinese vocab is glossed from CC-CEDICT, German/Polish vocab from Wiktionary via kaikki.org extracts, not scraped
- Figure-bearing paper cards — `deck-papers` is text-only; `doc2md`'s paper pipeline already extracts figures with captions if that changes

## Success criteria
- All 31+ award configs produce correct `.xlsx` outputs
- Acronyms match independently verified initials
- CLI runs end-to-end without errors on clean install
- Shakespeare pipeline downloads and caches all passages from configured plays
- `deck-export` artifacts load in the quiz with item strings byte-identical to live generation (FSRS keys preserved)
- `deck-companies` refuses a volatile card outright and reports every card past its `recheck_months` — the deck never asserts a number that will go false unnoticed
