"""Guide « Les réglages d'un objet » (YopNext), en turc. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "YopNext'te bir nesnenin ayarları"
MENU = "Nesne ayarları"
SOUS_TITRE = "Rehber · ekran görüntüleriyle"
DESCRIPTION = "YopNext'in “Ayarlar” penceresi, 2D ve 3D'de: bir nesnenin yerini, boyutunu, resmini, rengini, opaklığını ve malzemesini değiştir, ona motor sesi ver."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext için, 254 numaralı deneme sürümünden itibaren. Ekran görüntüleri İngilizcedir."
PIED = "YopNext · Nesne ayarları"
BLOCS = [
 ('h2', "Ne işe yarar", 'but'),
 ('p', "Sahnendeki her nesnenin kendi ayarları vardır: adı, yeri, boyutu, görünümü, hareket biçimi. Hepsi sağdaki **{N:Réglages}** penceresindedir."),

 ('h2', "Pencereyi açmak", 'ouvrir'),
 ('ol', [
  "Sahnede bir nesneye ya da soldaki **{N:Objets de la scène}** listesinde adına dokun.",
  "Devamını görmek için parmağını pencerede kaydır. Bir bölümü kapatmak ya da açmak için sarı başlığa dokun.",
 ]),
 ('img', 'objet_1.jpg', "Üstte nesnenin adı. Altında {N:Place}, {N:Apparence}, {N:Comportement} ve {N:Variables} bölümleri"),
 ('tip', "Onaylanacak bir şey yok: her değişiklik sahnede hemen görünür."),

 ('h2', "Ad, resim ve etiket", 'nom'),
 ('ul', [
  "**Kalem**: adını değiştirir. Nesneyi kullanan düğümler kendiliğinden uyum sağlar.",
  "**Resim simgesi**: başka bir resim, 3D'de başka bir model seçer. Nesne yerini, ayarlarını ve düğümlerini korur.",
  "**Fırça** (2D'de): resmi [Rötuş](guide:retouche) aracıyla düzeltir.",
  "**{N:Tag}**: nesneleri bir grupta toplayan etiket, örneğin “düşman”. Böylece tek bir düğüm bütün grubu etkileyebilir.",
 ]),
 ('img', 'objet_3.jpg', "Resim simgesi yanıyor: şeritteki bir resme dokun, nesnenin resminin yerine geçer"),

 ('h2', "{N:Place}", 'place'),
 ('ul', [
  "**{N:Position}**: nesnenin ortasının yeri. X soldan sağa, Y aşağıdan yukarıya gider.",
  "**{N:Largeur, hauteur}**: boyut. Küçük **zincir** yanarken resim bozulmaz. Tek bir sayıyı değiştirmek için onu söndür.",
  "**{N:Rotation (degrés)}**: bir açı yaz ya da sürgüyü kaydır. 90 = çeyrek dönüş. 3D'de iki satır daha nesneyi eğer: [Taşı, döndür, eğ](guide:bandeau) rehberini okuyun.",
  "**Z** (2D'de): kim önde. En büyük sayı önde çizilir; + ve − onu bir adım değiştirir.",
 ]),
 ('tip', "Parmakla daha hızlı: taşımak için nesneyi, boyut için kareleri, döndürmek için yuvarlağı sürükle. Kutular kesin değerler içindir."),

 ('h2', "{N:Apparence}", 'apparence'),
 ('img', 'objet_2.jpg', "2D'de bir resmin {N:Apparence} bölümü"),
 ('ul', [
  "**{N:Visible}**: oyunun başında nesneyi gizlemek için işareti kaldır. **{N:Montrer}** düğümü onu gösterir.",
  "**{N:Fixé à l'écran}** (2D'de): kamera hareket etse bile nesne yerinde kalır. Skor ya da düğme için işaretle.",
  "**{N:Opacité}**: 100 % = normal, 0 % = artık görünmez.",
  "**{N:Miroir}** ve **{N:Tête en bas}** (2D'de): resmi ters çevirir.",
  "**{N:Animation au repos}**: birkaç animasyonu varsa, nesnenin hiçbir şey yapmazken oynattığı animasyon.",
  "**{N:Couleur}**: resmi boyar. Beyazda resim gerçek renklerini korur.",
 ]),

 ('h2', "Bir 3D nesne", 'trois-d'),
 ('img', 'objet_4.jpg', "Bir 3D şekil: genişliği, yüksekliği ve derinliği vardır"),
 ('ul', [
  "**{N:Position}** bölümünde X ve Z kutuları vardır. Yükseklik için sahnedeki **yeşil oku** sürükle.",
  "Bir şeklin (küp, top...) üç ölçüsü vardır. Bir modelde ise **{N:Taille (%)}** bulunur: 200 = iki kat büyük.",
  "**{N:Fait de l'ombre}**: çok sayıdaki küçük nesnelerde işareti kaldır, oyun daha akıcı olur.",
 ]),

 ('h2', "{N:Matières} (3D'de)", 'matieres'),
 ('p', "Resim simgesinin yanındaki **parlak topa** dokun. Solda nesneyi görürsün: parmağınla döndür, gündüz ya da gece nasıl göründüğüne bak."),
 ('img', 'objet_5.jpg', "Bir küpün malzemeleri"),
 ('ul', [
  "**{N:Modèle tout prêt}**: krom, altın, cam, kauçuk... Başlamanın en hızlı yolu budur.",
  "**{N:Brillance}** ve **{N:Métal}**: mattan aynaya kadar.",
  "**{N:Lumière propre}**: nesne karanlıkta bile parlar. **{N:Transparence}**: içinden görünür.",
  "Şekil için **{N:Forme simple}**, model için **{N:Comme dans le fichier}**: her şeyi eski hâline getirir.",
 ]),
 ('tip', "Bir şekilde malzeme yalnızca bu nesneyi değiştirir. Bir modelde, o modelle yapılmış bütün nesneleri değiştirir."),

 ('h2', "Motor, toz ve lastik izleri", 'moteur'),
 ('p', "**{N:Comportement}** bölümünde **{N:Son du moteur...}** düğmesine dokun, sonra bir motor seç: araba, kamyon, motosiklet, kart... Başka ayarlar da çıkar. **{N:▶ Écouter}** ve **{N:Accélérer}** sesi hemen dinletir."),
 ('img', 'objet_6.jpg', "Motor penceresi: ses oyun sırasında nesnenin hızını izler"),
 ('p', "3D'de **{N:Poussière et traces...}** tekerleklerin altına toprak, duman ya da kar, yere de izler ekler. **{N:Faire déraper}** oyunu başlatmadan sonucu gösterir."),
 ('img', 'objet_7.jpg', "Toz seçimi"),
 ('p', "Bu bölümün diğer ayarları [Davranış](guide:comportement) rehberindedir."),

 ('h2', "Bir hatayı geri almak", 'annuler'),
 ('p', "Ekranın üstünde, sekmelerin yanında iki ok vardır: **↶** son yapılanı geri alır, **↷** onu yeniden yapar (259 numaralı deneme sürümünden itibaren). **{N:Scène}** ve **{N:Nœuds}** sayfalarında, değişkenlerde ve hikâyelerde çalışırlar; art arda 60 kereye kadar."),
 ('p', "Her aracın (müzik, animasyon, parçacıklar…) kendi okları vardır. Silinen bir dosya (resim, ses…) geri gelmez."),

 ('h2', "Çalışmıyorsa", 'souci'),
 ('ul', [
  "**Nesne görünmüyor**: **{N:Visible}** işaretli mi, sonra **{N:Opacité}** 0 % olmasın diye bak.",
  "**Nesneyi başka bir nesne kapatıyor**: 2D'de ona daha büyük bir **Z** ver.",
  "**Resim bozuldu**: boyutu değiştirmeden önce zinciri yak.",
  "**Renk doğru değil**: resim boyanmıştır. Kendi renklerine dönmek için beyazı seç.",
  "**Açı oyun sırasında değişmiyor**: bu başlangıç açısıdır. Nesneyi döndürmek için **{N:Tourner}** düğümünü kullan.",
 ]),

 ('h2', "Daha ileri gitmek için", 'plus'),
 ('p', "Bir nesneye can ya da puan vermek için [Değişkenler](guide:variables) rehberini oku. Bütün sahneyi ayarlamak için [Sahne ayarları](guide:scene) rehberini oku."),
]
