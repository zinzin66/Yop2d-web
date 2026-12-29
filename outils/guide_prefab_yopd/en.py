"""Guide « Prefab » (YopNext), en anglais. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Create a prefab in YopNext"
MENU = "Prefab"
SOUS_TITRE = "Guide · with screenshots"
DESCRIPTION = "In YopNext, a prefab is a scene turned into a single object: a character with its name, an enemy, a button... Build it once, then place it anywhere, nodes included."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from test build 254. The screenshots are in French."
PIED = "YopNext · prefabs"
BLOCS = [
 ('h2', "What it is for", 'but'),
 ('p', "A **prefab** is a small scene that you place inside another one **as a single object**. You build your enemy, your button or your character **only once**, then place it as many times as you like. Its images, texts, nodes and variables come with it."),
 ('p', "The example in this guide: a character with its name above its head. When the character moves, the name follows."),

 ('h2', "1. Prepare the prefab's scene", 'preparer'),
 ('ol', [
  "Tap the scene name at the top of the screen: the **{N:Scènes}** window opens. Tap **{N:+ Scène 2D}**.",
  "Tap **{N:Renommer...}** and give it a clear name, for example “player”: this will be the name of the prefab.",
  "In this scene, place the **character** first, then the **text** above its head. Add nodes if you need them.",
  "Open the **{N:Scènes}** window again, choose your scene and tap **{N:→ Prefab}**. Done.",
 ]),
 ('img', 'prefab_1.jpg', "The “player” scene and the {N:Scènes} window: the {N:→ Prefab} button is on the right"),
 ('att', "Place the character **first**. The first object of the scene leads: during the game, all the others follow it."),

 ('h2', "2. Place the prefab in your game", 'poser'),
 ('ol', [
  "Open your game's scene and tap **{N:+ Ajouter...}**.",
  "In the **{N:Prefabs}** family, choose **{N:Prefab (une scène posée ici)}**, then tap **{N:Ajouter}**.",
  "A strip opens at the bottom with all your prefabs. Tap yours: it lands in the middle of the view, in front of what is already there.",
 ]),
 ('img', 'prefab_2.jpg', "The {N:Prefabs} family in the add window"),
 ('img', 'prefab_3.jpg', "The prefab strip, at the bottom. In the list, “player” takes a single line"),

 ('h2', "3. A single block", 'bloc'),
 ('p', "A placed prefab behaves like **a single object**. An orange frame surrounds it. If you drag, rotate or enlarge it, everything inside follows."),
 ('img', 'prefab_4.jpg', "The “player” block unfolded: its image and its text are listed below it"),
 ('ul', [
  "**The small “+”** at the end of its line shows the objects inside, “−” folds them away. Tap one of them to adjust or move it **on its own**.",
  "**{N:Dupliquer}** places the prefab a second time, right beside it, with its nodes.",
  "**{N:Supprimer}** removes the whole block.",
  "**{N:Défaire}** breaks the block: its objects become ordinary objects again.",
 ]),

 ('h2', "4. During the game", 'jeu'),
 ('p', "The **{N:En jeu : ensemble}** button is already set: when the character moves, its name moves too, **without any node**."),
 ('img', 'prefab_5.jpg', "The game running: the name stays above the character"),
 ('p', "Want each object to move on its own? Tap this button: it becomes **{N:En jeu : libres}**."),
 ('att', "The objects follow the **movements** of the first one. If it rotates or changes size during the game, the others do not."),

 ('h2', "5. Change a prefab", 'modifier'),
 ('p', "Open its scene, change what you want, and that's it: the next time you place the prefab, it is up to date."),
 ('att', "Copies **already placed** do not change. Delete them and place the prefab again to get the new version."),

 ('h2', "Some ideas", 'idees'),
 ('ul', [
  "**A character and its life**: in the text, write `{life}` to show the “life” variable. The number stays above its head.",
  "**An enemy**: its image and the nodes that make it walk. Place it ten times in your level.",
  "**A menu button**: the background, the text and the node that changes scene, ready for all your screens.",
 ]),

 ('h2', "If it does not work", 'souci'),
 ('ul', [
  "**The objects move separately**: this prefab was placed before test build 254. Delete its objects and place it again.",
  "**The prefab is grey in the strip**: a 2D prefab goes in a 2D scene, a 3D prefab in a 3D scene.",
 ]),

 ('h2', "Going further", 'plus'),
 ('p', "Bring your character to life with [the Animation tool](guide:animation), or polish its name with [the Text window](guide:texte)."),
]
