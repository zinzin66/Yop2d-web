"""Guide "Create an animation" for YopNext, in Turkish (same blocks as en.py). Translated by Claude, NOT PROOFREAD."""
TITRE = "Bir animasyon yap"
MENU = "Animasyon"
SOUS_TITRE = "Kılavuz · çizgi film gibi resimler, resim sayfaları, hareket eden nesneler"
DESCRIPTION = "YopNext'in Animasyon aracıyla birkaç resimden ya da bir resim sayfasından bir karakteri yürütürsün, sahnedeki her nesneyi de parmağınla sürükleyerek hareket ettirirsin. Hiçbir şey yazmadan, gerçek sahnenin içinde önizlemeyle."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext için, 248 numaralı deneme sürümünden itibaren. Animasyon aracı 2D sahnelerde çalışır. Ekran görüntüleri Fransızcadır."
PIED = "YopNext · bir animasyon yap"
BLOCS = [
 ('h2', "İki tür animasyon", 'deux'),
 ('p', "Bir oyunu canlandırmak için iki farklı şeye ihtiyacın var. YopNext ikisini **tek bir araçta** toplar:"),
 ('ul', [
  "**{N:Avec plusieurs images}**: çizgi film gibi. Birbirine çok benzeyen çizimler hızla art arda gelir ve karakter yürüyor gibi görünür. **Olduğu yerde** yürür.",
  "**{N:Faire bouger un objet}**: nesne ilerler, döner, büyür ya da kaybolur. Belirli anlarda nerede olması gerektiğini sen gösterirsin, yolun gerisini YopNext yapar.",
 ]),
 ('p', "Üstelik **ikisini birleştirebilirsin**: ekranı baştan başa geçerken ayaklarını oynatarak yürüyen bir penguen (5. adıma bak)."),

 ('h2', "1. Aracı aç", 'ouvrir'),
 ('ol', [
  "Bir 2D proje aç, sonra üst çubuktaki **{N:Outils}** düğmesine dokun.",
  "**{N:Animation...}** satırına dokun: pencere açılır ve iki kart gösterir.",
 ]),
 ('img', 'animation_1.jpg', "Animasyon aracının iki kartı"),
 ('p', "Kartların altındaki **{N:Modifier une animation...}** düğmesi, daha önce yaptığın bir animasyonu yeniden açar."),
 ('tip', "Parça parça çizilmiş bir karakterin kollarını ve bacaklarını bükmek mi istiyorsun? Onun için başka bir araç var: **{N:Outils}**, sonra **{N:Pantin...}**. Konuşan bir yüz için de şunu oku: [Canlı portre](guide:portrait)."),

 ('h2', "2. Birkaç resimle animasyon", 'images'),
 ('p', "**{N:Avec plusieurs images}** kartına dokun, sonra şu adımları izle:"),
 ('ol', [
  "Animasyona bir ad ver (“walk”, “idle”, “jump”…), karaktere de bir ad ver.",
  "**{N:+ Images...}** düğmesine dokun ve çizimlerini seç. Adları sırayla gidiyorsa (walk_1, walk_2…) **{N:Toute la série}** düğmesi hepsini bir kerede alır. **{N:Importer...}** düğmesi cihazından resim getirir.",
  "Resimler altta yan yana dizilir. Seçmek için birine dokun; yerini değiştirmek için **{N:◀ Plus tôt}** ya da **{N:Plus tard ▶}** düğmesini kullan. **{N:Dupliquer}** ve **{N:Enlever}** düğmeleri de oradadır.",
  "**{N:Images par seconde}** ayarını yap: küçük sayı yavaş, büyük sayı hızlıdır. 8 ile 12 arasında yürüyüş güzel görünür.",
  "**{N:À la fin}** ayarında ne olacağını seç (hemen aşağıya bak).",
  "**{N:Enregistrer}** düğmesine dokun. Bu animasyonu oynatan yeni bir nesne istiyorsan ardından **{N:Poser dans la scène}** düğmesine dokun.",
 ]),
 ('img', 'animation_2.jpg', "Penguenin yürüyüşü: ortada önizleme, altta sırasıyla resimler"),
 ('tip', "Bazı adlar sihirlidir: adı “walk” ya da “jump” olan bir animasyon, karakter yürürken ya da zıplarken **kendiliğinden** oynar, hiç düğüm gerekmez."),
 ('p', "**{N:À la fin}** ayarında üç seçenek var:"),
 ('ul', [
  "**{N:En boucle}**: animasyon hiç bitmeden yeniden başlar (yürümek, nefes almak).",
  "**{N:S'arrêter}**: son resimde kalır (düşmek, bir sandık açmak).",
  "**{N:Aller-retour}**: geriye doğru oynar, sonra yine ileri (rüzgârda sallanan ot).",
 ]),

 ('h2', "3. Bir resim sayfasını kes", 'planche'),
 ('p', "İnternette bir karakterin bütün çizimleri çoğu zaman **tek bir büyük resimde** durur: buna resim sayfası denir. YopNext onu senin için keser."),
 ('ol', [
  "2. adımdaki ekranda **{N:Découper une planche...}** düğmesine dokun, sonra resmi seç.",
  "YopNext **{N:Colonnes}** ve **{N:Lignes}** sayılarını kendisi bulur. Çizgiler yanlış yere düşerse **–** ve **+** ile düzelt. **{N:Trouver pour moi}** düğmesi yeniden arar.",
  "Başta yalnızca ilk satır alınır, çünkü çoğu zaman her satırda bir animasyon vardır. Başka bir satıra dokun ya da bütün sayfayı almak için **{N:Toutes}** düğmesine dokun.",
  "Bir kareyi almak ya da çıkarmak için ona dokun. Boş kareler zaten çıkarılmıştır.",
  "Önizlemeye bak, sonra **{N:Créer l'animation}** düğmesine dokun.",
 ]),
 ('img', 'animation_3.jpg', "6 sütunlu ve 2 satırlı, kendiliğinden kesilmiş bir sayfa. İlk satır alındı"),
 ('att', "Resim sayfasının arka planı **saydam** olmalı. Arka plan beyaz ya da renkliyse YopNext kareleri yine bulur, ama arka plan karakterin çevresinde görünmeye devam eder."),

 ('h2', "4. Bir nesneyi hareket ettir", 'bouger'),
 ('p', "Sahnede hareket edecek nesneye dokun, sonra sırayla **{N:Outils}**, **{N:Animation...}** ve **{N:Faire bouger un objet}** kartına dokun. Nesneyi sonradan listeden de seçebilirsin: sağdaki **{N:Objets de la scène}** bölümü daha önce koyduğun her şeyi gösterir (resimler, yazılar, düğmeler, parçacıklar…), **{N:Images du projet}** bölümü ise resimlerini gösterir."),
 ('img', 'animation_4.jpg', "Neyin hareket edeceğini seçtiğin liste: sahnedeki her nesnenin bir resmi var"),
 ('p', "Her şey **anahtarlara** dayanır. Anahtar, nesnenin bir andaki fotoğrafı gibidir: nerede olduğu, boyutu, eğikliği. İki anahtar arasında YopNext nesneyi kendisi hareket ettirir."),
 ('ol', [
  "Altta zaman çizgisi var. 0. saniyedeki ilk anahtar başlangıçtır. **Kırmızı çizgi** hangi anda olduğunu gösterir.",
  "Kırmızı çizgiyi istediğin ana sürükle, örneğin 1. saniyeye.",
  "Önizlemede **nesneyi sürükle**: kırmızı çizgiye kendiliğinden bir anahtar konur.",
  "Kırmızı çizgiyi biraz daha ilerlet ve nesneyi yine sürükle: işte bir anahtar daha. Yol önizlemede çizilir.",
  "İzlemek için **{N:▶ Lire}** düğmesine dokun.",
  "Bir ad yaz, **{N:Enregistrer}** düğmesine, sonra **{N:Poser dans la scène}** düğmesine dokun: oyun başlayınca nesne bu hareketi yapar.",
 ]),
 ('img', 'animation_5.jpg', "Gerçek sahnede penguenin yolu. Zaman çizgisindeki yuvarlaklar anahtarlardır"),
 ('p', "Bir anahtarı değiştirmek için yuvarlağına dokun. Daha erkene ya da daha geçe almak için bu yuvarlağı sürükleyebilir ya da sağdaki ayarları kullanabilirsin:"),
 ('ul', [
  "**{N:Rotation}**: nesne eğilir ya da tam bir tur atar.",
  "**{N:Taille}**: büyür ya da küçülür. Başlangıçta boyutu her zaman sahnedekiyle aynıdır.",
  "**{N:Transparence}**: yavaş yavaş silinir ya da belirir.",
  "**{N:Départ en douceur}**: birden fırlamak yerine yavaşça harekete geçer.",
  "**{N:Retourner l'image}**: bu anahtardan sonra öbür tarafa bakar. Geri dönüş için kullanışlıdır.",
  "**{N:Enlever la clé}**: anahtar kaybolur. Yalnızca ilk anahtar hep kalır.",
 ]),
 ('tip', "Ekran küçükse **sağdaki menüyü yukarı kaydır**: **{N:Changer l'objet...}** düğmesi en alttadır. **{N:Voir la scène} : {N:non}** düğmesi de sahnenin geri kalanı seni rahatsız edince onu gizler."),
 ('p', "Solda **{N:En boucle}** ayarı hareketi hiç bitmeden tekrarlar, **{N:Durée}** ayarı uzunluğunu belirler, **↶** düğmesi de yanlış yaptığında bir adım geri döner. **↷** geri alınanı yeniden yapar (259 numaralı deneme sürümünden itibaren)."),

 ('h2', "5. İlerlerken yürümek: resim blokları", 'blocs'),
 ('p', "Ayaklarını oynatmadan kayan bir karakter tuhaf görünür. Bu yüzden animasyonunu hareketin **içine** eklersin:"),
 ('ol', [
  "Kırmızı çizgiyi yürümeye başladığı yere koy.",
  "**{N:+ Images}** düğmesine dokun ve bir animasyon seç, örneğin “walk”. Zaman çizgisinin altına bir blok konur.",
  "Yerini değiştirmek için bloğu sürükle. Uzatmak için kenarlarından çek: blok sürdükçe animasyon tekrarlanır.",
  "Arkasına başka bloklar ekle: yürüme, zıplama, yürüme…",
 ]),
 ('p', "Bir bloğa dokununca ayarları çıkar: **{N:Vitesse}**, **{N:Durée}** ve **{N:Changer l'animation...}** düğmesi. İki blok arasında karakter normal animasyonuna döner."),
 ('tip', "YopNext'in ana sayfasında, **{N:Exemples}** sekmesindeki **Animasyon denemesi** projesi bunların hepsini gösterir: bir penguen yürür, zıplar, arkasını döner ve geri gelir. Nasıl yapıldığını görmek için **{N:Modifier une animation...}** düğmesiyle “promenade” hareketini aç."),

 ('h2', "6. Bir animasyonu düğümle başlat", 'noeuds'),
 ('p', "Sahneye konan bir hareket oyunun başında kendiliğinden başlar. Onu **tam istediğin anda** başlatmak için düğümleri kullan:"),
 ('ul', [
  "**{N:Jouer l'animation nommée}**: animasyonunun ya da hareketinin adını yaz. Nasıl oynayacağını seçebilirsin: **{N:Une fois}** ya da **{N:En boucle}**.",
  "**{N:Jouer le mouvement}** ve **{N:Arrêter le mouvement}**: 4. adımdaki hareketler için.",
 ]),
 ('p', "Örnek: dokununca dönen bir yıldız."),
 ('ol', [
  "Araçla “spin” adında bir hareket yap: yıldız biraz yükselir, büyür ve tam bir tur atar. **{N:En boucle}** ayarını “{N:non}” yap, sonra **{N:Enregistrer}** düğmesine dokun, ama hareketi sahneye koyma.",
  "Düğümleri aç ve **{N:Au clic sur un objet}** olayını ekle, nesne olarak yıldızı seç.",
  "Onu **{N:Jouer l'animation nommée}** düğümüne bağla; nesne olarak yıldızı seç, ad olarak “spin” yaz.",
  "Oyunu başlat ve yıldıza dokun.",
 ]),
 ('att', "Nesnenin aynı adı taşıyan bir animasyonu **ve** bir hareketi varsa düğüm animasyonu oynatır. Onlara farklı adlar ver."),

 ('h2', "Animasyonlarım nerede?", 'ou'),
 ('p', "**{N:Assets}** penceresinde, **{N:Animations}** klasöründe. Yirmi resmi olsa bile her animasyon orada **tek bir satırdır**. Ona dokun, sonra **{N:Modifier}** düğmesine dokun: araç doğrudan o animasyonla açılır."),

 ('h2', "Birkaç öneri", 'conseils'),
 ('ul', [
  "**Az anahtar daha güzel durur.** İki ya da üç anahtar çoğu zaman on anahtardan daha akıcı bir hareket verir.",
  "**Takılmadan tekrarlayan bir hareket için** son anahtar ilkine benzemelidir.",
  "**Bütün resimlerin aynı boyutta olmalı**, yoksa karakter titrer. YopNext'in kestiği bir sayfada bu sorun hiç olmaz.",
  "**İleri geri dolaşan bir düşman için** anahtara gerek yok: **{N:Patrouille}** hareket biçimi yeter.",
 ]),
]
