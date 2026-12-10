# Arabic vocab — English-cognate policy

Used by the word table in `memory-quiz-app` (filter: English cognates / non-English cognates / all).
Output: `arabic_common.cognates.jsonl`, one row per curated word, in curated order:

```json
{"word": "تلفزيون", "cognate": true, "english": "television", "via": "international"}
{"word": "قطن", "cognate": true, "english": "cotton", "via": null}
{"word": "بيت", "cognate": false, "english": null, "via": null}
```

## Rule: a shared source English still shows

Arabic is not Indo-European, so an English cognate is a word with an English relative
through **borrowing**, in either direction. A word is an **English cognate** when BOTH are
true:

1. **It shares a source with an English word**:
   - a **loanword into Arabic** from a European language, Greek or Latin, directly or through
     Turkish or Persian (`تلفزيون` television, `بنك` bank, `ديمقراطية` democracy, `كمبيوتر`
     computer, `فيلم` film, `جغرافيا` geography). An Arabic derivative of one counts too
     (`ديمقراطي` democratic);
   - or an **Arabic word that English borrowed**, often through Spanish, Italian, French or
     Latin (`قطن` cotton, `سكر` sugar, `قهوة` coffee, `جبر` algebra, `صفر` zero/cipher,
     `سلطان` sultan, `شيخ` sheikh, `أمير` emir/admiral, `ليمون` lemon, `زرافة` giraffe). Mark
     these `via: null` (Arabic is the source).
2. **The link is recognisable in form and meaning** to an English speaker. Record that
   English word in `english`. Not when the forms or meanings have drifted too far: `مخزن`
   "storehouse" is the source of *magazine*, but the meaning has moved, so it is not a cognate;
   `جبر` counts only in its sense "algebra", not "compulsion".

`via` is the language Arabic took it from, as far as you know (`English`, `French`,
`Italian`, `Greek`, `Latin`, `Turkish`, `Persian`; `international` for a word spread through
many European languages). `null` when Arabic is the source.

## Not cognates (`cognate: false`)

- **Native Arabic words**, even when Hebrew or Aramaic has a relative: `بيت` house, `كتاب`
  book, `ولد` boy, `كتب` to write. Most of the deck.
- **Loans from Persian, Aramaic or Turkish with no English relative**: `بستان` garden,
  `دفتر` notebook (unless the English relative is plain).
- Words that only look like an English word.

When unsure, decide from your best knowledge of the etymology; do not leave a row out.
