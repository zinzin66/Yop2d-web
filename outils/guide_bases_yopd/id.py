"""Page « Les bases avec les nœuds » (YopNext), langue : id. Mini fiches de quelques nœuds. Mise en forme : voir outils/generer_yopd.py ; recettes et images : recettes.py."""
TITRE = "Dasar-dasar dengan node"
MENU = "Dasar-dasar dengan node"
SOUS_TITRE = "Kartu mini: satu gambar, beberapa node, pengaturannya. Itu saja."
DESCRIPTION = "Kartu mini untuk pemula di YopNext: menggerakkan objek, melompat, skor, nyawa, ganti adegan, memutar suara… Gambar node yang terhubung dan pengaturannya."
DEPUIS = "Nama **btn1**, **player**, **coin**… hanyalah contoh: pakai nama objekmu sendiri."
PIED = "YopNext · Dasar-dasar dengan node"
BLOCS = [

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
 ('tip', "Di editor, untuk cepat berpindah dari satu adegan ke adegan lain: ketuk nama adegan di atas, lalu ketuk adegan yang diinginkan **dua kali**. Adegan terbuka dan jendela tertutup."),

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

 ('h2', "Mengetahui saat masuk ke sebuah zona", 'zone'),
 ('p', "Zona adalah persegi panjang yang **tidak terlihat saat bermain**. Gunanya menjalankan sesuatu saat **player** masuk, dan hal lain saat ia keluar: pesan, pintu, jebakan, garis akhir…"),
 ('img', 'bases/{langue}/zone_scene.png', "Di editor, zona terlihat: persegi panjang hijau yang dipilih."),
 ('img', 'bases/{langue}/zone.png', "{N:Quand se touchent} → {N:Petit message} · {N:Ne se touchent plus} → {N:Petit message}"),
 ('ul', [
  "**Sebelumnya**: ketuk **{N:+ Ajouter...}** → **{N:Zone}**. Taruh di mana saja, lalu tarik gagangnya untuk memperbesar.",
  "**{N:Quand se touchent}**: pilih **player**, **{N:Zone}**.",
  "**{N:Petit message}**: **{N:Le texte}** = **Halo!**",
  "**{N:Ne se touchent plus}**: pilih **player**, **{N:Zone}**.",
  "**{N:Petit message}**: **{N:Le texte}** = **Dadah!**",
 ]),
 ('img', 'bases/{langue}/zone_jeu.png', "Saat bermain zona tidak terlihat, tetapi **player** benar-benar di dalamnya: pesannya muncul. Garis putus-putus, ditambahkan di sini, menunjukkan letaknya."),
 ('tip', "Sebagai ganti pesan, sambungkan apa saja: **{N:Détruire}**, **{N:Jouer un son}**, **{N:Aller à la scène}**…"),
 ('tip', "Zona tidak menghalangi **player**: ia lewat begitu saja. Untuk membuat dinding tak terlihat, pilih [perilaku](guide:comportement) **{N:Solide (ne bouge pas)}**. Biarkan zona tetap lurus: kalau diputar, zona tetap bereaksi seolah-olah lurus."),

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

 ('h2', "Menjeda permainan", 'pause'),
 ('p', "**btn1** menghentikan semuanya, **btn2** melanjutkan permainan."),
 ('img', 'bases/{langue}/pause.png', "{N:Au clic sur un objet} → {N:Pause du jeu} · {N:Au clic sur un objet} → {N:Pause du jeu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: pilih **btn1**.",
  "**{N:Pause du jeu}**: pilih **{N:Mettre en pause}**.",
  "**{N:Au clic sur un objet}**: pilih **btn2**.",
  "**{N:Pause du jeu}**: pilih **{N:Reprendre}**.",
 ]),
 ('tip', "Tombol tetap berfungsi selama jeda: begitulah cara melanjutkannya."),

 ('h2', "Membuat karakter berbicara", 'dialogue'),
 ('p', "Saat **player** menyentuh **friend**, sebuah kalimat muncul di bawah layar."),
 ('img', 'bases/{langue}/dialogue.png', "{N:Quand se touchent} → {N:Dire}"),
 ('ul', [
  "**{N:Quand se touchent}**: pilih **player**, **friend**.",
  "**{N:Dire}**: **{N:Qui parle}** = **friend**, **{N:Le texte}** = **Halo!**",
 ]),
 ('tip', "Sentuh kalimatnya untuk menutupnya. Permainan tetap berjalan di belakangnya: untuk menghentikannya, pakai juga kartu [Menjeda permainan](#pause)."),

 ('h2', "Mengganti gambar objek", 'changer-image'),
 ('p', "Sentuhan pada **btn1** memberi **player** gambar lain."),
 ('img', 'bases/{langue}/changer_image.png', "{N:Au clic sur un objet} → {N:Changer l'image}"),
 ('ul', [
  "**Sebelumnya**: **player** adalah gambar, dan gambar kedua, **happy**, ada di **{N:Assets}** proyekmu.",
  "**{N:Au clic sur un objet}**: pilih **btn1**.",
  "**{N:Changer l'image}**: pilih **player**, **{N:Nom de l'image}** = **happy**.",
 ]),
 ('tip', "Tulis nama gambar persis seperti di **{N:Assets}**."),

 ('h2', "Memperbesar objek", 'grandir'),
 ('p', "Sentuhan pada **btn1** membuat **player** dua kali lebih besar dalam setengah detik."),
 ('img', 'bases/{langue}/grandir.png', "{N:Au clic sur un objet} → {N:Grandir en douceur}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: pilih **btn1**.",
  "**{N:Grandir en douceur}**: pilih **player**, **{N:Taille}** = 2, **{N:Secondes}** = 0.5.",
 ]),
 ('tip', "Untuk kembali ke ukuran normal: 1. Untuk mengecilkan: 0.5."),

 ('h2', "Objek yang mengikuti jari", 'suivre-doigt'),
 ('p', "Selama jari ada di layar, **player** bergerak ke arahnya."),
 ('img', 'bases/{langue}/suivre_doigt.png', "{N:Au démarrage} → {N:Suivre le doigt}"),
 ('ul', [
  "**{N:Suivre le doigt}**: pilih **player**, 10 m/s.",
 ]),
 ('tip', "Saat jari diangkat, ia berhenti. Agar tidak mengikuti lagi sama sekali, isi 0 m/s."),

 ('h2', "Platform yang bolak-balik", 'aller-retour'),
 ('p', "Sejak permainan dimulai, platform maju 3 m, kembali, lalu mengulang."),
 ('img', 'bases/{langue}/aller_retour.png', "{N:Au démarrage} → {N:Aller-retour}"),
 ('ul', [
  "**{N:Aller-retour}**: pilih **platform**, 3 m.",
 ]),
 ('tip', "Ini juga cocok untuk musuh yang berpatroli. Untuk membawa pemain, lebih baik pakai [perilaku](guide:comportement) **{N:Plateforme mobile}**: tanpa node."),

 ('h2', "Menyimpan skor terbaik", 'record'),
 ('p', "Saat skor melewati rekor, rekor mengambil nilainya."),
 ('img', 'bases/{langue}/record.png', "{N:Variable changée} → {N:Si variable} → {N:Modifier variable} · {N:Valeur de variable}"),
 ('ul', [
  "**Sebelumnya**: buat dua variabel, **score** dan **record**, yang mulai dari 0.",
  "**{N:Variable changée}**: pilih **score**.",
  "**{N:Si variable}**: pilih **record**, **{N:est plus petite que}**.",
  "**{N:Modifier variable}**: pilih **record**.",
  "**{N:Valeur de variable}**: pilih **score**. Sambungkan belah ketupat hijaunya ke kedua kotak, seperti pada gambar.",
 ]),
 ('tip', "Agar rekor kembali lain kali, pakai juga kartu [Menyimpan skor saat permainan ditutup](#garder-partie) dengan dua perubahan: pilih **record**, bukan **score**, dan sambungkan **{N:Modifier variable}** (**score**, 0) setelah **{N:Reprendre la partie}**, agar skor mulai lagi dari 0."),

 ('h2', "Memutar objek", 'tourner'),
 ('p', "Sejak permainan dimulai, roda berputar tanpa henti."),
 ('img', 'bases/{langue}/tourner.png', "{N:Au démarrage} → {N:Tourner}"),
 ('ul', [
  "**{N:Tourner}**: pilih **wheel**, 90 °/s.",
 ]),
 ('tip', "90 °/s berarti satu putaran dalam 4 detik. Dengan -90, roda berputar ke arah sebaliknya."),

 ('h2', "Menggetarkan layar", 'trembler'),
 ('p', "Saat **player** menyentuh musuh, layar bergetar dan terdengar suara pukulan."),
 ('img', 'bases/{langue}/trembler.png', "{N:Quand touche un tag} → {N:Tremblement} → {N:Jouer un son}"),
 ('ul', [
  "**Sebelumnya**: tulis **enemy** di kotak **{N:Tag}** setiap musuh.",
  "**{N:Quand touche un tag}**: pilih **player**, **{N:Tag}** = **enemy**.",
  "**{N:Tremblement}**: 0.4 s.",
  "**{N:Jouer un son}**: pilih **{N:Coup}**.",
 ]),
 ('tip', "Buat getarannya singkat: kurang dari setengah detik sudah cukup."),

 ('h2', "Bintang saat mengambil benda", 'etoiles'),
 ('p', "Koin hilang dalam hujan bintang kecil."),
 ('img', 'bases/{langue}/etoiles.png', "{N:Quand touche un tag} → {N:Salve de particules} → {N:Détruire}"),
 ('ul', [
  "**Sebelumnya**: tulis **coin** di kotak **{N:Tag}** setiap koin.",
  "**{N:Quand touche un tag}**: pilih **player**, **{N:Tag}** = **coin**.",
  "**{N:Salve de particules}**: pilih **{N:L'objet concerné}**, **{N:Étoiles}**.",
  "**{N:Détruire}**: pilih **{N:L'objet concerné}**. Itu koin yang baru saja disentuh.",
 ]),
 ('tip', "Taruh **{N:Détruire}** paling akhir. Untuk poin, sambungkan **{N:Ajouter à variable}** sesudahnya."),

 ('h2', "Pergi ke tempat tertentu", 'glisser'),
 ('p', "Sentuhan pada **btn1** membuat **player** meluncur ke sebuah titik dalam 1 detik."),
 ('img', 'bases/{langue}/glisser.png', "{N:Au clic sur un objet} → {N:Glisser vers un point}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: pilih **btn1**.",
  "**{N:Glisser vers un point}**: pilih **player**, 1 s, **{N:X}** = 4, **{N:Y}** = 1.",
 ]),
 ('tip', "Titik X = 0, Y = 0 adalah tengah adegan. Untuk langsung ke sana, pakai **{N:Placer à}**."),

 ('h2', "Melompat dengan menyentuh layar", 'toucher-ecran'),
 ('p', "Sentuh layar di mana saja: **player** melompat."),
 ('img', 'bases/{langue}/toucher_ecran.png', "{N:Au toucher de l'écran} → {N:Sauter}"),
 ('ul', [
  "**Sebelumnya**: perilaku **player** adalah **{N:Tombe (gravité)}**, perilaku lantai adalah **{N:Solide (ne bouge pas)}**.",
  "**{N:Sauter}**: pilih **player**, 2 m.",
 ]),
 ('tip', "Praktis di ponsel: tidak perlu tombol."),

 ('h2', "Bergerak dengan joystick", 'joystick'),
 ('p', "Pemain mendorong joystick, **player** bergerak ke arah itu."),
 ('img', 'bases/{langue}/joystick.png', "{N:Au démarrage} → {N:Bouger au joystick}"),
 ('ul', [
  "**{N:Bouger au joystick}**: pilih **player**, 4 m/s.",
 ]),
 ('tip', "Joystick muncul sendiri di layar selama permainan. Agar lebih cepat, naikkan m/s."),

 ('h2', "Tetap di dalam layar", 'rester-ecran'),
 ('p', "**player** ditahan oleh tepi layar."),
 ('img', 'bases/{langue}/rester_ecran.png', "{N:Au démarrage} → {N:Garder dans l'écran}"),
 ('ul', [
  "**{N:Garder dans l'écran}**: pilih **player**, **{N:Oui}**.",
 ]),
 ('tip', "Agar muncul lagi dari sisi lain, pakai **{N:Traverser l'écran}** sebagai gantinya."),

 ('h2', "Menaruh objek di tempat yang tepat", 'poser'),
 ('p', "Seret **apple** dengan jari. Kalau dilepas di atas **basket**, kamu menang."),
 ('img', 'bases/{langue}/poser.png', "{N:Quand on lâche un objet} → {N:Si se touchent} → {N:Petit message}"),
 ('ul', [
  "**Sebelumnya**: perilaku **apple** adalah **{N:Glissé au doigt}**, dengan **{N:Gravité (0 = flotte)}** = 0 dan **{N:Freinage}** = 10: objek diam di tempat ia dilepas.",
  "**{N:Quand on lâche un objet}**: pilih **apple**.",
  "**{N:Si se touchent}**: pilih **apple**, **basket**.",
  "**{N:Petit message}**: **{N:Le texte}** = **Kamu menang!**",
 ]),
 ('tip', "Dengan keluaran **{N:non}**, objek bisa dikembalikan ke tempatnya: sambungkan **{N:Remettre au départ}**."),

 ('h2', "Mengganti teks", 'changer-texte'),
 ('p', "Sentuhan pada **btn1** mengganti tulisan di layar."),
 ('img', 'bases/{langue}/changer_texte.png', "{N:Au clic sur un objet} → {N:Modifier le texte}"),
 ('ul', [
  "**Sebelumnya**: tambahkan objek **{N:Texte}** dan beri nama **text**.",
  "**{N:Au clic sur un objet}**: pilih **btn1**.",
  "**{N:Modifier le texte}**: pilih **text**, **{N:Le texte}** = **Halo!**",
 ]),
 ('tip', "Untuk menampilkan variabel, tulis namanya di dalam kurung kurawal, misalnya `{score}`."),

 ('h2', "Berkedip saat terkena", 'clignoter'),
 ('p', "Saat **player** menyentuh musuh, ia berkedip selama 1 detik."),
 ('img', 'bases/{langue}/clignoter.png', "{N:Quand touche un tag} → {N:Clignoter}"),
 ('ul', [
  "**Sebelumnya**: tulis **enemy** di kotak **{N:Tag}** setiap musuh.",
  "**{N:Quand touche un tag}**: pilih **player**, **{N:Tag}** = **enemy**.",
  "**{N:Clignoter}**: pilih **player**, 1 s.",
 ]),
 ('tip', "Agar juga kehilangan nyawa, pakai kartu [Kehilangan nyawa](#perdre-vie) lalu sambungkan **{N:Clignoter}** sesudahnya."),

 ('h2', "Musuh yang tahan 3 pukulan", 'plusieurs-coups'),
 ('p', "Setiap sentuhan pada musuh mengurangi satu nyawanya. Pada yang ketiga, ia hilang."),
 ('img', 'bases/{langue}/plusieurs_coups.png', "{N:Au démarrage} → {N:Donner de la vie} · {N:Au clic sur un objet} → {N:Enlever de la vie} · {N:Quand n'a plus de vie} → {N:Détruire}"),
 ('ul', [
  "**{N:Donner de la vie}**: pilih **enemy**, **{N:Points de vie}** = 3.",
  "**{N:Au clic sur un objet}**: pilih **enemy**.",
  "**{N:Enlever de la vie}**: pilih **enemy**, **{N:Combien}** = 1.",
  "**{N:Quand n'a plus de vie}**: pilih **enemy**.",
  "**{N:Détruire}**: pilih **enemy**.",
 ]),
 ('tip', "Dengan peluru: mulai dengan **{N:Quand touche un tag}**, seperti di kartu [Menghancurkan musuh dengan peluru](#toucher-ennemi), dan pilih **{N:L'objet concerné}** di **{N:Enlever de la vie}**."),

 ('h2', "Bilah nyawa", 'barre-vie'),
 ('p', "Bilah kecil di atas **player** menunjukkan sisa nyawa."),
 ('img', 'bases/{langue}/barre_vie.png', "{N:Au démarrage} → {N:Barre au-dessus} · {N:Variable changée} · {N:Valeur de variable}"),
 ('ul', [
  "**Sebelumnya**: buat variabel **lives**, bilangan bulat yang mulai dari 3.",
  "**{N:Barre au-dessus}**: pilih **player**, **{N:Maximum}** = 3.",
  "**{N:Variable changée}**: pilih **lives**.",
  "**{N:Valeur de variable}**: pilih **lives**. Sambungkan belah ketupat hijaunya ke kotak **{N:Valeur}**.",
 ]),
 ('tip', "Kedua peristiwa menuju node yang sama: bilah ada sejak awal, lalu berubah setiap kali nyawa hilang. Untuk kehilangan nyawa: [Kehilangan nyawa](#perdre-vie)."),

 ('h2', "Jangan menembak terlalu cepat", 'tir-delai'),
 ('p', "Walaupun **btn1** disentuh sangat cepat, paling banyak satu peluru keluar setiap 0,5 detik."),
 ('img', 'bases/{langue}/tir_delai.png', "{N:Au clic sur un objet} → {N:Pas plus souvent que} → {N:Tirer}"),
 ('ul', [
  "**Sebelumnya**: siapkan peluru seperti di kartu [Menembakkan peluru](#tirer).",
  "**{N:Au clic sur un objet}**: pilih **btn1**.",
  "**{N:Pas plus souvent que}**: 0.5 s.",
  "**{N:Tirer}**: pilih **player**, **bullet**, 8 m/s.",
 ]),
 ('tip', "Pastikan **{N:Tirer}** tersambung ke keluaran **{N:oui}**. Ini juga cocok untuk lompatan atau tebasan pedang."),

 ('h2', "Mengulang saat waktu habis", 'temps-fini'),
 ('p', "Setelah 30 detik, adegan dimulai lagi."),
 ('img', 'bases/{langue}/temps_fini.png', "{N:Au démarrage} → {N:Compte à rebours} · {N:Fin du compte à rebours} → {N:Recommencer la scène}"),
 ('ul', [
  "**{N:Compte à rebours}**: **{N:Nom}** = **timer**, **{N:Secondes}** = 30.",
  "**{N:Fin du compte à rebours}**: **{N:Nom}** = **timer**.",
 ]),
 ('tip', "Tulis nama yang sama di kedua node. Untuk menampilkan detik di layar, lebih baik pakai kartu [Hitung mundur](#temps)."),

 ('h2', "Berganti adegan dengan halus", 'fondu'),
 ('p', "Sentuhan pada **btn1**: layar menjadi hitam, lalu adegan baru muncul."),
 ('img', 'bases/{langue}/fondu.png', "{N:Au clic sur un objet} → {N:Aller à la scène en fondu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: pilih **btn1**.",
  "**{N:Aller à la scène en fondu}**: pilih **Level 2**, 0.5 s.",
 ]),
 ('tip', "Untuk perpindahan yang lebih lambat, isi 1 s."),

 ('h2', "Mematikan dan menyalakan suara", 'couper-son'),
 ('p', "**btn1** mematikan semua suara, **btn2** menyalakannya lagi."),
 ('img', 'bases/{langue}/couper_son.png', "{N:Au clic sur un objet} → {N:Volume général} · {N:Au clic sur un objet} → {N:Volume général}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: pilih **btn1**.",
  "**{N:Volume général}**: pilih **{N:Tout}**, 0 %.",
  "**{N:Au clic sur un objet}**: pilih **btn2**.",
  "**{N:Volume général}**: pilih **{N:Tout}**, 100 %.",
 ]),
 ('tip', "Untuk mematikan musik saja, pilih **{N:Musique}**, bukan **{N:Tout}**."),

 ('h2', "Tombol keluar", 'quitter'),
 ('p', "Sentuhan pada **btn1** menutup permainan."),
 ('img', 'bases/{langue}/quitter.png', "{N:Au clic sur un objet} → {N:Quitter le jeu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: pilih **btn1**.",
 ]),
 ('tip', "Di YopNext, permainan berhenti dan kamu kembali ke proyekmu."),
]
