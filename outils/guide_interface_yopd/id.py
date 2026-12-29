"""Guide « Boutons et interface » (YopNext), en indonésien. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Tombol, penggeser, dan bar: antarmuka di YopNext"
MENU = "Tombol dan antarmuka"
SOUS_TITRE = "Panduan · dengan tangkapan layar"
DESCRIPTION = "Menempatkan dan mengatur elemen antarmuka YopNext: tombol dengan teks, penggeser, sakelar, bar progres, warna dan gayanya, dengan tangkapan layar."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi uji 254."
PIED = "YopNext · Tombol dan antarmuka"
BLOCS = [
 ('h2', "Untuk apa", 'but'),
 ('p', "Elemen antarmuka adalah yang disentuh atau dibaca pemain di layar: tombol, penggeser, bar nyawa, penghitung."),

 ('h2', "Menempatkan elemen", 'poser'),
 ('ol', [
  "Di adegan 2D, sentuh **{N:+ Ajouter}**.",
  "Pilih elemen, misalnya **{N:Bouton avec texte}**, **{N:Curseur}**, **{N:Interrupteur}**, **{N:Case à cocher}**, atau **{N:Barre de progression}**.",
  "Tarik ke tempatnya, lalu atur di jendela **{N:Réglages}**, di sebelah kanan.",
 ]),
 ('tip', "Jika kamera bergerak di game kamu, centang **{N:Fixé à l'écran}**: elemen tetap di tempatnya di layar."),

 ('h2', "Mengatur tombol", 'bouton'),
 ('img', 'interface_1.jpg', "Pengaturan tombol, di bagian {N:Apparence}"),
 ('ul', [
  "**{N:Le texte}**: tulisan di atasnya. Tombol **{N:Modifier le texte...}** membuka jendela besar, dijelaskan di [Teks](guide:texte).",
  "**{N:Bouton ON / OFF}**: pada Ya, tombol tetap tertekan, seperti sakelar.",
  "**{N:Couleur}**: warna tombol.",
 ]),

 ('h2', "Mengubah gaya", 'style'),
 ('p', "Di bawah warna, tombol **{N:Style...}** membuka jendela kecil."),
 ('img', 'interface_2.jpg', "Jendela gaya sebuah tombol"),
 ('ul', [
  "**{N:Couleur du texte}**: **{N:Auto}** memilih sendiri huruf terang atau gelap.",
  "**{N:Police}**: jenis huruf teksnya.",
  "**{N:Couleur du cadre}**: garis di sekeliling tombol. Dengan ketebalan 0, tidak ada garis.",
  "**Sudut membulat**: dari persegi sampai bulat penuh.",
  "**{N:Image}**: gambar di dalam tombol, di samping teks, di atasnya, atau sendirian.",
 ]),
 ('p', "**{N:Style de départ}** mengembalikan semuanya seperti semula."),
 ('tip', "Joystick dan tombol aksi juga punya **{N:Style...}** (mulai versi uji 260): warna, gambar alas dan bola, teks dan gambar tombol."),

 ('h2', "Mengubah joystick dan tombol pemain", 'hud'),
 ('p', "YopNext menampilkan sendiri sebuah joystick dan tombol lompat. Untuk memakai milikmu, buat **HUD**: adegan yang diletakkan di atas permainan."),
 ('img', 'interface_5.jpg', "Joystick dan dua tombol dengan warna kita, di atas permainan 3D"),
 ('ol', [
  "Buat **adegan 2D** (walaupun permainanmu 3D) dan beri nama `HUD`.",
  "Tambahkan **{N:Joystick}** dan satu atau beberapa **{N:Bouton d'action}**. Letakkan di mana pun kamu mau.",
  "Untuk setiap tombol, pilih tugasnya di **{N:Ce bouton fait}**: **{N:Saut}**, **{N:Action}**...",
  "Ketuk **{N:Style...}** untuk mengubah warna, gambar, dan teks.",
  "Di adegan permainan, tambahkan dua node ini:",
 ]),
 ('img', 'prendre/{langue}/hud.png', "HUD terbuka bersama permainan"),
 ('p', "Joystick dan tombol YopNext menghilang: milikmu menggantikannya. Node **{N:Bouton appuyé}**, diatur ke **{N:Action}**, menjalankan apa pun yang kamu mau. Contoh: [Mengambil dan melempar objek](guide:prendre)."),
 ('tip', "Taruh juga skor atau bar nyawa di HUD ini: semuanya tetap di layar."),

 ('h2', "Penggeser atau bar", 'curseur'),
 ('p', "**{N:Départ, min, max}**: nilai saat game dimulai, yang terkecil, dan yang terbesar."),
 ('img', 'interface_3.jpg', "Penggeser yang mulai dari 25, antara 0 dan 100"),

 ('h2', "Memilih warna", 'couleur'),
 ('p', "Ambil warna siap pakai, geser jari di kotak besar, atau tulis kodenya. Pipet mengambil warna dari adegan."),
 ('img', 'interface_4.jpg', "Pilihan warna, dibuka dari {N:Couleur}"),

 ('h2', "Menghubungkannya dengan node", 'noeuds'),
 ('ul', [
  "**{N:Au clic sur un objet}**: pemain menyentuh tombol.",
  "**{N:Quand un élément d'interface change}**: pemain mengubah sakelar, kotak centang, atau penggeser.",
  "**{N:Valeur d'un objet}**, diatur ke **{N:Progression}**: membaca nilai penggeser atau bar.",
  "**{N:Modifier la progression}**: mengisi atau mengosongkan bar.",
 ]),

 ('h2', "Kalau tidak berhasil", 'souci'),
 ('ul', [
  "**Tombol tidak melakukan apa-apa**: perlu node **{N:Au clic sur un objet}**.",
  "**Tombol tertutup**: beri **Z** yang lebih besar.",
  "**Tidak ada tombol untuk gaya**: adegannya 3D.",
 ]),

 ('h2', "Langkah berikutnya", 'plus'),
 ('p', "Untuk posisi, ukuran, dan opasitas, baca [Pengaturan objek](guide:objet). Untuk mengingat skor atau pilihan, baca [Variabel](guide:variables)."),
]
