"""Guide « Animer un modèle 3D » (YopNext), langue : id. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Menganimasikan model 3D di YopNext"
MENU = "Animasi 3D"
SOUS_TITRE = "Panduan · dengan tangkapan layar"
DESCRIPTION = "Membuka peti, membuat robot melambai, menggerakkan lengan tokoh: alat Animasi 3D di YopNext menganimasikan model 3D dengan jari, tanpa memasang apa pun lagi."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi uji 267. Tangkapan layar dalam bahasa Prancis."
PIED = "YopNext · Animasi 3D"
BLOCS = [
 ('h2', "Untuk apa", 'but'),
 ('p', "Model 3D sering datang tanpa gerakan. Dengan alat **{N:Animation 3D}**, kamu membuatnya bergerak langsung di YopNext. Ada 3 cara:"),
 ('ul', [
  "**{N:Pièces}**: menggerakkan satu bagian model, seperti tutup peti, pintu, atau roda.",
  "**{N:Squelette}**: menekuk lengan, kaki, atau kepala tokoh yang sudah punya tulang.",
  "**{N:Prêter une animation}**: menyalin gerakan satu tokoh ke tokoh lain.",
 ]),

 ('h2', "Membuka alat", 'ouvrir'),
 ('ol', [
  "Sentuh **{N:Outils}** di atas layar, lalu **{N:Animation 3D...}**.",
  "Di jendela **{N:Choisir un modèle}**, sentuh gambar model yang ingin dianimasikan.",
  "Pilih tab **{N:Pièces}** atau **{N:Squelette}**.",
 ]),
 ('img', 'menus/{langue}/outils.png', "{N:Animation 3D...} ada di menu {N:Outils}"),
 ('img', 'anim3d_2.jpg', "Semua model 3D di proyek, dengan gambarnya"),
 ('tip', "Daftarnya kosong? Impor dulu sebuah model di Assets. Format yang diterima ada di [Hal-hal penting](guide:essentiel)."),

 ('h2', "Layar alat", 'ecran'),
 ('img', 'anim3d_3.jpg', "Di kiri bagian-bagian, di tengah model, di kanan pengaturan, di bawah waktu"),
 ('ul', [
  "**Di kiri**: daftar bagian atau tulang. Kamu juga bisa menyentuh bagiannya di model. Bola kuning menunjukkan yang dipilih.",
  "**Di tengah**: geser jari untuk berputar mengelilingi model.",
  "**Di kanan**: penggeser bagian itu. Halaman **{N:Tourner}** memiringkan atau memutarnya, halaman **{N:Déplacer, taille}** memindahkan, membesarkan, atau mengecilkannya.",
  "**Di bawah**: keyframe. Keyframe adalah pose pada saat tertentu. YopNext menghitung sendiri gerakan di antara dua pose.",
 ]),

 ('h2', "Contoh: peti yang terbuka", 'coffre'),
 ('ol', [
  "Buka model peti dan sentuh **{N:Nouvelle}**: kamu mendapat 3 keyframe, di 0, 0,5, dan 1 detik.",
  "Sentuh yang terakhir (1), lalu **{N:− Image clé}**. Tersisa 2: tertutup, lalu terbuka.",
  "Sentuh keyframe 0,5, lalu tutup peti di daftar sebelah kiri.",
  "Geser penggeser **{N:Pencher en avant / en arrière}** sampai tutupnya terbuka.",
  "Hapus centang **{N:En boucle}**: peti akan terbuka satu kali dan tetap terbuka.",
  "Sentuh **{N:Lecture}** untuk melihat, lalu **{N:Enregistrer}**.",
 ]),
 ('img', 'anim3d_5.jpg', "Tutupnya miring ke belakang di keyframe ke-2, dan {N:En boucle} tidak dicentang"),
 ('tip', "Untuk langsung melihat hasilnya, buka proyek online “Uji coba animasi 3D” (halaman **{N:Exemples}**): sentuh petinya, peti terbuka. Robotnya melambai kepadamu."),

 ('h2', "Mengatur waktu", 'temps'),
 ('ul', [
  "Setiap keyframe menunjukkan saatnya, dalam detik. **Geserlah** agar lebih cepat atau lebih lambat. Yang pertama tetap di 0.",
  "Geser yang **terakhir** ke kanan untuk memperpanjang animasi.",
  "**{N:+ Image clé}** menambah pose, **{N:− Image clé}** menghapus yang dipilih.",
  "Garis kuning menunjukkan posisi pemutaran.",
  "Salah? Panah **↶** dan **↷** membatalkan dan mengulangi.",
 ]),

 ('h2', "Menggerakkan tokoh dengan kerangkanya", 'squelette'),
 ('img', 'anim3d_4.jpg', "Di {N:Squelette}, daftarnya menunjukkan tulang tokoh"),
 ('ol', [
  "Di tab **{N:Squelette}**, pilih keyframe, lalu sebuah tulang, misalnya lengan atas.",
  "Atur penggeser di kanan. Semua yang menempel pada tulang itu ikut bergerak: tangan mengikuti lengan.",
  "**{N:Copier la pose de l'autre côté}** melakukan hal yang sama pada lengan atau kaki yang lain.",
 ]),

 ('h2', "Meminjamkan animasi", 'preter'),
 ('p', "Meminjamkan berarti **menyalin gerakan dari satu tokoh ke tokoh lain**. Misalnya, tengkorak bisa mengangkat tangan karena gembira, sedangkan ksatria tidak bisa apa-apa. Kamu meminjamkan gerakan itu kepada ksatria: sekarang ia juga bisa, dan tengkorak tidak kehilangan apa pun. Coba dengan proyek online “Uji coba animasi 3D”:"),
 ('ol', [
  "Di **{N:Animation 3D...}**, sentuh **ksatria**: dialah yang akan belajar.",
  "Sentuh tab **{N:Prêter une animation}**.",
  "Di **{N:Autre modèle}**, pilih **tengkorak**: dialah yang sudah bisa.",
  "Di **{N:Ses animations}**, sentuh **Cheer** (“bersorak”).",
  "Sentuh **{N:Prêter à ce modèle}**, lalu **{N:Lecture}**: ksatria bergerak.",
  "Sentuh **{N:Enregistrer}** dan jalankan game: ia juga bergerak di dalam game.",
 ]),
 ('img', 'anim3d_6.jpg', "Di kanan: tengkorak dipilih, lalu animasinya “Cheer”"),
 ('img', 'anim3d_7.jpg', "Ksatria sekarang melakukan gerakan tengkorak"),
 ('att', "Kedua tokoh harus punya **nama tulang yang sama**. Biasanya begitu jika berasal dari paket yang sama. Animasi pinjaman bisa diganti namanya, dipendekkan, dipanjangkan, atau dihapus, tetapi tidak bisa diubah pose demi pose."),

 ('h2', "Di dalam game", 'jeu'),
 ('p', "Jika animasinya bernama “idle”, “walk”, “run”, atau “jump”, game memutarnya sendiri pada saat yang tepat. Jika itu satu-satunya animasi model, animasi langsung diputar sejak awal."),
 ('p', "**Membuka peti saat disentuh**: **{N:Au démarrage}** → **{N:Vitesse de l'animation}** di 0, dan peti menunggu. Lalu **{N:Au clic sur un objet}** → **{N:Vitesse de l'animation}** di 1, dan peti terbuka."),
 ('p', "Untuk memulai satu animasi tertentu dari beberapa, pakai node **{N:Jouer l'animation nommée}** dan tulis namanya."),

 ('h2', "Jika tidak berhasil", 'souci'),
 ('ul', [
  "**Tab {N:Squelette} kosong**: model ini tidak punya tulang. Alat ini tidak membuatnya: pakai **{N:Pièces}**.",
  "**Hanya ada satu bagian**: modelnya satu balok utuh, tutup atau pintunya tidak bisa bergerak sendiri.",
  "**Peti terus menutup lagi**: hapus centang **{N:En boucle}**.",
  "**Animasi tidak bisa dipinjamkan**: tulang kedua model tidak punya nama yang sama.",
  "**Terasa sempit di ponsel**: putar ponsel ke posisi mendatar.",
 ]),

 ('h2', "Lebih jauh", 'plus'),
 ('p', "Untuk menganimasikan tokoh 2D, baca [Animasi](guide:animation). Untuk mengatur objek 3D di adegan, baca [Pengaturan objek](guide:objet)."),
]
