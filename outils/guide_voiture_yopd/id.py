TITRE = "Membuat mobil yang bisa dikemudikan di YopNext"
MENU = "Membuat mobil (3D)"
SOUS_TITRE = "Panduan · dengan tangkapan layar"
DESCRIPTION = "Mobil 3D yang melaju, mengerem, drift, dan melompat di YopNext, tanpa satu node pun: kontrol, 5 preset, pengaturan, model 3D-mu sendiri."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi uji 282. Tangkapan layar dalam bahasa Prancis."
PIED = "YopNext · Membuat mobil (3D)"
BLOCS = [

 ('h2', "Mobil siap pakai", 'prete'),
 ('ol', [
  "Di adegan 3D, sentuh **{N:+ Ajouter...}**, lalu **{N:Voiture}**.",
  "Sentuh **{N:▶  Jouer}**. Mobil melaju **tanpa satu node pun**, dan kamera mengikutinya.",
 ]),
 ('img', 'voiture_1.jpg', "Proyek uji coba: truk kecil, kontrolnya, dan spidometer"),

 ('h2', "Mengemudi", 'conduire'),
 ('ul', [
  "**{N:Accélérer}**: mobil maju. **{N:Freiner}**: mobil mengerem. Tahan jarimu: mobil mundur.",
  "**<** dan **>**: mobil berbelok.",
  "**{N:Frein à main}** saat menikung: mobil drift.",
  "Di PC: tombol panah keyboard, dan bilah spasi untuk rem tangan.",
 ]),
 ('img', 'voiture_2.jpg', "Tikungan dengan {N:Frein à main}: mobil tergelincir dan meninggalkan jejak"),

 ('h2', "Pengaturannya", 'reglages'),
 ('p', "Pilih mobilnya. Di **{N:Réglages}**, bagian **{N:Comportement}**, sentuh **{N:Réglages...}**."),
 ('img', 'voiture_3.jpg', "Cara bergerak {N:Voiture} dan pengaturannya"),
 ('ul', [
  "**{N:Commandes}**: **{N:Flèches et pédales}**, **{N:Joystick et pédales}**, **{N:Joystick seul}** (atas = gas, bawah = rem), atau **{N:Pencher l'appareil}**.",
  "**{N:Modèle}**: **{N:Petite voiture}**, **{N:Voiture de course}**, **{N:Tout-terrain}**, **{N:Camion}**, atau **{N:Kart}**. Mengisi keenam angka sekaligus.",
  "**{N:Adhérence (%)}**: makin kecil angkanya, makin licin mobilnya.",
  "**{N:Suspension (%)}**: angka kecil = empuk, mobil berayun. Angka besar = keras.",
  "**{N:Braquage (°)}**: makin besar angkanya, makin tajam beloknya.",
  "**{N:Se remet sur ses roues}**: kalau terbalik, mobil tegak lagi sendiri setelah 2 detik.",
 ]),
 ('tip', "Pilih presetnya dulu, baru ubah angkanya: preset baru mengganti semuanya."),

 ('h2', "Dengan model 3D-mu sendiri", 'modele'),
 ('ol', [
  "Impor modelmu dan letakkan di adegan.",
  "Di **{N:Réglages}**, bagian **{N:Comportement}**, pilih **{N:Voiture}**.",
 ]),
 ('p', "Roda berputar kalau berupa bagian terpisah yang namanya diawali `wheel` atau `roue`. Kalau tidak, mobil tetap melaju, tetapi rodanya diam."),

 ('h2', "Mobil tanpa pemain", 'seule'),
 ('p', "Atur **{N:Commandes}** ke **{N:Aucune}**: mobil tetap terparkir. Supaya melaju sendiri, sambungkan **{N:Au démarrage}** ke node **{N:Avancer}**: 5 = 5 meter per detik, yaitu 18 km/jam."),

 ('h2', "Suara, debu, dan spidometer", 'bruit'),
 ('ul', [
  "**{N:Son du moteur...}**: suara mesin, awalnya mati. Baca [Mesin, debu, dan jejak ban](guide:objet#moteur).",
  "**{N:Poussière et traces...}**: sudah menyala pada mobil siap pakai.",
  "**{N:Compteur de vitesse}**: tambahkan ke adegan HUD-mu. Ini menampilkan kecepatan objek yang diikuti kamera.",
 ]),
 ('img', 'voiture_4.jpg', "Mobil melompat dari tanjakan"),

 ('h2', "Kalau tidak berhasil", 'souci'),
 ('ul', [
  "**{N:Voiture} tidak ada di daftar**: hanya ada di adegan 3D.",
  "**Mobil mundur saat digas**: bagian depan modelmu ada di sisi yang salah. Putar modelnya di program 3D, atau pakai yang lain.",
  "**Mobil menembus dinding**: atur dindingnya ke **{N:Solide (ne bouge pas)}**.",
  "**Kamera tidak mengikutinya**: di **{N:Réglages de la scène...}**, bagian **{N:Caméra}**, pilih mobilnya di **{N:Suivre l'objet}**.",
  "**Mobil dari proyek lama tidak bisa drift**: itu masih karakter. Di **{N:Comportement}**, pilih **{N:Voiture}**.",
 ]),

 ('h2', "Langkah berikutnya", 'plus'),
 ('p', "Di **{N:Exemples}**, buka proyek online “Uji coba mobil”: tanjakan, slalom, peti, dan polisi tidur. Baca juga [Kamera adegan 3D](guide:camera-3d) dan [Perilaku](guide:comportement)."),
]
