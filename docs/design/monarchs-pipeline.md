# Design — Monarch reigns (`deck-monarchs`, `deck-monarch-tables`)

Summary: PRD §3. The survey notes that the config comments cite are in "Monarch deck set".

## Source, output and config

- Source: Wikidata SPARQL (position Q-numbers)
- Output: per-century transition-digit strings (last digit of accession year per monarch)
- **End-year events**: any recorded end year that is not itself some ruler's accession year becomes a transition event — i.e. the throne did not pass directly to a successor that year. This covers Wikidata coronation-lag (Edward the Elder died 924, Æthelstan crowned 927 → 924 inserted), the start of a genuine interregnum (Commonwealth: Charles I ends 1649, Charles II accedes 1660 → 1649 inserted), and a dynasty's terminal year (last ruler, no successor). Continuous same-year successions add nothing. *(Superseded the original ≤5-year gap-fill threshold, which suppressed interregnum and terminal years.)*
- **One entry per reign, not per person** (`_merge_reigns`): statements that touch or overlap are one reign (George III: King of GB 1760 → King of UK 1801). A gap between them is a deposition, and both transitions count. *(This replaced the rule that kept one entry per person, with the earliest accession and latest end year. That rule erased every restoration. Entries below that mention it describe the old behaviour.)*
- **Fragmented Q-numbers**: Britain requires four position Q-numbers across eras (`Q18810062` England pre-1707, `Q110324075` GB 1707–1801, `Q111722535` UK 1801–1927, `Q9134365` UK 1927–present).

| Field | Required | Default | Notes |
|---|---|---|---|
| `subject` | yes | — | Used in sheet title and output filename |
| `positions` | yes | — | List of Wikidata position Q-numbers (P39 values) |
| `houses` | no | — | P53 noble-family Q-numbers; restricts holders to those houses. Needed when a position spans dynasties (`Q268218` "Emperor of China" covers every dynasty; House of Zhu / Aisin-Gioro isolate Ming / Qing) |
| `accession_min_year` / `accession_max_year` | no | — | Cap a dynasty at a historical boundary (Abbasids at the 1258 Baghdad fall, excluding the Cairo figureheads acceding to 1517) |
| `corrections` | no | — | Sourced manual overrides of transition years — see below |
| `chunk_years` | no | 100 | Years per chunk |
| `chunk_start_year` | no | earliest accession year | First year of first chunk |
| `wikipedia_list` | no | — | Article title used by `deck-coverage-check` and date cross-checks |
| `group` | no | `Monarchs` | Collapsible menu group in the quiz; all monarch decks share one "Monarchs" group by default (like poetry's `collection_title`), override to sub-group |

## `corrections:` — sourced overrides

Wikidata models one P39 statement per ruler, which cannot express a reign interrupted and resumed, and it carries occasional plain date errors. Each correction records *why* and *against what*, so it can be re-verified and later retired:

```yaml
corrections:
  - year: 1446
    action: add          # 'add' | 'drop'
    reason: "Murad II restored 1446; Wikidata records 1421–1451 as one unbroken statement"
    source: "List of sultans of the Ottoman Empire"
    checked: "2026-07-16"
```

`reason` and `source` are **required** — `parse_corrections` raises rather than skip a malformed entry, since a correction that silently fails to apply looks identical to one never written. Drop removes every occurrence of a year and is applied before add.

**`count:` — a year can carry more than one transition** (2026-08-23). A digit is a transition *event*, not a year, so two accessions in one year are two digits — which `_raw_events` already produces from Wikidata. A bare `add` could only assert "this year appears **at least** once", so a year needing two events while upstream supplies one was inexpressible: the idempotence guard refused the second. An `add` may now carry `count: N`, meaning **the corrected output should contain this year N times**; the pipeline tops up to N. Default 1 is exactly the previous behaviour. Refused on a `drop`, which removes every occurrence and so cannot honour a count. First use: Hammadid **1105**, which carries al-Mansur → Badis in January and Badis → Abd al-Aziz on 27 July, while Wikidata dates Badis to 1104 and supplies only the second.

**Add is idempotent.** A correction is a bet that Wikidata stays wrong, and Wikidata improves; appending unconditionally would double a digit the day upstream fixed the statement. `stale_corrections` reports corrections that no longer change anything (an `add` whose year Wikidata now supplies **at least `count` times**, a `drop` it no longer emits) — neither is an error, which is exactly why they need surfacing rather than rotting silently.

Idempotence is about **declaring the intended output**, not about "at most once" — which is why `count` generalises it rather than weakening it: with `count: 2`, the day Wikidata records both 1105 events the correction becomes a no-op and is reported stale, exactly as a `count: 1` add is today.

There is **no mechanism to correct a ruler's accession/end year directly**; corrections patch the *transition-year output*, not the underlying data. So a wrong accession year is expressed as a `drop` of the bad year plus an `add` of the right one (and sometimes only a drop — Tahmasp II's true 1722 accession is already a transition year via his predecessor's end year).

## Item identity — `<deck-stem>|<century>`, not the digit string (2026-08-13)

The quiz derives a card's FSRS key from the item string **alone** (`sha256(item)[:16]`, no deck),
so item strings must be globally unique. Bare transition-digit strings are not: `62` is Britain
1200–1299 *and* the Alaouites' 1600s, `9` spans four decks. Eleven strings collided over 26 cards,
each one card shared between realms — studying Britain marked three unopened decks as learned.

Monarch artifacts therefore emit `items` as `<deck-stem>|<century label>` (`monarch_item_keys`)
with the display string in a parallel **`digits`** array, matching how artworks (`<QID>|attr` +
`answers`) and equations (LaTeX + `mathml`) already separate identity from what is rendered. A
side effect worth having: the key no longer contains the digits, so live-Wikidata drift can no
longer strand monarch history — the failure that forced the 2026-07-17 and 07-25 recovery runs.

## Reign reference tables (`deck-monarch-tables`) — one row per digit

A monarch deck ships digit strings and century labels and nothing else, because the digits *are*
the cards. Nothing on disk said the `4` in `47965958` was Edward the Elder's reign ending in 924.
`deck-monarch-tables` builds that explanation for **every** monarch config, in two forms from one
fetch: `results/<slug>.xlsx` to read, and a JSON sidecar the quiz's monarch preview renders.

- **The unit is the transition event, not the ruler.** `TransitionEvent` (`year`, `kind`,
  `monarch`) carries `accession` / `reign_end` / `correction`, and `make_monarch_chunks` now joins
  the digit string *from those events* — so `chunk.events[i]` is by construction what digit `i`
  stands for. The previous per-ruler xlsx could not reconstruct the string: a `reign_end` year has
  no acceding ruler to give it a row, and a `corrections:` add belongs to no Wikidata statement at
  all. Both are exactly the digits a reader cannot otherwise account for.
- **Ordering within a year is FSRS identity.** Accessions are emitted sorted and first, end-years
  after them, corrections last, and the final sort is stable — the order the strings have always
  been built in. Reordering two digits of a year rewrites the item and strands its history.
- **Decks are frozen; Wikidata is not.** Every deck is checked before it is explained
  (`check_against_deck`): if today's fetch no longer reproduces the shipped digit strings, that
  table is skipped and reported rather than written. A table describing a different deck than the
  one being studied is the whole failure this guards. All 37 decks rebuilt clean on 2026-08-13.
- **The sidecar is committed in the quiz repo**, not synced by the orchestrator's `decks` asset —
  the same out-of-band path as `data/translations/` and `data/lexicons/`. It carries
  `items_sha256` over the deck's digit strings, and the quiz drops a table failing it rather than
  showing a shifted one; `config_hash` cannot serve, since it covers config bytes only and a
  re-fetch that inserts one ruler leaves it unchanged while moving every later digit.

## Date precision (documentation only)

`Monarch.accession_precision` carries Wikidata's `timePrecision` for P580 (9 = year, 8 = decade, 7 = century). Below year precision, the source does not actually claim that year — Assyria's Tudiya is stored as `-2450` at decade precision, meaning "the 2450s BC"; Denmark's Sigfred (770) and France's Mallobaudes (378) / Marcomer (380) are decade-precision within shipped decks. **Digit extraction deliberately ignores this**, so decks are byte-identical to before the field existed; `deck-monarchs` merely warns. This matters for any future expansion into ancient series: pharaoh has 527 recorded holders but only 88 with any start date, and Mesopotamian absolute chronology is convention-dependent (High/Middle/Low differ by decades), so precision is the difference between a fact and an artifact.

## Monarch deck set (2026-07; 37 since 2026-08)
**37 decks** (`configs/monarchs/`). First 20 below; 17 Maghreb, al-Andalus and Sicily dynasties added 2026-08: Aghlabids, Alaouites, Almohads, Almoravids, Hafsids, Hammadids, Idrisids, Kalbids, Marinids, Midrarids, Regency of Algiers, Regency of Tunis, Rustamids, Saadis, Wattasids, Zayyanids, Zirids. *European (13):* Britain, English Commonwealth, Scotland, Denmark, Norway, Sweden, Holy Roman Empire, Byzantium, Hungary, Portugal, Bohemia, France, Japan. *Non-European (7, 2026-07):* Umayyad, Abbasid, Fatimid caliphs; Ottoman sultans; Safavid shahs; Ming, Qing emperors. Selection was data-driven from a full Wikidata survey:
- **Survey**: ~566 monarch positions (`wdt:P279* wd:Q116`) carry reign holders; 268 have ≥8 reigns. Median date coverage 92%. Full categorized list saved at `results/monarch_positions_wikidata.md`.
- **Rank by conditioning, not size** (2026-07 re-survey): 325 monarch positions have ≥6 holders but only **272 have ≥6 *dated* ones** — our pipeline needs `P580`. The largest counts are generic umbrella classes, not series (`Q12097` "king" 284, `Q116` "monarch" 158, `Q181888` "khan" 117); they mix every realm and need the same `houses` treatment as Emperor of China. Best unbuilt candidate is **Pope (`Q19546`)**: 268 holders, 99% dated, 229 at day precision, one clean position, irregular reigns. Ancient series are mirages — **pharaoh has 527 holders but only 88 dated (17%)**, and Mesopotamian absolute chronology is convention-dependent (High/Middle/Low differ by decades), so those digits would encode a convention, not a fact.
- **Quality gates** (what makes a good deck): **date coverage** ≥70% (sparse `P580` start-years → weak deck) and **per-century density** ≤~15 holders (each accession = one transition digit, so a dense century = an unlearnably long card).
- **Multi-QID chains** (France-style, like Britain's): France = king of the Franks → king of France → King of France and Navarre → King of the French → Emperor of the French (`Q22923081, Q24851389, Q3439798, Q3439814, Q5373953`), `chunk_start_year: 480`. `fetch_monarchs` dedups by person across the chain.
- **BCE handling**: setting `chunk_start_year` to a CE value cleanly excludes earlier (legendary/BCE) reigns — the chunk loop only buckets events ≥ start. Japan starts at 500 (drops 11 legendary BCE emperors); `e % 10` is safe for negative years but BCE labels are ugly.
- **China: solved by `houses`** *(was "deferred — Wikidata has no per-dynasty positions")*. "Emperor of China" (`Q268218`) does conflate every dynasty and all parallel claimants (Three/Sixteen Kingdoms, Five Dynasties) → century cards of 33–44 digits. The dynasty-membership model that was thought missing is **P53 "noble family"**: filtering holders by House of Zhu / Aisin-Gioro isolates the Ming (16 rulers) and Qing (11) cleanly. Other fragmentation-era dynasties remain unbuilt but are now tractable the same way.
- **Remaining opportunity**: ~111 more positions are clean/viable for batch generation now (≥70% dated, ≤15 density); ~22 marginal; 5 China-like dense; 46 too sparse; 72 excluded (consorts + ecclesiastical). Iberia (Aragon/Castile/León/Navarre) is fragmented and would need France-style chains or per-kingdom decks.
- **Known data-quality gaps** (2026-07 cross-check, 138 rulers over the 7 non-European decks vs Wikipedia with 3-of-3 adversarial verification — report at `results/verify_monarch_dates/report.md`):
  - **Consort contamination**: `Q18577504` "Byzantine emperor" is attached to consorts on Wikidata (Theodora *wife of Justinian I*, Zenonis, Gregoria, Anna of Moscow, Irene Gattilusio). The survey's consort exclusion filtered consort *positions*, not consorts holding the emperor position — byzantium's digits include women who never reigned.
  - **Scope bleed**: `english_commonwealth` uses `Q512196` "Lord Protector", which also matches Edward Seymour (1547–49), Edward VI's regent — a different institution. Harmless only because `chunk_start_year: 1600` puts him out of range; wants an `accession_min_year`.
  - **Data holes read as interregnums**: the end-year rule inserts a transition wherever no successor follows within the data, which cannot distinguish a real interregnum from missing rulers. 9 such cases exceed 50 years — france 511 (Clovis I, 118yr hole), france 869, japan 200, holy_roman_empire 814 (Charlemagne, 61yr) — all spurious.
  - **Position/house filing is not a taxonomy** (Aghlabids, fixed 2026-08-23). Three of eleven emirs were invisible to a query naming one position and one house: Ibrahim I (800–812) carries house `Q125373423` "Banu Al-Aghlab", a duplicate of `Q207600`; Ibrahim II (875–902) and Abdallah II (902–903) hold the generic `Q166382` "Amir" rather than `Q51680298` "Emir of Ifriqiya". The deck was missing 800 and 902 entirely. Naming the extra QIDs is safe *because* the house filter is doing the work — the widened query returns exactly those three. Assume every dynasty is filed at least twice; the density and coverage gates cannot see a ruler the query never asked for.
  - **A generic position defeats an explicit exclusion** (Zirids, fixed 2026-08-23). The config already excluded `Q33083118` "emir of Granada" to keep the al-Andalus taifas out of an Ifriqiyan succession — and the generic `Q1097498` "ruler" then admitted the Zirid emir of **Málaga** (1072–1090) anyway, two of the four digits on the 1000s card. An exclusion only holds if every *other* position in the config is realm-specific. Same pass: 1116 was missing (Yahya ibn Tamim is filed under `Q14698333` "viceroy of Ifriqiya"), and 996 was stamped 995.
  - **Dedup can discard the correct date** (Zirids, same pass). "Earliest accession, latest end year" is right for a title change or a restoration, but al-Hasan ibn Ali carried two `ruler` statements — 1121–1152 and 1121–1148 — and the rule kept 1152, the year of his detention in Algiers, over 1148, the Norman capture of Mahdia that actually ended the dynasty. Wikidata **had** the right year; the merge threw it away. A second statement disagreeing with the first is a signal, not noise, and nothing surfaces it.
  - **Aghlabid 863** (same pass): Wikidata stamps both Abu Ibrahim Ahmad's death and Ziyadat Allah II's accession `0864-01-01`; EI2 gives 28 December 863. The century carried two `4`s and no `3`. Muhammad II's December 864 accession is genuine, so the fix is `drop 864` + `add 863` + `add 864` — `drop` removes *every* occurrence of a year, and `stale_corrections` used to report the re-added 864 as stale permanently. **Fixed 2026-11-10**: staleness is now judged per year against the corrected output (stale only when the year occurs as often with its corrections as without), so the drop + add pair stays live while it changes the count.
  - **Unresolved**: Orhan's accession (we follow the traditional 1326; Wikipedia's table says "c. 1324") is a historiographic dispute, documented in-config. Fatimid al-Mustansir (1095 vs 1094) sits on a Hijri year boundary and awaits a second source.

## Operating notes

- **Monarch `items` are `<deck-stem>|<century>` identities, NOT the digit string** — the quiz keys
  FSRS on the item text alone, and bare digit strings collide across realms (26 cards were silently
  one card). Display lives in the parallel `digits` array; `monarch_item_keys` builds the identity
  and is shared with the quiz's migration so the two cannot disagree
- Monarch transition years: every accession year, plus any end year that is not itself an accession year (throne didn't pass directly to a successor) — covers Wikidata coronation-lag, interregnum starts, and dynasty terminal years
- Monarch config corrections (`corrections:`) require `reason` + `source`; add is idempotent so an upstream Wikidata fix can't double a digit — it declares the TARGET occurrence count and tops up to it, so an `add` may carry `count: N` when a year holds more than one transition (Hammadid 1105 = two accessions; `add_transition_years` is read as a multiset). `count` on a `drop` raises: drop removes every occurrence. `accession_precision` is recorded and warned on but never affects digits — see PRD
- **`exclude_people:` vs `corrections:`** — a correction patches a YEAR, an exclusion removes a PERSON. Reach for the exclusion when upstream membership is wrong about an individual: a year-level `drop` removes every event in its year, so a wrong holder sharing a year with a real transition can only go by deleting that transition too and re-adding it as an anonymous correction, which strips the real ruler's name from the reign table. Eight of Byzantium's twenty consort digits shared a year with an emperor's accession, Justinian I's among them. It also retired the Zirid Málaga workaround byte-for-byte.
- **`extra_cards:` — a card that is not a century.** Named card + its own sourced transition years; digits derived from those years, so `events[i]` explains digit `i` and no config can state a digit string directly. Appended after the whole timeline (not interleaved by date) so a reader's century sequence is uninterrupted and the order does not move when a card's years change; a label colliding with a timeline card raises, since the label IS the FSRS identity. Two shapes so far: a realm that SPLIT (Saadi `Marrakesh 1603–1627` / `Fes 1603–1627`, running simultaneously) and a stretch too dense for its century (Alaouite `Interregnum 1727–1757`, fifteen accessions in thirty years). For the second, the turmoil MOVES — `drop` the years off the timeline card rather than duplicating them.
- **A missing RULER is not always a missing DIGIT.** A successor who acceded in the year the predecessor's reign already ends is one transition, counted once. Three of Japan's six missing empresses, both of Hungary's missing kings and the Wattasid Nasir ad-Din al-Qasri fall in that case, so `add`ing them would double a transition that happened once. Check which you have before writing an `add`.
- Monarch coverage workflow: (1) `deck-registry-generate` → `country_registry.yaml`; (2) add `wikipedia_list` field to config; (3) `deck-coverage-check --config <yaml>` reports gaps; (4) `deck-derive-positions --input politicians_rulers.xlsx` suggests position Q-IDs for historical polities not covered by P1906
- `Monarch.wp_title` is fetched via SPARQL sitelinks (`schema:isPartOf <https://en.wikipedia.org/>`); used as join key by coverage checker
