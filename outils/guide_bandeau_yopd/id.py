"""Guide « Bouger, tourner, pencher (3D) » (YopNext), langue : id. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Menggeser, memutar, dan memiringkan objek 3D di YopNext"
MENU = "Geser, putar, miringkan (3D)"
SOUS_TITRE = "Panduan · dengan tangkapan layar"
DESCRIPTION = "Bilah kecil untuk objek 3D di YopNext: geser, putar, miringkan, perbesar, letakkan di tanah. Untuk membuat perosotan, atap, atau tong yang rebah."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi uji 280. Tangkapan layar dalam bahasa Prancis."
PIED = "YopNext · Geser, putar, miringkan (3D)"
BLOCS = [
 ('h2', "Untuk apa", 'but'),
 ('p', "Di adegan 3D, sebuah bilah kecil muncul begitu kamu menyentuh objek. Gunanya untuk menggeser, memutar, memiringkan, dan mengubah ukurannya: perosotan, atap, tong yang rebah."),
 ('img', 'bandeau_1.jpg', "Bilah di bagian atas: di sini perosotan sedang dipilih"),

 ('h2', "Tombol-tombol di bilah", 'boutons'),
 ('ul', [
  "**{N:Bouger}**: panah menggeser objek ke satu arah saja. Cincin kuning memutarnya.",
  "**{N:Tourner}**: cincin **kuning** memutar objek, yang **merah** memiringkannya ke depan atau ke belakang, yang **biru** ke kiri atau ke kanan.",
  "**{N:Taille}**: kubus berwarna meregangkan objek ke satu arah saja. Kubus putih memperbesar semuanya.",
  "**{N:Au sol (bandeau)|Au sol}**: meletakkan objek di tanah, walaupun sedang miring.",
  "**{N:Droit (bandeau)|Droit}**: objek tidak miring lagi.",
  "**X**: menutup bilah, dan tidak ada objek yang terpilih lagi. Praktis kalau tidak ada lagi tempat kosong untuk disentuh.",
 ]),
 ('img', 'bandeau_3.jpg', "Dengan {N:Taille}: tiga kubus berwarna, dan kubus putih di tengah"),
 ('tip', "Bilahnya mengganggu? Seret lewat pegangannya, 3 garis kecil di kiri. YopNext mengingat tempatnya."),

 ('h2', "Membuat perosotan", 'pencher'),
 ('ol', [
  "Dengan **{N:+ Ajouter...}**, tambahkan **{N:Cube}**. Dengan **{N:Taille}**, regangkan menjadi papan.",
  "Sentuh **{N:Tourner}** lalu tarik cincin merah. Sudutnya ditampilkan dan menempel setiap 15°.",
  "Sentuh **{N:Bouger}** lalu naikkan papan dengan panah hijau.",
  "Di **{N:Réglages}**, bagian **{N:Comportement}**, pilih **{N:Solide (ne bouge pas)}**.",
  "Tambahkan **{N:Boule}** di atasnya, dengan **{N:Tombe (gravité)}**. Jalankan game: bola menggelinding sampai bawah.",
 ]),
 ('img', 'bandeau_2.jpg', "Papan dimiringkan 30° dengan cincin merah"),

 ('h2', "Sudut yang tepat", 'angle'),
 ('p', "Di **{N:Réglages}**, bagian **{N:Place}**, ada tiga baris: **{N:Rotation (degrés)}**, **{N:Pencher en avant / en arrière}**, dan **{N:Pencher à gauche / à droite}**. Ketik angka atau geser penggesernya."),
 ('img', 'bandeau_4.jpg', "Atap: satu sisi miring 35, sisi lainnya -35"),

 ('h2', "Memiringkan selama game", 'jeu'),
 ('p', "Node **{N:Pencher un objet (3D)}** memiringkan objek saat game berjalan: jembatan angkat, pintu jebakan, jungkat-jungkit. Perlu YopNext mulai uji coba 281."),
 ('ul', [
  "**{N:En avant}**, **{N:En arrière}**, **{N:À gauche}**, **{N:À droite}**: arahnya. **{N:Tout droit}** menegakkan objek kembali.",
  "**{N:Angle (°)}**: angka yang sama seperti di **{N:Réglages}**. **{N:Secondes}**: lama gerakan; 0 = langsung.",
  "**{N:Ce qui ne bouge pas}**: **{N:Milieu (bascule)}** untuk papan, **{N:Bas (pont-levis)}** untuk jembatan, **{N:Haut (trappe)}** untuk pintu jebakan.",
 ]),
 ('img', 'bandeau_5.jpg', "Ksatria menginjak lempeng kuning: jembatan turun"),
 ('tip', "Apa pun yang ada di atasnya ikut bergerak. Untuk menutupnya lagi, tambahkan node kedua dengan {N:Tout droit}."),

 ('h2', "Kalau tidak berhasil", 'souci'),
 ('ul', [
  "**Bilahnya tidak terlihat**: bilah hanya ada di adegan 3D, saat ada objek yang dipilih. Kalau **{N:Pinceau}** atau alat kisi lain sedang menyala, simpan dulu.",
  "**Tombolnya abu-abu**: objeknya terkunci, atau **{N:Déplacer}** dimatikan di bagian atas layar.",
  "**Tidak ada cincin merah atau biru**: objek **{N:Personnage (joystick, saut)}** atau **{N:Patrouille}** selalu berdiri tegak.",
  "**Bola menembus papan**: papannya belum **{N:Solide (ne bouge pas)}**.",
  "**Node tidak memiringkan objek**: {N:Personnage (joystick, saut)} dan {N:Patrouille} selalu berdiri tegak, di dalam game juga.",
 ]),

 ('h2', "Langkah berikutnya", 'plus'),
 ('p', "Di **{N:Exemples}**, buka proyek online “Uji coba kemiringan”: perosotan, papan untuk dimiringkan, dan atap yang belum selesai. Juga “Uji coba jembatan angkat”: jembatan, pintu jebakan, dan jungkat-jungkit yang bergerak selama game. Baca juga [Membangun dengan kisi](guide:grille) dan [Perilaku](guide:comportement)."),
]
