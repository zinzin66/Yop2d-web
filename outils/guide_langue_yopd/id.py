"""Guide « Choisir la langue de YopNext » (YopNext), indonésien (mêmes blocs que fr.py). Traduit par Claude, pas relu."""
TITRE = "Memilih bahasa YopNext"
MENU = "Memilih bahasa"
SOUS_TITRE = "Panduan · 13 bahasa, dengan tangkapan layar"
DESCRIPTION = "YopNext tersedia dalam 13 bahasa: Prancis, Inggris, Spanyol, Jerman, Italia, Portugis, Rusia, Indonesia, Turki, Arab, Persia, Tionghoa, dan Jepang. Begini cara memilih bahasamu saat pertama kali membuka YopNext, dan cara menggantinya nanti."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi uji 228 (13 bahasa; 9 bahasa sejak versi uji 216)."
PIED = "YopNext · memilih bahasa"
BLOCS = [
 ('h2', "13 bahasa di YopNext", 'langues'),
 ('p', "Seluruh YopNext (tombol, menu, node, pesan) tersedia dalam **13 bahasa**:"),
 ('ul', [
  "**Français** (Prancis)",
  "**English** (Inggris)",
  "**Español** (Spanyol)",
  "**Deutsch** (Jerman)",
  "**Italiano** (Italia)",
  "**Português** (Portugis)",
  "**Русский** (Rusia)",
  "**Bahasa Indonesia**",
  "**Türkçe** (Turki)",
  "**العربية** (Arab)",
  "**فارسی** (Persia)",
  "**中文** (Tionghoa)",
  "**日本語** (Jepang)",
 ]),
 ('tip', "Bahasa Arab dan Persia ditulis dari kanan ke kiri: teksnya rata kanan, sedangkan tombol tetap di tempat yang sama seperti pada bahasa lain."),

 ('h2', "1. Saat pertama kali dibuka", 'premier'),
 ('p', "Saat pertama kali dibuka, YopNext menampilkan jendela **Language / Langue**. Setiap bahasa ditulis **dalam bahasanya sendiri**: kamu bisa mengenali bahasamu tanpa harus bisa membaca bahasa Prancis."),
 ('ol', [
  "Sentuh bahasamu.",
  "Selesai: jendela tertutup dan YopNext tampil dalam bahasa itu.",
 ]),
 ('img', 'langue_2.jpg', "Jendela Language / Langue: bahasa yang berwarna biru adalah yang sedang dipakai"),

 ('h2', "2. Mengganti bahasa nanti", 'changer'),
 ('p', "Kamu bisa mengganti bahasa kapan saja dari halaman awal YopNext (halaman yang menampilkan **{N:Mes projets}**):"),
 ('ol', [
  "Sentuh **roda gigi ⚙** di kanan atas: jendela **{N:Réglages}** terbuka.",
  "Di baris **{N:Langue}**, sentuh tombol yang bertuliskan nama bahasa saat ini (misalnya “Bahasa Indonesia ›”).",
  "Sentuh bahasa yang baru: YopNext langsung berganti bahasa, tanpa perlu dibuka ulang.",
 ]),
 ('img', 'reglages/{langue}.png', "Jendela {N:Réglages}: baris {N:Langue} ada di paling atas"),
 ('p', "Saat sebuah proyek terbuka, kamu juga bisa lewat menu **{N:Outils}**: sentuh baris yang diawali dengan “Bahasa editor”."),
 ('tip', "Terlanjur memilih bahasa yang tidak bisa kamu baca? Cari roda gigi ⚙ di kanan atas halaman awal, lalu sentuh **tombol pertama** di jendela kecil itu: daftar bahasa akan muncul lagi."),

 ('h2', "Yang berubah (dan yang tidak)", 'effet'),
 ('ul', [
  "**Yang berubah**: semua teks YopNext, termasuk nama-nama node.",
  "**Yang tidak berubah**: proyekmu. Nama objek, nama adegan, dan teks di game kamu tetap seperti yang kamu tulis.",
  "Proyek yang dibuat dalam satu bahasa bisa dibuka tanpa masalah dalam bahasa lain: tidak ada yang hilang.",
 ]),
 ('att', "Terjemahannya masih baru dan belum diperiksa oleh penutur asli. Ada kalimat yang aneh atau kata yang terpotong? Beri tahu kami di Discord Yop2D (tombol **Discord** di {N:Réglages}): akan kami perbaiki."),

 ('h2', "Di jendela yang sama", 'reglages'),
 ('ul', [
  "**{N:Taille}**: **{N:Petite}**, **{N:Normale}**, **{N:Grande}**, atau **{N:Très grande}**, untuk mengatur besar teks dan tombol YopNext. **{N:Petite}** memberi ruang paling luas untuk game-mu: ukuran ini dibuat untuk PC.",
  "**{N:Statistiques anonymes}**: hilangkan centangnya kalau kamu tidak mau mengirimnya.",
  "**{N:Guides}**: membuka halaman bantuan YopNext (tersedia dalam 13 bahasa).",
 ]),

 ('h2', "Langkah berikutnya", 'plus'),
 ('p', "Ingin menulis cerita? Baca [Mode Novel](guide:novel): sebuah cerita juga bisa ditulis dalam beberapa bahasa."),
]
