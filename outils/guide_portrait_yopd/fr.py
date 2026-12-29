"""Guide « Portrait animé » (YopNext), en français.
Mise en forme : **gras**, `code`, [texte](guide:autre_guide), {N:nom français d'un bouton de YopNext} (traduit tout seul),
{N:clé|texte} quand le français montre un autre texte que la clé (l'outil « Points »)."""
TITRE = "Le portrait animé : une image qui cligne des yeux et parle"
MENU = "Portrait animé"
SOUS_TITRE = "Guide · avec une vidéo et des captures"
DESCRIPTION = "Dans YopNext, une seule image d'un personnage vu de face devient un portrait vivant : il cligne des yeux, respire, penche la tête et parle. On entoure la tête, les yeux et la bouche au doigt."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopNext, à partir de l'essai 210. La vidéo et les captures viennent de l'essai 211, en français."
PIED = "YopNext · le portrait animé"
BLOCS = [
 ('h2', "Ce qu'on va faire", 'but'),
 ('p', "Avec **une seule image** d'un personnage, YopNext fabrique un portrait vivant : il **cligne des yeux**, **respire**, **penche la tête** et **parle** (sa bouche s'ouvre et se ferme). Il suffit de montrer à YopNext où sont la tête, les yeux, la bouche et le cou."),
 ('video', 'k1eGkgPxdeE', "La vidéo : faire un portrait animé du début à la fin"),
 ('tip', "Choisis une image où le personnage est **vu de face**, les yeux bien ouverts. Avec un fond transparent, le résultat est plus propre."),

 ('h2', "1. Importer l'image du personnage", 'image'),
 ('ol', [
  "Ouvre les **{N:Assets}**, puis le dossier **{N:Images}**.",
  "Touche **{N:Importer...}** et choisis l'image sur ta tablette.",
 ]),
 ('img', 'portrait_1.jpg', "L'image « femme1 » dans le dossier {N:Images}"),

 ('h2', "2. Ouvrir l'outil Portrait animé", 'ouvrir'),
 ('ol', [
  "Toujours dans les {N:Assets}, descends jusqu'au dossier **{N:Portraits}**.",
  "Touche **{N:Créer}**.",
 ]),
 ('img', 'portrait_2.jpg', "Le dossier {N:Portraits}, encore vide, et le bouton {N:Créer}"),
 ('p', "On peut aussi ouvrir l'outil par **{N:Outils}** → **{N:Portrait animé...}**. Pour retoucher un portrait déjà fait : choisis-le dans {N:Portraits}, puis touche **{N:Modifier}**."),

 ('h2', "3. Choisir l'image et donner un nom", 'choisir'),
 ('ol', [
  "Touche **{N:Image...}** : les images du projet s'affichent en vignettes. Touche la tienne.",
  "Écris un **{N:Nom}** (ici « Portrait »).",
 ]),
 ('img', 'portrait_3.jpg', "L'outil {N:Portrait animé} : à gauche les boutons, en haut les 5 parties, en bas la barre d'outils"),
 ('p', "En haut, cinq onglets : **{N:Tête}**, **{N:Œil gauche}**, **{N:Œil droit}**, **{N:Bouche}** et **{N:Cou}**. Une coche ✓ apparaît quand une partie est faite."),

 ('h2', "4. Entourer la tête, les yeux et la bouche", 'entourer'),
 ('p', "Commence par l'onglet **{N:Tête}**. La barre d'outils, en bas, sert à tracer le contour :"),
 ('ul', [
  "**{N:Points (outil)|Points}** : touche l'image pour poser un point. Glisse un point pour l'ajuster. Glisse un **petit rond** (au milieu d'un côté) pour ajouter un point.",
  "**{N:Entourer}** : fais le tour de la partie avec le doigt, d'un seul trait.",
  "**{N:Main}** : déplace l'image sans rien dessiner.",
  "**{N:Bouger}** : fait glisser toute une partie d'un coup (un œil mal placé, par exemple).",
  "**{N:Enlever}** : touche un point sans bouger, il devient blanc ; {N:Enlever} le supprime.",
  "**↶** et **↷** reviennent en arrière ou refont, autant de fois qu'il faut (à partir de l'essai 259). **{N:Tout voir}** : montre l'image entière.",
 ]),
 ('tip', "Pour **zoomer**, écarte deux doigts sur l'image, quel que soit l'outil choisi. Rien ne se dessine pendant le zoom."),
 ('img', 'portrait_4.jpg', "Le contour de l'œil gauche, en points : le point blanc est choisi, {N:Enlever} est prêt"),
 ('p', "Une fois la tête entourée, YopNext place **tout seul** les yeux et la bouche une première fois (le bouton **{N:Trouver pour moi}** fait pareil). Vérifie chaque onglet et corrige ce qui est mal placé. Touche un œil ou la bouche sur l'image pour passer directement à cette partie."),
 ('att', "Entoure la tête **large**, avec ses cheveux : une mèche qui dépasse du contour reste immobile quand la tête penche."),
 ('img', 'portrait_5.jpg', "Toutes les parties sont faites : chaque onglet a sa coche ✓"),
 ('p', "Dernier onglet, **{N:Cou}** : un point jaune est posé sous le menton. C'est autour de lui que la tête penche. Glisse-le si besoin."),

 ('h2', "5. Essayer, enregistrer, poser dans la scène", 'finir'),
 ('ul', [
  "**{N:Essayer}** : le portrait s'anime (clins d'œil, respiration, tête qui penche). **{N:Retoucher}** revient au contour.",
  "**{N:Parler}** : la bouche s'ouvre et se ferme, pour vérifier la bouche.",
  "**{N:Enregistrer}** : le portrait rejoint le dossier {N:Portraits} des {N:Assets}.",
  "**{N:Poser dans la scène}** : un objet **{N:Portrait}** apparaît dans la scène, déjà animé.",
 ]),
 ('tip', "Le portrait est un seul fichier, avec son image : il part tout seul avec ton jeu exporté."),

 ('h2', "6. Le faire parler avec les nœuds", 'noeuds'),
 ('p', "Sans rien faire, le portrait cligne des yeux, respire et penche la tête de temps en temps. Pour aller plus loin, deux nœuds :"),
 ('ul', [
  "**{N:Faire parler (portrait)}** : la bouche bouge pendant le nombre de secondes choisi (0 = il se tait).",
  "**{N:Pencher la tête (portrait)}** : {N:À gauche}, {N:À droite}, {N:Tout droit} ou {N:Toute seule}.",
 ]),
 ('p', "Par exemple : **{N:Au démarrage}** → **{N:Faire parler (portrait)}** pendant 3 secondes, pendant qu'un texte s'affiche."),

 ('h2', "Pour aller plus loin", 'plus'),
 ('p', "Un portrait est parfait pour les histoires : lis [Le mode Novel](guide:novel) pour construire une histoire en cartes."),
]
