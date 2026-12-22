# Design — Company MCQs (`deck-companies`)

Summary: PRD §11. Authoring rules: [policy.md](../../configs/companies/policy.md). Pictures: [scene-images.md](scene-images.md).

## Design and history

- Source: **a dated research snapshot of one company**, written by a research session. One company is one deck.
- Output: emits **directly to the quiz artifact seam** — a `deck_type: company` / `mode: text-mc` deck (`items` = `<namespace>|<qid>`, plus `stems`/`answers`/`choices`). Rides the quiz's existing `text-mc` loop, ramp and preview.
- Like `deck-papers` and `deck-vocab`, a **curate-then-assemble** pipeline: `source: manual`, cards committed as data, `build` assembles deterministically offline. Authoring rules in `configs/companies/policy.md`.

**The oracle decays, which is the whole design problem.** `deck-papers` verifies each card against a frozen paper; a company contradicts its own snapshot within months — during the first deck's research window Verve was acquired, Arena BioWorks closed and Inari cut a third of its staff. So the quote check proves only that a card matches what was researched, and every audit row carries a **`checked`** date; `--stale` reports cards past the config's `recheck_months`. Staleness is a warning, not a failure — a founding trio does not rot.

**Volatility is enforced, not advised.** A card asserting a cash balance, revenue figure, headcount or runway is false within two quarters and the reader has no way to notice, so `volatility: volatile` on a shipped card **fails the build**. Volatile facts are still extracted into `.facts.jsonl` — marked volatile, excluded from the coverage denominator — so the research is complete and a later pass can see they were considered and rejected. A funding *round* is durable; a *total raised* is volatile.

**Density is measured against durable facts**, exactly as papers measure against extracted findings: one card per distinct durable fact, warning below 75% coverage. Expect ~4 cards for a thin entry and 12–15 for a deeply researched one; that spread is correct.

**`group` is `Companies`, never `Papers`** — the latter is the quiz's `priority_collection` and its shared budget key, so reusing it would silently enrol the deck in the daily gate.

**One deck built** (2026-09-21): Foundation Medicine, 15 cards from 16 durable facts (one dropped as sector-level knowledge, two volatile facts extracted and refused). Distractors are drawn from other companies in the same dossier, so a wrong answer teaches a second entry.

**Intake 2026-11-05: 13 decks, 112 cards → 121 decks / 1,218 cards.** The last 12 `single` dossier entries plus Ark Biotech (`carried`), re-verified on the web first (~30 searches) because the dossier rule is verified-only. Order 608–620; scenes + story on every card; **no pictures yet**. Verification changed facts, not only confidence: Forest Neurotech now recruits as **Arbor**; Openwater's CEO is **Aaron Timm** (2025), Jepsen chair; Red Queen Bio's CEO is **Nikolai Eroshenko**, HQ confirmed Boston; Sanmai's CEO is **Jay Sanguinetti**, Series A reported June not July 2025; AlterEgo's "Silent Sense" name has no source and is not carded. Facts with one source stay in the snapshot, uncarded (Kernel's founding money, Johnson as chair, AlterEgo's founding year). Still uncarded: the three `carried` grouped entries (venture set, Leerink, consulting set) — ~50 words per firm, they need new research or a split. Kernel's anchor is COLONEL: KERNEL is Kernal Biologics'.

**Intake 2026-11-13: 12 global neurotech decks, 101 cards → 133 decks / 1,319 cards.** First non-Boston set, chosen to fill gaps in the neurotech field map: Blackrock, ONWARD, NeuroPace, Medtronic DBS, Magnus, BrainsWay, Ceribell, INBRAIN, Neuracle, Echo, OpenBCI, SetPoint (order 621–632). The dossier entries sit under their own banner section (`Remote-or-relocate`), and each was web-verified (~40 searches). A fact with one source stays in the snapshot, uncarded. Scenes, story and pictures on every card: Gemini Lite through `--batch` (half price), 101/101. **Trap:** building before the pictures exist records `threejs` in the sidecar, and later builds keep it (rule 2 of `_image_source`), so these decks set `renderer: gemini-3.1-flash-lite-image` in the scenes YAML. Draw first, build after.

## Files and traps

One company = one deck, `source: manual`, curate-then-assemble like `deck-papers`.
Authoring rules: [configs/companies/policy.md](../../configs/companies/policy.md).

```
configs/companies/<slug>.yaml           config: namespace, group, recheck_months, file names
                  <slug>.facts.jsonl    extraction — one row per fact, with volatility
                  <slug>.curated.jsonl  the cards `build` consumes
                  <slug>.audit.jsonl    per-card quote/category/volatility/checked/reason
                  <slug>.source.txt     research snapshot — COMMITTED (it is ours)
                  <slug>.source.sha256  which snapshot the quotes were verified against
```

Why not `deck-papers` with a different config — three things change what `build` enforces:

- **The source decays.** A paper is frozen; a company is not. Within one research window Verve
  was acquired, Arena BioWorks closed and Inari cut a third of its staff. A verbatim quote
  proves the card matches the SNAPSHOT, not that it is still true — so every audit row carries
  `checked` and `--stale` reports cards past `recheck_months`. Staleness warns, never fails:
  Alnylam's founders will not change.
- **`volatility: volatile` on a shipped card FAILS the build.** Cash, revenue, headcount,
  runway, valuation — all wrong within two quarters, and the reader cannot tell. Extract them
  into `.facts.jsonl` anyway (marked volatile, excluded from the coverage denominator) so the
  research is complete and a later pass sees they were considered. A **round** is durable; a
  **total raised** is volatile because it goes up.
- **There is no DOI.** `namespace` is authored (`company:<slug>`) and must never change once a
  card has been studied. The source text is ours, so it is committed and there is no
  `--no-verify-quotes`.

What will bite you:

- **`group` must NOT be `Papers`.** That string is the quiz's `study.json` `priority_collection`
  AND its `paper_intake` collection — reusing it enrols the deck in the daily gate and paper
  intake, and hides it behind the blue launcher. Use `Companies`.
- **`text-mc` no longer implies a paper, and the quiz dispatches on TWO fields.** Routes switch
  on `mode` (so company decks ride the same `mc_routes` loop, ramp and 8/25s thresholds), but
  `build_deck` switches on **`deck_type`** and used to fall through to the monarchs loader —
  which loads any items/title/labels artifact without error and renders it as blindman's-bluff
  cards. Both seams needed fixing in the quiz repo. Also: the review-proof exporter renders only
  `papers_*.json`, so don't re-key its control on mode.
- **`qid` is an identity, append-only.** Company facts get *corrected* more often than paper
  findings do. Reword the stem; never renumber.
- Artifact is `source: manual` — copy to the quiz repo by hand; neither `deck-export`'s clear
  nor the orchestrator's sync produces or removes it.
- **Memory scenes** (all 121 companies / 1,218 cards; 108 since 2026-10-30, 13 more 2026-11-05; first 41 on 2026-10-21): config key `mnemonics: <slug>.mnemonics.yaml`, rules in
  `configs/companies/mnemonic_policy.md`, checked by `company_mnemonics.py` (anchor in capitals
  in every scene, ≤25 words; every year/count/money/area number in the answer → its peg from
  `configs/history/major_pegs.yaml`, in answer order; money/area also need a unit image).
  A bad scene FAILS the build. `story:` (every company since 2026-10-30; Dewpoint pilot) = scenes as one narrative:
  qids, link sentences (≤25 words, anchor optional) and `---` paragraph breaks; every scene
  exactly once (`story_problems`). `--build` writes the sidecar straight to
  `memory-quiz-app/data/mnemonics/` (`--mnemonics-out`). The scene file is `.yaml` beside the
  deck configs — a loop over `configs/companies/*.yaml` must skip `*.mnemonics.yaml`.
- **Dates are year-only** (2026-10-21): a day or month is not worth a card's reviews.
- **Renderer is recorded, not inferred** (2026-11-10): the sidecar carries `renderer` (a Gemini model or `threejs`) and the next build keeps it, warning when another renderer has more current pictures. `renderer:` in the scenes YAML switches a deck on purpose. A sidecar without the field (pre-2026-11-10) falls back to Gemini-first once, then records it. Freshness is one test, `scene_images.is_current` (manifest entries now store `scene`). Batch submit skips scenes held by an unharvested state file in `_batches/` (`--force` overrides); `--batch wait` marks the file `harvested`.
- **Scene images** (2026-10-23, Alnylam only): `scripts/generate_scene_images.py <slug>` → `results/generate_scene_images/<slug>/<model>/<style>/` (default **`gemini-3.1-flash-lite-image`** since 2026-11-05, user's choice; `--model gemini-3.1-flash-image` for the full model; `realistic`; key from macOS Keychain `gemini-api-key`). `--build` ships from the full-model dir first, then Lite, then Three.js (`SHIPPED_MODELS`) — so the 24 full-model decks keep their look. Changing `DEFAULT_MODEL` alone would have dropped them: `image_dir` defaults to it. Anchor drawn first, sent as reference with every scene; `manifest.json` records each prompt, so only new/edited scenes are redrawn (paid). `--build` copies images drawn from the scene's CURRENT text to `memory-quiz-app/data/mnemonics/images/<deck>/` and names them in the sidecar (`image`). Model sometimes writes text despite the prompt — eyeball before shipping.

## Person decks (CoevCon, 2026-11-17)

`deck-companies` with three config keys: `deck_type: person`, `artifact_prefix: people`
(artifact `people_<slug>.json`, `config_path` `manual/people/…`) and `mnemonic_rules: person`
(`person_mnemonics`). Rules: [configs/people/policy.md](../../configs/people/policy.md) and
[configs/people/mnemonic_policy.md](../../configs/people/mnemonic_policy.md) — anchors and place
images from **etymology**, each with a cited source (a pilot of that method).

- **The data never enters this repo** — facts about private people. Configs, JSONL and scenes
  live in `career_planning/coevcon_deck/`; `source_text` points at the person's dossier in
  `career_planning/research_notes/CoevCon attendees/`. `career_planning/coevcon_deck/build.sh
  <slug> [--build]` runs the check/build with the right `--out` and `--mnemonics-out`.
- The quiz gitignores `people_*.json` and enrols them as the uncapped `CoevCon` priority collection.
