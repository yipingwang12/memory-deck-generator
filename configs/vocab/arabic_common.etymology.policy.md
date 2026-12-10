# Arabic vocab — etymology line policy

Used by `memory-quiz-app` (word table and match tiles): one short line that helps a learner
remember the word by what it is made of or where it came from.

**Only non-cognate words get a line** (`cognate: false` in `arabic_common.cognates.jsonl`).
A cognate's English word already explains it.

## Input and output

Input: `chunk_NN.json` (from `deck-vocab --etymology`), one record per word: `word`, `hint`,
`gloss`, `ety` (Wiktionary prose, cut at 350 chars), `roots` (Proto- forms), `parts`, `alt`,
and `root` (Wiktionary's root in Arabic letters, or null) with `root_relatives` (up to four
OTHER deck words of that root, each with its hint and gloss). **Take the root from `root`
and the relatives from `root_relatives`**: then the line is `src: wiktionary` as far as root
and relatives go. When `root` is null, give a root only if you are sure of it (`src: llm`).

Output: `chunk_NN.out.jsonl`, **one row per input record, same order**:

```json
{"word": "مكتب", "kind": "inherited", "ety": "root k-t-b ‘write’; place pattern maf'al (also kitāb ‘book’, kātib ‘writer’)", "src": "wiktionary"}
```

- `kind`: `parts` | `derived` | `borrowed` | `inherited` | `none`
- `ety`: the line the learner sees, **at most 160 characters**; `null` only for `none`
- `src`: `wiktionary` when every claim is in the evidence; `llm` when any part, meaning,
  root or relative comes from your own knowledge. `null` for `none`.

Write all Arabic, Persian, Aramaic and Hebrew forms in **Latin letters**, never in Arabic or
Hebrew script. Use the deck's hint scheme, which gives each Arabic letter one Latin letter:
ʔ b t ṯ j ḥ ḵ d ḏ r z s š ṣ ḍ ṭ ẓ ʕ ḡ f q k l m n h w y, long vowels ā ī ū. Write Arabic words
exactly as the deck's hints write them. A **root** is its letters joined by hyphens in that
same scheme (`k-t-b`, `ʕ-l-m`, `q-w-l`); a hollow or weak root shows its w or y as
dictionaries do. Glosses go in ‘curly single quotes’, 1–3 English words. Do not repeat the
word or its deck gloss at the start of the line. Ignore evidence that belongs to another
word with the same spelling: describe the card's word only.

**When the evidence is wrong for the card.** Wiktionary's `root` belongs to the spelling,
so it is sometimes another word's (شاق: the root š-w-q of šāq ‘longing’, not š-q-q of the
card's ‘arduous’). Write the right root for the card's sense and mark the line `src: llm`.
Evidence about a letter's name (ف, و, ب as letters) is not about the particle: ignore it.
A root meaning read from a relative's deck gloss counts as evidence (`wiktionary`). A root
with a meaning you know is fine without a relative; with neither, use `none`. Never name
a same-spelled word in the line (for عالم ʕālam ‘world’, say nothing of ʕālim ‘scholar’).

## The kinds, and how to write each

**`inherited`** — a native Arabic word. Arabic builds words from a **root** put into a
pattern, so **the root is the line**: the root with its core meaning, and **one or two common
deck words from the same root**. Name the pattern when it is a well-known one (place
maf'al, agent fāʕil, tool mifʕāl, verbal noun):

- `مكتب` → `root k-t-b ‘write’; place pattern (also kitāb ‘book’, kātib ‘writer’)`
- `علم` → `root ʕ-l-m ‘know’ (also ʕālim ‘scholar’, taʕlīm ‘teaching’)`
- A derived verb form: `استقبل` → `form X of root q-b-l ‘front, accept’ (also qabla ‘before’)`

For a basic noun with no productive root (body parts, kin, numbers), give the Proto-Semitic
form and a relative the learner may know (Hebrew, Aramaic, or an English word from Semitic):
`Proto-Semitic *kalb-; Hebrew kélev` for كلب.

**`parts`** — a word with a visible suffix or a compound: the nisba adjective `-iyy`
‘-ian, -al’, the abstract noun `-iyya` ‘-ism, -ness’, a fused phrase (`لماذا` li- ‘for’ +
mā ‘what’ + ḏā ‘this’). Base word first, then the suffix: `اقتصادي` → `iqtiṣād ‘economy’ +
-iyy ‘-ic’`.

**`derived`** — formed from ONE other word with no visible addition, or an onomatopoeia:
`← base ‘gloss’`, `onomatopoeic`.

**`borrowed`** — a borrowing with no English relative (else it would be a cognate): from
Persian, Aramaic/Syriac, Greek, Turkish …. Give the source language and word in Latin
letters, with its meaning when it differs from the deck gloss:

- `← Persian bustān ‘place of scent’` (for بستان)
- `← Aramaic ṣlōṯā ‘prayer’` (for صلاة)

At most two steps of the chain.

Never mention an unrelated root. A root with no meaning you know and no relative is no help:
use `none` rather than the bare root.

**`none`** — nothing worth showing: no evidence, and you know no reliable etymology.
`ety: null, src: null`. Never invent a root, a relative or a source; write "perhaps" for a
guess.

## Checks before you write a row

- One row per input record, in input order, valid JSON per line.
- `ety` ≤ 160 characters; no Arabic or Hebrew letters in it.
- `src: llm` whenever you added anything the evidence does not say.
