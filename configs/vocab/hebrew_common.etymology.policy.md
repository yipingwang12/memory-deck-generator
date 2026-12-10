# Hebrew vocab — etymology line policy

Used by `memory-quiz-app` (word table and match tiles): one short line that helps a learner
remember the word by what it is made of or where it came from.

**Only non-cognate words get a line** (`cognate: false` in `hebrew_common.cognates.jsonl`).
A cognate's English word already explains it.

## Input and output

Input: `chunk_NN.json` (from `deck-vocab --etymology`), one record per word: `word`,
`hint`, `gloss`, `ety` (Wiktionary prose, cut at 350 chars), `roots` (Proto- forms from
Wiktionary's etymology tree), `parts` (the analysis Wiktionary gives, followed one level
deeper), `alt` (other analyses). For Hebrew also `root` (Wiktionary's root, in Hebrew letters joined
by maqaf, e.g. `י־ח־ד`, or null) and `root_relatives` (up to four OTHER deck words of that
root, each with its hint and gloss). **Take the root from `root` and the relatives from
`root_relatives`**: then the line is `src: wiktionary` as far as root and relatives go.
Transliterate the root letters (`y-kh-d`). When `root` is null, give a root only if you are
sure of it (`src: llm`), and name only relatives you are sure share it.

Output: `chunk_NN.out.jsonl`, **one row per input record, same order**:

```json
{"word": "מכתב", "kind": "inherited", "ety": "root k-t-v ‘write’ (also katáv ‘reporter’, ktováv ‘address’)", "src": "llm"}
```

- `kind`: `parts` | `derived` | `borrowed` | `inherited` | `none`
- `ety`: the line the learner sees, **at most 160 characters**; `null` only for `none`
- `src`: `wiktionary` when every claim in the line is in the evidence; `llm` when any part,
  meaning, root or relative comes from your own knowledge. `null` for `none`.

Write all Hebrew, Aramaic and Arabic forms in **Latin letters**, never in Hebrew or Arabic
script: the card already shows the script, and the line must be readable at a glance. Use
the deck's hint scheme (stress marks, `kh` for כ/ח, `ts` for צ). Glosses go in ‘curly single
quotes’, 1–3 English words. Do not repeat the word or its deck gloss at the start of the line.

**Spelling inside the line.** Hebrew words (relatives, parts) are written exactly as the
deck's hints write them (`de'á`, `hoda'á`, `k` for ק as well as כ). A **root** is spelled by one key, so no
two roots read the same: א ʾ, ב v, ו w, ח ḥ, ט ṭ, כ k, פ f, צ ts, ק q, ע ʿ, ש sh (sin ś) (`k-t-v`,
`ḥ-z-q`, `y-d-ʿ`). `--etymology-merge` rewrites every root from Wiktionary's letters. Ignore evidence that belongs to another word with the same
spelling (Wiktionary's "English cider" under סידר): describe the card's word only.

## The kinds, and how to write each

**`inherited`** — a native Hebrew word. Hebrew builds most words from a **three-letter root**
put into a pattern, so **the root is the line**: give it in Latin letters
joined by hyphens (`ʿ` for ע, `ʾ` for א, `kh` for כ/ח, `ts` for צ, `sh` for ש), with its core meaning, and **one or two common deck words from the same
root** — that is what makes the root memorable:

- `מכתב` → `root k-t-v ‘write’ (also katáv ‘reporter’, ktováv ‘address’)`
- `מלחמה` → `root l-kh-m ‘fight’ (also hilakhém ‘to fight’)`
- `ילד` → `root y-l-d ‘give birth’ (also moládet ‘homeland’, yom hulédet ‘birthday’)`

For a basic noun with no productive root (body parts, kin, numbers, old nouns), give the
**Proto-Semitic form and a relative the learner may know** (Arabic, Aramaic, or an English
word from Semitic): `Proto-Semitic *kalb-; Arabic kalb` for כלב, `Proto-Semitic *bayt-;
Arabic bayt` for בית. Pick the form from `roots` when it is there.

**`parts`** — a compound or a word with a visible suffix or prefix whose parts are still
Hebrew words: `beit-séfer` ‘house’ + ‘book’; a suffix with its gloss:

| Suffix | Gloss | Suffix | Gloss |
|---|---|---|---|
| -ut | ‘-ness, -hood’ | -i | ‘-ish, -al (adjective)’ |
| -on | ‘(small; or a place, a periodical)’ — say which | -iyá | ‘(place; collection)’ |
| -an | ‘one who (agent)’ | -ít | ‘(feminine; small device)’ |

Write the root-based base word first, then the suffix: `עצמאות` → `atsmaí ‘independent’ +
-ut ‘-ness’ (root ʿ-ts-m ‘bone, self’)`. One second level in parentheses at most.

**Revival coinages.** Many common words were coined in the late 1800s and 1900s (Ben-Yehuda,
the Academy) from old roots or by blending. Say so when the evidence names the coiner or
the date: `מילון` → `milá ‘word’ + -on; coined by Ben-Yehuda`; `רמזור` → `rémez ‘hint’ + or
‘light’; a blend`.

**`derived`** — formed from ONE other word with no visible addition, by a sound change, or
an onomatopoeia: `← base ‘gloss’`, `onomatopoeic`.

**`borrowed`** — a borrowing with no English relative (else it would be a cognate): from
Aramaic, Arabic, Persian, Greek, Yiddish, Russian, Turkish …. Give the source language and
word in Latin letters, with its meaning when it differs from the deck gloss:

- `← Aramaic abbá ‘father’`
- `← Arabic kayf ‘pleasure’` (for כיף)
- `← Persian pardés ‘enclosed garden’`

At most two steps of the chain.

Never mention an unrelated root that only looks the same. A root with no meaning you know
and no relative is no help: use `none` rather than `root k-v-r` alone.

**`none`** — nothing worth showing: no evidence, and you know no reliable etymology.
`ety: null, src: null`. Never invent a root, a relative or a coiner; write "perhaps" for a
guess.

## Checks before you write a row

- One row per input record, in input order, valid JSON per line.
- `ety` ≤ 160 characters; no Hebrew or Arabic letters in it.
- `src: llm` whenever you added anything the evidence does not say (most roots).
