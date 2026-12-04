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
  ["h2", "Comment faire une plateforme qu'on traverse par dessous ?", "traversable-par-dessous"],
  ["bloc", [["ul", [
    "Touche la plateforme → **{N:⚙ Comportement de l'objet}** → **{N:Sol / mur}**, puis coche **{N:Traversable par dessous}**.",
    "Le héros saute à travers depuis le dessous et retombe dessus, comme dans beaucoup de jeux de plateforme.",
    "Cette case n'apparaît que pour **{N:Sol / mur}**."]]]],
  ["h2", "Comment faire un ascenseur ?", "ascenseur"],
  ["bloc", [["ul", [
    "Choisis **{N:Ascenseur (va et vient)}** : la plateforme bouge toute seule et emporte ce qui est posé dessus. Elle part de sa place dans la scène.",
    "**{N:Il part vers}** : **{N:Le haut}**, **{N:Le bas}**, **{N:La droite}** ou **{N:La gauche}**. **{N:Distance}** : de **{N:Courte}** à **{N:Très longue}**. Règle aussi **{N:Vitesse}** et **{N:Pause à chaque bout}**.",
    "**{N:Il part}** : **{N:Tout de suite}**, ou **{N:Quand on monte dessus}**.",
    "**{N:Si quelqu'un est écrasé}** : **{N:Le repousse}**, **{N:Recommence la scène}** ou **{N:Retire une vie}** (il faut une variable « vies »).",
    "Pas à pas : [Une plateforme qui bouge](guide:faire-plateforme-mobile)."]]]],
  ["h2", "Comment rendre un objet ramassable ?", "ramassable"],
  ["bloc", [["ul", [
    "La case **{N:Ramassable}** ne suffit pas : dans Yop2D Next, ce sont les nœuds qui ramassent.",
    "Donne un tag à l'objet (par exemple **piece**), puis : **{N:Si objet touche Tag}** (ton héros, tag **piece**) → **{N:Détruire Objet}** (**{N:L'objet impliqué (l'objet touché)}**) → **{N:Ajouter à Variable}** (le score, +1).",
    "Pour un inventaire : **{N:Ajouter à l'inventaire}** (une variable de type **{N:Liste d'inventaire}**), puis cache l'objet avec **{N:Visibilité}** au lieu de le détruire : **{N:Si dans l'inventaire}** a besoin de le retrouver.",
    "Exemples complets : [Afficher un score](guide:faire-score), [Une porte et une clé](guide:faire-cle-porte)."]]]],
  ["h2", "Comment jouer en penchant le téléphone ?", "pencher-telephone"],
  ["bloc", [["ul", [
    "Une bille qui roule : **{N:⚙ Comportement de l'objet}** → **{N:Physique réaliste}**, **{N:Type d'objet}** sur **{N:Normal (tombe, est poussé)}**, puis coche **{N:Bille : roule quand on penche le téléphone}**. Elle roule sans tomber (vue de dessus) et rebondit sur les objets **{N:Sol / mur}**.",
    "Un personnage : mets-le en **{N:Personnage vu de dessus}**, **{N:Commandes}** sur **{N:Aucune}**. Puis dans le **{N:Blueprint}** : **{N:À chaque image}** → **{N:Pousser objet}** avec Ajout X `=inclinaison.x * 6` et Ajout Y `=inclinaison.y * 6`.",
    "`inclinaison.x` et `inclinaison.y` vont de -1 à 1. Le « zéro », c'est la façon dont le joueur tient le téléphone au lancement du jeu. **{N:Remettre l'inclinaison à zéro}** le refait (par exemple avec un bouton « Recentrer »).",
    "Il faut un vrai téléphone ou une tablette : essaie avec **{N:Jouer}**."]]]],
  ["h2", "Comment déplacer le héros avec des boutons au lieu du joystick ?", "commandes-boutons"],
  ["bloc", [["ol", [
    "Pose tes boutons : **{N:Objet}** → **{N:Interactifs}** → **{N:Bouton d'action}** (ou n'importe quelle image). Donne-leur des noms clairs : gauche, droite, saut…",
    "Touche le héros → **{N:⚙ Comportement de l'objet}** → **{N:Commandes}** : **{N:Boutons}**.",
    "Choisis l'objet de chaque ligne : **{N:Bouton gauche}**, **{N:Bouton droite}** ; pour un héros vu de dessus ou qui grimpe, aussi **{N:Bouton haut}** et **{N:Bouton bas}** ; pour un héros de plateforme, **{N:Bouton pour sauter}**.",
    "En jeu, le héros avance tant que le doigt reste sur le bouton. Plusieurs doigts à la fois, ça marche."]]]],
  ["h2", "À quoi sert la zone de contact (« {N:Où il se cogne} ») ?", "zone-contact"],
  ["bloc", [["ul", [
    "C'est la partie de l'objet qui se cogne aux murs et qui touche les autres objets (aussi pour **{N:Si objet touche Tag}**).",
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
    "Ensuite, tes nœuds changent la variable : dans la boue, **{N:Modifier Variable}** energie = 50 ; avec un bonus, 150. Voir [Créer et utiliser une variable](guide:faire-variable)."]]]],
  ["h2", "À quoi sert « {N:Emporte ce qui est posé dessus} » ?", "emporte"],
  ["bloc", [["ul", [
    "Pour un **{N:Sol / mur}** que tu fais bouger toi-même : le héros posé dessus bouge avec lui, au lieu de rester sur place et de tomber.",
    "Où : **{N:Sol / mur}**, puis coche **{N:Emporte ce qui est posé dessus}**.",
    "Fais bouger ce sol avec **{N:Jouer le mouvement (étapes)}** (outil **{N:Créer un mouvement}**) ou **{N:Suivre le parcours}** (outil **{N:Créer un parcours}**).",
    "Plus simple : **{N:Ascenseur (va et vient)}** bouge tout seul et emporte déjà ce qui est dessus."]]]],
  ["h2", "Comment changer le comportement pendant le jeu ?", "changer-en-jeu"],
  ["bloc", [["ul", [
    "Nœud **{N:Changer le comportement}** (catégorie **{N:Mouvements & IA}**).",
    "Il change **{N:Comment il bouge}** (de **{N:Décor}** à **{N:Glissé avec le doigt}**), la **{N:Vitesse}**, la **{N:Hauteur de saut}**, l'échelle et **{N:Ramassable}**. **{N:(ne pas changer)}** garde la valeur.",
    "Exemple : on tire un levier → la caisse passe en **{N:Tombe et rebondit}** et tombe.",
    "Il ne change pas les **{N:Commandes}**, et ne propose ni **{N:Ascenseur (va et vient)}** ni **{N:Physique réaliste}**. Pour une vitesse qui varie finement : **{N:La vitesse suit une variable (en %)}** (plus haut)."]]]],
  ["h2", "À quoi servent les directions (4, vue iso, gauche / droite) ?", "directions"],
  ["bloc", [["ul", [
    "C'est un réglage du **{N:Personnage vu de dessus}**, ligne **{N:Directions}**. Le héros va toujours dans tous les sens : ce choix dit quelles **animations** il utilise.",
    "**{N:4 (haut bas gauche droite)}** : une animation par direction, par exemple « marche_haut », « marche_bas », « marche_gauche », « marche_droite » (et « repos_haut »…).",
    "**{N:Vue iso}** : pour un décor en losanges. 4 directions en biais (« marche_ne », « marche_no », « marche_se », « marche_so ») et il monte ou descend moins vite, comme sur un losange.",
    "**{N:Gauche / droite}** : une seule animation, retournée quand il va à gauche. Pas à pas : [Un jeu vu de dessus](guide:faire-vue-dessus)."]]]],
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
  ["h2", "How do I make a platform you can jump through from below?", "traversable-par-dessous"],
  ["bloc", [["ul", [
    "Tap the platform → **{N:⚙ Comportement de l'objet}** → **{N:Sol / mur}**, then tick **{N:Traversable par dessous}**.",
    "The hero jumps through it from below and lands on top, like in many platform games.",
    "This box only appears for **{N:Sol / mur}**."]]]],
  ["h2", "How do I make an elevator?", "ascenseur"],
  ["bloc", [["ul", [
    "Choose **{N:Ascenseur (va et vient)}**: the platform moves by itself and carries what stands on it. It starts from its place in the scene.",
    "**{N:Il part vers}**: **{N:Le haut}**, **{N:Le bas}**, **{N:La droite}** or **{N:La gauche}**. **{N:Distance}**: from **{N:Courte}** to **{N:Très longue}**. Also set **{N:Vitesse}** and **{N:Pause à chaque bout}**.",
    "**{N:Il part}**: **{N:Tout de suite}**, or **{N:Quand on monte dessus}**.",
    "**{N:Si quelqu'un est écrasé}**: **{N:Le repousse}**, **{N:Recommence la scène}** or **{N:Retire une vie}** (you need a « vies » variable).",
    "Step by step: [A moving platform](guide:faire-plateforme-mobile)."]]]],
  ["h2", "How do I make an object you can pick up?", "ramassable"],
  ["bloc", [["ul", [
    "The **{N:Ramassable}** box is not enough: in Yop2D Next, nodes do the picking up.",
    "Give the object a tag (for example **piece**), then: **{N:Si objet touche Tag}** (your hero, tag **piece**) → **{N:Détruire Objet}** (**{N:L'objet impliqué (l'objet touché)}**) → **{N:Ajouter à Variable}** (the score, +1).",
    "For an inventory: **{N:Ajouter à l'inventaire}** (a variable of type **{N:Liste d'inventaire}**), then hide the object with **{N:Visibilité}** instead of destroying it: **{N:Si dans l'inventaire}** needs to find it.",
    "Full examples: [Show a score](guide:faire-score), [A door and a key](guide:faire-cle-porte)."]]]],
  ["h2", "How do I play by tilting the phone?", "pencher-telephone"],
  ["bloc", [["ul", [
    "A rolling ball: **{N:⚙ Comportement de l'objet}** → **{N:Physique réaliste}**, **{N:Type d'objet}** set to **{N:Normal (tombe, est poussé)}**, then tick **{N:Bille : roule quand on penche le téléphone}**. It rolls without falling (top-down view) and bounces off **{N:Sol / mur}** objects.",
    "A character: make it a **{N:Personnage vu de dessus}**, **{N:Commandes}** set to **{N:Aucune}**. Then in the **{N:Blueprint}**: **{N:À chaque image}** → **{N:Pousser objet}** with Add X `=inclinaison.x * 6` and Add Y `=inclinaison.y * 6`.",
    "`inclinaison.x` and `inclinaison.y` go from -1 to 1. The « zero » is the way the player holds the phone when the game starts. **{N:Remettre l'inclinaison à zéro}** sets it again (for example with a « Recenter » button).",
    "You need a real phone or tablet: try it with **{N:Jouer}**."]]]],
  ["h2", "How do I move the hero with buttons instead of the joystick?", "commandes-boutons"],
  ["bloc", [["ol", [
    "Place your buttons: **{N:Objet}** → **{N:Interactifs}** → **{N:Bouton d'action}** (or any image). Give them clear names: left, right, jump…",
    "Tap the hero → **{N:⚙ Comportement de l'objet}** → **{N:Commandes}**: **{N:Boutons}**.",
    "Choose the object for each line: **{N:Bouton gauche}**, **{N:Bouton droite}**; for a top-down hero or one that climbs, also **{N:Bouton haut}** and **{N:Bouton bas}**; for a platform hero, **{N:Bouton pour sauter}**.",
    "In the game, the hero moves as long as the finger stays on the button. Several fingers at once work."]]]],
  ["h2", "What is the collision area (« {N:Où il se cogne} ») for?", "zone-contact"],
  ["bloc", [["ul", [
    "It is the part of the object that bumps into walls and touches other objects (also for **{N:Si objet touche Tag}**).",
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
    "Then your nodes change the variable: in mud, **{N:Modifier Variable}** energy = 50; with a bonus, 150. See [Creating and using a variable](guide:faire-variable)."]]]],
  ["h2", "What is « {N:Emporte ce qui est posé dessus} » for?", "emporte"],
  ["bloc", [["ul", [
    "For a **{N:Sol / mur}** that you move yourself: the hero standing on it moves with it, instead of staying in place and falling off.",
    "Where: **{N:Sol / mur}**, then tick **{N:Emporte ce qui est posé dessus}**.",
    "Move this ground with **{N:Jouer le mouvement (étapes)}** (tool **{N:Créer un mouvement}**) or **{N:Suivre le parcours}** (tool **{N:Créer un parcours}**).",
    "Simpler: **{N:Ascenseur (va et vient)}** moves by itself and already carries what stands on it."]]]],
  ["h2", "How do I change the behaviour during the game?", "changer-en-jeu"],
  ["bloc", [["ul", [
    "The **{N:Changer le comportement}** node (category **{N:Mouvements & IA}**).",
    "It changes **{N:Comment il bouge}** (from **{N:Décor}** to **{N:Glissé avec le doigt}**), the **{N:Vitesse}**, the **{N:Hauteur de saut}**, the ladder and **{N:Ramassable}**. **{N:(ne pas changer)}** keeps the value.",
    "Example: the player pulls a lever → the crate switches to **{N:Tombe et rebondit}** and falls.",
    "It does not change the **{N:Commandes}**, and offers neither **{N:Ascenseur (va et vient)}** nor **{N:Physique réaliste}**. For a speed that changes smoothly: **{N:La vitesse suit une variable (en %)}** (above)."]]]],
  ["h2", "What are the directions (4, iso view, left / right) for?", "directions"],
  ["bloc", [["ul", [
    "It is a setting of the **{N:Personnage vu de dessus}**, **{N:Directions}** line. The hero always moves in every direction: this choice says which **animations** it uses.",
    "**{N:4 (haut bas gauche droite)}**: one animation per direction, for example « walk_up », « walk_down », « walk_left », « walk_right » (and « idle_up »…).",
    "**{N:Vue iso}**: for a diamond-tile map. 4 diagonal directions (« walk_ne », « walk_nw », « walk_se », « walk_sw ») and it moves up or down more slowly, like on a diamond.",
    "**{N:Gauche / droite}**: a single animation, flipped when it goes left. Step by step: [A top-down game](guide:faire-vue-dessus)."]]]],
  ["tip", "For speed and jump height, see [Change the jump height](guide:faire-hauteur-saut) and [Where is…?](guide:ou-trouver). The character and its controls: [Questions about the character](guide:questions-personnage)."]
 ]
}
