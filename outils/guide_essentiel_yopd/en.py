"""Fiche « L'essentiel à savoir » (YopNext), en anglais. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "YopNext essentials: files, units, positions"
MENU = "The essentials"
SOUS_TITRE = "A sheet to keep at hand"
DESCRIPTION = "The files YopNext can read (images, sounds, music, 3D, videos, fonts), the units (metres, seconds, degrees), the centre of the scene and of objects, the limits."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from test build 264."
PIED = "YopNext · The essentials"
BLOCS = [
 ('h2', "In 10 lines", 'resume'),
 ('ul', [
  "**Distances are in metres**, not in pixels. 100 pixels of an image = 1 metre.",
  "**The point 0 ; 0 is in the middle of the game screen**, not in a corner.",
  "**X goes to the right, Y goes up.** In 3D, Z goes into the distance.",
  "**The position of a 2D object is its centre.** In 3D, it is usually the bottom of the object, resting on the ground.",
  "**Time is in seconds**, speeds in metres per second, angles in degrees.",
  "**Images**: PNG, JPG or WebP.",
  "**Sounds and music**: OGG, WAV or MP3.",
  "**3D models**: GLB, GLTF, FBX, OBJ, VRM or STL, or a `.zip` of models.",
  "**Videos**: MP4 or WebM. **Fonts**: TTF or OTF.",
  "**A calculation starts with** `=`: `=score + 1`.",
 ]),

 ('h2', "The files YopNext can read", 'fichiers'),
 ('p', "You add them with **{N:Outils}** → **{N:Assets...}**: choose the right folder on the left, then tap **{N:Importer...}**. You can pick several at once."),
 ('table', ["What for", "Accepted files", "Good to know"], [
  ["Images", "`.png` `.jpg` `.webp` `.bmp`", "Folder **{N:Images}**. For a character, use a PNG: it keeps the transparent background."],
  ["2D animations", "The same as images", "Folder **{N:Animations}**. Several numbered images, or one sheet that the Animation tool cuts up."],
  ["Sounds", "`.ogg` `.wav` `.mp3`", "Folder **{N:Sons}**. For short noises: jump, coin, explosion."],
  ["Music", "`.ogg` `.wav` `.mp3`", "Folder **{N:Musiques}**. Music repeats by itself."],
  ["3D models", "`.glb` `.gltf` `.fbx` `.obj` `.vrm` `.stl` `.zip`", "Folder **{N:Modèles 3D}**. A model made of several files: choose them **all together**, or its `.zip`. YopNext turns it into a GLB by itself."],
  ["Videos", "`.mp4` `.webm`", "Folder **{N:Vidéos}**. They play on Android and in a web game, not on PC yet."],
  ["Fonts", "`.ttf` `.otf`", "Folder **{N:Polices}**. To change the letters of a text."],
  ["Scripts", "`.lua`", "Folder **{N:Scripts}**. Optional: nodes are enough."],
  ["Prefabs", "`.prefab`", "Folder **{N:Prefabs}**. Ready-made objects, built with YopNext."],
  ["3D terrains", "`.map3d`", "Folder **{N:Maps 3D}**. Landscapes built with YopNext."],
  ["A whole project", "`.zip`", "A shared YopNext project. It opens from the home screen."],
 ]),
 ('tip', "A file can weigh up to **50 MB**. An image larger than 2048 pixels is reduced to 2048 automatically."),

 ('h2', "My file is not in the list", 'refuses'),
 ('table', ["You have", "Do this instead"], [
  ["An animated `.gif`", "Only the first image is read. Turn it into several numbered PNG files."],
  ["`.svg`, `.psd`", "Save your drawing as a PNG from your drawing software."],
  ["`.blend`, `.dae`, `.3ds`, `.usdz`", "Open the model in Blender (free, on a computer) and export it as GLB."],
  ["`.m4a`, `.flac`, `.mid`", "Convert it to OGG or MP3."],
  ["`.mov`, `.avi`", "Convert the video to MP4."],
  ["A `.zip` full of images", "Unzip it first, then import the images."],
 ]),

 ('h2', "The units", 'unites'),
 ('table', ["What", "Unit", "Example"], [
  ["Position, distance, size", "metres", "2.5 = two and a half metres, or 250 pixels of an image"],
  ["Time", "seconds", "0.5 = half a second"],
  ["Speed", "metres per second", "4 = the starting speed of a character"],
  ["Jump height", "metres", "2.5 = the starting height"],
  ["Angle", "degrees", "90 = a quarter turn, 360 = a full turn"],
  ["Rotation speed", "degrees per second", "180 = one turn in 2 seconds"],
  ["Opacity, volume", "from 0 to 100 %", "0 = invisible or silent, 100 = normal"],
  ["Scale", "number of times", "1 = normal, 2 = twice as big, 0.5 = half"],
  ["Camera zoom", "number of times", "1 = normal, 2 = twice as close"],
  ["Gravity", "m/s²", "9.81 = as on Earth, 0 = everything floats"],
  ["Colour", "`#RRGGBB` code", "`#FF0000` = red, `#FFFFFF` = white"],
  ["Joystick, tilted device", "from -1 to 1", "-1 = fully left or down, 0 = at rest, 1 = fully right or up"],
 ]),

 ('h2', "The centre of the scene in 2D", 'centre'),
 ('img', 'essentiel_scene.png', "The yellow frame is what the player sees. Here: 1600 × 900, so 16 metres by 9"),
 ('ul', [
  "**X = 0 and Y = 0** is the middle of the yellow frame.",
  "**To the right, X increases**; to the left, it becomes negative.",
  "**Going up, Y increases**; going down, it becomes negative.",
  "These numbers are in the Inspector, on the **{N:Position}** line.",
 ]),
 ('table', ["{N:Taille de l'écran (toutes les scènes)}", "In metres", "X goes from", "Y goes from"], [
  ["1280 × 720", "12.8 × 7.2", "-6.4 to 6.4", "-3.6 to 3.6"],
  ["1600 × 900 (at the start)", "16 × 9", "-8 to 8", "-4.5 to 4.5"],
  ["1920 × 1080", "19.2 × 10.8", "-9.6 to 9.6", "-5.4 to 5.4"],
 ]),
 ('p', "For an upright game (portrait), swap the two numbers: 900 × 1600 gives 9 metres by 16. You choose this in **{N:Projet}** → **{N:Écran du jeu...}**."),
 ('tip', "To hide an object off screen, set X to 20: that is outside with all three sizes."),

 ('h2', "The centre of an object and the angles", 'objet'),
 ('img', 'essentiel_objets.png', "On the left, the centre of a 2D object. On the right, the direction of angles"),
 ('ul', [
  "**In 2D, the position is that of the centre** of the object, not of its corner. It turns and grows around this point.",
  "**0° faces right, 90° faces up.** A positive angle turns anticlockwise.",
  "**To touch the edge**, think of half the object: 2 metres wide, it touches the right edge (X = 8) when its X is 7.",
  "**To rest it on a floor**, add half its height to the height of the top of the floor.",
 ]),

 ('h2', "Positions in 3D", '3d'),
 ('img', 'essentiel_3d.png', "X to the right, Y up, Z into the distance. The red dot: the position of the cube, at the bottom"),
 ('ul', [
  "**X**: left and right. **Y**: the height. **Z**: into the distance (plus) or towards us (minus).",
  "**The ground is at height 0.**",
  "**A YopNext cube, ball or cylinder** has its position at the bottom: at height 0, it rests on the ground.",
  "**A GLB model** keeps the origin point chosen by its author, often between the feet. 1 unit in the file = 1 metre.",
  "**In the Inspector**, **{N:Position}** shows X and Z. You change the height with the green arrow.",
  "**In nodes** such as **{N:Placer à}** or **{N:Déplacer de}**, the second number is Z in 3D. For the height, there is **{N:Hauteur (3D)}**.",
  "**In 3D, an object turns on itself** like a spinning top. Seen from above, a positive angle turns clockwise.",
 ]),

 ('h2', "What size for my images?", 'taille-images'),
 ('table', ["For", "Suggested size", "In the game"], [
  ["A full-screen background", "1600 × 900, or 1920 × 1080", "16 × 9 m, or 19.2 × 10.8 m"],
  ["A character", "200 to 400 pixels high", "2 to 4 m"],
  ["A coin, a small object", "100 pixels", "1 m"],
 ]),
 ('ul', [
  "**When you place an image**, YopNext first makes it 1.5 metres long, so that it fits on the screen. Then change **{N:Largeur, hauteur}** in the Inspector.",
  "**An image that is too small becomes blurry** when you enlarge it. It is better to draw a little too big. For pixel art, turn on **{N:Pixels nets}**: [see the Retouch guide](guide:retouche).",
  "**Keep images reasonable**: many very large images fill up the memory of the player's phone.",
 ]),

 ('h2', "What goes in front?", 'devant'),
 ('p', "In 2D, the **Z** of the Inspector is not a distance: it is the display order. **The largest Z goes in front.** For example, set the background to 0 and the hero to 10. In 3D, it is the real place of the objects that counts."),

 ('h2', "Writing a value in a node", 'valeurs'),
 ('ul', [
  "**A number**: `12`, `2.5` or `-3`. A comma works too: `2,5`.",
  "**A calculation** starts with `=`: `=score * 2`.",
  "**A value inside a text** goes between curly brackets: `{score}` shows the score.",
  "**Yes or no** in a calculation is written `yes` or `no`.",
  "**Counting starts at 1**: the first item of a list is number 1.",
  "**A random number**: `=random(1, 6)` gives 1, 2, 3, 4, 5 or 6.",
  "**The words of calculations are in English** in every language. They are all in **{N:Outils}** → **{N:Formules (aide)...}**.",
 ]),
 ('tip', "You do not have to write calculations: tap the small green diamond ◆ of a box to plug a green node into it."),

 ('h2', "The limits", 'limites'),
 ('table', ["What", "At most"], [
  ["Weight of an imported file", "50 MB"],
  ["Files imported at once", "200"],
  ["Objects in a scene", "3000 (far fewer if you want the game to stay smooth)"],
  ["Nodes in a scene", "3000"],
  ["Triangles in a 3D model", "300,000 (fewer than 20,000 suggested for a character)"],
  ["Animations in a 3D model", "200"],
  ["Videos playing at the same time", "4"],
  ["Music playing at the same time", "1 (sounds can mix together)"],
 ]),

 ('h2', "What YopNext makes", 'exports'),
 ('table', ["File", "Who it is for"], [
  ["`.apk`", "A game to install on Android 8 or later. It is made with YopNext on Android."],
  ["`.html`", "A game in a single file, which opens in a browser."],
  ["`.exe`", "A game for Windows 10 or 11. It is made with YopNext on PC."],
  ["`.zip`", "Your project, to keep it safe or give it to someone who has YopNext."],
 ]),
 ('p', "Everything is in the **{N:Projet}** menu: see [The Project menu](guide:projet)."),

 ('h2', "Keyboard keys in a game", 'clavier'),
 ('p', "On a PC, these keys replace the on-screen buttons:"),
 ('ul', [
  "**Arrows**: left, right and joystick.",
  "**Space**: the Jump button.",
  "**Enter**: the Action button.",
 ]),

 ('h2', "If it does not work", 'souci'),
 ('ul', [
  "**My object has vanished**: perhaps you wrote pixels. X = 500 means 500 metres to the right! Set **{N:Position}** back to 0 and 0.",
  "**My object goes down instead of up**: in YopNext, going up means Y increases.",
  "**My object is far too fast**: a speed of 200 means 200 metres per second. Try 4.",
  "**My 3D model is refused**: read YopNext's message. Often, one of the model's files is missing, or the model is too heavy or compressed.",
  "**My 3D model is all white or grey**: its images were probably missing. Import it again and choose its images too, or its `.zip`.",
  "**My image has a white background**: a JPG has no transparency. Use a PNG.",
 ]),

 ('h2', "Going further", 'plus'),
 ('p', "For your first nodes, read [The basics with nodes](guide:bases). For every box of the Inspector, read [Object settings](guide:objet). For images that move, read [Create an animation](guide:animation)."),
]
