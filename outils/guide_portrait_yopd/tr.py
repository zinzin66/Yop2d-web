"""Guide « Portrait animé » (YopNext), turc (mêmes blocs que fr.py). Traduit par Claude, pas relu."""
TITRE = "Canlı portre: göz kırpan ve konuşan bir resim"
MENU = "Canlı portre"
SOUS_TITRE = "Kılavuz · video ve ekran görüntüleriyle"
DESCRIPTION = "YopNext'te, önden görünen bir karakterin tek bir resmi canlı bir portreye dönüşür: göz kırpar, nefes alır, başını eğer ve konuşur. Başı, gözleri ve ağzı parmağınızla çevrelersiniz."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext için, 210 numaralı deneme sürümünden itibaren. Video ve ekran görüntüleri 211 numaralı deneme sürümünden alınmıştır ve Fransızcadır."
PIED = "YopNext · canlı portre"
BLOCS = [
 ('h2', "Ne yapacağız?", 'but'),
 ('p', "YopNext, bir karakterin **tek bir resminden** canlı bir portre yapar: **göz kırpar**, **nefes alır**, **başını eğer** ve **konuşur** (ağzı açılıp kapanır). Siz YopNext'e yalnızca başın, gözlerin, ağzın ve boynun nerede olduğunu gösterirsiniz."),
 ('video', 'k1eGkgPxdeE', "Video: baştan sona bir canlı portre yapmak"),
 ('tip', "Karakterin **önden göründüğü**, gözlerinin iyice açık olduğu bir resim seçin. Arka plan saydamsa sonuç daha temiz olur."),

 ('h2', "1. Karakterin resmini içe aktarın", 'image'),
 ('ol', [
  "**{N:Assets}** penceresini, sonra **{N:Images}** klasörünü açın.",
  "**{N:Importer...}** düğmesine dokunun ve tabletinizdeki resmi seçin.",
 ]),
 ('img', 'portrait_1.jpg', "{N:Images} klasöründeki “femme1” (kadın1) resmi"),

 ('h2', "2. Canlı portre aracını açın", 'ouvrir'),
 ('ol', [
  "Yine {N:Assets} penceresinde, **{N:Portraits}** klasörüne kadar aşağı inin.",
  "**{N:Créer}** düğmesine dokunun.",
 ]),
 ('img', 'portrait_2.jpg', "Henüz boş olan {N:Portraits} klasörü ve {N:Créer} düğmesi"),
 ('p', "Aracı **{N:Outils}** → **{N:Portrait animé...}** yoluyla da açabilirsiniz. Daha önce yaptığınız bir portreyi değiştirmek için onu {N:Portraits} klasöründe seçin, sonra **{N:Modifier}** düğmesine dokunun."),

 ('h2', "3. Resmi seçin ve bir ad verin", 'choisir'),
 ('ol', [
  "**{N:Image...}** düğmesine dokunun: projedeki resimler küçük resim olarak görünür. Kendi resminize dokunun.",
  "**{N:Nom}** alanına bir ad yazın (burada “Portrait”, yani portre).",
 ]),
 ('img', 'portrait_3.jpg', "{N:Portrait animé} aracı: solda düğmeler, üstte 5 parça, altta araç çubuğu"),
 ('p', "Üstte beş sekme vardır: **{N:Tête}**, **{N:Œil gauche}**, **{N:Œil droit}**, **{N:Bouche}** ve **{N:Cou}**. Bir parça bitince yanında ✓ işareti belirir."),

 ('h2', "4. Başı, gözleri ve ağzı çevreleyin", 'entourer'),
 ('p', "**{N:Tête}** sekmesiyle başlayın. Alttaki araç çubuğu, çevre çizgisini çizmeye yarar:"),
 ('ul', [
  "**{N:Points (outil)|Points}**: nokta koymak için resme dokunun. Ayarlamak için noktayı sürükleyin. Yeni nokta eklemek için (bir kenarın ortasındaki) **küçük daireyi** sürükleyin.",
  "**{N:Entourer}**: parçanın çevresini parmağınızla, tek hamlede dolaşın.",
  "**{N:Main}**: hiçbir şey çizmeden resmi kaydırın.",
  "**{N:Bouger}**: bir parçanın tamamını birden kaydırın (örneğin yanlış yerdeki bir gözü).",
  "**{N:Enlever}**: parmağınızı kaydırmadan bir noktaya dokunun, nokta beyaz olur; {N:Enlever} onu siler.",
  "**↶** ve **↷** geri alır ya da yineler, istediğin kadar (259 numaralı deneme sürümünden itibaren). **{N:Tout voir}**: resmin tamamını gösterir.",
 ]),
 ('tip', "**Yakınlaştırmak** için, hangi araç seçili olursa olsun, resmin üzerinde iki parmağınızı açın. Yakınlaştırırken hiçbir şey çizilmez."),
 ('img', 'portrait_4.jpg', "Sol gözün noktalardan oluşan çevresi: beyaz nokta seçili, {N:Enlever} hazır"),
 ('p', "Baş çevrelenince YopNext gözleri ve ağzı ilk seferinde **kendiliğinden** yerleştirir (**{N:Trouver pour moi}** düğmesi de aynı işi yapar). Her sekmeye bakın ve yanlış yerde olanı düzeltin. Doğrudan bir göze ya da ağza geçmek için resimde ona dokunun."),
 ('att', "Başı saçlarıyla birlikte, **geniş** çevreleyin: çizginin dışında kalan bir tutam saç, baş eğilirken yerinde durur."),
 ('img', 'portrait_5.jpg', "Bütün parçalar tamam: her sekmede ✓ işareti var"),
 ('p', "Son sekme **{N:Cou}**: çenenin altında sarı bir nokta durur. Baş bu noktanın çevresinde eğilir. Gerekirse noktayı sürükleyin."),

 ('h2', "5. Deneyin, kaydedin, sahneye koyun", 'finir'),
 ('ul', [
  "**{N:Essayer}**: portre canlanır (göz kırpma, nefes alma, baş eğme). **{N:Retoucher}** çevre çizgisine geri döner.",
  "**{N:Parler}**: ağzı kontrol etmeniz için ağız açılıp kapanır.",
  "**{N:Enregistrer}**: portre, {N:Assets} penceresinin {N:Portraits} klasörüne kaydedilir.",
  "**{N:Poser dans la scène}**: sahnede, hareketi hazır bir **{N:Portrait}** nesnesi belirir.",
 ]),
 ('tip', "Portre, resmiyle birlikte tek bir dosyadır: dışa aktardığınız oyuna kendiliğinden eklenir."),

 ('h2', "6. Düğümlerle konuşturun", 'noeuds'),
 ('p', "Siz hiçbir şey yapmadan portre göz kırpar, nefes alır ve ara sıra başını eğer. Daha fazlası için iki düğüm vardır:"),
 ('ul', [
  "**{N:Faire parler (portrait)}**: ağız, seçilen saniye boyunca oynar (0 = konuşmayı bırakır).",
  "**{N:Pencher la tête (portrait)}**: {N:À gauche}, {N:À droite}, {N:Tout droit} ya da {N:Toute seule}.",
 ]),
 ('p', "Örneğin: bir metin görünürken 3 saniyeliğine **{N:Au démarrage}** → **{N:Faire parler (portrait)}**."),

 ('h2', "Daha fazlası", 'plus'),
 ('p', "Portreler hikâyeler için birebirdir: kartlardan oluşan bir hikâye kurmak için [Novel modu](guide:novel) kılavuzunu okuyun."),
]
