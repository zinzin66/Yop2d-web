"""Guide "Retouching an image" (YopD), in English. Formatting: see outils/generer_yopd.py."""
TITRE = "Retouching an image in YopD"
MENU = "Retouch"
SOUS_TITRE = "Guide · with screenshots"
DESCRIPTION = "In YopD, the Retouch tool fixes small flaws in an image without leaving the engine: erase a stray line, make a background transparent, repaint a detail, crop, flip, brighten."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopD, from test build 253. The screenshots are in French."
PIED = "YopD · the Retouch tool"
BLOCS = [
 ('h2', "What it is for", 'but'),
 ('p', "An imported image often has a **small flaw**: a stray line, a white background hiding the scenery, empty space around the character, colours that are too dark. The **{N:Retouche}** tool fixes it **inside YopD**, with your finger, without any drawing software."),
 ('img', 'retouche_1.jpg', "The {N:Retouche} tool: the image on the left, the bar of 7 tools lying on it, the settings on the right"),
 ('tip', "The grey checkerboard behind the image is not part of the image: it shows what is **transparent**. In the game, the scenery will show through there."),

 ('h2', "1. Open an image", 'ouvrir'),
 ('p', "There are three ways in, take the one that suits you:"),
 ('ul', [
  "**From the scene**: tap an object that shows one of your images, then tap the **brush icon** under its name, in the object's settings window.",
  "**From the {N:Assets}**: open the **{N:Images}** folder, tap an image, then **{N:Modifier}**.",
  "**From the {N:Outils} menu**: tap **{N:Retouche...}**. If no image object is selected, thumbnails appear: tap the image you want to retouch.",
 ]),
 ('p', "To switch to another image without closing the tool, tap **{N:Image...}** at the top right."),
 ('att', "You retouch the images **of your project** (the ones you imported). A very large image is brought down to 2048 pixels per side."),

 ('h2', "2. Move around and zoom", 'zoom'),
 ('ul', [
  "**Two fingers** spread or pinched: zoom in and out, with any tool.",
  "The **{N:Main}** tool: one finger moves the image, nothing gets drawn. Handy for looking around safely.",
  "The frame button (to the right of the two arrows): see **the whole image** again.",
 ]),
 ('img', 'retouche_3.jpg', "Up close, you can see every pixel of the image: ideal for cleaning an edge"),
 ('tip', "Is the toolbar in your way? Grab it by its **three-line handle**, on the left, and put it somewhere else."),

 ('h2', "3. The seven tools", 'outils'),
 ('ul', [
  "**{N:Main}**: move the image.",
  "**{N:Pinceau}**: paint with the chosen colour.",
  "**{N:Gomme}**: erase. What you erase becomes transparent.",
  "**{N:Pipette}**: tap the image to **pick its colour**; the previous tool comes back by itself.",
  "**{N:Pot}**: tap an area, it fills with the colour.",
  "**{N:Fond}**: tap the background, it becomes **transparent**. This is the tool for removing a white background.",
  "**{N:Sélection}**: drag your finger to draw a frame, then **{N:Rogner}** (keep only the frame), **{N:Effacer}** or **{N:Remplir}**. **{N:Tout}** takes the whole image.",
 ]),
 ('p', "Under the top buttons, on the right, the **{N:Outil}** page only shows the settings that matter for the chosen tool:"),
 ('ul', [
  "**{N:Couleur}**: 16 ready-made colours, or a code such as `#F5D94A`. The easiest for a touch-up: the **{N:Pipette}**, which picks the colour right next to the flaw.",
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

 ('h2', "5. Make mistakes safely", 'annuler'),
 ('p', "The **left arrow** undoes the last action, the **right arrow** redoes it. You can go back up to 30 actions."),
 ('tip', "As long as you have not tapped **{N:Enregistrer}**, your original image has not changed."),

 ('h2', "6. Save or make a copy", 'enregistrer'),
 ('ul', [
  "**{N:Enregistrer}** **replaces** the image. Every object in your game that shows it changes at once.",
  "**{N:Copie}** writes a **new image** next to it (its name ends with “copy”) and leaves the old one untouched. Handy for a variant: the same character with another T-shirt.",
 ]),
 ('p', "A small star (*) next to the image name means there are changes not saved yet. If you close at that moment, the cross asks to be tapped a second time."),
 ('att', "**{N:Enregistrer}** cannot be undone once the tool is closed. If in doubt, make a **{N:Copie}** first."),

 ('h2', "Three common touch-ups", 'exemples'),
 ('ol', [
  "**Remove a white background**: **{N:Fond}** tool, tap the white. If a pale fringe remains, raise the **{N:Tolérance}** a little and try again, or finish with the **{N:Gomme}** while zoomed in.",
  "**Erase a stray line**: zoom with two fingers, **{N:Pipette}** on the colour next to it, then **{N:Pinceau}** at a small size. On an edge, use the **{N:Gomme}** instead.",
  "**A character too small in its image**: **{N:Image}** page, **{N:Rogner le vide}**, then **{N:Enregistrer}**.",
 ]),

 ('h2', "Going further", 'plus'),
 ('p', "Is your image clean? Bring it to life with [the Animation tool](guide:animation), or turn a face into an [animated portrait](guide:portrait)."),
]
