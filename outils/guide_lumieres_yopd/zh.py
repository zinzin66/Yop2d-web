"""Guide « Régler les lumières » (YopNext), langue : zh. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "在 YopNext 中设置 2D 和 3D 灯光"
MENU = "设置灯光"
SOUS_TITRE = "教程 · 附截图"
DESCRIPTION = "在 YopNext 里制作夜晚、放置灯并改变亮度：2D 和 3D，在编辑器里或用节点，配有图片。"
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ 适用于 YopNext，测试版 276 起。"
PIED = "YopNext · 设置灯光"
BLOCS = [
 ('h2', "2D：夜晚和会发光的物体", '2d'),
 ('p', "在 2D 中，一开始到处都是亮的。先制作夜晚，再选择会照明的物体。"),
 ('img', 'lumieres_1.jpg', "主角照亮 4 米，火照亮 2.5 米"),
 ('img', 'lumieres/{langue}/nuit_2d.png', "夜晚降临，然后主角照亮周围"),
 ('ul', [
  "**{N:Obscurité}**：`0` = 白天，`100` = 全黑。试试 `85`。",
  "**{N:Lumière}**：选择发光的物体，再设置距离（米）。`2` = 小光亮，`8` = 大光亮，`0` = 熄灭。",
 ]),
 ('tip', "光会跟着物体走。要有多盏灯，就给每个物体放一个 **{N:Lumière}** 节点。想在游戏中改变它，就用另一个数字再用一次这个节点。"),
 ('h2', "3D：放一盏灯", 'lampe'),
 ('p', "点 **{N:+ Ajouter...}**，打开 **{N:Lumières}** 分类："),
 ('ul', [
  "**{N:Lampe}**：照亮四周。",
  "**{N:Torche}**：一样，但带火焰，光会微微晃动。",
  "**{N:Projecteur}**：朝一个方向照。转动物体来对准。**{N:Effet}** 菜单里有 **{N:Vers l'avant}**、**{N:Vers le bas}** 和 **{N:Spectacle (tache nette, ombres)}**。",
 ]),
 ('p', "然后点你的灯。在 **{N:Réglages}** 窗口中："),
 ('ul', [
  "**{N:Couleur}**：决定光的颜色**和强度**。浅色照得亮，深色照得暗。",
  "**{N:Largeur, hauteur, profondeur}**：物体越大，照得越远。点 **{N:▶  Jouer}** 才能看清效果。",
 ]),
 ('img', 'lumieres_2.jpg', "同一盏灯的三种颜色：`#ffffff`、`#808080` 和 `#303030`"),
 ('h2', "3D：制作夜晚", 'nuit-3d'),
 ('p', "白天几乎看不出灯光。打开 **{N:Réglages de la scène}**，**{N:Ambiance}** 标签页："),
 ('ul', [
  "**{N:Force}**（**{N:Soleil}** 部分）：调低。`0` = 没有太阳。",
  "**{N:Lumière générale}**：选一个很深的颜色，比如深夜蓝。",
 ]),
 ('h2', "3D：在游戏中改变灯", 'jeu'),
 ('p', "**{N:Changer la couleur}** 节点也会改变灯的光。这里点一下灯，它就变暗："),
 ('img', 'lumieres/{langue}/lampe_couleur.png', "点一下，灯就变暗"),
 ('ul', [
  "`#ffffff`：最强，白色。",
  "`#808080`：弱一些。",
  "`#303030`：很弱。",
  "`#000000`：熄灭。",
 ]),
 ('tip', "想要暖光，试试 `#ffb060`；同样的颜色但更弱，用 `#805830`。"),
 ('p', "想分几步变暗，就在两个颜色之间放一个 **{N:Attendre}** 节点："),
 ('img', 'lumieres/{langue}/lampe_douce.png', "灯分两步变暗"),
 ('p', "**{N:Cacher}** 和 **{N:Montrer}** 节点也能关灯和开灯，但物体会和光一起消失。"),
 ('h2', "一盏闪烁的灯", 'gresille'),
 ('p', "灯随机地时强时弱，就像一个快坏的灯泡："),
 ('img', 'lumieres/{langue}/gresille.png', "YopNext 每秒随机选择十次：强或弱"),
 ('ul', [
  "**{N:Répéter toutes les}**：`0.1` 秒，次数填 `0` 就永不停止。连接它的 **{N:chaque}** 出口。",
  "**{N:Une chance sur 100}**：`70`% 的时候灯很亮（**{N:oui}** 出口），否则很暗（**{N:non}** 出口）。",
  "想要快坏的灯，用 `40`%。想要完全熄灭，用 `#000000` 代替 `#303030`。",
 ]),
 ('tip', "想要晃动的火焰，用 **{N:Torche}** 物体：它自己就会晃动，不需要节点。"),
 ('h2', "如果不行", 'souci'),
 ('ul', [
  "**3D 灯什么也照不亮**：场景太亮，或者布景太远。制作夜晚，或把灯放大。",
  "**2D 中 {N:Lumière} 节点没有效果**：缺少 **{N:Obscurité}** 节点，或者它的值是 `0`。",
  "**灯不够亮**：白色 `#ffffff` 就是最大值。在旁边再放一盏灯。",
  "**{N:Halo lumineux} 照不亮布景**：它只是画在物体周围的光晕。",
 ]),
 ('h2', "更进一步", 'plus'),
 ('p', "另请阅读 [场景设置](guide:scene) · [用节点做基础功能](guide:bases)"),
]
