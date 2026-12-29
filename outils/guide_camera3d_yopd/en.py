"""Guide « Caméra d'une scène 3D » (YopNext), langue : en. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Set the camera of a 3D scene in YopNext"
MENU = "Camera of a 3D scene"
SOUS_TITRE = "Guide · with screenshots"
DESCRIPTION = "Choose the view of a 3D game in YopNext: behind the hero, through its eyes, from above or as in the editor, without any node."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from test build 254. The screenshots are in French."
PIED = "YopNext · Camera of a 3D scene"
BLOCS = [
 ('h2', "What it is for", 'but'),
 ('p', "You choose how the player sees your 3D game: behind the hero, through its eyes, from above... You need **no node**."),

 ('h2', "Open the window", 'ouvrir'),
 ('img', 'camera3d_1.jpg', "The {N:Réglages de la scène...} button is on the right, under the object's tag"),
 ('ol', [
  "In the **{N:Réglages}** window, on the right, tap **{N:Réglages de la scène...}**, then the **{N:Caméra}** tab.",
  "In **{N:Suivre l'objet}**, pick your hero or your car.",
  "In **{N:Vue}**, pick one of the 4 views, then start the game to see it.",
 ]),

 ('h2', "The 4 views", 'vues'),
 ('ul', [
  "**{N:Comme dans l'éditeur}**: the camera keeps the angle you have in the editor and follows the object.",
  "**{N:Derrière lui}**: the camera stays at its back and turns with it. Handy for a race or an adventure.",
  "**{N:Dans ses yeux}**: you see what it sees. Handy for exploring or for a shooting game.",
  "**{N:De dessus}**: the camera looks at the ground, right above it. Handy for a maze.",
 ]),
 ('img', 'camera3d_3.jpg', "The {N:Vue} menu and its 4 choices"),
 ('tip', "Try them one by one and keep the one you like. The distance adapts by itself to the size of the object."),

 ('h2', "See wider or further", 'champ'),
 ('img', 'camera3d_2.jpg', "The {N:Caméra} tab of a 3D scene"),
 ('ul', [
  "**{N:Champ de vision}**: a large number shows more scenery, a small one zooms in. At the start: 50°.",
  "**{N:Distance de vue}**: beyond it, the scenery is no longer drawn. A small number can make the game smoother. At the start: 300 m.",
 ]),

 ('h2', "Choose the starting view", 'depart'),
 ('p', "These buttons are useful when **{N:Suivre l'objet}** is on **{N:Aucun}**, or with the **{N:Comme dans l'éditeur}** view. Without them, the game starts from the view you have in the editor when you tap Play."),
 ('ul', [
  "**{N:Garder la vue actuelle}**: first place the view as you like in the scene. The game will always start from there.",
  "**{N:Revoir la vue gardée}**: the editor goes back to that view.",
  "**{N:Oublier la vue gardée}**: the game starts from the editor view again.",
 ]),

 ('h2', "Change the view during the game", 'jeu'),
 ('p', "The **{N:Vue de la caméra (3D)}** node changes the view whenever you want, for example when a button is tapped. It has the same choices; **{N:Vue normale}** puts the camera back as in the editor."),

 ('h2', "Turn the camera with a finger", 'doigt'),
 ('p', "From test 278 on: one thumb makes the hero walk, the other turns the camera around them."),
 ('ol', [
  "In the **{N:Caméra}** tab, tick **{N:Tourner la caméra au doigt}**.",
  "Start the game: one thumb on the joystick, the other slides anywhere else on the screen.",
 ]),
 ('img', 'camera3d_4.jpg', "One thumb on the joystick, the other sliding: the camera turns around the knight"),
 ('ul', [
  "**The camera always follows the hero**, and the joystick takes them where the camera is looking.",
  "**Views that work**: **{N:Comme dans l'éditeur}**, **{N:Derrière lui}** and **{N:Dans ses yeux}**. With **{N:De dessus}**, the finger turns nothing.",
  "**Near a solid wall**, the camera moves closer or rises above the hero. An object that is not solid does not stop it.",
  "**During the game**: the **{N:Caméra au doigt}** node, with the **{N:Autour du héros (3D)}** choice, turns it on whenever you want; **{N:Non}** turns it off.",
 ]),

 ('h2', "A camera that breathes", 'respiration'),
 ('p', "In a horror game, the view can gently go up and down, like breathing. With the **{N:Dans ses yeux}** view, the camera is at the height of the hero's eyes: if the hero grows a tiny bit, the view goes up."),
 ('img', 'camera3d/{langue}/respiration.png', "The hero grows for 2 seconds, then returns to normal size"),
 ('ul', [
  "**{N:Répéter toutes les}**: `4` seconds, and `0` times so it never stops. Connect its **{N:chaque}** output. The first breath starts after 4 seconds.",
  "**{N:Grandir en douceur}**: choose your hero. Size `1.05` to go up, then `1` to come back down. More subtle: `1.02`. Stronger: `1.08`.",
  "For a hero out of breath, use `2` seconds in **{N:Répéter toutes les}** and `1` second in the three other nodes. Keep this rule: **{N:Répéter toutes les}** lasts twice as long as the others.",
 ]),
 ('tip', "For a scary moment, add the **{N:Tremblement}** node: it is a jolt, not a gentle movement. No node tilts the camera yet."),

 ('h2', "If it does not work", 'souci'),
 ('ul', [
  "**The chosen view changes nothing**: **{N:Suivre l'objet}** is still on **{N:Aucun}**.",
  "**Nothing moves in the editor**: that is normal, you only see the chosen view when the game is running.",
  "**The view changes by itself in the game**: a camera node runs after this setting, and the node wins.",
  "**The scenery disappears in the distance**: raise **{N:Distance de vue}**, and also check the fog in the **{N:Ambiance}** tab.",
 ]),

 ('h2', "Going further", 'plus'),
 ('p', "For the sky, the sun and the fog, read [Scene settings](guide:scene). To make your hero move, read [An object's behaviour](guide:comportement)."),
]
