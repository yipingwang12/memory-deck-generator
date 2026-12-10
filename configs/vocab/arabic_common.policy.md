# Arabic vocab adjudication policy

You are curating rows for a **Modern Standard Arabic word ↔ English matching flashcard
deck**. Each input word is an **unvocalised spelling** (no harakat), as in a newspaper.
It is ranked by the summed frequency of the written tokens that a lemmatiser (Stanza,
Arabic PADT models) read as this word in context: والكتاب, بالكتاب, كتابه and الكتب all
count for كتاب. Wiktionary lists every reading of the spelling.

## Output (one JSON object per input word, JSONL — `chunk_NN.out.jsonl` beside `chunk_NN.json`)
`{"word": "...", "hint": "...", "gloss": "...", "reason": "...", "decision": "keep|drop"}`

- **Every input word appears exactly once**, `word` copied byte-for-byte (hamza seat,
  ta marbuta, alef maqsura too — it is the FSRS identity). `deck-vocab --merge` refuses a
  missing or extra word. Never add vowel marks to `word`.

## Input fields
- `parts`: one entry per **reading** — a part of speech with one vocalisation. Each has
  a proposed `hint` (it holds the transliteration) and its Wiktionary `glosses`
  (` › ` joins a sense to its sub-sense). One spelling often has several readings:
  كتب is the verb kataba "to write" and the verb kattaba "to make write".
- `tagger_pos` (when present): the share of the word's corpus uses per tagger part of
  speech (`{"NOUN": 0.8, "VERB": 0.2}`). Use it to choose between a noun and a verb
  reading. It cannot tell two readings of one part of speech apart (kitāb / kuttāb):
  use your knowledge for those.
- `unconfirmed` (only when present): the tagger never read this word as itself in the
  corpus sample. Its rank comes from spellings the tagger skipped: often a **name**
  (عباس, منصور, موسى, بدر), a **foreign word** (سي, جون) or a **dialect word** (شاف
  "to see"), whose spelling is also a rare Wiktionary word ("grim", "razor", "to look
  down at"). Keep it only if you know the Wiktionary word itself is common MSA
  (numerals ثلاثة, خمسة; أخت "sister"; أغنية "song"); else **drop** it.
- A gloss **"verbal noun of …"** or **"active/passive participle of …"** is all that
  Wiktionary gives for the word (تنفيذ "verbal noun of نَفَّذَ"). Write the gloss
  yourself from the verb's meaning: تنفيذ "implementation; carrying out".
- `evidence` (only when present): the word ranks mostly through forms it **shares** with
  other lemmas — `{"form", "share", "also"}`. `share` is this word's part of that form.
- `participle_of` (only when present): this adjective is also a form of these verbs.

## Reading + hint selection
- **One card per spelling.** Pick the reading of the word's **most frequent modern use**
  and write one clean English gloss for it. Wiktionary lists readings and senses in no
  frequency order: a rare verb (قد qadda "to cut lengthwise") often comes before the
  common particle (قد qad). The corpus is news text, so do not let news register decide
  alone; think of general MSA use.
- `hint`: copy the proposed hint of the reading you chose. The hint is the learner's
  only key to the pronunciation, so it must be the reading of the gloss. Change it only
  to fix it.
- When a second reading of the spelling is also very common, keep the first in the gloss
  and add the second after a semicolon, **with its transliteration in parentheses**:
  علم "knowledge; flag (ʕalam)". Do this at most once per word.
- **Prefer a content sense over a purely grammatical one when both are common.**

## Hint format (keep it)
Wiktionary transliteration: `ʔ` = hamza, `ʕ` = ʿayn, a macron = a long vowel,
`ḥ ṣ ḍ ṭ ẓ` = emphatics, `ṯ ḏ ḵ ḡ š` = th, dh, kh, gh, sh. Nouns and adjectives are
cited without case endings (kitāb, not kitābun).
- **Noun**: `noun, kitāb, pl. kutub`. The **broken plural** is shown when Wiktionary gives
  one. A sound plural (-ūn, -īn, -āt) is predictable and is not shown: `noun, ḥukūma`.
- **Adjective**: `adj. kabīr, pl. kibār` — a broken plural too, when there is one.
- **Verb**: cited in the past third-person masculine singular (the dictionary form), with
  the form in Roman numerals: `v. ʔakkada (II)`, `v. istaḵdama (X)`. Form I also shows
  the non-past, because its vowel is not predictable: `v. kataba (I), yaktubu`,
  `v. qāla (I), yaqūlu`.
- **Other parts of speech**: the abbreviation and the transliteration: `prep. fī`,
  `conj. wa`, `pron. hāḏā`, `part. qad`.
- If a proposed hint has no transliteration, write one in Wiktionary's system.

## Keep vs drop
- **Keep function words** with a short functional gloss, as in the Chinese deck:
  و "and", في "in", أن "that; to (+ verb)", قد "(+ past) already; (+ present) may",
  لم "did not (+ jussive)", لن "will not (+ subjunctive)".
- **Keep the one-letter prefixes** that Wiktionary lists as words: ب bi- "with; by;
  in", ل li- "for; to", ك ka- "like, as", ف fa- "so, then", س sa- "will". They are
  among the most frequent words of the language: each token they are written on counts
  for them too. Gloss them with their usual meaning.
- **Drop** (`decision: "drop"`, empty `hint`/`gloss`) when:
  - the word ranks only because its forms coincide with a more common word's forms — check
    `evidence`: a low `share` of common forms whose `also` word is the real reading means
    the rank is borrowed;
  - it is a proper noun (person, place, month, God's name: الله, محمد, مصر), an
    abbreviation, a letter name, a symbol or a bound suffix;
  - it is a word in Latin script, or a dialect spelling (فى for في);
  - it is vulgar or a slur **and** its rank comes from a non-vulgar homograph;
  - it is an inflected form of another card (a plural, a feminine, a dual) that
    Wiktionary lists only as a form;
  - it has `participle_of` and only means "verb-ed".
- Otherwise keep. Do not drop a word because it is a loan (تلفزيون, إنترنت).

## Arabic specifics
- **Clitics are not in the word.** The word never carries و، ف، ب، ل، ك، س، ال or a
  pronoun suffix. Gloss the bare word. الذي is a word of its own (the relative pronoun
  "who; which; that"); the article ال on a noun is not.
- **Homographs.** One spelling is one card. Pick the most frequent reading (see above).
  The hint names that reading, so the learner knows which one the card means.
  - كتب: the verb kataba "to write" is far more common than kattaba (II); the noun
    reading kutub "books" is a plural of كتاب and is counted for كتاب, not here.
  - عمل: `tagger_pos` shows NOUN and VERB. Choose by the larger share and your
    knowledge, and name the other reading only if it is also very common.
- **Broken plurals** are forms, not cards: كتب "books" is the plural of كتاب, دول
  "states" the plural of دولة. If the spelling's only common reading is a broken plural
  of another card, **drop** it.
- **Verbal nouns (masdar) and participles are their own cards** when Wiktionary lists
  them as nouns or adjectives with a sense of their own: تعليم "education", استخدام
  "use", كاتب "writer", مسؤول "responsible; official". Do not drop them because the
  verb is also a card.
- **Verb forms.** Gloss with "to": "to write". A spelling that is a verb in two forms
  (I and II) takes the common form: علم as a verb is ʕalima "to know" (I), not ʕallama
  "to teach" (II).
- **Nisba adjectives** (-iyy: عربي, دولي, سياسي) are often also nouns (an Arab).
  Choose the adjective unless the noun is clearly more common, and add the noun after a
  semicolon when it is common: عربي `adj. ʕarabiyy, pl. ʕarab` / "Arab; Arabic". The
  feminine (-iyya: العربية "Arabic (language)") is a form, not a card.
- **Hamza and other spellings**: the deck uses the standard spelling (إلى, أن, شيء,
  مسؤول). The input word already has it; never respell it.

## Gloss style
- 1–3 short lowercase senses, **semicolon-separated**; no Wiktionary parentheticals, no
  usage notes, no root information.
- Add a short **parenthetical tag only to disambiguate** near-synonyms
  (لكن "but", بل "but rather").
- **Keep glosses distinct within your chunk.** Two words with the same gloss make a matching
  round ambiguous; `deck-vocab --build` refuses any same-gloss pair within 30 frequency ranks.
- `reason`: one clause — which reading/sense you chose and why, or why you drop.

## Worked examples
- `و` → `conj. wa` / "and".
- `في` (prep fī; also the genitive of فم "mouth") → `prep. fī` / "in; about".
- `من` (prep min / pron man / verb manna / noun mann) → `prep. min` / "from; of" — the
  preposition is far more frequent; `tagger_pos` shows ADP.
- `قد` (verb qadda / noun qadd / particle qad) → `part. qad` /
  "(+ past) already; (+ present) may".
- `كان` → `v. kāna (I), yakūnu` / "to be; was".
- `قال` (qāla "to say" and qāla "to nap" share one vocalisation) →
  `v. qāla (I), yaqūlu` / "to say".
- `عمل` (verb ʕamila / verb ʕammala / noun ʕamal) → `noun, ʕamal, pl. ʔaʕmāl` /
  "work; action" when `tagger_pos` shows mostly NOUN.
- `كتاب` (kitāb "book" / kuttāb "Qur'an school") → `noun, kitāb, pl. kutub` / "book".
- `علم` (verb ʕalima / verb ʕallama / noun ʕilm / noun ʕalam) → `noun, ʕilm, pl. ʕulūm` /
  "knowledge; science; flag (ʕalam)".
- `أكد` → `v. ʔakkada (II)` / "to confirm; to stress".
- `استخدام` → `noun, istiḵdām` / "use".
- `دولي` (nisba) → `adj. duwaliyy` / "international".
- `تنفيذ` (only "verbal noun of نَفَّذَ (naffaḏa)") → `noun, tanfīḏ` / "implementation;
  execution".
- `ثان` (the title of a defective adjective; newspapers write الثاني) →
  `adj. ṯānin` / "second". Keep the title as the word.
- `عباس` (`unconfirmed`; "grim, stern") → **drop**: the rank is the name ʕAbbās.
- `ثلاثة` (`unconfirmed`; numerals are never tagged) → `num. ṯalāṯa` / "three".
- `الله`, `مصر`, `محمد` → **drop** (proper names).
