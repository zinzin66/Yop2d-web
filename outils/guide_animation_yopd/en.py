"""Guide "Create an animation" for YopNext, in English."""
TITRE = "Create an animation"
MENU = "Animation"
SOUS_TITRE = "Guide · cartoon-style frames, sprite sheets, moving objects"
DESCRIPTION = "With YopNext's Animation tool, you make a character walk from several images or a sprite sheet, and you move any object of the scene by dragging it with your finger. Nothing to write, with a preview inside the real scene."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from test version 248. The Animation tool works in 2D scenes. The screenshots are in French."
PIED = "YopNext · create an animation"
BLOCS = [
 ('h2', "Two kinds of animation", 'deux'),
 ('p', "To bring a game to life, you need two different things. YopNext puts them in **one single tool**:"),
 ('ul', [
  "**{N:Avec plusieurs images}**: like a cartoon. Drawings that are almost the same follow each other very quickly, and the character seems to walk. It walks **on the spot**.",
  "**{N:Faire bouger un objet}**: the object moves forward, turns, grows or disappears. You show where it must be at certain moments, and YopNext does the rest of the way.",
 ]),
 ('p', "And you can **mix both**: a penguin that walks with its feet while it crosses the screen (see step 5)."),

 ('h2', "1. Open the tool", 'ouvrir'),
 ('ol', [
  "Open a 2D project, then tap **{N:Outils}** in the top bar.",
  "Tap **{N:Animation...}**: the window opens and shows two cards.",
 ]),
 ('img', 'animation_1.jpg', "The two cards of the Animation tool"),
 ('p', "The **{N:Modifier une animation...}** button, below the cards, reopens an animation you have already made."),
 ('tip', "Do you want to bend the arms and legs of a character drawn in pieces? That is another tool: **{N:Outils}**, then **{N:Pantin...}**. And for a talking face, read [Animated portrait](guide:portrait)."),

 ('h2', "2. An animation with several images", 'images'),
 ('p', "Tap the **{N:Avec plusieurs images}** card, then follow these steps:"),
 ('ol', [
  "Give the animation a name (“walk”, “idle”, “jump”…) and give the character a name.",
  "Tap **{N:+ Images...}** and choose your drawings. If their names follow each other (walk_1, walk_2…), **{N:Toute la série}** takes them all at once. **{N:Importer...}** gets some from your device.",
  "The images line up at the bottom. Tap one to select it, then **{N:◀ Plus tôt}** or **{N:Plus tard ▶}** to move it, **{N:Dupliquer}** or **{N:Enlever}**.",
  "Set **{N:Images par seconde}**: a small number is slow, a big number is fast. Between 8 and 12, a walk already looks nice.",
  "Choose what happens **{N:À la fin}** (see just below).",
  "Tap **{N:Enregistrer}**, then **{N:Poser dans la scène}** if you want a new object that plays this animation.",
 ]),
 ('img', 'animation_2.jpg', "The penguin's walk: the preview in the middle, the images in order at the bottom"),
 ('tip', "Some names are magic: an animation named “walk” or “jump” plays **by itself** when the character walks or jumps, without any node."),
 ('p', "**{N:À la fin}** offers three choices:"),
 ('ul', [
  "**{N:En boucle}**: the animation starts again endlessly (walking, breathing).",
  "**{N:S'arrêter}**: it stays on the last image (falling, opening a chest).",
  "**{N:Aller-retour}**: it plays backwards, then forwards again (grass in the wind).",
 ]),

 ('h2', "3. Cut a sprite sheet", 'planche'),
 ('p', "On the Internet, all the drawings of a character are often stored **in one big image**: a sprite sheet. YopNext cuts it for you."),
 ('ol', [
  "In the screen of step 2, tap **{N:Découper une planche...}**, then choose the image.",
  "YopNext finds the number of **{N:Colonnes}** and **{N:Lignes}** by itself. If the grid is wrong, correct it with **–** and **+**. **{N:Trouver pour moi}** searches again.",
  "At first, only the first row is kept, because there is often one animation per row. Tap another row, or **{N:Toutes}** to keep the whole sheet.",
  "Tap a cell to keep it or remove it. Empty cells are already removed.",
  "Look at the preview, then tap **{N:Créer l'animation}**.",
 ]),
 ('img', 'animation_3.jpg', "A sheet with 6 columns and 2 rows, cut automatically. The first row is kept"),
 ('att', "A sheet must have a **transparent** background. If its background is white or coloured, YopNext still finds the cells, but the background will stay visible around the character."),

 ('h2', "4. Move an object", 'bouger'),
 ('p', "In the scene, tap the object you want to move, then **{N:Outils}**, **{N:Animation...}** and the **{N:Faire bouger un objet}** card. You can also choose it afterwards, in the list: on the right, **{N:Objets de la scène}** shows everything you have already placed (images, texts, buttons, particles…) and **{N:Images du projet}** shows your images."),
 ('img', 'animation_4.jpg', "The list to choose what moves: each object of the scene has its picture"),
 ('p', "Everything is based on **keys**. A key is a snapshot of the object at one moment: where it is, its size, its tilt. Between two keys, YopNext moves the object by itself."),
 ('ol', [
  "At the bottom is the timeline. The first key, at 0 seconds, is the start. The **red line** shows the moment you are at.",
  "Drag the red line to the moment you want, for example 1 second.",
  "**Drag the object** in the preview: a key is placed by itself at the red line.",
  "Move the red line further and move the object again: that is another key. The path is drawn in the preview.",
  "Tap **{N:▶ Lire}** to watch.",
  "Type a name, tap **{N:Enregistrer}**, then **{N:Poser dans la scène}**: the object will make this movement when the game starts.",
 ]),
 ('img', 'animation_5.jpg', "The penguin's path, in the real scene. The circles on the timeline are the keys"),
 ('p', "To change a key, tap its circle. You can drag this circle to make it earlier or later, or use the settings on the right:"),
 ('ul', [
  "**{N:Rotation}**: the object tilts or makes a full turn.",
  "**{N:Taille}**: it grows or shrinks. At the start, it always has the same size as in the scene.",
  "**{N:Transparence}**: it fades out or appears little by little.",
  "**{N:Départ en douceur}**: it starts slowly instead of leaving all at once.",
  "**{N:Retourner l'image}**: it looks the other way from this key on. Handy for a U-turn.",
  "**{N:Enlever la clé}**: the key disappears. The first one always stays.",
 ]),
 ('tip', "If the screen is small, **slide the right-hand menu upwards**: the **{N:Changer l'objet...}** button is at the very bottom. And **{N:Voir la scène} : {N:non}** hides the scenery when it gets in your way."),
 ('p', "On the left, **{N:En boucle}** repeats the movement endlessly, **{N:Durée}** sets its length, and **↶** goes back if you made a mistake. **↷** redoes what was undone (from test build 259)."),

 ('h2', "5. Walk while moving forward: image blocks", 'blocs'),
 ('p', "A character that slides without moving its feet looks odd. So you add its animation **inside** the movement:"),
 ('ol', [
  "Put the red line where it starts walking.",
  "Tap **{N:+ Images}** and choose an animation, for example “walk”. A block is placed below the timeline.",
  "Drag the block to move it. Pull its edges to make it longer: the animation repeats as long as the block lasts.",
  "Add other blocks after it: walk, jump, walk…",
 ]),
 ('p', "Tap a block to set its **{N:Vitesse}**, its **{N:Durée}**, or to use **{N:Changer l'animation...}**. Between two blocks, the character goes back to its normal animation."),
 ('tip', "The **Animation test** project, on YopNext's home page, **{N:Exemples}** tab, shows all of this: a penguin walks, jumps, turns around and comes back. Open its movement “promenade” with **{N:Modifier une animation...}** to see how it is made."),

 ('h2', "6. Start an animation with a node", 'noeuds'),
 ('p', "A movement placed in the scene starts by itself at the beginning of the game. To start it **at a precise moment**, use nodes:"),
 ('ul', [
  "**{N:Jouer l'animation nommée}**: type the name of your animation or of your movement. You can choose to play it **{N:Une fois}** or **{N:En boucle}**.",
  "**{N:Jouer le mouvement}** and **{N:Arrêter le mouvement}**: for the movements of step 4.",
 ]),
 ('p', "Example: a star spins when you tap it."),
 ('ol', [
  "With the tool, make a movement called “spin”: the star goes up a little, grows and makes a full turn. Set **{N:En boucle}** to “{N:non}”, then tap **{N:Enregistrer}**, without placing it in the scene.",
  "Open the nodes and add the event **{N:Au clic sur un objet}**, set to the star.",
  "Connect it to the node **{N:Jouer l'animation nommée}**, set to the star, with the name “spin”.",
  "Start the game and tap the star.",
 ]),
 ('att', "If the object has an animation **and** a movement with the same name, the node plays the animation. Give them different names."),

 ('h2', "Where are my animations?", 'ou'),
 ('p', "In the **{N:Assets}** window, **{N:Animations}** folder. Each animation is **a single line** there, even if it has twenty images. Tap it, then **{N:Modifier}**: the tool opens directly on it."),

 ('h2', "Some tips", 'conseils'),
 ('ul', [
  "**Fewer keys look better.** Two or three keys often give a smoother movement than ten.",
  "**For a loop without a jump**, the last key must look like the first one.",
  "**Your images must all have the same size**, otherwise the character shakes. A sheet cut by YopNext never has this problem.",
  "**For an enemy that paces back and forth**, you don't need keys: the **{N:Patrouille}** way of moving is enough.",
 ]),
]
