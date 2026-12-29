"""Guide « Le menu Projet » (YopNext), en indonésien. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Menu Proyek di YopNext: layar, berbagi, dan menerbitkan"
MENU = "Menu Proyek"
SOUS_TITRE = "Panduan · dengan tangkapan layar"
DESCRIPTION = "Di YopNext, menu Proyek mengatur layar game, menyimpan proyek dalam file zip, dan membuat game kamu menjadi APK Android atau halaman web."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi uji 254. Tangkapan layar dalam bahasa Inggris."
PIED = "YopNext · Menu Proyek"
BLOCS = [
 ('h2', "Untuk apa", 'but'),
 ('p', "Semua yang menyangkut seluruh game ada di menu **{N:Projet}**, di kiri atas."),
 ('img', 'menus/{langue}/projet.png', "Menu {N:Projet}, dengan nama proyek di atas"),

 ('h2', "Layar game", 'ecran'),
 ('p', "Jendela **{N:Écran du jeu...}** dipakai untuk memilih apa yang dilihat pemain."),
 ('img', 'projet_2.jpg', "Bingkai kuning di adegan menunjukkan apa yang dilihat pemain"),
 ('ul', [
  "**{N:Forme de l'écran}**: mendatar atau tegak. Pilihannya sama untuk semua adegan.",
  "**{N:Taille de l'écran (toutes les scènes)}**: ukuran bingkai kuning, dalam piksel. Gambar dengan ukuran ini memenuhinya.",
  "**{N:Adapter à l'écran du joueur}**: jika layar pemain bentuknya lain. **{N:Garder la forme}** memberi pita hitam, **{N:Étirer}** sedikit mengubah bentuk gambar, **{N:Remplir}** menampilkan latar di sekitar bingkai.",
  "**{N:Vitesse de « Déplacer de »}**: pilih **{N:La même partout}** agar objek bergerak dengan kecepatan sama di semua perangkat.",
 ]),
 ('tip', "Pilih bentuknya sejak awal. Jika diubah nanti, objek harus ditempatkan ulang."),

 ('h2', "Membagikan proyek", 'partager'),
 ('p', "Jendela **{N:Partager le projet (zip)...}** dipakai untuk menyimpan salinan, atau memberikan proyekmu kepada orang yang punya YopNext."),
 ('img', 'projet_3.jpg', "Mengekspor atau mengimpor proyek"),
 ('ul', [
  "**{N:Exporter le projet (zip)}**: seluruh proyek dalam satu file, dengan gambar dan suaranya. Pilih tempat menyimpannya.",
  "**{N:Importer un projet (zip)...}**: proyek yang diterima ditambahkan ke proyekmu. Proyek yang terbuka tidak berubah.",
 ]),
 ('tip', "Buat salinan sesekali, dan simpan di luar tabletmu."),
 ('tip', "**Menyimpan proyek di internet**: saat mengekspor, pilih **Google Drive** atau **Dropbox** di jendela yang menanyakan tempat menyimpan file (aplikasinya harus terpasang). Kalau tabletmu rusak, proyekmu tetap ada."),

 ('h2', "Menerbitkan game", 'publier'),
 ('p', "Jendela **{N:Publier le jeu (APK, page web)...}** membuat game jadi: pemain tidak memerlukan YopNext."),
 ('img', 'projet_4.jpg', "Nama game, lalu satu tombol untuk setiap jenis game"),
 ('ul', [
  "**{N:Nom du jeu}**: nama di bawah ikon.",
  "**{N:Identifiant Android (vide = automatique)}**: biarkan kosong, YopNext yang mengurusnya. Jika diisi, tulis kata tanpa spasi, dipisahkan titik: `namaku.gameku`.",
  "**{N:Exporter le jeu en APK (Android)}**: file untuk dipasang di ponsel atau tablet Android.",
  "**{N:Exporter le jeu web (un fichier HTML)}**: halaman yang terbuka di browser, di komputer atau ponsel.",
  "**{N:Exporter le jeu pour Windows (.exe)}**: game untuk Windows, hanya di versi PC YopNext. Baca [YopNext di PC](guide:pc).",
 ]),
 ('tip', "Untuk memperbarui game yang sudah terpasang, pakai nama dan ID yang sama, dan ekspor dari pemasangan YopNext yang sama."),

 ('h2', "Kalau tidak berhasil", 'souci'),
 ('ul', [
  "**Pita hitam di sekitar game**: bentuk layar tidak sama dengan bingkai. Coba **{N:Remplir}**.",
  "**Android menolak memasang APK**: izinkan pemasangan aplikasi tidak dikenal saat diminta.",
  "**Tidak ada musik di game web**: sentuh layar sekali, browser menunggu sentuhan itu.",
  "**ID ditolak**: perlu setidaknya dua kata yang dipisahkan titik.",
 ]),

 ('h2', "Langkah berikutnya", 'plus'),
 ('p', "Untuk berganti proyek, baca [Layar awal](guide:accueil). Untuk mengatur satu adegan saja, baca [Pengaturan adegan](guide:scene)."),
]
