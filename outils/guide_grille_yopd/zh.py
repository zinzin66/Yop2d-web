"""Guide « Construire avec la grille (3D) » (YopNext), langue : zh. Mise en forme : voir outils/generer_yopd.py. Traduit par Claude, PAS RELU."""
TITRE = "在 YopNext 中用吸附网格搭建"
MENU = "用网格搭建（3D）"
SOUS_TITRE = "教程 · 附截图"
DESCRIPTION = "在 YopNext 里搭建 3D 房子或道路：网格让部件边对边贴合，有画笔、矩形和橡皮，墙也是实心的。"
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ 适用于 YopNext，测试版 276 起。截图为法语界面。"
PIED = "YopNext · 用网格搭建（3D）"
BLOCS = [
 ('h2', "有什么用", 'but'),
 ('p', "在 3D 场景里，吸附网格让部件边对边贴合：墙、地板、道路。你不用手动调整每个位置就能搭好房子。"),

 ('h2', "打开网格", 'allumer'),
 ('img', 'grille_1.jpg', "{N:Grille aimantée} 窗口：上方的网格按钮是蓝色的"),
 ('ol', [
  "打开一个 3D 场景，点上方 **{N:Déplacer}** 旁边的网格按钮。它会变蓝，并打开窗口。",
  "点一下建筑里的一面墙。",
  "点 **{N:Taille des cases}** 下面的 **{N:Comme l'objet}**，再点 **{N:Hauteur d'un étage}** 下面的：网格就会变成这面墙的大小。",
 ]),
 ('tip', "打开网格不会移动任何东西。叉号只关闭窗口，网格仍然开着：点网格按钮可以重新看到窗口，再点一次就关闭网格。"),

 ('h2', "放置一个部件", 'placer'),
 ('ul', [
  "**用手指拖动**：部件会贴到格子上。",
  "**{N:Tourner d'un quart}**：部件转 90°。",
  "**{N:Dupliquer à côté}**：在旁边放一个副本，边对边。",
  "**{N:Étage}**：用 − 和 + 选择楼层。新物体会出现在那一层，**{N:Y poser l'objet}** 会把选中的部件放到那一层。",
 ]),

 ('h2', "搭得更快：画笔、矩形、橡皮", 'pinceau'),
 ('p', "先点要复制的部件，再选一个工具："),
 ('ul', [
  "**{N:Pinceau}**：滑动手指，部件就放在手指下面。",
  "**{N:Rectangle}**：从一个角拖到另一个角。墙会围一圈，地板会填满。",
  "**{N:Gomme}**：划过要去掉的部件。只有和第一个碰到的部件相同的才会消失。",
 ]),
 ('img', 'grille_2.jpg', "用画笔，地板一块挨着一块放好"),
 ('img', 'grille_3.jpg', "用矩形：墙先围一圈，然后地板填满"),
 ('tip', "**↶** 一次撤销整个动作。绘制时想移动视图，用两根手指。想收起工具，再点它一次。"),

 ('h2', "一次让所有墙变实心", 'solide'),
 ('p', "网格打开时，添加的 3D 模型直接就是 **{N:Solide (ne bouge pas)}**，形状为 **{N:Exacte}**：墙会挡住玩家，门可以通过。它的副本也一样。网格关闭时，模型是 **{N:Décor (traversable)}**。"),
 ('p', "建筑已经搭好了？只设置一个部件："),
 ('ol', [
  "点一面墙。在 **{N:Réglages}** 的 **{N:Comportement}** 部分，点 **{N:Réglages...}**。",
  "选择 **{N:Solide (ne bouge pas)}**。",
  "在窗口上方点 **{N:Appliquer aux pareils}**。所有用这个模型做的墙都会得到相同的设置。",
 ]),
 ('img', 'grille_4.jpg', "数字表示还有多少个部件会被设置"),
 ('tip', "对每种部件重复一次：地板、门、窗。这个按钮在 2D 里也能用。对于简单形状（立方体、圆形……），只设置颜色和大小都相同的部件。"),

 ('h2', "如果不起作用", 'souci'),
 ('ul', [
  "**看不到网格按钮**：它只在 3D 场景里出现。",
  "**部件之间有缝**：格子和部件大小不同。点部件，再点 **{N:Comme l'objet}**。",
  "**橡皮留下了一个部件**：它上了锁。在物体列表里解锁。",
  "**画笔不接受 prefab**：请用 **{N:Dupliquer à côté}**。",
  "**草地走不过去了**：它添加时就是实心的。把它改回 **{N:Décor (traversable)}**。",
 ]),

 ('h2', "更进一步", 'plus'),
 ('p', "在 **{N:Exemples}** 里打开在线项目“吸附网格测试”：有一座搭好的房子和一些待拼的部件。也可以看看 [行为](guide:comportement) 和 [Prefab](guide:prefab)。"),
]
