# Turkish vocab adjudication policy

You are curating rows for a **Turkish word ↔ English matching flashcard deck**. Each input
word is a lemma ranked by the summed frequency of its surface forms, with every part of
speech and sense Wiktionary lists for it. Most forms were mapped to the lemma by a
lemmatiser that read them in context (Stanza, Turkish IMST models).

## Output (one JSON object per input word, JSONL — `chunk_NN.out.jsonl` beside `chunk_NN.json`)
`{"word": "...", "hint": "...", "gloss": "...", "reason": "...", "decision": "keep|drop"}`

- **Every input word appears exactly once**, `word` copied byte-for-byte (dotted and
  dotless i too — it is the FSRS identity). `deck-vocab --merge` refuses a missing or
  extra word.

## Input fields
- `parts`: one entry per part of speech, each with a proposed `hint` and its Wiktionary
  `glosses` (` › ` joins a sense to its sub-sense).
- `evidence` (only when present): the word ranks mostly through forms it **shares** with
  other lemmas — `{"form", "share", "also"}`. `share` is this word's part of that form.
- `case_twin` (only when present): another lemma differs from this one only by capitals.
- `participle_of` (only when present): this adjective is also a form of these verbs.

## Sense + hint selection
- Pick the part of speech and sense of the word's **most frequent modern use**, and write
  one clean English gloss for it. Wiktionary lists senses in no frequency order. The
  corpus is news text, so do not let news register decide alone; think of general use.
- `hint`: copy the proposed hint of the part you chose. Change it only to fix it (a wrong
  aorist), or to make it the plain part-of-speech abbreviation of the part you chose.
- **Prefer a content sense over a purely grammatical one when both are common.**

## Keep vs drop
- **Keep function words** with a short functional gloss, as in the Chinese deck
  (被 "by (passive marker)"): `ve` "and", `için` "for; in order to", `mi` "(question particle)".
- **Drop** (`decision: "drop"`, empty `hint`/`gloss`) when:
  - the word ranks only because its forms coincide with a more common word's forms — check
    `evidence`: a low `share` of common forms whose `also` word is the real reading means the
    rank is borrowed;
  - the lemmatiser invented the rank: a noun or adjective whose frequency must come from
    a homograph verb form (`alan` "field" is real, but a rare noun that only exists because
    `-an` participles look like it is not), and you cannot think of the word as common;
  - it is a proper noun, an abbreviation (`ABD`, `AB`, `TBMM`), a letter name, a symbol,
    or a bound suffix;
  - it is vulgar or a slur **and** its rank comes from a non-vulgar homograph;
  - it is an inflected form of another card (`olan`, `olarak` are kept only if Wiktionary
    lists them as words of their own with a meaning the verb does not give: `olarak` "as");
  - it has `participle_of` and only means "verb-ed".
- Otherwise keep. Do not drop a word because it is a loan from English or French.

## Gloss style
- 1–3 short lowercase senses, **semicolon-separated**; no Wiktionary parentheticals, no
  "[+ dative]" labels, no usage notes.
- Add a short **parenthetical tag only to disambiguate** near-synonyms
  (`ama` "but", `fakat` "but (formal)").
- **Keep glosses distinct within your chunk.** Two words with the same gloss make a matching
  round ambiguous; `deck-vocab --build` refuses any same-gloss pair within 30 frequency ranks.
- `reason`: one clause — which part/sense you chose and why, or why you drop.

## Turkish specifics
- **Verbs** are cited in the infinitive (`gelmek`). Gloss with "to": "to come". The hint
  is `v., aor. gelir` — the aorist third person, because its vowel is not predictable from
  the stem (gider, alır, gelir). Keep it.
- **Light-verb compounds** (`etmek`, `olmak`, `yapmak` + noun) are not cards; the noun
  is (`devam` "continuation", from `devam etmek` "to continue"). Gloss such a noun with its
  noun sense; add the verb meaning only when the noun alone is never used:
  `teşekkür` "thanks (teşekkür etmek: to thank)".
- **Nouns**: hint `noun`, or `noun, acc. rengi` when the stem changes before a vowel
  (consonant softening k → ğ, p → b, ç → c, t → d; dropped vowel şehir → şehri). Keep it.
- **Pronoun case forms are not cards** (`beni`, `bana`, `sana`, `onu`, `bizi`): the pronoun
  is. **Keep the possessive genitives** (`benim` "my; mine", `senin` "your; yours",
  `bizim` "our; ours"), as possessives are kept in the other decks.
- **Vowel-harmony spellings of one clitic are one card**: keep the most frequent spelling
  and drop the others (`de` kept, `da` dropped; `mi` kept, `mı`/`mu`/`mü` dropped).
- **A gloss may cover two parts of speech when both are common** (`yüz` "hundred; face",
  `yemek` "to eat; food; meal", `neden` "why; reason"). The hint names the more frequent one.
- **`participle_of` is not a drop reason by itself**: keep a word with a common meaning of
  its own (`var` "there is", `iç` "inside").
- **Demonyms are cards** (`Türk` "Turk; Turkish", `Rus` "Russian"); country and city names
  are not.
- **Postpositions** (`için`, `göre`, `kadar`, `gibi`, `ile`) are cards; gloss their
  usual meaning ("according to", "as … as; until", "like", "with").
- **Derived words are their own cards** when Wiktionary has them: `başkan` "president",
  `başkanlık` "presidency". Do not drop a derived noun because its base is also a card.
- **Personal names are not cards.** Many Turkish given names and surnames are also words
  (`murat` "wish", `yılmaz` "fearless", `ihsan` "kindness"). Drop such a word when its rank
  must come from the name (news text: *Murat Kurum*, *Ahmet Yılmaz*) and the word sense is
  rare. Keep it when the word sense is common in its own right (`deniz` "sea").
- **Letter names are not cards** (`a`, `e`: "The name of the Latin script letter"). Keep an
  interjection or particle with the same spelling only if it is common (`a` "oh!").
- **Circumflex spellings.** Modern spelling often drops the circumflex: `hal` is usually
  hâl "state, condition", not hal "covered market". Gloss the common reading of the
  spelling as it is written; never change `word`.
- **Words from Arabic/Persian with a near-synonym of Turkish origin** are both kept, tagged
  apart when their glosses would clash (`cevap` "answer", `yanıt` "answer (formal)").

## Worked examples
- `ve` → `conj.` / "and".
- `olmak` → `v., aor. olur` / "to be; to become".
- `göre` → `postp.` / "according to".
- `alan` (noun "field, area"; also the participle of `almak`) → keep, `noun` / "area; field".
- `abd` / `Abd` → **drop**: the abbreviation ABD (USA).
