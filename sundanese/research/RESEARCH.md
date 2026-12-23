# Riset Tanda AI Bahasa Sunda, temuan v0

**Status: setara prototipe.** Sisi penutur asli kuat (6.528 paragraf sebagai baseline
utama). Sisi LLM kecil dan sempit (150 paragraf, satu keluarga model). Arah
temuannya cukup untuk menulis skill v0, tetapi rasionya belum layak dikutip sebagai
angka umum. Belum ada penutur asli yang mereview apa pun di folder ini.

## Metode

**Penutur asli:** NusaParagraph subset Sunda (IndoNLP/nusa-writes, Apache-2.0),
train+valid+test tanpa duplikat, 9.594 paragraf. Baseline utama hanya paragraf tanpa
huruf é. Alasannya di temuan 1.

**LLM:** 150 paragraf tanpa panduan gaya, 50 per tingkat (besar, menengah, kecil),
berkasnya di `samples/`. Topiknya sehari-hari: ngekos, makanan, pantai, olahraga,
pasar, handphone, banjir, persahabatan, upacara adat, usaha kecil.

**Alat:** `tools/profile_corpus.py` untuk kedua sisi. Hasilnya di
`native-baseline.json` (tanpa é), `native-baseline-ber-e.json`, dan
`llm-baseline.json` (gabungan tiga tingkat). Diakritik dibuang sebelum menghitung,
jadi "teh" dan "téh" satu kata. Kolom per tingkat berasal dari alat yang sama yang
dijalankan pada satu berkas sampel:

```
python3 tools/profile_corpus.py sample sundanese sundanese/research/samples/llm-default-besar.txt
```

Hitungan tambahan yang belum ada di alat repo, dibuat sekali jalan dengan fungsi
`words` dan `sentences` dari alat itu:

- **Campuran register:** paragraf yang memuat kedua anggota dari sedikitnya satu
  pasangan: tiasa/bisa, sareng/jeung, tos/geus, janten/jadi, gaduh/boga,
  seueur/loba, abdi/kuring, atanapi/atawa, upami/lamun, upami/mun, kedah/kudu,
  ngagaduhan/boga, ngantosan/nungguan, mendakan/manggih, jalmi/jalma.
- **Lemes terselip:** paragraf yang memuat sedikitnya satu kata lemes dan satu kata
  loma dari daftar di atas, tidak harus sepasang. Pembagian lemes dan loma berasal
  dari pengetahuan umum, perlu reviewer.
- **Cadence datar:** paragraf minimal empat kalimat dengan SD panjang kalimat di
  bawah 2,5.
- **"lain ngan X tapi Y":** lain/teu/henteu/sanes, lalu ngan/ukur/saukur/wungkul,
  lalu tapi dalam jarak 90 huruf.

## Tabel utama

Laju per 1000 kata kecuali disebut lain.

| Metrik | Penutur asli (tanpa é) | Penutur asli (ber-é) | LLM besar | LLM menengah | LLM kecil | LLM gabungan |
|---|---|---|---|---|---|---|
| Paragraf | 6.528 | 3.066 | 50 | 50 | 50 | 150 |
| Panjang kalimat, rerata | 15,2 | 14,9 | 12,6 | 11,5 | 14,9 | 13,0 |
| Panjang kalimat, SD | **7,6** | 8,9 | 3,0 | 2,7 | 3,0 | **3,2** |
| SD di dalam paragraf, median | 5,0 | 6,3 | 2,7 | 2,3 | 2,5 | 2,5 |
| Kalimat 25+ kata | **9,2%** | 11,7% | 0% | 0% | 0% | **0%** |
| Kalimat maks 8 kata | 14,4% | 21,6% | 7,7% | 13,8% | 1,6% | 7,8% |
| Paragraf cadence datar | 4,5% | 1,3% | 40,0% | 62,0% | 50,0% | 50,7% |
| Partikel wacana | **41,7** | 15,5 | 19,7 | 16,2 | 8,5 | **14,7** |
| Paragraf tanpa partikel | 7,9% | 20,6% | 26,0% | 24,0% | 50,0% | 33,3% |
| Demonstrativa (ieu, eta) | 13,2 | 16,7 | 5,9 | 8,0 | 5,0 | 6,2 |
| Negasi | 18,2 | 15,8 | 20,9 | 19,7 | 12,9 | 17,7 |
| Konektif formal, total | 11,1 | 17,7 | 7,0 | 12,5 | 17,5 | 12,4 |
| "sarta" saja | 0,89 | 3,24 | 2,95 | 6,11 | 8,33 | 5,81 |
| Paragraf berisi "ku kituna" | 3,7% | 8,3% | 6,0% | 6,0% | 32,0% | 14,7% |
| Kalimat akhir dibuka "ku kituna" | 1,2% | 1,3% | 4,0% | 2,0% | 20,0% | 8,7% |
| "lain ngan X tapi Y" | 2,6% | 3,3% | 2,0% | 0% | 16,0% | 6,0% |
| Kalimat akhir ajakan/moral | 28,0% | 16,0% | 10,0% | 14,0% | 30,0% | 18,0% |
| Buka "di era modern" | 0,7% | 0,2% | 0% | 0% | 0% | 0% |
| Paragraf dengan orang pertama | 58,0% | 57,6% | 36,0% | 52,0% | 58,0% | 48,7% |
| Campuran register | 26,5% | 72,7% | 0% | 2,0% | 2,0% | 1,3% |
| Lemes terselip | 46,1% | 82,5% | 0% | 6,0% | 34,0% | 13,3% |
| Kata fungsi Indonesia | 0,1 | 0,0 | 0,0 | 0,0 | 0,2 | 0,1 |
| Dash per paragraf | 0,0011 | 0,0117 | 0 | 0 | 0 | 0 |

## Temuan

**1. Korpus terbelah dua menurut huruf é, dan profilnya beda tajam.** 3.066 dari
9.594 paragraf (32%) memakai é. Di sana "anjeun" sekitar 10x lebih sering (10,25
lawan 0,99) dan partikel wacana jauh lebih jarang (15,5 lawan 41,7). Dugaan: sebagian
ditulis dengan bantuan terjemahan mesin. **Ini belum terbukti.** Penulis yang lebih
formal, atau perbedaan instruksi pengumpulan data, bisa menghasilkan pola serupa.
Karena itu baseline utama memakai paragraf tanpa é, dan kelompok ber-é tetap
ditampilkan sebagai pembanding. Akibatnya penting: terhadap kelompok ber-é saja,
selisih partikel dengan LLM hampir hilang (15,5 lawan 14,7), dan kalau kedua kelompok
digabung lajunya 32,5. Selisih cadence tetap ada di kedua kelompok.

**2. Ejaan.** 68% paragraf korpus tidak memakai é. Sampel LLM memakainya di 141 dari
150 paragraf (50, 50, dan 41). Korpus tidak menunjukkan ejaan mana yang benar, hanya
mana yang dipakai. Aturannya di `../references/register-guide.md`.

**3. Koreksi baseline lama.** Baseline pertama mencatat partikel "nya" 2.182 kali.
Regex lamanya memecah "nyaéta" di huruf é. Angka yang benar 477 (272 tanpa é, 205
ber-é). Angka 47 partikel per 1000 kata di `ITERATION.md` berasal dari baseline lama
itu, yang juga memasukkan "ieu", "eta", dan "deui" sebagai partikel. Jangan dipakai.

**4. Penulis asli banyak mencampur lemes dan loma.** 26,5% paragraf memuat
sepasang kata lemes dan loma, LLM 1,3%. Tetapi tingkat kecil menyelipkan kata lemes
tanpa pasangan lomanya: 34,0% paragraf, terutama "ngagaduhan" (26%). Penutur
asli sendiri 46,1%. Campuran bukan otomatis kesalahan. Belum diketahui kapan penutur
menganggapnya wajar, jadi ini masuk daftar pertanyaan reviewer di
`../references/register-guide.md`.

**5. Tanda terkuat yang konsisten di tiga tingkat:** kalimat seragam tanpa satu pun
kalimat 25+ kata, dan "anu" yang hilang. Keduanya bertahan terhadap kedua kelompok
ejaan. Partikel yang jarang dan "sarta" berlebih konsisten terhadap kelompok tanpa é;
terhadap kelompok ber-é, "sarta" hanya berlebih di tingkat menengah dan kecil.
Rincian kosakatanya di `../references/vocabulary-banlist.md`.

**6. Sebagian pola hanya milik tingkat kecil:** penutup "Ku kituna", "lain ngan X,
tapi ogé Y", dan "ngagaduhan" untuk benda. Tingkat besar dan menengah nyaris bersih.
Aturannya tetap ditulis karena murah, tetapi jangan disebut pola AI pada umumnya.

## Hipotesis dari Jawa yang tidak terbukti di Sunda

| Hipotesis | Data Sunda |
|---|---|
| LLM menutup dengan moral | Arahnya tidak konsisten: penutur asli 28,0%, LLM 18,0% (tingkat kecil 30,0%), kelompok ber-é 16,0%. Penandanya mencakup "urang", yang juga berarti "saya", jadi angkanya menggelembung. Tanpa "urang": 11,2% lawan 8,7%, tingkat kecil 16,0%, ber-é 7,8%. Tidak cukup untuk dijadikan aturan |
| LLM membuka dengan "di era modern" | Nol di 150 sampel |
| Konektif formal berlebih | Total hampir sama. Yang berlebih "sarta" dan, di tingkat kecil, "ku kituna" |
| LLM membuka kalimat dengan konektif formal | 0,6% lawan 2,0% penutur asli |
| LLM kurang kalimat pendek | Tidak konsisten: tingkat menengah 13,8%, hampir sama dengan 14,4%. Yang hilang justru kalimat panjang |
| LLM menghindari orang pertama | Tidak konsisten: tingkat kecil sama persis dengan penutur asli |
| LLM bocor kata fungsi Indonesia | Tidak terlihat |
| LLM memakai dash | Nol di sampel. Larangannya kebijakan repo yang cocok dengan kebiasaan penutur asli |

## Batasan

- **Sampel LLM berasal dari satu keluarga model.** Belum ada sampel dari
  keluarga model lain.
- **50 paragraf per tingkat ditulis dalam satu konteks**, jadi tidak saling bebas.
  Kata atau pola bisa menular dari satu paragraf ke berikutnya.
- **Permintaannya menyebut 5-8 kalimat.** Itu ikut menekan variasi panjang paragraf
  dan mungkin panjang kalimat. Penutur asli tidak dibatasi begitu.
- **Sampel LLM pada dasarnya loma**, tetapi tingkat kecil sering menyelipkan kata lemes
  ("ngagaduhan" di 26% paragraf). Tidak ada bukti tentang mutu lemes.
- Topik kedua sisi tidak dipasangkan. Kata seperti "pasar" dan "banjir" naik karena
  topik, bukan gaya.
- Korpus tidak menyebut daerah, umur, atau identitas penulis di data yang dipakai.
  Satu penulis mungkin menulis banyak paragraf, jadi kebiasaannya bisa membobot.
- Pembagian lewat é kasar: satu huruf é cukup untuk memindahkan paragraf.
- Penanda moral dan orang pertama hanya daftar kata.

## Asal contoh di SKILL.md

Sisi "Natural" kutipan persis dari paragraf tanpa é, termasuk salah ketiknya. Sisi
"AI" kutipan persis dari `samples/`: ngekos dari tingkat kecil, pasar dari tingkat
besar, olahraga dari tingkat kecil. Pasangannya setopik, bukan jawaban atas
permintaan yang sama.

## Belum dikerjakan

- [ ] Review penutur asli putaran 1 (minimal dua orang, beda daerah)
- [ ] Sampel baru lewat API: beberapa keluarga model, satu paragraf per konteks,
      tanpa batas jumlah kalimat
- [ ] Sampel lemes: minta uleman, pesan ke guru, dan chat ke orang tua, lalu minta
      penutur asli menghitung kesalahan arahnya
- [ ] Uji dugaan terjemahan mesin pada kelompok ber-é, misalnya dengan
      menerjemahkan paragraf Indonesia lalu membandingkan profilnya
- [ ] Masukkan hitungan tambahan di atas ke `tools/`
- [ ] Data per dialek
