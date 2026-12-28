"""Guide des scripts (YopD), indonésien (mêmes blocs que fr.py). Traduit par Claude, pas relu."""
TITRE = "Skrip di YopD"
SOUS_TITRE = "Panduan · melangkah lebih jauh dari node"
DESCRIPTION = "Menulis skrip kecil di YopD: membuat skrip, menjalankannya dengan node, variabel, objek, joystick, kamera, dan mengubah skrip menjadi node."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopD, mulai versi uji 202. Skrip tidak wajib: seluruh YopD bisa dipakai tanpa menulis satu baris pun."
TABLE = ("Yang ditulis", "Yang terjadi")
PIED = "YopD · panduan skrip"
BLOCS = [
 ('h2', "Apa itu skrip?", 'quoi'),
 ('p', "Skrip adalah teks pendek yang memberi perintah kepada YopD, baris demi baris. Tugasnya sama seperti node, tetapi cukup dengan beberapa baris, tidak perlu banyak kartu. Perintahnya ditulis **dalam bahasa Inggris**, apa adanya, di semua bahasa."),
 ('p', "Skrip dan node bekerja **bersama**: node menjalankan skrip, skrip membaca dan mengubah variabel yang sama dengan node, dan skrip bahkan bisa menjadi node yang dapat dipasang siapa saja tanpa melihat teksnya."),
 ('tip', "Tidak perlu menghafal semuanya: di YopD, {N:Outils} → {N:Aide} → {N:Scripts (aide)...} menampilkan daftar semua perintah, masing-masing dengan penjelasan singkat."),

 ('h2', "1. Membuat skrip pertamamu", 'creer'),
 ('ol', [
  "Sentuh {N:Outils} → {N:Scripts...}: jendela {N:Assets} terbuka di folder **{N:Scripts}**.",
  "Sentuh **{N:Créer}**: sebuah skrip contoh muncul di daftar.",
  "Sentuh **{N:Modifier}**: jendela penulisan terbuka, lengkap dengan keyboard. Di atas keyboard, ada sebaris tanda yang berguna ( ) \" = + − …",
  "Hapus contohnya dan tulis baris di bawah ini, lalu sentuh **{N:Enregistrer}**.",
 ]),
 ('code', 'premier'),
 ('p', "Saat kamu menyentuh skrip di daftar, YopD memeriksanya lagi: YopD menjawab “Skrip sudah benar”, atau menunjukkan kesalahannya beserta nomor barisnya."),
 ('h2', "Menulis dengan layar tegak, di ponsel", 'debout'),
 ('p', "Jendela penulisan punya 3 tombol di atas: **↶** membatalkan ketikan terakhir, **↷** mengulanginya, dan **↻** memutar layar supaya kamu bisa menulis dengan layar **tegak** (mulai versi uji 219). Saat tegak, layar jadi lebih tinggi: lebih banyak baris yang terlihat dan keyboard tidak terlalu menghalangi, jadi jauh lebih nyaman di ponsel. Saat jendela ditutup, layar kembali mendatar dengan sendirinya."),
 ('video', 'uVZj8gs9XNE', "Videonya: tombol ↻ untuk menulis skrip dengan layar tegak"),
 ('img', 'scripts_ecrire_couche.jpg', "Jendela penulisan saat layar mendatar, dengan ↶ ↷ ↻ di atas (tangkapan layar dalam bahasa Prancis)"),
 ('img', 'scripts_ecrire_debout.jpg', "Skrip yang sama setelah ↻: layarnya tegak"),
 ('tip', "**{N:Fermer}** tidak akan menghilangkan pekerjaanmu tanpa sengaja: kalau teksnya berubah, YopD bertanya “{N:Fermer sans enregistrer ?}” sebelum menutup."),

 ('h2', "2. Menjalankannya dengan node", 'lancer'),
 ('ol', [
  "Buka halaman **{N:Nœuds}**.",
  "Pasang node **{N:Au démarrage}**, lalu node **{N:Lancer un script}** (kelompok {N:Jeu et scènes}), dan hubungkan keduanya.",
  "Di kartunya, **menu pertama** untuk memilih objek dan **menu kedua** untuk memilih skrip.",
  "Jalankan game: pesan singkat “Hello!” (Halo!) muncul.",
 ]),
 ('tip', "Objek yang dipilih di menu pertama bernama **`self`** di dalam skrip. Itulah “objek yang dikerjakan oleh skrip”."),

 ('h2', "3. Variabel", 'variables'),
 ('p', "Variabel game atau adegan ditulis **dengan namanya**, seperti di node. Kalau skrip mengubahnya, teks seperti “Skor: {score}” dan node langsung mengetahuinya. Kata `local` membuat variabel yang hanya ada di dalam skrip."),
 ('code', 'variables'),
 ('p', "Kalau namanya mengandung spasi atau huruf beraksen, pakai `get(\"my name\")` dan `set(\"my name\", 5)`."),

 ('h2', "4. Objek", 'objets'),
 ('p', "`self` adalah objek dari node. `object(\"Door\")` mencari objek berdasarkan namanya, dan `objects(\"enemy\")` memberikan semua objek yang memiliki tag itu. Setelah tanda titik, kamu bisa membaca atau mengubah apa pun yang kamu mau: posisi, sudut, ukuran, terlihat atau tidak, teks…"),
 ('code', 'objets'),
 ('p', "Posisi dan ukuran dihitung dalam **meter**, seperti di node (100 piksel gambar = 1 meter)."),

 ('h2', "5. Skrip singkat, atau skrip yang terus berjalan", 'dure'),
 ('p', "Skrip biasa mengerjakan tugasnya **sekaligus**, lalu selesai. Untuk melakukan sesuatu **di setiap frame** (memutar, menggerakkan, mengawasi), tulislah fungsi bernama `update`. YopD memanggilnya terus-menerus; `dt` adalah waktu yang berlalu sejak frame sebelumnya."),
 ('code', 'update'),
 ('p', "Skrip yang terus berjalan akan berhenti dengan node **{N:Arrêter un script}**, dengan perintah `stop()` yang ditulis di dalam skrip, saat objeknya dihancurkan, atau saat adegan berganti."),

 ('h2', "6. Menunggu", 'attendre'),
 ('p', "`wait(1)` menidurkan skrip selama 1 detik. Game-nya sendiri tetap berjalan. Setelah itu skrip melanjutkan ke baris berikutnya: praktis untuk hitungan mundur atau adegan kecil yang diatur waktunya."),
 ('code', 'wait'),
 ('att', "`wait` tidak bekerja di dalam `update`, juga tidak di node hijau: YopD memberitahunya lewat pesan singkat."),

 ('h2', "7. Joystick, jari, dan tombol", 'manette'),
 ('p', "Skrip membaca joystick dengan `joystick_x` dan `joystick_y` (dari −1 sampai 1), jari dengan `touch_x`, `touch_y`, dan `touching`, serta kemiringan perangkat dengan `tilt_x` dan `tilt_y`. `button(\"jump\")` memberi tahu apakah sebuah tombol game sedang ditahan: `\"left\"`, `\"right\"`, `\"jump\"`, atau `\"action\"`."),
 ('code', 'manette'),
 ('tip', "Joystick dan tombol muncul sendiri di layar begitu ada skrip yang memakainya."),

 ('p', "Mulai versi uji 219, skrip juga tahu **objek mana yang ada di bawah jari**: `self.touched` memberi tahu apakah jari ada di objek, `touched_object` memberikan objek yang disentuh (atau `nil` kalau tidak ada), dan `object_at(x, y)` memberikan objek yang ada di suatu tempat. Kata-kata yang sama juga bisa dipakai di rumus, dan ada node **{N:Si le doigt est sur l'objet}** serta **{N:Objet sous le doigt}**. Mulai versi uji 220, skrip yang dipasang pada objek juga bisa punya fungsi `on_tap()`: fungsi ini berjalan satu kali, tepat saat jari menyentuh objek itu."),
 ('code', 'doigt'),

 ('h2', "8. Kamera, melompat, mendorong", 'camera'),
 ('p', "`camera(self)` membuat kamera mengikuti objek, `camera(0, 0)` menaruhnya di suatu tempat, `camera()` membuatnya diam. `zoom` dan `shake` mengatur zoom dan mengguncang layar. `self:jump(2)` membuat objek melompat dan `self:push(90, 5)` mendorongnya (sudut, kekuatan): hasilnya persis seperti node dengan nama yang sama."),
 ('code', 'camera'),

 ('h2', "9. Skrip menjadi node", 'noeud'),
 ('p', "Kalau skrip diawali dengan **kepala skrip**, skrip itu muncul sendiri di menu “+” node, berwarna biru toska. Pemula pun bisa memasangnya seperti node lain, tanpa pernah melihat teksnya."),
 ('code', 'noeud'),
 ('ul', [
  "`-- node: Heal hero`: nama node.",
  "`-- input: amount = 10`: sebuah **kolom** di kartu, dengan nilai awalnya. Di dalam skrip, ini adalah variabel dengan nama itu. Maksimal empat kolom (dua sebelum versi uji 220).",
  "`-- outputs: healed, already_full`: dua **keluaran** yang diberi nama. Skrip memilih dengan `return \"healed\"`. Maksimal dua keluaran, selain “{N:ensuite}”.",
 ]),
 ('tip', "Namanya bebas, dalam bahasa apa pun: hanya perintahnya (`return`, `wait`, `show`…) yang tidak boleh diubah. Pakai nama yang sama di semua tempat; paling mudah tanpa spasi."),
 ('p', "Skrip juga bisa **memberikan nilai** ke node hijau. Pasang node hijau **{N:Valeur d'un script}**, lalu pilih skripnya: nilainya adalah apa yang dikembalikan skrip dengan `return`."),
 ('code', 'vert'),
 ('att', "Node hijau **membaca ulang skrip dari awal** setiap kali nilainya diminta, sekaligus: di situ `update` tidak dipanggil dan variabel `local` mulai lagi dari nol. Node ini juga tidak melihat variabel milik skrip yang dijalankan dengan {N:Lancer un script}: setiap kali dijalankan, skrip punya variabelnya sendiri. Untuk memberi node sebuah nilai yang dihitung di `update`, simpan nilai itu di variabel game atau adegan (dibuat di jendela {N:Variables}): node membacanya langsung."),
 ('code', 'partager'),

 ('h2', "10. Kalau tidak berhasil", 'erreurs'),
 ('ul', [
  "Salah tulis tidak pernah merusak game: pesan singkat memberi tahu **skrip mana**, **baris mana**, dan sebabnya, lalu game berlanjut.",
  "Skrip yang berputar tanpa akhir dihentikan sendiri oleh YopD.",
  "`print(n)` menulis sebuah nilai di log jendela {N:Variables} selama game berjalan: praktis untuk memahami apa yang terjadi.",
  "Skrip tidak bisa menyentuh file maupun ponselmu: skrip hanya mengatur game.",
 ]),

 ('h2', "11. Contoh lengkap", 'exemple'),
 ('p', "Di halaman awal YopD, tab **{N:Exemples}**, buka **Hujan bunga (skrip)**: sebuah game kecil yang utuh, dibuat dari 3 node dan 2 skrip yang dijelaskan baris demi baris. Buka folder {N:Scripts} di {N:Assets} untuk membacanya, lalu ubah sebuah angka untuk melihat apa yang terjadi."),

 ('h2', "Semua perintah", 'ordres'),
 ('ordres',),
]
ORDRES = {
 'bases': "Dasar-dasar", 'jeu': "Game", 'objets': "Objek", 'camera': "Kamera",
 'o_note': "Catatan untuk diri sendiri: YopD tidak membacanya", 'o_local': "Variabel yang hanya ada di skrip", 'o_var': "Variabel game atau adegan",
 'o_get': "Sama, lewat namanya (spasi, aksen)", 'o_if': "Jika… jika tidak", 'o_for': "Ulangi 10 kali", 'o_tap': "Saat objek disentuh (versi uji 220)", 'o_update': "Di setiap frame",
 'o_wait': "Tunggu 1,5 detik, lalu lanjut", 'o_stop': "Hentikan skrip ini", 'o_random': "Angka acak dari 1 sampai 6",
 'o_time': "Lama bermain dalam detik", 'o_calc': "Rumus YopD", 'o_joy': "Joystick, dari −1 sampai 1", 'o_touch': "Posisi jari; apakah jari sedang menyentuh?", 'o_touched_object': "Objek di bawah jari; objek di tempat ini (versi uji 219)",
 'o_tilt': "Kemiringan perangkat", 'o_button': "Apakah tombol game ini sedang ditahan?",
 'o_message': "Pesan singkat selama 2 detik", 'o_show': "Teks besar; menghapusnya", 'o_print': "Tulis ke log",
 'o_sound': "Putar suara (namanya, atau 1 sampai 4)", 'o_music': "Putar musik; hentikan musik", 'o_scene': "Pindah ke sebuah adegan",
 'o_call': "Jalankan peristiwa “{N:Quand on appelle}”", 'o_run': "Jalankan salah satu dari “Node saya”",
 'o_self': "Objek yang dipilih di node", 'o_other': "Objek yang lain, setelah bersentuhan", 'o_object': "Objek berdasarkan namanya",
 'o_objects': "Semua objek dengan suatu tag; semua objek", 'o_create': "Salinan objek", 'o_pos': "Posisinya",
 'o_taille': "Lebarnya, tingginya", 'o_size': "Skalanya (1 = normal), sudutnya", 'o_opacity': "Opasitasnya (0 sampai 100); terlihat atau tidak",
 'o_text': "Teksnya, tagnya, namanya", 'o_life': "Nyawanya; sebuah variabel objek", 'o_speed': "Kecepatannya",
 'o_touches': "Apakah kedua objek ini bersentuhan?", 'o_touched': "Apakah jari ada di atasnya? (versi uji 219)", 'o_push': "Dorong (sudut, kekuatan); lompat", 'o_destroy': "Hancurkan; apakah masih ada?",
 'o_camera': "Kamera mengikuti objek; ditaruh di suatu tempat; tetap diam", 'o_camxy': "Posisi kamera", 'o_zoom': "Zoom; guncangan (detik)",
}
