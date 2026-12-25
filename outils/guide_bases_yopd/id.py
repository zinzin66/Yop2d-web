"""Page « Les bases avec les nœuds » (YopD), langue : id. Mini fiches de quelques nœuds. Mise en forme : voir outils/generer_yopd.py ; recettes et images : recettes.py."""
TITRE = "Dasar-dasar dengan node"
MENU = "Dasar-dasar dengan node"
SOUS_TITRE = "Kartu mini: satu gambar, beberapa node, pengaturannya. Itu saja."
DESCRIPTION = "Kartu mini untuk pemula di YopD: menggerakkan objek, melompat, skor, nyawa, ganti adegan, memutar suara… Gambar node yang terhubung dan pengaturannya."
DEPUIS = "Nama **btn1**, **player**, **coin**… hanyalah contoh: pakai nama objekmu sendiri."
PIED = "YopD · Dasar-dasar dengan node"
BLOCS = [
 ('ul', [
  "[Menggerakkan objek dengan tombol](#deplacer-bouton)",
  "[Bergerak selama tombol ditekan](#tenir)",
  "[Melompat dengan tombol](#sauter)",
  "[Menampilkan skor](#afficher-score)",
  "[Mengambil koin](#ramasser)",
  "[Kehilangan nyawa](#perdre-vie)",
  "[Mulai lagi saat nyawa habis](#recommencer)",
  "[Melakukan sesuatu saat skor 10](#score-10)",
  "[Ganti adegan](#changer-scene)",
  "[Menyembunyikan dan menampilkan objek](#cacher-montrer)",
  "[Memutar suara](#jouer-son)",
  "[Menunggu, lalu bertindak](#attendre)",
  "[Menembakkan peluru](#tirer)",
  "[Menghancurkan musuh dengan peluru](#toucher-ennemi)",
  "[Musuh yang mengejar pemain](#poursuivre)",
  "[Memunculkan musuh](#apparaitre)",
  "[Menyentuh objek agar hilang](#toucher-detruire)",
  "[Kunci yang membuka pintu](#cle-porte)",
  "[Kembali ke awal saat jatuh](#tomber)",
  "[Kamera mengikuti pemain](#camera-suit)",
  "[Hitung mundur](#temps)",
  "[Angka acak](#hasard)",
  "[Memasang musik](#musique)",
  "[Menyimpan skor saat permainan ditutup](#garder-partie)",
 ]),

 ('h2', "Menggerakkan objek dengan tombol", 'deplacer-bouton'),
 ('p', "Setiap ketukan pada **btn1** membuat **player** maju satu meter ke kanan."),
 ('img', 'bases/{langue}/deplacer_bouton.png', "{N:Au clic sur un objet} → {N:Déplacer de}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: pilih **btn1**.",
  "**{N:Déplacer de}**: pilih **player**, **{N:X en plus}** = 1, **{N:Y en plus}** = 0.",
 ]),
 ('tip', "Ke kiri: X = -1. Ke atas: X = 0 dan Y = 1. Jarak dihitung dalam meter: dengan 10, objek akan cepat keluar dari layar."),

 ('h2', "Bergerak selama tombol ditekan", 'tenir'),
 ('p', "**player** bergerak selama jari tetap di **btn1**, dan berhenti saat jari diangkat."),
 ('img', 'bases/{langue}/tenir.png', "{N:Au clic sur un objet} → {N:Avancer} · {N:Fin de clic sur un objet} → {N:Arrêter}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: pilih **btn1**.",
  "**{N:Avancer}**: pilih **player**, 3 m/s.",
  "**{N:Fin de clic sur un objet}**: pilih **btn1**.",
  "**{N:Arrêter}**: pilih **player**.",
 ]),
 ('tip', "Ini dua rangkaian kecil yang terpisah. Untuk ke kiri, pakai -3."),

 ('h2', "Melompat dengan tombol", 'sauter'),
 ('p', "Setiap ketukan pada **btn1** membuat **player** melompat."),
 ('img', 'bases/{langue}/sauter.png', "{N:Au clic sur un objet} → {N:Sauter}"),
 ('ul', [
  "**Sebelumnya**: perilaku **player** adalah **{N:Tombe (gravité)}**, dan perilaku tanah adalah **{N:Solide (ne bouge pas)}**.",
  "**{N:Au clic sur un objet}**: pilih **btn1**.",
  "**{N:Sauter}**: pilih **player**, 2 m.",
 ]),
 ('tip', "Dengan [perilaku](guide:comportement) **{N:Personnage de plateforme}**, tombol lompat sudah tersedia: tidak perlu node."),

 ('h2', "Menampilkan skor", 'afficher-score'),
 ('p', "Setiap ketukan pada **btn1** menambah 1 poin, dan teks di layar berubah sendiri."),
 ('img', 'bases/{langue}/afficher_score.png', "{N:Au clic sur un objet} → {N:Ajouter à variable}"),
 ('ul', [
  "**Sebelumnya**: buat variabel **score**, bilangan bulat yang mulai dari 0 ([caranya](guide:variables)).",
  "**{N:Texte}**: pasang objek **{N:Texte}** dan tulis `Score: {score}` di dalamnya. Selama permainan, `{score}` menjadi angkanya. Tanpa node!",
  "**{N:Au clic sur un objet}**: pilih **btn1**.",
  "**{N:Ajouter à variable}**: pilih **score**, **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "Ini berlaku untuk semua variabelmu, misalnya `Lives: {lives}`."),

 ('h2', "Mengambil koin", 'ramasser'),
 ('p', "Saat **player** menyentuh koin, koin itu hilang dan skor naik 1. Ketiga node ini berlaku untuk semua koin."),
 ('img', 'bases/{langue}/ramasser.png', "{N:Quand touche un tag} → {N:Détruire} → {N:Ajouter à variable}"),
 ('ul', [
  "**Sebelumnya**: di pengaturan setiap koin, tulis **coin** di kotak **{N:Tag}**. Ini label yang dipakai bersama oleh beberapa objek.",
  "**{N:Quand touche un tag}**: pilih **player**, **{N:Tag}** = **coin**.",
  "**{N:Détruire}**: pilih **{N:L'objet concerné}**. Itu koin yang baru saja disentuh.",
  "**{N:Ajouter à variable}**: pilih **score**, **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "Untuk menambah suara, sambungkan **{N:Jouer un son}** di akhir."),

 ('h2', "Kehilangan nyawa", 'perdre-vie'),
 ('p', "Saat **player** menyentuh musuh, ia kehilangan satu nyawa."),
 ('img', 'bases/{langue}/perdre_vie.png', "{N:Quand touche un tag} → {N:Ajouter à variable}"),
 ('ul', [
  "**Sebelumnya**: buat variabel **lives** yang mulai dari 3, dan tulis **enemy** di kotak **{N:Tag}** setiap musuh.",
  "**{N:Quand touche un tag}**: pilih **player**, **{N:Tag}** = **enemy**.",
  "**{N:Ajouter à variable}**: pilih **lives**, **{N:Combien en plus}** = -1.",
 ]),
 ('tip', "Untuk mendapat nyawa, caranya sama dengan 1, bukan -1."),

 ('h2', "Mulai lagi saat nyawa habis", 'recommencer'),
 ('p', "Begitu **lives** mencapai 0, permainan mulai lagi dari awal dengan semua nyawa."),
 ('img', 'bases/{langue}/recommencer.png', "{N:Variable changée} → {N:Si variable} → {N:Recommencer le jeu}"),
 ('ul', [
  "**{N:Variable changée}**: pilih **lives**.",
  "**{N:Si variable}**: pilih **lives**, **{N:est au plus}**, 0.",
 ]),
 ('tip', "Pastikan node terakhir tersambung ke keluaran **{N:oui}**. Kartu ini cocok dengan “Kehilangan nyawa”."),

 ('h2', "Melakukan sesuatu saat skor 10", 'score-10'),
 ('p', "Begitu **score** mencapai 10, sebuah pesan muncul."),
 ('img', 'bases/{langue}/score_10.png', "{N:Variable changée} → {N:Si variable} → {N:Petit message}"),
 ('ul', [
  "**{N:Variable changée}**: pilih **score**.",
  "**{N:Si variable}**: pilih **score**, **{N:est égale à}**, 10.",
  "**{N:Petit message}**: **{N:Le texte}** = **Kamu menang!**",
 ]),
 ('tip', "Jika skor bisa melompat dari 9 ke 12, pilih **{N:est au moins}**, bukan **{N:est égale à}**. Pastikan node terakhir tersambung ke keluaran **{N:oui}**."),

 ('h2', "Ganti adegan", 'changer-scene'),
 ('p', "Ketukan pada **btn1** membuka adegan lain."),
 ('img', 'bases/{langue}/changer_scene.png', "{N:Au clic sur un objet} → {N:Aller à la scène}"),
 ('ul', [
  "**Sebelumnya**: buat adegan kedua.",
  "**{N:Au clic sur un objet}**: pilih **btn1**.",
  "**{N:Aller à la scène}**: pilih **Level 2**.",
 ]),
 ('tip', "Agar pergantian lebih halus, pakai node **{N:Aller à la scène en fondu}**."),

 ('h2', "Menyembunyikan dan menampilkan objek", 'cacher-montrer'),
 ('p', "**btn1** menyembunyikan **player**, **btn2** memunculkannya lagi."),
 ('img', 'bases/{langue}/cacher_montrer.png', "{N:Au clic sur un objet} → {N:Cacher} · {N:Au clic sur un objet} → {N:Montrer}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: pilih **btn1**.",
  "**{N:Cacher}**: pilih **player**.",
  "**{N:Au clic sur un objet}**: pilih **btn2**.",
  "**{N:Montrer}**: pilih **player**.",
 ]),
 ('tip', "Dengan **{N:Détruire}**, objek hilang selamanya. Dengan **{N:Cacher}**, objek bisa kembali."),

 ('h2', "Memutar suara", 'jouer-son'),
 ('p', "Setiap ketukan pada **btn1** memutar suara."),
 ('img', 'bases/{langue}/jouer_son.png', "{N:Au clic sur un objet} → {N:Jouer un son}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: pilih **btn1**.",
  "**{N:Jouer un son}**: pilih **{N:Pièce}**.",
 ]),
 ('tip', "Suara yang kamu tambahkan ke proyek ada di daftar yang sama."),

 ('h2', "Menunggu, lalu bertindak", 'attendre'),
 ('p', "2 detik setelah **btn1** diketuk, **player** menghilang."),
 ('img', 'bases/{langue}/attendre.png', "{N:Au clic sur un objet} → {N:Attendre} → {N:Cacher}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: pilih **btn1**.",
  "**{N:Attendre}**: 2 s.",
  "**{N:Cacher}**: pilih **player**.",
 ]),
 ('tip', "Selama menunggu, bagian lain permainan tetap berjalan."),

 ('h2', "Menembakkan peluru", 'tirer'),
 ('p', "Setiap **btn1** disentuh, **player** menembakkan peluru ke depan."),
 ('img', 'bases/{langue}/tirer.png', "{N:Au clic sur un objet} → {N:Tirer}"),
 ('ul', [
  "**Sebelumnya**: letakkan objek **bullet** di luar layar. Ini modelnya: setiap tembakan membuat salinannya.",
  "**{N:Au clic sur un objet}**: pilih **btn1**.",
  "**{N:Tirer}**: pilih **player**, **bullet**, 8 m/s.",
 ]),
 ('tip', "Di **{N:Tirer}**, pilih dulu siapa yang menembak, lalu pelurunya. Peluru hilang sendiri saat keluar dari layar."),

 ('h2', "Menghancurkan musuh dengan peluru", 'toucher-ennemi'),
 ('p', "Saat peluru menyentuh musuh, musuh itu hilang."),
 ('img', 'bases/{langue}/toucher_ennemi.png', "{N:Quand touche un tag} → {N:Détruire}"),
 ('ul', [
  "**Sebelumnya**: tulis **enemy** di kotak **{N:Tag}** setiap musuh.",
  "**{N:Quand touche un tag}**: pilih **bullet**, **{N:Tous ses pareils}**, **{N:Tag}** = **enemy**.",
  "**{N:Détruire}**: pilih **{N:L'objet concerné}**. Itu musuh yang baru saja terkena.",
 ]),
 ('tip', "Kartu ini melengkapi “Menembakkan peluru”. Untuk mendapat poin, sambungkan **{N:Ajouter à variable}** di akhir."),

 ('h2', "Musuh yang mengejar pemain", 'poursuivre'),
 ('p', "Sejak permainan dimulai, musuh bergerak ke arah **player** dan mengikutinya ke mana pun."),
 ('img', 'bases/{langue}/poursuivre.png', "{N:Au démarrage} → {N:Poursuivre}"),
 ('ul', [
  "**{N:Poursuivre}**: pilih **enemy**, **player**, 2 m/s.",
 ]),
 ('tip', "Pilih dulu siapa yang mengejar, lalu siapa yang dikejar. Agar pemain punya peluang, buat musuh lebih lambat darinya."),

 ('h2', "Memunculkan musuh", 'apparaitre'),
 ('p', "Setiap 2 detik, musuh baru jatuh dari atas layar, di tempat yang selalu berbeda."),
 ('img', 'bases/{langue}/apparaitre.png', "{N:Toutes les} → {N:Créer une copie à} · {N:Nombre au hasard}"),
 ('ul', [
  "**Sebelumnya**: letakkan objek **enemy** di luar layar, dengan [perilaku](guide:comportement) **{N:Tombe (gravité)}**. Ini modelnya.",
  "**{N:Toutes les}**: 2 s.",
  "**{N:Créer une copie à}**: pilih **enemy**, **{N:Y}** = 5.",
  "**{N:Nombre au hasard}**: **{N:De}** = -6, **{N:À}** = 6. Sambungkan belah ketupat hijaunya ke kotak **{N:X}**.",
 ]),
 ('tip', "Node hijau memberi angka yang berbeda setiap kali. Agar musuh selalu datang di tempat yang sama, lepaskan node itu dan tulis angka di **{N:X}**."),

 ('h2', "Menyentuh objek agar hilang", 'toucher-detruire'),
 ('p', "Sentuh balonnya: balon hilang dan kamu mendapat 1 poin."),
 ('img', 'bases/{langue}/toucher_detruire.png', "{N:Au clic sur un objet} → {N:Détruire} → {N:Ajouter à variable}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: pilih **balloon**.",
  "**{N:Détruire}**: pilih **balloon**.",
  "**{N:Ajouter à variable}**: pilih **score**, **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "Objek bisa disentuh seperti tombol: tidak perlu menaruh tombol di atasnya."),

 ('h2', "Kunci yang membuka pintu", 'cle-porte'),
 ('p', "Saat **player** menyentuh kunci, kunci dan pintu hilang. Jalannya terbuka!"),
 ('img', 'bases/{langue}/cle_porte.png', "{N:Quand se touchent} → {N:Détruire} → {N:Détruire}"),
 ('ul', [
  "**Sebelumnya**: perilaku pintu adalah **{N:Solide (ne bouge pas)}**: pintu menghalangi jalan.",
  "**{N:Quand se touchent}**: pilih **player**, **key**.",
  "**{N:Détruire}**: pilih **key**.",
  "**{N:Détruire}**: pilih **door**.",
 ]),
 ('tip', "Untuk suara pintu, sambungkan **{N:Jouer un son}** di akhir."),

 ('h2', "Kembali ke awal saat jatuh", 'tomber'),
 ('p', "Jika **player** jatuh ke lubang, ia kembali ke tempatnya semula."),
 ('img', 'bases/{langue}/tomber.png', "{N:Tombe dans le vide} → {N:Remettre au départ}"),
 ('ul', [
  "**{N:Tombe dans le vide}**: pilih **player**.",
  "**{N:Remettre au départ}**: pilih **player**.",
 ]),
 ('tip', "Agar juga kehilangan nyawa, sambungkan **{N:Ajouter à variable}** di akhir, dengan **lives** dan -1."),

 ('h2', "Kamera mengikuti pemain", 'camera-suit'),
 ('p', "Tampilan bergerak bersama **player**: levelmu bisa jauh lebih besar dari layar."),
 ('img', 'bases/{langue}/camera_suit.png', "{N:Au démarrage} → {N:La caméra suit}"),
 ('ul', [
  "**{N:La caméra suit}**: pilih **player**.",
 ]),
 ('tip', "Pasang dekorasi di dalam adegan. Pada latar kosong, gerakan kamera tidak terlihat."),

 ('h2', "Hitung mundur", 'temps'),
 ('p', "Waktu berkurang 1 setiap detik dan berhenti di 0."),
 ('img', 'bases/{langue}/temps.png', "{N:Toutes les} → {N:Si variable} → {N:Ajouter à variable}"),
 ('ul', [
  "**Sebelumnya**: buat variabel **time** yang mulai dari 30, dan pasang objek **{N:Texte}** yang berisi `Time: {time}`.",
  "**{N:Toutes les}**: 1 s.",
  "**{N:Si variable}**: pilih **time**, **{N:est plus grande que}**, 0.",
  "**{N:Ajouter à variable}**: pilih **time**, **{N:Combien en plus}** = -1.",
 ]),
 ('tip', "Untuk melakukan sesuatu saat waktu habis, pakai kartu [Melakukan sesuatu saat skor 10](#score-10), dengan **time** dan 0. Pastikan node terakhir tersambung ke keluaran **{N:oui}**."),

 ('h2', "Angka acak", 'hasard'),
 ('p', "Setiap sentuhan pada **btn1** mengundi angka dari 1 sampai 6, seperti dadu."),
 ('img', 'bases/{langue}/hasard.png', "{N:Au clic sur un objet} → {N:Tirer au hasard}"),
 ('ul', [
  "**Sebelumnya**: buat variabel **number**, dan pasang objek **{N:Texte}** yang berisi `{number}`.",
  "**{N:Au clic sur un objet}**: pilih **btn1**.",
  "**{N:Tirer au hasard}**: pilih **number**, **{N:De}** = 1, **{N:À}** = 6.",
 ]),
 ('tip', "Untuk peluang satu banding dua, undi angka dari 1 sampai 2."),

 ('h2', "Memasang musik", 'musique'),
 ('p', "Musik mulai bersama permainan dan berulang terus."),
 ('img', 'bases/{langue}/musique.png', "{N:Au démarrage} → {N:Jouer une musique}"),
 ('ul', [
  "**Sebelumnya**: tambahkan musik ke **{N:Assets}** proyekmu, atau buat sendiri dengan [alat Musik](guide:musique).",
  "**{N:Jouer une musique}**: pilih **game**.",
 ]),
 ('tip', "Musik tetap berjalan saat berganti adegan. Untuk menghentikannya: **{N:Arrêter la musique}**."),

 ('h2', "Menyimpan skor saat permainan ditutup", 'garder-partie'),
 ('p', "Skor disimpan setiap kali berubah, dan kembali saat permainan dibuka lagi."),
 ('img', 'bases/{langue}/garder_partie.png', "{N:Variable changée} → {N:Garder la partie} · {N:Au démarrage} → {N:Reprendre la partie}"),
 ('ul', [
  "**{N:Variable changée}**: pilih **score**.",
 ]),
 ('tip', "Semua variabel permainan disimpan, bukan hanya skor. Untuk mulai dari nol: **{N:Effacer la partie gardée}**."),
]
