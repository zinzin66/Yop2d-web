# Questions « Comportement de l'objet (⚙) » pour Yop2D Next (fiches C-3 à C-15 de PROPOSITION_FICHES.md, sauf C-12). Voir CONSIGNES.md.
T = {}
T["fr"] = {
 "titre_page": "Questions sur le Comportement de l'objet (⚙) | Yop2D Next",
 "description": "Échelle, plateforme traversable, ascenseur, objet à ramasser, boutons, zone de contact, animations, téléphone penché : la fenêtre ⚙ de Yop2D Next expliquée.",
 "h1": "Questions sur le Comportement de l'objet (⚙)",
 "carte": ["Questions sur le Comportement (⚙)", "Échelle, ascenseur, boutons, zone de contact…"],
 "blocs": [
  ["p", "La fenêtre **{N:⚙ Comportement de l'objet}** s'ouvre depuis l'Inspecteur : touche un objet, puis ce bouton. Voici les questions les plus posées sur ses réglages. Pour choisir le bon comportement, voir [Quel comportement choisir ?](guide:faire-choisir-comportement)."],
  ["tip", "Un mot que tu ne comprends pas ? Voir [Les mots de Yop2D](guide:glossaire)."],
  ["h2", "Comment faire une échelle ?", "echelle"],
  ["bloc", [["ol", [
    "Pose l'échelle (une image ou un **{N:Carré}**). Touche-la, puis **{N:⚙ Comportement de l'objet}** : garde **{N:Décor}** et coche **{N:Une échelle}**, dans la partie **{N:③ IL EST AUSSI… (plusieurs choix)}**.",
    "Ton héros doit être un **{N:Personnage de plateforme}**, avec **{N:Peut grimper aux échelles}** sur **{N:oui}** (c'est déjà le cas au départ).",
    "En jeu : mets le héros devant l'échelle et pousse le joystick vers le haut ou vers le bas. Avec des boutons : **{N:Bouton haut}** et **{N:Bouton bas}**.",
    "Pour lâcher l'échelle : saute, ou pousse le joystick sur le côté. L'animation **{N:Sur l'échelle}** se joue toute seule si ton personnage en a une (un nom avec « grimpe » ou « climb »)."]]]],
  ["tip", "Un héros piloté par les nœuds (**{N:Commandes}** sur **{N:Aucune}**) : mets **{N:Peut grimper aux échelles}** sur **{N:oui}**. Quand tes nœuds le font monter sur l'échelle, il s'y accroche et ne retombe pas."],
  ["h2", "Comment faire une plateforme qu'on traverse par dessous ?", "traversable-par-dessous"],
  ["bloc", [["ul", [
    "Touche la plateforme → **{N:⚙ Comportement de l'objet}** → **{N:Sol / mur}**, puis coche **{N:Traversable par dessous}**.",
    "Le héros saute à travers depuis le dessous et retombe dessus, comme dans beaucoup de jeux de plateforme.",
    "Cette case existe pour **{N:Sol / mur}** et pour **{N:Ascenseur (va et vient)}**."]]]],
  ["h2", "Comment faire un ascenseur ?", "ascenseur"],
  ["bloc", [["ul", [
    "Choisis **{N:Ascenseur (va et vient)}** : la plateforme bouge toute seule et emporte ce qui est posé dessus. Elle part de sa place dans la scène.",
    "**{N:Il part vers}** : **{N:Le haut}**, **{N:Le bas}**, **{N:La droite}** ou **{N:La gauche}**. **{N:Distance}** : de **{N:Courte}** à **{N:Très longue}**. Règle aussi **{N:Vitesse}** et **{N:Pause à chaque bout}**.",
    "**{N:Il part}** : **{N:Tout de suite}**, ou **{N:Quand on monte dessus}**.",
    "**{N:Si quelqu'un est écrasé}** : **{N:Le repousse}**, **{N:Recommence la scène}** ou **{N:Retire une vie}** (il faut une variable « vies »).",
    "Pas à pas : [Une plateforme qui bouge](guide:faire-plateforme-mobile)."]]]],
  ["h2", "Comment rendre un objet ramassable ?", "ramassable"],
  ["bloc", [["ul", [
    "Donne un tag à l'objet (par exemple **piece**), puis : **{N:Quand un objet touche un tag}** (ton héros, tag **piece**) → **{N:Détruire un objet}** (**{N:L'objet impliqué (l'objet touché)}**) → **{N:Ajouter à une variable}** (le score, +1).",
    "Pour un inventaire : **{N:Ajouter à l'inventaire}** (une variable de type **{N:Liste d'inventaire}**), puis détruis l'objet ou cache-le avec **{N:Visibilité}** : **{N:Si dans l'inventaire}** le retrouve dans les deux cas.",
    "Exemples complets : [Afficher un score](guide:faire-score), [Une porte et une clé](guide:faire-cle-porte)."]]]],
  ["h2", "Comment jouer en penchant le téléphone ?", "pencher-telephone"],
  ["bloc", [["ul", [
    "Une bille qui roule : **{N:⚙ Comportement de l'objet}** → **{N:Physique réaliste}**, **{N:Type d'objet}** sur **{N:Normal (tombe, est poussé)}**, puis coche **{N:Bille : roule quand on penche le téléphone}**. Elle roule sans tomber (vue de dessus) et rebondit sur les objets **{N:Sol / mur}**.",
    "Un personnage : **{N:⚙ Comportement de l'objet}** → **{N:Personnage vu de dessus}** ou **{N:Personnage de plateforme}**, puis **{N:Commandes}** sur **{N:Incliner}**. Pour qu'un personnage de plateforme saute, choisis un **{N:Bouton pour sauter}**.",
    "Pour tes propres nœuds : `inclinaison.x` et `inclinaison.y` vont de -1 à 1 (par exemple **{N:À chaque image}** → **{N:Pousser un objet}** avec Ajout X `=inclinaison.x * 6`). Le « zéro », c'est la façon dont le joueur tient le téléphone au lancement du jeu. **{N:Remettre l'inclinaison à zéro}** le refait (par exemple avec un bouton « Recentrer »).",
    "Il faut un vrai téléphone ou une tablette : essaie avec **{N:Jouer}**."]]]],
  ["h2", "Comment déplacer le héros avec des boutons au lieu du joystick ?", "commandes-boutons"],
  ["bloc", [["ol", [
    "Pose tes boutons : **{N:Ajouter}** → **{N:Interactifs}** → **{N:Bouton d'action}** (ou n'importe quelle image). Donne-leur des noms clairs : gauche, droite, saut…",
    "Touche le héros → **{N:⚙ Comportement de l'objet}** → **{N:Commandes}** : **{N:Boutons}**.",
    "Choisis l'objet de chaque ligne : **{N:Bouton gauche}**, **{N:Bouton droite}** ; pour un héros vu de dessus ou qui grimpe, aussi **{N:Bouton haut}** et **{N:Bouton bas}** ; pour un héros de plateforme, **{N:Bouton pour sauter}**.",
    "En jeu, le héros avance tant que le doigt reste sur le bouton. Plusieurs doigts à la fois, ça marche."]]]],
  ["h2", "À quoi sert la zone de contact (« {N:Où il se cogne} ») ?", "zone-contact"],
  ["bloc", [["ul", [
    "C'est la partie de l'objet qui se cogne aux murs et qui touche les autres objets (aussi pour **{N:Quand un objet touche un tag}**).",
    "**{N:Tout l'objet}** : toute l'image. **{N:Sur mesure}** : un rectangle que tu règles, plus petit que l'image.",
    "Où : partie **{N:④ ZONE DE CONTACT}**, ligne **{N:Où il se cogne}** → **{N:Sur mesure}**, puis **{N:Largeur de la zone}**, **{N:Hauteur de la zone}**, **{N:Décalage X de la zone}**, **{N:Décalage Y de la zone}**. Tu peux aussi tirer les poignées sur l'objet.",
    "Utile quand l'image a du vide autour, des cheveux ou une épée : le héros reste coincé, ou se fait toucher de trop loin."]]]],
  ["h2", "Comment choisir les animations jouées toutes seules ?", "animations-auto"],
  ["bloc", [["ul", [
    "Pour un **{N:Personnage de plateforme}** ou un **{N:Personnage vu de dessus}** : partie **{N:ANIMATIONS JOUÉES TOUTES SEULES}**, ligne **{N:Animations automatiques}** sur **{N:oui}**.",
    "Yop2D trouve chaque animation par son nom : « marche » (ou walk), « repos » (idle), « saut » (jump), « grimpe » (climb), « accroupi » (crouch). Plusieurs personnages ? Commence par le nom de l'objet : « heros_marche ».",
    "Pour en choisir une autre, touche la ligne (**{N:Immobile}**, **{N:Marche}**, **{N:En l'air}**, **{N:Sur l'échelle}**, **{N:Bas au sol}**) puis l'animation. **{N:Vitesse des animations}** règle leur vitesse.",
    "Sur **{N:non}**, c'est toi qui choisis avec le nœud **{N:Jouer l'animation}**. Pas à pas : [L'animation selon le mouvement](guide:faire-animations)."]]]],
  ["h2", "À quoi sert « {N:La vitesse suit une variable (en %)} » ?", "vitesse-variable"],
  ["bloc", [["ul", [
    "La vitesse de l'objet suit une variable, en pourcentage : 100 = la vitesse réglée, 50 = deux fois moins vite, 0 = il ne bouge plus, 200 = deux fois plus vite.",
    "Où : sous **{N:Vitesse}**, ligne **{N:La vitesse suit une variable (en %)}** → choisis ta variable. Crée-la avant (par exemple **energie**, valeur de départ 100).",
    "Ensuite, tes nœuds changent la variable : dans la boue, **{N:Modifier une variable}** energie = 50 ; avec un bonus, 150. Voir [Créer et utiliser une variable](guide:faire-variable)."]]]],
  ["h2", "À quoi sert « {N:Emporte ce qui est posé dessus} » ?", "emporte"],
  ["bloc", [["ul", [
    "Pour un **{N:Sol / mur}** que tu fais bouger toi-même : le héros posé dessus bouge avec lui, au lieu de rester sur place et de tomber.",
    "Où : **{N:Sol / mur}**, puis coche **{N:Emporte ce qui est posé dessus}**.",
    "Fais bouger ce sol avec **{N:Jouer le mouvement (étapes)}** (outil **{N:Créer un mouvement}**) ou **{N:Suivre le parcours}** (outil **{N:Créer un parcours}**).",
    "Plus simple : **{N:Ascenseur (va et vient)}** bouge tout seul et emporte déjà ce qui est dessus."]]]],
  ["h2", "Comment changer le comportement pendant le jeu ?", "changer-en-jeu"],
  ["bloc", [["ul", [
    "Nœud **{N:Changer le comportement}** (catégorie **{N:Mouvements & IA}**).",
    "Il change **{N:Comment il bouge}** (de **{N:Décor}** à **{N:Glissé avec le doigt}**, et aussi **{N:Ascenseur (va et vient)}** et **{N:Physique réaliste}**), la **{N:Vitesse}**, la **{N:Hauteur de saut}** et l'échelle. **{N:(ne pas changer)}** garde la valeur.",
    "Exemple : on tire un levier → la caisse passe en **{N:Tombe et rebondit}** et tombe.",
    "Il change aussi les **{N:Commandes}** du héros : **{N:Joystick}**, **{N:Boutons}** ou **{N:Aucune}** (ce sont alors les nœuds qui le pilotent). Pour une vitesse qui varie finement : **{N:La vitesse suit une variable (en %)}** (plus haut)."]]]],
  ["h2", "À quoi servent les directions (4, vue iso, gauche / droite) ?", "directions"],
  ["bloc", [["ul", [
    "C'est un réglage du **{N:Personnage vu de dessus}**, ligne **{N:Directions}**. Le héros va toujours dans tous les sens : ce choix dit quelles **animations** il utilise.",
    "**{N:4 (haut bas gauche droite)}** : une animation par direction, par exemple « marche_haut », « marche_bas », « marche_gauche », « marche_droite » (et « repos_haut »…).",
    "**{N:Vue iso}** : pour un décor en losanges. 4 directions en biais (« marche_ne », « marche_no », « marche_se », « marche_so ») et il monte ou descend moins vite, comme sur un losange.",
    "**{N:Gauche / droite}** : une seule animation, retournée quand il va à gauche. Pas à pas : [Un jeu vu de dessus](guide:faire-vue-dessus)."]]]],
  ["h2", "Comment faire un jeu à 2 joueurs avec 2 joysticks ?", "deux-joysticks"],
  ["bloc", [["ul", [
    "Pose **2 {N:Joystick}** (un à gauche, un à droite) et **2 héros**, par exemple 2 **{N:Personnage vu de dessus}**.",
    "Touche le 1er joystick → Inspecteur → **{N:Objet piloté}** : choisis le 1er héros. Fais pareil avec le 2e joystick et le 2e héros.",
    "En jeu, chaque joueur déplace son héros avec son joystick. Un héros qu'aucun joystick n'a choisi suit le premier joystick libre."]]]],
  ["tip", "Pour la vitesse et la hauteur de saut, voir [Changer la hauteur de saut](guide:faire-hauteur-saut) et [Où trouver… ?](guide:ou-trouver). Le personnage et ses commandes : [Questions sur le personnage](guide:questions-personnage)."]
 ]
}
T["en"] = {
 "titre_page": "Questions about the object's Behaviour (⚙) | Yop2D Next",
 "description": "Ladder, jump-through platform, elevator, pick-up objects, buttons, collision area, animations, tilting the phone: the ⚙ window of Yop2D Next explained.",
 "h1": "Questions about the object's Behaviour (⚙)",
 "carte": ["Questions about Behaviour (⚙)", "Ladder, elevator, buttons, collision area…"],
 "blocs": [
  ["p", "The **{N:⚙ Comportement de l'objet}** window opens from the Inspector: tap an object, then this button. Here are the most asked questions about its settings. To pick the right behaviour, see [Which behaviour to choose?](guide:faire-choisir-comportement)."],
  ["tip", "A word you don't understand? See [Yop2D words](guide:glossaire)."],
  ["h2", "How do I make a ladder?", "echelle"],
  ["bloc", [["ol", [
    "Place the ladder (an image or a **{N:Carré}**). Tap it, then **{N:⚙ Comportement de l'objet}**: keep **{N:Décor}** and tick **{N:Une échelle}**, in the **{N:③ IL EST AUSSI… (plusieurs choix)}** part.",
    "Your hero must be a **{N:Personnage de plateforme}**, with **{N:Peut grimper aux échelles}** set to **{N:oui}** (it already is at the start).",
    "In the game: put the hero in front of the ladder and push the joystick up or down. With buttons: **{N:Bouton haut}** and **{N:Bouton bas}**.",
    "To let go of the ladder: jump, or push the joystick sideways. The **{N:Sur l'échelle}** animation plays by itself if your character has one (a name with « climb » or « grimpe »)."]]]],
  ["tip", "A hero driven by nodes (**{N:Commandes}** set to **{N:Aucune}**): set **{N:Peut grimper aux échelles}** to **{N:oui}**. When your nodes move it up the ladder, it holds on and doesn't fall."],
  ["h2", "How do I make a platform you can jump through from below?", "traversable-par-dessous"],
  ["bloc", [["ul", [
    "Tap the platform → **{N:⚙ Comportement de l'objet}** → **{N:Sol / mur}**, then tick **{N:Traversable par dessous}**.",
    "The hero jumps through it from below and lands on top, like in many platform games.",
    "This box exists for **{N:Sol / mur}** and for **{N:Ascenseur (va et vient)}**."]]]],
  ["h2", "How do I make an elevator?", "ascenseur"],
  ["bloc", [["ul", [
    "Choose **{N:Ascenseur (va et vient)}**: the platform moves by itself and carries what stands on it. It starts from its place in the scene.",
    "**{N:Il part vers}**: **{N:Le haut}**, **{N:Le bas}**, **{N:La droite}** or **{N:La gauche}**. **{N:Distance}**: from **{N:Courte}** to **{N:Très longue}**. Also set **{N:Vitesse}** and **{N:Pause à chaque bout}**.",
    "**{N:Il part}**: **{N:Tout de suite}**, or **{N:Quand on monte dessus}**.",
    "**{N:Si quelqu'un est écrasé}**: **{N:Le repousse}**, **{N:Recommence la scène}** or **{N:Retire une vie}** (you need a « vies » variable).",
    "Step by step: [A moving platform](guide:faire-plateforme-mobile)."]]]],
  ["h2", "How do I make an object you can pick up?", "ramassable"],
  ["bloc", [["ul", [
    "Give the object a tag (for example **piece**), then: **{N:Quand un objet touche un tag}** (your hero, tag **piece**) → **{N:Détruire un objet}** (**{N:L'objet impliqué (l'objet touché)}**) → **{N:Ajouter à une variable}** (the score, +1).",
    "For an inventory: **{N:Ajouter à l'inventaire}** (a variable of type **{N:Liste d'inventaire}**), then destroy the object or hide it with **{N:Visibilité}**: **{N:Si dans l'inventaire}** finds it either way.",
    "Full examples: [Show a score](guide:faire-score), [A door and a key](guide:faire-cle-porte)."]]]],
  ["h2", "How do I play by tilting the phone?", "pencher-telephone"],
  ["bloc", [["ul", [
    "A rolling ball: **{N:⚙ Comportement de l'objet}** → **{N:Physique réaliste}**, **{N:Type d'objet}** set to **{N:Normal (tombe, est poussé)}**, then tick **{N:Bille : roule quand on penche le téléphone}**. It rolls without falling (top-down view) and bounces off **{N:Sol / mur}** objects.",
    "A character: **{N:⚙ Comportement de l'objet}** → **{N:Personnage vu de dessus}** or **{N:Personnage de plateforme}**, then **{N:Commandes}** set to **{N:Incliner}**. For a platform character to jump, choose a **{N:Bouton pour sauter}**.",
    "For your own nodes: `inclinaison.x` and `inclinaison.y` go from -1 to 1 (for example **{N:À chaque image}** → **{N:Pousser un objet}** with Add X `=inclinaison.x * 6`). The « zero » is the way the player holds the phone when the game starts. **{N:Remettre l'inclinaison à zéro}** sets it again (for example with a « Recenter » button).",
    "You need a real phone or tablet: try it with **{N:Jouer}**."]]]],
  ["h2", "How do I move the hero with buttons instead of the joystick?", "commandes-boutons"],
  ["bloc", [["ol", [
    "Place your buttons: **{N:Ajouter}** → **{N:Interactifs}** → **{N:Bouton d'action}** (or any image). Give them clear names: left, right, jump…",
    "Tap the hero → **{N:⚙ Comportement de l'objet}** → **{N:Commandes}**: **{N:Boutons}**.",
    "Choose the object for each line: **{N:Bouton gauche}**, **{N:Bouton droite}**; for a top-down hero or one that climbs, also **{N:Bouton haut}** and **{N:Bouton bas}**; for a platform hero, **{N:Bouton pour sauter}**.",
    "In the game, the hero moves as long as the finger stays on the button. Several fingers at once work."]]]],
  ["h2", "What is the collision area (« {N:Où il se cogne} ») for?", "zone-contact"],
  ["bloc", [["ul", [
    "It is the part of the object that bumps into walls and touches other objects (also for **{N:Quand un objet touche un tag}**).",
    "**{N:Tout l'objet}**: the whole image. **{N:Sur mesure}**: a rectangle you set, smaller than the image.",
    "Where: **{N:④ ZONE DE CONTACT}** part, **{N:Où il se cogne}** line → **{N:Sur mesure}**, then **{N:Largeur de la zone}**, **{N:Hauteur de la zone}**, **{N:Décalage X de la zone}**, **{N:Décalage Y de la zone}**. You can also drag the handles on the object.",
    "Useful when the image has empty space around it, hair or a sword: the hero gets stuck, or gets hit from too far away."]]]],
  ["h2", "How do I choose the animations that play by themselves?", "animations-auto"],
  ["bloc", [["ul", [
    "For a **{N:Personnage de plateforme}** or a **{N:Personnage vu de dessus}**: **{N:ANIMATIONS JOUÉES TOUTES SEULES}** part, **{N:Animations automatiques}** line set to **{N:oui}**.",
    "Yop2D finds each animation by its name: « walk » (or marche), « idle » (repos), « jump » (saut), « climb » (grimpe), « crouch » (accroupi). Several characters? Start with the object's name: « hero_walk ».",
    "To choose another one, tap the line (**{N:Immobile}**, **{N:Marche}**, **{N:En l'air}**, **{N:Sur l'échelle}**, **{N:Bas au sol}**), then the animation. **{N:Vitesse des animations}** sets their speed.",
    "On **{N:non}**, you choose yourself with the **{N:Jouer l'animation}** node. Step by step: [Animation that follows the movement](guide:faire-animations)."]]]],
  ["h2", "What is « {N:La vitesse suit une variable (en %)} » for?", "vitesse-variable"],
  ["bloc", [["ul", [
    "The object's speed follows a variable, as a percentage: 100 = the speed you set, 50 = half as fast, 0 = it stops moving, 200 = twice as fast.",
    "Where: under **{N:Vitesse}**, line **{N:La vitesse suit une variable (en %)}** → choose your variable. Create it first (for example **energy**, starting value 100).",
    "Then your nodes change the variable: in mud, **{N:Modifier une variable}** energy = 50; with a bonus, 150. See [Creating and using a variable](guide:faire-variable)."]]]],
  ["h2", "What is « {N:Emporte ce qui est posé dessus} » for?", "emporte"],
  ["bloc", [["ul", [
    "For a **{N:Sol / mur}** that you move yourself: the hero standing on it moves with it, instead of staying in place and falling off.",
    "Where: **{N:Sol / mur}**, then tick **{N:Emporte ce qui est posé dessus}**.",
    "Move this ground with **{N:Jouer le mouvement (étapes)}** (tool **{N:Créer un mouvement}**) or **{N:Suivre le parcours}** (tool **{N:Créer un parcours}**).",
    "Simpler: **{N:Ascenseur (va et vient)}** moves by itself and already carries what stands on it."]]]],
  ["h2", "How do I change the behaviour during the game?", "changer-en-jeu"],
  ["bloc", [["ul", [
    "The **{N:Changer le comportement}** node (category **{N:Mouvements & IA}**).",
    "It changes **{N:Comment il bouge}** (from **{N:Décor}** to **{N:Glissé avec le doigt}**, and also **{N:Ascenseur (va et vient)}** and **{N:Physique réaliste}**), the **{N:Vitesse}**, the **{N:Hauteur de saut}** and the ladder. **{N:(ne pas changer)}** keeps the value.",
    "Example: the player pulls a lever → the crate switches to **{N:Tombe et rebondit}** and falls.",
    "It also changes the hero's **{N:Commandes}**: **{N:Joystick}**, **{N:Boutons}** or **{N:Aucune}** (then nodes drive the hero). For a speed that changes smoothly: **{N:La vitesse suit une variable (en %)}** (above)."]]]],
  ["h2", "What are the directions (4, iso view, left / right) for?", "directions"],
  ["bloc", [["ul", [
    "It is a setting of the **{N:Personnage vu de dessus}**, **{N:Directions}** line. The hero always moves in every direction: this choice says which **animations** it uses.",
    "**{N:4 (haut bas gauche droite)}**: one animation per direction, for example « walk_up », « walk_down », « walk_left », « walk_right » (and « idle_up »…).",
    "**{N:Vue iso}**: for a diamond-tile map. 4 diagonal directions (« walk_ne », « walk_nw », « walk_se », « walk_sw ») and it moves up or down more slowly, like on a diamond.",
    "**{N:Gauche / droite}**: a single animation, flipped when it goes left. Step by step: [A top-down game](guide:faire-vue-dessus)."]]]],
  ["h2", "How do I make a 2-player game with 2 joysticks?", "deux-joysticks"],
  ["bloc", [["ul", [
    "Place **2 {N:Joystick}** (one on the left, one on the right) and **2 heroes**, for example 2 **{N:Personnage vu de dessus}**.",
    "Tap the 1st joystick → Inspector → **{N:Objet piloté}**: choose the 1st hero. Do the same with the 2nd joystick and the 2nd hero.",
    "In the game, each player moves their hero with their joystick. A hero that no joystick has chosen follows the first free joystick."]]]],
  ["tip", "For speed and jump height, see [Change the jump height](guide:faire-hauteur-saut) and [Where is…?](guide:ou-trouver). The character and its controls: [Questions about the character](guide:questions-personnage)."]
 ]
}
