"""Guide « Boutons et interface » (YopD), en indonésien. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Tombol, penggeser, dan bar: antarmuka di YopD"
MENU = "Tombol dan antarmuka"
SOUS_TITRE = "Panduan · dengan tangkapan layar"
DESCRIPTION = "Menempatkan dan mengatur elemen antarmuka YopD: tombol dengan teks, penggeser, sakelar, bar progres, warna dan gayanya, dengan tangkapan layar."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopD, mulai versi uji 254."
PIED = "YopD · Tombol dan antarmuka"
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
 ('p', "Mulai versi uji 260, elemen lain juga punya tombol **{N:Style...}**, dengan pengaturannya sendiri:"),
 ('ul', [
  "**{N:Barre de progression}**: bingkai, sudut membulat, dan **{N:Image}**: bar menjadi gambarmu, yang terbuka sedikit demi sedikit.",
  "**{N:Interrupteur}** dan **{N:Curseur}**: bingkai, sudut membulat, **{N:Couleur de la piste}**, dan **{N:Couleur du rond}**.",
  "**{N:Case à cocher}**: bingkai, sudut membulat, dan **{N:Couleur du signe}**.",
  "**{N:Étoiles}**: **{N:Étoiles vides}** dan **{N:Image}**, untuk mengganti bintang dengan gambarmu.",
  "**{N:Joystick}**: **{N:Couleur de la boule}**, **{N:Image du socle}**, dan **{N:Image de la boule}**.",
  "**{N:Bouton d'action}**: warna teks, font, bingkai, **{N:Texte (vide = auto)}**, dan gambar.",
 ]),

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
  "**Tidak ada tombol untuk gaya**: perbarui YopD (versi uji 260 atau lebih baru). Tombol ini tidak ada di adegan 3D.",
 ]),

 ('h2', "Langkah berikutnya", 'plus'),
 ('p', "Untuk posisi, ukuran, dan opasitas, baca [Pengaturan objek](guide:objet). Untuk mengingat skor atau pilihan, baca [Variabel](guide:variables)."),
]
