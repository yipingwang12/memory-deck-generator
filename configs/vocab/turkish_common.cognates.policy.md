# Turkish vocab — English-cognate policy

Used by the word table in `memory-quiz-app` (filter: English cognates / non-English cognates / all).
Output: `turkish_common.cognates.jsonl`, one row per curated word, in curated order:

```json
{"word": "televizyon", "cognate": true, "english": "television", "via": "French"}
{"word": "kahve", "cognate": true, "english": "coffee", "via": "Arabic"}
{"word": "ev", "cognate": false, "english": null, "via": null}
```

## Rule: borrowings with an English relative

Turkish is not Indo-European, so every English cognate is a **borrowing**. A word is an
**English cognate** when BOTH are true:

1. **It is a borrowing**, not an inherited Turkic word. It came into Turkish, directly or
   through another language, from French, Italian, English, Greek, Latin, German, Arabic,
   Persian, etc. Internationalisms (`telefon`, `demokrasi`, `ekonomi`) count. A Turkish
   derivative of a borrowing counts too (`ekonomik`, `telefonlaşmak`).
2. **English has a word from the same source with a related meaning** — record it in
   `english`. The link must be recognisable in form and meaning, not only through a long
   chain of sound changes:
   - French/Italian/Greek/English loans: `otobüs` → `bus`, `banka` → `bank`,
     `proje` → `project`, `futbol` → `football`.
   - Arabic/Persian words that English also borrowed: `kahve` → `coffee`, `şeker` →
     `sugar`, `limon` → `lemon`, `cebir` → `algebra`, `kimya` → `chemistry`.
     Not `pamuk` / `cotton`: the forms are too far apart to help.
   - Turkish words English borrowed: `yoğurt` → `yogurt`, `kebap` → `kebab`,
     `köşk` → `kiosk`. Mark them cognate with `via: null` (Turkish is the source).

`via` is the language Turkish took it from, as far as you know (`French`, `Italian`,
`English`, `Greek`, `Arabic`, `Persian`, `German` …).

## Not cognates (`cognate: false`)

- **Inherited Turkic words**: `ev` (house), `su` (water), `gelmek` (to come), `göz` (eye).
- **Arabic and Persian loans with no English relative**: `kitap` (book), `dünya` (world),
  `zaman` (time), `hayat` (life), `şehir` (city). This is most of the Arabic/Persian layer.
- Native words that only look like an English word (false friends with no shared source).

When unsure, decide from your best knowledge of the etymology; do not leave a row out.
