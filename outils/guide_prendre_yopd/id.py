"""Guide « Prendre, tenir et lancer un objet » (YopNext), langue : id. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Mengambil, memegang, dan melempar objek di YopNext"
MENU = "Mengambil dan melempar objek"
SOUS_TITRE = "Panduan · dengan tangkapan layar"
DESCRIPTION = "Mengambil objek, memegangnya di tangan, dan melemparnya melambung di YopNext, dalam 2D, 3D, dan sudut pandang orang pertama, dengan gambar node."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi uji 280."
PIED = "YopNext · Mengambil dan melempar objek"
BLOCS = [
 ('p', "Pahlawan menyentuh bola: ia mengambilnya. Pemain mengetuk tombol: bola melayang. Caranya sama di 2D dan 3D."),
 ('img', 'prendre_1.jpg', "Di 2D: bola di tangan, lalu dilempar"),

 ('h2', "Menyiapkan objek", 'objets'),
 ('p', "Triknya: kita memakai **tiga bola**, dan pemain mengira hanya ada satu."),
 ('ul', [
  "**ball**: bola yang diambil. Tulis `ball` di kotak **{N:Tag}** miliknya.",
  "**held ball**: letakkan di tempat pahlawan harus memegangnya, tepat di sampingnya.",
  "**ball to throw**: letakkan di tanah, jauh dari permainan. Di **{N:Comportement}**, pilih **{N:Tombe (gravité)}**. Jangan beri tag.",
 ]),
 ('p', "Buat juga sebuah [variabel](guide:variables) `holding`, yang mulai dari `0`. `0` = tangan kosong, `1` = pahlawan memegang bola."),
 ('p', "Saat permainan mulai, bola di tangan menempel pada pahlawan dan disembunyikan:"),
 ('img', 'prendre/{langue}/debut.png', "Bola akan mengikuti pahlawan ke mana pun"),

 ('h2', "Mengambil", 'ramasser'),
 ('p', "Pahlawan menyentuh bola: bola itu hilang, dan bola di tangannya muncul."),
 ('img', 'prendre/{langue}/ramasser.png', "**{N:Si variable}**: ia tidak mengambil apa pun kalau tangannya sudah penuh"),
 ('p', "Di **{N:Détruire}**, pilih **{N:L'objet concerné}**: itu bola yang disentuh. Jadi kamu bisa menaruh beberapa bola dengan tag yang sama."),

 ('h2', "Melempar di 2D", 'lancer-2d'),
 ('img', 'prendre/{langue}/lancer_2d.png', "Salinan bola melayang di depan pahlawan dan naik sedikit"),
 ('ul', [
  "**{N:Bouton appuyé}**: YopNext menambahkan sendiri tombol **{N:Action}** di layar. Untuk mengubahnya, baca [Tombol dan antarmuka](guide:interface#hud).",
  "**{N:Tirer}**: makin besar kecepatannya, makin jauh bolanya.",
  "**{N:Pousser (angle, force)}**: `90` = ke atas. Makin besar kekuatannya, makin tinggi bolanya. Untuk lemparan lurus, hapus node ini.",
  "**{N:Attendre}** lalu **{N:Donner un tag}**: setelah setengah detik, bola bisa diambil lagi.",
 ]),

 ('h2', "Melempar di 3D", 'lancer-3d'),
 ('p', "Rangkaiannya sama, dengan dua node yang berbeda:"),
 ('img', 'prendre/{langue}/lancer_3d.png', "Salinan muncul di tangan, lalu dilempar"),
 ('ul', [
  "**{N:Faire apparaître}**: salinan berangkat dari bola di tangan.",
  "**{N:Régler la vitesse (3D)}**: **{N:Devant}** = jarak, **{N:Vers le haut}** = lambungan. Untuk lemparan lurus, isi `0` atau `1` ke atas.",
 ]),
 ('att', "Di 3D, beri bola di tangan **{N:Rotation (degrés)}** yang sama dengan pahlawan. Kalau tidak, bola melayang ke samping atau ke belakang."),

 ('h2', "Melihat objek dari sudut pandang orang pertama", 'yeux'),
 ('p', "Di [Pengaturan adegan, tab Kamera](guide:camera-3d#vues), ikuti pahlawanmu dan pilih tampilan **{N:Dans ses yeux}**."),
 ('img', 'prendre_2.jpg', "Di 3D, lewat mata pahlawan: bola di tangan, lalu dilempar"),
 ('p', "Lalu atur bola di tangan. Tampilannya akan tetap begitu sepanjang permainan:"),
 ('ul', [
  "**{N:Position}**: letakkan di depan pahlawan, sedikit ke samping. Untuk tingginya, tarik panah hijau.",
  "**{N:Rotation (degrés)}**: putar bolanya. Untuk memiringkannya, baca [Geser, putar, miringkan](guide:bandeau).",
  "**{N:Taille (%)}** untuk model, atau tiga ukuran untuk bentuk.",
 ]),
 ('tip', "Jalankan permainan untuk melihatnya, lalu perbaiki. Dengan karakter, objek sering harus diletakkan cukup jauh di depannya, sekitar 3 meter: lebih dekat dari itu, kamera tidak melihatnya."),
 ('p', "Objekmu harus menghadap arah lain dari pahlawan, misalnya pedang? Tambahkan kubus kecil yang menghadap seperti pahlawan. Tempelkan dan sembunyikan juga saat permainan mulai. Lalu pilih kubus ini di **{N:Faire apparaître}**, sebagai ganti bola di tangan."),

 ('h2', "Menyembunyikan tubuh pahlawan", 'corps'),
 ('p', "Dengan tampilan **{N:Dans ses yeux}**, tubuh biasanya tidak terlihat. Kalau tetap mengganggu, buat transparan:"),
 ('img', 'prendre/{langue}/corps.png', "Pahlawan tidak terlihat, tetapi masih bisa mengambil"),
 ('p', "Untuk menghapus bayangannya juga, hilangkan centang **{N:Fait de l'ombre}** di pengaturannya."),
 ('att', "Jangan pakai **{N:Cacher}** pada pahlawan: objek yang disembunyikan tidak menyentuh apa pun lagi, jadi ia tidak bisa mengambil apa pun."),

 ('h2', "Kalau tidak berhasil", 'souci'),
 ('ul', [
  "**Ia tidak mengambil apa pun**: periksa apakah tag ditulis sama di bola dan di node.",
  "**Ia langsung mengambil bola lagi setelah melempar**: bola untuk dilempar tidak boleh punya tag, dan node **{N:Attendre}** diperlukan.",
  "**Bola tetap di udara**: beri bola untuk dilempar perilaku **{N:Tombe (gravité)}**.",
  "**Bola di tangan tidak terlihat**: jauhkan sedikit ke depan pahlawan.",
 ]),
]
