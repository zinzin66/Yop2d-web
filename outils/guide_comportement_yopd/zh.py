"""Guide « Comportement » (YopNext), en chinois. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "YopNext 中对象的行为"
MENU = "行为"
SOUS_TITRE = "教程 · 附截图"
DESCRIPTION = "在 YopNext 中，行为让对象不用任何节点就能行走、跳跃、下落或巡逻。8 种移动方式和全部设置，附截图。"
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ 适用于 YopNext，测试版 254 起。截图为英语界面。"
PIED = "YopNext · 行为"
BLOCS = [
 ('h2', "有什么用", 'but'),
 ('p', "**行为**决定对象在游戏中怎样移动：挡路、下落、跑跳、巡逻……从列表里选一个，调几个数字，**不用任何节点**就能动起来。"),
 ('p', "节点留给其他事情：数金币、失去生命、打开门。"),

 ('h2', "1. 打开窗口", 'ouvrir'),
 ('ol', [
  "在场景中点你的对象，右侧会打开**{N:Réglages}**窗口。",
  "向下滚动到**{N:Comportement}**部分。菜单显示对象的移动方式，在这里就可以更改。",
  "点下面的**{N:Réglages...}**，打开大的**{N:Comportement}**窗口。",
 ]),
 ('img', 'comportement_1.jpg', "已选中对象“pantin 1”。右侧是{N:Comportement}部分和它的{N:Réglages...}按钮"),

 ('h2', "2. 看懂窗口", 'fenetre'),
 ('ul', [
  "**{N:Façon de bouger}**：8 个选项。下面有一句话说明当前选中的那个。",
  "**{N:Mouvement}**：速度、跳跃、距离……",
  "**{N:Physique}**：重量、弹跳、重力……",
  "**{N:Il est aussi...}**：额外的勾选框，例如**{N:Une échelle}**。",
 ]),
 ('tip', "窗口只显示当前选项用得到的设置。不需要确认：点叉号关闭，再点**{N:▶  Jouer}**试一试。"),

 ('h2', "布景和固体", 'decor'),
 ('p', "**{N:Décor (traversable)}**：对象什么都不挡，可以从它前面或后面经过。适合背景、云朵、花。"),
 ('p', "**{N:Solide (ne bouge pas)}**：对象会挡住其他对象，自己不动。适合地面、墙、固定的箱子。"),
 ('img', 'comportement_2.jpg', "{N:Solide (ne bouge pas)}方式和它的三个勾选框"),
 ('ul', [
  "**{N:Capteur (détecte, sans choc)}**：可以穿过它，但**{N:Quand se touchent}**这样的节点照样有效。适合金币或终点线。",
  "**{N:Traversable par dessous}**：角色可以从下面跳穿平台，落在上面。",
  "**{N:Une échelle}**：勾选了**{N:Grimpe aux échelles}**的角色可以爬上去。做梯子最好选**{N:Décor (traversable)}**：固体对象会挡住去路。",
 ]),
 ('tip', "物体在图案周围的空白处就碰到了？请设置它的[接触区域](guide:zone)。"),

 ('h2', "下落", 'tombe'),
 ('p', "选**{N:Tombe (gravité)}**，对象会下落、滚动、弹跳，也能被推动：球、箱子、石头。"),
 ('img', 'comportement_3.jpg', "{N:Tombe (gravité)}方式：全部在{N:Physique}一栏设置"),
 ('ul', [
  "**{N:Poids (densité)}**：数字越大，对象越难推动。它不会因此落得更快。",
  "**{N:Rebond (0 à 1)}**：0 = 不弹。做球可以试试 `0.8`。",
  "**{N:Frottement (0 = glace)}**：0 = 像在冰上一样滑。",
  "**{N:Gravité (0 = flotte)}**：1 = 正常，2 = 更强，0 = 漂浮，负数 = 上升。",
  "**{N:Freinage}**和**{N:Freinage de rotation}**：数字越大，对象减速越快，或越快停止旋转。",
  "**{N:Ne tourne pas}**：对象保持直立，不会翻倒。",
  "**{N:Objet très rapide (balle)}**：如果高速抛出的对象会穿墙，就勾选它。",
 ]),

 ('h2', "平台角色", 'plateforme'),
 ('p', "选**{N:Personnage de plateforme}**，主角会走、跳、爬。玩家的按钮会在游戏中自动出现在屏幕上。"),
 ('img', 'comportement_4.jpg', "{N:Personnage de plateforme}方式和它的跳跃设置"),
 ('ul', [
  "**{N:Commandes}**：**{N:Boutons}**（< 和 > 键）、**{N:Joystick}**、**{N:Pencher}**（倾斜设备）或**{N:Aucune}**（由你的节点负责）。",
  "**{N:Vitesse (m/s)}**：4 = 每秒前进 4 米。",
  "**{N:Hauteur de saut (m)}**：数字越大，跳得越高。",
  "**{N:Sauts à la suite}**：2 = 二段跳。",
  "**{N:Grimpe aux échelles}**：把摇杆向上推，或按住跳跃按钮，就能爬上勾选了**{N:Une échelle}**的对象。",
  "**{N:L'image se retourne}**：图片朝向前进的方向。请把它画成朝右。",
 ]),
 ('tip', "短按是小跳，长按是大跳。"),
 ('att', "地面必须设为**{N:Solide (ne bouge pas)}**，否则角色会穿过地面掉下去。"),

 ('h2', "俯视角色", 'dessus'),
 ('p', "选**{N:Personnage vu de dessus}**，角色可以朝各个方向移动，不会下落：冒险游戏、迷宫、飞船。"),
 ('img', 'comportement_5.jpg', "{N:Personnage vu de dessus}方式：已经选好摇杆"),
 ('ul', [
  "**{N:Commandes}**：**{N:Joystick}**、**{N:Pencher}**或**{N:Aucune}**。",
  "**{N:Directions}**：可以用**{N:4 directions}**禁止斜向移动，也可以只保留左右或只保留上下。",
 ]),

 ('h2', "巡逻", 'patrouille'),
 ('p', "选**{N:Patrouille}**，对象会自己来回走，碰到墙就转身：敌人、守卫。"),
 ('img', 'comportement_6.jpg', "{N:Patrouille}方式和它的{N:Poursuit le héros (m)}设置"),
 ('ul', [
  "**{N:Départ vers}**：先朝哪边走。向上或向下时，它会飞。",
  "**{N:Distance (m)}**：从你放置的位置出发能走多远。",
  "**{N:Pause au bout (s)}**：往回走之前等多久。",
  "**{N:Demi-tour au bord du vide}**：它不会从平台上掉下去。",
  "**{N:Poursuit le héros (m)}**：主角比这个距离更近时，敌人就会追过去。0 = 从不追。",
 ]),
 ('att', "敌人只追设为**{N:Personnage de plateforme}**的对象，而且它们的**{N:Commandes}**不能是**{N:Aucune}**。"),

 ('h2', "移动平台", 'mobile'),
 ('p', "选**{N:Plateforme mobile}**，对象会来回移动，并带着站在上面的角色。做电梯时，把**{N:Départ vers}**设为**{N:Haut}**。"),
 ('img', 'comportement_7.jpg', "{N:Plateforme mobile}方式：速度、方向、距离和停顿"),
 ('p', "它碰到墙不会停，总会走完全部距离。如果主角要能从下面上来，就勾选**{N:Traversable par dessous}**。"),

 ('h2', "手指拖动", 'glisse'),
 ('p', "选**{N:Glissé au doigt}**，玩家可以用手指抓住对象并移动它。松开后对象会下落。做拼图时把**{N:Gravité (0 = flotte)}**设为 0：它会停在松手的地方。"),

 ('h2', "在 3D 中", '3d'),
 ('p', "窗口一样，设置少一些。**{N:Personnage de plateforme}**叫做**{N:Personnage (joystick, saut)}**，没有**{N:Personnage vu de dessus}**。从测试版 282 起，还有**{N:Voiture}**：请看[做一辆汽车](guide:voiture)。"),

 ('h2', "在 3D 中走进房子：碰撞形状", 'forme'),
 ('p', "从测试版 271 开始，**{N:Forme solide}**设置（**{N:Physique}**一栏）决定用什么形状挡住其他对象。把 3D 模型从**{N:Décor (traversable)}**改为**{N:Solide (ne bouge pas)}**时，会自动选用**{N:Exacte}**。旧项目请自己选择。"),
 ('ul', [
  "**{N:Boîte}**：模型外面一个看不见的方盒。简单快速，但不能走进去。",
  "**{N:Exacte}**：模型的真实形状，包括空洞：可以从门进去，可以从拱门下走过。",
  "**{N:Simplifiée}**：没有空洞的外壳，更轻：适合石头。",
 ]),
 ('img', 'comportement_8.jpg', "门开着：骑士从两座房子之间走过"),
 ('tip', "使用**{N:Exacte}**时，会动的部件在你看到它的位置挡住：门关着就过不去，门开着就能通过。如果门打开时推开了你的角色，把对象旋转 180°。"),
 ('att', "设为**{N:Tombe (gravité)}**的对象永远没有空洞，即使选了**{N:Exacte}**：弹珠不会留在正在下落的碗里。"),
 ('tip', "小技巧：想让所有相同的物体得到相同的设置，点窗口上方的 **{N:Appliquer aux pareils}**（测试版 276）。参见 [用网格搭建（3D）](guide:grille)。"),

 ('h2', "在游戏中更改", 'jeu'),
 ('p', "节点**{N:Changer le comportement}**可以在游戏进行中给对象换一种移动方式：固体箱子开始下落，守卫停下来。停止游戏后，一切恢复原样。"),

 ('h2', "如果不起作用", 'souci'),
 ('ul', [
  "**对象掉出屏幕**：下面没有固体。把地面设为**{N:Solide (ne bouge pas)}**。",
  "**对象穿过地面**：看看它或地面是否勾选了**{N:Capteur (détecte, sans choc)}**，取消勾选。",
  "**角色不动**：看看**{N:Commandes}**，可能设成了**{N:Aucune}**；再确认速度不是 0。",
  "**敌人谁也不追**：**{N:Poursuit le héros (m)}**是 0，或者主角没有设为**{N:Personnage de plateforme}**。",
  "**角色不爬梯子**：需要两个勾选，角色勾选**{N:Grimpe aux échelles}**，梯子勾选**{N:Une échelle}**。",
 ]),

 ('h2', "更进一步", 'plus'),
 ('p', "用[动画工具](guide:animation)让主角的腿动起来，或者把调好的敌人存成[Prefab](guide:prefab)，想放十次都行。"),
]
