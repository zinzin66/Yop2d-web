"""Guide « Retoucher une image » (YopNext), en turc (mêmes blocs que fr.py)."""
TITRE = "YopNext'te bir resme rötuş yapmak"
MENU = "Rötuş"
SOUS_TITRE = "Kılavuz · ekran görüntüleriyle"
DESCRIPTION = "YopNext'te Rötuş aracı bir resmin küçük kusurlarını motordan çıkmadan düzeltir: fazla bir çizgiyi silmek, arka planı saydam yapmak, bir ayrıntıyı yeniden boyamak, kırpmak, çevirmek, aydınlatmak. Burada kare kare piksel sanatı da çizebilirsin."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext için, 279 numaralı deneme sürümünden itibaren. Ekran görüntüleri Fransızcadır."
PIED = "YopNext · Rötuş aracı"
BLOCS = [
 ('h2', "Ne işe yarar?", 'but'),
 ('p', "İçe aktarılan bir resimde çoğu zaman **küçük bir kusur** olur: fazla bir çizgi, dekoru kapatan beyaz bir arka plan, karakterin çevresinde boşluk, fazla koyu renkler. **{N:Retouche}** aracı bunu **YopNext'in içinde**, parmağınla düzeltir; çizim programı gerekmez."),
 ('img', 'retouche_1.jpg', "{N:Retouche} aracı: solda resim, üzerinde 8 araçlı çubuk, sağda ayarlar"),
 ('tip', "Resmin arkasındaki gri damalı desen resme ait değildir: **saydam** olan yerleri gösterir. Oyunda o yerlerde dekor görünür."),

 ('h2', "1. Bir resim aç", 'ouvrir'),
 ('p', "Üç yol var, sana uygun olanı seç:"),
 ('ul', [
  "**Sahneden**: resimlerinden birini gösteren bir nesneye dokun, sonra nesnenin ayar penceresinde adının altındaki **fırça simgesine** dokun.",
  "**{N:Assets} bölümünden**: **{N:Images}** klasörünü aç, bir resme dokun, sonra **{N:Modifier}** düğmesine dokun.",
  "**{N:Outils} menüsünden**: **{N:Retouche...}** seçeneğine dokun. Hiçbir resim nesnesi seçili değilse küçük resimler görünür: rötuş yapmak istediğin resme dokun.",
 ]),
 ('p', "Aracı kapatmadan başka bir resme geçmek için sağ üstteki **klasör simgesine** dokun. Hemen yanındaki **artı işaretli sayfa** yeni bir çizim başlatır."),
 ('att', "**Projendeki** resimlere (içe aktardıklarına) rötuş yaparsın. Çok büyük bir resim, kenar başına 2048 piksele küçültülür."),

 ('h2', "2. Gezin ve yakınlaştır", 'zoom'),
 ('ul', [
  "**İki parmağını** aç ya da kapat: hangi araç seçili olursa olsun yakınlaştırır ve uzaklaştırır.",
  "**{N:Main}** aracı: tek parmak resmi kaydırır, hiçbir şey çizilmez. Güvenle bakmak için kullanışlıdır.",
  "Çerçeveli düğme (iki okun sağında): **resmin tamamını** yeniden görürsün.",
 ]),
 ('img', 'retouche_3.jpg', "Çok yakından resmin her pikseli görünür: bir kenarı temizlemek için ideal"),
 ('tip', "Araç çubuğu seni rahatsız mı ediyor? Soldaki **üç çizgili tutamağından** tut ve başka bir yere bırak."),

 ('h2', "3. Sekiz araç", 'outils'),
 ('ul', [
  "**{N:Main}**: resmi kaydırır.",
  "**{N:Pinceau}**: seçilen renkle boyar.",
  "**{N:Gomme}**: siler. Silinen yer saydam olur.",
  "**{N:Formes}**: bir **çizgi**, **dikdörtgen** ya da **daire** çizer. Pencerenin üstünden şekli seç, parmağınla çek, sonra bırak. **{N:Contour}**: yalnızca kenar. **{N:Plein}**: içi tamamen dolu.",
  "**{N:Pipette}**: **rengini almak** için resme dokun; önceki araç kendiliğinden geri gelir.",
  "**{N:Pot}**: bir alana dokun, o alan renkle dolar.",
  "**{N:Fond}**: arka plana dokun, **saydam** olur. Beyaz bir arka planı kaldırmak için gereken araç budur.",
  "**{N:Sélection}**: parmağını sürükleyerek bir çerçeve çiz, sonra **{N:Rogner}** (yalnızca çerçeveyi tut), **{N:Effacer}** ya da **{N:Remplir}**. **{N:Tout}** resmin tamamını seçer. **{N:Copier}** ya da **{N:Couper}**, sonra **{N:Coller}**: parçayı istediğin yere, hatta başka bir resme sürükle ve bırakmak için yanına dokun.",
 ]),
 ('img', 'retouche_7.jpg', "{N:Formes} aracı: çekerken şekil görünür, boyutu sağda yazar (burada 12 × 12)"),
 ('p', "Üstteki düğmelerin altında, sağda, **{N:Outil}** sayfası yalnızca seçilen araç için gerekli ayarları gösterir:"),
 ('ul', [
  "**{N:Couleur}**: renk penceresini açmak için düğmeye dokun, hazır bir renge dokun ya da `#F5D94A` gibi bir kod yaz. Rötuş için en kolayı **{N:Pipette}**: kusurun hemen yanındaki rengi alır.",
  "**{N:Taille}**: 1 pikselden (bir ayrıntı) 200 piksele (büyük bir alan) kadar. **−** ve **+** düğmeleri boyutu adım adım değiştirir.",
  "**{N:Opacité}**: 100'de çizgi her şeyi örter; daha düşükte altındakini gösterir.",
  "**{N:Bord net}** / **{N:Bord doux}**: değiştirmek için düğmeye dokun. Piksel sanatı için keskin, pürüzsüz bir çizim için yumuşak.",
  "**{N:Tolérance}** ({N:Pot} ve {N:Fond} için): 0'da yalnızca tam o renk alınır; daha yüksekte yakın renkler de alınır. Arka plan tek renk değilse bu değeri yükselt.",
  "**{N:Zone touchée}** / **{N:Toute l'image}**: yalnızca dokunduğun alanı ya da o renkteki bütün yerleri bir kerede doldurur.",
 ]),

 ('h2', "4. Resmin tamamını değiştir", 'image'),
 ('p', "Resmin bütününü etkileyen ayarlar için **{N:Image}** sayfasına (**{N:Outil}** sayfasının yanında) dokun:"),
 ('img', 'retouche_2.jpg', "{N:Image} sayfası"),
 ('ul', [
  "**{N:Miroir}**: resmi soldan sağa çevirir. **{N:Tête en bas}**: yukarıdan aşağıya çevirir.",
  "**{N:Tourner}**: çeyrek tur döndürür.",
  "**{N:Rogner le vide}**: çevredeki saydam boşluğu kaldırır. Böylece nesne çizimin gerçek boyutunu alır, temasları daha doğru olur.",
  "**{N:Clarté}**, **{N:Contraste}**, **{N:Saturation}**: bir kaydırıcıyı sürükle, sonuç hemen görünür. **{N:Valider}** sonucu tutar, **{N:Remettre}** eski hâline döndürür.",
 ]),

 ('p', "Yeniden boyamadan **bir rengi her yerde değiştirmek** için **{N:Remplacer une couleur...}** düğmesine dokun:"),
 ('img', 'retouche_8.jpg', "Kalbin kırmızısı beyaz olmak üzere: tek bir resimde ya da bütün animasyonda"),
 ('ol', [
  "**{N:Cette couleur}**: çizimde değiştirmek istediğin renge dokun.",
  "**{N:devient}**: bir renk kutusuna ya da çizimdeki başka bir renge dokun. Renk penceresini açmak için kutuya bir daha dokun.",
  "**{N:Cette image}** açık olan çizimi değiştirir. Animasyonda, yanındaki düğme **bütün resimleri** bir seferde değiştirir ve hemen kaydeder.",
 ]),
 ('tip', "Sonucu beğenmedin mi? Sola bakan oka bir kez dokunman yeter: bütün bir animasyonda bile her şey geri gelir."),

 ('h2', "5. Korkmadan hata yap", 'annuler'),
 ('p', "**Sol ok** son işlemi geri alır, **sağ ok** onu yeniden yapar. En çok 30 işlem geriye gidebilirsin."),
 ('tip', "**{N:Enregistrer}** düğmesine dokunmadığın sürece asıl resmin değişmez."),

 ('h2', "6. Kaydet ya da bir kopya yap", 'enregistrer'),
 ('ul', [
  "**{N:Enregistrer}** resmi **değiştirir**. Oyununda bu resmi gösteren bütün nesneler hemen değişir.",
  "**{N:Dupliquer}** yanına **yeni bir resim** yazar (adı “kopya” ile biter) ve eskisine dokunmaz. Bir çeşitleme için kullanışlıdır: aynı karakter, başka bir tişörtle.",
 ]),
 ('p', "Resim adının yanındaki küçük yıldız (*) henüz kaydedilmemiş değişiklikler olduğunu gösterir. O anda kapatırsan çarpıya ikinci kez dokunman istenir."),
 ('att', "Araç kapandıktan sonra **{N:Enregistrer}** geri alınamaz. Emin değilsen önce **{N:Dupliquer}** düğmesine dokun."),

 ('h2', "7. Piksel sanatı çizmek", 'pixel'),
 ('p', "Önce **{N:Outils}**, sonra **{N:Pixel art...}** düğmesine dokun. Aynı araçtır, **nokta nokta** çizmek için hazır ayarlanmıştır. Kenarı 16, 32 ya da 64 piksel olan bir **{N:Nouveau dessin}** ya da **{N:Nouvelle animation}** seç."),
 ('img', 'retouche_4.jpg', "{N:Pixel art...}: çizimin boyutunu seçmek ya da projeden bir resim açmak"),
 ('ul', [
  "**{N:Pixel art}**: bulanıklığı olmayan kare bir fırça. Küçük bir resimde (kenarı en çok 64 piksel) kendiliğinden açılır.",
  "**{N:Grille}**: çizimin her karesini görmek.",
  "**{N:Miroir}**: çizdiğin şey öbür tarafta da oluşur. **↔**: solda ve sağda. **↕**: üstte ve altta. **+**: ikisi birden.",
  "**{N:Pixels nets}**: oyunda büyütülen resim bulanıklaşmaz, kareleri keskin kalır. Yeni bir çizimde zaten açıktır.",
 ]),
 ('tip', "Küçük başla: madeni para ya da kalp için 16 × 16, karakter için 32 × 32."),
 ('att', "Yeni bir çizim ancak **{N:Enregistrer}** düğmesinden sonra projende yer alır. Onu **{N:Assets}** içinde, **{N:Images}** klasöründe bulursun."),

 ('h2', "8. Animasyon yapmak", 'animer'),
 ('p', "Solda **{N:Images}** paneli animasyonun karelerini yukarıdan aşağıya gösterir. Tek bir çizimin varsa açmak için kenardaki dile, sonra **+** düğmesine dokun ve iki ad ver: karakter ve animasyon. Adı “walk” ya da “jump” olan bir animasyon doğru anda kendiliğinden oynar."),
 ('img', 'retouche_5.jpg', "Solda {N:Images} paneli. Önceki kare çizimin arkasında saydam görünür"),
 ('ul', [
  "O kareyi çizmek için küçük resme dokun. Bıraktığın kare **kendiliğinden kaydedilir**.",
  "**+**: karenin bir kopyasını hemen arkasına ekler. Çizimi biraz değiştir ve tekrarla.",
  "Taşımak için küçük resmin üstünde **parmağını basılı tut**.",
  "**▶**: animasyonu izlemek. **İki kare**: sonrakini iyi yerleştirmek için önceki kareyi saydam görmek.",
  "**•••**: **{N:Copier}**, **{N:Coller}**, **{N:Image vide}**, **{N:Supprimer}**, **{N:Vitesse}** ve **{N:Poser dans la scène}**.",
 ]),

 ('h2', "9. Renk paleti kullanmak", 'palette'),
 ('p', "Güzel bir piksel sanatı çoğu zaman **az renk** kullanır. Renk kodunun yanındaki **palet simgesine** dokun."),
 ('img', 'retouche_6.jpg', "Küçük palet penceresi"),
 ('ul', [
  "**{N:Fichier...}**: `.hex`, `.gpl`, `.pal` ya da `.txt` palet içe aktarmak. [Lospec](https://lospec.com/palette-list) sitesinde çok sayıda var.",
  "**{N:Depuis l'image}**: çizimin renklerinden bir palet yapmak.",
  "**{N:+ Ma couleur}** ve **{N:Enlever}**: seçilen rengi eklemek ya da birini çıkarmak.",
  "**{N:Mettre l'image dans ces couleurs}**: her piksel paletteki en yakın rengi alır. Sol ok bunu geri alır.",
 ]),

 ('h2', "10. Katmanlara çizmek", 'calques'),
 ('p', "**Katman**, çiziminin üstüne konan saydam bir kağıttır. Gövdeyi bir kağıda, gözleri başka bir kağıda koy: gövdeyi bozmadan gözleri yeniden çizebilirsin. **{N:Image}** düğmesinin yanındaki **üst üste kağıtlar simgesine** dokun."),
 ('img', 'retouche_9.jpg', "Üç katman: gövde, gözler ve taç. Mavi olanın üzerine çizilir"),
 ('ul', [
  "**+**: üste boş bir kağıt ekler. Hemen üzerine çizersin. Bir resimde en çok 16 katman olur, resim çok büyükse daha az.",
  "Üzerine çizmek için **bir katmana dokun**. Adını değiştirmek için bir kez daha dokun.",
  "**Göz**: katmanı gizler ya da gösterir. Gizli bir katmana çizilemez.",
  "**Alttaki düğmeler**, soldan sağa: ekle, çoğalt, yukarı taşı, aşağı taşı, alttaki katmanla **birleştir**, sil.",
  "**{N:Opacité}**: bütün katmanı daha çok ya da daha az saydam yapar.",
 ]),
 ('p', "**{N:Image}** sayfasında **{N:Miroir}**, **{N:Tourner}**, **{N:Rogner le vide}** ve **{N:Remplacer une couleur...}** **bütün katmanları** değiştirir. **{N:Clarté}**, **{N:Contraste}** ve **{N:Saturation}** yalnızca seçili katmanı değiştirir."),
 ('tip', "Bir animasyonda her resmin kendi katmanları vardır. **{N:Images}** panelindeki **+**, resmi katmanlarıyla birlikte kopyalar: geriye yalnızca değişen şeyi oynatmak kalır."),
 ('p', "Oyunda **tek bir resim** görünür: gizlediklerin dışında, birleşmiş katmanlar. **{N:Enregistrer}** düğmesine dokun: katmanların ayrı saklanır, resmi yeniden açınca onları bulursun."),

 ('h2', "Sık yapılan üç rötuş", 'exemples'),
 ('ol', [
  "**Beyaz bir arka planı kaldırmak**: **{N:Fond}** aracı, beyaza dokun. Açık renkli bir kenar kalırsa **{N:Tolérance}** değerini biraz yükselt ve yeniden dene ya da yakınlaştırıp **{N:Gomme}** ile bitir.",
  "**Fazla bir çizgiyi silmek**: iki parmağınla yakınlaştır, yanındaki renge **{N:Pipette}** ile dokun, sonra küçük boyutta **{N:Pinceau}** kullan. Bir kenardaysa bunun yerine **{N:Gomme}** kullan.",
  "**Resminde fazla küçük kalan bir karakter**: **{N:Image}** sayfası, **{N:Rogner le vide}**, sonra **{N:Enregistrer}**.",
 ]),

 ('h2', "Daha ileri gitmek için", 'plus'),
 ('p', "Resmin temiz mi? Ona [Animasyon aracıyla](guide:animation) hayat ver ya da bir yüzü [hareketli portreye](guide:portrait) dönüştür."),
]
