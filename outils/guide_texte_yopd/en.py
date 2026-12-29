"""Guide « Écrire et placer un texte » (YopNext), en anglais. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Write and place text in your game"
MENU = "Text"
SOUS_TITRE = "Guide · with screenshots"
DESCRIPTION = "In YopNext, the Text window lets you write a score, an instruction or a message, place it with your finger on the real scene, and choose its font, color and outline."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from test build 252. The screenshots are in French."
PIED = "YopNext · the Text window"
BLOCS = [
 ('h2', "What we will do", 'but'),
 ('p', "A score, an instruction, the label of a button: the **Text** window lets you **write**, **place** and **decorate** a text in one spot, with your real scene in view while you adjust it."),
 ('tip', "For a big title with relief, gold or flames, see [Make a beautiful title](guide:titres) instead."),

 ('h2', "1. Open the window", 'ouvrir'),
 ('ol', [
  "In a 2D scene, tap **{N:+ Ajouter}** and place a **{N:Texte}** object.",
  "**Tap it twice**: the window opens.",
 ]),
 ('p', "Another way: select the text, then tap **{N:Modifier le texte...}** in its settings, on the right."),
 ('img', 'texte_1.jpg', "On the right, under the text field: the {N:Modifier le texte...} button"),
 ('p', "It also works with buttons, panels, notes and bubbles. In a 3D scene, the text is written directly in its settings."),

 ('h2', "2. Write", 'ecrire'),
 ('ol', [
  "Stay on the **{N:Écrire}** page and tap **{N:Écrire...}**: the keyboard opens.",
  "Type your text. The Enter key starts a new line. The scene changes while you type.",
  "Tap **{N:Valider}** when you are done.",
 ]),
 ('p', "To show a number that changes, such as a score, tap **{N:+ Variable}** and choose your variable. It is written between braces, for example `{score}`, and the game replaces it with its value."),
 ('tip', "A score can become very long. Tap **{N:Essai : grands nombres}** to see right away whether there is enough room."),

 ('h2', "3. Place", 'placer'),
 ('img', 'texte_2.jpg', "The {N:Placer} page: the yellow frame is the game screen, the blue frame is the text box"),
 ('ul', [
  "**With your finger**: drag the text. Pink guides appear when it is exactly in the middle or lined up near an edge.",
  "**{N:Dans l'écran}**: nine small squares send it to a corner, an edge or the center in one tap.",
  "**The blue squares** change the size of the box, not of the letters. If the box is narrow, the text wraps by itself.",
  "**The circle** above rotates the text.",
  "**{N:Toute la largeur}** stretches the box from one edge of the screen to the other. **{N:Ajuster au texte}** tightens it around the words.",
  "**{N:Dans la boîte}**: the text sits on the left, in the center or on the right, and at the top, in the middle or at the bottom.",
  "**{N:Entre les lignes}** spreads the lines apart, **{N:Marge}** leaves empty space around the text.",
 ]),
 ('p', "**{N:Voir de près}** enlarges the view around the text. Tap it again to see the whole screen."),
 ('att', "A red banner warns you when the text overflows its box or leaves the screen. Its buttons fix it in one tap: **{N:Agrandir la boîte}**, **{N:Rapetisser}** or **{N:Ramener dans l'écran}**."),
 ('tip', "**{N:Rapetisser pour tenir}** is handy for a score or a game in several languages: the letters get smaller only when there is not enough room."),

 ('h2', "4. Add some style", 'style'),
 ('img', 'texte_3.jpg', "The {N:Style} page: font, size, colors and outline"),
 ('ul', [
  "**{N:Départ rapide}**: four ready-made styles, **{N:Score}**, **{N:Dialogue}**, **{N:Comique}** and **{N:Pixel}**. The easiest way to begin.",
  "**{N:Taille}** changes the size of the letters.",
  "**{N:Couleur du texte}**: twelve colors, and the **...** button to pick any other one.",
  "**{N:Contour}**, **{N:Ombre}** or **{N:Sans contour}**: a dark outline keeps the text readable on any background.",
 ]),
 ('p', "For a button or a panel, this page only sets the font and the color of the text."),

 ('h2', "5. Choose a font", 'police'),
 ('p', "Tap **{N:Police}** at the top of the **{N:Style}** page. Each name is written in its own font."),
 ('img', 'texte_4.jpg', "The 14 fonts included, and {N:Importer...} for your own"),
 ('p', "The included fonts are free to use, in a free game or in one you sell. **{N:Importer...}** takes a `.ttf` or `.otf` file from your tablet."),
 ('p', "You can also change the font without opening the window, in the settings of the text, on the right."),
 ('att', "Before importing a font found on the Internet, check that its license allows you to use it in a game."),

 ('h2', "6. Keep or cancel", 'garder'),
 ('ul', [
  "**↶** and **↷** undo or redo, as many times as you need.",
  "**{N:Valider}** keeps everything and closes the window.",
  "**{N:Annuler}** closes the window and puts the text back as it was.",
 ]),
 ('p', "In the game, the **{N:Modifier le texte}** node changes the words. The box, the font and the colors stay."),
]
