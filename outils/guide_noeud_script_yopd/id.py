"""Guide « Créer un nœud avec un script » (YopNext), indonésien (mêmes blocs que fr.py). Traduit par Claude, pas relu."""
TITRE = "Membuat node dengan skrip"
MENU = "Membuat node dengan skrip"
SOUS_TITRE = "Panduan · langkah demi langkah, dengan tangkapan layar"
DESCRIPTION = "Di YopNext, ubah skrip Lua kecil menjadi node: menulisnya, memeriksanya, menemukannya di menu “+”, dan menghubungkannya ke node lain."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi uji 199. Tangkapan layarnya dalam bahasa Prancis."
PIED = "YopNext · membuat node dengan skrip"
BLOCS = [
 ('h2', "Yang akan kita buat", 'but'),
 ('p', "Kita akan menulis skrip kecil yang menyembuhkan pahlawan, lalu memakainya seperti node biasa: node **Soigner** (Sembuhkan), dengan satu kolom dan dua keluaran. Setelah ditulis, siapa saja bisa memasangnya tanpa pernah melihat skripnya."),
 ('tip', "Sebelum mulai: buat variabel game bernama `sante` (kesehatan) dengan nilai awal 50 (halaman {N:Nœuds}, tombol {N:Variables}, lalu {N:+ Variable}). Skrip kita akan memakainya."),

 ('h2', "1. Membuka folder skrip", 'ouvrir'),
 ('ol', [
  "Sentuh {N:Outils}, lalu {N:Scripts...}.",
 ]),
 ('img', 'menus/{langue}/outils.png', "Menu {N:Outils} terbuka di {N:Scripts...}"),
 ('p', "Jendela {N:Assets} terbuka di folder {N:Scripts}. Folder ini kosong selama belum ada skrip yang ditulis."),
 ('img', 'noeud_script_2.jpg', "Folder {N:Scripts}, dengan barisan tombol di atas"),

 ('h2', "2. Menulis skrip", 'ecrire'),
 ('ol', [
  "Sentuh **{N:Créer}**, tulis nama skripnya, lalu konfirmasi: skrip muncul di daftar. (Sebelum versi uji 219, namanya otomatis “Script”.)",
  "Sentuh **{N:Modifier}**: jendela penulisan terbuka, lengkap dengan keyboard.",
  "Hapus semuanya, lalu tulis (atau tempel) skrip di bawah ini.",
  "Sentuh **{N:Enregistrer}**.",
 ]),
 ('tip', "Di jendela penulisan, tombol ↶ dan ↷ membatalkan dan mengulangi ketikan terakhir, dan ↻ memutar layar supaya kamu bisa menulis dengan layar tegak (mulai versi uji 219)."),
 ('code', 'soigner'),
 ('p', "Tiga baris pertama adalah **kepala skrip**. Inilah yang mengubah skrip menjadi node:"),
 ('ul', [
  "`-- node: Soigner`: nama node di menu “+”.",
  "`-- input: quantite = 10`: sebuah **kolom** di kartu, dengan nilai awal 10. Di dalam skrip, ini adalah variabel `quantite` (jumlah).",
  "`-- outputs: soigne, deja_plein`: dua **keluaran** yang diberi nama (sembuh, sudah penuh). Skrip memilih mana yang berjalan dengan `return \"soigne\"` atau `return \"deja_plein\"`.",
 ]),

 ('h2', "3. Memeriksa", 'verifier'),
 ('p', "Sentuh skrip di daftar. Baris paling bawah menunjukkan apa yang dipahami YopNext: “Node “Soigner” · 1 kolom · 2 keluaran · menu “+” node”. Kalau ada kesalahan, baris itu menyebutkan apa kesalahannya dan di baris mana."),
 ('img', 'noeud_script_3.jpg', "Skrip dikenali sebagai node: 1 kolom, 2 keluaran"),
 ('tip', "Nama node berasal dari baris `-- node:`, bukan dari nama file. Kamu tetap bisa memberi nama yang jelas pada filenya dengan {N:Renommer}."),

 ('h2', "4. Menemukan node", 'trouver'),
 ('ol', [
  "Buka halaman **{N:Nœuds}** dan sentuh tombol **+**.",
  "Di {N:Chercher :}, tulis “soi”. Node kamu juga ada di kelompok {N:Jeu et scènes}.",
 ]),
 ('img', 'noeud_script_4.jpg', "Mencari “soi”: dua node “Soigner”"),
 ('att', "Di gambar ini ada **dua** “Soigner”! Di daftar, yang **hijau** adalah skripmu. Yang **biru** adalah node yang memang sudah ada di YopNext (kolom Titik dan Maksimum; dalam bahasa Indonesia namanya “Sembuhkan”). Pilih yang hijau. Supaya tidak tertukar, beri node buatanmu nama yang belum ada di YopNext."),
 ('p', "Di kartu yang sudah dipasang: menu pertama untuk memilih objek (di dalam skrip namanya `self`), lalu ada kolom **quantite**. Di kanan, ada tiga keluaran: **soigne**, **deja_plein**, dan **{N:ensuite}**."),

 ('img', 'noeud_script_5.jpg', "Kartu “Soigner” milikmu: kolom quantite dan keluaran soigne, deja_plein, {N:ensuite}"),

 ('h2', "5. Menghubungkannya ke node lain", 'relier'),
 ('ol', [
  "Pasang node **{N:Au démarrage}** dan hubungkan ke **Soigner**.",
  "Hubungkan keluaran **soigne** ke node **{N:Afficher}** yang menulis: “Sembuh! Kesehatan: {sante}”.",
  "Hubungkan keluaran **deja_plein** ke node **{N:Afficher}** lain yang menulis: “Sudah sehat sepenuhnya”.",
  "Sentuh **{N:▶  Jouer}**: kesehatan naik dari 50 ke 60, dan pesannya memberitahukan hal itu.",
 ]),
 ('tip', "Ubah kolom **quantite** di kartu (misalnya menjadi 60): kesehatan naik sampai paling banyak 100, dan kali berikutnya keluaran **deja_plein** yang berjalan."),

 ('h2', "6. Kolom dengan menu", 'cases'),
 ('tip', "Mulai versi uji 219."),
 ('p', "Kolom tidak harus berupa angka yang diketik. Yang kamu tulis setelah `=` menentukan apa yang ditampilkan kartu:"),
 ('ul', [
  "`-- input: cible = object`: **menu objek** yang ada di adegan. Skrip menerima objeknya langsung: `cible.x`, `cible:hide()`… (atau `nil` kalau tidak ada yang dipilih).",
  "`-- input: actif = yes` (atau `no`): menu **Ya / Tidak**. Skrip menerima `true` atau `false`.",
  "`-- input: mode = lent | vite`: **daftar pilihan** (lambat, cepat). Skrip menerima teks yang dipilih.",
  "`-- input: compteur = variable`: **menu variabel**. Skrip menerima nama variabelnya: `get(compteur)`, `set(compteur, 5)`.",
 ]),
 ('code', 'viser'),
 ('tip', "Node hijau yang dihubungkan ke kolom selalu didahulukan daripada menu."),

 ('h2', "Aturan yang perlu diingat", 'regles'),
 ('ul', [
  "**Maksimal 4 kolom** (empat baris `-- input:`; 2 sebelum versi uji 220). Kolom bisa diisi angka atau rumus; dua kolom pertama juga menerima node hijau.",
  "**Maksimal 2 keluaran**, selain “{N:ensuite}”.",
  "Tanpa baris `-- outputs:`, node hanya punya satu keluaran, seperti aksi biasa.",
  "Kalau skrip tidak mengembalikan apa pun (tanpa `return`), hanya “{N:ensuite}” yang berjalan.",
  "Kalau kamu mengubah kepala skrip belakangan, kartu yang sudah dipasang diperbarui sendiri (mulai versi uji 219; sebelumnya, kartu harus dihapus lalu dipasang lagi).",
  "Kalau skrip memakai variabel yang tidak ada (di sini `sante`), pesan singkat memberi tahu baris mana yang bermasalah, dan game berlanjut.",
 ]),

 ('h2', "Langkah berikutnya", 'plus'),
 ('p', "Skrip juga bisa **memberikan nilai** tanpa kepala node: pasang node hijau **{N:Valeur d'un script}** dan pilih skripnya; nilainya adalah apa yang dikembalikan skrip dengan `return`."),
 ('code', 'vert'),
 ('p', "Semua perintah yang dipahami skrip ada di panduan [Skrip di YopNext](guide:scripts)."),
]
