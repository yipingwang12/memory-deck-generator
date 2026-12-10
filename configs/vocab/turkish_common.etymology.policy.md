# Turkish vocab — etymology line policy

Used by `memory-quiz-app` (word table and match tiles): one short line that helps a learner
remember the word by what it is made of or where it came from.

**Only non-cognate words get a line** (`cognate: false` in `turkish_common.cognates.jsonl`).
A cognate's English word already explains it.

## Input and output

Input: `chunk_NN.json` (from `deck-vocab --etymology`), one record per word:

```json
{"word": "gözlük", "hint": "noun", "gloss": "glasses",
 "ety": ["From göz (“eye”) + -lük."],
 "roots": ["Proto-Turkic *köŕ"],
 "parts": [{"form": "göz", "gloss": "eye", "ety": ["…"], "parts": []},
           {"form": "-lük", "gloss": "…", "ety": [], "parts": []}],
 "alt": []}
```

`ety` is Wiktionary prose (cut at 350 chars), `roots` the Proto- forms from Wiktionary's
etymology tree (all branches mixed, oldest first), `parts` the first analysis Wiktionary
gives, followed one level deeper. `alt` lists other analyses Wiktionary gives.

Output: `chunk_NN.out.jsonl`, **one row per input record, same order**:

```json
{"word": "gözlük", "kind": "parts", "ety": "göz ‘eye’ + -lük ‘thing for’", "src": "wiktionary"}
```

- `kind`: `parts` | `derived` | `borrowed` | `inherited` | `none`
- `ety`: the line the learner sees, **at most 160 characters**; `null` only for `none`
- `src`: `wiktionary` when every claim in the line is in the evidence; `llm` when any part,
  meaning, root or relative comes from your own knowledge. `null` for `none`.

## The kinds, and how to write each

Do not repeat the word itself or its deck gloss at the start of the line. Glosses are in
‘curly single quotes’, 1–3 English words. Use the deck gloss for a part when it is short;
otherwise give the core meaning.

**`parts`** — the word is a stem + suffixes (or, rarely, a compound) and the parts are
still Turkish words or suffixes. Turkish builds words by stacking suffixes, so this is the
most useful kind. Write the parts joined with ` + `, suffixes with a leading hyphen, in the
vowel-harmony form the word shows:

- `göz ‘eye’ + -lük ‘thing for’`
- `çalış ‘work’ + -kan ‘prone to’`
- `bil ‘know’ + -gi ‘(result)’`
- `hava ‘air’ + alan ‘field’` (havaalanı ‘airport’; drop the compound marker -ı)

A verb part is the bare stem (`çalış`, `bil`), glossed without "to".

**Language-reform coinages.** Many common words were coined from Turkic roots in the
1930s language reform (öztürkçe), often to echo a French word. Write the parts as usual
and add the model when the evidence names it: `örgüt` → `ör ‘knit’ + -güt; coined 1935 to
echo French organisation`; `okul` → `oku ‘read’ + -l; coined to echo French école`.

**Second level.** After a part, add its own breakdown in parentheses when the part is
itself built from smaller pieces a learner can see: `öğretmen` → `öğret ‘teach’ (öğren
‘learn’ + -t ‘make’) + -men ‘one who’`. Use the evidence first; you may add a standard,
certain analysis from your own knowledge (then `src: llm`). Do not go a third level deep.

**`derived`** — formed from ONE other word with no visible suffix, or by a sound change
(an onomatopoeia counts: `onomatopoeic`). Write `← base ‘gloss’`.

**`borrowed`** — a borrowing with no English relative (else it would be a cognate). This is
most Arabic and Persian vocabulary. Give the source language and word, with its meaning when
it differs from the deck gloss; for Arabic, add the **three-letter root** and a common
Turkish relative from the same root when one exists — that is what makes the Arabic layer
memorable:

- `← Arabic kitāb, root k-t-b ‘write’ (also katip ‘clerk’, mektup ‘letter’)`
- `← Arabic ḥayāt, root ḥ-y-y ‘live’`
- `← Persian şehr`
- `← Persian zamān`

Write Arabic and Persian words in Latin transliteration, never Arabic script. Give at most
two steps of the chain (`← Persian, ← Arabic` is fine; Ottoman Turkish as a step adds
nothing — skip it).

**`inherited`** — a native Turkic word that Turkish does not visibly break down (`ev`,
`su`, `gelmek`, `bir`). "Inherited from Ottoman Turkish X" alone is useless to a learner.
Give **the Proto-Turkic form with its meaning** and **a relative the learner may know** when
a genuine one exists — another Turkic language's word (Azerbaijani, Uzbek, Kazakh), or an
English word borrowed from Turkic (`yoğurt`, `kiosk`, `horde` ← ordu):

- `Proto-Turkic *eb ‘dwelling’; Azerbaijani ev`
- `Proto-Turkic *kẹl- ‘come’`
- `Proto-Turkic *ordu ‘royal camp’; English horde`

Pick the Proto-Turkic form for THIS word from `roots`. If you know no relative, give the
Proto-Turkic form and meaning alone. Mark guesses with "perhaps". Never invent a relative.

**`none`** — nothing worth showing: no evidence, and you know no reliable etymology.
`ety: null, src: null`.

## Choosing between analyses

When Wiktionary gives two (`alt`, or "Either A or B"), pick the one a learner can USE: the
one whose parts are common words they will know.

## Suffix glosses (use these, for consistency across chunks)

Each suffix has vowel-harmony variants; write the one the word shows.

| Suffix | Gloss | Suffix | Gloss |
|---|---|---|---|
| -lık/-lik/-luk/-lük | ‘-ness; thing for’ — say which | -lı/-li/-lu/-lü | ‘with, having’ |
| -sız/-siz/-suz/-süz | ‘without, -less’ | -cı/-ci/-cu/-cü (-çı …) | ‘one who (job)’ |
| -daş/-taş | ‘fellow, co-’ | -ca/-ce (-ça/-çe) | ‘-ly; language of’ — say which |
| -cık/-cik (-çık …) | ‘(small)’ | -msı/-ımsı | ‘-ish’ |
| -sal/-sel | ‘(adjective)’ | -ıncı/-inci … | ‘(ordinal)’ |
| -ma/-me | ‘act of -ing’ | -ış/-iş/-uş/-üş | ‘act of; way of’ |
| -ım/-im/-um/-üm | ‘(result)’ | -gı/-gi (-kı …) | ‘(result; tool)’ |
| -ıcı/-ici/-ucu/-ücü | ‘one who; -er’ | -men/-man | ‘one who’ |
| -gan/-gen/-kan/-ken | ‘prone to’ | -ık/-ik/-uk/-ük | ‘(result of)’ |
| -la/-le | ‘(make a verb)’ | -laş/-leş | ‘become’ |
| -lan/-len, -ın/-in | ‘(passive; reflexive)’ | -t, -dır/-dir … | ‘make, cause’ |
| -ış/-iş (verb) | ‘(together; each other)’ | -ar/-er | ‘(aorist participle)’ |
| -an/-en | ‘who/which -s’ | -mek/-mak | ‘(infinitive)’ — never list it |

For a suffix not in the table, give its function in a short gloss in parentheses. Arabic and
Persian affixes (`bî-` ‘without’, `-hane` ‘house’, `-dar` ‘holder’, `-name` ‘letter, book’)
are glossed the same way when they are still visible: `hastane` → `hasta ‘sick’ + -hane
‘house’`.

## Checks before you write a row

- One row per input record, in input order, valid JSON per line.
- `ety` ≤ 160 characters. Cut the second level before cutting the first.
- No row for a word not in the input.
- `src: llm` whenever you added anything the evidence does not say.
