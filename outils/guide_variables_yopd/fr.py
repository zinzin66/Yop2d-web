"""Guide « Les variables » (YopNext), en français. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Les variables dans YopNext"
MENU = "Variables"
SOUS_TITRE = "Guide · avec des captures"
DESCRIPTION = "Créer une variable dans YopNext pour compter un score, des vies ou retenir un prénom : variable du jeu, de la scène ou d'un objet, avec des captures."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopNext, à partir de l'essai 254. Les captures sont en anglais."
PIED = "YopNext · Variables"
BLOCS = [
 ('h2', "À quoi ça sert", 'but'),
 ('p', "Une variable est une **boîte avec un nom**, qui retient une valeur pendant le jeu : le score, les vies, la clé trouvée, le prénom du joueur. Les nœuds changent ce qu'il y a dedans."),

 ('h2', "Jeu, scène ou objet ?", 'portee'),
 ('ul', [
  "**{N:Jeu}** : la valeur reste quand on change de scène. C'est le bon choix pour un score ou des vies.",
  "**{N:Scène}** : elle sert à cette scène seulement, et repart de zéro à chaque fois. Par exemple, les pièces de ce niveau.",
  "**{N:Objet}** : chaque objet a la sienne. Par exemple, une « vie » pour chaque ennemi.",
 ]),
 ('tip', "Tu hésites ? Prends **{N:Jeu}** : elle marche partout."),

 ('h2', "Créer une variable", 'creer'),
 ('ol', [
  "À gauche, sous la liste **{N:Objets de la scène}**, touche **{N:Variables...}**",
  "Touche **{N:+ Variable}** : une petite fenêtre s'ouvre.",
  "Choisis **{N:Jeu}**, **{N:Scène}** ou **{N:Objet}**. Le bouton **{N:Objet}** est là si un objet est choisi.",
  "Écris son nom, par exemple score, et choisis sa sorte.",
  "**{N:Départ}** : sa valeur quand le jeu commence. Touche ensuite **{N:Valider}**.",
 ]),
 ('img', 'variables_2.jpg', "Une nouvelle variable, avec les 5 sortes"),

 ('h2', "Les 5 sortes", 'sortes'),
 ('ul', [
  "**{N:Nombre entier}** : 0, 3, 100. Pour un score, des vies, des pièces.",
  "**{N:Nombre à virgule}** : 1.5 ou 0.25. Pour une vitesse, une durée.",
  "**{N:Texte}** : un mot ou une phrase, comme un prénom.",
  "**{N:Oui / Non}** : la porte est ouverte, ou non.",
  "**{N:Liste}** : plusieurs choses à la suite, comme un inventaire. Au départ, sépare-les par des virgules : pomme, clé.",
 ]),

 ('h2', "La fenêtre {N:Variables}", 'fenetre'),
 ('img', 'variables_1.jpg', "La fenêtre {N:Variables} : celles du jeu, puis de la scène, puis de l'objet choisi"),
 ('ul', [
  "Touche une variable pour la changer. Si tu changes son nom, les nœuds suivent tout seuls.",
  "**{N:Supprimer}** demande de toucher deux fois. YopNext te dit d'abord combien de nœuds s'en servent.",
 ]),

 ('h2', "Pour un seul objet", 'objet'),
 ('ol', [
  "Touche l'objet dans la scène.",
  "Tout en bas de la fenêtre **{N:Réglages}**, touche **{N:+ Variable}**.",
  "Donne un nom, une valeur de départ, puis touche **{N:Valider}**.",
 ]),
 ('img', 'variables_3.jpg', "Ouverte depuis l'objet, la fenêtre dit pour qui est la variable"),
 ('tip', "Si tu copies l'objet, la copie a la même variable, avec sa propre valeur."),

 ('h2', "S'en servir", 'servir'),
 ('ul', [
  "**{N:Modifier variable}** : mettre une valeur. **{N:Ajouter à variable}** : ajouter 1 au score, enlever 1 vie avec −1.",
  "**{N:Si variable}** : faire quelque chose seulement si, par exemple, le score dépasse 10.",
  "**{N:Variable changée}** : se lance dès que la valeur change.",
 ]),
 ('tip', "Pour la montrer au joueur, écris son nom entre accolades dans un texte : `{score}`. Pour celle d'un objet : `{Ennemi.vie}`."),
 ('p', "Pour un essai rapide, coche **{N:Visible en jeu}** : son nom et sa valeur s'écrivent en haut de l'écran. Ça marche pour les variables du jeu et de la scène, pas pour celles d'un objet."),

 ('h2', "Si ça ne marche pas", 'souci'),
 ('ul', [
  "**Le nom est refusé** : il commence par une lettre, sans signe spécial. Un espace devient un trait bas _.",
  "**Le score revient à zéro** en changeant de scène : c'est une variable de la scène. Ouvre-la et choisis **{N:Jeu}**.",
  "**Un nœud est rouge** : sa variable a été supprimée. Choisis-en une autre dans le nœud.",
  "**Tout repart de zéro** quand on ferme le jeu : c'est normal. Pour garder les valeurs, utilise les nœuds **{N:Garder la partie}** et **{N:Reprendre la partie}**.",
 ]),

 ('h2', "Pour aller plus loin", 'plus'),
 ('p', "Pour écrire un beau score à l'écran, lis [Texte](guide:texte). Pour les autres réglages, lis [Les réglages d'un objet](guide:objet)."),
]
