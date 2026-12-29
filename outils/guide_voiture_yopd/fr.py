TITRE = "Faire une voiture à conduire dans YopNext"
MENU = "Faire une voiture (3D)"
SOUS_TITRE = "Guide · avec des captures"
DESCRIPTION = "Une voiture 3D qui accélère, freine, dérape et saute dans YopNext, sans aucun nœud : les commandes, les 5 modèles, les réglages, ton propre modèle 3D."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopNext, à partir de l'essai 282. Les captures sont en français."
PIED = "YopNext · Faire une voiture (3D)"
BLOCS = [

 ('h2', "La voiture toute prête", 'prete'),
 ('ol', [
  "Dans une scène 3D, touche **{N:+ Ajouter...}**, puis **{N:Voiture}**.",
  "Touche **{N:▶  Jouer}**. Elle roule **sans aucun nœud**, et la caméra la suit.",
 ]),
 ('img', 'voiture_1.jpg', "Le projet d'essai : le petit camion, ses commandes et un compteur"),

 ('h2', "Conduire", 'conduire'),
 ('ul', [
  "**{N:Accélérer}** : elle avance. **{N:Freiner}** : elle freine. Garde le doigt dessus : elle recule.",
  "**<** et **>** : elle tourne.",
  "**{N:Frein à main}** pendant un virage : elle dérape.",
  "Sur PC : les flèches du clavier, et la barre d'espace pour le frein à main.",
 ]),
 ('img', 'voiture_2.jpg', "Un virage avec {N:Frein à main} : elle glisse et laisse des traces"),

 ('h2', "Les réglages", 'reglages'),
 ('p', "Choisis la voiture. Dans **{N:Réglages}**, partie **{N:Comportement}**, touche **{N:Réglages...}**."),
 ('img', 'voiture_3.jpg', "La façon de bouger {N:Voiture} et ses réglages"),
 ('ul', [
  "**{N:Commandes}** : **{N:Flèches et pédales}**, **{N:Joystick et pédales}**, **{N:Joystick seul}** (haut = accélérer, bas = freiner) ou **{N:Pencher l'appareil}**.",
  "**{N:Modèle}** : **{N:Petite voiture}**, **{N:Voiture de course}**, **{N:Tout-terrain}**, **{N:Camion}** ou **{N:Kart}**. Il remplit les six nombres d'un coup.",
  "**{N:Adhérence (%)}** : plus le nombre est petit, plus elle glisse.",
  "**{N:Suspension (%)}** : petit nombre = molle, elle se balance. Grand nombre = dure.",
  "**{N:Braquage (°)}** : plus le nombre est grand, plus elle tourne court.",
  "**{N:Se remet sur ses roues}** : retournée, elle se redresse toute seule après 2 secondes.",
 ]),
 ('tip', "Choisis d'abord le modèle, puis change les nombres : un nouveau modèle les remplace tous."),

 ('h2', "Avec ton propre modèle 3D", 'modele'),
 ('ol', [
  "Importe ton modèle et pose-le dans la scène.",
  "Dans **{N:Réglages}**, partie **{N:Comportement}**, choisis **{N:Voiture}**.",
 ]),
 ('p', "Les roues tournent si ce sont des pièces séparées, avec un nom qui commence par `wheel` ou `roue`. Sinon, la voiture roule quand même, mais ses roues restent immobiles."),

 ('h2', "Une voiture sans joueur", 'seule'),
 ('p', "Mets **{N:Commandes}** sur **{N:Aucune}** : la voiture reste garée. Pour qu'elle roule toute seule, relie **{N:Au démarrage}** au nœud **{N:Avancer}** : 5 = 5 mètres par seconde, soit 18 km/h."),

 ('h2', "Bruit, poussière et compteur", 'bruit'),
 ('ul', [
  "**{N:Son du moteur...}** : le bruit du moteur, éteint au départ. Lis [Moteur, poussière et traces](guide:objet#moteur).",
  "**{N:Poussière et traces...}** : déjà allumé sur la voiture toute prête.",
  "**{N:Compteur de vitesse}** : ajoute-le dans ta scène HUD. Il montre la vitesse de l'objet que la caméra suit.",
 ]),
 ('img', 'voiture_4.jpg', "Elle saute du tremplin"),

 ('h2', "Si ça ne marche pas", 'souci'),
 ('ul', [
  "**{N:Voiture} n'est pas dans la liste** : elle n'existe que dans une scène 3D.",
  "**Elle recule quand j'accélère** : l'avant de ton modèle est du mauvais côté. Retourne-le dans un logiciel 3D, ou prends-en un autre.",
  "**Elle traverse un mur** : règle le mur sur **{N:Solide (ne bouge pas)}**.",
  "**La caméra ne la suit pas** : dans **{N:Réglages de la scène...}**, partie **{N:Caméra}**, choisis-la dans **{N:Suivre l'objet}**.",
  "**La voiture d'un ancien projet ne dérape pas** : c'est encore un personnage. Dans **{N:Comportement}**, choisis **{N:Voiture}**.",
 ]),

 ('h2', "Pour aller plus loin", 'plus'),
 ('p', "Dans **{N:Exemples}**, ouvre le projet en ligne « Essai voiture » : un tremplin, un slalom, des caisses et des bosses. Lis aussi [Caméra d'une scène 3D](guide:camera-3d) et [Comportement](guide:comportement)."),
]
