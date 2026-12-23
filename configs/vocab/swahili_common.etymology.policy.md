# Swahili vocab — etymology line policy

Used by `memory-quiz-app` (word table and match tiles): one short line that helps a learner
remember the word by what it is made of or where it came from.

**Only non-cognate words get a line** (`cognate: false` in `swahili_common.cognates.jsonl`).
A cognate's English word already explains it.

## Input and output

Input: `chunk_NN.json` (from `deck-vocab --etymology`), one record per word: `word`, `hint`, `gloss`, and the
evidence: `ety` (Wiktionary prose, cut at 350 characters), `roots` (Proto- forms, oldest first, branches mixed), `parts`
(the first analysis that Wiktionary gives, one level deeper, each with a gloss), `alt` (other analyses).
Much of the evidence is empty; use your own knowledge then.

Output: `chunk_NN.out.jsonl`, **one row per input record, same order**:

```json
{"word": "mwalimu", "kind": "borrowed", "ety": "← Arabic muʿallim ‘teacher’; same root as elimu ‘education’", "src": "llm"}
```

- `kind`: `parts` | `derived` | `borrowed` | `inherited` | `none`
- `ety`: the line the learner sees, **at most 160 characters**; `null` only for `none`
- `src`: `wiktionary` when the evidence holds every claim in the line; `llm` when any part, meaning, root or relative
  comes from your own knowledge. `null` for `none`.

Glosses are in ‘curly single quotes’, 1–3 English words. Do not start the line with the word itself or its deck gloss.

**Truth comes before a good hook.** Never invent a relative, a Proto- form or a source word. Mark a real but
unproved link with "perhaps". Give no Proto- form when the evidence has none and you are not sure of it.

## The kinds, and how to write each

**`parts`** — a stem with prefixes or a verb extension, or a compound, when a learner can still see the parts. This is
the most useful kind: Swahili builds large families on one stem. Write the parts with ` + `. A verb stem has a hyphen
in front and a gloss without "to":

- `msomaji` → `m- ‘person’ + -som- ‘read’ + -aji ‘(habitual doer)’`
- `kupendeza` → `-pend- ‘like’ + -eza ‘cause to’`
- `kufunguka` → `-fungu- ‘open’ + -ka ‘become’ (-funga ‘close’ + -ua ‘un-’)`
- `mwanafunzi` → `mwana ‘child’ + funzi, from -funza ‘teach’`

Never list the infinitive `ku-` as a part. Do not list a noun-class prefix alone (`mtu` → not `m- + -tu`) when the stem
is not a word that a learner meets; use `inherited` then.

**Second level.** Add a part's own breakdown in parentheses when it helps. Do not go to a third level.

**`derived`** — from ONE other word with no clear affix, or by a class or sound change: `← -cheza ‘play’` (`mchezo`);
`onomatopoeic`.

**`borrowed`** — give the source language and the word, with its meaning when it differs from the deck gloss. This is
most of the non-Bantu vocabulary:

- Arabic: add **common Swahili words from the same root** when they exist. They make the Arabic layer memorable:
  `← Arabic kitāb; same root as katibu ‘secretary’`; `← Arabic waqt ‘time’`. Name the three-letter root only when two
  or more Swahili relatives show it.
- Portuguese, Persian, Hindi, English, German: `← Portuguese mesa ‘table’`; `← Persian čarḵ ‘wheel’`.
- A hidden English relative is a good hook: `← Arabic qalam ← Greek kálamos ‘reed’`.
- Latin transliteration only, never Arabic script. At most two steps.

**`inherited`** — a Bantu word that does not break down (`mtu`, `maji`, `nyumba`, `-la`). Give the Proto-Bantu form with
its meaning when the evidence has it, then **a relative that the learner may know**: a Swahili word with the same stem
(best), or an English word from another Bantu language when it is a true relative:

- `Proto-Bantu *mʊ̀ntʊ̀ ‘person’; same stem as utu ‘humanity’, Zulu ubuntu`
- `Proto-Bantu *-dɪ́- ‘eat’; also chakula ‘food’, mlo ‘meal’`

**A word family is a good hook without a known origin**: `Same stem as msemo ‘saying’, msemaji ‘speaker’` (kind
`inherited`). Use 1–3 common words that really share the stem. **A Proto- form alone is not a hook**: with no meaning that
differs, no relative and no family word, use `none`.

**`none`** — no evidence, and you know nothing reliable: `ety: null, src: null`. Use it freely for an opaque Bantu word.

## Details

- **Nouns in m-…-o** of class 3 (`mchezo`, `mpango`) are `derived`: `← -cheza ‘play’`. Nouns in ki-…-o, u-…-o, ma-…-o and
  bare -o (`lengo`) are `parts`.
- When a vowel merges or is lost, add the full verb in parentheses: `-za- ‘give birth’ (-zaa) + -o ‘(result)’`.
- Arabic letters: ʿ, ʾ (not at the start of a word), ḥ, ḵ, ḡ, ḏ, ṯ, š, ṣ, ḍ, ṭ, ẓ, q, long vowels ā ī ū.
- **The evidence can be wrong.** `parts` often holds a homonym: -i is not "negative marker" in a noun, `amba` is ‘say’,
  `panga` is ‘arrange’. Reject a part whose meaning does not lead to the word.
- `src` stays `wiktionary` when the only addition is a gloss from the table below.

## Gloss table (use these, for consistency across chunks)

| Affix | Gloss | Affix | Gloss |
|---|---|---|---|
| m-/mw- (cl. 1) | ‘person’ | u-/w- (cl. 11/14) | ‘-ness; state of’ |
| ki- (things, languages) | ‘thing; language’ — say which | ki- (adverb, adjective) | ‘in the manner of’ |
| ma- | ‘(plural; result)’ | mwana- | ‘member of; -er’ |
| -aji | ‘(habitual doer)’; with u-: ‘-ing’ | -i, -zi (agent) | ‘-er’ |
| -o | ‘(result; tool)’ | -fu, -vu | ‘(quality)’ |
| -isha/-esha, -iza/-eza, -sha, -za, -ya | ‘cause to’ | -ia/-ea, -lia/-lea | ‘to, for’ |
| -wa/-liwa/-lewa | ‘(passive)’ | -ika/-eka, -ka | ‘become; be -able’ — say which |
| -ana | ‘each other’ | -ua/-oa | ‘un-, reverse’ |
| -ikana/-ekana | ‘be -able’ | ji- | ‘self’ |
| -ni | ‘in, at’ | ji-/ma- (big) | ‘(large)’ |
| -mana | ‘(joined state)’ | redoubling | ‘(repeated)’ |
| ki-, kiji- (small) | ‘(small)’ | ki- (kiongozi) | ‘(noun)’ |
| -zi, -i (action: uchaguzi) | ‘(action)’ | -o (kituo) | ‘(place)’ when it names a place |
| pa-, ku- (place) | ‘(place)’ | -po / -mo | ‘(at a place)’ / ‘(inside a place)’ |
| -elea | ‘(keep on)’ | ha- | ‘not’ |
| -yo, -o (hiyo, ndiyo) | ‘(the one mentioned)’ | si- | ‘not’ |

## Checks before you write a row

- One row per input record, in input order, valid JSON per line. No row for a word that is not in the input.
- `ety` ≤ 160 characters. Cut the second level before the first.
- The parts, put together, give the word (after the sound changes above).
- `src: llm` when you added anything that the evidence does not say.
