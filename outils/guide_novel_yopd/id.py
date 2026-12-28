"""Guide « Le mode Novel » (YopD), indonésien (mêmes blocs que fr.py). Traduit par Claude, pas relu."""
TITRE = "Mode Novel: cerita dalam bentuk kartu"
MENU = "Mode Novel"
SOUS_TITRE = "Perkenalan · dengan tangkapan layar"
DESCRIPTION = "Di YopD, buat visual novel seperti membuat komik: setiap kartu adalah adegan sungguhan, kamu menghubungkan kartu-kartunya, menentukan kapan pindah ke kartu berikutnya, dan menambahkan node hanya kalau kamu mau."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopD. Tangkapan layar berasal dari versi uji 206, dalam bahasa Prancis. Halaman ini akan dilengkapi sedikit demi sedikit."
PIED = "YopD · mode Novel"
BLOCS = [
 ('h2', "Cerita yang disusun seperti komik", 'idee'),
 ('p', "Di mode **{N:Novel}**, ceritamu adalah sebuah **peta**: setiap gambar kecil adalah satu adegan, dan panah menghubungkannya. Kamu melihat seluruh ceritamu sekaligus, lengkap dengan jalur dan akhirnya."),
 ('p', "Setiap gambar kecil adalah **adegan sungguhan** di YopD: latar, karakter, dialog… dan semua yang bisa dilakukan YopD. Cerita lengkap, dengan pilihan dan beberapa akhir, bisa dibuat **tanpa satu node pun**. Node hanyalah tambahan, untuk membuat adegan semakin hidup."),

 ('h2', "1. Membuat proyek Novel", 'creer'),
 ('ol', [
  "Di layar awal YopD, sentuh **{N:+ Créer un projet...}**.",
  "Tulis **{N:Nom du jeu}**.",
  "Di **{N:Première scène}**, pilih **{N:Novel}**.",
  "Pilih arah layar: **{N:Paysage (couché)}** atau **{N:Portrait (debout)}**.",
  "Sentuh **{N:Créer}**.",
 ]),
 ('img', 'novel_1.jpg', "Jendela {N:Nouveau projet}, dengan {N:Novel} terpilih"),
 ('tip', "YopD menyiapkan sendiri **{N:Écran titre}** (adegan {N:Départ}) dan **{N:Menu du joueur}** (simpanan, riwayat, putar otomatis…). Keduanya adegan biasa: kamu bebas mengubahnya."),

 ('h2', "2. Peta cerita", 'carte'),
 ('p', "Tombol **{N:Histoire}** di bagian atas membuka peta. Setiap gambar kecil menampilkan foto adegannya."),
 ('img', 'novel_2.jpg', "Peta: {N:Écran titre}, lalu “La rencontre” (Pertemuan), lalu “Lina et Tom” (Lina dan Tom), yang menuju ke dua adegan"),
 ('ul', [
  "**Sentuh** gambar kecil untuk memilihnya; **sentuh lagi** untuk membukanya.",
  "**Geser** gambar kecil untuk memindahkannya; geser latar untuk berkeliling di peta.",
  "Panel **{N:Scènes}** di kiri: {N:+ Nouvelle}, {N:Ouvrir}, {N:Dupliquer}, {N:Renommer}, {N:Départ} (adegan tempat game dimulai), {N:Dupliquer sans les textes} (salinannya tetap punya latar, karakter, dan panah, tetapi tanpa kalimatnya), dan {N:Supprimer}.",
  "**{N:Menu du joueur}** diletakkan terpisah (label “HUD”): menu ini tampil di atas seluruh cerita, jadi tidak perlu dihubungkan.",
 ]),

 ('h2', "3. Menghubungkan kartu", 'relier'),
 ('ol', [
  "Tarik panah kecil **▶** di sisi kanan gambar kecil ke gambar kecil lain: kedua adegan pun terhubung.",
  "Lepaskan panah di tempat kosong: YopD membuat **adegan baru** yang sudah terhubung.",
  "Dua panah yang keluar dari gambar kecil yang sama membentuk sebuah **pilihan**: kabelnya berubah menjadi oranye.",
 ]),

 ('h2', "4. Di dalam kartu: adegan sungguhan", 'scene'),
 ('p', "Buka sebuah gambar kecil: isinya adalah adegan YopD, dengan latar dan karakternya. Di bagian bawah, sebuah bilah mengumpulkan semua yang kamu perlukan untuk bercerita:"),
 ('img', 'novel_4.jpg', "Adegan “Dans la maison” (Di dalam rumah) dan bilah bawah"),
 ('ul', [
  "**{N:Personnages}**: siapa saja yang ada di adegan.",
  "**{N:Dialogue}**: kalimat-kalimatnya, dalam sebuah tabel (siapa yang bicara, teksnya, lanjut saat disentuh atau setelah beberapa detik).",
  "**{N:Suite de la scène|Suite}**: kapan dan ke adegan mana cerita berlanjut (lihat di bawah).",
  "**{N:Ambiance}**, **{N:Style}**: suasana adegan dan tampilan teksnya.",
  "**{N:Chrono}**: waktu terbatas untuk menjawab.",
  "**{N:Champ de texte}**: pemain menulis sesuatu (namanya, sebuah kode…).",
  "**{N:Langues}**: cerita dalam beberapa bahasa.",
 ]),

 ('h2', "5. Jendela Lanjutan: kapan pindah ke adegan berikutnya", 'suite'),
 ('p', "Setiap panah di peta juga ada di sini, dengan nama adegan tujuannya. Untuk masing-masing, **{N:quand :}** menentukan apa yang memicunya:"),
 ('img', 'novel_5.jpg', "5 cara untuk pindah ke adegan berikutnya"),
 ('ul', [
  "**{N:fin du dialogue}**: pindah begitu kalimat terakhir selesai dibaca.",
  "**{N:une réponse}**: sebuah tombol muncul, dengan teks yang kamu tulis (di sini “Je vais vous aider !”, artinya Aku akan membantu kalian!).",
  "**{N:un chrono}**: pindah setelah beberapa detik.",
  "**{N:un toucher}**: pemain menyentuh sebuah objek di adegan (pintu, kunci…).",
  "**{N:une variable}**: pindah kalau sebuah variabel punya nilai yang tepat (kode yang benar, hati yang cukup…).",
 ]),
 ('p', "Di bawah sebuah jawaban, **{N:donne :}** mengubah variabel saat pemain memilihnya: misalnya “amitie” (persahabatan) {N:ajoute} 1. Begitulah cara menghitung hati persahabatan."),
 ('img', 'novel_3.jpg', "Dua jawaban: yang pertama memberi +1 untuk “amitie”"),
 ('ul', [
  "**{N:Choisir sur l'image}**: taruh tombol jawaban di mana pun kamu mau pada gambar.",
  "**{N:Voir la carte}**: kembali ke peta cerita.",
  "**{N:+ Lancer mon nœud}**: panah tidak menuju ke sebuah adegan, melainkan menjalankan salah satu node kamu (misalnya animasi kecil sebelum cerita berlanjut).",
 ]),
 ('tip', "Semua ini berjalan **tanpa node**: YopD membaca panahnya sendiri. Cerita utuh, dengan pilihan, timer, dan beberapa akhir, bisa disusun dengan peta dan jendela {N:Suite de la scène|Suite}."),

 ('h2', "6. Node, untuk melangkah lebih jauh (kalau kamu mau)", 'noeuds'),
 ('p', "Karena setiap kartu adalah adegan sungguhan, kamu bisa membuka halaman **{N:Nœuds}** miliknya dan menambahkan semua yang bisa dilakukan YopD. Beberapa ide:"),
 ('ul', [
  "**Video**: taruh objek {N:Vidéo} di adegan, lalu node {N:Jouer la vidéo} (pembuka, kenangan, layar televisi…).",
  "**Animasi**: karakter yang melompat-lompat, pintu yang terbuka, dengan {N:Jouer une animation}.",
  "**Mini-game**: sebuah adegan bisa menjadi game 2D kecil sungguhan. Lihat [Mini-game dalam ceritamu](guide:novel#mini-jeu).",
  "**Node khusus Novel**: {N:Quand le dialogue est fini}, {N:Lancer le dialogue}, {N:Aller à la ligne du dialogue}, {N:Poser un choix}…",
 ]),
 ('p', "Apa pun yang kamu bayangkan: peta menceritakan kisahnya, node membuatnya hidup."),

 ('h2', "7. Mini-game dalam ceritamu", 'mini-jeu'),
 ('p', "Mini-game adalah adegan seperti yang lain: di peta, sentuh **{N:+ Nouvelle}** dan buat game-mu di dalamnya. Lalu pilih cara ia masuk ke cerita:"),
 ('ul', [
  "**Menggantikan gambar** (paling mudah): hubungkan adegan sebelumnya ke mini-game dengan panah, seperti kartu lainnya.",
  "**Di atas gambar**: di adegan cerita, node {N:Quand le dialogue est fini}, lalu {N:Ouvrir le HUD} dengan adegan mini-game. Latarnya tetap di belakang.",
  "**Di dalam adegan**: sama, dengan {N:Placer une scène} sebagai ganti {N:Ouvrir le HUD}. Objeknya ditambahkan ke adeganmu, seperti prefab (tombol {N:→ Prefab} tidak ada di proyek Novel).",
 ]),
 ('img', 'novel_6.jpg', "Mini-game terbuka di atas gambar cerita"),
 ('img', 'novel/{langue}/lancer.png', "Di adegan cerita"),
 ('p', "**Untuk kembali ke cerita**, mini-game yang menentukan. Saat pemain menang, pakai {N:Aller à la scène} dan pilih kelanjutannya. Variabel menyimpan nilainya: skor atau pilihan tetap dihitung setelahnya."),
 ('img', 'novel/{langue}/gagner.png', "Di mini-game: pemain menyentuh beruang, dan cerita berlanjut"),
 ('att', "Hanya satu HUD yang bisa terbuka. Jika mini-game-mu berupa HUD, buka lagi **{N:Menu du joueur}** tepat sebelum {N:Aller à la scène}, seperti di gambar. Kalau tidak, mini-game mulai lagi di adegan berikutnya."),
 ('att', "Dengan {N:Ouvrir le HUD} atau {N:Placer une scène}, YopD tidak menampilkan joystick-nya sendiri. Tambahkan **{N:Joystick}** dan **{N:Bouton d'action}** di adegan mini-game."),
 ('att', "Panah “{N:une variable}” hanya diperiksa sekali, di akhir dialog. Panah ini tidak bisa mengeluarkan pemain dari mini-game: pakai {N:Aller à la scène}."),
 ('p', "**Bagaimana dengan 3D?** Kartu proyek Novel berupa 2D. Untuk menggabungkan cerita dan game 3D, buat proyek 2D atau 3D: proyek itu menerima kedua jenis adegan. Ceritakan kisahmu dengan node {N:Dire} dan {N:Poser un choix}, tanpa peta."),

 ('h2', "Langkah berikutnya", 'plus'),
 ('p', "Untuk melihat cerita yang lengkap, buka tab **{N:Exemples}** di layar awal YopD dan unduh “Di mana Pompon?”: timer, kunci tersembunyi, peti berkode, nama pemain, dan 4 akhir cerita."),
 ('p', "Ingin punya node buatanmu sendiri? Baca [Membuat node dengan skrip](guide:noeud-script)."),
]
