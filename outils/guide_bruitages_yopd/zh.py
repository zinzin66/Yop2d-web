TITRE = "给你的游戏做音效"
MENU = "音效"
SOUS_TITRE = "指南 · 附截图"
DESCRIPTION = "在 YopNext 中，音效工具可以制作游戏里的各种声音：激光、跳跃、金币、爆炸……点按一个声音，听一听，改一改，再放进你的游戏。有 29 个现成的声音和 435 个真实录音。"
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ 适用于 YopNext 测试版 284 及以后。"
PIED = "YopNext · 音效工具"
BLOCS = [
 ('h2', "三步做出一个声音", 'rapide'),
 ('ol', [
  "点按**{N:Outils}**，然后点按**{N:Bruitages...}**。",
  "在左边的列表里点按一个声音，例如**{N:Laser}**：马上就能听到。",
  "喜欢吗？点按**{N:Créer le son}**，再点按**{N:Valider}**。它就在你的项目里了。",
 ]),
 ('img', 'menus/{langue}/outils.png', "{N:Outils}菜单：{N:Bruitages...}在{N:Effets et sons}这一组里"),

 ('h2', "选择一个声音", 'choisir'),
 ('img', 'bruitages/{langue}/1.png', "左边是声音列表。右边是声音的图形和它的设置"),
 ('ul', [
  "点按一个组的名字，可以打开或收起它：**{N:Tirs et coups}**、**{N:Personnage}**、**{N:Gagner et perdre}**、**{N:Boutons et menus}**、**{N:Décor (bruitage)|Décor}**。",
  "**{N:Au hasard}**会编出一个声音。再点一次同一个按钮，就会换一个。",
  "**{N:Varier un peu}**保留你的声音，只做一点点改变。",
  "**{N:▶ Écouter}**会再播放一次。也可以点按声音的图形。",
  "**↶** 和 **↷** 用来退回上一步或重做：放心试，什么都不会丢。",
 ]),
 ('tip', "手机竖着拿时，列表和设置不会同时显示：用**{N:Choisir}**和**{N:Régler}**来切换。"),

 ('h2', "改变声音", 'regler'),
 ('p', "拖动一个滑块，然后松手：就能听到结果。"),
 ('ul', [
  "**{N:Quel son ?}**：声音是用什么做的。例如**{N:Console (son)|Console}**像老式电子游戏，**{N:Souffle}**适合风声或爆炸，**{N:Métal (son)|Métal}**适合钟声。",
  "**{N:Hauteur (bruitage)|Hauteur}**：低沉或尖细。",
  "**{N:Glissement (bruitage)|Glissement}**：声音往上走（跳跃）或往下走（激光）。",
  "**{N:Durée (bruitage)|Durée}**：短或长。",
  "**{N:Souffle mélangé}**：加入沙沙的杂音，让声音更粗糙。",
  "**{N:Vibrato (la note tremble)}**：音会颤抖。",
 ]),

 ('h2', "声音是在哪里听到的？", 'lieu'),
 ('p', "在滑块下面，**{N:Où l'entend-on ?}**只要点一下，就能把声音放到某个地方：**{N:Petite pièce}**、**{N:Grotte}**、**{N:Au loin}**、**{N:Radio}**、**{N:Sous l'eau}**、**{N:Derrière un mur}**、**{N:Console rétro}**或**{N:Robot}**。**{N:Sans effet}**会全部去掉。"),

 ('h2', "真实录制的声音", 'vrais'),
 ('p', "在列表的最下面，点按**{N:Télécharger}**：你会得到 435 个真实的声音（撞击、脚步、人声……）。只需要联网一次。"),
 ('img', 'bruitages/{langue}/3.png', "{N:Vrais sons enregistrés}，以及{N:Où l'entend-on ?}的按钮"),
 ('ul', [
  "**{N:Hauteur (demi-tons)}**：更低或更高。",
  "**{N:Vitesse (bruitage)|Vitesse}**：更慢或更快。",
  "**{N:Couper le début}**和**{N:Couper la fin}**：只留下好的那一段。",
 ]),
 ('tip', "**{N:Chercher}**框可以按名字找声音。真实录音的名字是英文的：试试 `wood`（木头）、`metal`（金属）或 `glass`（玻璃）。"),

 ('h2', "全部设置", 'tout'),
 ('p', "不用它们也能做出好声音。想更进一步，就点按**{N:Tous les réglages}**，再点按一个部分的名字来打开它。"),
 ('img', 'bruitages/{langue}/2.png', "{N:Tous les réglages}：“{N:réglé}”这几个字标出你改过的部分"),
 ('ul', [
  "**{N:Le son de départ}**：例如**{N:Saut de note (demi-tons)}**，就是金币那一声更高的“叮”。",
  "**{N:Le volume au fil du son}**：声音突然出现或慢慢出现，很快消失或慢慢消失。",
  "**{N:Un 2e son mélangé}**：两个声音同时响，听起来更丰富。",
  "**{N:Filtre (son)|Filtre}**：更闷、更细，或者像电话里的声音。",
  "**{N:Effets (son)|Effets}**：房间感、回声、失真、复古声音。",
  "**{N:Répéter (son)|Répéter}**：声音播放好几次，就像脚步声。",
  "**{N:Pour finir}**：音量，还有**{N:Jouer à l'envers}**。",
 ]),

 ('h2', "在游戏里听到它", 'jeu'),
 ('p', "你的声音在 **{N:Assets}** 的**{N:Sons}**文件夹里。要播放它，请使用**{N:Jouer un son}**节点，在它的列表里选择你的声音。"),
 ('img', 'bases/{langue}/jouer_son.png', "每点一次按钮，就会播放这个声音"),
 ('p', "刚开始用节点？请看[播放声音](guide:bases#jouer-son)。"),

 ('h2', "修改已经做好的声音", 'modifier'),
 ('ol', [
  "点按**{N:Outils}**，再点按 **{N:Assets...}**，然后打开**{N:Sons}**文件夹。",
  "选择你的声音，再点按**{N:Modifier}**。它的所有设置都回来了。",
  "改好后，点按**{N:Créer le son}**和**{N:Valider}**。",
 ]),
 ('p', "名字相同：新声音会在整个游戏里替换旧声音。名字不同：两个都保留。"),
 ('tip', "你的声音也在这个工具里，在**{N:Mes bruitages}**这一组。"),

 ('h2', "如果不行", 'souci'),
 ('ul', [
  "**点按{N:Modifier}，但我的声音不能改**：它不是用这个工具做的。只有在这里做的声音才能修改。",
  "**工具说缺少音效模块**：你的声音是用真实录音做的。在列表里点按**{N:Télécharger}**。在游戏里，没有这个模块声音也能正常播放。",
  "**我想要更长的声音**：一个音效最长 12 秒。要做音乐，请看[音乐](guide:musique)。",
 ]),
]
