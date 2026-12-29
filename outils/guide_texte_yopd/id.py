"""Guide « Écrire et placer un texte » (YopNext), en indonésien (mêmes blocs que fr.py)."""
TITRE = "Menulis dan menaruh teks di game-mu"
MENU = "Teks"
SOUS_TITRE = "Panduan · dengan tangkapan layar"
DESCRIPTION = "Di YopNext, jendela Teks dipakai untuk menulis skor, petunjuk, atau pesan, menaruhnya dengan jari di adegan yang sebenarnya, serta memilih font, warna, dan garis tepinya."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi uji 252. Tangkapan layar dalam bahasa Prancis."
PIED = "YopNext · jendela Teks"
BLOCS = [
 ('h2', "Yang akan kita buat", 'but'),
 ('p', "Skor, petunjuk, tulisan di sebuah tombol: di jendela **Teks** kamu bisa **menulis**, **menaruh**, dan **menghias** teks di satu tempat, sambil melihat adeganmu yang sebenarnya saat mengatur."),
 ('tip', "Untuk judul besar dengan efek timbul, emas, atau api, lihat [Membuat judul yang indah](guide:titres)."),

 ('h2', "1. Membuka jendelanya", 'ouvrir'),
 ('ol', [
  "Di adegan 2D, sentuh **{N:+ Ajouter}** dan taruh sebuah objek **{N:Texte}**.",
  "**Sentuh dua kali**: jendelanya terbuka.",
 ]),
 ('p', "Cara lain: pilih teksnya, lalu sentuh **{N:Modifier le texte...}** di pengaturannya, di kanan."),
 ('img', 'texte_1.jpg', "Di kanan, di bawah kotak isian teks: tombol {N:Modifier le texte...}"),
 ('p', "Ini juga berlaku untuk tombol, panel, catatan, dan gelembung. Di adegan 3D, teks ditulis langsung di pengaturannya."),

 ('h2', "2. Menulis", 'ecrire'),
 ('ol', [
  "Tetap di halaman **{N:Écrire}** dan sentuh **{N:Écrire...}**: papan ketik terbuka.",
  "Ketik teksmu. Tombol Enter memulai baris baru. Adegannya berubah selagi kamu mengetik.",
  "Sentuh **{N:Valider}** kalau sudah selesai.",
 ]),
 ('p', "Untuk menampilkan angka yang berubah, misalnya skor, sentuh **{N:+ Variable}** dan pilih variabelmu. Variabel ditulis di antara kurung kurawal, misalnya `{score}`, dan game menggantinya dengan nilainya."),
 ('tip', "Skor bisa menjadi sangat panjang. Sentuh **{N:Essai : grands nombres}** untuk langsung melihat apakah tempatnya cukup."),

 ('h2', "3. Menaruh", 'placer'),
 ('img', 'texte_2.jpg', "Halaman {N:Placer}: bingkai kuning adalah layar game, bingkai biru adalah kotak teks"),
 ('ul', [
  "**Dengan jari**: seret teksnya. Garis bantu merah muda muncul saat teks tepat di tengah atau sejajar di dekat tepi.",
  "**{N:Dans l'écran}**: sembilan kotak kecil untuk mengirim teks ke sudut, ke tepi, atau ke tengah dengan satu sentuhan.",
  "**Kotak-kotak biru** mengubah ukuran kotak teks, bukan ukuran hurufnya. Kalau kotaknya sempit, teks pindah baris dengan sendirinya.",
  "**Lingkaran** di atasnya memutar teks.",
  "**{N:Toute la largeur}** melebarkan kotak dari satu tepi layar ke tepi lainnya. **{N:Ajuster au texte}** merapatkannya di sekeliling kata-kata.",
  "**{N:Dans la boîte}**: teks berada di kiri, tengah, atau kanan, dan di atas, tengah, atau bawah.",
  "**{N:Entre les lignes}** merenggangkan baris, **{N:Marge}** memberi ruang kosong di sekeliling teks.",
 ]),
 ('p', "**{N:Voir de près}** memperbesar tampilan di sekitar teks. Sentuh lagi untuk melihat seluruh layar."),
 ('att', "Pita merah memberi tahu kamu saat teks melebihi kotaknya atau keluar dari layar. Tombol-tombolnya memperbaikinya dengan satu sentuhan: **{N:Agrandir la boîte}**, **{N:Rapetisser}**, atau **{N:Ramener dans l'écran}**."),
 ('tip', "**{N:Rapetisser pour tenir}** berguna untuk skor atau game dalam beberapa bahasa: huruf mengecil hanya saat tempatnya tidak cukup."),

 ('h2', "4. Memberi gaya", 'style'),
 ('img', 'texte_3.jpg', "Halaman {N:Style}: font, ukuran, warna, dan garis tepi"),
 ('ul', [
  "**{N:Départ rapide}**: empat gaya siap pakai, **{N:Score}**, **{N:Dialogue}**, **{N:Comique}**, dan **{N:Pixel}**. Cara termudah untuk memulai.",
  "**{N:Taille}** mengubah ukuran huruf.",
  "**{N:Couleur du texte}**: dua belas warna, dan tombol **...** untuk memilih warna lain apa pun.",
  "**{N:Contour}**, **{N:Ombre}**, atau **{N:Sans contour}**: garis tepi gelap membuat teks tetap terbaca di latar mana pun.",
 ]),
 ('p', "Untuk tombol atau panel, halaman ini hanya mengatur font dan warna teksnya."),

 ('h2', "5. Memilih font", 'police'),
 ('p', "Sentuh **{N:Police}** di bagian atas halaman **{N:Style}**. Setiap nama ditulis dengan font-nya sendiri."),
 ('img', 'texte_4.jpg', "14 font bawaan, dan {N:Importer...} untuk font milikmu"),
 ('p', "Font bawaan bebas dipakai, baik di game gratis maupun game yang kamu jual. **{N:Importer...}** mengambil berkas `.ttf` atau `.otf` dari tabletmu."),
 ('p', "Kamu juga bisa mengganti font tanpa membuka jendela ini, di pengaturan teks, di kanan."),
 ('att', "Sebelum mengimpor font yang kamu temukan di Internet, pastikan lisensinya mengizinkan pemakaian di dalam game."),

 ('h2', "6. Menyimpan atau membatalkan", 'garder'),
 ('ul', [
  "**↶** dan **↷** membatalkan atau mengulangi, sebanyak yang kamu perlukan.",
  "**{N:Valider}** menyimpan semuanya dan menutup jendela.",
  "**{N:Annuler}** menutup jendela dan mengembalikan teks seperti semula.",
 ]),
 ('p', "Di dalam game, node **{N:Modifier le texte}** mengubah kata-katanya. Kotak, font, dan warnanya tetap sama."),
]
