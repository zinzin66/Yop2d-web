"""Guide « Créer un nœud avec un script » (YopNext), turc (mêmes blocs que fr.py). Traduit par Claude, pas relu."""
TITRE = "Betikle düğüm oluşturmak"
MENU = "Betikle düğüm oluşturmak"
SOUS_TITRE = "Kılavuz · adım adım, ekran görüntüleriyle"
DESCRIPTION = "YopNext'te küçük bir Lua betiğini düğüme dönüştürün: betiği yazın, denetleyin, “+” menüsünde bulun ve öteki düğümlere bağlayın."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext için, 199 numaralı deneme sürümünden itibaren. Ekran görüntüleri Fransızcadır."
PIED = "YopNext · betikle düğüm oluşturmak"
BLOCS = [
 ('h2', "Ne yapacağız?", 'but'),
 ('p', "Kahramanı iyileştiren küçük bir betik yazacağız, sonra onu herhangi bir düğüm gibi kullanacağız: bir kutusu ve iki çıkışı olan **Soigner** (iyileştir) düğümü. Bir kez yazıldıktan sonra herkes onu betiği hiç görmeden yerleştirebilir."),
 ('tip', "Başlamadan önce: başlangıç değeri 50 olan `sante` (sağlık) adlı bir oyun değişkeni oluşturun ({N:Nœuds} sayfası, {N:Variables} düğmesi, sonra {N:+ Variable}). Betik onu kullanır."),

 ('h2', "1. Betikler klasörünü açın", 'ouvrir'),
 ('ol', [
  "{N:Outils} menüsüne, sonra {N:Scripts...} satırına dokunun.",
 ]),
 ('img', 'menus/{langue}/outils.png', "{N:Outils} menüsü açık, {N:Scripts...} satırı görünüyor"),
 ('p', "{N:Assets} penceresi {N:Scripts} klasöründe açılır. Henüz betik yazılmadıysa klasör boştur."),
 ('img', 'noeud_script_2.jpg', "{N:Scripts} klasörü ve üstteki düğme sırası"),

 ('h2', "2. Betiği yazın", 'ecrire'),
 ('ol', [
  "**{N:Créer}** düğmesine dokunun, betiğin adını yazıp onaylayın: betik listede görünür. (219 numaralı deneme sürümünden önce adı yalnızca “Script” olur.)",
  "**{N:Modifier}** düğmesine dokunun: yazma penceresi klavyeyle birlikte açılır.",
  "Her şeyi silin, sonra aşağıdaki betiği yazın (ya da yapıştırın).",
  "**{N:Enregistrer}** düğmesine dokunun.",
 ]),
 ('tip', "Yazma penceresinde ↶ ve ↷ tuşları son yazdığınızı geri alır ve yineler, ↻ ise dik yazabilmeniz için ekranı döndürür (219 numaralı deneme sürümünden itibaren)."),
 ('code', 'soigner'),
 ('p', "İlk üç satır **başlıktır**. Betiği düğüme dönüştüren şey budur:"),
 ('ul', [
  "`-- node: Soigner`: düğümün “+” menüsündeki adı.",
  "`-- input: quantite = 10`: kartta, başlangıçta 10 değerinde bir **kutu**. Betikte `quantite` (miktar) değişkenidir.",
  "`-- outputs: soigne, deja_plein`: adı olan iki **çıkış** (iyileşti, zaten dolu). Hangisinin çalışacağını betik `return \"soigne\"` ya da `return \"deja_plein\"` ile seçer.",
 ]),

 ('h2', "3. Denetleyin", 'verifier'),
 ('p', "Listede betiğe dokunun. Alttaki satır YopNext'in ne anladığını söyler: “Soigner” düğümü, 1 kutu, 2 çıkış, düğümlerin “+” menüsü. Bir hata varsa, hatanın ne olduğunu ve hangi satırda bulunduğunu belirtir."),
 ('img', 'noeud_script_3.jpg', "Betik bir düğüm olarak tanındı: 1 kutu, 2 çıkış"),
 ('tip', "Düğümün adı dosya adından değil, `-- node:` satırından gelir. Yine de {N:Renommer} ile dosyaya anlaşılır bir ad verebilirsiniz."),

 ('h2', "4. Düğümü bulun", 'trouver'),
 ('ol', [
  "**{N:Nœuds}** sayfasını açın ve **+** düğmesine dokunun.",
  "{N:Chercher :} alanına “soi” yazın. Düğümünüz {N:Jeu et scènes} grubunda da bulunur.",
 ]),
 ('img', 'noeud_script_4.jpg', "“soi” araması: iki “Soigner” düğümü"),
 ('att', "Fransızca ekranda **iki** “Soigner” düğümü var! Listedeki **yeşil** olan sizin betiğinizdir. **Mavi** olan ise YopNext'in hazır düğümüdür (Puan ve En fazla kutuları vardır; Türkçe düzenleyicide adı “İyileştir”dir). Yeşil olanı seçin. Karışıklığı önlemek için düğümlerinize YopNext'te bulunmayan adlar verin."),
 ('p', "Yerleştirilen kartta ilk menü nesneyi seçer (betikteki adı `self`), ardından **quantite** kutusu gelir. Sağda üç çıkış vardır: **soigne**, **deja_plein** ve **{N:ensuite}**."),

 ('img', 'noeud_script_5.jpg', "“Soigner” kartınız: quantite kutusu ile soigne, deja_plein ve {N:ensuite} çıkışları"),

 ('h2', "5. Öteki düğümlere bağlayın", 'relier'),
 ('ol', [
  "**{N:Au démarrage}** düğümünü yerleştirin ve **Soigner** düğümüne bağlayın.",
  "**soigne** çıkışını, şunu yazan bir **{N:Afficher}** düğümüne bağlayın: “İyileşti! Sağlık: {sante}”.",
  "**deja_plein** çıkışını, şunu yazan başka bir **{N:Afficher}** düğümüne bağlayın: “Zaten turp gibi”.",
  "**{N:▶  Jouer}** düğmesine dokunun: sağlık 50'den 60'a çıkar ve mesaj bunu söyler.",
 ]),
 ('tip', "Karttaki **quantite** kutusunu değiştirin (örneğin 60): sağlık en çok 100'e çıkar ve bir sonraki sefer **deja_plein** çıkışı çalışır."),

 ('h2', "6. Menülü kutular", 'cases'),
 ('tip', "219 numaralı deneme sürümünden itibaren."),
 ('p', "Bir kutuya illa sayı yazılması gerekmez. Kartın ne göstereceğini `=` işaretinden sonra yazdığınız şey belirler:"),
 ('ul', [
  "`-- input: cible = object`: sahnedeki **nesnelerin menüsü**. Betik nesnenin kendisini alır: `cible.x`, `cible:hide()`… (hiçbir şey seçilmediyse `nil`).",
  "`-- input: actif = yes` (ya da `no`): **Evet / Hayır** menüsü. Betik `true` ya da `false` alır.",
  "`-- input: mode = lent | vite`: bir **seçenek listesi**. Betik seçilen metni alır.",
  "`-- input: compteur = variable`: **değişkenler menüsü**. Betik değişkenin adını alır: `get(compteur)`, `set(compteur, 5)`.",
 ]),
 ('code', 'viser'),
 ('tip', "Kutuya bağlanan yeşil bir düğüm her zaman menünün önüne geçer."),

 ('h2', "Akılda tutulacak kurallar", 'regles'),
 ('ul', [
  "**En çok 4 kutu** (dört `-- input:` satırı; 220 numaralı deneme sürümünden önce 2). Bir kutuya sayı ya da formül yazılabilir; ilk ikisine yeşil bir düğüm de bağlanabilir.",
  "**En çok 2 çıkış**, ayrıca “{N:ensuite}”.",
  "`-- outputs:` satırı yoksa düğümün, sıradan bir eylem gibi, tek çıkışı olur.",
  "Betik hiçbir şey döndürmezse (`return` yoksa) yalnızca “{N:ensuite}” çalışır.",
  "Başlığı sonradan değiştirirseniz, yerleştirilmiş kartlar kendiliğinden güncellenir (219 numaralı deneme sürümünden itibaren; daha önce kartı silip yeniden yerleştirmek gerekir).",
  "Betik var olmayan bir değişken kullanırsa (burada `sante`), bir şerit sorunun hangi satırda olduğunu söyler ve oyun devam eder.",
 ]),

 ('h2', "Daha fazlası", 'plus'),
 ('p', "Bir betik, düğüm başlığı olmadan da **değer verebilir**: yeşil **{N:Valeur d'un script}** düğümünü yerleştirin ve betiği seçin; değeri, betiğin `return` ile döndürdüğü şeydir."),
 ('code', 'vert'),
 ('p', "Bir betiğin anladığı bütün komutlar [YopNext'te betikler](guide:scripts) kılavuzundadır."),
]
