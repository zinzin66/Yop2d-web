"""Guide « Créer une musique » (YopNext), en indonésien (mêmes blocs que fr.py)."""
TITRE = "Membuat musik untuk game-mu"
MENU = "Musik"
SOUS_TITRE = "Panduan · dengan tangkapan layar"
DESCRIPTION = "Di YopNext, alat Musik membuat musik untuk game-mu tanpa perlu belajar teori musik sama sekali: kamu menaruh blok siap pakai, memilih dari 34 instrumen, atau membiarkan YopNext mengarang musiknya."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi uji 243. Tangkapan layar dalam bahasa Prancis."
PIED = "YopNext · alat Musik"
BLOCS = [
 ('h2', "Yang akan kita buat", 'but'),
 ('p', "Alat **Musik** membuat musik untuk game-mu, **tanpa teori musik sama sekali**. Sebuah musik tersusun dari **blok** siap pakai (melodi, akor, garis bas, irama) yang ditaruh berdampingan, seperti batu bata. Setiap baris dimainkan oleh satu **instrumen**."),
 ('tip', "Sedang buru-buru? Sentuh **{N:Inventer...}**, pilih suasana, lalu **{N:Créer le son}**: musikmu jadi dalam tiga sentuhan."),

 ('h2', "1. Membuka alat Musik", 'ouvrir'),
 ('p', "Di proyek yang sedang terbuka, sentuh **{N:Outils}**, lalu **{N:Musique...}**."),
 ('img', 'menus/{langue}/outils.png', "Menu {N:Outils}: {N:Musique...} ada di kelompok {N:Effets et sons}"),
 ('p', "Kamu juga bisa lewat **{N:Assets}**: folder **{N:Musiques}**, tombol **{N:Créer}**. Untuk mengubah musik yang sudah kamu buat, pilih musiknya di folder itu lalu sentuh **{N:Modifier}**."),

 ('h2', "2. Layar alat Musik", 'ecran'),
 ('img', 'musique_2.jpg', "Sebuah musik: instrumen di kiri, blok-bloknya di kanan, birama demi birama"),
 ('ul', [
  "**Di kiri**, ada **{N:Instruments}**: satu baris untuk tiap instrumen. **{N:Muet}** membuatnya diam, **{N:Seul}** membuat semua yang lain diam, **penggeser hijau** mengatur volumenya.",
  "**Di kanan**, ada kisi: kolom-kolom bernomor adalah **birama** (waktu yang berjalan). Persegi panjang berwarna adalah sebuah **blok**.",
  "**Di atas**: **nama** musik, **{N:▶ Écouter}**, **{N:Vitesse}**, jumlah birama (tombol **–** dan **+**), dan **{N:Boucle}** (musik mulai lagi tanpa jeda).",
  "**↶** dan **↷** membatalkan atau mengulangi, sebanyak yang kamu perlukan (mulai versi uji 259).",
 ]),
 ('tip', "Dengan **dua jari** di kisi, kamu bisa bergeser dan memperbesar. Satu jari yang digeser di kolom instrumen akan menggulirnya."),

 ('h2', "3. Biarkan YopNext mengarang", 'inventer'),
 ('ol', [
  "Sentuh **{N:Inventer...}**.",
  "Pilih suasana: **{N:Joyeux}**, **{N:Calme}**, **{N:Mystère}**, **{N:Donjon}**, **{N:Pirate}**…",
  "Musiknya langsung dimainkan. Sentuh **suasana yang sama sekali lagi** untuk ide lain.",
  "Kalau kamu sudah suka, sentuh **{N:Garder celle-ci}**.",
 ]),
 ('img', 'musique_3.jpg', "{N:Inventer une musique}: satu suasana, dan YopNext memilih blok serta instrumennya"),
 ('p', "Tidak ada yang hilang: **↶** mengembalikan musikmu yang sebelumnya."),

 ('h2', "4. Menaruh blok", 'bloc'),
 ('ol', [
  "Sentuh **kotak kosong** di kisi, pada baris sebuah instrumen.",
  "Pilih kelompoknya: **{N:Mélodies}**, **{N:Accords}**, atau **{N:Lignes de basse}** (untuk drum: **{N:Rythmes}**).",
  "Tombol kecil **▶** memainkan sebuah blok. Sentuh namanya untuk menaruhnya.",
 ]),
 ('img', 'musique_4.jpg', "{N:Poser un bloc}: ▶ untuk mendengarkan, namanya untuk menaruh; suasana menyaring daftarnya"),
 ('p', "Sentuh blok yang sudah ditaruh untuk mengaturnya: **{N:Modifier les notes}**, **{N:Répéter à la suite}**, atau menghapusnya. Untuk **memindahkannya**, seret saja."),
 ('img', 'musique_9.jpg', "Blok yang dipilih (bingkai putih): pengaturannya muncul di bawah"),
 ('tip', "Musik yang enak didengar sering punya empat baris: melodi, akor, garis bas, dan irama, dalam **suasana yang sama**."),

 ('h2', "5. Mengganti instrumen", 'instrument'),
 ('ol', [
  "Sentuh **nama sebuah instrumen**, di kiri.",
  "Sentuh **▶** untuk mendengarnya, lalu sentuh namanya untuk memakainya.",
 ]),
 ('img', 'musique_5.jpg', "{N:Changer d'instrument}: 34 instrumen yang dikelompokkan per keluarga"),
 ('p', "Tujuh instrumen **selalu ada** ({N:Synthé}, {N:Nappe}, {N:Basse synthé}, {N:Boîte à rythmes}…). **27 instrumen asli** (piano, gitar, biola, seruling, drum…) ada di sebuah modul kecil: sentuh **{N:Télécharger}** cukup sekali, dengan Internet."),
 ('p', "Untuk menambah satu baris: **{N:+ Instrument}**, di paling bawah kolom. Untuk menghapus satu baris: sentuh namanya, lalu **{N:Enlever cette piste}**."),

 ('h2', "6. Menggambar not-mu sendiri", 'notes'),
 ('p', "Di jendela {N:Poser un bloc}, sentuh **{N:Dessiner mes notes}** (atau **{N:Modifier les notes}** pada blok yang sudah ditaruh)."),
 ('img', 'musique_6.jpg', "Not-not sebuah blok: makin tinggi letak sebuah garis, makin tinggi nadanya; makin panjang garisnya, makin lama bunyinya"),
 ('ul', [
  "**Sentuh** sebuah kotak untuk menaruh not. **Seret ke kanan** untuk memanjangkannya. **Sentuh lagi** untuk menghapusnya.",
  "**{N:Faciles}** hanya menyisakan not-not yang selalu enak didengar bersama: cocok untuk memulai. **{N:Blanches}** menampilkan tuts putih piano, **{N:Toutes (musique)|Toutes}** menampilkan semuanya.",
  "**{N:Une idée ?}** menuliskan melodi pendek untukmu.",
  "**{N:Défiler}**: jarimu menggeser kisi, bukan menggambar. Sentuh lagi untuk kembali menggambar.",
  "**{N:Vider}** menghapus semua not di blok itu.",
 ]),
 ('att', "Blok yang ditaruh beberapa kali dalam musik akan berubah **di semua tempat** saat kamu mengubah not-notnya. YopNext lalu menawarkan **{N:Seulement celui-ci}**."),

 ('h2', "7. Membuat suaranya dan mendengarnya di dalam game", 'son'),
 ('ol', [
  "Ketuk **{N:Créer le son}**: sebuah jendela terbuka, berisi nama, durasi, dan ukuran musik.",
  "Ubah **nama** jika mau, lalu ketuk **{N:Valider}**. Lalu YopNext menulis berkasnya: beberapa detik saja.",
  "Sentuh **{N:Musique de cette scène}**: adegan yang sedang terbuka akan memainkan musik ini.",
 ]),
 ('img', 'musique_10.jpg', "Jendela {N:Créer le son}: nama, lalu {N:Valider} atau {N:Annuler}"),
 ('img', 'musique_7.jpg', "Musiknya sudah siap: tersimpan di {N:Assets}, folder {N:Musiques}"),
 ('p', "Dengan node, pakai **{N:Jouer une musique}**: misalnya **{N:Au démarrage}** → **{N:Jouer une musique}**."),
 ('tip', "Game yang diekspor hanya membawa suaranya: tidak butuh instrumen maupun alat Musik."),

 ('h2', "8. Musik baru, atau membuka musik lama", 'nouvelle'),
 ('img', 'musique_8.jpg', "Musik yang masih baru, setelah {N:Nouvelle (musique)|Nouvelle}"),
 ('ul', [
  "**{N:Nouvelle (musique)|Nouvelle}** memulai lagi dari musik kosong. Musik sebelumnya bisa kembali dengan ↶.",
  "**{N:Ouvrir...}** menampilkan musik-musik di proyekmu dan sepuluh musik **siap pakai**, untuk didengarkan lalu diubah sesukamu.",
 ]),
 ('p', "Musik yang dibuat dengan Yop2D atau Yop2D Next (berkas `.musique.json`) juga bisa dibuka dengan **{N:Ouvrir...}**."),
]
