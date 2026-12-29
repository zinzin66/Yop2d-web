"""Guide « Régler les lumières » (YopNext), langue : tr. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "YopNext'te 2D ve 3D ışıkları ayarlama"
MENU = "Işıkları ayarlama"
SOUS_TITRE = "Rehber · ekran görüntüleriyle"
DESCRIPTION = "YopNext'te geceyi yapma, lamba koyma ve gücünü değiştirme: 2D ve 3D, düzenleyicide veya düğümlerle, resimlerle."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext için, 276 numaralı deneme sürümünden itibaren."
PIED = "YopNext · Işıkları ayarlama"
BLOCS = [
 ('h2', "2D'de: gece ve ışık veren nesneler", '2d'),
 ('p', "2D'de başlangıçta her yer aydınlıktır. Önce geceyi yap, sonra ışık verecek nesneleri seç."),
 ('img', 'lumieres_1.jpg', "Kahraman 4 metreyi, ateş 2,5 metreyi aydınlatıyor"),
 ('img', 'lumieres/{langue}/nuit_2d.png', "Gece oluyor, sonra kahraman çevresini aydınlatıyor"),
 ('ul', [
  "**{N:Obscurité}**: `0` = tam gündüz, `100` = tamamen karanlık. `85` dene.",
  "**{N:Lumière}**: ışık verecek nesneyi, sonra metre olarak uzaklığı seç. `2` = küçük ışık, `8` = büyük ışık, `0` = kapalı.",
 ]),
 ('tip', "Işık nesneyi takip eder. Birkaç lamba için her nesneye bir **{N:Lumière}** düğümü koy. Oyun sırasında değiştirmek için bu düğümü başka bir sayıyla yeniden kullan."),
 ('h2', "3D'de: lamba koyma", 'lampe'),
 ('p', "**{N:+ Ajouter...}** düğmesine dokun ve **{N:Lumières}** grubunu aç:"),
 ('ul', [
  "**{N:Lampe}**: çevresindeki her yeri aydınlatır.",
  "**{N:Torche}**: aynısı, alevi vardır ve ışığı biraz titrer.",
  "**{N:Projecteur}**: tek bir yöne ışık verir. Yönlendirmek için nesneyi döndür. **{N:Effet}** menüsünde **{N:Vers l'avant}**, **{N:Vers le bas}** ve **{N:Spectacle (tache nette, ombres)}** vardır.",
 ]),
 ('p', "Sonra lambana dokun. **{N:Réglages}** penceresinde:"),
 ('ul', [
  "**{N:Couleur}**: ışığın rengini **ve gücünü** belirler. Açık renk çok, koyu renk az aydınlatır.",
  "**{N:Largeur, hauteur, profondeur}**: nesne ne kadar büyükse o kadar uzağı aydınlatır. Sonucu iyi görmek için **{N:▶  Jouer}** düğmesine dokun.",
 ]),
 ('img', 'lumieres_2.jpg', "Aynı lamba, üç renkle: `#ffffff`, `#808080` ve `#303030`"),
 ('h2', "3D'de: geceyi yapma", 'nuit-3d'),
 ('p', "Gündüz vakti lamba neredeyse görünmez. **{N:Réglages de la scène}** penceresinde **{N:Ambiance}** sekmesini aç:"),
 ('ul', [
  "**{N:Force}** (**{N:Soleil}** bölümü): azalt. `0` = güneş yok.",
  "**{N:Lumière générale}**: çok koyu bir renk seç, örneğin gece mavisi.",
 ]),
 ('h2', "3D'de: oyun sırasında lambayı değiştirme", 'jeu'),
 ('p', "**{N:Changer la couleur}** düğümü lambanın ışığını da değiştirir. Burada lambaya dokununca daha az ışık verir:"),
 ('img', 'lumieres/{langue}/lampe_couleur.png', "Bir dokunuş lambayı kısar"),
 ('ul', [
  "`#ffffff`: tam güç, beyaz.",
  "`#808080`: daha zayıf.",
  "`#303030`: çok zayıf.",
  "`#000000`: kapalı.",
 ]),
 ('tip', "Sıcak bir ışık için `#ffb060`, aynısının daha zayıfı için `#805830` dene."),
 ('p', "Işığı birkaç adımda kısmak için iki rengin arasına bir **{N:Attendre}** düğümü koy:"),
 ('img', 'lumieres/{langue}/lampe_douce.png', "Lamba iki adımda kısılıyor"),
 ('p', "**{N:Cacher}** ve **{N:Montrer}** düğümleri de lambayı kapatıp açar, ama nesne ışığıyla birlikte kaybolur."),
 ('h2', "Titreyen bir lamba", 'gresille'),
 ('p', "Lamba, eskimiş bir ampul gibi rastgele bazen güçlü, bazen zayıf yanar:"),
 ('img', 'lumieres/{langue}/gresille.png', "YopNext saniyede on kez rastgele seçer: güçlü ya da zayıf"),
 ('ul', [
  "**{N:Répéter toutes les}**: `0.1` saniye ve hiç durmaması için `0` kez. **{N:chaque}** çıkışını bağla.",
  "**{N:Une chance sur 100}**: zamanın yüzde `70` kadarında lamba güçlü yanar (**{N:oui}** çıkışı). Yoksa zayıf yanar (**{N:non}** çıkışı).",
  "Neredeyse bozuk bir lamba için yüzde `40` yap. Tam kesintiler için `#303030` yerine `#000000` yaz.",
 ]),
 ('tip', "Titreyen bir alev için **{N:Torche}** nesnesini kullan: bunu düğümsüz, kendi kendine yapar."),
 ('h2', "Çalışmıyorsa", 'souci'),
 ('ul', [
  "**3D lamba hiçbir şeyi aydınlatmıyor**: sahne çok aydınlık ya da dekor çok uzak. Geceyi yap veya lambayı büyüt.",
  "**2D'de {N:Lumière} düğümü bir şey yapmıyor**: **{N:Obscurité}** düğümü eksik ya da değeri `0`.",
  "**Lamba yeterince güçlü değil**: beyaz `#ffffff` en yüksek değerdir. Yanına ikinci bir lamba koy.",
  "**{N:Halo lumineux} dekoru aydınlatmıyor**: bu yalnızca nesnenin çevresine çizilen bir parıltıdır.",
 ]),
 ('h2', "Daha fazlası", 'plus'),
 ('p', "Şunları da oku: [Sahne ayarları](guide:scene) · [Düğümlerle temel bilgiler](guide:bases)"),
]
