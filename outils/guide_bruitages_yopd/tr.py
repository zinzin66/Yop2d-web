TITRE = "Oyunun için ses efekti yap"
MENU = "Ses efektleri"
SOUS_TITRE = "Rehber · ekran görüntüleriyle"
DESCRIPTION = "YopNext'te Ses efektleri aracı oyununun seslerini yapar: lazer, zıplama, altın, patlama… Bir sese dokun, dinle, değiştir ve oyununa koy. 29 hazır ses ve 435 gerçek kayıtlı ses."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext için, 284 numaralı deneme sürümünden itibaren."
PIED = "YopNext · Ses efektleri aracı"
BLOCS = [
 ('h2', "Üç adımda bir ses", 'rapide'),
 ('ol', [
  "**{N:Outils}** düğmesine, sonra **{N:Bruitages...}** seçeneğine dokun.",
  "Soldaki listede bir sese dokun, örneğin **{N:Laser}**: onu hemen duyarsın.",
  "Beğendin mi? **{N:Créer le son}** düğmesine, sonra **{N:Valider}** düğmesine dokun. Ses artık projende.",
 ]),
 ('img', 'menus/{langue}/outils.png', "{N:Outils} menüsü: {N:Bruitages...}, {N:Effets et sons} grubunda"),

 ('h2', "Bir ses seç", 'choisir'),
 ('img', 'bruitages/{langue}/1.png', "Solda ses listesi. Sağda sesin çizimi ve ayarları"),
 ('ul', [
  "Bir grubu açmak ya da kapatmak için adına dokun: **{N:Tirs et coups}**, **{N:Personnage}**, **{N:Gagner et perdre}**, **{N:Boutons et menus}**, **{N:Décor (bruitage)|Décor}**.",
  "**{N:Au hasard}** bir ses uydurur. Aynı düğmeye yeniden dokun: başka bir ses gelir.",
  "**{N:Varier un peu}** sesini korur ama onu hafifçe değiştirir.",
  "**{N:▶ Écouter}** onu yeniden çalar. Çizimine de dokunabilirsin.",
  "**↶** ve **↷** geri alır ya da yineler: denerken hiçbir şey kaybetmezsin.",
 ]),
 ('tip', "Dik tutulan bir telefonda liste ve ayarlar birlikte görünmez: **{N:Choisir}** ve **{N:Régler}** ile birinden diğerine geç."),

 ('h2', "Sesi değiştir", 'regler'),
 ('p', "Bir kaydırıcıyı sürükle, sonra bırak: sonucu duyarsın."),
 ('ul', [
  "**{N:Quel son ?}**: sesin neyden yapıldığı. Örneğin eski bir video oyunu için **{N:Console (son)|Console}**, rüzgâr ya da patlama için **{N:Souffle}**, çan için **{N:Métal (son)|Métal}**.",
  "**{N:Hauteur (bruitage)|Hauteur}**: kalın ya da ince.",
  "**{N:Glissement (bruitage)|Glissement}**: ses incelir (zıplama) ya da kalınlaşır (lazer).",
  "**{N:Durée (bruitage)|Durée}**: kısa ya da uzun.",
  "**{N:Souffle mélangé}**: hışırtı ekler, ses daha pürüzlü olur.",
  "**{N:Vibrato (la note tremble)}**: nota titrer.",
 ]),

 ('h2', "Nerede duyuluyor?", 'lieu'),
 ('p', "Kaydırıcıların altındaki **{N:Où l'entend-on ?}**, tek dokunuşla sesi bir yere taşır: **{N:Petite pièce}**, **{N:Grotte}**, **{N:Au loin}**, **{N:Radio}**, **{N:Sous l'eau}**, **{N:Derrière un mur}**, **{N:Console rétro}** veya **{N:Robot}**. **{N:Sans effet}** hepsini kaldırır."),

 ('h2', "Gerçek kayıtlı sesler", 'vrais'),
 ('p', "Listenin en altında **{N:Télécharger}** düğmesine dokun: 435 gerçek ses gelir (çarpmalar, ayak sesleri, insan sesleri…). İnternet yalnızca bir kez gerekir."),
 ('img', 'bruitages/{langue}/3.png', "{N:Vrais sons enregistrés} ve {N:Où l'entend-on ?} düğmeleri"),
 ('ul', [
  "**{N:Hauteur (demi-tons)}**: daha kalın ya da daha ince.",
  "**{N:Vitesse (bruitage)|Vitesse}**: daha yavaş ya da daha hızlı.",
  "**{N:Couper le début}** ve **{N:Couper la fin}**: yalnızca iyi parçayı bırak.",
 ]),
 ('tip', "**{N:Chercher}** kutusu bir sesi adıyla bulur. Gerçek seslerin adları İngilizcedir: `wood` (tahta), `metal` (metal) ya da `glass` (cam) yazmayı dene."),

 ('h2', "Tüm ayarlar", 'tout'),
 ('p', "Güzel sesler yapmak için bunlara ihtiyacın yok. Daha ileri gitmek istersen **{N:Tous les réglages}** düğmesine, sonra açmak istediğin bölümün adına dokun."),
 ('img', 'bruitages/{langue}/2.png', "{N:Tous les réglages}: “{N:réglé}” sözcüğü değiştirdiğin bölümleri gösterir"),
 ('ul', [
  "**{N:Le son de départ}**: örneğin **{N:Saut de note (demi-tons)}**, bir altının daha ince, küçük “ding” sesi.",
  "**{N:Le volume au fil du son}**: ses birden ya da yavaşça başlar, çabuk ya da ağır ağır söner.",
  "**{N:Un 2e son mélangé}**: daha zengin bir ses için aynı anda iki ses.",
  "**{N:Filtre (son)|Filtre}**: daha boğuk, daha cılız ya da telefondaki gibi.",
  "**{N:Effets (son)|Effets}**: oda, yankı, bozulma, retro ses.",
  "**{N:Répéter (son)|Répéter}**: ses, ayak sesleri gibi birkaç kez çalar.",
  "**{N:Pour finir}**: ses düzeyi ve **{N:Jouer à l'envers}**.",
 ]),

 ('h2', "Oyunda dinle", 'jeu'),
 ('p', "Sesin **{N:Assets}** içinde, **{N:Sons}** klasöründe. Çalmak için **{N:Jouer un son}** düğümünü kullan ve listesinden sesini seç."),
 ('img', 'bases/{langue}/jouer_son.png', "Düğmeye her dokunuşta ses duyulur"),
 ('p', "Düğümlere yeni mi başlıyorsun? [Ses çalmak](guide:bases#jouer-son) yardımını oku."),

 ('h2', "Daha önce yaptığın bir sesi değiştir", 'modifier'),
 ('ol', [
  "**{N:Outils}** düğmesine, sonra **{N:Assets...}** seçeneğine dokun ve **{N:Sons}** klasörünü aç.",
  "Sesini seç, sonra **{N:Modifier}** düğmesine dokun. Bütün ayarları geri gelir.",
  "Onu değiştir, sonra **{N:Créer le son}** ve **{N:Valider}** düğmelerine dokun.",
 ]),
 ('p', "Aynı ad: yeni ses, oyununun her yerinde eskisinin yerine geçer. Başka bir ad: ikisi de kalır."),
 ('tip', "Seslerin araçta da var: **{N:Mes bruitages}** grubunda."),

 ('h2', "Çalışmıyorsa", 'souci'),
 ('ul', [
  "**{N:Modifier} sesimi kabul etmiyor**: o ses bu araçla yapılmamış. Yalnızca burada oluşturulan sesler değiştirilebilir.",
  "**Araç, modülün eksik olduğunu söylüyor**: sesin gerçek bir kayıtlı sesten yapılmış. Listede **{N:Télécharger}** düğmesine dokun. Oyunda ses, modül olmadan da çalışır.",
  "**Daha uzun bir ses istiyorum**: bir ses efekti en fazla 12 saniye sürer. Müzik için [Müzik](guide:musique) yardımını oku.",
 ]),
]
