"""Guide « Le mode Novel » (YopD), turc (mêmes blocs que fr.py). Traduit par Claude, pas relu."""
TITRE = "Novel modu: kartlardan oluşan bir hikâye"
MENU = "Novel modu"
SOUS_TITRE = "Tanıtım · ekran görüntüleriyle"
DESCRIPTION = "YopD'de çizgi roman kurar gibi görsel roman yapın: her kart gerçek bir sahnedir, kartları birbirine bağlar, sonrakine ne zaman geçileceğini seçer, düğümleri ise yalnızca isterseniz eklersiniz."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopD için. Ekran görüntüleri 206 numaralı deneme sürümünden alınmıştır ve Fransızcadır. Bu sayfa yavaş yavaş genişleyecek."
PIED = "YopD · Novel modu"
BLOCS = [
 ('h2', "Çizgi roman gibi kurulan bir hikâye", 'idee'),
 ('p', "**{N:Novel}** modunda hikâyeniz bir **haritadır**: her kart bir sahnedir, oklar onları birbirine bağlar. Bütün hikâyenizi, yollarıyla ve sonlarıyla, bir bakışta görürsünüz."),
 ('p', "Her kart **gerçek bir YopD sahnesidir**: arka plan, karakterler, diyalog… ve motorun yapabildiği her şey. Seçimleri ve birkaç sonu olan eksiksiz bir hikâye **tek bir düğüm olmadan** yapılır. Düğümler, bir sahneyi daha da canlandırmak için fazladan oradadır."),

 ('h2', "1. Novel projesi oluşturun", 'creer'),
 ('ol', [
  "YopD'nin ana ekranında **{N:+ Créer un projet...}** düğmesine dokunun.",
  "**{N:Nom du jeu}** alanını doldurun.",
  "**{N:Première scène}** bölümünde **{N:Novel}** seçeneğini seçin.",
  "Ekranı seçin: **{N:Paysage (couché)}** ya da **{N:Portrait (debout)}**.",
  "**{N:Créer}** düğmesine dokunun.",
 ]),
 ('img', 'novel_1.jpg', "{N:Nouveau projet} penceresi, {N:Novel} seçili"),
 ('tip', "YopD sizin için bir **{N:Écran titre}** ({N:Départ} sahnesi) ve **{N:Menu du joueur}** (kayıtlar, geçmiş, otomatik okuma…) hazırlar. Bunlar sıradan sahnelerdir: istediğiniz gibi değiştirin."),

 ('h2', "2. Hikâye haritası", 'carte'),
 ('p', "Üstteki **{N:Histoire}** düğmesi haritayı açar. Her kart kendi sahnesinin resmini gösterir."),
 ('img', 'novel_2.jpg', "Harita: {N:Écran titre}, ardından “La rencontre” (Karşılaşma), ardından iki sahneye giden “Lina et Tom” (Lina ve Tom)"),
 ('ul', [
  "Seçmek için bir karta **dokunun**; açmak için **tekrar dokunun**.",
  "Yerini değiştirmek için kartı **sürükleyin**; haritada gezinmek için arka planı sürükleyin.",
  "Soldaki **{N:Scènes}** paneli: {N:+ Nouvelle}, {N:Ouvrir}, {N:Dupliquer}, {N:Renommer}, {N:Départ} (oyunun başladığı sahne), {N:Dupliquer sans les textes} (kopyada arka plan, karakterler ve oklar kalır, cümleler kalmaz) ve {N:Supprimer}.",
  "**{N:Menu du joueur}** ayrı durur (“HUD” etiketi): bütün hikâyenin üstünde görünür, onu bağlamazsınız.",
 ]),

 ('h2', "3. Kartları bağlayın", 'relier'),
 ('ol', [
  "Bir kartın sağındaki küçük **▶** okunu başka bir kartın üstüne çekin: iki sahne bağlanır.",
  "Oku boş bir yere bırakın: YopD, bağlantısı hazır **yeni bir sahne** oluşturur.",
  "Aynı karttan çıkan iki ok bir **seçim** demektir: bağlantı çizgileri turuncu olur.",
 ]),

 ('h2', "4. Kartın içi: gerçek bir sahne", 'scene'),
 ('p', "Bir kartı açın: arka planı ve karakterleriyle bir YopD sahnesidir. Alttaki çubuk, hikâyeyi anlatmak için gereken her şeyi bir araya toplar:"),
 ('img', 'novel_4.jpg', "“Dans la maison” (Evde) sahnesi ve alttaki çubuk"),
 ('ul', [
  "**{N:Personnages}**: sahnede kimlerin olduğu.",
  "**{N:Dialogue}**: bir tabloda cümleler (kim konuşuyor, ne diyor, dokununca mı yoksa birkaç saniye sonra mı geçiliyor).",
  "**{N:Suite de la scène|Suite}**: hikâyenin ne zaman ve hangi sahneyle süreceği (aşağıya bakın).",
  "**{N:Ambiance}**, **{N:Style}**: sahnenin havası ve metinlerin görünümü.",
  "**{N:Chrono}**: cevap vermek için süre sınırı.",
  "**{N:Champ de texte}**: oyuncu bir şey yazar (adı, bir şifre…).",
  "**{N:Langues}**: hikâyenin birkaç dildeki metinleri.",
 ]),

 ('h2', "5. Devamı penceresi: sonraki sahneye ne zaman geçilir?", 'suite'),
 ('p', "Haritadaki her ok, götürdüğü sahnenin adıyla burada görünür. Her birinde **{N:quand :}** bölümü, geçişi neyin başlattığını söyler:"),
 ('img', 'novel_5.jpg', "Sonraki sahneye geçmenin 5 yolu"),
 ('ul', [
  "**{N:fin du dialogue}**: son cümle okunur okunmaz hikâye devam eder.",
  "**{N:une réponse}**: yazdığınız metinle bir düğme belirir (burada “Je vais vous aider !”, yani “Size yardım edeceğim!”).",
  "**{N:un chrono}**: hikâye birkaç saniye sonra devam eder.",
  "**{N:un toucher}**: oyuncu sahnedeki bir nesneye dokunur (bir kapı, bir anahtar…).",
  "**{N:une variable}**: bir değişken doğru değerdeyse hikâye devam eder (doğru şifre, yeterince kalp…).",
 ]),
 ('p', "Bir cevabın altındaki **{N:donne :}** bölümü, oyuncu o cevabı seçince bir değişkeni değiştirir: örneğin “amitie” (dostluk) {N:ajoute} 1. Dostluk kalpleri böyle sayılır."),
 ('img', 'novel_3.jpg', "İki cevap: ilki “amitie” değişkenine +1 verir"),
 ('ul', [
  "**{N:Choisir sur l'image}**: cevap düğmelerini resmin istediğiniz yerine koyun.",
  "**{N:Voir la carte}**: hikâye haritasına geri dönün.",
  "**{N:+ Lancer mon nœud}**: ok bir sahneye gitmek yerine düğümlerinizden birini çalıştırır (örneğin devam etmeden önce kısa bir animasyon).",
 ]),
 ('tip', "Bunların hepsi **düğümsüz** çalışır: YopD okları kendisi okur. Seçimleri, sayaçları ve birkaç sonuyla bütün bir hikâye, harita ve {N:Suite de la scène|Suite} penceresiyle kurulur."),

 ('h2', "6. Düğümlerle daha ileri (isterseniz)", 'noeuds'),
 ('p', "Her kart gerçek bir sahne olduğu için **{N:Nœuds}** sayfasını açıp YopD'nin yapabildiği her şeyi ekleyebilirsiniz. Birkaç fikir:"),
 ('ul', [
  "**Bir video**: sahneye bir {N:Vidéo} nesnesi, ardından {N:Jouer la vidéo} düğümünü koyun (bir giriş, bir anı, bir televizyon ekranı…).",
  "**Animasyonlar**: {N:Jouer une animation} ile zıplayan bir karakter, açılan bir kapı.",
  "**Bir mini oyun**: bir sahne gerçek, küçük bir 2D oyun olabilir. Bak: [Hikâyende bir mini oyun](guide:novel#mini-jeu).",
  "**Novel düğümleri**: {N:Quand le dialogue est fini}, {N:Lancer le dialogue}, {N:Aller à la ligne du dialogue}, {N:Poser un choix}…",
 ]),
 ('p', "Hayal gücünüz ne isterse: hikâyeyi harita anlatır, düğümler ona can verir."),

 ('h2', "7. Hikâyende bir mini oyun", 'mini-jeu'),
 ('p', "Mini oyun da diğerleri gibi bir sahnedir: haritada **{N:+ Nouvelle}** düğmesine dokun ve oyununu içinde kur. Sonra hikâyeye nasıl gireceğini seç:"),
 ('ul', [
  "**Resmin yerine** (en kolayı): önceki sahneyi, diğer kartlar gibi bir okla mini oyuna bağla.",
  "**Resmin üstünde**: hikâye sahnesinde {N:Quand le dialogue est fini} düğümü, ardından mini oyun sahnesiyle {N:Ouvrir le HUD}. Arka plan arkada kalır.",
  "**Sahnenin içinde**: aynı şekilde, ama {N:Ouvrir le HUD} yerine {N:Placer une scène}. Nesneleri bir prefab gibi sahnene eklenir ({N:→ Prefab} düğmesi Novel projesinde yoktur).",
 ]),
 ('img', 'novel_6.jpg', "Hikâye resminin üstünde açılan mini oyun"),
 ('img', 'novel/{langue}/lancer.png', "Hikâye sahnesinde"),
 ('p', "**Hikâyeye dönmeye** mini oyun karar verir. Oyuncu kazanınca {N:Aller à la scène} kullan ve devamını seç. Değişkenler değerini korur: bir puan ya da seçim sonrasında da geçerlidir."),
 ('img', 'novel/{langue}/gagner.png', "Mini oyunda: oyuncu ayıya dokunur ve hikâye devam eder"),
 ('att', "Aynı anda tek bir HUD açık olabilir. Mini oyunun bir HUD ise, resimdeki gibi {N:Aller à la scène} düğümünden hemen önce **{N:Menu du joueur}** sahnesini yeniden aç. Yoksa mini oyun sonraki sahnede baştan başlar."),
 ('att', "{N:Ouvrir le HUD} ya da {N:Placer une scène} ile YopD kendi joystick'ini göstermez. Mini oyun sahnesine bir **{N:Joystick}** ve bir **{N:Bouton d'action}** ekle."),
 ('att', "“{N:une variable}” oku yalnızca bir kez, diyaloğun sonunda denetlenir. Mini oyundan çıkarmaz: {N:Aller à la scène} kullan."),
 ('p', "**Peki 3D?** Novel projesinin kartları 2D'dir. Bir hikâyeyi 3D oyunla birleştirmek için 2D ya da 3D proje oluştur: iki tür sahneyi de kabul eder. Hikâyeni harita olmadan {N:Dire} ve {N:Poser un choix} düğümleriyle anlat."),

 ('h2', "Daha fazlası", 'plus'),
 ('p', "Eksiksiz bir hikâye görmek için YopD'nin ana ekranında **{N:Exemples}** sekmesini açın ve “Pompon nerede?” projesini indirin: sayaç, gizli anahtar, şifreli sandık, oyuncunun adı ve 4 farklı son."),
 ('p', "Kendinize ait bir düğüm mü istiyorsunuz? [Betikle düğüm oluşturmak](guide:noeud-script) kılavuzunu okuyun."),
]
