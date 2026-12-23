# Riset Tanda AI Minangkabau, temuan v0

**Status: tingkat prototipe.** Sisi penutur kuat (8.604 paragraf). Sisi LLM kecil
dan sempit (150 paragraf, satu keluarga model). Belum ada satu pun bagian yang
direview penutur asli. Arah temuan cukup untuk menulis v0, angkanya belum layak
dikutip sebagai ukuran umum.

## Metode

**Penutur.** NusaParagraph subset Minangkabau (`min`) dari IndoNLP/nusa-writes,
Apache-2.0, train + valid + test, setelah dedup: 8.604 paragraf, 969.686 kata.
Ringkasan di `native-baseline.json`, contoh di `native-reference-samples.csv`.

**LLM.** 50 paragraf per tingkat model (besar, menengah, kecil) tentang topik
sehari-hari, tanpa panduan gaya. Teks di `samples/`, gabungan metrik di
`llm-baseline.json`.

**Alat.** `tools/profile_corpus.py` dengan definisi yang sama untuk kedua sisi.
Angka per tingkat didapat dengan menjalankannya per berkas:

```
python3 tools/profile_corpus.py sample minangkabau \
  minangkabau/research/samples/llm-default-besar.txt
```

Frekuensi kata di banlist dihitung dengan pemecah kata yang sama. Bukti kata
ganti dan padanan kata juga memakai 9.449 pasang kalimat terjemahan
Indonesia ke Minang (`nusa_kalimat-mt-min` di repo korpus). Itu terjemahan,
jadi dipakai sebagai petunjuk padanan, bukan contoh tulisan wajar.

Wikipedia Minang tidak dipakai dan tidak boleh dijadikan rujukan: mayoritas
isinya hasil bot-translation (lihat `ITERATION.md`).

## Tabel: penutur vs LLM per tingkat

| Metrik (per 1000 kata kecuali disebut lain) | Penutur | Besar | Menengah | Kecil |
|---|---|---|---|---|
| Paragraf / kata | 8.604 / 969.686 | 50 / 4.771 | 50 / 3.204 | 50 / 4.450 |
| Panjang kalimat: rerata / SD | 14,9 / 7,5 | 13,9 / 3,9 | 10,7 / 2,4 | 14,8 / 2,2 |
| SD panjang kalimat dalam satu paragraf (median) | 5,3 | 3,2 | 2,0 | 1,8 |
| Kalimat 8 kata atau kurang | 15,8% | 6,7% | 17,0% | 0% |
| Kalimat 25 kata atau lebih | 8,8% | 0,6% | 0% | 0% |
| Paragraf tanpa kalimat 20+ kata | 18% | 56% | 100% | 86% |
| Paragraf dengan 3 kalimat berurutan, beda 2 kata atau kurang | 26% | 40% | 62% | 72% |
| Partikel wacana | 22,6 | 8,8 | 6,6 | 2,0 |
| Demonstrativa (ko, iko, tu, itu) | 29,6 | 17,8 | 13,4 | 7,4 |
| Paragraf tanpa partikel wacana | 27% | 40% | 64% | 86% |
| Paragraf dengan orang pertama | 55% | 52% | 40% | 24% |
| Konektif formal | 22,8 | 3,4 | 9,1 | 31,0 |
| Kata fungsi Indonesia | 15,4 | 0 | 2,5 | 64,0 |
| Kalimat akhir dibuka konektif penyimpul | 6,1% | 2% | 4% | 38% |
| Pembuka "era modern" (paragraf) | 0,2% | 0% | 0% | 0% |
| Kalimat akhir berisi ajakan (harus, mari, kito, paralu) | 10,4% | 10% | 14% | 6% |
| Dash per paragraf | 0,0016 | 0 | 0 | 0 |

"Konektif penyimpul" berarti kalimat akhir yang dimulai dengan *jadi*, *maka*,
*mako*, *dengan demikian*, *jo demikian*, atau *karena/karano/kareno itu*, dengan
atau tanpa *oleh* atau *dek* di depannya, serta *oleh sebab itu*, *oleh sabab
itu*, dan *dek sabab itu*. *Dengan* dan *jo* tunggal tidak dihitung karena sering
hanya berarti cara atau alat ("Dengan rutin berolahraga, ...").

## Temuan

1. **Irama seragam di semua tingkat.** Ini tanda paling konsisten. Yang hilang
   terutama kalimat panjang, bukan kalimat pendek: tingkat menengah punya kalimat
   pendek sebanyak penutur, tetapi nol kalimat 25 kata.
2. **Tingkat kecil jatuh menjadi Bahasa Indonesia.** Kata fungsi Indonesia 64
   per 1000. Pergeserannya bertahap: 15 paragraf pertama masih campuran, lalu
   semua paragraf dari nomor 23 sampai 50 tidak memuat *nan* atau *-nyo* sama
   sekali (32 dari 50 paragraf secara keseluruhan). Untuk tingkat ini, masalahnya
   salah bahasa, bukan gaya.
3. **Kata sehari-hari hilang.** Delapan kata (*ndak, nio, lah, lo, se, bana, ko,
   do*): 23% paragraf penutur tidak memuat satu pun, dibanding 62% di besar, 76%
   di menengah, 98% di kecil. Angka per kata ada di banlist.
4. **Tingkat besar terlalu murni.** Nol *yang*, nol kata fungsi Indonesia,
   sementara 35% paragraf penutur memuat *yang*. Bersih dari Indonesia tidak
   sama dengan terdengar asli.
5. **-kan tidak hilang di tulisan penutur,** sedangkan *-nyo* sangat konsisten.
   Angka di banlist. Hitungan *-nyo* 43.720 mencakup *inyo* (5.975) dan *nyo*
   yang ditulis terpisah (4.789). Tanpa keduanya pun masih sekitar 33 ribu
   dibanding 317 *-nya*.

## Aturan Jawa yang tidak terbukti di sini

| Aturan versi Jawa | Data Minang | Keputusan |
|---|---|---|
| Pembuka "Ing jaman saiki" | 0% di semua sampel LLM, 0,2% di penutur | tidak jadi aturan |
| Penutup moral | LLM 6% sampai 14%, penutur 10,4% | tidak jadi aturan; hanya penutup penyimpul (38% di kecil) yang dicatat |
| Konektif formal dibatasi | penutur 22,8, lebih tinggi dari besar dan menengah | larangan dicabut |
| Tutup dengan pertanyaan | 0,3% paragraf penutur | tidak dianjurkan |
| Orang pertama hilang | besar 52%, penutur 55% | hanya berlaku di menengah dan kecil |

## Koreksi atas ITERATION.md

- "-kan menjadi -an" ditulis sebagai korespondensi konsisten. Itu salah: ada
  sekitar 22 ribu kata berakhiran *-kan*, dan kata kerja yang sama muncul dalam
  dua bentuk.
- "Partikel 71 per 1000" memakai daftar lama yang mencampur kata tunjuk dan kata
  ingkar. Dengan kategori sekarang: wacana 22,6, demonstrativa 29,6, negasi 17,2.

## Batasan

- **Sampel LLM dari satu keluarga model.** Belum ada GPT atau Gemini. Perbedaan
  antar tingkat tidak boleh dibaca sebagai sifat semua LLM.
- **50 paragraf per tingkat ditulis dalam satu konteks** dengan permintaan 5
  sampai 8 kalimat. Paragraf saling memengaruhi, jadi n efektif lebih kecil dari
  50. Keseragaman irama dan pergeseran ke Bahasa Indonesia mungkin sebagian
  akibat cara pengambilan ini. Jumlah kalimat per paragraf tidak bisa dibandingkan.
- **Topik tidak sepadan.** Sampel LLM berputar di sepuluh topik, jadi kata isi
  yang berlebih (pantai, kos, pasar) tidak dipakai sebagai bukti.
- **Daftar kata tidak membedakan arti.** *Kok* sering berarti "kalau", *ma* sering
  berarti "mana" atau awalan yang ditulis terpisah, *lah* bisa berarti "sudah".
  Laju partikel wacana penutur karena itu agak terlalu tinggi.
- **Korpus tanpa label daerah,** dan memuat salah ketik. Contoh "Natural" di
  SKILL.md dikutip apa adanya, termasuk salah ketiknya.
- **Teks pendek tidak terukur.** Paragraf penutur terpendek 86 kata, jadi korpus
  tidak memberi bukti soal caption, SMS, atau chat singkat. Pemeriksaan kalimat
  20 kata di SKILL.md karena itu hanya untuk paragraf.
- **Register tidak terukur.** Korpus berisi paragraf esai, bukan undangan atau chat
  hormat. Bagian kato nan ampek di register-guide **perlu reviewer**.
- **Prosa Minang di SKILL.md dan golden-test-set.md ditulis AI** dan belum dicek
  penutur asli.

## Belum dikerjakan

- [ ] Review penutur asli putaran 1, lebih dari satu daerah
- [ ] Sampel baru: GPT, Gemini, dan keluarga lain, satu paragraf per konteks bersih
- [ ] Uji SKILL.md terhadap golden test set, dibandingkan dengan tanpa skill
- [ ] Data register: chat ke orang tua, undangan, situasi kato malereng
- [ ] Aturan pemakaian *do*, *lah*, dan *indak* vs *ndak* bersama reviewer
- [ ] Cek apakah *sabalun*, *sudah tu*, dan *tiok* soal daerah atau soal model
- [ ] Pilihan ejaan *akhir* vs *akhia* dan *pareso* vs *parikso* bersama reviewer
