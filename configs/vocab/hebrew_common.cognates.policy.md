# Hebrew vocab — English-cognate policy

Used by the word table in `memory-quiz-app` (filter: English cognates / non-English cognates / all).
Output: `hebrew_common.cognates.jsonl`, one row per curated word, in curated order:

```json
{"word": "טלפון", "cognate": true, "english": "telephone", "via": "international"}
{"word": "אמן", "cognate": true, "english": "amen", "via": null}
{"word": "בית", "cognate": false, "english": null, "via": null}
```

## Rule: a shared source English still shows

Hebrew is not Indo-European, so an English cognate is a word with an English relative
through **borrowing**, in either direction. A word is an **English cognate** when BOTH are
true:

1. **It shares a source with an English word**:
   - a **loanword into Hebrew** from a European language, Greek or Latin, directly or
     through another language (`טלפון` telephone, `אוניברסיטה` university, `בנק` bank,
     `פוליטיקה` politics, `סנדוויץ'` sandwich). A Hebrew derivative of one counts too
     (`פוליטי` political, `טלפן` to phone);
   - or a **Hebrew word that English borrowed**, usually through the Bible, Greek, Latin or
     Yiddish (`אמן` amen, `שבת` sabbath, `כשר` kosher, `משיח` messiah, `כרוב` cherub,
     `יובל` jubilee, `גמל` camel). Mark these `via: null` (Hebrew is the source).
2. **The link is recognisable in form and meaning** to an English speaker. Record that
   English word in `english`. Not when the forms or meanings have drifted too far: `כרוב`
   in modern Hebrew means "cabbage", so it is not cognate with cherub.

`via` is the language Hebrew took it from, as far as you know (`English`, `French`,
`German`, `Russian`, `Yiddish`, `Greek`, `Latin`, `Italian`; `international` for a word
spread through many European languages). `null` when Hebrew is the source.

## Not cognates (`cognate: false`)

- **Native Semitic words**, even when Arabic or Aramaic has a relative: `בית` house, `ספר`
  book, `ילד` child, `כתב` to write. Most of the deck.
- **Loans from Aramaic, Arabic, Persian or Turkish with no English relative**: `אבא` dad,
  `סבבה` cool, `יאללה` come on, `כיף` fun, `פרדס` orchard (unless the English relative is
  plain: `פרדס` ~ paradise is too far in meaning).
- Words that only look like an English word.

When unsure, decide from your best knowledge of the etymology; do not leave a row out.
