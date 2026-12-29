"""Guide « Créer une musique » (YopNext), en turc (mêmes blocs que fr.py)."""
TITRE = "Oyunun için müzik yap"
MENU = "Müzik"
SOUS_TITRE = "Kılavuz · ekran görüntüleriyle"
DESCRIPTION = "YopNext'te Müzik aracı, hiç nota bilgisi gerekmeden oyununun müziğini yapar: hazır blokları yerleştirirsin, 34 çalgı arasından seçersin ya da YopNext'in bir müzik uydurmasına izin verirsin."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext için, 243 numaralı deneme sürümünden itibaren. Ekran görüntüleri Fransızcadır."
PIED = "YopNext · Müzik aracı"
BLOCS = [
 ('h2', "Ne yapacağız?", 'but'),
 ('p', "**Müzik** aracı, oyununun müziğini **hiç nota bilgisi gerekmeden** yapar. Bir müzik, tuğlalar gibi yan yana konan hazır **bloklardan** oluşur (bir melodi, akorlar, bir bas çizgisi, bir ritim). Her satırı bir **çalgı** çalar."),
 ('tip', "Acelen mi var? **{N:Inventer...}** düğmesine dokun, bir hava seç, sonra **{N:Créer le son}**: müziğin üç dokunuşta hazır."),

 ('h2', "1. Aracı aç", 'ouvrir'),
 ('p', "Açık bir projede **{N:Outils}** düğmesine, sonra **{N:Musique...}** seçeneğine dokun."),
 ('img', 'menus/{langue}/outils.png', "{N:Outils} menüsü: {N:Musique...}, {N:Effets et sons} grubunda"),
 ('p', "**{N:Assets}** üzerinden de gidebilirsin: **{N:Musiques}** klasörü, **{N:Créer}** düğmesi. Daha önce yaptığın bir müziği değiştirmek için onu bu klasörde seç ve **{N:Modifier}** düğmesine dokun."),

 ('h2', "2. Aracın ekranı", 'ecran'),
 ('img', 'musique_2.jpg', "Bir müzik: solda çalgılar, sağda onların blokları, ölçü ölçü"),
 ('ul', [
  "**Solda** **{N:Instruments}** var: her çalgı için bir satır. **{N:Muet}** onu susturur, **{N:Seul}** diğerlerinin hepsini susturur, **yeşil kaydırıcı** sesinin yüksekliğini ayarlar.",
  "**Sağda** ızgara var: numaralı sütunlar **ölçülerdir** (geçen zaman). Renkli bir dikdörtgen bir **bloktur**.",
  "**Üstte**: müziğin **adı**, **{N:▶ Écouter}**, **{N:Vitesse}**, ölçü sayısı (**–** ve **+** düğmeleri) ve **{N:Boucle}** (müzik hiç ara vermeden baştan başlar).",
  "**↶** ve **↷** geri alır ya da yineler, istediğin kadar (259 numaralı deneme sürümünden itibaren).",
 ]),
 ('tip', "Izgarada **iki parmakla** gezinir ve yakınlaştırırsın. Tek parmağını çalgı sütununda kaydırırsan sütun kayar."),

 ('h2', "3. Bırak YopNext uydursun", 'inventer'),
 ('ol', [
  "**{N:Inventer...}** düğmesine dokun.",
  "Bir hava seç: **{N:Joyeux}**, **{N:Calme}**, **{N:Mystère}**, **{N:Donjon}**, **{N:Pirate}**…",
  "Müzik hemen çalar. Başka bir fikir için **aynı havaya yeniden** dokun.",
  "Beğendiğinde **{N:Garder celle-ci}** düğmesine dokun.",
 ]),
 ('img', 'musique_3.jpg', "{N:Inventer une musique}: tek bir hava, YopNext blokları ve çalgıları kendi seçer"),
 ('p', "Hiçbir şey kaybolmaz: **↶** önceki müziğini geri getirir."),

 ('h2', "4. Bir blok yerleştir", 'bloc'),
 ('ol', [
  "Izgarada, bir çalgının satırındaki **boş bir kutuya** dokun.",
  "Grubu seç: **{N:Mélodies}**, **{N:Accords}** ya da **{N:Lignes de basse}** (davul için: **{N:Rythmes}**).",
  "Küçük **▶** düğmesi bloğu çalar. Yerleştirmek için adına dokun.",
 ]),
 ('img', 'musique_4.jpg', "{N:Poser un bloc}: dinlemek için ▶, yerleştirmek için ad; havalar listeyi süzer"),
 ('p', "Yerleştirilmiş bir bloğu ayarlamak için ona dokun: **{N:Modifier les notes}**, **{N:Répéter à la suite}** ya da onu kaldır. **Taşımak** için parmağınla sürükle."),
 ('img', 'musique_9.jpg', "Seçilen blok (beyaz çerçeve): ayarları altta görünür"),
 ('tip', "Hoş bir müzikte çoğu zaman dört satır olur: bir melodi, akorlar, bir bas çizgisi ve bir ritim, hepsi **aynı havada**."),

 ('h2', "5. Çalgıyı değiştir", 'instrument'),
 ('ol', [
  "Solda **bir çalgının adına** dokun.",
  "Dinlemek için **▶** düğmesine, sonra onu almak için adına dokun.",
 ]),
 ('img', 'musique_5.jpg', "{N:Changer d'instrument}: gruplara ayrılmış 34 çalgı"),
 ('p', "Yedi çalgı **her zaman hazırdır** ({N:Synthé}, {N:Nappe}, {N:Basse synthé}, {N:Boîte à rythmes}…). **27 gerçek çalgı** (piyano, gitarlar, keman, flütler, davul…) küçük bir modülün içindedir: internet varken yalnızca bir kez **{N:Télécharger}** düğmesine dokun."),
 ('p', "Bir satır daha eklemek için: sütunun en altındaki **{N:+ Instrument}**. Bir satırı kaldırmak için: adına dokun, sonra **{N:Enlever cette piste}**."),

 ('h2', "6. Kendi notalarını çiz", 'notes'),
 ('p', "{N:Poser un bloc} penceresinde **{N:Dessiner mes notes}** düğmesine dokun (ya da yerleştirilmiş bir blokta **{N:Modifier les notes}**)."),
 ('img', 'musique_6.jpg', "Bir bloğun notaları: çubuk ne kadar yukarıdaysa nota o kadar ince; ne kadar uzunsa o kadar uzun sürer"),
 ('ul', [
  "Bir nota koymak için bir kutuya **dokun**. Uzatmak için **sağa doğru sürükle**. Kaldırmak için **ona yeniden dokun**.",
  "**{N:Faciles}** yalnızca birlikte her zaman güzel duyulan notaları bırakır: başlamak için en iyisi. **{N:Blanches}** piyanonun beyaz tuşlarını gösterir, **{N:Toutes (musique)|Toutes}** hepsini gösterir.",
  "**{N:Une idée ?}** senin için kısa bir melodi yazar.",
  "**{N:Défiler}**: parmağın çizmek yerine ızgarayı kaydırır. Yeniden çizmek için ona bir daha dokun.",
  "**{N:Vider}** bloğun bütün notalarını siler.",
 ]),
 ('att', "Müzikte birkaç kez yerleştirilmiş bir blok, notalarını değiştirdiğinde **her yerde** değişir. O zaman YopNext sana **{N:Seulement celui-ci}** seçeneğini sunar."),

 ('h2', "7. Sesi oluştur ve oyunda dinle", 'son'),
 ('ol', [
  "**{N:Créer le son}** düğmesine dokun: müziğin adını, süresini ve boyutunu gösteren bir pencere açılır.",
  "İstersen **adı** değiştir, sonra **{N:Valider}** düğmesine dokun. YopNext o zaman dosyayı yazar: birkaç saniye sürer.",
  "**{N:Musique de cette scène}** düğmesine dokun: açık olan sahne bu müziği çalacak.",
 ]),
 ('img', 'musique_10.jpg', "{N:Créer le son} penceresi: ad, sonra {N:Valider} veya {N:Annuler}"),
 ('img', 'musique_7.jpg', "Müzik hazır: {N:Assets} içinde, {N:Musiques} klasöründe duruyor"),
 ('p', "Düğümlerle bu **{N:Jouer une musique}** olur: örneğin **{N:Au démarrage}** → **{N:Jouer une musique}**."),
 ('tip', "Dışa aktarılan oyun yalnızca sesi taşır: çalgılara da araca da ihtiyacı yoktur."),

 ('h2', "8. Yeni bir müzik ya da birini yeniden aç", 'nouvelle'),
 ('img', 'musique_8.jpg', "{N:Nouvelle (musique)|Nouvelle} sonrasında yepyeni bir müzik"),
 ('ul', [
  "**{N:Nouvelle (musique)|Nouvelle}** boş bir müzikle yeniden başlar. Önceki müzik ↶ ile geri gelir.",
  "**{N:Ouvrir...}** projendeki müzikleri ve on **hazır** müziği gösterir: önce dinlersin, sonra değiştirirsin.",
 ]),
 ('p', "Yop2D ya da Yop2D Next ile yapılmış müzikler (`.musique.json` dosyaları) de **{N:Ouvrir...}** ile açılır."),
]
