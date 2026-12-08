# German vocab — English-cognate policy

Used by the word table in `memory-quiz-app` (filter: All / Inherited cognates / Borrowed
cognates / Not cognates). Output: `german_common.cognates.jsonl`, one row per curated word,
in curated order:

```json
{"word": "Haus", "kind": "inherited", "english": "house", "via": null}
{"word": "Problem", "kind": "borrowed", "english": "problem", "via": "Greek"}
{"word": "Ziel", "kind": null, "english": null, "via": null}
```

German differs from Polish (`polish_common.cognates.policy.md`, borrowings only): German and
English are sister languages, so most shared words are inherited, and the user wants them
counted and filtered separately.

## `kind: "inherited"`

A native Germanic word with an English cognate from the same Germanic ancestor, where an
English speaker can **recognise** the link in form AND the meanings are related:
`Haus` house, `Wasser` water, `trinken` drink, `Buch` book, `gut` good, `Hand` hand,
`Vater` father, `kommen` come, `neu` new, `Freund` friend.

- Not when the meaning has drifted apart (`Tier` ~ deer, `Zeit` ~ tide, `bekommen` ~ become):
  that link teaches the wrong meaning.
- Not when the form link needs a sound-change chain to see (`Zaun` ~ town).
- A compound or derivative counts when English has the matching compound or every part is a
  recognisable cognate (`Handschuh` → hand-shoe, `freundlich` → friendly). Record the English
  word or parts in `english`.

## `kind: "borrowed"`

German took the word (or its stem), directly or through another language, from Latin, Greek,
French, Italian, English, etc., and English has a recognisably related word from the same
source: `Problem` problem, `Computer` computer, `Situation` situation, `Familie` family,
`interessant` interesting. Early Latin loans that both languages took (`Straße` street,
`Wein` wine, `Fenster`? only if recognisable) count here, not as inherited. `via` = the
language German took it from.

## `kind: null`

Everything else: native words with no recognisable English cognate (`Ziel`, `bleiben`,
`Mädchen`), and borrowings English has no relative for.

When unsure, decide from your best knowledge of the etymology; do not leave a row out.
