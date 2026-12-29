"""Guide « Régler les lumières » (YopNext), langue : id. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Mengatur cahaya 2D dan 3D di YopNext"
MENU = "Mengatur cahaya"
SOUS_TITRE = "Panduan · dengan tangkapan layar"
DESCRIPTION = "Membuat malam, memasang lampu, dan mengubah kekuatannya di YopNext, dalam 2D dan 3D, di editor atau dengan node, disertai gambar."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi uji 276."
PIED = "YopNext · Mengatur cahaya"
BLOCS = [
 ('h2', "Dalam 2D: malam dan objek yang bercahaya", '2d'),
 ('p', "Dalam 2D, semuanya terang di awal. Buat malam dulu, lalu pilih objek yang menerangi."),
 ('img', 'lumieres_1.jpg', "Pahlawan menerangi sejauh 4 meter, api 2,5 meter"),
 ('img', 'lumieres/{langue}/nuit_2d.png', "Malam tiba, lalu pahlawan menerangi sekitarnya"),
 ('ul', [
  "**{N:Obscurité}**: `0` = siang terang, `100` = gelap total. Coba `85`.",
  "**{N:Lumière}**: pilih objek yang menerangi, lalu jaraknya dalam meter. `2` = cahaya kecil, `8` = cahaya besar, `0` = padam.",
 ]),
 ('tip', "Cahaya mengikuti objek. Untuk beberapa lampu, pakai satu node **{N:Lumière}** per objek. Untuk mengubahnya saat bermain, pakai lagi node ini dengan angka lain."),
 ('h2', "Dalam 3D: memasang lampu", 'lampe'),
 ('p', "Sentuh **{N:+ Ajouter...}** dan buka kelompok **{N:Lumières}**:"),
 ('ul', [
  "**{N:Lampe}**: menerangi semua di sekitarnya.",
  "**{N:Torche}**: sama, dengan nyala api, dan cahayanya sedikit bergetar.",
  "**{N:Projecteur}**: menerangi ke satu arah. Putar objek untuk mengarahkannya. Menu **{N:Effet}** menawarkan **{N:Vers l'avant}**, **{N:Vers le bas}**, atau **{N:Spectacle (tache nette, ombres)}**.",
 ]),
 ('p', "Lalu sentuh lampumu. Di jendela **{N:Réglages}**:"),
 ('ul', [
  "**{N:Couleur}**: menentukan warna **dan kekuatan** cahaya. Warna terang menerangi dengan kuat, warna gelap hanya sedikit.",
  "**{N:Largeur, hauteur, profondeur}**: makin besar objeknya, makin jauh cahayanya. Sentuh **{N:▶  Jouer}** untuk melihat hasilnya dengan jelas.",
 ]),
 ('img', 'lumieres_2.jpg', "Lampu yang sama dengan tiga warna: `#ffffff`, `#808080`, dan `#303030`"),
 ('h2', "Dalam 3D: membuat malam", 'nuit-3d'),
 ('p', "Di siang terang, lampu hampir tidak terlihat. Buka **{N:Réglages de la scène}**, tab **{N:Ambiance}**:"),
 ('ul', [
  "**{N:Force}** (bagian **{N:Soleil}**): turunkan. `0` = tanpa matahari.",
  "**{N:Lumière générale}**: pilih warna yang sangat gelap, misalnya biru malam.",
 ]),
 ('h2', "Dalam 3D: mengubah lampu saat bermain", 'jeu'),
 ('p', "Node **{N:Changer la couleur}** juga mengubah cahaya lampu. Di sini, lampu disentuh dan cahayanya berkurang:"),
 ('img', 'lumieres/{langue}/lampe_couleur.png', "Satu sentuhan meredupkan lampu"),
 ('ul', [
  "`#ffffff`: kekuatan penuh, putih.",
  "`#808080`: lebih lemah.",
  "`#303030`: sangat lemah.",
  "`#000000`: padam.",
 ]),
 ('tip', "Untuk cahaya hangat, coba `#ffb060`, lalu `#805830` untuk warna yang sama tetapi lebih lemah."),
 ('p', "Untuk meredupkan cahaya dalam beberapa langkah, taruh node **{N:Attendre}** di antara dua warna:"),
 ('img', 'lumieres/{langue}/lampe_douce.png', "Lampu meredup dalam dua langkah"),
 ('p', "Node **{N:Cacher}** dan **{N:Montrer}** juga memadamkan dan menyalakan lampu, tetapi objeknya ikut hilang bersama cahayanya."),
 ('h2', "Lampu yang berkedip-kedip", 'gresille'),
 ('p', "Lampu kadang terang, kadang redup, secara acak, seperti bohlam yang sudah tua:"),
 ('img', 'lumieres/{langue}/gresille.png', "Sepuluh kali per detik, YopNext memilih secara acak: terang atau redup"),
 ('ul', [
  "**{N:Répéter toutes les}**: `0.1` detik, dan `0` kali supaya tidak pernah berhenti. Hubungkan keluaran **{N:chaque}**.",
  "**{N:Une chance sur 100}**: `70` % dari waktu, lampu bersinar terang (keluaran **{N:oui}**). Jika tidak, lampu redup (keluaran **{N:non}**).",
  "Untuk lampu yang hampir rusak, pakai `40` %. Untuk padam total, pakai `#000000` sebagai ganti `#303030`.",
 ]),
 ('tip', "Untuk nyala api yang bergetar, pakai objek **{N:Torche}**: ia melakukannya sendiri, tanpa node."),
 ('h2', "Jika tidak berhasil", 'souci'),
 ('ul', [
  "**Lampu 3D tidak menerangi apa pun**: adegan terlalu terang, atau dekorasinya terlalu jauh. Buat malam, atau perbesar lampunya.",
  "**Dalam 2D, node {N:Lumière} tidak berpengaruh**: node **{N:Obscurité}** belum ada, atau nilainya `0`.",
  "**Lampu kurang kuat**: putih `#ffffff` adalah batas tertinggi. Pasang lampu kedua di sebelahnya.",
  "**{N:Halo lumineux} tidak menerangi dekorasi**: itu hanya pendar yang digambar di sekitar objek.",
 ]),
 ('h2', "Lebih lanjut", 'plus'),
 ('p', "Baca juga [Pengaturan adegan](guide:scene) · [Dasar-dasar dengan node](guide:bases)"),
]
