TITRE = "YopNext'te sürülebilen bir araba yapmak"
MENU = "Araba yapmak (3D)"
SOUS_TITRE = "Rehber · ekran görüntüleriyle"
DESCRIPTION = "YopNext'te hızlanan, fren yapan, kayan ve zıplayan bir 3D araba, tek bir düğüm bile olmadan: kontroller, 5 hazır ayar, ayarlar, kendi 3D modelin."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext için, 282 numaralı deneme sürümünden itibaren. Ekran görüntüleri Fransızcadır."
PIED = "YopNext · Araba yapmak (3D)"
BLOCS = [

 ('h2', "Hazır araba", 'prete'),
 ('ol', [
  "Bir 3D sahnede **{N:+ Ajouter...}** düğmesine, sonra **{N:Voiture}** seçeneğine dokun.",
  "**{N:▶  Jouer}** düğmesine dokun. **Tek bir düğüm olmadan** gider ve kamera onu izler.",
 ]),
 ('img', 'voiture_1.jpg', "Deneme projesi: küçük kamyon, kontrolleri ve bir hız göstergesi"),

 ('h2', "Sürmek", 'conduire'),
 ('ul', [
  "**{N:Accélérer}**: ileri gider. **{N:Freiner}**: fren yapar. Parmağını basılı tut: geri gider.",
  "**<** ve **>**: döner.",
  "Virajda **{N:Frein à main}**: kayar (drift).",
  "PC'de: klavyedeki oklar, el freni için boşluk tuşu.",
 ]),
 ('img', 'voiture_2.jpg', "{N:Frein à main} ile bir viraj: kayar ve iz bırakır"),

 ('h2', "Ayarlar", 'reglages'),
 ('p', "Arabayı seç. **{N:Réglages}** penceresinin **{N:Comportement}** bölümünde **{N:Réglages...}** düğmesine dokun."),
 ('img', 'voiture_3.jpg', "{N:Voiture} hareket biçimi ve ayarları"),
 ('ul', [
  "**{N:Commandes}**: **{N:Flèches et pédales}**, **{N:Joystick et pédales}**, **{N:Joystick seul}** (yukarı = gaz, aşağı = fren) veya **{N:Pencher l'appareil}**.",
  "**{N:Modèle}**: **{N:Petite voiture}**, **{N:Voiture de course}**, **{N:Tout-terrain}**, **{N:Camion}** veya **{N:Kart}**. Altı sayıyı bir seferde doldurur.",
  "**{N:Adhérence (%)}**: sayı ne kadar küçükse o kadar çok kayar.",
  "**{N:Suspension (%)}**: küçük sayı = yumuşak, sallanır. Büyük sayı = sert.",
  "**{N:Braquage (°)}**: sayı ne kadar büyükse o kadar keskin döner.",
  "**{N:Se remet sur ses roues}**: ters dönerse 2 saniye sonra kendi kendine doğrulur.",
 ]),
 ('tip', "Önce hazır ayarı seç, sonra sayıları değiştir: yeni bir hazır ayar hepsinin yerine geçer."),

 ('h2', "Kendi 3D modelinle", 'modele'),
 ('ol', [
  "Modelini içe aktar ve sahneye koy.",
  "**{N:Réglages}** penceresinin **{N:Comportement}** bölümünde **{N:Voiture}** seç.",
 ]),
 ('p', "Tekerlekler, adı `wheel` veya `roue` ile başlayan ayrı parçalarsa döner. Değilse araba yine gider, ama tekerlekleri dönmez."),

 ('h2', "Oyuncusuz araba", 'seule'),
 ('p', "**{N:Commandes}** ayarını **{N:Aucune}** yap: araba park hâlinde kalır. Kendi kendine gitmesi için **{N:Au démarrage}** düğümünü **{N:Avancer}** düğümüne bağla: 5 = saniyede 5 metre, yani 18 km/sa."),

 ('h2', "Ses, toz ve hız göstergesi", 'bruit'),
 ('ul', [
  "**{N:Son du moteur...}**: motor sesi, başta kapalıdır. [Motor, toz ve lastik izleri](guide:objet#moteur) yardımını oku.",
  "**{N:Poussière et traces...}**: hazır arabada zaten açıktır.",
  "**{N:Compteur de vitesse}**: HUD sahnene ekle. Kameranın izlediği nesnenin hızını gösterir.",
 ]),
 ('img', 'voiture_4.jpg', "Rampadan zıplıyor"),

 ('h2', "Çalışmıyorsa", 'souci'),
 ('ul', [
  "**{N:Voiture} listede yok**: yalnızca 3D sahnede vardır.",
  "**Gaza basınca geri gidiyor**: modelinin önü yanlış tarafta. Onu bir 3D programında çevir ya da başka bir model kullan.",
  "**Duvarın içinden geçiyor**: duvarı **{N:Solide (ne bouge pas)}** yap.",
  "**Kamera onu izlemiyor**: **{N:Réglages de la scène...}** penceresinin **{N:Caméra}** bölümünde, **{N:Suivre l'objet}** için onu seç.",
  "**Eski bir projedeki araba kaymıyor**: o hâlâ bir karakter. **{N:Comportement}** bölümünde **{N:Voiture}** seç.",
 ]),

 ('h2', "Daha ileri gitmek için", 'plus'),
 ('p', "**{N:Exemples}** içinde “Araba denemesi” çevrimiçi projesini aç: rampa, slalom, kutular ve tümsekler. [3D sahnenin kamerası](guide:camera-3d) ve [Davranış](guide:comportement) yardımlarını da oku."),
]
