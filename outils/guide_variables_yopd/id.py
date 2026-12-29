"""Guide « Les variables » (YopNext), en indonésien. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Variabel di YopNext"
MENU = "Variabel"
SOUS_TITRE = "Panduan · dengan tangkapan layar"
DESCRIPTION = "Membuat variabel di YopNext untuk menghitung skor, nyawa, atau mengingat nama: variabel game, adegan, atau objek, dengan tangkapan layar."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi uji 254. Tangkapan layar dalam bahasa Inggris."
PIED = "YopNext · Variabel"
BLOCS = [
 ('h2', "Untuk apa", 'but'),
 ('p', "Variabel adalah **kotak yang punya nama**, yang mengingat sebuah nilai saat permainan: skor, nyawa, kunci yang ditemukan, nama pemain. Node mengubah isinya."),

 ('h2', "Game, adegan, atau objek?", 'portee'),
 ('ul', [
  "**{N:Jeu}**: nilainya tetap saat berpindah adegan. Ini pilihan tepat untuk skor atau nyawa.",
  "**{N:Scène}**: hanya untuk adegan ini, dan mulai lagi setiap kali. Misalnya, koin di level ini.",
  "**{N:Objet}**: setiap objek punya miliknya sendiri. Misalnya, “nyawa” untuk setiap musuh.",
 ]),
 ('tip', "Ragu? Pilih **{N:Jeu}**: bisa dipakai di mana saja."),

 ('h2', "Membuat variabel", 'creer'),
 ('ol', [
  "Di kiri, di bawah daftar **{N:Objets de la scène}**, sentuh **{N:Variables...}**",
  "Sentuh **{N:+ Variable}**: jendela kecil terbuka.",
  "Pilih **{N:Jeu}**, **{N:Scène}**, atau **{N:Objet}**. Tombol **{N:Objet}** ada jika sebuah objek dipilih.",
  "Tulis namanya, misalnya skor, dan pilih jenisnya.",
  "**{N:Départ}**: nilainya saat permainan dimulai. Lalu sentuh **{N:Valider}**.",
 ]),
 ('img', 'variables_2.jpg', "Variabel baru, dengan 5 jenisnya"),

 ('h2', "5 jenis", 'sortes'),
 ('ul', [
  "**{N:Nombre entier}**: 0, 3, 100. Untuk skor, nyawa, koin.",
  "**{N:Nombre à virgule}**: 1.5 atau 0.25. Untuk kecepatan, durasi.",
  "**{N:Texte}**: sebuah kata atau kalimat, seperti nama.",
  "**{N:Oui / Non}**: pintunya terbuka, atau tidak.",
  "**{N:Liste}**: beberapa hal berurutan, seperti inventaris. Di awal, pisahkan dengan koma: apel, kunci.",
 ]),

 ('h2', "Jendela {N:Variables}", 'fenetre'),
 ('img', 'variables_1.jpg', "Jendela {N:Variables}: milik game, lalu adegan, lalu objek yang dipilih"),
 ('ul', [
  "Sentuh sebuah variabel untuk mengubahnya. Jika kamu mengganti namanya, node ikut berubah sendiri.",
  "**{N:Supprimer}** harus disentuh dua kali. YopNext memberi tahu dulu berapa node yang memakainya.",
 ]),

 ('h2', "Untuk satu objek saja", 'objet'),
 ('ol', [
  "Sentuh objek di adegan.",
  "Di paling bawah jendela **{N:Réglages}**, sentuh **{N:+ Variable}**.",
  "Beri nama dan nilai awal, lalu sentuh **{N:Valider}**.",
 ]),
 ('img', 'variables_3.jpg', "Dibuka dari objek, jendela ini menyebut variabel itu milik siapa"),
 ('tip', "Jika kamu menyalin objek, salinannya punya variabel yang sama dengan nilainya sendiri."),

 ('h2', "Memakainya", 'servir'),
 ('ul', [
  "**{N:Modifier variable}**: menetapkan nilai. **{N:Ajouter à variable}**: menambah 1 ke skor, mengurangi 1 nyawa dengan −1.",
  "**{N:Si variable}**: melakukan sesuatu hanya jika, misalnya, skor lebih dari 10.",
  "**{N:Variable changée}**: berjalan begitu nilainya berubah.",
 ]),
 ('tip', "Untuk menampilkannya kepada pemain, tulis namanya di antara kurung kurawal dalam teks: `{skor}`. Untuk milik objek: `{Musuh.nyawa}`."),
 ('p', "Untuk uji cepat, centang **{N:Visible en jeu}**: nama dan nilainya tertulis di atas layar. Ini berlaku untuk variabel game dan adegan, bukan untuk milik objek."),

 ('h2', "Kalau tidak berhasil", 'souci'),
 ('ul', [
  "**Nama ditolak**: nama dimulai dengan huruf, tanpa tanda khusus. Spasi menjadi garis bawah _.",
  "**Skor kembali ke nol** saat berpindah adegan: itu variabel adegan. Buka variabelnya dan pilih **{N:Jeu}**.",
  "**Sebuah node merah**: variabelnya sudah dihapus. Pilih yang lain di node itu.",
  "**Semuanya mulai lagi** saat game ditutup: itu wajar. Untuk menyimpan nilainya, pakai node **{N:Garder la partie}** dan **{N:Reprendre la partie}**.",
 ]),

 ('h2', "Langkah berikutnya", 'plus'),
 ('p', "Untuk menulis skor yang bagus di layar, baca [Teks](guide:texte). Untuk pengaturan lain, baca [Pengaturan objek](guide:objet)."),
]
