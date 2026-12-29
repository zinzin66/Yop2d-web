"""Guide "Retouching an image" (YopNext), in English. Formatting: see outils/generer_yopd.py."""
TITRE = "Retouching an image in YopNext"
MENU = "Retouch"
SOUS_TITRE = "Guide · with screenshots"
DESCRIPTION = "In YopNext, the Retouch tool fixes small flaws in an image without leaving the engine: erase a stray line, make a background transparent, repaint a detail, crop, flip, brighten. You can also draw pixel art in it, frame by frame."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from test build 279. The screenshots are in French."
PIED = "YopNext · the Retouch tool"
BLOCS = [
 ('h2', "What it is for", 'but'),
 ('p', "An imported image often has a **small flaw**: a stray line, a white background hiding the scenery, empty space around the character, colours that are too dark. The **{N:Retouche}** tool fixes it **inside YopNext**, with your finger, without any drawing software."),
 ('img', 'retouche_1.jpg', "The {N:Retouche} tool: the image on the left, the bar of 8 tools lying on it, the settings on the right"),
 ('tip', "The grey checkerboard behind the image is not part of the image: it shows what is **transparent**. In the game, the scenery will show through there."),

 ('h2', "1. Open an image", 'ouvrir'),
 ('p', "There are three ways in, take the one that suits you:"),
 ('ul', [
  "**From the scene**: tap an object that shows one of your images, then tap the **brush icon** under its name, in the object's settings window.",
  "**From the {N:Assets}**: open the **{N:Images}** folder, tap an image, then **{N:Modifier}**.",
  "**From the {N:Outils} menu**: tap **{N:Retouche...}**. If no image object is selected, thumbnails appear: tap the image you want to retouch.",
 ]),
 ('p', "To switch to another image without closing the tool, tap the **folder icon** at the top right. The **sheet with a +**, right next to it, starts a new drawing."),
 ('att', "You retouch the images **of your project** (the ones you imported). A very large image is brought down to 2048 pixels per side."),

 ('h2', "2. Move around and zoom", 'zoom'),
 ('ul', [
  "**Two fingers** spread or pinched: zoom in and out, with any tool.",
  "The **{N:Main}** tool: one finger moves the image, nothing gets drawn. Handy for looking around safely.",
  "The frame button (to the right of the two arrows): see **the whole image** again.",
 ]),
 ('img', 'retouche_3.jpg', "Up close, you can see every pixel of the image: ideal for cleaning an edge"),
 ('tip', "Is the toolbar in your way? Grab it by its **three-line handle**, on the left, and put it somewhere else."),

 ('h2', "3. The eight tools", 'outils'),
 ('ul', [
  "**{N:Main}**: move the image.",
  "**{N:Pinceau}**: paint with the chosen colour.",
  "**{N:Gomme}**: erase. What you erase becomes transparent.",
  "**{N:Formes}**: draw a **line**, a **rectangle** or a **circle**. Choose the shape at the top of the window, drag your finger, then let go. **{N:Contour}**: just the edge. **{N:Plein}**: completely filled.",
  "**{N:Pipette}**: tap the image to **pick its colour**; the previous tool comes back by itself.",
  "**{N:Pot}**: tap an area, it fills with the colour.",
  "**{N:Fond}**: tap the background, it becomes **transparent**. This is the tool for removing a white background.",
  "**{N:Sélection}**: drag your finger to draw a frame, then **{N:Rogner}** (keep only the frame), **{N:Effacer}** or **{N:Remplir}**. **{N:Tout}** takes the whole image. **{N:Copier}** or **{N:Couper}**, then **{N:Coller}**: drag the piece where you want it, even into another image, and tap beside it to drop it.",
 ]),
 ('img', 'retouche_7.jpg', "The {N:Formes} tool: you see the shape while you drag, and its size is written on the right (here 12 × 12)"),
 ('p', "Under the top buttons, on the right, the **{N:Outil}** page only shows the settings that matter for the chosen tool:"),
 ('ul', [
  "**{N:Couleur}**: tap the button to open the colour window, tap a ready-made colour, or type a code such as `#F5D94A`. The easiest for a touch-up: the **{N:Pipette}**, which picks the colour right next to the flaw.",
  "**{N:Taille}**: from 1 pixel (a detail) to 200 pixels (a large area). The **−** and **+** buttons change the size step by step.",
  "**{N:Opacité}**: at 100, the stroke covers everything; lower, it lets what is underneath show through.",
  "**{N:Bord net}** / **{N:Bord doux}**: tap the button to switch. Hard for pixel art, soft for a smooth drawing.",
  "**{N:Tolérance}** (for {N:Pot} and {N:Fond}): at 0, only the exact colour is taken; higher, close colours too. Raise it if the background is not one single colour.",
  "**{N:Zone touchée}** / **{N:Toute l'image}**: fill only the area you tap, or every place of that colour at once.",
 ]),

 ('h2', "4. Change the whole image", 'image'),
 ('p', "Tap **{N:Image}** (next to **{N:Outil}**) for the settings that affect the entire image:"),
 ('img', 'retouche_2.jpg', "The {N:Image} page"),
 ('ul', [
  "**{N:Miroir}**: flip the image left to right. **{N:Tête en bas}**: top to bottom.",
  "**{N:Tourner}**: a quarter turn.",
  "**{N:Rogner le vide}**: remove the transparent emptiness all around. The object then has the true size of the drawing, and its contacts are more accurate.",
  "**{N:Clarté}**, **{N:Contraste}**, **{N:Saturation}**: drag a slider, the result shows at once. **{N:Valider}** keeps it, **{N:Remettre}** goes back to how it was.",
 ]),

 ('p', "To **change a colour everywhere** without repainting, tap **{N:Remplacer une couleur...}**:"),
 ('img', 'retouche_8.jpg', "The red of the heart is about to become white, in one image or in the whole animation"),
 ('ol', [
  "**{N:Cette couleur}**: tap the colour to change, in the drawing.",
  "**{N:devient}**: tap a swatch, or another colour in the drawing. Tap the box again to open the colour window.",
  "**{N:Cette image}** changes the open drawing. In an animation, the button next to it changes **all the frames** at once, and saves them right away.",
 ]),
 ('tip', "Not happy with the result? Tap the left arrow just once and everything comes back, even for a whole animation."),

 ('h2', "5. Make mistakes safely", 'annuler'),
 ('p', "The **left arrow** undoes the last action, the **right arrow** redoes it. You can go back up to 30 actions."),
 ('tip', "As long as you have not tapped **{N:Enregistrer}**, your original image has not changed."),

 ('h2', "6. Save or make a copy", 'enregistrer'),
 ('ul', [
  "**{N:Enregistrer}** **replaces** the image. Every object in your game that shows it changes at once.",
  "**{N:Dupliquer}** writes a **new image** next to it (its name ends with “copy”) and leaves the old one untouched. Handy for a variant: the same character with another T-shirt.",
 ]),
 ('p', "A small star (*) next to the image name means there are changes not saved yet. If you close at that moment, the cross asks to be tapped a second time."),
 ('att', "**{N:Enregistrer}** cannot be undone once the tool is closed. If in doubt, tap **{N:Dupliquer}** first."),

 ('h2', "7. Draw pixel art", 'pixel'),
 ('p', "Tap **{N:Outils}**, then **{N:Pixel art...}**. It is the same tool, already set up for drawing **dot by dot**. Choose a **{N:Nouveau dessin}** or a **{N:Nouvelle animation}** of 16, 32 or 64 pixels per side."),
 ('img', 'retouche_4.jpg', "{N:Pixel art...}: choose the size of the drawing, or open an image of the project"),
 ('ul', [
  "**{N:Pixel art}**: a square brush, with no blur. It turns on by itself for a small image (64 pixels per side at most).",
  "**{N:Grille}**: see every square of the drawing.",
  "**{N:Miroir}**: what you draw is also drawn on the other side. **↔**: left and right. **↕**: top and bottom. **+**: both.",
  "**{N:Pixels nets}**: in the game, the enlarged image keeps its crisp squares instead of turning blurry. It is already on for a new drawing.",
 ]),
 ('tip', "Start small: 16 × 16 for a coin or a heart, 32 × 32 for a character."),
 ('att', "A new drawing only exists in your project after **{N:Enregistrer}**. You will find it in **{N:Assets}**, folder **{N:Images}**."),

 ('h2', "8. Make an animation", 'animer'),
 ('p', "On the left, the **{N:Images}** panel shows the frames of the animation, from top to bottom. With a single drawing, tap the side tab to open it, then **+**, and give two names: the character and the animation. An animation named “walk” or “jump” plays by itself at the right moment."),
 ('img', 'retouche_5.jpg', "The {N:Images} panel on the left. The previous frame shows through behind the drawing"),
 ('ul', [
  "Tap a thumbnail to draw that frame. The one you leave is **saved by itself**.",
  "**+**: add a copy of the frame, right after it. Change the drawing a little, then do it again.",
  "**Hold your finger** on a thumbnail to move it.",
  "**▶**: watch the animation. The **two squares**: see the previous frame through the drawing, to place the next one well.",
  "**•••**: **{N:Copier}**, **{N:Coller}**, **{N:Image vide}**, **{N:Supprimer}**, the **{N:Vitesse}**, and **{N:Poser dans la scène}**.",
 ]),

 ('h2', "9. Use a colour palette", 'palette'),
 ('p', "Good pixel art often uses **few colours**. Tap the **palette icon**, next to the colour code."),
 ('img', 'retouche_6.jpg', "The small palette window"),
 ('ul', [
  "**{N:Fichier...}**: import a `.hex`, `.gpl`, `.pal` or `.txt` palette. The [Lospec](https://lospec.com/palette-list) site offers many of them.",
  "**{N:Depuis l'image}**: make a palette from the colours of the drawing.",
  "**{N:+ Ma couleur}** and **{N:Enlever}**: add the chosen colour, or take one out.",
  "**{N:Mettre l'image dans ces couleurs}**: every pixel takes the closest colour in the palette. The left arrow undoes it.",
 ]),

 ('h2', "10. Draw on layers", 'calques'),
 ('p', "A **layer** is a clear sheet placed over your drawing. Put the body on one sheet and the eyes on another: you can redo the eyes without damaging the body. Tap the **stacked sheets icon**, next to **{N:Image}**."),
 ('img', 'retouche_9.jpg', "Three layers: the body, the eyes and the crown. You draw on the blue one"),
 ('ul', [
  "**+**: add an empty sheet on top. You draw on it right away. An image has 16 layers at most, fewer if it is very large.",
  "**Tap a layer** to draw on it. Tap it once more to change its name.",
  "**The eye**: hide or show the layer. You cannot draw on a hidden layer.",
  "**The buttons at the bottom**, from left to right: add, duplicate, move up, move down, **merge** with the layer below, delete.",
  "**{N:Opacité}**: make the whole layer more or less transparent.",
 ]),
 ('p', "On the **{N:Image}** page, **{N:Miroir}**, **{N:Tourner}**, **{N:Rogner le vide}** and **{N:Remplacer une couleur...}** change **all the layers**. **{N:Clarté}**, **{N:Contraste}** and **{N:Saturation}** only change the chosen layer."),
 ('tip', "In an animation, each frame has its own layers. The **+** of the **{N:Images}** panel copies the frame with its layers: you only have to move what changes."),
 ('p', "In the game, you see **a single image**: the layers merged together, without the ones you hid. Tap **{N:Enregistrer}**: your layers are kept separately, and you find them again when you reopen the image."),

 ('h2', "Three common touch-ups", 'exemples'),
 ('ol', [
  "**Remove a white background**: **{N:Fond}** tool, tap the white. If a pale fringe remains, raise the **{N:Tolérance}** a little and try again, or finish with the **{N:Gomme}** while zoomed in.",
  "**Erase a stray line**: zoom with two fingers, **{N:Pipette}** on the colour next to it, then **{N:Pinceau}** at a small size. On an edge, use the **{N:Gomme}** instead.",
  "**A character too small in its image**: **{N:Image}** page, **{N:Rogner le vide}**, then **{N:Enregistrer}**.",
 ]),

 ('h2', "Going further", 'plus'),
 ('p', "Is your image clean? Bring it to life with [the Animation tool](guide:animation), or turn a face into an [animated portrait](guide:portrait)."),
]
