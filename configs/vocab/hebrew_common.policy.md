# Hebrew vocab adjudication policy

You are curating rows for a **Modern Hebrew word ↔ English matching flashcard deck**. Each
input word is a Wiktionary headword, ranked by the summed frequency of its surface forms,
with every reading Wiktionary lists for that spelling. Most tokens were mapped to the
headword by a lemmatiser that read them in context (Stanza, Hebrew combined models): it
split the prefix clitics off (*והבית* → *בית*) and the pronoun suffixes (*ביתו* → *בית*).

## Output (one JSON object per input word, JSONL — `chunk_NN.out.jsonl` beside `chunk_NN.json`)
`{"word": "...", "hint": "...", "gloss": "...", "reason": "...", "decision": "keep|drop"}`

- **Every input word appears exactly once**, `word` copied byte-for-byte. It is the
  unvocalized spelling (no niqqud) and the FSRS identity. Never add vowel marks to it,
  never change ktiv male (ויתר, דיבר) to defective spelling or back.
  `deck-vocab --merge` refuses a missing or extra word.

## Input fields
- `parts`: one entry per **reading** — one part of speech with one transliteration. Each
  has a proposed `hint` and its Wiktionary `glosses` (` › ` joins a sense to its sub-sense).
  Two parts with the same POS and another transliteration are **homographs**: one spelling,
  two words (ספר: séfer "book", sapár "barber"; the verb safár "to count").
- `evidence` (only when present): the word ranks mostly through forms it **shares** with
  other headwords — `{"form", "share", "also"}`. `share` is this word's part of that form.
- `participle_of` (only when present): this adjective is also a form of these verbs.

## One card per spelling — choose the reading
- The card is the spelling. Choose the reading a reader of a modern newspaper or a
  conversation meets **most often**, and gloss that one. Wiktionary lists readings in no
  frequency order. ספר → séfer "book" (not sapár, not safár). דבר → davár "thing; word"
  (the verb dibér is written דיבר). שנה → shaná "year".
- Gloss **only the chosen reading**. Add a second reading only when it is nearly as
  common and short to add: `אם` "if; mother" is wrong (two words), so pick `im` "if";
  `ערב` → érev "evening" alone.
- If the most common reading is **missing from the input** (אלה "these": the input has only
  "goddess"), add it from your knowledge, with its hint, and say so in `reason`.
- `reason`: name the reading you chose and the readings you passed over.

## Hint (the card shows no vowels, so the hint carries the pronunciation)
Format, one line, comma-separated:

| Word kind | Hint | Example |
|---|---|---|
| noun | `<translit>, <gender>, pl. <plural translit>` | `séfer, m., pl. sfarím` |
| noun, no plural given / mass | `<translit>, <gender>` | `avír, m.` |
| noun, plural only | `<translit>, <gender> pl.` | `máyim, m. pl.` |
| noun, both genders | `<translit>, m./f.` | `kól, m./f.` |
| verb | `<translit>, v. (<binyan>)` | `katáv, v. (pa'al)` |
| other | `<translit>, <POS abbreviation>` | `gadól, adj.`, `al, prep.`, `lo, adv.` |

- **Copy the proposed hint of the part you chose.** It is built from Wiktionary's head
  line. Change it only to fix it, or when no part has a transliteration.
- **Transliteration**: Wiktionary's scheme — stress mark on the stressed vowel (`séfer`,
  `katáv`), `kh` for כ/ח, `ts` for צ, `'` for a pronounced ע/א between vowels or a vocal
  shva (`k'táv`). If you must write one, use that scheme and mark the stress.
- **Plural**: transliterated in the same scheme, with its stress mark (`báyit, m., pl.
  batím`; `ishá, f., pl. nashím`; `yom, m., pl. yamím`). The proposed hint shows
  Wiktionary's plural in Hebrew script (`pl. בתים`): **always rewrite it in Latin letters**,
  reading it from that Hebrew plural, never from memory alone. Most plurals stress the last
  syllable (-ím, -ót). Mark the vowel change the plural makes (séfer → sfarím, ir → arím):
  that is why the hint carries it. Add a plural only for a noun whose plural Wiktionary
  gives, or whose plural you are sure of; never invent an irregular plural.
  - Body parts and time words that pair use the **dual** speakers say, even when
    Wiktionary lists another plural: עין `áyin, f., pl. enáyim` (not eynót "springs"),
    יד `yad, f., pl. yadáyim`, רגל `régel, f., pl. ragláyim`.
  - **Leave the plural out** when speakers do not use it (אדם: people are `bney adám`,
    never adamím) — write `adám, m.`.
  - When the given plural belongs to **another sense** (יד → ידות "handles"), give the
    plural of the sense the card teaches (`yad, f., pl. yadáyim`).
- **Gender**: `m.` / `f.` from Wiktionary. A noun in ־ה/־ת is usually feminine, but trust
  the input over the rule (לילה is m.).
- **Binyan**: one of `pa'al`, `nif'al`, `pi'el`, `pu'al`, `hif'il`, `huf'al`, `hitpa'el`.
  Leave it out if neither the input nor certain knowledge gives it.

## Keep vs drop
- **Keep acronyms that are ordinary words** (written with gershayim): `יו"ר` "chairman",
  `מנכ"ל` "CEO; director general", `עו"ד` "lawyer", `נדל"ן` "real estate", `ש"ח` "shekel",
  `ח"כ` "member of the Knesset", `בי"ח` "hospital". Hint: how it is **said**, in the same
  scheme, with stress, then gender (`mankál, m., pl. mankalím`; `nadlán, m.`). When speakers
  read it out as the full phrase, give the phrase (`עו"ד` → `orékh-dín, m.`). Never copy
  Wiktionary's letter-by-letter romanization (`Yo.R.`, `O"D`, `K.M.Sh.`).
- **Keep function words** with a short functional gloss, as in the Chinese deck:
  `של` "of; belonging to", `את` "(marks a definite direct object)", `לא` "not; no",
  `גם` "also", `כי` "because; that".
- **Keep inflected prepositions that are cards** (their base is a one-letter prefix, so
  Wiktionary has no separate headword for it): `לי` "to me; (I have)", `לו` "to him",
  `להם` "to them", `בו` "in it; in him", `ממנו` "from him; than him". Hint: the proposed
  one (`lahém, prep.`).
- **Drop** (`decision: "drop"`, empty `hint`/`gloss`) when:
  - the word ranks only because its forms coincide with a more common word's forms — check
    `evidence`: a low `share` of common forms whose `also` word is the real reading means
    the rank is borrowed;
  - it is a proper noun, a place, a person, or an acronym of a name (`ארה"ב` USA, `צה"ל`
    IDF), a letter name (`מ"ם`, `יו"ד`, `חי"ת`), a number written in letters (`ט"ו`,
    `י"ט`), or a bound prefix or suffix;
  - it is an inflected form of another card that Wiktionary also files as a headword
    (a construct form, a possessed form, a conjugated verb form) and it has no meaning
    the base word does not give. Keep it when it does: `לפני` "before" (not "to the
    face of"), `אחרי` "after", `ידי` → drop unless used alone (it ranks from על ידי "by");
  - it is vulgar or a slur **and** its rank comes from a non-vulgar homograph;
  - it has `participle_of` and only means "verb-ed".
- Otherwise keep. Do not drop a word because it is a loan (`אינטרנט`, `טלפון`).

## Gloss style
- 1–3 short lowercase senses, **semicolon-separated**; no Wiktionary parentheticals, no
  usage notes, no "construct state of …".
- Add a short **parenthetical tag only to disambiguate** near-synonyms
  (`אבל` "but", `אך` "but (formal)"; `ילד` "child; boy", `ילדה` "girl").
- **Keep glosses distinct within your chunk.** Two words with the same gloss make a
  matching round ambiguous; `deck-vocab --build` refuses any same-gloss pair within 30
  frequency ranks.
- `reason`: one clause — which reading/sense you chose and why, or why you drop.

## Hebrew specifics
- **Verbs** are cited in the 3rd person masculine singular past (`כתב` "he wrote"),
  Wiktionary's headword. Gloss with "to": "to write". The infinitive (`לכתוב`) is not a
  separate card unless Wiktionary lists it as a word of its own with its own meaning
  (`לעשות`, `להיות` — keep, glossed as the verb, only if the base verb is not in the deck;
  otherwise drop as a form).
- **Present participles** (`יודע`, `אומר`, `עובד`) are verb forms. Keep one only when it is
  a noun or adjective of its own with a meaning the verb does not give (`עובד` "worker",
  `שופט` "judge", `מורה` "teacher"); then gloss that meaning, hint as a noun.
- **Construct forms** (`בית־` in `בית ספר`) are the same word: they rank under the
  base noun. A frequent construct-only word (`בעל`, `ידי`, `בני`) follows the drop rule above.
- **Prefixes are never cards**: ו "and", ה "the", ב "in", ל "to", מ "from", ש "that",
  כ "as". They are taught with the grammar, not as words. Their free forms are cards:
  `מן` → `min, prep.` / "from" (not "manna").
- **Proper-noun uses were removed from the rank** (תל in תל אביב, בני in בני ברק), but
  a word can still rank from a name. If its rank must come from a name, drop it.
- **Pronouns**: `אני` "I", `הוא` "he; it (m.)", `היא` "she; it (f.)", `אתה` "you (m. sg.)",
  `את` — the pronoun "you (f. sg.)" and the object marker share this spelling; choose the
  object marker (far more frequent) and say so in `reason`.
- **Ktiv male**: the card shows the newspaper spelling. Two spellings of one word
  (`מאוד` / `מאד`, `כל` / `כול`) are one card: drop the rarer one with reason "spelling
  variant of X".
- **Gender pairs** (`תלמיד` / `תלמידה`, `ילד` / `ילדה`): both are cards; tag the gloss
  when it would clash (`student`, `student (f.)`).

## Worked examples
- `ספר` (séfer book / sapár barber / safár to count) → keep, `séfer, m., pl. sfarím` /
  "book"; reason "séfer 'book' is the common reading; sapár, safár rarer".
- `של` → `shel, prep.` / "of; belonging to".
- `את` (prep et / pron at / noun et "shovel") → keep, `et, prep.` /
  "(marks a definite direct object)".
- `היה` → `hayá, v. (pa'al)` / "to be; to exist".
- `דיבר` → `dibér, v. (pi'el)` / "to speak".
- `להם` → `lahém, prep.` / "to them; (they have)".
- `מים` → `máyim, m. pl.` / "water".
- `ישראל` → **drop**: proper noun.
- `צריך` → `tsaríkh, adj.` / "must; needs (to)".
