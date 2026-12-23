# Putaran 1, temuan

**Status: menunggu reviewer penutur asli.** Belum ada satu pun temuan manusia di sini.

## Temuan reviewer

| # prompt | temuan | kategori | keputusan |
|---|---|---|---|

Kategori: CORRECTNESS, STYLE, DISPUTED (lihat `ITERATION.md`, langkah 4).

## Self-screen mesin (langkah 2)

`tools/screen.py`: 12 blok, nol gagal. Catatan sebelum paket dikirim:

- **Partikel kebanyakan?** Laju terpandu jauh di atas penutur asli (tabel di bawah).
  Tanyakan ke reviewer apakah teh/mah/da terasa ditabur. Kalau ya, longgarkan
  Lengkah 3 dan checklist 5 di SKILL.md.

## Apakah skill mengubah keluaran?

20 topik yang sama, tingkat model yang sama, dengan dan tanpa skill
(`samples/llm-guided-besar.txt` lawan butir yang sama di `llm-default-besar.txt`):

| Metrik | Penutur asli | Tanpa skill | Dengan skill |
|---|---|---|---|
| SD panjang kalimat dalam paragraf, median | 5,0 | 2,6 | 6,8 |
| Kalimat 25+ kata (%) | 9,2 | 0,0 | 11,8 |
| Partikel wacana per 1000 | 41,7 | 16,0 | 67,9 |
| Paragraf tanpa partikel (%) | 7,9 | 30,0 | 0,0 |
| Konektif formal per 1000 | 11,1 | 7,4 | 2,3 |

Angka ini hanya menunjukkan bentuk teksnya mendekat atau menjauh. Benar tidaknya
bahasanya tetap urusan reviewer.
