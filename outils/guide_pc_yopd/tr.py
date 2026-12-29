"""Guide « YopNext sur PC » (YopNext), langue : tr. Mise en forme : voir outils/generer_yopd.py. Traduit par Claude, PAS RELU."""
TITRE = "Bilgisayarda YopNext (Windows): kurma ve .exe olarak aktarma"
MENU = "Bilgisayarda YopNext"
SOUS_TITRE = "Kılavuz · Windows sürümü"
DESCRIPTION = "YopNext, Windows 10 ve 11 yüklü bilgisayarlar için de var: bilgisayar sürümünü kur, projeni tabletten bilgisayara taşı ve oyununu .exe olarak aktar."
DEPUIS = "ℹ️ Windows'ta YopNext için, Windows deneme sürümü 11'dan itibaren."
PIED = "YopNext · Bilgisayarda YopNext"
BLOCS = [
 ('h2', "Ne işe yarar", 'but'),
 ('p', "Android'dekiyle aynı YopNext, ama fare ve büyük ekranla. Oyuna tabletinde başlayıp bilgisayarında devam edebilirsin. Bilgisayar sürümü, tek bir **.exe** dosyası hâlinde Windows oyunu da yapabilir."),
 ('tip', "Bilgisayar sürümü her deneme sürümünde gelişiyor. Projelerinin bir kopyasını saklamayı unutma."),

 ('h2', "YopNext'i kurmak", 'installer'),
 ('ol', [
  "Bilgisayarını kontrol et: 64 bit Windows 10 veya 11 gerekir.",
  "Windows sürümünü (zip dosyası) [YopNext sayfasından](accueil:essai) indir.",
  "Zip dosyasına sağ tıkla, sonra “Tümünü ayıkla”yı seç. YopNext'i zip'in içinden başlatma.",
  "`YopNext` klasörünü aç, sonra `YopNext.exe` dosyasına çift tıkla.",
 ]),
 ('tip', "`YopNext.pak` dosyasını `YopNext.exe` ile aynı yerde bırak: YopNext'in başlamak için ona ihtiyacı var."),

 ('h2', "Fare ve klavye", 'souris'),
 ('ul', [
  "**Tekerlek**: hem sahnede hem düğümler sayfasında yakınlaştırma.",
  "**Sağ veya orta düğmeyi basılı tutmak**: sahnenin görünümünü kaydırır.",
  "**F11 tuşu**: tam ekrana geçer veya çıkar.",
  "**Esc tuşu**: denediğin oyunu durdurur. Düzenleyicide açık olanları teker teker kapatır: önce bir menü, sonra bir pencere.",
  "**Ctrl + Z ve Ctrl + Y**: geri al ve yinele.",
  "**Resim veya ses içe aktarmak**: dosyayı seçmek için Windows'un bildik penceresi açılır.",
 ]),

 ('h2', "Tabletten bilgisayara", 'passer'),
 ('p', "Bir proje, bir cihazdan diğerine zip dosyasıyla geçer."),
 ('ol', [
  "Tablette: **{N:Projet}** → **{N:Partager le projet (zip)...}** → **{N:Exporter le projet (zip)}**.",
  "Zip dosyasını bilgisayara kopyala (USB kablosu, USB bellek, e-posta…).",
  "Bilgisayarda: açılış ekranında **{N:Importer (zip)...}** seçeneğini seç.",
 ]),
 ('tip', "Bilgisayardan tablete de aynı şekilde olur. İçe aktarılan proje bir kopyadır: aynı anda tek cihazda çalış."),
 ('tip', "**Kablosuz, internet üzerinden**: dışa aktarırken, dosyanın nereye kaydedileceğini soran pencerede **Google Drive** veya **Dropbox** seç (uygulama yüklü olmalı). Bilgisayarda zip dosyasını onların sitesinden indir, sonra içe aktar."),

 ('h2', "Oyunu bilgisayardan yayımlamak", 'publier'),
 ('p', "**{N:Projet}** → **{N:Publier le jeu (.exe, page web)...}** yolunu aç. Bilgisayarda bir Windows oyunu (.exe) ya da bir web oyunu yapabilirsin:"),
 ('ul', [
  "✅ **{N:Exporter le jeu pour Windows (.exe)}**: Windows bilgisayarlar için bir oyun. Android'deki YopNext'te bu düğme yok.",
  "✅ **{N:Exporter le jeu web (un fichier HTML)}**: tarayıcıda açılan bir sayfa.",
  "❌ **{N:Exporter le jeu en APK (Android)}**: bilgisayarda henüz mümkün değil. Projeni bir Android cihaza taşı ve APK'yı orada aktar.",
 ]),

 ('h2', ".exe hâlindeki oyun", 'exe'),
 ('ul', [
  "**Tek bir dosya**, yaklaşık 30-40 MB. Olduğu gibi ver: oyuncunun YopNext'e ihtiyacı yok.",
  "**Tam ekran**: oyun tam ekran başlar. F11 modu değiştirir. Esc önce tam ekrandan çıkar, sonra oyunu kapatır.",
  "**Simge**: projene `icon` adlı bir resim ekle. Yoksa oyun YopNext simgesini kullanır.",
  "**Windows uyarısı**: dosya imzalı olmadığı için oyuncu “Windows bilgisayarınızı korudu” yazısını görebilir. Ona haber ver.",
  "**Yeni sürüm**: aynı oyun adını koru; oyuncu kayıtlı oyunlarını yeniden bulur.",
 ]),

 ('h2', "Bilgisayarda henüz mümkün değil", 'limites'),
 ('ul', [
  "**APK yapmak**: bir Android cihaz gerekir.",
  "**Video oynatmak**: şimdilik yalnızca Android'de ve web oyununda çalışır.",
  "**YopNext'in içinde betik yazmak**: betik Windows Not Defteri'nde açılır.",
 ]),

 ('h2', "Çalışmazsa", 'souci'),
 ('ul', [
  "**“Windows bilgisayarınızı korudu”**: deneme sürümü imzalı değil. Dosyan gerçekten bizim sitemizden veya Discord'umuzdan geldiyse “Ek bilgi”yi, sonra “Yine de çalıştır”ı seç.",
  "**YopNext başlamıyor**: zip'in ayıklandığını ve `YopNext.pak` dosyasının `YopNext.exe` ile aynı yerde olduğunu kontrol et.",
  "**Yavaş veya bir hata var**: `YopNext.exe` ile aynı yerdeki `DIAGNOSTIC.txt` dosyasını bize [Discord](https://discord.gg/nHqCcqHZNQ) üzerinden gönder. İçinde kişisel hiçbir şey yok.",
 ]),

 ('h2', "Daha fazlası", 'plus'),
 ('p', "Oyun ekranı ve diğer aktarmalar için [Proje menüsü](guide:projet) sayfasını oku. Projelerini yönetmek için [Açılış ekranı](guide:accueil) sayfasını oku."),
]
