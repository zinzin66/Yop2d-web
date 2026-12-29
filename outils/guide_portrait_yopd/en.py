"""Guide « Portrait animé » (YopNext), in English (same blocks as fr.py)."""
TITRE = "The animated portrait: a picture that blinks and talks"
MENU = "Animated portrait"
SOUS_TITRE = "Guide · with a video and screenshots"
DESCRIPTION = "In YopNext, a single picture of a character seen from the front becomes a living portrait: it blinks, breathes, tilts its head and talks. You outline the head, the eyes and the mouth with your finger."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from test build 210. The video and the screenshots come from test build 211, in French."
PIED = "YopNext · the animated portrait"
BLOCS = [
 ('h2', "What we are going to do", 'but'),
 ('p', "With **a single picture** of a character, YopNext makes a living portrait: it **blinks**, **breathes**, **tilts its head** and **talks** (its mouth opens and closes). You only show YopNext where the head, the eyes, the mouth and the neck are."),
 ('video', 'k1eGkgPxdeE', "The video: making an animated portrait from start to finish"),
 ('tip', "Choose a picture where the character is **seen from the front**, eyes wide open. With a transparent background, the result is cleaner."),

 ('h2', "1. Import the character's picture", 'image'),
 ('ol', [
  "Open the **{N:Assets}**, then the **{N:Images}** folder.",
  "Tap **{N:Importer...}** and choose the picture on your tablet.",
 ]),
 ('img', 'portrait_1.jpg', "The picture “femme1” in the {N:Images} folder"),

 ('h2', "2. Open the Animated portrait tool", 'ouvrir'),
 ('ol', [
  "Still in the {N:Assets}, scroll down to the **{N:Portraits}** folder.",
  "Tap **{N:Créer}**.",
 ]),
 ('img', 'portrait_2.jpg', "The {N:Portraits} folder, still empty, and the {N:Créer} button"),
 ('p', "You can also open the tool with **{N:Outils}** → **{N:Portrait animé...}**. To change a portrait you already made: pick it in {N:Portraits}, then tap **{N:Modifier}**."),

 ('h2', "3. Choose the picture and give a name", 'choisir'),
 ('ol', [
  "Tap **{N:Image...}**: the project's pictures show as thumbnails. Tap yours.",
  "Type a **{N:Nom}** (here “Portrait”).",
 ]),
 ('img', 'portrait_3.jpg', "The {N:Portrait animé} tool: buttons on the left, the 5 parts at the top, the toolbar at the bottom"),
 ('p', "At the top, five tabs: **{N:Tête}**, **{N:Œil gauche}**, **{N:Œil droit}**, **{N:Bouche}** and **{N:Cou}**. A tick ✓ appears when a part is done."),

 ('h2', "4. Outline the head, the eyes and the mouth", 'entourer'),
 ('p', "Start with the **{N:Tête}** tab. The toolbar at the bottom is used to draw the outline:"),
 ('ul', [
  "**{N:Points (outil)|Points}**: tap the picture to place a point. Drag a point to adjust it. Drag a **small circle** (in the middle of a side) to add a point.",
  "**{N:Entourer}**: go around the part with your finger, in one stroke.",
  "**{N:Main}**: move the picture without drawing anything.",
  "**{N:Bouger}**: slide a whole part at once (a misplaced eye, for example).",
  "**{N:Enlever}**: tap a point without moving, it turns white; {N:Enlever} deletes it.",
  "**↶** and **↷** undo or redo, as many times as you need (from test build 259). **{N:Tout voir}**: shows the whole picture.",
 ]),
 ('tip', "To **zoom**, spread two fingers on the picture, whatever tool is chosen. Nothing is drawn while you zoom."),
 ('img', 'portrait_4.jpg', "The outline of the left eye, as points: the white point is selected, {N:Enlever} is ready"),
 ('p', "Once the head is outlined, YopNext places the eyes and the mouth **by itself** a first time (the **{N:Trouver pour moi}** button does the same). Check each tab and fix what is misplaced. Tap an eye or the mouth on the picture to jump straight to that part."),
 ('att', "Outline the head **wide**, with its hair: a lock that sticks out of the outline stays still when the head tilts."),
 ('img', 'portrait_5.jpg', "All the parts are done: every tab has its tick ✓"),
 ('p', "Last tab, **{N:Cou}**: a yellow point sits under the chin. The head tilts around it. Drag it if needed."),

 ('h2', "5. Try, save, place in the scene", 'finir'),
 ('ul', [
  "**{N:Essayer}**: the portrait comes to life (blinks, breathing, head tilting). **{N:Retoucher}** goes back to the outline.",
  "**{N:Parler}**: the mouth opens and closes, to check the mouth.",
  "**{N:Enregistrer}**: the portrait goes into the {N:Portraits} folder of the {N:Assets}.",
  "**{N:Poser dans la scène}**: a **{N:Portrait}** object appears in the scene, already animated.",
 ]),
 ('tip', "The portrait is a single file, with its picture: it leaves with your exported game by itself."),

 ('h2', "6. Make it talk with nodes", 'noeuds'),
 ('p', "Without doing anything, the portrait blinks, breathes and tilts its head from time to time. To go further, two nodes:"),
 ('ul', [
  "**{N:Faire parler (portrait)}**: the mouth moves for the chosen number of seconds (0 = it stops talking).",
  "**{N:Pencher la tête (portrait)}**: {N:À gauche}, {N:À droite}, {N:Tout droit} or {N:Toute seule}.",
 ]),
 ('p', "For example: **{N:Au démarrage}** → **{N:Faire parler (portrait)}** for 3 seconds, while a text shows."),

 ('h2', "To go further", 'plus'),
 ('p', "A portrait is perfect for stories: read [Novel mode](guide:novel) to build a story made of cards."),
]
