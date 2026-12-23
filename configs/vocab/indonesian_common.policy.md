# Indonesian vocab adjudication policy

You are curating rows for a **Indonesian word ↔ English matching flashcard deck**. Each input word is a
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
  knowledge of Indonesian: Wiktionary may lack the common sense or list it last.
- `hint`: copy the proposed hint of the part you chose. Change it only to correct it.
- Prefer a content sense over a purely grammatical one when both are common.

## Keep or drop
- **Keep function words** with a short functional gloss.
- **Drop** (`decision: "drop"`, empty `hint` and `gloss`) when:
  - the rank is borrowed: the word is rare and its forms coincide with a name, an English word, an
    abbreviation or a more common word;
  - it is a personal, place, company or party name, a letter name, a symbol or a bound affix
    (languages, nationalities, religions, months and weekdays are cards);
  - it is an English word that Indonesian speakers do not use as Indonesian (it is in the web text only);
  - it is vulgar or a slur and its rank comes from a non-vulgar homograph;
  - it is only another spelling of a card that is more common. Say which one in `reason`.
- Otherwise keep. Do not drop an established loanword, or a derived word because its base is a card.

## Gloss style
- 1–3 short lowercase senses, **separated by semicolons**. Verbs start with "to".
- No Wiktionary markup, usage notes or definitions. A short parenthetical tag is allowed only to
  separate near-synonyms (`tetapi "but (formal)", tapi "but"`).
- **Keep glosses distinct within your chunk**: two words with one gloss make a matching round
  ambiguous, and the build refuses the same gloss on two words within 30 frequency ranks.
- `reason`: one short clause.

## Indonesian specifics
- **One card for the voices of a verb**: the card is the base (`baca`, hint `v., act. membaca`)
  when the base is used alone, and the meN- form (`mengeluarkan`, hint `v.`) when it is not. Keep the
  word you are given, except: drop an active or passive form (`memakan`, `dimakan`) if it only means
  the same as its base, unless the active form is the usual citation word (`melihat`, `mencari`).
- **Derived words are cards**: `pelajar`, `pelajaran`, `belajar`, `mengajar`, `terjadi`, `kebersihan`.
- **A word with a verb and a noun sense**: gloss the frequent one, or both when both are common
  (`kerja` "work; to work"). The hint names the more frequent one.
- `bisa` is "can; to be able", not "venom"; `dalam` "in; inside; deep"; `ini` "this". Wiktionary's first
  sense is often the rare one.
- **Colloquial words are cards**, tagged: `nggak` "no; not (colloquial)", `gue` "I (slang)", `banget`
  "very (colloquial)". When one word has several colloquial spellings, keep the most frequent.
- **Pronouns with register**: `saya` "I; me (formal)", `aku` "I; me (informal)", `Anda` "you (formal)",
  `kamu` "you (informal)"; `kita` "we (including you)", `kami` "we (not including you)".
- A word from an unrelated language in the corpus (`the`, `love`, `street`) is dropped. An English
  loan in normal Indonesian use is kept (`komputer`, `film`, `online`).
- Malay-only and archaic senses are not the frequent use: choose the Indonesian one.
