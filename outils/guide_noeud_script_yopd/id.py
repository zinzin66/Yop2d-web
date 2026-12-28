"""Guide « Créer un nœud avec un script » (YopD), indonésien (mêmes blocs que fr.py). Traduit par Claude, pas relu."""
TITRE = "Membuat node dengan skrip"
MENU = "Membuat node dengan skrip"
SOUS_TITRE = "Panduan · langkah demi langkah, dengan tangkapan layar"
DESCRIPTION = "Di YopD, ubah skrip Lua kecil menjadi node: menulisnya, memeriksanya, menemukannya di menu “+”, dan menghubungkannya ke node lain."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopD, mulai versi uji 199. Tangkapan layarnya dalam bahasa Prancis. Di sana, node-nya bernama “Soigner” (Heal hero)."
PIED = "YopD · membuat node dengan skrip"
BLOCS = [
 ('h2', "Yang akan kita buat", 'but'),
 ('p', "Kita akan menulis skrip kecil yang menyembuhkan pahlawan, lalu memakainya seperti node biasa: node **Heal hero** (Sembuhkan), dengan satu kolom dan dua keluaran. Setelah ditulis, siapa saja bisa memasangnya tanpa pernah melihat skripnya."),
 ('tip', "Sebelum mulai: buat variabel game bernama `health` (kesehatan) dengan nilai awal 50 (halaman {N:Nœuds}, tombol {N:Variables}, lalu {N:+ Variable}). Skrip kita akan memakainya."),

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
  "`-- node: Heal hero`: nama node di menu “+”.",
  "`-- input: amount = 10`: sebuah **kolom** di kartu, dengan nilai awal 10. Di dalam skrip, ini adalah variabel `amount` (jumlah).",
  "`-- outputs: healed, already_full`: dua **keluaran** yang diberi nama (sembuh, sudah penuh). Skrip memilih mana yang berjalan dengan `return \"healed\"` atau `return \"already_full\"`.",
 ]),
 ('tip', "Namanya bebas, dalam bahasa apa pun: hanya perintahnya (`return`, `wait`, `show`…) yang tidak boleh diubah. Pakai nama yang sama di semua tempat; paling mudah tanpa spasi."),

 ('h2', "3. Memeriksa", 'verifier'),
 ('p', "Sentuh skrip di daftar. Baris paling bawah menunjukkan apa yang dipahami YopD: “Node “Heal hero” · 1 kolom · 2 keluaran · menu “+” node”. Kalau ada kesalahan, baris itu menyebutkan apa kesalahannya dan di baris mana."),
 ('img', 'noeud_script_3.jpg', "Skrip dikenali sebagai node: 1 kolom, 2 keluaran"),
 ('tip', "Nama node berasal dari baris `-- node:`, bukan dari nama file. Kamu tetap bisa memberi nama yang jelas pada filenya dengan {N:Renommer}."),

 ('h2', "4. Menemukan node", 'trouver'),
 ('ol', [
  "Buka halaman **{N:Nœuds}** dan sentuh tombol **+**.",
  "Di {N:Chercher :}, tulis “heal”. Node kamu juga ada di kelompok {N:Jeu et scènes}.",
 ]),
 ('img', 'noeud_script_4.jpg', "Pencarian di YopD berbahasa Prancis (“soi”): node kamu yang hijau"),
 ('att', "Di daftar, node **hijau** adalah skripmu. Di gambar berbahasa Prancis, yang **biru** bernama sama: itu node yang memang sudah ada di YopD. Supaya tidak tertukar, beri node buatanmu nama yang belum ada di YopD."),
 ('p', "Di kartu yang sudah dipasang: menu pertama untuk memilih objek (di dalam skrip namanya `self`), lalu ada kolom **amount**. Di kanan, ada tiga keluaran: **healed**, **already_full**, dan **{N:ensuite}**."),

 ('img', 'noeud_script/{langue}/carte.png', "Kartu “Heal hero” milikmu: kolom amount dan keluaran healed, already_full, {N:ensuite}"),

 ('h2', "5. Menghubungkannya ke node lain", 'relier'),
 ('ol', [
  "Pasang node **{N:Au démarrage}** dan hubungkan ke **Heal hero**.",
  "Hubungkan keluaran **healed** ke node **{N:Afficher}** yang menulis: “Sembuh! Kesehatan: {health}”.",
  "Hubungkan keluaran **already_full** ke node **{N:Afficher}** lain yang menulis: “Sudah sehat sepenuhnya”.",
  "Sentuh **{N:▶  Jouer}**: kesehatan naik dari 50 ke 60, dan pesannya memberitahukan hal itu.",
 ]),
 ('tip', "Ubah kolom **amount** di kartu (misalnya menjadi 60): kesehatan naik sampai paling banyak 100, dan kali berikutnya keluaran **already_full** yang berjalan."),

 ('h2', "6. Kolom dengan menu", 'cases'),
 ('tip', "Mulai versi uji 219."),
 ('p', "Kolom tidak harus berupa angka yang diketik. Yang kamu tulis setelah `=` menentukan apa yang ditampilkan kartu:"),
 ('ul', [
  "`-- input: target = object`: **menu objek** yang ada di adegan. Skrip menerima objeknya langsung: `target.x`, `target.visible = false`… (atau `nil` kalau tidak ada yang dipilih).",
  "`-- input: active = yes` (atau `no`): menu **Ya / Tidak**. Skrip menerima `true` atau `false`.",
  "`-- input: mode = slow | fast`: **daftar pilihan** (lambat, cepat). Skrip menerima teks yang dipilih.",
  "`-- input: counter = variable`: **menu variabel**. Skrip menerima nama variabelnya: `get(counter)`, `set(counter, 5)`.",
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
  "Kalau skrip memakai variabel yang tidak ada (di sini `health`), pesan singkat memberi tahu baris mana yang bermasalah, dan game berlanjut.",
 ]),

 ('h2', "Langkah berikutnya", 'plus'),
 ('p', "Skrip juga bisa **memberikan nilai** tanpa kepala node: pasang node hijau **{N:Valeur d'un script}** dan pilih skripnya; nilainya adalah apa yang dikembalikan skrip dengan `return`."),
 ('code', 'vert'),
 ('p', "Semua perintah yang dipahami skrip ada di panduan [Skrip di YopD](guide:scripts)."),
]
