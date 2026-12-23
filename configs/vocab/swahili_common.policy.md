# Swahili vocab adjudication policy

You are curating rows for a **Swahili word ↔ English matching flashcard deck**. Each input word is a
lemma ranked by the summed frequency of its surface forms, with every part of speech and sense
Wiktionary lists for it.

## Adjudication output (`chunk_NN.json` → `chunk_NN.out.jsonl`)
One JSON object per input word, one per line:
`{"word": "...", "hint": "...", "gloss": "...", "reason": "...", "decision": "keep|drop"}`
- **Every input word appears exactly once**, `word` copied byte for byte (it is the study identity).

## Clean-row review output (`chunk_qa_NN.json` → `chunk_qa_NN.out.jsonl`)
The input rows already have a gloss (Wiktionary's first sense). Read every row. Write a row, in the
same format, **only for a word you change or drop**. Always create the file, even when it is empty.
Wiktionary lists senses in no frequency order: replace a rare, technical or misleading first sense
with the common meaning, and repair a gloss that is cut off, is too long or is a definition.

## Input fields
- `parts`: one entry per part of speech, each with a proposed `hint` and its `glosses`
  (` › ` joins a sense to its sub-sense).
- `evidence` (only when present): the word ranks mostly through forms it **shares** with other
  lemmas — `{"form", "share", "also"}`. `share` is this word's part of that form.
- `case_twin` (only when present): another lemma differs from this one only by capitals.

## Sense and hint
- Pick the part of speech and sense of the word's **most frequent modern use**, and use your own
  knowledge of Swahili: Wiktionary may lack the common sense or list it last.
- `hint`: copy the proposed hint of the part you chose. Change it only to correct it.
- Prefer a content sense over a purely grammatical one when both are common.

## Keep or drop
- **Keep function words** with a short functional gloss.
- **Drop** (`decision: "drop"`, empty `hint` and `gloss`) when:
  - the rank is borrowed: the word is rare and its forms coincide with a name, an English word, an
    abbreviation or a more common word;
  - it is a personal, place, company or party name, a letter name, a symbol or a bound affix
    (languages, nationalities, religions, months and weekdays are cards);
  - it is an English word that Swahili speakers do not use as Swahili (it is in the web text only);
  - it is vulgar or a slur and its rank comes from a non-vulgar homograph;
  - it is only another spelling of a card that is more common. Say which one in `reason`.
- Otherwise keep. Do not drop an established loanword, or a derived word because its base is a card.

## Gloss style
- 1–3 short lowercase senses, **separated by semicolons**. Verbs start with "to".
- No Wiktionary markup, usage notes or definitions. A short parenthetical tag is allowed only to
  separate near-synonyms (`kuongea "to talk", kuzungumza "to converse"`).
- **Keep glosses distinct within your chunk**: two words with one gloss make a matching round
  ambiguous, and the build refuses the same gloss on two words within 30 frequency ranks.
- `reason`: one short clause.

## Swahili specifics
- **Verbs are infinitives** (`kusoma`, hint `v. -soma`). Gloss: "to read; to study".
- **Adjectives and possessives are stems** (`zuri`, hint `adj., -zuri`; `ake` "his; her; its").
- **Nouns** show the class pair and the plural (`noun, cl. 7/8, pl. vitabu`). Keep the hint; correct a
  wrong class only when you are sure.
- **Derived verbs** (causative, applicative, stative, reciprocal, passive) are cards when they have a
  meaning a learner must know: `kuzaliwa` "to be born", `kushindwa` "to be defeated; to fail",
  `kupatikana` "to be available", `kuonyesha` "to show". Drop one whose meaning is fully given by the
  base verb and the suffix (`kupigwa` "to be hit", `kusemea` "to speak for") unless it is very common.
  A gloss such as "Causative form of -x" is not a meaning: write one.
- **Inflected words are not cards** when the base is: `mbili` is a card (it is the citation form of
  "two"), `wawili` is not; `hii` "this" and `hiyo` "that" are cards, their other class forms are not.
  Drop a possessive or demonstrative class form (`yangu`, `huyo`), and a plural whose singular is a
  common word. Keep a plural that is the usual form (`mahusiano` "relationships"), with a noun hint.
- `kuwa`, `ni`, `na`, `kwa`, `katika`, `-a` "of" are cards: gloss their usual functions.
- Loanwords from Arabic and English in normal use are cards (`habari`, `daktari`, `hoteli`).
