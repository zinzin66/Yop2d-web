"""Fiche « L'essentiel à savoir » (YopNext), en turc. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "YopNext hakkında bilmen gerekenler: dosyalar, birimler, konumlar"
MENU = "Bilmen gerekenler"
SOUS_TITRE = "Elinin altında dursun diye kısa bir sayfa"
DESCRIPTION = "YopNext'in okuyabildiği dosyalar (resim, ses, müzik, 3D, video, yazı tipi), birimler (metre, saniye, derece), sahnenin ve nesnelerin merkezi, sınırlar."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext için, 264 numaralı deneme sürümünden itibaren."
PIED = "YopNext · Bilmen gerekenler"
BLOCS = [
 ('h2', "10 satırda özet", 'resume'),
 ('ul', [
  "**Mesafeler metre cinsindendir**, piksel değil. Bir resmin 100 pikseli = 1 metre.",
  "**0 ; 0 noktası oyun ekranının ortasındadır**, köşede değil.",
  "**X sağa, Y yukarı gider.** 3D'de Z uzağa doğru gider.",
  "**2D bir nesnenin konumu onun merkezidir.** 3D'de genellikle nesnenin yerde duran alt kısmıdır.",
  "**Zaman saniye cinsindendir**, hızlar saniyede metre, açılar derecedir.",
  "**Resimler**: PNG, JPG ya da WebP.",
  "**Sesler ve müzikler**: OGG, WAV ya da MP3.",
  "**3D modeller**: GLB, GLTF, FBX, OBJ, VRM veya STL ya da modellerin olduğu bir `.zip`.",
  "**Videolar**: MP4 ya da WebM. **Yazı tipleri**: TTF ya da OTF.",
  "**Bir hesap şununla başlar**: `=`, örneğin `=score + 1`.",
 ]),

 ('h2', "YopNext'in okuyabildiği dosyalar", 'fichiers'),
 ('p', "Dosyaları **{N:Outils}** → **{N:Assets...}** ile eklersin: solda doğru klasörü seç, sonra **{N:Importer...}** düğmesine dokun. Aynı anda birkaç dosya alabilirsin."),
 ('table', ["Ne için", "Kabul edilen dosyalar", "Bilmekte fayda var"], [
  ["Resimler", "`.png` `.jpg` `.webp` `.bmp`", "**{N:Images}** klasörü. Karakter için PNG kullan: saydam arka planı korur."],
  ["2D animasyonlar", "Resimlerle aynı", "**{N:Animations}** klasörü. Numaralı birkaç resim ya da Animasyon aracının kestiği tek bir resim sayfası."],
  ["Sesler", "`.ogg` `.wav` `.mp3`", "**{N:Sons}** klasörü. Kısa sesler için: zıplama, para, patlama."],
  ["Müzikler", "`.ogg` `.wav` `.mp3`", "**{N:Musiques}** klasörü. Müzik kendiliğinden tekrar eder."],
  ["3D modeller", "`.glb` `.gltf` `.fbx` `.obj` `.vrm` `.stl` `.zip`", "**{N:Modèles 3D}** klasörü. Model birkaç dosyadan oluşuyorsa **hepsini birlikte** ya da `.zip` dosyasını seç. YopNext onu kendisi GLB'ye çevirir."],
  ["Videolar", "`.mp4` `.webm`", "**{N:Vidéos}** klasörü. Android'de ve web oyununda oynar, PC'de henüz oynamaz."],
  ["Yazı tipleri", "`.ttf` `.otf`", "**{N:Polices}** klasörü. Bir metnin harflerini değiştirmek için."],
  ["Betikler", "`.lua`", "**{N:Scripts}** klasörü. İsteğe bağlı: düğümler yeterlidir."],
  ["Prefab'lar", "`.prefab`", "**{N:Prefabs}** klasörü. YopNext ile yapılmış hazır nesneler."],
  ["3D araziler", "`.map3d`", "**{N:Maps 3D}** klasörü. YopNext ile yapılmış manzaralar."],
  ["Bütün bir proje", "`.zip`", "Paylaşılan bir YopNext projesi. Açılış ekranından açılır."],
 ]),
 ('tip', "Bir dosya en fazla **50 MB** olabilir. 2048 pikselden büyük bir resim kendiliğinden 2048'e küçültülür."),

 ('h2', "Dosyam listede yok", 'refuses'),
 ('table', ["Elindeki", "Bunu yap"], [
  ["Hareketli `.gif`", "Yalnızca ilk resim okunur. Onu numaralı birkaç PNG dosyasına dönüştür."],
  ["`.svg`, `.psd`", "Çizimini, çizim programından PNG olarak kaydet."],
  ["`.blend`, `.dae`, `.3ds`, `.usdz`", "Modeli Blender'da aç (ücretsiz, bilgisayarda) ve GLB olarak dışa aktar."],
  ["`.m4a`, `.flac`, `.mid`", "OGG ya da MP3'e dönüştür."],
  ["`.mov`, `.avi`", "Videoyu MP4'e dönüştür."],
  ["Resim dolu bir `.zip`", "Önce zip'i aç, sonra resimleri içe aktar."],
 ]),

 ('h2', "Birimler", 'unites'),
 ('table', ["Ne", "Birim", "Örnek"], [
  ["Konum, mesafe, boyut", "metre", "2.5 = iki buçuk metre ya da resimde 250 piksel"],
  ["Zaman", "saniye", "0.5 = yarım saniye"],
  ["Hız", "saniyede metre", "4 = bir karakterin başlangıç hızı"],
  ["Zıplama yüksekliği", "metre", "2.5 = başlangıç yüksekliği"],
  ["Açı", "derece", "90 = çeyrek dönüş, 360 = tam dönüş"],
  ["Dönme hızı", "saniyede derece", "180 = 2 saniyede bir dönüş"],
  ["Opaklık, ses düzeyi", "0 ile 100 % arası", "0 = görünmez ya da sessiz, 100 = normal"],
  ["Büyütme", "kaç kat", "1 = normal, 2 = iki kat büyük, 0.5 = yarısı"],
  ["Kamera yakınlaştırması", "kaç kat", "1 = normal, 2 = iki kat yakın"],
  ["Yerçekimi", "m/s²", "9.81 = Dünya'daki gibi, 0 = her şey havada süzülür"],
  ["Renk", "`#RRGGBB` kodu", "`#FF0000` = kırmızı, `#FFFFFF` = beyaz"],
  ["Joystick, eğilen cihaz", "-1 ile 1 arası", "-1 = sonuna kadar sola ya da aşağı, 0 = hareketsiz, 1 = sonuna kadar sağa ya da yukarı"],
 ]),

 ('h2', "2D'de sahnenin merkezi", 'centre'),
 ('img', 'essentiel_scene.png', "Sarı çerçeve, oyuncunun gördüğü yerdir. Burada: 1600 × 900, yani 16 metreye 9 metre"),
 ('ul', [
  "**X = 0 ve Y = 0**, sarı çerçevenin ortasıdır.",
  "**Sağa doğru X artar**; sola doğru eksi olur.",
  "**Yukarı doğru Y artar**; aşağı doğru eksi olur.",
  "Bu sayılar Ayarlar penceresinde, **{N:Position}** satırındadır.",
 ]),
 ('table', ["{N:Taille de l'écran (toutes les scènes)}", "Metre olarak", "X aralığı", "Y aralığı"], [
  ["1280 × 720", "12.8 × 7.2", "-6.4 ile 6.4 arası", "-3.6 ile 3.6 arası"],
  ["1600 × 900 (başlangıçta)", "16 × 9", "-8 ile 8 arası", "-4.5 ile 4.5 arası"],
  ["1920 × 1080", "19.2 × 10.8", "-9.6 ile 9.6 arası", "-5.4 ile 5.4 arası"],
 ]),
 ('p', "Dikey bir oyun (portre) için iki sayının yerini değiştir: 900 × 1600, 9 metreye 16 metre eder. Bu seçim **{N:Projet}** → **{N:Écran du jeu...}** içinde yapılır."),
 ('tip', "Bir nesneyi ekranın dışında gizlemek için X'i 20 yap: üç boyutta da dışarıda kalır."),

 ('h2', "Bir nesnenin merkezi ve açılar", 'objet'),
 ('img', 'essentiel_objets.png', "Solda, 2D bir nesnenin merkezi. Sağda, açıların yönü"),
 ('ul', [
  "**2D'de konum, nesnenin merkezinin yeridir**, köşesinin değil. Nesne bu noktanın çevresinde döner ve büyür.",
  "**0° sağa, 90° yukarı bakar.** Artı bir açı saat yönünün tersine döndürür.",
  "**Kenara değmesi için** nesnenin yarısını düşün: genişliği 2 metreyse, X'i 7 olduğunda sağ kenara (X = 8) değer.",
  "**Onu bir zemine koymak için** yüksekliğinin yarısını zeminin üst yüzünün yüksekliğine ekle.",
 ]),

 ('h2', "3D'de konumlar", '3d'),
 ('img', 'essentiel_3d.png', "X sağa, Y yukarı, Z uzağa. Kırmızı nokta: küpün konumu, altta"),
 ('ul', [
  "**X**: sol ve sağ. **Y**: yükseklik. **Z**: uzağa (artı) ya da bize doğru (eksi).",
  "**Yer, 0 yüksekliğindedir.**",
  "**YopNext'in küpü, topu ya da silindiri** için konum alttadır: 0 yüksekliğinde yerin üstünde durur.",
  "**Bir GLB modeli**, yapan kişinin seçtiği başlangıç noktasını korur; bu çoğu zaman iki ayağın arasıdır. Dosyadaki 1 birim = 1 metre.",
  "**Ayarlar penceresinde** **{N:Position}** X ve Z'yi gösterir. Yüksekliği yeşil okla değiştirirsin.",
  "**Düğümlerde**, örneğin **{N:Placer à}** ya da **{N:Déplacer de}** düğümünde, ikinci sayı 3D'de Z'dir. Yükseklik için **{N:Hauteur (3D)}** vardır.",
  "**3D'de nesne kendi çevresinde döner**, topaç gibi. Yukarıdan bakınca artı bir açı saat yönünde döndürür.",
 ]),

 ('h2', "Resimlerim hangi boyutta olmalı?", 'taille-images'),
 ('table', ["Ne için", "Önerilen boyut", "Oyunda"], [
  ["Tam ekran arka plan", "1600 × 900 ya da 1920 × 1080", "16 × 9 m ya da 19.2 × 10.8 m"],
  ["Karakter", "200 ile 400 piksel arası yükseklik", "2 ile 4 m arası"],
  ["Para, küçük nesne", "100 piksel", "1 m"],
 ]),
 ('ul', [
  "**Bir resim koyduğunda** YopNext, ekrana sığsın diye önce onu 1.5 metre uzunluğunda yapar. Sonra Ayarlar penceresinde **{N:Largeur, hauteur}** değerini değiştir.",
  "**Çok küçük bir resim bulanıklaşır**, onu büyüttüğünde. Biraz fazla büyük çizmek daha iyidir. Piksel sanatı için **{N:Pixels nets}** ayarını aç: [Rötuş rehberine bak](guide:retouche).",
  "**Resimlerin boyutunu makul tut**: çok sayıda dev resim, oyuncunun telefonunun belleğini doldurur.",
 ]),

 ('h2', "Kim önde?", 'devant'),
 ('p', "2D'de Ayarlar penceresindeki **Z** bir mesafe değil, çizim sırasıdır. **En büyük Z önde durur.** Örneğin arka planı 0, kahramanı 10 yap. 3D'de ise nesnelerin gerçek yeri önemlidir."),

 ('h2', "Bir düğüme değer yazmak", 'valeurs'),
 ('ul', [
  "**Bir sayı**: `12`, `2.5` ya da `-3`. Virgül de olur: `2,5`.",
  "**Bir hesap** `=` ile başlar: `=score * 2`.",
  "**Metin içindeki bir değer** süslü parantez içine yazılır: `{score}` skoru gösterir.",
  "**Evet ya da hayır**, hesapta `yes` ya da `no` diye yazılır.",
  "**Saymaya 1'den başlanır**: bir listenin ilk öğesi 1 numaradır.",
  "**Rastgele bir sayı**: `=random(1, 6)` 1, 2, 3, 4, 5 ya da 6 verir.",
  "**Hesaplardaki sözcükler İngilizcedir**, bütün dillerde. Hepsi **{N:Outils}** → **{N:Formules (aide)...}** içindedir.",
 ]),
 ('tip', "Hesap yazmak zorunda değilsin: bir kutuya yeşil düğüm bağlamak için kutunun küçük yeşil baklava işaretine ◆ dokun."),

 ('h2', "Sınırlar", 'limites'),
 ('table', ["Ne", "En fazla"], [
  ["İçe aktarılan bir dosyanın boyutu", "50 MB"],
  ["Bir kerede içe aktarılan dosyalar", "200"],
  ["Bir sahnedeki nesneler", "3000 (oyunun akıcı kalması için çok daha az)"],
  ["Bir sahnedeki düğümler", "3000"],
  ["Bir 3D modeldeki üçgenler", "300.000 (karakter için 20.000'den az önerilir)"],
  ["Bir 3D modeldeki animasyonlar", "200"],
  ["Aynı anda oynayan videolar", "4"],
  ["Aynı anda çalan müzik", "1 (sesler ise birbirine karışabilir)"],
 ]),

 ('h2', "YopNext'in hazırladığı dosyalar", 'exports'),
 ('table', ["Dosya", "Kimin için"], [
  ["`.apk`", "Android 8 ya da daha yenisine kurulacak bir oyun. Android'deki YopNext ile hazırlanır."],
  ["`.html`", "Tarayıcıda açılan, tek dosyalık bir oyun."],
  ["`.exe`", "Windows 10 ya da 11 için bir oyun. PC'deki YopNext ile hazırlanır."],
  ["`.zip`", "Projen: güvende tutmak ya da YopNext'i olan birine vermek için."],
 ]),
 ('p', "Hepsi **{N:Projet}** menüsündedir, bak: [Proje menüsü](guide:projet)."),

 ('h2', "Oyunda klavye tuşları", 'clavier'),
 ('p', "PC'de bu tuşlar ekrandaki düğmelerin yerine geçer:"),
 ('ul', [
  "**Oklar**: sol, sağ ve joystick.",
  "**Boşluk**: Zıplama düğmesi.",
  "**Enter**: Eylem düğmesi.",
 ]),

 ('h2', "Çalışmıyorsa", 'souci'),
 ('ul', [
  "**Nesnem kayboldu**: belki piksel yazdın. X = 500, 500 metre sağda demektir! **{N:Position}** değerlerini yeniden 0 ve 0 yap.",
  "**Nesnem yukarı değil aşağı gidiyor**: YopNext'te yukarı çıkmak, Y'nin artması demektir.",
  "**Nesnem çok fazla hızlı**: 200 hız, saniyede 200 metre demektir. 4'ü dene.",
  "**3D modelim kabul edilmiyor**: YopNext'in mesajını oku. Çoğu zaman modelin bir dosyası eksiktir ya da model çok büyük veya sıkıştırılmıştır.",
  "**3D modelim bembeyaz ya da gri**: resimleri büyük olasılıkla eksikti. Resimlerini de ya da `.zip` dosyasını seçerek yeniden içe aktar.",
  "**Resmimin arka planı beyaz**: JPG'de saydamlık yoktur. PNG kullan.",
 ]),

 ('h2', "Daha ileri gitmek için", 'plus'),
 ('p', "İlk düğümlerin için [Düğümlerle temel bilgiler](guide:bases) rehberini oku. Ayarlar penceresinin her kutusu için [Nesne ayarları](guide:objet) rehberini oku. Hareket eden resimler için [Bir animasyon yap](guide:animation) rehberini oku."),
]
