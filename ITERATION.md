# ITERATION.md, cara menjalankan siklus review & pipeline paralel

Panduan operasional untuk satu orang (kamu) + 2-3 reviewer penutur asli per
bahasa. Prinsip dasarnya sama dengan iterasi prompt pada umumnya: tulis versi
terpendek, uji, temukan kegagalan yang NYATA, perbaiki hanya itu, ulangi.
Jangan menambah aturan untuk masalah yang belum terbukti muncul.

---

## Pipeline per bahasa (5 tahap)

```
[1] RISET          otomatis, tanpa reviewer
[2] PROTOTIPE      kamu + AI
[3] REVIEW LOOP    reviewer (bottleneck, jaga baik-baik)
[4] RILIS v1       gate: satu putaran tanpa temuan correctness
[5] VARIAN         SKILL-lite, AGENTS, GEMINI, system-prompt (baru setelah [4])
```

Posisi sekarang: Jawa di tahap [3]. Sunda, Minang, Batak baru saja
menyelesaikan separuh tahap [1] (baseline korpus penutur asli sudah dihitung,
lihat `*/research/native-baseline.json`). Melayu diblokir keputusan varian.

---

## Tahap 3: satu siklus review, langkah demi langkah

Satu siklus = kira-kira satu minggu kalender, ~2 jam kerja kamu, ~20 menit
per reviewer.

**Langkah 1, Generate (30 menit).**
Install SKILL.md versi terbaru (Claude.ai: Settings > Skills > Install from
file; atau Claude Code: taruh di `.claude/skills/`). Buka chat BARU (context
bersih, wajib), jalankan 12 prompt golden test set satu per satu. Simpan
output ke `research/rounds/round-N-output.md`, satu blok per prompt, diberi
nomor. Jangan cherry-pick; kalau outputnya jelek, justru itu datanya.

**Langkah 2, Self-screen (15 menit).**
Sebelum ke reviewer, buang kegagalan yang bisa kamu tangkap sendiri: dash,
kata Indonesia fungsi (yang/dengan/untuk), pola kalimat seragam. Kalau ada,
perbaiki SKILL.md dulu dan generate ulang. Menit reviewer terlalu mahal untuk
menangkap hal yang bisa di-grep.

**Langkah 3, Kirim packet (10 menit).**
Kirim HANYA output (bukan SKILL.md, bukan aturan) + instruksi reviewer yang
sudah ada di `golden-test-set.md`. Format paling gesit: Google Doc dengan
comment access, atau langsung thread Discord per-nomor. Minta deadline longgar
(3-4 hari), 2-3 reviewer, jangan cuma satu, karena penilaian register beda
antar umur dan daerah.

**Langkah 4, Log temuan (30 menit).**
Kumpulkan markup ke `research/rounds/round-N-findings.md` dengan tiga kolom:

```
| # prompt | temuan | kategori | keputusan |
| 3 | "kula dhahar", krama inggil ke diri sendiri | CORRECTNESS | fix: register-guide |
| 7 | "mriki" dianggap kaku, lebih wajar "rene" | STYLE | log, tunda |
| 9 | reviewer A dan B beda pendapat soal "je" | DISPUTED | tanya reviewer ke-3 |
```

Kategori menentukan nasib: CORRECTNESS wajib fix sebelum rilis. STYLE dicatat,
difix kalau murah. DISPUTED butuh suara ketiga atau diturunkan jadi catatan
"bervariasi antar daerah" di register-guide.

**Langkah 5, Revisi (30 menit).**
Perbaiki HANYA yang ada di findings. Setiap fix masuk ke file yang tepat:
salah kosakata ke banlist, salah register ke register-guide, salah struktur ke
SKILL.md. Satu temuan, satu tempat, jangan tulis aturan yang sama di dua file.
Contoh (`<example>`) yang terbukti salah diganti pakai kalimat KOREKSI dari
reviewer, bukan tebakan barumu, karena contoh mengalahkan instruksi.

**Langkah 6, Regression check (15 menit).**
Generate ulang 12 prompt dengan skill revisi, diff dengan round sebelumnya.
Dua hal yang dicek: (a) temuan round lalu benar-benar hilang, (b) yang dulu
sudah lolos tidak jadi rusak. Kalau (b) terjadi, revisimu terlalu agresif,
kembalikan sebagian.

**Naikkan versi setiap siklus** (v0.1, v0.2, ...) dan commit round folder-nya.
Riwayat rounds adalah bukti kerja repo ini sekaligus bahan README nanti.

## Gate rilis v1

Satu putaran penuh di mana ketiga reviewer tidak menemukan SATU PUN temuan
CORRECTNESS. Temuan STYLE boleh tersisa (dicatat sebagai known limitations).
Setelah gate lolos: generate varian format (tahap 5), tulis bagian bahasa itu
di README utama, rilis `.skill` via GitHub Releases, kreditkan reviewer di
README (dengan izin mereka).

---

## Menjalankan bahasa lain secara paralel

Aturan utamanya: **paralelkan mesin, serialkan manusia.** Tahap 1-2 bisa
jalan serentak untuk semua bahasa karena cuma butuh kamu dan compute. Tahap 3
jangan lebih dari DUA bahasa bersamaan, karena kamu adalah orang yang
mengumpulkan markup, me-log temuan, dan merevisi, dan kualitas revisi turun
kalau konteksmu terbelah empat.

Jadwal yang realistis (stagger, bukan serentak):

```
Minggu 1-2   Jawa round 1-2          | Sunda: prototipe (tahap 2)
Minggu 3-4   Jawa round 3 / gate     | Sunda round 1      | Minang: prototipe
Minggu 5-6   Jawa varian + rilis     | Sunda round 2      | Minang round 1
Minggu 7+    Sunda gate              | Minang gate        | Batak: prototipe
```

Rekrut reviewer SEKARANG untuk semua bahasa, jangan menunggu prototipenya
siap, karena rekrutmen adalah lead time terpanjang di seluruh proyek. Pool
per bahasa terpisah; satu orang boleh me-review dua bahasa kalau memang
bilingual asli.

### Catatan per bahasa (dari baseline yang sudah dihitung)

**Sunda** (9.594 paragraf, baseline di `sundanese/research/native-baseline.json`):
partikel 47/1000 kata (teh, mah, oge, nya, kitu, atuh), kalimat 14,9±7,8,
kebocoran kata fungsi ID nyaris nol (0,1/1000). Pola sama persis dengan Jawa,
jadi prototipe Sunda = SKILL.md Jawa dengan lapisan bahasa diganti: register
loma/lemes menggantikan ngoko/krama (lemes punya arah, ke atas dan ke bawah,
catat di register-guide), partikel khas (mah/teh adalah identitas tulisan
Sunda), dan ortografi eu/é/e yang sering dirusak model.

**Minangkabau** (8.608 paragraf): partikel TERTINGGI kedua, 71/1000 kata
(ko, tu, nyo, bana, lah, indak/ndak), tapi kata-kata beririsan ID juga tinggi
(15/1000) karena bahasanya memang dekat ID. Implikasi: lapisan anti-calque
lebih tipis, fokus geser ke (a) korespondensi fonologis yang konsisten
(-kan menjadi -an, -nya menjadi -nyo, a akhir menjadi o) karena model sering
setengah-setengah, dan (b) partikel. Prototipe Minang paling murah dari semua.
Peringatan riset: JANGAN pakai Wikipedia Minang sebagai referensi, mayoritas
hasil bot-translation.

**Batak** (4.908 paragraf): partikel TERTINGGI, 96/1000 kata, didominasi
partikel gramatikal do/ma/pe yang wajib secara sintaksis, bukan sekadar rasa.
Artinya kegagalan model di sini adalah GRAMATIKA, bukan gaya, sesuai ekspektasi
scope terbatas. Dua tugas sebelum prototipe: (1) verifikasi varietas korpus,
NusaWrites melabeli "btk" tanpa menyebut Toba/Karo/dll (teksnya terlihat Toba:
molo, alai, dung, tapi pastikan lewat appendix paper atau reviewer), (2) probe
kemampuan model: minta 5 paragraf Toba ke tiap model, kalau reviewer bilang
di bawah 50% gramatikal, format skill berubah jadi panduan-edit-manusia.

**Melayu**: masih diblokir keputusan varian (Riau kolokial / Melayu umum /
Bahasa Melayu Malaysia). NusaWrites TIDAK punya split Melayu, yang ada Betawi
(bew) dan Palembang/Musi (mui). Kalau pilih Riau, sumber korpusnya harus
dicari terpisah dan kamu sendiri adalah reviewer utamanya. Keputusan ini
menentukan apakah Melayu masuk jadwal atau keluar dari v1 repo.

---

## Sinkronisasi common core

`common/structural-core.md` ber-tag `core: v2.0`. Kalau repo utama
(anti-slop-writing) merilis update core (misal "pergeseran 2027"), naikkan
tag di sini dan audit tiap SKILL.md bahasa terhadap perubahan itu, satu PR,
semua bahasa sekaligus. Grep tag-nya untuk tahu posisi sync.
