# Swahili vocab — English-cognate policy

Used by the word table in `memory-quiz-app` (filter: English cognates / others / all).
Committed file: `swahili_common.cognates.jsonl`, one row per curated word, in curated order:

```json
{"word": "kahawa", "cognate": true, "english": "coffee", "via": "Arabic"}
{"word": "nyumba", "cognate": false, "english": null, "via": null}
```

## Rule: borrowings with an English relative

Swahili is a Bantu language, so every English cognate is a **borrowing**. A word is an **English cognate** when
BOTH are true:

1. **It is a borrowing, or built on one.** Sources: English, Arabic, Portuguese, Persian, Hindi, German, French …
   A Swahili derivative counts (`kidemokrasia` → democracy, `kusaini` → sign, `mwanamuziki` → music).
2. **English has a word from the same source with a related meaning**, and a learner can see the link:
   - English loans: `polisi` → police, `baiskeli` → bicycle, `kompyuta` → computer, `daktari` → doctor.
   - Other European loans: `shule` → school (German), `bendera` → banner (Portuguese).
   - Arabic, Persian and Indian words that English also has: `kahawa` → coffee, `sukari` → sugar, `sifuri` → cipher,
     `chai` → chai, `Ramadhani` → Ramadan.
   - Words that English took from Swahili: `safari` → safari, `bwana` → bwana. `via` is null.
   - Names of countries, peoples, languages and months that look like the English name: `Januari`, `Kiingereza`
     → English, `Mfaransa` → French.

`english` is one English word (or a short phrase when the loan is a phrase). `via` is the language that Swahili took
the word from.

## Not cognates

- Bantu words: `mtu`, `nyumba`, `kusoma`.
- Arabic, Persian and Portuguese loans with no English relative, which is most of the Arabic layer: `kitabu`,
  `habari`, `wakati`, `meza`.
- Links that only a specialist sees, through many sound changes.
- **False friends**: a likeness by chance with no shared source.

When you are unsure if the likeness is chance, the answer is "not a cognate".
