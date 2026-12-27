"""Guide « Bouger, tourner, pencher (3D) » (YopD), langue : fr. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Bouger, tourner et pencher un objet 3D dans YopD"
MENU = "Bouger, tourner, pencher (3D)"
SOUS_TITRE = "Guide · avec des captures"
DESCRIPTION = "Le petit bandeau des objets 3D de YopD : bouger, tourner, pencher, agrandir, poser au sol. Pour faire un toboggan, un toit ou un tonneau couché."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopD, à partir de l'essai 280. Les captures sont en français."
PIED = "YopD · Bouger, tourner, pencher (3D)"
BLOCS = [
 ('h2', "À quoi ça sert", 'but'),
 ('p', "Dans une scène 3D, un petit bandeau apparaît dès que tu touches un objet. Il sert à le bouger, le tourner, le pencher et changer sa taille : un toboggan, un toit, un tonneau couché."),
 ('img', 'bandeau_1.jpg', "Le bandeau, en haut : ici, le toboggan est choisi"),

 ('h2', "Les boutons du bandeau", 'boutons'),
 ('ul', [
  "**{N:Bouger}** : une flèche déplace l'objet dans un seul sens. L'anneau jaune le tourne.",
  "**{N:Tourner}** : l'anneau **jaune** tourne l'objet, le **rouge** le penche en avant ou en arrière, le **bleu** à gauche ou à droite.",
  "**{N:Taille}** : un cube de couleur étire l'objet dans un seul sens. Le cube blanc agrandit tout.",
  "**{N:Au sol (bandeau)|Au sol}** : pose l'objet par terre, même s'il est penché.",
  "**{N:Droit (bandeau)|Droit}** : l'objet n'est plus penché.",
  "**X** : ferme le bandeau, et plus aucun objet n'est choisi. Pratique quand il n'y a plus de vide à toucher.",
 ]),
 ('img', 'bandeau_3.jpg', "Avec {N:Taille} : trois cubes de couleur, et le cube blanc au milieu"),
 ('tip', "Le bandeau te gêne ? Tire-le par sa poignée, les 3 petits traits à gauche. YopD retient sa place."),

 ('h2', "Faire un toboggan", 'pencher'),
 ('ol', [
  "Avec **{N:+ Ajouter...}**, ajoute un **{N:Cube}**. Avec **{N:Taille}**, étire-le pour en faire une planche.",
  "Touche **{N:Tourner}** et tire l'anneau rouge. L'angle s'affiche et s'accroche tous les 15°.",
  "Touche **{N:Bouger}** et monte la planche avec la flèche verte.",
  "Dans **{N:Réglages}**, partie **{N:Comportement}**, choisis **{N:Solide (ne bouge pas)}**.",
  "Ajoute une **{N:Boule}** au-dessus, en **{N:Tombe (gravité)}**. Lance le jeu : elle roule jusqu'en bas.",
 ]),
 ('img', 'bandeau_2.jpg', "La planche est penchée de 30° avec l'anneau rouge"),

 ('h2', "Un angle précis", 'angle'),
 ('p', "Dans **{N:Réglages}**, partie **{N:Place}**, il y a trois lignes : **{N:Rotation (degrés)}**, **{N:Pencher en avant / en arrière}** et **{N:Pencher à gauche / à droite}**. Tape un nombre ou fais glisser le curseur."),
 ('img', 'bandeau_4.jpg', "Un toit : un côté penché de 35, l'autre de -35"),

 ('h2', "Si ça ne marche pas", 'souci'),
 ('ul', [
  "**Je ne vois pas le bandeau** : il n'existe que dans une scène 3D, avec un objet choisi. Si **{N:Pinceau}** ou un autre outil de la grille est allumé, range-le.",
  "**Les boutons sont gris** : l'objet a un cadenas, ou **{N:Déplacer}** est éteint en haut de l'écran.",
  "**Pas d'anneau rouge ni bleu** : un objet **{N:Personnage (joystick, saut)}** ou **{N:Patrouille}** reste toujours debout.",
  "**La boule traverse la planche** : la planche n'est pas **{N:Solide (ne bouge pas)}**.",
  "**Pencher pendant le jeu** : pas encore possible avec un nœud. Le nœud **{N:Tourner}** fait seulement tourner l'objet sur lui-même.",
 ]),

 ('h2', "Pour aller plus loin", 'plus'),
 ('p', "Dans **{N:Exemples}**, ouvre le projet en ligne « Essai pencher » : un toboggan, une planche à pencher et un toit à finir. Lis aussi [Construire avec la grille](guide:grille) et [Comportement](guide:comportement)."),
]
