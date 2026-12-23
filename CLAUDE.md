# CLAUDE.md — memory-deck-generator

Generates Excel acronym tables and per-deck JSON artifacts (`deck-export` → `data/decks/`) from Wikidata, Wikisource, Gutenberg and curated sources.

**The spaced-repetition quiz (FSRS-6 + PWA) lives in the separate `memory-quiz-app` repo**, joined only by the `data/decks/*.json` artifacts. This repo is generator-only and never imports the quiz.

## Where things are

- [PRD.md](PRD.md) — purpose, output, key rules and status per pipeline.
- **Before you change a pipeline, read its doc below**: the traps are there, not here.
- [docs/modules.md](docs/modules.md) — one row per module. Read the row before you edit the module.
- **Keep this file and the PRD short.** Dated history, experiments and wave logs go in the pipeline's doc; city waves go in [docs/history/city-waves.md](docs/history/city-waves.md).

## Pipelines

| CLI | Makes | Main modules | Doc |
|---|---|---|---|
| `deck-acronyms` | Award laureate initials | `cli`, `wikidata`, `chunker`, `acronym` | [awards-and-poetry](docs/design/awards-and-poetry.md) |
| `deck-poetry` | Per-line acronyms | `poetry_cli`, `poetry_parser`, `gutenberg`, `wikisource` | [awards-and-poetry](docs/design/awards-and-poetry.md) |
| `deck-monarchs`, `deck-monarch-tables` | Transition digits per century; reign tables | `monarchs`, `reign_tables`, `corrections`, `coverage`, `derive_positions`, `country_registry` | [monarchs](docs/design/monarchs-pipeline.md) |
| `deck-shakespeare`, `deck-monologue-archive` | Monologue catalogues | `folger`, `monologue_archive` | PRD §4–5 |
| `deck-artworks` | `image-mc` deck + WebP | `artworks`, `artwork_images`, `artwork_mnemonics`, `distractors` | [artworks](docs/design/artworks-pipeline.md) |
| `deck-equations` | `error-spot` deck | `equations`, `corruptions`, `normalise` | [equations](docs/design/equations-pipeline.md) |
| `deck-themes` | `notation-spot` deck | `themes`, `theme_corruptions` | [themes](docs/design/themes-pipeline.md) |
| `deck-vocab` | `matching` decks, 8 languages | `vocab`, `vocab_kaikki`, `vocab_lemmas`, `vocab_arabic`, `vocab_swahili`, `vocab_indonesian`, `vocab_ipa`, `vocab_ipa_rules`, `vocab_etymology`, `vocab_families` | [vocab](docs/design/vocab-pipeline.md) |
| `deck-papers` | Paper MCQs | `papers` (shared MCQ checks) | [papers](docs/design/papers-pipeline.md) |
| `deck-companies` | Company and person MCQs, scenes | `companies`, `company_mnemonics`, `company_snapshot`, `person_mnemonics`, `scene_images` | [companies](docs/design/companies-pipeline.md), [scene-images](docs/design/scene-images.md) |
| `deck-code-mcq` | Source-file MCQs | `code_mcq` | [code-mcq](docs/design/code-mcq-pipeline.md) |
| `deck-grammar` | Latin `grammar-table` decks | `grammar`, `grammar_nominal`, `grammar_kaikki` | [grammar](docs/design/grammar-pipeline.md) |
| `deck-counties` | 3 county decks per state | `counties` | [counties](docs/design/counties-pipeline.md) |
| `deck-history-check`, `deck-history-dups` | Checks world-grid cells and city timelines | `history_dates`, `history_dups` | [grid](configs/history/grid.md), [cities](configs/history/cities.md), [city-timelines](docs/design/city-timelines.md) |
| `deck-export` | Every generated deck → `data/decks/` | `deck_export` | PRD "Refreshing decks" |

## Rules that protect study history

The quiz keys FSRS on `sha256(item)[:16]`, on the item text alone. A changed item string silently loses its history.

- **An item is an identity, never the displayed content**: `<doi>|<qid>`, `<QID>|title`, `<deck-stem>|<century>`, a tag. Reword the display freely; never change the identity.
- **`qid`s are append-only.** A dropped card leaves a hole. Reconcile with the committed file before an LLM re-run; never renumber.
- **`source_id`, `namespace`, `lemma_key` never change** once a card has been studied. County items are positional: an inserted piece shifts every later one.
- **A bare `deck-export` clears `data/decks/` and re-fetches everything live.** Use `--only <glob>` for a subset; it keeps `order` and `config_path`. Use `--cache-only` when the artwork set must not change.
- **Do not export from a git worktree**: it stamps the worktree path into `config_path`.
- **`config_hash` covers the config bytes only.** A comment edit in a config moves it; a change in generator behaviour does not, so re-export after one.
- **Deleting a config leaves its built deck behind**, and the orchestrator copies it on to the quiz. Delete the artifact from the output directory first.
- **Bump the engine version** when you change cached logic: `_META_ENGINE_VERSION` (artworks fetch), `_POOL_ENGINE_VERSION` (equation corruptions), `_LEXICON_VERSION` (kaikki parse).
- In `deck_export.py`, the `if __name__ == "__main__"` guard must stay the last statement.

## Curated decks (`source: manual`)

`deck-vocab`, `deck-papers`, `deck-companies`, `deck-code-mcq`, `deck-counties` and `deck-grammar` assemble committed data offline. `deck-export` and the orchestrator's sync neither build nor delete these decks. Copy an artifact to the quiz repo by hand unless the CLI writes there directly (see its doc).

- **MCQ quotes are the check**: `build` fails when a quote is not in the source text. Fix the quote or the extraction, never the check.
- **`group: Papers` only on paper decks.** That string is the quiz's daily gate and intake key. Companies use `Companies`, code uses `Code`.
- **A volatile company fact on a shipped card fails the build.**
- **Private data never enters this repo**: code cards live in `code-drill/decks/`, person decks in `career_planning/coevcon_deck/`.
- **Generated configs are not hand-edited**: for grammar, fix `sources/*.yaml` or the rules, then `--import`. For counties the reverse holds: hand fixes live in the config, and `curate` overwrites them.
- **Scene pictures: draw first, build after.** The first build records the renderer, and later builds keep it.
- A loop over `configs/companies/*.yaml` must skip `*.mnemonics.yaml`.

## Other notes

- Manual corrections (monarchs, artworks) need `reason` and `source`; stale ones are reported.
- **A missing ruler is not always a missing digit**: check before you `add` a correction.
- Wikimedia returns 403 for the default `requests` user agent and for placeholder ones; use a real identifying URL.
- `Monarch.wp_title` (SPARQL sitelink) is the join key of the coverage checker.
- Folger responses are cached under `cache/folger/`, segments under `cache/folger/segments/`.
- Excel output has two sheets: Detail (one row per entry) and Summary (one row per chunk).
- Only `results/*.xlsx` is gitignored; `results/<script>/` analysis output is tracked.
- ⚠ Musical themes: the licence of `data_SCORE_XML` is unresolved. Do not publish the derived MEI.

## ⚠ Wikimedia is blocked — open a window before fetching pipelines

`productivity-guardian` blocks Wikimedia at the **pf layer, by IP**. Every language edition and
sister project (wikidata, wikisource, commons, mediawiki) CNAMEs to `dyna.wikimedia.org` → one
anycast text-lb IP, so `query.wikidata.org` and `de.wikisource.org` go down with `wikipedia.org`.

```sh
cd ~/Documents/Projects/productivity-guardian && ./Scripts/wiki_open.sh -m 120
```

Expires on its own; `--close` ends it early, `--status` shows it.

**Needs the window:** `deck-acronyms`, `deck-monarchs`, `deck-monarch-tables`, `deck-artworks`
metadata, `deck-registry-generate`, `deck-coverage-check`, `deck-derive-positions` (all Wikidata
SPARQL); `deck-poetry` on a Wikisource config (Rilke Duino Elegies); `wiki_api.py` article links.
A bare `deck-export` re-fetches **every** deck from live sources, so it needs one too.

**Does not:** `artwork_images.py` downloads (`upload.wikimedia.org`, separate IP), anything served
from `cache/` (`cache/wikisource/`, `cache/artworks/`, `cache/artworks_meta.json`), `deck-export
--cache-only`, and the curate-then-assemble pipelines (`deck-vocab`, `deck-papers`, `deck-equations`,
`deck-themes`) which are offline by design.

Do not "fix" a fetch failure by editing a config or a correction — a blocked window looks like
missing upstream data, and `stale_corrections` / `check_against_deck` will read it that way.
