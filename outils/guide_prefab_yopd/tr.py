"""Guide « Prefab » (YopNext), en turc. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "YopNext'te prefab oluşturmak"
MENU = "Prefab"
SOUS_TITRE = "Rehber · ekran görüntüleriyle"
DESCRIPTION = "YopNext'te prefab, tek bir nesneye dönüştürülmüş bir sahnedir: adıyla birlikte bir karakter, bir düşman, bir düğme... Bir kez yapılır, düğümleriyle birlikte her yere konur."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext için, 254 numaralı deneme sürümünden itibaren. Ekran görüntüleri Fransızcadır."
PIED = "YopNext · prefab'lar"
BLOCS = [
 ('h2', "Ne işe yarar", 'but'),
 ('p', "**Prefab**, başka bir sahneye **tek bir nesne gibi** koyduğun küçük bir sahnedir. Düşmanını, düğmeni ya da karakterini **yalnızca bir kez** yaparsın, sonra istediğin kadar koyarsın. Resimleri, metinleri, düğümleri ve değişkenleri de onunla gelir."),
 ('p', "Bu rehberdeki örnek: başının üstünde adı yazan bir karakter. Karakter hareket edince adı da onu izler."),

 ('h2', "1. Prefab'ın sahnesini hazırla", 'preparer'),
 ('ol', [
  "Ekranın üstündeki sahne adına dokun: **{N:Scènes}** penceresi açılır. **{N:+ Scène 2D}** düğmesine dokun.",
  "**{N:Renommer...}** düğmesine dokun ve açık bir ad ver, örneğin “player”: prefab'ın adı bu olacak.",
  "Bu sahneye önce **karakteri**, sonra başının üstüne **metni** koy. Gerekirse düğüm ekle.",
  "**{N:Scènes}** penceresini yeniden aç, sahneni seç ve **{N:→ Prefab}** düğmesine dokun. Bu kadar.",
 ]),
 ('img', 'prefab_1.jpg', "“player” sahnesi ve {N:Scènes} penceresi: {N:→ Prefab} düğmesi sağda"),
 ('att', "Karakteri **ilk olarak** koy. Sahnenin ilk nesnesi öncüdür: oyun sırasında diğerlerinin hepsi onu izler."),

 ('h2', "2. Prefab'ı oyununa koy", 'poser'),
 ('ol', [
  "Oyununun sahnesini aç ve **{N:+ Ajouter...}** düğmesine dokun.",
  "**{N:Prefabs}** grubunda **{N:Prefab (une scène posée ici)}** satırını seç, sonra **{N:Ajouter}** düğmesine dokun.",
  "Altta tüm prefab'larinin olduğu bir şerit açılır. Seninkine dokun: görünümün ortasına, oradakilerin önüne gelir.",
 ]),
 ('img', 'prefab_2.jpg', "Ekleme penceresindeki {N:Prefabs} grubu"),
 ('img', 'prefab_3.jpg', "Altta prefab şeridi. Listede “player” tek bir satırdır"),

 ('h2', "3. Tek bir blok", 'bloc'),
 ('p', "Konan prefab **tek bir nesne** gibi davranır. Çevresinde turuncu bir çerçeve vardır. Onu sürükler, döndürür ya da büyütürsen içindeki her şey onu izler."),
 ('img', 'prefab_4.jpg', "Açılmış “player” bloğu: resmi ve metni altında sıralanır"),
 ('ul', [
  "Satırın sonundaki **küçük “+”** içindeki nesneleri gösterir, “−” onları kapatır. Birini **tek başına** ayarlamak ya da taşımak için ona dokun.",
  "**{N:Dupliquer}** prefab'ı düğümleriyle birlikte hemen yanına bir kez daha koyar.",
  "**{N:Supprimer}** bloğun tamamını kaldırır.",
  "**{N:Défaire}** bloğu dağıtır: nesneleri yeniden sıradan nesneler olur.",
 ]),

 ('h2', "4. Oyun sırasında", 'jeu'),
 ('p', "**{N:En jeu : ensemble}** düğmesi zaten ayarlıdır: karakter ilerleyince adı da onunla ilerler, **hiç düğüm gerekmez**."),
 ('img', 'prefab_5.jpg', "Oyun çalışıyor: ad karakterin üstünde kalıyor"),
 ('p', "Her nesne kendi başına mı hareket etsin? Bu düğmeye dokun: **{N:En jeu : libres}** olur."),
 ('att', "Nesneler ilk nesnenin **yer değiştirmelerini** izler. O, oyun sırasında döner ya da boyut değiştirirse diğerleri bunu yapmaz."),

 ('h2', "5. Prefab'ı değiştir", 'modifier'),
 ('p', "Sahnesini aç, istediğini değiştir, hepsi bu: prefab'ı bir sonraki koyuşunda güncel olur."),
 ('att', "**Önceden konmuş** kopyalar değişmez. Yeni sürüm için onları sil ve prefab'ı yeniden koy."),

 ('h2', "Birkaç fikir", 'idees'),
 ('ul', [
  "**Bir karakter ve canı**: “life” değişkenini göstermek için metne `{life}` yaz. Sayı başının üstünde kalır.",
  "**Bir düşman**: resmi ve onu yürüten düğümler. Bölümüne on kez koy.",
  "**Bir menü düğmesi**: arka plan, metin ve sahneyi değiştiren düğüm, tüm ekranların için hazır.",
 ]),

 ('h2', "Çalışmazsa", 'souci'),
 ('ul', [
  "**Nesneler ayrı ayrı hareket ediyor**: bu prefab 254 numaralı deneme sürümünden önce konmuş. Nesnelerini sil ve onu yeniden koy.",
  "**Prefab şeritte gri görünüyor**: 2B prefab 2B sahneye, 3B prefab 3B sahneye konur.",
 ]),

 ('h2', "Daha ileri gitmek için", 'plus'),
 ('p', "Karakterine [Animasyon aracıyla](guide:animation) can ver ya da adını [Metin penceresiyle](guide:texte) güzelleştir."),
]
