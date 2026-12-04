# Questions « sons, musique et vidéo » pour Yop2D Next (fiches A-1 à A-6 et DC-10 de PROPOSITION_FICHES.md). Voir CONSIGNES.md.
T = {}
T["fr"] = {
 "titre_page": "Questions sur les sons, la musique et la vidéo | Yop2D Next",
 "description": "Créer sa musique et ses bruitages, arrêter ou changer la musique, bouton son coupé, son plus fort de près, vidéo dans le jeu : les réponses pour Yop2D Next.",
 "h1": "Questions sur les sons, la musique et la vidéo",
 "carte": ["Sons, musique et vidéo", "Créer sa musique, ses bruitages, couper le son, mettre une vidéo…"],
 "blocs": [
  ["p", "Des réponses courtes aux questions sur les **sons**, la **musique** et la **vidéo** dans Yop2D Next. Les noms en **gras** sont ceux que tu vois à l'écran."],
  ["tip", "Un mot que tu ne comprends pas ? Voir [Les mots de Yop2D](guide:glossaire)."],
  ["h2", "Comment créer ma propre musique ?", "creer-musique"],
  ["bloc", [["ol", [
   "Touche **{N:Ajouter}** → **{N:Outils}** → **{N:Créer une musique}**.",
   "Touche **{N:Bloc}** (icône **+**) : des blocs tout prêts (calme, action, mystère…) pour la **{N:Mélodie}**, les **{N:Accords}**, la **{N:Ligne de basse}** et la **{N:Batterie}**. Touche ▶ pour les écouter, puis touche le nom d'un bloc pour le prendre : il va dans **{N:Mes blocs}**, déjà choisi.",
   "Touche une case de sa piste : le bloc s'y pose. Pour en poser un autre, touche-le dans **{N:Mes blocs}**. Touche **{N:Écouter}** pour entendre le résultat.",
   "Tu veux écrire tes notes ? **{N:Créer mon propre bloc…}**, ou **{N:Modifier le bloc}** pour changer un bloc (le bouton **{N:Propose-moi une idée}** aide).",
   "Touche **{N:Créer le son}** : donne un nom, et la musique arrive dans les sons du projet. Joue-la avec le nœud **{N:Jouer la musique}** (voir [Une musique de fond en boucle](guide:faire-musique))."]]]],
  ["h2", "Comment utiliser les musiques toutes faites ?", "musiques-toutes-faites"],
  ["bloc", [["ul", [
   "Dans **{N:Créer une musique}** : bouton **{N:Ouvrir}** → **{N:Musiques toutes faites (à modifier)…}**. Il faut internet la première fois.",
   "Touche ▶ pour écouter, ou touche une musique pour l'ouvrir. Change ce que tu veux, puis touche **{N:Créer le son}**.",
   "Sans internet : **{N:Ajouter}** → **{N:Fichiers}** → **{N:Sons et musiques}** → **{N:Bibliothèque Yop2D Next}**, famille **{N:Musiques}**.",
   "Tes propres musiques (.ogg, .mp3, .wav) : **{N:Sons et musiques}** → **{N:Importer des sons}**."]]]],
  ["h2", "Comment arrêter ou changer la musique ?", "arreter-changer-musique"],
  ["bloc", [["ul", [
   "Pour l'arrêter : nœud **{N:Arrêter la musique}** (par exemple sur l'écran de fin de partie).",
   "Pour la changer : un autre **{N:Jouer la musique}** avec une autre musique. Il n'y a qu'une musique à la fois : la nouvelle remplace l'ancienne.",
   "La musique continue quand tu changes de scène. Si la scène suivante garde la même musique, ne remets pas **{N:Jouer la musique}** : elle repartirait du début.",
   "**{N:Mettre le jeu en pause}** met aussi la musique en pause ; **{N:Reprendre le jeu}** la fait repartir au même endroit."]]]],
  ["h2", "Comment mettre un bouton « Son coupé » ?", "bouton-son-coupe"],
  ["bloc", [["ul", [
   "Nœud **{N:Volume général}** (catégorie **{N:Audio}**) : **0** = tous les sons du jeu se taisent, **100** = volume normal. Pose un **{N:Interrupteur}** (**{N:Ajouter}** → **{N:Éléments d'interface}**) et range sa valeur dans une variable, par exemple **son**.",
   "Nœuds : **{N:Quand un élément d'interface change}** → **{N:Si une variable…}** (son vaut au moins 1) → **{N:Volume général}** **100** ; sinon → **{N:Volume général}** **0**.",
   "**{N:Volume général}** coupe tout d'un coup : musique, bruitages, voix et vidéos. Sans interrupteur : deux boutons 🔇 / 🔊 avec **{N:Au clic sur un objet}** → **{N:Volume général}** **0** (ou **100**).",
   "Recette pas à pas : [Un interrupteur ON / OFF](guide:faire-interrupteur). Pour un écran d'options : [Un écran de réglages](guide:faire-reglages)."]]]],
  ["h2", "Comment créer un bruitage (laser, saut, explosion) ?", "creer-bruitage"],
  ["bloc", [["ol", [
   "Touche **{N:Ajouter}** → **{N:Outils}** → **{N:Créer un bruitage}**.",
   "À gauche, **{N:Tout prêts (réglables à fond)}** : **{N:Laser}**, **{N:Saut}**, **{N:Pièce}**, **{N:Explosion}**… Touche un son : tu l'entends tout de suite. **{N:Au hasard}** en invente un.",
   "À droite, change les réglages (hauteur, durée, écho…) : le son est rejoué à chaque changement.",
   "Touche **{N:Enregistrer}**, donne un nom : le bruitage arrive dans les sons du projet. Joue-le avec **{N:Jouer un son}** (voir [Un bruitage au contact](guide:faire-bruitage))."]]]],
  ["h2", "Comment faire un son qui s'entend plus fort de près ?", "son-plus-fort-de-pres"],
  ["bloc", [["ul", [
   "**En 3D**, un son qui tourne en boucle (cascade, feu de camp) : touche l'objet, puis dans l'Inspecteur, partie **{N:SON AUTOUR DE LUI}**, choisis un **{N:Son en boucle}** et règle **{N:S'entend jusqu'à (mètres)}**.",
   "**En 3D**, un son joué une fois (explosion au loin, porte qui grince) : nœud **{N:Jouer un son à cet endroit (3D)}**. Il est plus fort quand la caméra est près.",
   "**En 2D** aussi : touche l'objet, puis dans l'Inspecteur, partie **{N:Avancé (contour, écran)}** → **{N:Son en boucle}**, et règle **{N:S'entend jusqu'à (pixels)}**. Le son est plus fort quand l'objet est près du milieu de l'écran."]]]],
  ["h2", "Comment mettre une vidéo dans mon jeu ?", "mettre-video"],
  ["bloc", [["ol", [
   "Dans une scène 2D, touche **{N:Ajouter}** → **{N:Décors}** → **{N:Vidéo}**. Dans une scène 3D : **{N:Ajouter}** → **{N:Effets}** → **{N:Écran vidéo}** (un écran debout dans la scène).",
   "Dans l'Inspecteur, touche la ligne **{N:Vidéo}** → **{N:Importer une vidéo de la tablette…}** (.mp4 conseillé). Yop2D la prépare : cela peut prendre un moment.",
   "La case **{N:Commence toute seule au début de la scène}** est déjà cochée. Tu peux aussi cocher **{N:En boucle}** ou **{N:Sans le son}**. Pour une cinématique, agrandis l'objet à tout l'écran du jeu.",
   "Nœuds : **{N:Jouer la vidéo}**, **{N:Mettre la vidéo en pause}**, **{N:Arrêter la vidéo}**. Après l'intro : **{N:Quand la vidéo est finie}** → **{N:Changer de scène}**."]]]],
  ["tip", "Pour lancer une musique au démarrage : [Une musique de fond en boucle](guide:faire-musique). Pour un son quand on touche un objet : [Un bruitage au contact](guide:faire-bruitage)."]
 ]
}
T["en"] = {
 "titre_page": "Questions about sounds, music and video | Yop2D Next",
 "description": "Make your own music and sound effects, stop or change the music, a sound off button, louder up close, a video in your game: the answers for Yop2D Next.",
 "h1": "Questions about sounds, music and video",
 "carte": ["Sounds, music and video", "Make music and sound effects, mute the sound, add a video…"],
 "blocs": [
  ["p", "Short answers to questions about **sounds**, **music** and **video** in Yop2D Next. Names in **bold** are the ones you see on the screen."],
  ["tip", "A word you don't understand? See [Yop2D words](guide:glossaire)."],
  ["h2", "How do I make my own music?", "creer-musique"],
  ["bloc", [["ol", [
   "Tap **{N:Ajouter}** → **{N:Outils}** → **{N:Créer une musique}**.",
   "Tap **{N:Bloc}** (**+** icon): ready-made blocks (calm, action, mystery…) for the **{N:Mélodie}**, the **{N:Accords}**, the **{N:Ligne de basse}** and the **{N:Batterie}**. Tap ▶ to listen, then tap a block's name to take it: it goes into **{N:Mes blocs}**, already chosen.",
   "Tap a square on its track: the block is placed there. To place another one, tap it in **{N:Mes blocs}**. Tap **{N:Écouter}** to hear the result.",
   "Want to write your own notes? **{N:Créer mon propre bloc…}**, or **{N:Modifier le bloc}** to change a block (the **{N:Propose-moi une idée}** button helps).",
   "Tap **{N:Créer le son}**: give it a name, and the music goes into the project's sounds. Play it with the **{N:Jouer la musique}** node (see [Looping background music](guide:faire-musique))."]]]],
  ["h2", "How do I use the ready-made music?", "musiques-toutes-faites"],
  ["bloc", [["ul", [
   "In **{N:Créer une musique}**: **{N:Ouvrir}** button → **{N:Musiques toutes faites (à modifier)…}**. You need internet the first time.",
   "Tap ▶ to listen, or tap a piece of music to open it. Change what you like, then tap **{N:Créer le son}**.",
   "Without internet: **{N:Ajouter}** → **{N:Fichiers}** → **{N:Sons et musiques}** → **{N:Bibliothèque Yop2D Next}**, **{N:Musiques}** family.",
   "Your own music (.ogg, .mp3, .wav): **{N:Sons et musiques}** → **{N:Importer des sons}**."]]]],
  ["h2", "How do I stop or change the music?", "arreter-changer-musique"],
  ["bloc", [["ul", [
   "To stop it: **{N:Arrêter la musique}** node (for example on the game over screen).",
   "To change it: another **{N:Jouer la musique}** with another piece of music. Only one music plays at a time: the new one replaces the old one.",
   "The music keeps playing when you change scenes. If the next scene keeps the same music, don't add **{N:Jouer la musique}** again: it would start over from the beginning.",
   "**{N:Mettre le jeu en pause}** also pauses the music; **{N:Reprendre le jeu}** starts it again from the same place."]]]],
  ["h2", "How do I make a \"Sound off\" button?", "bouton-son-coupe"],
  ["bloc", [["ul", [
   "**{N:Volume général}** node (**{N:Audio}** category): **0** = all the game's sounds go quiet, **100** = normal volume. Place a **{N:Interrupteur}** (**{N:Ajouter}** → **{N:Éléments d'interface}**) and store its value in a variable, for example **sound**.",
   "Nodes: **{N:Quand un élément d'interface change}** → **{N:Si une variable…}** (sound is at least 1) → **{N:Volume général}** **100**; otherwise → **{N:Volume général}** **0**.",
   "**{N:Volume général}** mutes everything at once: music, sound effects, voices and videos. Without a switch: two buttons 🔇 / 🔊 with **{N:Au clic sur un objet}** → **{N:Volume général}** **0** (or **100**).",
   "Step-by-step recipe: [An ON / OFF switch](guide:faire-interrupteur). For an options screen: [A settings screen](guide:faire-reglages)."]]]],
  ["h2", "How do I make a sound effect (laser, jump, explosion)?", "creer-bruitage"],
  ["bloc", [["ol", [
   "Tap **{N:Ajouter}** → **{N:Outils}** → **{N:Créer un bruitage}**.",
   "On the left, **{N:Tout prêts (réglables à fond)}**: **{N:Laser}**, **{N:Saut}**, **{N:Pièce}**, **{N:Explosion}**… Tap a sound: you hear it right away. **{N:Au hasard}** makes one up.",
   "On the right, change the settings (pitch, length, echo…): the sound plays again after each change.",
   "Tap **{N:Enregistrer}** and give it a name: the sound effect goes into the project's sounds. Play it with **{N:Jouer un son}** (see [A sound effect on contact](guide:faire-bruitage))."]]]],
  ["h2", "How do I make a sound that gets louder up close?", "son-plus-fort-de-pres"],
  ["bloc", [["ul", [
   "**In 3D**, a looping sound (waterfall, campfire): tap the object, then in the Inspector, **{N:SON AUTOUR DE LUI}** section, choose a **{N:Son en boucle}** and set **{N:S'entend jusqu'à (mètres)}**.",
   "**In 3D**, a sound played once (a distant explosion, a creaking door): **{N:Jouer un son à cet endroit (3D)}** node. It is louder when the camera is close.",
   "**In 2D** too: tap the object, then in the Inspector, **{N:Avancé (contour, écran)}** part → **{N:Son en boucle}**, and set **{N:S'entend jusqu'à (pixels)}**. The sound is louder when the object is near the middle of the screen."]]]],
  ["h2", "How do I put a video in my game?", "mettre-video"],
  ["bloc", [["ol", [
   "In a 2D scene, tap **{N:Ajouter}** → **{N:Décors}** → **{N:Vidéo}**. In a 3D scene: **{N:Ajouter}** → **{N:Effets}** → **{N:Écran vidéo}** (a standing screen in the scene).",
   "In the Inspector, tap the **{N:Vidéo}** line → **{N:Importer une vidéo de la tablette…}** (.mp4 recommended). Yop2D prepares it: this can take a moment.",
   "The **{N:Commence toute seule au début de la scène}** box is already ticked. You can also tick **{N:En boucle}** or **{N:Sans le son}**. For a cutscene, stretch the object over the whole game screen.",
   "Nodes: **{N:Jouer la vidéo}**, **{N:Mettre la vidéo en pause}**, **{N:Arrêter la vidéo}**. After the intro: **{N:Quand la vidéo est finie}** → **{N:Changer de scène}**."]]]],
  ["tip", "To start music when the game begins: [Looping background music](guide:faire-musique). For a sound when you touch an object: [A sound effect on contact](guide:faire-bruitage)."]
 ]
}
