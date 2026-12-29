"""Guide « Prendre, tenir et lancer un objet » (YopNext), langue : tr. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "YopNext'te bir nesneyi almak, tutmak ve fırlatmak"
MENU = "Bir nesneyi almak ve fırlatmak"
SOUS_TITRE = "Rehber · ekran görüntüleriyle"
DESCRIPTION = "YopNext'te bir nesneyi yerden al, elde tut ve kavisli fırlat: 2D, 3D ve birinci şahıs görünümünde, düğüm resimleriyle."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext için, 280 numaralı deneme sürümünden itibaren."
PIED = "YopNext · Bir nesneyi almak ve fırlatmak"
BLOCS = [
 ('p', "Kahraman bir topa dokunur: onu alır. Oyuncu bir düğmeye basar: top fırlar. Yöntem 2D ve 3D'de aynıdır."),
 ('img', 'prendre_1.jpg', "2D'de: top elde, sonra fırlatılmış"),

 ('h2', "Nesneleri hazırla", 'objets'),
 ('p', "İşin sırrı: **üç top** kullanırız, oyuncu ise tek top var sanır."),
 ('ul', [
  "**ball**: yerden alınan top. **{N:Tag}** kutusuna `ball` yaz.",
  "**held ball**: onu kahramanın tutacağı yere, hemen yanına koy.",
  "**ball to throw**: onu oyundan uzağa, yere koy. **{N:Comportement}** bölümünde **{N:Tombe (gravité)}** seç. Ona etiket verme.",
 ]),
 ('p', "Ayrıca `0` ile başlayan `holding` adında bir [değişken](guide:variables) oluştur. `0` = el boş, `1` = kahraman topu tutuyor."),
 ('p', "Oyun başlarken eldeki top kahramana bağlanır ve gizlenir:"),
 ('img', 'prendre/{langue}/debut.png', "Top, kahramanı her yerde takip eder"),

 ('h2', "Yerden almak", 'ramasser'),
 ('p', "Kahraman topa dokunur: top kaybolur, elindeki top görünür."),
 ('img', 'prendre/{langue}/ramasser.png', "**{N:Si variable}**: eli doluysa hiçbir şey almaz"),
 ('p', "**{N:Détruire}** düğümünde **{N:L'objet concerné}** seç: bu, dokunulan toptur. Böylece aynı etiketle birkaç top koyabilirsin."),

 ('h2', "2D'de fırlatmak", 'lancer-2d'),
 ('img', 'prendre/{langue}/lancer_2d.png', "Topun bir kopyası kahramanın önüne doğru gider ve biraz yükselir"),
 ('ul', [
  "**{N:Bouton appuyé}**: YopNext, **{N:Action}** düğmesini ekrana kendisi ekler. Onu değiştirmek için [Düğmeler ve arayüz](guide:interface#hud) rehberini oku.",
  "**{N:Tirer}**: hız ne kadar büyükse top o kadar uzağa gider.",
  "**{N:Pousser (angle, force)}**: `90` = yukarı. Güç ne kadar büyükse top o kadar yükselir. Düz bir atış için bu düğümü kaldır.",
  "**{N:Attendre}**, sonra **{N:Donner un tag}**: yarım saniye sonra top yeniden alınabilir.",
 ]),

 ('h2', "3D'de fırlatmak", 'lancer-3d'),
 ('p', "Aynı zincir, yalnızca iki düğüm farklı:"),
 ('img', 'prendre/{langue}/lancer_3d.png', "Kopya elde belirir, sonra fırlatılır"),
 ('ul', [
  "**{N:Faire apparaître}**: kopya eldeki toptan çıkar.",
  "**{N:Régler la vitesse (3D)}**: **{N:Devant}** = uzaklık, **{N:Vers le haut}** = kavis. Düz bir atış için yukarıya `0` ya da `1` yaz.",
 ]),
 ('att', "3D'de eldeki topa kahramanla aynı **{N:Rotation (degrés)}** değerini ver. Yoksa top yana ya da geriye gider."),

 ('h2', "Nesneyi birinci şahıs görünümünde görmek", 'yeux'),
 ('p', "[Sahne ayarları, Kamera sekmesinde](guide:camera-3d#vues) kahramanını takip et ve **{N:Dans ses yeux}** görünümünü seç."),
 ('img', 'prendre_2.jpg', "3D'de, kahramanın gözünden: top elde, sonra fırlatılmış"),
 ('p', "Sonra eldeki topu ayarla. Oyun boyunca böyle görünecek:"),
 ('ul', [
  "**{N:Position}**: onu kahramanın önüne, biraz yana koy. Yükseklik için yeşil oku çek.",
  "**{N:Rotation (degrés)}**: onu döndür. Eğmek için [Taşı, döndür, eğ](guide:bandeau) rehberini oku.",
  "Model için **{N:Taille (%)}**, şekil için üç boyut.",
 ]),
 ('tip', "Görmek için oyunu başlat, sonra düzelt. Bir karakterde nesneyi çoğu zaman epey öne, yaklaşık 3 metre uzağa koymak gerekir: daha yakında kamera onu görmez."),
 ('p', "Nesnen kahramandan farklı mı dönmeli, örneğin bir kılıç? Kahraman gibi döndürülmüş küçük bir küp ekle. Oyun başlarken onu da bağla ve gizle. Sonra **{N:Faire apparaître}** düğümünde eldeki top yerine bu küpü seç."),

 ('h2', "Kahramanın gövdesini gizlemek", 'corps'),
 ('p', "**{N:Dans ses yeux}** görünümünde gövde normalde görünmez. Yine de rahatsız ediyorsa onu saydam yap:"),
 ('img', 'prendre/{langue}/corps.png', "Kahraman görünmez ama hâlâ nesne alabilir"),
 ('p', "Gölgesini de kaldırmak için ayarlarında **{N:Fait de l'ombre}** kutusunun işaretini kaldır."),
 ('att', "Kahramanda **{N:Cacher}** kullanma: gizli bir nesne artık hiçbir şeye dokunmaz, bu yüzden hiçbir şey alamaz."),

 ('h2', "Çalışmıyorsa", 'souci'),
 ('ul', [
  "**Hiçbir şey almıyor**: etiketin topta ve düğümde aynı yazıldığına bak.",
  "**Topu fırlatır fırlatmaz geri alıyor**: fırlatılacak topun etiketi olmamalı ve **{N:Attendre}** düğümü gerekir.",
  "**Top havada kalıyor**: fırlatılacak topa **{N:Tombe (gravité)}** davranışını ver.",
  "**Eldeki top görünmüyor**: onu kahramanın biraz daha önüne koy.",
 ]),
]
