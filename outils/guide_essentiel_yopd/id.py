"""Fiche « L'essentiel à savoir » (YopNext), en indonésien. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Hal penting tentang YopNext: file, satuan, posisi"
MENU = "Hal-hal penting"
SOUS_TITRE = "Lembar ringkas untuk disimpan di dekatmu"
DESCRIPTION = "File yang bisa dibaca YopNext (gambar, suara, musik, 3D, video, font), satuannya (meter, detik, derajat), titik tengah adegan dan objek, serta batas-batasnya."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi uji 264."
PIED = "YopNext · Hal-hal penting"
BLOCS = [
 ('h2', "Dalam 10 baris", 'resume'),
 ('ul', [
  "**Jarak dihitung dalam meter**, bukan piksel. 100 piksel gambar = 1 meter.",
  "**Titik 0 ; 0 ada di tengah layar game**, bukan di sudut.",
  "**X mengarah ke kanan, Y mengarah ke atas.** Dalam 3D, Z mengarah menjauh.",
  "**Posisi objek 2D adalah titik tengahnya.** Dalam 3D, biasanya bagian bawah objek, yang berdiri di tanah.",
  "**Waktu dihitung dalam detik**, kecepatan dalam meter per detik, sudut dalam derajat.",
  "**Gambar**: PNG, JPG, atau WebP.",
  "**Suara dan musik**: OGG, WAV, atau MP3.",
  "**Model 3D**: GLB, GLTF, FBX, OBJ, VRM atau STL, atau `.zip` berisi model.",
  "**Video**: MP4 atau WebM. **Font**: TTF atau OTF.",
  "**Perhitungan diawali dengan** `=`: `=score + 1`.",
 ]),

 ('h2', "File yang bisa dibaca YopNext", 'fichiers'),
 ('p', "Tambahkan file lewat **{N:Outils}** → **{N:Assets...}**: pilih folder yang tepat di kiri, lalu sentuh **{N:Importer...}**. Kamu bisa mengambil beberapa file sekaligus."),
 ('table', ["Untuk apa", "File yang diterima", "Perlu diketahui"], [
  ["Gambar", "`.png` `.jpg` `.webp` `.bmp`", "Folder **{N:Images}**. Untuk karakter, pakai PNG: latar transparannya tetap ada."],
  ["Animasi 2D", "Sama seperti gambar", "Folder **{N:Animations}**. Beberapa gambar bernomor, atau satu lembar gambar yang dipotong oleh alat Animasi."],
  ["Suara", "`.ogg` `.wav` `.mp3`", "Folder **{N:Sons}**. Untuk bunyi pendek: lompatan, koin, ledakan."],
  ["Musik", "`.ogg` `.wav` `.mp3`", "Folder **{N:Musiques}**. Musik berulang dengan sendirinya."],
  ["Model 3D", "`.glb` `.gltf` `.fbx` `.obj` `.vrm` `.stl` `.zip`", "Folder **{N:Modèles 3D}**. Model yang terdiri dari beberapa file: pilih **semuanya sekaligus**, atau `.zip`-nya. YopNext mengubahnya menjadi GLB secara otomatis."],
  ["Video", "`.mp4` `.webm`", "Folder **{N:Vidéos}**. Video bisa diputar di Android dan di game web, belum di PC."],
  ["Font", "`.ttf` `.otf`", "Folder **{N:Polices}**. Untuk mengganti bentuk huruf sebuah teks."],
  ["Skrip", "`.lua`", "Folder **{N:Scripts}**. Tidak wajib: node saja sudah cukup."],
  ["Prefab", "`.prefab`", "Folder **{N:Prefabs}**. Objek siap pakai yang dibuat dengan YopNext."],
  ["Medan 3D", "`.map3d`", "Folder **{N:Maps 3D}**. Pemandangan yang dibuat dengan YopNext."],
  ["Seluruh proyek", "`.zip`", "Proyek YopNext yang dibagikan. Bukalah dari layar awal."],
 ]),
 ('tip', "Ukuran file paling besar **50 MB**. Gambar yang lebih besar dari 2048 piksel otomatis dikecilkan menjadi 2048."),

 ('h2', "File saya tidak ada di daftar", 'refuses'),
 ('table', ["Yang kamu punya", "Lakukan ini"], [
  ["`.gif` bergerak", "Hanya gambar pertama yang dibaca. Ubah menjadi beberapa file PNG bernomor."],
  ["`.svg`, `.psd`", "Simpan gambarmu sebagai PNG dari aplikasi menggambarmu."],
  ["`.blend`, `.dae`, `.3ds`, `.usdz`", "Buka model di Blender (gratis, di komputer), lalu ekspor sebagai GLB."],
  ["`.m4a`, `.flac`, `.mid`", "Konversikan ke OGG atau MP3."],
  ["`.mov`, `.avi`", "Konversikan videonya ke MP4."],
  ["`.zip` berisi gambar", "Ekstrak dulu, lalu impor gambar-gambarnya."],
 ]),

 ('h2', "Satuan", 'unites'),
 ('table', ["Apa", "Satuan", "Contoh"], [
  ["Posisi, jarak, ukuran", "meter", "2.5 = dua setengah meter, atau 250 piksel gambar"],
  ["Waktu", "detik", "0.5 = setengah detik"],
  ["Kecepatan", "meter per detik", "4 = kecepatan awal karakter"],
  ["Tinggi lompatan", "meter", "2.5 = tinggi awal"],
  ["Sudut", "derajat", "90 = seperempat putaran, 360 = satu putaran penuh"],
  ["Kecepatan putar", "derajat per detik", "180 = satu putaran dalam 2 detik"],
  ["Opasitas, volume", "dari 0 sampai 100 %", "0 = tidak terlihat atau tanpa suara, 100 = normal"],
  ["Skala", "berapa kali lipat", "1 = normal, 2 = dua kali lebih besar, 0.5 = setengahnya"],
  ["Zoom kamera", "berapa kali lipat", "1 = normal, 2 = dua kali lebih dekat"],
  ["Gravitasi", "m/s²", "9.81 = seperti di Bumi, 0 = semuanya melayang"],
  ["Warna", "kode `#RRGGBB`", "`#FF0000` = merah, `#FFFFFF` = putih"],
  ["Joystick, perangkat dimiringkan", "dari -1 sampai 1", "-1 = penuh ke kiri atau ke bawah, 0 = diam, 1 = penuh ke kanan atau ke atas"],
 ]),

 ('h2', "Titik tengah adegan dalam 2D", 'centre'),
 ('img', 'essentiel_scene.png', "Bingkai kuning adalah yang dilihat pemain. Di sini: 1600 × 900, jadi 16 meter kali 9"),
 ('ul', [
  "**X = 0 dan Y = 0** adalah tengah bingkai kuning.",
  "**Ke kanan, X bertambah**; ke kiri, nilainya menjadi negatif.",
  "**Ke atas, Y bertambah**; ke bawah, nilainya menjadi negatif.",
  "Angka-angka ini ada di jendela Pengaturan, di baris **{N:Position}**.",
 ]),
 ('table', ["{N:Taille de l'écran (toutes les scènes)}", "Dalam meter", "X dari", "Y dari"], [
  ["1280 × 720", "12.8 × 7.2", "-6.4 sampai 6.4", "-3.6 sampai 3.6"],
  ["1600 × 900 (di awal)", "16 × 9", "-8 sampai 8", "-4.5 sampai 4.5"],
  ["1920 × 1080", "19.2 × 10.8", "-9.6 sampai 9.6", "-5.4 sampai 5.4"],
 ]),
 ('p', "Untuk game tegak (potret), tukar kedua angkanya: 900 × 1600 menjadi 9 meter kali 16. Pilihan ini ada di **{N:Projet}** → **{N:Écran du jeu...}**."),
 ('tip', "Untuk menyembunyikan objek di luar layar, isi X dengan 20: itu sudah di luar untuk ketiga ukuran ini."),

 ('h2', "Titik tengah objek dan sudut", 'objet'),
 ('img', 'essentiel_objets.png', "Di kiri, titik tengah objek 2D. Di kanan, arah sudut"),
 ('ul', [
  "**Dalam 2D, posisi adalah letak titik tengah** objek, bukan pojoknya. Objek berputar dan membesar di sekitar titik ini.",
  "**0° menghadap ke kanan, 90° ke atas.** Sudut positif berputar berlawanan arah jarum jam.",
  "**Untuk menyentuh tepi**, ingat setengah ukuran objek: dengan lebar 2 meter, objek menyentuh tepi kanan (X = 8) saat X-nya 7.",
  "**Untuk menaruhnya di atas lantai**, tambahkan setengah tingginya ke ketinggian sisi atas lantai.",
 ]),

 ('h2', "Posisi dalam 3D", '3d'),
 ('img', 'essentiel_3d.png', "X ke kanan, Y ke atas, Z menjauh. Titik merah: posisi kubus, di bagian bawah"),
 ('ul', [
  "**X**: kiri dan kanan. **Y**: ketinggian. **Z**: menjauh (plus) atau ke arah kita (minus).",
  "**Tanah ada di ketinggian 0.**",
  "**Kubus, bola, atau silinder dari YopNext** posisinya ada di bawah: di ketinggian 0, objek itu berdiri di tanah.",
  "**Model GLB** tetap memakai titik asal pilihan pembuatnya, sering kali di antara kedua kaki. 1 satuan di file = 1 meter.",
  "**Di jendela Pengaturan**, **{N:Position}** menampilkan X dan Z. Ketinggian diubah dengan panah hijau.",
  "**Di node** seperti **{N:Placer à}** atau **{N:Déplacer de}**, angka kedua adalah Z dalam 3D. Untuk ketinggian, ada **{N:Hauteur (3D)}**.",
  "**Dalam 3D, objek berputar di tempatnya** seperti gasing. Dilihat dari atas, sudut positif berputar searah jarum jam.",
 ]),

 ('h2', "Berapa ukuran gambar yang cocok?", 'taille-images'),
 ('table', ["Untuk", "Ukuran yang disarankan", "Di dalam game"], [
  ["Latar satu layar penuh", "1600 × 900, atau 1920 × 1080", "16 × 9 m, atau 19.2 × 10.8 m"],
  ["Karakter", "tinggi 200 sampai 400 piksel", "2 sampai 4 m"],
  ["Koin, objek kecil", "100 piksel", "1 m"],
 ]),
 ('ul', [
  "**Saat kamu menaruh gambar**, YopNext mula-mula memberinya panjang 1.5 meter, supaya muat di layar. Setelah itu, ubah **{N:Largeur, hauteur}** di jendela Pengaturan.",
  "**Gambar yang terlalu kecil menjadi buram** saat diperbesar. Lebih baik menggambar sedikit terlalu besar. Untuk pixel art, nyalakan **{N:Pixels nets}**: [lihat panduan Retus](guide:retouche).",
  "**Pakai gambar dengan ukuran wajar**: banyak gambar yang sangat besar memenuhi memori ponsel pemain.",
 ]),

 ('h2', "Siapa yang di depan?", 'devant'),
 ('p', "Dalam 2D, **Z** di jendela Pengaturan bukan jarak, melainkan urutan tampilan. **Z terbesar ada di depan.** Misalnya, beri latar 0 dan pahlawan 10. Dalam 3D, yang menentukan adalah letak objek yang sebenarnya."),

 ('h2', "Menulis nilai di dalam node", 'valeurs'),
 ('ul', [
  "**Angka**: `12`, `2.5`, atau `-3`. Koma juga bisa: `2,5`.",
  "**Perhitungan** diawali dengan `=`: `=score * 2`.",
  "**Nilai di dalam teks** ditulis di antara kurung kurawal: `{score}` menampilkan skor.",
  "**Ya atau tidak** dalam perhitungan ditulis `yes` atau `no`.",
  "**Hitungan mulai dari 1**: elemen pertama sebuah daftar adalah nomor 1.",
  "**Angka acak**: `=random(1, 6)` memberi 1, 2, 3, 4, 5, atau 6.",
  "**Kata-kata dalam perhitungan memakai bahasa Inggris** di semua bahasa. Semuanya ada di **{N:Outils}** → **{N:Formules (aide)...}**.",
 ]),
 ('tip', "Kamu tidak harus menulis perhitungan: sentuh belah ketupat hijau kecil ◆ di sebuah kolom untuk menghubungkan node hijau ke sana."),

 ('h2', "Batas-batas", 'limites'),
 ('table', ["Apa", "Paling banyak"], [
  ["Ukuran file yang diimpor", "50 MB"],
  ["File yang diimpor sekaligus", "200"],
  ["Objek dalam satu adegan", "3000 (jauh lebih sedikit agar game tetap lancar)"],
  ["Node dalam satu adegan", "3000"],
  ["Segitiga dalam model 3D", "300.000 (untuk karakter, disarankan kurang dari 20.000)"],
  ["Animasi dalam model 3D", "200"],
  ["Video yang diputar bersamaan", "4"],
  ["Musik yang diputar bersamaan", "1 (suara boleh bercampur)"],
 ]),

 ('h2', "Yang dibuat YopNext", 'exports'),
 ('table', ["File", "Untuk siapa"], [
  ["`.apk`", "Game untuk dipasang di Android 8 atau lebih baru. Dibuat dengan YopNext di Android."],
  ["`.html`", "Game dalam satu file, yang dibuka di browser."],
  ["`.exe`", "Game untuk Windows 10 atau 11. Dibuat dengan YopNext di PC."],
  ["`.zip`", "Proyekmu, untuk disimpan dengan aman atau diberikan kepada orang yang punya YopNext."],
 ]),
 ('p', "Semuanya ada di menu **{N:Projet}**: lihat [Menu Proyek](guide:projet)."),

 ('h2', "Tombol keyboard dalam game", 'clavier'),
 ('p', "Di PC, tombol-tombol ini menggantikan tombol di layar:"),
 ('ul', [
  "**Panah**: kiri, kanan, dan joystick.",
  "**Spasi**: tombol Lompat.",
  "**Enter**: tombol Aksi.",
 ]),

 ('h2', "Kalau tidak berhasil", 'souci'),
 ('ul', [
  "**Objek saya hilang**: mungkin kamu menulis piksel. X = 500 berarti 500 meter ke kanan! Kembalikan **{N:Position}** ke 0 dan 0.",
  "**Objek saya turun, bukan naik**: di YopNext, naik berarti Y bertambah.",
  "**Objek saya terlalu cepat**: kecepatan 200 berarti 200 meter per detik. Coba 4.",
  "**Model 3D saya ditolak**: baca pesan dari YopNext. Sering kali ada file model yang kurang, atau modelnya terlalu besar atau terkompresi.",
  "**Model 3D saya putih atau abu-abu semua**: gambarnya mungkin tidak ikut. Impor lagi dan pilih juga gambarnya, atau `.zip`-nya.",
  "**Gambar saya berlatar putih**: JPG tidak punya transparansi. Pakai PNG.",
 ]),

 ('h2', "Langkah berikutnya", 'plus'),
 ('p', "Untuk node pertamamu, baca [Dasar-dasar dengan node](guide:bases). Untuk setiap kolom di jendela Pengaturan, baca [Pengaturan objek](guide:objet). Untuk gambar yang bergerak, baca [Membuat animasi](guide:animation)."),
]
