"""Guide « Réglages de la scène » (YopNext), en indonésien. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Pengaturan adegan di YopNext"
MENU = "Pengaturan adegan"
SOUS_TITRE = "Panduan · dengan tangkapan layar"
DESCRIPTION = "Jendela pengaturan adegan di YopNext: gambar per detik, kamera yang mengikuti pahlawan, latar, langit, gravitasi, musik, dan gaya gambar, tanpa satu node pun."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi uji 254. Tangkapan layar dalam bahasa Inggris."
PIED = "YopNext · Pengaturan adegan"
BLOCS = [
 ('h2', "Untuk apa", 'but'),
 ('p', "Jendela ini mengatur hal yang menyangkut **seluruh adegan**, bukan satu objek: kamera, latar, gravitasi, musik, warna gambar."),

 ('h2', "Membuka jendelanya", 'ouvrir'),
 ('ol', [
  "Di jendela **{N:Réglages}**, di kanan, sentuh **{N:Réglages de la scène...}** di bagian atas. Tombolnya ada walaupun tidak ada objek yang dipilih.",
  "Sentuh salah satu dari 5 tab: **{N:Affichage}**, **{N:Caméra}**, **{N:Ambiance}**, **{N:Physique, son}**, atau **{N:Image}**.",
 ]),
 ('img', 'scene_1.jpg', "Tombol {N:Réglages de la scène...} ada tepat di bawah nama dan tag objek"),
 ('tip', "Ini keadaan **saat adegan dimulai**. Sebuah node bisa mengubahnya nanti saat permainan, dan node yang menang."),

 ('h2', "{N:Affichage}", 'affichage'),
 ('p', "Perhatian: tab ini berlaku untuk **seluruh game**, yang lain hanya untuk adegan yang terbuka."),
 ('img', 'scene_2.jpg', "Tab {N:Affichage}"),
 ('ul', [
  "**{N:Images par seconde}**: **{N:Maximum}** untuk yang paling mulus, 60 atau 30 agar baterai lebih hemat.",
  "**{N:Montrer les images par seconde}**: penghitung kecil saat permainan, praktis untuk melihat apakah game melambat.",
  "**{N:Le joueur peut changer la qualité}**: roda gigi muncul saat permainan, dan pemain memilih sendiri.",
  "**{N:Qualité 3D}** (dalam 3D): dengan **{N:Automatique}**, kualitas turun sendiri jika perangkat kewalahan.",
 ]),

 ('h2', "{N:Caméra}", 'camera'),
 ('p', "Agar kamera mengikuti pahlawanmu, pilih dia di **{N:Suivre l'objet}**. Itu saja."),
 ('img', 'scene_3.jpg', "Tab {N:Caméra} pada adegan 2D"),
 ('img', 'scene_6.jpg', "Tab {N:Caméra} pada adegan 3D"),
 ('ul', [
  "**{N:Vue}** (dalam 3D): **{N:Comme dans l'éditeur}**, **{N:Derrière lui}**, **{N:Dans ses yeux}**, atau **{N:De dessus}**. Kamu harus memilih dulu objek yang diikuti.",
  "**{N:Champ de vision}** (dalam 3D): angka besar menampilkan lebih banyak pemandangan, angka kecil memperbesar.",
  "**{N:Distance de vue}** (dalam 3D): lebih jauh dari itu, pemandangan tidak digambar lagi.",
  "**{N:Garder la vue actuelle}** (dalam 3D): permainan selalu dimulai dari tampilan yang sekarang ada di editor.",
 ]),
 ('p', "Untuk tahu semua tentang 4 pandangan, baca [Kamera adegan 3D](guide:camera-3d)."),

 ('h2', "{N:Ambiance}", 'ambiance'),
 ('p', "**Dalam 2D**, hanya ada satu pengaturan: **{N:Fond pendant le jeu}**. Sentuh **{N:Changer}** untuk memilih warna selain hitam. Kamu akan melihatnya saat menjalankan permainan."),
 ('p', "**Dalam 3D**, pilih dulu langit dari gambar kecil: cahaya dan kabut menyesuaikan sendiri. Setelah itu kamu bisa mengubah:"),
 ('img', 'scene_7.jpg', "Tab {N:Ambiance} pada adegan 3D"),
 ('ul', [
  "**{N:Ciel}**: warna langit, jika kamu memilih **{N:Couleur unie}**.",
  "**{N:Lumière générale}**: cahaya di daerah teduh.",
  "**{N:Brouillard}**: dari **{N:Aucun}** sampai tebal.",
  "**{N:Soleil}**: tinggi, arah, dan kekuatannya. Rendah di cakrawala, bayangannya panjang.",
 ]),

 ('h2', "{N:Physique, son}", 'physique'),
 ('p', "Di sini kamu mengatur cara objek jatuh dan apa yang terdengar."),
 ('img', 'scene_4.jpg', "Tab {N:Physique, son}"),
 ('ul', [
  "**{N:Gravité}**: makin besar angkanya, makin cepat semuanya jatuh. 0 = semua melayang.",
  "**{N:Musique}**: musik dari Assets-mu, **{N:Silence}**, atau **{N:Rien ne change}** untuk mempertahankan musik adegan sebelumnya.",
  "**{N:Volume}**: volume musik.",
 ]),

 ('h2', "{N:Image}", 'image'),
 ('p', "Tab ini mengubah warna seluruh gambar, seperti di film. Mulailah dengan **{N:Style tout prêt}**, misalnya **{N:Cinéma}** atau **{N:Rêve}**, lalu ubah penggesernya jika mau."),
 ('img', 'scene_5.jpg', "Tab {N:Image} dan halaman pertamanya, {N:Couleurs et netteté}"),
 ('ul', [
  "**{N:Bords lissés}**: tepi objek terlihat tidak terlalu bergerigi.",
  "**{N:Exposition}**: gambar lebih terang atau lebih gelap.",
  "**{N:Saturation}**: 100 = normal, 0 = hitam putih.",
  "**{N:Température}**: warna dingin di kiri, warna hangat di kanan.",
  "**{N:Lumières et objectif}**: halaman kedua, dengan pendar cahaya, sudut gelap, butiran, dan kabur gerak (hanya terlihat saat permainan).",
 ]),
 ('tip', "Untuk menghapus semuanya sekaligus, pilih gaya **{N:Aucun effet}**."),

 ('h2', "Kalau tidak berhasil", 'souci'),
 ('ul', [
  "**Kamera tidak mengikuti pahlawan**: **{N:Suivre l'objet}** masih **{N:Aucun}**, atau ada node yang mengubah kamera.",
  "**Latar tetap hitam saat permainan**: dalam 2D, ubah **{N:Fond pendant le jeu}** di tab **{N:Ambiance}**.",
  "**Musik tidak terdengar**: lihat **{N:Musique}** dan **{N:Volume}**, lalu suara perangkat.",
  "**Permainan lambat**: pilih gaya **{N:Aucun effet}**, dan dalam 3D atur **{N:Qualité 3D}** ke **{N:Basse}**.",
 ]),

 ('h2', "Langkah berikutnya", 'plus'),
 ('p', "Untuk mengatur satu objek, baca [Perilaku objek](guide:comportement). Untuk membuat musikmu, baca [Membuat musik](guide:musique)."),
]
