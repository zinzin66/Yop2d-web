"""Guide « Animer un modèle 3D » (YopNext), langue : tr. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "YopNext'te 3D bir modeli canlandırmak"
MENU = "3D animasyon"
SOUS_TITRE = "Rehber · ekran görüntüleriyle"
DESCRIPTION = "Bir sandığı açmak, bir robota el sallatmak, bir karakterin kollarını oynatmak: YopNext'in 3D animasyon aracı, başka bir şey kurmadan 3D modeli parmağınla canlandırır."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext için, 267 numaralı deneme sürümünden itibaren. Ekran görüntüleri Fransızcadır."
PIED = "YopNext · 3D animasyon"
BLOCS = [
 ('h2', "Ne işe yarar", 'but'),
 ('p', "3D modeller çoğu zaman hareketsiz gelir. **{N:Animation 3D}** aracıyla modeli doğrudan YopNext içinde hareket ettirirsin. 3 yol var:"),
 ('ul', [
  "**{N:Pièces}**: modelin bir parçasını oynatmak; örneğin sandığın kapağı, bir kapı ya da tekerlek.",
  "**{N:Squelette}**: kemikleri olan bir karakterin kollarını, bacaklarını ya da başını bükmek.",
  "**{N:Prêter une animation}**: bir karakterin hareketini başka birine kopyalamak.",
 ]),

 ('h2', "Aracı açmak", 'ouvrir'),
 ('ol', [
  "Ekranın üstünde **{N:Outils}** düğmesine, sonra **{N:Animation 3D...}** satırına dokun.",
  "**{N:Choisir un modèle}** penceresinde canlandıracağın modelin resmine dokun.",
  "**{N:Pièces}** ya da **{N:Squelette}** sekmesini seç.",
 ]),
 ('img', 'menus/{langue}/outils.png', "{N:Animation 3D...}, {N:Outils} menüsündedir"),
 ('img', 'anim3d_2.jpg', "Projedeki tüm 3D modeller, resimleriyle"),
 ('tip', "Liste boş mu? Önce Assets'e bir model aktar. Kabul edilen biçimler [Bilmen gerekenler](guide:essentiel) sayfasındadır."),

 ('h2', "Aracın ekranı", 'ecran'),
 ('img', 'anim3d_3.jpg', "Solda parçalar, ortada model, sağda ayarlar, altta zaman"),
 ('ul', [
  "**Solda**: parçaların ya da kemiklerin listesi. Parçaya modelin üzerinde de dokunabilirsin. Sarı bir top seçili olanı gösterir.",
  "**Ortada**: modelin çevresinde dönmek için parmağını kaydır.",
  "**Sağda**: parçanın kaydırıcıları. **{N:Tourner}** sayfası parçayı eğer ya da döndürür, **{N:Déplacer, taille}** sayfası taşır, büyütür ya da küçültür.",
  "**Altta**: anahtar kareler. Anahtar kare, belirli bir andaki pozdur. İki poz arasındaki hareketi YopNext kendisi hesaplar.",
 ]),

 ('h2', "Örnek: açılan bir sandık", 'coffre'),
 ('ol', [
  "Sandık modelini aç ve **{N:Nouvelle}** düğmesine dokun: 0, 0,5 ve 1 saniyede 3 anahtar karen olur.",
  "Sonuncuya (1), sonra **{N:− Image clé}** düğmesine dokun. 2 tane kalır: kapalı, sonra açık.",
  "0,5 anahtar karesine, sonra soldaki listede kapağa dokun.",
  "**{N:Pencher en avant / en arrière}** kaydırıcısını kapak açılana kadar kaydır.",
  "**{N:En boucle}** işaretini kaldır: sandık bir kez açılır ve açık kalır.",
  "İzlemek için **{N:Lecture}**, sonra **{N:Enregistrer}** düğmesine dokun.",
 ]),
 ('img', 'anim3d_5.jpg', "Kapak 2. anahtar karede geriye eğik ve {N:En boucle} işaretli değil"),
 ('tip', "Sonucu hemen görmek için “3D animasyon denemesi” çevrimiçi projesini aç (**{N:Exemples}** sayfası): sandığa dokun, açılır. Robot sana el sallar."),

 ('h2', "Zamanı ayarlamak", 'temps'),
 ('ul', [
  "Her anahtar kare kendi anını saniye olarak gösterir. Daha hızlı ya da daha yavaş olması için **onu kaydır**. İlki 0'da kalır.",
  "Animasyonu uzatmak için **sonuncuyu** sağa kaydır.",
  "**{N:+ Image clé}** bir poz ekler, **{N:− Image clé}** seçili olanı siler.",
  "Sarı çizgi oynatmanın nerede olduğunu gösterir.",
  "Hata mı yaptın? **↶** ve **↷** okları geri alır ve yineler.",
 ]),

 ('h2', "Bir karakteri iskeletiyle oynatmak", 'squelette'),
 ('img', 'anim3d_4.jpg', "{N:Squelette} sekmesinde liste, karakterin kemiklerini gösterir"),
 ('ol', [
  "**{N:Squelette}** sekmesinde bir anahtar kare, sonra bir kemik seç; örneğin üst kol.",
  "Sağdaki kaydırıcıları ayarla. O kemiğe bağlı her şey onu izler: el, kolu izler.",
  "**{N:Copier la pose de l'autre côté}** aynısını diğer kola ya da diğer bacağa yapar.",
 ]),

 ('h2', "Animasyon ödünç vermek", 'preter'),
 ('p', "Ödünç vermek, **bir hareketi bir karakterden diğerine kopyalamak** demektir. Örneğin iskelet sevinçle kollarını kaldırabiliyor, şövalye ise hiçbir şey yapamıyor. Bu hareketi şövalyeye ödünç verirsin: artık o da yapabilir, iskelet de bir şey kaybetmez. “3D animasyon denemesi” çevrimiçi projesiyle dene:"),
 ('ol', [
  "**{N:Animation 3D...}** içinde **şövalyeye** dokun: öğrenecek olan o.",
  "**{N:Prêter une animation}** sekmesine dokun.",
  "**{N:Autre modèle}** kutusunda **iskeleti** seç: hareketi zaten bilen o.",
  "**{N:Ses animations}** listesinde **Cheer** (“sevinmek”) satırına dokun.",
  "**{N:Prêter à ce modèle}**, sonra **{N:Lecture}** düğmesine dokun: şövalye hareket eder.",
  "**{N:Enregistrer}** düğmesine dokun ve oyunu başlat: oyunda da hareket eder.",
 ]),
 ('img', 'anim3d_6.jpg', "Sağda: iskelet seçili, sonra onun “Cheer” animasyonu"),
 ('img', 'anim3d_7.jpg', "Şövalye artık iskeletin hareketini yapıyor"),
 ('att', "İki karakterin **kemik adları aynı** olmalıdır. Aynı paketten geliyorlarsa çoğu zaman öyledir. Ödünç animasyonun adı değiştirilebilir, kısaltılabilir, uzatılabilir ya da silinebilir, ama poz poz düzenlenemez."),

 ('h2', "Oyunda", 'jeu'),
 ('p', "Animasyonun adı “idle”, “walk”, “run” ya da “jump” ise oyun onu doğru anda kendisi oynatır. Modelin tek animasyonuysa baştan itibaren oynar."),
 ('p', "**Dokununca sandığı açmak**: **{N:Au démarrage}** → **{N:Vitesse de l'animation}** 0 olsun, sandık bekler. Sonra **{N:Au clic sur un objet}** → **{N:Vitesse de l'animation}** 1 olsun, sandık açılır."),
 ('p', "Birkaç animasyondan belirli birini başlatmak için **{N:Jouer l'animation nommée}** düğümünü kullan ve adını yaz."),

 ('h2', "Çalışmazsa", 'souci'),
 ('ul', [
  "**{N:Squelette} sekmesi boş**: bu modelin kemiği yok. Araç kemik oluşturmaz: **{N:Pièces}** sekmesini kullan.",
  "**Yalnızca bir parça var**: model tek bloktur, kapağı ya da kapısı ayrı hareket edemez.",
  "**Sandık sürekli yeniden kapanıyor**: **{N:En boucle}** işaretini kaldır.",
  "**Animasyon ödünç verilemiyor**: iki modelin kemik adları aynı değil.",
  "**Telefonda dar geliyor**: telefonu yatay çevir.",
 ]),

 ('h2', "Daha fazlası", 'plus'),
 ('p', "2D bir karakteri canlandırmak için [Animasyon](guide:animation) sayfasını oku. Sahnedeki 3D bir nesneyi ayarlamak için [Nesne ayarları](guide:objet) sayfasını oku."),
]
