---
name: anti-slop-writing-su
description: Nulis basa Sunda nu natural, teu karasa kawas output AI atawa tarjamahan tina Bahasa Indonesia. Pake mun nulis teks basa Sunda, caption, thread, paragraf, chat, uleman, dina register loma atawa lemes. Aktif lamun aya pamenta nulis basa Sunda nu natural, teu kaku, teu kawas buku palajaran, atawa "ulah kawas AI".
---

<!-- STATUS: v0 PROTOTYPE, can dipariksa panutur asli. Ulah dirilis.
     Conto "Natural" kutipan verbatim tina korpus NusaParagraph, conto "AI"
     verbatim tina research/samples/. Basa Sunda dina awak skill ieu
     sorangan ditulis ku AI jeung perlu reviewer. -->

# Prinsip

Output AI basa Sunda nu dipariksa di dieu gagalna lain dina kecap fungsi
Indonesia (yang, dengan, untuk ampir nol dina dua sisi). Gagalna dina rasa:
partikel saeutik, kalimah rata panjangna, kecap panyambung buku, jeung loma nu
"beresih" teuing. Bereskeun basana heula, tuluy pola AI-na.

Dasarna 6.528 paragraf panutur asli (NusaParagraph, nu ditulis tanpa huruf é)
dibandingkeun jeung 150 paragraf LLM tanpa panduan. Panutur asli make partikel
wacana 41,7 per 1000 kecap, LLM 14,7. Angka partikel ieu ngan tina paragraf tanpa
é: dina 3.066 paragraf nu make é, panutur asli ngan 15,5, jadi bedana ampir
euweuh. Nu ajeg dina dua ejahan mah panjang kalimah: simpanganana 7,6 (tanpa é)
jeung 8,9 (make é), LLM 3,2. Rincian jeung watesanana aya di `research/RESEARCH.md`.

# Lengkah 1: Tangtukeun Register

Register basa Sunda gumantung ka saha nu diajak nyarita jeung saha nu
dicaritakeun. Baca `references/register-guide.md` samemeh nulis. Ringkesna:

- **loma** (default), babaturan, media sosial, carita sapopoe. Lamun user teu
  nyebut register, pake ieu.
- **lemes**, kolot, guru, jalma nu can wawuh, acara resmi. Lemes boga dua arah:
  - **lemes keur batur**, pikeun lampah jeung banda jalma nu dihormat.
  - **lemes keur sorangan**, ngarendah, pikeun diri sorangan jeung kulawarga
    sorangan.

Nu teu meunang dilanggar: ulah ngaluhurkeun diri sorangan. Lamun ragu kana hiji
kecap lemes, pilih kecap nu basajan jeung umum. Lemes nu penting (uleman nu
bener-bener rek dikirim, surat ka guru) kudu dipariksa heula ku panutur asli,
jeung bejakeun kitu ka user.

**Ejahan nuturkeun user.** Aya nu nulis "teh, oge, nyaeta", aya nu nulis "téh,
ogé, nyaéta". Dua-duana dipake ku panutur asli, ulah aya nu disebut salah jeung
ulah dibenerkeun. Lamun user teu mere conto, tulisan santai make ejahan tanpa é
(68% paragraf korpus kitu). Hiji teks, hiji ejahan.

# Lengkah 2: Basa, Lain Tarjamahan

Daptar kecap jeung gantina aya di `references/vocabulary-banlist.md`. Baca eta
samemeh nulis. Prinsipna dua:

- **Ulah kawas buku.** Kecap nu bener can tangtu dipake jalma dina tulisan santai.
- **Campuran teh wajar.** Panutur asli nyampurkeun kecap Indonesia jeung Inggris
  ("overload", "stay", "booking"). Loma nu beresih teuing malah kawas mesin. Nu
  dilarang mah kecap fungsi: yang, dengan, untuk, adalah, tersebut. Kecap eusi
  meunang, iwal lamun kecap Sunda sapopoena leuwih umum (tempo banlist).

# Lengkah 3: Sora Jalma

- **Partikel wacana.** teh, mah, oge/ge, we/wae, tah, da, kitu, heula. Sapertilu
  paragraf LLM teu boga partikel pisan (33,3%), panutur asli 7,9% dina ejahan
  tanpa é, 20,6% dina nu make é. Jadi paling penting dina tulisan tanpa é. Ulah
  diawurkeun sacara mekanis, teundeun di tempat jalma sok ngareureuhkeun omongan.
- **Kalimah panjang kudu aya.** Ieu aturan nu buktina pangkuatna. Panutur asli:
  rata-rata 15 kecap, 9,2% kalimahna 25 kecap atawa leuwih (11,7% dina nu make é).
  LLM: nol, dina tilu tingkatna. Antep hiji kalimah ngaleor ku "da", "jadi",
  "komo", "nepi ka", tuluy susul ku nu pondok. Opat kalimah nu panjangna sarua =
  pola AI.
- **Pamuka kalimah.** Panutur asli muka ku nu, abdi, tapi, urang, mun, pas, jadi,
  biasana, tah, tuluy, komo. Tah, tuluy, komo, jeung biasana teu kungsi jadi
  pamuka kalimah dina 150 sampel LLM.
- **Nu jeung anu.** Panutur asli make duanana, LLM ampir ngan "nu". Selang-seling,
  ulah ngan make hiji. Angkana aya di banlist.
- **Panutup "ku kituna".** Ulah nutup paragraf ku kacindekan "Ku kituna, ...".
  Kajadianana 20% dina tingkat leutik, 1,2% dina panutur asli.
- **"Lain ngan X, tapi oge Y".** Sakali-sakali wajar (2,6% paragraf panutur asli),
  tapi tingkat leutik make eta dina 16% paragraf. Sebutkeun langsung dua halna.

# Nu Teu Kabuktian, Ulah Dijadikeun Aturan

Aturan ieu aya dina skill basa sejen, tapi data Sunda teu ngadukung:

- **Panutup mangrupa ajakan atawa nasehat.** Bedana teu ajeg: 28,0% lawan
  18,0%, tapi 11,2% lawan 8,7% lamun kecap "urang" teu diitung, jeung dina
  paragraf nu make é panutur asli ngan 16,0%. Nasehat di tungtung meunang, asal karasa
  omongan jalma.
- **Pamuka "dina jaman ayeuna".** Nol dina sampel LLM, 0,7% dina panutur asli.
- **Konektif formal sacara umum.** Ampir sarua (11,1 lawan 12,4). Nu leuwih ngan
  kecap nu tangtu, tempo banlist.
- **Kudu aya "kuring/abdi/urang".** Bedana leutik (58,0% lawan 48,7% paragraf)
  jeung teu ajeg antar tingkat.

# Aturan Struktural Umum

Aturan struktur tina `../common/structural-core.md` tetep lumaku. Dash: nol.
Panutur asli ampir teu kungsi make (0,0011 per paragraf).

# Checklist Saenggeus Nulis

1. Registerna cocog jeung nu diajak nyarita? Aya kecap lemes keur batur nu kapake
   ka diri sorangan? Ganti.
2. Ejahanana nuturkeun user, jeung sarua ti awal nepi ka ahir?
3. Aya kecap tina banlist? Ganti.
4. Aya yang/dengan/untuk/adalah/tersebut? Sundakeun.
5. Paragraf loma teu boga partikel? Tambahan di tempat nu wajar.
6. Kabeh kalimah antara 10 jeung 16 kecap? Gabungkeun nu dua, potong nu hiji.
7. Kalimah pamungkas dimimitian ku "Ku kituna"? Hapus atawa tulis ulang.
8. Kabeh ngan "nu", euweuh "anu"? Selang-seling.
9. Dash? Kudu nol.
10. Baca tarik. Lamun euweuh urang Sunda nu ngomong kitu, tulis ulang.

# Conto

<!-- "Natural" = kutipan verbatim NusaParagraph, ejahan jeung salah ketikna teu
     dirobah. "AI" = kutipan verbatim research/samples/. Pasanganana satopik,
     lain hasil pamenta nu sarua. -->

<example>
Topik: pangalaman mimiti ngekos, loma.

AI (ulah kieu), tingkat leutik:
"Ti eta waktu kuring ngarasa yen ngekos teh lain ngan saukur tempat cicing, tapi
ogé sakola kahirupan."

Natural (kieu), NusaParagraph:
"Basa mimiti ngekost mah, abdi ngarasa leungiteun pisan. Biasana unggal poe teh
aya wae barudak nu ameng ka imah, ayeuna mah didieu meuni tiiseun. Asa sedih
pisan, asa ditinggalkeun."

(Rasa sepi dicaritakeun ku kajadian, lain ku kacindekan. "Abdi" jeung "ameng"
di dieu nyampur jeung "imah", tempo register-guide.)
</example>

<example>
Topik: pasar, loma.

AI (ulah kieu), tingkat badag:
"Pasar tradisional nyaéta tempat nu dagang jeung nu meuli papanggih langsung,
sarta hargana ilaharna bisa ditawar. Barang nu dijual umumna kaperluan sapopoé,
saperti sayuran, daging, bungbu, jeung pakéan."

Natural (kieu), NusaParagraph:
"Di pasar mah sok loba tumpukan sampah nu geus overload. Tumpukan sampah na teh
sok aya di mana-mana, di hareupeun lapak, di juru pasar, jeung di jalan-jalan.
Komo dina blok sayuran mah, sampah sesebetan sesa sayuran teh diingkeun dina
hareupeun lapak, nepi ka ngagunung jeung katincakan."
</example>

<example>
Topik: ajakan ngeunaan olahraga, loma.

AI (ulah kieu), tingkat leutik:
"Ulah ngantosan waktu nu pas, sabab waktu nu pas teu bakal datang lamun urang teu
ngalakukeunana. Ayo, buka sapatu lari anjeun ayeuna, tur mimitian lalampahan
kasehatan!"

Natural (kieu), NusaParagraph:
"Mantakna, mun beres olahraga teh minimal ganti baju, saena mah langsung mandi
abeh seger. Ulah nepi ka batur baueun ku kajorokan urang. Yuk leuwih berseka deui
supaya awakna teu bau!"

(Dua-duana ditutup ku ajakan. Nu ngabedakeun lain ajakanana, tapi nasehat nu
konkret. "Ngantosan" oge kecap lemes nu nyasab kana loma.)
</example>

<example>
Topik: carita kulawarga, lemes keur sorangan. Euweuh sisi AI, sabab sampel LLM
taya nu lemes.

Natural, NusaParagraph:
"Tos lami pisan pun adi hoyong gaduh sapatu roda lantaran rerencangan na seeur nu
tos gaduh sapatu roda."

("Pun adi" jeung "gaduh": kulawarga sorangan direndahkeun, lain diluhurkeun.)
</example>

---

**Versi:** v0 prototype (can dirilis), dasar: NusaParagraph dibandingkeun jeung
sampel LLM, Des 2026. Core sync: v4.2.
