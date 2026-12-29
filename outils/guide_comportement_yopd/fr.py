"""Guide « Comportement » (YopNext), en français. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Le comportement d'un objet dans YopNext"
MENU = "Comportement"
SOUS_TITRE = "Guide · avec des captures"
DESCRIPTION = "Dans YopNext, le comportement d'un objet le fait marcher, sauter, tomber ou patrouiller sans aucun nœud. Les 8 façons de bouger et tous leurs réglages, avec des captures."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopNext, à partir de l'essai 254. Les captures sont en anglais."
PIED = "YopNext · Comportement"
BLOCS = [
 ('h2', "À quoi ça sert", 'but'),
 ('p', "Le **comportement** dit comment un objet bouge pendant le jeu : il bloque, il tombe, il court et saute, il fait sa ronde... Tu choisis dans une liste, tu règles quelques nombres, et ça marche **sans aucun nœud**."),
 ('p', "Les nœuds servent ensuite pour le reste : compter les pièces, perdre une vie, ouvrir une porte."),

 ('h2', "1. Ouvrir la fenêtre", 'ouvrir'),
 ('ol', [
  "Touche ton objet dans la scène. La fenêtre **{N:Réglages}** s'ouvre à droite.",
  "Descends jusqu'à la partie **{N:Comportement}**. Le menu montre la façon de bouger de l'objet : tu peux déjà la changer ici.",
  "Touche **{N:Réglages...}** juste en dessous : la grande fenêtre **{N:Comportement}** s'ouvre.",
 ]),
 ('img', 'comportement_1.jpg', "L'objet « pantin 1 » est choisi. À droite, la partie {N:Comportement} et son bouton {N:Réglages...}"),

 ('h2', "2. Lire la fenêtre", 'fenetre'),
 ('ul', [
  "**{N:Façon de bouger}** : les 8 choix. Une petite phrase en dessous explique celui qui est choisi.",
  "**{N:Mouvement}** : la vitesse, le saut, la distance...",
  "**{N:Physique}** : le poids, le rebond, la gravité...",
  "**{N:Il est aussi...}** : des cases à cocher en plus, par exemple **{N:Une échelle}**.",
 ]),
 ('tip', "La fenêtre ne montre que les réglages utiles au choix en cours. Rien à valider : ferme avec la croix, puis touche **{N:▶  Jouer}** pour essayer."),

 ('h2', "Décor et solide", 'decor'),
 ('p', "**{N:Décor (traversable)}** : l'objet ne bloque rien, on passe devant ou derrière. C'est le bon choix pour un fond, un nuage, une fleur."),
 ('p', "**{N:Solide (ne bouge pas)}** : l'objet bloque les autres et ne bouge pas. C'est le bon choix pour un sol, un mur, une caisse fixe."),
 ('img', 'comportement_2.jpg', "La façon {N:Solide (ne bouge pas)} et ses trois cases à cocher"),
 ('ul', [
  "**{N:Capteur (détecte, sans choc)}** : on passe à travers, mais les nœuds comme **{N:Quand se touchent}** marchent quand même. Pratique pour une pièce ou une ligne d'arrivée.",
  "**{N:Traversable par dessous}** : le personnage saute à travers la plateforme et se pose dessus.",
  "**{N:Une échelle}** : un personnage qui a **{N:Grimpe aux échelles}** peut y monter. Choisis plutôt **{N:Décor (traversable)}** pour une échelle : un objet solide barre le passage.",
 ]),
 ('tip', "L'objet touche dans le vide autour du dessin ? Règle sa [zone de contact](guide:zone)."),

 ('h2', "Tombe", 'tombe'),
 ('p', "Avec **{N:Tombe (gravité)}**, l'objet tombe, roule, rebondit et se fait pousser : un ballon, une caisse, un rocher."),
 ('img', 'comportement_3.jpg', "La façon {N:Tombe (gravité)} : tout se règle dans la colonne {N:Physique}"),
 ('ul', [
  "**{N:Poids (densité)}** : plus le nombre est grand, plus l'objet est dur à pousser. Il ne tombe pas plus vite.",
  "**{N:Rebond (0 à 1)}** : 0 = aucun rebond. Pour un ballon, essaie `0.8`.",
  "**{N:Frottement (0 = glace)}** : 0 = ça glisse comme sur la glace.",
  "**{N:Gravité (0 = flotte)}** : 1 = normal, 2 = plus fort, 0 = il flotte, un nombre négatif = il monte.",
  "**{N:Freinage}** et **{N:Freinage de rotation}** : plus le nombre est grand, plus l'objet ralentit vite, ou s'arrête vite de tourner.",
  "**{N:Ne tourne pas}** : l'objet reste droit, il ne bascule pas.",
  "**{N:Objet très rapide (balle)}** : à cocher si un objet lancé très fort traverse les murs.",
 ]),

 ('h2', "Personnage de plateforme", 'plateforme'),
 ('p', "Avec **{N:Personnage de plateforme}**, ton héros marche, saute et grimpe. Les boutons du joueur apparaissent tout seuls à l'écran pendant le jeu."),
 ('img', 'comportement_4.jpg', "La façon {N:Personnage de plateforme} et ses réglages de saut"),
 ('ul', [
  "**{N:Commandes}** : **{N:Boutons}** (les touches < et >), **{N:Joystick}**, **{N:Pencher}** (en penchant l'appareil) ou **{N:Aucune}** (tes nœuds s'en occupent).",
  "**{N:Vitesse (m/s)}** : 4 = il avance de 4 mètres par seconde.",
  "**{N:Hauteur de saut (m)}** : plus le nombre est grand, plus il saute haut.",
  "**{N:Sauts à la suite}** : 2 = double saut.",
  "**{N:Grimpe aux échelles}** : il monte aux objets où tu as coché **{N:Une échelle}**, avec le joystick vers le haut ou en gardant le doigt sur le bouton de saut.",
  "**{N:L'image se retourne}** : l'image regarde du côté où il va. Dessine-la tournée vers la droite.",
 ]),
 ('tip', "Un appui court fait un petit saut, un appui long fait un grand saut."),
 ('att', "Le sol doit être réglé sur **{N:Solide (ne bouge pas)}**. Sinon, le personnage passe à travers et tombe."),

 ('h2', "Personnage vu de dessus", 'dessus'),
 ('p', "Avec **{N:Personnage vu de dessus}**, le personnage va dans tous les sens et ne tombe pas : un jeu d'aventure, un labyrinthe, un vaisseau."),
 ('img', 'comportement_5.jpg', "La façon {N:Personnage vu de dessus} : le joystick est déjà choisi"),
 ('ul', [
  "**{N:Commandes}** : **{N:Joystick}**, **{N:Pencher}** ou **{N:Aucune}**.",
  "**{N:Directions}** : tu peux interdire les diagonales avec **{N:4 directions}**, ou ne garder que gauche et droite, ou haut et bas.",
 ]),

 ('h2', "Patrouille", 'patrouille'),
 ('p', "Avec **{N:Patrouille}**, l'objet fait des allers-retours tout seul et fait demi-tour contre un mur : un ennemi, un garde."),
 ('img', 'comportement_6.jpg', "La façon {N:Patrouille} et son réglage {N:Poursuit le héros (m)}"),
 ('ul', [
  "**{N:Départ vers}** : le côté où il part en premier. Vers le haut ou le bas, il vole.",
  "**{N:Distance (m)}** : jusqu'où il va, à partir de l'endroit où tu l'as posé.",
  "**{N:Pause au bout (s)}** : le temps d'attente avant de repartir.",
  "**{N:Demi-tour au bord du vide}** : il ne tombe pas de sa plateforme.",
  "**{N:Poursuit le héros (m)}** : si le héros est plus près que cette distance, l'ennemi court après lui. 0 = jamais.",
 ]),
 ('att', "L'ennemi ne poursuit que les objets réglés sur **{N:Personnage de plateforme}**, et seulement si leurs **{N:Commandes}** ne sont pas sur **{N:Aucune}**."),

 ('h2', "Plateforme mobile", 'mobile'),
 ('p', "Avec **{N:Plateforme mobile}**, l'objet va et vient et emporte le personnage posé dessus. Pour un ascenseur, règle **{N:Départ vers}** sur **{N:Haut}**."),
 ('img', 'comportement_7.jpg', "La façon {N:Plateforme mobile} : vitesse, direction, distance et pause"),
 ('p', "Elle ne s'arrête pas contre un mur : elle fait toujours toute sa distance. Coche **{N:Traversable par dessous}** si le héros doit pouvoir monter dessus par en dessous."),

 ('h2', "Glissé au doigt", 'glisse'),
 ('p', "Avec **{N:Glissé au doigt}**, le joueur prend l'objet et le déplace au doigt. Quand il le lâche, l'objet tombe. Pour un puzzle, mets **{N:Gravité (0 = flotte)}** à 0 : il reste où on le lâche."),

 ('h2', "En 3D", '3d'),
 ('p', "La fenêtre est la même, avec moins de réglages. **{N:Personnage de plateforme}** s'appelle **{N:Personnage (joystick, saut)}**, et **{N:Personnage vu de dessus}** n'existe pas. À partir de l'essai 282, il y a aussi **{N:Voiture}** : lis [Faire une voiture](guide:voiture)."),

 ('h2', "Entrer dans une maison en 3D : la forme solide", 'forme'),
 ('p', "À partir de l'essai 271, le réglage **{N:Forme solide}** (colonne **{N:Physique}**) dit quelle forme bloque les autres objets. Un modèle 3D que tu passes de **{N:Décor (traversable)}** à **{N:Solide (ne bouge pas)}** reçoit **{N:Exacte}** tout seul. Dans un ancien projet, choisis-la toi-même."),
 ('ul', [
  "**{N:Boîte}** : une boîte invisible autour du modèle. Simple et rapide, mais on ne peut pas y entrer.",
  "**{N:Exacte}** : la vraie forme du modèle, avec ses creux : on entre par la porte, on passe sous l'arche.",
  "**{N:Simplifiée}** : une enveloppe sans creux, plus légère : bien pour un rocher.",
 ]),
 ('img', 'comportement_8.jpg', "La porte est ouverte : le chevalier passe entre les deux maisons"),
 ('tip', "Avec **{N:Exacte}**, une pièce animée bloque là où on la voit : porte fermée, on est arrêté ; porte ouverte, on passe. Si la porte pousse ton personnage en s'ouvrant, tourne l'objet de 180°."),
 ('att', "Un objet réglé sur **{N:Tombe (gravité)}** n'a jamais de creux, même avec **{N:Exacte}** : une bille ne reste pas dans un bol qui tombe."),
 ('tip', "Astuce : pour donner les mêmes réglages à tous les objets pareils, touche **{N:Appliquer aux pareils}** en haut de la fenêtre (essai 276). Voir [Construire avec la grille (3D)](guide:grille)."),

 ('h2', "Changer pendant le jeu", 'jeu'),
 ('p', "Le nœud **{N:Changer le comportement}** donne une autre façon de bouger à un objet pendant la partie : une caisse solide qui se met à tomber, un garde qui s'arrête. Tout revient comme avant quand tu arrêtes le jeu."),

 ('h2', "Si ça ne marche pas", 'souci'),
 ('ul', [
  "**L'objet tombe hors de l'écran** : il n'y a rien de solide dessous. Règle le sol sur **{N:Solide (ne bouge pas)}**.",
  "**L'objet traverse le sol** : regarde si **{N:Capteur (détecte, sans choc)}** est coché, sur lui ou sur le sol, et décoche-le.",
  "**Le personnage ne bouge pas** : regarde **{N:Commandes}**, il est peut-être sur **{N:Aucune}**, et vérifie que la vitesse n'est pas à 0.",
  "**L'ennemi ne poursuit personne** : **{N:Poursuit le héros (m)}** est à 0, ou le héros n'est pas réglé sur **{N:Personnage de plateforme}**.",
  "**Le personnage ne monte pas à l'échelle** : il faut deux cases, **{N:Grimpe aux échelles}** sur lui et **{N:Une échelle}** sur l'échelle.",
 ]),

 ('h2', "Pour aller plus loin", 'plus'),
 ('p', "Fais marcher les jambes de ton héros avec [l'outil Animation](guide:animation), ou range ton ennemi tout réglé dans [un prefab](guide:prefab) pour le poser dix fois."),
]
