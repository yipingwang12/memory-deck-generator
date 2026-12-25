# Indonesian verb patterns: rules

One row per verb of the deck in `indonesian_common.verb_patterns.jsonl`. Display only: it feeds the verb
filters and the "Root" column of the quiz's word table. Names and meanings are in
`indonesian_common.verb_patterns.yaml`.

## Fields

| Field | Meaning |
|---|---|
| `base` | The root: what is left when all affixes are removed, in its dictionary form (`menulis` → `tulis`) |
| `affixes` | One entry: the pattern of all affixes together |
| `clear` | False when the root does not help a learner with the meaning of the verb |

## Patterns

Write `meN-` with the capital N, whatever nasal the word shows.

| Pattern | Usual meaning | Example |
|---|---|---|
| `bare root` | the verb has no affix; often also the stem that `di-` goes on | `tidur`, `ambil` |
| `meN-` | active verb | `menulis` "write" |
| `meN-…-kan` | cause it; do it for or about something | `memasukkan` "put in" |
| `meN-…-i` | do it to or at a place or person; often repeated | `memasuki` "enter (a place)" |
| `meN-per-…` | make it more | `memperluas` "widen" |
| `meN-per-…-kan` | cause it | `memperlihatkan` "show" |
| `meN-per-…-i` | do it to something | `memperbaiki` "repair" |
| `meN-ber-…-kan` | rare | `memberlakukan` "put into force" |
| `ber-` | do, have, be in a state | `berjalan` "walk" |
| `ber-…-an` | each other, or many at once | `bersalaman` "shake hands" |
| `ber-…-kan` | have as | `berdasarkan` "be based on" |
| `ter-` | a state; by accident; can be done | `tertidur` "fall asleep" |
| `…-i` | `-i` with no `meN-`: the stem that `di-` goes on | `penuhi`, `ketahui`, `perbaiki` |
| `ke-…-an` | happens to someone | `kehilangan` "lose" |
| `di-` | passive | `dipakai` "be used" |
| `di-…-kan` | passive of `meN-…-kan` | `dimaksudkan` "be meant" |
| `other` | rare: `m-` | `mundur` "step back" |
| `colloquial` | informal prefixes and endings: `ng-`, `nge-`, `n-`, `-in`, `ke-` | `ngomong`, `ketemu` |

When the root + `-an` is itself a common noun, `ber-` goes on that noun: the name is `ber-`, and the row shows the
spelling `ber-…-an` (`bertujuan` "aim", from `tujuan` "goal").

A verb that fits none of these: write the pattern in the same style and say so in the note.

## Rules

1. Go by origin (Wiktionary, KBBI), not by looks. `belajar` is `ber-` + `ajar`; `bekerja` is `ber-` + `kerja`;
   `mengerti` is `meN-` + `erti`; `merasa` is `meN-` + `rasa`. The root of `percaya` is `percaya`.
2. The nasal may replace the first letter: `menulis` → `tulis`, `memakai` → `pakai`, `menyapu` → `sapu`,
   `mengirim` → `kirim`. Give the root that KBBI has.
3. `ter-` or `ber-` is split only when the root is a word, or when another common Indonesian word has the same root.
   A root that is no word by itself is written with no mark: `temu`.
4. A root of two words keeps them: `memberitahu` → `beri tahu`; its family is that of its first word only when the
   deck has no other verb with both.
5. A repeated root keeps its short form as the base: `berteriak-teriak` → `teriak`; say so in the note.
6. Two unrelated roots with one spelling: the less frequent one gets ` (2)`: `mengerahkan` → `kerah (2)`.

## Clear

`clear` is true when a learner who knows the root and the pattern can see why the verb means what it means, also after
a short explanation: `berjalan` (road = walk). It is false when the link is only historical or misleading:
`meninggal` "die" / `tinggal` "stay" is still true (leave), `mengaku` "confess" / `aku` "I" is true (say it was I),
`berhasil` "succeed" / `hasil` "result" is true. For a bare root it is true. When in doubt, true.
