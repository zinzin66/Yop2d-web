"""Guide « Prefab » (YopNext), en indonésien. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Membuat prefab di YopNext"
MENU = "Prefab"
SOUS_TITRE = "Panduan · dengan tangkapan layar"
DESCRIPTION = "Di YopNext, prefab adalah adegan yang dijadikan satu objek: karakter dengan namanya, musuh, tombol... Buat sekali, lalu pasang di mana saja, lengkap dengan node-nya."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi uji 254. Tangkapan layar dalam bahasa Prancis."
PIED = "YopNext · prefab"
BLOCS = [
 ('h2', "Untuk apa", 'but'),
 ('p', "**Prefab** adalah adegan kecil yang kamu pasang di adegan lain **sebagai satu objek**. Kamu membuat musuh, tombol, atau karakter **satu kali saja**, lalu memasangnya sebanyak yang kamu mau. Gambar, teks, node, dan variabelnya ikut serta."),
 ('p', "Contoh di panduan ini: karakter dengan nama di atas kepalanya. Saat karakter bergerak, namanya ikut."),

 ('h2', "1. Menyiapkan adegan prefab", 'preparer'),
 ('ol', [
  "Sentuh nama adegan di bagian atas layar: jendela **{N:Scènes}** terbuka. Sentuh **{N:+ Scène 2D}**.",
  "Sentuh **{N:Renommer...}** dan beri nama yang jelas, misalnya “player”: ini akan menjadi nama prefab.",
  "Di adegan ini, pasang **karakter** lebih dulu, lalu **teks** di atas kepalanya. Tambahkan node bila perlu.",
  "Buka lagi jendela **{N:Scènes}**, pilih adegan kamu, dan sentuh **{N:→ Prefab}**. Selesai.",
 ]),
 ('img', 'prefab_1.jpg', "Adegan “player” dan jendela {N:Scènes}: tombol {N:→ Prefab} ada di kanan"),
 ('att', "Pasang karakter **paling awal**. Objek pertama di adegan adalah pemimpinnya: selama permainan, semua yang lain mengikutinya."),

 ('h2', "2. Memasang prefab di game kamu", 'poser'),
 ('ol', [
  "Buka adegan game kamu dan sentuh **{N:+ Ajouter...}**.",
  "Di kelompok **{N:Prefabs}**, pilih **{N:Prefab (une scène posée ici)}**, lalu sentuh **{N:Ajouter}**.",
  "Sebuah pita terbuka di bawah berisi semua prefab kamu. Sentuh milikmu: ia muncul di tengah tampilan, di depan yang sudah ada.",
 ]),
 ('img', 'prefab_2.jpg', "Kelompok {N:Prefabs} di jendela tambah"),
 ('img', 'prefab_3.jpg', "Pita prefab di bagian bawah. Di daftar, “player” hanya satu baris"),

 ('h2', "3. Satu blok", 'bloc'),
 ('p', "Prefab yang dipasang berperilaku seperti **satu objek**. Bingkai oranye mengelilinginya. Jika kamu menggeser, memutar, atau memperbesarnya, semua isinya ikut."),
 ('img', 'prefab_4.jpg', "Blok “player” yang dibuka: gambar dan teksnya ada di bawahnya"),
 ('ul', [
  "**Tanda “+” kecil** di ujung barisnya menampilkan objek di dalamnya, “−” melipatnya kembali. Sentuh salah satunya untuk mengatur atau memindahkannya **sendiri**.",
  "**{N:Dupliquer}** memasang prefab sekali lagi, tepat di sebelahnya, dengan node-nya.",
  "**{N:Supprimer}** menghapus seluruh blok.",
  "**{N:Défaire}** membongkar blok: objek-objeknya kembali menjadi objek biasa.",
 ]),

 ('h2', "4. Selama permainan", 'jeu'),
 ('p', "Tombol **{N:En jeu : ensemble}** sudah aktif: saat karakter maju, namanya ikut maju, **tanpa node apa pun**."),
 ('img', 'prefab_5.jpg', "Game berjalan: nama tetap di atas karakter"),
 ('p', "Ingin setiap objek bergerak sendiri-sendiri? Sentuh tombol ini: ia menjadi **{N:En jeu : libres}**."),
 ('att', "Objek-objek mengikuti **perpindahan** objek pertama. Jika ia berputar atau berubah ukuran selama permainan, yang lain tidak ikut."),

 ('h2', "5. Mengubah prefab", 'modifier'),
 ('p', "Buka adegan-nya, ubah yang kamu mau, dan selesai: lain kali kamu memasang prefab, isinya sudah terbaru."),
 ('att', "Salinan yang **sudah dipasang** tidak berubah. Hapus lalu pasang lagi prefabnya untuk mendapat versi baru."),

 ('h2', "Beberapa ide", 'idees'),
 ('ul', [
  "**Karakter dan nyawanya**: di teks, tulis `{life}` untuk menampilkan variabel “life”. Angkanya tetap di atas kepalanya.",
  "**Musuh**: gambarnya dan node yang membuatnya berjalan. Pasang sepuluh kali di level kamu.",
  "**Tombol menu**: latar, teks, dan node yang mengganti adegan, siap untuk semua layarmu.",
 ]),

 ('h2', "Jika tidak berhasil", 'souci'),
 ('ul', [
  "**Objek-objek bergerak terpisah**: prefab ini dipasang sebelum versi uji 254. Hapus objek-objeknya dan pasang lagi.",
  "**Prefab berwarna abu-abu di pita**: prefab 2D dipasang di adegan 2D, prefab 3D di adegan 3D.",
 ]),

 ('h2', "Langkah berikutnya", 'plus'),
 ('p', "Hidupkan karaktermu dengan [alat Animasi](guide:animation), atau percantik namanya dengan [jendela Teks](guide:texte)."),
]
