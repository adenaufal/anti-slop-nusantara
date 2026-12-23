# Aturan Kosakata Minangkabau, v0 (PERLU REVIEW PENUTUR ASLI)

Angka penutur dari NusaParagraph (969.686 kata). Angka LLM ditulis berurutan
**besar / menengah / kecil** (4.771, 3.204, 4.450 kata), jumlah mentah kecuali
disebut lain. Metode ada di `RESEARCH.md` (folder `research/`, hanya di repo,
tidak ikut di paket .skill). Frekuensi menunjukkan kebiasaan, bukan benar atau
salah.

## 1. Kebocoran kata Indonesia

Masalah tingkat kecil. Ganti kalau muncul di teks Minang.

| Indonesia | Minang | Penutur (ID : Min) | LLM memakai bentuk ID |
|---|---|---|---|
| dengan | jo | 3.421 : 9.445 | 0 / 3 / 73 |
| untuk | untuak | 168 : 12.422 | 0 / 0 / 40 |
| dapat | dapek, bisa | 9 : 3.444 (dapek) | 0 / 0 / 58 |
| juga | juo, lo, pulo | 68 : 3.274 (juo) | 0 / 0 / 33 |
| tidak | ndak, indak | 40 : 14.373 (keduanya) | 0 / 0 / 23 |
| karena | karano, kareno, dek | 462 : 6.643 (karano + kareno) | 0 / 0 / 13 |
| lebih | labiah | 170 : 2.927 | 0 / 0 / 20 |
| adalah | adolah | 182 : 5.291 | 0 / 0 / 11 |

**Catatan:** *dengan* 3.421 kali di tulisan penutur, jadi satu *dengan* bukan
bukti salah. Yang jadi tanda adalah banyak bentuk Indonesia dalam satu paragraf.

**yang vs nan.** *nan* 32.778, *yang* 9.103, dan 35% paragraf penutur memuat
*yang*. LLM: 0 / 0 / 118. Aturan: tulis *nan*, tetapi jangan mengoreksi *yang*
milik user. Nol *yang* juga bukan bukti tulisan asli.

## 2. Ejaan dan imbuhan

| Pola | Penutur | Aturan |
|---|---|---|
| -nyo vs -nya | 43.720 vs 317 | selalu -nyo. LLM kecil: 13 vs 75 |
| ma- vs me- (di depan m, n, l) | 57.667 vs 4.924 | utamakan ma-. LLM kecil: 96 vs 329 |
| -kan vs -an | lihat di bawah | dua-duanya sah |

**-kan ke -an tidak mutlak.** Ada sekitar 22 ribu kata berakhiran *-kan* di
korpus (22.020, kata lebih dari 5 huruf, termasuk kata dasar seperti *bahkan*
dan *tindakan*). Kata kerja yang sama muncul dalam dua bentuk:

| -kan | -an |
|---|---|
| dilakukan 760 | dilakuan 584 |
| malakukan 605 | malakuan 524 |
| manggunokan 214 | manggunoan 528 |
| digunokan 137 | digunoan 332 |
| marasokan 121 | marasoan 224 |
| mangatokan 80 | mangatoan 17 |

Aturan: pilih salah satu bentuk per kata dan pakai konsisten dalam satu teks.
Jangan mengganti massal.

**Akhiran dipisah.** Penutur kadang menulis *kecek an* atau *kulik nyo*. *An*
berdiri sendiri 4.813 kali, *nyo* 4.789 kali. Jangan "betulkan" di teks user.
Untuk teks baru, tulis serangkai (pilihan kerapian, **perlu reviewer**).

## 3. Kata sehari-hari yang hilang di LLM

Kegagalan utama tingkat besar dan menengah. Laju per 1000 kata:

| Kata | Penutur | Besar | Menengah | Kecil | Fungsi |
|---|---|---|---|---|---|
| ko | 10,41 | 2,1 | 2,8 | 0,2 | "ini" |
| ndak | 5,75 | 0 | 0 | 0 | "tidak", pasangan *indak* (9,07) |
| bana | 4,29 | 0,8 | 0,9 | 0 | "sekali, benar-benar" |
| se | 3,86 | 2,1 | 0 | 0 | "saja" |
| lah | 2,85 | 0 | 0 | 0,2 | "sudah", juga penegas |
| nio | 2,75 | 0 | 0 | 0 | "mau" |
| lo | 1,73 | 0 | 0 | 0 | "juga, pula" |

Pengecualian yang jujur: *se* masih dipakai tingkat besar, hanya lebih jarang.

Aturan: di teks santai, pakai kata ini di tempat artinya memang diperlukan.
Terjemahan di korpus memberi petunjuk: "mau" menjadi *nio* (95%), "saja" menjadi
*se* (75%), "belum" menjadi *alun* (99%), "sekali" menjadi *bana* (52%). Untuk
*indak* dan *ndak*, pilih satu per teks; hanya 511 paragraf memuat keduanya.

**ndak ... do.** *Do* muncul 556 kali, dan 507 dari 544 kalimat yang memuatnya
juga punya kata ingkar. LLM: nol. Jangan pakai *do* di kalimat positif. Kapan
persisnya *do* wajar: **perlu reviewer**.

## 4. Kata pilihan LLM yang jarang di penutur

| LLM | Penutur lebih sering | Penutur | LLM |
|---|---|---|---|
| sudah tu ("setelah itu") | siap tu, abis tu | 59 vs 392 (siap tu), 160 (abih/abis tu) | 11 / 1 / 0, siap tu nol |
| sabalun | sabalum | 44 vs 580 | 14 / 14 / 3, sabalum nol |
| sasudah | satalah | 233 vs 568 | 5 / 7 / 0, satalah nol |
| tiok | satiok | 187 vs 1.075 | 26 / 2 / 2, satiok 0 / 9 / 0 |
| sering | acok | 50 vs 1.109 | 0 / 3 / 13, acok 9 / 2 / 0 |

*Sabalun* dan *tiok* tetap bentuk yang dipakai sebagian penutur. Apakah ini soal
daerah: **perlu reviewer**. Jangan mengoreksinya di teks user.

Penyambung santai yang nol di semua sampel LLM: *apolai* (851, termasuk ejaan
*apo lai*), *siap tu*, *soalnyo* (356), *padohal* (484).

**jo berlebihan.** Per 1000 kata: besar 24,7, menengah 23,7, kecil 1,8, penutur
9,7. Hitungan ini mencakup *jo* untuk "dan" maupun "dengan". *Dan* tetap wajar
(penutur 16,9; besar 10,7; menengah 13,1). Jangan mengganti semua *dan* dengan
*jo*.

## 5. Yang sengaja tidak dilarang

- **adolah, sahinggo, salain, namun, sacaro, tasabuik, marupokan.** Konektif dan
  kata formal muncul 22,8 per 1000 kata di tulisan penutur, lebih sering daripada
  LLM besar (3,4) dan menengah (9,1). Larangan versi Jawa tidak berlaku.
- **akan.** 3.375 kali di korpus, berdampingan dengan *ka*.
- **salah satu.** 20% paragraf penutur memuat *salah satu* atau *salah ciek*.

## 6. Calque Indonesia

- "indak hanyo X, tapi juo Y": lemah. Pola "bukan hanya ... tapi" ada di 194
  dari 8.604 paragraf penutur (2%) dan 5 dari 50 paragraf tingkat kecil, nol di
  tingkat lain. Tulis dua halnya langsung kalau tidak perlu kontras.
