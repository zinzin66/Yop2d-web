"""Guide « Boutons et interface » (YopD), en français. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Boutons, curseurs et barres : l'interface dans YopD"
MENU = "Boutons et interface"
SOUS_TITRE = "Guide · avec des captures"
DESCRIPTION = "Poser et régler les éléments d'interface de YopD : bouton avec texte, curseur, interrupteur, barre de progression, leur couleur et leur style, avec des captures."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopD, à partir de l'essai 254."
PIED = "YopD · Boutons et interface"
BLOCS = [
 ('h2', "À quoi ça sert", 'but'),
 ('p', "Les éléments d'interface sont ce que le joueur touche ou lit à l'écran : un bouton, un curseur, une barre de vie, un compteur."),

 ('h2', "Poser un élément", 'poser'),
 ('ol', [
  "Dans une scène 2D, touche **{N:+ Ajouter}**.",
  "Choisis un élément, par exemple **{N:Bouton avec texte}**, **{N:Curseur}**, **{N:Interrupteur}**, **{N:Case à cocher}** ou **{N:Barre de progression}**.",
  "Tire-le à sa place, puis règle-le dans la fenêtre **{N:Réglages}**, à droite.",
 ]),
 ('tip', "Si la caméra bouge dans ton jeu, coche **{N:Fixé à l'écran}** : l'élément reste à sa place sur l'écran."),

 ('h2', "Régler un bouton", 'bouton'),
 ('img', 'interface_1.jpg', "Les réglages d'un bouton, dans la partie {N:Apparence}"),
 ('ul', [
  "**{N:Le texte}** : ce qui est écrit dessus. Le bouton **{N:Modifier le texte...}** ouvre la grande fenêtre, expliquée dans [Texte](guide:texte).",
  "**{N:Bouton ON / OFF}** : sur Oui, le bouton reste enfoncé, comme un interrupteur.",
  "**{N:Couleur}** : la couleur du bouton.",
 ]),

 ('h2', "Changer le style", 'style'),
 ('p', "Sous la couleur, le bouton **{N:Style...}** ouvre une petite fenêtre."),
 ('img', 'interface_2.jpg', "La fenêtre du style d'un bouton"),
 ('ul', [
  "**{N:Couleur du texte}** : **{N:Auto}** choisit tout seul des lettres claires ou foncées.",
  "**{N:Police}** : l'écriture du texte.",
  "**{N:Couleur du cadre}** : un trait autour du bouton. Avec une épaisseur de 0, il n'y a pas de trait.",
  "**L'arrondi des coins** : de carré à tout rond.",
  "**{N:Image}** : une image dans le bouton, à côté du texte, au-dessus ou toute seule.",
 ]),
 ('p', "**{N:Style de départ}** remet tout comme au début."),
 ('p', "À partir de l'essai 260, les autres éléments ont aussi leur bouton **{N:Style...}**, avec leurs propres réglages :"),
 ('ul', [
  "**{N:Barre de progression}** : cadre, arrondi et **{N:Image}** : la barre devient ton image, qui se découvre peu à peu.",
  "**{N:Interrupteur}** et **{N:Curseur}** : cadre, arrondi, **{N:Couleur de la piste}** et **{N:Couleur du rond}**.",
  "**{N:Case à cocher}** : cadre, arrondi et **{N:Couleur du signe}**.",
  "**{N:Étoiles}** : **{N:Étoiles vides}** et **{N:Image}**, pour mettre ton dessin à la place de l'étoile.",
  "**{N:Joystick}** : **{N:Couleur de la boule}**, **{N:Image du socle}** et **{N:Image de la boule}**.",
  "**{N:Bouton d'action}** : couleur du texte, police, cadre, **{N:Texte (vide = auto)}** et image.",
 ]),

 ('h2', "Un curseur ou une barre", 'curseur'),
 ('p', "**{N:Départ, min, max}** : la valeur au début du jeu, la plus petite et la plus grande."),
 ('img', 'interface_3.jpg', "Un curseur qui commence à 25, entre 0 et 100"),

 ('h2', "Choisir une couleur", 'couleur'),
 ('p', "Prends une couleur toute prête, glisse le doigt dans le grand carré, ou écris son code. La pipette prend une couleur dans la scène."),
 ('img', 'interface_4.jpg', "Le choix de la couleur, ouvert depuis {N:Couleur}"),

 ('h2', "Les brancher avec des nœuds", 'noeuds'),
 ('ul', [
  "**{N:Au clic sur un objet}** : le joueur touche un bouton.",
  "**{N:Quand un élément d'interface change}** : le joueur a changé un interrupteur, une case ou un curseur.",
  "**{N:Valeur d'un objet}**, réglé sur **{N:Progression}** : lire la valeur d'un curseur ou d'une barre.",
  "**{N:Modifier la progression}** : remplir ou vider une barre.",
 ]),

 ('h2', "Si ça ne marche pas", 'souci'),
 ('ul', [
  "**Le bouton ne fait rien** : il lui faut un nœud **{N:Au clic sur un objet}**.",
  "**Le bouton est caché** : donne-lui un **Z** plus grand.",
  "**Pas de bouton pour le style** : mets YopD à jour (essai 260 ou plus). Il n'existe pas dans une scène 3D.",
 ]),

 ('h2', "Pour aller plus loin", 'plus'),
 ('p', "Pour la place, la taille et l'opacité, lis [Réglages d'un objet](guide:objet). Pour retenir un score ou un choix, lis [Variables](guide:variables)."),
]
