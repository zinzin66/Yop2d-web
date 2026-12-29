"""Guide « Réglages de la scène » (YopNext), en turc. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "YopNext'te sahne ayarları"
MENU = "Sahne ayarları"
SOUS_TITRE = "Rehber · ekran görüntüleriyle"
DESCRIPTION = "YopNext'in sahne ayarları penceresi: saniyedeki kare sayısı, kahramanı izleyen kamera, arka plan, gökyüzü, yerçekimi, müzik ve görüntü stili; tek bir düğüm olmadan."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext için, 254 numaralı deneme sürümünden itibaren. Ekran görüntüleri İngilizcedir."
PIED = "YopNext · Sahne ayarları"
BLOCS = [
 ('h2', "Ne işe yarar", 'but'),
 ('p', "Bu pencere tek bir nesneyi değil, **bütün sahneyi** ilgilendiren şeyleri ayarlar: kamera, arka plan, yerçekimi, müzik, görüntünün renkleri."),

 ('h2', "Pencereyi aç", 'ouvrir'),
 ('ol', [
  "Sağdaki **{N:Réglages}** penceresinde, üst tarafta **{N:Réglages de la scène...}** düğmesine dokun. Hiçbir nesne seçili olmasa da düğme oradadır.",
  "5 sekmeden birine dokun: **{N:Affichage}**, **{N:Caméra}**, **{N:Ambiance}**, **{N:Physique, son}** ya da **{N:Image}**.",
 ]),
 ('img', 'scene_1.jpg', "{N:Réglages de la scène...} düğmesi, nesnenin adının ve etiketinin hemen altındadır"),
 ('tip', "Bu, sahnenin **başlangıç** durumudur. Oyun sırasında bir düğüm onu değiştirebilir; o zaman düğümün dediği olur."),

 ('h2', "{N:Affichage}", 'affichage'),
 ('p', "Dikkat: bu sekme **bütün oyun** için geçerlidir, diğerleri yalnızca açık sahne için."),
 ('img', 'scene_2.jpg', "{N:Affichage} sekmesi"),
 ('ul', [
  "**{N:Images par seconde}**: en akıcı görüntü için **{N:Maximum}**, daha az pil harcamak için 60 ya da 30.",
  "**{N:Montrer les images par seconde}**: oyun sırasında küçük bir sayaç; oyunun yavaşlayıp yavaşlamadığını görmek için kullanışlıdır.",
  "**{N:Le joueur peut changer la qualité}**: oyun sırasında bir dişli belirir ve oyuncu kendisi seçer.",
  "**{N:Qualité 3D}** (3D'de): **{N:Automatique}** seçiliyse, cihaz zorlanınca kalite kendiliğinden düşer.",
 ]),

 ('h2', "{N:Caméra}", 'camera'),
 ('p', "Kameranın kahramanını izlemesi için onu **{N:Suivre l'objet}** ayarında seç. Hepsi bu."),
 ('img', 'scene_3.jpg', "2D bir sahnenin {N:Caméra} sekmesi"),
 ('img', 'scene_6.jpg', "3D bir sahnenin {N:Caméra} sekmesi"),
 ('ul', [
  "**{N:Vue}** (3D'de): **{N:Comme dans l'éditeur}**, **{N:Derrière lui}**, **{N:Dans ses yeux}** ya da **{N:De dessus}**. Önce izlenecek bir nesne seçmek gerekir.",
  "**{N:Champ de vision}** (3D'de): büyük sayı daha çok dekor gösterir, küçük sayı yakınlaştırır.",
  "**{N:Distance de vue}** (3D'de): bunun ötesinde dekor çizilmez.",
  "**{N:Garder la vue actuelle}** (3D'de): oyun her zaman şu anda düzenleyicide gördüğün görünümle başlar.",
 ]),
 ('p', "4 görünüm hakkında her şey için [3D sahnenin kamerası](guide:camera-3d) sayfasını oku."),

 ('h2', "{N:Ambiance}", 'ambiance'),
 ('p', "**2D'de** tek bir ayar vardır: **{N:Fond pendant le jeu}**. Siyahtan başka bir renk almak için **{N:Changer}** düğmesine dokun. Rengi oyunu başlatınca görürsün."),
 ('p', "**3D'de** önce küçük resimlerden bir gökyüzü seç: ışık ve sis ona göre kendiliğinden ayarlanır. Sonra şunları değiştirebilirsin:"),
 ('img', 'scene_7.jpg', "3D bir sahnenin {N:Ambiance} sekmesi"),
 ('ul', [
  "**{N:Ciel}**: **{N:Couleur unie}** seçtiysen gökyüzünün rengi.",
  "**{N:Lumière générale}**: gölgede kalan yerlerin ışığı.",
  "**{N:Brouillard}**: **{N:Aucun}** seçeneğinden yoğun sise kadar.",
  "**{N:Soleil}**: yüksekliği, yönü ve gücü. Ufka yakınken uzun gölgeler yapar.",
 ]),

 ('h2', "{N:Physique, son}", 'physique'),
 ('p', "Burada nesnelerin nasıl düştüğünü ve ne duyulduğunu ayarlarsın."),
 ('img', 'scene_4.jpg', "{N:Physique, son} sekmesi"),
 ('ul', [
  "**{N:Gravité}**: sayı büyüdükçe her şey daha hızlı düşer. 0 = her şey havada süzülür.",
  "**{N:Musique}**: Assets'inden bir müzik, **{N:Silence}** ya da önceki sahnenin müziğini sürdürmek için **{N:Rien ne change}**.",
  "**{N:Volume}**: müziğin ses düzeyi.",
 ]),

 ('h2', "{N:Image}", 'image'),
 ('p', "Bu sekme, sinemadaki gibi bütün görüntünün renklerini değiştirir. **{N:Style tout prêt}** ile başla, örneğin **{N:Cinéma}** ya da **{N:Rêve}**; sonra istersen kaydırıcıları değiştir."),
 ('img', 'scene_5.jpg', "{N:Image} sekmesi ve ilk sayfası, {N:Couleurs et netteté}"),
 ('ul', [
  "**{N:Bords lissés}**: nesnelerin kenarları daha az basamaklı görünür.",
  "**{N:Exposition}**: görüntü daha açık ya da daha koyu olur.",
  "**{N:Saturation}**: 100 = normal, 0 = siyah beyaz.",
  "**{N:Température}**: solda soğuk renkler, sağda sıcak renkler.",
  "**{N:Lumières et objectif}**: ikinci sayfa; ışıkların parıltısı, koyu köşeler, gren ve hız bulanıklığı (yalnızca oyun sırasında görünür).",
 ]),
 ('tip', "Hepsini birden kaldırmak için **{N:Aucun effet}** stilini seç."),

 ('h2', "Çalışmıyorsa", 'souci'),
 ('ul', [
  "**Kamera kahramanı izlemiyor**: **{N:Suivre l'objet}** hâlâ **{N:Aucun}** durumundadır ya da bir düğüm kamerayı değiştiriyordur.",
  "**Oyun sırasında arka plan siyah kalıyor**: 2D'de **{N:Ambiance}** sekmesinde **{N:Fond pendant le jeu}** ayarını değiştir.",
  "**Müzik duyulmuyor**: **{N:Musique}** ve **{N:Volume}** ayarlarına, sonra cihazın sesine bak.",
  "**Oyun yavaş**: **{N:Aucun effet}** stilini seç, 3D'de de **{N:Qualité 3D}** ayarını **{N:Basse}** yap.",
 ]),

 ('h2', "Daha ileri gitmek için", 'plus'),
 ('p', "Tek bir nesneyi ayarlamak için [Bir nesnenin davranışı](guide:comportement) sayfasını, kendi müziğini yapmak için [Müzik yap](guide:musique) sayfasını oku."),
]
