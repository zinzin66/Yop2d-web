"""Guide « Réglages de la scène » (YopNext), en chinois. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "YopNext 的场景设置"
MENU = "场景设置"
SOUS_TITRE = "教程 · 附截图"
DESCRIPTION = "YopNext 的场景设置窗口：每秒帧数、跟随主角的摄像机、背景、天空、重力、音乐和画面风格，不用任何节点。"
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ 适用于 YopNext，测试版 254 起。截图为英语界面。"
PIED = "YopNext · 场景设置"
BLOCS = [
 ('h2', "有什么用", 'but'),
 ('p', "这个窗口调整的是**整个场景**，而不是单个对象：摄像机、背景、重力、音乐、画面颜色。"),

 ('h2', "打开窗口", 'ouvrir'),
 ('ol', [
  "在右侧的**{N:Réglages}**窗口中，点上方的**{N:Réglages de la scène...}**。即使没有选中对象，这个按钮也在。",
  "点 5 个标签页中的一个：**{N:Affichage}**、**{N:Caméra}**、**{N:Ambiance}**、**{N:Physique, son}**或**{N:Image}**。",
 ]),
 ('img', 'scene_1.jpg', "{N:Réglages de la scène...}按钮就在对象名称和标签的下面"),
 ('tip', "这是场景**开始时**的状态。游戏中节点可以再改变它，以节点为准。"),

 ('h2', "{N:Affichage}", 'affichage'),
 ('p', "注意：这个标签页对**整个游戏**有效，其他标签页只对打开的场景有效。"),
 ('img', 'scene_2.jpg', "{N:Affichage}标签页"),
 ('ul', [
  "**{N:Images par seconde}**：**{N:Maximum}**最流畅，60 或 30 更省电。",
  "**{N:Montrer les images par seconde}**：游戏中显示一个小计数器，方便查看是否卡顿。",
  "**{N:Le joueur peut changer la qualité}**：游戏中出现一个齿轮，由玩家自己选择。",
  "**{N:Qualité 3D}**（3D）：选**{N:Automatique}**时，如果设备吃力，画质会自动降低。",
 ]),

 ('h2', "{N:Caméra}", 'camera'),
 ('p', "想让摄像机跟随主角，在**{N:Suivre l'objet}**中选中它就行了。"),
 ('img', 'scene_3.jpg', "2D 场景的{N:Caméra}标签页"),
 ('img', 'scene_6.jpg', "3D 场景的{N:Caméra}标签页"),
 ('ul', [
  "**{N:Vue}**（3D）：**{N:Comme dans l'éditeur}**、**{N:Derrière lui}**、**{N:Dans ses yeux}**或**{N:De dessus}**。要先选好跟随的对象。",
  "**{N:Champ de vision}**（3D）：数字大，看到的景物多；数字小，画面拉近。",
  "**{N:Distance de vue}**（3D）：超过这个距离的景物不再绘制。",
  "**{N:Garder la vue actuelle}**（3D）：游戏总是从你现在在编辑器里看到的视角开始。",
 ]),
 ('p', "想详细了解 4 种视角，请看[3D 场景的摄像机](guide:camera-3d)。"),

 ('h2', "{N:Ambiance}", 'ambiance'),
 ('p', "**2D 中**只有一个设置：**{N:Fond pendant le jeu}**。点**{N:Changer}**可以选黑色以外的颜色。启动游戏时就能看到。"),
 ('p', "**3D 中**先从缩略图里选一个天空，光线和雾会自动配合。然后可以再调整："),
 ('img', 'scene_7.jpg', "3D 场景的{N:Ambiance}标签页"),
 ('ul', [
  "**{N:Ciel}**：选了**{N:Couleur unie}**时，天空的颜色。",
  "**{N:Lumière générale}**：阴影处的光线。",
  "**{N:Brouillard}**：从**{N:Aucun}**到浓雾。",
  "**{N:Soleil}**：高度、方向和强度。靠近地平线时，影子会很长。",
 ]),

 ('h2', "{N:Physique, son}", 'physique'),
 ('p', "这里设置对象怎样下落，以及听到什么。"),
 ('img', 'scene_4.jpg', "{N:Physique, son}标签页"),
 ('ul', [
  "**{N:Gravité}**：数字越大，一切落得越快。0 = 全部漂浮。",
  "**{N:Musique}**：你的资源里的一首音乐、**{N:Silence}**，或选**{N:Rien ne change}**保留上一个场景的音乐。",
  "**{N:Volume}**：音乐的音量。",
 ]),

 ('h2', "{N:Image}", 'image'),
 ('p', "这个标签页像电影调色一样改变整个画面的颜色。先选一个**{N:Style tout prêt}**，例如**{N:Cinéma}**或**{N:Rêve}**，想要的话再调滑块。"),
 ('img', 'scene_5.jpg', "{N:Image}标签页和它的第一页{N:Couleurs et netteté}"),
 ('ul', [
  "**{N:Bords lissés}**：对象的边缘不那么像锯齿。",
  "**{N:Exposition}**：画面更亮或更暗。",
  "**{N:Saturation}**：100 = 正常，0 = 黑白。",
  "**{N:Température}**：左边是冷色，右边是暖色。",
  "**{N:Lumières et objectif}**：第二页，有灯光光晕、暗角、颗粒和速度模糊（只在游戏中可见）。",
 ]),
 ('tip', "想一次全部去掉，选**{N:Aucun effet}**风格。"),

 ('h2', "如果不起作用", 'souci'),
 ('ul', [
  "**摄像机不跟随主角**：**{N:Suivre l'objet}**还是**{N:Aucun}**，或者有节点改变了摄像机。",
  "**游戏中背景一直是黑色**：在 2D 中，到**{N:Ambiance}**标签页更改**{N:Fond pendant le jeu}**。",
  "**听不到音乐**：看看**{N:Musique}**和**{N:Volume}**，再看看设备的音量。",
  "**游戏卡顿**：选**{N:Aucun effet}**风格，3D 中把**{N:Qualité 3D}**设为**{N:Basse}**。",
 ]),

 ('h2', "更进一步", 'plus'),
 ('p', "想设置单个对象，请看[对象的行为](guide:comportement)。想自己作曲，请看[制作音乐](guide:musique)。"),
]
