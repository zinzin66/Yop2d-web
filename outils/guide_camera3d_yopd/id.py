"""Guide « Caméra d'une scène 3D » (YopNext), langue : id. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Mengatur kamera adegan 3D di YopNext"
MENU = "Kamera adegan 3D"
SOUS_TITRE = "Panduan · dengan tangkapan layar"
DESCRIPTION = "Memilih pandangan game 3D di YopNext: di belakang pahlawan, dari matanya, dari atas, atau seperti di editor, tanpa satu node pun."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi uji 254. Tangkapan layar dalam bahasa Prancis."
PIED = "YopNext · Kamera adegan 3D"
BLOCS = [
 ('h2', "Untuk apa", 'but'),
 ('p', "Kamu memilih bagaimana pemain melihat game 3D-mu: di belakang pahlawan, dari matanya, dari atas... **Tidak perlu node**."),

 ('h2', "Membuka jendelanya", 'ouvrir'),
 ('img', 'camera3d_1.jpg', "Tombol {N:Réglages de la scène...} ada di kanan, di bawah tag objek"),
 ('ol', [
  "Di jendela **{N:Réglages}**, di kanan, sentuh **{N:Réglages de la scène...}**, lalu tab **{N:Caméra}**.",
  "Di **{N:Suivre l'objet}**, pilih pahlawan atau mobilmu.",
  "Di **{N:Vue}**, pilih salah satu dari 4 pandangan, lalu jalankan game untuk melihatnya.",
 ]),

 ('h2', "4 pandangan", 'vues'),
 ('ul', [
  "**{N:Comme dans l'éditeur}**: kamera mempertahankan sudut yang kamu punya di editor dan mengikuti objek.",
  "**{N:Derrière lui}**: kamera tetap di punggungnya dan ikut berputar. Cocok untuk balapan atau petualangan.",
  "**{N:Dans ses yeux}**: kita melihat apa yang ia lihat. Cocok untuk menjelajah atau game tembak-menembak.",
  "**{N:De dessus}**: kamera melihat ke tanah, tepat di atasnya. Cocok untuk labirin.",
 ]),
 ('img', 'camera3d_3.jpg', "Menu {N:Vue} dan 4 pilihannya"),
 ('tip', "Coba satu per satu dan pakai yang kamu suka. Jaraknya menyesuaikan sendiri dengan ukuran objek."),

 ('h2', "Melihat lebih lebar atau lebih jauh", 'champ'),
 ('img', 'camera3d_2.jpg', "Tab {N:Caméra} pada adegan 3D"),
 ('ul', [
  "**{N:Champ de vision}**: angka besar menampilkan lebih banyak dekorasi, angka kecil memperbesar. Awalnya: 50°.",
  "**{N:Distance de vue}**: lebih jauh dari itu, dekorasi tidak digambar lagi. Angka kecil bisa membuat game lebih lancar. Awalnya: 300 m.",
 ]),

 ('h2', "Memilih pandangan awal", 'depart'),
 ('p', "Tombol-tombol ini berguna saat **{N:Suivre l'objet}** berisi **{N:Aucun}**, atau dengan pandangan **{N:Comme dans l'éditeur}**. Tanpa tombol ini, game mulai dari pandangan yang kamu punya di editor saat menyentuh Main."),
 ('ul', [
  "**{N:Garder la vue actuelle}**: atur dulu pandangannya di adegan sesukamu. Game akan selalu mulai dari sana.",
  "**{N:Revoir la vue gardée}**: editor kembali ke pandangan itu.",
  "**{N:Oublier la vue gardée}**: game mulai lagi dari pandangan editor.",
 ]),

 ('h2', "Mengganti pandangan saat game berjalan", 'jeu'),
 ('p', "Node **{N:Vue de la caméra (3D)}** mengganti pandangan kapan pun kamu mau, misalnya saat tombol disentuh. Pilihannya sama; **{N:Vue normale}** mengembalikan kamera seperti di editor."),

 ('h2', "Memutar kamera dengan jari", 'doigt'),
 ('p', "Mulai uji coba 278: satu jempol membuat jagoan berjalan, jempol lain memutar kamera di sekelilingnya."),
 ('ol', [
  "Di tab **{N:Caméra}**, centang **{N:Tourner la caméra au doigt}**.",
  "Jalankan game: satu jempol di joystick, jempol lain menggeser di bagian layar mana pun.",
 ]),
 ('img', 'camera3d_4.jpg', "Satu jempol di joystick, yang lain menggeser: kamera berputar mengelilingi ksatria"),
 ('ul', [
  "**Kamera selalu mengikuti jagoan**, dan joystick membawanya ke arah pandangan kamera.",
  "**Pandangan yang bisa dipakai**: **{N:Comme dans l'éditeur}**, **{N:Derrière lui}** dan **{N:Dans ses yeux}**. Dengan **{N:De dessus}**, jari tidak memutar apa pun.",
  "**Di dekat dinding padat**, kamera mendekat atau naik ke atas jagoan. Objek yang tidak padat tidak menahannya.",
  "**Saat game berjalan**: node **{N:Caméra au doigt}** dengan pilihan **{N:Autour du héros (3D)}** menyalakannya kapan pun kamu mau; **{N:Non}** mematikannya.",
 ]),

 ('h2', "Kamera yang bernapas", 'respiration'),
 ('p', "Dalam game horor, pandangan bisa naik turun dengan lembut, seperti napas. Dengan pandangan **{N:Dans ses yeux}**, kamera ada setinggi mata jagoan: jika ia membesar sedikit saja, pandangan naik."),
 ('img', 'camera3d/{langue}/respiration.png', "Jagoan membesar selama 2 detik, lalu kembali ke ukurannya"),
 ('ul', [
  "**{N:Répéter toutes les}**: `4` detik, dan `0` kali supaya tidak pernah berhenti. Hubungkan keluaran **{N:chaque}**. Napas pertama mulai setelah 4 detik.",
  "**{N:Grandir en douceur}**: pilih jagoanmu. Ukuran `1.05` untuk naik, lalu `1` untuk turun. Lebih halus: `1.02`. Lebih kuat: `1.08`.",
  "Untuk jagoan yang terengah-engah, pakai `2` detik di **{N:Répéter toutes les}** dan `1` detik di tiga node lainnya. Ingat aturan ini: **{N:Répéter toutes les}** berlangsung dua kali lebih lama dari yang lain.",
 ]),
 ('tip', "Untuk saat menakutkan, tambahkan node **{N:Tremblement}**: itu guncangan, bukan gerakan lembut. Belum ada node yang memiringkan kamera."),

 ('h2', "Kalau tidak berhasil", 'souci'),
 ('ul', [
  "**Pandangan yang dipilih tidak mengubah apa pun**: **{N:Suivre l'objet}** masih berisi **{N:Aucun}**.",
  "**Tidak ada yang bergerak di editor**: itu normal, pandangan yang dipilih hanya terlihat saat game dijalankan.",
  "**Pandangan berubah sendiri di dalam game**: ada node kamera yang bekerja setelah pengaturan ini, dan node itu yang menang.",
  "**Dekorasi menghilang di kejauhan**: naikkan **{N:Distance de vue}**, dan periksa juga kabut di tab **{N:Ambiance}**.",
 ]),

 ('h2', "Langkah berikutnya", 'plus'),
 ('p', "Untuk langit, matahari, dan kabut, baca [Pengaturan adegan](guide:scene). Untuk menggerakkan pahlawanmu, baca [Perilaku objek](guide:comportement)."),
]
