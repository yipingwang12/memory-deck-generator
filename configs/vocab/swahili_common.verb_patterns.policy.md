# Swahili verb patterns: rules

One row per verb of the deck in `swahili_common.verb_patterns.jsonl`. Display only: it feeds the verb
filters and the "Base" column of the quiz's word table. Names and meanings are in
`swahili_common.verb_patterns.yaml`.

## Fields

| Field | Meaning |
|---|---|
| `base` | What is left when all extensions are removed, as the verb stem that a dictionary lists, without `ku-` and without a hyphen: `funga`, `rudi`. A noun or adjective when the verb is made from one: `aibu` |
| `affixes` | Every extension, from left to right, each with its spelling in the word and its name |
| `kind` | Origin of the base: `Bantu`, `Arabic`, `English`, `other` (Persian, Hindi, Portuguese …) or `unknown` |
| `clear` | False when the base does not help a learner with the meaning of the verb |

## Extension names

| Name | Spellings | Meaning | Example |
|---|---|---|---|
| `applicative` | -ia, -ea, -lia, -lea, -ilia, -elea | do it for, to, at or with | `andika` → `andikia` "write to" |
| `causative` | -isha, -esha, -sha, -lisha, -za, -iza, -eza, -sa, -ya | make someone or something do or be it | `rudi` → `rudisha` "give back" |
| `passive` | -wa, -iwa, -ewa, -liwa, -lewa | it is done to the subject | `zaa` → `zaliwa` "be born" |
| `stative` | -ika, -eka, -ka, -lika, -leka, -ikana, -ekana | is in the state; can be done | `vunja` → `vunjika` "be broken" |
| `reciprocal` | -ana | each other, together | `penda` → `pendana` "love each other" |
| `reversive` | -ua, -oa | undo it | `funga` → `fungua` "open" |
| `positional` | -ama; -ika "put in place" | be, or put, in a position | `inama` "bend down"; `simika` "erect" |
| `reflexive` | ji- | oneself | `jificha` "hide" |
| `repeated` | (whole stem twice) | again and again | `hama` → `hamahama` "move about" |

## Rules

1. Go by origin and by the dictionary (TUKI, Wiktionary), not by looks. Many simple verbs end like an extension:
   `pokea`, `tembea`, `potea`, `ongea`, `elewa`, `chelewa`, `chukua`, `jua`, `amua` have no extension for a learner.
2. **Split only what a learner can see in modern Swahili.** The base must be a current Swahili word, or a stem that
   another common Swahili verb also shows. In the second case write the stem with a final hyphen,
   and give the same stem to every verb that has it: `sisimua` and `sisimka` have the base `sisim-`.
3. When a simple verb exists, it is the base also for the other verbs: `fungua`, `fungia`, `fungana` → `funga`.
4. Give every extension: `patanisha` → `pata` + `-ana` + `-isha`. Do not list one that is only historical.
5. `-ikana` / `-ekana` is one `stative` extension: `patikana` → `pata` + `-ikana`.
6. `ji-` is split when the verb without it exists: `jitolea` → `ji-` + `toa` + `-lea`. In `jibu`, `jifunza`: judge each
   (`jibu` is Arabic; `jifunza` is `ji-` + `funza`).
7. Arabic verbs end in -i, -u or -e and take the same extensions: `rudi`, `rudisha`. The base is the Swahili verb.
   When only a noun or adjective of the root is current, that is the base: `aibisha` → `aibu` + `-isha`.
8. When a verb in `-ka` has a partner in `-sha` and no simpler verb exists, the `-ka` verb is the base: `chosha` →
   `choka` + `-sha`. In a `-ua` / `-uka` pair, the `-ua` verb is the base: `lipuka` → `lipua` + `-ka`.
9. Two unrelated bases with one spelling: the less frequent one gets ` (2)`.
10. `kuwa` with a place ending (`kuwepo`, `kuwapo`, `kuwa na`): base `wa`, no extension, and say so in the note.

## Clear

`clear` is true when a learner who knows the base and the extensions can see why the verb means what it means, also
after a short explanation. It is false when the link is only historical or misleading. For a verb with no extension
it is true. When in doubt, true.
