"""Guide « Les variables » (YopNext), en turc. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "YopNext'te değişkenler"
MENU = "Değişkenler"
SOUS_TITRE = "Rehber · ekran görüntüleriyle"
DESCRIPTION = "YopNext'te skor ya da can saymak veya bir adı hatırlamak için değişken oluştur: oyunun, sahnenin ya da bir nesnenin değişkeni, ekran görüntüleriyle."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext için, 254 numaralı deneme sürümünden itibaren. Ekran görüntüleri İngilizcedir."
PIED = "YopNext · Değişkenler"
BLOCS = [
 ('h2', "Ne işe yarar", 'but'),
 ('p', "Değişken, oyun sırasında bir değeri hatırlayan **adı olan bir kutudur**: skor, canlar, bulunan anahtar, oyuncunun adı. Düğümler içindekini değiştirir."),

 ('h2', "Oyun mu, sahne mi, nesne mi?", 'portee'),
 ('ul', [
  "**{N:Jeu}**: sahne değişince değer kalır. Skor ya da canlar için doğru seçimdir.",
  "**{N:Scène}**: yalnızca bu sahne içindir ve her seferinde baştan başlar. Örneğin bu bölümün paraları.",
  "**{N:Objet}**: her nesnenin kendisininki vardır. Örneğin her düşman için bir “can”.",
 ]),
 ('tip', "Kararsız mısın? **{N:Jeu}** seç: her yerde çalışır."),

 ('h2', "Değişken oluşturmak", 'creer'),
 ('ol', [
  "Solda, **{N:Objets de la scène}** listesinin altında şuna dokun: **{N:Variables...}**",
  "**{N:+ Variable}** düğmesine dokun: küçük bir pencere açılır.",
  "**{N:Jeu}**, **{N:Scène}** ya da **{N:Objet}** seç. Bir nesne seçiliyse **{N:Objet}** düğmesi görünür.",
  "Adını yaz, örneğin skor, ve türünü seç.",
  "**{N:Départ}**: oyun başladığındaki değeri. Sonra **{N:Valider}** düğmesine dokun.",
 ]),
 ('img', 'variables_2.jpg', "Yeni bir değişken ve 5 tür"),

 ('h2', "5 tür", 'sortes'),
 ('ul', [
  "**{N:Nombre entier}**: 0, 3, 100. Skor, can, para için.",
  "**{N:Nombre à virgule}**: 1.5 ya da 0.25. Hız, süre için.",
  "**{N:Texte}**: bir sözcük ya da cümle, örneğin bir ad.",
  "**{N:Oui / Non}**: kapı açık ya da değil.",
  "**{N:Liste}**: art arda birkaç şey, envanter gibi. Başlangıçta onları virgülle ayır: elma, anahtar.",
 ]),

 ('h2', "{N:Variables} penceresi", 'fenetre'),
 ('img', 'variables_1.jpg', "{N:Variables} penceresi: önce oyunun, sonra sahnenin, sonra seçili nesnenin değişkenleri"),
 ('ul', [
  "Değiştirmek için bir değişkene dokun. Adını değiştirirsen düğümler kendiliğinden uyum sağlar.",
  "**{N:Supprimer}** için iki kez dokunmak gerekir. YopNext önce kaç düğümün onu kullandığını söyler.",
 ]),

 ('h2', "Tek bir nesne için", 'objet'),
 ('ol', [
  "Sahnede nesneye dokun.",
  "**{N:Réglages}** penceresinin en altında **{N:+ Variable}** düğmesine dokun.",
  "Bir ad ve başlangıç değeri ver, sonra **{N:Valider}** düğmesine dokun.",
 ]),
 ('img', 'variables_3.jpg', "Nesneden açılınca pencere, değişkenin kime ait olduğunu söyler"),
 ('tip', "Nesneyi kopyalarsan, kopyada da aynı değişken kendi değeriyle bulunur."),

 ('h2', "Kullanmak", 'servir'),
 ('ul', [
  "**{N:Modifier variable}**: bir değer verir. **{N:Ajouter à variable}**: skora 1 ekler, −1 ile 1 can eksiltir.",
  "**{N:Si variable}**: yalnızca örneğin skor 10'u geçerse bir şey yapar.",
  "**{N:Variable changée}**: değer değişir değişmez başlar.",
 ]),
 ('tip', "Oyuncuya göstermek için adını bir metinde süslü parantez içine yaz: `{skor}`. Bir nesneninki için: `{Düşman.can}`."),
 ('p', "Hızlı bir deneme için **{N:Visible en jeu}** kutusunu işaretle: adı ve değeri ekranın üstüne yazılır. Oyunun ve sahnenin değişkenlerinde çalışır, bir nesneninkilerde çalışmaz."),

 ('h2', "Çalışmıyorsa", 'souci'),
 ('ul', [
  "**Ad kabul edilmiyor**: ad bir harfle başlar, özel işaret içermez. Boşluk alt çizgiye _ dönüşür.",
  "**Sahne değişince skor sıfırlanıyor**: bu bir sahne değişkenidir. Onu aç ve **{N:Jeu}** seç.",
  "**Bir düğüm kırmızı**: değişkeni silinmiştir. Düğümde başka birini seç.",
  "**Oyun kapanınca her şey baştan başlıyor**: bu normaldir. Değerleri saklamak için **{N:Garder la partie}** ve **{N:Reprendre la partie}** düğümlerini kullan.",
 ]),

 ('h2', "Daha ileri gitmek için", 'plus'),
 ('p', "Ekrana güzel bir skor yazmak için [Metin](guide:texte) rehberini oku. Diğer ayarlar için [Bir nesnenin ayarları](guide:objet) rehberini oku."),
]
