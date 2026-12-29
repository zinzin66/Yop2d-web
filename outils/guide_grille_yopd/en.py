"""Guide « Construire avec la grille (3D) » (YopNext), langue : en. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Building with the snap grid in YopNext"
MENU = "Building with the grid (3D)"
SOUS_TITRE = "Guide · with screenshots"
DESCRIPTION = "Build a house or a road in 3D in YopNext: the grid snaps pieces edge to edge, with a brush, a rectangle and an eraser, and the walls are solid."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from test build 276. The screenshots are in French."
PIED = "YopNext · Building with the grid (3D)"
BLOCS = [
 ('h2', "What it is for", 'but'),
 ('p', "In a 3D scene, the snap grid sticks pieces together edge to edge: walls, floors, roads. You build a house without setting each position by hand."),

 ('h2', "Turn on the grid", 'allumer'),
 ('img', 'grille_1.jpg', "The {N:Grille aimantée} window: at the top, the grid button is blue"),
 ('ol', [
  "Open a 3D scene and tap the grid button at the top, next to **{N:Déplacer}**. It turns blue and the window opens.",
  "Tap a wall of your building.",
  "Tap **{N:Comme l'objet}** under **{N:Taille des cases}**, then under **{N:Hauteur d'un étage}**: the grid takes the size of that wall.",
 ]),
 ('tip', "Turning on the grid moves nothing. The cross closes the window, but the grid stays on: tap the grid button to see the window again, and once more to turn it off."),

 ('h2', "Place a piece", 'placer'),
 ('ul', [
  "**Drag with your finger**: the piece snaps to the cells.",
  "**{N:Tourner d'un quart}**: the piece turns by 90°.",
  "**{N:Dupliquer à côté}**: a copy lands right beside it, edge to edge.",
  "**{N:Étage}**: choose the floor with − and +. New objects arrive there, and **{N:Y poser l'objet}** moves the chosen piece there.",
 ]),

 ('h2', "Build faster: brush, rectangle, eraser", 'pinceau'),
 ('p', "First tap the piece to copy, then pick a tool:"),
 ('ul', [
  "**{N:Pinceau}**: drag your finger, the pieces land under it.",
  "**{N:Rectangle}**: drag from one corner to the other. A wall goes all around, a floor fills everything.",
  "**{N:Gomme}**: pass over the pieces to remove. Only those identical to the first one touched go away.",
 ]),
 ('img', 'grille_2.jpg', "With the brush, floor pieces land side by side"),
 ('img', 'grille_3.jpg', "With the rectangle: the walls go around, then the floor fills in"),
 ('tip', "**↶** undoes a whole stroke at once. To move the view while painting, use two fingers. To put the tool away, tap it again."),

 ('h2', "Solid walls all at once", 'solide'),
 ('p', "With the grid on, a 3D model you add is already **{N:Solide (ne bouge pas)}**, with the **{N:Exacte}** shape: the wall stops the player, the door lets them through. So do its copies. With the grid off, it arrives as **{N:Décor (traversable)}**."),
 ('p', "Is your building already made? Set just one piece:"),
 ('ol', [
  "Tap a wall. In **{N:Réglages}**, section **{N:Comportement}**, tap **{N:Réglages...}**.",
  "Choose **{N:Solide (ne bouge pas)}**.",
  "At the top of the window, tap **{N:Appliquer aux pareils}**. All the walls made with this model take the same settings.",
 ]),
 ('img', 'grille_4.jpg', "The number tells how many other pieces will be set"),
 ('tip', "Do it again for each kind of piece: floor, door, window. This button also works in 2D. For a simple shape (cube, circle...), only pieces with the same colour and size are set."),

 ('h2', "If it does not work", 'souci'),
 ('ul', [
  "**I can't see the grid button**: it only exists in a 3D scene.",
  "**There is a gap between the pieces**: the cells are not the size of the piece. Tap the piece, then **{N:Comme l'objet}**.",
  "**The eraser leaves a piece**: it is locked. Remove the padlock in the list of objects.",
  "**The brush refuses a prefab**: use **{N:Dupliquer à côté}**.",
  "**You can't walk through the grass any more**: it arrived solid. Set it back to **{N:Décor (traversable)}**.",
 ]),

 ('h2', "Going further", 'plus'),
 ('p', "In **{N:Exemples}**, open the online project “Snap grid test”: a finished house and pieces to put together. Also read [Behaviour](guide:comportement) and [Prefab](guide:prefab)."),
]
