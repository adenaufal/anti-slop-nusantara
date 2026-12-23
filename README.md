# anti-slop-nusantara

**Skill anti-slop untuk bahasa daerah Indonesia.** Saudara dari
[anti-slop-writing](https://github.com/adenaufal/anti-slop-writing) (EN/ID),
dibangun dari perbandingan 30.000+ paragraf tulisan penutur asli dengan output
LLM. Bahasa Jawa duluan. Sunda, Minangkabau, dan Batak menyusul.

> English README coming with v1. TL;DR: anti-slop skills for Indonesian
> regional languages, built by diffing 30k+ native-written paragraphs against
> LLM output. Javanese first.

---

## Kenapa ini bukan sekadar terjemahan skill yang lama

Untuk bahasa Inggris dan Indonesia, masalah output AI adalah *slop*: terlalu
mulus, terlalu aman, terbaca seperti mesin. Untuk bahasa daerah, masalah
utamanya beda: outputnya **salah bahasa**. Register keliru (krama nyasar ke
ngoko), gaya buku pelajaran di caption Instagram, kalimat Indonesia yang cuma
diganti kosakatanya, dan bahasa "murni" yang justru tidak pernah ditulis
siapa pun.

Makanya setiap skill di sini punya dua lapisan: benerin bahasanya dulu, baru
buang pola AI-nya.

## Datanya ngomong sendiri

Kami membandingkan 10.188 paragraf tulisan penutur asli Jawa
([NusaParagraph](https://github.com/IndoNLP/nusa-writes)) dengan 150 paragraf
output LLM tanpa panduan, dari tiga tingkat model:

| Metrik | Penutur asli Jawa | LLM default |
|---|---|---|
| *ing* sebagai "di" (per 1000 kata) | 1,6 | **23,1** |
| Kalimat 25 kata atau lebih | **8,1%** | 0,4% |
| Variasi panjang kalimat dalam satu paragraf (SD, median) | **5,0** | 2,6 |
| Partikel wacana (yo, wae, kok, nah...) per 1000 kata | **20,6** | 4,3 |
| Konektif formal (kanthi, mula, yaiku...) per 1000 kata | 5,9 | **15,8** |
| Paragraf dengan kata orang pertama | **48%** | 26% |

LLM menulis bahasa Jawa seperti buku pelajaran: semua kalimat hampir sama
panjang, *ing* di mana-mana, dan jarang ada orang yang bicara. Tidak satu pun
dari 150 paragraf itu memakai *neng*, *ning*, *nang*, atau *kui*, empat kata yang
sangat umum di tulisan penutur asli.

Irama yang seragam muncul juga di Sunda dan Minangkabau. Selebihnya beda per
bahasa: di Minang, model kecil malah tergelincir jadi Bahasa Indonesia utuh.

Angka partikel sangat tergantung dialek: penulis arek 36 per 1000 kata, penulis
tengahan 8,5. Batasan lain ada di `*/research/RESEARCH.md`. Sampel LLM-nya baru
dari satu keluarga model, jadi jangan dibaca sebagai "semua LLM".

## Sebelum vs Sesudah

**Tanpa skill (LLM default):**
> Ing jaman saiki, akeh mahasiswa kang luwih milih ngekos tinimbang nglaju.
> Kanthi ngekos, mahasiswa bisa sinau mandhiri. Saliyane iku, wektu ora entek
> ing dalan. Mula saka iku, saben mahasiswa kudu nimbang kanthi wicaksana.

**Dengan skill:**
> Nek aku dikongkon milih, yo mending ngekos. Kesel nglaju ki ora mung soal
> adoh. Mangkat jam enem, tekan kampus wis lemes, mulih kudanan. Kancaku sing
> ngekos iso melu kegiatan nganti bengi, aku ora. Larang sih, tapi ketimbang
> uripku entek nang dalan?

*Contoh "sesudah" masih menunggu verifikasi penutur asli, seperti semua contoh
di repo ini. Kalau ada yang janggal, justru itu yang kami cari: buka issue.*

## Status

| Bahasa | Folder | Status |
|---|---|---|
| Jawa (ngoko / ngoko alus / krama) | `javanese/` | prototipe v0.1, **paket review putaran 1 siap, menunggu reviewer** |
| Sunda (loma / lemes) | `sundanese/` | prototipe v0, **paket review putaran 1 siap, menunggu reviewer** |
| Minangkabau | `minangkabau/` | prototipe v0, **paket review putaran 1 siap, menunggu reviewer** |
| Batak Toba | `batak-toba/` | varietas korpus terverifikasi*, probe model menunggu penilaian penutur |
| Melayu | `melayu/` | menunggu keputusan varian |

**Belum ada yang bisa di-install.** Skill bahasa daerah tidak akan dirilis
sebelum contoh-contohnya lolos review penutur asli. Itu janji repo ini, dan
alasan kenapa belum ada file di Releases.

*\*Korpusnya campuran Toba dan Mandailing. Baseline di sini sudah dipisah, lihat
`batak-toba/research/RESEARCH.md`.*

## Ikut bantu (dicari: penutur asli)

Bagian tersulit proyek ini bukan nulis aturan, tapi memverifikasinya. Kalau
kamu penutur asli Jawa, Sunda, Minang, atau Batak, satu putaran review cuma
butuh 15-20 menit: baca 12 teks pendek, tandai yang janggal, salah register,
atau kerasa kayak terjemahan. Tidak perlu paham AI atau prompt sama sekali.

Buka issue dengan label bahasamu, atau langsung komentar di issue rekrutmen.
Reviewer dikreditkan di README (kalau berkenan).

## Struktur repo

```
anti-slop-nusantara/
├── common/               aturan struktural lintas bahasa (sync dari repo EN/ID, ber-tag versi)
├── javanese/
│   ├── SKILL.md          skill utama (prototipe)
│   ├── references/       register-guide, vocabulary-banlist
│   └── research/         metodologi, temuan, golden test set, sampel korpus, rounds/
├── sundanese/ ...        (struktur sama)
├── tools/                profil korpus, self-screen, pembungkus paket tes
├── ITERATION.md          cara kerja siklus review & pipeline paralel
└── README.md
```

`SKILL-lite.md`, `AGENTS.md`, `GEMINI.md`, dan `system-prompt.md` per bahasa
dibuat setelah SKILL.md lolos review, bukan sebelumnya.

## Metodologi

1. Profil statistik korpus penutur asli: panjang kalimat, pembuka kalimat,
   kepadatan partikel, konektif, kebocoran kata Indonesia, tanda baca.
2. Generate output LLM pada topik dan register yang sama, profil yang sama.
3. Diff keduanya. Selisihnya jadi aturan. Tidak ada statistik detektor bahasa
   Inggris yang dipinjam, karena tidak ada yang berlaku untuk bahasa daerah.
4. Prototipe direview penutur asli lewat golden test set 12 prompt, direvisi,
   diulang sampai satu putaran bersih. Baru rilis.

Detail lengkap di `ITERATION.md` dan `*/research/RESEARCH.md`.

## Sumber

- Cahyawijaya et al. (2023): *NusaWrites* ([IndoNLP/nusa-writes](https://github.com/IndoNLP/nusa-writes), Apache-2.0), sumber korpus penutur asli
- Winata et al. (2023): *NusaX* ([arXiv:2205.15960](https://arxiv.org/abs/2205.15960))
- Lovenia et al. (2024): *SEACrowd* ([arXiv:2406.10118](https://arxiv.org/abs/2406.10118))
- [anti-slop-writing](https://github.com/adenaufal/anti-slop-writing): aturan struktural inti (EN/ID)

## Credits

- Reviewer penutur asli: (segera, ini bisa kamu)
- Tim IndoNLP untuk korpus yang membuat pendekatan ini mungkin

## License

MIT. Data referensi riset: NusaWrites (Apache-2.0), diatribusikan di atas.
