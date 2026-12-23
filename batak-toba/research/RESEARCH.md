# Riset Batak, v0

**Status: riset, belum ada prototipe.** Dua tugas dari `ITERATION.md`: verifikasi
varietas korpus (selesai) dan probe kemampuan model (sampel siap, menunggu
penilaian penutur asli).

## 1. Varietas korpus: campuran Toba dan Mandailing

Appendix J paper NusaWrites (Cahyawijaya et al., 2023) menyebut annotator `btk`
berasal dari Batak Toba **dan** Batak Mandailing. Datanya tidak memberi label
per paragraf, jadi kami memisahkannya lewat kata yang khas satu varietas
(daftarnya di `tools/lang.json`):

| Kelompok | Paragraf |
|---|---|
| Toba | 2.431 |
| Mandailing | 1.676 |
| Tidak tentu | 729 |
| Campur | 52 |

Hanya 1% yang memuat penanda keduanya dalam jumlah berimbang, jadi pemisahannya
bersih. Kelompok "tidak tentu" tidak dipakai di baseline mana pun.

Bedanya terlalu besar untuk digabung:

| Per 1000 kata | Toba | Mandailing |
|---|---|---|
| Partikel gramatikal do / ma / pe | 52,7 | 21,7 |
| Partikel wacana (muse, dope, hian, ...) | 13,5 | 0,8 |
| Kata fungsi Indonesia | 0,2 | 8,4 |

`native-baseline.json` sekarang berisi **Toba saja**, sesuai nama foldernya.
Mandailing ada di `native-baseline-mandailing.json`. Partikel wacana Mandailing
yang rendah sebagian karena daftarnya disusun dari kata Toba.

Angka lama "96 partikel per 1000 kata" ditarik. Daftarnya menghitung *tu*
(preposisi "ke"), *i*, *on*, dan *songon* sebagai partikel, dan mencampur dua
bahasa.

## 2. Probe kemampuan model

Tiga tingkat dari satu keluarga model diminta menulis 5 paragraf Batak Toba tanpa
panduan. Teksnya di `samples/probe-toba-*.txt`.

| Metrik | Toba asli | Besar | Menengah | Kecil |
|---|---|---|---|---|
| Partikel do / ma / pe per 1000 | 52,7 | 63,9 | 67,6 | 22,1 |
| SD panjang kalimat dalam paragraf, median | 5,5 | 2,9 | 2,8 | 2,3 |

Yang bisa dibaca dari angka: tingkat kecil kekurangan partikel wajib dan banyak
memakai kata Indonesia utuh (*bulan pertama*, *masak sendiri*, *bahwa*). Tingkat
besar dan menengah memakai partikel dengan laju yang mirip penutur asli.

Yang **tidak** bisa dibaca dari angka: apakah kalimatnya gramatikal. Laju partikel
yang benar tidak berarti letaknya benar. Itu tugas reviewer.

### Pertanyaan untuk reviewer Toba

Paketnya siap kirim di `rounds/probe-packet.md` (nomor 1-5 tingkat kecil, 6-10
besar, 11-15 menengah; jangan beri tahu reviewer). Intinya: berapa kalimat yang gramatikal? Kalau di bawah
50%, format skill berubah jadi panduan-edit-manusia (aturan di `ITERATION.md`).

## Belum dikerjakan

- [ ] Penilaian gramatikalitas oleh penutur Toba
- [ ] Probe GPT dan Gemini
- [ ] Keputusan: Mandailing jadi folder sendiri atau di luar scope
