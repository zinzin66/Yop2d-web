TITRE = "在 YopNext 里做一辆能开的汽车"
MENU = "做一辆汽车（3D）"
SOUS_TITRE = "教程 · 附截图"
DESCRIPTION = "在 YopNext 里做一辆能加速、刹车、漂移和跳跃的 3D 汽车，不用任何节点：操控方式、5 种预设、各项设置、用你自己的 3D 模型。"
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ 适用于 YopNext，测试版 282 起。截图为法语界面。"
PIED = "YopNext · 做一辆汽车（3D）"
BLOCS = [

 ('h2', "现成的汽车", 'prete'),
 ('ol', [
  "在 3D 场景里，点**{N:+ Ajouter...}**，再点**{N:Voiture}**。",
  "点**{N:▶  Jouer}**。它**不用任何节点**就能开，摄像机会跟着它。",
 ]),
 ('img', 'voiture_1.jpg', "测试项目：小卡车、操控按钮和速度表"),

 ('h2', "驾驶", 'conduire'),
 ('ul', [
  "**{N:Accélérer}**：向前开。**{N:Freiner}**：刹车。按住不放：倒车。",
  "**<** 和 **>**：转弯。",
  "转弯时按**{N:Frein à main}**：漂移。",
  "在电脑上：用键盘方向键，空格键是手刹。",
 ]),
 ('img', 'voiture_2.jpg', "用{N:Frein à main}过弯：车会滑动并留下轮胎印"),

 ('h2', "各项设置", 'reglages'),
 ('p', "选中汽车。在**{N:Réglages}**的**{N:Comportement}**部分，点**{N:Réglages...}**。"),
 ('img', 'voiture_3.jpg', "运动方式{N:Voiture}和它的设置"),
 ('ul', [
  "**{N:Commandes}**：**{N:Flèches et pédales}**、**{N:Joystick et pédales}**、**{N:Joystick seul}**（上 = 加速，下 = 刹车）或**{N:Pencher l'appareil}**。",
  "**{N:Modèle}**：**{N:Petite voiture}**、**{N:Voiture de course}**、**{N:Tout-terrain}**、**{N:Camion}**或**{N:Kart}**。一次填好六个数字。",
  "**{N:Adhérence (%)}**：数字越小，越容易打滑。",
  "**{N:Suspension (%)}**：数字小 = 软，车身会晃；数字大 = 硬。",
  "**{N:Braquage (°)}**：数字越大，转弯越急。",
  "**{N:Se remet sur ses roues}**：翻车后，2 秒后会自己翻正。",
 ]),
 ('tip', "先选预设，再改数字：换预设会替换所有数字。"),

 ('h2', "用你自己的 3D 模型", 'modele'),
 ('ol', [
  "导入你的模型，放进场景。",
  "在**{N:Réglages}**的**{N:Comportement}**部分，选**{N:Voiture}**。",
 ]),
 ('p', "如果车轮是单独的部件，而且名字以 `wheel` 或 `roue` 开头，车轮就会转。否则车照样能开，只是车轮不动。"),

 ('h2', "没有玩家的汽车", 'seule'),
 ('p', "把**{N:Commandes}**设为**{N:Aucune}**：车会停着不动。想让它自己开，把**{N:Au démarrage}**连到**{N:Avancer}**节点：5 = 每秒 5 米，也就是 18 km/h。"),

 ('h2', "声音、扬尘和速度表", 'bruit'),
 ('ul', [
  "**{N:Son du moteur...}**：引擎声，一开始是关闭的。请看[引擎、扬尘和轮胎印](guide:objet#moteur)。",
  "**{N:Poussière et traces...}**：现成的汽车已经打开。",
  "**{N:Compteur de vitesse}**：把它加到你的 HUD 场景里。它显示摄像机跟随的物体的速度。",
 ]),
 ('img', 'voiture_4.jpg', "它从跳台上飞起来"),

 ('h2', "如果不起作用", 'souci'),
 ('ul', [
  "**列表里没有{N:Voiture}**：它只在 3D 场景里才有。",
  "**一加速就往后退**：你的模型车头朝反了。在 3D 软件里把它转过来，或者换一个模型。",
  "**它穿过了墙**：把墙设为**{N:Solide (ne bouge pas)}**。",
  "**摄像机不跟着它**：在**{N:Réglages de la scène...}**的**{N:Caméra}**部分，在**{N:Suivre l'objet}**里选它。",
  "**旧项目里的车不能漂移**：它还是一个角色。在**{N:Comportement}**里选**{N:Voiture}**。",
 ]),

 ('h2', "更进一步", 'plus'),
 ('p', "在**{N:Exemples}**里打开在线项目“汽车测试”：有跳台、绕桩、箱子和颠簸路。也请看[3D 场景的摄像机](guide:camera-3d)和[行为](guide:comportement)。"),
]
