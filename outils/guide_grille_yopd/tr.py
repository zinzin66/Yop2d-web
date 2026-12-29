"""Guide « Construire avec la grille (3D) » (YopNext), langue : tr. Mise en forme : voir outils/generer_yopd.py. Traduit par Claude, PAS RELU."""
TITRE = "YopNext'te mıknatıslı ızgarayla inşa etmek"
MENU = "Izgarayla inşa etmek (3D)"
SOUS_TITRE = "Rehber · ekran görüntüleriyle"
DESCRIPTION = "YopNext'te 3D bir ev veya yol inşa edin: ızgara parçaları kenar kenara yapıştırır; fırça, dikdörtgen ve silgi vardır, duvarlar da katıdır."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext için, 276 numaralı deneme sürümünden itibaren. Ekran görüntüleri Fransızcadır."
PIED = "YopNext · Izgarayla inşa etmek (3D)"
BLOCS = [
 ('h2', "Ne işe yarar", 'but'),
 ('p', "3D bir sahnede mıknatıslı ızgara parçaları kenar kenara yapıştırır: duvarlar, zeminler, yollar. Her konumu elle ayarlamadan bir ev kurarsınız."),

 ('h2', "Izgarayı açmak", 'allumer'),
 ('img', 'grille_1.jpg', "{N:Grille aimantée} penceresi: yukarıdaki ızgara düğmesi mavi"),
 ('ol', [
  "3D bir sahne açın ve yukarıda, **{N:Déplacer}** yanındaki ızgara düğmesine dokunun. Mavi olur ve pencere açılır.",
  "Binanızın bir duvarına dokunun.",
  "Önce **{N:Taille des cases}** altındaki, sonra **{N:Hauteur d'un étage}** altındaki **{N:Comme l'objet}** düğmesine dokunun: ızgara o duvarın boyutunu alır.",
 ]),
 ('tip', "Izgarayı açmak hiçbir şeyi oynatmaz. Çarpı pencereyi kapatır ama ızgara açık kalır: pencereyi yeniden görmek için ızgara düğmesine, kapatmak için bir kez daha dokunun."),

 ('h2', "Bir parça yerleştirmek", 'placer'),
 ('ul', [
  "**Parmakla sürüklemek**: parça karelere yapışır.",
  "**{N:Tourner d'un quart}**: parça 90° döner.",
  "**{N:Dupliquer à côté}**: bir kopya hemen yanına, kenar kenara yerleşir.",
  "**{N:Étage}**: katı − ve + ile seçin. Yeni nesneler oraya gelir, **{N:Y poser l'objet}** de seçili parçayı oraya koyar.",
 ]),

 ('h2', "Daha hızlı inşa etmek: fırça, dikdörtgen, silgi", 'pinceau'),
 ('p', "Önce kopyalanacak parçaya dokunun, sonra bir araç seçin:"),
 ('ul', [
  "**{N:Pinceau}**: parmağınızı sürükleyin, parçalar altına yerleşir.",
  "**{N:Rectangle}**: bir köşeden diğerine sürükleyin. Duvar çevreyi dolaşır, zemin her yeri doldurur.",
  "**{N:Gomme}**: silinecek parçaların üzerinden geçin. Yalnızca ilk dokunulanla aynı olanlar gider.",
 ]),
 ('img', 'grille_2.jpg', "Fırçayla zeminler yan yana yerleşir"),
 ('img', 'grille_3.jpg', "Dikdörtgenle: duvarlar çevreyi dolaşır, sonra zemin doldurur"),
 ('tip', "**↶** bütün bir hareketi tek seferde geri alır. Boyarken görünümü oynatmak için iki parmak kullanın. Aracı bırakmak için ona yeniden dokunun."),

 ('h2', "Tek seferde katı duvarlar", 'solide'),
 ('p', "Izgara açıkken eklenen 3D model hazır olarak **{N:Solide (ne bouge pas)}** ve **{N:Exacte}** biçimiyle gelir: duvar oyuncuyu durdurur, kapı geçirir. Kopyaları da öyle. Izgara kapalıyken **{N:Décor (traversable)}** olarak gelir."),
 ('p', "Binanız zaten hazır mı? Tek bir parçayı ayarlayın:"),
 ('ol', [
  "Bir duvara dokunun. **{N:Réglages}** içinde, **{N:Comportement}** bölümünde **{N:Réglages...}** düğmesine dokunun.",
  "**{N:Solide (ne bouge pas)}** seçin.",
  "Pencerenin üstünde **{N:Appliquer aux pareils}** düğmesine dokunun. Bu modelle yapılan bütün duvarlar aynı ayarları alır.",
 ]),
 ('img', 'grille_4.jpg', "Sayı, kaç parçanın daha ayarlanacağını gösterir"),
 ('tip', "Her parça türü için yineleyin: zemin, kapı, pencere. Bu düğme 2D'de de çalışır. Basit bir şekilde (küp, daire...) yalnızca aynı renk ve boyuttaki parçalar ayarlanır."),

 ('h2', "Çalışmıyorsa", 'souci'),
 ('ul', [
  "**Izgara düğmesini görmüyorum**: yalnızca 3D bir sahnede vardır.",
  "**Parçalar arasında boşluk kalıyor**: kareler parçanın boyutunda değil. Parçaya, sonra **{N:Comme l'objet}** düğmesine dokunun.",
  "**Silgi bir parçayı bırakıyor**: parçada kilit var. Nesne listesinden kaldırın.",
  "**Fırça prefab kabul etmiyor**: **{N:Dupliquer à côté}** kullanın.",
  "**Artık çimenin içinden yürünemiyor**: katı olarak geldi. Yeniden **{N:Décor (traversable)}** yapın.",
 ]),

 ('h2', "Daha ileri gitmek için", 'plus'),
 ('p', "**{N:Exemples}** içinde çevrimiçi “Mıknatıslı ızgara denemesi” projesini açın: hazır bir ev ve birleştirilecek parçalar. Şunları da okuyun: [Davranış](guide:comportement), [Prefab](guide:prefab)."),
]
