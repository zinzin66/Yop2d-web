"""Guide « Prendre, tenir et lancer un objet » (YopNext), langue : en. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Pick up, hold and throw an object in YopNext"
MENU = "Pick up and throw an object"
SOUS_TITRE = "Guide · with pictures"
DESCRIPTION = "Pick up an object, hold it in the hand and lob it in YopNext, in 2D, in 3D and in first person, with pictures of the nodes."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from build 280."
PIED = "YopNext · Pick up and throw an object"
BLOCS = [
 ('p', "The hero touches a ball: he picks it up. The player taps a button: the ball flies away. The method is the same in 2D and in 3D."),
 ('img', 'prendre_1.jpg', "In 2D: the ball in the hand, then thrown"),

 ('h2', "Prepare the objects", 'objets'),
 ('p', "The trick: we use **three balls**, and the player thinks there is only one."),
 ('ul', [
  "**ball**: the one to pick up. Write `ball` in its **{N:Tag}** box.",
  "**held ball**: place it where the hero should hold it, right next to him.",
  "**ball to throw**: put it on the ground, far from the game. In **{N:Comportement}**, choose **{N:Tombe (gravité)}**. Do not give it a tag.",
 ]),
 ('p', "Also create a [variable](guide:variables) called `holding`, starting at `0`. `0` = the hand is empty, `1` = the hero holds the ball."),
 ('p', "When the game starts, the held ball attaches to the hero and hides:"),
 ('img', 'prendre/{langue}/debut.png', "The ball will follow the hero everywhere"),

 ('h2', "Pick up", 'ramasser'),
 ('p', "The hero touches the ball: it disappears, and the one in his hand appears."),
 ('img', 'prendre/{langue}/ramasser.png', "**{N:Si variable}**: he takes nothing if his hand is already full"),
 ('p', "In **{N:Détruire}**, choose **{N:L'objet concerné}**: it is the ball he touched. So you can place several balls with the same tag."),

 ('h2', "Throw in 2D", 'lancer-2d'),
 ('img', 'prendre/{langue}/lancer_2d.png', "A copy of the ball flies in front of the hero, and rises a little"),
 ('ul', [
  "**{N:Bouton appuyé}**: YopNext adds the **{N:Action}** button to the screen by itself. To change it, read [Buttons and interface](guide:interface#hud).",
  "**{N:Tirer}**: the higher the speed, the further the ball goes.",
  "**{N:Pousser (angle, force)}**: `90` = upwards. The stronger the push, the higher the ball rises. For a straight throw, remove this node.",
  "**{N:Attendre}** then **{N:Donner un tag}**: after half a second, the ball can be picked up again.",
 ]),

 ('h2', "Throw in 3D", 'lancer-3d'),
 ('p', "It is the same chain, with two different nodes:"),
 ('img', 'prendre/{langue}/lancer_3d.png', "The copy appears in the hand, then it is thrown"),
 ('ul', [
  "**{N:Faire apparaître}**: the copy starts from the held ball.",
  "**{N:Régler la vitesse (3D)}**: **{N:Devant}** = the distance, **{N:Vers le haut}** = the lob. For a straight throw, set upwards to `0` or `1`.",
 ]),
 ('att', "In 3D, give the held ball the same **{N:Rotation (degrés)}** as the hero. Otherwise, the ball goes sideways or backwards."),

 ('h2', "See the object in first person", 'yeux'),
 ('p', "In [Scene settings, Camera tab](guide:camera-3d#vues), follow your hero and choose the **{N:Dans ses yeux}** view."),
 ('img', 'prendre_2.jpg', "In 3D, through the hero's eyes: the ball in the hand, then thrown"),
 ('p', "Then adjust the held ball. It keeps this look during the whole game:"),
 ('ul', [
  "**{N:Position}**: place it in front of the hero, a little to the side. For the height, drag the green arrow.",
  "**{N:Rotation (degrés)}**: turn it. To tilt it, read [Move, turn, tilt](guide:bandeau).",
  "**{N:Taille (%)}** for a model, or the three sizes for a shape.",
 ]),
 ('tip', "Play the game to check, then correct. With a character, you often have to place the object quite far in front of him, about 3 metres: closer than that, the camera does not see it."),
 ('p', "Does your object need a different angle from the hero, like a sword? Add a small cube, turned like the hero. Attach it and hide it when the game starts, too. Then choose this cube in **{N:Faire apparaître}**, instead of the held ball."),

 ('h2', "Hide the hero's body", 'corps'),
 ('p', "With the **{N:Dans ses yeux}** view, you normally do not see the body. If it still gets in the way, make it transparent:"),
 ('img', 'prendre/{langue}/corps.png', "The hero is invisible, but he can still pick things up"),
 ('p', "To remove his shadow too, untick **{N:Fait de l'ombre}** in his settings."),
 ('att', "Do not use **{N:Cacher}** on the hero: a hidden object no longer touches anything, so he could not pick anything up."),

 ('h2', "If it does not work", 'souci'),
 ('ul', [
  "**He picks nothing up**: check that the tag is written the same way on the ball and in the node.",
  "**He takes the ball back as soon as he throws it**: the ball to throw must not have a tag, and you need the **{N:Attendre}** node.",
  "**The ball stays in the air**: give the ball to throw the **{N:Tombe (gravité)}** behaviour.",
  "**The held ball cannot be seen**: move it a little further in front of the hero.",
 ]),
]
