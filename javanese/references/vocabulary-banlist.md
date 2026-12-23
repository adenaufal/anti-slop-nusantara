# Javanese Vocabulary Rules, v0.1 (NEEDS NATIVE REVIEW)

Grounded in the NusaParagraph diff (see `../research/RESEARCH.md`). Unlike the
EN/ID banlists, most entries here are not "overused AI words", they are
register errors: correct Javanese used in the wrong context. The fix is usually
substitution, not deletion.

## Bookish forms banned outside formal/literary register

| LLM habit | Casual replacement | Note |
|---|---|---|
| kang (relativizer) | sing | the single clearest tell; natives use *sing* ~universally in casual prose |
| kanthi | karo, nganggo, or restructure | "kanthi tliti" → "sing tliti" / "tenanan" |
| saliyane iku | terus, karo maneh, or just drop it | LLM uses it as "furthermore" |
| mula saka iku | dadi, mangkane (arek) | and don't open conclusions with it |
| sanajan mangkono | tapi, nanging ya | |
| dening (passive agent) | restructure to active, or karo | |
| maneka warna | akeh, macem-macem, werna-werna | |
| ing (as default locative) | neng/ning (central), nang (arek) | strongest current tell: LLM 23.1 vs native 1.6 per 1000 words |
| menyang | neng/ning, nang | LLM 3.0 vs native 0.3 |
| mula (as "therefore") | dadi | LLM 4.2 vs native 0.2 |
| sanajan | senajan, or restructure | natives never spell it *sanajan* (0 of 1.13M words) |
| ingkang / punika in ngoko | never, those are krama leaking into ngoko | |
| yaiku (definitional) | use sparingly; natives do use it (3,320×) but not to open every definition | |

## Calque patterns from Indonesian (never)

- "Ing jaman saiki…" / "Ing era modern iki…" openings, the jv calque of
  "Di era modern ini." Open with a fact, a story, or *Nah,*.
- "ora mung X nanging uga Y" as a rhetorical frame, the "tidak hanya… tetapi
  juga" template wearing batik. State the two things plainly.
- Direct ID function words in Javanese sentences: yang, dengan, untuk, adalah,
  tersebut, merupakan. All ten ID function words together: 0.3 per 1000 native words. Content-word
  borrowing (proses, sistem, terbatas) is fine and authentic; function-word
  borrowing is not.
- "bisa" is accepted in central writing (9.4 per 1000, next to *iso* 8.6), but
  arek writers never use it (*isok*, *iso*).

## Structures banned (Javanese-specific)

- **The moral closer.** "Mula saka iku, kita kudu [wicaksana/njaga/nglestarekake]…"
  as the final sentence. Native paragraphs end on details, questions, or
  mid-thought. If the draft ends with advice-to-everyone, delete the sentence.
- **Advice from nowhere.** Generic "kita kudu" throughout. Natives write from
  *aku* / *awak dhewe* and concrete experience.
- **Zero-particle arek prose.** Particle rate depends on dialect: arek 36.1 per
  1000 words, central 8.5. Only 10% of arek paragraphs have none, so a
  particle-free arek paragraph is suspect; 47% of central ones have none, so
  there it proves nothing. Common ones: yo/ya, wae/ae, nah (arek),
  ngono/ngunu, pancen/ancen, kok, jare, sih. *je* (1×), *lha* (10×) and *to*
  (39×) barely occur in the written corpus; use them only if a reviewer agrees.
- **Connective-opener chains.** Native paragraphs open sentences with sing, aku,
  Nah, Pas, Yen, Terus, Dadi, Nek, not with Saliyane iku / Kanthi / Mula.

## Punctuation

Dash ban ports unchanged: native rate ≈0.007 dashes per paragraph, i.e.
effectively zero. Same replacements as the ID skill (period, comma, parentheses).
Colons and semicolons: near-zero in native Javanese prose; avoid outside lists.
