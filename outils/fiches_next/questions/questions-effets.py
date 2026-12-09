# Questions « effets, lumières et caméra » pour Yop2D Next (fiches F-1 à F-11 de PROPOSITION_FICHES.md). Voir CONSIGNES.md.
T = {}
T["fr"] = {
 "titre_page": "Questions sur les effets, les lumières et la caméra | Yop2D Next",
 "description": "Fumée, pluie, flash, filtre rétro, jour et nuit, traînée, zoom, caméra qui reste dans le niveau ou qui défile au doigt : les effets de Yop2D Next.",
 "h1": "Questions sur les effets, les lumières et la caméra",
 "carte": ["Effets, lumières et caméra", "Fumée, pluie, flash, filtres, zoom, caméra…"],
 "blocs": [
  ["p", "Fumée, pluie, éclairs, filtres, lumière du jour et caméra : voici comment faire chaque effet dans Yop2D Next. Les noms en **gras** sont ceux que tu vois à l'écran."],
  ["tip", "Un mot que tu ne comprends pas ? Voir [Les mots de Yop2D](guide:glossaire)."],
  ["h2", "Comment ajouter de la fumée, des étincelles ou du feu ?", "particules-fumee"],
  ["bloc", [["ul", [
    "**Un effet qui dure** (cheminée qui fume, feu de camp) : bouton **{N:Ajouter}** → **{N:Effets}** → **{N:Particules}**. Dans l'Inspecteur, touche la ligne **{N:Effet}** et choisis **{N:Fumée}**, **{N:Étincelles}**, **{N:Feu}**… L'objet en lance sans arrêt pendant le jeu.",
    "Pour l'allumer ou l'éteindre pendant le jeu : nœud **{N:Allumer / éteindre les particules}**. Pour en lancer beaucoup d'un coup : **{N:Salve de particules}**.",
    "**Un effet d'un instant** sur n'importe quel objet (explosion, étincelles quand on touche) : nœud **{N:Effet de particules}**, avec le modèle de ton choix. Voir [Faire une explosion](guide:faire-explosion)."]]]],
  ["h2", "Comment faire pleuvoir ou neiger sur tout l'écran ?", "pluie-neige"],
  ["bloc", [["ul", [
    "Nœud **{N:Ambiance (pluie, neige, nuit…)}**, par exemple après **{N:Au démarrage}**. Réglage **Ce qui tombe ou vole** : pluie, orage (avec des éclairs), neige, pétales, feuilles, lucioles, bulles, brume…",
    "Le même nœud peut aussi changer la **Lumière** (nuit, coucher de soleil, rêve…) et jouer les sons qui vont avec (pluie, vent, tonnerre).",
    "L'ambiance reste jusqu'au prochain nœud **{N:Ambiance (pluie, neige, nuit…)}**. Pour l'enlever : choisis « aucune (arrêter) »."]]]],
  ["h2", "Comment faire un flash quand le héros est touché ?", "flash-touche"],
  ["bloc", [["ul", [
    "Nœud **{N:Flash de l'écran}** : tout l'écran devient d'une couleur (blanc, rouge…) puis s'efface tout seul. Règle la couleur et la durée en secondes (0,3 = un éclair rapide).",
    "Exemple : **{N:Quand un objet touche un tag}** (le héros touche un ennemi) → **{N:Flash de l'écran}** en rouge.",
    "Pour encore plus d'effet : **{N:Clignoter}** sur le héros, ou **{N:Tremblement de la caméra}** (voir [Faire trembler l'écran](guide:faire-trembler))."]]]],
  ["h2", "Comment mettre un filtre (rétro, noir et blanc…) sur le jeu ?", "filtre-ecran"],
  ["bloc", [["ul", [
    "Nœud **{N:Filtre d'écran}** : 32 « looks » pour tout le jeu, par exemple noir et blanc, sépia, vieux film, VHS rétro, Game Boy, sous l'eau, cauchemar, lampe torche…",
    "**Durée** 0 = le filtre reste jusqu'à ce que tu l'arrêtes. Tu peux aussi le garder dans la scène suivante.",
    "Pour l'enlever en douceur : nœud **{N:Arrêter le filtre}**."]]]],
  ["h2", "Comment faire un cycle jour et nuit ?", "jour-nuit"],
  ["bloc", [["ul", [
    "Nœud **{N:Cycle jour et nuit}** après **{N:Au démarrage}** : le jeu passe tout seul du jour au soir, à la nuit, à l'aube, puis au jour.",
    "Tu choisis la durée d'une journée complète en secondes (60 à 120, c'est bien), le moment du départ et si le cycle recommence sans fin. Durée 0 = arrêter le cycle.",
    "Ajoute des lampes avec **{N:Source de lumière (torche, lanterne…)}** ; réglage **Allumage** sur « Seulement quand il fait sombre » : elles s'allument toutes seules la nuit. Voir aussi [Faire la nuit avec une lampe](guide:faire-nuit-lampe)."]]]],
  ["h2", "Comment faire une traînée derrière un objet ?", "trainee"],
  ["bloc", [["ul", [
    "Nœud **{N:Traînée derrière l'objet}** sur l'objet : il laisse des particules derrière lui quand il bouge (modèle **{N:Traînée}**, **{N:Feu}**, **{N:Étincelles}**…), avec la couleur et la taille de ton choix.",
    "Pose-la sur le modèle d'un tir : chaque tir aura sa traînée.",
    "Pour l'enlever : le même nœud avec le modèle « Aucun »."]]]],
  ["h2", "Comment empêcher la caméra de sortir du niveau ?", "limites-camera"],
  ["bloc", [["ul", [
    "Nœud **{N:Limites de la caméra}**, juste après **{N:Fixer la caméra}** : la caméra suit le héros mais ne montre jamais le vide au-delà des bords.",
    "Écris les bords de ton niveau en pixels : **X minimum** 0 (le bord gauche), **X maximum** = la largeur du niveau (un écran paysage fait 1920 pixels de large : un niveau de 3 écrans = 5760), puis **Y minimum** et **Y maximum** de la même façon.",
    "Tout à 0 = plus de limites. Voir [Une caméra qui suit le héros](guide:faire-camera)."]]]],
  ["h2", "Comment zoomer ou voir plus large pendant le jeu ?", "zoomer"],
  ["bloc", [["ul", [
    "Nœud **{N:Zoomer l'écran}** : **Zoom** 150 = une fois et demie plus gros, 100 = revenir à la normale. Le zoom se fait en douceur, pendant la durée choisie.",
    "**Voir plus large (dézoomer)** : écris un **Zoom** plus petit que 100. 50 = on voit deux fois plus de scène ; le minimum est 30. N'écris pas de nombre négatif (-50) : il ne fait rien. Ça marche aussi quand la caméra suit le héros avec **{N:Fixer la caméra}**.",
    "Réglage **Vers** : le centre, le visage, la gauche, la droite, le haut ou le bas.",
    "Les boutons et les textes du HUD ne grossissent pas."]]]],
  ["h2", "Comment faire défiler la caméra au doigt, comme sur une carte ?", "camera-doigt"],
  ["bloc", [["ul", [
    "D'abord **{N:Limites de la caméra}** (la taille de ta carte), puis **{N:Faire défiler la caméra au doigt}** : en glissant le doigt dans la scène, le joueur déplace la caméra.",
    "Un simple toucher reste un toucher : on peut encore toucher une tour ou un bouton. Les boutons du HUD ne font jamais défiler.",
    "Tu peux choisir de glisser seulement de gauche à droite, ou seulement de haut en bas. Le doigt remplace **{N:Fixer la caméra}**."]]]],
  ["h2", "À quoi sert « {N:Douceur de la caméra} » ?", "elasticite-camera"],
  ["bloc", [["ul", [
    "Le nœud **{N:Douceur de la caméra}** règle la vitesse à laquelle la caméra rattrape l'objet qu'elle suit (avec **{N:Fixer la caméra}**).",
    "**Vitesse de suivi** : 1 = la caméra est collée au héros ; 0,1 = elle suit en douceur, avec un petit retard (c'est le réglage de départ) ; 0,03 = très souple.",
    "Il sert pour un jeu plus doux à regarder, ou au contraire pour une caméra qui ne lâche jamais le héros."]]]],
  ["h2", "Comment faire une décharge électrique sur un objet ?", "decharge-electrique"],
  ["bloc", [["ul", [
    "Nœud **{N:Électrocution}** sur l'objet : des éclairs crépitent autour de lui, il clignote, tremble et lâche des étincelles.",
    "Règle la couleur des éclairs, la durée en secondes (0 = sans fin, pour une clôture électrique) et l'intensité de 1 à 3. Intensité 0 = arrêter.",
    "Exemple : le héros touche un piège → **{N:Électrocution}** (1 seconde) → **{N:Attendre}** 1 seconde → **{N:Recommencer la scène}**."]]]],
  ["tip", "Tous ces nœuds sont dans le **Blueprint**, catégories **{N:Particules et lumières}**, **{N:Caméra}** et **{N:Effets d'écran et transitions}**. Ou écris un mot (pluie, flash, zoom…) dans **{N:Rechercher un nœud…}**. Pour passer d'une scène à l'autre avec un effet : [Faire une transition](guide:faire-transition)."]
 ]
}
T["en"] = {
 "titre_page": "Questions about effects, lights and the camera | Yop2D Next",
 "description": "Smoke, rain, flash, retro filter, day and night, trails, zoom, a camera that stays inside the level or scrolls with a finger: effects in Yop2D Next.",
 "h1": "Questions about effects, lights and the camera",
 "carte": ["Effects, lights and camera", "Smoke, rain, flash, filters, zoom, camera…"],
 "blocs": [
  ["p", "Smoke, rain, lightning, filters, daylight and the camera: here is how to make each effect in Yop2D Next. Names in **bold** are the ones you see on the screen."],
  ["tip", "A word you don't understand? See [Yop2D words](guide:glossaire)."],
  ["h2", "How do I add smoke, sparks or fire?", "particules-fumee"],
  ["bloc", [["ul", [
    "**An effect that lasts** (a smoking chimney, a campfire): **{N:Ajouter}** button → **{N:Effets}** → **{N:Particules}**. In the Inspector, tap the **{N:Effet}** line and choose **{N:Fumée}**, **{N:Étincelles}**, **{N:Feu}**… The object keeps sending them out during the game.",
    "To turn it on or off during the game: **{N:Allumer / éteindre les particules}** node. To send a lot at once: **{N:Salve de particules}**.",
    "**A one-off effect** on any object (an explosion, sparks when you tap): **{N:Effet de particules}** node, with the preset of your choice. See [Make an explosion](guide:faire-explosion)."]]]],
  ["h2", "How do I make it rain or snow on the whole screen?", "pluie-neige"],
  ["bloc", [["ul", [
    "**{N:Ambiance (pluie, neige, nuit…)}** node, for example after **{N:Au démarrage}**. Setting **What falls or floats**: rain, storm (with lightning), snow, petals, leaves, fireflies, bubbles, mist…",
    "The same node can also change the **Light** (night, sunset, dream…) and play the matching sounds (rain, wind, thunder).",
    "The atmosphere stays until the next **{N:Ambiance (pluie, neige, nuit…)}** node. To remove it: choose \"none (stop)\"."]]]],
  ["h2", "How do I make a flash when the hero is hit?", "flash-touche"],
  ["bloc", [["ul", [
    "**{N:Flash de l'écran}** node: the whole screen turns one color (white, red…) then fades by itself. Set the color and the duration in seconds (0.3 = a quick flash).",
    "Example: **{N:Quand un objet touche un tag}** (the hero touches an enemy) → **{N:Flash de l'écran}** in red.",
    "For even more effect: **{N:Clignoter}** on the hero, or **{N:Tremblement de la caméra}** (see [Make the screen shake](guide:faire-trembler))."]]]],
  ["h2", "How do I put a filter (retro, black and white…) on the game?", "filtre-ecran"],
  ["bloc", [["ul", [
    "**{N:Filtre d'écran}** node: 32 \"looks\" for the whole game, for example black and white, sepia, old film, retro VHS, Game Boy, underwater, nightmare, flashlight…",
    "**Duration** 0 = the filter stays until you stop it. You can also keep it in the next scene.",
    "To remove it smoothly: **{N:Arrêter le filtre}** node."]]]],
  ["h2", "How do I make a day and night cycle?", "jour-nuit"],
  ["bloc", [["ul", [
    "**{N:Cycle jour et nuit}** node after **{N:Au démarrage}**: the game goes by itself from day to evening, to night, to dawn, then back to day.",
    "You choose the length of a full day in seconds (60 to 120 works well), the starting moment, and whether the cycle repeats forever. Length 0 = stop the cycle.",
    "Add lamps with **{N:Source de lumière (torche, lanterne…)}**; set **Switching on** to \"Only when it is dark\": they turn on by themselves at night. See also [Make night with a lamp](guide:faire-nuit-lampe)."]]]],
  ["h2", "How do I make a trail behind an object?", "trainee"],
  ["bloc", [["ul", [
    "**{N:Traînée derrière l'objet}** node on the object: it leaves particles behind it when it moves (preset **{N:Traînée}**, **{N:Feu}**, **{N:Étincelles}**…), with the color and size you want.",
    "Put it on the model of a shot: every shot will have its trail.",
    "To remove it: the same node with the preset \"None\"."]]]],
  ["h2", "How do I stop the camera from leaving the level?", "limites-camera"],
  ["bloc", [["ul", [
    "**{N:Limites de la caméra}** node, right after **{N:Fixer la caméra}**: the camera follows the hero but never shows the empty space past the edges.",
    "Write the edges of your level in pixels: **Minimum X** 0 (the left edge), **Maximum X** = the width of the level (a landscape screen is 1920 pixels wide: a level of 3 screens = 5760), then **Minimum Y** and **Maximum Y** the same way.",
    "All at 0 = no more limits. See [A camera that follows the hero](guide:faire-camera)."]]]],
  ["h2", "How do I zoom in or out during the game?", "zoomer"],
  ["bloc", [["ul", [
    "**{N:Zoomer l'écran}** node: **Zoom** 150 = one and a half times bigger, 100 = back to normal. The zoom is smooth, over the duration you choose.",
    "**See more of the scene (zoom out)**: write a **Zoom** smaller than 100. 50 = you see twice as much of the scene; the minimum is 30. Don't write a negative number (-50): it does nothing. It also works when the camera follows the hero with **{N:Fixer la caméra}**.",
    "**Towards** setting: the center, the face, the left, the right, the top or the bottom.",
    "The buttons and texts of the HUD don't get bigger."]]]],
  ["h2", "How do I scroll the camera with a finger, like on a map?", "camera-doigt"],
  ["bloc", [["ul", [
    "First **{N:Limites de la caméra}** (the size of your map), then **{N:Faire défiler la caméra au doigt}**: by sliding a finger on the scene, the player moves the camera.",
    "A simple tap is still a tap: you can still tap a tower or a button. HUD buttons never scroll.",
    "You can choose to scroll only sideways, or only up and down. The finger replaces **{N:Fixer la caméra}**."]]]],
  ["h2", "What is \"{N:Douceur de la caméra}\" for?", "elasticite-camera"],
  ["bloc", [["ul", [
    "The **{N:Douceur de la caméra}** node sets how fast the camera catches up with the object it follows (with **{N:Fixer la caméra}**).",
    "**Follow speed**: 1 = the camera is glued to the hero; 0.1 = it follows smoothly, a little behind (this is the starting setting); 0.03 = very soft.",
    "Use it for a game that is gentler to watch, or on the contrary for a camera that never lets go of the hero."]]]],
  ["h2", "How do I give an object an electric shock?", "decharge-electrique"],
  ["bloc", [["ul", [
    "**{N:Électrocution}** node on the object: lightning crackles around it, it blinks, shakes and throws sparks.",
    "Set the lightning color, the duration in seconds (0 = endless, for an electric fence) and the intensity from 1 to 3. Intensity 0 = stop.",
    "Example: the hero touches a trap → **{N:Électrocution}** (1 second) → **{N:Attendre}** 1 second → **{N:Recommencer la scène}**."]]]],
  ["tip", "All these nodes are in the **Blueprint**, categories **{N:Particules et lumières}**, **{N:Caméra}** and **{N:Effets d'écran et transitions}**. Or type a word (rain, flash, zoom…) in **{N:Rechercher un nœud…}**. To go from one scene to another with an effect: [Make a transition](guide:faire-transition)."]
 ]
}
