# Indonesian vocab — English-cognate policy

Used by the word table in `memory-quiz-app` (filter: English cognates / others / all).
Committed file: `indonesian_common.cognates.jsonl`, one row per curated word, in curated order:

```json
{"word": "kantor", "cognate": false, "english": null, "via": null}
{"word": "polisi", "cognate": true, "english": "police", "via": "Dutch"}
```

## Rule: borrowings with an English relative

Indonesian is an Austronesian language, so every English cognate is a **borrowing**. A word is an **English cognate**
when BOTH are true:

1. **It is a borrowing, or built on one.** Sources: Dutch, English, Portuguese, Arabic, Sanskrit, Persian, Chinese …
   An Indonesian derivative counts (`berolahraga` no, `mengontrol` → control, `kebijakan` no, `pendidikan` no).
2. **English has a word from the same source, or the same inherited word, with a related meaning**, and a learner can
   see the link:
   - Dutch and English loans: `polisi` → police, `apotek` → apothecary, `universitas` → university, `buku` → book,
     `gratis` → gratis, `kualitas` → quality.
   - Dutch words that are the same Germanic word as the English one: `pompa` → pump, `saus` → sauce.
   - Arabic, Persian, Chinese and Indian words that English also has: `kopi` → coffee, `gula` no, `teh` → tea,
     `guru` → guru, `Ramadan` → Ramadan.
   - Sanskrit words that are plainly the English word: `nama` → name.
   - Words that English took from Malay: `orang` → orangutan, `amuk` → amok, `bambu` → bamboo. `via` is null.
   - Names of countries, peoples and months that look like the English name.

`english` is one English word (or a short phrase when the loan is a phrase). `via` is the language that Indonesian or
Malay took the word from.

## Not cognates

- Austronesian words: `rumah`, `makan`. **`dua` is not "two" and `mata` is not "matter"**: the likeness is chance.
- Arabic and Sanskrit loans with no English relative: `kabar`, `dunia`, `bahasa`, `negara`.
- Dutch loans whose English relative is hidden (`kantor`, `handuk`, `kulkas`, `rem`). The etymology line explains them.
- Links that only a specialist sees, through many sound changes.

When you are unsure if the likeness is chance, the answer is "not a cognate".
