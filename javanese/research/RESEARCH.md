# Javanese AI-Tell Research, v0.1 findings

**Status: prototype-grade.** Native side: 10,188 paragraphs. LLM side: 150
paragraphs from three size tiers of one model family. GPT and Gemini are still
missing, so read the LLM columns as "this family", not "all LLMs".

## Method

Native reference: NusaParagraph Javanese (`nusa_alinea-paragraph-jav-*.csv`,
IndoNLP/nusa-writes, Apache-2.0), all splits, deduplicated.

LLM sample: 5 rhetoric modes x 10 topics x 3 tiers, asked for "a paragraph in
Javanese, about 5-8 sentences", with no style or register guidance. Raw text in
`samples/`. Limits: each tier wrote its 50 paragraphs in one context, which may
raise uniformity, and the prompt fixed the sentence count.

Both sides run through the same script, so every number here can be regenerated:

    python3 tools/profile_corpus.py corpus /path/nusa-writes javanese
    python3 tools/profile_corpus.py sample javanese javanese/research/samples/llm-default-*.txt

## Findings

| Metric | Native: all | central | arek | LLM: large | medium | small |
|---|---|---|---|---|---|---|
| Sentence length, mean | 14.3 | 13.7 | 15.7 | 13.5 | 10.4 | 15.1 |
| Sentence length SD inside a paragraph, median | **5.0** | 4.7 | 5.7 | **2.6** | 1.9 | 3.5 |
| Sentences of 25+ words | **8.1%** | 5.8% | 12.5% | **0%** | 0% | 1.4% |
| Discourse particles per 1000 words | 20.6 | 8.5 | 36.1 | 6.5 | 4.1 | 2.1 |
| Paragraphs with no particle | 31% | 47% | 10% | 60% | 78% | 84% |
| Formal connectives per 1000 words | 5.9 | 7.7 | 1.9 | 11.5 | 14.6 | 21.4 |
| Paragraphs with a first-person word | 48% | 55% | 41% | 26% | 26% | 26% |
| Last sentence contains kudu/ayo/mula/kita | 14% | 20% | 9% | 14% | 28% | 56% |
| Paragraph opens with "Ing jaman..." | 1.4% | 1.1% | 1.8% | 0% | 0% | 2% |

What this changes compared with v0:

1. **Cadence uniformity is the tell that holds in every tier.** Same result in
   Sundanese and Minangkabau.
2. **The locative *ing* is the strongest word-level tell**: 23.1 per 1000 words
   in LLM output, 1.6 in native text. No tier ever wrote *neng*, *ning*, *nang*
   or *kui*, four of the most common native words.
3. **The particle gap is real but depends on dialect.** v0 said it held across
   dialects. It does not: central writers use 8.5 per 1000 words, arek 36.1.
   Against central writing the large tier (6.5) is close to native.
4. **The old "47 vs 4" headline is withdrawn.** That list counted demonstratives
   (iku, kuwi) and words like *opo* and *koyok* as particles.
5. **"Ing jaman saiki" and the moral closer now belong mostly to small models.**
   Keep the rules, but expect few hits on large ones.

The v0 sample (n=10, `samples/llm-default-v0.txt`) showed the older pattern:
connectives at 82 per 1000 words, moral closers in 80% of paragraphs.

**Qualitative tells in the v0 sample** (v0 reported each in 5 or more of
10 paragraphs. A recount finds #3 as an opening in only 1. Not counted on the
150):

1. **Bookish register masquerading as ngoko.** Textbook Jogja-Solo written style
   (*kang* instead of *sing*, *kanthi*, *dening*, *maneka warna*) in casual
   contexts. Natives use *sing* (53,455) far more than *kang* (730).
2. **The moral-closing sentence.** Every LLM paragraph ends with a tidy
   *"Mula saka iku, kita kudu…"* summary/moral. Native paragraphs routinely end
   mid-thought, on a concrete detail, or on a rhetorical question.
3. **"Ing jaman saiki" openings**, direct equivalent of "In today's world."
4. **Purism.** Zero Indonesian borrowing reads as unnatural. Natives freely mix:
   ID roots with Javanese affixes (*dinormalno*, *dibedakake*, *terbatas*),
   whole ID phrases (*proses adaptasi*), and this increases in casual registers.
5. **First-person absence.** Natives argue from *aku* / *awak dhewe* experience;
   LLM output argues from nowhere, in generic third person.
6. **No dialect texture.** The native corpus is heavily dialect-mixed (East
   Javanese/arek forms everywhere: *ambek, maeng, iso, gak, nang, kon*).
   LLM output is uniformly "standard."

## Corpus caveat

The corpus is two vocabularies, not one: 5,317 paragraphs classify as central,
4,063 as arek, 523 mixed, 285 undecided (marker words in `tools/lang.json`).
The split is almost too clean: *yen* 10.7 against 0.0, *nah* 0.07 against 4.9.
Real writers overlap more than that, so a small number of writers or an
editorial convention per team may be behind it. Treat the dialect table in the
register guide as a hypothesis for reviewers.

152 paragraphs contain at least four krama markers. That is too few to ground
krama rules, and several of them use *dahar* for ordinary eating.

## What ports from the EN/ID skills unchanged

Dash ban (natives confirm ~zero usage), cadence-uniformity rules, sentence-opener
test, anti-formulaic-pattern rules, checklist skeleton. See `common/structural-core.md`.

## What must NOT port

All detector statistics (Turnitin/GPTZero/perplexity medians), measured on
English, no Javanese equivalent exists. The skill cites only the findings above.

## v1 research TODO

- [x] Fresh LLM sampling, 5 modes x 10 topics, one model family in three tiers
- [ ] Same sampling for GPT and Gemini, one paragraph per context
- [ ] Krama-register probe: ask each model for krama and have a native rate correctness (hypothesis: high error rate; results decide how hard SKILL.md warns about krama)
- [x] Per-dialect split of native metrics (central vs arek)
- [ ] Calque patterns: NusaTranslation gives usable word pairs (juga: uga 41%, ya/yo 46%; dengan: karo 54%, kanthi 14%), but its source is tweets and reviews, so sentence-level patterns still need work
