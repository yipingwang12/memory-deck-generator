# Design — Famous Artworks pipeline (`deck-artworks`)

*Status: **built + scaled (2026-07-24)**. Wikidata → famous artworks → downsized WebP assets +
a two-card artifact with baked multiple-choice distractors, over the `deck-export` seam. Quiz
side: [`memory-quiz-app/docs/design/artwork-mc-mode.md`](../../../memory-quiz-app/docs/design/artwork-mc-mode.md).
**`artworks_famous` grown 290 → 5,552 works (10,867 cards)** — broadened media (painting +
sculpture + drawing + print + photograph), fame floor sitelinks ≥5, a checkpoint of the deep
catalog (extendable to the 10k cap; download is Commons-rate-limited, see below).*

### Scaling additions (2026-07-24)
- **Multiple media types**: `instance_of` is a list; `fetch_artworks` runs one query per type and merges.
- **Sitelink-band fetching**: a whole-catalog `ORDER BY DESC(sitelinks)` overflows WDQS's 60 s
  limit (flaky 504s well before), so `fetch_artworks` sweeps narrow `_sitelink_bands` (no ORDER
  BY) and sorts/limits client-side. Bands that fail after retries are skipped, not fatal.
- **Retry with backoff** (`wikidata._sparql_session`): 5xx/429/timeout/**truncated-JSON** retried.
- **Robust date parse**: a P571 'unknown value' (genid URL) → `inception=None`, not a crash.
- **Parallel downloads** (`deck_export`, thread pool, `image_workers`): Commons still caps the
  *successful* rate ~15–40/min per IP via 429s (backoff-paced), so 10k images take hours —
  **resumable** (cache keyed by QID). **`cache_only: true`** exports a checkpoint deck from the
  already-downloaded images without fetching more (how the 5,552 shipped). Thumbnail hint width
  dropped 1024 → `2·image_px` (smaller/faster).

## Goal
Produce committed artwork decks for the quiz's image + multiple-choice mode: for each famous
artwork, its **title**, **creator**, a **downsized image file**, and **baked distractors** for
both attributes. The quiz never fetches or generates at study time — this pipeline bakes
everything into `data/decks/*.json` + `data/decks/assets/<deck>/*.webp`.

## Data volume (live Wikidata survey, 2026-07-17)
`instance of painting (Q3305213)` with **both** creator (P170) and image (P18): **381,330**.
Fame tail (fame = `wikibase:sitelinks`, i.e. # of language Wikipedias linking the work):

| sitelinks ≥ | count | character |
|---|---|---|
| 50 | 14 | the absolute icons (Mona Lisa 146, Starry Night 76, Guernica 70…) |
| 30 | 104 | unmistakable masterpieces |
| ~20 | ~350 (interp.) | very famous |
| 10 | 1,533 | famous → art-history known |
| 5 | 4,916 | broad, includes lesser-known |

A `min_sitelinks` (or top-N) config knob sets deck size directly. Image sizing (WebP ~400–500px
≈ 25 KB): 104 works ≈ 2.5 MB, 1,500 ≈ 37 MB, 5,000 ≈ 125 MB on disk. The PWA caches only
studied decks (see quiz doc), so the phone footprint is a fraction of this.

## Locked decisions (from scoping)
| Decision | Choice |
|---|---|
| Source | Wikidata SPARQL, ranked by `wikibase:sitelinks`; config knob for threshold / top-N |
| Image format | Download from Wikimedia Commons → downsize to ~480px **WebP** (~25 KB), store as files |
| Asset layout | `data/decks/assets/<deck>/<QID>.webp`, referenced by relative path from the JSON |
| Distractors | **Baked at export**, 4 choices, same-domain bias, **deterministic** (seeded by QID), no near-duplicate spellings |
| Card expansion | Artifact `items` expanded **2× per artwork** (`<QID>\|title`, `<QID>\|creator`) |
| Licensing | Restrict to **freely-licensed** images (see risks) |

## Config schema (`configs/artworks/famous.yaml`)
```yaml
deck_name: "Famous Paintings"
group: "Artworks"
source: wikidata            # wikidata | curated | collection
instance_of: [Q3305213]     # painting; extensible (sculpture Q860861, …)
min_sitelinks: 30           # fame threshold  (wikidata mode)
limit: 150                  # optional top-N cap
# curated mode:    works: [Q12418, Q45585, ...]
# collection mode: collection: Q19675      # P195, e.g. the Louvre → one deck per museum
image_px: 480
distractors:
  count: 4
  same_creator_bias: true   # title-card distractors prefer same movement/era; creator-card same period
```
All three source modes emit the identical artifact shape — only how the QID set is chosen differs.

## Pipeline modules (new, under `src/deck_generator/`)
| Module | Role |
|---|---|
| `artworks.py` | `fetch_artworks(config)` — SPARQL for QID set (fame / curated / collection); returns `Artwork(qid, title, creator, creator_qid, image_url, sitelinks, movement, inception, license)`. **Dedups by QID**; license filter. |
| `artwork_images.py` | `fetch_image(url)` → cache raw under `cache/artworks/`; `downsize(raw, px) -> webp_bytes`. Exponential-backoff Commons fetch. |
| `distractors.py` | `build_choices(artworks, attr, n, bias, seed=qid)` → per-artwork option list incl. the correct answer; **deterministic** (seeded by QID, no RNG state), so re-export is byte-stable and testable. Guards against duplicate options (shared titles / dominant creators). |
| `artworks_cli.py` | `deck-artworks` entry point. |

## Export seam (`deck_export.py` extension)
`deck-export` gains artwork handling: for each artwork deck it writes the expanded
two-card JSON **and** copies the downsized WebP assets into `data/decks/assets/<deck>/`.
- **`items` are `<QID>|<attr>` strings**, byte-identical across runs given the same QID set →
  the quiz's FSRS `item_key = sha256(item)[:16]` is preserved. Re-ranking that *adds* works
  leaves existing works' keys intact; only dropped/added QIDs retire/mint keys.
- **Answer-text and distractor changes do NOT strand history** — the key is `QID|attr`, not the
  answer. This is the key contrast with monarch digits (keyed on the digit string), and means
  the artwork mode needs **no `recovery.py` path** on the quiz side.
- **Clear/rebuild:** a bare `deck-export` run clears `data/decks` — the **assets dir must
  be cleared and rebuilt in lockstep** with the JSON (and the orchestrator's Dagster `decks`
  sync must carry `assets/` alongside the JSON). `--only <glob>` refreshes an artwork deck +
  its own asset subfolder, leaving others untouched. `config_hash` still covers config bytes
  only, so a generator-behaviour change is invisible — re-export after any change (same caveat
  as every other deck).

## Testing
- `fetch_artworks` against a recorded SPARQL fixture; dedup + license filter.
- `build_choices` determinism (same seed → same options) + no-duplicate-option guard.
- `downsize` output is WebP within target px / size.
- Artifact byte-stability: same config → identical `items`/`labels`/`choices` bytes.

## Creator corrections (2026-07-25)

A creator card is only as good as P170, and P170 fails two ways. Both are patched by a sourced
`corrections:` block in the config, sharing the provenance contract with the monarchs pipeline
(`corrections.py`: mandatory `reason`/`source`, raise-don't-skip, staleness reporting).

**1. Several creators, no way to choose.** 131 of 5,552 shipped works (2.4%) carry more than one
P170. These are not data errors — Laocoön has three Rhodian sculptors, the Ghent Altarpiece two
van Eyck brothers, the Siegessäule six sculptors plus its architect. No Wikidata field settles
which one carries the work: rank is already applied by `wdt:` (0 works had a single preferred
statement), P84 `architect` covers 11 and is *actively wrong* for sculpture (it would replace
Chillida with the site architect on *Peine del Viento XV*), and 85 have no signal at all. So all
111 with a creator card were adjudicated by hand against their Wikipedia lead: 64 have a
principal creator, 39 answer with the credited set, 8 have no answerable creator.

**2. A plainly wrong statement.** Q4429116 "The Magpie" credits Picasso on a Monet painting —
the item's own description and image file both say Monet. Same mechanism, `action: set`.

Two knock-on design points:

- **Joint answers need joint distractors.** A two-name answer among three one-name options is
  pickable on shape alone, which would test spotting an ampersand rather than recognising the
  artwork. `distractors._rank` matches shape before era on creator cards, falling back when the
  deck has too few of a kind.
- **The pick must be deterministic.** The old dedup kept whichever row SPARQL returned first,
  and WDQS guarantees no ordering without `ORDER BY` — so a re-export could silently flip a
  card's answer while its `item_key`, and so its FSRS history, stayed put. `_principal_creator`
  now picks the lowest QID: still arbitrary, but *fixed*, and `stale_corrections` reports every
  work answered that way so new ambiguity surfaces instead of passing silently.

Corrections rewrite only the answer text, never the item string (`<QID>|creator`), so applying
one preserves the card's review history in the quiz — the property this key scheme was chosen
for. `action: exclude` does drop the creator card (the title card is kept), which parks that
card's history; because the key derives from the QID, re-including the work later restores it.

## Metadata cache (2026-07-25)

`fetch_artworks_cached` persists the fetch to `cache/artworks_meta.json`, keyed by a hash of the
query-affecting config plus `_META_ENGINE_VERSION`. The banded sweep is ~60 SPARQL queries
(12 sitelink bands x 5 media types) and dominated an export at ~10 of its ~12 minutes — while
being entirely invariant to what actually changes between runs (a creator correction, a
distractor tweak). Same pattern as `deck_export`'s `cache/equation_pools.json`, and the same
central lesson: **a stale cache that silently serves old data is worse than a slow rebuild.**

Three deliberate choices follow from that:

- **The key is built by exclusion, not inclusion.** `_NON_FETCH_KEYS` names the config keys that
  provably cannot change the query (`corrections`, `distractors`, `image_*`, `deck_name`,
  `group`); everything else contributes to the hash. So a config knob added later busts the cache
  by default rather than being silently ignored. An include-list would fail the other way — the
  dangerous way — the first time someone adds a filter and forgets to register it.
- **Bump `_META_ENGINE_VERSION` when the fetch or its parsing changes** — the query shape,
  `_BAND_EDGES`, `_is_unresolved`, `_principal_creator`, `_year`, or the `Artwork` fields.
  Without it, a parser fix keeps serving results produced by the old parser.
- **Hits are logged, not silent.** Served-from-cache is exactly the state where a wrong answer
  looks like a fast one, so the export prints the entry key and engine version. `--refresh-metadata`
  (on both `deck-export` and `deck-artworks`) bypasses the read and rewrites the entry — the
  escape hatch for when upstream Wikidata itself has moved.

Cache failures are never fatal: an unreadable or unwritable cache degrades to a live fetch,
because a broken cache must not be able to break an export.

## Open questions / risks
- **Image licensing (must-resolve).** Commons images vary — most pre-20th-C paintings are
  public domain (author died >70y), but modern works (Guernica, Klimt's *The Kiss*) may be
  non-free. Filter by license metadata and/or `inception`/creator death date; a famous but
  non-free image should be **dropped from the deck**, not shipped. Decide the exact rule.
- **Fame proxy imperfections.** `wikibase:sitelinks` favours Western canon; a curated list or
  collection mode can rebalance. Duplicate QIDs / same title different attribution (Salvator
  Mundi) need dedup before card expansion.
- **Commons rate limits / dead image URLs.** Cache raw responses; exponential backoff; skip +
  warn on a missing image rather than aborting the deck.
- **Deep-catalog cost.** ≥5 sitelinks ≈ 5k works ≈ 125 MB of assets in-repo — fine on disk, but
  keep decks scoped (per-threshold or per-collection) so any single deck stays reasonable.
- **TODO — `instance_of` whitelist drops ~938 eligible works** (surveyed 2026-07-30, not yet
  acted on). `build_query` binds `?work wdt:P31 wd:{instance}` exactly, no `P279*`, so a work
  typed as anything outside the 5 listed classes never enters the candidate set — regardless of
  fame. 938 distinct works pass every *other* deck filter (P170 creator, P18 image, ≥5 sitelinks)
  and are absent. None are in the deck; the 5,552-work cache is unaffected by fame ranking here,
  the `limit: 10000` cap never bound (only 5,707 fetched).

  Wikidata's typing is inconsistent, so this cuts arbitrarily: three Sistine ceiling sibyls are
  typed `painting` and shipped, while *The Creation of Adam* on the same ceiling is typed
  `fresco` and did not. Same for the Trevi Fountain (`sculpture`, shipped) vs Christ the Redeemer
  (`monument`, dropped).

  Worst casualties by sitelinks: Statue of Liberty 156 (above *Mona Lisa*'s 146, the deck's
  current max), Christ the Redeemer 93, The Last Supper 88, Cave of Altamira 75, Washington
  Monument 70, School of Athens 61, Creation of Adam 61, The Motherland Calls 54, Lincoln
  Memorial 53, The Last Judgment 49, Elgin Marbles 47. 17 of the 938 have ≥40 sitelinks.

  Three tiers — separate scope calls, not one decision:

  | Tier | Classes (QID: works) | Total |
  |---|---|---|
  | Fine-art media | fresco Q22669139: 97, polyptych Q1278452: 21, triptych Q79218: 17, mural Q219423: 16, icon Q132137: 15, watercolour Q18761202: 14, wall painting Q99516640: 8, diptych Q475476: 6, fresco painting Q134194: 5, vase Q191851: 5, artist's book Q1062404: 4, engraving Q11835431: 3, drawing series Q19828370: 3, tapestry Q184296: 2, altarpiece Q46686: 2 | ~218 |
  | Sculpture-adjacent (consistent with `Q860861` already listed) | statue Q179700: 298, monument Q4989906: 207, memorial Q5003624: 101, fountain Q483453: 89, war memorial Q575759: 48, sculpture group Q2293362: 35, obelisk Q170980: 14, sculpture series Q19479037: 14, equestrian statue Q659396: 13, bust Q241045: 13, relief Q245117: 9, architectural sculpture Q3476515: 1 | ~700 |
  | Modern forms | installation art Q20437094: 21, poster Q429785: 8, land art Q326478: 1 | ~30 |

  Tier 1 is unambiguously in scope. Tier 2 is where the deck's character shifts — `memorial` /
  `war memorial` pull a long tail of civic monuments famous in one country only, so raise
  `min_sitelinks` for that tier rather than reusing the flat 5. Adding classes is
  history-safe (item strings are `<QID>|attr`) and additive; cost is the Commons download at
  ~36/min (~6 min for tier 1, ~30 min for all).

  **Survey is a floor, not a census** — only 48 curated media terms were checked. Exhaustive
  enumeration needs to run outside the sandbox: WDQS 504s on wide `P170` aggregates and
  `P279*` traversals (`Q4502142`'s closure is 172k classes, useless as a filter), and the
  sandbox proxy truncates HTTP responses at 32 KB. Do NOT fix this with `P31/P279*` — the
  closure is far too broad and the banded queries already strain WDQS.

## Non-goals (v1)
- Non-free images (dropped, not shipped).
- Media types outside `instance_of` — currently painting, sculpture, drawing, print, photograph
  (broadened from paintings-only 2026-07-24). See the coverage-gap TODO above for what this
  still excludes and why it is not just a config edit.
- Any quiz-time fetch — this pipeline is the only place the network is touched.

## Near-duplicate options (2026-11-15)

Wikidata holds many works under one name in two spellings: "Last Judgment" / "The Last
Judgement", "Lot and His Daughters" / "Lot and his Daughters", "Mystic" / "Mystical Marriage of
Saint Catherine". Same-creator bias put such pairs into one question (37 title cards), which then
tested spelling, not recognition. `distractors.is_near_duplicate` now refuses a candidate that
matches the answer or a kept distractor after normalisation (case, accents, punctuation,
"the/a/an", "St" → "saint") at a `SequenceMatcher` ratio of 0.9 or more.

**Series siblings are kept on purpose** (user's choice): a different number ("Composition IV" /
"VI", "Philip III" / "IV", "part one" / "part two") or a different word ("Dance in the City" /
"Country") is a different work, and telling them apart is real recognition. Re-export changed
only `choices` on those 37 cards; `items` and `answers` are byte-identical, so no FSRS key moved.

## Creator labels and the kept work set (2026-11-15)

238 works shipped with no creator card. The query asked the label service for `"en"` only, and
Wikidata had moved many names to the language-neutral `mul` label and removed `en`: John Singer
Sargent (`Q155626`), Paul Klee (`Q44007`). The service then returns the bare Q-number, which
`_is_unresolved` correctly reads as no name, so every work by such a creator became a title-only
card. Fix: `wikibase:language "en,mul"`, engine `v2-mul-labels-2026-11-15`.

The re-fetch also showed **upstream drift drops works**: 58 shipped works were absent because
their P31 changed (David → statue / marble sculpture), their P170 was removed (most of the 34
photographs, e.g. Raising the Flag on Iwo Jima) or their P18 was removed (8). The deck shipped
the July work set instead: `scripts/merge_artwork_creators.py OLD_KEY NEW_KEY` writes, under the
current cache key, the old rows with an empty creator filled from the new fetch, and keeps the
new fetch as `<key>-fresh`. Result: +58 creator cards, none removed, titles unchanged.

⚠ A later `--refresh-metadata` will drop those works again. The durable fix is to widen the
query: P170 optional (no creator → title-only card) and the statue, marble sculpture and
triptych types. With `--cache-only` only works whose images are already cached can join.

A separate class stays anonymous on purpose: P170 = "unknown value" (Bosch's The Conjurer,
Landscape with the Fall of Icarus, the Mérode Altarpiece), where the attribution is disputed.

## Status and history (from PRD §6)

- Source: Wikidata SPARQL — `instance of painting (Q3305213)` with creator (P170) + image (P18), ranked by `wikibase:sitelinks` (fame proxy); `min_sitelinks`/`limit` knob, plus curated-QID and collection (P195) source modes. Survey (2026-07-17): 381,330 paintings have creator+image; ~104 at ≥30 sitelinks, ~1,533 at ≥10.
- Output: unlike the xlsx pipelines, emits **directly to the quiz artifact seam** — an expanded two-card-per-artwork deck (`data/decks/*.json`, `items` = `<QID>|title` / `<QID>|creator`) plus downsized **WebP image files** under `data/decks/assets/<deck>/`, and **baked multiple-choice distractors**. Consumed by `memory-quiz-app`'s `image-mc` mode.
- **`sitelinks` (2026-07-26)**: the fame count the fetch already ranks by is now emitted as a parallel array, the deck's only measure of how well-known a work is. The quiz's preview creator browser sorts on it. Re-exported from cache — items byte-identical, so no FSRS key moved. Use **`--cache-only`** for a re-export that must not change the work set: it assembles from already-downloaded images alone (the config key of the same name, without editing the config, which would move `config_hash` for an unrelated reason).
- Key stability: item strings are `<QID>|attr`, so re-fetching an image or a corrected label never strands FSRS history (contrast monarch digits). Image licensing (drop non-free) is the main open risk.
- **Creator corrections (2026-07-25)** — a sourced `corrections:` block (same provenance contract as monarchs, shared via `corrections.py`) with `set` / `exclude` actions, applied between `fetch_artworks` and `build_choices` so distractors are built from the corrected creator. Fixes two failure modes P170 can't: a work with **several creators** (2.7% of the deck — Laocoön's three sculptors, the Ghent Altarpiece's two van Eycks, the Siegessäule's six-plus-architect; no Wikidata field picks one, so all 111 were adjudicated by hand — 64 principal, 39 credited-set, 8 unanswerable) and a **plainly wrong statement** (The Magpie credited to Picasso on a Monet painting). Joint answers draw joint distractors, since a two-name answer among one-name options is pickable on shape alone. The fallback pick is now **deterministic** (lowest QID): it used to be SPARQL row order, which WDQS doesn't guarantee, so a re-export could silently flip an answer under a stable `item_key`. `stale_corrections` reports entries upstream has caught up on **and** any new multi-creator work no correction covers.
- **Creator labels + kept work set (2026-11-15)**: 238 works had no creator card, 21 of them Sargent's. Cause: Wikidata's `mul` label — an `en`-only label service returned bare Q-numbers, read as anonymous. The query now asks `"en,mul"` (`_META_ENGINE_VERSION` v2). The fresh fetch also DROPPED 58 shipped works that upstream had changed since July (David reclassified "statue", Iwo Jima's P170 removed, 8 images removed), so `scripts/merge_artwork_creators.py` kept the July work set and filled only empty creators from the new fetch: +58 creator cards, 0 removed, titles unchanged. ⚠ A plain `--refresh-metadata` will drop those works again, and the merge script records no reason for keeping them. **In progress (branch `feat/artworks-keep-works`, 2026-11-17)**: make P170 OPTIONAL and add the statue / marble sculpture / triptych types, then a sourced `keep_works:` config block (QID, `reason`, `source`, `checked`, optional fallback `image`; validated by `corrections.validate`) for each July work the wider sweep still misses. Kept works are fetched by QID after the `limit` cut and marked `kept`; `stale_keeps` reports an entry once the sweep returns its work again or when the QID has no title or image. Code and tests are done. Still to do, with a Wikidata window: run the wider sweep, count the works it ADDS (anonymous works, statues; the user decides whether to keep them), draft one entry per still-missing work with its upstream reason, rebuild with `--cache-only`, then delete `scripts/merge_artwork_creators.py` and the merged / `-fresh` cache entries (keep the July key `7970f5c7`). Góngora (`Q3399444`) corrected to Velázquez; Bacchus (`Q798034`) kept as Melzi (a deliberate Wikidata attribution, Louvre: workshop of Leonardo).
- **Series hooks (2026-11-15)**: `configs/artworks/famous.mnemonics.yaml` — 31 hand-written hooks (11 sibling groups + 6 abstract Mondrians), one visible feature per title, Major System pegs for numbers. Shown after the answer by the quiz (`artwork_mnemonics.py` → `data/mnemonics/artworks_famous.json`).
- **Near-duplicate options (2026-11-15)**: one question never offers two spellings of one name ("Last Judgment" / "The Last Judgement"); series siblings ("Composition IV" / "VI") are kept as real confusers. 37 title cards changed, `choices` only. See the design doc.
- **Canon coverage (2026-08-03)**: measured against the index of *Art: The Definitive Visual Guide* — 1,083 indexed works absent from the deck, 665 deck creators absent from the book. See [Coverage analysis](artworks-pipeline.md#coverage-analysis--external-reference-comparison-2026-08-03).
- See [`docs/design/artworks-pipeline.md`](artworks-pipeline.md) and the quiz's [`artwork-mc-mode.md`](../../../memory-quiz-app/docs/design/artwork-mc-mode.md).

## Coverage analysis — external reference comparison (2026-08-03)

Decks are built from Wikidata fame proxies; whether that matches a **curated canon** is a separate
question. First check: the index of *Art: The Definitive Visual Guide* (DK) vs `artworks_famous`.

- **Input**: 11 photos of the printed index (pages 599–609, full A–Z). Rotated upright with Pillow,
  OCR'd `tesseract --psm 3` — `--psm 6` assumes one uniform block and produces garbage on a
  6-column index. Photos are gitignored (~58 MB); the OCR text is committed
  (`data/art_definitive_index/ocr/`), so the analysis is reproducible without them.
- **`scripts/compare_art_index.py`** — both directions, on works and artists.
- **`scripts/list_missing_works.py`** — every work of any medium absent from the deck: **1,083**
  (954 artist-attributed, 48 culture-attributed, 81 anonymous/heuristic).

**Finding**: 665 deck creators (≈17% of the deck's works) never appear in the book — concentrated in
19th-century Russian and Polish national schools (Matejko, Levitan, Aivazovsky, Kuindzhi) that
Wikidata sitelink fame surfaces and a Western-canon print survey omits. Conversely most book works
the deck lacks are **non-painting** (sculpture, manuscripts, artifacts), outside the current
`instance of painting` query.

Matching is normalised + fuzzy, never literal — the two sides disagree structurally, and each
mismatch below was a real defect found by spot-checking against the raw OCR:

- **The book cites works by surname alone** (`(van Gogh)`) while the deck stores full names, so
  artists match on surname candidates, not full strings.
- **Particles and epithets diverge**: `Antonio da Correggio` vs `(Correggio)`,
  `Hans Holbein the Younger` reducing to `younger`. Each name yields several candidate keys.
- **Compound surnames** need token fallback: `Joaquín Sorolla` vs `(Sorolla y Bastida)`.
- **Two index entries routinely OCR onto one line**, so all title/artist pairs per line are
  extracted; taking only the last fuses two works into one.

**Caveat**: the anonymous tier (81) is ~half noise and needs a human pass — nothing structurally
separates an unattributed title from a topic, and Chinese artists are indexed without a comma
(`Li Shan 592`). The attributed tiers are reliable. OCR damage still costs a handful of entries.

### Operating note

- **Canon coverage analysis** (`scripts/compare_art_index.py`, `scripts/list_missing_works.py` → `results/<script_name>/`): the index of *Art: The Definitive Visual Guide* vs `artworks_famous`. Input is committed OCR text (`data/art_definitive_index/ocr/`), not the source photos — those are gitignored at ~58 MB, and the repo has no LFS rule to catch them. Regenerate OCR with **Pillow rotate + `tesseract --psm 3`**: the photos are shot sideways, and `--psm 6` assumes one uniform block, which is garbage on a 6-column index. `sips` cannot be used under the Bash sandbox — it writes scratch files to `/var/folders/`. **Never match these two sources literally**: the book cites works by surname alone (`(van Gogh)`), disagrees on particles (`da Correggio` vs `Correggio`) and epithets (`Holbein the Younger`), uses compound surnames (`Sorolla y Bastida`), and routinely OCRs two index entries onto one line — every one of those was a wrong-answer bug before it was a rule. See PRD "Coverage analysis"
