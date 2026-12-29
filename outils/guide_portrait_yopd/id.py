"""Guide « Portrait animé » (YopNext), indonésien (mêmes blocs que fr.py). Traduit par Claude, pas relu."""
TITRE = "Potret animasi: gambar yang berkedip dan berbicara"
MENU = "Potret animasi"
SOUS_TITRE = "Panduan · dengan video dan tangkapan layar"
DESCRIPTION = "Di YopNext, satu gambar karakter yang menghadap ke depan bisa menjadi potret hidup: berkedip, bernapas, memiringkan kepala, dan berbicara. Cukup lingkari kepala, mata, dan mulutnya dengan jari."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi uji 210. Video dan tangkapan layar berasal dari versi uji 211, dalam bahasa Prancis."
PIED = "YopNext · potret animasi"
BLOCS = [
 ('h2', "Yang akan kita buat", 'but'),
 ('p', "Dari **satu gambar saja**, YopNext membuat potret karakter yang hidup: ia **berkedip**, **bernapas**, **memiringkan kepala**, dan **berbicara** (mulutnya membuka dan menutup). Kamu hanya perlu menunjukkan kepada YopNext letak kepala, mata, mulut, dan lehernya."),
 ('video', 'k1eGkgPxdeE', "Videonya: membuat potret animasi dari awal sampai akhir"),
 ('tip', "Pilih gambar dengan karakter yang **menghadap ke depan** dan matanya terbuka lebar. Dengan latar transparan, hasilnya lebih rapi."),

 ('h2', "1. Mengimpor gambar karakter", 'image'),
 ('ol', [
  "Buka **{N:Assets}**, lalu folder **{N:Images}**.",
  "Sentuh **{N:Importer...}** dan pilih gambar di perangkatmu.",
 ]),
 ('img', 'portrait_1.jpg', "Gambar “femme1” (perempuan 1) di folder {N:Images}"),

 ('h2', "2. Membuka alat Potret animasi", 'ouvrir'),
 ('ol', [
  "Masih di {N:Assets}, gulir ke bawah sampai folder **{N:Portraits}**.",
  "Sentuh **{N:Créer}**.",
 ]),
 ('img', 'portrait_2.jpg', "Folder {N:Portraits} yang masih kosong, dan tombol {N:Créer}"),
 ('p', "Alat ini juga bisa dibuka lewat **{N:Outils}** → **{N:Portrait animé...}**. Untuk memperbaiki potret yang sudah jadi: pilih potretnya di {N:Portraits}, lalu sentuh **{N:Modifier}**."),

 ('h2', "3. Memilih gambar dan memberi nama", 'choisir'),
 ('ol', [
  "Sentuh **{N:Image...}**: gambar-gambar proyek tampil dalam ukuran kecil. Sentuh gambarmu.",
  "Tulis sebuah **{N:Nom}** (di sini “Portrait”, artinya Potret).",
 ]),
 ('img', 'portrait_3.jpg', "Alat {N:Portrait animé}: tombol di kiri, 5 bagian di atas, bilah alat di bawah"),
 ('p', "Di atas ada lima tab: **{N:Tête}**, **{N:Œil gauche}**, **{N:Œil droit}**, **{N:Bouche}**, dan **{N:Cou}**. Tanda centang ✓ muncul kalau sebuah bagian sudah selesai."),

 ('h2', "4. Melingkari kepala, mata, dan mulut", 'entourer'),
 ('p', "Mulailah dari tab **{N:Tête}**. Bilah alat di bagian bawah dipakai untuk menggambar garis tepinya:"),
 ('ul', [
  "**{N:Points (outil)|Points}**: sentuh gambar untuk menaruh titik. Geser titik untuk menyesuaikannya. Geser **lingkaran kecil** (di tengah sebuah sisi) untuk menambah titik.",
  "**{N:Entourer}**: kelilingi bagian itu dengan jari, dalam satu tarikan.",
  "**{N:Main}**: menggeser gambar tanpa menggambar apa pun.",
  "**{N:Bouger}**: memindahkan satu bagian utuh sekaligus (misalnya mata yang letaknya kurang pas).",
  "**{N:Enlever}**: sentuh sebuah titik tanpa menggeser, titik itu menjadi putih; {N:Enlever} menghapusnya.",
  "**↶** dan **↷** membatalkan atau mengulangi, sebanyak yang kamu perlukan (mulai versi uji 259). **{N:Tout voir}**: menampilkan seluruh gambar.",
 ]),
 ('tip', "Untuk **zoom**, renggangkan dua jari di gambar, alat apa pun yang sedang dipilih. Tidak ada yang tergambar selama zoom."),
 ('img', 'portrait_4.jpg', "Garis tepi mata kiri, dalam bentuk titik: titik putih sedang dipilih, {N:Enlever} siap dipakai"),
 ('p', "Setelah kepala dilingkari, YopNext menempatkan mata dan mulut **secara otomatis** untuk pertama kalinya (tombol **{N:Trouver pour moi}** melakukan hal yang sama). Periksa setiap tab dan perbaiki yang letaknya kurang pas. Sentuh mata atau mulut di gambar untuk langsung pindah ke bagian itu."),
 ('att', "Lingkari kepala dengan **longgar**, termasuk rambutnya: helai rambut yang berada di luar garis akan diam saja saat kepala miring."),
 ('img', 'portrait_5.jpg', "Semua bagian selesai: setiap tab punya tanda centang ✓"),
 ('p', "Tab terakhir, **{N:Cou}**: sebuah titik kuning ada di bawah dagu. Kepala miring dengan titik ini sebagai porosnya. Geser kalau perlu."),

 ('h2', "5. Mencoba, menyimpan, menaruh di adegan", 'finir'),
 ('ul', [
  "**{N:Essayer}**: potret mulai bergerak (berkedip, bernapas, kepala miring). **{N:Retoucher}** kembali ke garis tepi.",
  "**{N:Parler}**: mulut membuka dan menutup, untuk memeriksa mulutnya.",
  "**{N:Enregistrer}**: potret masuk ke folder {N:Portraits} di {N:Assets}.",
  "**{N:Poser dans la scène}**: sebuah objek **{N:Portrait}** muncul di adegan, sudah bergerak.",
 ]),
 ('tip', "Potret adalah satu file saja, sudah termasuk gambarnya: otomatis ikut dengan game yang kamu ekspor."),

 ('h2', "6. Membuatnya berbicara dengan node", 'noeuds'),
 ('p', "Tanpa melakukan apa pun, potret sudah berkedip, bernapas, dan sesekali memiringkan kepala. Untuk melangkah lebih jauh, ada dua node:"),
 ('ul', [
  "**{N:Faire parler (portrait)}**: mulut bergerak selama jumlah detik yang dipilih (0 = diam).",
  "**{N:Pencher la tête (portrait)}**: {N:À gauche}, {N:À droite}, {N:Tout droit}, atau {N:Toute seule}.",
 ]),
 ('p', "Misalnya: **{N:Au démarrage}** → **{N:Faire parler (portrait)}** selama 3 detik, sementara sebuah teks ditampilkan."),

 ('h2', "Langkah berikutnya", 'plus'),
 ('p', "Potret cocok sekali untuk cerita: baca [Mode Novel](guide:novel) untuk menyusun cerita dalam bentuk kartu."),
]
