"""Guide « L'écran d'accueil » (YopNext), en turc. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "YopNext'in açılış ekranı"
MENU = "Açılış ekranı"
SOUS_TITRE = "Rehber · ekran görüntüleriyle"
DESCRIPTION = "YopNext'in ilk ekranı: projelerini bulmak, oyun oluşturmak, örnek açmak, modül kurmak, dili ya da düğmelerin boyutunu ayarlamak."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext için, 254 numaralı deneme sürümünden itibaren. Ekran görüntüleri İngilizcedir."
PIED = "YopNext · Açılış ekranı"
BLOCS = [
 ('h2', "Ne işe yarar", 'but'),
 ('p', "Bu, YopNext'in ilk ekranıdır. Üstte 3 sekme var: **{N:Mes projets}**, **{N:Exemples}** ve **{N:Modules}**. Solda seçersin; sağda ayrıntıları ve düğmeleri görürsün."),
 ('img', 'accueil_1.jpg', "{N:Mes projets} sekmesi: solda projeler, sağda seçilen proje"),

 ('h2', "{N:Mes projets}", 'projets'),
 ('p', "Seçmek için bir projeye dokun. Açmak için bir kez daha dokun. Sağda:"),
 ('ul', [
  "**{N:Ouvrir}**: projeyi değiştirir. **{N:▶  Jouer}**: oyunu hemen başlatır.",
  "**{N:Renommer...}**: adını değiştirir.",
  "**{N:Dupliquer}**: bir kopya oluşturur; büyük bir değişiklikten önce kullanışlıdır.",
  "**{N:Copies...}**: YopNext son 3 sürümü kendiliğinden saklar, her 10 dakikalık çalışma için bir tane. Eski bir sürüme dönmek için **{N:Revenir à cette version}** düğmesine dokun.",
  "**{N:Supprimer}**: YopNext önce emin olup olmadığını sorar.",
  "Üstteki **{N:Importer (zip)...}**: .zip dosyası olarak aldığın bir YopNext projesini ekler.",
 ]),
 ('att', "Silinen proje, yedekleriyle birlikte **sonsuza dek** gider."),

 ('h2', "{N:Nouveau projet}", 'nouveau'),
 ('ol', [
  "Üstteki **{N:+ Créer un projet...}** düğmesine dokun.",
  "Oyununun adını yaz.",
  "İlk sahneyi seç: **2D**, **3D** ya da **{N:Novel}** (seçimli bir hikâye).",
  "Ekranı seç, **{N:Paysage (couché)}** ya da **{N:Portrait (debout)}**, sonra **{N:Créer}** düğmesine dokun.",
 ]),
 ('img', 'accueil_2.jpg', "{N:Nouveau projet} penceresi"),
 ('tip', "Yanlış ekranı mı seçtin? Sonradan projenin içinde değiştirebilirsin: **{N:Projet}** → **{N:Écran du jeu...}**"),

 ('h2', "{N:Exemples}", 'exemples'),
 ('p', "Hazır oyunlar ve demolar: açıp oynamak ya da nasıl çalıştıklarını görmek için."),
 ('img', 'accueil_3.jpg', "{N:Exemples} sekmesi: sağda seçilen örnek"),
 ('ol', [
  "Filtrelerle ya da **{N:Chercher}** alanıyla bir örnek bul.",
  "Açıklamasını okumak için örneğe, sonra **{N:Ouvrir}** düğmesine dokun. Gerekirse indirilir.",
  "Kopyan artık **{N:Mes projets}** sekmesinde: içindeki her şeyi değiştirebilirsin.",
 ]),
 ('tip', "✓ işareti, cihazında zaten bulunan örnekleri gösterir. **{N:Ouvrir}** kopyanı yeniden açar; **{N:Nouvelle copie}** özgün örnekten baştan başlar."),

 ('h2', "{N:Modules}", 'modules'),
 ('p', "Oyunların için ek görüntüler, sesler ve çalgılar. Yalnızca işine yarayanı kurarsın, YopNext de hafif kalır."),
 ('img', 'accueil_4.jpg', "{N:Modules} sekmesi: boyut her adın altında yazar"),
 ('ol', [
  "Bir modüle, sonra **{N:Installer}** düğmesine dokun.",
  "Projende **{N:Outils}** → **{N:Assets...}** → **{N:Bibliothèque YopNext}** yolunu izle. Çalgılar ise **{N:Outils}** → **{N:Musique...}** içindedir.",
  "İhtiyacın olanı al: projene kopyalanır.",
 ]),
 ('tip', "Yer açmak için bir modülü silebilirsin: projelerin zaten kullandıklarını korur."),

 ('h2', "{N:Réglages} ⚙", 'reglages'),
 ('p', "Sağ üstteki dişliye ⚙ dokun."),
 ('img', 'reglages/{langue}.png', "{N:Réglages} penceresi"),
 ('ul', [
  "**{N:Langue}**: seçebileceğin 13 dil var. Bak: [Dili seçmek](guide:langue).",
  "**{N:Taille}**: YopNext'in yazılarının ve düğmelerinin büyüklüğünü ayarlamak için **{N:Petite}**, **{N:Normale}**, **{N:Grande}** ya da **{N:Très grande}**. **{N:Petite}**, oyununa en çok yeri bırakır: bilgisayar için düşünülmüştür. Oyunların değişmez.",
  "**{N:Statistiques anonymes}**: göndermek istemiyorsan işareti kaldır.",
  "**{N:Guides}** ve **Discord**: rehberleri okumak ya da soru sormak için.",
 ]),

 ('h2', "İşe yaramazsa", 'souci'),
 ('ul', [
  "**Örnek listesi neredeyse boş**: İnternet gerekir. Bağlantını kontrol et, sonra ↻ düğmesine dokun.",
  "**Kırmızı renkle “{N:Mettez YopNext à jour}” yazıyor**: bu örnek, sendekinden daha yeni bir YopNext sürümü istiyor.",
  "**Yazılar çok küçük**: ⚙ düğmesine dokun, **{N:Taille}** bölümünde **{N:Grande}** seç.",
  "**Proje bir hatadan sonra bozuldu**: projeyi seç, sonra **{N:Copies...}** düğmesine dokun.",
 ]),

 ('h2', "Daha ileri gitmek için", 'plus'),
 ('p', "İlk sahneni ayarlamak için [Sahne ayarları](guide:scene) sayfasını, kahramanını hareket ettirmek için [Bir nesnenin davranışı](guide:comportement) sayfasını oku."),
]
