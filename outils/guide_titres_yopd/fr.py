"""Guide « Faire un beau titre » (YopNext), en français. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Faire un beau titre pour son jeu"
MENU = "Titres"
SOUS_TITRE = "Guide · avec des captures"
DESCRIPTION = "Dans YopNext, l'outil Titres transforme un texte en logo de jeu : 12 modèles, des palettes de couleurs, du relief, des images dans les lettres et des animations, sans aucun nœud."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopNext, à partir de l'essai 252. Les captures sont en français."
PIED = "YopNext · l'outil Titres"
BLOCS = [
 ('h2', "Ce qu'on va faire", 'but'),
 ('p', "L'outil **{N:Titres}** transforme quelques mots en **vrai titre de jeu** : lettres en or, en glace ou en flammes, avec du relief, une ombre et même une animation. Tout se fait en touchant, **sans logiciel de dessin**."),
 ('tip', "Pressé ? Ouvre l'outil, écris ton titre, touche un modèle, puis **{N:Poser dans la scène}**. C'est tout."),

 ('h2', "1. Ouvrir l'outil", 'ouvrir'),
 ('p', "Dans une scène 2D, touche **{N:Outils}**, puis **{N:Titres...}**."),
 ('img', 'menus/{langue}/outils.png', "Le menu {N:Outils} : {N:Titres...} est dans le groupe {N:Images et décors}"),
 ('p', "Tu as déjà un texte dans ta scène ? Ouvre la [fenêtre Texte](guide:texte), page **{N:Style}**, et touche **{N:En faire un titre...}** : l'outil s'ouvre avec tes mots."),

 ('h2', "2. Écrire et choisir un modèle", 'modele'),
 ('ol', [
  "Écris ton titre dans la case au-dessus de l'image. **{N:+ Ligne}** ajoute une ligne, jusqu'à quatre.",
  "Touche un des douze **{N:Modèles}**, à gauche : chacun est écrit dans son propre style.",
  "Avec deux doigts sur l'image, agrandis ou déplace la vue. **{N:Ajuster}** la remet bien, **{N:Fond}** change la couleur derrière, pour vérifier que le titre reste lisible.",
 ]),
 ('img', 'titres_1.jpg', "Le modèle {N:Dessin animé} et la page {N:Couleurs}"),
 ('tip', "Touche une partie du titre dans l'image, par exemple son contour : l'outil ouvre tout seul le réglage qui va avec."),

 ('h2', "3. Les couleurs", 'couleurs'),
 ('ul', [
  "**{N:Un toucher, tout change}** : douze groupes de couleurs qui vont bien ensemble. Commence par là.",
  "**{N:Surprends-moi}** change tout au hasard : le modèle, les couleurs, la police, la forme et l'animation. Touche encore pour une autre idée.",
  "**{N:L'intérieur des lettres}** : **{N:Uni}**, **{N:Dégradé}**, **{N:Métal}** ou **{N:Image}**.",
  "En dessous, chaque bouton change une seule couleur : le haut, le bas, le contour, l'ombre…",
 ]),

 ('h2', "4. La forme des lettres", 'lettres'),
 ('img', 'titres_2.jpg', "La page {N:Lettres} : la forme, l'espace et la police"),
 ('ul', [
  "**{N:Droit}**, **{N:Arc}**, **{N:Vague}**, **{N:Gonflé}** ou **{N:Dansant}** : la forme de toute la ligne.",
  "**{N:Entre les lettres}** et **{N:Entre les lignes}** écartent ou resserrent, **{N:Penché}** incline les lettres.",
  "**{N:Police}** change le dessin des lettres. Tu peux aussi prendre une police à toi.",
 ]),

 ('h2', "5. Les effets", 'effets'),
 ('img', 'titres_3.jpg', "La page {N:Effets} : touche ON ou OFF pour allumer ou éteindre, touche le nom pour régler"),
 ('p', "Il y en a sept : **{N:Contour}**, **{N:Deuxième contour}**, **{N:Épaisseur 3D}**, **{N:Bord en relief}**, **{N:Brillance}**, **{N:Ombre}** et **{N:Lueur}**."),
 ('tip', "Un contour foncé et une ombre suffisent souvent à rendre un titre lisible partout."),

 ('h2', "6. Une image dans les lettres", 'image'),
 ('img', 'titres_4.jpg', "La page {N:Image} : lave, bois, herbe, étoiles, pierre, tigre et pois"),
 ('p', "Touche une image : elle remplit les lettres. **{N:Mes images...}** montre celles de ton projet."),

 ('h2', "7. Animer le titre", 'animer'),
 ('img', 'titres_5.jpg', "La page {N:Animer} : l'animation joue dans l'image"),
 ('ul', [
  "**{N:Reflet}** : une lumière traverse les lettres.",
  "**{N:Respire}** : le titre grandit et rapetisse doucement.",
  "**{N:Flotte}** : il monte et descend.",
  "**{N:Arrive}** : il apparaît au début de la scène.",
  "**{N:Néon}** : il clignote comme une enseigne.",
 ]),
 ('p', "**{N:Vitesse}** règle le rythme. L'animation joue dans le jeu **sans aucun nœud**."),

 ('h2', "8. Le mettre dans le jeu", 'poser'),
 ('ol', [
  "Donne un nom à ton style, en haut à gauche.",
  "Touche **{N:Poser dans la scène}** : le titre apparaît dans la scène, et son style est gardé dans **{N:Mes titres}**.",
  "Glisse-le à sa place, comme n'importe quel objet.",
 ]),
 ('ul', [
  "Tu es parti d'un texte **déjà dans la scène** ? Touche plutôt **{N:Enregistrer}** : ce texte prend le style. {N:Poser dans la scène} en ajouterait un deuxième.",
  "Dans la **{N:Bibliothèque...}**, le choix **{N:Titres}** montre tes titres et les modèles : un toucher les pose.",
 ]),
 ('p', "Un titre reste un vrai texte : le nœud **{N:Modifier le texte}** marche, et un score comme `{score}` aussi. Pour lui rendre ses lettres simples, choisis **{N:Aucun}** dans **{N:Style du titre}**, dans ses réglages."),
 ('att', "Les titres se posent dans une scène 2D ou dans un HUD (l'affichage fixe par-dessus le jeu), pas parmi les objets d'une scène 3D."),
]
