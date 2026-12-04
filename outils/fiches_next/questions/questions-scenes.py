# Questions « scènes, HUD et menus du jeu » pour Yop2D Next (fiches S-1 à S-15 de PROPOSITION_FICHES.md). Voir CONSIGNES.md.
T = {}
T["fr"] = {
 "titre_page": "Questions sur les scènes, le HUD et les menus du jeu | Yop2D Next",
 "description": "HUD, boutons Rejouer et Quitter, bouton retour, menu des niveaux, listes, onglets, étoiles, jauges, ralenti, vibration : les réponses pour Yop2D Next.",
 "h1": "Questions sur les scènes, le HUD et les menus du jeu",
 "carte": ["Scènes, HUD et menus", "HUD, Rejouer, Quitter, listes, onglets, étoiles…"],
 "blocs": [
  ["p", "Les écrans de ton jeu (menus, niveaux, fin) et les éléments d'interface : HUD, boutons Rejouer et Quitter, listes, onglets, étoiles, jauges… Les noms en **gras** sont ceux que tu vois dans Yop2D Next."],
  ["tip", "Un mot que tu ne comprends pas ? Voir [Les mots de Yop2D](guide:glossaire)."],

  ["h2", "C'est quoi un HUD ?", "c-est-quoi-hud"],
  ["bloc", [["ul", [
   "Un **HUD**, c'est une **scène posée par-dessus le jeu**, comme une vitre : score, vies, bouton pause, joystick… Elle a son propre **{N:Blueprint}**.",
   "Elle ne bouge pas avec la caméra, elle reste ouverte quand tu changes de scène, et elle marche encore quand le jeu est en pause. Ça marche aussi au-dessus d'une scène 3D.",
   "Pour la créer : **{N:Nouvelle scène}** → **{N:Scène 2D}**, appelle-la **HUD**. Dans le Blueprint de la scène du jeu : **{N:Au démarrage}** → **{N:Ouvrir un HUD}** (Scène **HUD**). **{N:Fermer le HUD}** la ferme.",
   "Un seul HUD à la fois : en ouvrir un autre ferme le premier. Exemple complet : [Un menu pause](guide:faire-pause)."]]]],

  ["h2", "Comment faire un bouton « Rejouer » ?", "bouton-rejouer"],
  ["bloc", [["ul", [
   "Ajoute un bouton (**{N:Ajouter}** → **{N:Interactifs}** → **{N:Bouton avec texte}**) nommé **rejouer**. Blueprint : **{N:Au clic sur un objet}** (Objet **rejouer**) → **{N:Modifier une variable}** (Variable **score**, Valeur **0**) → **{N:Recommencer la scène}**.",
   "**{N:Recommencer la scène}** remet les objets à leur place, mais **pas les variables du jeu** (score, vies…) : remets-les toi-même avant, comme ci-dessus.",
   "Dans un menu pause, pas besoin de **{N:Reprendre le jeu}** avant : **{N:Recommencer la scène}** et **{N:Changer de scène}** enlèvent la pause tout seuls, et remettent la vitesse du jeu à la normale.",
   "Pour rejouer depuis le premier niveau : **{N:Changer de scène}** (Scène **Niveau1**) à la place de **{N:Recommencer la scène}**."]]]],

  ["h2", "Comment faire un bouton « Quitter » ?", "bouton-quitter"],
  ["bloc", [["ul", [
   "**{N:Au clic sur un objet}** (Objet **quitter**) → **{N:Quitter le jeu}**. Le jeu créé (APK, Google Play) se ferme.",
   "Quand tu essaies avec **{N:Jouer}**, il arrête seulement la partie, comme le bouton **■** : Yop2D reste ouvert.",
   "Dans un **jeu web**, une page ne peut pas se fermer toute seule : le jeu recommence au début. Inutile d'y mettre un bouton Quitter."]]]],

  ["h2", "Comment réagir au bouton retour du téléphone ?", "bouton-retour-telephone"],
  ["bloc", [["ul", [
   "Sans rien faire : le bouton retour **arrête la partie** (le jeu créé se ferme).",
   "Pour choisir toi-même : événement **{N:Bouton retour pressé}**, dans le Blueprint de la scène ou du HUD. Exemple : **{N:Bouton retour pressé}** → **{N:Mettre le jeu en pause}**, puis montre ton menu pause ([Un menu pause](guide:faire-pause)).",
   "Dès que cet événement existe, le bouton retour **ne ferme plus** le jeu : prévois un bouton **{N:Quitter le jeu}** dans ton menu.",
   "Si une fenêtre d'histoire (historique, sauvegardes…) est ouverte, elle se ferme d'abord. Dans un jeu web, la touche **Échap** du clavier fait la même chose."]]]],

  ["h2", "Comment faire un menu des niveaux (avec des niveaux à débloquer) ?", "menu-niveaux"],
  ["bloc", [["ol", [
   "Une scène par niveau : **Niveau1**, **Niveau2**, **Niveau3**. Crée une variable du jeu **niveau_max** qui vaut **1** au départ ([Créer une variable](guide:faire-variable)).",
   "Dans la scène du menu : **{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Liste qui défile}**, nommée **menu**. **{N:Réglages et style…}** → **{N:Les choix (un par ligne)}** : Niveau1, Niveau2, Niveau3 (les noms exacts des scènes).",
   "Blueprint du menu : **{N:Au démarrage}** → **{N:Charger les variables depuis un fichier}**.",
   "**{N:Quand un élément d'interface change}** (Objet **menu**) → **{N:Si une variable…}** (Variable **niveau_max**, Comparaison **est plus grand que**, Valeur `=menu.progression`) → Vrai : **{N:Aller à la scène (par son nom)}** (Nom de la scène `=menu.texte`). Faux : **{N:Afficher une fenêtre d'alerte}** (« Pas encore débloqué ! »).",
   "À la fin du niveau 1 : **{N:Si une variable…}** (**niveau_max** est plus petit que **2**) → Vrai : **{N:Modifier une variable}** (**niveau_max**, **2**) → **{N:Sauvegarder les variables dans un fichier}**. Pareil avec **3** à la fin du niveau 2."]]]],
  ["tip", "`=menu.progression` est le numéro de la ligne touchée (0 pour la première), `=menu.texte` son texte. Voir aussi [Garder le score après avoir fermé le jeu](guide:faire-sauvegarde)."],

  ["h2", "Comment faire des étoiles de fin de niveau (★★★) ?", "etoiles-fin-niveau"],
  ["bloc", [["ol", [
   "Dans la scène de fin : **{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Étoiles}**, nommées **etoiles**.",
   "**{N:Réglages et style…}** : **{N:Nombre d'étoiles}** **3**, **{N:Étoiles allumées au départ}** **0**, et décoche **{N:Le joueur peut toucher les étoiles (pour noter)}**.",
   "Blueprint : **{N:Au démarrage}** → **{N:Définir la progression}** (Objet **etoiles**, Nouvelle progression `=score / 10`).",
   "Ici, 10 points = 1 étoile, 30 points = 3 étoiles (jamais plus que le nombre d'étoiles). Change le 10 pour ton jeu."]]]],

  ["h2", "Comment faire une liste déroulante (difficulté, langue) ?", "liste-deroulante"],
  ["bloc", [["ul", [
   "**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Liste de choix}**. En jeu, le joueur la touche : la liste s'ouvre en grand, il choisit.",
   "**{N:Réglages et style…}** → **{N:Les choix (un par ligne)}** : Facile, Normal, Difficile. **{N:Choix au départ (0 = le 1er, -1 = aucun)}** : celui montré au début.",
   "Le plus simple : **{N:Variable qui reçoit la valeur (facultatif)}** → **{N:Nouvelle variable…}** (ex. **mode**). Elle reçoit le texte choisi. Pour réagir : **{N:Selon la valeur}** (Valeur à tester `=mode`, Cas 1 **Facile**, Cas 2 **Normal**, Cas 3 **Difficile**).",
   "Pour la langue du jeu : choix **fr**, **en**, **es**… et variable **langue** : les phrases écrites en plusieurs langues suivent ce choix ([Écrire un texte en plusieurs langues](guide:faire-langues)).",
   "Changer la liste pendant le jeu : **{N:Changer les choix d'une liste}** (choix séparés par des virgules)."]]]],

  ["h2", "Comment faire des onglets (Options / Son / Commandes) ?", "onglets"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Onglets}**. **{N:Réglages et style…}** → **{N:Les choix (un par ligne)}** : Options, Son, Commandes.",
   "Pose un **{N:Panneau}** par onglet (même catégorie), nommés **p_options**, **p_son**, **p_commandes**.",
   "Range tes boutons et textes dans leur panneau : dans la liste des objets du panneau de gauche, appui long sur l'objet, puis glisse-le sur le panneau (il devient son enfant).",
   "Dans **{N:Réglages et style…}** des onglets → **{N:Le panneau de chaque onglet (un nom d'objet par ligne, dans le même ordre)}** : p_options, p_son, p_commandes.",
   "En jeu, toucher un onglet montre son panneau et cache les autres. Aucun nœud à ajouter."]]]],

  ["h2", "Comment faire une case à cocher ou un choix unique ?", "case-a-cocher-choix-unique"],
  ["bloc", [["ul", [
   "**{N:Case à cocher}** : oui / non (ex. « Musique »). **{N:Choix unique}** : plusieurs choix, un seul allumé (Facile / Normal / Difficile). Les deux sont dans **{N:Ajouter}** → **{N:Éléments d'interface}**.",
   "Dans **{N:Réglages et style…}** : **{N:Variable qui reçoit la valeur (facultatif)}**. La case y met **1** (cochée) ou **0** ; le choix unique y met le texte du choix (écrits dans **{N:Les choix (un par ligne)}**).",
   "Pour réagir : **{N:Si une variable…}** (case : est égal à **1**), **{N:Selon la valeur}** (choix unique), ou l'événement **{N:Quand un élément d'interface change}**.",
   "La variable change quand le joueur touche l'élément : donne-lui au départ la même valeur que l'élément. Pareil avec un interrupteur : [Un interrupteur ON / OFF](guide:faire-interrupteur)."]]]],

  ["h2", "Comment faire une jauge ronde (recharge) ?", "jauge-ronde"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Jauge ronde}**, nommée **recharge**. **{N:Réglages et style…}** : **{N:Valeur mini}** **0**, **{N:Valeur maxi}** **100**.",
   "Blueprint : **{N:À chaque image}** → **{N:Ajouter à une variable}** (Variable **charge**, Valeur à ajouter **1**) → **{N:Définir la progression}** (Objet **recharge**, Nouvelle progression `=charge`).",
   "Au tir : **{N:Au clic sur un objet}** (ton bouton) → **{N:Si une variable…}** (**charge** est au moins **100**) → Vrai : tire, puis **{N:Modifier une variable}** (**charge**, **0**).",
   "La jauge ne dépasse jamais sa valeur maxi. Pour une recharge plus rapide, ajoute **2** au lieu de **1**."]]]],

  ["h2", "Comment griser un bouton (pas encore disponible) ?", "griser-bouton"],
  ["bloc", [["ul", [
   "Nœud **{N:Activer / désactiver un élément}** : Objet **acheter**, L'élément devient **{N:Désactiver (grisé)}**. **{N:Activer}** le rend utilisable, **{N:L'inverse de maintenant}** bascule.",
   "Exemple : **{N:Quand une variable change}** (**pieces**) → **{N:Si une variable…}** (**pieces** est plus petit que **10**) → Vrai : désactiver ; Faux : activer.",
   "Grisé dès le début : **{N:Réglages et style…}** → **{N:Désactivé (grisé, ne réagit pas)}**. Un **{N:Bouton avec texte}** peut aussi avoir une **{N:Image quand il est désactivé}**.",
   "Grisé, il ne réagit plus du tout : pas de son, pas de vibration, et **{N:Au clic sur un objet}** (comme les autres événements du toucher) ne part pas."]]]],

  ["h2", "Comment afficher une fenêtre de message (alerte) ? Et pour Oui / Non ?", "fenetre-alerte"],
  ["bloc", [["ul", [
   "Nœud **{N:Afficher une fenêtre d'alerte}** : un titre, un message et **un seul bouton** (OK au départ, tu peux changer son texte).",
   "Le jeu se met en pause pendant la fenêtre (réglage du nœud). La suite de la chaîne part quand le joueur touche le bouton.",
   "Pour **Oui / Non** : **{N:Poser un choix}** (deux réponses, une suite pour chacune), voir [Poser une question avec 2 réponses](guide:faire-question). Ou ta propre fenêtre avec deux **{N:Bouton avec texte}** dans un HUD, comme [le menu pause](guide:faire-pause)."]]]],

  ["h2", "Comment faire vibrer le téléphone ?", "vibrer"],
  ["bloc", [["ul", [
   "Nœud **{N:Vibration}** : la durée en millisecondes (**100** = un petit choc, **1000** = 1 seconde). Exemple : **{N:Quand un objet touche un tag}** (**heros**, **ennemi**) → **{N:Vibration}** (**200**).",
   "Pour un élément d'interface : **{N:Réglages et style…}** → **{N:Vibration quand on le touche}**.",
   "Dans **{N:Menu}** → **{N:Créer le jeu}**, la case **{N:Autoriser les vibrations du jeu}** doit rester cochée (elle l'est au départ). Un téléphone sans vibreur ne fait rien."]]]],

  ["h2", "Comment ralentir le temps (ralenti) ?", "ralenti"],
  ["bloc", [["ul", [
   "Nœud **{N:Vitesse du jeu (ralenti)}** : **0.5** = deux fois plus lent, **1** = normal, **2** = deux fois plus vite.",
   "Exemple : **{N:Vitesse du jeu (ralenti)}** (**0.3**) → **{N:Attendre}** (**1**) → **{N:Vitesse du jeu (ralenti)}** (**1**).",
   "Remets **1** ensuite : la vitesse reste jusqu'à ce que tu la changes. **{N:Changer de scène}** et **{N:Recommencer la scène}** la remettent aussi à **1**.",
   "Pour un choc très court (coup, explosion) : **{N:Arrêt sur image (impact)}**, par exemple **0.06** seconde. Le jeu reprend sa vitesse tout seul."]]]],

  ["h2", "Comment changer l'écran de démarrage du jeu ?", "ecran-demarrage"],
  ["bloc", [["ul", [
   "**{N:Ajouter}** → **{N:Outils}** → **{N:Écran de démarrage du jeu}**. Ou **{N:Menu}** → **{N:Créer le jeu}** → partie **{N:Écran de démarrage du jeu}** → **{N:Créer ou modifier…}**.",
   "Tu choisis : **{N:Image}** (fond, logo), **{N:Titre et texte}**, **{N:Entrée, sortie et filtre}**, **{N:Son et durée}** (musique), **{N:Fait avec Yop2D Next (au choix)}**. Tout s'enregistre seul.",
   "Il s'affiche au lancement du **jeu créé** (APK, Google Play, jeu web), avant la première scène, mais pas avec **{N:Jouer}** : pour le voir, bouton **▶ {N:Voir}**. **{N:Ne pas en avoir}** l'enlève.",
   "Ce n'est pas l'écran titre avec un bouton Jouer : pour lui, voir [Un écran titre](guide:faire-ecran-titre)."]]]],

  ["tip", "Pour passer d'un écran à l'autre : [Changer de scène](guide:faire-changer-scene), [Une transition entre deux scènes](guide:faire-transition), [Passer au niveau suivant](guide:faire-niveau-suivant), [Un écran de réglages](guide:faire-reglages), [Un curseur et sa valeur](guide:faire-curseur)."]
 ]
}

T["en"] = {
 "titre_page": "Questions about scenes, the HUD and game menus | Yop2D Next",
 "description": "HUD, Replay and Quit buttons, back button, level menu, lists, tabs, stars, gauges, slow motion, vibration: the answers for Yop2D Next, step by step.",
 "h1": "Questions about scenes, the HUD and game menus",
 "carte": ["Scenes, HUD and menus", "HUD, Replay, Quit, lists, tabs, stars…"],
 "blocs": [
  ["p", "The screens of your game (menus, levels, the end) and the interface elements: HUD, Replay and Quit buttons, lists, tabs, stars, gauges… The names in **bold** are the ones you see in Yop2D Next."],
  ["tip", "A word you don't understand? See [The words of Yop2D](guide:glossaire)."],

  ["h2", "What is a HUD?", "c-est-quoi-hud"],
  ["bloc", [["ul", [
   "A **HUD** is a **scene laid over the game**, like a window pane: score, lives, pause button, joystick… It has its own **{N:Blueprint}**.",
   "It does not move with the camera, it stays open when you change scenes, and it still works while the game is paused. It also works over a 3D scene.",
   "To make one: **{N:Nouvelle scène}** → **{N:Scène 2D}**, name it **HUD**. In the Blueprint of the game scene: **{N:Au démarrage}** → **{N:Ouvrir un HUD}** (Scene **HUD**). **{N:Fermer le HUD}** closes it.",
   "One HUD at a time: opening another one closes the first. Full example: [A pause menu](guide:faire-pause)."]]]],

  ["h2", "How do I make a “Replay” button?", "bouton-rejouer"],
  ["bloc", [["ul", [
   "Add a button (**{N:Ajouter}** → **{N:Interactifs}** → **{N:Bouton avec texte}**) named **replay**. Blueprint: **{N:Au clic sur un objet}** (Object **replay**) → **{N:Modifier une variable}** (Variable **score**, Value **0**) → **{N:Recommencer la scène}**.",
   "**{N:Recommencer la scène}** puts the objects back in place, but **not the game variables** (score, lives…): reset them yourself first, as above.",
   "In a pause menu, no need for **{N:Reprendre le jeu}** first: **{N:Recommencer la scène}** and **{N:Changer de scène}** lift the pause by themselves and put the game speed back to normal.",
   "To replay from the first level: **{N:Changer de scène}** (Scene **Level1**) instead of **{N:Recommencer la scène}**."]]]],

  ["h2", "How do I make a “Quit” button?", "bouton-quitter"],
  ["bloc", [["ul", [
   "**{N:Au clic sur un objet}** (Object **quit**) → **{N:Quitter le jeu}**. The created game (APK, Google Play) closes.",
   "When you try it with **{N:Jouer}**, it only stops the game, like the **■** button: Yop2D stays open.",
   "In a **web game**, a page cannot close itself: the game starts again from the beginning. No need for a Quit button there."]]]],

  ["h2", "How do I react to the phone's back button?", "bouton-retour-telephone"],
  ["bloc", [["ul", [
   "If you do nothing: the back button **stops the game** (the created game closes).",
   "To choose what happens: the **{N:Bouton retour pressé}** event, in the Blueprint of the scene or of the HUD. Example: **{N:Bouton retour pressé}** → **{N:Mettre le jeu en pause}**, then show your pause menu ([A pause menu](guide:faire-pause)).",
   "As soon as this event exists, the back button **no longer closes** the game: add a **{N:Quitter le jeu}** button to your menu.",
   "If a story window (history, saves…) is open, it closes first. In a web game, the **Esc** key on the keyboard does the same."]]]],

  ["h2", "How do I make a level menu (with levels to unlock)?", "menu-niveaux"],
  ["bloc", [["ol", [
   "One scene per level: **Level1**, **Level2**, **Level3**. Create a game variable **level_max** that is **1** at the start ([Create a variable](guide:faire-variable)).",
   "In the menu scene: **{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Liste qui défile}**, named **menu**. **{N:Réglages et style…}** → **{N:Les choix (un par ligne)}**: Level1, Level2, Level3 (the exact names of the scenes).",
   "Blueprint of the menu: **{N:Au démarrage}** → **{N:Charger les variables depuis un fichier}**.",
   "**{N:Quand un élément d'interface change}** (Object **menu**) → **{N:Si une variable…}** (Variable **level_max**, Comparison **is greater than**, Value `=menu.progression`) → True: **{N:Aller à la scène (par son nom)}** (Scene name `=menu.texte`). False: **{N:Afficher une fenêtre d'alerte}** (“Not unlocked yet!”).",
   "At the end of level 1: **{N:Si une variable…}** (**level_max** is less than **2**) → True: **{N:Modifier une variable}** (**level_max**, **2**) → **{N:Sauvegarder les variables dans un fichier}**. Same with **3** at the end of level 2."]]]],
  ["tip", "`=menu.progression` is the number of the line tapped (0 for the first), `=menu.texte` its text. See also [Keep the score after closing the game](guide:faire-sauvegarde)."],

  ["h2", "How do I make end-of-level stars (★★★)?", "etoiles-fin-niveau"],
  ["bloc", [["ol", [
   "In the end scene: **{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Étoiles}**, named **stars**.",
   "**{N:Réglages et style…}**: **{N:Nombre d'étoiles}** **3**, **{N:Étoiles allumées au départ}** **0**, and untick **{N:Le joueur peut toucher les étoiles (pour noter)}**.",
   "Blueprint: **{N:Au démarrage}** → **{N:Définir la progression}** (Object **stars**, New progress `=score / 10`).",
   "Here, 10 points = 1 star, 30 points = 3 stars (never more than the number of stars). Change the 10 for your game."]]]],

  ["h2", "How do I make a drop-down list (difficulty, language)?", "liste-deroulante"],
  ["bloc", [["ul", [
   "**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Liste de choix}**. In the game, the player taps it: the list opens big, they pick one.",
   "**{N:Réglages et style…}** → **{N:Les choix (un par ligne)}**: Easy, Normal, Hard. **{N:Choix au départ (0 = le 1er, -1 = aucun)}**: the one shown at the start.",
   "The simplest: **{N:Variable qui reçoit la valeur (facultatif)}** → **{N:Nouvelle variable…}** (e.g. **mode**). It receives the chosen text. To react: **{N:Selon la valeur}** (Value to test `=mode`, Case 1 **Easy**, Case 2 **Normal**, Case 3 **Hard**).",
   "For the game's language: choices **fr**, **en**, **es**… and the variable **langue**: sentences written in several languages follow this choice ([Write a text in several languages](guide:faire-langues)).",
   "To change the list during the game: **{N:Changer les choix d'une liste}** (choices separated by commas)."]]]],

  ["h2", "How do I make tabs (Options / Sound / Controls)?", "onglets"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Onglets}**. **{N:Réglages et style…}** → **{N:Les choix (un par ligne)}**: Options, Sound, Controls.",
   "Place one **{N:Panneau}** per tab (same category), named **p_options**, **p_sound**, **p_controls**.",
   "Put your buttons and texts in their panel: in the object list of the left panel, long-press the object, then drag it onto the panel (it becomes its child).",
   "In the tabs' **{N:Réglages et style…}** → **{N:Le panneau de chaque onglet (un nom d'objet par ligne, dans le même ordre)}**: p_options, p_sound, p_controls.",
   "In the game, tapping a tab shows its panel and hides the others. No node to add."]]]],

  ["h2", "How do I make a checkbox or a single choice?", "case-a-cocher-choix-unique"],
  ["bloc", [["ul", [
   "**{N:Case à cocher}**: yes / no (e.g. “Music”). **{N:Choix unique}**: several choices, only one lit (Easy / Normal / Hard). Both are in **{N:Ajouter}** → **{N:Éléments d'interface}**.",
   "In **{N:Réglages et style…}**: **{N:Variable qui reçoit la valeur (facultatif)}**. The checkbox puts **1** (ticked) or **0** in it; the single choice puts the text of the choice (written in **{N:Les choix (un par ligne)}**).",
   "To react: **{N:Si une variable…}** (checkbox: equals **1**), **{N:Selon la valeur}** (single choice), or the **{N:Quand un élément d'interface change}** event.",
   "The variable changes when the player taps the element: give it the same starting value as the element. Same with a switch: [An ON / OFF switch](guide:faire-interrupteur)."]]]],

  ["h2", "How do I make a round gauge (cooldown)?", "jauge-ronde"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Jauge ronde}**, named **cooldown**. **{N:Réglages et style…}**: **{N:Valeur mini}** **0**, **{N:Valeur maxi}** **100**.",
   "Blueprint: **{N:À chaque image}** → **{N:Ajouter à une variable}** (Variable **charge**, Value to add **1**) → **{N:Définir la progression}** (Object **cooldown**, New progress `=charge`).",
   "When shooting: **{N:Au clic sur un objet}** (your button) → **{N:Si une variable…}** (**charge** is at least **100**) → True: shoot, then **{N:Modifier une variable}** (**charge**, **0**).",
   "The gauge never goes above its maximum value. For a faster cooldown, add **2** instead of **1**."]]]],

  ["h2", "How do I grey out a button (not available yet)?", "griser-bouton"],
  ["bloc", [["ul", [
   "The **{N:Activer / désactiver un élément}** node: Object **buy**, The element becomes **{N:Désactiver (grisé)}**. **{N:Activer}** makes it usable again, **{N:L'inverse de maintenant}** switches it.",
   "Example: **{N:Quand une variable change}** (**coins**) → **{N:Si une variable…}** (**coins** is less than **10**) → True: disable; False: enable.",
   "Greyed from the start: **{N:Réglages et style…}** → **{N:Désactivé (grisé, ne réagit pas)}**. A **{N:Bouton avec texte}** can also have an **{N:Image quand il est désactivé}**.",
   "When greyed, it does not react at all: no sound, no vibration, and **{N:Au clic sur un objet}** (like the other touch events) does not start."]]]],

  ["h2", "How do I show a message window (alert)? And for Yes / No?", "fenetre-alerte"],
  ["bloc", [["ul", [
   "The **{N:Afficher une fenêtre d'alerte}** node: a title, a message and **only one button** (OK at the start, you can change its text).",
   "The game pauses while the window is shown (a setting of the node). The rest of the chain starts when the player taps the button.",
   "For **Yes / No**: **{N:Poser un choix}** (two answers, one path for each), see [Ask a question with 2 answers](guide:faire-question). Or your own window with two **{N:Bouton avec texte}** in a HUD, like [the pause menu](guide:faire-pause)."]]]],

  ["h2", "How do I make the phone vibrate?", "vibrer"],
  ["bloc", [["ul", [
   "The **{N:Vibration}** node: the duration in milliseconds (**100** = a small bump, **1000** = 1 second). Example: **{N:Quand un objet touche un tag}** (**hero**, **enemy**) → **{N:Vibration}** (**200**).",
   "For an interface element: **{N:Réglages et style…}** → **{N:Vibration quand on le touche}**.",
   "In **{N:Menu}** → **{N:Créer le jeu}**, the **{N:Autoriser les vibrations du jeu}** box must stay ticked (it is at the start). A phone without a vibrator does nothing."]]]],

  ["h2", "How do I slow down time (slow motion)?", "ralenti"],
  ["bloc", [["ul", [
   "The **{N:Vitesse du jeu (ralenti)}** node: **0.5** = twice as slow, **1** = normal, **2** = twice as fast.",
   "Example: **{N:Vitesse du jeu (ralenti)}** (**0.3**) → **{N:Attendre}** (**1**) → **{N:Vitesse du jeu (ralenti)}** (**1**).",
   "Set it back to **1** afterwards: the speed stays until you change it. **{N:Changer de scène}** and **{N:Recommencer la scène}** also put it back to **1**.",
   "For a very short hit (a blow, an explosion): **{N:Arrêt sur image (impact)}**, for example **0.06** second. The game gets its speed back by itself."]]]],

  ["h2", "How do I change the game's start screen?", "ecran-demarrage"],
  ["bloc", [["ul", [
   "**{N:Ajouter}** → **{N:Outils}** → **{N:Écran de démarrage du jeu}**. Or **{N:Menu}** → **{N:Créer le jeu}** → the **{N:Écran de démarrage du jeu}** part → **{N:Créer ou modifier…}**.",
   "You choose: **{N:Image}** (background, logo), **{N:Titre et texte}**, **{N:Entrée, sortie et filtre}**, **{N:Son et durée}** (music), **{N:Fait avec Yop2D Next (au choix)}**. Everything saves by itself.",
   "It shows when the **created game** starts (APK, Google Play, web game), before the first scene, but not with **{N:Jouer}**: to see it, the **▶ {N:Voir}** button. **{N:Ne pas en avoir}** removes it.",
   "It is not the title screen with a Play button: for that one, see [A title screen](guide:faire-ecran-titre)."]]]],

  ["tip", "To go from one screen to another: [Change scenes](guide:faire-changer-scene), [A transition between two scenes](guide:faire-transition), [Go to the next level](guide:faire-niveau-suivant), [A settings screen](guide:faire-reglages), [A slider and its value](guide:faire-curseur)."]
 ]
}
