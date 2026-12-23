# Aturan Kosakata Sunda, v0 (PERLU REVIEW PENUTUR ASLI)

Dasarnya selisih NusaParagraph (6.528 paragraf tanpa é, 3.066 ber-é) dan 150 sampel
LLM, lihat `../research/RESEARCH.md`. Laju dihitung per 1000 kata. Kebanyakan isi
daftar ini bahasa Sunda yang benar, hanya terlalu sering atau salah tempat. Obatnya
mengganti, bukan selalu menghapus.

## Terlalu sering di LLM

| Kebiasaan LLM | Penutur asli tanpa é | Penutur asli ber-é | LLM | Ganti dengan |
|---|---|---|---|---|
| sarta | 0,89 | 3,24 | 5,81 (besar 2,95, menengah 6,11, kecil 8,33) | jeung, atau pecah kalimatnya |
| ku kituna | 3,7% paragraf | 8,3% paragraf | 14,7% paragraf (besar dan menengah 6%, kecil 32%) | jadi, mantak, matak, atau tanpa penghubung |
| nu untuk semua relatif | nu 23,17 dan anu 17,71 | nu 7,33 dan anu 28,76 | nu 42,86 dan anu 0,08 | selingi "anu"; 35,7% paragraf tanpa é dan 49,7% ber-é memakai keduanya |
| unggal | 1,20 | 1,26 | 3,85 | biasana, sok, atau hapus |
| ngariung, silih | 0,02 dan 0,20 | 0,03 dan 0,21 | 1,02 dan 1,18 | hanya kalau memang itu kejadiannya |
| handphone | 0,07 | 0,06 | 2,04 | hape (0,50 tanpa é, nol di LLM) atau hp |

- "sarta" di tingkat besar tidak berlebih kalau pembandingnya paragraf ber-é.
- **sanggeus**: catatan untuk ejaan tanpa é saja (penutur asli 0,23, LLM 1,65). Di
  sana pakai "geus kitu", "beres", atau "saenggeus". Di paragraf ber-é lajunya 1,35,
  jadi biarkan.
- "unggal", "ngariung", "silih", dan "handphone" bisa ikut naik karena topik sampel.
  Perlu reviewer.

## Kurang di LLM

Pakai kalau cocok, jangan ditabur. Kelompoknya dibagi menurut laju LLM terhadap
paragraf tanpa é.

| Kata | Penutur asli tanpa é | Penutur asli ber-é | LLM |
|---|---|---|---|
| **Berkurang** | | | |
| oge | 9,14 | 6,24 | 5,18 |
| mah | 7,82 | 1,98 | 2,35 |
| teh | 13,09 | 2,82 | 3,22 |
| pas (waktu) | 4,17 | 0,55 | 0,71 |
| mun | 5,00 | 0,75 | 0,86 |
| **Nyaris hilang** (di bawah 15%) | | | |
| ge | 2,29 | 0,10 | 0,31 |
| pisan | 6,08 | 2,84 | 0,55 |
| jang | 4,29 | 0,34 | 0,16 |
| komo | 1,59 | 0,31 | 0,16 |
| da | 1,21 | 0,23 | 0,08 |
| tah | 1,00 | 0,19 | 0 |
| hungkul | 0,87 | 0,08 | 0,08 |
| soalna | 0,37 | 0,05 | 0 |

Kebanyakan selisih ini hanya berlaku untuk ejaan tanpa é. Yang tetap besar di kedua
kelompok adalah "pisan": 41,8% paragraf tanpa é, 26,5% ber-é, dan 4,7% paragraf LLM.

## Kosakata khas tingkat kecil

Pola ini hanya muncul di tingkat kecil. Tingkat besar dan menengah bersih.

- **ngagaduhan untuk benda.** "Pasar ... ngagaduhan los-los", "layar ngagaduhan
  warna": 26% paragraf, penutur asli 1,4% (ber-é 6,3%). Masalahnya dua: katanya
  lemes di teks loma (lihat register-guide), dan dipakai untuk benda. Di loma pakai
  "boga" atau "aya".
- **Kata isi Indonesia yang ada padanan umumnya.** "kecil" (17 kali di 50
  paragraf, 11 kali di 6.528 paragraf penutur asli) menjadi "leutik". "makanan"
  (13 kali di sampel, 76 di korpus) menjadi "dahareun" (591) atau "kadaharan" (327).
- **"Ayo" sebagai pembuka ajakan.** Tujuh kali di sampel, nol di paragraf tanpa é.
  Pakai "hayu" (132) atau "yuk" (251).
- **Kata yang meragukan.** Tiga bentuk ini nol di kedua kelompok korpus, padahal
  berulang di sampel. Perlu reviewer, dua pertanyaan terpisah: apakah katanya ada, dan
  apakah pemakaiannya benar?
  - "ngagebrus" untuk bau dan hujan: "ku bau daun salam jeung santan nu ngagebrus".
  - "ngagerendeng" untuk suara burung dan hujan: "sora manuk nu ngagerendeng di
    kebon". Setahu kami artinya menggerutu (pengetahuan umum, bukan dari korpus).
  - "ngagilap" untuk kilau: "pasir nu bodas ngagilap katimpa cahaya panonpoé".

## Pemurnian berlebihan

Tingkat besar dan menengah memakai "basisir" 18 kali dan "pantai" 3 kali. Penutur asli
tanpa é kebalikannya: "pantai" 110, "basisir" 25 (ber-é 60 dan 45). Pakai "pantai".

## Kata fungsi Indonesia

yang, dengan, untuk, adalah, tersebut, merupakan, karena, sangat, tetapi, namun:
jangan. Laju penutur asli 0,1 dan LLM juga 0,1, jadi ini pagar, bukan penyakit yang
terlihat di sampel. Kata isi Indonesia dan Inggris boleh, kecuali kalau kata Sunda
sehari-harinya jauh lebih umum (kecil jadi leutik, makanan jadi dahareun).

Padanan yang dipakai penerjemah di NusaWrites (9.449 pasang kalimat): yang jadi nu
atau anu, untuk jadi jang, pikeun, atau kangge, juga jadi oge, sangat jadi pisan,
sudah jadi geus atau tos, tersebut jadi eta.

## Yang jangan dilarang

- **nyaeta** (penutur asli 5,18, LLM 2,35) dan **mangrupa / mangrupakeun /
  mangrupikeun** (total 1,89, LLM 1,33). Penutur asli lebih sering memakainya.
- **lantaran, sabab, kusabab.** Semuanya biasa di penutur asli.
- **"-na" terpisah** ("tumpukan sampah na"): 31,3% paragraf penutur asli. Jangan
  dikoreksi di tulisan user, tetapi tidak perlu ditiru.

## Tanda baca

Titik dua dan titik koma nyaris nol di korpus tanpa é. Hindari di luar daftar.
