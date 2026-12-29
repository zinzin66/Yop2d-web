"""Guide « Le menu Projet » (YopNext), en turc. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "YopNext'in Proje menüsü: ekran, paylaşma ve yayımlama"
MENU = "Proje menüsü"
SOUS_TITRE = "Rehber · ekran görüntüleriyle"
DESCRIPTION = "YopNext'te Proje menüsü oyun ekranını ayarlar, projeyi zip dosyasına kaydeder ve oyununu Android APK'sı ya da web sayfası olarak hazırlar."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext için, 254 numaralı deneme sürümünden itibaren. Ekran görüntüleri İngilizcedir."
PIED = "YopNext · Proje menüsü"
BLOCS = [
 ('h2', "Ne işe yarar", 'but'),
 ('p', "Oyunun tamamıyla ilgili her şey sol üstteki **{N:Projet}** menüsündedir."),
 ('img', 'menus/{langue}/projet.png', "{N:Projet} menüsü, en üstte projenin adı"),

 ('h2', "Oyun ekranı", 'ecran'),
 ('p', "**{N:Écran du jeu...}** penceresinde oyuncunun ne göreceğini seçersin."),
 ('img', 'projet_2.jpg', "Sahnedeki sarı çerçeve oyuncunun gördüğünü gösterir"),
 ('ul', [
  "**{N:Forme de l'écran}**: yatay ya da dikey. Bütün sahneler için aynı seçimdir.",
  "**{N:Taille de l'écran (toutes les scènes)}**: sarı çerçevenin piksel olarak boyutu. Bu boyuttaki bir resim onu tamamen doldurur.",
  "**{N:Adapter à l'écran du joueur}**: oyuncunun ekranı başka biçimdeyse. **{N:Garder la forme}** siyah şeritler koyar, **{N:Étirer}** resimleri biraz bozar, **{N:Remplir}** çerçevenin çevresindeki dekoru gösterir.",
  "**{N:Vitesse de « Déplacer de »}**: nesneler her cihazda aynı hızda gitsin diye **{N:La même partout}** seç.",
 ]),
 ('tip', "Biçimi başta seç. Sonra değiştirirsen nesneleri yeniden yerleştirmen gerekir."),

 ('h2', "Projeyi paylaşmak", 'partager'),
 ('p', "**{N:Partager le projet (zip)...}** penceresi bir kopya saklamaya ya da projeni YopNext'i olan birine vermeye yarar."),
 ('img', 'projet_3.jpg', "Bir projeyi dışa ya da içe aktarmak"),
 ('ul', [
  "**{N:Exporter le projet (zip)}**: resimleri ve sesleriyle bütün proje tek dosyada. Nereye kaydedileceğini seç.",
  "**{N:Importer un projet (zip)...}**: aldığın proje kendi projelerine eklenir. Açık olan değişmez.",
 ]),
 ('tip', "Arada bir kopya al ve onu tabletinden başka bir yerde sakla."),
 ('tip', "**Projelerini internette sakla**: dışa aktarırken, dosyanın nereye kaydedileceğini soran pencerede **Google Drive** veya **Dropbox** seç (uygulama yüklü olmalı). Tabletin bozulsa bile projen orada durur."),

 ('h2', "Oyunu yayımlamak", 'publier'),
 ('p', "**{N:Publier le jeu (APK, page web)...}** penceresi bitmiş oyunu hazırlar: oyuncunun YopNext'e ihtiyacı yoktur."),
 ('img', 'projet_4.jpg', "Oyunun adı, sonra her oyun türü için bir düğme"),
 ('ul', [
  "**{N:Nom du jeu}**: simgenin altında yazan ad.",
  "**{N:Identifiant Android (vide = automatique)}**: boş bırak, YopNext halleder. Doldurursan Türkçe harf ve boşluk olmadan, noktayla ayrılmış sözcükler yaz: `adim.oyunum`.",
  "**{N:Exporter le jeu en APK (Android)}**: Android telefona ya da tablete kurulacak bir dosya.",
  "**{N:Exporter le jeu web (un fichier HTML)}**: bilgisayarda ya da telefonda, tarayıcıda açılan bir sayfa.",
  "**{N:Exporter le jeu pour Windows (.exe)}**: Windows için bir oyun, yalnızca YopNext'in bilgisayar sürümünde. [Bilgisayarda YopNext](guide:pc) sayfasını oku.",
 ]),
 ('tip', "Kurulu bir oyunu güncellemek için aynı adı ve aynı kimliği koru, oyunu aynı YopNext kurulumundan dışa aktar."),

 ('h2', "Çalışmıyorsa", 'souci'),
 ('ul', [
  "**Oyunun çevresinde siyah şeritler**: ekranın biçimi çerçeveninki gibi değil. **{N:Remplir}** seçeneğini dene.",
  "**Android APK'yı kurmuyor**: sorduğunda bilinmeyen uygulamaların kurulmasına izin ver.",
  "**Web oyununda müzik yok**: ekrana bir kez dokun, tarayıcı bunu bekler.",
  "**Kimlik kabul edilmiyor**: noktayla ayrılmış en az iki sözcük gerekir.",
 ]),

 ('h2', "Daha ileri gitmek için", 'plus'),
 ('p', "Proje değiştirmek için [Açılış ekranı](guide:accueil) rehberini oku. Tek bir sahneyi ayarlamak için [Sahne ayarları](guide:scene) rehberini oku."),
]
