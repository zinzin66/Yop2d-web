"""Guide « Réglages de la scène » (YopNext), en anglais. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Scene settings in YopNext"
MENU = "Scene settings"
SOUS_TITRE = "Guide · with screenshots"
DESCRIPTION = "The “Scene settings” window of YopNext: frames per second, a camera that follows the hero, background, sky, gravity, music and image style, without a single node."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from test build 254. The screenshots are in English."
PIED = "YopNext · Scene settings"
BLOCS = [
 ('h2', "What it is for", 'but'),
 ('p', "This window sets what concerns **the whole scene** rather than one object: the camera, the background, gravity, music, the colours of the image."),

 ('h2', "Open the window", 'ouvrir'),
 ('ol', [
  "In the **{N:Réglages}** window, on the right, tap **{N:Réglages de la scène...}** near the top. The button is there even when no object is selected.",
  "Tap one of the 5 tabs: **{N:Affichage}**, **{N:Caméra}**, **{N:Ambiance}**, **{N:Physique, son}** or **{N:Image}**.",
 ]),
 ('img', 'scene_1.jpg', "The {N:Réglages de la scène...} button is just below the object's name and tag"),
 ('tip', "This is how the scene **starts**. A node can change it later during the game, and the node wins."),

 ('h2', "{N:Affichage}", 'affichage'),
 ('p', "Careful: this tab applies to **the whole game**, the others only to the open scene."),
 ('img', 'scene_2.jpg', "The {N:Affichage} tab"),
 ('ul', [
  "**{N:Images par seconde}**: **{N:Maximum}** for the smoothest result, 60 or 30 to use less battery.",
  "**{N:Montrer les images par seconde}**: a small counter during the game, handy to see whether it slows down.",
  "**{N:Le joueur peut changer la qualité}**: a gear appears during the game, and players choose for themselves.",
  "**{N:Qualité 3D}** (in 3D): with **{N:Automatique}**, quality goes down by itself if the device struggles.",
 ]),

 ('h2', "{N:Caméra}", 'camera'),
 ('p', "To make the camera follow your hero, pick it in **{N:Suivre l'objet}**. That is all."),
 ('img', 'scene_3.jpg', "The {N:Caméra} tab of a 2D scene"),
 ('img', 'scene_6.jpg', "The {N:Caméra} tab of a 3D scene"),
 ('ul', [
  "**{N:Vue}** (in 3D): **{N:Comme dans l'éditeur}**, **{N:Derrière lui}**, **{N:Dans ses yeux}** or **{N:De dessus}**. You must first pick an object to follow.",
  "**{N:Champ de vision}** (in 3D): a large number shows more scenery, a small one zooms in.",
  "**{N:Distance de vue}** (in 3D): beyond it, the scenery is no longer drawn.",
  "**{N:Garder la vue actuelle}** (in 3D): the game will always start from the view you have in the editor right now.",
 ]),
 ('p', "To learn all about the 4 views, read [Camera of a 3D scene](guide:camera-3d)."),

 ('h2', "{N:Ambiance}", 'ambiance'),
 ('p', "**In 2D** there is a single setting: **{N:Fond pendant le jeu}**. Tap **{N:Changer}** to pick a colour other than black. You will see it when you start the game."),
 ('p', "**In 3D**, first pick a sky from the thumbnails: light and fog adjust to it by themselves. Then you can fine-tune:"),
 ('img', 'scene_7.jpg', "The {N:Ambiance} tab of a 3D scene"),
 ('ul', [
  "**{N:Ciel}**: the colour of the sky, if you chose **{N:Couleur unie}**.",
  "**{N:Lumière générale}**: the light in shaded areas.",
  "**{N:Brouillard}**: from **{N:Aucun}** to thick.",
  "**{N:Soleil}**: its height, direction and strength. Low on the horizon, it casts long shadows.",
 ]),

 ('h2', "{N:Physique, son}", 'physique'),
 ('p', "Here you set how objects fall and what is heard."),
 ('img', 'scene_4.jpg', "The {N:Physique, son} tab"),
 ('ul', [
  "**{N:Gravité}**: the larger the number, the faster everything falls. 0 = everything floats.",
  "**{N:Musique}**: a piece of music from your Assets, **{N:Silence}**, or **{N:Rien ne change}** to keep the one from the previous scene.",
  "**{N:Volume}**: the volume of the music.",
 ]),

 ('h2', "{N:Image}", 'image'),
 ('p', "This tab changes the colours of the whole image, like in films. Start with **{N:Style tout prêt}**, for example **{N:Cinéma}** or **{N:Rêve}**, then adjust the sliders if you like."),
 ('img', 'scene_5.jpg', "The {N:Image} tab and its first page, {N:Couleurs et netteté}"),
 ('ul', [
  "**{N:Bords lissés}**: the edges of objects look less jagged.",
  "**{N:Exposition}**: the image is lighter or darker.",
  "**{N:Saturation}**: 100 = normal, 0 = black and white.",
  "**{N:Température}**: cold colours on the left, warm colours on the right.",
  "**{N:Lumières et objectif}**: the second page, with glowing lights, dark corners, grain and motion blur (only visible during the game).",
 ]),
 ('tip', "To remove everything at once, choose the **{N:Aucun effet}** style."),

 ('h2', "If it does not work", 'souci'),
 ('ul', [
  "**The camera does not follow the hero**: **{N:Suivre l'objet}** is still set to **{N:Aucun}**, or a node changes the camera.",
  "**The background stays black during the game**: in 2D, change **{N:Fond pendant le jeu}** in the **{N:Ambiance}** tab.",
  "**The music cannot be heard**: check **{N:Musique}** and **{N:Volume}**, then the sound of the device.",
  "**The game is slow**: choose the **{N:Aucun effet}** style, and in 3D set **{N:Qualité 3D}** to **{N:Basse}**.",
 ]),

 ('h2', "Going further", 'plus'),
 ('p', "To set up a single object, read [An object's behaviour](guide:comportement). To compose your own music, read [Create music](guide:musique)."),
]
