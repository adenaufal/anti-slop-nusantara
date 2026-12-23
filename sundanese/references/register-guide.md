# Panduan Register Sunda, v0 (PERLU REVIEW PENUTUR ASLI)

<!-- Angka di berkas ini hitungan pada 6.528 paragraf NusaParagraph tanpa é,
     kecuali disebut lain. Pembagian kosakata lemes berasal dari pengetahuan
     umum undak-usuk, bukan dari korpus. Semua tabel perlu reviewer. -->

Register Sunda (undak-usuk) menandai hubungan dengan lawan bicara dan dengan
orang yang dibicarakan. Salah register lebih parah daripada pola AI mana pun,
karena bisa terbaca tidak sopan.

## Dua tingkat kerja

**loma**, default. Teman sebaya, orang yang lebih muda, media sosial, cerita
sehari-hari. Kalau user tidak menyebut register, pakai ini.

**lemes**, untuk orang yang lebih tua, guru, orang yang belum dikenal, dan acara
resmi. Lemes punya dua arah, dan arahnya ditentukan oleh siapa pelakunya:

- **lemes keur batur**: tindakan dan milik orang yang dihormati.
- **lemes keur sorangan**: tindakan dan milik diri sendiri atau keluarga sendiri,
  dengan nada merendah.

Aturan keras: jangan memakai lemes keur batur untuk diri sendiri. "Abdi tuang"
meninggikan diri. Pilihannya "abdi neda".

## Kosakata dua arah

Angka dalam kurung adalah jumlah kemunculan kata itu di korpus. Banyak yang
sangat jarang, jadi korpus tidak bisa membuktikan tabel ini.

| Arti | loma | lemes keur sorangan | lemes keur batur |
|---|---|---|---|
| makan | dahar (377) | neda (1) | tuang (53) |
| pergi | indit (328) | mios (2) | angkat (172) |
| pulang | balik (646) | uih (124), wangsul (1) | mulih (21) |
| datang | datang (497) | dongkap (18) | sumping (11) |
| tidur | sare (195) | mondok (83) | kulem (1), bobo (77) |
| punya | boga (1.224) | gaduh (946) | kagungan (3) |
| rumah | imah (1.630) | rorompok (0) | bumi (472) |
| sakit | gering (109) | udur (5) | teu damang ("damang" 20) |

Catatan untuk reviewer:

- "gaduh" dipakai di korpus untuk diri sendiri maupun orang lain ("abdi gaduh"
  61, "anjeunna gaduh" 14). Apakah "kagungan" masih hidup di percakapan?
- "mondok" juga berarti menginap, jadi hitungannya tidak murni.
- "bobo" sering terdengar sebagai bahasa untuk anak. Letaknya di tabel ini
  meragukan.
- "rorompok" tidak muncul sama sekali, sedangkan "bumi abdi" muncul 18 kali.

Untuk keluarga sendiri di depan orang lain, penutur asli memakai "pun": "pun bapa"
(27), "pun biang" (16), "pun adi" (9).

## Kata tugas

| loma | lemes |
|---|---|
| jeung | sareng |
| bisa | tiasa |
| geus | tos |
| jadi | janten |
| loba | seueur, seeur |
| kudu | kedah |
| lamun, mun | upami |
| atawa | atanapi |
| pikeun, jang | kanggo, kangge |

## Kata ganti

- **kuring**: kata ganti yang paling sering muncul di sampel LLM (118 kali, lawan
  "urang" 95), tersebar di 27,3% paragraf ("urang" 34,7%). Di paragraf penutur asli
  tanpa é hanya 5,7%, tetapi di paragraf ber-é 33,9%. Tidak salah, hanya bukan
  satu-satunya pilihan.
- **urang**: 44,3% paragraf penutur asli. Bisa berarti "kita" atau "saya".
- **abdi**: 16,3% paragraf penutur asli, nol di 150 sampel LLM. Kata lemes, tetapi
  di korpus juga dipakai di cerita santai (lihat bagian campuran).
- Orang kedua: "anjeun" (717) jauh lebih sering daripada "maneh" (172). "Maneh"
  terasa akrab dan bisa kasar untuk orang yang salah. Perlu reviewer.

## Mencampur lemes dan loma

Jangan perlakukan campuran sebagai kesalahan otomatis. Penutur asli sering
mencampur: 26,5% paragraf memuat kedua anggota dari sedikitnya satu pasangan
(misalnya "tiasa" dan "bisa", atau "sareng" dan "jeung"). Di paragraf ber-é
angkanya 72,7%. Sampel LLM hanya 1,3%.

Itu bukan berarti LLM bersih. Tingkat kecil menyelipkan kata lemes ke teks loma
tanpa memakai pasangan lomanya: 34,0% paragrafnya memuat sedikitnya satu kata lemes
dan satu kata loma dari daftar pasangan (besar 0%, menengah 6,0%, penutur asli
46,1%). Hampir semuanya "ngagaduhan" (26% paragraf), sisanya "jalmi", "ngantosan",
"mendakan", dan "sareng". Di tingkat menengah ada "kedah" dan "parios".

Yang dilakukan skill ini untuk sementara:

- Menulis dari nol: pegang satu register per lawan bicara, karena itu pilihan
  yang aman.
- Menyunting tulisan user: biarkan campurannya, jangan diseragamkan kecuali
  diminta.
- Untuk orang yang dihormati, jangan biarkan kata loma menempel pada tindakan
  orang itu.

**Pertanyaan terbuka untuk reviewer:**

1. Apakah "abdi" dengan kerangka loma ("abdi ... geus ... jeung ...") terasa
   wajar, atau tanda penulis kurang menguasai lemes?
2. "abdi angkat" muncul 20 kali dan "abdi bobo" 8 kali di korpus, sedangkan "abdi
   mios" nol. Menurut aturan undak-usuk keduanya meninggikan diri. Apakah penutur
   sekarang masih merasakannya begitu?
3. Kapan campuran mulai terasa salah, dan apakah batasnya beda antar daerah atau
   umur?

## Kejujuran soal lemes

Sampel LLM pada dasarnya loma, dengan kata lemes yang terselip, jadi mutu lemes
buatan LLM **belum diukur**. Anggap berisiko: pakai konstruksi pendek dan umum,
jangan menebak kata yang langka, dan kalau teksnya sungguhan (undangan, pesan ke
guru), minta user memeriksakannya ke penutur asli.

## Ejaan é

Ikuti ejaan user. 68% paragraf korpus tidak memakai huruf é sama sekali. Sampel
LLM memakainya di 141 dari 150 paragraf. Tidak ada yang salah dari keduanya, jadi
jangan mengoreksi user ke arah mana pun.

- Tanpa petunjuk dari user, tulisan santai memakai ejaan tanpa é.
- Untuk teks resmi atau terbitan, ejaan ber-é mungkin lebih diharapkan. Tidak ada
  datanya di sini, perlu reviewer.
- Satu teks satu ejaan. Tingkat kecil mencampur ("eta" 13 kali dan "éta" sekali,
  tetapi "ogé" 24 kali dan "oge" nol).
- Digraf "eu" bukan bagian dari pilihan ini dan tetap ditulis ("teu", "geus").
  Pengecualian yang umum: di paragraf tanpa é, "seeur" (804) malah lebih sering
  daripada "seueur" (503). Di paragraf ber-é hampir selalu "seueur" (500 lawan 3).
  Jangan dikoreksi di tulisan user.

## Dialek

Kalau user menulis dengan bentuk daerahnya, balas dengan bentuk yang sama. Korpus
tidak memberi label daerah, jadi skill ini belum punya data per dialek.
