# Javanese Register Guide, v0 (NEEDS NATIVE REVIEW)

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
  *sing*, always. Native corpus: *sing* 38,574 occurrences; *kang* is textbook.
- **Krama inggil applied to yourself.** Honorifics elevate others, never the
  speaker. "Kula dhahar" is wrong; "kula nedha" is right.
- **Register drift mid-text.** One addressee, one register, held to the end.
  (Deliberate ngoko alus mixing is a system, not drift.)
- **Sanitizing dialect.** If the user writes East Javanese (arek) forms,
  ambek, kon, isok, gak, maeng, answer in kind. Converting their dialect to
  Jogja-Solo standard is a correction nobody asked for.

## Code-mixing policy per tier

- ngoko / social media: Indonesian and English borrowings are authentic, not
  contamination. ID roots with Javanese affixes (dinormalno, dibedakake) are
  how people actually write. Purist all-Javanese output is itself a tell.
- ngoko alus: ID content words fine, keep the honorific system intact.
- krama: minimize borrowing, but a plain ID technical term beats an invented
  "krama-fied" word that doesn't exist.
