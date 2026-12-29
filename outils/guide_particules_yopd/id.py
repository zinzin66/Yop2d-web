"""Guide "Create your own particle effects" for YopNext, in Indonesian (same blocks as en.py). Translated by Claude, not proofread."""
TITRE = "Membuat efek partikelmu sendiri"
MENU = "Efek partikel"
SOUS_TITRE = "Panduan · api, salju, percikan, sihir… dalam 2D dan 3D"
DESCRIPTION = "Dengan alat Partikel di YopNext, kamu membuat efekmu sendiri tanpa menulis apa pun: mulai dari sebuah contoh (api, asap, salju, ledakan…), atur dengan penggeser sambil melihat hasilnya langsung, lalu taruh di adegan atau jalankan dengan sebuah node. Dalam 2D dan 3D."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi uji 247 (alat ini ada sejak versi uji 235, 3D sejak versi uji 243). Tangkapan layar dalam bahasa Prancis."
PIED = "YopNext · membuat efek partikelmu sendiri"
BLOCS = [
 ('h2', "Apa itu partikel?", 'quoi'),
 ('p', "Efek partikel adalah **satu gambar kecil yang diulang puluhan kali**, yang bergerak, membesar, berubah warna, lalu menghilang. Dengan gambar nyala api yang naik, jadilah api. Dengan butiran salju yang turun, jadilah salju. Dengan bintang yang terbang ke segala arah, jadilah percikan sihir."),
 ('p', "Di YopNext, kamu membuat efek di alat tersendiri, **tanpa menulis apa pun**: kamu menggeser penggeser dan langsung melihat hasilnya."),

 ('h2', "1. Membuka alatnya", 'ouvrir'),
 ('ol', [
  "Buka sebuah proyek, lalu sentuh **{N:Outils}** di bilah atas.",
  "Sentuh **{N:Particules...}**: jendela **{N:Particules}** terbuka.",
 ]),
 ('img', 'particules_1.jpg', "Jendela {N:Particules}: contoh-contoh di kiri, pratinjau di tengah, pengaturan di kanan"),
 ('ul', [
  "**Di kiri**, ada **{N:Modèles}** dan, di bawahnya, **{N:Mes effets}** (efek yang sudah kamu simpan).",
  "**Di tengah**, ada **{N:Aperçu en direct}**: efekmu hidup di depan matamu.",
  "**Di kanan**, ada pengaturan, dalam dua halaman: **{N:Mouvement}** dan **{N:Apparence}**.",
 ]),
 ('tip', "Di ponsel yang dipegang tegak, bagian-bagian yang sama disusun dari atas ke bawah: pratinjau di atas, contoh-contoh dan pengaturan di bawahnya."),

 ('h2', "2. Mulai dari sebuah contoh", 'modeles'),
 ('p', "Ada **12 contoh**. Setiap tombol menampilkan efeknya **dalam ukuran kecil dan bergerak**: kamu melihat apa yang kamu pilih sebelum menyentuhnya."),
 ('ul', [
  "Efek **yang terus berlangsung**: {N:Feu}, {N:Fumée}, {N:Étincelles}, {N:Magie}, {N:Neige}, {N:Bulles}, {N:Pluie}, {N:Cœurs}.",
  "Efek **sekali sembur**: {N:Explosion}, {N:Confettis}, {N:Poussière}, {N:Étoiles}.",
 ]),
 ('p', "Sentuh sebuah contoh: pratinjau langsung menampilkannya. Kamu boleh memakainya apa adanya atau mengubahnya sepenuhnya."),

 ('h2', "3. Mengatur gerakan", 'mouvement'),
 ('p', "Di halaman **{N:Mouvement}**, setiap baris punya penggeser dan dua tombol, **–** dan **+**, untuk mengatur dengan teliti:"),
 ('ul', [
  "**{N:Quantité}**: partikelnya sedikit atau banyak.",
  "**{N:Vitesse}**: partikel berangkat pelan-pelan atau sangat cepat.",
  "**{N:Direction}**: ke atas, ke bawah, ke kiri, ke kanan…",
  "**{N:Étalement}**: semburan yang sempit, berbentuk kipas, atau ke segala arah (360°).",
  "**{N:Durée de vie}**: berapa lama sebuah partikel tetap terlihat.",
  "**{N:Poids}**: partikel jatuh kembali (seperti percikan api) atau naik (seperti asap).",
  "**{N:Zone de départ}**: semua partikel lahir di titik yang sama, atau di area yang lebar (misalnya untuk hujan di seluruh layar).",
 ]),
 ('tip', "Di bawah pratinjau: **{N:Sans arrêt}** menampilkan efek yang terus berlangsung, **{N:Une salve}** menampilkan satu semburan saja, **{N:Rejouer}** memutarnya lagi, dan **{N:Fond}** mengganti latar supaya efek yang terang atau gelap terlihat jelas."),

 ('h2', "4. Mengatur tampilan", 'apparence'),
 ('img', 'particules_2.jpg', "Halaman {N:Apparence}: gambar, ukuran, kepekatan, warna"),
 ('ul', [
  "**{N:Choisir une image...}**: gambar yang diulang-ulang (lihat langkah berikutnya).",
  "**{N:Taille au départ}** dan **{N:Taille à la fin}**: nyala api lahir besar dan berakhir kecil; asap sebaliknya.",
  "**{N:Opacité}**: partikel yang terlihat jelas, atau hampir tembus pandang.",
  "**{N:Couleur au départ}** dan **{N:Couleur à la fin}**: setiap partikel berubah dari warna pertama ke warna kedua selama hidupnya (kuning lalu merah untuk api).",
  "**{N:Lumineux}**: partikel saling bertumpuk dan bersinar, cocok untuk api dan sihir. Matikan untuk asap atau debu.",
  "**{N:Tourne}**: setiap partikel berputar di tempatnya.",
  "**{N:Couleurs au hasard}**: setiap partikel mendapat warna yang berbeda, seperti konfeti.",
 ]),

 ('h2', "5. Memilih gambar partikel", 'image'),
 ('p', "Sentuh **{N:Choisir une image...}**. Menu di bagian paling atas menunjukkan dari mana gambar yang ditampilkan berasal:"),
 ('ul', [
  "**{N:Images fournies avec YopNext (libres de droits)}**: beberapa bentuk sederhana dan 34 gambar yang sudah ada di dalam YopNext.",
  "**Tema dari modul yang terpasang**: misalnya modul **Partikel** (50 gambar: daun, butiran salju, tetesan, bintang, kilau cahaya, hati, not musik…), yang dikelompokkan dalam empat tema.",
  "**{N:Plus d'images (Modules)...}**: membawamu ke tab **{N:Modules}** di halaman awal untuk memasang yang lain. Simpan dulu efekmu.",
 ]),
 ('img', 'particules_3.jpg', "Memilih gambar: di sini, tema “Cahaya” dari modul Partikel"),
 ('p', "Di bagian paling bawah, **{N:Mes images}** menawarkan gambar-gambar proyekmu, dan **{N:Importer...}** mengambil gambar dari perangkatmu."),
 ('tip', "Gambar putih adalah yang paling praktis: warnanya persis mengikuti warna yang kamu pilih. Gambar yang sudah berwarna tetap memakai warnanya, bercampur dengan warna efek."),
 ('p', "Gambar yang dipilih **disalin ke dalam efekmu**: setelah itu kamu boleh menghapus modulnya atau gambar proyeknya, dan efeknya tetap berjalan."),

 ('h2', "6. Menyimpan dan menaruh di adegan", 'enregistrer'),
 ('ol', [
  "Ketik sebuah nama di kotak kiri atas (misalnya “Api unggun”).",
  "Sentuh **{N:Enregistrer}**: efeknya muncul di **{N:Mes effets}**.",
  "Sentuh **{N:Poser dans la scène}**: sebuah objek **{N:Particules}** yang membawa efekmu ditambahkan ke adegan. Pindahkan ke mana pun kamu mau.",
 ]),
 ('p', "**{N:Nouveau}** memulai lagi dari efek yang baru; **{N:Supprimer}** menghapus efek yang dipilih dari daftar (harus disentuh dua kali, supaya tidak terhapus tanpa sengaja)."),
 ('p', "Nanti, untuk mengubah efek yang sudah ditaruh: sentuh objeknya di adegan lalu, di Inspektur, baris **{N:Effet}** memungkinkanmu memilih efek lain dan **{N:Régler cet effet...}** membuka lagi alatnya untuk efek itu. Setelah **{N:Enregistrer}**, objek di adegan memakai pengaturan yang baru."),

 ('h2', "7. Menjalankan efek dengan node", 'noeuds'),
 ('p', "Objek yang ditaruh di adegan memainkan efeknya terus-menerus. Untuk efek yang muncul **pada saat tertentu**, pakailah dua node. Efek-efekmu ditawarkan di daftarnya, di samping efek bawaan YopNext."),
 ('ul', [
  "**{N:Particules}**: menyalakan efek yang terus berlangsung pada sebuah objek (obor yang menyala, mesin roket).",
  "**{N:Salve de particules}**: melepaskan satu semburan di tempat objek berada (ledakan, bintang-bintang saat koin diambil).",
 ]),
 ('p', "Contoh: bintang-bintang saat sang pahlawan mengambil koin."),
 ('ol', [
  "Di alatnya, pilih contoh {N:Étoiles}, atur, beri nama, lalu sentuh **{N:Enregistrer}**.",
  "Buka node milik koin.",
  "Setelah kejadian yang terpicu saat sang pahlawan menyentuh koin, tambahkan node **{N:Salve de particules}**.",
  "Di pengaturan node itu, pilih efekmu dari daftar.",
 ]),
 ('tip', "Efek sekali sembur ({N:Explosion}, {N:Confettis}, {N:Poussière}, {N:Étoiles}) cocok dengan **{N:Salve de particules}**. Efek yang terus berlangsung ({N:Feu}, {N:Neige}, {N:Pluie}…) cocok dengan objek atau node **{N:Particules}**."),

 ('h2', "8. Bagaimana dengan 3D?", 'trois-d'),
 ('p', "Alatnya **sama saja**. Kalau adeganmu 3D, pratinjaunya juga 3D: geser jarimu di atasnya untuk **berputar mengelilingi efek**."),
 ('img', 'particules_4.jpg', "Alat yang sama di adegan 3D: kamu berputar mengelilingi efek dengan jari"),
 ('p', "Ada dua pengaturan tambahan di halaman **{N:Mouvement}**:"),
 ('ul', [
  "**{N:Avant / arrière}**: partikel juga berangkat ke depan atau ke belakang, tidak lagi hanya ke samping dan ke atas.",
  "Bentuk area awal: **{N:Zone de départ : un disque au sol}** (untuk hujan atau salju yang jatuh di sebuah medan) atau **{N:Zone de départ : une boule}** (untuk ledakan).",
 ]),
 ('p', "Efek yang disimpan bisa dipakai **di kedua dunia**: kamu bisa menaruhnya di adegan 2D maupun di adegan 3D."),

 ('h2', "Beberapa saran", 'conseils'),
 ('ul', [
  "**Buatlah tetap ringan.** Di ponsel kecil, terlalu banyak partikel sekaligus membuat game jadi lambat. Kurangi dulu **{N:Quantité}**, lalu **{N:Durée de vie}**: sering kali bedanya tidak terlihat.",
  "**Api yang bagus**: {N:Lumineux} dinyalakan, kuning di awal, merah di akhir, besar di awal, kecil di akhir.",
  "**Asap yang bagus**: {N:Lumineux} dimatikan, abu-abu, kecil di awal, besar di akhir, kepekatan rendah.",
  "**Hujan dan salju**: {N:Zone de départ} yang lebar, arah ke bawah, dan taruh efeknya di atas layar.",
  "**↶** dan **↷** membatalkan atau mengulangi, sebanyak yang kamu perlukan (mulai versi uji 259).",
 ]),

 ('h2', "Lebih jauh lagi", 'plus'),
 ('p', "Efek-efekmu juga bisa menghias sebuah cerita: baca [Mode Novel](guide:novel). Dan untuk menghidupkan sebuah karakter, [Potret animasi](guide:portrait)."),
]
