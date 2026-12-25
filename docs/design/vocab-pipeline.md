# Vocab pipeline (`deck-vocab`) — Chinese, German, Polish

Frequency-ranked expansion of the `memory-quiz-app` hanzi↔meaning **matching** deck
(`vocab_chinese_common`), 267 → 5257 words (2026-07-23).

## Why a curation tool, not a generated deck

The deck is **`source: manual`** — a load-bearing contract: it's protected from the
`deck-export` full-clear (`deck_export._is_manual`) *and* the orchestrator's `decks` sync,
and it carries live FSRS history (`item_key = sha256(hanzi)[:16]`). So it is **not** a
first-class generated deck (which a full re-export would rebuild non-deterministically).
Instead, like the equations deck: heavy lifting → **committed data** → deterministic
`build`. The seed 267 are frozen **byte-identical** (hanzi unchanged → FSRS keys survive).

## Data sources (both free)

- **wordfreq** — frequency ranking (`top_n_list('zh', …)`).
- **CC-CEDICT** — pinyin + glosses, **CC-BY-SA 4.0** (attribution + share-alike on the
  artifact; `cache/cedict_ts.u8`, fetched from mdbg.net).

## Stages

1. **Seed** — existing 267 rows, frozen verbatim (`vocab.load_seed`).
2. **Rank + route** (`vocab.rank_candidates`) — wordfreq-ranked hanzi in CC-CEDICT minus the
   seed. Each candidate is **clean** (single reading, ≤3 senses → CEDICT first-gloss is
   safe, ~63%) or **needs-LLM** (polyphone ∪ multi-sense ∪ function-word signal, ~37%).
   The router exists because CEDICT's *first* sense is often wrong for the frequent use
   (被→"quilt" not the passive marker; 更→gēng not gèng).
3. **Adjudicate** (needs-LLM only) — an **audited** per-word pass picks the frequency-correct
   reading + sense and writes one short gloss, logging the choice + reason to
   `*.audit.jsonl`. Policy: `configs/vocab/chinese_common.policy.md`. Keep grammatical words
   with functional glosses (被 "by (passive marker)"); drop only surname/variant-only
   non-words. The 5k run used a fan-out of 19 subagents over frequency-band chunks
   (in-session, no API key); a Batch-API path is equivalent.
4. **Assemble** (`deck-vocab build`, deterministic, offline) — merge seed + clean + curated,
   order by wordfreq rank (item_key is hanzi-hash → position-free), verify no duplicate
   hanzi + **band-scoped gloss uniqueness**, stamp the envelope (`source: manual`).

## Band-scoped gloss uniqueness

English has no 5000+ distinct short glosses, so global gloss uniqueness (the old 267-word
invariant) is impossible. But a matching **round** only ever co-displays words within one
frequency band — `matching.plan_rounds` stable-sorts the due set by `freq_band`
(`FREQ_BAND_SIZE = 30`) before chunking into rounds. So glosses only need to be unique
within any `FREQ_BAND_SIZE` window of the frequency-ordered deck (`vocab.band_collisions`;
quiz-side `test_no_ambiguous_round_band_scoped`). The 5k build had 4 residual near-synonym
collisions (每/各 "each", 力量/权力 "power", …), fixed with disambiguating tags → 0.

## CLI

```
deck-vocab                      # preview: clean/needs-LLM split (no writes)
deck-vocab --curate             # prepare needs-LLM chunk files for the adjudication pass
deck-vocab --build              # assemble committed curated rows → artifact (deterministic)
```

Committed data: `configs/vocab/chinese_common.{yaml,curated.jsonl,audit.jsonl,policy.md}`.
`build` reproduces the exact artifact shipped in `memory-quiz-app/data/decks/`.

## Extending to 10k

Raise `target_n`; re-run route → adjudicate the new needs-LLM words → rebuild. The seed +
existing curated rows stay frozen; only new words are adjudicated.

## HSK words (2026-11-11) — 5257 → 7711

The frequency ranking misses textbook vocabulary. Against HSK 3.0 (GF 0025-2021), the deck
held every HSK word up to wordfreq rank ~5000, but 374 words of HSK levels 1–3 ranked lower:
汉字 (5872), 洗澡, 行李, 沙发, 早餐 — common in a classroom, rare in web text.

The config's `include` block names a level list and a selection rule:

```yaml
include:
  name: "HSK 3.0"
  list: hsk30.tsv        # word<TAB>level; level 7 = levels 7–9
  max_rank: 10000        # any level, if ranked inside the top 10,000
  all_levels_upto: 3     # levels 1–3 at any rank (unranked words too)
```

`hsk30.tsv` is the simplified form + lowest level of each word in
github.com/drkameleon/complete-hsk-vocabulary (MIT), 10,969 words (the official list's
11,092 counts some words twice).

- `deck-vocab` (preview) — how many list words are new, the clean / needs-LLM split, and
  list words CC-CEDICT does not have (15: 不太, 车上, 送到 — compositional, left out).
- `--curate` — needs-LLM words → `chunk_list_NN.json`; clean rows → `chunk_list_qa_NN.json`
  for review. Both under `data/decks/vocab_chunks/zh/` (gitignored).
- `--merge` — every `chunk_*.out.jsonl` (keyed on `hanzi`, newest file wins) + clean rows →
  inserted into the committed curated file **in wordfreq-rank order**. Existing rows stay
  byte for byte and keep their order; the committed audit stays as a prefix and the new
  adjudications are appended. A needs-LLM word without an adjudication stops the merge.
  New rows carry `source` (`llm` / `cedict-first`); the old rows have none.
- `--build` — as before.

Rank order matters because the quiz bands a matching round by the word's **position** in
the deck (`matching.freq_band = index // 30`). Appending 2454 words of rank 5000–35000 after
the deck's tail would be harmless for history (item keys are hanzi hashes) but would put a
level-1 word like 汉字 in a band of rare words.

The first pass (2026-11-11) added 2454 words: 640 needs-LLM words adjudicated, all 1831 clean
rows read, 993 rows re-glossed or dropped. What the review caught:

- **Pointer glosses.** A "clean" CC-CEDICT entry can be a pointer: 知识分子 "variant of
  知識分子", 体检 "abbr. for 体格检查", erhua words "erhua variant of X". The router counts
  senses, not content; these took the pointer as the gloss.
- **Erhua duplicates.** HSK lists 女孩儿 beside 女孩. An erhua form whose base is already a
  card is dropped (15 words; also 干吗 beside 干嘛, 有一点儿 beside 有点). An erhua form
  with no base card stays (玩意儿, 有空儿, 干活儿).
- **Near-synonyms.** HSK lists pairs that a matching tile cannot tell apart: 星期日 / 星期天,
  剧场 / 剧院, 部件 / 零件, 一路顺风 / 一路平安. Each pair is tagged apart ("Sunday (formal)" /
  "Sunday (spoken)"), even where the band check would not catch it.

## Inflected languages — German and Polish (2026-11-08)

`configs/vocab/{german,polish}_common.yaml` (`lang: de` / `lang: pl`) run the same
curate-then-assemble contract from a different source: **wordfreq × Wiktionary**, read from
the kaikki.org extracts (`cache/kaikki_<code>/`, ~95 MB gzipped each, gitignored; kaikki.org
is not Wikimedia, so no `wiki-open` window). Code: `vocab_kaikki.py`.

### Stages

1. **Lexicon** (`load_lexicon`) — one streaming pass over the extract. Keeps every lemma
   entry of a kept part of speech (no proper names, affixes or phrases; no multi-word
   lemmas) as one record per POS (`glosses`, `gender`, `plural`, `plural_only`, `aspect`,
   `partner`), with obsolete/archaic/dialectal/Middle-Polish senses removed. Indexes the
   **wanted** surface forms (wordfreq's top `surface_n`) to their lemmas from two sources:
   single-token inflection-table forms (`source: declension|conjugation`) and form-of/alt-of
   entries. Head forms without a `source` are **other words** (aspect partner, diminutive)
   and are never indexed. A derived cache `lexicon_n<N>_v<V>.json` makes re-runs ~instant —
   bump `_LEXICON_VERSION` when the parse changes.
2. **Rank** (`rank_lemmas`) — a lemma's score is the sum of its surface forms' wordfreq
   frequencies. A form shared by several lemmas is split (`_split_frequencies`): evenly at
   first, then for three rounds **in proportion to what each lemma earns from its other
   forms**. A preposition/conjunction/particle/adverb/interjection/numeral whose citation
   form IS the surface claims the full frequency, because it has no other forms by nature.
3. **Route** — needs-LLM = function word ∪ multi-POS ∪ >3 senses ∪ **aspect pair** (Polish
   pair shares one English gloss) ∪ **shared evidence** (>50% of the score held as a
   minority share of shared forms) ∪ **case twin** (another lemma differs only by
   capitals). Clean rows take the first gloss, parentheticals removed, two synonyms at most.
4. **Adjudicate** — `deck-vocab --config … --curate` writes `chunk_NN.json` under
   `data/decks/vocab_chunks/<lang>/`; the audited pass writes `chunk_NN.out.jsonl` beside
   each, per `configs/vocab/<lang>_common.policy.md`. Each record carries `evidence` (top
   shared forms + who else claims them) so the pass can drop a word whose rank is borrowed.
5. **Merge** (`--merge`) — clean + adjudicated rows in rank order → committed
   `*.curated.jsonl` (`word`/`hint`/`gloss`/`source`) + `*.audit.jsonl`. Refuses a missing
   word. Drops come off `target_n`. Adjudicated rows = the committed audit first, then the
   chunk outputs oldest file first, so a newer adjudication of a word replaces an older one
   (by file time, not file name). A clean row no `--review-clean` pass has read gets
   `source: kaikki-unreviewed`.
6. **Build** — the shared `build`: unique words, band-scoped gloss uniqueness, artifact with
   `items`/`hints`/`labels`, `lang`, and `source: manual`.

### What the preview runs found (and the rule each produced)

| Symptom | Cause | Rule |
|---|---|---|
| `einen` "to unite" at rank 17 | even split of the article's forms | proportional split + shared-evidence routing |
| `der` credited to `anderer`, `sieben` to `durchsieben` | split table forms (`der andere`, `siebe durch`) read as separable stems | skip every multi-token form |
| `od` (from) lost to `oda` (ode) | an indeclinable word has no other forms to earn from | citation claim for indeclinable POS |
| `vier` lost to `Vier` | numeral not in the claim set | numerals claim too; case twins go to the LLM |
| `stary, ale jary` as a card | multi-word lemma's table lists `stary` | multi-word lemmas are not cards |

Preview split at `target_n: 5000`: **German 3299 clean / 1701 LLM**, **Polish 2627 clean /
2373 LLM**. Particle verbs (`anfangen`) rank from their joined forms only (`anfangen`,
`angefangen`, *dass er anfängt*), so they rank somewhat low; that is the price of not
inflating every rare particle verb.

### Hint line

The quiz shows the hint below the word (`hints` array; Chinese keeps `pinyin`):
German noun `der, pl. Tische` (article only with no plural; `die (pl.)` for plural-only);
Polish noun `m.`/`f.`/`n.` or `pl. only`; Polish verb `impf. ↔ zrobić`; else a POS
abbreviation (`conj.`, `v.`, …). **Aspect pairs are two cards** — the policy tags the
perfective's gloss so the pair stays apart in a round.

### Identity

`item_key = sha256(word)[:16]`, with capitals: `Essen` and `essen` are two cards. The
config pins `config_path` (the quiz's sessions key) and `license`, so a rebuild cannot
strand history — the Chinese config now pins its shipped values too (they had drifted
from what `build` wrote: `manual/chinese_common.yaml` vs the shipped
`manual/vocab_chinese_common.yaml`).

### German capitalisation — the noun-plural verb problem (2026-11-09)

wordfreq lowercases, which erases the capital that marks a German noun. After lowercasing,
nearly every form of a noun such as *Schule* is also a form of the verb *schulen*
(`schule` = *die Schule* / *ich schule*; `schulen` = *die Schulen* / *schulen*), and the
verb alone owns a few rare forms (`schulte`). The proportional split rewards forms of
its own, so it handed the verb almost everything: `schulen` rank 354 vs *Schule* 959,
*Ende* 1461 behind `enden` 162, *Arbeit* 1275. In the top 5000, 368 verbs earned >60% of
their score from forms shared with a noun, and 276 of those nouns ranked below their verb.
The shared-evidence flag pointed the wrong way (the verb held the majority share).

**Fix — case split from a case-preserving corpus.** `case_shares` reads the Leipzig
Corpora Collection word list (`deu_news_2024_1M-words.txt`, CC BY 4.0, gitignored under
`cache/leipzig_de/`; config `case_counts`) and gives, per lowercase form, the share of
uses written with a capital, minus the sentence-initial baseline measured on forms that
can be no noun (~5%): `Ende` 10288 vs `ende` 22. `rank_lemmas(case_shares=…)` splits a
mixed-case form before the proportional split: capitalised share → capitalised lemmas,
the rest → the others.

**Guard — only against words that seldom start sentences.** The split applies only when
every lowercase lemma is a verb, adjective or numeral (verb-second order keeps verbs off
sentence starts). Function words, adverbs and interjections start sentences far above the
baseline, so `Aber`, `Ja`, `Hallo`, `Jetzt` would otherwise borrow their capitals; those
forms keep the plain split. Cost: *Morgen* (morning) stays behind *morgen* (tomorrow).

**Safety net.** A lowercase verb that still earns >50% of its score from forms shared with
a capitalised noun *without* case data is flagged `noun_collision` and sent to the LLM
with the noun named.

Result (top 5000): *Ende* 1461→173, *Arbeit* 1275→186, *Frage* 929→138, *Folge*
3027→302; `schulen` 354→3774, `punkten`/`grenzen` out; `spielen`, `glauben`, `wissen`
unchanged. 79 words swapped in the top 1000 (nouns in, borrowed-rank verbs out).
`--merge` now sets aside adjudications for words a re-rank moved past `target_n` instead
of failing, so they wait for the deck to grow.

### Lemma counts in context — measured shares (2026-11-09)

The kaikki form index is a dictionary lookup: it lists every lemma a lowercase form *can*
be, never which one it *is*. wordfreq has no sentences, so a contextual lemmatiser cannot
run on it. The split rules above (proportional split, citation claim, case split, LLM
flags) all guess what context would show.

**Design — measure the split, keep wordfreq's frequencies.** `deck-vocab --tag-corpus`
(module `vocab_lemmas`) lemmatises a sample of a Leipzig news corpus and caches
`surface, lemma, POS, count` rows (config `lemma_corpus`, `lemma_counts`; gitignored
under `cache/lemma_counts/`). `vocab_kaikki.measured_shares` maps each tagger
(lemma, POS) to a kaikki headword and gives, per form, the share of its uses that is
each headword. `rank_lemmas(measured=…)` splits a measured form by those shares; the
case split and the proportional split apply only to forms without enough data
(< 20 mapped uses, or < 50% of uses mapped). wordfreq stays the frequency source: a
news corpus over-ranks *Regierung* and under-ranks *Mama*, but the *split* of a form
between its lemmas is much less genre-bound.

**Taggers.** German: spaCy `de_core_news_md` with the parser — a `svp` child joins a
separable particle to its verb (*fängt … an* → *anfangen*), which the one-token form
index cannot see. 1M sentences ≈ 11 min. Polish: Stanza (PDB models in `cache/stanza`):
spaCy's Polish lemmatiser left capitalised forms unlemmatised (*Robię*) and read every
*lata* as *rok*; Stanza tells *lata* (flies, → latać) from *lata* (years) by context.
300k sentences ≈ 40 min. Both are the optional `lemmas` extra. About 2% of the Polish
corpus lines are double-encoded (*te¿* for *też*); `skip_chars` drops them. Leipzig
files are sorted alphabetically, so the sample takes every k-th line.

**Mapping rules** (`_headword`), each from a preview failure:
- an adjective, adverb or pronoun form that is its own kaikki headword keeps its uses
  (the tagger reduces *später* → *spät*, *erste* → *erster*, and — the UD convention —
  *ona*/*oni*/*ono* → *on*). It brings in oblique pronoun forms too (*nich*, *nim*);
  the policy drops those. Not for verbs: *jestem* (I am) is also the interjection
  "present!", so a verb-form headword cannot be told from the verb;
- an exact headword is accepted even when the form index does not list it for the form
  (*anfangen* for `fängt`);
- a capitalised lemma may map to the form's lowercase headword, never the reverse — in
  German a capital marks a noun (*erster* ≠ *Erster*).

**German tagging rules** (`de_token_lemma`): skip a sentence's first token and any token
after punctuation other than a comma — a question starts with its verb and quoted speech
starts mid-sentence, and the tagger reads those capitals as nouns (*Muss*, *Ich*,
*Bitte*); a capitalised *sie*/*ihr* inside a sentence is formal (*Sie*, *Ihnen* → *Sie*).
Single capital letters (*S*, *D* from abbreviations) are never ranked.

**`unmeasured`** (config list): verb forms used mostly as formulas, which the tagger reads
as the verb — Polish *proszę* (please → prosić), *dziękuję*, *przepraszam*, *słucham*,
*znaczy*. They keep the heuristic split, where the interjection claims its own form.

Result vs. the heuristic ranking (top 1000 overlap): German 922, Polish 946. Shared-form
LLM flags: German 197 → 33, Polish 132 → 3. Polish gains *wszystko* 2741→85, *warto*
(not the river *Warta*), *temu*, *dane*; *lat* goes to *rok* (years), not *lato*.

**Participles.** An adjective that a verb lists as one of its forms is flagged
`participle_of` for the LLM: drop a plain "verb-ed" (*durchgeführt*), keep one with its
own meaning (*ausgezeichnet*, *zmęczony*). Verbal uses (*wurde durchgeführt*) already go
to the verb through the measured shares.

### Arabic — clitics, vowel marks and homographs (2026-12-10)

`configs/vocab/arabic_common.yaml` (`lang: ar`, Modern Standard Arabic). Code:
`vocab_arabic.py` (join key, Stanza tokens, head data, hint), called from
`vocab_kaikki`, `vocab_lemmas` and `vocab_cli`. Tagger: Stanza `ar` (PADT models) on
150k sentences of the Leipzig `ara_news_2022_1M` corpus (≈ 39 min, 3.6M tokens).

**The card word has no vowel marks.** It is the Wiktionary page title (كتاب), as a
newspaper writes it. The pronunciation is not in the word, so the hint carries it.

**One join key.** The three sources write Arabic differently. wordfreq applies NFKC and
then removes every mark of class Mn (harakat, shadda, sukun, tanwin, dagger alef) and
tatweel (`wordfreq/preprocess.py`, `remove_marks`). It keeps hamza letters, ta marbuta
and alef maqsura: أن / ان, على / علي and مدرسة / مدرسه are separate surfaces. kaikki
titles are unvocalised; head, table and form-of forms are vocalised (الْكِتَاب). Stanza
lemmas are vocalised (قَال, ذٰلِكَ, اِسم). `ar_norm` applies wordfreq's rule to all
three, and also maps alef wasla (ٱ, a letter, not a mark) to alef, because only
vocalised table forms have it. The hamza-less spellings (ان, الى, فى) are not folded:
Stanza reads them in context and gives the standard lemma (ان → أنّ, الى → إلى).

**Clitics — measured, not guessed.** wordfreq keeps a whole written token: والكتاب,
وقال, كتابه and بأن are surfaces of their own (وفي is the 66th most frequent surface).
Wiktionary tables list no clitic forms. Stanza's MWT step splits the token into words
(وقال → و + قال, كتابه → كتاب + ه); the article ال stays on its noun.

| Finding | Rule |
|---|---|
| A clitic token belongs to its content word | `ar_token_lemma`: drop pronoun suffixes (ه، ها، هم … tagged PRON) from the end and prefixes (و ف ب ل ك س) from the start; the first word left gives the lemma. A preposition with only a suffix keeps the preposition (بها → ب, عليه → على). |
| و, ب, ل, ف, س earn their frequency as prefixes: و is on 8.5% of tokens (308k), ب 130k, ل 126k, س 16k, ف 13k | each prefix gets a `CLITIC` row; `clitic_shares` adds its rate per token to the surface's measured shares, beside the content word's full share. Without it ف and س have only their rare bare tokens (surface ranks ~2,300 and ~2,100); with it the lemma ranks are ف 21, س 91, ك 364. A suffix is not counted: it is not the free pronoun هو. |
| Defective nouns: Stanza ثاني / ماضي / تحدي, Wiktionary titles ثان / ماض / تحد; also حوالى vs حوالي, سبت vs السبت | `lemma_aliases`: a tagger lemma that is no title tries, in order, without its final ya, with ya/alef maqsura swapped, with the article. The lexicon keeps these alias titles as headwords. |
| Wiktionary gives many verbal nouns only as "verbal noun of نَفَّذَ" (تنفيذ, تعزيز, اتخاذ, 2,307 entries), and participles only as "participle of" | such an entry stays a lemma (its derived sense keeps the gloss); the router sends a `DERIVED_GLOSS` to the LLM to write the meaning. A derived sense beside other senses stays a form-of sense, and its form-of link to the verb is removed: استخدام is a word, not a form of استخدم. |
| Verbal nouns and participles in a verb's conjugation table (مواجهة in واجه's table, no page of its own) | a derived table form counts for its verb only when Wiktionary has no page for it. |
| بن (in بن سلمان) gave its name uses to the noun bunn "coffee"; names (عباس, منصور, بدر) and foreign words (سي, جون) ranked as rare homographs | `skip_upos: [PROPN]` drops name rows, and a surface used mostly as a name earns nothing. A word the tagger never read as itself (fewer than 50 uses) is `unconfirmed` and goes to the LLM, which drops names, foreign words and dialect (شاف). Numerals are never tagged, so they are unconfirmed too; the LLM keeps them. |
| Stanza lemmatises هي → هو, so the few rows with lemma هي are noise | `tagger_pos` (POS shares per lemma, shown to the LLM for noun/verb homographs) needs 50 uses. |

**Homographs — one card per spelling.** كتب is kataba "to write" and kattaba "to make
write"; عمل is the noun ʕamal and the verbs ʕamila, ʕammala. A part is now a POS **and**
a vocalisation (`vocalized`, from the canonical head form), so each reading keeps its
transliteration, glosses and hint (`_merge_part`). Two readings mean two parts, so the
word goes to the LLM, which picks the most frequent reading with help from
`tagger_pos` (عمل: NOUN 0.79). Two entries with one vocalisation (قال "to say" and
"to nap") are one part.

**Hint** (`ar_hint`): POS + Wiktionary transliteration (`ʔ` hamza, `ʕ` ʿayn); a broken
plural for nouns and adjectives (`noun, kitāb, pl. kutub`; a sound -ūn/-īn/-āt plural is
predictable and not shown, `is_broken_plural`); a verb's form, and for form I the
non-past, whose vowel is not predictable (`v. kataba (I), yaktubu`, `v. ʔakkada (II)`).
An abbreviation without a dot takes a comma (`noun, …`), so `hint_kind` still reads it.

**Gaps.** Wiktionary lacks some frequent nisba adjectives (أمني "security", غذائي,
تنفيذي, انتخابي — only no-gloss verb-form pages share the spelling), so they cannot be
cards. A defective word's card is its title (ثان), not the newspaper's الثاني.

Preview at `target_n: 5000`: **1644 clean / 3356 needs-LLM** — homographs, function words,
derived glosses and unconfirmed words. 8.4% of tagged tokens have a lemma with no
Wiktionary page before the alias rules (mostly names and the missing nisbas).

### Hebrew (2026-12-10)

Config `configs/vocab/hebrew_common.yaml` (`lang: he`), policy
`hebrew_common.policy.md`. Tagger: Stanza `he` combined models (tokenize, mwt, pos,
lemma; `cache/stanza/he/`), 150k sentences of `heb_news_2020_1M` (Leipzig, CC BY 4.0) at
about 110 sentences/s (~25 min). Preview at `target_n: 5000`: **3813 clean / 1187 LLM**.

**The card word is the unvocalized spelling**, as in newspapers; English Wiktionary
titles are unvocalized already. The pronunciation goes in the hint, from the
`romanization` head form: `séfer, m., pl. ספרים`, `katáv, v. (pa'al)`, `gadól, adj.`,
`máyim, m. pl.`, `kól, m./f.`. The plural is unvocalized Hebrew (Wiktionary gives no
romanized plural). The binyan comes from the head template code, else from the
`construction-…` sense tag.

**One normalisation for every join** (`he_norm`): NFKC, then remove every `Mn` mark
(niqqud, dagesh, cantillation) — what wordfreq does. wordfreq keeps the gershayim ״ and
the ASCII " apart (צה״ל / צה"ל are two surfaces), and the geresh ׳ and ' too, so both
become ASCII; `he_surfaces` merges the surfaces and adds their frequencies. A maqaf or
hyphen at either end goes (kaikki writes construct forms as `כְּתַב־`, prefixes as
`לְ־`). Final letters stay. wordfreq splits at a maqaf (בית־ספר → בית, ספר) and keeps
the clitics on the word (והבית is one token).

**Prefix clitics** (ו ה ב ל מ ש כ). Wiktionary's tables give only the definite form
(הבית); every other prefixed token (בבית, ולבית, שהבית) is under no lemma. Stanza's MWT
processor splits the token; `he_token_lemma` counts it for its content word: strip the
prefix words, strip a pronoun suffix (a PRON after a preposition, noun or verb; after
ו/ש/ה it is a free pronoun: ואני, שהוא), take the first word left. A free pronoun keeps
its own spelling (Stanza lemmatises every personal pronoun to הוא). Inflected
prepositions follow the preposition: שלה → של, אותו → את (Wiktionary lists them as its
forms). A one-letter preposition with a suffix (לי, לו, להם, בו, ממנו) has no word to go
to, so it is a card of its own; `_he_sense` also keeps Wiktionary's "Form of ל־ …" sense
as its own sense. The bare prefix (ב in ב-2020) is skipped. Function words (של, את, על,
לא) rank from their free tokens plus their prefixed ones (ושל, שעל).

**Coverage.** The form index alone gave a lemma to 68% of wordfreq's Hebrew mass (top
150k); the measured shares bring it to 81%. Most of the rest is proper nouns, numbers,
single letters and compound prepositions that Wiktionary has no headword for (באמצעות,
בעקבות, לצד). A prefixed token is under no Wiktionary lemma, so a few tagged uses are
the only evidence: config `measured_min_count_unlisted: 3` measures such a surface from
3 uses instead of 20 (+5% of the mass: אגודות, אולימפית, אבותיהם).

**What the preview runs found (and the rule each produced):**

| Symptom | Cause | Rule |
|---|---|---|
| יותר "more" shared with ויתר; אתה with עם | a pointed table form with no link, stripped of its marks, is a defective spelling (יְוַתֵּר → יותר) | index a table form only by its link target (Wiktionary's full spelling) or when it is unpointed; the table repeats every form unpointed |
| ספר a form of סיפר; הוא of היא | Wiktionary's "defective spelling of" (`misspelling`) and archaic/Biblical alt-of entries | drop those targets: newspapers use ktiv male |
| בית a form of the letter name בי"ת | a proper-noun entry's alt-of | an entry that can be no card (name, root, letter) joins no form |
| ל (lamedh, a root letter) gains לי/לו/להם | form-of target ל־ normalises to one letter | one-letter titles are never headwords; a form of a one-letter prefix is a sense of its own |
| מן only "manna" | מן prep is "alternative form of מִ־" | the alt-of rule above covers a prefix too |
| חשוב, סדר, שבת get a verb reading | "bare infinitive of …" senses carry no form-of tag | such a sense is a form |
| הגיע, נראה with no binyan | template codes `hif`, `nif`; some entries have none | full code table + the `construction-…` sense tag |
| עלה hint ʕālā, קודם qóḏɛm | the scholarly romanization is listed first | prefer a romanization in the modern scheme (Latin, acute accents, ') |
| יכול "can" missing 5000 uses; כל gets none of כול | Stanza lemmas in another spelling (יכל, כול) | `he_respell_counts`: a lemma that is a form of one headword moves to it; else to the surface's own headword one mater (ו/י) away. Not any mater variant: בהן "in them" is one vav from בוהן "thumb". Tagger uses on headwords: 81% → 85% |
| תל "tell (mound)" rank ~250, בן, בית high | proper-noun uses (תל אביב, בני ברק, בית שמש) | `he_drop_proper`: a measured surface keeps only its non-PROPN share of the frequency |

**Homographs.** One spelling is one card. `_merge_part` merges entries of one POS only
when their transliteration matches too, so ספר keeps séfer "book", sapár "barber" and
safár "to count" as three parts: the candidate is multi-POS and goes to the LLM, which
picks the most frequent reading (policy).

**Not solved.** wordfreq's acronyms with gershayim (יו"ר, עו"ד, דו"ח) never reach the
ranker (`_WORD` refuses the quote); they are abbreviations, which the policy drops
anyway. Wiktionary's Hebrew senses run in historical order, so a clean row's first gloss
is sometimes old (עבודה "worship, service", סרט "ribbon"): run `--review-clean` on the
Hebrew deck before shipping.

## Etymology lines — non-cognate Polish and German words (2026-12-09)

The quiz word table shows one short line under the gloss of each word that is **not** an
English cognate: a cognate's `≈ English` line already gives the learner a hook, the other
3,571 words had none (44 more marked cognate after the first pass, 2026-12-09).

**What Wiktionary gives.** Of the 4,920 deck words, 4,861 have an etymology in the kaikki
dump. About half name their parts (`af`/`surf` templates, or `:af` / `:deverbal` inside the
`ety` template): *samochód* = samo- + chód, *nauczyciel* = nauczyć + -ciel. The rest are
borrowings (~660) or say only "Inherited from Old Polish *dom*" (~1,540), which is useless
to a learner. The parts also come without meanings, and Wiktionary's affix senses are
grammar jargon.

**So an LLM writes the line, from evidence.** `deck-vocab --etymology` gathers per word:
the prose (the leading "Etymology tree" chain dropped, cut to 350 chars), the Proto- roots
from that tree, and the parts followed two levels deep, each glossed (deck gloss first,
else Wiktionary's first sense). Agents write one row per word per
`configs/vocab/polish_common.etymology.policy.md`:

| kind | line |
|---|---|
| parts | `z- ‘(perfective)’ + rozumieć ‘understand’ (roz- ‘apart’ + umieć ‘know how’)` |
| derived | `← odpowiedzieć ‘answer’ (od- ‘back’ + powiedzieć ‘say’)` |
| borrowed | `← Czech muset ← Middle High German müezen ‘must’` |
| inherited | `Proto-Slavic *domъ ‘house’; akin to Latin domus (English domestic)` |

The second level (in parentheses) is shown only when a part itself visibly breaks down.
Inherited lines carry a known relative (English first, then Latin, Greek, German) only when
it is a true cognate; disputed etymologies say "perhaps". The policy holds one affix gloss
table so every chunk glosses *na-* or *-nik* the same way. `src` records whether the line
is all Wiktionary or adds LLM knowledge.

**Contract.** `polish_common.etymology.jsonl` has a row for every non-cognate word and none
for a cognate; `build` refuses either break. `--etymology` queues only words with no
committed row, so a grown deck adds chunks for its new words alone.

**German (2026-12-09).** Same code and contract; `german_common.etymology.policy.md` holds
the German rules. Non-cognate = `kind: null` in the cognate file: 2,635 of 4,794 words.
Wiktionary names parts for 1,547 of them and gives prose for 2,441; German prose names the
Proto-(West-)Germanic form inline, so `roots` (from the etymology tree) is nearly always
empty. What differs from Polish:

- **English relatives are the main hook.** The cognate filter rejected inherited links whose
  meaning drifted (`Tier` ~ deer, `Zeit` ~ tide, `Stadt` ~ stead, `bekommen` ~ become); the
  line gives them with the old meaning stated. Archaic English words (eke, snell, yare) are
  not used.
- **Part glosses use the English twin** where the meaning matches (`Welt ‘world’`,
  `-schaft ‘-ship’`, `-los ‘-less’`); linking elements (`-s-`, `-es-`, `-n-`) are left out.
- Separable / inseparable / two-way prefix tables, and calques (`Zufall`, after Latin
  *accidēns*).

## Turkish (2026-12-10)

Same stages as German and Polish (`configs/vocab/turkish_common.*`), 4,815 words.

- **Lemmas.** Wiktionary's Turkish form tables are thin, so the corpus decides: Stanza
  `tr` (IMST models, `cache/stanza/tr`) tags 300,000 Leipzig `tur_news_2024_1M` sentences.
  `lemma_headwords: true` keeps every tagger lemma in the lexicon even when no wanted surface
  form reaches it. A verb lemma becomes its infinitive by vowel harmony (`gel` → `gelmek`,
  `al` → `almak`); the copula `i-` alone is skipped; the first letter's dotted/dotless i is
  taken from the token (`tr_lower`: I→ı, İ→i).
- **Hint.** Verbs show the aorist (`v., aor. gider`), the one verb form a learner cannot
  predict. Nouns show the accusative only when the stem changes (`noun, acc. rengi`).
- **Policy.** `turkish_common.policy.md`: vowel-harmony variants of one clitic are one card
  (`de` kept, `da` dropped), pronoun case forms dropped, light-verb nouns glossed with their
  verb (`teşekkür` "thanks (teşekkür etmek: to thank)"), circumflex spellings (`hâl`).
- **Cognates.** Borrowings with a recognisable English relative, including words English took
  from Turkish (`yoğurt`, `köşk` → kiosk; `via` null). 805 words.
- **Etymology.** Arabic borrowings give the three-letter root and Turkish relatives in Latin
  transliteration; inherited words the Proto-Turkic form; language-reform coinages their parts
  and, when known, the French word they echo (`örgüt`, 1935, organisation).
- **IPA.** Wiktionary for 3,637 words, LLM for 1,178 (`turkish_common.ipa_llm.jsonl`).

## Swahili and Indonesian (2026-12-22)

Same curate, merge and build stages as the other Wiktionary decks (`configs/vocab/{swahili,indonesian}_common.*`),
but no tagger: affix rules map a surface form to its headword. Code: `vocab_swahili.py`, `vocab_indonesian.py`.

**Indonesian**
- wordfreq has a small list (31,108 words). It is enough for 5,000 lemmas.
- **One card for the voices of a verb.** Wiktionary files `membaca` as "active of baca" and `dibaca` as "passive of
  baca"; `adapt_entry` makes these forms. A base in `-kan` is only an imperative, so its active form is the card
  (`keluarkan` → `mengeluarkan`).
- `analyse` maps an unlisted surface: remove `-lah/-kah/-pun`, then `-nya/-ku/-mu`, then read a bare `-kan/-i` base or a
  `di-/ku-/kau-` passive as its meN- verb.
- After adjudication, check base / active pairs across chunks: agents see one half each and can drop both.

**Swahili**
- wordfreq has no Swahili and Stanza has no model. `--count-corpus` counts open corpora into `frequencies`: news, web
  (CC-100, every 6th line) and talk (Global Voices, TED). The three groups have equal weight. It needs `pyarrow`
  for the news file, which is not a project dependency.
- Uses with a capital do not count for a lowercase word: *Simba* is a football club, `simba` is a lion.
- **A verb card is the infinitive** (`kusoma`, hint `v. -soma`); Wiktionary's title is the stem, which can also be a noun.
- `analyse_verb` splits subject, tense, relative and object prefixes and takes the longest known stem. It runs only on a
  surface that Wiktionary lists nowhere, so `watoto` stays a noun.
- A form with a meaning after the colon is a word ("Passive form of -zaa: to be born" → `kuzaliwa`). A passive with no
  meaning counts for its active verb.
- `-pa` and `-ita` have no infinitive on their head line. Without the rule in `_is_stem_entry`, `kupa` and `kuita` are lost.

**Both**
- **Citation claim** (`_CITATION_CLAIMS`): a headword claims its own spelling in the frequency split. Without it `simba`
  lost to the rare verb `kusimba`, `mke` "wife" ranked 4,354 and `surah` took the uses of `surat`.
- **Extra words** (`extra: *.extra.jsonl`): Wiktionary has no page for many common words (`berbagai`, `membutuhkan`,
  `hakuna`, `kitaalamu`). An LLM pass over the unmapped surfaces wrote them, with gloss. A row `{form, word}` links a
  spelling to a word that has a page. The loader refuses an extra word that Wiktionary has.
- **Audit** (2026-12-22): a fresh agent read 200 random cards of each deck: no wrong gloss, 12 hint faults, 11 weak
  cards. The faults it named were fixed, and the pattern behind most of them (extra nouns with no class) in the whole
  Swahili deck. The auditor is the same model as the writers, so this does not replace a native speaker.
- Sizes: Swahili 4,736, Indonesian 4,802.

**Word-table data** (2026-12-23)
- **Cognates**: Swahili 605, Indonesian 1,231. A cognate must help an English reader; rules in `*.cognates.policy.md`.
- **IPA** (`vocab_ipa_rules.py`): Wiktionary has 367 Swahili and 3,952 Indonesian words. Then a hand entry
  (`indonesian_common.ipa_llm.jsonl`), then the spelling rule (source `translit`, `*` in the quiz). Against Wiktionary the
  rules are exact for 95.1% of the Swahili and 91.2% of the Indonesian words. Indonesian spelling does not show /ə/ and
  /e/: the rule takes the vowel from the longest known root. A root of three letters or fewer with an `e` is not used,
  because it matches by chance.
- **Etymology evidence**: `add_infinitives` puts a Swahili stem page under its infinitive; `add_bases` adds the
  Indonesian root (`base`). Both can name a homonym, and the policy tells the writers to reject it.
- **Etymology lines**: Swahili: 3,787 of 4,131 non-cognate words have a line; Indonesian: 3,272 of 3,571 non-cognate words have a line. The rest are `none`.
  Two pilot chunks were read in full and gave the policies their final rules. The session then compared the sources
  and affix glosses across the chunks and read a random 230–260 lines per deck. No writer had a dictionary other than
  the Wiktionary evidence, so an `llm` line is model knowledge, and "perhaps" in a line marks real doubt.
- The Leipzig corpus site did not answer on 2026-12-22, so neither deck uses it.

## Semantic classes (2026-12-08, all words since 2026-12-22)

Every word of the eight decks has one code (`<deck>_common.semantic.jsonl`); the codes and rules are in
`configs/vocab/semantic_classes.policy.md`. Display only: the quiz word table filters on it.

- **Nouns and verbs** (2026-12-08): WordNet's classes, split into ~336 subclasses.
- **Adjectives, adverbs, function words** (2026-12-22, 7,710 words): WordNet puts nearly all adjectives in one
  class, so these have 31 classes and 173 subclasses of our own, plus an `other` in each class.
- **Classified by meaning, not by word**: the 7,710 words have 6,116 distinct (tag, gloss) pairs. Eight Sonnet
  agents took them sorted by first sense, so one agent saw the same meaning in all languages together.
- **Check**: a ninth agent coded a random 500 without seeing the others. Same subclass 94% on the 487 pairs that
  were ready. Both sides are the same model with the same policy, so this measures how clear the policy is, not
  how correct the codes are.
- **Consistency pass**: 217 first senses had more than one code. Most are real differences (*old* person / thing);
  37 codes were changed, and the choices are now rules in the policy.
- 121 words are in an `other` subclass. Weak spots: *would rather*, *sometime*, *as far as*, *advanced*.
- **When a deck grows**, classify the new words too: `--build` warns about words with no code.

## Verb families (Polish, 2026-12-22)

Each of the 1,138 Polish verbs has its prefixes, its base verb and the role of the outermost prefix (`aspect` or
`meaning`). Rows: `polish_common.verb_families.jsonl`; names: `polish_common.verb_families.yaml`; rules:
`polish_common.verb_families.policy.md`. Code: `vocab_families.py`. Display only.

- 819 verbs have a prefix. 220 families have two or more verbs and cover 925; 63 have five or more and cover 537.
- **Two bases, one family** when their prefixed verbs are aspect partners: `iść / chodzić`, `dać / dawać`.
- **Draft by script, judged by agents**: the etymology lines gave a draft; four Sonnet agents judged every verb.
  Verbs were sorted by draft family, so one agent saw a whole family.
- **Check**: a fifth agent (Opus) analysed 160 random verbs without the draft. Same base 154, same prefixes 157,
  same role 157. After it, 34 rows were changed so that one stem has one label.
- 109 rows are `clear: false`: the link to the base is only historical (`przestać` / `stać`).
- **When the deck grows**, add a row per new verb. The build fails on a stale word, an unknown prefix, or a base
  that two verbs share and no family names. It does not report a verb with no row.

## Verb patterns (Arabic, Turkish, Indonesian, Swahili, 2026-12-24)

Each verb of these four decks has its base and its affixes, each affix with a name. A family is the verbs that share
a base. Only verbs are in it, not the nouns and adjectives of the same root. Config key `verb_patterns: {rows, names}`;
files `<lang>_common.verb_patterns.{jsonl,yaml,policy.md}`. Code: `vocab_verb_patterns.py`. Display only: item
identities do not change. Polish keeps its own `verb_families`.

| Deck | Verbs | Families of 2+ (verbs in them) | Second and third labels | `clear: false` |
|---|---|---|---|---|
| Arabic | 708 | 128 (290) | form I–X; role of the form (causative, reflexive …); root type (sound, hollow …) | 22 |
| Turkish | 583 | 133 (305) | suffixes; built from a verb, a noun or adjective, or simple | 30 |
| Indonesian | 978 | 207 (489) | affix pattern (`meN-…-kan`, `ber-` …) | 4 |
| Swahili | 1,268 | 303 (805) | extensions; origin of the base | 9 |

- **Families are small.** Polish has 63 families of five or more; these decks have 19 (Swahili), 3, 3 and 1. The
  affix or form is the more useful filter here.
- **Draft by script, judged by agents**, sorted by draft base so that one agent sees a whole family.
- **Check**: an Opus agent analysed 120 random verbs per deck without the answers.

| Deck | Same base | Same affixes | Other label |
|---|---|---|---|
| Arabic | 119 | 120 | role 110 |
| Turkish | 115 | 114 | – |
| Indonesian | 118 | 120 | – |
| Swahili | 109 | 112 | origin 114 |

  The numbers are from before the corrections that the check caused. The check and the first pass are both language
  models, so they can share an error. No speaker of the languages has read the rows.
- **Least certain**: the role of an Arabic form, the origin of a Swahili base (52 are `unknown`), and Swahili bases
  where the simple verb is rare.
- **When the deck grows**, add a row per new verb.

## Status and history (from PRD §8)

- Source: **wordfreq** frequency ranking ⋈ **CC-CEDICT** (CC-BY-SA 4.0) for pinyin + glosses. A curation tool for the quiz's `matching` deck, **not** a full-export deck: the deck stays `source: manual` (protected from the clear + orchestrator sync; carries live FSRS history), so — like equations' curated content — heavy lifting is done once and **committed as data**, then `build` assembles the artifact deterministically (offline, no API key).
- Pipeline: `rank_candidates` routes each candidate into *clean* (single reading/≤3 senses → CC-CEDICT first-gloss is safe, ~63%) or *needs-LLM* (polyphone ∪ multi-sense ∪ function-word, ~37%, where the first sense is unreliable — 被→"quilt" not the passive marker). Needs-LLM words get an **audited per-word LLM adjudication** (frequency-correct reading+sense + one short gloss + logged reason). The existing 267-word seed is frozen byte-identical (FSRS keys survive). Grown **267→5257** (2026-07-23). **+2454 HSK 3.0 words → 7711 (2026-11-11)**: the config's `include` list adds every HSK word ranked inside wordfreq's top 10,000 plus HSK levels 1–3 at any rank (汉字, 洗澡, 行李 rank low in web text), inserted in rank order; `--curate`/`--merge` for zh. See vocab-pipeline.md "HSK words".
- Gloss uniqueness is **band-scoped** (`band_collisions`, `FREQ_BAND_SIZE` window): English has no 5000+ distinct short glosses, and a matching round only co-displays same-band words. `deck-vocab build` reproduces the exact artifact shipped to `memory-quiz-app`.
- Committed data: `configs/vocab/chinese_common.{yaml,curated.jsonl,audit.jsonl,policy.md}`. See [`docs/design/vocab-pipeline.md`](vocab-pipeline.md) and the quiz's [`matching-mode.md`](../../../memory-quiz-app/docs/design/matching-mode.md).
- **German + Polish** (2026-11-08, `lang: de|pl`, `vocab_kaikki.py`): wordfreq surface forms → lemmas via the kaikki.org Wiktionary extracts, frequency summed per lemma (shared forms split by each lemma's other evidence). Same route → adjudicate → build contract, plus a `--merge` step that joins clean rows with the adjudicated chunk outputs. Hint line = article + plural / gender / aspect partner (artifact `hints`). Polish aspect pairs are two cards, perfective gloss tagged. Configs: `configs/vocab/{german,polish}_common.{yaml,policy.md}`. **Polish first pass done 2026-11-08**: top 1000 lemmas → 985 words (751 LLM-adjudicated by 11 subagents over 70-word chunks + a review pass over the 290 clean rows, 15 dropped); committed `polish_common.{curated,audit}.jsonl`. **German first pass done 2026-11-08**: top 1000 lemmas → 917 words (575 LLM-adjudicated by 8 subagents + review of the 447 clean rows, 83 dropped — letter names, verbs that borrow a noun plural's frequency (`schulen` ← *Schulen*), place names, web-corpus artifacts). **2026-11-09:** German ranking now splits noun/verb forms by capitalisation from the Leipzig Corpora Collection (CC BY 4.0) — *Ende* 1461→173, *Arbeit* 1275→186; 79 words swapped in the top 1000. See vocab-pipeline.md "German capitalisation". **2026-11-09 (later):** both languages split shared forms by **measured** lemma shares from a lemmatised Leipzig news sample (`deck-vocab --tag-corpus`; spaCy German, Stanza Polish) — *da-* words and separable verbs recover (*dabei* 1210→126, *stattfinden* 1267→256), base verbs lose borrowed split uses (*bereiten* 549→2973), borrowed-form LLM flags de 197→33, pl 132→3; Polish *wszystko* 2741→85, *warto* in, *Warta* out; participle adjectives are flagged for the LLM; surface cutoffs raised (de 80k, pl 150k) for the 5000-word target. See vocab-pipeline.md "Lemma counts in context". **Grown to 5000 (2026-11-09):** German 4794 words, Polish 4920 (needs-LLM words adjudicated in 100-word chunks by 28 subagents; every never-reviewed clean row checked by 18 review subagents, which re-glossed ~25% and dropped ~2%; deck-wide glosses made distinct). Items are now `<deck stem>|<word>` with a `words` display array — the bare word made German *ich* and Polish *ich* one FSRS card; the quiz's `scripts/rekey_vocab_identities.py` moved the studied cards' state. Wiktionary files feminine counterparts (`pani` ← `pan`) as form-of; the lexicon treats a "female/male equivalent of" sense as a word of its own. To grow a deck, raise `target_n`, `--curate`, and keep the existing adjudications (the committed audit holds them; the chunk outputs under `data/decks/` are gitignored). **Since 2026-11-10 the code reads the committed audit too**: `--curate`, `--review-clean` and `--merge` take it as the base record and the chunk outputs add to it, newest file winning per word (it was filename order; a `chunk_zz_dedup` file existed to win that sort). A merge with no chunk dir reproduces both committed decks byte for byte. Clean rows no review has read are written `source: kaikki-unreviewed` (none today), and `build` warns on them. **Etymology lines (2026-12-09, Polish):** every non-cognate word (3,571) gets one short line for the quiz word table — its parts two levels deep, its base word, its borrowing chain, or for inherited words the Proto-Slavic form and a known relative. LLM-written from Wiktionary evidence (`deck-vocab --etymology` / `--etymology-merge`, `polish_common.etymology.{jsonl,policy.md}`) → artifact `etymology`. **German (2026-12-09):** the 2,635 non-cognate words (`kind: null`), Proto-Germanic forms, and English relatives the cognate filter rejected for meaning drift (*Tier* ~ deer, *Zeit* ~ tide) with the old meaning stated (`german_common.etymology.{jsonl,policy.md}`). See vocab-pipeline.md "Etymology lines".
- `build` now takes `config_path` and `license` from the config, so a rebuild keeps the shipped artifact's identity (the Chinese build had drifted to `manual/chinese_common.yaml`).
