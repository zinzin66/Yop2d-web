# Questions « puzzles, cartes et tour par tour » pour Yop2D Next (fiches Z-1 à Z-8, DC-7, DC-8 de PROPOSITION_FICHES.md). Voir CONSIGNES.md.
T = {}
T["fr"] = {
 "titre_page": "Questions sur les puzzles, les cartes et le tour par tour | Yop2D Next",
 "description": "Aligner 3, memory, jeu de cartes, relier les points, lancer un dé, tour par tour, ordinateur qui joue, brouillard de guerre, cases hexagonales : les nœuds de Yop2D Next.",
 "h1": "Questions sur les puzzles, les cartes et le tour par tour",
 "carte": ["Puzzles, cartes et tour par tour", "Aligner 3, memory, cartes, dé, stratégie…"],
 "blocs": [
  ["p", "Yop2D Next a des nœuds tout prêts pour les jeux de réflexion, les jeux de cartes et les jeux de stratégie. Les noms en **gras** sont ceux que tu vois à l'écran."],
  ["tip", "Un mot que tu ne comprends pas ? Voir [Les mots de Yop2D](guide:glossaire)."],
  ["h2", "Comment faire un jeu « aligner 3 » (comme Candy Crush) ?", "aligner-3"],
  ["bloc", [["ol", [
   "Pose un objet qui sert de plateau (un **{N:Carré}** par exemple), et quelques objets modèles : les pièces (au moins 3, une par couleur), hors de l'écran.",
   "**{N:Au démarrage}** → **{N:Remplir la grille}** : Objet = le plateau, le nombre de colonnes et de lignes, et les noms des pièces séparés par des virgules. Il n'y a jamais d'alignement au départ.",
   "**{N:Doigt appuyé}** → **{N:Jouer sur la grille (aligner 3)}** (Objet = le plateau). Le joueur échange deux pièces voisines ; les pièces alignées disparaissent, les autres tombent.",
   "Une sortie part pour chaque pièce alignée (pour ajouter des points), une autre quand le coup est fini (pour compter les coups). Bouton « Mélanger » : **{N:Mélanger la grille}**."]]]],
  ["tip", "Pour voir un jeu complet : **{N:Accueil}** → **{N:Exemples de jeux}** → « Candy match »."],
  ["h2", "Comment faire un jeu de memory (retrouver les paires) ?", "memory"],
  ["bloc", [["ul", [
   "Chaque carte = une image (la face) avec le tag « carte ». Pose dessus une image de dos, avec le tag « dos », et choisis la carte comme **{N:Objet Parent}** (Inspecteur, partie **{N:Pour les nœuds (tag, parent)}**).",
   "**{N:Au démarrage}** → **{N:Mélanger les places}** sur « # carte » : les cartes changent de place, leur dos les suit.",
   "**{N:Au clic sur un objet}** sur « # dos » → **{N:Visibilité}** (l'objet impliqué, non) : la carte se retourne. Ensuite, des variables retiennent la première carte pour la comparer à la deuxième.",
   "Le plus simple : ouvre l'exemple tout fait **{N:Accueil}** → **{N:Exemples de jeux}** → « Memory cards » et regarde son **{N:Blueprint}**."]]]],
  ["h2", "Comment faire un jeu de cartes (poker, piocher, choisir des cartes) ?", "jeu-cartes"],
  ["bloc", [["ul", [
   "Chaque carte = une image avec le tag du paquet (« paquet »). Donne-lui sa **valeur** (2 à 14, l'As vaut 14) et sa **couleur** (un nombre par famille) avec **{N:Modifier une statistique}**.",
   "**{N:Piocher des cartes}** complète la main du joueur jusqu'au nombre voulu et range les cartes en rangée.",
   "**{N:Ranger les cartes}** remet la main en ordre ; les cartes choisies (tag « choisie ») sont un peu levées.",
   "**{N:Combinaison de cartes (poker)}** regarde les cartes choisies et part par la bonne sortie : paire, brelan, suite, couleur, full…",
   "Exemple complet : **{N:Exemples de jeux}** → « As et jokers »."]]]],
  ["h2", "Comment faire un jeu « relie les points » ?", "relier-points"],
  ["bloc", [["ol", [
   "Pose un objet qui sert de grille (un **{N:Carré}**), et des points dessus : des **{N:Rond}** avec le tag « point ». Deux points de la **même couleur** forment une paire.",
   "**{N:Doigt appuyé}** → **{N:Relier les points}** : Objet = la grille, le nombre de colonnes et de lignes.",
   "Le joueur tire un fil d'un point à son jumeau, de case en case. Une sortie part à chaque paire reliée, une autre quand tout est relié (niveau suivant !)."]]]],
  ["tip", "Exemple complet : **{N:Exemples de jeux}** → « Relie les points »."],
  ["h2", "Comment lancer un dé ?", "lancer-de"],
  ["bloc", [["ol", [
   "Crée une variable « dice » (**{N:Nouvelle variable}**).",
   "Bouton « Lancer » : **{N:Au clic sur un objet}** → **{N:Modifier une variable}** « dice » = `=random(1, 6)` : un nombre de 1 à 6, 6 compris.",
   "**{N:Modifier un texte}** = `=dice` pour montrer le résultat.",
   "Pour avancer un pion de ce nombre de cases : **{N:Répéter}** (nombre de fois `=dice`) → à chaque fois → **{N:Déplacer le pion d'une case}**."]]]],
  ["tip", "Un modèle tout fait : **{N:Accueil}** → **{N:Comment faire ?}** → « Si / Sinon : lancer un dé »."],
  ["h2", "Comment faire un jeu au tour par tour (stratégie) ?", "tour-par-tour"],
  ["bloc", [["ol", [
   "Pose un **{N:Décor en tuiles}** (la carte) et tes unités : tag « joueur » pour les tiennes, « ennemi » pour les autres.",
   "**{N:Au démarrage}** → **{N:Donner une fiche d'unité}** pour chaque unité (vie, attaque, mouvement…), puis **{N:Passer au tour suivant}** (équipes « joueur,ennemi »).",
   "Toucher une unité : **{N:Si c'est le tour de…}** « joueur » → **{N:Sélectionner l'objet}** → **{N:Montrer les cases accessibles}**.",
   "Toucher la carte : **{N:Si la case est accessible}** → **{N:Aller à la case (chemin)}**. Puis **{N:Attaquer}**, **{N:Marquer comme ayant joué}**, et **{N:Passer au tour suivant}**.",
   "Au début de chaque tour, l'**{N:Quand un événement est appelé}** « tour_joueur » ou « tour_ennemi » part tout seul : c'est là que tu fais jouer chaque équipe."]]]],
  ["tip", "Tous ces nœuds sont dans la catégorie **{N:Tour par tour (stratégie)}**. Exemple pas à pas : **{N:Exemples de jeux}** → « Tactics tutorial »."],
  ["h2", "Comment faire jouer l'ordinateur en tour par tour ?", "ordinateur-joue"],
  ["bloc", [["ul", [
   "Dans l'**{N:Quand un événement est appelé}** « tour_ennemi » : **{N:Jouer comme un ordinateur (IA)}** sur l'unité ennemie, avec les tags des ennemis à viser (« joueur »).",
   "L'unité choisit toute seule la meilleure case et va s'y placer. Choisis son style : agressif, prudent ou défensif.",
   "Quand elle est arrivée, la cible choisie devient l'objet impliqué : branche **{N:Attaquer}** (l'unité attaque l'objet impliqué), puis **{N:Passer au tour suivant}**.",
   "L'unité doit avoir une fiche (**{N:Donner une fiche d'unité}**) : l'ordinateur utilise son mouvement et sa portée."]]]],
  ["h2", "Comment faire un brouillard de guerre ?", "brouillard"],
  ["bloc", [["ul", [
   "**{N:Mettre à jour le brouillard de guerre}** : les cases que ton équipe ne voit pas deviennent sombres, et les ennemis cachés disparaissent.",
   "Écris le tag de ton équipe (« joueur ») et celui des ennemis à cacher (« ennemi »). Chaque unité voit à 3 cases autour d'elle (réglable).",
   "Relance ce nœud au début de chaque tour et après chaque déplacement.",
   "**{N:Enlever le brouillard de guerre}** montre toute la carte (à la fin de la partie, par exemple)."]]]],
  ["h2", "Comment donner des statistiques aux unités (attaque, défense, munitions) ?", "statistiques"],
  ["bloc", [["ul", [
   "**{N:Donner une fiche d'unité}** (sous **{N:Au démarrage}**) : vie, attaque, défense, mouvement et portée. Elles se lisent partout, par exemple `=archer.attaque`.",
   "Une statistique à toi (munitions, mana, armure…) : **{N:Modifier une statistique}** l'ajoute, la retire ou la change. Elle est créée toute seule.",
   "Pour tester : **{N:Si la statistique…}** (par exemple « munitions plus grand que 0 » avant de tirer).",
   "**{N:Attaquer}** utilise ces fiches tout seul : dégâts = attaque de l'attaquant moins défense de la cible."]]]],
  ["h2", "Comment faire des cases hexagonales ou isométriques (en losange) ?", "hexagones"],
  ["bloc", [["ul", [
   "Avec un **{N:Décor en tuiles}** : touche-le, puis dans l'Inspecteur **{N:Configurer les tuiles}** → **{N:Forme des cases}** : **{N:Carrées}**, **{N:Hexagones (plat en haut)}**, **{N:Hexagones (pointe en haut)}** ou **{N:Losanges (vue iso)}**.",
   "Sans décor en tuiles : **{N:Au démarrage}** → **{N:Forme de la grille (hexagones, isométrique)}**, et pose toi-même les images de tes cases.",
   "Ensuite, tous les nœuds de grille suivent la forme choisie : **{N:Montrer les cases accessibles}**, **{N:Aller à la case (chemin)}**, **{N:Déplacer le pion d'une case}**, **{N:Placer sur une case (colonne, ligne)}**…"]]]],
  ["tip", "Tu ne trouves pas un nœud ? Dans le **{N:Blueprint}**, regarde les catégories **{N:Puzzles et cartes}** et **{N:Tour par tour (stratégie)}**, ou lis [Mon jeu ne marche pas](guide:depannage)."]
 ]
}
T["en"] = {
 "titre_page": "Questions about puzzles, cards and turn-based games | Yop2D Next",
 "description": "Match 3, memory, card games, connect the dots, rolling a die, turn-based games, a computer player, fog of war, hexagon tiles: the ready-made nodes of Yop2D Next.",
 "h1": "Questions about puzzles, cards and turn-based games",
 "carte": ["Puzzles, cards and turn-based games", "Match 3, memory, cards, dice, strategy…"],
 "blocs": [
  ["p", "Yop2D Next has ready-made nodes for puzzle games, card games and strategy games. The names in **bold** are the ones you see on the screen."],
  ["tip", "A word you don't understand? See [The words of Yop2D](guide:glossaire)."],
  ["h2", "How do I make a match-3 game (like Candy Crush)?", "aligner-3"],
  ["bloc", [["ol", [
   "Place an object to be the board (a **{N:Carré}** for example), and a few model objects: the pieces (at least 3, one per color), outside the screen.",
   "**{N:Au démarrage}** → **{N:Remplir la grille}**: Object = the board, the number of columns and rows, and the names of the pieces separated by commas. There is never a match at the start.",
   "**{N:Doigt appuyé}** → **{N:Jouer sur la grille (aligner 3)}** (Object = the board). The player swaps two neighbor pieces; matched pieces disappear, the others fall down.",
   "One exit fires for each matched piece (to add points), another one when the move is finished (to count moves). A “Shuffle” button: **{N:Mélanger la grille}**."]]]],
  ["tip", "To see a complete game: **{N:Accueil}** → **{N:Exemples de jeux}** → “Candy match”."],
  ["h2", "How do I make a memory game (find the pairs)?", "memory"],
  ["bloc", [["ul", [
   "Each card = an image (its face) with the tag “carte”. Put an image of its back on top, with the tag “dos”, and choose the card as its **{N:Objet Parent}** (Inspector, **{N:Pour les nœuds (tag, parent)}** part).",
   "**{N:Au démarrage}** → **{N:Mélanger les places}** on “# carte”: the cards change places, their backs follow them.",
   "**{N:Au clic sur un objet}** on “# dos” → **{N:Visibilité}** (the involved object, no): the card turns over. Then variables remember the first card to compare it with the second one.",
   "The easiest way: open the ready-made example **{N:Accueil}** → **{N:Exemples de jeux}** → “Memory cards” and look at its **{N:Blueprint}**."]]]],
  ["h2", "How do I make a card game (poker, drawing cards, choosing cards)?", "jeu-cartes"],
  ["bloc", [["ul", [
   "Each card = an image with the deck tag (“paquet”). Give it its **value** (2 to 14, the Ace is 14) and its **suit** (one number per suit) with **{N:Modifier une statistique}**.",
   "**{N:Piocher des cartes}** fills the player's hand up to the number you want and lines the cards up in a row.",
   "**{N:Ranger les cartes}** puts the hand back in order; the chosen cards (tag “choisie”) are raised a little.",
   "**{N:Combinaison de cartes (poker)}** looks at the chosen cards and leaves by the right exit: pair, three of a kind, straight, flush, full house…",
   "Complete example: **{N:Exemples de jeux}** → “Aces and Jokers”."]]]],
  ["h2", "How do I make a “connect the dots” game?", "relier-points"],
  ["bloc", [["ol", [
   "Place an object to be the grid (a **{N:Carré}**), and dots on it: **{N:Rond}** shapes with the tag “point”. Two dots of the **same color** make a pair.",
   "**{N:Doigt appuyé}** → **{N:Relier les points}**: Object = the grid, the number of columns and rows.",
   "The player pulls a wire from a dot to its twin, square by square. One exit fires for each connected pair, another when everything is connected (next level!)."]]]],
  ["tip", "Complete example: **{N:Exemples de jeux}** → “Connect the Dots”."],
  ["h2", "How do I roll a die?", "lancer-de"],
  ["bloc", [["ol", [
   "Create a variable “dice” (**{N:Nouvelle variable}**).",
   "A “Roll” button: **{N:Au clic sur un objet}** → **{N:Modifier une variable}** “dice” = `=random(1, 6)`: a number from 1 to 6, 6 included.",
   "**{N:Modifier un texte}** = `=dice` to show the result.",
   "To move a pawn by that number of squares: **{N:Répéter}** (number of times `=dice`) → each time → **{N:Déplacer le pion d'une case}**."]]]],
  ["tip", "A ready-made template: **{N:Accueil}** → **{N:Comment faire ?}** → “If / Else: roll a die”."],
  ["h2", "How do I make a turn-based game (strategy)?", "tour-par-tour"],
  ["bloc", [["ol", [
   "Place a **{N:Décor en tuiles}** (the map) and your units: tag “joueur” for yours, “ennemi” for the others.",
   "**{N:Au démarrage}** → **{N:Donner une fiche d'unité}** for each unit (life, attack, movement…), then **{N:Passer au tour suivant}** (teams “joueur,ennemi”).",
   "Tapping a unit: **{N:Si c'est le tour de…}** “joueur” → **{N:Sélectionner l'objet}** → **{N:Montrer les cases accessibles}**.",
   "Tapping the map: **{N:Si la case est accessible}** → **{N:Aller à la case (chemin)}**. Then **{N:Attaquer}**, **{N:Marquer comme ayant joué}**, and **{N:Passer au tour suivant}**.",
   "At the start of each turn, the **{N:Quand un événement est appelé}** “tour_joueur” or “tour_ennemi” fires on its own: that is where you make each team play."]]]],
  ["tip", "All these nodes are in the **{N:Tour par tour (stratégie)}** category. Step-by-step example: **{N:Exemples de jeux}** → “Tactics tutorial”."],
  ["h2", "How do I make the computer play in a turn-based game?", "ordinateur-joue"],
  ["bloc", [["ul", [
   "In the **{N:Quand un événement est appelé}** “tour_ennemi”: **{N:Jouer comme un ordinateur (IA)}** on the enemy unit, with the tags of the enemies to aim at (“joueur”).",
   "The unit picks the best square by itself and goes there. Choose its style: aggressive, careful or defensive.",
   "When it has arrived, the chosen target becomes the involved object: connect **{N:Attaquer}** (the unit attacks the involved object), then **{N:Passer au tour suivant}**.",
   "The unit needs a sheet (**{N:Donner une fiche d'unité}**): the computer uses its movement and its range."]]]],
  ["h2", "How do I make a fog of war?", "brouillard"],
  ["bloc", [["ul", [
   "**{N:Mettre à jour le brouillard de guerre}**: the squares your team can't see become dark, and hidden enemies disappear.",
   "Write the tag of your team (“joueur”) and the tag of the enemies to hide (“ennemi”). Each unit sees 3 squares around it (you can change it).",
   "Run this node again at the start of each turn and after each move.",
   "**{N:Enlever le brouillard de guerre}** shows the whole map (at the end of the game, for example)."]]]],
  ["h2", "How do I give stats to units (attack, defense, ammo)?", "statistiques"],
  ["bloc", [["ul", [
   "**{N:Donner une fiche d'unité}** (under **{N:Au démarrage}**): life, attack, defense, movement and range. You can read them anywhere, for example `=archer.attaque`.",
   "A stat of your own (ammo, mana, armor…): **{N:Modifier une statistique}** adds to it, removes from it or sets it. It is created on its own.",
   "To test it: **{N:Si la statistique…}** (for example “ammo greater than 0” before shooting).",
   "**{N:Attaquer}** uses these sheets by itself: damage = the attacker's attack minus the target's defense."]]]],
  ["h2", "How do I make hexagon or isometric (diamond) tiles?", "hexagones"],
  ["bloc", [["ul", [
   "With a **{N:Décor en tuiles}**: tap it, then in the Inspector **{N:Configurer les tuiles}** → **{N:Forme des cases}**: **{N:Carrées}**, **{N:Hexagones (plat en haut)}**, **{N:Hexagones (pointe en haut)}** or **{N:Losanges (vue iso)}**.",
   "Without a tile decor: **{N:Au démarrage}** → **{N:Forme de la grille (hexagones, isométrique)}**, and place the images of your squares yourself.",
   "Then all the grid nodes follow the chosen shape: **{N:Montrer les cases accessibles}**, **{N:Aller à la case (chemin)}**, **{N:Déplacer le pion d'une case}**, **{N:Placer sur une case (colonne, ligne)}**…"]]]],
  ["tip", "Can't find a node? In the **{N:Blueprint}**, look at the **{N:Puzzles et cartes}** and **{N:Tour par tour (stratégie)}** categories, or read [My game doesn't work](guide:depannage)."]
 ]
}
