"""Guide « Créer un bruitage » (YopNext), en indonésien (mêmes blocs que fr.py)."""
TITRE = "Membuat efek suara untuk game-mu"
MENU = "Efek suara"
SOUS_TITRE = "Panduan · dengan tangkapan layar"
DESCRIPTION = "Di YopNext, alat Efek suara membuat suara untuk game-mu: laser, lompatan, koin, ledakan… Sentuh sebuah suara, dengarkan, ubah, lalu masukkan ke game-mu. 29 suara siap pakai dan 435 suara rekaman asli."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi uji 284."
PIED = "YopNext · alat Efek suara"
BLOCS = [
 ('h2', "Satu suara dalam tiga langkah", 'rapide'),
 ('ol', [
  "Sentuh **{N:Outils}**, lalu **{N:Bruitages...}**.",
  "Di daftar sebelah kiri, sentuh sebuah suara, misalnya **{N:Laser}**: suaranya langsung terdengar.",
  "Suka? Sentuh **{N:Créer le son}**, lalu **{N:Valider}**. Suaranya sudah ada di proyekmu.",
 ]),
 ('img', 'menus/{langue}/outils.png', "Menu {N:Outils}: {N:Bruitages...} ada di kelompok {N:Effets et sons}"),

 ('h2', "Memilih suara", 'choisir'),
 ('img', 'bruitages/{langue}/1.png', "Di kiri, daftar suara. Di kanan, gambar suaranya dan pengaturannya"),
 ('ul', [
  "Sentuh nama kelompok untuk membuka atau menutupnya: **{N:Tirs et coups}**, **{N:Personnage}**, **{N:Gagner et perdre}**, **{N:Boutons et menus}**, **{N:Décor (bruitage)|Décor}**.",
  "**{N:Au hasard}** mengarang sebuah suara. Sentuh lagi tombol yang sama: kamu dapat suara lain.",
  "**{N:Varier un peu}** mempertahankan suaramu, tapi mengubahnya sedikit.",
  "**{N:▶ Écouter}** memutarnya lagi. Kamu juga bisa menyentuh gambarnya.",
  "**↶** dan **↷** membatalkan atau mengulangi: kamu tidak rugi apa-apa dengan mencoba.",
 ]),
 ('tip', "Di ponsel yang dipegang tegak, daftar dan pengaturan tidak tampil bersamaan: berpindahlah dengan **{N:Choisir}** dan **{N:Régler}**."),

 ('h2', "Mengubah suara", 'regler'),
 ('p', "Geser sebuah penggeser, lalu lepaskan: hasilnya langsung terdengar."),
 ('ul', [
  "**{N:Quel son ?}**: bahan dasar suaranya. Misalnya **{N:Console (son)|Console}** untuk video game lama, **{N:Souffle}** untuk angin atau ledakan, **{N:Métal (son)|Métal}** untuk lonceng.",
  "**{N:Hauteur (bruitage)|Hauteur}**: rendah atau tinggi.",
  "**{N:Glissement (bruitage)|Glissement}**: suaranya naik (lompatan) atau turun (laser).",
  "**{N:Durée (bruitage)|Durée}**: pendek atau panjang.",
  "**{N:Souffle mélangé}**: menambahkan desis, supaya suaranya lebih kasar.",
  "**{N:Vibrato (la note tremble)}**: nadanya bergetar.",
 ]),

 ('h2', "Terdengar di mana?", 'lieu'),
 ('p', "Di bawah penggeser, **{N:Où l'entend-on ?}** menempatkan suara di suatu tempat, cukup dengan satu sentuhan: **{N:Petite pièce}**, **{N:Grotte}**, **{N:Au loin}**, **{N:Radio}**, **{N:Sous l'eau}**, **{N:Derrière un mur}**, **{N:Console rétro}**, atau **{N:Robot}**. **{N:Sans effet}** menghapus semuanya."),

 ('h2', "Suara rekaman asli", 'vrais'),
 ('p', "Di bagian paling bawah daftar, sentuh **{N:Télécharger}**: kamu mendapat 435 suara asli (benturan, langkah kaki, suara orang…). Internet hanya diperlukan sekali."),
 ('img', 'bruitages/{langue}/3.png', "{N:Vrais sons enregistrés}, dan tombol-tombol {N:Où l'entend-on ?}"),
 ('ul', [
  "**{N:Hauteur (demi-tons)}**: lebih rendah atau lebih tinggi.",
  "**{N:Vitesse (bruitage)|Vitesse}**: lebih lambat atau lebih cepat.",
  "**{N:Couper le début}** dan **{N:Couper la fin}**: simpan hanya bagian yang bagus.",
 ]),
 ('tip', "Kotak **{N:Chercher}** menemukan suara dari namanya. Suara asli memakai nama bahasa Inggris: coba `wood` (kayu), `metal` (logam), atau `glass` (kaca)."),

 ('h2', "Semua pengaturan", 'tout'),
 ('p', "Kamu tidak memerlukannya untuk membuat suara yang bagus. Kalau ingin lebih jauh, sentuh **{N:Tous les réglages}**, lalu nama sebuah bagian untuk membukanya."),
 ('img', 'bruitages/{langue}/2.png', "{N:Tous les réglages}: kata {N:réglé} menunjukkan bagian yang sudah kamu ubah"),
 ('ul', [
  "**{N:Le son de départ}**: misalnya **{N:Saut de note (demi-tons)}**, bunyi “ting” kecil yang lebih tinggi dari sebuah koin.",
  "**{N:Le volume au fil du son}**: suaranya muncul tiba-tiba atau perlahan, menghilang dengan cepat atau lambat.",
  "**{N:Un 2e son mélangé}**: dua suara sekaligus, supaya bunyinya lebih kaya.",
  "**{N:Filtre (son)|Filtre}**: lebih teredam, lebih tipis, atau seperti di telepon.",
  "**{N:Effets (son)|Effets}**: ruangan, gema, distorsi, suara retro.",
  "**{N:Répéter (son)|Répéter}**: suaranya diputar beberapa kali, seperti langkah kaki.",
  "**{N:Pour finir}**: volume, dan **{N:Jouer à l'envers}**.",
 ]),

 ('h2', "Mendengarnya di dalam game", 'jeu'),
 ('p', "Suaramu ada di **{N:Assets}**, folder **{N:Sons}**. Untuk memutarnya, pakai node **{N:Jouer un son}** dan pilih suaramu di daftarnya."),
 ('img', 'bases/{langue}/jouer_son.png', "Setiap ketukan pada tombol memutar suaranya"),
 ('p', "Baru mengenal node? Baca [Memutar suara](guide:bases#jouer-son)."),

 ('h2', "Mengubah suara yang sudah dibuat", 'modifier'),
 ('ol', [
  "Sentuh **{N:Outils}**, lalu **{N:Assets...}**, dan buka folder **{N:Sons}**.",
  "Pilih suaramu, lalu sentuh **{N:Modifier}**. Semua pengaturannya muncul kembali.",
  "Ubah suaranya, lalu sentuh **{N:Créer le son}** dan **{N:Valider}**.",
 ]),
 ('p', "Nama sama: suara baru menggantikan yang lama, di seluruh game-mu. Nama lain: kamu menyimpan keduanya."),
 ('tip', "Suara-suaramu juga ada di alat ini, di kelompok **{N:Mes bruitages}**."),

 ('h2', "Kalau tidak berhasil", 'souci'),
 ('ul', [
  "**{N:Modifier} menolak suaraku**: suara itu tidak dibuat dengan alat ini. Hanya suara yang dibuat di sini yang bisa diubah.",
  "**Alat ini bilang modulnya tidak ada**: suaramu berasal dari suara rekaman asli. Sentuh **{N:Télécharger}** di daftar. Di dalam game, suaranya tetap berfungsi walau tanpa modul.",
  "**Aku ingin suara yang lebih panjang**: efek suara berdurasi paling lama 12 detik. Untuk musik, baca [Musik](guide:musique).",
 ]),
]
