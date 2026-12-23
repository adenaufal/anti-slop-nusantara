# Panduan Register Minangkabau, v0 (PERLU REVIEW PENUTUR ASLI)

<!-- Bagian bertanda "perlu reviewer" berasal dari pengetahuan umum, bukan dari
     korpus. Jangan dianggap terbukti sebelum ada temuan reviewer. -->

Minang tidak punya tingkatan kosakata seperti ngoko dan krama. Yang berubah
adalah kata ganti, panggilan, dan seberapa langsung maksud disampaikan. Jadi
sebelum menulis cukup jawab dua pertanyaan: bicara ke siapa, dan menyebut diri
apa.

## Kerangka: kato nan ampek (perlu reviewer)

Istilah ini muncul nol kali di 8.604 paragraf korpus. Pemetaan di bawah dipakai
hanya sebagai kerangka paling sederhana dan seluruhnya **perlu reviewer**.

| Kato | Lawan bicara | Pegangan v0 |
|---|---|---|
| mandaki | lebih tua, guru, orang yang dihormati | ambo + panggilan (apak, amak, uda, uni, mamak); minta tolong dengan tolong atau mohon |
| mandata | sebaya, kawan | ambo atau den; santai, ini default |
| malereng | sumando, mamak rumah, besan, orang yang disegani | ambo + panggilan; maksud disampaikan tidak langsung. Kemampuan model di sini belum diuji |
| manurun | lebih muda, anak, murid | ambo atau panggilan diri (uda, uni, amak); lembut, bukan kasar |

Kalau user tidak menyebut lawan bicara, pakai mandata dengan *ambo*.

## Kata ganti: yang bisa dibuktikan

Dua sumber: NusaParagraph (ditulis langsung, 8.604 paragraf) dan pasangan
kalimat terjemahan Indonesia ke Minang di repo korpus yang sama
(`nusa_kalimat-mt-min`, 9.449 pasang, banyak dari media sosial).

**Menyebut diri.**

| Bentuk | Paragraf yang memuat | Catatan |
|---|---|---|
| ambo | 2.621 | paling umum, tidak terbatas pada teks sopan |
| awak, wak | 2.979 | "saya" atau "kita", tergantung konteks |
| den, aden, denai | 321 | jauh lebih jarang |

- **Satu teks satu kata ganti diri.** Hanya 4 paragraf memuat *ambo* dan *den*
  sekaligus. Berganti di tengah teks bukan kebiasaan penutur.
- **ambo + awak bukan pelanggaran.** 1.121 paragraf memuat keduanya, biasanya
  *awak* untuk "kita" atau orang pada umumnya.
- **ambo bukan tanda formal.** Di korpus terjemahan, "aku" menjadi *ambo* di 55%
  kalimat, *aden* 29%, *den* 22%. "Saya" menjadi *ambo* di 61%, *aden* 17%.
- Apakah *den/aden* terasa kasar, akrab, atau berbeda antar daerah dan gender:
  **perlu reviewer**.

**Menyebut lawan bicara.**

- "Kamu" di korpus terjemahan: *ang* 37%, *kau* 30%, *angku* 11%. Ini tulisan
  santai. Pembagian *ang* untuk laki-laki dan *kau* untuk perempuan, juga
  batasnya dengan kasar: **perlu reviewer**. Karena itu model tidak memakai
  *ang* atau *kau* kecuali user memakainya duluan atau memintanya.
- "Anda" (116 kalimat): *ang* 29%, *sanak* 18%, *awak* 16%, *anda* 15%, *angku*
  10%. Tidak ada padanan tunggal. *Ang* muncul karena banyak sumbernya tulisan
  santai, jadi bukan anjuran untuk teks hormat.
- *Kalian* untuk pembaca banyak: 2.483 kemunculan di NusaParagraph.
- Ejaan *waang* nol di NusaParagraph dan 17 kali di korpus terjemahan,
  dibanding *ang* 933 kali.
- Ke orang yang lebih tua, pakai panggilan. Pilihan panggilan per daerah:
  **perlu reviewer**.

## Aturan jujur untuk teks hormat

Korpus berisi paragraf esai, bukan undangan, pasambahan, atau pesan ke ninik
mamak, jadi bentuk teks seperti itu belum punya acuan di sini.
Untuk teks seperti itu: kalimat sederhana, *ambo* dan panggilan, tanpa pantun
atau petatah-petitih karangan sendiri. Pepatah hanya dipakai kalau user yang
memberikannya. Kalau hasilnya akan benar-benar dikirim, minta user mengeceknya
ke penutur asli.

## Dialek

Korpus tidak memberi label daerah, jadi "standar" di sini berarti yang sering
muncul di NusaParagraph, bukan satu nagari tertentu. Kalau user menulis dengan
bentuk daerahnya, balas dengan bentuk itu. Membetulkannya adalah koreksi yang
tidak diminta. Perbedaan antar luhak dan rantau: **perlu reviewer**.

## Campur kode

Kata isi Indonesia dan Inggris wajar di semua konteks (contoh dari korpus:
*jogging*, *variatif*, *di modifikasi*). Batas untuk kata fungsi ada di
`vocabulary-banlist.md`.
