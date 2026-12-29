"""Guide « Caméra d'une scène 3D » (YopNext), langue : tr. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "YopNext'te bir 3D sahnenin kamerasını ayarlamak"
MENU = "3D sahnenin kamerası"
SOUS_TITRE = "Rehber · ekran görüntüleriyle"
DESCRIPTION = "YopNext'te 3D oyunun görünümünü seçmek: kahramanın arkasından, gözünden, üstten ya da düzenleyicideki gibi; tek bir düğüm olmadan."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext için, 254 numaralı deneme sürümünden itibaren. Ekran görüntüleri Fransızcadır."
PIED = "YopNext · 3D sahnenin kamerası"
BLOCS = [
 ('h2', "Ne işe yarar", 'but'),
 ('p', "Oyuncunun 3D oyununu nasıl göreceğini sen seçersin: kahramanın arkasından, gözünden, üstten... **Hiç düğüm gerekmez**."),

 ('h2', "Pencereyi aç", 'ouvrir'),
 ('img', 'camera3d_1.jpg', "{N:Réglages de la scène...} düğmesi sağda, nesnenin etiketinin altında"),
 ('ol', [
  "Sağdaki **{N:Réglages}** penceresinde **{N:Réglages de la scène...}** düğmesine, sonra **{N:Caméra}** sekmesine dokun.",
  "**{N:Suivre l'objet}** satırında kahramanını ya da arabanı seç.",
  "**{N:Vue}** satırında 4 görünümden birini seç, sonra görmek için oyunu başlat.",
 ]),

 ('h2', "4 görünüm", 'vues'),
 ('ul', [
  "**{N:Comme dans l'éditeur}**: kamera düzenleyicideki açını korur ve nesneyi izler.",
  "**{N:Derrière lui}**: kamera onun arkasında kalır ve onunla birlikte döner. Yarış ya da macera için kullanışlı.",
  "**{N:Dans ses yeux}**: onun gördüğünü görürüz. Keşif ya da nişancı oyunu için kullanışlı.",
  "**{N:De dessus}**: kamera tam üstünden yere bakar. Labirent için kullanışlı.",
 ]),
 ('img', 'camera3d_3.jpg', "{N:Vue} menüsü ve 4 seçeneği"),
 ('tip', "Hepsini tek tek dene, beğendiğini kullan. Uzaklık, nesnenin boyutuna kendiliğinden uyar."),

 ('h2', "Daha geniş ya da daha uzağı görmek", 'champ'),
 ('img', 'camera3d_2.jpg', "Bir 3D sahnenin {N:Caméra} sekmesi"),
 ('ul', [
  "**{N:Champ de vision}**: büyük bir sayı daha çok dekor gösterir, küçük bir sayı yakınlaştırır. Başta: 50°.",
  "**{N:Distance de vue}**: bunun ötesinde dekor çizilmez. Küçük bir sayı oyunu daha akıcı yapabilir. Başta: 300 m.",
 ]),

 ('h2', "Başlangıç görünümünü seçmek", 'depart'),
 ('p', "Bu düğmeler **{N:Suivre l'objet}** satırı **{N:Aucun}** iken ya da **{N:Comme dans l'éditeur}** görünümüyle işe yarar. Onlar olmadan oyun, Oyna'ya dokunduğunda düzenleyicide olan görünümden başlar."),
 ('ul', [
  "**{N:Garder la vue actuelle}**: önce sahnede görünümü istediğin gibi ayarla. Oyun hep oradan başlar.",
  "**{N:Revoir la vue gardée}**: düzenleyici o görünüme döner.",
  "**{N:Oublier la vue gardée}**: oyun yeniden düzenleyicinin görünümünden başlar.",
 ]),

 ('h2', "Oyun sırasında görünümü değiştirmek", 'jeu'),
 ('p', "**{N:Vue de la caméra (3D)}** düğümü görünümü istediğin zaman değiştirir, örneğin bir düğmeye dokunulunca. Aynı seçenekler vardır; **{N:Vue normale}** kamerayı yeniden düzenleyicideki gibi yapar."),

 ('h2', "Kamerayı parmakla döndürmek", 'doigt'),
 ('p', "278. denemeden itibaren: bir başparmak kahramanı yürütür, diğeri kamerayı onun çevresinde döndürür."),
 ('ol', [
  "**{N:Caméra}** sekmesinde **{N:Tourner la caméra au doigt}** kutusunu işaretle.",
  "Oyunu başlat: bir başparmak joystickte, diğeri ekranın başka herhangi bir yerinde kayar.",
 ]),
 ('img', 'camera3d_4.jpg', "Bir başparmak joystickte, diğeri kayıyor: kamera şövalyenin çevresinde dönüyor"),
 ('ul', [
  "**Kamera kahramanı hep izler**, joystick de onu kameranın baktığı yöne götürür.",
  "**Kullanılabilen görünümler**: **{N:Comme dans l'éditeur}**, **{N:Derrière lui}** ve **{N:Dans ses yeux}**. **{N:De dessus}** ile parmak hiçbir şeyi döndürmez.",
  "**Katı bir duvarın yanında** kamera yaklaşır ya da kahramanın üstüne yükselir. Katı olmayan bir nesne onu durdurmaz.",
  "**Oyun sırasında**: **{N:Caméra au doigt}** düğümü, **{N:Autour du héros (3D)}** seçeneğiyle bunu istediğin zaman açar; **{N:Non}** kapatır.",
 ]),

 ('h2', "Nefes alan bir kamera", 'respiration'),
 ('p', "Bir korku oyununda görüntü, nefes alır gibi yavaşça yükselip alçalabilir. **{N:Dans ses yeux}** görünümünde kamera kahramanın göz hizasındadır: kahraman çok az büyürse görüntü yükselir."),
 ('img', 'camera3d/{langue}/respiration.png', "Kahraman 2 saniye boyunca büyür, sonra eski boyutuna döner"),
 ('ul', [
  "**{N:Répéter toutes les}**: `4` saniye ve hiç durmaması için `0` kez. **{N:chaque}** çıkışını bağla. İlk nefes 4 saniye sonra başlar.",
  "**{N:Grandir en douceur}**: kahramanını seç. Yükselmek için boyut `1.05`, alçalmak için `1`. Daha hafif: `1.02`. Daha güçlü: `1.08`.",
  "Nefes nefese bir kahraman için **{N:Répéter toutes les}** düğümüne `2` saniye, diğer üç düğüme `1` saniye yaz. Şu kuralı unutma: **{N:Répéter toutes les}** diğerlerinin iki katı sürer.",
 ]),
 ('tip', "Korkunç bir an için **{N:Tremblement}** düğümünü ekle: bu bir sarsıntıdır, yumuşak bir hareket değil. Kamerayı eğen bir düğüm henüz yok."),

 ('h2', "Çalışmıyorsa", 'souci'),
 ('ul', [
  "**Seçilen görünüm hiçbir şeyi değiştirmiyor**: **{N:Suivre l'objet}** satırı **{N:Aucun}** olarak kalmış.",
  "**Düzenleyicide hiçbir şey kımıldamıyor**: bu normal, seçilen görünüm yalnızca oyun çalışırken görünür.",
  "**Görünüm oyunda kendiliğinden değişiyor**: bu ayardan sonra bir kamera düğümü çalışıyor ve düğüm kazanıyor.",
  "**Dekor uzakta kayboluyor**: **{N:Distance de vue}** değerini artır, **{N:Ambiance}** sekmesindeki sise de bak.",
 ]),

 ('h2', "Daha ileri gitmek için", 'plus'),
 ('p', "Gökyüzü, güneş ve sis için [Sahne ayarları](guide:scene) sayfasını, kahramanını hareket ettirmek için [Bir nesnenin davranışı](guide:comportement) sayfasını oku."),
]
