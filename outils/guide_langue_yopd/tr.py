"""Guide « Choisir la langue de YopNext », turc (mêmes blocs que fr.py). Traduit par Claude, pas relu."""
TITRE = "YopNext'in dilini seçmek"
MENU = "Dili seçmek"
SOUS_TITRE = "Kılavuz · 13 dil, ekran görüntüleriyle"
DESCRIPTION = "YopNext 13 dil konuşuyor: Fransızca, İngilizce, İspanyolca, Almanca, İtalyanca, Portekizce, Rusça, Endonezce, Türkçe, Arapça, Farsça, Çince ve Japonca. İlk açılışta dilinizi nasıl seçeceğinizi ve sonradan nasıl değiştireceğinizi burada bulabilirsiniz."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext için, 228 numaralı deneme sürümünden itibaren (13 dil; 216 numaralı deneme sürümünden beri 9 dil vardı)."
PIED = "YopNext · dili seçmek"
BLOCS = [
 ('h2', "YopNext'in 13 dili", 'langues'),
 ('p', "YopNext'in tamamı (düğmeler, menüler, düğümler, mesajlar) **13 dilde** kullanılabilir:"),
 ('ul', [
  "**Français** (Fransızca)",
  "**English** (İngilizce)",
  "**Español** (İspanyolca)",
  "**Deutsch** (Almanca)",
  "**Italiano** (İtalyanca)",
  "**Português** (Portekizce)",
  "**Русский** (Rusça)",
  "**Bahasa Indonesia** (Endonezce)",
  "**Türkçe**",
  "**العربية** (Arapça)",
  "**فارسی** (Farsça)",
  "**中文** (Çince)",
  "**日本語** (Japonca)",
 ]),
 ('tip', "Arapça ve Farsça sağdan sola yazılır: metinler sağa yaslanır, düğmeler ise öteki dillerdekiyle aynı yerde kalır."),

 ('h2', "1. İlk açılışta", 'premier'),
 ('p', "YopNext ilk kez açıldığında **Language / Langue** penceresini gösterir. Her dil **kendi dilinde** yazılıdır: Fransızca bilmeseniz de dilinizi hemen bulursunuz."),
 ('ol', [
  "Dilinize dokunun.",
  "Hepsi bu kadar: pencere kapanır ve YopNext bu dilde görünür.",
 ]),
 ('img', 'langue_2.jpg', "Language / Langue penceresi: mavi olan, şu anda kullanılan dildir"),

 ('h2', "2. Dili sonradan değiştirmek", 'changer'),
 ('p', "Dili istediğiniz zaman YopNext'in ana sayfasından (**{N:Mes projets}** yazısını gördüğünüz sayfa) değiştirebilirsiniz:"),
 ('ol', [
  "Sağ üstteki **çarka ⚙** dokunun: **{N:Réglages}** penceresi açılır.",
  "**{N:Langue}** satırında, geçerli dilin adını gösteren düğmeye dokunun (örneğin “Türkçe ›”).",
  "Yeni dile dokunun: YopNext yeniden başlamadan, hemen değişir.",
 ]),
 ('img', 'reglages/{langue}.png', "{N:Réglages} penceresi: {N:Langue} satırı en üsttedir"),
 ('p', "Bir proje açıkken aynı yere **{N:Outils}** menüsünden de ulaşabilirsiniz: “Düzenleyici dili” ile başlayan satıra dokunun."),
 ('tip', "Okuyamadığınız bir dili mi seçtiniz? Ana sayfanın sağ üstündeki çarkı ⚙ bulun, sonra küçük pencerenin **ilk düğmesine** dokunun: dil listesi geri gelir."),

 ('h2', "Dil neyi değiştirir, neyi değiştirmez?", 'effet'),
 ('ul', [
  "**Değişir**: düğümlerin adları dahil, YopNext'in bütün metinleri.",
  "**Değişmez**: projeleriniz. Nesnelerinizin ve sahnelerinizin adları ile oyununuzun metinleri, yazdığınız gibi kalır.",
  "Bir dilde yapılan proje başka bir dilde sorunsuz açılır: hiçbir şey kaybolmaz.",
 ]),
 ('att', "Çeviriler yeni ve ana dili bu diller olan kişilerce henüz kontrol edilmedi. Tuhaf bir cümle ya da yarım kalmış bir sözcük mü gördünüz? Yop2D Discord'unda bize yazın ({N:Réglages} penceresindeki **Discord** düğmesi): düzeltiriz."),

 ('h2', "Aynı pencerede", 'reglages'),
 ('ul', [
  "**{N:Taille}**: YopNext'in yazılarının ve düğmelerinin büyüklüğünü ayarlamak için **{N:Petite}**, **{N:Normale}**, **{N:Grande}** ya da **{N:Très grande}**. **{N:Petite}**, oyununa en çok yeri bırakır: bilgisayar için düşünülmüştür.",
  "**{N:Statistiques anonymes}**: göndermek istemiyorsanız işareti kaldırın.",
  "**{N:Guides}**: YopNext'in yardım sayfalarını açar (13 dilde de vardır).",
 ]),

 ('h2', "Daha fazlası", 'plus'),
 ('p', "Bir hikâye anlatmak ister misiniz? [Novel modu](guide:novel) kılavuzunu okuyun: bir hikâye de birkaç dilde yazılabilir."),
]
