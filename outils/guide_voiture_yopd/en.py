TITRE = "Make a car you can drive in YopNext"
MENU = "Make a car (3D)"
SOUS_TITRE = "Guide · with screenshots"
DESCRIPTION = "A 3D car that accelerates, brakes, drifts and jumps in YopNext, without a single node: the controls, the 5 presets, the settings, your own 3D model."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from test build 282. The screenshots are in French."
PIED = "YopNext · Make a car (3D)"
BLOCS = [

 ('h2', "The ready-made car", 'prete'),
 ('ol', [
  "In a 3D scene, tap **{N:+ Ajouter...}**, then **{N:Voiture}**.",
  "Tap **{N:▶  Jouer}**. It drives **without a single node**, and the camera follows it.",
 ]),
 ('img', 'voiture_1.jpg', "The test project: the small truck, its controls and a speedometer"),

 ('h2', "Driving", 'conduire'),
 ('ul', [
  "**{N:Accélérer}**: it moves forward. **{N:Freiner}**: it brakes. Keep your finger on it: it reverses.",
  "**<** and **>**: it turns.",
  "**{N:Frein à main}** during a bend: it drifts.",
  "On PC: the arrow keys, and the space bar for the handbrake.",
 ]),
 ('img', 'voiture_2.jpg', "A bend with {N:Frein à main}: it slides and leaves tyre marks"),

 ('h2', "The settings", 'reglages'),
 ('p', "Choose the car. In **{N:Réglages}**, section **{N:Comportement}**, tap **{N:Réglages...}**."),
 ('img', 'voiture_3.jpg', "The {N:Voiture} way of moving and its settings"),
 ('ul', [
  "**{N:Commandes}**: **{N:Flèches et pédales}**, **{N:Joystick et pédales}**, **{N:Joystick seul}** (up = accelerate, down = brake) or **{N:Pencher l'appareil}**.",
  "**{N:Modèle}**: **{N:Petite voiture}**, **{N:Voiture de course}**, **{N:Tout-terrain}**, **{N:Camion}** or **{N:Kart}**. It fills in all six numbers at once.",
  "**{N:Adhérence (%)}**: the smaller the number, the more it slides.",
  "**{N:Suspension (%)}**: small number = soft, it sways. Big number = stiff.",
  "**{N:Braquage (°)}**: the bigger the number, the tighter it turns.",
  "**{N:Se remet sur ses roues}**: when it is upside down, it gets back up by itself after 2 seconds.",
 ]),
 ('tip', "Choose the preset first, then change the numbers: a new preset replaces them all."),

 ('h2', "With your own 3D model", 'modele'),
 ('ol', [
  "Import your model and place it in the scene.",
  "In **{N:Réglages}**, section **{N:Comportement}**, choose **{N:Voiture}**.",
 ]),
 ('p', "The wheels turn if they are separate parts whose name starts with `wheel` or `roue`. If not, the car still drives, but its wheels stay still."),

 ('h2', "A car without a player", 'seule'),
 ('p', "Set **{N:Commandes}** to **{N:Aucune}**: the car stays parked. To make it drive by itself, connect **{N:Au démarrage}** to the **{N:Avancer}** node: 5 = 5 metres per second, which is 18 km/h."),

 ('h2', "Sound, dust and speedometer", 'bruit'),
 ('ul', [
  "**{N:Son du moteur...}**: the engine noise, off at first. Read [Engine, dust and tyre marks](guide:objet#moteur).",
  "**{N:Poussière et traces...}**: already on for the ready-made car.",
  "**{N:Compteur de vitesse}**: add it to your HUD scene. It shows the speed of the object the camera follows.",
 ]),
 ('img', 'voiture_4.jpg', "It jumps off the ramp"),

 ('h2', "If it does not work", 'souci'),
 ('ul', [
  "**{N:Voiture} is not in the list**: it only exists in a 3D scene.",
  "**It goes backwards when I accelerate**: the front of your model is on the wrong side. Turn it around in a 3D program, or use another one.",
  "**It goes through a wall**: set the wall to **{N:Solide (ne bouge pas)}**.",
  "**The camera does not follow it**: in **{N:Réglages de la scène...}**, section **{N:Caméra}**, choose it in **{N:Suivre l'objet}**.",
  "**The car of an old project does not drift**: it is still a character. In **{N:Comportement}**, choose **{N:Voiture}**.",
 ]),

 ('h2', "Going further", 'plus'),
 ('p', "In **{N:Exemples}**, open the online project “Car test”: a ramp, a slalom, crates and bumps. Also read [Camera of a 3D scene](guide:camera-3d) and [Behaviour](guide:comportement)."),
]
