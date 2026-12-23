"""Guide « Retoucher une image » (YopD), en turc (mêmes blocs que fr.py)."""
TITRE = "YopD'de bir resme rötuş yapmak"
MENU = "Rötuş"
SOUS_TITRE = "Kılavuz · ekran görüntüleriyle"
DESCRIPTION = "YopD'de Rötuş aracı bir resmin küçük kusurlarını motordan çıkmadan düzeltir: fazla bir çizgiyi silmek, arka planı saydam yapmak, bir ayrıntıyı yeniden boyamak, kırpmak, çevirmek, aydınlatmak."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopD için, 253 numaralı deneme sürümünden itibaren. Ekran görüntüleri Fransızcadır."
PIED = "YopD · Rötuş aracı"
BLOCS = [
 ('h2', "Ne işe yarar?", 'but'),
 ('p', "İçe aktarılan bir resimde çoğu zaman **küçük bir kusur** olur: fazla bir çizgi, dekoru kapatan beyaz bir arka plan, karakterin çevresinde boşluk, fazla koyu renkler. **{N:Retouche}** aracı bunu **YopD'nin içinde**, parmağınla düzeltir; çizim programı gerekmez."),
 ('img', 'retouche_1.jpg', "{N:Retouche} aracı: solda resim, üzerinde 7 araçlı çubuk, sağda ayarlar"),
 ('tip', "Resmin arkasındaki gri damalı desen resme ait değildir: **saydam** olan yerleri gösterir. Oyunda o yerlerde dekor görünür."),

 ('h2', "1. Bir resim aç", 'ouvrir'),
 ('p', "Üç yol var, sana uygun olanı seç:"),
 ('ul', [
  "**Sahneden**: resimlerinden birini gösteren bir nesneye dokun, sonra nesnenin ayar penceresinde adının altındaki **fırça simgesine** dokun.",
  "**{N:Assets} bölümünden**: **{N:Images}** klasörünü aç, bir resme dokun, sonra **{N:Modifier}** düğmesine dokun.",
  "**{N:Outils} menüsünden**: **{N:Retouche...}** seçeneğine dokun. Hiçbir resim nesnesi seçili değilse küçük resimler görünür: rötuş yapmak istediğin resme dokun.",
 ]),
 ('p', "Aracı kapatmadan başka bir resme geçmek için sağ üstteki **{N:Image...}** düğmesine dokun."),
 ('att', "**Projendeki** resimlere (içe aktardıklarına) rötuş yaparsın. Çok büyük bir resim, kenar başına 2048 piksele küçültülür."),

 ('h2', "2. Gezin ve yakınlaştır", 'zoom'),
 ('ul', [
  "**İki parmağını** aç ya da kapat: hangi araç seçili olursa olsun yakınlaştırır ve uzaklaştırır.",
  "**{N:Main}** aracı: tek parmak resmi kaydırır, hiçbir şey çizilmez. Güvenle bakmak için kullanışlıdır.",
  "Çerçeveli düğme (iki okun sağında): **resmin tamamını** yeniden görürsün.",
 ]),
 ('img', 'retouche_3.jpg', "Çok yakından resmin her pikseli görünür: bir kenarı temizlemek için ideal"),
 ('tip', "Araç çubuğu seni rahatsız mı ediyor? Soldaki **üç çizgili tutamağından** tut ve başka bir yere bırak."),

 ('h2', "3. Yedi araç", 'outils'),
 ('ul', [
  "**{N:Main}**: resmi kaydırır.",
  "**{N:Pinceau}**: seçilen renkle boyar.",
  "**{N:Gomme}**: siler. Silinen yer saydam olur.",
  "**{N:Pipette}**: **rengini almak** için resme dokun; önceki araç kendiliğinden geri gelir.",
  "**{N:Pot}**: bir alana dokun, o alan renkle dolar.",
  "**{N:Fond}**: arka plana dokun, **saydam** olur. Beyaz bir arka planı kaldırmak için gereken araç budur.",
  "**{N:Sélection}**: parmağını sürükleyerek bir çerçeve çiz, sonra **{N:Rogner}** (yalnızca çerçeveyi tut), **{N:Effacer}** ya da **{N:Remplir}**. **{N:Tout}** resmin tamamını seçer.",
 ]),
 ('p', "Üstteki düğmelerin altında, sağda, **{N:Outil}** sayfası yalnızca seçilen araç için gerekli ayarları gösterir:"),
 ('ul', [
  "**{N:Couleur}**: 16 hazır renk ya da `#F5D94A` gibi bir kod. Rötuş için en kolayı **{N:Pipette}**: kusurun hemen yanındaki rengi alır.",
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

 ('h2', "5. Korkmadan hata yap", 'annuler'),
 ('p', "**Sol ok** son işlemi geri alır, **sağ ok** onu yeniden yapar. En çok 30 işlem geriye gidebilirsin."),
 ('tip', "**{N:Enregistrer}** düğmesine dokunmadığın sürece asıl resmin değişmez."),

 ('h2', "6. Kaydet ya da bir kopya yap", 'enregistrer'),
 ('ul', [
  "**{N:Enregistrer}** resmi **değiştirir**. Oyununda bu resmi gösteren bütün nesneler hemen değişir.",
  "**{N:Copie}** yanına **yeni bir resim** yazar (adı “kopya” ile biter) ve eskisine dokunmaz. Bir çeşitleme için kullanışlıdır: aynı karakter, başka bir tişörtle.",
 ]),
 ('p', "Resim adının yanındaki küçük yıldız (*) henüz kaydedilmemiş değişiklikler olduğunu gösterir. O anda kapatırsan çarpıya ikinci kez dokunman istenir."),
 ('att', "Araç kapandıktan sonra **{N:Enregistrer}** geri alınamaz. Emin değilsen önce bir **{N:Copie}** yap."),

 ('h2', "Sık yapılan üç rötuş", 'exemples'),
 ('ol', [
  "**Beyaz bir arka planı kaldırmak**: **{N:Fond}** aracı, beyaza dokun. Açık renkli bir kenar kalırsa **{N:Tolérance}** değerini biraz yükselt ve yeniden dene ya da yakınlaştırıp **{N:Gomme}** ile bitir.",
  "**Fazla bir çizgiyi silmek**: iki parmağınla yakınlaştır, yanındaki renge **{N:Pipette}** ile dokun, sonra küçük boyutta **{N:Pinceau}** kullan. Bir kenardaysa bunun yerine **{N:Gomme}** kullan.",
  "**Resminde fazla küçük kalan bir karakter**: **{N:Image}** sayfası, **{N:Rogner le vide}**, sonra **{N:Enregistrer}**.",
 ]),

 ('h2', "Daha ileri gitmek için", 'plus'),
 ('p', "Resmin temiz mi? Ona [Animasyon aracıyla](guide:animation) hayat ver ya da bir yüzü [hareketli portreye](guide:portrait) dönüştür."),
]
