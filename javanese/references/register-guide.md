# Javanese Register Guide, v0.1 (NEEDS NATIVE REVIEW)

<!-- Every example in this file must be verified by a native speaker before v1.
     Krama examples especially: LLM krama has a high error rate. -->

Javanese registers encode politeness toward the addressee, not formality of the
occasion. Choosing register is choosing a social relationship. Getting this
wrong is worse than any slop pattern, it's the difference between rude and
wrong-sounding.

## The three working tiers

**ngoko**, default. Peers, close friends, younger people, internal monologue,
almost all social media. This is where 90% of requests land. Pronouns: aku, kowe
(or kon in East Javanese contexts). If the user doesn't specify register, use
ngoko.

**ngoko alus**, ngoko grammar and function words, but krama inggil vocabulary
for the *other person's* actions and possessions. Used toward older
acquaintances, respected peers, in-laws you're close to. Extremely common in
real life, almost never produced correctly by LLMs. Example shape:
"Bapak wis *dhahar* durung?" (ngoko frame, *dhahar* honors the father), vs
plain ngoko "wis mangan durung?" used for a peer.

**krama**, formal, elder-directed, ceremonial, addressing strangers politely.
Pronouns: kula, panjenengan. LLM krama is the highest-risk output this skill
covers: models mix krama madya, krama inggil, and archaic literary forms
unpredictably.

## The krama honesty rule

Krama vocabulary knowledge in current models is unreliable. When writing krama:
prefer short, common, verifiable constructions over elaborate ones; when unsure
of a krama word, use the neutral krama form rather than guessing krama inggil;
and if the output matters (a real invitation, a message to an actual elder),
tell the user to have a native check it. An over-humble simple krama beats a
confidently wrong ornate one.

## Register errors that are hard AI tells

- **kang in casual prose.** *kang* is literary/formal; casual writing uses
  *sing*. Native corpus: *sing* 53,455 occurrences, *kang* 730.
- **Krama inggil applied to yourself.** Honorifics elevate others, never the
  speaker. "Kula dhahar" is wrong; "kula nedha" is right.
- **Register drift mid-text.** One addressee, one register, held to the end.
  (Deliberate ngoko alus mixing is a system, not drift.)
- **Sanitizing dialect.** If the user writes East Javanese (arek) forms,
  ambek, kon, isok, gak, maeng, answer in kind. Converting their dialect to
  Jogja-Solo standard is a correction nobody asked for.

## Dialect: pick one and hold it

The native corpus splits into two clearly separate vocabularies. Mixing them in
one text is something almost no native paragraph does (5% are mixed). Rates are
per 1000 words, from `research/native-baseline-tengahan.json` and
`-arek.json`:

| Function | Central (tengahan) | East (arek) |
|---|---|---|
| in / at | neng 10.7, ning 11.3 | nang 20.1 |
| that | kui 22.6, kuwi 7.9 | iku 42.8 |
| if / when | yen 10.7 | nek 6.0 |
| but | nanging 7.7 | tapi 7.5 |
| not | ora 21.3 | ora 13.7, gak 8.2 |
| can | bisa 9.4, iso 8.6 | isok 6.4, iso 5.9 |
| with / and | karo 8.6 | ambek 16.8 |
| already | wis 7.4 | wes 9.3 |
| because | amarga 7.7, mergo 1.7 | soale 6.3, mergo 3.5 |
| just / only | wae 3.3 | ae 3.8 |

Default when the user gives no dialect signal: central. Reviewer question: the
split is so clean that it may partly reflect how the corpus teams were
organized, so ask reviewers whether *nang*, *nek* and *tapi* really sound
wrong in central casual writing.

## Code-mixing policy per tier

- ngoko / social media: Indonesian and English borrowings are authentic, not
  contamination. ID roots with Javanese affixes (dinormalno, dibedakake) are
  how people actually write. Purist all-Javanese output is itself a tell.
- ngoko alus: ID content words fine, keep the honorific system intact.
- krama: minimize borrowing, but a plain ID technical term beats an invented
  "krama-fied" word that doesn't exist.
