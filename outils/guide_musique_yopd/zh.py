"""Guide « Créer une musique » (YopNext), en chinois simplifié (mêmes blocs que fr.py)."""
TITRE = "给你的游戏做音乐"
MENU = "音乐"
SOUS_TITRE = "指南 · 附截图"
DESCRIPTION = "在 YopNext 中，音乐工具让你不用懂任何乐理就能给游戏做音乐：摆放现成的音乐块，从 34 种乐器里挑选，或者让 YopNext 帮你编一首曲子。"
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ 适用于 YopNext 测试版 243 及以后。截图为法语界面。"
PIED = "YopNext · 音乐工具"
BLOCS = [
 ('h2', "我们要做什么", 'but'),
 ('p', "**音乐**工具用来给你的游戏做音乐，**完全不用懂乐理**。一首曲子由现成的**音乐块**（旋律、和弦、低音、节奏）组成，一块挨一块地摆好，就像搭积木。每一行由一种**乐器**来演奏。"),
 ('tip', "赶时间？点按**{N:Inventer...}**，选一种气氛，再点按**{N:Créer le son}**：点三下，音乐就做好了。"),

 ('h2', "1. 打开工具", 'ouvrir'),
 ('p', "在打开的项目里，点按**{N:Outils}**，然后点按**{N:Musique...}**。"),
 ('img', 'menus/{langue}/outils.png', "{N:Outils}菜单：{N:Musique...}在{N:Effets et sons}这一组里"),
 ('p', "也可以从 **{N:Assets}** 进入：**{N:Musiques}**文件夹，**{N:Créer}**按钮。要修改已经做好的曲子：在这个文件夹里选择它，然后点按**{N:Modifier}**。"),

 ('h2', "2. 工具的画面", 'ecran'),
 ('img', 'musique_2.jpg', "一首曲子：左边是乐器，右边是它们的音乐块，一个小节接一个小节"),
 ('ul', [
  "**左边**是**{N:Instruments}**：每种乐器占一行。**{N:Muet}**让它不出声，**{N:Seul}**让其他乐器都不出声，**绿色滑块**调节它的音量。",
  "**右边**是格子：带数字的列是**小节**（时间一点点往前走）。一个彩色的长方形就是一个**音乐块**。",
  "**上面**：曲子的**名字**、**{N:▶ Écouter}**、**{N:Vitesse}**、小节的数量（**–** 和 **+** 按钮），还有**{N:Boucle}**（音乐播完会马上从头再来，中间没有停顿）。",
  "**↶** 和 **↷** 用来退回上一步或重做，想用几次都行（从测试版 259 起）。",
 ]),
 ('tip', "用**两根手指**在格子上滑动，可以移动和缩放。用一根手指在乐器那一列上滑动，可以上下滚动它。"),

 ('h2', "3. 让 YopNext 来编曲", 'inventer'),
 ('ol', [
  "点按**{N:Inventer...}**。",
  "选一种气氛：**{N:Joyeux}**、**{N:Calme}**、**{N:Mystère}**、**{N:Donjon}**、**{N:Pirate}**……",
  "音乐马上开始播放。**再点一次同一种气氛**，就会换一个新点子。",
  "听到喜欢的，就点按**{N:Garder celle-ci}**。",
 ]),
 ('img', 'musique_3.jpg', "{N:Inventer une musique}：选一种气氛，YopNext 就会挑好音乐块和乐器"),
 ('p', "什么都不会丢：**↶**能把你之前的曲子找回来。"),

 ('h2', "4. 放一个音乐块", 'bloc'),
 ('ol', [
  "在某种乐器的那一行，点按格子里的一个**空格**。",
  "选择种类：**{N:Mélodies}**、**{N:Accords}**或**{N:Lignes de basse}**（如果是鼓：**{N:Rythmes}**）。",
  "小小的 **▶** 按钮可以试听一个音乐块。点按它的名字就能放上去。",
 ]),
 ('img', 'musique_4.jpg', "{N:Poser un bloc}：点 ▶ 试听，点名字放上去；气氛可以筛选列表"),
 ('p', "点按已经放好的音乐块，可以调整它：**{N:Modifier les notes}**、**{N:Répéter à la suite}**，或者把它拿掉。要**移动**它，用手指拖动就行。"),
 ('img', 'musique_9.jpg', "选中的积木块（白色边框）：它的设置显示在下方"),
 ('tip', "好听的曲子常常有四行：旋律、和弦、低音和节奏，而且都是**同一种气氛**。"),

 ('h2', "5. 更换乐器", 'instrument'),
 ('ol', [
  "点按左边的**乐器名字**。",
  "点按 **▶** 听听它的声音，再点按它的名字就选好了。",
 ]),
 ('img', 'musique_5.jpg', "{N:Changer d'instrument}：34 种乐器，按种类排好"),
 ('p', "有七种乐器**一直都在**（{N:Synthé}、{N:Nappe}、{N:Basse synthé}、{N:Boîte à rythmes}……）。**27 种真实乐器**（钢琴、吉他、小提琴、笛子、鼓……）放在一个小模块里：连上网络，点按一次**{N:Télécharger}**就可以了。"),
 ('p', "想再加一行：点按这一列最下面的**{N:+ Instrument}**。想去掉一行：点按它的名字，然后点按**{N:Enlever cette piste}**。"),

 ('h2', "6. 画出自己的音符", 'notes'),
 ('p', "在{N:Poser un bloc}窗口里，点按**{N:Dessiner mes notes}**（或者在已经放好的音乐块上点按**{N:Modifier les notes}**）。"),
 ('img', 'musique_6.jpg', "一个音乐块里的音符：横条的位置越高，音就越高；横条越长，音就越长"),
 ('ul', [
  "**点按**一个格子，就放上一个音符。**向右拖动**可以把它拉长。**再点一次**就把它去掉。",
  "**{N:Faciles}**只留下放在一起总是好听的音：最适合刚开始的时候。**{N:Blanches}**显示钢琴的白键，**{N:Toutes (musique)|Toutes}**显示全部的音。",
  "**{N:Une idée ?}**会帮你写一小段旋律。",
  "**{N:Défiler}**：手指会移动格子，而不是画音符。再点一次就可以继续画。",
  "**{N:Vider}**会擦掉这个音乐块里所有的音符。",
 ]),
 ('att', "如果一个音乐块在曲子里放了好几次，修改它的音符时，**所有地方**都会跟着变。这时 YopNext 会让你选**{N:Seulement celui-ci}**。"),

 ('h2', "7. 生成声音，并在游戏里听到它", 'son'),
 ('ol', [
  "点按 **{N:Créer le son}**：会打开一个窗口，显示音乐的名称、时长和大小。",
  "想改的话就修改**名称**，然后点按 **{N:Valider}**。然后 YopNext 写入文件：只需几秒。",
  "点按**{N:Musique de cette scène}**：打开着的场景就会播放这段音乐。",
 ]),
 ('img', 'musique_10.jpg', "{N:Créer le son} 窗口：名称，然后 {N:Valider} 或 {N:Annuler}"),
 ('img', 'musique_7.jpg', "音乐做好了：它存放在 {N:Assets} 的{N:Musiques}文件夹里"),
 ('p', "用节点的话，就是**{N:Jouer une musique}**：比如**{N:Au démarrage}** → **{N:Jouer une musique}**。"),
 ('tip', "导出的游戏只带着声音：它既不需要乐器，也不需要这个工具。"),

 ('h2', "8. 新建一首曲子，或者重新打开一首", 'nouvelle'),
 ('img', 'musique_8.jpg', "点按{N:Nouvelle (musique)|Nouvelle}之后，一首全新的曲子"),
 ('ul', [
  "**{N:Nouvelle (musique)|Nouvelle}**会从一首空的曲子重新开始。用↶可以把之前那首找回来。",
  "**{N:Ouvrir...}**会显示你项目里的曲子，还有十首**现成的**曲子，可以先听一听，再拿来改。",
 ]),
 ('p', "用 Yop2D 或 Yop2D Next 做的曲子（`.musique.json` 文件）也可以用**{N:Ouvrir...}**打开。"),
]
