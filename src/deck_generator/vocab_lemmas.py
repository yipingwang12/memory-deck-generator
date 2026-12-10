"""Corpus lemma counts: how often each surface form is each lemma, in context.

wordfreq gives counts of single lowercase forms without context, so a form shared by
two lemmas (*Schulen* / *schulen*, *jest*, *lata*) must be split by a guess. A
lemmatiser reads each form in its sentence. This module tags a sample of a corpus
(Leipzig Corpora Collection `*-sentences.txt`: id, sentence) and writes
(surface, lemma, count) rows. `vocab_kaikki.measured_shares` maps them to kaikki
headwords; wordfreq still gives the frequencies.

German uses spaCy (`de_core_news_md`, with the parser, to join a separable particle
to its verb: *fängt … an* → *anfangen*). Polish uses Stanza (`pl`, PDB models):
spaCy's Polish lemmatiser fails on capitalised forms and cannot tell *lata* (flies)
from *lata* (years). Turkish uses Stanza (`tr`, IMST models): it gives a verb's stem
(*gel*), which becomes the Wiktionary infinitive (*gelmek*), and surfaces are lowercased
the Turkish way (I → ı, İ → i). Arabic uses Stanza (`ar`, PADT models): its MWT step
splits prefixes and pronoun suffixes off a token, and the content word gives the lemma
(وقال → قال); each prefix gets a `CLITIC` row too. See `vocab_arabic`. Hebrew uses Stanza
(`he`, combined models): its MWT processor splits the prefix clitics (ו ה ב ל מ ש כ) and the
pronoun suffixes off a token, and the token counts for its content word (*בבית* → *בית*).
Both are optional dependencies, imported only to tag.

Each row also keeps the tagger's universal POS, so the mapping can tell a form that is
its own headword (*später*, an adverb; the tagger gives *spät*) from a form of another
word (*einen*, the article; the verb headword *einen* is a different POS).
"""
from __future__ import annotations

from collections import Counter
from pathlib import Path
from typing import Iterable, Iterator

from .vocab_arabic import CLITIC, ar_token_rows
from .vocab_kaikki import he_norm

_SKIP_UPOS = {"PUNCT", "SYM", "NUM", "X"}
_FORMAL_UPOS = {"PRON", "DET"}
_FORMAL_LEMMAS = {"sie": "Sie", "ihr": "Ihr"}
_STANZA_PROCESSORS = "tokenize,mwt,pos,lemma"
_BATCH = 2000


def sample_lines(path: Path, n: int, skip_chars: str = "") -> Iterator[str]:
    """About `n` sentences at an even stride through the file (the file is sorted).

    Lines that contain a character in `skip_chars` are dropped (mis-encoded text).
    """
    with path.open(encoding="utf-8") as f:
        total = sum(1 for _ in f)
    step = max(total // n, 1) if n else 1
    with path.open(encoding="utf-8") as f:
        for i, ln in enumerate(f):
            if i % step:
                continue
            text = ln.rstrip("\n").split("\t", 1)[-1]
            if text and not any(c in text for c in skip_chars):
                yield text


def _starts_clause(tok) -> bool:
    """The token starts a sentence, or follows punctuation other than a comma."""
    if tok.is_sent_start or tok.i == 0:
        return True
    prev = tok.doc[tok.i - 1]
    return prev.is_punct and prev.text != ","


def de_token_lemma(tok) -> str | None:
    """Lemma of one spaCy German token; a separable particle child joins the verb.

    Sentence-initial tokens are skipped: a question starts with its verb, and the
    tagger reads the capital as a noun ("Muss das sein?" → Muss). A token after
    punctuation other than a comma counts as initial (quoted speech: sagte: „Ich …").
    A capitalised sie/ihr inside the sentence is formal address (Sie, Ihnen, Ihr).
    """
    if (tok.is_punct or tok.is_space or tok.like_num or tok.pos_ in _SKIP_UPOS
            or _starts_clause(tok)):
        return None
    if (tok.pos_ in _FORMAL_UPOS and tok.text[:1].isupper()
            and tok.lemma_.lower() in _FORMAL_LEMMAS):
        return _FORMAL_LEMMAS[tok.lemma_.lower()]
    particle = next((c for c in tok.children if c.dep_ == "svp"), None)
    if particle is not None and tok.pos_ in ("VERB", "AUX"):
        return particle.text.lower() + tok.lemma_
    return tok.lemma_


def _pl_main_word(tok):
    """The word of a Stanza token that carries its lemma: not a contracted auxiliary."""
    return next((w for w in tok.words if w.upos != "AUX"), tok.words[0])


def pl_token_lemma(tok) -> str | None:
    """Lemma of one Stanza Polish token; a contracted auxiliary gives the main word."""
    if all(w.upos in _SKIP_UPOS for w in tok.words):
        return None
    return _pl_main_word(tok).lemma


Row = tuple[str, "str | None", str]  # surface, lemma (None = skip), universal POS


def count_tokens(rows: Iterable[Row]) -> Counter:
    """(lowercase surface, lemma, POS) → count; rows with no lemma are dropped."""
    return Counter((s.lower(), lem, pos) for s, lem, pos in rows if lem)


def _de_rows(texts: Iterable[str]) -> Iterator[Row]:
    import spacy
    nlp = spacy.load("de_core_news_md", disable=["ner"])
    for doc in nlp.pipe(texts, batch_size=256):
        for tok in doc:
            yield tok.text, de_token_lemma(tok), tok.pos_


def _batches(texts: Iterable[str], size: int) -> Iterator[list[str]]:
    batch: list[str] = []
    for t in texts:
        batch.append(t)
        if len(batch) == size:
            yield batch
            batch = []
    if batch:
        yield batch


_TR_LOWER = str.maketrans({"I": "ı", "İ": "i"})
_TR_FRONT = set("eiöü")
_TR_VOWELS = set("aıoueiöü")


def tr_lower(text: str) -> str:
    """Lowercase Turkish text: I → ı and İ → i (Python's `lower` gives i and i̇)."""
    return text.translate(_TR_LOWER).lower()


def _tr_infinitive(stem: str) -> str:
    """Verb stem → Wiktionary headword: -mek after a front last vowel, else -mak."""
    last = next((c for c in reversed(stem) if c in _TR_VOWELS), "a")
    return stem + ("mek" if last in _TR_FRONT else "mak")


def tr_token_lemma(tok) -> str | None:
    """Lemma of one Stanza Turkish token, as a Wiktionary headword.

    A copula suffix (kitap + tır) gives the main word; the copula alone (idi) is skipped.
    A verb stem gets the infinitive, as does the auxiliary *ol*. A capitalised surface
    corrects the lemma's first i: Stanza lowercases *Işıklar* to *işık*.
    """
    if all(w.upos in _SKIP_UPOS for w in tok.words):
        return None
    w = _pl_main_word(tok)
    lemma, first = w.lemma, tr_lower(tok.text[:1])
    if not lemma or (w.upos == "AUX" and lemma == "i"):
        return None
    if lemma[:1] in ("i", "ı") and first in ("i", "ı"):
        lemma = first + lemma[1:]
    if w.upos == "VERB" or (w.upos == "AUX" and lemma == "ol"):
        return _tr_infinitive(lemma)
    return lemma


# Hebrew prefix clitics as Stanza splits them off a token.
_HE_PREFIXES = {"ו", "ש", "ה", "ב", "ל", "מ", "כ", "כש", "מש", "לכש"}
# A pronoun after a word of these POS is a free word, not a suffix (ואני, שהוא, הזה).
_HE_FREE_AFTER = {"CCONJ", "SCONJ", "DET"}


def _he_split(words: list) -> tuple[list, list, bool]:
    """Split Stanza Hebrew MWT words into (prefix clitics, rest, has a pronoun suffix)."""
    suffix = (len(words) > 1 and words[-1].upos == "PRON"
              and words[-2].upos not in _HE_FREE_AFTER)
    rest = words[:-1] if suffix else list(words)
    prefixes = []
    while len(rest) > 1 and rest[0].text in _HE_PREFIXES:
        prefixes.append(rest.pop(0))
    return prefixes, rest, suffix


def he_token_lemma(tok) -> str | None:
    """Lemma of one Stanza Hebrew token: the lemma of its content word, normalised.

    Prefix clitics (ו ה ב ל מ ש כ) and a pronoun suffix (ביתו, שלה) are dropped. A
    one-letter preposition with a suffix (להם, לנו, בו) has no word of its own to go to,
    so the inflected form is the headword. A free pronoun keeps its spelling: Stanza
    gives הוא for every personal pronoun. A bare prefix (ב in ב-2020) is skipped.
    """
    if all(w.upos in _SKIP_UPOS for w in tok.words):
        return None
    prefixes, rest, suffix = _he_split(tok.words)
    host = rest[0]
    if host.upos in _SKIP_UPOS:
        return None
    if suffix and len(host.text) == 1:
        return he_norm(tok.text[len("".join(p.text for p in prefixes)):])
    if host.text in _HE_PREFIXES and len(tok.words) == 1:
        return None
    lemma = host.text if host.upos == "PRON" else host.lemma
    return he_norm(lemma) if lemma else None


def _pl_rows(texts: Iterable[str], model_dir: Path) -> Iterator[Row]:
    import stanza
    nlp = stanza.Pipeline("pl", processors=_STANZA_PROCESSORS, dir=str(model_dir),
                          download_method=None, tokenize_no_ssplit=True, verbose=False)
    for batch in _batches(texts, _BATCH):
        for sent in nlp("\n\n".join(batch)).sentences:
            for tok in sent.tokens:
                yield tok.text, pl_token_lemma(tok), _pl_main_word(tok).upos


def _tr_rows(texts: Iterable[str], model_dir: Path) -> Iterator[Row]:
    import stanza
    nlp = stanza.Pipeline("tr", processors=_STANZA_PROCESSORS, dir=str(model_dir),
                          download_method=None, tokenize_no_ssplit=True, verbose=False)
    for batch in _batches(texts, _BATCH):
        for sent in nlp("\n\n".join(batch)).sentences:
            for tok in sent.tokens:
                yield tr_lower(tok.text), tr_token_lemma(tok), _pl_main_word(tok).upos


def _ar_rows(texts: Iterable[str], model_dir: Path) -> Iterator[Row]:
    import stanza
    nlp = stanza.Pipeline("ar", processors=_STANZA_PROCESSORS, dir=str(model_dir),
                          download_method=None, tokenize_no_ssplit=True, verbose=False)
    for batch in _batches(texts, _BATCH):
        for sent in nlp("\n\n".join(batch)).sentences:
            for tok in sent.tokens:
                yield from ar_token_rows(tok)


def _he_rows(texts: Iterable[str], model_dir: Path) -> Iterator[Row]:
    import stanza
    nlp = stanza.Pipeline("he", processors=_STANZA_PROCESSORS, dir=str(model_dir),
                          download_method=None, tokenize_no_ssplit=True, verbose=False)
    for batch in _batches(texts, _BATCH):
        for sent in nlp("\n\n".join(batch)).sentences:
            for tok in sent.tokens:
                _pre, rest, _suf = _he_split(tok.words)
                yield he_norm(tok.text), he_token_lemma(tok), rest[0].upos


def tag_corpus(
    lang: str, sentences: Path, sample: int, skip_chars: str = "",
    model_dir: Path | None = None,
) -> Counter:
    """(lowercase surface, lemma, POS) counts over a stride sample of `sentences`."""
    texts = sample_lines(sentences, sample, skip_chars)
    if lang == "de":
        return count_tokens(_de_rows(texts))
    if lang == "pl":
        if model_dir is None:
            raise ValueError("Polish tagging needs the Stanza model_dir")
        return count_tokens(_pl_rows(texts, model_dir))
    if lang == "tr":
        if model_dir is None:
            raise ValueError("Turkish tagging needs the Stanza model_dir")
        return count_tokens(_tr_rows(texts, model_dir))
    if lang == "ar":
        if model_dir is None:
            raise ValueError("Arabic tagging needs the Stanza model_dir")
        return count_tokens(_ar_rows(texts, model_dir))
    if lang == "he":
        if model_dir is None:
            raise ValueError("Hebrew tagging needs the Stanza model_dir")
        return count_tokens(_he_rows(texts, model_dir))
    raise ValueError(f"no tagger for language {lang!r}")


def write_counts(path: Path, counts: dict[tuple[str, str, str], int]) -> None:
    """Write `surface<TAB>lemma<TAB>POS<TAB>count` rows, surfaces case-folded and merged."""
    merged: Counter = Counter()
    for (s, lem, pos), n in counts.items():
        merged[(s.lower(), lem, pos)] += n
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for (s, lem, pos), n in sorted(merged.items()):
            f.write(f"{s}\t{lem}\t{pos}\t{n}\n")


def read_counts(path: Path) -> dict[str, dict[tuple[str, str], int]]:
    """Surface → (lemma, POS) → count, from a `write_counts` file."""
    out: dict[str, dict[tuple[str, str], int]] = {}
    with path.open(encoding="utf-8") as f:
        for ln in f:
            s, lem, pos, n = ln.rstrip("\n").split("\t")
            by = out.setdefault(s, {})
            by[(lem, pos)] = by.get((lem, pos), 0) + int(n)
    return out


#: A tagger POS below this share of a lemma's uses is noise, not a reading.
_MIN_POS_SHARE = 0.05
#: A lemma with fewer uses has no shares: its rows are tagger noise (هي read as هو).
_MIN_POS_USES = 50


def lemma_pos_shares(
    counts: dict[str, dict[tuple[str, str], int]],
) -> dict[str, dict[str, float]]:
    """Lemma → tagger POS → share of its uses, over every surface, most frequent first.

    The LLM pass reads it to choose between homograph readings of one spelling (عمل:
    the noun ʕamal or the verb ʕamila). Prefix rows (`CLITIC`) and shares below
    `_MIN_POS_SHARE` are left out, and lemmas with fewer than `_MIN_POS_USES` uses.
    """
    by: dict[str, Counter] = {}
    for per in counts.values():
        for (lem, pos), n in per.items():
            if pos != CLITIC:
                by.setdefault(lem, Counter())[pos] += n
    out = {}
    for lem, c in by.items():
        total = sum(c.values())
        if total < _MIN_POS_USES:
            continue
        out[lem] = {pos: round(n / total, 2) for pos, n in c.most_common()
                    if n / total >= _MIN_POS_SHARE}
    return out


def mostly_pos(
    counts: dict[str, dict[tuple[str, str], int]], pos: set[str],
    min_count: int = 20, share: float = 0.5,
) -> set[str]:
    """Surfaces with at least `min_count` uses, more than `share` of them tagged `pos`.

    Prefix rows (`CLITIC`) are not uses. With `pos` = {PROPN}: surfaces used mostly
    as names (بن in بن سلمان).
    """
    out = set()
    for s, by in counts.items():
        uses = {k: n for k, n in by.items() if k[1] != CLITIC}
        total = sum(uses.values())
        if total >= min_count and sum(n for k, n in uses.items() if k[1] in pos) > share * total:
            out.add(s)
    return out


def count_lemmas(counts: dict[str, dict[tuple[str, str], int]]) -> set[str]:
    """Every lemma in `read_counts` output: the tagger's headwords for `load_lexicon`."""
    return {lem for by in counts.values() for lem, _pos in by}
