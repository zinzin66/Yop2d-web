"""Guide « Caméra d'une scène 3D » (YopD), langue : zh. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "在 YopD 中设置 3D 场景的摄像机"
MENU = "3D 场景的摄像机"
SOUS_TITRE = "教程 · 附截图"
DESCRIPTION = "在 YopD 中选择 3D 游戏的视角：主角身后、主角眼中、从上往下，或和编辑器中一样，不用任何节点。"
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ 适用于 YopD，测试版 254 起。截图为法语界面。"
PIED = "YopD · 3D 场景的摄像机"
BLOCS = [
 ('h2', "有什么用", 'but'),
 ('p', "由你决定玩家怎样看到你的 3D 游戏：在主角身后、用主角的眼睛、从上往下……**不需要任何节点**。"),

 ('h2', "打开窗口", 'ouvrir'),
 ('img', 'camera3d_1.jpg', "{N:Réglages de la scène...} 按钮在右侧，对象标签的下方"),
 ('ol', [
  "在右侧的**{N:Réglages}**窗口中，点按**{N:Réglages de la scène...}**，再点按**{N:Caméra}**标签页。",
  "在**{N:Suivre l'objet}**中，选择你的主角或汽车。",
  "在**{N:Vue}**中，从 4 种视角里选一种，然后运行游戏查看效果。",
 ]),

 ('h2', "4 种视角", 'vues'),
 ('ul', [
  "**{N:Comme dans l'éditeur}**：摄像机保持你在编辑器中的角度，并跟随对象。",
  "**{N:Derrière lui}**：摄像机一直在它背后，并随它转动。适合赛车或冒险游戏。",
  "**{N:Dans ses yeux}**：看到它所看到的。适合探索或射击游戏。",
  "**{N:De dessus}**：摄像机在它正上方往下看。适合迷宫。",
 ]),
 ('img', 'camera3d_3.jpg', "{N:Vue} 菜单和它的 4 个选项"),
 ('tip', "一个一个试，留下你喜欢的。距离会按对象的大小自动调整。"),

 ('h2', "看得更宽或更远", 'champ'),
 ('img', 'camera3d_2.jpg', "3D 场景的 {N:Caméra} 标签页"),
 ('ul', [
  "**{N:Champ de vision}**：数字大，看到的景物更多；数字小，画面会拉近。初始值：50°。",
  "**{N:Distance de vue}**：超出这个距离的景物不再绘制。数字小一些，游戏可能更流畅。初始值：300 米。",
 ]),

 ('h2', "选择游戏开始时的视角", 'depart'),
 ('p', "当**{N:Suivre l'objet}**为**{N:Aucun}**，或使用**{N:Comme dans l'éditeur}**视角时，这些按钮才有用。不用它们的话，游戏会从你点按“运行”时编辑器中的视角开始。"),
 ('ul', [
  "**{N:Garder la vue actuelle}**：先在场景中把视角摆好。以后游戏总是从这里开始。",
  "**{N:Revoir la vue gardée}**：编辑器回到这个视角。",
  "**{N:Oublier la vue gardée}**：游戏重新从编辑器的视角开始。",
 ]),

 ('h2', "在游戏中切换视角", 'jeu'),
 ('p', "节点**{N:Vue de la caméra (3D)}**可以随时切换视角，例如点按一个按钮时。它有同样的选项；**{N:Vue normale}**让摄像机恢复成和编辑器中一样。"),

 ('h2', "用手指旋转摄像机", 'doigt'),
 ('p', "从测试版 278 开始：一个拇指让主角走动，另一个拇指让摄像机绕着主角转。"),
 ('ol', [
  "在**{N:Caméra}**标签页中，勾选**{N:Tourner la caméra au doigt}**。",
  "运行游戏：一个拇指放在摇杆上，另一个在屏幕其他任意位置滑动。",
 ]),
 ('img', 'camera3d_4.jpg', "一个拇指在摇杆上，另一个在滑动：摄像机绕着骑士转"),
 ('ul', [
  "**摄像机始终跟随主角**，摇杆会让主角朝摄像机看的方向走。",
  "**可用的视角**：**{N:Comme dans l'éditeur}**、**{N:Derrière lui}**和**{N:Dans ses yeux}**。使用**{N:De dessus}**时，手指不会转动任何东西。",
  "**靠近实心的墙时**，摄像机会靠近或升到主角上方。不是实心的物体挡不住它。",
  "**游戏进行中**：节点**{N:Caméra au doigt}**选择**{N:Autour du héros (3D)}**可以随时打开；**{N:Non}**则关闭。",
 ]),

 ('h2', "如果不起作用", 'souci'),
 ('ul', [
  "**选了视角却没有变化**：**{N:Suivre l'objet}**还是**{N:Aucun}**。",
  "**编辑器里没有任何变化**：这是正常的，选好的视角只有在运行游戏时才能看到。",
  "**游戏中视角自己变了**：有摄像机节点在这个设置之后运行，以节点为准。",
  "**远处的景物消失了**：调大**{N:Distance de vue}**，也看看**{N:Ambiance}**标签页里的雾。",
 ]),

 ('h2', "更进一步", 'plus'),
 ('p', "关于天空、太阳和雾，请看[场景设置](guide:scene)。想让主角动起来，请看[对象的行为](guide:comportement)。"),
]
