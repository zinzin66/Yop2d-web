"""Guide « L'écran d'accueil » (YopNext), en anglais. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "The YopNext home screen"
MENU = "The home screen"
SOUS_TITRE = "Guide · with screenshots"
DESCRIPTION = "The first screen of YopNext: find your projects, create a game, open an example, install a module, and set the language or the size of the buttons."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from test version 254. The screenshots are in English."
PIED = "YopNext · The home screen"
BLOCS = [
 ('h2', "What it is for", 'but'),
 ('p', "This is the first screen of YopNext. At the top, 3 tabs: **{N:Mes projets}**, **{N:Exemples}** and **{N:Modules}**. On the left, you choose; on the right, you see the details and the buttons."),
 ('img', 'accueil_1.jpg', "The {N:Mes projets} tab: the projects on the left, the chosen project on the right"),

 ('h2', "{N:Mes projets}", 'projets'),
 ('p', "Tap a project to choose it. Tap it again to open it. On the right:"),
 ('ul', [
  "**{N:Ouvrir}**: change the project. **{N:▶  Jouer}**: start the game right away.",
  "**{N:Renommer...}**: change its name.",
  "**{N:Dupliquer}**: make a copy, handy before a big change.",
  "**{N:Copies...}**: YopNext keeps the last 3 versions by itself, one for every 10 minutes of work. Tap **{N:Revenir à cette version}** to get an old version back.",
  "**{N:Supprimer}**: YopNext first asks if you are sure.",
  "**{N:Importer (zip)...}**, at the top: add a YopNext project you received as a .zip file.",
 ]),
 ('att', "A deleted project is gone **forever**, with its backups."),

 ('h2', "{N:Nouveau projet}", 'nouveau'),
 ('ol', [
  "Tap **{N:+ Créer un projet...}** at the top.",
  "Write the name of your game.",
  "Choose the first scene: **2D**, **3D** or **{N:Novel}** (a story with choices).",
  "Choose the screen, **{N:Paysage (couché)}** or **{N:Portrait (debout)}**, then tap **{N:Créer}**.",
 ]),
 ('img', 'accueil_2.jpg', "The {N:Nouveau projet} window"),
 ('tip', "Wrong screen? You can change it later, in the project: **{N:Projet}** → **{N:Écran du jeu...}**"),

 ('h2', "{N:Exemples}", 'exemples'),
 ('p', "Ready-made games and demos, to open and play or to see how they work."),
 ('img', 'accueil_3.jpg', "The {N:Exemples} tab: on the right, the chosen example"),
 ('ol', [
  "Find an example with the filters or with **{N:Chercher}**.",
  "Tap it to read its description, then tap **{N:Ouvrir}**. It downloads if needed.",
  "Your copy is now in **{N:Mes projets}**: you can change everything in it.",
 ]),
 ('tip', "A ✓ marks the examples already on your device. **{N:Ouvrir}** opens your copy again; **{N:Nouvelle copie}** starts over from the original example."),

 ('h2', "{N:Modules}", 'modules'),
 ('p', "More images, sounds and instruments for your games. You only install what you need, and YopNext stays light."),
 ('img', 'accueil_4.jpg', "The {N:Modules} tab: the size is written under each name"),
 ('ol', [
  "Tap a module, then **{N:Installer}**.",
  "In your project, go to **{N:Outils}** → **{N:Assets...}** → **{N:Bibliothèque YopNext}**. The instruments are in **{N:Outils}** → **{N:Musique...}**",
  "Take what you need: it is copied into your project.",
 ]),
 ('tip', "You can delete a module to free up space: your projects keep what they already use."),

 ('h2', "{N:Réglages} ⚙", 'reglages'),
 ('p', "Tap the gear ⚙, at the top right."),
 ('img', 'reglages/{langue}.png', "The {N:Réglages} window"),
 ('ul', [
  "**{N:Langue}**: 13 languages to choose from. See [Choose the language](guide:langue).",
  "**{N:Taille}**: **{N:Petite}**, **{N:Normale}**, **{N:Grande}** or **{N:Très grande}**, to set how big the texts and buttons of YopNext are. **{N:Petite}** leaves the most room for your game: it is made for PC. Your games do not change.",
  "**{N:Statistiques anonymes}**: untick the box if you do not want to send any.",
  "**{N:Guides}** and **Discord**: read the help pages, or ask a question.",
 ]),

 ('h2', "If it does not work", 'souci'),
 ('ul', [
  "**The list of examples is almost empty**: you need the Internet. Check the connection, then tap ↻.",
  "**“{N:Mettez YopNext à jour}” is written in red**: this example needs a newer version of YopNext than yours.",
  "**The texts are too small**: tap ⚙, then choose **{N:Grande}** in **{N:Taille}**.",
  "**The project is damaged after a mistake**: choose it, then tap **{N:Copies...}**",
 ]),

 ('h2', "Going further", 'plus'),
 ('p', "To set up your first scene, read [The scene settings](guide:scene). To make your hero move, read [The behaviour of an object](guide:comportement)."),
]
