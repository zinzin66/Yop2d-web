"""Guide « Les variables » (YopNext), en anglais. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Variables in YopNext"
MENU = "Variables"
SOUS_TITRE = "Guide · with screenshots"
DESCRIPTION = "Create a variable in YopNext to count a score, lives or remember a name: a variable of the game, of the scene or of an object, with screenshots."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from test build 254. The screenshots are in English."
PIED = "YopNext · Variables"
BLOCS = [
 ('h2', "What it is for", 'but'),
 ('p', "A variable is a **box with a name** that remembers a value during the game: the score, the lives, the key you found, the player's name. Nodes change what is inside."),

 ('h2', "Game, scene or object?", 'portee'),
 ('ul', [
  "**{N:Jeu}**: the value stays when you change scene. It is the right choice for a score or lives.",
  "**{N:Scène}**: it is only for this scene, and starts over each time. For example, the coins of this level.",
  "**{N:Objet}**: each object has its own. For example, “health” for each enemy.",
 ]),
 ('tip', "Not sure? Take **{N:Jeu}**: it works everywhere."),

 ('h2', "Create a variable", 'creer'),
 ('ol', [
  "On the left, under the **{N:Objets de la scène}** list, tap **{N:Variables...}**",
  "Tap **{N:+ Variable}**: a small window opens.",
  "Choose **{N:Jeu}**, **{N:Scène}** or **{N:Objet}**. The **{N:Objet}** button is there when an object is selected.",
  "Write its name, for example score, and choose its kind.",
  "**{N:Départ}**: its value when the game begins. Then tap **{N:Valider}**.",
 ]),
 ('img', 'variables_2.jpg', "A new variable, with the 5 kinds"),

 ('h2', "The 5 kinds", 'sortes'),
 ('ul', [
  "**{N:Nombre entier}**: 0, 3, 100. For a score, lives, coins.",
  "**{N:Nombre à virgule}**: 1.5 or 0.25. For a speed, a duration.",
  "**{N:Texte}**: a word or a sentence, such as a name.",
  "**{N:Oui / Non}**: the door is open, or not.",
  "**{N:Liste}**: several things in a row, such as an inventory. At the start, separate them with commas: apple, key.",
 ]),

 ('h2', "The {N:Variables} window", 'fenetre'),
 ('img', 'variables_1.jpg', "The {N:Variables} window: those of the game, then of the scene, then of the selected object"),
 ('ul', [
  "Tap a variable to change it. If you change its name, the nodes follow by themselves.",
  "**{N:Supprimer}** needs two taps. YopNext first tells you how many nodes use it.",
 ]),

 ('h2', "For a single object", 'objet'),
 ('ol', [
  "Tap the object in the scene.",
  "At the very bottom of the **{N:Réglages}** window, tap **{N:+ Variable}**.",
  "Give a name and a starting value, then tap **{N:Valider}**.",
 ]),
 ('img', 'variables_3.jpg', "Opened from the object, the window says who the variable is for"),
 ('tip', "If you copy the object, the copy has the same variable, with its own value."),

 ('h2', "Using it", 'servir'),
 ('ul', [
  "**{N:Modifier variable}**: set a value. **{N:Ajouter à variable}**: add 1 to the score, remove 1 life with −1.",
  "**{N:Si variable}**: do something only if, for example, the score is above 10.",
  "**{N:Variable changée}**: starts as soon as the value changes.",
 ]),
 ('tip', "To show it to the player, write its name between curly brackets in a text: `{score}`. For the one of an object: `{Enemy.health}`."),
 ('p', "For a quick test, tick **{N:Visible en jeu}**: its name and value are written at the top of the screen. It works for the variables of the game and of the scene, not for those of an object."),

 ('h2', "If it does not work", 'souci'),
 ('ul', [
  "**The name is refused**: it starts with a letter, with no special sign. A space becomes an underscore _.",
  "**The score goes back to zero** when you change scene: it is a variable of the scene. Open it and choose **{N:Jeu}**.",
  "**A node is red**: its variable was deleted. Choose another one in the node.",
  "**Everything starts over** when you close the game: this is normal. To keep the values, use the nodes **{N:Garder la partie}** and **{N:Reprendre la partie}**.",
 ]),

 ('h2', "To go further", 'plus'),
 ('p', "To write a nice score on the screen, read [Text](guide:texte). For the other settings, read [Object settings](guide:objet)."),
]
