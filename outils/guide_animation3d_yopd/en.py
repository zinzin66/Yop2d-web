"""Guide « Animer un modèle 3D » (YopNext), langue : en. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Animate a 3D model in YopNext"
MENU = "3D animation"
SOUS_TITRE = "Guide · with screenshots"
DESCRIPTION = "Open a chest, make a robot wave, move a character's arms: YopNext's 3D animation tool animates a 3D model with your finger, with nothing else to install."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from test build 267. The screenshots are in French."
PIED = "YopNext · 3D animation"
BLOCS = [
 ('h2', "What it is for", 'but'),
 ('p', "A 3D model often comes without any movement. With the **{N:Animation 3D}** tool, you make it move right inside YopNext. There are 3 ways:"),
 ('ul', [
  "**{N:Pièces}**: move one part of the model, such as the lid of a chest, a door or a wheel.",
  "**{N:Squelette}**: bend the arms, legs or head of a character that already has bones.",
  "**{N:Prêter une animation}**: copy one character's movement onto another.",
 ]),

 ('h2', "Open the tool", 'ouvrir'),
 ('ol', [
  "Tap **{N:Outils}** at the top of the screen, then **{N:Animation 3D...}**.",
  "In the **{N:Choisir un modèle}** window, tap the picture of the model to animate.",
  "Pick the **{N:Pièces}** or **{N:Squelette}** tab.",
 ]),
 ('img', 'menus/{langue}/outils.png', "{N:Animation 3D...} is in the {N:Outils} menu"),
 ('img', 'anim3d_2.jpg', "All the 3D models of the project, with their picture"),
 ('tip', "Is the list empty? First import a model in the Assets. The accepted formats are in [The essentials](guide:essentiel)."),

 ('h2', "The tool's screen", 'ecran'),
 ('img', 'anim3d_3.jpg', "Parts on the left, the model in the middle, settings on the right, time at the bottom"),
 ('ul', [
  "**On the left**: the list of parts or bones. You can also tap the part on the model. A yellow ball shows the chosen one.",
  "**In the middle**: drag your finger to turn around the model.",
  "**On the right**: the sliders of the part. The **{N:Tourner}** page tilts or turns it, the **{N:Déplacer, taille}** page moves it or makes it bigger or smaller.",
  "**At the bottom**: the keyframes. A keyframe is a pose at a given moment. YopNext works out the movement between two poses by itself.",
 ]),

 ('h2', "Example: a chest that opens", 'coffre'),
 ('ol', [
  "Open the chest model and tap **{N:Nouvelle}**: you get 3 keyframes, at 0, 0.5 and 1 second.",
  "Tap the last one (1), then **{N:− Image clé}**. Two are left: closed, then open.",
  "Tap keyframe 0.5, then the lid in the list on the left.",
  "Drag the **{N:Pencher en avant / en arrière}** slider until the lid is open.",
  "Untick **{N:En boucle}**: the chest will open once and stay open.",
  "Tap **{N:Lecture}** to watch, then **{N:Enregistrer}**.",
 ]),
 ('img', 'anim3d_5.jpg', "The lid is tilted back on the 2nd keyframe, and {N:En boucle} is unticked"),
 ('tip', "To see the result right away, open the online project “3D animation test” (**{N:Exemples}** page): tap the chest and it opens. The robot waves at you."),

 ('h2', "Set the timing", 'temps'),
 ('ul', [
  "Each keyframe shows its moment, in seconds. **Drag it** to go faster or slower. The first one stays at 0.",
  "Drag the **last one** to the right to make the animation longer.",
  "**{N:+ Image clé}** adds a pose, **{N:− Image clé}** removes the chosen one.",
  "The yellow line shows where playback is.",
  "Made a mistake? The **↶** and **↷** arrows undo and redo.",
 ]),

 ('h2', "Move a character with its skeleton", 'squelette'),
 ('img', 'anim3d_4.jpg', "In {N:Squelette}, the list shows the character's bones"),
 ('ol', [
  "In the **{N:Squelette}** tab, pick a keyframe, then a bone, for example the upper arm.",
  "Set the sliders on the right. Everything attached to that bone follows it: the hand follows the arm.",
  "**{N:Copier la pose de l'autre côté}** does the same with the other arm or the other leg.",
 ]),

 ('h2', "Lend an animation", 'preter'),
 ('p', "Lending means **copying a movement from one character to another**. For example, the skeleton can raise its arms for joy and the knight cannot do anything. You lend that movement to the knight: now it can do it too, and the skeleton loses nothing. Try it with the online project “3D animation test”:"),
 ('ol', [
  "In **{N:Animation 3D...}**, tap the **knight**: it is the one that will learn.",
  "Tap the **{N:Prêter une animation}** tab.",
  "In **{N:Autre modèle}**, pick the **skeleton**: it is the one that already knows.",
  "In **{N:Ses animations}**, tap **Cheer**.",
  "Tap **{N:Prêter à ce modèle}**, then **{N:Lecture}**: the knight moves.",
  "Tap **{N:Enregistrer}** and start the game: it moves in the game too.",
 ]),
 ('img', 'anim3d_6.jpg', "On the right: the skeleton is chosen, then its “Cheer” animation"),
 ('img', 'anim3d_7.jpg', "The knight now makes the skeleton's gesture"),
 ('att', "Both characters must have the **same bone names**. This is often the case when they come from the same pack. A lent animation can be renamed, made shorter or longer, or deleted, but not edited pose by pose."),

 ('h2', "In the game", 'jeu'),
 ('p', "If the animation is called “idle”, “walk”, “run” or “jump”, the game plays it by itself at the right moment. If it is the model's only animation, it plays from the start."),
 ('p', "**Open the chest when it is tapped**: **{N:Au démarrage}** → **{N:Vitesse de l'animation}** at 0, and the chest waits. Then **{N:Au clic sur un objet}** → **{N:Vitesse de l'animation}** at 1, and it opens."),
 ('p', "To start one precise animation among several, use the **{N:Jouer l'animation nommée}** node and type its name."),

 ('h2', "If it does not work", 'souci'),
 ('ul', [
  "**The {N:Squelette} tab is empty**: this model has no bones. The tool does not create any: use **{N:Pièces}**.",
  "**There is only one part**: the model is a single block, so its lid or door cannot move separately.",
  "**The chest keeps closing again**: untick **{N:En boucle}**.",
  "**The animation cannot be lent**: the bones of the two models do not have the same names.",
  "**It is cramped on a phone**: turn it sideways.",
 ]),

 ('h2', "Going further", 'plus'),
 ('p', "To animate a 2D character, read [Animation](guide:animation). To set up a 3D object in the scene, read [Object settings](guide:objet)."),
]
