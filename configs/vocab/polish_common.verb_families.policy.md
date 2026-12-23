# Polish verb families: rules

One row per verb of the deck in `polish_common.verb_families.jsonl`. Display only: it feeds the
"Verb family" filters and the "Base" column of the quiz's word table. The names and meanings of
the families and prefixes are in `polish_common.verb_families.yaml`.

## Fields

| Field | Meaning |
|---|---|
| `prefixes` | Every prefix, outermost first, as spelled in the word: `rozpoznać` → `roz-`, `po-`. Empty for an unprefixed verb |
| `base` | The deepest verb after all prefixes are removed: `znać`. Null when that is not a verb |
| `source` | Only when `base` is null: the noun or adjective the verb is built on (`zwiększyć` → `większy`) |
| `role` | Role of the outermost prefix: `aspect` or `meaning`. Null for an unprefixed verb |
| `clear` | False when the base does not help a learner with the meaning of the verb |

## Base

1. Go by origin (Wiktionary's account), not by looks. `użyć` is `u-` + `żyć`, and has nothing to do
   with `ważyć`. `ustalić` is from the adjective `stały`, not from `stać`.
2. An unprefixed verb is its own base (`pisać` → `pisać`), whatever noun or adjective it is made
   from. A verb made from a noun that already had the prefix is also unprefixed: `podróżować`
   (from `podróż`), `potrzebować` (from `potrzeba`). Letters that only look like a prefix are not
   one: `uczyć`, `znać`, `robić`.
3. A prefixed imperfective takes the imperfective stem when that is a verb by itself:
   `wydawać` → `dawać`, `wchodzić` → `chodzić`, `spadać` → `padać`, `odnosić` → `nosić`.
   When it is not, take the base of the perfective partner: `zapisywać` → `pisać`,
   `zbierać` → `brać`, `zajmować` → `-jąć`, `zaczynać` → `-cząć`, `otrzymywać` → `trzymać`.
4. A base that is no modern Polish verb gets a hyphen: `-jąć`, `-cząć`, `-stąpić`, `-glądać`.
   Use the hyphen only when a current dictionary has no such verb. `kazać`, `konać`, `łożyć`
   exist, so they have none. A base that is only old Polish and has no modern form also gets it:
   `obejrzeć` → `ob-`, `-jrzeć`; `odwiedzić` → `-wiedzić`.
5. A verb made directly from an adjective or noun with a prefix has no base verb: `zwiększyć` →
   `z-`, source `większy`; `ujawnić` → `u-`, source `jawny`; `zabraknąć` → `za-`, base `braknąć`
   (a verb exists, so use it). When both exist, prefer the verb: `wyjaśnić` → `wy-`, base `jaśnić`
   only if a current dictionary has it as a normal verb; otherwise source `jasny`.
6. A loan verb with a Polish prefix is split: `zaatakować` → `za-`, `atakować`. A foreign prefix is
   not split: `produkować`, `reagować`, `organizować` are unprefixed.
7. A fused old prefix is split only when a learner can still see it. `wziąć` → `wz-`, `-jąć`;
   `wrócić`, `spać`, `stać`, `przeć`, `zwać`, `znać` are not split.
8. The reflexive `się` is not part of the analysis.

## Role

- `aspect`: the prefix only makes the verb perfective, and the meaning is that of the verb without
  this prefix: `napisać` / `pisać`, `zrobić` / `robić`, `zaatakować` / `atakować`. The hint shows
  this when the partner after `↔` is the word without the prefix. The hint is a guide only: some
  `aspect` verbs have a second, rare imperfective as their partner (`zakończyć ↔ zakańczać`).
- `meaning`: the prefix changes the meaning, or adds "begin to" (`polubić`). `podpisać`, and also its imperfective `podpisywać`.
- An imperfective verb with a prefix is always `meaning`.
- A verb with no base verb (rule 5) is `meaning` when the prefix helps to build the verb.

## Clear

`clear` is true when a learner who knows the base and the prefix can see why the verb means what it
means, also after a short explanation: `podpisać` (under + write = sign), `przyjść` (to + go = come).
It is false when the link is only historical: `przestać` "stop" / `stać` "stand", `udać się`
"succeed" / `dać` "give". For an unprefixed verb it is true. When in doubt, true.
