# German vocab — etymology line policy

Used by the word table in `memory-quiz-app`: one short line under the gloss that helps a
learner remember the word by what it is made of or where it came from. Same file contract
as `polish_common.etymology.policy.md`; this file holds the German rules.

**Only non-cognate words get a line** (`kind: null` in `german_common.cognates.jsonl`).
A cognate's English word already explains it.

German is a sister of English, so the best hook is very often **an English relative that the
cognate filter rejected** — because the meaning drifted (`Tier` ~ *deer*, `Zeit` ~ *tide*) or
because the form needs a second look (`Zaun` ~ *town*). The etymology line is the place for
those links, **with the old meaning stated**, so the learner sees why the words differ.

## Input and output

Input: `chunk_NN.json` (from `deck-vocab --etymology`), one record per word:

```json
{"word": "Ereignis", "hint": "das, pl. Ereignisse", "gloss": "event; occurrence",
 "ety": ["ereignen + -nis"],
 "roots": [],
 "parts": [{"form": "ereignen", "gloss": "to occur, happen",
            "ety": ["… Old High German irougen (“to show”) … Equivalent to er- + Auge + -en."],
            "parts": [{"form": "er-", "gloss": "…"}, {"form": "Auge", "gloss": "eye"}, …]},
           {"form": "-nis", "gloss": "…", "ety": [], "parts": []}],
 "alt": [["…other analysis…"]]}
```

`ety` is Wiktionary prose (cut at 350 chars). German prose usually names the
Proto-(West-)Germanic form inline; `roots` is mostly empty. `parts` is the first analysis
Wiktionary gives, followed one level deeper. `alt` lists other analyses.

Output: `chunk_NN.out.jsonl`, **one row per input record, same order**:

```json
{"word": "Ereignis", "kind": "parts", "ety": "ereignen ‘occur’ (er- + Auge ‘eye’: ‘show itself’) + -nis ‘(result)’", "src": "wiktionary"}
```

- `kind`: `parts` | `derived` | `borrowed` | `inherited` | `none`
- `ety`: the line the learner sees, **at most 160 characters**; `null` only for `none`
- `src`: `wiktionary` when every claim in the line is in the evidence; `llm` when any part,
  meaning, root or relative comes from your own knowledge. `null` for `none`.

## The kinds, and how to write each

Do not repeat the word itself or its deck gloss at the start of the line. Glosses are in
‘curly single quotes’, 1–3 English words. Use the deck gloss for a part when it is short;
otherwise give the core meaning. **When a part has an English cognate with the same
meaning, use that English word as its gloss** (`Welt ‘world’`, `Hand ‘hand’`); when the
cognate's meaning drifted, gloss the meaning and add the relative: `Zeit ‘time’ (~ tide)`.

**`parts`** — a compound or prefix/suffix formation whose parts are still German words or
affixes. Write the parts joined with ` + `:

- `um- ‘around’ + Welt ‘world’`
- `Kauf ‘buying’ + Mann ‘man’`
- `auf- ‘up’ + führen ‘lead’`
- `ge- ‘(collective)’ + sprechen ‘speak’` (`Gespräch`)

Prefer `parts` over `inherited` when Wiktionary gives a surface analysis ("By surface
analysis, X + Y", "Equivalent to X + Y"), even when it also says "Inherited from Middle High
German". When Wiktionary gives no parts but the word visibly breaks down (`Gespräch`,
`Zufall`, `Rücktritt`), give them from your knowledge (`src: llm`).

**Linking elements** (`-s-`, `-es-`, `-n-`, `-en-`, `-er-`): leave them out of the line;
they carry no meaning. `Landesregierung` → `Land ‘state’ + Regierung ‘government’ (regieren
‘govern’ + -ung)`.

**Compounds of three or more parts**: give the top-level split (usually two members), then
break a member down in parentheses: `Weiterbildung` → `weiter ‘further’ + Bildung
‘education’ (bilden ‘form’ + -ung)`.

**Calques** — when Wiktionary says the word is a calque or loan translation, write the
parts, then the model: `zu ‘to’ + Fall ‘fall’; calque of Latin accidēns (English accident)`.
Cut the model before the parts if the line runs long.

**Second level.** After a part, add its own breakdown in parentheses when the part is itself
built from smaller pieces a learner can see (a prefixed verb, a compound, a word with a
clear suffix). Use the evidence's second level first; you may add one from your knowledge
(then `src: llm`) if it is standard and certain. Do not break down a plain root, and do not
go a third level deep.

**`derived`** — formed from ONE other German word with no visible affix, or only an
inflectional one: a participle used as an adjective (`ausreichend`, `verschieden`), a
nominalised infinitive, a verb stem noun (`Blick` ← `blicken`), a back-formation. Write
`← base ‘gloss’`, with the base's breakdown if it has one:

- `← verscheiden ‘part, depart’ (ver- + scheiden ‘separate’)` (`verschieden`)
- `← ausreichen ‘suffice’ (aus- ‘out’ + reichen ‘reach’)` (`ausreichend`)
- `← blicken ‘look’` (`Blick`)

**`borrowed`** — a borrowing the cognate file did not count (English has no relative an
English speaker would recognise without help): Latin, Greek, French, Italian, Slavic,
Yiddish, Low German or Dutch words. Give at most two steps of the chain, and the source
word's parts if transparent. Add an English relative when one exists via the source, even
a less obvious one:

- `← Latin bibliothēca ← Greek biblion ‘book’ + thēkē ‘case’ (English Bible)`
- `← Low German Kröte; …` / `← Yiddish meschugge ← Hebrew` / `← Czech robota ‘forced labour’`

**`inherited`** — a native Germanic word that German does not visibly break down (`Bild`,
`bleiben`, `Tier`, `Mädchen` only if no parts given). "From Middle High German X" alone is
useless to a learner. Give **the Proto-Germanic (or Proto-West Germanic) form with its
meaning**, and **an English relative** when a genuine one exists, with the old meaning
when the two have drifted apart. If English has none, a Dutch, Latin or Greek relative a
learner may know (English derivative in parentheses):

- `Proto-Germanic *deuzą ‘animal’; English deer (first ‘any animal’)` (`Tier`)
- `Proto-Germanic *bilībaną ‘remain’ (bi- + *lībaną); akin to English leave` (`bleiben`)
- `Proto-West Germanic *biliþi ‘image, sign’; origin unclear` (`Bild`)
- `Proto-Germanic *tūną ‘fence’; English town (first ‘enclosed place’)` (`Zaun`)

The relative must be a true cognate (same root), never a look-alike, and a word the learner
knows — not an archaic or dialect word (`belive`, `tasse`). Mark guesses with "perhaps".
Never invent a relative to fill the line. If you know no relative, give the form and its
meaning alone.

**`none`** — nothing worth showing: no evidence and no reliable etymology you know, or the
only fact is trivial. An interjection or sound word gives `onomatopoeic` with kind
`derived` — that is still useful; use `none` only when nothing is. `ety: null, src: null`.

## Choosing between analyses

When Wiktionary gives two (`alt`, or "Either A or B"), pick the one a learner can USE: the
one whose parts are common words they will know.

## Affix glosses (use these, for consistency across chunks)

Separable verb prefixes (also used as words):

| Prefix | Gloss | Prefix | Gloss |
|---|---|---|---|
| ab- | ‘off, away’ | mit- | ‘with, along’ |
| an- | ‘at, on’ | nach- | ‘after’ |
| auf- | ‘up, open’ | vor- | ‘before, forward’ |
| aus- | ‘out’ | weg- | ‘away’ |
| bei- | ‘by, with’ | zu- | ‘to, shut’ |
| ein- | ‘in, into’ | zurück- | ‘back’ |
| fest- | ‘firm, fixed’ | zusammen- | ‘together’ |
| her- | ‘toward here’ | hin- | ‘toward there’ |
| los- | ‘off, loose’ | weiter- | ‘on, further’ |

Inseparable and two-way prefixes:

| Prefix | Gloss | Prefix | Gloss |
|---|---|---|---|
| be- | ‘(makes transitive)’ — or the meaning | über- | ‘over’ |
| ent- | ‘away, un-’ | unter- | ‘under, among’ |
| er- | ‘(to a result)’ | durch- | ‘through’ |
| ge- | ‘(collective)’ on nouns; ‘(completed)’ on verbs | um- | ‘around; re-’ |
| miss- | ‘mis-’ | wider- | ‘against’ |
| ver- | ‘(change; wrongly; away)’ — say which | wieder- | ‘again’ |
| zer- | ‘to pieces’ | un- | ‘un-, not’ |
| ur- | ‘original’ | | |

Write a bracketed function gloss only when the prefix adds no clear meaning; when it does
(`verkaufen` ‘sell’ = ver- ‘away’ + kaufen ‘buy’), give the meaning.

Suffixes — prefer the English twin where one exists:

| Suffix | Gloss | Suffix | Gloss |
|---|---|---|---|
| -heit, -keit | ‘-hood, -ness’ | -lich | ‘-ly, -like’ |
| -schaft | ‘-ship’ | -ig | ‘-y’ |
| -tum | ‘-dom’ | -isch | ‘-ish’ |
| -ung | ‘act/result of -ing’ | -bar | ‘-able’ |
| -nis | ‘(state, result)’ | -los | ‘-less’ |
| -er | ‘one who, thing that’ | -sam | ‘-some’ |
| -in | ‘(female)’ | -haft | ‘-like, having’ |
| -chen, -lein | ‘(small)’ | -weise | ‘-wise, by way of’ |
| -ling | ‘-ling, person’ | -ieren | ‘(verb, Romance)’ |
| -end | ‘-ing’ (present participle) | -en, -n | ‘(verb)’ — omit unless needed |

For an affix not in the table, give its function in a short gloss in parentheses.

## Checks before you write a row

- One row per input record, in input order, valid JSON per line.
- `ety` ≤ 160 characters. Cut the second level before cutting the first.
- No row for a word not in the input.
- `src: llm` whenever you added anything the evidence does not say.
- A noun's capital letter is kept: `Land`, not `land`.
