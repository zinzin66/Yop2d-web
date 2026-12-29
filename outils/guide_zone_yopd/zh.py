"""Guide « Zone de contact » (YopNext), langue zh. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "设置物体的接触区域"
MENU = "接触区域"
SOUS_TITRE = "指南 · 附截图"
DESCRIPTION = "在 YopNext 中，接触区域工具决定图像真正碰到其他物体的部分：矩形、圆形、自动轮廓或手动放点。图案周围的空白不再产生接触。"
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ 适用于 YopNext 测试版 286 及以后。"
PIED = "YopNext · 接触区域"
BLOCS = [

 ('h2', "有什么用", 'but'),
 ('p', "图像总是一个矩形，但你的图案并没有填满它。**接触区域**就是真正会碰到的部分：球会停在图案上，而不是停在周围的空白处。再也不用在角色后面藏一个看不见的圆了。"),

 ('h2', "1. 打开工具", 'ouvrir'),
 ('p', "有三种方法，打开的是同一个界面（仅限 2D）："),
 ('ul', [
  "从物体打开：点按物体，再点按 **{N:Réglages}** 窗口顶部四角带点的图标。**{N:Comportement}** 部分里也有 **{N:Zone de contact...}** 按钮。",
  "从菜单打开：**{N:Outils}**，然后 **{N:Zone de contact...}**。",
  "从图像打开：**{N:Outils}**，**{N:Assets...}**，点按一张图像，然后 **{N:Zone}**。",
 ]),
 ('img', 'zone_1.jpg', "右上方的图标，以及 {N:Comportement} 部分里的 {N:Zone de contact...} 按钮"),

 ('h2', "2. 选择形状", 'forme'),
 ('ul', [
  "**{N:Rectangle}**：拖动白色圆点。**{N:Serrer sur le dessin}** 会立刻给出合适的大小。",
  "**{N:Rond}**：最适合球或圆形角色。",
  "**{N:Automatique}**：YopNext 沿着图案的轮廓，不含透明部分。用 **{N:Simple}**、**{N:Moyen}** 或 **{N:Précis}** 调整精细程度。",
  "**{N:À la main}**：由你自己放置各个点。",
 ]),
 ('img', 'zone_2.jpg', "{N:Automatique} 沿着 L 形图案：空缺处不再算在内"),
 ('tip', "不需要保存：所有改动会立刻保留。弄错了？点按 **↶**。"),

 ('h2', "3. 手动放置点", 'points'),
 ('p', "先用 **{N:Automatique}**，再点按 **{N:Retoucher les points}**：你只需要修正。"),
 ('ul', [
  "拖动一个点来移动它。",
  "点按两个点之间的小 **+** 来添加一个点。",
  "选中一个点，然后点按 **{N:Enlever le point}**。",
  "用两根手指放大，可以更精确。",
 ]),
 ('img', 'zone_3.jpg', "橙色的点就是正在移动的点"),

 ('h2', "4. 所有图像，还是只有一个物体？", 'qui'),
 ('p', "区域和图像保存在一起：所有显示这张图像的物体都会使用它，这就是 **{N:Cette image partout}**。如果从物体打开工具，可以选择 **{N:Cet objet seulement}**：其他物体不会改变。"),

 ('h2', "5. 不启动游戏就能试", 'essayer'),
 ('p', "点按 **{N:Essayer}**，再把橙色球拖到图案上：YopNext 会告诉你有没有碰到。**{N:Faire tomber des balles}** 可以看到球在上面怎样滚动。"),
 ('img', 'zone_4.jpg', "橙色球在区域上：接触了"),

 ('h2', "小知识", 'savoir'),
 ('ul', [
  "**平台角色**：最好用圆形或矩形。轮廓太精细时，角色可能会卡在小角上。",
  "**动画角色**：所有画面共用同一个区域。",
  "**新图像**：第一次放置时，YopNext 会给图案加上贴身的矩形。项目里已经用过的图像不会改变。",
  "**手指**：**{N:Au clic sur un objet}** 始终对整张图像有反应。",
 ]),

 ('h2', "如果不起作用", 'souci'),
 ('ul', [
  "**可以直接穿过去**：物体设置成了 **{N:Décor (traversable)}**。请在 **{N:Comportement}** 部分选择 **{N:Solide (ne bouge pas)}**。",
  "**接触后什么也没发生**：区域只决定形状。要触发动作，需要用 **{N:Quand se touchent}** 节点。",
 ]),

 ('h2', "继续学习", 'plus'),
 ('p', "用[行为](guide:comportement)选择物体的移动方式，或用[修图](guide:retouche)去掉图像的背景。"),
]
