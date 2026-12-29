"""Guide « Boutons et interface » (YopNext), en turc. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Düğmeler, kaydırıcılar ve çubuklar: YopNext'te arayüz"
MENU = "Düğmeler ve arayüz"
SOUS_TITRE = "Rehber · ekran görüntüleriyle"
DESCRIPTION = "YopNext'te arayüz öğelerini yerleştirmek ve ayarlamak: metinli düğme, kaydırıcı, anahtar, ilerleme çubuğu, renkleri ve stilleri, ekran görüntüleriyle."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext için, 254 numaralı deneme sürümünden itibaren."
PIED = "YopNext · Düğmeler ve arayüz"
BLOCS = [
 ('h2', "Ne işe yarar", 'but'),
 ('p', "Arayüz öğeleri, oyuncunun ekranda dokunduğu ya da okuduğu şeylerdir: bir düğme, bir kaydırıcı, bir can çubuğu, bir sayaç."),

 ('h2', "Bir öğe yerleştirmek", 'poser'),
 ('ol', [
  "2D bir sahnede şuna dokun: **{N:+ Ajouter}**.",
  "Bir öğe seç, örneğin **{N:Bouton avec texte}**, **{N:Curseur}**, **{N:Interrupteur}**, **{N:Case à cocher}** ya da **{N:Barre de progression}**.",
  "Onu yerine sürükle, sonra sağdaki **{N:Réglages}** penceresinde ayarla.",
 ]),
 ('tip', "Oyununda kamera hareket ediyorsa **{N:Fixé à l'écran}** kutusunu işaretle: öğe ekrandaki yerinde kalır."),

 ('h2', "Bir düğmeyi ayarlamak", 'bouton'),
 ('img', 'interface_1.jpg', "Bir düğmenin ayarları, {N:Apparence} bölümünde"),
 ('ul', [
  "**{N:Le texte}**: üzerinde yazan. **{N:Modifier le texte...}** düğmesi büyük pencereyi açar, [Metin](guide:texte) rehberinde anlatılır.",
  "**{N:Bouton ON / OFF}**: Evet seçilirse düğme, anahtar gibi basılı kalır.",
  "**{N:Couleur}**: düğmenin rengi.",
 ]),

 ('h2', "Stili değiştirmek", 'style'),
 ('p', "Rengin altındaki **{N:Style...}** düğmesi küçük bir pencere açar."),
 ('img', 'interface_2.jpg', "Bir düğmenin stil penceresi"),
 ('ul', [
  "**{N:Couleur du texte}**: **{N:Auto}** açık ya da koyu harfleri kendiliğinden seçer.",
  "**{N:Police}**: metnin yazı tipi.",
  "**{N:Couleur du cadre}**: düğmenin çevresinde bir çizgi. Kalınlık 0 ise çizgi yoktur.",
  "**Köşe yuvarlaklığı**: kareden tam yuvarlağa.",
  "**{N:Image}**: düğmenin içinde bir resim, metnin yanında, üstünde ya da tek başına.",
 ]),
 ('p', "**{N:Style de départ}** her şeyi baştaki hâline getirir."),
 ('tip', "Joystick ve eylem düğmesinde de **{N:Style...}** var (260 numaralı deneme sürümünden itibaren): renkler, taban ve top resmi, düğmenin metni ve resmi."),

 ('h2', "Oyuncunun joystick'ini ve düğmelerini değiştirmek", 'hud'),
 ('p', "YopNext kendiliğinden bir joystick ve bir zıplama düğmesi gösterir. Kendininkileri koymak için bir **HUD** yap: oyunun üstüne konan bir sahne."),
 ('img', 'interface_5.jpg', "3D bir oyunun üstünde, bizim renklerimizle bir joystick ve iki düğme"),
 ('ol', [
  "Bir **2D sahne** oluştur (oyunun 3D olsa bile) ve adını `HUD` koy.",
  "Bir **{N:Joystick}** ve bir ya da birkaç **{N:Bouton d'action}** ekle. Onları istediğin yere koy.",
  "Her düğme için görevini **{N:Ce bouton fait}** bölümünde seç: **{N:Saut}**, **{N:Action}**...",
  "Renkleri, resimleri ve metni değiştirmek için **{N:Style...}** düğmesine dokun.",
  "Oyun sahnesine şu iki düğümü ekle:",
 ]),
 ('img', 'prendre/{langue}/hud.png', "HUD oyunla birlikte açılır"),
 ('p', "YopNext'in joystick'i ve düğmesi kaybolur: yerlerine seninkiler gelir. **{N:Action}** olarak ayarlanan **{N:Bouton appuyé}** düğümü istediğini başlatır. Örnek: [Bir nesneyi almak ve fırlatmak](guide:prendre)."),
 ('tip', "Skoru ya da can çubuğunu da bu HUD'a koy: ekranda kalırlar."),

 ('h2', "Kaydırıcı ya da çubuk", 'curseur'),
 ('p', "**{N:Départ, min, max}**: oyunun başındaki değer, en küçüğü ve en büyüğü."),
 ('img', 'interface_3.jpg', "25'ten başlayan bir kaydırıcı, 0 ile 100 arasında"),

 ('h2', "Renk seçmek", 'couleur'),
 ('p', "Hazır bir renk al, parmağını büyük karede kaydır ya da kodunu yaz. Damlalık sahneden bir renk alır."),
 ('img', 'interface_4.jpg', "Renk seçimi, buradan açılır: {N:Couleur}"),

 ('h2', "Onları düğümlerle bağlamak", 'noeuds'),
 ('ul', [
  "**{N:Au clic sur un objet}**: oyuncu bir düğmeye dokunur.",
  "**{N:Quand un élément d'interface change}**: oyuncu bir anahtarı, onay kutusunu ya da kaydırıcıyı değiştirdi.",
  "**{N:Valeur d'un objet}**, ayarı **{N:Progression}**: bir kaydırıcının ya da çubuğun değerini okur.",
  "**{N:Modifier la progression}**: bir çubuğu doldurur ya da boşaltır.",
 ]),

 ('h2', "Çalışmıyorsa", 'souci'),
 ('ul', [
  "**Düğme hiçbir şey yapmıyor**: bir **{N:Au clic sur un objet}** düğümü gerekir.",
  "**Düğme arkada kalıyor**: ona daha büyük bir **Z** ver.",
  "**Stil için düğme yok**: sahne 3D.",
 ]),

 ('h2', "Daha ileri gitmek için", 'plus'),
 ('p', "Yer, boyut ve opaklık için [Nesne ayarları](guide:objet) rehberini oku. Bir skoru ya da seçimi hatırlamak için [Değişkenler](guide:variables) rehberini oku."),
]
