"""Guide « YopNext sur PC » (YopNext), langue : id. Mise en forme : voir outils/generer_yopd.py. Traduit par Claude, PAS RELU."""
TITRE = "YopNext di PC (Windows): memasang dan mengekspor ke .exe"
MENU = "YopNext di PC"
SOUS_TITRE = "Panduan · versi Windows"
DESCRIPTION = "YopNext juga ada untuk PC dengan Windows 10 dan 11: pasang versi PC, pindahkan proyek dari tablet ke PC, dan ekspor game-mu ke .exe."
DEPUIS = "ℹ️ Untuk YopNext di Windows, mulai dari versi uji coba Windows 11."
PIED = "YopNext · YopNext di PC"
BLOCS = [
 ('h2', "Kegunaannya", 'but'),
 ('p', "Ini YopNext yang sama seperti di Android, dengan mouse dan layar besar. Kamu bisa memulai game di tablet dan melanjutkannya di PC. Versi PC juga bisa membuat game untuk Windows, dalam satu file **.exe**."),
 ('tip', "Versi PC menjadi lebih baik di setiap versi uji coba. Jangan lupa menyimpan salinan proyekmu."),

 ('h2', "Memasang YopNext", 'installer'),
 ('ol', [
  "Periksa PC-mu: perlu Windows 10 atau 11, 64-bit.",
  "Unduh versi Windows (file zip) di [halaman YopNext](accueil:essai).",
  "Klik kanan zip itu, lalu “Extract All”. Jangan menjalankan YopNext dari dalam zip.",
  "Buka folder `YopNext`, lalu klik dua kali `YopNext.exe`.",
 ]),
 ('tip', "Biarkan `YopNext.pak` di sebelah `YopNext.exe`: YopNext memerlukannya untuk mulai."),

 ('h2', "Mouse dan keyboard", 'souris'),
 ('ul', [
  "**Roda mouse**: zoom, di scene maupun di halaman node.",
  "**Tombol kanan atau tengah, ditahan**: menggeser tampilan scene.",
  "**Tombol F11**: masuk ke layar penuh atau keluar darinya.",
  "**Tombol Esc**: menghentikan game yang sedang kamu coba. Di editor, tombol ini menutup yang terbuka, satu per satu: menu, lalu jendela.",
  "**Ctrl + Z dan Ctrl + Y**: membatalkan dan mengulangi.",
  "**Mengimpor gambar atau suara**: jendela biasa Windows terbuka untuk memilih file.",
 ]),

 ('h2', "Dari tablet ke PC", 'passer'),
 ('p', "Proyek berpindah dari satu perangkat ke perangkat lain dalam file zip."),
 ('ol', [
  "Di tablet: **{N:Projet}** → **{N:Partager le projet (zip)...}** → **{N:Exporter le projet (zip)}**.",
  "Salin file zip ke PC (kabel USB, flashdisk, email…).",
  "Di PC: di layar awal, pilih **{N:Importer (zip)...}**.",
 ]),
 ('tip', "Dari PC ke tablet caranya sama. Proyek yang diimpor adalah salinan: kerjakan di satu perangkat saja pada satu waktu."),
 ('tip', "**Tanpa kabel, lewat internet**: saat mengekspor, pilih **Google Drive** atau **Dropbox** di jendela yang menanyakan tempat menyimpan file (aplikasinya harus terpasang). Di PC, unduh zip dari situs mereka, lalu impor."),

 ('h2', "Menerbitkan game dari PC", 'publier'),
 ('p', "Buka **{N:Projet}** → **{N:Publier le jeu (.exe, page web)...}**. Di PC, kamu bisa membuat game Windows (.exe) atau game web:"),
 ('ul', [
  "✅ **{N:Exporter le jeu pour Windows (.exe)}**: game untuk PC Windows. YopNext di Android tidak punya tombol ini.",
  "✅ **{N:Exporter le jeu web (un fichier HTML)}**: halaman yang terbuka di browser.",
  "❌ **{N:Exporter le jeu en APK (Android)}**: belum bisa di PC. Pindahkan proyekmu ke perangkat Android dan ekspor APK di sana.",
 ]),

 ('h2', "Game dalam bentuk .exe", 'exe'),
 ('ul', [
  "**Satu file saja**, sekitar 30-40 MB. Berikan apa adanya: pemain tidak memerlukan YopNext.",
  "**Layar penuh**: game dimulai dalam layar penuh. F11 mengganti mode. Esc keluar dari layar penuh, lalu menutup game.",
  "**Ikon**: tambahkan gambar bernama `icon` ke proyekmu. Jika tidak, game memakai ikon YopNext.",
  "**Peringatan Windows**: pemain mungkin melihat “Windows protected your PC”, karena file ini tidak ditandatangani. Beri tahu mereka.",
  "**Versi baru**: pakai nama game yang sama, dan pemain menemukan lagi permainan tersimpannya.",
 ]),

 ('h2', "Belum bisa di PC", 'limites'),
 ('ul', [
  "**Membuat APK**: perlu perangkat Android.",
  "**Memutar video**: untuk saat ini hanya berjalan di Android dan di game web.",
  "**Menulis skrip di dalam YopNext**: skrip terbuka di Notepad Windows.",
 ]),

 ('h2', "Jika tidak berhasil", 'souci'),
 ('ul', [
  "**“Windows protected your PC”**: versi uji coba tidak ditandatangani. Jika file itu benar-benar dari situs atau Discord kami, pilih “More info”, lalu “Run anyway”.",
  "**YopNext tidak mau mulai**: pastikan zip sudah diekstrak dan `YopNext.pak` ada di sebelah `YopNext.exe`.",
  "**Lambat, atau ada masalah**: kirimkan file `DIAGNOSTIC.txt`, di sebelah `YopNext.exe`, di [Discord](https://discord.gg/nHqCcqHZNQ). Tidak ada data pribadi di dalamnya.",
 ]),

 ('h2', "Lebih jauh", 'plus'),
 ('p', "Untuk layar game dan ekspor lainnya, baca [Menu Proyek](guide:projet). Untuk mengelola proyekmu, baca [Layar awal](guide:accueil)."),
]
