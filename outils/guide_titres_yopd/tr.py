"""Guide « Faire un beau titre » (YopNext), en turc (mêmes blocs que fr.py)."""
TITRE = "Oyunun için güzel bir başlık yap"
MENU = "Başlıklar"
SOUS_TITRE = "Kılavuz · ekran görüntüleriyle"
DESCRIPTION = "YopNext'te Başlıklar aracı bir metni oyun logosuna dönüştürür: 12 şablon, renk paletleri, kabartma, harflerin içinde resimler ve animasyonlar, tek bir düğüm bile gerekmeden."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext için, 252 numaralı deneme sürümünden itibaren. Ekran görüntüleri Fransızcadır."
PIED = "YopNext · Başlıklar aracı"
BLOCS = [
 ('h2', "Ne yapacağız?", 'but'),
 ('p', "**{N:Titres}** aracı birkaç sözcüğü **gerçek bir oyun başlığına** dönüştürür: altından, buzdan ya da alevden harfler, kabartma, gölge ve hatta animasyon. Her şeyi dokunarak yaparsın, **çizim programı gerekmez**."),
 ('tip', "Acelen mi var? Aracı aç, başlığını yaz, bir şablona dokun, sonra **{N:Poser dans la scène}** düğmesine dokun. Hepsi bu."),

 ('h2', "1. Aracı aç", 'ouvrir'),
 ('p', "2D bir sahnede **{N:Outils}** düğmesine, sonra **{N:Titres...}** seçeneğine dokun."),
 ('img', 'menus/{langue}/outils.png', "{N:Outils} menüsü: {N:Titres...}, {N:Images et décors} grubunda"),
 ('p', "Sahnende zaten bir metin mi var? [Metin penceresini](guide:texte) aç, **{N:Style}** sayfasına geç ve **{N:En faire un titre...}** düğmesine dokun: araç senin sözcüklerinle açılır."),

 ('h2', "2. Yaz ve bir şablon seç", 'modele'),
 ('ol', [
  "Başlığını resmin üstündeki kutuya yaz. **{N:+ Ligne}** bir satır ekler, en çok dört satır olur.",
  "Soldaki **{N:Modèles}** bölümünde on iki şablondan birine dokun: her biri kendi stiliyle yazılıdır.",
  "Resmin üzerinde iki parmağınla görünümü yakınlaştır ya da kaydır. **{N:Ajuster}** görünümü eski hâline getirir, **{N:Fond}** arkadaki rengi değiştirir; böylece başlığın okunur kaldığını kontrol edersin.",
 ]),
 ('img', 'titres_1.jpg', "{N:Dessin animé} şablonu ve {N:Couleurs} sayfası"),
 ('tip', "Resimde başlığın bir parçasına, örneğin kenar çizgisine dokun: araç ona uygun ayarı kendiliğinden açar."),

 ('h2', "3. Renkler", 'couleurs'),
 ('ul', [
  "**{N:Un toucher, tout change}**: birbirine yakışan on iki renk grubu. Buradan başla.",
  "**{N:Surprends-moi}** her şeyi rastgele değiştirir: şablonu, renkleri, yazı tipini, biçimi ve animasyonu. Başka bir fikir için yeniden dokun.",
  "**{N:L'intérieur des lettres}**: **{N:Uni}**, **{N:Dégradé}**, **{N:Métal}** ya da **{N:Image}**.",
  "Altta her düğme tek bir rengi değiştirir: üst, alt, kenar çizgisi, gölge…",
 ]),

 ('h2', "4. Harflerin biçimi", 'lettres'),
 ('img', 'titres_2.jpg', "{N:Lettres} sayfası: biçim, aralık ve yazı tipi"),
 ('ul', [
  "**{N:Droit}**, **{N:Arc}**, **{N:Vague}**, **{N:Gonflé}** ya da **{N:Dansant}**: bütün satırın biçimi.",
  "**{N:Entre les lettres}** ve **{N:Entre les lignes}** aralığı açar ya da daraltır, **{N:Penché}** harfleri yana yatırır.",
  "**{N:Police}** harflerin çizimini değiştirir. Kendi yazı tipini de kullanabilirsin.",
 ]),

 ('h2', "5. Efektler", 'effets'),
 ('img', 'titres_3.jpg', "{N:Effets} sayfası: bir efekti açmak ya da kapatmak için ON ya da OFF yazısına, ayarlamak için adına dokun"),
 ('p', "Yedi tane var: **{N:Contour}**, **{N:Deuxième contour}**, **{N:Épaisseur 3D}**, **{N:Bord en relief}**, **{N:Brillance}**, **{N:Ombre}** ve **{N:Lueur}**."),
 ('tip', "Bir başlığın her yerde okunması için çoğu zaman koyu bir kenar çizgisi ve bir gölge yeter."),

 ('h2', "6. Harflerin içinde bir resim", 'image'),
 ('img', 'titres_4.jpg', "{N:Image} sayfası: lav, ahşap, çimen, yıldızlar, taş, kaplan ve puantiye"),
 ('p', "Bir resme dokun: harflerin içini doldurur. **{N:Mes images...}** projendeki resimleri gösterir."),

 ('h2', "7. Başlığı canlandır", 'animer'),
 ('img', 'titres_5.jpg', "{N:Animer} sayfası: animasyon resimde oynar"),
 ('ul', [
  "**{N:Reflet}**: harflerin üzerinden bir ışık geçer.",
  "**{N:Respire}**: başlık yavaşça büyür ve küçülür.",
  "**{N:Flotte}**: yukarı çıkar ve aşağı iner.",
  "**{N:Arrive}**: sahnenin başında belirir.",
  "**{N:Néon}**: ışıklı bir tabela gibi yanıp söner.",
 ]),
 ('p', "**{N:Vitesse}** ritmi ayarlar. Animasyon oyunda **tek bir düğüm bile olmadan** oynar."),

 ('h2', "8. Oyuna koy", 'poser'),
 ('ol', [
  "Sol üstte stiline bir ad ver.",
  "**{N:Poser dans la scène}** düğmesine dokun: başlık sahnede belirir ve stili **{N:Mes titres}** bölümünde saklanır.",
  "Onu herhangi bir nesne gibi yerine sürükle.",
 ]),
 ('ul', [
  "**Zaten sahnede olan** bir metinle mi başladın? O zaman **{N:Enregistrer}** düğmesine dokun: o metin bu stili alır. {N:Poser dans la scène} ikinci bir metin eklerdi.",
  "**{N:Bibliothèque...}** içinde **{N:Titres}** seçeneği senin başlıklarını ve şablonları gösterir: tek dokunuşla sahneye konurlar.",
 ]),
 ('p', "Başlık yine gerçek bir metindir: **{N:Modifier le texte}** düğümü çalışır, `{score}` gibi bir skor da. Ona sade harflerini geri vermek için ayarlarında **{N:Style du titre}** altında **{N:Aucun}** seçeneğini seç."),
 ('att', "Başlıklar 2D bir sahneye ya da bir HUD'a (oyunun üstündeki sabit gösterge) konur, 3D bir sahnenin nesneleri arasına değil."),
]
