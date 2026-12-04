# Ajouts à la page « Quelle différence entre… ? » (differences) pour Yop2D Next : fiches Q-2, Q-3, Q-4, Q-5, Q-6, Q-9
# (partie 20), B-13, B-17 (partie 4), V-2, V-19 (partie 9), K-1 (partie 14) de PROPOSITION_FICHES.md. Voir CONSIGNES.md.
# Seulement des paires h2 + bloc « ul » : une puce par nœud, avec un exemple.
T = {}
T["fr"] = {
 "blocs": [
  ["h2", "{N:Au démarrage}, {N:À chaque image} ou {N:À chaque nouvelle scène} ?", "demarrage-chaque-image"],
  ["bloc", [["ul", [
    "**{N:Au démarrage}** : **une fois**, quand la scène commence (et de nouveau après **{N:Recommencer la scène}**). Par exemple : score à 0, musique, placer les ennemis.",
    "**{N:À chaque image}** : **sans arrêt**, environ 60 fois par seconde. Par exemple : un texte qui suit le doigt, vérifier si `vies <= 0`. N'y mets ni son, ni musique, ni création d'objets.",
    "**{N:À chaque nouvelle scène}** : à chaque fois qu'une scène s'ouvre, aussi dans le **HUD**, qui reste ouvert d'une scène à l'autre. Par exemple : dans le HUD, remettre le chronomètre à zéro à chaque niveau. Dans une scène ordinaire, **{N:Au démarrage}** suffit.",
    "Pour faire quelque chose de temps en temps (toutes les 2 secondes) : **{N:Répéter}**."]]]],
  ["h2", "{N:Condition}, {N:Si une variable…} ou {N:Si / Sinon} ?", "condition-si-variable-si-sinon"],
  ["bloc", [["ul", [
    "**{N:Si une variable…}** : le plus simple. Tu choisis la variable, la comparaison dans une liste (est au moins, est au plus, est égal à…) et le nombre : rien à écrire. Par exemple : si `vies` est au plus 0 → **Vrai** → perdu. Il ne compare que des nombres.",
    "**{N:Condition}** : tu **écris** la comparaison, avec tout ce que permet une formule : `score >= 10`, `player.x > 500`, `prenom = \"Léa\"`. Sorties **Vrai**, **Faux**, et **Ensuite** (après, dans les deux cas).",
    "**{N:Si / Sinon}** : **deux** conditions à la suite : **Si** la 1re est vraie, sinon **Sinon si** la 2e est vraie, sinon **Sinon**. Par exemple : médaille d'or, d'argent ou de bronze selon le score.",
    "Une sortie par nombre (1, 2, 3…), jusqu'à 6 cas : **{N:Selon la valeur}**."]]]],
  ["h2", "{N:Déplacer un objet}, {N:Glisser vers}, {N:Pousser un objet}, {N:Pousser selon un angle} ou {N:Pousser (force physique)} ?", "deplacer-glisser-pousser"],
  ["bloc", [["ul", [
    "**{N:Déplacer un objet}** : **téléporte** l'objet tout de suite en X, Y. Par exemple : remettre le joueur au départ.",
    "**{N:Glisser vers}** : l'emmène **en douceur** jusqu'à X, Y, pendant la durée choisie ; la suite n'attend pas. Par exemple : un menu qui entre dans l'écran. Ces deux-là passent à travers les murs.",
    "**{N:Pousser un objet}** : le décale d'un **petit pas** (X et Y sont ajoutés à sa place) ; un personnage s'arrête contre les murs. À répéter (**{N:Doigt maintenu sur un objet}**, **{N:À chaque image}**) pour avancer. Par exemple : une flèche à l'écran qui fait avancer le héros.",
    "**{N:Pousser selon un angle}** : l'**envoie** dans une direction (0 = droite, 90 = bas, 180 = gauche, 270 = haut) : il glisse, ralentit, puis s'arrête ; un mur l'arrête aussi. Un objet qui ne tombait pas ne se met pas à tomber. Par exemple : un ressort qui envoie le joueur en diagonale.",
    "**{N:Pousser (force physique)}** : seulement pour un objet **{N:Physique réaliste}** : une vraie force. « Un coup » = un élan tout de suite (coup de pied) ; « Poussée continue » = à répéter à chaque image (fusée, vent)."]]]],
  ["h2", "{N:Arrêter l'objet}, {N:Stopper les mouvements} ou {N:Arrêter le mouvement} ?", "arreter-stopper"],
  ["bloc", [["ul", [
    "**{N:Arrêter l'objet}** : coupe net sa vitesse et ses poussées, et aussi **{N:Avancer en continu}**, **{N:Poursuivre un objet}** et **{N:Fuir un objet}**. Par exemple : un ennemi gelé par un sort de glace.",
    "**{N:Stopper les mouvements}** : tout ça, **plus** **{N:Aller vers un objet (chemin)}**, **{N:Faire tourner l'objet en continu}** et **{N:Jouer le mouvement (étapes)}**. Le plus complet. Par exemple : tout figer quand la partie est perdue.",
    "**{N:Arrêter le mouvement}** : arrête **seulement** **{N:Jouer le mouvement (étapes)}** (un mouvement fait avec **{N:Créer un mouvement}**). Par exemple : stopper une passerelle quand on touche un bouton.",
    "Aucun des trois n'arrête **{N:Suivre le parcours}** (utilise **{N:Arrêter le parcours}**) ni **{N:Glisser vers}**. Le comportement (joystick, **{N:Patrouille (va-et-vient)}**…) continue : pour le changer, **{N:Changer le comportement}**."]]]],
  ["h2", "{N:Nombre aléatoire} (nœud), {N:Nombre au hasard} (fil vert) ou random() ?", "nombre-aleatoire-hasard"],
  ["bloc", [["ul", [
    "**{N:Nombre aléatoire}** (catégorie **{N:Variables & Inventaire}**) : un nœud qui met un nombre au hasard **dans une variable**. Par exemple : un lancer de dé, `random(1, 6)` dans la variable `de`.",
    "`random(1, 6)` : à écrire **dans n'importe quelle formule**, avec le signe = : `=random(1, 6)`. Par exemple : le X d'une pièce, `=random(0, 800)`.",
    "**{N:Nombre au hasard}** (catégorie **{N:Valeurs (fils verts)}**) : un nœud vert (une valeur) à brancher sur un réglage avec **{N:Brancher une valeur}**, sans rien écrire. Il est tiré à nouveau à chaque fois.",
    "Les trois donnent des **nombres entiers**, les deux bornes comprises : `random(1, 6)` donne 1, 2, 3, 4, 5 ou 6."]]]],
  ["h2", "{N:Transparence}, {N:Fondu} ou {N:Fondu de l'écran} ?", "transparence-fondu"],
  ["bloc", [["ul", [
    "**{N:Transparence}** : change **d'un coup** la transparence d'un objet (0 = invisible, 1 = normal). Par exemple : un fantôme à 0.5.",
    "**{N:Fondu}** : la même chose **en douceur**, pendant la durée choisie ; la suite n'attend pas. Par exemple : un titre qui disparaît en 1 seconde.",
    "**{N:Fondu de l'écran}** : **tout l'écran** disparaît vers une couleur, ou réapparaît ; il continue d'une scène à l'autre. Par exemple : un fondu au noir entre deux niveaux.",
    "Un objet rendu invisible par **{N:Transparence}** ou **{N:Fondu}** reçoit **encore le toucher** : pour le cacher vraiment, **{N:Visibilité}**.",
    "Avec une forme (rond, étoile…) : **{N:Transition de l'écran (rond, étoile…)}** ou **{N:Changer de scène avec transition}**."]]]],
  ["h2", "{N:Objet Parent}, {N:Lier deux objets}, {N:Relier deux objets} (physique) ou {N:Attacher deux objets (3D)} ?", "parent-lier-relier-attacher"],
  ["bloc", [["ul", [
    "**{N:Objet Parent}** (Inspecteur, partie **{N:Pour les nœuds (tag, parent)}**) : l'objet devient l'**enfant** d'un autre et le suit partout, dans l'éditeur et en jeu ; il est caché avec lui. Aussi : appui long sur son nom dans la liste des objets, puis glisse-le sur le parent. Par exemple : un chapeau sur un personnage.",
    "**{N:Lier deux objets}** (catégorie **{N:Objets (créer, détruire, tirer)}**) : la même chose, **pendant le jeu** : l'objet A devient l'enfant de B (il le suit et tourne avec lui). Par exemple : le héros ramasse une épée, qui le suit ensuite. Réglage **Action** « Détacher : A ne suit plus personne » pour le lâcher.",
    "**{N:Relier deux objets}** (catégorie **{N:Physique}**) : une vraie liaison **physique**, en 2D (charnière, tige, ressort, corde, roue…), entre objets **{N:Physique réaliste}** : ils se balancent, se tirent, rebondissent. Par exemple : un pendule, un pont de planches. **{N:Couper une liaison}** la défait.",
    "**{N:Attacher deux objets (3D)}** : pareil en **3D** (charnière, rotule, ressort, soudé), avec des objets physiques 3D ; **{N:Détacher (3D)}** les sépare. Par exemple : une porte qui pivote. Pour tenir un objet en main : **{N:Accrocher à une main (3D)}**."]]]],
  ["h2", "{N:Mettre le jeu en pause}, {N:Vitesse du jeu (ralenti)} ou {N:Arrêt sur image (impact)} ?", "pause-ralenti-arret"],
  ["bloc", [["ul", [
    "**{N:Mettre le jeu en pause}** : la scène s'arrête (mouvements, minuteurs, musique) jusqu'à **{N:Reprendre le jeu}** (ou un changement de scène). Les boutons de la pause vont dans un HUD. Par exemple : un menu pause, voir [Un menu pause](guide:faire-pause).",
    "**{N:Vitesse du jeu (ralenti)}** : tout le jeu va plus lentement ou plus vite (1 = normal, 0.5 = ralenti, 2 = deux fois plus vite) et **reste ainsi** jusqu'à ce que tu remettes 1, ou jusqu'à un changement de scène. Par exemple : un ralenti quand le héros saute au-dessus du boss.",
    "**{N:Arrêt sur image (impact)}** : fige (presque) tout le jeu un **très court instant**, puis le jeu repart **tout seul**. Par exemple : 0.06 seconde quand un ennemi explose, pour donner de la force au coup."]]]],
  ["h2", "Variable du jeu, de la scène ou d'un objet ?", "variable-jeu-objet"],
  ["bloc", [["ul", [
    "**Variable du jeu** (**{N:VARIABLES DU JEU}**, ou **{N:Nouvelle variable…}** dans le réglage d'un nœud) : **une seule valeur** pour tout le jeu, gardée d'une scène à l'autre. Par exemple : `score`, `vies`.",
    "**Variable de la scène** (**{N:Nouvelle variable}** → **{N:De cette scène}**) : elle n'existe que dans cette scène et **reprend sa valeur de départ chaque fois que la scène s'ouvre**. Par exemple : le nombre d'ennemis à battre dans ce niveau.",
    "**Variable d'un objet** : **chaque objet a la sienne**, et chaque copie aussi. Par exemple : la `vie` de chaque ennemi. Elle se crée avec un nœud : **{N:Donner de la vie à l'objet}** (`vie`), **{N:Modifier une statistique}** (le nom que tu veux) ou **{N:Donner les valeurs d'une ligne (tableau)}**.",
    "Pour la créer sans nœud : touche l'objet, puis dans l'Inspecteur, **{N:Pour les nœuds (tag, parent)}** → **{N:VARIABLES DE L'OBJET}** → **{N:Ajouter une variable}** (nom, type, valeur de départ).",
    "Pour la lire dans une formule : le nom de l'objet, un point, puis la variable : `=ennemi.vie`, ou `=implique.vie` pour l'objet impliqué (l'objet touché).",
    "Pour la changer : **{N:Modifier une statistique}** ; pour la tester : **{N:Si la statistique…}**. Voir aussi [Créer et utiliser une variable](guide:faire-variable).",
    "**{N:Ajouter à une variable}** et **{N:Modifier une variable}** la changent aussi : dans la liste **{N:Variable}**, choisis-la dans le groupe **{N:Variables des objets (colonnes des tableaux…)}**, et vise l'objet dans **{N:①  Sur quoi ?}**."]]]],
  ["h2", "{N:Sauvegarder l'état} ou {N:Sauvegarder les variables dans un fichier} ?", "sauvegarder-etat-fichier"],
  ["bloc", [["ul", [
    "**{N:Sauvegarder l'état}** : un **point de passage** pendant la partie. Il garde en mémoire les objets de la scène et les variables du jeu ; **{N:Restaurer l'état}** remet tout comme à ce moment. Un seul point à la fois, et tout est perdu quand on ferme le jeu. Par exemple : un drapeau au milieu du niveau.",
    "**{N:Sauvegarder les variables dans un fichier}** : écrit les variables **sur le téléphone** : elles sont encore là quand le joueur rouvre le jeu. **{N:Charger les variables depuis un fichier}** les reprend. La place des objets n'est pas gardée. Par exemple : le meilleur score, le niveau atteint.",
    "Mode d'emploi : [Garder le score (sauvegarde)](guide:faire-sauvegarde)."]]]],
  ["h2", "{N:Tombe et rebondit} ou {N:Physique réaliste} ?", "tombe-physique-realiste"],
  ["bloc", [["ul", [
    "**{N:Tombe et rebondit}** (dans **{N:⚙ Comportement de l'objet}**) : simple et léger. L'objet tombe tout droit, rebondit plus ou moins (**{N:Rebond}**, **{N:Gravité}**) et s'arrête sur les **{N:Sol / mur}**. Il ne tourne pas et ne roule pas. Par exemple : un fruit qui tombe, une pièce qui rebondit.",
    "**{N:Physique réaliste}** : comme dans la vraie vie. L'objet roule, tourne, s'empile, pousse les autres. Réglages : **{N:Type d'objet}**, **{N:Matière}** (bois, glace, caoutchouc…), **{N:Poids}**, **{N:Rebond}**… Par exemple : une pile de caisses qui s'écroule.",
    "Seuls les objets **{N:Physique réaliste}** marchent avec **{N:Relier deux objets}**, **{N:Pousser (force physique)}**, **{N:Explosion (souffle physique)}** et **{N:Au choc (physique)}**."]]]]
 ]
}
T["en"] = {
 "blocs": [
  ["h2", "{N:Au démarrage}, {N:À chaque image} or {N:À chaque nouvelle scène}?", "demarrage-chaque-image"],
  ["bloc", [["ul", [
    "**{N:Au démarrage}**: **once**, when the scene starts (and again after **{N:Recommencer la scène}**). For example: score to 0, music, placing the enemies.",
    "**{N:À chaque image}**: **non-stop**, about 60 times per second. For example: a text that follows the finger, checking if `vies <= 0`. Never put a sound, a music or object creation in it.",
    "**{N:À chaque nouvelle scène}**: each time a scene opens, also in the **HUD**, which stays open from one scene to the next. For example: in the HUD, reset the stopwatch at each level. In an ordinary scene, **{N:Au démarrage}** is enough.",
    "To do something from time to time (every 2 seconds): **{N:Répéter}**."]]]],
  ["h2", "{N:Condition}, {N:Si une variable…} or {N:Si / Sinon}?", "condition-si-variable-si-sinon"],
  ["bloc", [["ul", [
    "**{N:Si une variable…}**: the simplest. You choose the variable, the comparison in a list (is at least, is at most, equals…) and the number: nothing to write. For example: if `vies` is at most 0 → **True** → lost. It only compares numbers.",
    "**{N:Condition}**: you **write** the comparison, with everything a formula allows: `score >= 10`, `player.x > 500`, `prenom = \"Léa\"`. Outputs **True**, **False**, and **Then** (afterwards, in both cases).",
    "**{N:Si / Sinon}**: **two** conditions in a row: **If** the 1st is true, otherwise **Else if** the 2nd is true, otherwise **Else**. For example: gold, silver or bronze medal depending on the score.",
    "One output per number (1, 2, 3…), up to 6 cases: **{N:Selon la valeur}**."]]]],
  ["h2", "{N:Déplacer un objet}, {N:Glisser vers}, {N:Pousser un objet}, {N:Pousser selon un angle} or {N:Pousser (force physique)}?", "deplacer-glisser-pousser"],
  ["bloc", [["ul", [
    "**{N:Déplacer un objet}**: **teleports** the object at once to X, Y. For example: putting the player back at the start.",
    "**{N:Glisser vers}**: takes it **smoothly** to X, Y, during the chosen time; the next nodes don't wait. For example: a menu that slides into the screen. These two go through walls.",
    "**{N:Pousser un objet}**: moves it by a **small step** (X and Y are added to its position); a character stops against walls. Repeat it (**{N:Doigt maintenu sur un objet}**, **{N:À chaque image}**) to move forward. For example: an on-screen arrow that moves the hero.",
    "**{N:Pousser selon un angle}**: **sends** it in a direction (0 = right, 90 = down, 180 = left, 270 = up): it slides, slows down, then stops; a wall stops it too. An object that was not falling does not start falling. For example: a spring that sends the player diagonally.",
    "**{N:Pousser (force physique)}**: only for a **{N:Physique réaliste}** object: a real force. \"A hit\" = an instant push (a kick); \"Steady push\" = to repeat every frame (rocket, wind)."]]]],
  ["h2", "{N:Arrêter l'objet}, {N:Stopper les mouvements} or {N:Arrêter le mouvement}?", "arreter-stopper"],
  ["bloc", [["ul", [
    "**{N:Arrêter l'objet}**: cuts its speed and pushes at once, and also **{N:Avancer en continu}**, **{N:Poursuivre un objet}** and **{N:Fuir un objet}**. For example: an enemy frozen by an ice spell.",
    "**{N:Stopper les mouvements}**: all of that, **plus** **{N:Aller vers un objet (chemin)}**, **{N:Faire tourner l'objet en continu}** and **{N:Jouer le mouvement (étapes)}**. The most complete. For example: freezing everything when the game is lost.",
    "**{N:Arrêter le mouvement}**: stops **only** **{N:Jouer le mouvement (étapes)}** (a movement made with **{N:Créer un mouvement}**). For example: stopping a moving bridge when a button is touched.",
    "None of the three stops **{N:Suivre le parcours}** (use **{N:Arrêter le parcours}**) or **{N:Glisser vers}**. The behaviour (joystick, **{N:Patrouille (va-et-vient)}**…) goes on: to change it, **{N:Changer le comportement}**."]]]],
  ["h2", "{N:Nombre aléatoire} (node), {N:Nombre au hasard} (green wire) or random()?", "nombre-aleatoire-hasard"],
  ["bloc", [["ul", [
    "**{N:Nombre aléatoire}** (**{N:Variables & Inventaire}** category): a node that puts a random number **into a variable**. For example: a dice roll, `random(1, 6)` into the variable `de`.",
    "`random(1, 6)`: to write **in any formula**, with the = sign: `=random(1, 6)`. For example: the X of a coin, `=random(0, 800)`.",
    "**{N:Nombre au hasard}** (**{N:Valeurs (fils verts)}** category): a green node (a value) to plug into a setting with **{N:Brancher une valeur}**, without writing anything. It is drawn again each time.",
    "All three give **whole numbers**, both limits included: `random(1, 6)` gives 1, 2, 3, 4, 5 or 6."]]]],
  ["h2", "{N:Transparence}, {N:Fondu} or {N:Fondu de l'écran}?", "transparence-fondu"],
  ["bloc", [["ul", [
    "**{N:Transparence}**: changes an object's transparency **at once** (0 = invisible, 1 = normal). For example: a ghost at 0.5.",
    "**{N:Fondu}**: the same thing **smoothly**, during the chosen time; the next nodes don't wait. For example: a title that disappears in 1 second.",
    "**{N:Fondu de l'écran}**: **the whole screen** fades to a colour, or comes back; it goes on from one scene to the next. For example: a fade to black between two levels.",
    "An object made invisible with **{N:Transparence}** or **{N:Fondu}** **still receives touches**: to really hide it, **{N:Visibilité}**.",
    "With a shape (circle, star…): **{N:Transition de l'écran (rond, étoile…)}** or **{N:Changer de scène avec transition}**."]]]],
  ["h2", "{N:Objet Parent}, {N:Lier deux objets}, {N:Relier deux objets} (physics) or {N:Attacher deux objets (3D)}?", "parent-lier-relier-attacher"],
  ["bloc", [["ul", [
    "**{N:Objet Parent}** (Inspector, **{N:Pour les nœuds (tag, parent)}** part): the object becomes the **child** of another and follows it everywhere, in the editor and in the game; it is hidden with it. Also: long-press its name in the object list, then drag it onto the parent. For example: a hat on a character.",
    "**{N:Lier deux objets}** (**{N:Objets (créer, détruire, tirer)}** category): the same thing, **during the game**: object A becomes the child of B (it follows B and turns with it). For example: the hero picks up a sword, which then follows him. **Action** setting “Detach: A no longer follows anything” to let go.",
    "**{N:Relier deux objets}** (**{N:Physique}** category): a real **physical** link, in 2D (hinge, rod, spring, rope, wheel…), between **{N:Physique réaliste}** objects: they swing, pull, bounce. For example: a pendulum, a bridge of planks. **{N:Couper une liaison}** undoes it.",
    "**{N:Attacher deux objets (3D)}**: the same in **3D** (hinge, ball joint, spring, welded), with 3D physics objects; **{N:Détacher (3D)}** separates them. For example: a door that swings. To hold an object in the hand: **{N:Accrocher à une main (3D)}**."]]]],
  ["h2", "{N:Mettre le jeu en pause}, {N:Vitesse du jeu (ralenti)} or {N:Arrêt sur image (impact)}?", "pause-ralenti-arret"],
  ["bloc", [["ul", [
    "**{N:Mettre le jeu en pause}**: the scene stops (movements, timers, music) until **{N:Reprendre le jeu}** (or a scene change). The pause buttons go in a HUD. For example: a pause menu, see [A pause menu](guide:faire-pause).",
    "**{N:Vitesse du jeu (ralenti)}**: the whole game goes slower or faster (1 = normal, 0.5 = slow motion, 2 = twice as fast) and **stays that way** until you set 1 again, or until the scene changes. For example: slow motion when the hero jumps over the boss.",
    "**{N:Arrêt sur image (impact)}**: freezes (almost) the whole game for a **very short moment**, then the game goes on **by itself**. For example: 0.06 second when an enemy explodes, to give the hit more power."]]]],
  ["h2", "Game, scene or object variable?", "variable-jeu-objet"],
  ["bloc", [["ul", [
    "**Game variable** (**{N:VARIABLES DU JEU}**, or **{N:Nouvelle variable…}** in a node's settings): **a single value** for the whole game, kept from one scene to the next. For example: `score`, `vies`.",
    "**Scene variable** (**{N:Nouvelle variable}** → **{N:De cette scène}**): it only exists in this scene and **goes back to its starting value each time the scene opens**. For example: the number of enemies to beat in this level.",
    "**Object variable**: **each object has its own**, and each copy too. For example: the `vie` (life) of each enemy. It is created with a node: **{N:Donner de la vie à l'objet}** (`vie`), **{N:Modifier une statistique}** (any name you like) or **{N:Donner les valeurs d'une ligne (tableau)}**.",
    "To create it without a node: tap the object, then in the Inspector, **{N:Pour les nœuds (tag, parent)}** → **{N:VARIABLES DE L'OBJET}** → **{N:Ajouter une variable}** (name, type, starting value).",
    "To read it in a formula: the object's name, a dot, then the variable: `=ennemi.vie`, or `=implique.vie` for the involved object (the touched object).",
    "To change it: **{N:Modifier une statistique}**; to test it: **{N:Si la statistique…}**. See also [Creating and using a variable](guide:faire-variable).",
    "**{N:Ajouter à une variable}** and **{N:Modifier une variable}** change it too: in the **{N:Variable}** list, pick it in the **{N:Variables des objets (colonnes des tableaux…)}** group, and target the object in **{N:①  Sur quoi ?}**."]]]],
  ["h2", "{N:Sauvegarder l'état} or {N:Sauvegarder les variables dans un fichier}?", "sauvegarder-etat-fichier"],
  ["bloc", [["ul", [
    "**{N:Sauvegarder l'état}**: a **checkpoint** during the game. It keeps the scene's objects and the game variables in memory; **{N:Restaurer l'état}** puts everything back as it was at that moment. Only one checkpoint at a time, and everything is lost when the game is closed. For example: a flag in the middle of the level.",
    "**{N:Sauvegarder les variables dans un fichier}**: writes the variables **on the phone**: they are still there when the player opens the game again. **{N:Charger les variables depuis un fichier}** gets them back. The position of objects is not kept. For example: the best score, the level reached.",
    "How to: [Keeping the score (saving)](guide:faire-sauvegarde)."]]]],
  ["h2", "{N:Tombe et rebondit} or {N:Physique réaliste}?", "tombe-physique-realiste"],
  ["bloc", [["ul", [
    "**{N:Tombe et rebondit}** (in **{N:⚙ Comportement de l'objet}**): simple and light. The object falls straight down, bounces more or less (**{N:Rebond}**, **{N:Gravité}**) and stops on **{N:Sol / mur}** objects. It does not turn or roll. For example: a falling fruit, a bouncing coin.",
    "**{N:Physique réaliste}**: like in real life. The object rolls, turns, stacks up, pushes the others. Settings: **{N:Type d'objet}**, **{N:Matière}** (wood, ice, rubber…), **{N:Poids}**, **{N:Rebond}**… For example: a pile of crates that collapses.",
    "Only **{N:Physique réaliste}** objects work with **{N:Relier deux objets}**, **{N:Pousser (force physique)}**, **{N:Explosion (souffle physique)}** and **{N:Au choc (physique)}**."]]]]
 ]
}
