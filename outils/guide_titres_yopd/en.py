"""Guide « Faire un beau titre » (YopNext), en anglais. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Make a beautiful title for your game"
MENU = "Titles"
SOUS_TITRE = "Guide · with screenshots"
DESCRIPTION = "In YopNext, the Titles tool turns a text into a game logo: 12 templates, color palettes, relief, pictures inside the letters and animations, without a single node."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from test build 252. The screenshots are in French."
PIED = "YopNext · the Titles tool"
BLOCS = [
 ('h2', "What we will do", 'but'),
 ('p', "The **{N:Titres}** tool turns a few words into a **real game title**: letters made of gold, ice or flames, with relief, a shadow and even an animation. You do everything by tapping, **without any drawing software**."),
 ('tip', "In a hurry? Open the tool, write your title, tap a template, then **{N:Poser dans la scène}**. That's it."),

 ('h2', "1. Open the tool", 'ouvrir'),
 ('p', "In a 2D scene, tap **{N:Outils}**, then **{N:Titres...}**."),
 ('img', 'menus/{langue}/outils.png', "The {N:Outils} menu: {N:Titres...} is in the {N:Images et décors} group"),
 ('p', "Already have a text in your scene? Open the [Text window](guide:texte), **{N:Style}** page, and tap **{N:En faire un titre...}**: the tool opens with your words."),

 ('h2', "2. Write and choose a template", 'modele'),
 ('ol', [
  "Write your title in the field above the picture. **{N:+ Ligne}** adds a line, up to four.",
  "Tap one of the twelve **{N:Modèles}** on the left: each one is written in its own style.",
  "With two fingers on the picture, zoom or move the view. **{N:Ajuster}** resets it, **{N:Fond}** changes the color behind, to check that the title stays readable.",
 ]),
 ('img', 'titres_1.jpg', "The {N:Dessin animé} template and the {N:Couleurs} page"),
 ('tip', "Tap a part of the title in the picture, for example its outline: the tool opens the matching setting by itself."),

 ('h2', "3. Colors", 'couleurs'),
 ('ul', [
  "**{N:Un toucher, tout change}**: twelve sets of colors that go well together. Start here.",
  "**{N:Surprends-moi}** changes everything at random: template, colors, font, shape and animation. Tap again for another idea.",
  "**{N:L'intérieur des lettres}**: **{N:Uni}**, **{N:Dégradé}**, **{N:Métal}** or **{N:Image}**.",
  "Below, each button changes a single color: the top, the bottom, the outline, the shadow…",
 ]),

 ('h2', "4. The shape of the letters", 'lettres'),
 ('img', 'titres_2.jpg', "The {N:Lettres} page: shape, spacing and font"),
 ('ul', [
  "**{N:Droit}**, **{N:Arc}**, **{N:Vague}**, **{N:Gonflé}** or **{N:Dansant}**: the shape of the whole line.",
  "**{N:Entre les lettres}** and **{N:Entre les lignes}** loosen or tighten the text, **{N:Penché}** slants the letters.",
  "**{N:Police}** changes the design of the letters. You can also use a font of your own.",
 ]),

 ('h2', "5. Effects", 'effets'),
 ('img', 'titres_3.jpg', "The {N:Effets} page: tap ON or OFF to switch an effect, tap its name to adjust it"),
 ('p', "There are seven: **{N:Contour}**, **{N:Deuxième contour}**, **{N:Épaisseur 3D}**, **{N:Bord en relief}**, **{N:Brillance}**, **{N:Ombre}** and **{N:Lueur}**."),
 ('tip', "A dark outline and a shadow are often enough to make a title readable anywhere."),

 ('h2', "6. A picture inside the letters", 'image'),
 ('img', 'titres_4.jpg', "The {N:Image} page: lava, wood, grass, stars, stone, tiger and dots"),
 ('p', "Tap a picture: it fills the letters. **{N:Mes images...}** shows the ones in your project."),

 ('h2', "7. Animate the title", 'animer'),
 ('img', 'titres_5.jpg', "The {N:Animer} page: the animation plays in the picture"),
 ('ul', [
  "**{N:Reflet}**: a light sweeps across the letters.",
  "**{N:Respire}**: the title gently grows and shrinks.",
  "**{N:Flotte}**: it goes up and down.",
  "**{N:Arrive}**: it appears at the start of the scene.",
  "**{N:Néon}**: it flickers like a neon sign.",
 ]),
 ('p', "**{N:Vitesse}** sets the pace. The animation plays in the game **without a single node**."),

 ('h2', "8. Put it in the game", 'poser'),
 ('ol', [
  "Give your style a name, at the top left.",
  "Tap **{N:Poser dans la scène}**: the title appears in the scene, and its style is kept in **{N:Mes titres}**.",
  "Drag it into place, like any other object.",
 ]),
 ('ul', [
  "Did you start from a text **already in the scene**? Tap **{N:Enregistrer}** instead: that text takes the style. {N:Poser dans la scène} would add a second one.",
  "In the **{N:Bibliothèque...}**, the **{N:Titres}** choice shows your titles and the templates: one tap places them.",
 ]),
 ('p', "A title is still a real text: the **{N:Modifier le texte}** node works, and so does a score such as `{score}`. To give it back its plain letters, choose **{N:Aucun}** under **{N:Style du titre}**, in its settings."),
 ('att', "Titles go in a 2D scene or in a HUD (the fixed display on top of the game), not among the objects of a 3D scene."),
]
