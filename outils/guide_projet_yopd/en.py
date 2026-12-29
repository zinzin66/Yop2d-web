"""Guide « Le menu Projet » (YopNext), en anglais. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "The Project menu in YopNext: screen, sharing and publishing"
MENU = "Project menu"
SOUS_TITRE = "Guide · with screenshots"
DESCRIPTION = "In YopNext, the Project menu sets up the game screen, saves the project in a zip file, and builds your game as an Android APK or a web page."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from test build 254. The screenshots are in English."
PIED = "YopNext · Project menu"
BLOCS = [
 ('h2', "What it is for", 'but'),
 ('p', "Everything about the whole game is in the **{N:Projet}** menu, at the top left."),
 ('img', 'menus/{langue}/projet.png', "The {N:Projet} menu, with the project name at the top"),

 ('h2', "The game screen", 'ecran'),
 ('p', "The **{N:Écran du jeu...}** window is where you choose what the player sees."),
 ('img', 'projet_2.jpg', "The yellow frame in the scene shows what the player sees"),
 ('ul', [
  "**{N:Forme de l'écran}**: sideways or upright. It is the same choice for every scene.",
  "**{N:Taille de l'écran (toutes les scènes)}**: the size of the yellow frame, in pixels. An image of this size fills it completely.",
  "**{N:Adapter à l'écran du joueur}**: when the player's screen has another shape. **{N:Garder la forme}** adds black bars, **{N:Étirer}** distorts the images a little, **{N:Remplir}** shows the scenery around the frame.",
  "**{N:Vitesse de « Déplacer de »}**: choose **{N:La même partout}** so that objects move at the same speed on every device.",
 ]),
 ('tip', "Choose the shape at the start. If you change it later, you will have to move the objects again."),

 ('h2', "Sharing the project", 'partager'),
 ('p', "The **{N:Partager le projet (zip)...}** window is for keeping a copy, or giving your project to someone who has YopNext."),
 ('img', 'projet_3.jpg', "Exporting or importing a project"),
 ('ul', [
  "**{N:Exporter le projet (zip)}**: the whole project in one file, with its images and sounds. Choose where to save it.",
  "**{N:Importer un projet (zip)...}**: the project you received is added to your projects. The open one does not change.",
 ]),
 ('tip', "Make a copy from time to time, and keep it somewhere other than your tablet."),
 ('tip', "**Keep your projects online**: when you export, choose **Google Drive** or **Dropbox** in the window that asks where to save the file (the app must be installed). If your tablet breaks, your project is still there."),

 ('h2', "Publishing the game", 'publier'),
 ('p', "The **{N:Publier le jeu (APK, page web)...}** window builds the finished game: the player does not need YopNext."),
 ('img', 'projet_4.jpg', "The name of the game, then one button for each kind of game"),
 ('ul', [
  "**{N:Nom du jeu}**: the name written under the icon.",
  "**{N:Identifiant Android (vide = automatique)}**: leave it empty, YopNext takes care of it. If you fill it in, write words without accents or spaces, separated by dots: `myname.mygame`.",
  "**{N:Exporter le jeu en APK (Android)}**: a file to install on an Android phone or tablet.",
  "**{N:Exporter le jeu web (un fichier HTML)}**: a page that opens in a browser, on a computer or a phone.",
  "**{N:Exporter le jeu pour Windows (.exe)}**: a game for Windows, only in the PC version of YopNext. Read [YopNext on PC](guide:pc).",
 ]),
 ('tip', "To update a game that is already installed, keep the same name and the same ID, and export it with the same installation of YopNext."),

 ('h2', "If it does not work", 'souci'),
 ('ul', [
  "**Black bars around the game**: the screen does not have the shape of the frame. Try **{N:Remplir}**.",
  "**Android refuses to install the APK**: allow the installation of unknown apps when it asks.",
  "**No music in the web game**: tap the screen once, the browser is waiting for it.",
  "**The ID is refused**: it needs at least two words separated by a dot.",
 ]),

 ('h2', "To go further", 'plus'),
 ('p', "To switch projects, read [The home screen](guide:accueil). To set up a single scene, read [Scene settings](guide:scene)."),
]
