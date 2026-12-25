# Turkish verb patterns: rules

One row per verb of the deck in `turkish_common.verb_patterns.jsonl`. Display only: it feeds the verb
filters and the "Base" column of the quiz's word table. Names and meanings are in
`turkish_common.verb_patterns.yaml`.

## Fields

| Field | Meaning |
|---|---|
| `base` | What is left when all verb suffixes are removed. A verb stem has a hyphen (`gel-`); a noun, adjective or adverb has none (`hazır`) |
| `affixes` | Every verb suffix, from left to right, each with its spelling in the word and its name |
| `kind` | `simple` (no suffix), `from a verb`, `from a noun or adjective`. A script works it out from the first suffix |
| `clear` | False when the base does not help a learner with the meaning of the verb |

## Suffix names

| Name | Spellings | Goes on | Example |
|---|---|---|---|
| `causative` | -dir, -tir, -t, -ir, -er … | a verb | `yap- + -tır` "have done" |
| `passive` | -il, -n, -in … | a verb | `yap- + -ıl` "be done" |
| `reflexive` | -in, -n … | a verb | `giy- + -in` "get dressed" |
| `reciprocal` | -iş, -ş … | a verb | `gör- + -üş` "see each other"; also "do together" and "become" (`gel- + -iş` "develop") |
| `-le` | -la, -le | a noun or adjective | `hazır + -la` "make ready" |
| `-len` | -lan, -len | a noun or adjective | `ev + -len` "get married": to get or become |
| `-leş` | -laş, -leş | a noun or adjective | `bir + -leş` "unite": to become |
| `-el` | -al, -el, -l | an adjective | `düz + -el` "get better": to become |
| `compound` | -et, -ol; ön-, vaz- … | a noun, or a verb after it | `af + -et` "pardon"; `ön- + gör-` "foresee" |
| `other` | -a, -e, -sa, -imse, -ik … | any | `boş + -a` "empty out; divorce"; `gül- + -ümse` "smile" |

## Rules

1. Go by origin (Wiktionary's account), not by looks. `beğen-` and `inan-` are one stem.
2. **Split only what a learner can see in modern Turkish.** The part that is left must be a current Turkish word,
   or a stem that another common Turkish verb also shows: `kurtar-` and `kurtul-` have the base `kurt-`;
   `uyan-` and `uyar-` have the base `uy- (2)`; `öğren-` and `öğret-` have the base `öğre-`. Do not split on Proto-Turkic evidence only: `inan-`, `kazan-`, `davran-`.
3. `-lan` and `-laş` are one suffix when there is no common verb in `-la`: `ev + -len`. When there is one and the
   meaning builds on it, write two: `hazırlan-` → `hazır + -la + -n`, with `-n` as `reflexive` or `passive`.
4. `-n` is `reflexive` when the subject does it to or for itself, or when it happens by itself; it is `passive` when
   someone else does it. When both are common, use the first meaning of the deck's gloss.
   `-il` is always `passive`, also when it happens by itself (`yayıl-` "spread").
5. The base of a verb from a noun is that noun, also when the noun itself comes from a verb: `sorgula-` →
   `sorgu + -la`, not `sor-`.
6. Write the base in its dictionary form, also when its last consonant changes: `git-`, not `gid-`.
7. Two unrelated bases with one spelling: the less frequent one gets ` (2)`.

## Clear

`clear` is true when a learner who knows the base and the suffixes can see why the verb means what it means, also
after a short explanation: `görüş-` (see + each other = meet, discuss). It is false when the link is only
historical or misleading: `geliş-` "develop" / `gel-` "come". For a verb with no suffix it is true. When in doubt, true.
