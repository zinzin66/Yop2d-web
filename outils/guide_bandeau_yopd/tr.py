"""Guide « Bouger, tourner, pencher (3D) » (YopD), langue : tr. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "YopD'de bir 3D nesneyi taşımak, döndürmek ve eğmek"
MENU = "Taşı, döndür, eğ (3D)"
SOUS_TITRE = "Rehber · ekran görüntüleriyle"
DESCRIPTION = "YopD'nin 3D nesneler için küçük çubuğu: taşı, döndür, eğ, büyüt, yere koy. Kaydırak, çatı ya da yatık bir fıçı yapmak için."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopD için, 280 numaralı deneme sürümünden itibaren. Ekran görüntüleri Fransızcadır."
PIED = "YopD · Taşı, döndür, eğ (3D)"
BLOCS = [
 ('h2', "Ne işe yarar", 'but'),
 ('p', "3D sahnede bir nesneye dokunduğunuz anda küçük bir çubuk belirir. Nesneyi taşımaya, döndürmeye, eğmeye ve boyutunu değiştirmeye yarar: kaydırak, çatı, yatık fıçı."),
 ('img', 'bandeau_1.jpg', "Üstteki çubuk: burada kaydırak seçili"),

 ('h2', "Çubuğun düğmeleri", 'boutons'),
 ('ul', [
  "**{N:Bouger}**: ok, nesneyi yalnızca bir yönde taşır. Sarı halka onu döndürür.",
  "**{N:Tourner}**: **sarı** halka nesneyi döndürür, **kırmızı** halka öne ya da arkaya, **mavi** halka sola ya da sağa eğer.",
  "**{N:Taille}**: renkli küp nesneyi yalnızca bir yönde uzatır. Beyaz küp her şeyi büyütür.",
  "**{N:Au sol (bandeau)|Au sol}**: nesneyi eğik olsa bile yere koyar.",
  "**{N:Droit (bandeau)|Droit}**: nesne artık eğik değildir.",
  "**X**: çubuğu kapatır ve artık hiçbir nesne seçili değildir. Dokunacak boş yer kalmadığında kullanışlıdır.",
 ]),
 ('img', 'bandeau_3.jpg', "{N:Taille} ile: üç renkli küp ve ortada beyaz küp"),
 ('tip', "Çubuk yolunuza mı çıkıyor? Tutamağından, soldaki 3 küçük çizgiden sürükleyin. YopD yerini hatırlar."),

 ('h2', "Kaydırak yapmak", 'pencher'),
 ('ol', [
  "**{N:+ Ajouter...}** ile bir **{N:Cube}** ekleyin. **{N:Taille}** ile uzatıp tahta hâline getirin.",
  "**{N:Tourner}** düğmesine dokunun ve kırmızı halkayı çekin. Açı gösterilir ve her 15°'de bir oturur.",
  "**{N:Bouger}** düğmesine dokunun ve tahtayı yeşil okla yükseltin.",
  "**{N:Réglages}** penceresinin **{N:Comportement}** bölümünde **{N:Solide (ne bouge pas)}** seçin.",
  "Üstüne **{N:Tombe (gravité)}** ayarında bir **{N:Boule}** ekleyin. Oyunu başlatın: en alta kadar yuvarlanır.",
 ]),
 ('img', 'bandeau_2.jpg', "Tahta kırmızı halkayla 30° eğildi"),

 ('h2', "Kesin bir açı", 'angle'),
 ('p', "**{N:Réglages}** penceresinin **{N:Place}** bölümünde üç satır vardır: **{N:Rotation (degrés)}**, **{N:Pencher en avant / en arrière}** ve **{N:Pencher à gauche / à droite}**. Bir sayı yazın ya da kaydırıcıyı sürükleyin."),
 ('img', 'bandeau_4.jpg', "Bir çatı: bir yanı 35, öbür yanı -35 eğik"),

 ('h2', "Çalışmıyorsa", 'souci'),
 ('ul', [
  "**Çubuğu görmüyorum**: yalnızca 3D sahnede, bir nesne seçiliyken vardır. **{N:Pinceau}** ya da başka bir ızgara aracı açıksa onu kapatın.",
  "**Düğmeler gri**: nesne kilitlidir ya da ekranın üstündeki **{N:Déplacer}** kapalıdır.",
  "**Kırmızı ve mavi halka yok**: **{N:Personnage (joystick, saut)}** ya da **{N:Patrouille}** olan bir nesne her zaman dik durur.",
  "**Top tahtanın içinden geçiyor**: tahta **{N:Solide (ne bouge pas)}** değildir.",
  "**Oyun sırasında eğmek**: bir düğümle henüz mümkün değil. **{N:Tourner}** düğümü nesneyi yalnızca kendi çevresinde döndürür.",
 ]),

 ('h2', "Daha ileri gitmek için", 'plus'),
 ('p', "**{N:Exemples}** içinde çevrimiçi “Eğme denemesi” projesini açın: bir kaydırak, eğilecek bir tahta ve tamamlanacak bir çatı. Şunları da okuyun: [Izgarayla inşa etmek](guide:grille), [Davranış](guide:comportement)."),
]
