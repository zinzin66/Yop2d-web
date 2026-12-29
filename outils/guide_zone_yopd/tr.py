"""Guide « Zone de contact » (YopNext), langue tr. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Bir nesnenin temas alanını ayarlamak"
MENU = "Temas alanı"
SOUS_TITRE = "Rehber · ekran görüntüleriyle"
DESCRIPTION = "YopNext'te Temas alanı aracı, bir resmin diğerlerine gerçekten nerede değdiğini belirler: dikdörtgen, daire, otomatik kontur ya da elle konan noktalar. Çizimin çevresindeki boşlukta temas olmaz artık."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext için, 286 numaralı deneme sürümünden itibaren."
PIED = "YopNext · Temas alanı"
BLOCS = [

 ('h2', "Ne işe yarar", 'but'),
 ('p', "Bir resim her zaman dikdörtgendir ama çizimin onu tamamen doldurmaz. **Temas alanı** gerçekten değen kısımdır: top çizimde durur, çevresindeki boşlukta değil. Artık karakterinin arkasına görünmez bir daire saklaman gerekmez."),

 ('h2', "1. Aracı açmak", 'ouvrir'),
 ('p', "Üç yol var, hepsi aynı ekrana çıkar (yalnızca 2D):"),
 ('ul', [
  "Bir nesneden: nesneye dokun, sonra **{N:Réglages}** penceresinin üstündeki, köşelerinde noktalar olan simgeye dokun. **{N:Zone de contact...}** düğmesi **{N:Comportement}** bölümünde de var.",
  "Menüden: **{N:Outils}**, sonra **{N:Zone de contact...}**.",
  "Resimlerinden: **{N:Outils}**, **{N:Assets...}**, bir resme dokun, sonra **{N:Zone}**.",
 ]),
 ('img', 'zone_1.jpg', "Sağ üstteki simge ve {N:Comportement} bölümündeki {N:Zone de contact...} düğmesi"),

 ('h2', "2. Bir şekil seçmek", 'forme'),
 ('ul', [
  "**{N:Rectangle}**: beyaz daireleri çek. **{N:Serrer sur le dessin}** hemen doğru boyutu verir.",
  "**{N:Rond}**: top ya da yuvarlak bir karakter için en iyi seçim.",
  "**{N:Automatique}**: YopNext çizimin konturunu izler, saydam kısmı almaz. **{N:Simple}**, **{N:Moyen}** ya da **{N:Précis}** inceliği ayarlar.",
  "**{N:À la main}**: noktaları kendin koyarsın.",
 ]),
 ('img', 'zone_2.jpg', "{N:Automatique} L biçimindeki çizimi izledi: boş köşe artık sayılmıyor"),
 ('tip', "Kaydetmek gerekmez: her şey hemen saklanır. Hata mı yaptın? **↶** simgesine dokun."),

 ('h2', "3. Noktaları elle koymak", 'points'),
 ('p', "**{N:Automatique}** ile başla, sonra **{N:Retoucher les points}** düğmesine dokun: sana yalnızca düzeltmek kalır."),
 ('ul', [
  "Taşımak için bir noktayı sürükle.",
  "Yeni bir nokta eklemek için iki nokta arasındaki küçük **+** işaretine dokun.",
  "Bir nokta seç, sonra **{N:Enlever le point}** düğmesine dokun.",
  "İki parmakla yakınlaştırıp daha hassas çalışabilirsin.",
 ]),
 ('img', 'zone_3.jpg', "Turuncu nokta, o an taşınan noktadır"),

 ('h2', "4. Tüm resimler mi, tek nesne mi?", 'qui'),
 ('p', "Alan resimle birlikte saklanır: onu gösteren bütün nesneler kullanır, bu **{N:Cette image partout}** seçeneğidir. Aracı bir nesneden açarsan **{N:Cet objet seulement}** seçebilirsin: diğerleri değişmez."),

 ('h2', "5. Oyunu başlatmadan denemek", 'essayer'),
 ('p', "**{N:Essayer}** düğmesine dokun, sonra turuncu topu çizimine sürükle: YopNext değip değmediğini söyler. **{N:Faire tomber des balles}** topların üzerinde nasıl yuvarlandığını gösterir."),
 ('img', 'zone_4.jpg', "Turuncu top alanın üzerinde: değiyor"),

 ('h2', "Bilmende yarar var", 'savoir'),
 ('ul', [
  "**Platform karakteri**: daire ya da dikdörtgen daha iyidir. Hassas konturla küçük köşelere takılabilir.",
  "**Animasyonlu karakter**: tek bir alan bütün resimleri için geçerlidir.",
  "**Yeni resim**: ilk kez koyduğunda YopNext çizimin çevresine sıkı bir dikdörtgen yerleştirir. Projende zaten kullanılan resimler değişmez.",
  "**Parmak**: **{N:Au clic sur un objet}** her zaman resmin tamamında çalışır.",
 ]),

 ('h2', "Çalışmazsa", 'souci'),
 ('ul', [
  "**İçinden geçiliyor**: nesne **{N:Décor (traversable)}** olarak ayarlı. **{N:Comportement}** bölümünde **{N:Solide (ne bouge pas)}** seç.",
  "**Temasta hiçbir şey olmuyor**: alan yalnızca şekli verir. Bir şeyi başlatan **{N:Quand se touchent}** düğümüdür.",
 ]),

 ('h2', "Daha fazlası için", 'plus'),
 ('p', "[Davranış](guide:comportement) ile nesnenin nasıl hareket ettiğini seç ya da [Rötuş](guide:retouche) ile resminin arka planını sil."),
]
