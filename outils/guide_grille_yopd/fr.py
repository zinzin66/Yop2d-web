"""Guide « Construire avec la grille (3D) » (YopNext), langue : fr. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Construire avec la grille aimantée dans YopNext"
MENU = "Construire avec la grille (3D)"
SOUS_TITRE = "Guide · avec des captures"
DESCRIPTION = "Construire une maison ou une route en 3D dans YopNext : la grille colle les pièces bord à bord, avec pinceau, rectangle et gomme, et les murs sont solides."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopNext, à partir de l'essai 276. Les captures sont en français."
PIED = "YopNext · Construire avec la grille (3D)"
BLOCS = [
 ('h2', "À quoi ça sert", 'but'),
 ('p', "Dans une scène 3D, la grille aimantée colle les pièces bord à bord : murs, sols, routes. Tu construis une maison sans régler chaque position à la main."),

 ('h2', "Allumer la grille", 'allumer'),
 ('img', 'grille_1.jpg', "La fenêtre {N:Grille aimantée} : en haut, le bouton quadrillage est bleu"),
 ('ol', [
  "Ouvre une scène 3D et touche le bouton quadrillage, en haut, à côté de **{N:Déplacer}**. Il devient bleu et la fenêtre s'ouvre.",
  "Touche un mur de ton bâtiment.",
  "Touche **{N:Comme l'objet}** sous **{N:Taille des cases}**, puis sous **{N:Hauteur d'un étage}** : la grille prend la taille de ce mur.",
 ]),
 ('tip', "Allumer la grille ne déplace rien. La croix ferme la fenêtre, mais la grille reste allumée : touche le bouton quadrillage pour revoir la fenêtre, et encore une fois pour éteindre."),

 ('h2', "Placer une pièce", 'placer'),
 ('ul', [
  "**Glisser au doigt** : la pièce se colle aux cases.",
  "**{N:Tourner d'un quart}** : la pièce tourne de 90°.",
  "**{N:Dupliquer à côté}** : une copie se pose juste à côté, bord à bord.",
  "**{N:Étage}** : choisis l'étage avec − et +. Les nouveaux objets arrivent là, et **{N:Y poser l'objet}** y met la pièce choisie.",
 ]),

 ('h2', "Construire plus vite : pinceau, rectangle, gomme", 'pinceau'),
 ('p', "Touche d'abord la pièce à copier, puis choisis un outil :"),
 ('ul', [
  "**{N:Pinceau}** : glisse le doigt, les pièces se posent dessous.",
  "**{N:Rectangle}** : glisse d'un coin à l'autre. Un mur fait le tour, un sol remplit tout.",
  "**{N:Gomme}** : passe sur les pièces à enlever. Seules celles qui sont pareilles à la première touchée partent.",
 ]),
 ('img', 'grille_2.jpg', "Avec le pinceau, les sols se posent l'un à côté de l'autre"),
 ('img', 'grille_3.jpg', "Avec le rectangle : les murs font le tour, puis le sol remplit"),
 ('tip', "**↶** annule tout un geste d'un coup. Pour bouger la vue pendant que tu peins, pose deux doigts. Pour ranger l'outil, touche-le encore."),

 ('h2', "Des murs solides d'un coup", 'solide'),
 ('p', "Grille allumée, un modèle 3D ajouté arrive déjà en **{N:Solide (ne bouge pas)}**, avec la forme **{N:Exacte}** : le mur arrête le joueur, la porte le laisse passer. Ses copies aussi. Grille éteinte, il arrive en **{N:Décor (traversable)}**."),
 ('p', "Ton bâtiment est déjà construit ? Règle une seule pièce :"),
 ('ol', [
  "Touche un mur. Dans **{N:Réglages}**, partie **{N:Comportement}**, touche **{N:Réglages...}**.",
  "Choisis **{N:Solide (ne bouge pas)}**.",
  "En haut de la fenêtre, touche **{N:Appliquer aux pareils}**. Tous les murs faits avec ce modèle prennent les mêmes réglages.",
 ]),
 ('img', 'grille_4.jpg', "Le nombre dit combien d'autres pièces seront réglées"),
 ('tip', "Recommence pour chaque sorte de pièce : sol, porte, fenêtre. Ce bouton marche aussi en 2D. Pour une forme simple (cube, rond...), seules les pièces de même couleur et de même taille sont réglées."),

 ('h2', "Si ça ne marche pas", 'souci'),
 ('ul', [
  "**Je ne vois pas le bouton quadrillage** : il n'existe que dans une scène 3D.",
  "**Il reste un trou entre les pièces** : les cases n'ont pas la taille de la pièce. Touche la pièce, puis **{N:Comme l'objet}**.",
  "**La gomme laisse une pièce** : elle a un cadenas. Enlève-le dans la liste des objets.",
  "**Le pinceau refuse un prefab** : utilise **{N:Dupliquer à côté}**.",
  "**On ne peut plus marcher dans l'herbe** : elle est arrivée solide. Remets-la en **{N:Décor (traversable)}**.",
 ]),

 ('h2', "Pour aller plus loin", 'plus'),
 ('p', "Dans **{N:Exemples}**, ouvre le projet en ligne « Essai grille aimantée » : une maison déjà montée et des pièces à assembler. Lis aussi [Comportement](guide:comportement) et [Prefab](guide:prefab)."),
]
