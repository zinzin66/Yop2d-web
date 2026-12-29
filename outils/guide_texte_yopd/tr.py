"""Guide « Écrire et placer un texte » (YopNext), en turc (mêmes blocs que fr.py)."""
TITRE = "Oyununa metin yaz ve yerleştir"
MENU = "Metin"
SOUS_TITRE = "Kılavuz · ekran görüntüleriyle"
DESCRIPTION = "YopNext'te Metin penceresiyle bir skor, bir yönerge ya da bir mesaj yazarsın, onu parmağınla gerçek sahnenin üzerine yerleştirirsin ve yazı tipini, rengini, kenar çizgisini seçersin."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext için, 252 numaralı deneme sürümünden itibaren. Ekran görüntüleri Fransızcadır."
PIED = "YopNext · Metin penceresi"
BLOCS = [
 ('h2', "Ne yapacağız?", 'but'),
 ('p', "Bir skor, bir yönerge, bir düğmenin adı: **Metin** penceresinde bir metni aynı yerde **yazar**, **yerleştirir** ve **süslersin**. Ayar yaparken gerçek sahneni de görürsün."),
 ('tip', "Kabartmalı, altın ya da alevli büyük bir başlık için [Güzel bir başlık yap](guide:titres) kılavuzuna bak."),

 ('h2', "1. Pencereyi aç", 'ouvrir'),
 ('ol', [
  "2D bir sahnede **{N:+ Ajouter}** düğmesine dokun ve bir **{N:Texte}** nesnesi koy.",
  "**Ona iki kez dokun**: pencere açılır.",
 ]),
 ('p', "Başka bir yol: metni seç, sonra sağdaki ayarlarında **{N:Modifier le texte...}** düğmesine dokun."),
 ('img', 'texte_1.jpg', "Sağda, metin kutusunun altında: {N:Modifier le texte...} düğmesi"),
 ('p', "Bu; düğmelerde, panellerde, notlarda ve konuşma balonlarında da işe yarar. 3D bir sahnede metin doğrudan ayarlarında yazılır."),

 ('h2', "2. Yaz", 'ecrire'),
 ('ol', [
  "**{N:Écrire}** sayfasında kal ve **{N:Écrire...}** düğmesine dokun: klavye açılır.",
  "Metnini yaz. Enter tuşu yeni satıra geçer. Sen yazarken sahne de değişir.",
  "Bitince **{N:Valider}** düğmesine dokun.",
 ]),
 ('p', "Skor gibi değişen bir sayıyı göstermek için **{N:+ Variable}** düğmesine dokun ve değişkenini seç. Değişken süslü parantez içinde yazılır, örneğin `{score}`; oyun onun yerine değerini koyar."),
 ('tip', "Bir skor çok uzayabilir. Yerin yetip yetmediğini hemen görmek için **{N:Essai : grands nombres}** düğmesine dokun."),

 ('h2', "3. Yerleştir", 'placer'),
 ('img', 'texte_2.jpg', "{N:Placer} sayfası: sarı çerçeve oyunun ekranı, mavi çerçeve metnin kutusu"),
 ('ul', [
  "**Parmağınla**: metni sürükle. Tam ortada olduğunda ya da bir kenarın yakınında hizalandığında pembe çizgiler belirir.",
  "**{N:Dans l'écran}**: dokuz küçük kare, metni tek dokunuşla bir köşeye, bir kenara ya da ortaya gönderir.",
  "**Mavi kareler** harflerin değil, kutunun boyutunu değiştirir. Kutu darsa metin kendiliğinden alt satıra geçer.",
  "Üstteki **yuvarlak** metni döndürür.",
  "**{N:Toute la largeur}** kutuyu ekranın bir kenarından öbürüne uzatır. **{N:Ajuster au texte}** kutuyu sözcüklerin çevresinde daraltır.",
  "**{N:Dans la boîte}**: metin solda, ortada ya da sağda; üstte, ortada ya da altta durur.",
  "**{N:Entre les lignes}** satırların arasını açar, **{N:Marge}** metnin çevresinde boşluk bırakır.",
 ]),
 ('p', "**{N:Voir de près}** metnin çevresini büyütür. Bütün ekranı yeniden görmek için ona bir daha dokun."),
 ('att', "Metin kutusundan taştığında ya da ekrandan çıktığında kırmızı bir şerit seni uyarır. Üzerindeki düğmeler bunu tek dokunuşla düzeltir: **{N:Agrandir la boîte}**, **{N:Rapetisser}** ya da **{N:Ramener dans l'écran}**."),
 ('tip', "**{N:Rapetisser pour tenir}** bir skor ya da birkaç dilde bir oyun için kullanışlıdır: harfler yalnızca yer yetmediğinde küçülür."),

 ('h2', "4. Stil kat", 'style'),
 ('img', 'texte_3.jpg', "{N:Style} sayfası: yazı tipi, boyut, renkler ve kenar çizgisi"),
 ('ul', [
  "**{N:Départ rapide}**: dört hazır stil, **{N:Score}**, **{N:Dialogue}**, **{N:Comique}** ve **{N:Pixel}**. Başlamanın en kolay yolu.",
  "**{N:Taille}** harflerin boyutunu değiştirir.",
  "**{N:Couleur du texte}**: on iki renk ve başka herhangi bir rengi seçmek için **...** düğmesi.",
  "**{N:Contour}**, **{N:Ombre}** ya da **{N:Sans contour}**: koyu bir kenar çizgisi, metni her arka planda okunur kılar.",
 ]),
 ('p', "Bir düğme ya da panel için bu sayfa yalnızca metnin yazı tipini ve rengini ayarlar."),

 ('h2', "5. Yazı tipini seç", 'police'),
 ('p', "**{N:Style}** sayfasının üstündeki **{N:Police}** düğmesine dokun. Her ad kendi yazı tipiyle yazılıdır."),
 ('img', 'texte_4.jpg', "Hazır gelen 14 yazı tipi ve seninkiler için {N:Importer...}"),
 ('p', "Hazır gelen yazı tiplerini özgürce kullanabilirsin: ücretsiz bir oyunda da, sattığın bir oyunda da. **{N:Importer...}** tabletinden bir `.ttf` ya da `.otf` dosyası alır."),
 ('p', "Yazı tipini pencereyi açmadan, sağda, metnin ayarlarından da değiştirebilirsin."),
 ('att', "İnternette bulduğun bir yazı tipini içe aktarmadan önce, lisansının onu bir oyunda kullanmana izin verdiğini kontrol et."),

 ('h2', "6. Sakla ya da vazgeç", 'garder'),
 ('ul', [
  "**↶** ve **↷** geri alır ya da yineler, istediğin kadar.",
  "**{N:Valider}** her şeyi saklar ve pencereyi kapatır.",
  "**{N:Annuler}** pencereyi kapatır ve metni önceki hâline getirir.",
 ]),
 ('p', "Oyunda **{N:Modifier le texte}** düğümü sözcükleri değiştirir. Kutu, yazı tipi ve renkler aynı kalır."),
]
