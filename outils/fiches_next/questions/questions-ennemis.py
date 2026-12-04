# Questions « ennemis et combat » pour Yop2D Next (fiches E-1 à E-10 et DC-6 de PROPOSITION_FICHES.md). Voir CONSIGNES.md.
T = {}
T["fr"] = {
 "titre_page": "Questions sur les ennemis et le combat | Yop2D Next",
 "description": "Perdre une vie, sauter sur un ennemi, ennemi qui tire, qui fuit ou suit un chemin, missile guidé, boss, jeu de combat, tower defense : réponses pour Yop2D Next.",
 "h1": "Questions sur les ennemis et le combat",
 "carte": ["Ennemis et combat", "Perdre une vie, ennemi qui tire, boss, combat, tower defense…"],
 "blocs": [
  ["p", "Des réponses courtes aux questions sur les **ennemis**, les **tirs** et le **combat** dans Yop2D Next. Les noms en **gras** sont ceux que tu vois à l'écran."],
  ["tip", "Un mot que tu ne comprends pas ? Voir [Les mots de Yop2D](guide:glossaire)."],
  ["h2", "Comment faire perdre une vie quand un ennemi touche le héros ?", "perdre-vie-ennemi"],
  ["bloc", [["ul", [
   "Crée une variable du jeu **vies** (bouton **{N:Nouvelle variable}**, valeur de départ 3) et donne le tag **ennemi** à tes ennemis (ligne **{N:Tag (famille d'objets)}** de l'Inspecteur).",
   "Nœuds : **{N:Quand un objet touche un tag}** (Objet **heros**, Tag **ennemi**) → **{N:Ajouter à une variable}** (**vies**, **-1**) → **{N:Clignoter}** (Objet **heros**, Durée **1500**).",
   "Cet événement part une seule fois par contact : le héros perd une vie, pas toutes, même s'il reste collé à l'ennemi.",
   "En 3D, un ennemi qui poursuit le héros attaque tout seul quand il est près : utilise l'événement **{N:Quand un ennemi attaque}**.",
   "La recette complète, avec le texte des vies et la fin de partie : [Comment avoir 3 vies ?](guide:faire-vies)."]]]],
  ["h2", "Comment tuer un ennemi en lui sautant dessus ?", "sauter-sur-ennemi"],
  ["bloc", [["ol", [
   "Le héros a le comportement **{N:Personnage de plateforme}**. L'ennemi porte le tag **ennemi** (par exemple un ennemi **{N:Patrouille (va-et-vient)}**).",
   "**{N:Quand un objet touche un tag}** : Objet **heros**, Tag **ennemi**, **{N:Côté touché}** = « Le bas de l'objet (posé dessus) ». L'événement ne part que si le dessous du héros touche l'ennemi.",
   "Ensuite : **{N:Détruire un objet}** (Objet = **{N:L'objet impliqué (l'objet touché)}**, c'est l'ennemi écrasé) → **{N:Impulsion (saut)}** (Objet **heros**, Force **-12**) : le héros rebondit.",
   "Pour perdre une vie quand l'ennemi te touche de côté : deux autres **{N:Quand un objet touche un tag}**, un sur le côté gauche, un sur le côté droit. Pas « Partout » : sinon, sauter sur sa tête ferait aussi perdre une vie."]]]],
  ["h2", "Comment faire tirer un ennemi tout seul ?", "ennemi-qui-tire"],
  ["bloc", [["ol", [
   "Le modèle du tir : un petit objet nommé **tir_ennemi**, avec le tag **tir_ennemi**. Pose-le hors de l'écran et décoche **{N:Visible en jeu}** : Yop2D en fait une copie à chaque tir.",
   "**{N:Au démarrage}** → **{N:Répéter}** (toutes les **2** secondes, nombre de fois **0** = sans fin).",
   "Sortie « À chaque fois » → **{N:Tirer un objet}** : Objet A **ennemi**, **{N:Objet B}** **heros**, Nom du modèle **tir_ennemi**, **{N:Direction}** « Vers un objet (choisi dans Objet B) ». Le tir part vers le héros.",
   "Quand le tir touche le héros : **{N:Quand un objet touche un tag}** (**heros**, **tir_ennemi**) → **{N:Détruire un objet}** (l'objet impliqué : le tir) → **{N:Ajouter à une variable}** (**vies**, **-1**).",
   "Plusieurs ennemis ? Dans **{N:Tirer un objet}**, choisis l'Objet A « # ennemi » : chaque objet de ce tag tire. Plus de détails : [Comment tirer un projectile ?](guide:faire-tirer)."]]]],
  ["h2", "Comment faire un ennemi qui fuit ?", "ennemi-qui-fuit"],
  ["bloc", [["ul", [
   "**{N:Au démarrage}** → **{N:Fuir un objet}** : Objet A = celui qui fuit (une poule), **{N:Objet B}** = le héros, Vitesse **3**.",
   "Il s'éloigne du héros tout seul, sans fin, et s'arrête contre les murs.",
   "Pour qu'il ne sorte pas de l'écran : **{N:Garder dans l'écran}**. Pour l'arrêter (il est attrapé) : **{N:Arrêter l'objet}**.",
   "Le contraire, un ennemi qui te court après : **{N:Poursuivre un objet}** (voir [Un ennemi qui poursuit le héros](guide:faire-poursuite))."]]]],
  ["h2", "Comment faire un ennemi qui trouve son chemin dans un labyrinthe ?", "ennemi-labyrinthe"],
  ["bloc", [["ul", [
   "**{N:Au démarrage}** → **{N:Aller vers un objet (chemin)}** : Objet A = le fantôme, **{N:Objet B}** = le héros. Une seule fois suffit : le chemin est recalculé quand le héros bouge.",
   "Il trouve tout seul le plus court chemin, case par case, et contourne les murs : les objets **{N:Sol / mur}** et les **{N:Tuiles solides}** d'un décor en tuiles.",
   "La sortie « Arrivé » part quand il touche le héros. Diagonales = oui : il passe aussi en biais. Pour l'arrêter : **{N:Arrêter le chemin}**.",
   "Pour aller à un endroit précis (et pas vers un objet) : **{N:Aller à un point (chemin)}**."]]]],
  ["h2", "Comment faire suivre un chemin à un ennemi ?", "ennemi-suit-chemin"],
  ["bloc", [["ol", [
   "Touche **{N:Ajouter}** → **{N:Outils}** → **{N:Créer un parcours}**. Donne un **{N:Nom du parcours}** (par exemple **route**).",
   "Avec **{N:Poser des points}**, touche la scène point après point, du départ à l'arrivée. ▶ **{N:Voir passer}** montre le trajet. Un point avec plusieurs sorties est un carrefour.",
   "Dans le Blueprint : **{N:Au démarrage}** → **{N:Suivre le parcours}** (Objet = l'ennemi, parcours **route**, vitesse **150**). Il est posé au départ, puis avance de point en point.",
   "La sortie « Arrivé au bout » part au bout du chemin. Pour l'arrêter avant : **{N:Arrêter le parcours}**. En 3D : **{N:Suivre un parcours (3D)}**.",
   "Un simple va-et-vient suffit ? Voir [Un ennemi qui fait des allers-retours](guide:faire-patrouille)."]]]],
  ["h2", "Comment faire un missile qui suit sa cible ?", "missile-guide"],
  ["bloc", [["ul", [
   "Le modèle : un objet caché nommé **missile**, posé hors de l'écran, dont l'image regarde **vers la droite**. Donne-lui le tag **missile**.",
   "**{N:Lancer un missile guidé (courbe)}** : Objet A = celui qui tire, **{N:Objet B}** = la cible, Nom du modèle **missile**. Le missile part tout droit, puis tourne peu à peu vers la cible : une vraie courbe.",
   "Virage petit (2) = grande courbe ; virage grand (8) = il tourne sec. Au bout de sa durée de vie, s'il n'a rien touché, il explose tout seul.",
   "Le missile ne fait rien en touchant : ajoute **{N:Quand un objet touche un tag}** (la cible, tag **missile**) → **{N:Détruire un objet}** (l'objet impliqué) → perdre une vie."]]]],
  ["h2", "Comment faire un boss avec une barre de vie ?", "boss-barre-vie"],
  ["bloc", [["ol", [
   "Le boss s'appelle **boss**. La barre : **{N:Ajouter}** → **{N:Interface (HUD)}** → **{N:Barre de progression}**, nommée **boss_barre**, avec **{N:Valeur maxi}** 20 et **{N:Valeur de départ}** 20.",
   "**{N:Au démarrage}** → **{N:Donner de la vie à l'objet}** (Objet **boss**, Points de vie **20**).",
   "**{N:Quand un objet touche un tag}** (Objet **boss**, Tag **balle**) → **{N:Détruire un objet}** (l'objet impliqué : la balle) → **{N:Infliger des dégâts}** (Objet **boss**, Dégâts **1**).",
   "Sortie « Encore en vie » → **{N:Définir la progression}** (Objet **boss_barre**, Nouvelle progression `=boss.vie`). Sortie « Plus de vie » : le boss disparaît → **{N:Changer de scène}** vers ton écran de victoire.",
   "En 3D, c'est plus court : dans l'Inspecteur du boss, partie **{N:Vie}**, règle **{N:Points de vie (0 = aucun)}** et **{N:Au-dessus de lui (pendant le jeu)}** = **{N:Barre de vie}**. Puis **{N:Enlever des points de vie}** et l'événement **{N:Quand un objet n'a plus de vie}**."]]]],
  ["h2", "Comment tirer vers l'endroit où je touche l'écran ?", "tirer-vers-doigt"],
  ["bloc", [["ul", [
   "**{N:Fin de clic}** → **{N:Tirer un objet}** : Objet A **heros**, Nom du modèle **balle**, **{N:Direction}** « Vers le doigt (là où on touche l'écran) ».",
   "La balle part du héros vers le dernier endroit touché. Le doigt posé sur un joystick ne compte pas : tu peux bouger et viser en même temps.",
   "Ça marche aussi en 3D : le tir part à plat, vers le point touché au sol.",
   "Le modèle de la balle, la vitesse, les autres directions : [Comment tirer un projectile ?](guide:faire-tirer)."]]]],
  ["h2", "Comment faire un jeu de combat (coups de poing, zones de frappe) ?", "jeu-de-combat"],
  ["bloc", [["ol", [
   "L'adversaire porte le tag **ennemi**. **{N:Au démarrage}** → **{N:Donner de la vie à l'objet}** (Objet **adversaire**, Points de vie **100**).",
   "Un bouton **Poing** (**{N:Bouton avec texte}**) : **{N:Au clic sur un objet}** (**Poing**) → **{N:Jouer l'animation}** (le héros, son animation d'attaque) → **{N:Zone de coup (combat)}** (Objet **heros**).",
   "Réglages de la zone : Qui est touché **ennemi**, Dégâts **0** (le nœud suivant enlève la vie). Mets « Montrer la zone en jeu » sur Oui pour voir sa taille et la régler. La zone apparaît devant le héros, juste le temps du coup.",
   "Sortie « Touché » → **{N:Infliger des dégâts}** (Objet = l'objet impliqué, l'adversaire touché ; Dégâts **10**). « Encore en vie » → **{N:Arrêt sur image (impact)}** et **{N:Jouer un son}**. « Plus de vie » → le K.O. : **{N:Changer de scène}**, par exemple.",
   "L'adversaire frappe aussi ? Même chose sur lui, lancée par un **{N:Répéter}**, avec Qui est touché = le tag du héros (et de la vie donnée au héros)."]]]],
  ["h2", "Comment faire un tower defense ?", "tower-defense"],
  ["bloc", [["ol", [
   "Le chemin des ennemis : **{N:Ajouter}** → **{N:Outils}** → **{N:Créer un parcours}**, nommé **route** (voir plus haut « suivre un chemin »).",
   "Deux modèles posés hors de l'écran, **{N:Visible en jeu}** décoché : **ennemi** (tag **ennemi**) et **balle** (tag **balle**).",
   "Les vagues : **{N:Au démarrage}** → **{N:Répéter}** (toutes les 2 s) → **{N:Faire apparaître une copie sur un objet}** (Objet A et **{N:Objet B}** = **ennemi**) → **{N:Suivre le parcours}** (l'objet impliqué = la copie, **route**). Sortie « Arrivé au bout » → **{N:Ajouter à une variable}** (**vies**, **-1**) → **{N:Détruire un objet}** (l'objet impliqué).",
   "Une tour : **{N:Au démarrage}** → **{N:Répéter}** (toutes les 1 s) → **{N:Choisir une cible}** (Objet **tour**, tag **ennemi**, la plus proche, portée en pixels **300**) → « Cible trouvée » → **{N:Tirer un objet}** (Objet A **tour**, **{N:Objet B}** = l'objet impliqué, modèle **balle**, direction « Vers un objet »). La tour ne vise jamais un objet caché : le modèle **ennemi** hors de l'écran n'est pas visé.",
   "La balle touche : **{N:Quand un objet touche un tag}** (Objet « # ennemi », Tag **balle**) → **{N:Détruire un objet}** (l'objet impliqué : la balle) → **{N:Détruire un objet}** (**{N:L'objet de l'événement}** : l'ennemi)."]]]],
  ["tip", "Pour des ennemis qui apparaissent tout seuls, voir [Des ennemis qui apparaissent](guide:faire-apparitions) ; pour une barre de vie du héros, [Une barre de vie](guide:faire-barre-vie)."]
 ]
}
T["en"] = {
 "titre_page": "Questions about enemies and fighting | Yop2D Next",
 "description": "Losing a life, jumping on an enemy, enemies that shoot, flee or follow a path, homing missiles, a boss, a fighting game, tower defense: answers for Yop2D Next.",
 "h1": "Questions about enemies and fighting",
 "carte": ["Enemies and fighting", "Losing a life, shooting enemies, a boss, fighting, tower defense…"],
 "blocs": [
  ["p", "Short answers to questions about **enemies**, **shooting** and **fighting** in Yop2D Next. The names in **bold** are the ones you see on the screen."],
  ["tip", "A word you don't understand? See [The words of Yop2D](guide:glossaire)."],
  ["h2", "How do I lose a life when an enemy touches the hero?", "perdre-vie-ennemi"],
  ["bloc", [["ul", [
   "Create a game variable **lives** (**{N:Nouvelle variable}** button, starting value 3) and give the tag **enemy** to your enemies (**{N:Tag (famille d'objets)}** line in the Inspector).",
   "Nodes: **{N:Quand un objet touche un tag}** (Object **hero**, Tag **enemy**) → **{N:Ajouter à une variable}** (**lives**, **-1**) → **{N:Clignoter}** (Object **hero**, Duration **1500**).",
   "This event fires only once per contact: the hero loses one life, not all of them, even if he stays stuck to the enemy.",
   "In 3D, an enemy that chases the hero attacks by itself when it is close: use the **{N:Quand un ennemi attaque}** event.",
   "The full recipe, with the lives text and the end of the game: [How to have 3 lives?](guide:faire-vies)."]]]],
  ["h2", "How do I kill an enemy by jumping on it?", "sauter-sur-ennemi"],
  ["bloc", [["ol", [
   "The hero has the **{N:Personnage de plateforme}** behaviour. The enemy has the tag **enemy** (for example a **{N:Patrouille (va-et-vient)}** enemy).",
   "**{N:Quand un objet touche un tag}**: Object **hero**, Tag **enemy**, **{N:Côté touché}** = “The bottom of the object (standing on something)”. The event only fires when the bottom of the hero touches the enemy.",
   "Then: **{N:Détruire un objet}** (Object = **{N:L'objet impliqué (l'objet touché)}**, the squashed enemy) → **{N:Impulsion (saut)}** (Object **hero**, Force **-12**): the hero bounces.",
   "To lose a life when the enemy touches you from the side: two more **{N:Quand un objet touche un tag}**, one on the left side, one on the right side. Not “Anywhere”: otherwise jumping on its head would also cost a life."]]]],
  ["h2", "How do I make an enemy shoot by itself?", "ennemi-qui-tire"],
  ["bloc", [["ol", [
   "The shot model: a small object named **enemy_shot**, with the tag **enemy_shot**. Put it outside the screen and untick **{N:Visible en jeu}**: Yop2D makes a copy of it for each shot.",
   "**{N:Au démarrage}** → **{N:Répéter}** (every **2** seconds, number of times **0** = endless).",
   "“Each time” output → **{N:Tirer un objet}**: Object A **enemy**, **{N:Objet B}** **hero**, Model name **enemy_shot**, **{N:Direction}** “Toward an object (chosen in Object B)”. The shot flies toward the hero.",
   "When the shot touches the hero: **{N:Quand un objet touche un tag}** (**hero**, **enemy_shot**) → **{N:Détruire un objet}** (the involved object: the shot) → **{N:Ajouter à une variable}** (**lives**, **-1**).",
   "Several enemies? In **{N:Tirer un objet}**, choose Object A “# enemy”: every object with this tag shoots. More details: [How to shoot a projectile?](guide:faire-tirer)."]]]],
  ["h2", "How do I make an enemy that runs away?", "ennemi-qui-fuit"],
  ["bloc", [["ul", [
   "**{N:Au démarrage}** → **{N:Fuir un objet}**: Object A = the one that runs away (a chicken), **{N:Objet B}** = the hero, Speed **3**.",
   "It moves away from the hero by itself, endlessly, and stops against walls.",
   "So that it doesn't leave the screen: **{N:Garder dans l'écran}**. To stop it (it has been caught): **{N:Arrêter l'objet}**.",
   "The opposite, an enemy that runs after you: **{N:Poursuivre un objet}** (see [An enemy that chases the hero](guide:faire-poursuite))."]]]],
  ["h2", "How do I make an enemy that finds its way through a maze?", "ennemi-labyrinthe"],
  ["bloc", [["ul", [
   "**{N:Au démarrage}** → **{N:Aller vers un objet (chemin)}**: Object A = the ghost, **{N:Objet B}** = the hero. Once is enough: the path is worked out again when the hero moves.",
   "It finds the shortest path by itself, square by square, and goes around walls: **{N:Sol / mur}** objects and the **{N:Tuiles solides}** of a tile scenery.",
   "The “Arrived” output fires when it touches the hero. Diagonals = yes: it also moves diagonally. To stop it: **{N:Arrêter le chemin}**.",
   "To go to a precise spot (not toward an object): **{N:Aller à un point (chemin)}**."]]]],
  ["h2", "How do I make an enemy follow a path?", "ennemi-suit-chemin"],
  ["bloc", [["ol", [
   "Tap **{N:Ajouter}** → **{N:Outils}** → **{N:Créer un parcours}**. Give a **{N:Nom du parcours}** (for example **road**).",
   "With **{N:Poser des points}**, tap the scene point after point, from the start to the end. ▶ **{N:Voir passer}** shows the route. A point with several exits is a crossroads.",
   "In the Blueprint: **{N:Au démarrage}** → **{N:Suivre le parcours}** (Object = the enemy, path **road**, speed **150**). It is placed at the start, then moves from point to point.",
   "The “Reached the end” output fires at the end of the path. To stop it earlier: **{N:Arrêter le parcours}**. In 3D: **{N:Suivre un parcours (3D)}**.",
   "A simple back and forth is enough? See [An enemy that walks back and forth](guide:faire-patrouille)."]]]],
  ["h2", "How do I make a missile that follows its target?", "missile-guide"],
  ["bloc", [["ul", [
   "The model: a hidden object named **missile**, outside the screen, whose image faces **right**. Give it the tag **missile**.",
   "**{N:Lancer un missile guidé (courbe)}**: Object A = the one that shoots, **{N:Objet B}** = the target, Model name **missile**. The missile starts straight, then turns little by little toward the target: a real curve.",
   "Small turn (2) = wide curve; big turn (8) = it turns sharply. At the end of its lifetime, if it hasn't hit anything, it explodes by itself.",
   "The missile does nothing when it touches: add **{N:Quand un objet touche un tag}** (the target, tag **missile**) → **{N:Détruire un objet}** (the involved object) → lose a life."]]]],
  ["h2", "How do I make a boss with a health bar?", "boss-barre-vie"],
  ["bloc", [["ol", [
   "The boss is called **boss**. The bar: **{N:Ajouter}** → **{N:Interface (HUD)}** → **{N:Barre de progression}**, named **boss_bar**, with **{N:Valeur maxi}** 20 and **{N:Valeur de départ}** 20.",
   "**{N:Au démarrage}** → **{N:Donner de la vie à l'objet}** (Object **boss**, Health points **20**).",
   "**{N:Quand un objet touche un tag}** (Object **boss**, Tag **bullet**) → **{N:Détruire un objet}** (the involved object: the bullet) → **{N:Infliger des dégâts}** (Object **boss**, Damage **1**).",
   "“Still alive” output → **{N:Définir la progression}** (Object **boss_bar**, New progress `=boss.vie`). “Out of health” output: the boss disappears → **{N:Changer de scène}** to your victory screen.",
   "In 3D it's shorter: in the boss's Inspector, **{N:Vie}** part, set **{N:Points de vie (0 = aucun)}** and **{N:Au-dessus de lui (pendant le jeu)}** = **{N:Barre de vie}**. Then **{N:Enlever des points de vie}** and the **{N:Quand un objet n'a plus de vie}** event."]]]],
  ["h2", "How do I shoot toward the spot I touch on the screen?", "tirer-vers-doigt"],
  ["bloc", [["ul", [
   "**{N:Fin de clic}** → **{N:Tirer un objet}**: Object A **hero**, Model name **bullet**, **{N:Direction}** “Toward the finger (where the screen is touched)”.",
   "The bullet leaves the hero toward the last spot touched. A finger on a joystick doesn't count: you can move and aim at the same time.",
   "It works in 3D too: the shot flies flat, toward the spot touched on the ground.",
   "The bullet model, the speed, the other directions: [How to shoot a projectile?](guide:faire-tirer)."]]]],
  ["h2", "How do I make a fighting game (punches, hit zones)?", "jeu-de-combat"],
  ["bloc", [["ol", [
   "The opponent has the tag **enemy**. **{N:Au démarrage}** → **{N:Donner de la vie à l'objet}** (Object **opponent**, Health points **100**).",
   "A **Punch** button (**{N:Bouton avec texte}**): **{N:Au clic sur un objet}** (**Punch**) → **{N:Jouer l'animation}** (the hero, its attack animation) → **{N:Zone de coup (combat)}** (Object **hero**).",
   "Zone settings: Who gets hit **enemy**, Damage **0** (the next node takes the health away). Set “Show the zone in game” to Yes to see its size and adjust it. The zone appears in front of the hero, just for the time of the hit.",
   "“Hit” output → **{N:Infliger des dégâts}** (Object = the involved object, the opponent that was hit; Damage **10**). “Still alive” → **{N:Arrêt sur image (impact)}** and **{N:Jouer un son}**. “Out of health” → the knockout: **{N:Changer de scène}**, for example.",
   "The opponent hits back? The same on it, started by a **{N:Répéter}**, with Who gets hit = the hero's tag (and health given to the hero)."]]]],
  ["h2", "How do I make a tower defense game?", "tower-defense"],
  ["bloc", [["ol", [
   "The enemies' route: **{N:Ajouter}** → **{N:Outils}** → **{N:Créer un parcours}**, named **road** (see “follow a path” above).",
   "Two models outside the screen, **{N:Visible en jeu}** unticked: **enemy** (tag **enemy**) and **bullet** (tag **bullet**).",
   "The waves: **{N:Au démarrage}** → **{N:Répéter}** (every 2 s) → **{N:Faire apparaître une copie sur un objet}** (Object A and **{N:Objet B}** = **enemy**) → **{N:Suivre le parcours}** (the involved object = the copy, **road**). “Reached the end” output → **{N:Ajouter à une variable}** (**lives**, **-1**) → **{N:Détruire un objet}** (the involved object).",
   "A tower: **{N:Au démarrage}** → **{N:Répéter}** (every 1 s) → **{N:Choisir une cible}** (Object **tower**, tag **enemy**, the closest, range in pixels **300**) → “Target found” → **{N:Tirer un objet}** (Object A **tower**, **{N:Objet B}** = the involved object, model **bullet**, direction “Toward an object”). The tower never aims at a hidden object: the **enemy** model off screen is not targeted.",
   "The bullet hits: **{N:Quand un objet touche un tag}** (Object “# enemy”, Tag **bullet**) → **{N:Détruire un objet}** (the involved object: the bullet) → **{N:Détruire un objet}** (**{N:L'objet de l'événement}**: the enemy)."]]]],
  ["tip", "For enemies that appear by themselves, see [Enemies that appear](guide:faire-apparitions); for the hero's health bar, [A health bar](guide:faire-barre-vie)."]
 ]
}
