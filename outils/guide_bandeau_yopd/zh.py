"""Guide « Bouger, tourner, pencher (3D) » (YopD), langue : zh. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "在 YopD 里移动、旋转和倾斜 3D 物体"
MENU = "移动、旋转、倾斜（3D）"
SOUS_TITRE = "教程 · 附截图"
DESCRIPTION = "YopD 里 3D 物体的小工具条：移动、旋转、倾斜、放大、贴地。可以做滑梯、屋顶或横放的木桶。"
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ 适用于 YopD，测试版 280 起。截图为法语界面。"
PIED = "YopD · 移动、旋转、倾斜（3D）"
BLOCS = [
 ('h2', "有什么用", 'but'),
 ('p', "在 3D 场景里，点一下物体就会出现一条小工具条。用它可以移动、旋转、倾斜物体，还能改变大小：滑梯、屋顶、横放的木桶。"),
 ('img', 'bandeau_1.jpg', "上方的工具条：这里选中的是滑梯"),

 ('h2', "工具条上的按钮", 'boutons'),
 ('ul', [
  "**{N:Bouger}**：箭头只让物体朝一个方向移动。黄色圆环让它旋转。",
  "**{N:Tourner}**：**黄色**圆环旋转物体，**红色**圆环让它前倾或后仰，**蓝色**圆环让它左倾或右倾。",
  "**{N:Taille}**：彩色方块只朝一个方向拉伸物体。白色方块整体放大。",
  "**{N:Au sol (bandeau)|Au sol}**：把物体放到地面上，倾斜着也可以。",
  "**{N:Droit (bandeau)|Droit}**：物体不再倾斜。",
  "**X**：关闭工具条，不再选中任何物体。没有空白处可点时很方便。",
 ]),
 ('img', 'bandeau_3.jpg', "使用 {N:Taille}：三个彩色方块，中间是白色方块"),
 ('tip', "工具条挡住了？拖动它左边的把手（3 条小横线）。YopD 会记住它的位置。"),

 ('h2', "做一个滑梯", 'pencher'),
 ('ol', [
  "用 **{N:+ Ajouter...}** 添加一个 **{N:Cube}**。用 **{N:Taille}** 把它拉成木板。",
  "点 **{N:Tourner}**，拖动红色圆环。会显示角度，每 15° 自动吸附。",
  "点 **{N:Bouger}**，用绿色箭头把木板升高。",
  "在 **{N:Réglages}** 的 **{N:Comportement}** 部分，选择 **{N:Solide (ne bouge pas)}**。",
  "在上方添加一个 **{N:Boule}**，设为 **{N:Tombe (gravité)}**。运行游戏：它会一直滚到底。",
 ]),
 ('img', 'bandeau_2.jpg', "用红色圆环把木板倾斜了 30°"),

 ('h2', "精确的角度", 'angle'),
 ('p', "在 **{N:Réglages}** 的 **{N:Place}** 部分有三行：**{N:Rotation (degrés)}**、**{N:Pencher en avant / en arrière}** 和 **{N:Pencher à gauche / à droite}**。输入数字或拖动滑块。"),
 ('img', 'bandeau_4.jpg', "屋顶：一边倾斜 35，另一边 -35"),

 ('h2', "如果不起作用", 'souci'),
 ('ul', [
  "**看不到工具条**：只有在 3D 场景里选中物体时才有。如果 **{N:Pinceau}** 或其他网格工具开着，请先收起来。",
  "**按钮是灰色的**：物体上了锁，或者屏幕上方的 **{N:Déplacer}** 没有打开。",
  "**没有红色和蓝色圆环**：设为 **{N:Personnage (joystick, saut)}** 或 **{N:Patrouille}** 的物体始终保持直立。",
  "**球穿过了木板**：木板没有设为 **{N:Solide (ne bouge pas)}**。",
  "**在游戏中倾斜**：目前还不能用节点来做。**{N:Tourner}** 节点只能让物体原地旋转。",
 ]),

 ('h2', "更进一步", 'plus'),
 ('p', "在 **{N:Exemples}** 里打开在线项目“倾斜测试”：有滑梯、一块待倾斜的木板和一个没完成的屋顶。也可以看看 [用网格搭建](guide:grille) 和 [行为](guide:comportement)。"),
]
