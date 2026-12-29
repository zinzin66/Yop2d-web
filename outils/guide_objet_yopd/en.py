"""Guide « Les réglages d'un objet » (YopNext), en anglais. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "The settings of an object in YopNext"
MENU = "Object settings"
SOUS_TITRE = "Guide · with screenshots"
DESCRIPTION = "The “Settings” window of YopNext, in 2D and in 3D: change the position, size, image, colour and opacity of an object, its material, and give it an engine sound."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from test build 254. The screenshots are in English."
PIED = "YopNext · Object settings"
BLOCS = [
 ('h2', "What it is for", 'but'),
 ('p', "Every object in your scene has its own settings: its name, its position, its size, its look, the way it moves. Everything is in the **{N:Réglages}** window, on the right."),

 ('h2', "Open the window", 'ouvrir'),
 ('ol', [
  "Tap an object in the scene, or its name in the **{N:Objets de la scène}** list on the left.",
  "Slide your finger in the window to see the rest. Tap a yellow title to fold or unfold a section.",
 ]),
 ('img', 'objet_1.jpg', "At the top, the name of the object. Below, the sections {N:Place}, {N:Apparence}, {N:Comportement} and {N:Variables}"),
 ('tip', "There is nothing to confirm: each change shows right away in the scene."),

 ('h2', "The name, the image and the tag", 'nom'),
 ('ul', [
  "**The pencil**: change the name. The nodes that use the object follow by themselves.",
  "**The picture**: take another image, or another model in 3D. The object keeps its position, its settings and its nodes.",
  "**The brush** (in 2D): fix the image with the [Retouch](guide:retouche) tool.",
  "**{N:Tag}**: a label that puts objects in a group, for example “enemy”. A single node can then act on the whole group.",
 ]),
 ('img', 'objet_3.jpg', "The picture button is lit: tap an image in the strip and it replaces the one of the object"),

 ('h2', "{N:Place}", 'place'),
 ('ul', [
  "**{N:Position}**: where the middle of the object is. X goes from left to right, Y from bottom to top.",
  "**{N:Largeur, hauteur}**: the size. While the small **chain** is on, the image is not distorted. Turn it off to change only one number.",
  "**{N:Rotation (degrés)}**: type an angle, or move the slider. 90 = a quarter turn. In 3D, two more lines tilt the object: read [Move, turn, tilt](guide:bandeau).",
  "**Z** (in 2D): what is in front. The biggest number is drawn in front; + and − change it by one step.",
 ]),
 ('tip', "Faster with your finger: drag the object to move it, the squares to resize it, the round dot to turn it. The boxes are there to be precise."),

 ('h2', "{N:Apparence}", 'apparence'),
 ('img', 'objet_2.jpg', "The {N:Apparence} section of an image, in 2D"),
 ('ul', [
  "**{N:Visible}**: untick it to hide the object when the game starts. The **{N:Montrer}** node will make it appear.",
  "**{N:Fixé à l'écran}** (in 2D): the object stays in place even when the camera moves. Tick it for a score or a button.",
  "**{N:Opacité}**: 100 % = normal, 0 % = it can no longer be seen.",
  "**{N:Miroir}** and **{N:Tête en bas}** (in 2D): flip the image.",
  "**{N:Animation au repos}**: what the object plays when it does nothing, if it has several animations.",
  "**{N:Couleur}**: tints the image. In white, it keeps its real colours.",
 ]),

 ('h2', "A 3D object", 'trois-d'),
 ('img', 'objet_4.jpg', "A 3D shape: it has a width, a height and a depth"),
 ('ul', [
  "**{N:Position}** has the boxes X and Z. For the height, drag the **green arrow** in the scene.",
  "A shape (cube, ball...) has three sizes. A model has **{N:Taille (%)}**: 200 = twice as big.",
  "**{N:Fait de l'ombre}**: untick it for small objects when there are many, the game will be smoother.",
 ]),

 ('h2', "{N:Matières} (in 3D)", 'matieres'),
 ('p', "Tap the **shiny ball**, next to the picture button. On the left you see the object: turn it with your finger, and try it by day or by night."),
 ('img', 'objet_5.jpg', "The materials of a cube"),
 ('ul', [
  "**{N:Modèle tout prêt}**: chrome, gold, glass, rubber... It is the quickest way to start.",
  "**{N:Brillance}** and **{N:Métal}**: from matt to mirror.",
  "**{N:Lumière propre}**: the object shines even in the dark. **{N:Transparence}**: you can see through it.",
  "**{N:Forme simple}**, for a shape, or **{N:Comme dans le fichier}**, for a model: put everything back as before.",
 ]),
 ('tip', "For a shape, the material changes this object only. For a model, it changes all the objects made with that model."),

 ('h2', "Engine, dust and tyre marks", 'moteur'),
 ('p', "In the **{N:Comportement}** section, tap **{N:Son du moteur...}** then choose an engine: car, truck, motorbike, kart... More settings appear. **{N:▶ Écouter}** and **{N:Accélérer}** let you hear it right away."),
 ('img', 'objet_6.jpg', "The engine window: the sound follows the speed of the object during the game"),
 ('p', "In 3D, **{N:Poussière et traces...}** adds dirt, smoke or snow under the wheels, and marks on the ground. **{N:Faire déraper}** shows the result without starting the game."),
 ('img', 'objet_7.jpg', "Choosing the dust"),
 ('p', "The other settings of this section are in the [Behaviour](guide:comportement) guide."),

 ('h2', "Undo a mistake", 'annuler'),
 ('p', "At the top of the screen, next to the tabs, there are two arrows: **↶** undoes what was just done, **↷** redoes it (from test build 259). They work on the **{N:Scène}** and **{N:Nœuds}** pages, for variables and for stories, up to 60 times in a row."),
 ('p', "Each tool (music, animation, particles…) has its own arrows. A deleted file (image, sound…) does not come back."),

 ('h2', "If it does not work", 'souci'),
 ('ul', [
  "**The object is invisible**: check that **{N:Visible}** is ticked, then that **{N:Opacité}** is not at 0 %.",
  "**The object is hidden by another one**: in 2D, give it a bigger **Z**.",
  "**The image is distorted**: turn the chain on before changing the size.",
  "**The colour is wrong**: an image is tinted. Choose white to get its own colours back.",
  "**The angle does not change during the game**: it is the starting angle. To make the object turn, use the **{N:Tourner}** node.",
 ]),

 ('h2', "To go further", 'plus'),
 ('p', "To give an object health or points, read [Variables](guide:variables). To set up the whole scene, read [The scene settings](guide:scene)."),
]
