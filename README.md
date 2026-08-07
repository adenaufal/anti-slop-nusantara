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

Kami membandingkan paragraf tulisan penutur asli
([NusaParagraph](https://github.com/IndoNLP/nusa-writes), ditulis dari nol
oleh penutur, bukan hasil scraping) dengan output LLM tanpa panduan:

| Metrik (per 1000 kata) | Penutur asli Jawa | LLM default |
|---|---|---|
| Partikel wacana (yo, opo, koyok, wae, kuwi...) | **47** | 4 |
| Konektif formal (kanthi, saliyane iku, mula saka iku...) | 8 | **60** |
| Variasi panjang kalimat (SD) | **7,3** | 1,9 |
| Kata fungsi Indonesia ("yang") | 19 dari 812 ribu kata | bocor |

LLM menulis bahasa Jawa seperti buku pelajaran yang ditranslasi dari Bahasa
Indonesia: tanpa napas, tanpa partikel, semua kalimat sama panjang, dan
ditutup nasihat moral. Penutur asli menulis dari *aku* dan *awak dhewe*,
buka kalimat pakai *Nah,* dan *Pas...*, campur bebas dengan kosakata
Indonesia, dan berhenti begitu selesai ngomong.

Pola yang sama, lebih kuat lagi, di bahasa lain: Minangkabau 71 partikel per
1000 kata. Batak 96, dan partikelnya (do/ma/pe) wajib secara gramatika, bukan
sekadar rasa. Baseline lengkap per bahasa ada di `*/research/`.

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
| Jawa (ngoko / ngoko alus / krama) | `javanese/` | prototipe v0, **sedang review penutur asli** |
| Sunda (loma / lemes) | `sundanese/` | baseline korpus selesai, prototipe menyusul |
| Minangkabau | `minangkabau/` | baseline korpus selesai |
| Batak (Toba*) | `batak-toba/` | baseline korpus selesai, scope terbatas |
| Melayu | `melayu/` | menunggu keputusan varian |

**Belum ada yang bisa di-install.** Skill bahasa daerah tidak akan dirilis
sebelum contoh-contohnya lolos review penutur asli. Itu janji repo ini, dan
alasan kenapa belum ada file di Releases.

*\*Varietas korpus Batak sedang diverifikasi.*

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
│   └── research/         metodologi, temuan, golden test set, sampel korpus
├── sundanese/ ...        (struktur sama, menyusul)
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
