"""Guide "Create an animation" for YopNext, in Indonesian (same blocks as en.py). Translated by Claude, not proofread."""
TITRE = "Membuat animasi"
MENU = "Animasi"
SOUS_TITRE = "Panduan · gambar berurutan ala kartun, lembar gambar, objek yang bergerak"
DESCRIPTION = "Dengan alat Animasi di YopNext, kamu membuat karakter berjalan dari beberapa gambar atau dari sebuah lembar gambar, dan kamu menggerakkan objek apa pun di adegan dengan menyeretnya memakai jari. Tanpa menulis apa pun, dengan pratinjau di adegan yang sebenarnya."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi uji 248. Alat Animasi bekerja di adegan 2D. Tangkapan layar dalam bahasa Prancis."
PIED = "YopNext · membuat animasi"
BLOCS = [
 ('h2', "Dua jenis animasi", 'deux'),
 ('p', "Untuk menghidupkan sebuah game, kamu butuh dua hal yang berbeda. YopNext menaruh keduanya di **satu alat saja**:"),
 ('ul', [
  "**{N:Avec plusieurs images}**: seperti film kartun. Gambar-gambar yang hampir sama muncul bergantian dengan sangat cepat, sehingga karakternya tampak berjalan. Ia berjalan **di tempat**.",
  "**{N:Faire bouger un objet}**: objek maju, berputar, membesar, atau menghilang. Kamu menunjukkan di mana ia harus berada pada saat-saat tertentu, dan YopNext mengerjakan sisa perjalanannya.",
 ]),
 ('p', "Kamu juga bisa **menggabungkan keduanya**: seekor penguin yang melangkahkan kakinya sambil menyeberangi layar (lihat langkah 5)."),

 ('h2', "1. Membuka alatnya", 'ouvrir'),
 ('ol', [
  "Buka sebuah proyek 2D, lalu sentuh **{N:Outils}** di bilah atas.",
  "Sentuh **{N:Animation...}**: jendelanya terbuka dan menampilkan dua kartu.",
 ]),
 ('img', 'animation_1.jpg', "Dua kartu di alat Animasi"),
 ('p', "Tombol **{N:Modifier une animation...}**, di bawah kartu-kartu itu, membuka kembali animasi yang sudah kamu buat."),
 ('tip', "Ingin menekuk lengan dan kaki karakter yang digambar per bagian? Itu alat lain: **{N:Outils}**, lalu **{N:Pantin...}**. Dan untuk wajah yang berbicara, baca [Potret animasi](guide:portrait)."),

 ('h2', "2. Animasi dengan beberapa gambar", 'images'),
 ('p', "Sentuh kartu **{N:Avec plusieurs images}**, lalu ikuti langkah-langkah ini:"),
 ('ol', [
  "Beri nama animasinya (“walk”, “idle”, “jump”…) dan beri nama karakternya.",
  "Sentuh **{N:+ Images...}** dan pilih gambar-gambarmu. Kalau namanya berurutan (walk_1, walk_2…), **{N:Toute la série}** mengambil semuanya sekaligus. **{N:Importer...}** mengambil gambar dari perangkatmu.",
  "Gambar-gambar berjajar di bawah. Sentuh salah satu untuk memilihnya, lalu **{N:◀ Plus tôt}** atau **{N:Plus tard ▶}** untuk memindahkannya, **{N:Dupliquer}**, atau **{N:Enlever}**.",
  "Atur **{N:Images par seconde}**: angka kecil berarti lambat, angka besar berarti cepat. Antara 8 dan 12, gerakan berjalan sudah terlihat bagus.",
  "Pilih apa yang terjadi **{N:À la fin}** (lihat tepat di bawah ini).",
  "Sentuh **{N:Enregistrer}**, lalu **{N:Poser dans la scène}** kalau kamu ingin objek baru yang memutar animasi ini.",
 ]),
 ('img', 'animation_2.jpg', "Penguin berjalan: pratinjau di tengah, gambar-gambar berurutan di bawah"),
 ('tip', "Beberapa nama itu ajaib: animasi bernama “walk” atau “jump” diputar **dengan sendirinya** saat karakter berjalan atau melompat, tanpa node apa pun."),
 ('p', "**{N:À la fin}** menawarkan tiga pilihan:"),
 ('ul', [
  "**{N:En boucle}**: animasi mulai lagi tanpa henti (berjalan, bernapas).",
  "**{N:S'arrêter}**: animasi berhenti di gambar terakhir (jatuh, membuka peti).",
  "**{N:Aller-retour}**: animasi diputar mundur, lalu maju lagi (rumput tertiup angin).",
 ]),

 ('h2', "3. Memotong lembar gambar", 'planche'),
 ('p', "Di Internet, semua gambar sebuah karakter sering disimpan **dalam satu gambar besar**: itulah lembar gambar. YopNext memotongnya untukmu."),
 ('ol', [
  "Di layar langkah 2, sentuh **{N:Découper une planche...}**, lalu pilih gambarnya.",
  "YopNext mencari sendiri jumlah **{N:Colonnes}** dan **{N:Lignes}**. Kalau kotak-kotaknya tidak pas, perbaiki dengan **–** dan **+**. **{N:Trouver pour moi}** mencarinya sekali lagi.",
  "Awalnya, hanya baris pertama yang disimpan, karena sering kali ada satu animasi per baris. Sentuh baris lain, atau **{N:Toutes}** untuk menyimpan seluruh lembar.",
  "Sentuh sebuah kotak untuk menyimpannya atau membuangnya. Kotak yang kosong sudah dibuang.",
  "Lihat pratinjaunya, lalu sentuh **{N:Créer l'animation}**.",
 ]),
 ('img', 'animation_3.jpg', "Lembar dengan 6 kolom dan 2 baris, terpotong otomatis. Baris pertama disimpan"),
 ('att', "Lembar gambar harus punya latar **transparan**. Kalau latarnya putih atau berwarna, YopNext tetap menemukan kotak-kotaknya, tetapi latar itu akan tetap terlihat di sekitar karakter."),

 ('h2', "4. Menggerakkan objek", 'bouger'),
 ('p', "Di adegan, sentuh objek yang ingin kamu gerakkan, lalu **{N:Outils}**, **{N:Animation...}**, dan kartu **{N:Faire bouger un objet}**. Kamu juga bisa memilihnya nanti, di daftar: di kanan, **{N:Objets de la scène}** menampilkan semua yang sudah kamu taruh (gambar, teks, tombol, partikel…) dan **{N:Images du projet}** menampilkan gambar-gambarmu."),
 ('img', 'animation_4.jpg', "Daftar untuk memilih apa yang bergerak: setiap objek di adegan punya fotonya"),
 ('p', "Semuanya bertumpu pada **kunci**. Kunci adalah foto objek pada satu saat: di mana ia berada, ukurannya, kemiringannya. Di antara dua kunci, YopNext menggerakkan objek dengan sendirinya."),
 ('ol', [
  "Di bawah ada garis waktu. Kunci pertama, di detik 0, adalah awalnya. **Garis merah** menunjukkan saat di mana kamu berada.",
  "Seret garis merah ke saat yang kamu inginkan, misalnya 1 detik.",
  "**Seret objeknya** di pratinjau: sebuah kunci dipasang dengan sendirinya di garis merah.",
  "Majukan lagi garis merah dan pindahkan lagi objeknya: jadilah kunci berikutnya. Jalurnya tergambar di pratinjau.",
  "Sentuh **{N:▶ Lire}** untuk melihatnya.",
  "Tulis sebuah nama, sentuh **{N:Enregistrer}**, lalu **{N:Poser dans la scène}**: objek akan melakukan gerakan ini saat game dimulai.",
 ]),
 ('img', 'animation_5.jpg', "Jalur si penguin, di adegan yang sebenarnya. Lingkaran di garis waktu adalah kuncinya"),
 ('p', "Untuk mengubah sebuah kunci, sentuh lingkarannya. Kamu bisa menyeret lingkaran itu supaya lebih awal atau lebih akhir, atau memakai pengaturan di kanan:"),
 ('ul', [
  "**{N:Rotation}**: objek miring atau berputar satu putaran penuh.",
  "**{N:Taille}**: objek membesar atau mengecil. Di awal, ukurannya selalu sama seperti di adegan.",
  "**{N:Transparence}**: objek memudar atau muncul sedikit demi sedikit.",
  "**{N:Départ en douceur}**: objek mulai pelan-pelan, tidak langsung melesat.",
  "**{N:Retourner l'image}**: objek menghadap ke arah lain mulai kunci ini. Praktis untuk berbalik arah.",
  "**{N:Enlever la clé}**: kuncinya hilang. Kunci pertama selalu tetap ada.",
 ]),
 ('tip', "Kalau layarnya kecil, **geser menu kanan ke atas**: tombol **{N:Changer l'objet...}** ada di paling bawah. Dan **{N:Voir la scène} : {N:non}** menyembunyikan latar kalau mengganggumu."),
 ('p', "Di kiri, **{N:En boucle}** mengulang gerakan tanpa henti, **{N:Durée}** mengatur lamanya, dan **↶** kembali ke langkah sebelumnya kalau kamu salah. **↷** mengulangi yang dibatalkan (mulai versi uji 259)."),

 ('h2', "5. Berjalan sambil maju: blok gambar", 'blocs'),
 ('p', "Karakter yang meluncur tanpa menggerakkan kakinya terlihat aneh. Jadi, tambahkan animasinya **di dalam** gerakan:"),
 ('ol', [
  "Taruh garis merah di tempat karakter mulai berjalan.",
  "Sentuh **{N:+ Images}** dan pilih sebuah animasi, misalnya “walk”. Sebuah blok dipasang di bawah garis waktu.",
  "Seret blok itu untuk memindahkannya. Tarik tepinya untuk memanjangkannya: animasi berulang selama blok itu berlangsung.",
  "Tambahkan blok lain sesudahnya: walk, jump, walk…",
 ]),
 ('p', "Sentuh sebuah blok untuk mengatur **{N:Vitesse}** dan **{N:Durée}**, atau untuk memakai **{N:Changer l'animation...}**. Di antara dua blok, karakter kembali ke animasi biasanya."),
 ('tip', "Proyek **Uji coba animasi**, di halaman awal YopNext, tab **{N:Exemples}**, menunjukkan semua ini: seekor penguin berjalan, melompat, berbalik, lalu kembali. Buka gerakannya, “promenade”, dengan **{N:Modifier une animation...}** untuk melihat cara membuatnya."),

 ('h2', "6. Menjalankan animasi dengan node", 'noeuds'),
 ('p', "Gerakan yang ditaruh di adegan dimulai dengan sendirinya di awal game. Untuk memulainya **pada saat tertentu**, pakailah node:"),
 ('ul', [
  "**{N:Jouer l'animation nommée}**: tulis nama animasimu atau gerakanmu. Kamu bisa memilih untuk memutarnya **{N:Une fois}** atau **{N:En boucle}**.",
  "**{N:Jouer le mouvement}** dan **{N:Arrêter le mouvement}**: untuk gerakan dari langkah 4.",
 ]),
 ('p', "Contoh: sebuah bintang berputar saat disentuh."),
 ('ol', [
  "Dengan alat ini, buat gerakan bernama “spin”: bintangnya naik sedikit, membesar, dan berputar satu putaran penuh. Atur **{N:En boucle}** ke “{N:non}”, lalu sentuh **{N:Enregistrer}**, tanpa menaruhnya di adegan.",
  "Buka node dan tambahkan kejadian **{N:Au clic sur un objet}**, diatur ke bintang.",
  "Hubungkan ke node **{N:Jouer l'animation nommée}**, diatur ke bintang, dengan nama “spin”.",
  "Jalankan game dan sentuh bintangnya.",
 ]),
 ('att', "Kalau objek punya animasi **dan** gerakan dengan nama yang sama, node akan memutar animasinya. Beri keduanya nama yang berbeda."),

 ('h2', "Di mana animasi-animasiku?", 'ou'),
 ('p', "Di jendela **{N:Assets}**, folder **{N:Animations}**. Setiap animasi di sana **hanya satu baris**, meskipun punya dua puluh gambar. Sentuh animasinya, lalu **{N:Modifier}**: alatnya langsung membuka animasi itu."),

 ('h2', "Beberapa saran", 'conseils'),
 ('ul', [
  "**Sedikit kunci lebih bagus.** Dua atau tiga kunci sering memberi gerakan yang lebih halus daripada sepuluh.",
  "**Untuk pengulangan yang tidak tersentak**, kunci terakhir harus mirip dengan kunci pertama.",
  "**Semua gambarmu harus berukuran sama**, kalau tidak karakternya bergetar. Lembar yang dipotong oleh YopNext tidak pernah punya masalah ini.",
  "**Untuk musuh yang mondar-mandir**, kamu tidak butuh kunci: cara bergerak **{N:Patrouille}** sudah cukup.",
 ]),
]
