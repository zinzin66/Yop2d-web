"""Guide "Create your own particle effects" for YopNext, in Turkish (same blocks as en.py). Translated by Claude, NOT PROOFREAD."""
TITRE = "Kendi parçacık efektlerini yap"
MENU = "Parçacık efektleri"
SOUS_TITRE = "Kılavuz · ateş, kar, kıvılcım, sihir… 2D ve 3D olarak"
DESCRIPTION = "YopNext'in Parçacıklar aracıyla hiçbir şey yazmadan kendi efektlerini yaparsın: bir hazır örnekle başla (ateş, duman, kar, patlama…), sonucu canlı izlerken kaydırıcılarla ayarla, sonra efekti sahneye koy ya da bir düğümle başlat. 2D ve 3D olarak."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext için, 247 numaralı deneme sürümünden itibaren (araç 235 numaralı deneme sürümünden beri, 3D ise 243 numaralı deneme sürümünden beri var). Ekran görüntüleri Fransızcadır."
PIED = "YopNext · kendi parçacık efektlerini yap"
BLOCS = [
 ('h2', "Parçacık nedir?", 'quoi'),
 ('p', "Parçacık efekti, **onlarca kez tekrarlanan küçük bir resimdir**: hareket eder, büyür, renk değiştirir, sonra kaybolur. Yukarı çıkan bir alev resmiyle ateş elde edersin. Aşağı düşen bir kar tanesiyle kar. Her yöne uçan bir yıldızla bir sihir parıltısı."),
 ('p', "YopNext'te efektlerini ayrı bir araçta, **hiçbir şey yazmadan** yaparsın: kaydırıcıları oynatırsın ve sonucu hemen görürsün."),

 ('h2', "1. Aracı aç", 'ouvrir'),
 ('ol', [
  "Bir proje aç, sonra üst çubuktaki **{N:Outils}** düğmesine dokun.",
  "**{N:Particules...}** satırına dokun: **{N:Particules}** penceresi açılır.",
 ]),
 ('img', 'particules_1.jpg', "{N:Particules} penceresi: solda hazır örnekler, ortada önizleme, sağda ayarlar"),
 ('ul', [
  "**Solda**, **{N:Modèles}** listesi ve altında **{N:Mes effets}** listesi (daha önce kaydettiklerin).",
  "**Ortada**, **{N:Aperçu en direct}** bölümü: efektin gözünün önünde canlanır.",
  "**Sağda**, iki sayfaya ayrılmış ayarlar: **{N:Mouvement}** ve **{N:Apparence}**.",
 ]),
 ('tip', "Dik tutulan bir telefonda aynı bölümler alt alta dizilir: üstte önizleme, altında hazır örnekler ve ayarlar."),

 ('h2', "2. Bir hazır örnekle başla", 'modeles'),
 ('p', "**12 hazır örnek** var. Her düğme kendi efektini **küçük ve hareketli olarak** gösterir: dokunmadan önce ne seçtiğini görürsün."),
 ('ul', [
  "**Süren** efektler: {N:Feu}, {N:Fumée}, {N:Étincelles}, {N:Magie}, {N:Neige}, {N:Bulles}, {N:Pluie}, {N:Cœurs}.",
  "**Tek seferlik** efektler: {N:Explosion}, {N:Confettis}, {N:Poussière}, {N:Étoiles}.",
 ]),
 ('p', "Bir hazır örneğe dokun: önizleme onu hemen gösterir. Olduğu gibi bırakabilir ya da baştan sona değiştirebilirsin."),

 ('h2', "3. Hareketi ayarla", 'mouvement'),
 ('p', "**{N:Mouvement}** sayfasında her satırda bir kaydırıcı ve ince ayar için iki düğme, **–** ve **+**, bulunur:"),
 ('ul', [
  "**{N:Quantité}**: az ya da çok parçacık.",
  "**{N:Vitesse}**: yavaşça ya da çok hızlı çıkarlar.",
  "**{N:Direction}**: yukarı, aşağı, sola, sağa…",
  "**{N:Étalement}**: dar bir fışkırma, bir yelpaze ya da her yön (360°).",
  "**{N:Durée de vie}**: bir parçacığın ne kadar süre göründüğü.",
  "**{N:Poids}**: parçacıklar aşağı düşer (kıvılcım gibi) ya da yükselir (duman gibi).",
  "**{N:Zone de départ}**: hepsi aynı noktada doğar ya da geniş bir alanda (örneğin bütün ekrana yağan yağmur için).",
 ]),
 ('tip', "Önizlemenin altında: **{N:Sans arrêt}** düğmesi süren bir efekti gösterir, **{N:Une salve}** tek bir atışı gösterir, **{N:Rejouer}** baştan oynatır, **{N:Fond}** ise açık ya da koyu bir efekti iyi görebilmen için arka planı değiştirir."),

 ('h2', "4. Görünümü ayarla", 'apparence'),
 ('img', 'particules_2.jpg', "{N:Apparence} sayfası: resim, boyutlar, opaklık, renkler"),
 ('ul', [
  "**{N:Choisir une image...}**: tekrarlanan resim (sonraki adıma bak).",
  "**{N:Taille au départ}** ve **{N:Taille à la fin}**: alev büyük doğar ve küçülerek biter; duman tam tersini yapar.",
  "**{N:Opacité}**: iyice görünen ya da neredeyse saydam parçacıklar.",
  "**{N:Couleur au départ}** ve **{N:Couleur à la fin}**: her parçacık ömrü boyunca birinden ötekine geçer (ateş için önce sarı, sonra kırmızı).",
  "**{N:Lumineux}**: parçacıklar üst üste binip parlar, ateş ve sihir için birebir. Duman ya da toz için kapat.",
  "**{N:Tourne}**: her parçacık kendi etrafında döner.",
  "**{N:Couleurs au hasard}**: her parçacık farklı bir renk alır, konfeti gibi.",
 ]),

 ('h2', "5. Parçacığın resmini seç", 'image'),
 ('p', "**{N:Choisir une image...}** düğmesine dokun. En üstteki menü, gösterilen resimlerin nereden geldiğini söyler:"),
 ('ul', [
  "**{N:Images fournies avec YopNext (libres de droits)}**: birkaç basit şekil ve YopNext'in içinde hazır gelen 34 resim.",
  "**Yüklü bir modülün teması**: örneğin **Parçacıklar** modülü (50 resim: yapraklar, kar taneleri, damlalar, yıldızlar, ışık parıltıları, kalpler, notalar…), dört temaya ayrılmış.",
  "**{N:Plus d'images (Modules)...}**: daha fazlasını yüklemen için seni ana ekrandaki **{N:Modules}** sekmesine götürür. Önce efektini kaydet.",
 ]),
 ('img', 'particules_3.jpg', "Resim seçimi: burada, Parçacıklar modülünün “Işık” teması"),
 ('p', "En altta **{N:Mes images}** bölümü projendeki resimleri sunar, **{N:Importer...}** düğmesi de cihazından bir resim getirir."),
 ('tip', "En kullanışlısı beyaz resimlerdir: tam olarak senin seçtiğin rengi alırlar. Zaten renkli olan bir resim kendi renklerini korur ve bunlar efektin renkleriyle karışır."),
 ('p', "Seçilen resim **efektinin içine kopyalanır**: sonradan modülü ya da projedeki resmi silebilirsin, efekt çalışmaya devam eder."),

 ('h2', "6. Kaydet ve sahneye koy", 'enregistrer'),
 ('ol', [
  "Sol üstteki kutuya bir ad yaz (örneğin “Kamp ateşi”).",
  "**{N:Enregistrer}** düğmesine dokun: efekt **{N:Mes effets}** listesinde görünür.",
  "**{N:Poser dans la scène}** düğmesine dokun: sahneye efektini taşıyan bir **{N:Particules}** nesnesi eklenir. Onu istediğin yere taşı.",
 ]),
 ('p', "**{N:Nouveau}** düğmesi yepyeni bir efektle baştan başlatır; **{N:Supprimer}** düğmesi seçili efekti listeden kaldırır (yanlışlıkla silmemek için iki kez dokunmak gerekir)."),
 ('p', "Daha sonra, sahneye konmuş bir efekti değiştirmek için: sahnedeki nesneye dokun; Denetçi'de **{N:Effet}** satırı başka bir efekt seçmeni sağlar, **{N:Régler cet effet...}** düğmesi de aracı o efektle yeniden açar. **{N:Enregistrer}** düğmesine dokunduktan sonra sahnedeki nesne yeni ayarları alır."),

 ('h2', "7. Bir efekti düğümlerle başlat", 'noeuds'),
 ('p', "Sahneye konan bir nesne efektini sürekli oynatır. **Belirli bir anda** olan bir efekt için iki düğüm kullan. Efektlerin bu düğümlerin listesinde, YopNext'in kendi efektlerinin yanında yer alır."),
 ('ul', [
  "**{N:Particules}**: bir nesnenin üzerinde süren bir efekti açar (tutuşan bir meşale, bir roket motoru).",
  "**{N:Salve de particules}**: nesnenin olduğu yerde tek bir atış başlatır (bir patlama, bir para toplandığında çıkan yıldızlar).",
 ]),
 ('p', "Örnek: kahraman bir para topladığında yıldızlar."),
 ('ol', [
  "Araçta {N:Étoiles} adlı hazır örneği seç, ayarla, bir ad ver ve **{N:Enregistrer}** düğmesine dokun.",
  "Paranın düğümlerini aç.",
  "Kahraman paraya dokunduğunda çalışan olaydan sonra **{N:Salve de particules}** düğümünü ekle.",
  "Düğümün ayarlarında listeden kendi efektini seç.",
 ]),
 ('tip', "Tek seferlik bir efekt ({N:Explosion}, {N:Confettis}, {N:Poussière}, {N:Étoiles}) **{N:Salve de particules}** düğümüyle kullanılır. Süren bir efekt ({N:Feu}, {N:Neige}, {N:Pluie}…) ise nesneyle ya da **{N:Particules}** düğümüyle kullanılır."),

 ('h2', "8. Peki ya 3D?", 'trois-d'),
 ('p', "**Aynı araç.** Sahnen 3D olduğunda önizleme de 3D olur: **efektin etrafında dönmek** için parmağını üzerinde sürükle."),
 ('img', 'particules_4.jpg', "Aynı araç bir 3D sahnede: parmağınla efektin etrafında dönersin"),
 ('p', "**{N:Mouvement}** sayfasına iki ayar daha eklenir:"),
 ('ul', [
  "**{N:Avant / arrière}**: parçacıklar artık yalnızca yanlara ve yukarı değil, öne ya da arkaya doğru da gider.",
  "Başlangıç alanının şekli: **{N:Zone de départ : un disque au sol}** (bir araziye yağan yağmur ya da kar için) ya da **{N:Zone de départ : une boule}** (bir patlama için).",
 ]),
 ('p', "Kaydedilen bir efekt **iki dünyada da** çalışır: onu hem 2D bir sahneye hem de 3D bir sahneye koyabilirsin."),

 ('h2', "Birkaç ipucu", 'conseils'),
 ('ul', [
  "**Hafif tut.** Küçük bir telefonda aynı anda çok fazla parçacık oyunu yavaşlatır. Önce **{N:Quantité}** ayarını, sonra **{N:Durée de vie}** ayarını azalt: çoğu zaman fark görülmez bile.",
  "**İyi bir ateş**: {N:Lumineux} açık, başta sarı, sonda kırmızı, başta büyük, sonda küçük.",
  "**İyi bir duman**: {N:Lumineux} kapalı, gri, başta küçük, sonda büyük, düşük opaklık.",
  "**Yağmur ve kar**: geniş bir {N:Zone de départ}, aşağı doğru yön; efekti de ekranın üstüne yerleştir.",
  "**↶** ve **↷** geri alır ya da yineler, istediğin kadar (259 numaralı deneme sürümünden itibaren).",
 ]),

 ('h2', "Daha ileri gitmek için", 'plus'),
 ('p', "Efektlerin bir hikâyeyi de süsleyebilir: [Novel modu](guide:novel) kılavuzunu oku. Bir karakteri canlandırmak için de [Canlı portre](guide:portrait) kılavuzuna bak."),
]
