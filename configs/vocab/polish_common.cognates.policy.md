# Polish vocab — English-cognate policy

Used by the word table in `memory-quiz-app` (filter: English cognates / non-English cognates / all).
Output: `polish_common.cognates.jsonl`, one row per curated word, in curated order:

```json
{"word": "wirtualny", "cognate": true, "english": "virtual", "via": "Latin"}
{"word": "matka", "cognate": false, "english": null, "via": null}
```

## Rule: borrowings only

A word is an **English cognate** when BOTH are true:

1. **It is a borrowing**, not an inherited Slavic word. It came into Polish, directly or
   through another language, from Latin, Greek, French, Italian, English, German, Spanish,
   Arabic, etc. Internationalisms (`telefon`, `wirtualny`, `demokracja`) count. A Polish
   derivative of a borrowing counts too (`ekologiczny` ← `ekologia`, `telefonować` ← `telefon`).
2. **English has a word from the same source with a related meaning** — record it in
   `english` (`firma` → `firm`, `hasztag` → `hashtag`, `szansa` → `chance`). The link must be
   recognisable in form, not only through a long chain of sound changes.

`via` is the language Polish took it from, as far as you know (`Latin`, `French`, `English`,
`German`, `Greek`, `Italian` …).

## Not cognates (`cognate: false`)

- **Inherited Slavic words, even with a shared Indo-European root**: `matka` (mother),
  `brat` (brother), `noc` (night), `dom`, `prosić`. The user chose borrowings only.
- Borrowings from other Slavic languages (Czech, Russian, Ukrainian).
- Borrowings that gave English no related word (`szlafrok` ← German *Schlafrock*).
- Native words that only look like an English word (false friends with no shared source).

When unsure, decide from your best knowledge of the etymology; do not leave a row out.
