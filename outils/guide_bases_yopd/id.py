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
]
