"""Guide « Construire avec la grille (3D) » (YopNext), langue : id. Mise en forme : voir outils/generer_yopd.py. Traduit par Claude, PAS RELU."""
TITRE = "Membangun dengan kisi magnet di YopNext"
MENU = "Membangun dengan kisi (3D)"
SOUS_TITRE = "Panduan · dengan tangkapan layar"
DESCRIPTION = "Bangun rumah atau jalan 3D di YopNext: kisi menempelkan bagian tepi ke tepi, dengan kuas, persegi panjang, dan penghapus, dan dindingnya padat."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi uji 276. Tangkapan layar dalam bahasa Prancis."
PIED = "YopNext · Membangun dengan kisi (3D)"
BLOCS = [
 ('h2', "Untuk apa", 'but'),
 ('p', "Di adegan 3D, kisi magnet menempelkan bagian tepi ke tepi: dinding, lantai, jalan. Anda membangun rumah tanpa mengatur setiap posisi dengan tangan."),

 ('h2', "Menyalakan kisi", 'allumer'),
 ('img', 'grille_1.jpg', "Jendela {N:Grille aimantée}: di atas, tombol kisi berwarna biru"),
 ('ol', [
  "Buka adegan 3D dan ketuk tombol kisi di atas, di sebelah **{N:Déplacer}**. Tombolnya menjadi biru dan jendelanya terbuka.",
  "Ketuk sebuah dinding bangunan Anda.",
  "Ketuk **{N:Comme l'objet}** di bawah **{N:Taille des cases}**, lalu di bawah **{N:Hauteur d'un étage}**: kisi mengikuti ukuran dinding itu.",
 ]),
 ('tip', "Menyalakan kisi tidak memindahkan apa pun. Tanda silang menutup jendela, tetapi kisi tetap menyala: ketuk tombol kisi untuk melihat jendelanya lagi, dan sekali lagi untuk mematikannya."),

 ('h2', "Menaruh satu bagian", 'placer'),
 ('ul', [
  "**Geser dengan jari**: bagian itu menempel ke petak.",
  "**{N:Tourner d'un quart}**: bagian itu berputar 90°.",
  "**{N:Dupliquer à côté}**: salinannya ditaruh tepat di sebelahnya, tepi ke tepi.",
  "**{N:Étage}**: pilih lantai dengan − dan +. Objek baru muncul di sana, dan **{N:Y poser l'objet}** menaruh bagian yang dipilih di sana.",
 ]),

 ('h2', "Membangun lebih cepat: kuas, persegi panjang, penghapus", 'pinceau'),
 ('p', "Ketuk dulu bagian yang ingin disalin, lalu pilih alatnya:"),
 ('ul', [
  "**{N:Pinceau}**: geser jari, bagian-bagian ditaruh di bawahnya.",
  "**{N:Rectangle}**: geser dari satu sudut ke sudut lain. Dinding mengelilingi, lantai mengisi semuanya.",
  "**{N:Gomme}**: lewati bagian yang ingin dihapus. Hanya yang sama dengan yang pertama disentuh yang hilang.",
 ]),
 ('img', 'grille_2.jpg', "Dengan kuas, lantai ditaruh berdampingan"),
 ('img', 'grille_3.jpg', "Dengan persegi panjang: dinding mengelilingi, lalu lantai mengisi"),
 ('tip', "**↶** membatalkan satu gerakan sekaligus. Untuk menggerakkan pandangan saat melukis, pakai dua jari. Untuk menyimpan alat, ketuk lagi."),

 ('h2', "Dinding padat sekaligus", 'solide'),
 ('p', "Saat kisi menyala, model 3D yang ditambahkan langsung menjadi **{N:Solide (ne bouge pas)}**, dengan bentuk **{N:Exacte}**: dinding menahan pemain, pintu membiarkannya lewat. Salinannya juga. Saat kisi mati, model itu menjadi **{N:Décor (traversable)}**."),
 ('p', "Bangunan Anda sudah jadi? Atur satu bagian saja:"),
 ('ol', [
  "Ketuk sebuah dinding. Di **{N:Réglages}**, bagian **{N:Comportement}**, ketuk **{N:Réglages...}**.",
  "Pilih **{N:Solide (ne bouge pas)}**.",
  "Di atas jendela, ketuk **{N:Appliquer aux pareils}**. Semua dinding dari model itu mendapat pengaturan yang sama.",
 ]),
 ('img', 'grille_4.jpg', "Angkanya menunjukkan berapa bagian lain yang akan diatur"),
 ('tip', "Ulangi untuk setiap jenis bagian: lantai, pintu, jendela. Tombol ini juga berfungsi di 2D. Untuk bentuk sederhana (kubus, lingkaran...), hanya bagian dengan warna dan ukuran yang sama yang diatur."),

 ('h2', "Kalau tidak berhasil", 'souci'),
 ('ul', [
  "**Saya tidak melihat tombol kisi**: tombol itu hanya ada di adegan 3D.",
  "**Ada celah di antara bagian**: ukuran petak tidak sama dengan bagiannya. Ketuk bagian itu, lalu **{N:Comme l'objet}**.",
  "**Penghapus menyisakan satu bagian**: bagian itu terkunci. Lepas gemboknya di daftar objek.",
  "**Kuas menolak prefab**: pakai **{N:Dupliquer à côté}**.",
  "**Rumput tidak bisa dilewati lagi**: rumput itu datang dalam keadaan padat. Kembalikan ke **{N:Décor (traversable)}**.",
 ]),

 ('h2', "Langkah berikutnya", 'plus'),
 ('p', "Di **{N:Exemples}**, buka proyek online “Uji coba kisi magnet”: rumah yang sudah jadi dan bagian-bagian untuk dirakit. Baca juga [Perilaku](guide:comportement) dan [Prefab](guide:prefab)."),
]
