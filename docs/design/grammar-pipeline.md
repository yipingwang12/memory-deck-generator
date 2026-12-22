# Design — Grammar tables (`deck-grammar`)

Summary: PRD §14.

**20 decks, 1,892 cards**, all `group: Latin Grammar`, one page shown at a time:
- **Verbs** (12, order 600–611): one per conjugation class — Wheelock's portō, moneō, dūcō,
  capiō, audiō + irregulars sum, possum, volō, eō, ferō, fīō, edō. Pages (`grammar.PAGES`):
  indicative act/pass, subjunctive act/pass, imperative & non-finite; active-only verbs get 3.
- **Nouns** (5, 620–624, `kind: noun`): one per declension, Wheelock's models (porta … rēs, plus
  domus and vīs); one table per noun (cases × sg/pl), ≤ 4 a page. `sources/nouns.yaml`.
- **Pronouns** (3, 640–642, `kind: pronoun`): personal & reflexive; demonstratives; relative,
  interrogative & indefinite. Gendered ones = a singular and a plural table side by side
  (`flow: row`), 2 pronouns a page. `sources/pronouns.yaml`.

```sh
deck-grammar --import                     # sources/{verbs,nouns,pronouns}.yaml + cache/kaikki_la → 20 configs
deck-grammar --config configs/grammar/latin_*.yaml --out ../memory-quiz-app/data/decks --build
```

- **Two sources.** `configs/grammar/latin_*.yaml` are GENERATED from Wiktionary (kaikki.org
  JSONL, `cache/kaikki_la/`, gitignored) by `grammar_kaikki`; `grammar.derive` re-derives every
  form by rule (5 conjugations + `_OVERRIDES` for ferō) or, for irregular present systems, from
  `_IRREGULAR` tables written from Wheelock. Build refuses any disagreement **and any absence**
  (a cell rules give but the config lacks). Never edit a page config — fix `sources/verbs.yaml`
  (`exclude:` with a `reason`, e.g. volō's post-classical *volitūrus*) or the rules, re-import.
  `exclude` applies to BOTH sources — it is a choice of standard, not a disagreement.
- **The import never calls the rules**, or the check is circular. Its conventions: first
  Wiktionary variant wins (portāvistī, not portāstī) unless the verb's `prefer.prefix` says
  otherwise — edō takes its athematic ēs-forms (ēs, ēst, ēsse, ēssem; A&G §201), and it is a
  **prefix, not a substring**: `ederēs` contains ēs in its ending (the rules caught that).
  Periphrastic perfects composed from Wiktionary's own `X + … of sum` rows, masculine, voice
  from the row's tags (fīō's `factus sum` is active: `semi_deponent`). Periphrastic
  infinitives cited in the nominative (Wiktionary's `portātūrum esse` → `portātūrus esse`).
- Kaikki URL: `kaikki.org/dictionary/Latin/meaning/<p>/<po>/<porto>.jsonl` — page titles have
  **no macrons**. Not Wikimedia, so no `wiki-open` window. A file holds several entries
  (volō "wish" / "fly"): `load_entry` picks by infinitive.
- **Item is a tag identity, never the form**; `lemma_key`/tags must never change once studied.
  Config = `latin_<lemma_key>.yaml`; portō's is the pre-expansion `latin_porto.yaml`, the path
  its sessions are keyed on. Labels carry the page (`Indicative active · Present · 3rd sg.`) so
  they stay unique across pages.
- **Config**: `pages: [{key, label, tables}]`; a table is person shorthand (`tag` + six `forms`)
  or grid (`rows`, `cols`, `cells` row-major, null = no form). Rows/columns with no form are
  dropped (eō has no passive column). Artifact: one flat `tables` list (keys `<page>.<table>`)
  + `pages: [{key, label, tables: [indices]}]`.
- **Pools** (`wrong_pool`): rest of the table, same person in other tenses, same cell in the other
  voice and mood (portat → portātur, portet), rest of the page for non-finite, ending-vowel flips
  past the longest protected stem (`stems`; root length is lexical, not grammar), drawn within one
page (`wrong_pool` takes that page's tables). Periphrastic
  forms flip only the participle. Quiz drops a pool form another cell of the same table is
  showing — so keep pools broad.
- **Nouns and pronouns** (`grammar_nominal`; `kind` dispatches validate/assemble): nouns
  declined by rule from `[nominative, genitive]` + gender (`_NOUN_ENDINGS`; domus/vīs explicit);
  pronouns are Wheelock tables EXCEPT the compounds, derived from their bases — īdem from is
  (+dem, m → n: eundem), quīdam from quī, aliquis/quisque from quis, ille/iste/ipse from one
  ending set. Tags `<case>.<number>[.<gender>]`; `genpart` = nostrum/vestrum; `c` = Wheelock's
  one masc. & fem. column (`common_singular`: quis, aliquis, quisque). Item `la:<word>|<tag>` —
  one table per word, `lexeme` on the table. Pools: every other form of the same word on the
  page + ending flips (porta / portā), never another word's.
- **Registry knobs**, each with a reason: `choose` (Wheelock's variant first — domō, eī/eīs,
  aliquibus; must be one of Wiktionary's), `respell` (Wheelock's spelling Wiktionary lacks —
  illīus for illius; Wiktionary's stays valid), `partitive`, `exclude` (diēs' locative; quis's
  and quisque's plurals), `anceps` (Wiktionary's ō̆ = either length: short by default — ego,
  mihi, sibi — long for cornū), `common_singular`.
- **`also` = a cell's other valid forms** (Wiktionary variants: cīvīs, domū, portāstī). Never
  shown, never a wrong option — a correct form marked wrong teaches the wrong thing. Verbs
  carry it too.
- Pronoun tables abbreviate case names (nom., gen.): three gender columns at full names
  overflowed the window (quiz e2e GT.4).
- Only `--import` needs the kaikki cache; check/build run on a fresh clone. Importer tests use
  `tests/fixtures/kaikki_la/` (CC BY-SA).
