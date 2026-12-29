"""Guide « L'écran d'accueil » (YopNext), en indonésien. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Layar awal YopNext"
MENU = "Layar awal"
SOUS_TITRE = "Panduan · dengan tangkapan layar"
DESCRIPTION = "Layar pertama YopNext: menemukan proyekmu, membuat game, membuka contoh, memasang modul, serta mengatur bahasa atau ukuran tombol."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi uji 254. Tangkapan layar dalam bahasa Inggris."
PIED = "YopNext · Layar awal"
BLOCS = [
 ('h2', "Untuk apa", 'but'),
 ('p', "Ini layar pertama YopNext. Di atas ada 3 tab: **{N:Mes projets}**, **{N:Exemples}**, dan **{N:Modules}**. Di kiri kamu memilih; di kanan kamu melihat detail dan tombolnya."),
 ('img', 'accueil_1.jpg', "Tab {N:Mes projets}: proyek di kiri, proyek yang dipilih di kanan"),

 ('h2', "{N:Mes projets}", 'projets'),
 ('p', "Sentuh sebuah proyek untuk memilihnya. Sentuh sekali lagi untuk membukanya. Di kanan:"),
 ('ul', [
  "**{N:Ouvrir}**: mengubah proyek. **{N:▶  Jouer}**: langsung menjalankan game.",
  "**{N:Renommer...}**: mengganti namanya.",
  "**{N:Dupliquer}**: membuat salinan, berguna sebelum perubahan besar.",
  "**{N:Copies...}**: YopNext otomatis menyimpan 3 versi terakhir, satu untuk setiap 10 menit bekerja. Sentuh **{N:Revenir à cette version}** untuk mendapatkan kembali versi lama.",
  "**{N:Supprimer}**: YopNext bertanya dulu apakah kamu yakin.",
  "**{N:Importer (zip)...}**, di atas: menambahkan proyek YopNext yang kamu terima sebagai file .zip.",
 ]),
 ('att', "Proyek yang dihapus hilang **selamanya**, bersama cadangannya."),

 ('h2', "{N:Nouveau projet}", 'nouveau'),
 ('ol', [
  "Sentuh **{N:+ Créer un projet...}** di atas.",
  "Tulis nama game-mu.",
  "Pilih adegan pertama: **2D**, **3D**, atau **{N:Novel}** (cerita dengan pilihan).",
  "Pilih layar, **{N:Paysage (couché)}** atau **{N:Portrait (debout)}**, lalu sentuh **{N:Créer}**.",
 ]),
 ('img', 'accueil_2.jpg', "Jendela {N:Nouveau projet}"),
 ('tip', "Salah memilih layar? Bisa diubah nanti di dalam proyek: **{N:Projet}** → **{N:Écran du jeu...}**"),

 ('h2', "{N:Exemples}", 'exemples'),
 ('p', "Game dan demo yang sudah jadi, untuk dibuka dan dimainkan atau untuk melihat cara kerjanya."),
 ('img', 'accueil_3.jpg', "Tab {N:Exemples}: di kanan, contoh yang dipilih"),
 ('ol', [
  "Cari contoh dengan filter atau dengan **{N:Chercher}**.",
  "Sentuh contoh itu untuk membaca deskripsinya, lalu sentuh **{N:Ouvrir}**. Contoh diunduh jika perlu.",
  "Salinanmu sekarang ada di **{N:Mes projets}**: semuanya bisa kamu ubah.",
 ]),
 ('tip', "Tanda ✓ menunjukkan contoh yang sudah ada di perangkatmu. **{N:Ouvrir}** membuka lagi salinanmu; **{N:Nouvelle copie}** memulai lagi dari contoh aslinya."),

 ('h2', "{N:Modules}", 'modules'),
 ('p', "Tambahan gambar, suara, dan alat musik untuk game-mu. Kamu hanya memasang yang dibutuhkan, dan YopNext tetap ringan."),
 ('img', 'accueil_4.jpg', "Tab {N:Modules}: ukurannya tertulis di bawah setiap nama"),
 ('ol', [
  "Sentuh sebuah modul, lalu **{N:Installer}**.",
  "Di proyekmu, buka **{N:Outils}** → **{N:Assets...}** → **{N:Bibliothèque YopNext}**. Alat musik ada di **{N:Outils}** → **{N:Musique...}**",
  "Ambil yang kamu butuhkan: isinya disalin ke proyekmu.",
 ]),
 ('tip', "Kamu bisa menghapus modul untuk menghemat ruang: proyekmu tetap menyimpan apa yang sudah dipakai."),

 ('h2', "{N:Réglages} ⚙", 'reglages'),
 ('p', "Sentuh roda gigi ⚙ di kanan atas."),
 ('img', 'reglages/{langue}.png', "Jendela {N:Réglages}"),
 ('ul', [
  "**{N:Langue}**: ada 13 pilihan bahasa. Lihat [Memilih bahasa](guide:langue).",
  "**{N:Taille}**: **{N:Petite}**, **{N:Normale}**, **{N:Grande}**, atau **{N:Très grande}**, untuk mengatur besar teks dan tombol YopNext. **{N:Petite}** memberi ruang paling luas untuk game-mu: ukuran ini dibuat untuk PC. Game-mu tidak berubah.",
  "**{N:Statistiques anonymes}**: hapus centangnya jika kamu tidak mau mengirimnya.",
  "**{N:Guides}** dan **Discord**: membaca panduan atau mengajukan pertanyaan.",
 ]),

 ('h2', "Kalau tidak berhasil", 'souci'),
 ('ul', [
  "**Daftar contoh hampir kosong**: perlu Internet. Periksa koneksi, lalu sentuh ↻.",
  "**“{N:Mettez YopNext à jour}” tertulis dengan warna merah**: contoh ini membutuhkan versi YopNext yang lebih baru daripada milikmu.",
  "**Teksnya terlalu kecil**: sentuh ⚙, lalu pilih **{N:Grande}** di **{N:Taille}**.",
  "**Proyek rusak setelah sebuah kesalahan**: pilih proyek itu, lalu sentuh **{N:Copies...}**",
 ]),

 ('h2', "Langkah berikutnya", 'plus'),
 ('p', "Untuk mengatur adegan pertamamu, baca [Pengaturan adegan](guide:scene). Untuk membuat pahlawanmu bergerak, baca [Perilaku objek](guide:comportement)."),
]
