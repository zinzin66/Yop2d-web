"""Guide « Le menu Projet » (YopNext), en chinois. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "YopNext 的“项目”菜单：屏幕、分享和发布"
MENU = "项目菜单"
SOUS_TITRE = "教程 · 附截图"
DESCRIPTION = "在 YopNext 中，“项目”菜单可以设置游戏屏幕，把项目保存成 zip 文件，还能把游戏制作成 Android APK 或网页。"
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ 适用于 YopNext，测试版 254 起。截图为英语界面。"
PIED = "YopNext · 项目菜单"
BLOCS = [
 ('h2', "有什么用", 'but'),
 ('p', "与整个游戏有关的内容，都在左上角的**{N:Projet}**菜单里。"),
 ('img', 'menus/{langue}/projet.png', "{N:Projet}菜单，最上面是项目的名字"),

 ('h2', "游戏屏幕", 'ecran'),
 ('p', "在**{N:Écran du jeu...}**窗口里选择玩家能看到什么。"),
 ('img', 'projet_2.jpg', "场景里的黄色框就是玩家看到的范围"),
 ('ul', [
  "**{N:Forme de l'écran}**：横屏或竖屏。所有场景都用同一个选择。",
  "**{N:Taille de l'écran (toutes les scènes)}**：黄色框的大小，单位是像素。这个大小的图片正好把它填满。",
  "**{N:Adapter à l'écran du joueur}**：玩家的屏幕形状不同时怎么办。**{N:Garder la forme}**会加黑边，**{N:Étirer}**会让图片稍微变形，**{N:Remplir}**会显示框外的布景。",
  "**{N:Vitesse de « Déplacer de »}**：选择**{N:La même partout}**，对象在所有设备上的速度就都一样。",
 ]),
 ('tip', "一开始就选好形状。以后再改，就要重新摆放对象。"),

 ('h2', "分享项目", 'partager'),
 ('p', "**{N:Partager le projet (zip)...}**窗口用来保存一份副本，或者把项目交给同样有 YopNext 的人。"),
 ('img', 'projet_3.jpg', "导出或导入项目"),
 ('ul', [
  "**{N:Exporter le projet (zip)}**：整个项目放在一个文件里，包括图片和声音。选择保存的位置。",
  "**{N:Importer un projet (zip)...}**：收到的项目会加到你的项目里。正在打开的项目不变。",
 ]),
 ('tip', "不时做一份副本，并保存在平板以外的地方。"),
 ('tip', "**把项目保存在网上**：导出时，在询问文件保存位置的窗口里选择 **Google Drive** 或 **Dropbox**（需要已安装该应用）。即使平板坏了，项目也还在。"),

 ('h2', "发布游戏", 'publier'),
 ('p', "**{N:Publier le jeu (APK, page web)...}**窗口制作完成的游戏：玩家不需要 YopNext。"),
 ('img', 'projet_4.jpg', "先是游戏名字，然后每种游戏一个按钮"),
 ('ul', [
  "**{N:Nom du jeu}**：图标下面显示的名字。",
  "**{N:Identifiant Android (vide = automatique)}**：留空就行，YopNext 会处理。如果要填写，请用英文字母写成几个词，不要空格，用点隔开：`myname.mygame`。",
  "**{N:Exporter le jeu en APK (Android)}**：安装到 Android 手机或平板上的文件。",
  "**{N:Exporter le jeu web (un fichier HTML)}**：在电脑或手机的浏览器里打开的网页。",
  "**{N:Exporter le jeu pour Windows (.exe)}**：Windows 游戏，只有电脑版 YopNext 才有。请看[电脑版 YopNext](guide:pc)。",
 ]),
 ('tip', "要更新已经安装的游戏，请保持同样的名字和同样的标识，并用同一个安装的 YopNext 导出。"),

 ('h2', "如果不起作用", 'souci'),
 ('ul', [
  "**游戏周围有黑边**：屏幕形状和框不一样。试试**{N:Remplir}**。",
  "**Android 不让安装 APK**：它询问时，请允许安装未知应用。",
  "**网页游戏没有音乐**：点一下屏幕，浏览器在等这个动作。",
  "**标识不被接受**：至少要有两个词，用点隔开。",
 ]),

 ('h2', "更进一步", 'plus'),
 ('p', "想换项目，请看[主页](guide:accueil)。只想设置一个场景，请看[场景设置](guide:scene)。"),
]
