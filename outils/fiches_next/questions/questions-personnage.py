# Questions « personnage et commandes » pour Yop2D Next (fiches P-1 à P-12 de PROPOSITION_FICHES.md). Voir CONSIGNES.md.
T = {}
T["fr"] = {
 "titre_page": "Questions sur le personnage et les commandes | Yop2D Next",
 "description": "Joystick, bouton d'action, courir, double saut, deux joueurs, manette, personnage en morceaux, portrait qui parle, checkpoint et trampoline dans Yop2D Next.",
 "h1": "Questions sur le personnage et les commandes",
 "carte": ["Questions sur le personnage", "Joystick, boutons, double saut, manette, checkpoint…"],
 "blocs": [
  ["p", "Ton héros, ses commandes à l'écran et ses mouvements : voici les questions les plus posées. Les réglages du héros sont dans **{N:⚙ Comportement de l'objet}** (voir [Questions sur le Comportement](guide:questions-comportement))."],
  ["tip", "Un mot que tu ne comprends pas ? Voir [Les mots de Yop2D](guide:glossaire)."],
  ["h2", "Comment ajouter un joystick ?", "ajouter-joystick"],
  ["bloc", [["ul", [
    "Bouton **{N:Ajouter}** (+) → **{N:Interactifs}** → **{N:Joystick}**, puis **{N:Ajouter}**. Place-le en bas à gauche de l'écran.",
    "Ton héros doit être un **{N:Personnage de plateforme}** ou un **{N:Personnage vu de dessus}**, avec **{N:Commandes}** sur **{N:Joystick}** : il le suit tout seul, sans nœud.",
    "En 3D, le **{N:Personnage à la 3e personne}** a déjà son joystick à l'écran. Pour un autre objet 3D : nœud **{N:Déplacer au joystick (3D)}**.",
    "Pour tes propres nœuds : **{N:Si joystick}**, ou les formules `=joystick.x` et `=joystick.y` (de -1 à 1)."]]]],
  ["h2", "Comment ajouter un bouton d'action (tir, saut) ?", "bouton-action"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Interactifs}** → **{N:Bouton d'action}** : un bouton rond, comme sur une manette. Nomme-le, par exemple **tir**.",
    "Dans le **{N:Blueprint}** : **{N:Au clic sur un objet}** (Objet **tir**) → ce que tu veux : **{N:Tirer un objet}**, **{N:Jouer un son}**…",
    "Pour tirer tant que le doigt reste dessus : **{N:Doigt maintenu sur un objet}** → **{N:Pas plus d'une fois toutes les…}** (0.3 seconde) → **{N:Tirer un objet}**.",
    "Pour sauter, pas besoin de nœud : [Sauter avec un bouton](guide:faire-sauter-bouton). Pour tirer : [Tirer un projectile](guide:faire-tirer)."]]]],
  ["h2", "Comment faire courir le héros quand on garde le doigt sur un bouton ?", "courir"],
  ["bloc", [["ol", [
    "Pose un **{N:Bouton d'action}** et nomme-le **courir**.",
    "**{N:Doigt maintenu sur un objet}** (courir) → **{N:Changer le comportement}** (ton héros, **{N:Vitesse}** : **{N:Rapide}**).",
    "**{N:Fin de clic}** → **{N:Changer le comportement}** (ton héros, **{N:Vitesse}** : **{N:Normale}**) : quand le doigt se lève, il remarche.",
    "Pour une vitesse plus fine (boue, bonus) : **{N:La vitesse suit une variable (en %)}**, dans **{N:⚙ Comportement de l'objet}**."]]]],
  ["h2", "Comment faire un double saut ?", "double-saut"],
  ["bloc", [["ol", [
    "Le héros (**heros**) : **{N:Personnage de plateforme}**, avec un bouton **saut** dans **{N:Bouton pour sauter}** (voir [Sauter avec un bouton](guide:faire-sauter-bouton)). Ce réglage fait le premier saut.",
    "Crée une variable **sauts** : **{N:Nombre entier}**, valeur de départ 0.",
    "**{N:Au clic sur un objet}** (saut) → **{N:Si au sol}** (heros) → sortie Faux → **{N:Si une variable…}** (sauts égal à 0) → sortie Vrai → **{N:Impulsion (saut)}** (heros, -15) → **{N:Modifier une variable}** (sauts = 1).",
    "**{N:À chaque image}** → **{N:Si au sol}** (heros) → sortie Vrai → **{N:Modifier une variable}** (sauts = 0) : de retour au sol, il peut de nouveau sauter deux fois."]]]],
  ["h2", "Comment jouer à deux sur la même tablette ?", "deux-joueurs"],
  ["bloc", [["ul", [
    "Héros 1 : **{N:Commandes}** sur **{N:Joystick}**, avec un **{N:Joystick}** à gauche de l'écran.",
    "Héros 2 : **{N:Commandes}** sur **{N:Boutons}**, avec ses boutons à droite : **{N:Bouton gauche}**, **{N:Bouton droite}**, **{N:Bouton pour sauter}**…",
    "Chaque joueur pose ses doigts de son côté : plusieurs doigts à la fois, ça marche.",
    "Yop2D Next ne sait pas encore relier un deuxième joystick à un deuxième héros : les héros réglés sur **{N:Joystick}** suivent tous le premier."]]]],
  ["h2", "Comment jouer avec une manette ?", "manette"],
  ["bloc", [["ul", [
    "Branche la manette (câble USB ou Bluetooth) : rien à régler, elle marche tout de suite, en 2D comme en 3D.",
    "Le stick gauche ou la croix font comme le joystick de l'écran : le héros réglé sur **{N:Joystick}** les suit.",
    "Bouton A = sauter, B = action, X = courir : ils font comme un doigt posé sur les boutons de ton jeu dont le nom commence par **saut** (ou jump), **action**, **courir** (ou run). B lance aussi l'événement **{N:Au bouton Action}**.",
    "En 3D, le stick droit tourne la caméra."]]]],
  ["h2", "Comment faire un personnage en morceaux qui marche ?", "personnage-morceaux"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Outils}** → **{N:Atelier personnage}**.",
    "**{N:Nouveau : découper mon image (une seule image)}** (un personnage vu de côté), ou **{N:Nouveau : j'ai déjà les morceaux (une image par morceau)}**.",
    "Découpe les morceaux au doigt (tête, corps, bras, jambes), puis place les ronds sur les articulations : **{N:Poser pour moi}** le fait pour toi.",
    "**{N:3 Animer}** : coche les **{N:Mouvements prêts}** que tu veux (marcher, sauter, attaquer…).",
    "**{N:4 Dans le jeu}** : **{N:Poser dans la scène}** (il est animé en direct), ou **{N:Créer les animations}** : des animations que le **{N:Personnage de plateforme}** reconnaît tout seul."]]]],
  ["h2", "Comment faire un portrait qui parle et cligne des yeux ?", "portrait"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Outils}** → **{N:Portrait animé}** → **{N:Nouveau portrait (une image d'un personnage vu de face)}**.",
    "**{N:1 Visage}** : entoure la tête, les yeux et la bouche (ou **{N:Trouver pour moi}**). **{N:2 Expressions}** : ajoute content, triste… avec **{N:Nouvelle expression}**.",
    "**{N:4 Dans le jeu}** → **{N:Poser dans la scène}** : il cligne des yeux, penche la tête et respire tout seul.",
    "Nœuds : **{N:Faire parler (portrait)}** (la bouche bouge pendant la durée choisie), **{N:Changer l'expression (portrait)}**, **{N:Pencher la tête (portrait)}**. Avec **{N:Dire une phrase}**, la bouche bouge déjà toute seule."]]]],
  ["h2", "Comment faire regarder ou viser un personnage ?", "regarder-viser"],
  ["bloc", [["ul", [
    "Pour un personnage de l'**{N:Atelier personnage}** posé dans la scène (pas une image simple).",
    "**{N:Regarder vers (personnage)}** : il tourne la tête vers le doigt ou vers un objet (**{N:Objet B}**), sans s'arrêter de marcher.",
    "**{N:Viser avec le bras (personnage)}** : il pointe son bras de devant vers le doigt ou vers l'objet, pour tirer ou montrer. Mets « En marche » sur non pour arrêter.",
    "Pour une image simple, c'est tout l'objet qui tourne : **{N:Orienter vers}** (une tourelle qui vise le joueur)."]]]],
  ["h2", "Comment savoir si le héros est au sol ou en mouvement ?", "au-sol-en-mouvement"],
  ["bloc", [["ul", [
    "**{N:Si au sol}** : sortie Vrai si l'objet est posé sur un sol (**{N:Sol / mur}**, plateforme), Faux s'il est en l'air. Marche aussi en 3D.",
    "**{N:Si en mouvement}** : Vrai si l'objet a bougé depuis l'image d'avant.",
    "Mets-les après **{N:À chaque image}** ou après un clic : sauter seulement au sol, un bruit de pas seulement quand il marche…"]]]],
  ["h2", "Comment faire réapparaître le héros au dernier drapeau (checkpoint) ?", "checkpoint"],
  ["bloc", [["ol", [
    "Ton héros s'appelle **heros**. Crée 2 variables **posx** et **posy** (**{N:Nombre à virgule}**).",
    "**{N:Au démarrage}** → **{N:Modifier une variable}** (posx, `=heros.x`) → **{N:Modifier une variable}** (posy, `=heros.y`).",
    "Un drapeau avec le tag **drapeau** : **{N:Quand un objet touche un tag}** (heros, drapeau) → les deux mêmes **{N:Modifier une variable}**.",
    "Une **{N:Zone}** tout en bas du niveau, avec le tag **vide** : **{N:Quand un objet touche un tag}** (heros, vide) → **{N:Déplacer un objet}** (heros, X `=posx`, Y `=posy`).",
    "En 3D, c'est tout prêt : pose un **{N:Point de passage}** (**{N:Ajouter}** → **{N:Formes 3D}**) et choisis **{N:Vide autour des sols}** dans **{N:Réglages de la scène 3D}**. Le héros qui tombe y revient tout seul, et **{N:Quand le héros tombe}** se lance."]]]],
  ["h2", "Comment faire un trampoline qui fait sauter très haut ?", "trampoline"],
  ["bloc", [["ul", [
    "Pose le trampoline, donne-lui le tag **trampoline** et le comportement **{N:Sol / mur}** : le héros se pose dessus.",
    "**{N:Quand un objet touche un tag}** (heros, trampoline) → **{N:Impulsion (saut)}** (heros, -28).",
    "Un nombre négatif fait monter : plus il est grand, plus le saut est haut (un saut **{N:Moyen}** vaut environ -18).",
    "Pour ne rebondir que quand il tombe dessus : réglage **{N:Côté touché}** du même nœud, sur le bas."]]]],
  ["tip", "Déjà expliqué pas à pas : [Sauter avec un bouton](guide:faire-sauter-bouton), [Changer la hauteur de saut](guide:faire-hauteur-saut), [L'animation selon le mouvement](guide:faire-animations), [Une caméra qui suit le héros](guide:faire-camera), [Un jeu vu de dessus](guide:faire-vue-dessus), [Un objet qui tombe](guide:faire-chute)."]
 ]
}
T["en"] = {
 "titre_page": "Questions about the character and controls | Yop2D Next",
 "description": "Joystick, action button, running, double jump, two players, gamepad, character in pieces, talking portrait, checkpoint, trampoline: answers for Yop2D Next.",
 "h1": "Questions about the character and controls",
 "carte": ["Questions about the character", "Joystick, buttons, double jump, gamepad, checkpoint…"],
 "blocs": [
  ["p", "Your hero, its on-screen controls and its moves: here are the most asked questions. The hero's settings are in **{N:⚙ Comportement de l'objet}** (see [Questions about Behaviour](guide:questions-comportement))."],
  ["tip", "A word you don't understand? See [Yop2D words](guide:glossaire)."],
  ["h2", "How do I add a joystick?", "ajouter-joystick"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** button (+) → **{N:Interactifs}** → **{N:Joystick}**, then **{N:Ajouter}**. Place it at the bottom left of the screen.",
    "Your hero must be a **{N:Personnage de plateforme}** or a **{N:Personnage vu de dessus}**, with **{N:Commandes}** set to **{N:Joystick}**: it follows it by itself, no node needed.",
    "In 3D, the **{N:Personnage à la 3e personne}** already has its joystick on screen. For another 3D object: the **{N:Déplacer au joystick (3D)}** node.",
    "For your own nodes: **{N:Si joystick}**, or the formulas `=joystick.x` and `=joystick.y` (from -1 to 1)."]]]],
  ["h2", "How do I add an action button (shoot, jump)?", "bouton-action"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Interactifs}** → **{N:Bouton d'action}**: a round button, like on a gamepad. Name it, for example **shoot**.",
    "In the **{N:Blueprint}**: **{N:Au clic sur un objet}** (Object **shoot**) → whatever you want: **{N:Tirer un objet}**, **{N:Jouer un son}**…",
    "To keep shooting while the finger stays on it: **{N:Doigt maintenu sur un objet}** → **{N:Pas plus d'une fois toutes les…}** (0.3 second) → **{N:Tirer un objet}**.",
    "To jump, no node needed: [Jumping with a button](guide:faire-sauter-bouton). To shoot: [Shooting a projectile](guide:faire-tirer)."]]]],
  ["h2", "How do I make the hero run while a button is held?", "courir"],
  ["bloc", [["ol", [
    "Place a **{N:Bouton d'action}** and name it **run**.",
    "**{N:Doigt maintenu sur un objet}** (run) → **{N:Changer le comportement}** (your hero, **{N:Vitesse}**: **{N:Rapide}**).",
    "**{N:Fin de clic}** → **{N:Changer le comportement}** (your hero, **{N:Vitesse}**: **{N:Normale}**): when the finger lifts, it walks again.",
    "For finer speeds (mud, bonus): **{N:La vitesse suit une variable (en %)}**, in **{N:⚙ Comportement de l'objet}**."]]]],
  ["h2", "How do I make a double jump?", "double-saut"],
  ["bloc", [["ol", [
    "The hero (**hero**): **{N:Personnage de plateforme}**, with a **jump** button in **{N:Bouton pour sauter}** (see [Jumping with a button](guide:faire-sauter-bouton)). This setting does the first jump.",
    "Create a **jumps** variable: **{N:Nombre entier}**, starting value 0.",
    "**{N:Au clic sur un objet}** (jump) → **{N:Si au sol}** (hero) → False output → **{N:Si une variable…}** (jumps equals 0) → True output → **{N:Impulsion (saut)}** (hero, -15) → **{N:Modifier une variable}** (jumps = 1).",
    "**{N:À chaque image}** → **{N:Si au sol}** (hero) → True output → **{N:Modifier une variable}** (jumps = 0): back on the ground, it can jump twice again."]]]],
  ["h2", "How do two players play on the same tablet?", "deux-joueurs"],
  ["bloc", [["ul", [
    "Hero 1: **{N:Commandes}** set to **{N:Joystick}**, with a **{N:Joystick}** on the left of the screen.",
    "Hero 2: **{N:Commandes}** set to **{N:Boutons}**, with its buttons on the right: **{N:Bouton gauche}**, **{N:Bouton droite}**, **{N:Bouton pour sauter}**…",
    "Each player puts their fingers on their own side: several fingers at once work.",
    "Yop2D Next cannot yet link a second joystick to a second hero: heroes set to **{N:Joystick}** all follow the first one."]]]],
  ["h2", "How do I play with a gamepad?", "manette"],
  ["bloc", [["ul", [
    "Connect the gamepad (USB cable or Bluetooth): nothing to set, it works right away, in 2D and in 3D.",
    "The left stick or the D-pad act like the on-screen joystick: the hero set to **{N:Joystick}** follows them.",
    "Button A = jump, B = action, X = run: they act like a finger on your game's buttons whose name starts with **jump** (or saut), **action**, **run** (or courir). B also starts the **{N:Au bouton Action}** event.",
    "In 3D, the right stick turns the camera."]]]],
  ["h2", "How do I make a character in pieces that walks?", "personnage-morceaux"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Outils}** → **{N:Atelier personnage}**.",
    "**{N:Nouveau : découper mon image (une seule image)}** (a character seen from the side), or **{N:Nouveau : j'ai déjà les morceaux (une image par morceau)}**.",
    "Cut out the pieces with your finger (head, body, arms, legs), then place the circles on the joints: **{N:Poser pour moi}** does it for you.",
    "**{N:3 Animer}**: tick the **{N:Mouvements prêts}** you want (walk, jump, attack…).",
    "**{N:4 Dans le jeu}**: **{N:Poser dans la scène}** (it is animated live), or **{N:Créer les animations}**: animations that the **{N:Personnage de plateforme}** recognises by itself."]]]],
  ["h2", "How do I make a portrait that talks and blinks?", "portrait"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Outils}** → **{N:Portrait animé}** → **{N:Nouveau portrait (une image d'un personnage vu de face)}**.",
    "**{N:1 Visage}**: draw around the head, the eyes and the mouth (or **{N:Trouver pour moi}**). **{N:2 Expressions}**: add happy, sad… with **{N:Nouvelle expression}**.",
    "**{N:4 Dans le jeu}** → **{N:Poser dans la scène}**: it blinks, tilts its head and breathes by itself.",
    "Nodes: **{N:Faire parler (portrait)}** (the mouth moves for the chosen time), **{N:Changer l'expression (portrait)}**, **{N:Pencher la tête (portrait)}**. With **{N:Dire une phrase}**, the mouth already moves by itself."]]]],
  ["h2", "How do I make a character look or aim at something?", "regarder-viser"],
  ["bloc", [["ul", [
    "For a character from the **{N:Atelier personnage}** placed in the scene (not a simple image).",
    "**{N:Regarder vers (personnage)}**: it turns its head toward the finger or toward an object (**{N:Objet B}**), without stopping walking.",
    "**{N:Viser avec le bras (personnage)}**: it points its front arm toward the finger or the object, to shoot or to show. Set « On » to no to stop.",
    "For a simple image, the whole object turns: **{N:Orienter vers}** (a turret aiming at the player)."]]]],
  ["h2", "How do I know if the hero is on the ground or moving?", "au-sol-en-mouvement"],
  ["bloc", [["ul", [
    "**{N:Si au sol}**: True output if the object stands on a ground (**{N:Sol / mur}**, platform), False if it is in the air. Also works in 3D.",
    "**{N:Si en mouvement}**: True if the object has moved since the previous frame.",
    "Put them after **{N:À chaque image}** or after a tap: jump only on the ground, footstep sounds only when it walks…"]]]],
  ["h2", "How do I make the hero come back at the last flag (checkpoint)?", "checkpoint"],
  ["bloc", [["ol", [
    "Your hero is named **heros**. Create 2 variables **posx** and **posy** (**{N:Nombre à virgule}**).",
    "**{N:Au démarrage}** → **{N:Modifier une variable}** (posx, `=heros.x`) → **{N:Modifier une variable}** (posy, `=heros.y`).",
    "A flag with the tag **flag**: **{N:Quand un objet touche un tag}** (heros, flag) → the same two **{N:Modifier une variable}**.",
    "A **{N:Zone}** at the very bottom of the level, with the tag **void**: **{N:Quand un objet touche un tag}** (heros, void) → **{N:Déplacer un objet}** (heros, X `=posx`, Y `=posy`).",
    "In 3D, it is ready-made: place a **{N:Point de passage}** (**{N:Ajouter}** → **{N:Formes 3D}**) and choose **{N:Vide autour des sols}** in **{N:Réglages de la scène 3D}**. A hero who falls comes back there by itself, and **{N:Quand le héros tombe}** starts."]]]],
  ["h2", "How do I make a trampoline that sends the hero very high?", "trampoline"],
  ["bloc", [["ul", [
    "Place the trampoline, give it the tag **trampoline** and the **{N:Sol / mur}** behaviour: the hero lands on it.",
    "**{N:Quand un objet touche un tag}** (hero, trampoline) → **{N:Impulsion (saut)}** (hero, -28).",
    "A negative number goes up: the bigger it is, the higher the jump (a **{N:Moyen}** jump is about -18).",
    "To bounce only when it falls onto it: the **{N:Côté touché}** setting of the same node, set to the bottom."]]]],
  ["tip", "Already explained step by step: [Jumping with a button](guide:faire-sauter-bouton), [Change the jump height](guide:faire-hauteur-saut), [Animation that follows the movement](guide:faire-animations), [A camera that follows the hero](guide:faire-camera), [A top-down game](guide:faire-vue-dessus), [An object that falls](guide:faire-chute)."]
 ]
}
