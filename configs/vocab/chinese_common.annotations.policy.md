# Chinese vocab — part of speech and English loanwords

Used by the word table in `memory-quiz-app` (Part of speech row; English loanwords row).
An LLM pass writes one row per curated word, in curated order:

```json
{"word": "发展", "pos": "verb", "loan": null}
{"word": "咖啡", "pos": "noun", "loan": "coffee"}
{"word": "个", "pos": "measure", "loan": null}
```

`build` splits it into `chinese_common.pos.jsonl` and `chinese_common.cognates.jsonl`.

## `pos` — the word's main use, as the deck glosses it

One of `noun`, `verb`, `adjective`, `adverb`, `measure`, `other`.

- Read the **gloss**: it names the sense the card teaches. `发展` glossed "to develop" is a
  verb even though it is also a noun. If the gloss leads with "to …", it is a verb.
- `adjective`: stative words glossed with an English adjective (`好` good, `高` tall),
  even though Chinese grammar treats them as verbs.
- `measure`: classifiers / measure words (`个`, `本`, `条`, `张`) — when the gloss gives the
  classifier use first, or the word is mainly a classifier.
- `other`: pronouns, prepositions/coverbs, conjunctions, particles, numerals,
  interjections, idioms (成语) and set phrases that are not one of the above.

## `loan` — English loanwords

The English word when the Chinese word was **borrowed from English** (or the English form
was its model), by sound (`咖啡` coffee, `沙发` sofa, `巧克力` chocolate, `克隆` clone), by
sound + meaning (`黑客` hacker, `迷你` mini), or as a letter word (`卡拉OK`, `T恤` T-shirt).
Otherwise `null`. Not loans: native calques that only translate the meaning (`电脑`
computer, `热狗` hot dog), Japanese-origin words (`经济`, `社会`), and Sanskrit/Buddhist loans.
When unsure, decide from your best knowledge; do not leave a row out.
