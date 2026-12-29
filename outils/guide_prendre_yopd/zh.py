"""Guide « Prendre, tenir et lancer un objet » (YopNext), langue : zh. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "在 YopNext 中拿起、握住和投掷物体"
MENU = "拿起和投掷物体"
SOUS_TITRE = "教程 · 附截图"
DESCRIPTION = "在 YopNext 中捡起物体、拿在手里并抛出去：2D、3D 和第一人称视角，附节点图片。"
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ 适用于 YopNext，测试版 280 起。"
PIED = "YopNext · 拿起和投掷物体"
BLOCS = [
 ('p', "主角碰到球：他把球拿起来。玩家点按钮：球飞出去。2D 和 3D 的方法一样。"),
 ('img', 'prendre_1.jpg', "2D：球在手里，然后被扔出去"),

 ('h2', "准备物体", 'objets'),
 ('p', "诀窍：我们用**三个球**，而玩家以为只有一个。"),
 ('ul', [
  "**ball**：用来捡的球。在它的**{N:Tag}**框里写 `ball`。",
  "**held ball**：放在主角应该拿着它的位置，就在他旁边。",
  "**ball to throw**：放在地上，离游戏画面远一点。在**{N:Comportement}**里选择**{N:Tombe (gravité)}**。不要给它标签。",
 ]),
 ('p', "再创建一个[变量](guide:variables) `holding`，从 `0` 开始。`0` = 手是空的，`1` = 主角拿着球。"),
 ('p', "游戏开始时，手里的球挂到主角身上并隐藏："),
 ('img', 'prendre/{langue}/debut.png', "球会一直跟着主角"),

 ('h2', "捡起", 'ramasser'),
 ('p', "主角碰到球：它消失，手里的球出现。"),
 ('img', 'prendre/{langue}/ramasser.png', "**{N:Si variable}**：手里已经有东西时，他什么都不拿"),
 ('p', "在**{N:Détruire}**里选择**{N:L'objet concerné}**：就是他碰到的那个球。所以你可以放好几个标签相同的球。"),

 ('h2', "在 2D 中投掷", 'lancer-2d'),
 ('img', 'prendre/{langue}/lancer_2d.png', "球的一个副本从主角前面飞出，并稍微上升"),
 ('ul', [
  "**{N:Bouton appuyé}**：YopNext 会自动在屏幕上加上**{N:Action}**按钮。想修改它，请看[按钮和界面](guide:interface#hud)。",
  "**{N:Tirer}**：速度越大，球飞得越远。",
  "**{N:Pousser (angle, force)}**：`90` = 向上。力越大，球升得越高。想直线投掷，就去掉这个节点。",
  "**{N:Attendre}**，然后**{N:Donner un tag}**：半秒后，球又可以捡起来了。",
 ]),

 ('h2', "在 3D 中投掷", 'lancer-3d'),
 ('p', "还是同一串节点，只有两个不同："),
 ('img', 'prendre/{langue}/lancer_3d.png', "副本出现在手里，然后被扔出去"),
 ('ul', [
  "**{N:Faire apparaître}**：副本从手里的球那里出发。",
  "**{N:Régler la vitesse (3D)}**：**{N:Devant}** = 距离，**{N:Vers le haut}** = 抛的高度。想直线投掷，向上填 `0` 或 `1`。",
 ]),
 ('att', "在 3D 中，手里的球的**{N:Rotation (degrés)}**要和主角一样。否则球会往旁边或往后飞。"),

 ('h2', "用第一人称看到物体", 'yeux'),
 ('p', "在[场景设置的摄像机标签页](guide:camera-3d#vues)里，跟随你的主角，并选择**{N:Dans ses yeux}**视角。"),
 ('img', 'prendre_2.jpg', "3D，从主角的眼睛看：球在手里，然后被扔出去"),
 ('p', "然后调整手里的球。整个游戏中它都会是这个样子："),
 ('ul', [
  "**{N:Position}**：放在主角前面，稍微偏一边。想改高度，就拖动绿色箭头。",
  "**{N:Rotation (degrés)}**：转动它。想倾斜它，请看[移动、旋转、倾斜](guide:bandeau)。",
  "模型用**{N:Taille (%)}**，形状用三个尺寸。",
 ]),
 ('tip', "运行游戏看看，再修改。如果主角是人物，物体常常要放在他前面比较远的地方，大约 3 米：再近，摄像机就看不到它。"),
 ('p', "你的物体要和主角朝向不同，比如一把剑？加一个小方块，朝向和主角一样。游戏开始时也把它挂上并隐藏。然后在**{N:Faire apparaître}**里选择这个方块，代替手里的球。"),

 ('h2', "隐藏主角的身体", 'corps'),
 ('p', "用**{N:Dans ses yeux}**视角时，通常看不到身体。如果还是挡住画面，就把它变透明："),
 ('img', 'prendre/{langue}/corps.png', "主角看不见了，但还能捡东西"),
 ('p', "想连影子也去掉，在他的设置里取消勾选**{N:Fait de l'ombre}**。"),
 ('att', "不要对主角使用**{N:Cacher}**：隐藏的物体不再碰到任何东西，他就捡不了了。"),

 ('h2', "如果不起作用", 'souci'),
 ('ul', [
  "**他什么都捡不起来**：检查球上和节点里的标签写得是否一样。",
  "**刚扔出去又马上拿回来**：要扔的球不能有标签，而且需要**{N:Attendre}**节点。",
  "**球停在空中**：给要扔的球设置**{N:Tombe (gravité)}**行为。",
  "**看不到手里的球**：把它往主角前面移远一点。",
 ]),
]
