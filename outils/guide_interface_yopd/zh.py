"""Guide « Boutons et interface » (YopD), en chinois. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "按钮、滑块和进度条：YopD 的界面"
MENU = "按钮和界面"
SOUS_TITRE = "教程 · 附截图"
DESCRIPTION = "在 YopD 中放置和设置界面元素：带文本的按钮、滑块、开关、进度条，以及它们的颜色和样式，配有截图。"
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ 适用于 YopD，测试版 254 起。"
PIED = "YopD · 按钮和界面"
BLOCS = [
 ('h2', "有什么用", 'but'),
 ('p', "界面元素就是玩家在屏幕上点击或阅读的东西：按钮、滑块、生命条、计数器。"),

 ('h2', "放置元素", 'poser'),
 ('ol', [
  "在 2D 场景里，点**{N:+ Ajouter}**。",
  "选择一个元素，例如**{N:Bouton avec texte}**、**{N:Curseur}**、**{N:Interrupteur}**、**{N:Case à cocher}**或**{N:Barre de progression}**。",
  "把它拖到合适的位置，然后在右边的**{N:Réglages}**窗口里设置。",
 ]),
 ('tip', "如果游戏里的镜头会移动，请勾选**{N:Fixé à l'écran}**：元素会留在屏幕上的原位。"),

 ('h2', "设置按钮", 'bouton'),
 ('img', 'interface_1.jpg', "按钮的设置，在{N:Apparence}部分"),
 ('ul', [
  "**{N:Le texte}**：按钮上写的字。按钮**{N:Modifier le texte...}**会打开大窗口，说明见[文本](guide:texte)。",
  "**{N:Bouton ON / OFF}**：选“是”，按钮会保持按下，像开关一样。",
  "**{N:Couleur}**：按钮的颜色。",
 ]),

 ('h2', "更改样式", 'style'),
 ('p', "颜色下面的**{N:Style...}**按钮会打开一个小窗口。"),
 ('img', 'interface_2.jpg', "按钮的样式窗口"),
 ('ul', [
  "**{N:Couleur du texte}**：**{N:Auto}**会自动选择浅色或深色的字。",
  "**{N:Police}**：文字的字形。",
  "**{N:Couleur du cadre}**：按钮周围的一条线。粗细为 0 时没有线。",
  "**圆角**：从方形到完全圆形。",
  "**{N:Image}**：按钮里的图片，可以在文字旁边、上面，或者只有图片。",
 ]),
 ('p', "**{N:Style de départ}**会让一切恢复成最初的样子。"),
 ('p', "从测试版 260 起，其他元素也有自己的**{N:Style...}**按钮和各自的设置："),
 ('ul', [
  "**{N:Barre de progression}**：边框、圆角和**{N:Image}**：进度条变成你的图片，一点一点显示出来。",
  "**{N:Interrupteur}**和**{N:Curseur}**：边框、圆角、**{N:Couleur de la piste}**和**{N:Couleur du rond}**。",
  "**{N:Case à cocher}**：边框、圆角和**{N:Couleur du signe}**。",
  "**{N:Étoiles}**：**{N:Étoiles vides}**和**{N:Image}**，可以用你的图画代替星星。",
  "**{N:Joystick}**：**{N:Couleur de la boule}**、**{N:Image du socle}**和**{N:Image de la boule}**。",
  "**{N:Bouton d'action}**：文字颜色、字体、边框、**{N:Texte (vide = auto)}**和图片。",
 ]),

 ('h2', "滑块或进度条", 'curseur'),
 ('p', "**{N:Départ, min, max}**：游戏开始时的值、最小值和最大值。"),
 ('img', 'interface_3.jpg', "从 25 开始的滑块，范围是 0 到 100"),

 ('h2', "选择颜色", 'couleur'),
 ('p', "选一个现成的颜色，在大方块里滑动手指，或者输入颜色代码。吸管可以从场景里取色。"),
 ('img', 'interface_4.jpg', "从{N:Couleur}打开的颜色选择"),

 ('h2', "用节点连接", 'noeuds'),
 ('ul', [
  "**{N:Au clic sur un objet}**：玩家点了按钮。",
  "**{N:Quand un élément d'interface change}**：玩家改变了开关、复选框或滑块。",
  "**{N:Valeur d'un objet}**，设为**{N:Progression}**：读取滑块或进度条的值。",
  "**{N:Modifier la progression}**：填满或清空进度条。",
 ]),

 ('h2', "如果不起作用", 'souci'),
 ('ul', [
  "**按钮没有反应**：它需要一个**{N:Au clic sur un objet}**节点。",
  "**按钮被挡住了**：给它更大的 **Z**。",
  "**没有样式按钮**：请更新 YopD（测试版 260 或更新）。3D 场景里没有这个按钮。",
 ]),

 ('h2', "更进一步", 'plus'),
 ('p', "位置、大小和不透明度请看[对象设置](guide:objet)。想记住分数或选择，请看[变量](guide:variables)。"),
]
