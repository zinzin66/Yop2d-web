"""Guide « Retoucher une image » (YopNext), en indonésien (mêmes blocs que fr.py)."""
TITRE = "Meretus gambar di YopNext"
MENU = "Retus"
SOUS_TITRE = "Panduan · dengan tangkapan layar"
DESCRIPTION = "Di YopNext, alat Retus memperbaiki cacat kecil pada gambar tanpa keluar dari engine: menghapus garis yang berlebih, membuat latar jadi transparan, mengecat ulang detail, memotong, membalik, mencerahkan. Di sini kamu juga bisa menggambar pixel art, gambar demi gambar."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi uji 279. Tangkapan layar dalam bahasa Prancis."
PIED = "YopNext · alat Retus"
BLOCS = [
 ('h2', "Apa gunanya", 'but'),
 ('p', "Gambar yang diimpor sering punya **cacat kecil**: garis yang berlebih, latar putih yang menutupi dekor, ruang kosong di sekitar karakter, warna yang terlalu gelap. Alat **{N:Retouche}** memperbaikinya **di dalam YopNext**, dengan jari, tanpa aplikasi menggambar."),
 ('img', 'retouche_1.jpg', "Alat {N:Retouche}: gambar di kiri, bilah 8 alat di atasnya, pengaturan di kanan"),
 ('tip', "Kotak-kotak abu-abu di belakang gambar bukan bagian dari gambar: itu menunjukkan bagian yang **transparan**. Di dalam game, dekor akan terlihat di bagian itu."),

 ('h2', "1. Membuka gambar", 'ouvrir'),
 ('p', "Ada tiga jalan, pilih yang paling cocok untukmu:"),
 ('ul', [
  "**Dari adegan**: sentuh objek yang menampilkan salah satu gambarmu, lalu sentuh **ikon kuas** di bawah namanya, di jendela pengaturan objek.",
  "**Dari {N:Assets}**: buka folder **{N:Images}**, sentuh sebuah gambar, lalu **{N:Modifier}**.",
  "**Dari menu {N:Outils}**: sentuh **{N:Retouche...}**. Kalau tidak ada objek gambar yang dipilih, gambar-gambar kecil akan muncul: sentuh gambar yang ingin kamu retus.",
 ]),
 ('p', "Untuk pindah ke gambar lain tanpa menutup alat ini, sentuh **ikon folder** di kanan atas. **Lembar dengan tanda +** di sebelahnya memulai gambar baru."),
 ('att', "Yang diretus adalah gambar **milik proyekmu** (yang sudah kamu impor). Gambar yang sangat besar diperkecil menjadi 2048 piksel per sisi."),

 ('h2', "2. Bergeser dan memperbesar", 'zoom'),
 ('ul', [
  "**Dua jari** direnggangkan atau dirapatkan: memperbesar dan memperkecil tampilan, dengan alat apa pun.",
  "Alat **{N:Main}**: satu jari menggeser gambar, tidak ada yang tergambar. Praktis untuk melihat-lihat dengan aman.",
  "Tombol bingkai (di kanan dua panah): melihat lagi **seluruh gambar**.",
 ]),
 ('img', 'retouche_3.jpg', "Dari sangat dekat, setiap piksel gambar terlihat: pas untuk membersihkan tepi"),
 ('tip', "Bilah alat mengganggumu? Pegang **pegangan tiga garisnya**, di kiri, lalu taruh di tempat lain."),

 ('h2', "3. Delapan alat", 'outils'),
 ('ul', [
  "**{N:Main}**: menggeser gambar.",
  "**{N:Pinceau}**: mengecat dengan warna yang dipilih.",
  "**{N:Gomme}**: menghapus. Bagian yang dihapus menjadi transparan.",
  "**{N:Formes}**: menggambar **garis**, **persegi panjang**, atau **lingkaran**. Pilih bentuknya di bagian atas jendela, tarik dengan jari, lalu lepas. **{N:Contour}**: hanya tepinya. **{N:Plein}**: terisi penuh.",
  "**{N:Pipette}**: sentuh gambar untuk **mengambil warnanya**; alat sebelumnya kembali dengan sendirinya.",
  "**{N:Pot}**: sentuh satu area, area itu terisi warna.",
  "**{N:Fond}**: sentuh latar, latar itu menjadi **transparan**. Inilah alat untuk menghilangkan latar putih.",
  "**{N:Sélection}**: geser jarimu untuk membuat bingkai, lalu **{N:Rogner}** (hanya menyimpan isi bingkai), **{N:Effacer}**, atau **{N:Remplir}**. **{N:Tout}** memilih seluruh gambar. **{N:Copier}** atau **{N:Couper}**, lalu **{N:Coller}**: geser potongannya ke tempat yang kamu mau, bahkan ke gambar lain, dan sentuh di sampingnya untuk meletakkannya.",
 ]),
 ('img', 'retouche_7.jpg', "Alat {N:Formes}: bentuk terlihat selama ditarik, dan ukurannya tertulis di kanan (di sini 12 × 12)"),
 ('p', "Di bawah tombol-tombol atas, di kanan, halaman **{N:Outil}** hanya menampilkan pengaturan yang berguna untuk alat yang dipilih:"),
 ('ul', [
  "**{N:Couleur}**: sentuh tombolnya untuk membuka jendela warna, sentuh warna siap pakai, atau tulis kode seperti `#F5D94A`. Cara termudah untuk meretus: **{N:Pipette}**, yang mengambil warna tepat di samping cacatnya.",
  "**{N:Taille}**: dari 1 piksel (detail kecil) sampai 200 piksel (area besar). Tombol **−** dan **+** mengubah ukuran selangkah demi selangkah.",
  "**{N:Opacité}**: pada 100, goresan menutupi semuanya; lebih rendah, yang ada di bawahnya masih terlihat.",
  "**{N:Bord net}** / **{N:Bord doux}**: sentuh tombolnya untuk berganti. Tajam untuk pixel art, lembut untuk gambar yang halus.",
  "**{N:Tolérance}** (untuk {N:Pot} dan {N:Fond}): pada 0, hanya warna yang persis sama yang diambil; lebih tinggi, warna yang mirip juga. Naikkan kalau latarnya tidak satu warna saja.",
  "**{N:Zone touchée}** / **{N:Toute l'image}**: mengisi hanya area yang kamu sentuh, atau semua tempat berwarna itu sekaligus.",
 ]),

 ('h2', "4. Mengubah seluruh gambar", 'image'),
 ('p', "Sentuh **{N:Image}** (di samping **{N:Outil}**) untuk pengaturan yang mengenai seluruh gambar:"),
 ('img', 'retouche_2.jpg', "Halaman {N:Image}"),
 ('ul', [
  "**{N:Miroir}**: membalik gambar dari kiri ke kanan. **{N:Tête en bas}**: dari atas ke bawah.",
  "**{N:Tourner}**: seperempat putaran.",
  "**{N:Rogner le vide}**: membuang ruang kosong transparan di sekelilingnya. Objek lalu berukuran sama dengan gambar aslinya, dan sentuhannya lebih tepat.",
  "**{N:Clarté}**, **{N:Contraste}**, **{N:Saturation}**: geser penggesernya, hasilnya langsung terlihat. **{N:Valider}** menyimpannya, **{N:Remettre}** mengembalikan seperti semula.",
 ]),

 ('p', "Untuk **mengganti satu warna di semua tempat** tanpa mengecat ulang, sentuh **{N:Remplacer une couleur...}**:"),
 ('img', 'retouche_8.jpg', "Warna merah pada hati akan menjadi putih, di satu gambar atau di seluruh animasi"),
 ('ol', [
  "**{N:Cette couleur}**: sentuh warna yang ingin diganti pada gambar.",
  "**{N:devient}**: sentuh kotak warna, atau warna lain pada gambar. Sentuh kotaknya sekali lagi untuk membuka jendela warna.",
  "**{N:Cette image}** mengubah gambar yang terbuka. Dalam animasi, tombol di sebelahnya mengubah **semua gambar** sekaligus dan langsung menyimpannya.",
 ]),
 ('tip', "Tidak suka hasilnya? Sentuh panah ke kiri sekali saja, dan semuanya kembali, bahkan untuk seluruh animasi."),

 ('h2', "5. Salah pun tidak apa-apa", 'annuler'),
 ('p', "**Panah kiri** membatalkan tindakan terakhir, **panah kanan** mengulanginya. Kamu bisa mundur sampai 30 tindakan."),
 ('tip', "Selama kamu belum menyentuh **{N:Enregistrer}**, gambar aslimu tidak berubah."),

 ('h2', "6. Menyimpan atau membuat salinan", 'enregistrer'),
 ('ul', [
  "**{N:Enregistrer}** **mengganti** gambar itu. Semua objek di game-mu yang menampilkannya langsung berubah.",
  "**{N:Dupliquer}** menulis **gambar baru** di sampingnya (namanya berakhiran “salinan”) dan membiarkan yang lama tetap utuh. Praktis untuk membuat variasi: karakter yang sama dengan kaus lain.",
 ]),
 ('p', "Bintang kecil (*) di samping nama gambar berarti ada perubahan yang belum disimpan. Kalau kamu menutup saat itu, tanda silang minta disentuh sekali lagi."),
 ('att', "**{N:Enregistrer}** tidak bisa dibatalkan setelah alat ditutup. Kalau ragu, sentuh **{N:Dupliquer}** dulu."),

 ('h2', "7. Menggambar pixel art", 'pixel'),
 ('p', "Sentuh **{N:Outils}**, lalu **{N:Pixel art...}**. Ini alat yang sama, sudah disiapkan untuk menggambar **titik demi titik**. Pilih **{N:Nouveau dessin}** atau **{N:Nouvelle animation}** dengan sisi 16, 32, atau 64 piksel."),
 ('img', 'retouche_4.jpg', "{N:Pixel art...}: memilih ukuran gambar, atau membuka gambar proyek"),
 ('ul', [
  "**{N:Pixel art}**: kuas persegi tanpa kabur. Menyala sendiri pada gambar kecil (sisi paling besar 64 piksel).",
  "**{N:Grille}**: melihat setiap kotak gambar.",
  "**{N:Miroir}**: yang kamu gambar juga muncul di sisi lain. **↔**: kiri dan kanan. **↕**: atas dan bawah. **+**: keduanya.",
  "**{N:Pixels nets}**: di dalam game, gambar yang diperbesar tetap berupa kotak yang tajam, tidak menjadi buram. Sudah menyala untuk gambar baru.",
 ]),
 ('tip', "Mulailah dari yang kecil: 16 × 16 untuk koin atau hati, 32 × 32 untuk karakter."),
 ('att', "Gambar baru hanya ada di proyekmu setelah **{N:Enregistrer}**. Kamu menemukannya di **{N:Assets}**, folder **{N:Images}**."),

 ('h2', "8. Membuat animasi", 'animer'),
 ('p', "Di kiri, panel **{N:Images}** menampilkan gambar-gambar animasi dari atas ke bawah. Kalau gambarnya hanya satu, sentuh tab di tepi untuk membukanya, lalu **+**, dan beri dua nama: karakter dan animasi. Animasi bernama “walk” atau “jump” diputar sendiri pada saat yang tepat."),
 ('img', 'retouche_5.jpg', "Panel {N:Images} di kiri. Gambar sebelumnya tampak tembus pandang di belakang gambar"),
 ('ul', [
  "Sentuh gambar mini untuk menggambar gambar itu. Gambar yang kamu tinggalkan **tersimpan sendiri**.",
  "**+**: menambah salinan gambar tepat sesudahnya. Ubah sedikit gambarnya, lalu ulangi.",
  "**Tahan jarimu** pada gambar mini untuk memindahkannya.",
  "**▶**: melihat animasi. **Dua kotak**: melihat gambar sebelumnya secara tembus pandang, supaya gambar berikutnya pas.",
  "**•••**: **{N:Copier}**, **{N:Coller}**, **{N:Image vide}**, **{N:Supprimer}**, **{N:Vitesse}**, dan **{N:Poser dans la scène}**.",
 ]),

 ('h2', "9. Memakai palet warna", 'palette'),
 ('p', "Pixel art yang bagus sering memakai **sedikit warna**. Sentuh **ikon palet** di samping kode warna."),
 ('img', 'retouche_6.jpg', "Jendela kecil palet"),
 ('ul', [
  "**{N:Fichier...}**: mengimpor palet `.hex`, `.gpl`, `.pal`, atau `.txt`. Situs [Lospec](https://lospec.com/palette-list) punya banyak.",
  "**{N:Depuis l'image}**: membuat palet dari warna-warna gambar.",
  "**{N:+ Ma couleur}** dan **{N:Enlever}**: menambah warna yang dipilih, atau menghapus satu.",
  "**{N:Mettre l'image dans ces couleurs}**: setiap piksel mengambil warna terdekat di palet. Panah ke kiri membatalkannya.",
 ]),

 ('h2', "10. Menggambar di lapisan", 'calques'),
 ('p', "**Lapisan** adalah lembar bening di atas gambarmu. Taruh badan di satu lembar dan mata di lembar lain: kamu bisa mengulang mata tanpa merusak badan. Ketuk **ikon lembar bertumpuk**, di sebelah **{N:Image}**."),
 ('img', 'retouche_9.jpg', "Tiga lapisan: badan, mata, dan mahkota. Kita menggambar di lapisan yang berwarna biru"),
 ('ul', [
  "**+**: menambah lembar kosong di atasnya. Kamu langsung menggambar di situ. Satu gambar punya paling banyak 16 lapisan, lebih sedikit kalau gambarnya sangat besar.",
  "**Ketuk sebuah lapisan** untuk menggambar di situ. Ketuk sekali lagi untuk mengganti namanya.",
  "**Mata**: menyembunyikan atau menampilkan lapisan. Lapisan yang tersembunyi tidak bisa digambari.",
  "**Tombol di bawah**, dari kiri ke kanan: tambah, gandakan, naikkan, turunkan, **gabungkan** dengan lapisan di bawahnya, hapus.",
  "**{N:Opacité}**: membuat seluruh lapisan lebih atau kurang transparan.",
 ]),
 ('p', "Di halaman **{N:Image}**, **{N:Miroir}**, **{N:Tourner}**, **{N:Rogner le vide}**, dan **{N:Remplacer une couleur...}** mengubah **semua lapisan**. **{N:Clarté}**, **{N:Contraste}**, dan **{N:Saturation}** hanya mengubah lapisan yang dipilih."),
 ('tip', "Dalam animasi, setiap gambar punya lapisannya sendiri. Tombol **+** di panel **{N:Images}** menyalin gambar beserta lapisannya: tinggal gerakkan yang berubah."),
 ('p', "Di dalam game, yang terlihat hanya **satu gambar**: semua lapisan yang digabung, tanpa yang kamu sembunyikan. Ketuk **{N:Enregistrer}**: lapisanmu disimpan terpisah dan muncul lagi saat gambar dibuka kembali."),

 ('h2', "Tiga retus yang sering dilakukan", 'exemples'),
 ('ol', [
  "**Menghilangkan latar putih**: alat **{N:Fond}**, sentuh bagian putih. Kalau masih ada pinggiran terang, naikkan **{N:Tolérance}** sedikit lalu coba lagi, atau selesaikan dengan **{N:Gomme}** sambil diperbesar.",
  "**Menghapus garis yang berlebih**: perbesar dengan dua jari, **{N:Pipette}** pada warna di sampingnya, lalu **{N:Pinceau}** berukuran kecil. Di bagian tepi, lebih baik pakai **{N:Gomme}**.",
  "**Karakter terlalu kecil di dalam gambarnya**: halaman **{N:Image}**, **{N:Rogner le vide}**, lalu **{N:Enregistrer}**.",
 ]),

 ('h2', "Lebih jauh lagi", 'plus'),
 ('p', "Gambarmu sudah bersih? Hidupkan dengan [alat Animasi](guide:animation), atau ubah sebuah wajah menjadi [potret animasi](guide:portrait)."),
]
