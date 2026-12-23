# Indonesian vocab — etymology line policy

Used by `memory-quiz-app` (word table and match tiles): one short line that helps a learner
remember the word by what it is made of or where it came from.

**Only non-cognate words get a line** (`cognate: false` in `indonesian_common.cognates.jsonl`).
A cognate's English word already explains it.

## Input and output

Input: `chunk_NN.json` (from `deck-vocab --etymology`), one record per word: `word`, `hint`, `gloss`, and the
evidence: `ety` (Wiktionary prose, cut at 350 characters), `roots` (Proto- forms, oldest first, branches mixed), `parts`
(the first analysis that Wiktionary gives, one level deeper, each with a gloss), `alt` (other analyses), or `base` (the longest known word inside a word
that has no other evidence; found by rule, so check it).
Much of the evidence is empty; use your own knowledge then.

Output: `chunk_NN.out.jsonl`, **one row per input record, same order**:

```json
{"word": "membaca", "kind": "parts", "ety": "meN- ‘(active verb)’ + baca ‘read’", "src": "wiktionary"}
```

- `kind`: `parts` | `derived` | `borrowed` | `inherited` | `none`
- `ety`: the line the learner sees, **at most 160 characters**; `null` only for `none`
- `src`: `wiktionary` when the evidence holds every claim in the line; `llm` when any part, meaning, root or relative
  comes from your own knowledge. `null` for `none`.

Glosses are in ‘curly single quotes’, 1–3 English words. Do not start the line with the word itself or its deck gloss.

**Truth comes before a good hook.** Never invent a relative, a Proto- form or a source word. Mark a real but
unproved link with "perhaps". Give no Proto- form when the evidence has none and you are not sure of it.

## The kinds, and how to write each

**`parts`** — a root with affixes, a reduplication or a compound. This is the most useful kind: Indonesian builds large
families on one root. Write the parts with ` + `, prefixes with a hyphen after and suffixes with a hyphen before:

- `perjalanan` → `per- -an ‘(noun)’ + jalan ‘road; go’`
- `mengerjakan` → `meN- ‘(active verb)’ + kerja ‘work’ + -kan ‘(do to something)’`
- `keadilan` → `ke- -an ‘-ness’ + adil ‘just’ (← Arabic ʿadl)`
- `matahari` → `mata ‘eye’ + hari ‘day’`

Write the nasal prefixes as `meN-` and `peN-`: the N changes with the next sound and p, t, k, s are lost (`menulis` =
meN- + tulis). Never leave the root without a gloss: the root is the hook.

**Second level.** In parentheses after the root, add where the root comes from when that is a good hook: an English
relative (`kelas ‘class’`), an Arabic or Sanskrit source, or its own parts. Do not go to a third level.

**`derived`** — from ONE other word with no clear affix, a clipping or an acronym: `short for tidak ‘not’`, `acronym: pemilihan umum ‘general election’`, `onomatopoeic`.

**`borrowed`** — a loan with no clear English relative. Give the source language and the word, with its meaning when it
differs from the deck gloss:

- Sanskrit: `← Sanskrit bhāṣā ‘speech’`. Many have an Indo-European relative in English; give it when it is certain:
  `← Sanskrit mukha ‘mouth, face’`; `← Sanskrit agni ‘fire’ (English ignite)`.
- Arabic: add **common Indonesian words from the same root**: `← Arabic ḥukm ‘judgement’; same root as hakim ‘judge’`.
- Dutch: show the parts that an English speaker can see: `← Dutch kantoor ‘office’ (English counter)`;
  `← Dutch koelkast ‘cool’ + ‘chest’`; `← Dutch handdoek ‘hand cloth’`.
- Portuguese, Tamil, Persian, Hokkien, Javanese: the same way.
- Latin transliteration only. At most two steps. "From Malay" says nothing, so go to the source behind Malay.

**`inherited`** — an Austronesian root that does not break down (`rumah`, `makan`, `air`). "Inherited from Malay X" is
useless. Give the oldest form in the evidence with its meaning, then **a relative that the learner may know** when a
true one exists (Tagalog, Hawaiian, Māori, Malagasy, Javanese):

- `Proto-Malayo-Polynesian *lima ‘hand; five’; Hawaiian lima ‘five; hand’`
- `Proto-Malayo-Polynesian *mata ‘eye’; Hawaiian maka, Māori mata`

**A Proto- form alone is not a hook.** With no meaning that differs, no relative and no family word in Indonesian, use
`none` (`besar`: "Proto-Malayic *bəsar" teaches nothing).

**`none`** — no evidence, and you know nothing reliable: `ety: null, src: null`.

**The evidence can be wrong.** `parts` and `base` are often a homonym or a wrong affix (*sekarang* is not karang ‘coral’).
Reject a part whose meaning does not lead to the word.

`src` stays `wiktionary` when the only addition is a gloss from the table below.

## Gloss table (use these, for consistency across chunks)

| Affix | Gloss | Affix | Gloss |
|---|---|---|---|
| meN- | ‘(active verb)’ | di- | ‘(passive)’ |
| ber- | ‘have’, ‘do’ or ‘be’ — say which | ter- (adjective) | ‘most’ |
| ter- (verb) | ‘(state; by accident)’ — say which | peN- | ‘-er; tool’ — say which |
| peN- -an | ‘-ing; process of’ | per- -an | ‘(noun)’ |
| ke- -an (noun) | ‘-ness’ | ke- -an (verb) | ‘suffer; too’ — say which |
| -an | ‘(result; thing)’ | -kan | ‘(do to something)’ or ‘cause to’ |
| -i | ‘(do to, at)’ | memper- | ‘make more’ or ‘treat as’ |
| se- | ‘one’, ‘same’ or ‘as … as’ — say which | -nya | ‘the; its’ |
| se- (setelah, sebelum, selama) | ‘at the point of’ | se- -nya | ‘(adverb)’ |
| ke- (ordinal) | ‘-th’ | ke- -i | ‘(do to something)’ |
| -lah | ‘(emphasis)’ | -kah | ‘(question)’ |
| -isasi, -isme, -is | ‘-ization’, ‘-ism’, ‘-ist’ | antar- | ‘between’ |
| per- | ‘(cause)’ | reduplication | ‘(repeated; many)’ |
| -wan/-man, -wati | ‘person’ | maha-, pra-, pasca-, tuna- | ‘great’, ‘before’, ‘after’, ‘without’ |

## Checks before you write a row

- One row per input record, in input order, valid JSON per line. No row for a word that is not in the input.
- `ety` ≤ 160 characters. Cut the second level before the first.
- The parts, put together, give the word (after the sound changes above).
- `src: llm` when you added anything that the evidence does not say.
