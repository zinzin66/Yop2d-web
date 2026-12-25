"""Page « Les bases avec les nœuds » (YopD), langue : tr. Mini fiches de quelques nœuds. Mise en forme : voir outils/generer_yopd.py ; recettes et images : recettes.py."""
TITRE = "Düğümlerle temel bilgiler"
MENU = "Düğümlerle temel bilgiler"
SOUS_TITRE = "Mini kartlar: bir resim, birkaç düğüm, ayarlar. Hepsi bu."
DESCRIPTION = "YopD'ye yeni başlayanlar için mini kartlar: nesne hareket ettirme, zıplama, skor, can, sahne değiştirme, ses çalma… Bağlı düğümlerin resmi ve ayarları."
DEPUIS = "**btn1**, **player**, **coin**… adları örnektir: kendi nesnelerinin adlarını kullan."
PIED = "YopD · Düğümlerle temel bilgiler"
BLOCS = [
 ('ul', [
  "[Bir nesneyi düğmeyle hareket ettirmek](#deplacer-bouton)",
  "[Basılı tutarken ilerlemek](#tenir)",
  "[Düğmeyle zıplamak](#sauter)",
  "[Skoru göstermek](#afficher-score)",
  "[Altın toplamak](#ramasser)",
  "[Can kaybetmek](#perdre-vie)",
  "[Can kalmayınca yeniden başlamak](#recommencer)",
  "[Skor 10 olunca bir şey yapmak](#score-10)",
  "[Sahne değiştirmek](#changer-scene)",
  "[Bir nesneyi gizlemek ve göstermek](#cacher-montrer)",
  "[Ses çalmak](#jouer-son)",
  "[Bekleyip sonra bir şey yapmak](#attendre)",
 ]),

 ('h2', "Bir nesneyi düğmeyle hareket ettirmek", 'deplacer-bouton'),
 ('p', "**btn1** düğmesine her dokunuşta **player** bir metre sağa gider."),
 ('img', 'bases/{langue}/deplacer_bouton.png', "{N:Au clic sur un objet} → {N:Déplacer de}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: seç: **btn1**.",
  "**{N:Déplacer de}**: seç: **player**, **{N:X en plus}** = 1, **{N:Y en plus}** = 0.",
 ]),
 ('tip', "Sola: X = -1. Yukarı: X = 0 ve Y = 1. Mesafeler metre cinsindendir: 10 yazarsan nesne hemen ekrandan çıkar."),

 ('h2', "Basılı tutarken ilerlemek", 'tenir'),
 ('p', "Parmak **btn1** üzerinde kaldıkça **player** ilerler, parmak kalkınca durur."),
 ('img', 'bases/{langue}/tenir.png', "{N:Au clic sur un objet} → {N:Avancer} · {N:Fin de clic sur un objet} → {N:Arrêter}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: seç: **btn1**.",
  "**{N:Avancer}**: seç: **player**, 3 m/s.",
  "**{N:Fin de clic sur un objet}**: seç: **btn1**.",
  "**{N:Arrêter}**: seç: **player**.",
 ]),
 ('tip', "Bunlar iki ayrı küçük zincirdir. Sola gitmek için -3 yaz."),

 ('h2', "Düğmeyle zıplamak", 'sauter'),
 ('p', "**btn1** düğmesine her dokunuşta **player** zıplar."),
 ('img', 'bases/{langue}/sauter.png', "{N:Au clic sur un objet} → {N:Sauter}"),
 ('ul', [
  "**Önce**: **player** davranışı **{N:Tombe (gravité)}**, zeminin davranışı **{N:Solide (ne bouge pas)}** olmalı.",
  "**{N:Au clic sur un objet}**: seç: **btn1**.",
  "**{N:Sauter}**: seç: **player**, 2 m.",
 ]),
 ('tip', "**{N:Personnage de plateforme}** [davranışında](guide:comportement) zıplama düğmesi zaten vardır: düğüm gerekmez."),

 ('h2', "Skoru göstermek", 'afficher-score'),
 ('p', "**btn1** düğmesine her dokunuş 1 puan ekler, ekrandaki yazı kendiliğinden güncellenir."),
 ('img', 'bases/{langue}/afficher_score.png', "{N:Au clic sur un objet} → {N:Ajouter à variable}"),
 ('ul', [
  "**Önce**: 0'dan başlayan tam sayı türünde bir **score** değişkeni oluştur ([nasıl yapılır](guide:variables)).",
  "**{N:Texte}**: bir **{N:Texte}** nesnesi koy ve içine `Score: {score}` yaz. Oyun sırasında `{score}` sayıya dönüşür. Bunun için düğüm gerekmez!",
  "**{N:Au clic sur un objet}**: seç: **btn1**.",
  "**{N:Ajouter à variable}**: seç: **score**, **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "Bu, bütün değişkenlerinle çalışır, örneğin `Lives: {lives}`."),

 ('h2', "Altın toplamak", 'ramasser'),
 ('p', "**player** bir altına dokununca altın kaybolur ve skor 1 artar. Bu 3 düğüm bütün altınlar için yeterlidir."),
 ('img', 'bases/{langue}/ramasser.png', "{N:Quand touche un tag} → {N:Détruire} → {N:Ajouter à variable}"),
 ('ul', [
  "**Önce**: her altının ayarlarında **{N:Tag}** kutusuna **coin** yaz. Bu, birkaç nesnenin ortak etiketidir.",
  "**{N:Quand touche un tag}**: seç: **player**, **{N:Tag}** = **coin**.",
  "**{N:Détruire}**: seç: **{N:L'objet concerné}**. Bu, az önce dokunulan altındır.",
  "**{N:Ajouter à variable}**: seç: **score**, **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "Ses eklemek için sona **{N:Jouer un son}** düğümünü bağla."),

 ('h2', "Can kaybetmek", 'perdre-vie'),
 ('p', "**player** bir düşmana dokununca bir can kaybeder."),
 ('img', 'bases/{langue}/perdre_vie.png', "{N:Quand touche un tag} → {N:Ajouter à variable}"),
 ('ul', [
  "**Önce**: 3'ten başlayan bir **lives** değişkeni oluştur ve her düşmanın **{N:Tag}** kutusuna **enemy** yaz.",
  "**{N:Quand touche un tag}**: seç: **player**, **{N:Tag}** = **enemy**.",
  "**{N:Ajouter à variable}**: seç: **lives**, **{N:Combien en plus}** = -1.",
 ]),
 ('tip', "Can kazanmak için -1 yerine 1 yaz."),

 ('h2', "Can kalmayınca yeniden başlamak", 'recommencer'),
 ('p', "**lives** 0 olur olmaz oyun, bütün canlarla en baştan başlar."),
 ('img', 'bases/{langue}/recommencer.png', "{N:Variable changée} → {N:Si variable} → {N:Recommencer le jeu}"),
 ('ul', [
  "**{N:Variable changée}**: seç: **lives**.",
  "**{N:Si variable}**: seç: **lives**, **{N:est au plus}**, 0.",
 ]),
 ('tip', "Son düğümü **{N:oui}** çıkışına bağla. Bu kart “Can kaybetmek” kartıyla birlikte kullanılır."),

 ('h2', "Skor 10 olunca bir şey yapmak", 'score-10'),
 ('p', "**score** 10 olur olmaz bir mesaj görünür."),
 ('img', 'bases/{langue}/score_10.png', "{N:Variable changée} → {N:Si variable} → {N:Petit message}"),
 ('ul', [
  "**{N:Variable changée}**: seç: **score**.",
  "**{N:Si variable}**: seç: **score**, **{N:est égale à}**, 10.",
  "**{N:Petit message}**: **{N:Le texte}** = **Kazandın!**",
 ]),
 ('tip', "Skor 9'dan 12'ye atlayabiliyorsa **{N:est égale à}** yerine **{N:est au moins}** seç. Son düğümü **{N:oui}** çıkışına bağla."),

 ('h2', "Sahne değiştirmek", 'changer-scene'),
 ('p', "**btn1** düğmesine dokununca başka bir sahne açılır."),
 ('img', 'bases/{langue}/changer_scene.png', "{N:Au clic sur un objet} → {N:Aller à la scène}"),
 ('ul', [
  "**Önce**: ikinci sahneyi oluştur.",
  "**{N:Au clic sur un objet}**: seç: **btn1**.",
  "**{N:Aller à la scène}**: seç: **Level 2**.",
 ]),
 ('tip', "Daha yumuşak bir geçiş için **{N:Aller à la scène en fondu}** düğümünü kullan."),

 ('h2', "Bir nesneyi gizlemek ve göstermek", 'cacher-montrer'),
 ('p', "**btn1** **player** nesnesini gizler, **btn2** geri getirir."),
 ('img', 'bases/{langue}/cacher_montrer.png', "{N:Au clic sur un objet} → {N:Cacher} · {N:Au clic sur un objet} → {N:Montrer}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: seç: **btn1**.",
  "**{N:Cacher}**: seç: **player**.",
  "**{N:Au clic sur un objet}**: seç: **btn2**.",
  "**{N:Montrer}**: seç: **player**.",
 ]),
 ('tip', "**{N:Détruire}** ile nesne tamamen yok olur. **{N:Cacher}** ile geri gelebilir."),

 ('h2', "Ses çalmak", 'jouer-son'),
 ('p', "**btn1** düğmesine her dokunuşta bir ses duyulur."),
 ('img', 'bases/{langue}/jouer_son.png', "{N:Au clic sur un objet} → {N:Jouer un son}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: seç: **btn1**.",
  "**{N:Jouer un son}**: seç: **{N:Pièce}**.",
 ]),
 ('tip', "Projene eklediğin sesler de aynı listededir."),

 ('h2', "Bekleyip sonra bir şey yapmak", 'attendre'),
 ('p', "**btn1** düğmesine dokunduktan 2 saniye sonra **player** kaybolur."),
 ('img', 'bases/{langue}/attendre.png', "{N:Au clic sur un objet} → {N:Attendre} → {N:Cacher}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: seç: **btn1**.",
  "**{N:Attendre}**: 2 s.",
  "**{N:Cacher}**: seç: **player**.",
 ]),
 ('tip', "Beklerken oyunun geri kalanı devam eder."),
]
