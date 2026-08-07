# Javanese Vocabulary Rules, v0 (NEEDS NATIVE REVIEW)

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
| mula saka iku | dadi, mulane | and don't open conclusions with it |
| sanajan mangkono | tapi, nanging ya | |
| dening (passive agent) | restructure to active, or karo | |
| maneka warna | akeh, macem-macem, werna-werna | |
| ing (as default locative) | nang, neng, ning (casual) | *ing* survives in formal register only |
| ingkang / punika in ngoko | never, those are krama leaking into ngoko | |
| yaiku (definitional) | use sparingly; natives do use it (2,382×) but not to open every definition | |

## Calque patterns from Indonesian (never)

- "Ing jaman saiki…" / "Ing era modern iki…" openings, the jv calque of
  "Di era modern ini." Open with a fact, a story, or *Nah,*.
- "ora mung X nanging uga Y" as a rhetorical frame, the "tidak hanya… tetapi
  juga" template wearing batik. State the two things plainly.
- Direct ID function words in Javanese sentences: yang, dengan, untuk, adalah,
  tersebut, merupakan. Native rate for "yang": 19 in 812,209 words. Content-word
  borrowing (proses, sistem, terbatas) is fine and authentic; function-word
  borrowing is not.
- "bisa" is accepted (natives use it 4,064×, alongside iso/isok/saged), but
  prefer *iso/isok* in casual ngoko where the surrounding text leans colloquial.

## Structures banned (Javanese-specific)

- **The moral closer.** "Mula saka iku, kita kudu [wicaksana/njaga/nglestarekake]…"
  as the final sentence. Native paragraphs end on details, questions, or
  mid-thought. If the draft ends with advice-to-everyone, delete the sentence.
- **Advice from nowhere.** Generic "kita kudu" throughout. Natives write from
  *aku* / *awak dhewe* and concrete experience.
- **Zero-particle prose.** Native particle rate ≈47/1000 words (yo, opo, koyok,
  wae/ae, ngono/ngunu, kuwi, ta, kok, lho, je, jare, mosok, pancen/ancen).
  A ngoko paragraph with no particles reads machine-made. Don't sprinkle
  mechanically, place them where a speaker would breathe.
- **Connective-opener chains.** Native paragraphs open sentences with sing, aku,
  Nah, Pas, Yen, Terus, Dadi, Nek, not with Saliyane iku / Kanthi / Mula.

## Punctuation

Dash ban ports unchanged: native rate ≈0.008 em dashes per paragraph, i.e.
effectively zero. Same replacements as the ID skill (period, comma, parentheses).
Colons and semicolons: near-zero in native Javanese prose; avoid outside lists.
