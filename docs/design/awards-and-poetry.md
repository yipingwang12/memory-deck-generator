# Award configs and poetry sources

Summary: PRD §1 and §2.

## Award configs (31)

**Science:** `nobel_physics`, `nobel_economics`, `fields_medal` (chunk_years: 4, ICM-aligned), `abel_prize`, `turing_award`, `knuth_prize`, `godel_prize`, `ieee_von_neumann_medal`, `clay_research_award`, `dirac_medal`, `breakthrough_physics`, `breakthrough_life_sciences`, `kavli_astrophysics`, `ramanujan_prize`, `priestley_medal`, `crafoord_prize`, `wolf_physics`, `wolf_chemistry`, `wolf_mathematics`, `lasker_basic_medical`, `gairdner_award`, `john_bates_clark_medal`

**Literature:** `nobel_literature`, `booker_prize`, `man_booker_international`, `pulitzer_fiction`, `national_book_award_fiction`, `prix_goncourt`, `franz_kafka_prize`

**Human rights:** `sakharov_prize`, `right_livelihood_award`

## Poetry sources

A poetry config names **either** `gutenberg_id` (one text per book — all 154 sonnets are cut
from Gutenberg 1041) **or** a Wikisource `page` per poem, with optional `wikisource_lang`
(default `de`). `_poem_source_text` picks; the text cache is keyed per book for Gutenberg
and per page for Wikisource, so a ten-elegy collection fetches ten pages once each. Markers
work identically on both — Wikisource text is flattened to plain lines first.

`configs/poetry/rilke_duino_elegies.yaml` is the first: Rilke's *Duineser Elegien* (1923
Insel), **not on Project Gutenberg** — its Rilke catalogue stops before it. German
Wikisource has it one page per elegy at `BEARBEITUNGSSTAND=fertig` (proofread). 10 decks,
860 lines.

An optional `language:` key reaches the artifact and tells `memory-quiz-app` which shared
lexicon glosses that deck in preview; absent for English decks. Regenerate the lexicon
(`interactive-reader/build_quiz_lexicon.py`) after adding a deck in an existing language.

⚠ `_discover_slots` globs `poetry/*.yaml` **sorted**, so a new config renumbers the `order`
of every poetry deck after it alphabetically. `order` is menu position only — item strings
and `config_hash` are untouched, so no FSRS history moves — but a full re-export will shift
the sonnets' stored `order` by the number of poems added before them.
