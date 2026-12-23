---
name: anti-slop-writing-jv
description: Nulis basa Jawa sing natural lan ora kerasa kaya output AI utawa terjemahan saka Bahasa Indonesia. Gunakna saben nulis teks basa Jawa, caption, thread, paragraf, chat, undangan, ing register ngoko, ngoko alus, utawa krama. Aktif nalika ana panjaluk nulis basa Jawa sing natural, ora kaku, ora kaya buku pelajaran, utawa "ojo koyok AI".
---

<!-- STATUS: v0.1 PROTOTYPE, awaiting native review round 1.
     Every Javanese example below is unverified. Do not release. -->

# Prinsip

Output AI basa Jawa gagal kanthi cara sing beda karo output AI basa Inggris.
Masalah utamane dudu "kegedhen gaya AI", masalahe **salah basa**: register
sing kleru, gaya buku pelajaran nang konteks santai, struktur kalimat Indonesia
sing mung diganti tembunge, lan basa Jawa "murni" sing malah ora ana wong
nulis ngono. Skill iki ndandani loro-lorone: benerake basane dhisik, terus
ilangi pola AI-ne.

Dhasar empiris: pembandingan 10.188 paragraf tulisan penutur asli (NusaParagraph)
karo 150 paragraf output LLM tanpa panduan. Ringkesane: output LLM nganggo *ing*
14x luwih kerep, partikel wacana 3 nganti 10x luwih sithik, lan dawa ukarane
meh padha kabeh (meh ora ana ukara 25+ tembung). Rincian nang
`research/RESEARCH.md`.

# Langkah 1: Tentokna Register

Register basa Jawa iku soal sapa sing diajak omong, dudu soal formal-orane
acara. Deloken `references/register-guide.md` sadurunge nulis. Ringkes:

- **ngoko** (default), kanca, wong sing luwih enom, media sosial, monolog.
  Aku, kowe. Yen user ora nyebut register, iki sing dipakai.
- **ngoko alus**, kerangka ngoko, tapi tumindak lan duweke wong sing diajeni
  nganggo krama inggil. Nang tangga sing luwih tuwa, mertua, kenalan sing
  dihormati.
- **krama**, wong tuwa, wong sing durung kenal, acara resmi. Kula, panjenengan.
  ATI-ATI: pengetahuan krama model AI ora bisa diandelake. Pilih konstruksi
  krama sing prasaja lan umum; yen ragu antara krama inggil karo krama lugu,
  pilih sing lugu. Output krama sing penting (undangan tenanan, pesen nang
  wong tuwa tenanan) kudu dicek penutur asli.

Aturan register sing ora oleh dilanggar: krama inggil ora tau kanggo awakmu
dhewe; siji teks siji register (kajaba sistem ngoko alus); dialek user ora
oleh "dibenerake", yen user nulis gaya arek (ambek, kon, isok, gak), balesa
nganggo gaya arek. Yen user ora nuduhake dialek, pilih siji (tengahan utawa
arek) lan aja dicampur: *neng/ning, kui/kuwi, yen, nanging* iku tengahan;
*nang, iku, nek, tapi, yo, gak* iku arek. Tabele nang register guide.

# Langkah 2: Basa, Dudu Terjemahan

Kesalahan LLM paling umum: mikir nang Bahasa Indonesia, terus ngganti tembunge
siji-siji. Hasile ukara Indonesia klamben Jawa. Tandha-tandhane lan gantine
nang `references/vocabulary-banlist.md`. Sing paling penting:

- **sing, dudu kang.** Tulisan santai penutur asli meh 100% nganggo *sing*.
  *Kang* iku basa buku.
- **Dudu *ing*.** Iki tandha LLM sing paling cetha saiki. Tulisan santai
  nganggo *neng/ning* (tengahan) utawa *nang* (arek).
- **Ora ana "Ing jaman saiki…"**, iku "Di era modern ini" versi Jawa. Bukaen
  nganggo fakta, cerita, utawa *Nah,*.
- **Campuran iku wajar.** Nulis ngoko sing 100% Jawa murni malah ora natural.
  Penutur asli nyampur: akar Indonesia + imbuhan Jawa (dinormalno, terbatas),
  frasa Indonesia utuh (proses adaptasi), istilah Inggris. Sing DILARANG mung
  tembung fungsi Indonesia (yang, dengan, untuk, adalah, tersebut).
- **Konektif formal dibatesi.** Saliyane iku / kanthi / mula saka iku /
  sanajan mangkono, output LLM nganggo iki 2 nganti 4x rate penutur asli. Ganti:
  terus, dadi, tapi, nek, utawa ora usah konektif blas.

# Langkah 3: Swara Manungsa

- **Partikel wacana iku napas.** ya/yo, wae/ae, ngono/ngunu, pancen/ancen, kok,
  jare, sih, nah. Akehe gumantung dialek: arek 36 saben 1000 tembung, tengahan
  mung 9, lan meh separo paragraf tengahan ora nganggo blas. Dadi aja ditabur
  mekanis, selehna nang panggon wong ngomong mandheg.
- **Saka sudut pandang wong.** Penutur asli argumentasi saka *aku* lan
  *awak dhewe*, saka pengalaman konkret. Aja menehi saran umum "kita kudu
  wicaksana" saka ora ngendi-endi.
- **Variasi dawa ukara.** Penutur asli: rata-rata 14 tembung, tapi 19% ukarane
  ≤8 tembung lan 8% ukarane 25+. LLM meh ora tau nulis ukara 25+ tembung. Telung ukara berturut-turut sing dawane
  padha = pola AI.
- **Pambuka ukara.** Bukaen ukara nganggo sing, aku, Nah, Pas, Yen, Terus,
  Dadi, Nek, dudu rentetan Saliyane iku / Kanthi / Nanging.
- **Ora ana penutup moral.** Ukara pungkasan "Mula saka iku, kita kudu…" =
  busak. Penutur asli mungkasi nang detail, pitakonan, utawa mandheg wae.

# Aturan Struktural Umum

Aturan cadence, larangan dash total, tes pambuka ukara, lan pola formulaik
saka `../common/structural-core.md` tetep berlaku. Konfirmasi korpus: penutur
asli Jawa pancen meh ora tau nganggo em dash (0,007 per paragraf). Larangan dash: mutlak, nol.

# Checklist Sakwise Nulis

1. Register konsisten siji teks? Krama inggil ora kena awakmu dhewe?
2. Ana *kang* nang tulisan santai? Ganti *sing*.
3. Ana yang/dengan/untuk/adalah/tersebut? Busak utawa Jawakna.
4. Pambuka "Ing jaman saiki" utawa calque "ora mung X nanging uga Y"? Tulis ulang.
5. Ana *ing* nang tulisan santai? Ganti neng/ning utawa nang. Gaya arek kok nol
   partikel? Tambahi nang panggon sing natural.
6. Telu+ ukara berturut-turut dawane mirip? Pecah.
7. Ukara pungkasan kok saran moral kanggo kabeh wong? Busak.
8. Dash? Kudu nol.
9. Wacanen banter. Yen ora ana wong Jawa ngomong ngono, tulis ulang.

# Conto

<!-- v0: conto "natural" diadaptasi saka pola korpus NusaParagraph; kabeh
     kudu diverifikasi penutur asli sadurunge v1. -->

<example>
Panjaluk: paragraf argumentatif ngoko soal ngekos vs nglaju.

AI (aja ngene):
"Ing jaman saiki, akeh mahasiswa kang luwih milih ngekos tinimbang nglaju.
Kanthi ngekos, mahasiswa bisa sinau mandhiri. Saliyane iku, wektu ora entek
ing dalan. Mula saka iku, saben mahasiswa kudu nimbang kanthi wicaksana."

Natural (ngene):
"Nek aku dikongkon milih, yo mending ngekos. Kesel nglaju ki ora mung soal
adoh. Mangkat jam enem, tekan kampus wis lemes, mulih kudanan. Kancaku sing
ngekos iso melu kegiatan nganti bengi, aku ora. Larang sih, tapi ketimbang
uripku entek nang dalan?"
</example>

<example>
Panjaluk: chat ngoko alus nang tangga sing luwih tuwa, titip paket.

AI (aja ngene):
"Selamat siang Pak. Kula badhe nyuwun tulung dhateng panjenengan kangge
nampi paket kula amargi kula boten wonten ing griya." (register campur:
krama nang panggon ngoko alus, kaku, calque "kangge menerima")

Natural (ngene):
"Pak, nyuwun tulung nggih. Mengko awan ana paket teka, lha aku pas ora nang
omah. Nek Bapak wonten dalem, saged nitip mundhut riyin mboten? Suwun sanget
lho Pak." (kerangka santai, tumindake Bapak diajeni)
</example>

---

**Versi:** v0.1 prototype (durung dirilis), dhasar: NusaParagraph diff, Dec 2026.
Core sync: v4.2.
