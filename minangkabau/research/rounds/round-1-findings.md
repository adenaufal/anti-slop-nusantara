# Putaran 1, temuan

**Status: menunggu reviewer penutur asli.** Belum ada satu pun temuan manusia di sini.

## Temuan reviewer

| # prompt | temuan | kategori | keputusan |
|---|---|---|---|

Kategori: CORRECTNESS, STYLE, DISPUTED (lihat `ITERATION.md`, langkah 4).

## Self-screen mesin (langkah 2)

`tools/screen.py`: 12 blok, nol gagal. Catatan sebelum paket dikirim:

- **Partikel kebanyakan?** Laju terpandu di atas penutur asli, dan tidak ada paragraf
  tanpa partikel (penutur asli 27%). Tanyakan ke reviewer apakah lah/se/lo/ko terasa
  ditabur. Kalau ya, longgarkan Langkah 3 dan checklist 5 di SKILL.md.

## Apakah skill mengubah keluaran?

20 topik yang sama, tingkat model yang sama, dengan dan tanpa skill
(`samples/llm-guided-besar.txt` lawan butir yang sama di `llm-default-besar.txt`):

| Metrik | Penutur asli | Tanpa skill | Dengan skill |
|---|---|---|---|
| SD panjang kalimat dalam paragraf, median | 5,3 | 2,8 | 4,8 |
| Kalimat 25+ kata (%) | 8,8 | 0,0 | 7,6 |
| Partikel wacana per 1000 | 22,6 | 8,8 | 36,4 |
| Paragraf tanpa partikel (%) | 27,0 | 40,0 | 0,0 |
| Konektif formal per 1000 | 22,8 | 5,2 | 8,8 |

Angka ini hanya menunjukkan bentuk teksnya mendekat atau menjauh. Benar tidaknya
bahasanya tetap urusan reviewer.
