# Arabic verb patterns: rules

One row per verb of the deck in `arabic_common.verb_patterns.jsonl`. Display only: it feeds the verb
filters and the "Root" column of the quiz's word table. Names and meanings are in
`arabic_common.verb_patterns.yaml`.

## Fields

| Field | Meaning |
|---|---|
| `base` | The root, in the transliteration of the hints: `k-t-b`, `ʔ-ḵ-ḏ`, `s-y-ṭ-r` |
| `affixes` | One entry, the verb form: `I` to `X`, or `Iq` / `IIq` for a root of four letters |
| `role` | What the form does to the root in this verb. Null for forms I and Iq |
| `kind` | The type of the root. A script works it out from the letters of the root |
| `clear` | False when the root does not help a learner with the meaning of the verb |

## Root

1. Use the root of a standard dictionary (Hans Wehr, Lane, Wiktionary), with its weak letters: `qāla` → `q-w-l`,
   `bāʕa` → `b-y-ʕ`, `daʕā` → `d-ʕ-w`, `ramā` → `r-m-y`. The hint shows the sounds, not always the root.
2. A verb made from a noun has the root that Arabic speakers take from that noun: `tawwaja` "crown" → `t-w-j`,
   `tamarkaza` "be concentrated" → `m-r-k-z`.
3. Two roots with the same letters and unrelated meanings are two bases. The less frequent one gets ` (2)`:
   `b-n-y` "build", `b-n-y (2)`. Do this only when a standard dictionary treats them as unrelated.
   Different senses of one root stay together.

## Role

Judge this verb, not the form in general. Compare it with form I, or with the basic noun of the root.

| Role | Meaning | Example |
|---|---|---|
| `causative` | makes someone or something do or be it | `ʕallama` "teach" / `ʕalima` "know"; `ʔaḵraja` "take out" / `ḵaraja` "go out" |
| `intensive` | does it strongly, often, or to many | `kassara` "smash" / `kasara` "break" |
| `directed` | does it to, with or against another person | `kātaba` "write to"; `qātala` "fight" / `qatala` "kill" |
| `reciprocal` | two or more do it to each other or together | `taʕāwana` "cooperate"; `ijtamaʕa` "meet" |
| `reflexive` | does it to oneself, or it happens to the subject (also passive) | `taʕallama` "learn"; `inkasara` "get broken"; `iḥmarra` "turn red" |
| `seek` | asks for it, tries to get it, or thinks that something is it | `istaʔḏana` "ask permission"; `istaḥsana` "find good" |
| `denominal` | made from a noun, and no role above fits better | `ṣallā` "pray" from `ṣalāh` "prayer" |
| `lexical` | none of these is visible to a learner: learn the verb by itself | `istaʕmala` "use"; `ḥāwala` "try" |

Take the first role in the table that a learner can see without a long explanation. A causative of a form I verb that
is rare today is still `causative` when the noun or adjective of the root shows it (`ʔaḍʕafa` "weaken", `ḍaʕīf`
"weak"). When you must argue for a role, use `lexical`. A verb that means the same as its form I
is `lexical` (`istaqarra` is not: it adds "come to rest").

## Kind

First match: four letters → `quadriliteral`; two weak letters (w, y) → `doubly weak`; second = third →
`doubled`; first w or y → `assimilated`; second w or y → `hollow`; third w or y → `defective`; a hamza (ʔ) →
`hamzated`; else `sound`.

## Clear

`clear` is true when a learner who knows the root meaning can see why the verb means what it means, also after a
short explanation: `istaqbala` "receive (a guest)" / `q-b-l` "front". It is false when the link is only
historical or not known. A form I verb that carries the root meaning is true. When in doubt, true.
