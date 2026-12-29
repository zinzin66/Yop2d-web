"""Guide « Réglages de la scène » (YopNext), en français. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Les réglages de la scène dans YopNext"
MENU = "Réglages de la scène"
SOUS_TITRE = "Guide · avec des captures"
DESCRIPTION = "La fenêtre « Réglages de la scène » de YopNext : images par seconde, caméra qui suit le héros, fond, ciel, gravité, musique et style de l'image, sans aucun nœud."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopNext, à partir de l'essai 254. Les captures sont en anglais."
PIED = "YopNext · Réglages de la scène"
BLOCS = [
 ('h2', "À quoi ça sert", 'but'),
 ('p', "Cette fenêtre règle ce qui concerne **toute la scène** et pas un seul objet : la caméra, le fond, la gravité, la musique, les couleurs de l'image."),

 ('h2', "Ouvrir la fenêtre", 'ouvrir'),
 ('ol', [
  "Dans la fenêtre **{N:Réglages}**, à droite, touche **{N:Réglages de la scène...}**, tout en haut. Le bouton est là même si aucun objet n'est choisi.",
  "Touche un des 5 onglets : **{N:Affichage}**, **{N:Caméra}**, **{N:Ambiance}**, **{N:Physique, son}** ou **{N:Image}**.",
 ]),
 ('img', 'scene_1.jpg', "Le bouton {N:Réglages de la scène...} est juste sous le nom et le tag de l'objet"),
 ('tip', "C'est l'état **au départ** de la scène. Un nœud peut le changer ensuite pendant le jeu : c'est lui qui gagne."),

 ('h2', "{N:Affichage}", 'affichage'),
 ('p', "Attention, cet onglet vaut pour **tout le jeu**, les autres seulement pour la scène ouverte."),
 ('img', 'scene_2.jpg', "L'onglet {N:Affichage}"),
 ('ul', [
  "**{N:Images par seconde}** : **{N:Maximum}** pour le plus fluide, 60 ou 30 pour user moins de batterie.",
  "**{N:Montrer les images par seconde}** : un petit compteur pendant le jeu, pratique pour voir si ça rame.",
  "**{N:Le joueur peut changer la qualité}** : une roue dentée apparaît pendant le jeu, et le joueur choisit lui-même.",
  "**{N:Qualité 3D}** (en 3D) : avec **{N:Automatique}**, la qualité baisse toute seule si l'appareil a du mal.",
 ]),

 ('h2', "{N:Caméra}", 'camera'),
 ('p', "Pour que la caméra suive ton héros, choisis-le dans **{N:Suivre l'objet}**. C'est tout."),
 ('img', 'scene_3.jpg', "L'onglet {N:Caméra} d'une scène 2D"),
 ('img', 'scene_6.jpg', "L'onglet {N:Caméra} d'une scène 3D"),
 ('ul', [
  "**{N:Vue}** (en 3D) : **{N:Comme dans l'éditeur}**, **{N:Derrière lui}**, **{N:Dans ses yeux}** ou **{N:De dessus}**. Il faut d'abord choisir un objet à suivre.",
  "**{N:Champ de vision}** (en 3D) : un grand nombre montre plus de décor, un petit fait un zoom.",
  "**{N:Distance de vue}** (en 3D) : au-delà, le décor n'est plus dessiné.",
  "**{N:Garder la vue actuelle}** (en 3D) : le jeu partira toujours de la vue que tu as en ce moment dans l'éditeur.",
 ]),
 ('p', "Pour tout comprendre sur les 4 vues, lis [Caméra d'une scène 3D](guide:camera-3d)."),

 ('h2', "{N:Ambiance}", 'ambiance'),
 ('p', "**En 2D**, il y a un seul réglage : **{N:Fond pendant le jeu}**. Touche **{N:Changer}** pour prendre une autre couleur que le noir. Tu la verras en lançant le jeu."),
 ('p', "**En 3D**, choisis d'abord un ciel parmi les vignettes : la lumière et le brouillard se règlent tout seuls avec lui. Ensuite, tu peux retoucher :"),
 ('img', 'scene_7.jpg', "L'onglet {N:Ambiance} d'une scène 3D"),
 ('ul', [
  "**{N:Ciel}** : la couleur du ciel, si tu as choisi **{N:Couleur unie}**.",
  "**{N:Lumière générale}** : la lumière dans les zones à l'ombre.",
  "**{N:Brouillard}** : de **{N:Aucun}** à épais.",
  "**{N:Soleil}** : sa hauteur, sa direction et sa force. Bas sur l'horizon, il fait de longues ombres.",
 ]),

 ('h2', "{N:Physique, son}", 'physique'),
 ('p', "Ici, tu règles comment les objets tombent et ce qu'on entend."),
 ('img', 'scene_4.jpg', "L'onglet {N:Physique, son}"),
 ('ul', [
  "**{N:Gravité}** : plus le nombre est grand, plus tout tombe vite. 0 = tout flotte.",
  "**{N:Musique}** : une musique de tes Assets, **{N:Silence}**, ou **{N:Rien ne change}** pour garder celle de la scène d'avant.",
  "**{N:Volume}** : le volume de la musique.",
 ]),

 ('h2', "{N:Image}", 'image'),
 ('p', "Cet onglet change les couleurs de toute l'image, comme au cinéma. Commence par **{N:Style tout prêt}**, par exemple **{N:Cinéma}** ou **{N:Rêve}**, puis retouche les curseurs si tu veux."),
 ('img', 'scene_5.jpg', "L'onglet {N:Image} et sa première page, {N:Couleurs et netteté}"),
 ('ul', [
  "**{N:Bords lissés}** : les bords des objets sont moins en escalier.",
  "**{N:Exposition}** : l'image est plus claire ou plus sombre.",
  "**{N:Saturation}** : 100 = normal, 0 = noir et blanc.",
  "**{N:Température}** : à gauche, des couleurs froides ; à droite, des couleurs chaudes.",
  "**{N:Lumières et objectif}** : la deuxième page, avec le halo des lumières, les coins sombres, le grain et le flou de vitesse (visible seulement pendant le jeu).",
 ]),
 ('tip', "Pour tout enlever d'un coup, choisis le style **{N:Aucun effet}**."),

 ('h2', "Si ça ne marche pas", 'souci'),
 ('ul', [
  "**La caméra ne suit pas le héros** : **{N:Suivre l'objet}** est resté sur **{N:Aucun}**, ou un nœud change la caméra.",
  "**Le fond reste noir pendant le jeu** : en 2D, change **{N:Fond pendant le jeu}** dans l'onglet **{N:Ambiance}**.",
  "**On n'entend pas la musique** : regarde **{N:Musique}** et **{N:Volume}**, puis le son de l'appareil.",
  "**Le jeu rame** : choisis le style **{N:Aucun effet}**, et en 3D mets **{N:Qualité 3D}** sur **{N:Basse}**.",
 ]),

 ('h2', "Pour aller plus loin", 'plus'),
 ('p', "Pour régler un seul objet, lis [Le comportement d'un objet](guide:comportement). Pour composer ta musique, lis [Créer une musique](guide:musique)."),
]
