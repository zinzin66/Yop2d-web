"""Guide « Bouger, tourner, pencher (3D) » (YopNext), langue : en. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Move, turn and tilt a 3D object in YopNext"
MENU = "Move, turn, tilt (3D)"
SOUS_TITRE = "Guide · with screenshots"
DESCRIPTION = "The small toolbar for 3D objects in YopNext: move, turn, tilt, resize, put on the ground. Make a slide, a roof or a barrel lying down."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from test build 280. The screenshots are in French."
PIED = "YopNext · Move, turn, tilt (3D)"
BLOCS = [
 ('h2', "What it is for", 'but'),
 ('p', "In a 3D scene, a small toolbar appears as soon as you tap an object. Use it to move, turn, tilt and resize the object: a slide, a roof, a barrel lying down."),
 ('img', 'bandeau_1.jpg', "The toolbar, at the top: here, the slide is chosen"),

 ('h2', "The toolbar buttons", 'boutons'),
 ('ul', [
  "**{N:Bouger}**: an arrow moves the object in one direction only. The yellow ring turns it.",
  "**{N:Tourner}**: the **yellow** ring turns the object, the **red** one tilts it forward or backward, the **blue** one to the left or right.",
  "**{N:Taille}**: a coloured cube stretches the object in one direction only. The white cube makes everything bigger.",
  "**{N:Au sol (bandeau)|Au sol}**: puts the object on the ground, even when it is tilted.",
  "**{N:Droit (bandeau)|Droit}**: the object is no longer tilted.",
  "**X**: closes the toolbar, and no object is chosen any more. Handy when there is no empty space left to tap.",
 ]),
 ('img', 'bandeau_3.jpg', "With {N:Taille}: three coloured cubes, and the white cube in the middle"),
 ('tip', "Is the toolbar in your way? Drag it by its handle, the 3 small lines on the left. YopNext remembers its place."),

 ('h2', "Make a slide", 'pencher'),
 ('ol', [
  "With **{N:+ Ajouter...}**, add a **{N:Cube}**. With **{N:Taille}**, stretch it into a plank.",
  "Tap **{N:Tourner}** and drag the red ring. The angle is shown and snaps every 15°.",
  "Tap **{N:Bouger}** and raise the plank with the green arrow.",
  "In **{N:Réglages}**, section **{N:Comportement}**, choose **{N:Solide (ne bouge pas)}**.",
  "Add a **{N:Boule}** above it, set to **{N:Tombe (gravité)}**. Start the game: it rolls all the way down.",
 ]),
 ('img', 'bandeau_2.jpg', "The plank is tilted by 30° with the red ring"),

 ('h2', "An exact angle", 'angle'),
 ('p', "In **{N:Réglages}**, section **{N:Place}**, there are three lines: **{N:Rotation (degrés)}**, **{N:Pencher en avant / en arrière}** and **{N:Pencher à gauche / à droite}**. Type a number or drag the slider."),
 ('img', 'bandeau_4.jpg', "A roof: one side tilted by 35, the other by -35"),

 ('h2', "Tilt during the game", 'jeu'),
 ('p', "The **{N:Pencher un objet (3D)}** node tilts an object while the game is running: a drawbridge, a trapdoor, a seesaw. You need YopNext test 281 or later."),
 ('ul', [
  "**{N:En avant}**, **{N:En arrière}**, **{N:À gauche}**, **{N:À droite}**: the direction. **{N:Tout droit}** puts the object upright again.",
  "**{N:Angle (°)}**: the same number as in **{N:Réglages}**. **{N:Secondes}**: how long the move takes; 0 = at once.",
  "**{N:Ce qui ne bouge pas}**: **{N:Milieu (bascule)}** for a plank, **{N:Bas (pont-levis)}** for a bridge, **{N:Haut (trappe)}** for a trapdoor.",
 ]),
 ('img', 'bandeau_5.jpg', "The knight walks on the yellow slab: the bridge comes down"),
 ('tip', "Whatever stands on it follows the move. To close it again, add a second node set to {N:Tout droit}."),

 ('h2', "If it does not work", 'souci'),
 ('ul', [
  "**I can't see the toolbar**: it only exists in a 3D scene, with an object chosen. If **{N:Pinceau}** or another grid tool is on, put it away.",
  "**The buttons are grey**: the object is locked, or **{N:Déplacer}** is off at the top of the screen.",
  "**No red or blue ring**: an object set to **{N:Personnage (joystick, saut)}** or **{N:Patrouille}** always stands upright.",
  "**The ball goes through the plank**: the plank is not **{N:Solide (ne bouge pas)}**.",
  "**The node does not tilt the object**: a {N:Personnage (joystick, saut)} or a {N:Patrouille} always stands upright, in the game too.",
 ]),

 ('h2', "Going further", 'plus'),
 ('p', "In **{N:Exemples}**, open the online project “Tilt test”: a slide, a plank to tilt and a roof to finish. And “Drawbridge test”: a bridge, a trapdoor and a seesaw that move during the game. Also read [Building with the grid](guide:grille) and [Behaviour](guide:comportement)."),
]
