"""Guide « Les réglages d'un objet » (YopNext), en indonésien. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Pengaturan objek di YopNext"
MENU = "Pengaturan objek"
SOUS_TITRE = "Panduan · dengan tangkapan layar"
DESCRIPTION = "Jendela “Pengaturan” di YopNext, dalam 2D dan 3D: mengubah posisi, ukuran, gambar, warna, dan opasitas objek, bahannya, serta memberinya suara mesin."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi uji 254. Tangkapan layar dalam bahasa Inggris."
PIED = "YopNext · Pengaturan objek"
BLOCS = [
 ('h2', "Untuk apa", 'but'),
 ('p', "Setiap objek di adeganmu punya pengaturan sendiri: nama, posisi, ukuran, tampilan, cara bergerak. Semuanya ada di jendela **{N:Réglages}**, di sebelah kanan."),

 ('h2', "Membuka jendela", 'ouvrir'),
 ('ol', [
  "Sentuh objek di adegan, atau namanya di daftar **{N:Objets de la scène}** di kiri.",
  "Geser jari di jendela untuk melihat lanjutannya. Sentuh judul kuning untuk melipat atau membuka satu bagian.",
 ]),
 ('img', 'objet_1.jpg', "Di atas, nama objek. Di bawahnya, bagian {N:Place}, {N:Apparence}, {N:Comportement}, dan {N:Variables}"),
 ('tip', "Tidak ada yang perlu disetujui: setiap perubahan langsung terlihat di adegan."),

 ('h2', "Nama, gambar, dan tag", 'nom'),
 ('ul', [
  "**Pensil**: mengubah nama. Node yang memakai objek ini ikut berubah sendiri.",
  "**Ikon gambar**: memilih gambar lain, atau model lain dalam 3D. Objek tetap menyimpan posisi, pengaturan, dan nodenya.",
  "**Kuas** (dalam 2D): memperbaiki gambar dengan alat [Retus](guide:retouche).",
  "**{N:Tag}**: label untuk mengelompokkan objek, misalnya “musuh”. Satu node saja lalu bisa bekerja pada seluruh kelompok.",
 ]),
 ('img', 'objet_3.jpg', "Ikon gambar menyala: sentuh gambar di pita bawah, gambar itu menggantikan gambar objek"),

 ('h2', "{N:Place}", 'place'),
 ('ul', [
  "**{N:Position}**: letak bagian tengah objek. X dari kiri ke kanan, Y dari bawah ke atas.",
  "**{N:Largeur, hauteur}**: ukuran. Selama **rantai** kecil menyala, gambar tidak berubah bentuk. Matikan untuk mengubah satu angka saja.",
  "**{N:Rotation (degrés)}**: ketik sudutnya, atau geser penggesernya. 90 = seperempat putaran. Di 3D, dua baris lagi memiringkan objek: baca [Geser, putar, miringkan](guide:bandeau).",
  "**Z** (dalam 2D): siapa yang di depan. Angka terbesar digambar di depan; + dan − mengubahnya satu langkah.",
 ]),
 ('tip', "Lebih cepat dengan jari: tarik objek untuk memindahkannya, kotak kecil untuk ukuran, bulatan untuk memutarnya. Kolom angka dipakai agar tepat."),

 ('h2', "{N:Apparence}", 'apparence'),
 ('img', 'objet_2.jpg', "Bagian {N:Apparence} sebuah gambar, dalam 2D"),
 ('ul', [
  "**{N:Visible}**: hilangkan centang untuk menyembunyikan objek saat permainan dimulai. Node **{N:Montrer}** akan memunculkannya.",
  "**{N:Fixé à l'écran}** (dalam 2D): objek tetap di tempatnya walau kamera bergerak. Centang untuk skor atau tombol.",
  "**{N:Opacité}**: 100 % = normal, 0 % = tidak terlihat lagi.",
  "**{N:Miroir}** dan **{N:Tête en bas}** (dalam 2D): membalik gambar.",
  "**{N:Animation au repos}**: yang dimainkan objek saat diam, jika punya beberapa animasi.",
  "**{N:Couleur}**: mewarnai gambar. Dengan putih, gambar tetap berwarna asli.",
 ]),

 ('h2', "Objek 3D", 'trois-d'),
 ('img', 'objet_4.jpg', "Bentuk 3D: punya lebar, tinggi, dan kedalaman"),
 ('ul', [
  "**{N:Position}** punya kolom X dan Z. Untuk ketinggian, tarik **panah hijau** di adegan.",
  "Bentuk (kubus, bola...) punya tiga ukuran. Model punya **{N:Taille (%)}**: 200 = dua kali lebih besar.",
  "**{N:Fait de l'ombre}**: hilangkan centang untuk objek kecil yang banyak, permainan akan lebih lancar.",
 ]),

 ('h2', "{N:Matières} (dalam 3D)", 'matieres'),
 ('p', "Sentuh **bola mengilap** di samping ikon gambar. Di kiri kamu melihat objeknya: putar dengan jari, dan coba saat siang atau malam."),
 ('img', 'objet_5.jpg', "Bahan sebuah kubus"),
 ('ul', [
  "**{N:Modèle tout prêt}**: krom, emas, kaca, karet... Ini cara tercepat untuk memulai.",
  "**{N:Brillance}** dan **{N:Métal}**: dari buram sampai seperti cermin.",
  "**{N:Lumière propre}**: objek bersinar bahkan dalam gelap. **{N:Transparence}**: bisa dilihat tembus.",
  "**{N:Forme simple}** untuk bentuk, atau **{N:Comme dans le fichier}** untuk model: mengembalikan semuanya seperti semula.",
 ]),
 ('tip', "Untuk bentuk, bahan hanya mengubah objek ini. Untuk model, bahan mengubah semua objek yang memakai model itu."),

 ('h2', "Mesin, debu, dan jejak ban", 'moteur'),
 ('p', "Di bagian **{N:Comportement}**, sentuh **{N:Son du moteur...}** lalu pilih mesin: mobil, truk, motor, kart... Pengaturan lain akan muncul. **{N:▶ Écouter}** dan **{N:Accélérer}** langsung memperdengarkannya."),
 ('img', 'objet_6.jpg', "Jendela mesin: suara mengikuti kecepatan objek saat permainan"),
 ('p', "Dalam 3D, **{N:Poussière et traces...}** menambahkan tanah, asap, atau salju di bawah roda, dan jejak di tanah. **{N:Faire déraper}** menunjukkan hasilnya tanpa menjalankan permainan."),
 ('img', 'objet_7.jpg', "Pilihan debu"),
 ('p', "Pengaturan lain di bagian ini ada di panduan [Perilaku](guide:comportement)."),

 ('h2', "Membatalkan kesalahan", 'annuler'),
 ('p', "Di bagian atas layar, di samping tab, ada dua panah: **↶** membatalkan yang baru saja dilakukan, **↷** mengulanginya (mulai versi uji 259). Keduanya berfungsi di halaman **{N:Scène}** dan **{N:Nœuds}**, untuk variabel dan untuk cerita, hingga 60 kali berturut-turut."),
 ('p', "Setiap alat (musik, animasi, partikel…) punya panahnya sendiri. File yang dihapus (gambar, suara…) tidak kembali."),

 ('h2', "Kalau tidak berhasil", 'souci'),
 ('ul', [
  "**Objek tidak terlihat**: periksa apakah **{N:Visible}** dicentang, lalu apakah **{N:Opacité}** bukan 0 %.",
  "**Objek tertutup objek lain**: dalam 2D, beri **Z** yang lebih besar.",
  "**Gambar berubah bentuk**: nyalakan rantai sebelum mengubah ukuran.",
  "**Warnanya tidak benar**: gambar sedang diwarnai. Pilih putih untuk mengembalikan warnanya.",
  "**Sudut tidak berubah saat permainan**: itu sudut awal. Agar objek berputar, pakai node **{N:Tourner}**.",
 ]),

 ('h2', "Langkah berikutnya", 'plus'),
 ('p', "Untuk memberi objek nyawa atau poin, baca [Variabel](guide:variables). Untuk mengatur seluruh adegan, baca [Pengaturan adegan](guide:scene)."),
]
