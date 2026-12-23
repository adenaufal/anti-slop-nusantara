# Putaran 1, temuan

**Status: menunggu reviewer penutur asli.** Belum ada satu pun temuan manusia di sini.

## Temuan reviewer

| # prompt | temuan | kategori | keputusan |
|---|---|---|---|

Kategori: CORRECTNESS, STYLE, DISPUTED (lihat `ITERATION.md`, langkah 4).

## Self-screen mesin (langkah 2)

`tools/screen.py`: 12 blok, nol gagal. Catatan sebelum paket dikirim:

- Prompt 12 dijalankan dalam konteks terpisah. Run pertama gagal karena teks sumbernya
  terpotong saat prompt disiapkan, bukan karena skill.
- Prompt 12 keluar dalam gaya arek (nang, ambek, wes), prompt lain gaya tengahan.
  Tanyakan ke reviewer apakah tiap teks konsisten di dalam dirinya sendiri.
- **Partikel kebanyakan?** Keluaran terpandu bergaya tengahan dengan 22,9 partikel per
  1000 kata, sedangkan penulis tengahan di korpus 8,5. Tanyakan ke reviewer apakah
  yo/wae/kok terasa ditabur. Kalau ya, longgarkan butir partikel di Langkah 3.

## Apakah skill mengubah keluaran?

20 topik yang sama, tingkat model yang sama, dengan dan tanpa skill
(`samples/llm-guided-besar.txt` lawan butir yang sama di `llm-default-besar.txt`):

| Metrik | Penutur asli | Tanpa skill | Dengan skill |
|---|---|---|---|
| SD panjang kalimat dalam paragraf, median | 5,0 | 2,6 | 6,8 |
| Kalimat 25+ kata (%) | 8,1 | 0,0 | 7,4 |
| Partikel wacana per 1000 | 20,6 | 5,4 | 22,9 |
| Paragraf tanpa partikel (%) | 31,4 | 60,0 | 20,0 |
| Konektif formal per 1000 | 5,9 | 11,9 | 0,9 |

Angka ini hanya menunjukkan bentuk teksnya mendekat atau menjauh. Benar tidaknya
bahasanya tetap urusan reviewer.
