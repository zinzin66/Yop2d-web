"""Guide « L'écran d'accueil » (YopNext), en chinois. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "YopNext 的主页"
MENU = "主页"
SOUS_TITRE = "教程 · 附截图"
DESCRIPTION = "YopNext 的第一个画面：找到你的项目、创建游戏、打开示例、安装模块，以及设置语言或按钮大小。"
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ 适用于 YopNext，测试版 254 起。截图为英语界面。"
PIED = "YopNext · 主页"
BLOCS = [
 ('h2', "有什么用", 'but'),
 ('p', "这是 YopNext 的第一个画面。上方有 3 个标签页：**{N:Mes projets}**、**{N:Exemples}**和**{N:Modules}**。在左边选择，在右边查看详情和按钮。"),
 ('img', 'accueil_1.jpg', "{N:Mes projets}标签页：左边是项目，右边是选中的项目"),

 ('h2', "{N:Mes projets}", 'projets'),
 ('p', "点一个项目可选中它，再点一次就打开。右边有："),
 ('ul', [
  "**{N:Ouvrir}**：修改项目。**{N:▶  Jouer}**：马上开始游戏。",
  "**{N:Renommer...}**：更改名称。",
  "**{N:Dupliquer}**：复制一份，做大改动之前很有用。",
  "**{N:Copies...}**：YopNext 会自动保留最近 3 个版本，每工作 10 分钟保存一个。点**{N:Revenir à cette version}**可以找回旧版本。",
  "**{N:Supprimer}**：YopNext 会先问你是否确定。",
  "上方的**{N:Importer (zip)...}**：添加别人以 .zip 文件发给你的 YopNext 项目。",
 ]),
 ('att', "删除的项目会**永远**消失，备份也一起删除。"),

 ('h2', "{N:Nouveau projet}", 'nouveau'),
 ('ol', [
  "点上方的**{N:+ Créer un projet...}**。",
  "写下游戏的名称。",
  "选择第一个场景：**2D**、**3D** 或**{N:Novel}**（有选项的故事）。",
  "选择屏幕方向，**{N:Paysage (couché)}**或**{N:Portrait (debout)}**，然后点**{N:Créer}**。",
 ]),
 ('img', 'accueil_2.jpg', "{N:Nouveau projet}窗口"),
 ('tip', "选错了屏幕方向？以后可以在项目里更改：**{N:Projet}** → **{N:Écran du jeu...}**。"),

 ('h2', "{N:Exemples}", 'exemples'),
 ('p', "现成的游戏和演示，可以打开来玩，也可以看看它们是怎么做的。"),
 ('img', 'accueil_3.jpg', "{N:Exemples}标签页：右边是选中的示例"),
 ('ol', [
  "用筛选按钮或**{N:Chercher}**找到一个示例。",
  "点它阅读说明，然后点**{N:Ouvrir}**。需要时会自动下载。",
  "你的副本现在在**{N:Mes projets}**里：里面的一切都可以修改。",
 ]),
 ('tip', "✓ 表示示例已经在你的设备上。**{N:Ouvrir}**会再次打开你的副本；**{N:Nouvelle copie}**会从原来的示例重新开始。"),

 ('h2', "{N:Modules}", 'modules'),
 ('p', "为你的游戏准备的更多图片、声音和乐器。只安装需要的，YopNext 就能保持小巧。"),
 ('img', 'accueil_4.jpg', "{N:Modules}标签页：大小写在每个名称下面"),
 ('ol', [
  "点一个模块，再点**{N:Installer}**。",
  "在你的项目中，打开**{N:Outils}** → **{N:Assets...}** → **{N:Bibliothèque YopNext}**。乐器则在**{N:Outils}** → **{N:Musique...}**里。",
  "拿你需要的东西：它会复制到你的项目中。",
 ]),
 ('tip', "可以删除模块来节省空间：你的项目会保留已经用到的内容。"),

 ('h2', "{N:Réglages} ⚙", 'reglages'),
 ('p', "点右上角的齿轮 ⚙。"),
 ('img', 'reglages/{langue}.png', "{N:Réglages}窗口"),
 ('ul', [
  "**{N:Langue}**：有 13 种语言可选。请看[选择语言](guide:langue)。",
  "**{N:Taille}**：**{N:Petite}**、**{N:Normale}**、**{N:Grande}**或**{N:Très grande}**，用来调整 YopNext 文字和按钮的大小。**{N:Petite}**给游戏留出的空间最多，适合电脑使用。你的游戏不会改变。",
  "**{N:Statistiques anonymes}**：如果不想发送，就取消勾选。",
  "**{N:Guides}**和 **Discord**：阅读帮助或提问。",
 ]),

 ('h2', "如果不起作用", 'souci'),
 ('ul', [
  "**示例列表几乎是空的**：需要联网。检查网络连接，然后点 ↻。",
  "**出现红字“{N:Mettez YopNext à jour}”**：这个示例需要比你的更新的 YopNext 版本。",
  "**文字太小**：点 ⚙，然后在**{N:Taille}**中选择**{N:Grande}**。",
  "**项目因失误而损坏**：选中它，然后点**{N:Copies...}**。",
 ]),

 ('h2', "更进一步", 'plus'),
 ('p', "想设置第一个场景，请看[场景设置](guide:scene)。想让主角动起来，请看[对象的行为](guide:comportement)。"),
]
