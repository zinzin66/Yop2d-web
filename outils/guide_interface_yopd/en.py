"""Guide « Boutons et interface » (YopNext), en anglais. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Buttons, sliders and bars: the interface in YopNext"
MENU = "Buttons and interface"
SOUS_TITRE = "Guide · with screenshots"
DESCRIPTION = "Place and set up interface elements in YopNext: button with text, slider, switch, progress bar, their colour and their style, with screenshots."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from test build 254."
PIED = "YopNext · Buttons and interface"
BLOCS = [
 ('h2', "What it is for", 'but'),
 ('p', "Interface elements are what the player taps or reads on the screen: a button, a slider, a health bar, a counter."),

 ('h2', "Placing an element", 'poser'),
 ('ol', [
  "In a 2D scene, tap **{N:+ Ajouter}**.",
  "Choose an element, for example **{N:Bouton avec texte}**, **{N:Curseur}**, **{N:Interrupteur}**, **{N:Case à cocher}** or **{N:Barre de progression}**.",
  "Drag it into place, then set it up in the **{N:Réglages}** window, on the right.",
 ]),
 ('tip', "If the camera moves in your game, tick **{N:Fixé à l'écran}**: the element stays in place on the screen."),

 ('h2', "Setting up a button", 'bouton'),
 ('img', 'interface_1.jpg', "The settings of a button, in the {N:Apparence} part"),
 ('ul', [
  "**{N:Le texte}**: what is written on it. The **{N:Modifier le texte...}** button opens the big window, explained in [Text](guide:texte).",
  "**{N:Bouton ON / OFF}**: on Yes, the button stays pressed, like a switch.",
  "**{N:Couleur}**: the colour of the button.",
 ]),

 ('h2', "Changing the style", 'style'),
 ('p', "Under the colour, the **{N:Style...}** button opens a small window."),
 ('img', 'interface_2.jpg', "The style window of a button"),
 ('ul', [
  "**{N:Couleur du texte}**: **{N:Auto}** picks light or dark letters by itself.",
  "**{N:Police}**: the lettering of the text.",
  "**{N:Couleur du cadre}**: a line around the button. With a thickness of 0, there is no line.",
  "**Rounded corners**: from square to fully round.",
  "**{N:Image}**: an image in the button, next to the text, above it or alone.",
 ]),
 ('p', "**{N:Style de départ}** puts everything back as it was at first."),
 ('tip', "The joystick and the action button also have their **{N:Style...}** window (from build 260): colours, picture of the base and of the stick, text and picture of the button."),

 ('h2', "Changing the joystick and the player's buttons", 'hud'),
 ('p', "YopNext shows a joystick and a jump button by itself. To use your own, make a **HUD**: a scene placed on top of the game."),
 ('img', 'interface_5.jpg', "A joystick and two buttons in our own colours, on top of a 3D game"),
 ('ol', [
  "Create a **2D scene** (even if your game is in 3D) and call it `HUD`.",
  "Add a **{N:Joystick}** and one or more **{N:Bouton d'action}**. Place them where you want.",
  "For each button, choose its role in **{N:Ce bouton fait}**: **{N:Saut}**, **{N:Action}**...",
  "Tap **{N:Style...}** to change the colours, the pictures and the text.",
  "In the game scene, add these two nodes:",
 ]),
 ('img', 'prendre/{langue}/hud.png', "The HUD opens with the game"),
 ('p', "YopNext's joystick and button disappear: yours replace them. The **{N:Bouton appuyé}** node, set to **{N:Action}**, starts whatever you want. Example: [Pick up and throw an object](guide:prendre)."),
 ('tip', "Put the score or the life bar in this HUD too: they will stay on the screen."),

 ('h2', "A slider or a bar", 'curseur'),
 ('p', "**{N:Départ, min, max}**: the value when the game starts, the smallest and the largest."),
 ('img', 'interface_3.jpg', "A slider that starts at 25, between 0 and 100"),

 ('h2', "Choosing a colour", 'couleur'),
 ('p', "Take a ready-made colour, slide your finger in the big square, or type its code. The eyedropper picks a colour from the scene."),
 ('img', 'interface_4.jpg', "The colour picker, opened from {N:Couleur}"),

 ('h2', "Connecting them with nodes", 'noeuds'),
 ('ul', [
  "**{N:Au clic sur un objet}**: the player taps a button.",
  "**{N:Quand un élément d'interface change}**: the player changed a switch, a checkbox or a slider.",
  "**{N:Valeur d'un objet}**, set to **{N:Progression}**: read the value of a slider or a bar.",
  "**{N:Modifier la progression}**: fill or empty a bar.",
 ]),

 ('h2', "If it does not work", 'souci'),
 ('ul', [
  "**The button does nothing**: it needs a **{N:Au clic sur un objet}** node.",
  "**The button is hidden**: give it a larger **Z**.",
  "**No button for the style**: the scene is in 3D.",
 ]),

 ('h2', "To go further", 'plus'),
 ('p', "For position, size and opacity, read [Object settings](guide:objet). To remember a score or a choice, read [Variables](guide:variables)."),
]
