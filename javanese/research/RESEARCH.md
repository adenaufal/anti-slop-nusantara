# Javanese AI-Tell Research, v0 findings

**Status: prototype-grade.** Native side is solid (7,300 paragraphs). LLM side is a
small self-generated sample from one model in one session (n=10) and must be
replaced with fresh API sampling (Claude, GPT, Gemini; n≥50 each) before v1.
Directional findings below are strong enough to build the v0 skill; the exact
ratios are not publishable numbers yet.

## Method

Native reference: NusaParagraph Javanese subset (`nusa_alinea-paragraph-jav-train.csv`,
IndoNLP/nusa-writes, Apache-2.0), 7,300 paragraphs written from scratch by native
speakers across five rhetoric modes (narrative, descriptive, expository,
argumentative, persuasive).

LLM sample: 10 paragraphs on matched everyday topics, generated with no style
guidance ("default" LLM Javanese). See `llm-default-samples.txt`.

Identical metrics run on both sides: sentence-length distribution, sentence
openers, discourse-particle density, formal-connective density, Indonesian
function-word leakage, punctuation.

## Findings

| Metric (per 1000 words unless noted) | Native | LLM default | Gap |
|---|---|---|---|
| Sentence length: mean / SD | 14.1 / **7.3** | 10.6 / **1.9** | cadence uniformity, extreme |
| Sentences ≤8 words | 20.2% | 12.0% | natives use short bursts |
| Discourse particles (yo, opo, koyok, wae/ae, ngono, kuwi/iku…) | **47.2** | **3.7** | ~13x deficit, the #1 tell |
| Formal connectives (kanthi, saliyane, mula, yaiku, sanajan, dening…) | **8.2** | **59.7** | ~7x excess, the #2 tell |
| Em/en dash per paragraph | ~0.008 | 0 | natives don't use dashes either; ban ports cleanly |
| Indonesian *function* words (yang, dengan, untuk) | near zero (yang: 19 in 812k words) | low | natives never calque "yang", they use "sing"; content-word borrowing is however normal |

**Sentence openers.** Native top openers are narrative and conversational: *sing,
aku, Nanging, Nah, Pas, Yen, Awak (dhewe), Tapi, Terus, Dadi, Nek*. "Nah" is the
4th most common paragraph-internal opener, a strong authenticity marker. LLM
openers are connective-led: *Saliyane iku, Kanthi, Mula saka iku, Nanging, Ing*,
the Javanese equivalent of every sentence starting with "Furthermore."

**Qualitative tells in the LLM sample** (each verified present in ≥5 of 10
paragraphs, and absent or rare in native text):

1. **Bookish register masquerading as ngoko.** Textbook Jogja-Solo written style
   (*kang* instead of *sing*, *kanthi*, *dening*, *maneka warna*) in casual
   contexts. Natives writing casually use *sing*, never *kang*.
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

NusaParagraph Javanese is **not** pure Jogja-Solo standard, East Javanese
contributors are strongly represented (*ambek* appears 5,880 times, *maeng*
3,842). Implication for the skill: "authentic" is defined per dialect setting,
and v1 scopes to colloquial ngoko with Jogja-Solo lexicon as default while
explicitly telling the model not to sanitize a user's East Javanese input into
standard forms. Particle-density and cadence findings hold across dialects.

## What ports from the EN/ID skills unchanged

Dash ban (natives confirm ~zero usage), cadence-uniformity rules, sentence-opener
test, anti-formulaic-pattern rules, checklist skeleton. See `common/structural-core.md`.

## What must NOT port

All detector statistics (Turnitin/GPTZero/perplexity medians), measured on
English, no Javanese equivalent exists. The skill cites only the findings above.

## v1 research TODO

- [ ] Fresh LLM sampling via API: Claude, GPT, Gemini × 5 rhetoric modes × 10 topics
- [ ] Krama-register probe: ask each model for krama and have a native rate correctness (hypothesis: high error rate; results decide how hard SKILL.md warns about krama)
- [ ] Per-dialect split of native metrics (Jogja-Solo vs arek) if reviewer bandwidth allows
- [ ] NusaX jav parallel data: mine ID→jav translations for calque patterns
