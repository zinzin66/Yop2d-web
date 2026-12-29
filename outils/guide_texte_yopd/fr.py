"""Guide « Écrire et placer un texte » (YopNext), en français. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Écrire et placer un texte dans son jeu"
MENU = "Texte"
SOUS_TITRE = "Guide · avec des captures"
DESCRIPTION = "Dans YopNext, la fenêtre Texte sert à écrire un score, une consigne ou un message, à le placer au doigt sur la vraie scène et à choisir sa police, sa couleur et son contour."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopNext, à partir de l'essai 252. Les captures sont en français."
PIED = "YopNext · la fenêtre Texte"
BLOCS = [
 ('h2', "Ce qu'on va faire", 'but'),
 ('p', "Un score, une consigne, le nom d'un bouton : la fenêtre **Texte** permet d'**écrire**, de **placer** et de **décorer** un texte au même endroit, en voyant ta vraie scène pendant que tu règles."),
 ('tip', "Pour un grand titre avec du relief, de l'or ou des flammes, va plutôt voir [Faire un beau titre](guide:titres)."),

 ('h2', "1. Ouvrir la fenêtre", 'ouvrir'),
 ('ol', [
  "Dans une scène 2D, touche **{N:+ Ajouter}** et pose un objet **{N:Texte}**.",
  "**Touche-le deux fois** : la fenêtre s'ouvre.",
 ]),
 ('p', "Autre chemin : choisis le texte, puis touche **{N:Modifier le texte...}** dans ses réglages, à droite."),
 ('img', 'texte_1.jpg', "À droite, sous la case du texte : le bouton {N:Modifier le texte...}"),
 ('p', "Cela marche aussi avec les boutons, les panneaux, les notes et les bulles. Dans une scène 3D, le texte s'écrit directement dans ses réglages."),

 ('h2', "2. Écrire", 'ecrire'),
 ('ol', [
  "Reste sur la page **{N:Écrire}** et touche **{N:Écrire...}** : le clavier s'ouvre.",
  "Tape ton texte. La touche Entrée passe à la ligne. La scène change pendant que tu écris.",
  "Touche **{N:Valider}** quand c'est fini.",
 ]),
 ('p', "Pour montrer un nombre qui change, comme un score, touche **{N:+ Variable}** et choisis ta variable. Elle s'écrit entre accolades, par exemple `{score}`, et le jeu la remplace par sa valeur."),
 ('tip', "Un score peut devenir très long. Touche **{N:Essai : grands nombres}** pour voir tout de suite si la place suffit."),

 ('h2', "3. Placer", 'placer'),
 ('img', 'texte_2.jpg', "La page {N:Placer} : le cadre jaune est l'écran du jeu, le cadre bleu est la boîte du texte"),
 ('ul', [
  "**Au doigt** : glisse le texte. Des repères roses apparaissent quand il est bien au milieu ou aligné près d'un bord.",
  "**{N:Dans l'écran}** : neuf petites cases pour l'envoyer d'un toucher dans un coin, contre un bord ou au centre.",
  "**Les carrés bleus** changent la taille de la boîte, pas celle des lettres. Si la boîte est étroite, le texte passe à la ligne tout seul.",
  "**Le rond** au-dessus fait tourner le texte.",
  "**{N:Toute la largeur}** étire la boîte d'un bord à l'autre de l'écran. **{N:Ajuster au texte}** la resserre autour des mots.",
  "**{N:Dans la boîte}** : le texte se cale à gauche, au centre ou à droite, et en haut, au milieu ou en bas.",
  "**{N:Entre les lignes}** écarte les lignes, **{N:Marge}** laisse du vide autour du texte.",
 ]),
 ('p', "**{N:Voir de près}** agrandit la vue autour du texte. Touche-le encore pour revoir tout l'écran."),
 ('att', "Un bandeau rouge prévient quand le texte dépasse de sa boîte ou sort de l'écran. Ses boutons corrigent en un toucher : **{N:Agrandir la boîte}**, **{N:Rapetisser}** ou **{N:Ramener dans l'écran}**."),
 ('tip', "**{N:Rapetisser pour tenir}** est utile pour un score ou un jeu en plusieurs langues : les lettres deviennent plus petites seulement quand la place manque."),

 ('h2', "4. Donner du style", 'style'),
 ('img', 'texte_3.jpg', "La page {N:Style} : police, taille, couleurs et contour"),
 ('ul', [
  "**{N:Départ rapide}** : quatre styles tout prêts, **{N:Score}**, **{N:Dialogue}**, **{N:Comique}** et **{N:Pixel}**. Le plus simple pour commencer.",
  "**{N:Taille}** change la taille des lettres.",
  "**{N:Couleur du texte}** : douze couleurs, et le bouton **...** pour choisir n'importe laquelle.",
  "**{N:Contour}**, **{N:Ombre}** ou **{N:Sans contour}** : un contour foncé rend le texte lisible sur tous les décors.",
 ]),
 ('p', "Pour un bouton ou un panneau, cette page ne règle que la police et la couleur du texte."),

 ('h2', "5. Choisir sa police", 'police'),
 ('p', "Touche **{N:Police}** en haut de la page **{N:Style}**. Chaque nom est écrit avec sa propre police."),
 ('img', 'texte_4.jpg', "Les 14 polices fournies, et {N:Importer...} pour les tiennes"),
 ('p', "Les polices fournies sont libres : tu peux les utiliser dans un jeu gratuit ou vendu. **{N:Importer...}** prend un fichier `.ttf` ou `.otf` de ta tablette."),
 ('p', "Tu peux aussi changer la police sans ouvrir la fenêtre, dans les réglages du texte, à droite."),
 ('att', "Avant d'importer une police trouvée sur Internet, vérifie que sa licence permet de l'utiliser dans un jeu."),

 ('h2', "6. Garder ou annuler", 'garder'),
 ('ul', [
  "**↶** et **↷** reviennent en arrière ou refont, autant de fois qu'il faut.",
  "**{N:Valider}** garde tout et ferme la fenêtre.",
  "**{N:Annuler}** ferme la fenêtre et remet le texte comme avant.",
 ]),
 ('p', "En jeu, le nœud **{N:Modifier le texte}** change les mots. La boîte, la police et les couleurs restent."),
]
