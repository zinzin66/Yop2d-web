"""Guide « YopNext sur PC » (YopNext), langue : en. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "YopNext on PC (Windows): install it, export an .exe"
MENU = "YopNext on PC"
SOUS_TITRE = "Guide · Windows version"
DESCRIPTION = "YopNext also exists for PCs running Windows 10 and 11: install the PC version, move a project from tablet to PC, and export your game as an .exe."
DEPUIS = "ℹ️ For YopNext on Windows, from Windows test build 11."
PIED = "YopNext · YopNext on PC"
BLOCS = [
 ('h2', "What it is for", 'but'),
 ('p', "It is the same YopNext as on Android, with a mouse and a big screen. You can start a game on your tablet and carry on with it on your PC. The PC version can also make a game for Windows, in a single **.exe** file."),
 ('tip', "The PC version gets better with every test build. Remember to keep a copy of your projects."),

 ('h2', "Install YopNext", 'installer'),
 ('ol', [
  "Check your PC: it needs Windows 10 or 11, 64-bit.",
  "Download the Windows version (a zip file) from [the YopNext page](accueil:essai).",
  "Right-click the zip, then “Extract All”. Do not start YopNext from inside the zip.",
  "Open the `YopNext` folder, then double-click `YopNext.exe`.",
 ]),
 ('tip', "Leave `YopNext.pak` next to `YopNext.exe`: YopNext needs it to start."),

 ('h2', "Mouse and keyboard", 'souris'),
 ('ul', [
  "**The wheel**: zoom, in the scene and on the nodes page.",
  "**The right or middle button, held down**: move the view of the scene.",
  "**The F11 key**: enter or leave full screen.",
  "**The Esc key**: stops the game you are testing. In the editor, it closes what is open, one thing at a time: a menu, then a window.",
  "**Ctrl + Z and Ctrl + Y**: undo and redo.",
  "**Importing an image or a sound**: the usual Windows dialog opens so you can choose the file.",
 ]),

 ('h2', "From tablet to PC", 'passer'),
 ('p', "A project moves from one device to another in a zip file."),
 ('ol', [
  "On the tablet: **{N:Projet}** → **{N:Partager le projet (zip)...}** → **{N:Exporter le projet (zip)}**.",
  "Copy the zip file to the PC (USB cable, USB stick, email…).",
  "On the PC: on the home screen, choose **{N:Importer (zip)...}**.",
 ]),
 ('tip', "From PC to tablet, it works the same way. The imported project is a copy: work on one device at a time."),
 ('tip', "**No cable, over the internet**: when you export, choose **Google Drive** or **Dropbox** in the window that asks where to save the file (the app must be installed). On the PC, download the zip from their website, then import it."),

 ('h2', "Publish the game from the PC", 'publier'),
 ('p', "Open **{N:Projet}** → **{N:Publier le jeu (.exe, page web)...}**. On a PC, you can make a Windows game (.exe) or a web game:"),
 ('ul', [
  "✅ **{N:Exporter le jeu pour Windows (.exe)}**: a game for Windows PCs. YopNext on Android does not have this button.",
  "✅ **{N:Exporter le jeu web (un fichier HTML)}**: a page that opens in a browser.",
  "❌ **{N:Exporter le jeu en APK (Android)}**: not possible on PC yet. Move your project to an Android device and export the APK there.",
 ]),

 ('h2', "The game as an .exe", 'exe'),
 ('ul', [
  "**A single file**, about 30 to 40 MB. Give it as it is: the player does not need YopNext.",
  "**Full screen**: the game starts in full screen. F11 switches mode. Esc leaves full screen, then closes the game.",
  "**The icon**: add an image named `icon` to your project. Otherwise, the game uses the YopNext icon.",
  "**The Windows warning**: the player may see “Windows protected your PC”, because the file is not signed. Let them know.",
  "**A new version**: keep the same game name, and players will find their saved games again.",
 ]),

 ('h2', "Not possible on PC yet", 'limites'),
 ('ul', [
  "**Making an APK**: you need an Android device.",
  "**Playing videos**: for now they only work on Android and in the web game.",
  "**Writing a script inside YopNext**: it opens in Windows Notepad.",
 ]),

 ('h2', "If it does not work", 'souci'),
 ('ul', [
  "**“Windows protected your PC”**: the test version is not signed. If your file really comes from our site or our Discord, choose “More info”, then “Run anyway”.",
  "**YopNext does not start**: check that the zip has been extracted and that `YopNext.pak` is next to `YopNext.exe`.",
  "**It is slow, or something is wrong**: send us the `DIAGNOSTIC.txt` file, next to `YopNext.exe`, on [Discord](https://discord.gg/nHqCcqHZNQ). There is nothing personal in it.",
 ]),

 ('h2', "Going further", 'plus'),
 ('p', "For the game screen and the other exports, read [Project menu](guide:projet). To manage your projects, read [The home screen](guide:accueil)."),
]
