# Polish vocab — etymology line policy

Used by the word table in `memory-quiz-app`: one short line under the gloss that helps a
learner remember the word by what it is made of or where it came from.

**Only non-cognate words get a line** (`cognate: false` in `polish_common.cognates.jsonl`).
A cognate's English word already explains it.

## Input and output

Input: `chunk_NN.json` (from `deck-vocab --etymology`), one record per word:

```json
{"word": "nauczyciel", "hint": "m.", "gloss": "teacher",
 "ety": ["Inherited from Old Polish nauczyciel. By surface analysis, nauczyć + -ciel."],
 "roots": ["Proto-Slavic *učiti", "Proto-Slavic *naučiteljь", "…"],
 "parts": [{"form": "nauczyć", "gloss": "to teach; to learn (pf.)",
            "ety": ["From na- + uczyć."],
            "parts": [{"form": "na-", "gloss": "…"}, {"form": "uczyć", "gloss": "…"}]},
           {"form": "-ciel", "gloss": "…", "ety": [], "parts": []}],
 "alt": [["…other analysis…"]]}
```

`ety` is Wiktionary prose (cut at 350 chars), `roots` the Proto- forms from Wiktionary's
etymology tree (all branches mixed, oldest first), `parts` the first analysis Wiktionary
gives, followed one level deeper. `alt` lists other analyses Wiktionary gives.

Output: `chunk_NN.out.jsonl`, **one row per input record, same order**:

```json
{"word": "nauczyciel", "kind": "parts", "ety": "nauczyć ‘teach’ (na- + uczyć ‘teach’) + -ciel ‘one who’", "src": "wiktionary"}
```

- `kind`: `parts` | `derived` | `borrowed` | `inherited` | `none`
- `ety`: the line the learner sees, **at most 160 characters**; `null` only for `none`
- `src`: `wiktionary` when every claim in the line is in the evidence; `llm` when any part,
  meaning, root or relative comes from your own knowledge. `null` for `none`.

## The kinds, and how to write each

Do not repeat the word itself or its deck gloss at the start of the line. Glosses are in
‘curly single quotes’, 1–3 English words. Use the deck gloss for a part when it is short;
otherwise give the core meaning.

**`parts`** — the word is a compound or prefix/suffix formation, and the parts are still
Polish words or affixes. Write the parts joined with ` + `:

- `samo- ‘self’ + chód ‘going’`
- `słowo ‘word’ + -nik ‘person/thing for’`
- `z- ‘(perfective)’ + rozumieć ‘understand’ (roz- ‘apart’ + umieć ‘know how’)`

Prefer `parts` over `inherited` when Wiktionary gives a surface analysis ("By surface
analysis, X + Y"), even when it also says "Inherited from Old Polish".

**Second level.** After a part, add its own breakdown in parentheses when the part is
itself built from smaller pieces that a learner can see (a prefixed verb, a compound). Use
the evidence's second level first; you may add one from your knowledge (then `src: llm`) if
it is standard and certain. Do not break down a part that is a plain root, and do not go a
third level deep.

**`derived`** — formed from ONE other Polish word with no visible affix (a deverbal noun,
a back-formation, a zero-derivation). Write `← base ‘gloss’`, with the base's breakdown if
it has one:

- `← odpowiedzieć ‘answer’ (od- ‘back’ + powiedzieć ‘say’)`
- `← chodzić ‘walk’`

**`borrowed`** — a borrowing with no English relative (else it would be a cognate):
Slavic neighbours, German words English lacks, Turkish, Hungarian, Yiddish… Give at most two
steps of the chain, and the source word's parts if it is transparent:

- `← Czech poněvadž ‘since’ (po + něva + že)`
- `← German Schlafrock (Schlaf ‘sleep’ + Rock ‘coat’)`
- `← Turkish kaftan`

**`inherited`** — a native Slavic word that Polish does not visibly break down (`dom`,
`kraj`, `człowiek`, `nie`). "Inherited from Old Polish X" alone is useless to a learner. Give
**the Proto-Slavic form with its meaning**, its breakdown if it has one, and **a relative the
learner may know** when a genuine one exists — English first, then Latin, Greek, German.
The relative must be a true cognate (same Indo-European root), never a look-alike:

- `Proto-Slavic *domъ ‘house’; akin to Latin domus (English domestic)`
- `Proto-Slavic *ne ‘not’; akin to English no, Latin ne-`
- `Proto-Slavic *čelověkъ, perhaps *čel- ‘clan’ + *věkъ ‘strength, age’`
- `Proto-Slavic *noga ‘leg’, first ‘hoof’; akin to English nail`

Pick the Proto-Slavic form for THIS word from `roots` (the list mixes the roots of every
part). If you know no relative, give the Proto-Slavic form and meaning alone. Mark guesses
with "perhaps" — the etymology of many words is disputed. Never invent a relative to fill
the line.

**`none`** — nothing worth showing: no evidence, and you know no reliable etymology, or the
only fact is a trivial one (an onomatopoeia gives `onomatopoeic` as `ety` with kind `derived`
— that is still useful; use `none` only when nothing is). `ety: null, src: null`.

## Choosing between analyses

When Wiktionary gives two (`alt`, or "Either A or B"), pick the one a learner can USE: the
one whose parts are common words they will know (`nie- ‘not’ + zgodny ‘in agreement’` over
`niezgoda + -ny`).

## Affix glosses (use these, for consistency across chunks)

| Prefix | Gloss | Prefix | Gloss |
|---|---|---|---|
| bez- | ‘without’ | po- | ‘after, along’ (or ‘(perfective)’) |
| do- | ‘to, up to’ | pod- | ‘under’ |
| na- | ‘on, onto’ | prze- | ‘across, through, re-’ |
| nad- | ‘over, above’ | przed- | ‘before’ |
| nie- | ‘not, un-’ | przy- | ‘to, near’ |
| o-, ob- | ‘around, about’ | roz- | ‘apart’ |
| od- | ‘away, back’ | s-, z-, ze- | ‘together, down’ (or ‘(perfective)’) |
| u- | ‘away, off’ (or ‘(perfective)’) | w-, we- | ‘in, into’ |
| wy- | ‘out’ | wz-, ws- | ‘up’ |
| za- | ‘behind, beyond, start’ | współ- | ‘co-’ |
| arcy- | ‘arch-’ | pra- | ‘first, great-’ |

Write `‘(perfective)’` only when the prefix adds no meaning (`zrobić`, `napisać`); when it
does (`wyjść` ‘go out’), give the meaning.

| Suffix | Gloss | Suffix | Gloss |
|---|---|---|---|
| -nik, -ik | ‘person/thing for’ | -ość | ‘-ness’ |
| -ciel | ‘one who’ | -anie, -enie, -cie | ‘act of -ing’ |
| -arz, -acz | ‘one who (job)’ | -stwo, -ctwo | ‘-ship, -hood’ |
| -anin | ‘person from’ | -ka | ‘(female; small; thing)’ — say which |
| -ek, -ko, -ik | ‘(small)’ | -isko | ‘place; big’ |
| -dło | ‘tool’ | -nia | ‘place for’ |
| -ny, -owy, -ski, -czny | ‘(adjective)’ | -alny | ‘-able’ |
| -liwy | ‘prone to’ | -ować, -ić | ‘(verb)’ |
| -nąć | ‘(once)’ | -ywać, -iwać | ‘(repeated)’ |

For an affix not in the table, give its function in a short gloss in parentheses.

## Checks before you write a row

- One row per input record, in input order, valid JSON per line.
- `ety` ≤ 160 characters. Cut the second level before cutting the first.
- No row for a word not in the input.
- `src: llm` whenever you added anything the evidence does not say.
