"""Guide « Comportement » (YopNext), en turc. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "YopNext'te bir nesnenin davranışı"
MENU = "Davranış"
SOUS_TITRE = "Rehber · ekran görüntüleriyle"
DESCRIPTION = "YopNext'te davranış, bir nesneyi tek bir düğüm olmadan yürütür, zıplatır, düşürür ya da devriye gezdirir. 8 hareket biçimi ve tüm ayarları, ekran görüntüleriyle."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext için, 254 numaralı deneme sürümünden itibaren. Ekran görüntüleri İngilizcedir."
PIED = "YopNext · Davranış"
BLOCS = [
 ('h2', "Ne işe yarar", 'but'),
 ('p', "**Davranış**, bir nesnenin oyun sırasında nasıl hareket ettiğini söyler: yolu keser, düşer, koşup zıplar, devriye gezer... Listeden seçersin, birkaç sayı ayarlarsın ve **tek bir düğüm olmadan** çalışır."),
 ('p', "Düğümler sonra geri kalan işler içindir: para saymak, can kaybetmek, kapı açmak."),

 ('h2', "1. Pencereyi aç", 'ouvrir'),
 ('ol', [
  "Sahnede nesnene dokun. Sağda **{N:Réglages}** penceresi açılır.",
  "**{N:Comportement}** bölümüne kadar in. Menü, nesnenin nasıl hareket ettiğini gösterir: burada hemen değiştirebilirsin.",
  "Hemen altındaki **{N:Réglages...}** düğmesine dokun: büyük **{N:Comportement}** penceresi açılır.",
 ]),
 ('img', 'comportement_1.jpg', "“pantin 1” nesnesi seçili. Sağda {N:Comportement} bölümü ve {N:Réglages...} düğmesi"),

 ('h2', "2. Pencereyi tanı", 'fenetre'),
 ('ul', [
  "**{N:Façon de bouger}**: 8 seçenek. Alttaki kısa cümle seçili olanı açıklar.",
  "**{N:Mouvement}**: hız, zıplama, mesafe...",
  "**{N:Physique}**: ağırlık, sekme, yerçekimi...",
  "**{N:Il est aussi...}**: işaretlenecek ek kutular, örneğin **{N:Une échelle}**.",
 ]),
 ('tip', "Pencere yalnızca seçtiğin biçime yarayan ayarları gösterir. Onaylanacak bir şey yok: çarpıyla kapat, denemek için **{N:▶  Jouer}** düğmesine dokun."),

 ('h2', "Dekor ve katı", 'decor'),
 ('p', "**{N:Décor (traversable)}**: nesne hiçbir şeyi engellemez, önünden ya da arkasından geçilir. Arka plan, bulut, çiçek için doğru seçimdir."),
 ('p', "**{N:Solide (ne bouge pas)}**: nesne diğerlerini engeller ve hareket etmez. Zemin, duvar, sabit kasa için doğru seçimdir."),
 ('img', 'comportement_2.jpg', "{N:Solide (ne bouge pas)} biçimi ve üç kutusu"),
 ('ul', [
  "**{N:Capteur (détecte, sans choc)}**: içinden geçilir ama **{N:Quand se touchent}** gibi düğümler yine çalışır. Para ya da bitiş çizgisi için kullanışlıdır.",
  "**{N:Traversable par dessous}**: karakter platformun içinden zıplar ve üstüne konar.",
  "**{N:Une échelle}**: **{N:Grimpe aux échelles}** ayarı açık olan bir karakter ona tırmanabilir. Merdiven için **{N:Décor (traversable)}** seçmek daha iyidir: katı bir nesne yolu kapatır.",
 ]),
 ('tip', "Nesne, çizimin çevresindeki boşlukta mı değiyor? [Temas alanını](guide:zone) ayarla."),

 ('h2', "Düşer", 'tombe'),
 ('p', "**{N:Tombe (gravité)}** ile nesne düşer, yuvarlanır, seker ve itilebilir: bir top, bir kasa, bir kaya."),
 ('img', 'comportement_3.jpg', "{N:Tombe (gravité)} biçimi: her şey {N:Physique} sütununda ayarlanır"),
 ('ul', [
  "**{N:Poids (densité)}**: sayı büyüdükçe nesneyi itmek zorlaşır. Daha hızlı düşmez.",
  "**{N:Rebond (0 à 1)}**: 0 = sekme yok. Top için `0.8` dene.",
  "**{N:Frottement (0 = glace)}**: 0 = buzdaki gibi kayar.",
  "**{N:Gravité (0 = flotte)}**: 1 = normal, 2 = daha güçlü, 0 = havada süzülür, eksi bir sayı = yükselir.",
  "**{N:Freinage}** ve **{N:Freinage de rotation}**: sayı büyüdükçe nesne daha çabuk yavaşlar ya da dönmeyi daha çabuk bırakır.",
  "**{N:Ne tourne pas}**: nesne dik kalır, devrilmez.",
  "**{N:Objet très rapide (balle)}**: çok hızlı fırlatılan bir nesne duvarlardan geçiyorsa işaretle.",
 ]),

 ('h2', "Platform karakteri", 'plateforme'),
 ('p', "**{N:Personnage de plateforme}** ile kahramanın yürür, zıplar ve tırmanır. Oyuncunun düğmeleri oyun sırasında ekranda kendiliğinden belirir."),
 ('img', 'comportement_4.jpg', "{N:Personnage de plateforme} biçimi ve zıplama ayarları"),
 ('ul', [
  "**{N:Commandes}**: **{N:Boutons}** (< ve > tuşları), **{N:Joystick}**, **{N:Pencher}** (cihazı eğerek) ya da **{N:Aucune}** (düğümlerin ilgilenir).",
  "**{N:Vitesse (m/s)}**: 4 = saniyede 4 metre ilerler.",
  "**{N:Hauteur de saut (m)}**: sayı büyüdükçe daha yükseğe zıplar.",
  "**{N:Sauts à la suite}**: 2 = çift zıplama.",
  "**{N:Grimpe aux échelles}**: **{N:Une échelle}** kutusunu işaretlediğin nesnelere tırmanır; joystick'i yukarı iterek ya da zıplama düğmesini basılı tutarak.",
  "**{N:L'image se retourne}**: resim gittiği yöne bakar. Onu sağa bakacak şekilde çiz.",
 ]),
 ('tip', "Kısa basış küçük, uzun basış büyük zıplatır."),
 ('att', "Zemin **{N:Solide (ne bouge pas)}** olarak ayarlanmalıdır. Yoksa karakter içinden geçip düşer."),

 ('h2', "Üstten görünen karakter", 'dessus'),
 ('p', "**{N:Personnage vu de dessus}** ile karakter her yöne gider ve düşmez: bir macera oyunu, bir labirent, bir uzay gemisi."),
 ('img', 'comportement_5.jpg', "{N:Personnage vu de dessus} biçimi: joystick zaten seçili"),
 ('ul', [
  "**{N:Commandes}**: **{N:Joystick}**, **{N:Pencher}** ya da **{N:Aucune}**.",
  "**{N:Directions}**: **{N:4 directions}** ile çapraz gitmeyi yasaklayabilir ya da yalnızca sağ-solu veya yukarı-aşağıyı bırakabilirsin.",
 ]),

 ('h2', "Devriye", 'patrouille'),
 ('p', "**{N:Patrouille}** ile nesne kendi kendine gidip gelir ve duvarda geri döner: bir düşman, bir bekçi."),
 ('img', 'comportement_6.jpg', "{N:Patrouille} biçimi ve {N:Poursuit le héros (m)} ayarı"),
 ('ul', [
  "**{N:Départ vers}**: ilk gittiği yön. Yukarı ya da aşağı giderse uçar.",
  "**{N:Distance (m)}**: onu koyduğun yerden ne kadar uzağa gittiği.",
  "**{N:Pause au bout (s)}**: geri dönmeden önce ne kadar beklediği.",
  "**{N:Demi-tour au bord du vide}**: platformundan düşmez.",
  "**{N:Poursuit le héros (m)}**: kahraman bu mesafeden daha yakınsa düşman peşinden koşar. 0 = hiçbir zaman.",
 ]),
 ('att', "Düşman yalnızca **{N:Personnage de plateforme}** olarak ayarlanmış nesneleri kovalar, o da **{N:Commandes}** ayarları **{N:Aucune}** değilse."),

 ('h2', "Hareketli platform", 'mobile'),
 ('p', "**{N:Plateforme mobile}** ile nesne gidip gelir ve üstündeki karakteri taşır. Asansör için **{N:Départ vers}** ayarını **{N:Haut}** yap."),
 ('img', 'comportement_7.jpg', "{N:Plateforme mobile} biçimi: hız, yön, mesafe ve bekleme"),
 ('p', "Duvarda durmaz: her zaman bütün mesafesini gider. Kahraman ona alttan çıkabilsin istiyorsan **{N:Traversable par dessous}** kutusunu işaretle."),

 ('h2', "Parmakla sürüklenen", 'glisse'),
 ('p', "**{N:Glissé au doigt}** ile oyuncu nesneyi tutar ve parmağıyla taşır. Bırakınca nesne düşer. Yapboz için **{N:Gravité (0 = flotte)}** ayarını 0 yap: bırakıldığı yerde kalır."),

 ('h2', "3D'de", '3d'),
 ('p', "Pencere aynıdır, ayarlar daha azdır. **{N:Personnage de plateforme}** orada **{N:Personnage (joystick, saut)}** adını alır, **{N:Personnage vu de dessus}** ise yoktur. 282 numaralı denemeden itibaren **{N:Voiture}** da var: [Araba yapmak](guide:voiture) yardımını oku."),

 ('h2', "3D'de bir eve girmek: katı şekil", 'forme'),
 ('p', "271. denemeden itibaren **{N:Forme solide}** ayarı (**{N:Physique}** sütunu) hangi şeklin diğer nesneleri durduracağını belirler. **{N:Décor (traversable)}** seçeneğinden **{N:Solide (ne bouge pas)}** seçeneğine geçirdiğiniz bir 3D model kendiliğinden **{N:Exacte}** alır. Eski bir projede bunu kendiniz seçin."),
 ('ul', [
  "**{N:Boîte}**: modelin çevresinde görünmez bir kutu. Basit ve hızlıdır, ama içine girilemez.",
  "**{N:Exacte}**: modelin boşluklarıyla birlikte gerçek şekli: kapıdan girilir, kemerin altından geçilir.",
  "**{N:Simplifiée}**: boşluksuz bir kılıf, daha hafif: kaya için uygundur.",
 ]),
 ('img', 'comportement_8.jpg', "Kapı açık: şövalye iki evin arasından geçiyor"),
 ('tip', "**{N:Exacte}** ile hareketli bir parça göründüğü yerde engeller: kapı kapalıysa durursunuz, açıksa geçersiniz. Kapı açılırken karakterinizi itiyorsa nesneyi 180° döndürün."),
 ('att', "**{N:Tombe (gravité)}** seçili bir nesnenin **{N:Exacte}** ile bile boşluğu olmaz: bilye, düşen bir kâsenin içinde kalmaz."),
 ('tip', "İpucu: aynı olan bütün nesnelere aynı ayarları vermek için pencerenin üstünde **{N:Appliquer aux pareils}** düğmesine dokunun (deneme sürümü 276). Bkz. [Izgarayla inşa etmek (3D)](guide:grille)."),

 ('h2', "Oyun sırasında değiştirmek", 'jeu'),
 ('p', "**{N:Changer le comportement}** düğümü, oyun sürerken bir nesneye başka bir hareket biçimi verir: düşmeye başlayan katı bir kasa, duran bir bekçi. Oyunu durdurunca her şey eski hâline döner."),

 ('h2', "Çalışmıyorsa", 'souci'),
 ('ul', [
  "**Nesne ekranın dışına düşüyor**: altında katı bir şey yok. Zemini **{N:Solide (ne bouge pas)}** yap.",
  "**Nesne zeminin içinden geçiyor**: nesnede ya da zeminde **{N:Capteur (détecte, sans choc)}** işaretli mi bak, işaretliyse kaldır.",
  "**Karakter hareket etmiyor**: **{N:Commandes}** ayarına bak, **{N:Aucune}** olabilir; hızın 0 olmadığını da kontrol et.",
  "**Düşman kimseyi kovalamıyor**: **{N:Poursuit le héros (m)}** 0'dır ya da kahraman **{N:Personnage de plateforme}** olarak ayarlanmamıştır.",
  "**Karakter merdivene tırmanmıyor**: iki kutu gerekir, karakterde **{N:Grimpe aux échelles}** ve merdivende **{N:Une échelle}**.",
 ]),

 ('h2', "Daha ileri gitmek için", 'plus'),
 ('p', "Kahramanının bacaklarını [Animasyon aracıyla](guide:animation) yürüt ya da hazır düşmanını on kez koymak için [bir prefab](guide:prefab) içinde sakla."),
]
