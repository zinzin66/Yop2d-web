"""Guide des scripts (YopD), turc (mêmes blocs que fr.py). Traduit par Claude, pas relu."""
TITRE = "YopD'de betikler"
SOUS_TITRE = "Kılavuz · düğümlerden daha ileri"
DESCRIPTION = "YopD'de küçük betikler yazmak: betik oluşturmak, onu bir düğümden çalıştırmak, değişkenler, nesneler, joystick, kamera ve bir betiği düğüme dönüştürmek."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopD için, 202 numaralı deneme sürümünden itibaren. Betikler isteğe bağlıdır: YopD'nin tamamı tek satır yazmadan kullanılabilir."
TABLE = ("Yazdığınız", "Ne yapar?")
PIED = "YopD · betik kılavuzu"
BLOCS = [
 ('h2', "Betik nedir?", 'quoi'),
 ('p', "Betik, YopD'ye satır satır komut veren kısa bir metindir. Düğümlerle aynı işi yapar, ama bir sürü kart yerine birkaç satırla. Komutlar her dilde olduğu gibi, **İngilizce** yazılır."),
 ('p', "Betikler ve düğümler **birlikte** çalışır: düğüm bir betiği çalıştırır, betik düğümlerle aynı değişkenleri okur ve değiştirir. Hatta bir betik, herkesin metni görmeden yerleştirebileceği bir düğüme dönüşebilir."),
 ('tip', "Hepsini ezberlemenize gerek yok: YopD'de {N:Outils} → {N:Aide} → {N:Scripts (aide)...} bütün komutları kısa birer açıklamayla listeler."),

 ('h2', "1. İlk betiğinizi oluşturun", 'creer'),
 ('ol', [
  "{N:Outils} → {N:Scripts...} yolunu izleyin: {N:Assets} penceresi **{N:Scripts}** klasöründe açılır.",
  "**{N:Créer}** düğmesine dokunun: listede örnek bir betik belirir.",
  "**{N:Modifier}** düğmesine dokunun: yazma penceresi klavyeyle birlikte açılır. Klavyenin üstündeki sırada işe yarayan işaretler vardır: ( ) \" = + − …",
  "Örneği silip aşağıdaki satırı yazın, sonra **{N:Enregistrer}** düğmesine dokunun.",
 ]),
 ('code', 'premier'),
 ('p', "Listede bir betiğe dokunduğunuzda YopD onu yeniden okur: ya doğru yazıldığını söyler ya da hatayı ve satır numarasını gösterir."),
 ('h2', "Telefonda dik yazmak", 'debout'),
 ('p', "Yazma penceresinin üstünde 3 tuş vardır: **↶** son yazdığınızı geri alır, **↷** yineler, **↻** ise **dik** yazabilmeniz için ekranı döndürür (219 numaralı deneme sürümünden itibaren). Dik ekran daha uzundur: daha çok satır görürsünüz ve klavye daha az yer kaplar; telefonda bu çok daha rahattır. Pencereyi kapatınca ekran kendiliğinden yeniden yatay olur."),
 ('video', 'uVZj8gs9XNE', "Video: betiği dik yazmak için ↻ tuşu"),
 ('img', 'scripts_ecrire_couche.jpg', "Yatay yazma penceresi, üstte ↶ ↷ ↻ (ekran görüntüsü Fransızcadır)"),
 ('img', 'scripts_ecrire_debout.jpg', "↻ tuşundan sonra aynı betik: ekran dik"),
 ('tip', "**{N:Fermer}** düğmesi çalışmanızı yanlışlıkla asla kaybettirmez: metin değiştiyse YopD kapatmadan önce “{N:Fermer sans enregistrer ?}” diye sorar."),

 ('h2', "2. Bir düğümden çalıştırın", 'lancer'),
 ('ol', [
  "**{N:Nœuds}** sayfasını açın.",
  "**{N:Au démarrage}** düğümünü, sonra **{N:Lancer un script}** düğümünü ({N:Jeu et scènes} grubu) yerleştirin ve ikisini bağlayın.",
  "Kartta **ilk menü** bir nesne, **ikincisi** ise betiği seçer.",
  "Oyunu başlatın: “Hello!” (Merhaba!) şeridi görünür.",
 ]),
 ('tip', "İlk menüde seçilen nesnenin betikteki adı **`self`** olur. Bu, “betiğin üzerinde çalıştığı nesne” demektir."),

 ('h2', "3. Değişkenler", 'variables'),
 ('p', "Bir oyun ya da sahne değişkeni, düğümlerde olduğu gibi **adıyla** yazılır. Betik onu değiştirirse “Puan: {score}” gibi metinler ve düğümler bunu hemen görür. `local` sözcüğü yalnızca betikte var olan bir değişken oluşturur."),
 ('code', 'variables'),
 ('p', "Adda boşluk ya da ş, ğ, ı gibi özel bir harf varsa `get(\"my name\")` ve `set(\"my name\", 5)` kullanın."),

 ('h2', "4. Nesneler", 'objets'),
 ('p', "`self`, düğümdeki nesnedir. `object(\"Door\")` bir nesneyi adıyla bulur, `objects(\"enemy\")` ise bu etiketi taşıyan bütün nesneleri verir. Noktadan sonra istediğinizi okur ya da değiştirirsiniz: konum, açı, boyut, görünürlük, metin…"),
 ('code', 'objets'),
 ('p', "Konumlar ve boyutlar, düğümlerde olduğu gibi **metre** cinsindendir (resimdeki 100 piksel = 1 metre)."),

 ('h2', "5. Kısa betik ya da süren betik", 'dure'),
 ('p', "Sıradan bir betik işini **bir kerede** yapar ve biter. **Her karede** bir şey yapmak için (dönmek, ilerlemek, gözetlemek) `update` adlı bir fonksiyon yazın. YopD onu tekrar tekrar çağırır; `dt`, önceki kareden bu yana geçen süredir."),
 ('code', 'update'),
 ('p', "Süren bir betik, **{N:Arrêter un script}** düğümüyle, betiğe yazılan `stop()` komutuyla, nesnesi yok edilince ya da sahne değişince durur."),

 ('h2', "6. Beklemek", 'attendre'),
 ('p', "`wait(1)` betiği 1 saniye uyutur. Oyun bu arada devam eder. Sonra betik bir sonraki satırdan sürer: geri sayım ya da küçük bir sahneleme için kullanışlıdır."),
 ('code', 'wait'),
 ('att', "`wait`, `update` içinde de yeşil bir düğümde de çalışmaz: YopD bunu bir şeritle söyler."),

 ('h2', "7. Joystick, parmak ve düğmeler", 'manette'),
 ('p', "Betik, joysticki `joystick_x` ve `joystick_y` ile (−1 ile 1 arası), parmağı `touch_x`, `touch_y` ve `touching` ile, cihazın eğimini `tilt_x` ve `tilt_y` ile okur. `button(\"jump\")` bir oyun düğmesine basılı tutulup tutulmadığını söyler: `\"left\"`, `\"right\"`, `\"jump\"` ya da `\"action\"`."),
 ('code', 'manette'),
 ('tip', "Bir betik kullanır kullanmaz joystick ve düğmeler ekranda kendiliğinden görünür."),

 ('p', "219 numaralı deneme sürümünden itibaren betik, **parmağın altında hangi nesnenin olduğunu** da bilir: `self.touched` parmağın nesnenin üzerinde olup olmadığını söyler, `touched_object` dokunulan nesneyi verir (yoksa `nil`), `object_at(x, y)` ise bir yerde bulunan nesneyi verir. Aynı sözcükler formüllerde de çalışır; ayrıca **{N:Si le doigt est sur l'objet}** ve **{N:Objet sous le doigt}** düğümleri vardır. 220 numaralı deneme sürümünden itibaren, bir nesne üzerinde çalışan betikte `on_tap()` fonksiyonu da olabilir: parmak o nesneye değdiği anda bir kez çalışır."),
 ('code', 'doigt'),

 ('h2', "8. Kamera, zıplama, itme", 'camera'),
 ('p', "`camera(self)` kameraya nesneyi takip ettirir, `camera(0, 0)` onu bir yere koyar, `camera()` sabit bırakır. `zoom` yakınlaştırmayı ayarlar, `shake` ekranı sallar. `self:jump(2)` nesneyi zıplatır, `self:push(90, 5)` ise iter (açı, kuvvet): aynı adlı düğümlerin yaptığını birebir yaparlar."),
 ('code', 'camera'),

 ('h2', "9. Betik düğüme dönüşüyor", 'noeud'),
 ('p', "Bir betik **başlıkla** başlıyorsa, düğümlerin “+” menüsünde turkuaz renkte kendiliğinden görünür. Yeni başlayan biri onu metni hiç görmeden, herhangi bir düğüm gibi yerleştirebilir."),
 ('code', 'noeud'),
 ('ul', [
  "`-- node: Heal hero`: düğümün adı (Heal hero = iyileştir).",
  "`-- input: amount = 10`: kartta, başlangıç değeriyle bir **kutu**. Betikte bu adı taşıyan bir değişkendir. En çok dört kutu olur (220 numaralı deneme sürümünden önce iki).",
  "`-- outputs: healed, already_full`: adı olan iki **çıkış**. Betik `return \"healed\"` ile seçer. “{N:ensuite}” dışında en çok iki çıkış olur.",
 ]),
 ('tip', "Adları siz seçersiniz, hangi dilde isterseniz: yalnızca komutlar (`return`, `wait`, `show`…) olduğu gibi kalır. Aynı adı her yerde aynı yazın; en kolayı boşluksuz ve ç, ş, ğ gibi harfler olmadan yazmaktır."),
 ('p', "Betik, yeşil bir düğüme **değer de verebilir**. Yeşil **{N:Valeur d'un script}** düğümünü yerleştirin ve betiği seçin: değeri, betiğin `return` ile döndürdüğü şeydir."),
 ('code', 'vert'),
 ('att', "Yeşil düğüm, değeri her istendiğinde betiği **baştan yeniden okur**, tek seferde: orada `update` çağrılmaz ve `local` değişkenler yeniden sıfırdan başlar. {N:Lancer un script} ile başlatılan bir betiğin değişkenlerini de görmez: her çalıştırmanın kendi değişkenleri vardır. `update` içinde hesaplanan bir değeri düğümlere vermek için onu bir oyun ya da sahne değişkenine yazın ({N:Variables} penceresinde oluşturulmuş): düğümler onu doğrudan okur."),
 ('code', 'partager'),

 ('h2', "10. Çalışmadığında", 'erreurs'),
 ('ul', [
  "Bir yazım hatası oyunu asla bozmaz: bir şerit **hangi betikte**, **hangi satırda** ve neden hata olduğunu söyler, sonra oyun devam eder.",
  "Hiç bitmeyen bir betiği YopD kendisi durdurur.",
  "`print(n)` oyun sırasında {N:Variables} penceresinin günlüğüne bir değer yazar: neler olduğunu anlamak için kullanışlıdır.",
  "Bir betik dosyalara ya da telefona dokunamaz: yalnızca oyunu yönetir.",
 ]),

 ('h2', "11. Eksiksiz bir örnek", 'exemple'),
 ('p', "YopD'nin ana sayfasında, **{N:Exemples}** sekmesinde **Çiçek yağmuru (betikler)** projesini açın: 3 düğüm ve satır satır açıklanmış 2 betikten oluşan küçük, eksiksiz bir oyun. Betikleri okumak için {N:Assets} penceresinin {N:Scripts} klasörünü açın, sonra bir sayıyı değiştirip ne olduğuna bakın."),

 ('h2', "Bütün komutlar", 'ordres'),
 ('ordres',),
]
ORDRES = {
 'bases': "Temeller", 'jeu': "Oyun", 'objets': "Nesneler", 'camera': "Kamera",
 'o_note': "Kendinize bir not: YopD onu okumaz", 'o_local': "Yalnızca betiğe ait bir değişken", 'o_var': "Oyun ya da sahne değişkeni",
 'o_get': "Aynısı, adıyla (boşluk, özel harfler)", 'o_if': "Eğer… değilse", 'o_for': "10 kez tekrarla", 'o_tap': "Nesneye dokunulunca (deneme 220)", 'o_update': "Her karede",
 'o_wait': "1,5 saniye bekle, sonra devam et", 'o_stop': "Bu betiği durdur", 'o_random': "1 ile 6 arasında rastgele bir sayı",
 'o_time': "Oyunun başından beri geçen saniye", 'o_calc': "Bir YopD formülü", 'o_joy': "Joystick, −1 ile 1 arası", 'o_touch': "Parmak nerede; ekrana değiyor mu?", 'o_touched_object': "Parmağın altındaki nesne; bu yerdeki nesne (deneme 219)",
 'o_tilt': "Cihazın eğimi", 'o_button': "Bu oyun düğmesi basılı mı?",
 'o_message': "2 saniyelik bir şerit", 'o_show': "Büyük bir metin; onu sil", 'o_print': "Günlüğe yaz",
 'o_sound': "Ses çal (adı ya da 1 ile 4 arası)", 'o_music': "Müzik çal; durdur", 'o_scene': "Bir sahneye git",
 'o_call': "“{N:Quand on appelle}” olayını tetikle", 'o_run': "“Düğümlerim”den birini çalıştır",
 'o_self': "Düğümde seçilen nesne", 'o_other': "Temastan sonra, öteki nesne", 'o_object': "Adıyla bir nesne",
 'o_objects': "Bu etiketteki bütün nesneler; bütün nesneler", 'o_create': "Nesnenin bir kopyası", 'o_pos': "Konumu",
 'o_taille': "Genişliği, yüksekliği", 'o_size': "Ölçeği (1 = normal), açısı", 'o_opacity': "Opaklığı (0 ile 100 arası); görünür mü, değil mi",
 'o_text': "Metni, etiketi, adı", 'o_life': "Canı; nesnenin bir değişkeni", 'o_speed': "Hızı",
 'o_touches': "Bu iki nesne birbirine değiyor mu?", 'o_touched': "Parmak üzerinde mi? (deneme 219)", 'o_push': "İt (açı, kuvvet); zıpla", 'o_destroy': "Yok et; hâlâ var mı?",
 'o_camera': "Kamera nesneyi takip eder; bir yere konur; sabit kalır", 'o_camxy': "Kameranın bulunduğu yer", 'o_zoom': "Yakınlaştır; salla (saniye)",
}
