"""Guide « Faire un beau titre » (YopNext), en indonésien (mêmes blocs que fr.py)."""
TITRE = "Membuat judul yang indah untuk game-mu"
MENU = "Judul"
SOUS_TITRE = "Panduan · dengan tangkapan layar"
DESCRIPTION = "Di YopNext, alat Judul mengubah teks menjadi logo game: 12 contoh siap pakai, palet warna, efek timbul, gambar di dalam huruf, dan animasi, tanpa satu node pun."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi uji 252. Tangkapan layar dalam bahasa Prancis."
PIED = "YopNext · alat Judul"
BLOCS = [
 ('h2', "Yang akan kita buat", 'but'),
 ('p', "Alat **{N:Titres}** mengubah beberapa kata menjadi **judul game sungguhan**: huruf dari emas, es, atau api, dengan efek timbul, bayangan, dan bahkan animasi. Semuanya cukup dengan sentuhan, **tanpa aplikasi menggambar**."),
 ('tip', "Sedang buru-buru? Buka alatnya, tulis judulmu, sentuh salah satu contoh, lalu **{N:Poser dans la scène}**. Selesai."),

 ('h2', "1. Membuka alat Judul", 'ouvrir'),
 ('p', "Di adegan 2D, sentuh **{N:Outils}**, lalu **{N:Titres...}**."),
 ('img', 'menus/{langue}/outils.png', "Menu {N:Outils}: {N:Titres...} ada di kelompok {N:Images et décors}"),
 ('p', "Sudah punya teks di adeganmu? Buka [jendela Teks](guide:texte), halaman **{N:Style}**, dan sentuh **{N:En faire un titre...}**: alat ini terbuka dengan kata-katamu."),

 ('h2', "2. Menulis dan memilih contoh", 'modele'),
 ('ol', [
  "Tulis judulmu di kotak isian di atas gambar. **{N:+ Ligne}** menambah satu baris, paling banyak empat.",
  "Di bagian **{N:Modèles}** di kiri, sentuh salah satu dari dua belas pilihan: masing-masing ditulis dengan gayanya sendiri.",
  "Dengan dua jari di gambar, perbesar atau geser tampilannya. **{N:Ajuster}** mengembalikannya, **{N:Fond}** mengubah warna di belakang, untuk memeriksa apakah judul tetap terbaca.",
 ]),
 ('img', 'titres_1.jpg', "Contoh {N:Dessin animé} dan halaman {N:Couleurs}"),
 ('tip', "Sentuh satu bagian judul di gambar, misalnya garis tepinya: alat ini langsung membuka pengaturan yang sesuai."),

 ('h2', "3. Warna", 'couleurs'),
 ('ul', [
  "**{N:Un toucher, tout change}**: dua belas kelompok warna yang serasi. Mulailah dari sini.",
  "**{N:Surprends-moi}** mengubah semuanya secara acak: contoh, warna, font, bentuk, dan animasi. Sentuh lagi untuk ide lain.",
  "**{N:L'intérieur des lettres}**: **{N:Uni}**, **{N:Dégradé}**, **{N:Métal}**, atau **{N:Image}**.",
  "Di bawahnya, setiap tombol mengubah satu warna saja: bagian atas, bagian bawah, garis tepi, bayangan…",
 ]),

 ('h2', "4. Bentuk huruf", 'lettres'),
 ('img', 'titres_2.jpg', "Halaman {N:Lettres}: bentuk, jarak, dan font"),
 ('ul', [
  "**{N:Droit}**, **{N:Arc}**, **{N:Vague}**, **{N:Gonflé}**, atau **{N:Dansant}**: bentuk seluruh baris.",
  "**{N:Entre les lettres}** dan **{N:Entre les lignes}** merenggangkan atau merapatkan, **{N:Penché}** memiringkan huruf.",
  "**{N:Police}** mengubah rupa huruf. Kamu juga bisa memakai font milikmu sendiri.",
 ]),

 ('h2', "5. Efek", 'effets'),
 ('img', 'titres_3.jpg', "Halaman {N:Effets}: sentuh ON atau OFF untuk menyalakan atau mematikan efek, sentuh namanya untuk mengaturnya"),
 ('p', "Ada tujuh: **{N:Contour}**, **{N:Deuxième contour}**, **{N:Épaisseur 3D}**, **{N:Bord en relief}**, **{N:Brillance}**, **{N:Ombre}**, dan **{N:Lueur}**."),
 ('tip', "Garis tepi gelap dan bayangan sering sudah cukup agar judul terbaca di mana saja."),

 ('h2', "6. Gambar di dalam huruf", 'image'),
 ('img', 'titres_4.jpg', "Halaman {N:Image}: lava, kayu, rumput, bintang, batu, harimau, dan polkadot"),
 ('p', "Sentuh sebuah gambar: gambar itu mengisi huruf-hurufnya. **{N:Mes images...}** menampilkan gambar dari proyekmu."),

 ('h2', "7. Menganimasikan judul", 'animer'),
 ('img', 'titres_5.jpg', "Halaman {N:Animer}: animasinya dimainkan di gambar"),
 ('ul', [
  "**{N:Reflet}**: cahaya melintas di atas huruf.",
  "**{N:Respire}**: judul membesar dan mengecil perlahan.",
  "**{N:Flotte}**: judul naik dan turun.",
  "**{N:Arrive}**: judul muncul di awal adegan.",
  "**{N:Néon}**: judul berkedip seperti papan lampu neon.",
 ]),
 ('p', "**{N:Vitesse}** mengatur cepat lambatnya. Animasi dimainkan di dalam game **tanpa satu node pun**."),

 ('h2', "8. Menaruhnya di dalam game", 'poser'),
 ('ol', [
  "Beri gayamu sebuah nama, di kiri atas.",
  "Sentuh **{N:Poser dans la scène}**: judul muncul di adegan, dan gayanya tersimpan di **{N:Mes titres}**.",
  "Seret ke tempatnya, seperti objek lainnya.",
 ]),
 ('ul', [
  "Kamu mulai dari teks yang **sudah ada di adegan**? Sentuh **{N:Enregistrer}** saja: teks itu memakai gayanya. {N:Poser dans la scène} akan menambah teks kedua.",
  "Di **{N:Bibliothèque...}**, pilihan **{N:Titres}** menampilkan judul-judulmu dan contoh siap pakai: satu sentuhan untuk menaruhnya.",
 ]),
 ('p', "Judul tetap teks biasa: node **{N:Modifier le texte}** berfungsi, begitu juga skor seperti `{score}`. Untuk mengembalikan huruf polosnya, pilih **{N:Aucun}** di **{N:Style du titre}**, di pengaturannya."),
 ('att', "Judul ditaruh di adegan 2D atau di HUD (tampilan tetap di atas game), bukan di antara objek-objek adegan 3D."),
]
