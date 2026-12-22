# Design — County decks (`deck-counties`)

Summary: PRD §13.

One state = three `source: manual` decks from `configs/counties/<state>.yaml`: each atlas group's
acronym as `[piece, name]` pairs + per-county seat/largest/towns. `curate` drafts it from sheet
rows (`acronym<TAB>names`, one per atlas group in order) + the atlas's
`results/sheet_rows/<state>.facts.json` (`sheet_rows.py STATE`); **then hand-fix and commit** —
re-curating overwrites hand fixes.

What will bite you:

- **Items are positional** (`counties:MI|piece|g01|p03`, `|seat|Kent`, `|map|g01`) — fixing a
  name keeps history; inserting a piece mid-acronym shifts every later piece's identity.
- **`align` can pick the wrong split when both halves are counties** (Houghton Lake → Houghton +
  Lake). Review every row after `curate`.
- **The atlas town CSV has bad populations** (MI South Lyon 128,071). Eyeball `largest`.
- **Map highlight = atlas group members**, which can include counties the sheet acronym omits
  (MI Washtenaw, Branch).
- `build` writes straight into the quiz repo; the orchestrator's `decks` sync keeps asset dirs
  of manual decks.
