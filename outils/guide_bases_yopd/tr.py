"""Page « Les bases avec les nœuds » (YopNext), langue : tr. Mini fiches de quelques nœuds. Mise en forme : voir outils/generer_yopd.py ; recettes et images : recettes.py."""
TITRE = "Düğümlerle temel bilgiler"
MENU = "Düğümlerle temel bilgiler"
SOUS_TITRE = "Mini kartlar: bir resim, birkaç düğüm, ayarlar. Hepsi bu."
DESCRIPTION = "YopNext'e yeni başlayanlar için mini kartlar: nesne hareket ettirme, zıplama, skor, can, sahne değiştirme, ses çalma… Bağlı düğümlerin resmi ve ayarları."
DEPUIS = "**btn1**, **player**, **coin**… adları örnektir: kendi nesnelerinin adlarını kullan."
PIED = "YopNext · Düğümlerle temel bilgiler"
BLOCS = [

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
 ('tip', "Düzenleyicide bir sahneden diğerine hızlıca geçmek için: üstteki sahne adına dokun, sonra istediğin sahneye **iki kez** dokun. Sahne açılır ve pencere kapanır."),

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

 ('h2', "Mermi atmak", 'tirer'),
 ('p', "**btn1** düğmesine her dokunuşta **player** önüne bir mermi atar."),
 ('img', 'bases/{langue}/tirer.png', "{N:Au clic sur un objet} → {N:Tirer}"),
 ('ul', [
  "**Önce**: ekranın dışına bir **bullet** nesnesi koy. Bu modeldir: her atış onun bir kopyasını yapar.",
  "**{N:Au clic sur un objet}**: seç: **btn1**.",
  "**{N:Tirer}**: seç: **player**, **bullet**, 8 m/s.",
 ]),
 ('tip', "**{N:Tirer}** düğümünde önce ateş edeni, sonra mermiyi seç. Mermi ekrandan çıkınca kendiliğinden kaybolur."),

 ('h2', "Mermiyle düşmanı yok etmek", 'toucher-ennemi'),
 ('p', "Mermi bir düşmana değince düşman kaybolur."),
 ('img', 'bases/{langue}/toucher_ennemi.png', "{N:Quand touche un tag} → {N:Détruire}"),
 ('ul', [
  "**Önce**: her düşmanın **{N:Tag}** kutusuna **enemy** yaz.",
  "**{N:Quand touche un tag}**: seç: **bullet**, **{N:Tous ses pareils}**, **{N:Tag}** = **enemy**.",
  "**{N:Détruire}**: seç: **{N:L'objet concerné}**. Bu, az önce vurulan düşmandır.",
 ]),
 ('tip', "Bu kart “Mermi atmak” ile birlikte kullanılır. Puan kazanmak için sona **{N:Ajouter à variable}** düğümünü bağla."),

 ('h2', "Oyuncuyu kovalayan düşman", 'poursuivre'),
 ('p', "Oyun başlar başlamaz düşman **player** nesnesine doğru gider ve onu her yerde takip eder."),
 ('img', 'bases/{langue}/poursuivre.png', "{N:Au démarrage} → {N:Poursuivre}"),
 ('ul', [
  "**{N:Poursuivre}**: seç: **enemy**, **player**, 2 m/s.",
 ]),
 ('tip', "Önce kovalayanı, sonra kovalananı seç. Oyuncunun şansı olsun diye düşmanı ondan yavaş yap."),

 ('h2', "Düşman çıkarmak", 'apparaitre'),
 ('p', "Her 2 saniyede bir, ekranın üstünden yeni bir düşman düşer, her seferinde başka bir yerden."),
 ('img', 'bases/{langue}/apparaitre.png', "{N:Toutes les} → {N:Créer une copie à} · {N:Nombre au hasard}"),
 ('ul', [
  "**Önce**: ekranın dışına, [davranışı](guide:comportement) **{N:Tombe (gravité)}** olan bir **enemy** nesnesi koy. Bu modeldir.",
  "**{N:Toutes les}**: 2 s.",
  "**{N:Créer une copie à}**: seç: **enemy**, **{N:Y}** = 5.",
  "**{N:Nombre au hasard}**: **{N:De}** = -6, **{N:À}** = 6. Yeşil baklavasını **{N:X}** kutusuna bağla.",
 ]),
 ('tip', "Yeşil düğüm her seferinde farklı bir sayı verir. Düşmanlar hep aynı yerden gelsin istersen onu kaldır ve **{N:X}** kutusuna bir sayı yaz."),

 ('h2', "Dokununca kaybolan nesne", 'toucher-detruire'),
 ('p', "Balona dokunursun: balon kaybolur ve 1 puan kazanırsın."),
 ('img', 'bases/{langue}/toucher_detruire.png', "{N:Au clic sur un objet} → {N:Détruire} → {N:Ajouter à variable}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: seç: **balloon**.",
  "**{N:Détruire}**: seç: **balloon**.",
  "**{N:Ajouter à variable}**: seç: **score**, **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "Bir nesneye düğme gibi dokunulabilir: üstüne düğme koymak gerekmez."),

 ('h2', "Kapı açan anahtar", 'cle-porte'),
 ('p', "**player** anahtara dokununca anahtar ve kapı kaybolur. Yol açık!"),
 ('img', 'bases/{langue}/cle_porte.png', "{N:Quand se touchent} → {N:Détruire} → {N:Détruire}"),
 ('ul', [
  "**Önce**: kapının davranışı **{N:Solide (ne bouge pas)}** olmalı: yolu kapatır.",
  "**{N:Quand se touchent}**: seç: **player**, **key**.",
  "**{N:Détruire}**: seç: **key**.",
  "**{N:Détruire}**: seç: **door**.",
 ]),
 ('tip', "Kapı sesi için sona **{N:Jouer un son}** düğümünü bağla."),

 ('h2', "Bir bölgeye girildiğini anlamak", 'zone'),
 ('p', "Bölge, **oyun sırasında görünmeyen** bir dikdörtgendir. **player** içine girince bir şeyi, çıkınca başka bir şeyi başlatır: bir mesaj, bir kapı, bir tuzak, bitiş çizgisi…"),
 ('img', 'bases/{langue}/zone_scene.png', "Düzenleyicide bölge görünür: seçili yeşil dikdörtgen."),
 ('img', 'bases/{langue}/zone.png', "{N:Quand se touchent} → {N:Petit message} · {N:Ne se touchent plus} → {N:Petit message}"),
 ('ul', [
  "**Önce**: **{N:+ Ajouter...}** → **{N:Zone}** seç. İstediğin yere koy, büyütmek için tutamaçlarını çek.",
  "**{N:Quand se touchent}**: seç: **player**, **{N:Zone}**.",
  "**{N:Petit message}**: **{N:Le texte}** = **Merhaba!**",
  "**{N:Ne se touchent plus}**: seç: **player**, **{N:Zone}**.",
  "**{N:Petit message}**: **{N:Le texte}** = **Görüşürüz!**",
 ]),
 ('img', 'bases/{langue}/zone_jeu.png', "Oyunda görünmez ama **player** gerçekten içindedir: mesaj çıkar. Buraya eklenen kesik çizgi yerini gösterir."),
 ('tip', "Mesaj yerine istediğini bağla: **{N:Détruire}**, **{N:Jouer un son}**, **{N:Aller à la scène}**…"),
 ('tip', "Bölge **player** nesnesini durdurmaz: içinden geçer. Görünmez bir duvar yapmak için **{N:Solide (ne bouge pas)}** [davranışını](guide:comportement) seç. Bölgeyi de düz bırak: döndürürsen hâlâ düzmüş gibi tepki verir."),

 ('h2', "Düşünce başlangıca dönmek", 'tomber'),
 ('p', "**player** bir çukura düşerse başta bulunduğu yere döner."),
 ('img', 'bases/{langue}/tomber.png', "{N:Tombe dans le vide} → {N:Remettre au départ}"),
 ('ul', [
  "**{N:Tombe dans le vide}**: seç: **player**.",
  "**{N:Remettre au départ}**: seç: **player**.",
 ]),
 ('tip', "Bir can da kaybetsin istersen sona **{N:Ajouter à variable}** düğümünü bağla, **lives** ve -1 ile."),

 ('h2', "Kamera oyuncuyu takip eder", 'camera-suit'),
 ('p', "Görüntü **player** ile birlikte hareket eder: bölümün ekrandan çok daha büyük olabilir."),
 ('img', 'bases/{langue}/camera_suit.png', "{N:Au démarrage} → {N:La caméra suit}"),
 ('ul', [
  "**{N:La caméra suit}**: seç: **player**.",
 ]),
 ('tip', "Sahneye dekor koy. Boş bir arka planda kameranın hareket ettiği görülmez."),

 ('h2', "Geri sayım", 'temps'),
 ('p', "Süre her saniye 1 azalır ve 0'da durur."),
 ('img', 'bases/{langue}/temps.png', "{N:Toutes les} → {N:Si variable} → {N:Ajouter à variable}"),
 ('ul', [
  "**Önce**: 30'dan başlayan bir **time** değişkeni oluştur ve içine `Time: {time}` yazdığın bir **{N:Texte}** nesnesi koy.",
  "**{N:Toutes les}**: 1 s.",
  "**{N:Si variable}**: seç: **time**, **{N:est plus grande que}**, 0.",
  "**{N:Ajouter à variable}**: seç: **time**, **{N:Combien en plus}** = -1.",
 ]),
 ('tip', "Süre bitince bir şey yapmak için [Skor 10 olunca bir şey yapmak](#score-10) kartını **time** ve 0 ile kullan. Son düğümü **{N:oui}** çıkışına bağladığından emin ol."),

 ('h2', "Rastgele sayı", 'hasard'),
 ('p', "**btn1** düğmesine her dokunuş, zar gibi 1 ile 6 arasında bir sayı çeker."),
 ('img', 'bases/{langue}/hasard.png', "{N:Au clic sur un objet} → {N:Tirer au hasard}"),
 ('ul', [
  "**Önce**: bir **number** değişkeni oluştur ve içine `{number}` yazdığın bir **{N:Texte}** nesnesi koy.",
  "**{N:Au clic sur un objet}**: seç: **btn1**.",
  "**{N:Tirer au hasard}**: seç: **number**, **{N:De}** = 1, **{N:À}** = 6.",
 ]),
 ('tip', "İkide bir şans için 1 ile 2 arasında bir sayı çek."),

 ('h2', "Müzik koymak", 'musique'),
 ('p', "Müzik oyunla birlikte başlar ve sürekli tekrar eder."),
 ('img', 'bases/{langue}/musique.png', "{N:Au démarrage} → {N:Jouer une musique}"),
 ('ul', [
  "**Önce**: projenin **{N:Assets}** bölümüne bir müzik ekle ya da [Müzik aracıyla](guide:musique) kendin yap.",
  "**{N:Jouer une musique}**: seç: **game**.",
 ]),
 ('tip', "Sahne değişince müzik devam eder. Durdurmak için: **{N:Arrêter la musique}**."),

 ('h2', "Oyun kapanınca skoru saklamak", 'garder-partie'),
 ('p', "Skor her değiştiğinde saklanır ve oyun yeniden açılınca geri gelir."),
 ('img', 'bases/{langue}/garder_partie.png', "{N:Variable changée} → {N:Garder la partie} · {N:Au démarrage} → {N:Reprendre la partie}"),
 ('ul', [
  "**{N:Variable changée}**: seç: **score**.",
 ]),
 ('tip', "Yalnızca skor değil, oyunun bütün değişkenleri saklanır. Sıfırdan başlamak için: **{N:Effacer la partie gardée}**."),

 ('h2', "Oyunu duraklatmak", 'pause'),
 ('p', "**btn1** her şeyi durdurur, **btn2** oyunu devam ettirir."),
 ('img', 'bases/{langue}/pause.png', "{N:Au clic sur un objet} → {N:Pause du jeu} · {N:Au clic sur un objet} → {N:Pause du jeu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: seç: **btn1**.",
  "**{N:Pause du jeu}**: seç: **{N:Mettre en pause}**.",
  "**{N:Au clic sur un objet}**: seç: **btn2**.",
  "**{N:Pause du jeu}**: seç: **{N:Reprendre}**.",
 ]),
 ('tip', "Düğmeler duraklatma sırasında da çalışır: oyuna böyle devam edilir."),

 ('h2', "Bir karakteri konuşturmak", 'dialogue'),
 ('p', "**player** **friend** nesnesine dokununca ekranın altında bir cümle belirir."),
 ('img', 'bases/{langue}/dialogue.png', "{N:Quand se touchent} → {N:Dire}"),
 ('ul', [
  "**{N:Quand se touchent}**: seç: **player**, **friend**.",
  "**{N:Dire}**: **{N:Qui parle}** = **friend**, **{N:Le texte}** = **Merhaba!**",
 ]),
 ('tip', "Kapatmak için cümleye dokunulur. Oyun arkada devam eder: durdurmak için [Oyunu duraklatmak](#pause) kartını da kullan."),

 ('h2', "Bir nesnenin resmini değiştirmek", 'changer-image'),
 ('p', "**btn1** düğmesine dokununca **player** başka bir resim alır."),
 ('img', 'bases/{langue}/changer_image.png', "{N:Au clic sur un objet} → {N:Changer l'image}"),
 ('ul', [
  "**Önce**: **player** bir resim olmalı ve ikinci resim, **happy**, projenin **{N:Assets}** bölümünde bulunmalı.",
  "**{N:Au clic sur un objet}**: seç: **btn1**.",
  "**{N:Changer l'image}**: seç: **player**, **{N:Nom de l'image}** = **happy**.",
 ]),
 ('tip', "Resmin adını **{N:Assets}** bölümündekiyle tam aynı yaz."),

 ('h2', "Bir nesneyi büyütmek", 'grandir'),
 ('p', "**btn1** düğmesine dokununca **player** yarım saniyede iki kat büyür."),
 ('img', 'bases/{langue}/grandir.png', "{N:Au clic sur un objet} → {N:Grandir en douceur}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: seç: **btn1**.",
  "**{N:Grandir en douceur}**: seç: **player**, **{N:Taille}** = 2, **{N:Secondes}** = 0.5.",
 ]),
 ('tip', "Normal boyuta dönmek için: 1. Küçültmek için: 0.5."),

 ('h2', "Parmağı takip eden nesne", 'suivre-doigt'),
 ('p', "Parmak ekranda olduğu sürece **player** ona doğru gider."),
 ('img', 'bases/{langue}/suivre_doigt.png', "{N:Au démarrage} → {N:Suivre le doigt}"),
 ('ul', [
  "**{N:Suivre le doigt}**: seç: **player**, 10 m/s.",
 ]),
 ('tip', "Parmak kalkınca durur. Artık hiç takip etmesin istersen 0 m/s yap."),

 ('h2', "Gidip gelen platform", 'aller-retour'),
 ('p', "Oyun başlar başlamaz platform 3 m ilerler, geri döner ve yeniden başlar."),
 ('img', 'bases/{langue}/aller_retour.png', "{N:Au démarrage} → {N:Aller-retour}"),
 ('ul', [
  "**{N:Aller-retour}**: seç: **platform**, 3 m.",
 ]),
 ('tip', "Devriye gezen bir düşman için de işe yarar. Oyuncuyu taşımak için **{N:Plateforme mobile}** [davranışını](guide:comportement) kullan: düğüm gerekmez."),

 ('h2', "En iyi skoru saklamak", 'record'),
 ('p', "Skor rekoru geçince rekor onun değerini alır."),
 ('img', 'bases/{langue}/record.png', "{N:Variable changée} → {N:Si variable} → {N:Modifier variable} · {N:Valeur de variable}"),
 ('ul', [
  "**Önce**: 0'dan başlayan iki değişken oluştur: **score** ve **record**.",
  "**{N:Variable changée}**: seç: **score**.",
  "**{N:Si variable}**: seç: **record**, **{N:est plus petite que}**.",
  "**{N:Modifier variable}**: seç: **record**.",
  "**{N:Valeur de variable}**: seç: **score**. Yeşil baklavasını, resimdeki gibi iki kutuya da bağla.",
 ]),
 ('tip', "Rekoru bir dahaki sefere de bulmak için [Oyun kapanınca skoru saklamak](#garder-partie) kartını iki değişiklikle kullan: **score** yerine **record** seç ve skor yeniden 0'dan başlasın diye **{N:Reprendre la partie}** düğümünden sonra **{N:Modifier variable}** (**score**, 0) düğümünü bağla."),

 ('h2', "Bir nesneyi döndürmek", 'tourner'),
 ('p', "Oyun başlar başlamaz tekerlek durmadan döner."),
 ('img', 'bases/{langue}/tourner.png', "{N:Au démarrage} → {N:Tourner}"),
 ('ul', [
  "**{N:Tourner}**: seç: **wheel**, 90 °/s.",
 ]),
 ('tip', "90 °/s, 4 saniyede bir tur demektir. -90 ile ters yöne döner."),

 ('h2', "Ekranı titretmek", 'trembler'),
 ('p', "**player** bir düşmana dokununca ekran titrer ve bir darbe sesi duyulur."),
 ('img', 'bases/{langue}/trembler.png', "{N:Quand touche un tag} → {N:Tremblement} → {N:Jouer un son}"),
 ('ul', [
  "**Önce**: her düşmanın **{N:Tag}** kutusuna **enemy** yaz.",
  "**{N:Quand touche un tag}**: seç: **player**, **{N:Tag}** = **enemy**.",
  "**{N:Tremblement}**: 0.4 s.",
  "**{N:Jouer un son}**: seç: **{N:Coup}**.",
 ]),
 ('tip', "Titreme kısa olsun: yarım saniyeden azı yeter."),

 ('h2', "Toplayınca çıkan yıldızlar", 'etoiles'),
 ('p', "Altın küçük bir yıldız yağmuru içinde kaybolur."),
 ('img', 'bases/{langue}/etoiles.png', "{N:Quand touche un tag} → {N:Salve de particules} → {N:Détruire}"),
 ('ul', [
  "**Önce**: her altının **{N:Tag}** kutusuna **coin** yaz.",
  "**{N:Quand touche un tag}**: seç: **player**, **{N:Tag}** = **coin**.",
  "**{N:Salve de particules}**: seç: **{N:L'objet concerné}**, **{N:Étoiles}**.",
  "**{N:Détruire}**: seç: **{N:L'objet concerné}**. Bu, az önce dokunulan altındır.",
 ]),
 ('tip', "**{N:Détruire}** düğümünü en sona koy. Puan için ardından **{N:Ajouter à variable}** düğümünü bağla."),

 ('h2', "Belirli bir yere gitmek", 'glisser'),
 ('p', "**btn1** düğmesine dokununca **player** 1 saniyede bir noktaya kayar."),
 ('img', 'bases/{langue}/glisser.png', "{N:Au clic sur un objet} → {N:Glisser vers un point}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: seç: **btn1**.",
  "**{N:Glisser vers un point}**: seç: **player**, 1 s, **{N:X}** = 4, **{N:Y}** = 1.",
 ]),
 ('tip', "X = 0, Y = 0 noktası sahnenin ortasıdır. Oraya bir anda gitmek için **{N:Placer à}** düğümünü kullan."),

 ('h2', "Ekrana dokunarak zıplamak", 'toucher-ecran'),
 ('p', "Ekranda herhangi bir yere dokunulur: **player** zıplar."),
 ('img', 'bases/{langue}/toucher_ecran.png', "{N:Au toucher de l'écran} → {N:Sauter}"),
 ('ul', [
  "**Önce**: **player** nesnesinin davranışı **{N:Tombe (gravité)}**, zeminin davranışı **{N:Solide (ne bouge pas)}** olmalı.",
  "**{N:Sauter}**: seç: **player**, 2 m.",
 ]),
 ('tip', "Telefonda kullanışlıdır: düğme gerekmez."),

 ('h2', "Joystick ile hareket etmek", 'joystick'),
 ('p', "Oyuncu joystick'i iter, **player** o yöne gider."),
 ('img', 'bases/{langue}/joystick.png', "{N:Au démarrage} → {N:Bouger au joystick}"),
 ('ul', [
  "**{N:Bouger au joystick}**: seç: **player**, 4 m/s.",
 ]),
 ('tip', "Joystick oyun sırasında ekranda kendiliğinden belirir. Daha hızlı gitmek için m/s değerini artır."),

 ('h2', "Ekranın içinde kalmak", 'rester-ecran'),
 ('p', "Ekranın kenarları **player** nesnesini durdurur."),
 ('img', 'bases/{langue}/rester_ecran.png', "{N:Au démarrage} → {N:Garder dans l'écran}"),
 ('ul', [
  "**{N:Garder dans l'écran}**: seç: **player**, **{N:Oui}**.",
 ]),
 ('tip', "Diğer taraftan geri gelmesi için bunun yerine **{N:Traverser l'écran}** kullan."),

 ('h2', "Bir nesneyi doğru yere koymak", 'poser'),
 ('p', "**apple** parmakla sürüklenir. **basket** üzerine bırakılırsa kazanırsın."),
 ('img', 'bases/{langue}/poser.png', "{N:Quand on lâche un objet} → {N:Si se touchent} → {N:Petit message}"),
 ('ul', [
  "**Önce**: **apple** nesnesinin davranışı **{N:Glissé au doigt}**, **{N:Gravité (0 = flotte)}** = 0 ve **{N:Freinage}** = 10 olmalı: bırakıldığı yerde kalır.",
  "**{N:Quand on lâche un objet}**: seç: **apple**.",
  "**{N:Si se touchent}**: seç: **apple**, **basket**.",
  "**{N:Petit message}**: **{N:Le texte}** = **Kazandın!**",
 ]),
 ('tip', "**{N:non}** çıkışıyla nesneyi yerine geri gönderebilirsin: **{N:Remettre au départ}** düğümünü bağla."),

 ('h2', "Bir yazıyı değiştirmek", 'changer-texte'),
 ('p', "**btn1** düğmesine dokununca ekrandaki yazı değişir."),
 ('img', 'bases/{langue}/changer_texte.png', "{N:Au clic sur un objet} → {N:Modifier le texte}"),
 ('ul', [
  "**Önce**: bir **{N:Texte}** nesnesi ekle ve adını **text** yap.",
  "**{N:Au clic sur un objet}**: seç: **btn1**.",
  "**{N:Modifier le texte}**: seç: **text**, **{N:Le texte}** = **Merhaba!**",
 ]),
 ('tip', "Bir değişkeni göstermek için adını süslü parantez içinde yaz, örneğin `{score}`."),

 ('h2', "Vurulunca yanıp sönmek", 'clignoter'),
 ('p', "**player** bir düşmana dokununca 1 saniye yanıp söner."),
 ('img', 'bases/{langue}/clignoter.png', "{N:Quand touche un tag} → {N:Clignoter}"),
 ('ul', [
  "**Önce**: her düşmanın **{N:Tag}** kutusuna **enemy** yaz.",
  "**{N:Quand touche un tag}**: seç: **player**, **{N:Tag}** = **enemy**.",
  "**{N:Clignoter}**: seç: **player**, 1 s.",
 ]),
 ('tip', "Bir can da kaybetmek için [Can kaybetmek](#perdre-vie) kartını kullan ve ardından **{N:Clignoter}** düğümünü bağla."),

 ('h2', "3 vuruşa dayanan düşman", 'plusieurs-coups'),
 ('p', "Düşmana her dokunuş bir canını götürür. Üçüncüde kaybolur."),
 ('img', 'bases/{langue}/plusieurs_coups.png', "{N:Au démarrage} → {N:Donner de la vie} · {N:Au clic sur un objet} → {N:Enlever de la vie} · {N:Quand n'a plus de vie} → {N:Détruire}"),
 ('ul', [
  "**{N:Donner de la vie}**: seç: **enemy**, **{N:Points de vie}** = 3.",
  "**{N:Au clic sur un objet}**: seç: **enemy**.",
  "**{N:Enlever de la vie}**: seç: **enemy**, **{N:Combien}** = 1.",
  "**{N:Quand n'a plus de vie}**: seç: **enemy**.",
  "**{N:Détruire}**: seç: **enemy**.",
 ]),
 ('tip', "Mermiyle: [Mermiyle düşmanı yok etmek](#toucher-ennemi) kartındaki gibi **{N:Quand touche un tag}** ile başla ve **{N:Enlever de la vie}** içinde **{N:L'objet concerné}** seç."),

 ('h2', "Can çubuğu", 'barre-vie'),
 ('p', "**player** üstündeki küçük çubuk kalan canları gösterir."),
 ('img', 'bases/{langue}/barre_vie.png', "{N:Au démarrage} → {N:Barre au-dessus} · {N:Variable changée} · {N:Valeur de variable}"),
 ('ul', [
  "**Önce**: 3'ten başlayan bir tam sayı olan **lives** değişkenini oluştur.",
  "**{N:Barre au-dessus}**: seç: **player**, **{N:Maximum}** = 3.",
  "**{N:Variable changée}**: seç: **lives**.",
  "**{N:Valeur de variable}**: seç: **lives**. Yeşil baklavasını **{N:Valeur}** kutusuna bağla.",
 ]),
 ('tip', "İki olay da aynı düğüme gider: çubuk baştan beri oradadır ve her kaybedilen canda değişir. Can kaybetmek için: [Can kaybetmek](#perdre-vie)."),

 ('h2', "Çok hızlı ateş etmemek", 'tir-delai'),
 ('p', "**btn1** düğmesine çok hızlı dokunulsa bile 0,5 saniyede en fazla bir mermi çıkar."),
 ('img', 'bases/{langue}/tir_delai.png', "{N:Au clic sur un objet} → {N:Pas plus souvent que} → {N:Tirer}"),
 ('ul', [
  "**Önce**: mermiyi [Mermi atmak](#tirer) kartındaki gibi hazırla.",
  "**{N:Au clic sur un objet}**: seç: **btn1**.",
  "**{N:Pas plus souvent que}**: 0.5 s.",
  "**{N:Tirer}**: seç: **player**, **bullet**, 8 m/s.",
 ]),
 ('tip', "**{N:Tirer}** düğümünü **{N:oui}** çıkışına bağladığından emin ol. Zıplama veya kılıç vuruşu için de işe yarar."),

 ('h2', "Süre bitince yeniden başlamak", 'temps-fini'),
 ('p', "30 saniye sonra sahne yeniden başlar."),
 ('img', 'bases/{langue}/temps_fini.png', "{N:Au démarrage} → {N:Compte à rebours} · {N:Fin du compte à rebours} → {N:Recommencer la scène}"),
 ('ul', [
  "**{N:Compte à rebours}**: **{N:Nom}** = **timer**, **{N:Secondes}** = 30.",
  "**{N:Fin du compte à rebours}**: **{N:Nom}** = **timer**.",
 ]),
 ('tip', "İki düğüme de aynı adı yaz. Saniyeleri ekranda göstermek için [Geri sayım](#temps) kartını kullan."),

 ('h2', "Sahneyi yumuşakça değiştirmek", 'fondu'),
 ('p', "**btn1** düğmesine dokununca ekran kararır, sonra yeni sahne belirir."),
 ('img', 'bases/{langue}/fondu.png', "{N:Au clic sur un objet} → {N:Aller à la scène en fondu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: seç: **btn1**.",
  "**{N:Aller à la scène en fondu}**: seç: **Level 2**, 0.5 s.",
 ]),
 ('tip', "Daha yavaş bir geçiş için 1 s yap."),

 ('h2', "Sesi kapatıp açmak", 'couper-son'),
 ('p', "**btn1** bütün sesleri kapatır, **btn2** yeniden açar."),
 ('img', 'bases/{langue}/couper_son.png', "{N:Au clic sur un objet} → {N:Volume général} · {N:Au clic sur un objet} → {N:Volume général}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: seç: **btn1**.",
  "**{N:Volume général}**: seç: **{N:Tout}**, 0 %.",
  "**{N:Au clic sur un objet}**: seç: **btn2**.",
  "**{N:Volume général}**: seç: **{N:Tout}**, 100 %.",
 ]),
 ('tip', "Yalnızca müziği kapatmak için **{N:Tout}** yerine **{N:Musique}** seç."),

 ('h2', "Çıkış düğmesi", 'quitter'),
 ('p', "**btn1** düğmesine dokununca oyun kapanır."),
 ('img', 'bases/{langue}/quitter.png', "{N:Au clic sur un objet} → {N:Quitter le jeu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: seç: **btn1**.",
 ]),
 ('tip', "YopNext içinde oyun durur ve projene dönersin."),
]
