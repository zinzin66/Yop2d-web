"""Guide « Retoucher une image » (YopD), en indonésien (mêmes blocs que fr.py)."""
TITRE = "Meretus gambar di YopD"
MENU = "Retus"
SOUS_TITRE = "Panduan · dengan tangkapan layar"
DESCRIPTION = "Di YopD, alat Retus memperbaiki cacat kecil pada gambar tanpa keluar dari engine: menghapus garis yang berlebih, membuat latar jadi transparan, mengecat ulang detail, memotong, membalik, mencerahkan."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopD, mulai versi uji 253. Tangkapan layar dalam bahasa Prancis."
PIED = "YopD · alat Retus"
BLOCS = [
 ('h2', "Apa gunanya", 'but'),
 ('p', "Gambar yang diimpor sering punya **cacat kecil**: garis yang berlebih, latar putih yang menutupi dekor, ruang kosong di sekitar karakter, warna yang terlalu gelap. Alat **{N:Retouche}** memperbaikinya **di dalam YopD**, dengan jari, tanpa aplikasi menggambar."),
 ('img', 'retouche_1.jpg', "Alat {N:Retouche}: gambar di kiri, bilah 7 alat di atasnya, pengaturan di kanan"),
 ('tip', "Kotak-kotak abu-abu di belakang gambar bukan bagian dari gambar: itu menunjukkan bagian yang **transparan**. Di dalam game, dekor akan terlihat di bagian itu."),

 ('h2', "1. Membuka gambar", 'ouvrir'),
 ('p', "Ada tiga jalan, pilih yang paling cocok untukmu:"),
 ('ul', [
  "**Dari adegan**: sentuh objek yang menampilkan salah satu gambarmu, lalu sentuh **ikon kuas** di bawah namanya, di jendela pengaturan objek.",
  "**Dari {N:Assets}**: buka folder **{N:Images}**, sentuh sebuah gambar, lalu **{N:Modifier}**.",
  "**Dari menu {N:Outils}**: sentuh **{N:Retouche...}**. Kalau tidak ada objek gambar yang dipilih, gambar-gambar kecil akan muncul: sentuh gambar yang ingin kamu retus.",
 ]),
 ('p', "Untuk pindah ke gambar lain tanpa menutup alat ini, sentuh **{N:Image...}** di kanan atas."),
 ('att', "Yang diretus adalah gambar **milik proyekmu** (yang sudah kamu impor). Gambar yang sangat besar diperkecil menjadi 2048 piksel per sisi."),

 ('h2', "2. Bergeser dan memperbesar", 'zoom'),
 ('ul', [
  "**Dua jari** direnggangkan atau dirapatkan: memperbesar dan memperkecil tampilan, dengan alat apa pun.",
  "Alat **{N:Main}**: satu jari menggeser gambar, tidak ada yang tergambar. Praktis untuk melihat-lihat dengan aman.",
  "Tombol bingkai (di kanan dua panah): melihat lagi **seluruh gambar**.",
 ]),
 ('img', 'retouche_3.jpg', "Dari sangat dekat, setiap piksel gambar terlihat: pas untuk membersihkan tepi"),
 ('tip', "Bilah alat mengganggumu? Pegang **pegangan tiga garisnya**, di kiri, lalu taruh di tempat lain."),

 ('h2', "3. Tujuh alat", 'outils'),
 ('ul', [
  "**{N:Main}**: menggeser gambar.",
  "**{N:Pinceau}**: mengecat dengan warna yang dipilih.",
  "**{N:Gomme}**: menghapus. Bagian yang dihapus menjadi transparan.",
  "**{N:Pipette}**: sentuh gambar untuk **mengambil warnanya**; alat sebelumnya kembali dengan sendirinya.",
  "**{N:Pot}**: sentuh satu area, area itu terisi warna.",
  "**{N:Fond}**: sentuh latar, latar itu menjadi **transparan**. Inilah alat untuk menghilangkan latar putih.",
  "**{N:Sélection}**: geser jarimu untuk membuat bingkai, lalu **{N:Rogner}** (hanya menyimpan isi bingkai), **{N:Effacer}**, atau **{N:Remplir}**. **{N:Tout}** memilih seluruh gambar.",
 ]),
 ('p', "Di bawah tombol-tombol atas, di kanan, halaman **{N:Outil}** hanya menampilkan pengaturan yang berguna untuk alat yang dipilih:"),
 ('ul', [
  "**{N:Couleur}**: 16 warna siap pakai, atau kode seperti `#F5D94A`. Cara termudah untuk meretus: **{N:Pipette}**, yang mengambil warna tepat di samping cacatnya.",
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

 ('h2', "5. Salah pun tidak apa-apa", 'annuler'),
 ('p', "**Panah kiri** membatalkan tindakan terakhir, **panah kanan** mengulanginya. Kamu bisa mundur sampai 30 tindakan."),
 ('tip', "Selama kamu belum menyentuh **{N:Enregistrer}**, gambar aslimu tidak berubah."),

 ('h2', "6. Menyimpan atau membuat salinan", 'enregistrer'),
 ('ul', [
  "**{N:Enregistrer}** **mengganti** gambar itu. Semua objek di game-mu yang menampilkannya langsung berubah.",
  "**{N:Copie}** menulis **gambar baru** di sampingnya (namanya berakhiran “salinan”) dan membiarkan yang lama tetap utuh. Praktis untuk membuat variasi: karakter yang sama dengan kaus lain.",
 ]),
 ('p', "Bintang kecil (*) di samping nama gambar berarti ada perubahan yang belum disimpan. Kalau kamu menutup saat itu, tanda silang minta disentuh sekali lagi."),
 ('att', "**{N:Enregistrer}** tidak bisa dibatalkan setelah alat ditutup. Kalau ragu, buat **{N:Copie}** dulu."),

 ('h2', "Tiga retus yang sering dilakukan", 'exemples'),
 ('ol', [
  "**Menghilangkan latar putih**: alat **{N:Fond}**, sentuh bagian putih. Kalau masih ada pinggiran terang, naikkan **{N:Tolérance}** sedikit lalu coba lagi, atau selesaikan dengan **{N:Gomme}** sambil diperbesar.",
  "**Menghapus garis yang berlebih**: perbesar dengan dua jari, **{N:Pipette}** pada warna di sampingnya, lalu **{N:Pinceau}** berukuran kecil. Di bagian tepi, lebih baik pakai **{N:Gomme}**.",
  "**Karakter terlalu kecil di dalam gambarnya**: halaman **{N:Image}**, **{N:Rogner le vide}**, lalu **{N:Enregistrer}**.",
 ]),

 ('h2', "Lebih jauh lagi", 'plus'),
 ('p', "Gambarmu sudah bersih? Hidupkan dengan [alat Animasi](guide:animation), atau ubah sebuah wajah menjadi [potret animasi](guide:portrait)."),
]
