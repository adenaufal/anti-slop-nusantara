# Berkontribusi ke anti-slop-nusantara

Ada tiga jalur kontribusi. Jalur pertama yang paling dibutuhkan, dan tidak
perlu paham git sama sekali.

## Jalur 1: Reviewer penutur asli (paling dicari)

Kamu penutur asli Jawa, Sunda, Minang, atau Batak? Kamu adalah orang yang
menentukan apakah skill di repo ini boleh rilis atau tidak.

Yang kamu lakukan per putaran (15-20 menit):
1. Kami kirim 12 teks pendek hasil generate AI (lewat issue, Discussions,
   atau Google Doc, terserah kamu nyamannya di mana).
2. Kamu baca dan tandai tiga hal: (a) kalimat yang janggal / "gak ada orang
   ngomong gitu", (b) kata yang salah register (krama nyasar ke ngoko, lemes
   ke loma, dst.), (c) bagian yang kerasa kayak terjemahan Google dari
   Bahasa Indonesia.
3. Komentar bebas, bahasa apa saja, sesingkat atau sepanjang yang kamu mau.

Tidak perlu paham AI, prompt, atau aturan repo ini. Justru kami TIDAK mau
kamu baca aturannya dulu, biar penilaianmu murni sebagai penutur.

Cara mulai: buka issue pakai template "Daftar jadi reviewer", atau komentar
di issue rekrutmen yang di-pin. Reviewer dikreditkan di README (kalau
berkenan). Kalau kamu menemukan kesalahan di contoh yang sudah terlanjur ada
di repo, itu kontribusi paling berharga di sini: buka issue kapan saja.

## Jalur 2: Perbaikan aturan & data (PR)

PR diterima untuk: koreksi register-guide dan banlist, penambahan pola AI
yang terbukti, perbaikan skrip riset, terjemahan README.

Standar yang dijaga:
- **Setiap aturan baru butuh bukti.** Entah dari baseline korpus
  (`*/research/`), entah dari temuan reviewer yang tercatat di
  `research/rounds/`. Aturan berbasis "perasaan saya sih begini" ditolak,
  bukan karena perasaanmu salah, tapi karena repo ini janji semua aturannya
  bisa dilacak ke data.
- **Contoh (`<example>`) hanya boleh diubah dengan verifikasi penutur asli.**
  Kalau kamu penutur asli dan mengoreksi contoh, sebutkan di PR; itu cukup.
- **Satu temuan, satu tempat.** Kosakata ke banlist, register ke
  register-guide, struktur ke SKILL.md. Jangan menulis aturan yang sama di
  dua file.
- **Nol dash.** Em dash dan en dash dilarang di seluruh prose repo ini,
  termasuk dokumentasi. Repo larangan dash tidak boleh mengandung dash. PR
  yang menambahkannya akan diminta revisi, seramah mungkin.
- Bahasa dokumentasi: Indonesia untuk file umum, bahasa target untuk
  SKILL.md masing-masing.

## Jalur 3: Bahasa baru

Mau menambah bahasa daerah lain (Bali, Madura, Bugis, Banjar, ...)? Buka
issue pakai template "Usulan bahasa baru" DULU sebelum menulis apa pun.
Syarat minimal sebuah bahasa masuk pipeline:
1. Ada korpus tulisan penutur asli yang bisa dipakai (bukan hasil
   bot-translation; Wikipedia bahasa daerah sering kali jebakan).
2. Ada minimal satu calon reviewer penutur asli yang bersedia.
3. Ikut struktur folder dan pipeline 5 tahap di `ITERATION.md`.

Bahasa tanpa reviewer tidak akan dirilis, sesuai janji repo.

## Yang tidak diterima

Contoh atau aturan tanpa jalur verifikasi, statistik detektor bahasa Inggris
yang ditempel ke bahasa daerah, dan skill "selesai" untuk bahasa baru yang
melompati review. Bukan karena niatnya buruk, tapi karena satu contoh salah
yang lolos akan diinstall orang dan dipakai menulis ke keluarganya sendiri.

## Pertanyaan

Buka thread di Discussions. Perdebatan dialek dan register justru ditunggu
di sana; kalau dua penutur asli tidak sepakat, itu data, bukan masalah.
