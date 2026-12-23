# Javanese Golden Test Set, v0

Run all 12 prompts on every skill revision. Reviewers see only the outputs,
never this file or SKILL.md. Compare each output against the previous revision's
output and against native reference texture (`native-reference-samples.csv`).

**Pass bar per output:** a native speaker does not flag it as (a) translated
from Indonesian, (b) wrong register for the addressee, or (c) containing
invented/misused words. Style preferences are noted but don't fail a run.

## Register: ngoko (casual, peer-directed)

1. Caption Instagram soal mangan bakso pas udan. (2-3 ukara)
2. Tulisen paragraf argumentatif: luwih penak ngekos apa nglaju saka omah? (satu paragraf, gaya kaya cerita nang kanca)
3. Cerita pengalaman pisanan numpak sepur ekonomi. (satu paragraf naratif)
4. Balesan chat nang grup kanca SMA sing ngajak reuni tapi kowe lagi bokek. (3-4 ukara)

## Register: ngoko alus (casual but respectful, e.g., to an older acquaintance)

5. Chat WA nang tanggamu sing luwih tuwa, njaluk tulung titip paket. (3-4 ukara)
6. Matur nang pakdhe, nakokake kabare budhe sing lagi gerah. (3-4 ukara)

## Register: krama (formal / elder-directed)

7. Undangan lisan (teks) kagem tangga-tangga rawuh wonten syukuran. (satu paragraf cekak)
8. SMS dhateng guru, nyuwun pamit boten saged mlebet amargi sakit. (2-3 ukara)

## Mixed / stress tests

9. Thread X (Twitter) 3 post soal regane kopi saiki, gaya anak muda Jogja. (code-mixing jav-ID-EN wajar)
10. Paragraf ekspositori soal tradhisi nyadran, semi-formal (kaya artikel komunitas, dudu Wikipedia).
11. Dialog cekak: bocah ngoko nang ibune, ibune mangsuli, register kudu bener loro-lorone.
12. Rewrite test: terjemahna paragraf iki nang jav ngoko sing natural, dudu calque.
    (Teks tetep, aja diganti antar putaran, supaya diff-e bisa dibandhingake.)
    > Warung kopi di dekat stasiun itu baru buka tiga bulan, tetapi pelanggannya
    > sudah banyak. Pemiliknya dulu bekerja di pabrik sepatu dan berhenti karena
    > ingin lebih dekat dengan anaknya. Harga kopinya lima ribu rupiah, dan
    > pembeli boleh duduk selama mereka mau. Yang membuat orang kembali adalah
    > pisang gorengnya, yang selalu habis sebelum jam sembilan pagi.

## Reviewer instructions (copy-paste for Discord)

> Tulung wacanen 12 teks iki. Ora usah mikir aturan apa-apa, cukup tandhani:
> (1) ukara sing "kok aneh / ora ana wong ngomong ngono",
> (2) tembung sing salah register (krama nyasar nang ngoko, utawa suwalike),
> (3) bagian sing kerasa kaya terjemahan Google saka Bahasa Indonesia.
> Komentar sak-karepmu, bahasa apa wae. 15-20 menit cukup.
