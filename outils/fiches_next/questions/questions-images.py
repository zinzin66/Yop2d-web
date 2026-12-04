# Questions « images, animations et outils de dessin » pour Yop2D Next (fiches G-1 à G-13 et DC-9 de PROPOSITION_FICHES.md). Voir CONSIGNES.md.
T = {}
T["fr"] = {
 "titre_page": "Questions sur les images, les animations et les outils de dessin | Yop2D Next",
 "description": "Créer une animation, découper une planche, effacer le fond d'une image, pixel art net, décor en tuiles, parallaxe, ombre, flou : les réponses pour Yop2D Next.",
 "h1": "Questions sur les images, les animations et les outils de dessin",
 "carte": ["Images et animations", "Animations, planches, fond d'image, tuiles, pixel art…"],
 "blocs": [
  ["p", "Des réponses courtes aux questions sur les **images**, les **animations** et les **outils de dessin** de Yop2D Next. Les noms en **gras** sont ceux que tu vois à l'écran."],
  ["tip", "Un mot que tu ne comprends pas ? Voir [Les mots de Yop2D](guide:glossaire)."],
  ["h2", "Comment créer une animation (marche, saut) ?", "creer-animation"],
  ["bloc", [["ol", [
   "Touche **{N:Ajouter}** → **{N:Outils}** → **{N:Animations}**.",
   "Touche **+** et donne un nom à l'animation (par exemple **heros_marche**).",
   "Touche **{N:+ Ajouter des images (plusieurs d'un coup)}** : choisis les images dans l'ordre (dans **{N:Projet}**, la Bibliothèque, ou **{N:Importer depuis la tablette}**), puis **{N:Valider}**.",
   "Plus rapide : un personnage de la **{N:Bibliothèque Yop2D Next}** posé « avec ses animations », une planche découpée (question suivante) ou l'**{N:Atelier personnage}**.",
   "Pour qu'elle se joue : un comportement (question « nommer les animations ») ou le nœud **{N:Jouer l'animation}**."]]]],
  ["h2", "Comment transformer une planche d'images en animation ?", "planche-animation"],
  ["bloc", [["ol", [
   "Touche **{N:Ajouter}** → **{N:Outils}** → **{N:Découper une planche}**, puis choisis la grande image (ou importe-la).",
   "Règle **{N:Colonnes}** et **{N:Lignes}** : Yop2D propose déjà un nombre. Les cases vides sont ignorées.",
   "Choisis **{N:Une animation par ligne}** (Yop2D propose des noms comme marche_bas, marche_gauche ; touche ✎ pour les changer) ou **{N:Choisir les images à la main}** (touche les cases dans l'ordre).",
   "Touche le bouton **Créer…** (le nombre d'animations est écrit dessus) : les animations arrivent dans **{N:Animations}** et dans le nœud **{N:Jouer l'animation}**.",
   "Aussi : panneau **{N:RESSOURCES}**, onglet **{N:Fichiers}**, touche l'image → **{N:Découper en animations}**."]]]],
  ["h2", "Comment nommer les animations pour qu'elles se jouent toutes seules ?", "noms-animations"],
  ["bloc", [["ul", [
   "Avec **{N:Personnage de plateforme}** : mets dans le nom **repos**, **marche**, **saut**, **grimpe** ou **accroupi** (les mots anglais idle, walk, jump, climb, crouch marchent aussi).",
   "Avec **{N:Personnage vu de dessus}** : ajoute la direction, par exemple **marche_haut**, **marche_bas**, **marche_gauche**, **marche_droite**.",
   "Plusieurs personnages ? Commence par le nom de l'objet : **heros_marche**, **mechant_marche**.",
   "Pour vérifier : **{N:⚙ Comportement de l'objet}**, partie **{N:ANIMATIONS JOUÉES TOUTES SEULES}**. Touche une ligne pour choisir une animation à la main ; **{N:(automatique, par le nom)}** revient au choix par le nom.",
   "Recette complète : [L'animation selon le mouvement](guide:faire-animations)."]]]],
  ["h2", "Comment jouer une animation avec un nœud ?", "jouer-animation-noeud"],
  ["bloc", [["ul", [
   "Nœud **{N:Jouer l'animation}** : choisis l'objet, l'animation, sa vitesse (images par seconde) et si elle tourne en boucle. Exemple : **{N:Au démarrage}** → **{N:Jouer l'animation}**.",
   "**{N:Arrêter l'animation}** revient à la première image ; **{N:Pause de l'animation}** et **{N:Reprendre l'animation}** la figent puis la relancent ; **{N:Vitesse de l'animation}** la rend plus lente ou plus rapide.",
   "Une animation lancée par un nœud passe avant les animations automatiques du comportement tant qu'elle joue (pratique pour une attaque)."]]]],
  ["h2", "Comment effacer le fond d'une image ?", "effacer-fond"],
  ["bloc", [["ol", [
   "Touche **{N:Ajouter}** → **{N:Outils}** → **{N:Retoucher une image}** et choisis l'image. Ou touche l'objet, puis **{N:Retoucher l'image…}** dans l'Inspecteur.",
   "Outil **{N:Effacer le fond}** : touche le fond, il devient transparent. Règle **{N:Tolérance}** s'il reste des bords.",
   "Finis à la **{N:Gomme}**, puis **{N:Rogner les bords vides}** pour enlever le vide autour.",
   "**{N:Enregistrer}** remplace l'image (les objets qui l'utilisent changent aussi) ; **{N:Enregistrer une copie}** garde l'original."]]]],
  ["h2", "Pourquoi mon pixel art est flou ?", "pixel-art-flou"],
  ["bloc", [["ul", [
   "Une petite image agrandie est lissée : les pixels deviennent flous.",
   "Bouton **{N:Menu}** → **{N:Réglages du jeu}** → coche **{N:Pixel art : pixels nets}**, puis **{N:Valider}**. Les pixels restent des carrés bien nets.",
   "Ce réglage vaut pour tout le projet : laisse-le décoché si tes images sont dessinées en haute définition."]]]],
  ["h2", "Comment peindre de l'herbe et des fleurs au doigt ?", "peindre-herbe"],
  ["bloc", [["ol", [
   "Dans une scène 2D, touche **{N:Ajouter}** → **{N:Outils}** → **{N:Pinceau de décor}**.",
   "**{N:Ajouter des images…}** : herbe, fleurs, cailloux. Touche-en une ou plusieurs (elles sont mélangées).",
   "Un doigt = peindre, deux doigts = déplacer et zoomer. **{N:Gomme}** pour enlever. Choisis **{N:Devant}** ou **{N:Derrière}** les personnages.",
   "Touche **{N:Terminé}** : tout ce qui est peint devient un seul objet **{N:Décor peint}**. Il ne bloque rien, sauf si tu coches **{N:Bloque les personnages}**."]]]],
  ["h2", "Comment faire bouger un arbre dans le vent ?", "arbre-vent"],
  ["bloc", [["ol", [
   "Touche **{N:Ajouter}** → **{N:Outils}** → **{N:Animer un décor}**, puis choisis l'image de l'arbre (ou d'un drapeau, d'une flamme…).",
   "Étape **{N:1 Squelette}** : **{N:Poser pour moi}** pose des chaînes d'os. Le 1er point reste accroché, le bout bouge le plus.",
   "Étape **{N:3 Animer}** : choisis le mouvement (**{N:Balancer au vent}**, **{N:Drapeau, tissu}**, **{N:Flamme, bougie}**…).",
   "Étape **{N:4 Dans le jeu}** : coche **{N:Bouge dès le départ du jeu}** (sinon il reste immobile), puis **{N:Poser dans la scène}**."]]]],
  ["h2", "Comment faire un décor en tuiles ?", "decor-tuiles"],
  ["bloc", [["ol", [
   "Dans une scène 2D, touche **{N:Ajouter}** → **{N:Décors}** → **{N:Décor en tuiles}** : la fenêtre **{N:Configurer les tuiles}** s'ouvre.",
   "**{N:Changer d'image}** : choisis l'image pleine de tuiles. Vérifie **{N:Taille d'une case}** (Yop2D la devine souvent) et la **{N:Taille de la carte (en cases)}**.",
   "**{N:Marquer les tuiles solides}** : touche les tuiles qui bloquent le joueur (sol, murs), elles deviennent orange. Puis **{N:Valider}**.",
   "Dans l'Inspecteur, touche **{N:Peindre}** : pose les tuiles au doigt (**{N:Gomme}**, **{N:Rectangle}**, **{N:Remplir}**, **{N:Pipette}**)."]]]],
  ["h2", "Comment importer un niveau fait avec Tiled ?", "niveau-tiled"],
  ["bloc", [["ul", [
   "Mets dans un **.zip** le niveau (.tmx ou .tmj) et ses images de tuiles.",
   "Dans une scène 2D : **{N:Ajouter}** → **{N:Fichiers}** → **{N:Niveau Tiled}**, puis choisis le zip.",
   "Chaque calque de tuiles devient un **{N:Décor en tuiles}**. Les tuiles qui ont une propriété « solid » ou « collision » deviennent solides. Les calques d'objets deviennent des zones, avec leur type comme tag."]]]],
  ["h2", "Comment faire bouger un objet en étapes (mouvement) ?", "mouvement-etapes"],
  ["bloc", [["ol", [
   "Touche **{N:Ajouter}** → **{N:Outils}** → **{N:Créer un mouvement}**, puis choisis l'**{N:Objet de la scène}** à faire bouger.",
   "Touche **{N:+ Étape}**, puis glisse l'objet là où il doit être à cette étape. Règle **{N:Durée jusqu'à l'étape suivante}** et l'**{N:Allure}** (rotation, taille, transparence aussi).",
   "**{N:Voir}** montre le résultat ; **{N:Boucle}** le fait recommencer. Touche **{N:Enregistrer}** et donne un nom.",
   "Dans le **{N:Blueprint}** : **{N:Jouer le mouvement (étapes)}** (objet + nom du mouvement). **{N:Arrêter le mouvement}** l'arrête là où il est.",
   "Pour une simple plateforme qui va et vient : [Une plateforme qui bouge](guide:faire-plateforme-mobile)."]]]],
  ["h2", "Comment faire un fond qui défile plus lentement (parallaxe) ?", "fond-parallaxe"],
  ["bloc", [["ul", [
   "Il faut une caméra qui bouge : [Une caméra qui suit le héros](guide:faire-camera).",
   "Puis **{N:Au démarrage}** → **{N:Défilement du décor (profondeur)}** : choisis l'objet du fond (montagnes, ciel) et écris **0.5**. Il défile deux fois plus lentement : il paraît loin.",
   "**1** = normal ; plus petit = plus loin (**0** = collé à l'écran) ; plus grand que 1 = devant, au premier plan.",
   "Mets un nœud pour chaque couche du fond (par exemple 0.2 pour le ciel, 0.5 pour les montagnes)."]]]],
  ["h2", "Comment mettre une ombre sous un objet ?", "ombre-objet"],
  ["bloc", [["ul", [
   "Nœud **{N:Ombre sous l'objet}** : une ombre douce sous l'objet, qui le suit quand il bouge. Exemple : **{N:Au démarrage}** → **{N:Ombre sous l'objet}** sur le héros.",
   "Tu règles sa force, sa largeur et sa hauteur. Pour l'enlever : le même nœud avec **non**.",
   "Avec un tag, tous les objets du tag ont leur ombre d'un coup."]]]],
  ["h2", "Comment rendre une image floue (arrière-plan) ?", "image-floue"],
  ["bloc", [["ul", [
   "Nœud **{N:Flou de l'objet}** : un léger flou (3 à 6) sur le décor lointain donne de la profondeur. **0** = de nouveau net. Avec un tag, tout le groupe devient flou.",
   "Pour un flou toujours là, dans l'image elle-même : **{N:Retoucher une image}** → **{N:Contour, ombre, flou…}** → **{N:Flou}**."]]]],
  ["tip", "Pour un héros qui marche, saute et s'arrête avec la bonne animation : [L'animation selon le mouvement](guide:faire-animations)."]
 ]
}
T["en"] = {
 "titre_page": "Questions about images, animations and drawing tools | Yop2D Next",
 "description": "Make an animation, cut a sprite sheet, remove an image background, sharp pixel art, tile maps, parallax background, shadow, blur: the answers for Yop2D Next.",
 "h1": "Questions about images, animations and drawing tools",
 "carte": ["Images and animations", "Animations, sprite sheets, backgrounds, tiles, pixel art…"],
 "blocs": [
  ["p", "Short answers to questions about **images**, **animations** and the **drawing tools** of Yop2D Next. Names in **bold** are the ones you see on the screen."],
  ["tip", "A word you don't understand? See [Yop2D words](guide:glossaire)."],
  ["h2", "How do I make an animation (walk, jump)?", "creer-animation"],
  ["bloc", [["ol", [
   "Tap **{N:Ajouter}** → **{N:Outils}** → **{N:Animations}**.",
   "Tap **+** and give the animation a name (for example **hero_walk**).",
   "Tap **{N:+ Ajouter des images (plusieurs d'un coup)}**: choose the images in order (in **{N:Projet}**, the Library, or **{N:Importer depuis la tablette}**), then **{N:Valider}**.",
   "Faster: a character from the **{N:Bibliothèque Yop2D Next}** placed \"with its animations\", a cut-up sprite sheet (next question) or the **{N:Atelier personnage}**.",
   "To make it play: a behavior (question \"name the animations\") or the **{N:Jouer l'animation}** node."]]]],
  ["h2", "How do I turn a sprite sheet into an animation?", "planche-animation"],
  ["bloc", [["ol", [
   "Tap **{N:Ajouter}** → **{N:Outils}** → **{N:Découper une planche}**, then choose the big image (or import it).",
   "Set **{N:Colonnes}** and **{N:Lignes}**: Yop2D already suggests a number. Empty squares are skipped.",
   "Choose **{N:Une animation par ligne}** (Yop2D suggests names like walk_down, walk_left; tap ✎ to change them) or **{N:Choisir les images à la main}** (tap the squares in order).",
   "Tap the **Create…** button (the number of animations is written on it): the animations appear in **{N:Animations}** and in the **{N:Jouer l'animation}** node.",
   "Also: **{N:RESSOURCES}** panel, **{N:Fichiers}** tab, tap the image → **{N:Découper en animations}**."]]]],
  ["h2", "How do I name animations so they play on their own?", "noms-animations"],
  ["bloc", [["ul", [
   "With **{N:Personnage de plateforme}**: put **idle**, **walk**, **jump**, **climb** or **crouch** in the name (the French words repos, marche, saut, grimpe, accroupi work too).",
   "With **{N:Personnage vu de dessus}**: add the direction, for example **walk_up**, **walk_down**, **walk_left**, **walk_right**.",
   "Several characters? Start with the object's name: **hero_walk**, **villain_walk**.",
   "To check: **{N:⚙ Comportement de l'objet}**, **{N:ANIMATIONS JOUÉES TOUTES SEULES}** section. Tap a line to choose an animation yourself; **{N:(automatique, par le nom)}** goes back to choosing by name.",
   "Full recipe: [Animation that follows the movement](guide:faire-animations)."]]]],
  ["h2", "How do I play an animation with a node?", "jouer-animation-noeud"],
  ["bloc", [["ul", [
   "**{N:Jouer l'animation}** node: choose the object, the animation, its speed (frames per second) and whether it loops. Example: **{N:Au démarrage}** → **{N:Jouer l'animation}**.",
   "**{N:Arrêter l'animation}** goes back to the first image; **{N:Pause de l'animation}** and **{N:Reprendre l'animation}** freeze it and start it again; **{N:Vitesse de l'animation}** makes it slower or faster.",
   "An animation started by a node comes before the behavior's automatic animations while it plays (handy for an attack)."]]]],
  ["h2", "How do I remove the background of an image?", "effacer-fond"],
  ["bloc", [["ol", [
   "Tap **{N:Ajouter}** → **{N:Outils}** → **{N:Retoucher une image}** and choose the image. Or tap the object, then **{N:Retoucher l'image…}** in the Inspector.",
   "**{N:Effacer le fond}** tool: tap the background, it becomes transparent. Adjust **{N:Tolérance}** if some edges are left.",
   "Finish with the **{N:Gomme}**, then **{N:Rogner les bords vides}** to remove the empty space around it.",
   "**{N:Enregistrer}** replaces the image (objects that use it change too); **{N:Enregistrer une copie}** keeps the original."]]]],
  ["h2", "Why is my pixel art blurry?", "pixel-art-flou"],
  ["bloc", [["ul", [
   "A small image that is enlarged gets smoothed: the pixels become blurry.",
   "**{N:Menu}** button → **{N:Réglages du jeu}** → tick **{N:Pixel art : pixels nets}**, then **{N:Valider}**. The pixels stay sharp squares.",
   "This setting applies to the whole project: leave it unticked if your images are drawn in high definition."]]]],
  ["h2", "How do I paint grass and flowers with my finger?", "peindre-herbe"],
  ["bloc", [["ol", [
   "In a 2D scene, tap **{N:Ajouter}** → **{N:Outils}** → **{N:Pinceau de décor}**.",
   "**{N:Ajouter des images…}**: grass, flowers, pebbles. Tap one or several (they are mixed).",
   "One finger = paint, two fingers = move and zoom. **{N:Gomme}** to remove. Choose **{N:Devant}** or **{N:Derrière}** the characters.",
   "Tap **{N:Terminé}**: everything you painted becomes a single **{N:Décor peint}** object. It blocks nothing, unless you tick **{N:Bloque les personnages}**."]]]],
  ["h2", "How do I make a tree sway in the wind?", "arbre-vent"],
  ["bloc", [["ol", [
   "Tap **{N:Ajouter}** → **{N:Outils}** → **{N:Animer un décor}**, then choose the image of the tree (or a flag, a flame…).",
   "Step **{N:1 Squelette}**: **{N:Poser pour moi}** places chains of bones. The 1st point stays attached, the tip moves the most.",
   "Step **{N:3 Animer}**: choose the movement (**{N:Balancer au vent}**, **{N:Drapeau, tissu}**, **{N:Flamme, bougie}**…).",
   "Step **{N:4 Dans le jeu}**: tick **{N:Bouge dès le départ du jeu}** (otherwise it stays still), then **{N:Poser dans la scène}**."]]]],
  ["h2", "How do I make a tile map?", "decor-tuiles"],
  ["bloc", [["ol", [
   "In a 2D scene, tap **{N:Ajouter}** → **{N:Décors}** → **{N:Décor en tuiles}**: the **{N:Configurer les tuiles}** window opens.",
   "**{N:Changer d'image}**: choose the image full of tiles. Check **{N:Taille d'une case}** (Yop2D often guesses it) and the **{N:Taille de la carte (en cases)}**.",
   "**{N:Marquer les tuiles solides}**: tap the tiles that block the player (ground, walls), they turn orange. Then **{N:Valider}**.",
   "In the Inspector, tap **{N:Peindre}**: place the tiles with your finger (**{N:Gomme}**, **{N:Rectangle}**, **{N:Remplir}**, **{N:Pipette}**)."]]]],
  ["h2", "How do I import a level made with Tiled?", "niveau-tiled"],
  ["bloc", [["ul", [
   "Put the level (.tmx or .tmj) and its tile images in a **.zip**.",
   "In a 2D scene: **{N:Ajouter}** → **{N:Fichiers}** → **{N:Niveau Tiled}**, then choose the zip.",
   "Each tile layer becomes a **{N:Décor en tuiles}**. Tiles with a \"solid\" or \"collision\" property become solid. Object layers become zones, with their type as a tag."]]]],
  ["h2", "How do I make an object move in steps (movement)?", "mouvement-etapes"],
  ["bloc", [["ol", [
   "Tap **{N:Ajouter}** → **{N:Outils}** → **{N:Créer un mouvement}**, then choose the **{N:Objet de la scène}** to move.",
   "Tap **{N:+ Étape}**, then drag the object to where it should be at this step. Set **{N:Durée jusqu'à l'étape suivante}** and the **{N:Allure}** (rotation, size, transparency too).",
   "**{N:Voir}** shows the result; **{N:Boucle}** makes it start again. Tap **{N:Enregistrer}** and give it a name.",
   "In the **{N:Blueprint}**: **{N:Jouer le mouvement (étapes)}** (object + movement name). **{N:Arrêter le mouvement}** stops it where it is.",
   "For a simple platform that goes back and forth: [A moving platform](guide:faire-plateforme-mobile)."]]]],
  ["h2", "How do I make a background that scrolls more slowly (parallax)?", "fond-parallaxe"],
  ["bloc", [["ul", [
   "You need a camera that moves: [A camera that follows the hero](guide:faire-camera).",
   "Then **{N:Au démarrage}** → **{N:Défilement du décor (profondeur)}**: choose the background object (mountains, sky) and write **0.5**. It scrolls half as fast: it looks far away.",
   "**1** = normal; smaller = farther (**0** = stuck to the screen); bigger than 1 = in front, in the foreground.",
   "Add one node for each background layer (for example 0.2 for the sky, 0.5 for the mountains)."]]]],
  ["h2", "How do I put a shadow under an object?", "ombre-objet"],
  ["bloc", [["ul", [
   "**{N:Ombre sous l'objet}** node: a soft shadow under the object, which follows it when it moves. Example: **{N:Au démarrage}** → **{N:Ombre sous l'objet}** on the hero.",
   "You set its strength, its width and its height. To remove it: the same node with **no**.",
   "With a tag, all the objects of the tag get their shadow at once."]]]],
  ["h2", "How do I make an image blurry (background)?", "image-floue"],
  ["bloc", [["ul", [
   "**{N:Flou de l'objet}** node: a light blur (3 to 6) on the faraway scenery adds depth. **0** = sharp again. With a tag, the whole group becomes blurry.",
   "For a blur that is always there, inside the image itself: **{N:Retoucher une image}** → **{N:Contour, ombre, flou…}** → **{N:Flou}**."]]]],
  ["tip", "For a hero who walks, jumps and stops with the right animation: [Animation that follows the movement](guide:faire-animations)."]
 ]
}
