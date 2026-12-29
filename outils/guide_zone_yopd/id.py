"""Guide « Zone de contact » (YopNext), langue id. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Mengatur area kontak sebuah objek"
MENU = "Area kontak"
SOUS_TITRE = "Panduan · dengan tangkapan layar"
DESCRIPTION = "Di YopNext, alat Area kontak menentukan bagian gambar yang benar-benar menyentuh gambar lain: persegi, lingkaran, garis tepi otomatis, atau titik manual. Tidak ada lagi sentuhan di ruang kosong sekitar gambar."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi uji 286."
PIED = "YopNext · Area kontak"
BLOCS = [

 ('h2', "Untuk apa", 'but'),
 ('p', "Sebuah gambar selalu berbentuk persegi panjang, tetapi lukisanmu tidak memenuhinya. **Area kontak** adalah bagian yang benar-benar menyentuh: bola berhenti di lukisan, bukan di ruang kosong sekitarnya. Kamu tidak perlu lagi menyembunyikan lingkaran tak terlihat di belakang karakter."),

 ('h2', "1. Membuka alat", 'ouvrir'),
 ('p', "Ada tiga jalan menuju layar yang sama (hanya di 2D):"),
 ('ul', [
  "Dari sebuah objek: sentuh objeknya, lalu ikon dengan titik di sudutnya, di bagian atas jendela **{N:Réglages}**. Tombol **{N:Zone de contact...}** juga ada di bagian **{N:Comportement}**.",
  "Dari menu: **{N:Outils}**, lalu **{N:Zone de contact...}**.",
  "Dari gambarmu: **{N:Outils}**, **{N:Assets...}**, sentuh sebuah gambar, lalu **{N:Zone}**.",
 ]),
 ('img', 'zone_1.jpg', "Ikon di kanan atas, dan tombol {N:Zone de contact...} di bagian {N:Comportement}"),

 ('h2', "2. Memilih bentuk", 'forme'),
 ('ul', [
  "**{N:Rectangle}**: tarik lingkaran putih. **{N:Serrer sur le dessin}** langsung memberi ukuran yang pas.",
  "**{N:Rond}**: pilihan terbaik untuk bola atau karakter bulat.",
  "**{N:Automatique}**: YopNext mengikuti garis tepi lukisan, tanpa bagian transparan. **{N:Simple}**, **{N:Moyen}**, atau **{N:Précis}** mengatur kehalusannya.",
  "**{N:À la main}**: kamu sendiri yang menaruh titiknya.",
 ]),
 ('img', 'zone_2.jpg', "{N:Automatique} mengikuti lukisan berbentuk L: bagian kosongnya tidak dihitung lagi"),
 ('tip', "Tidak perlu menyimpan: semuanya langsung tersimpan. Salah? Sentuh **↶**."),

 ('h2', "3. Menaruh titik secara manual", 'points'),
 ('p', "Mulai dengan **{N:Automatique}**, lalu sentuh **{N:Retoucher les points}**: kamu tinggal memperbaikinya."),
 ('ul', [
  "Geser sebuah titik untuk memindahkannya.",
  "Sentuh **+** kecil di antara dua titik untuk menambah satu titik.",
  "Pilih sebuah titik, lalu sentuh **{N:Enlever le point}**.",
  "Dengan dua jari kamu bisa memperbesar agar lebih teliti.",
 ]),
 ('img', 'zone_3.jpg', "Titik oranye adalah titik yang sedang dipindahkan"),

 ('h2', "4. Semua gambar atau satu objek saja?", 'qui'),
 ('p', "Area disimpan bersama gambarnya: semua objek yang menampilkannya ikut memakainya, itulah **{N:Cette image partout}**. Jika alat dibuka dari sebuah objek, kamu bisa memilih **{N:Cet objet seulement}**: yang lain tidak berubah."),

 ('h2', "5. Mencoba tanpa menjalankan game", 'essayer'),
 ('p', "Sentuh **{N:Essayer}**, lalu geser bola oranye ke lukisanmu: YopNext memberi tahu apakah bersentuhan. **{N:Faire tomber des balles}** menunjukkan bagaimana bola menggelinding di atasnya."),
 ('img', 'zone_4.jpg', "Bola oranye ada di area: bersentuhan"),

 ('h2', "Perlu diketahui", 'savoir'),
 ('ul', [
  "**Karakter platform**: lebih baik lingkaran atau persegi. Dengan garis tepi yang teliti, karakter bisa tersangkut di sudut kecil.",
  "**Karakter beranimasi**: satu area dipakai untuk semua gambarnya.",
  "**Gambar baru**: saat pertama kali kamu menaruhnya, YopNext memasang persegi yang pas di sekeliling lukisan. Gambar yang sudah dipakai di proyekmu tidak berubah.",
  "**Jari**: **{N:Au clic sur un objet}** selalu bereaksi di seluruh gambar.",
 ]),

 ('h2', "Jika tidak berhasil", 'souci'),
 ('ul', [
  "**Objek bisa ditembus**: objek diatur ke **{N:Décor (traversable)}**. Pilih **{N:Solide (ne bouge pas)}** di bagian **{N:Comportement}**.",
  "**Tidak terjadi apa-apa saat bersentuhan**: area hanya memberi bentuk. Node **{N:Quand se touchent}** yang memicu sesuatu.",
 ]),

 ('h2', "Langkah berikutnya", 'plus'),
 ('p', "Pilih cara objekmu bergerak dengan [perilaku](guide:comportement), atau hapus latar gambarmu dengan [Retus](guide:retouche)."),
]
