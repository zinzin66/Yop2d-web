"""Guide « Comportement » (YopNext), en indonésien. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Perilaku objek di YopNext"
MENU = "Perilaku"
SOUS_TITRE = "Panduan · dengan tangkapan layar"
DESCRIPTION = "Di YopNext, perilaku membuat objek berjalan, melompat, jatuh, atau berpatroli tanpa satu node pun. 8 cara bergerak dan semua pengaturannya, dengan tangkapan layar."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi uji 254. Tangkapan layar dalam bahasa Inggris."
PIED = "YopNext · Perilaku"
BLOCS = [
 ('h2', "Untuk apa", 'but'),
 ('p', "**Perilaku** menentukan cara objek bergerak saat permainan: menghalangi, jatuh, berlari dan melompat, berpatroli... Kamu memilih dari daftar, mengatur beberapa angka, dan semuanya jalan **tanpa satu node pun**."),
 ('p', "Node lalu dipakai untuk hal lain: menghitung koin, kehilangan nyawa, membuka pintu."),

 ('h2', "1. Membuka jendelanya", 'ouvrir'),
 ('ol', [
  "Sentuh objekmu di adegan. Jendela **{N:Réglages}** terbuka di kanan.",
  "Gulir ke bagian **{N:Comportement}**. Menunya menunjukkan cara objek bergerak: kamu sudah bisa mengubahnya di sini.",
  "Sentuh **{N:Réglages...}** tepat di bawahnya: jendela besar **{N:Comportement}** terbuka.",
 ]),
 ('img', 'comportement_1.jpg', "Objek “pantin 1” dipilih. Di kanan, bagian {N:Comportement} dan tombol {N:Réglages...}"),

 ('h2', "2. Membaca jendelanya", 'fenetre'),
 ('ul', [
  "**{N:Façon de bouger}**: 8 pilihan. Kalimat pendek di bawahnya menjelaskan yang dipilih.",
  "**{N:Mouvement}**: kecepatan, lompatan, jarak...",
  "**{N:Physique}**: berat, pantulan, gravitasi...",
  "**{N:Il est aussi...}**: kotak centang tambahan, misalnya **{N:Une échelle}**.",
 ]),
 ('tip', "Jendela hanya menampilkan pengaturan yang berguna untuk pilihan saat ini. Tidak ada yang perlu dikonfirmasi: tutup dengan tanda silang, lalu sentuh **{N:▶  Jouer}** untuk mencoba."),

 ('h2', "Dekorasi dan padat", 'decor'),
 ('p', "**{N:Décor (traversable)}**: objek tidak menghalangi apa pun, bisa dilewati dari depan atau belakang. Cocok untuk latar, awan, bunga."),
 ('p', "**{N:Solide (ne bouge pas)}**: objek menghalangi yang lain dan tidak bergerak. Cocok untuk lantai, dinding, peti yang diam."),
 ('img', 'comportement_2.jpg', "Cara {N:Solide (ne bouge pas)} dan tiga kotak centangnya"),
 ('ul', [
  "**{N:Capteur (détecte, sans choc)}**: objek bisa ditembus, tetapi node seperti **{N:Quand se touchent}** tetap bekerja. Praktis untuk koin atau garis finis.",
  "**{N:Traversable par dessous}**: karakter melompat menembus platform lalu mendarat di atasnya.",
  "**{N:Une échelle}**: karakter yang punya **{N:Grimpe aux échelles}** bisa memanjatnya. Untuk tangga, lebih baik pilih **{N:Décor (traversable)}**: objek padat menutup jalan.",
 ]),
 ('tip', "Objek bersentuhan di ruang kosong sekitar gambar? Atur [area kontak](guide:zone)-nya."),

 ('h2', "Jatuh", 'tombe'),
 ('p', "Dengan **{N:Tombe (gravité)}**, objek jatuh, menggelinding, memantul, dan bisa didorong: bola, peti, batu."),
 ('img', 'comportement_3.jpg', "Cara {N:Tombe (gravité)}: semua diatur di kolom {N:Physique}"),
 ('ul', [
  "**{N:Poids (densité)}**: makin besar angkanya, makin sulit objek didorong. Jatuhnya tidak lebih cepat.",
  "**{N:Rebond (0 à 1)}**: 0 = tidak memantul. Untuk bola, coba `0.8`.",
  "**{N:Frottement (0 = glace)}**: 0 = licin seperti di atas es.",
  "**{N:Gravité (0 = flotte)}**: 1 = normal, 2 = lebih kuat, 0 = melayang, angka negatif = naik.",
  "**{N:Freinage}** dan **{N:Freinage de rotation}**: makin besar angkanya, makin cepat objek melambat, atau berhenti berputar.",
  "**{N:Ne tourne pas}**: objek tetap tegak, tidak terguling.",
  "**{N:Objet très rapide (balle)}**: centang jika objek yang dilempar sangat kencang menembus dinding.",
 ]),

 ('h2', "Karakter platformer", 'plateforme'),
 ('p', "Dengan **{N:Personnage de plateforme}**, pahlawanmu berjalan, melompat, dan memanjat. Tombol untuk pemain muncul sendiri di layar saat permainan."),
 ('img', 'comportement_4.jpg', "Cara {N:Personnage de plateforme} dan pengaturan lompatannya"),
 ('ul', [
  "**{N:Commandes}**: **{N:Boutons}** (tombol < dan >), **{N:Joystick}**, **{N:Pencher}** (dengan memiringkan perangkat), atau **{N:Aucune}** (node-mu yang mengurusnya).",
  "**{N:Vitesse (m/s)}**: 4 = ia maju 4 meter per detik.",
  "**{N:Hauteur de saut (m)}**: makin besar angkanya, makin tinggi ia melompat.",
  "**{N:Sauts à la suite}**: 2 = lompat ganda.",
  "**{N:Grimpe aux échelles}**: ia memanjat objek yang kamu centang **{N:Une échelle}**, dengan joystick ke atas atau dengan menahan tombol lompat.",
  "**{N:L'image se retourne}**: gambar menghadap ke arah jalannya. Gambarlah menghadap ke kanan.",
 ]),
 ('tip', "Tekan sebentar untuk lompatan kecil, tekan lama untuk lompatan besar."),
 ('att', "Lantai harus diatur ke **{N:Solide (ne bouge pas)}**. Kalau tidak, karakter menembusnya dan jatuh."),

 ('h2', "Karakter tampak atas", 'dessus'),
 ('p', "Dengan **{N:Personnage vu de dessus}**, karakter bergerak ke segala arah dan tidak jatuh: game petualangan, labirin, pesawat luar angkasa."),
 ('img', 'comportement_5.jpg', "Cara {N:Personnage vu de dessus}: joystick sudah dipilih"),
 ('ul', [
  "**{N:Commandes}**: **{N:Joystick}**, **{N:Pencher}**, atau **{N:Aucune}**.",
  "**{N:Directions}**: kamu bisa melarang arah diagonal dengan **{N:4 directions}**, atau hanya menyisakan kiri dan kanan, atau atas dan bawah.",
 ]),

 ('h2', "Patroli", 'patrouille'),
 ('p', "Dengan **{N:Patrouille}**, objek bolak-balik sendiri dan berbalik di dinding: musuh, penjaga."),
 ('img', 'comportement_6.jpg', "Cara {N:Patrouille} dan pengaturan {N:Poursuit le héros (m)}"),
 ('ul', [
  "**{N:Départ vers}**: arah pertama yang dituju. Ke atas atau ke bawah, ia terbang.",
  "**{N:Distance (m)}**: sejauh mana ia pergi, dari tempat kamu meletakkannya.",
  "**{N:Pause au bout (s)}**: berapa lama ia menunggu sebelum kembali.",
  "**{N:Demi-tour au bord du vide}**: ia tidak jatuh dari platformnya.",
  "**{N:Poursuit le héros (m)}**: jika pahlawan lebih dekat dari jarak ini, musuh mengejarnya. 0 = tidak pernah.",
 ]),
 ('att', "Musuh hanya mengejar objek yang diatur ke **{N:Personnage de plateforme}**, dan hanya jika **{N:Commandes}** objek itu tidak diatur ke **{N:Aucune}**."),

 ('h2', "Platform bergerak", 'mobile'),
 ('p', "Dengan **{N:Plateforme mobile}**, objek bolak-balik dan membawa karakter yang berdiri di atasnya. Untuk lift, atur **{N:Départ vers}** ke **{N:Haut}**."),
 ('img', 'comportement_7.jpg', "Cara {N:Plateforme mobile}: kecepatan, arah, jarak, dan jeda"),
 ('p', "Ia tidak berhenti di dinding: ia selalu menempuh seluruh jaraknya. Centang **{N:Traversable par dessous}** jika pahlawan harus bisa naik dari bawah."),

 ('h2', "Diseret dengan jari", 'glisse'),
 ('p', "Dengan **{N:Glissé au doigt}**, pemain mengambil objek dan memindahkannya dengan jari. Saat dilepas, objek jatuh. Untuk puzzle, atur **{N:Gravité (0 = flotte)}** ke 0: objek tetap di tempat ia dilepas."),

 ('h2', "Dalam 3D", '3d'),
 ('p', "Jendelanya sama, dengan lebih sedikit pengaturan. **{N:Personnage de plateforme}** bernama **{N:Personnage (joystick, saut)}**, dan **{N:Personnage vu de dessus}** tidak ada. Mulai uji coba 282, ada juga **{N:Voiture}**: baca [Membuat mobil](guide:voiture)."),

 ('h2', "Masuk ke rumah dalam 3D: bentuk padat", 'forme'),
 ('p', "Mulai uji coba 271, pengaturan **{N:Forme solide}** (kolom **{N:Physique}**) menentukan bentuk mana yang menghalangi objek lain. Model 3D yang Anda ubah dari **{N:Décor (traversable)}** ke **{N:Solide (ne bouge pas)}** otomatis mendapat **{N:Exacte}**. Di proyek lama, pilih sendiri."),
 ('ul', [
  "**{N:Boîte}**: kotak tak terlihat di sekeliling model. Sederhana dan cepat, tetapi tidak bisa dimasuki.",
  "**{N:Exacte}**: bentuk asli model beserta rongganya: bisa masuk lewat pintu dan lewat di bawah lengkungan.",
  "**{N:Simplifiée}**: pembungkus tanpa rongga, lebih ringan: cocok untuk batu.",
 ]),
 ('img', 'comportement_8.jpg', "Pintunya terbuka: sang ksatria lewat di antara dua rumah"),
 ('tip', "Dengan **{N:Exacte}**, bagian yang beranimasi menghalangi di tempat ia terlihat: pintu tertutup, Anda tertahan; pintu terbuka, Anda bisa lewat. Jika pintu mendorong tokoh Anda saat terbuka, putar objeknya 180°."),
 ('att', "Objek dengan **{N:Tombe (gravité)}** tidak pernah berongga, bahkan dengan **{N:Exacte}**: kelereng tidak akan tinggal di mangkuk yang jatuh."),
 ('tip', "Tips: untuk memberi pengaturan yang sama ke semua objek yang sama, ketuk **{N:Appliquer aux pareils}** di atas jendela (versi uji 276). Lihat [Membangun dengan kisi (3D)](guide:grille)."),

 ('h2', "Mengubahnya saat permainan", 'jeu'),
 ('p', "Node **{N:Changer le comportement}** memberi objek cara bergerak lain saat permainan berjalan: peti padat yang mulai jatuh, penjaga yang berhenti. Semuanya kembali seperti semula saat kamu menghentikan permainan."),

 ('h2', "Kalau tidak berhasil", 'souci'),
 ('ul', [
  "**Objek jatuh ke luar layar**: tidak ada yang padat di bawahnya. Atur lantai ke **{N:Solide (ne bouge pas)}**.",
  "**Objek menembus lantai**: lihat apakah **{N:Capteur (détecte, sans choc)}** dicentang, pada objek atau pada lantai, lalu hapus centangnya.",
  "**Karakter tidak bergerak**: lihat **{N:Commandes}**, mungkin diatur ke **{N:Aucune}**, dan pastikan kecepatannya bukan 0.",
  "**Musuh tidak mengejar siapa pun**: **{N:Poursuit le héros (m)}** bernilai 0, atau pahlawan tidak diatur ke **{N:Personnage de plateforme}**.",
  "**Karakter tidak memanjat tangga**: perlu dua centang, **{N:Grimpe aux échelles}** pada karakter dan **{N:Une échelle}** pada tangga.",
 ]),

 ('h2', "Langkah berikutnya", 'plus'),
 ('p', "Gerakkan kaki pahlawanmu dengan [alat Animasi](guide:animation), atau simpan musuh yang sudah jadi dalam [prefab](guide:prefab) untuk dipasang sepuluh kali."),
]
