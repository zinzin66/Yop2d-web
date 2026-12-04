# questions-scenes.py 的简体中文翻译（结构与 T["en"] 相同；{N:...} 保持原样）。
T = {
 "titre_page": "关于场景、HUD 和游戏菜单的问题 | Yop2D Next",
 "description": "HUD、“重玩”和“退出”按钮、返回键、关卡菜单、列表、标签页、星星、仪表、慢动作、振动：Yop2D Next 的回答，一步一步讲清楚。",
 "h1": "关于场景、HUD 和游戏菜单的问题",
 "carte": ["场景、HUD 和菜单", "HUD、重玩、退出、列表、标签页、星星……"],
 "blocs": [
  ["p", "你的游戏的各个画面（菜单、关卡、结尾）和界面元素：HUD、“重玩”和“退出”按钮、列表、标签页、星星、仪表……**粗体**的名字就是你在 Yop2D Next 里看到的名字。"],
  ["tip", "有看不懂的词？请看 [Yop2D 词汇表](guide:glossaire)。"],

  ["h2", "HUD 是什么？", "c-est-quoi-hud"],
  ["bloc", [["ul", [
   "**HUD** 是一个**盖在游戏上面的场景**，就像一块玻璃窗：分数、生命、暂停按钮、摇杆……它有自己的 **{N:Blueprint}**。",
   "它不会跟着摄像机移动，换场景时它还开着，游戏暂停时它也照样能用。它在 3D 场景上面也能用。",
   "怎样做一个：**{N:Nouvelle scène}** → **{N:Scène 2D}**，把它叫做 **HUD**。在游戏场景的 Blueprint 里：**{N:Au démarrage}** → **{N:Ouvrir un HUD}**（场景 **HUD**）。**{N:Fermer le HUD}** 会关掉它。",
   "一次只能有一个 HUD：打开另一个，第一个就会关掉。完整的例子：[暂停菜单](guide:faire-pause)。"]]]],

  ["h2", "怎样做一个“重玩”按钮？", "bouton-rejouer"],
  ["bloc", [["ul", [
   "加一个按钮（**{N:Ajouter}** → **{N:Interactifs}** → **{N:Bouton avec texte}**），叫做 **replay**。Blueprint：**{N:Au clic sur un objet}**（对象 **replay**）→ **{N:Modifier une variable}**（变量 **score**，值 **0**）→ **{N:Recommencer la scène}**。",
   "**{N:Recommencer la scène}** 会把对象放回原处，但**不会**重置**游戏的变量**（分数、生命……）：要像上面那样，先自己把它们重置。",
   "在暂停菜单里，不用先放 **{N:Reprendre le jeu}**：**{N:Recommencer la scène}** 和 **{N:Changer de scène}** 会自己取消暂停，并把游戏速度恢复正常。",
   "想从第一关重新玩：用 **{N:Changer de scène}**（场景 **Level1**），不用 **{N:Recommencer la scène}**。"]]]],

  ["h2", "怎样做一个“退出”按钮？", "bouton-quitter"],
  ["bloc", [["ul", [
   "**{N:Au clic sur un objet}**（对象 **quit**）→ **{N:Quitter le jeu}**。做好的游戏（APK、Google Play）就会关掉。",
   "用 **{N:Jouer}** 试玩时，它只会停止游戏，就像 **■** 按钮一样：Yop2D 还开着。",
   "在**网页游戏**里，网页不能自己关掉：游戏会从头开始。所以网页游戏不需要“退出”按钮。"]]]],

  ["h2", "怎样对手机的返回键做出反应？", "bouton-retour-telephone"],
  ["bloc", [["ul", [
   "如果你什么都不做：返回键会**停止游戏**（做好的游戏会关掉）。",
   "想自己决定会发生什么：在场景或 HUD 的 Blueprint 里用 **{N:Bouton retour pressé}** 事件。例如：**{N:Bouton retour pressé}** → **{N:Mettre le jeu en pause}**，然后显示你的暂停菜单（[暂停菜单](guide:faire-pause)）。",
   "只要有了这个事件，返回键就**不会再关掉**游戏：在你的菜单里加一个 **{N:Quitter le jeu}** 按钮。",
   "如果打开着故事窗口（历史记录、存档……），会先关掉它。在网页游戏里，键盘上的 **Esc** 键也是一样的作用。"]]]],

  ["h2", "怎样做一个关卡菜单（关卡要解锁）？", "menu-niveaux"],
  ["bloc", [["ol", [
   "每一关一个场景：**Level1**、**Level2**、**Level3**。创建一个游戏变量 **level_max**，开始时是 **1**（[创建变量](guide:faire-variable)）。",
   "在菜单场景里：**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Liste qui défile}**，叫做 **menu**。**{N:Réglages et style…}** → **{N:Les choix (un par ligne)}**：Level1、Level2、Level3（场景的准确名字）。",
   "菜单的 Blueprint：**{N:Au démarrage}** → **{N:Charger les variables depuis un fichier}**。",
   "**{N:Quand un élément d'interface change}**（对象 **menu**）→ **{N:Si une variable…}**（变量 **level_max**，比较 **大于**，值 `=menu.progression`）→ 是：**{N:Aller à la scène (par son nom)}**（场景名 `=menu.texte`）。否：**{N:Afficher une fenêtre d'alerte}**（“还没解锁哦！”）。",
   "第 1 关结束时：**{N:Si une variable…}**（**level_max** 小于 **2**）→ 是：**{N:Modifier une variable}**（**level_max**，**2**）→ **{N:Sauvegarder les variables dans un fichier}**。第 2 关结束时一样，用 **3**。"]]]],
  ["tip", "`=menu.progression` 是被点的那一行的编号（第一行是 0），`=menu.texte` 是它的文字。另请看 [关掉游戏后还保留分数](guide:faire-sauvegarde)。"],

  ["h2", "怎样做关卡结束时的星星（★★★）？", "etoiles-fin-niveau"],
  ["bloc", [["ol", [
   "在结束场景里：**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Étoiles}**，叫做 **stars**。",
   "**{N:Réglages et style…}**：**{N:Nombre d'étoiles}** **3**，**{N:Étoiles allumées au départ}** **0**，再把 **{N:Le joueur peut toucher les étoiles (pour noter)}** 的勾去掉。",
   "Blueprint：**{N:Au démarrage}** → **{N:Définir la progression}**（对象 **stars**，新进度 `=score / 10`）。",
   "这里 10 分 = 1 颗星，30 分 = 3 颗星（不会超过星星的数量）。按你的游戏改掉 10。"]]]],

  ["h2", "怎样做一个下拉列表（难度、语言）？", "liste-deroulante"],
  ["bloc", [["ul", [
   "**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Liste de choix}**。游戏中，玩家点它：列表会大大地打开，玩家选一个。",
   "**{N:Réglages et style…}** → **{N:Les choix (un par ligne)}**：简单、普通、困难。**{N:Choix au départ (0 = le 1er, -1 = aucun)}**：开始时显示的那一个。",
   "最简单的办法：**{N:Variable qui reçoit la valeur (facultatif)}** → **{N:Nouvelle variable…}**（例如 **mode**）。它会收到选中的文字。想做出反应：用 **{N:Selon la valeur}**（要检查的值 `=mode`，情况 1 **简单**，情况 2 **普通**，情况 3 **困难**）。",
   "游戏的语言：选项写 **fr**、**en**、**es**……，变量用 **langue**：用好几种语言写的句子会跟着这个选择变（[用好几种语言写文字](guide:faire-langues)）。",
   "想在游戏中改变列表：用 **{N:Changer les choix d'une liste}**（选项用逗号隔开）。"]]]],

  ["h2", "怎样做标签页（选项 / 声音 / 操作）？", "onglets"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Onglets}**。**{N:Réglages et style…}** → **{N:Les choix (un par ligne)}**：选项、声音、操作。",
   "每个标签页放一个 **{N:Panneau}**（在同一个分类里），叫做 **p_options**、**p_sound**、**p_controls**。",
   "把你的按钮和文字放进它们的面板：在左边面板的对象列表里，长按对象，再把它拖到面板上（它就变成面板的子对象）。",
   "在标签页的 **{N:Réglages et style…}** → **{N:Le panneau de chaque onglet (un nom d'objet par ligne, dans le même ordre)}**：p_options、p_sound、p_controls。",
   "游戏中，点一个标签页就会显示它的面板，并隐藏其他面板。不用加任何节点。"]]]],

  ["h2", "怎样做复选框或单选？", "case-a-cocher-choix-unique"],
  ["bloc", [["ul", [
   "**{N:Case à cocher}**：是 / 否（例如“音乐”）。**{N:Choix unique}**：好几个选项，只有一个亮着（简单 / 普通 / 困难）。它们都在 **{N:Ajouter}** → **{N:Éléments d'interface}** 里。",
   "在 **{N:Réglages et style…}** 里：**{N:Variable qui reçoit la valeur (facultatif)}**。复选框会把 **1**（勾上）或 **0** 放进变量；单选会放进所选选项的文字（写在 **{N:Les choix (un par ligne)}** 里）。",
   "想做出反应：用 **{N:Si une variable…}**（复选框：等于 **1**）、**{N:Selon la valeur}**（单选），或者 **{N:Quand un élément d'interface change}** 事件。",
   "玩家点这个元素时，变量才会变：给变量一个和元素一样的起始值。开关也是一样：[ON / OFF 开关](guide:faire-interrupteur)。"]]]],

  ["h2", "怎样做一个圆形仪表（冷却时间）？", "jauge-ronde"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Jauge ronde}**，叫做 **cooldown**。**{N:Réglages et style…}**：**{N:Valeur mini}** **0**，**{N:Valeur maxi}** **100**。",
   "Blueprint：**{N:À chaque image}** → **{N:Ajouter à une variable}**（变量 **charge**，要加的值 **1**）→ **{N:Définir la progression}**（对象 **cooldown**，新进度 `=charge`）。",
   "射击时：**{N:Au clic sur un objet}**（你的按钮）→ **{N:Si une variable…}**（**charge** 至少是 **100**）→ 是：射击，然后 **{N:Modifier une variable}**（**charge**，**0**）。",
   "仪表永远不会超过它的最大值。想冷却得快一点，就加 **2**，不加 **1**。"]]]],

  ["h2", "怎样让按钮变灰（暂时不能用）？", "griser-bouton"],
  ["bloc", [["ul", [
   "用 **{N:Activer / désactiver un élément}** 节点：对象 **buy**，元素变成 **{N:Désactiver (grisé)}**。**{N:Activer}** 让它重新能用，**{N:L'inverse de maintenant}** 来回切换。",
   "例如：**{N:Quand une variable change}**（**coins**）→ **{N:Si une variable…}**（**coins** 小于 **10**）→ 是：变灰；否：能用。",
   "一开始就是灰的：**{N:Réglages et style…}** → **{N:Désactivé (grisé, ne réagit pas)}**。**{N:Bouton avec texte}** 还可以有一张 **{N:Image quand il est désactivé}**。",
   "变灰以后，它完全不会反应：没有声音，没有振动，**{N:Au clic sur un objet}**（和其他触摸事件一样）也不会开始。"]]]],

  ["h2", "怎样显示一个消息窗口（提示）？想要“是 / 否”呢？", "fenetre-alerte"],
  ["bloc", [["ul", [
   "用 **{N:Afficher une fenêtre d'alerte}** 节点：一个标题、一段消息和**只有一个按钮**（开始时是 OK，你可以改它的文字）。",
   "窗口显示的时候，游戏会暂停（这是节点的一个设置）。玩家点了按钮，链里后面的节点才会开始。",
   "想要**是 / 否**：用 **{N:Poser un choix}**（两个回答，每个回答一条路），请看 [问一个有 2 个回答的问题](guide:faire-question)。或者在 HUD 里用两个 **{N:Bouton avec texte}** 做你自己的窗口，就像 [暂停菜单](guide:faire-pause) 那样。"]]]],

  ["h2", "怎样让手机振动？", "vibrer"],
  ["bloc", [["ul", [
   "用 **{N:Vibration}** 节点：时长用毫秒（**100** = 轻轻震一下，**1000** = 1 秒）。例如：**{N:Quand un objet touche un tag}**（**hero**，**enemy**）→ **{N:Vibration}**（**200**）。",
   "界面元素：**{N:Réglages et style…}** → **{N:Vibration quand on le touche}**。",
   "在 **{N:Menu}** → **{N:Créer le jeu}** 里，**{N:Autoriser les vibrations du jeu}** 这个框要一直勾着（一开始就是勾着的）。没有振动器的手机什么都不会做。"]]]],

  ["h2", "怎样让时间变慢（慢动作）？", "ralenti"],
  ["bloc", [["ul", [
   "用 **{N:Vitesse du jeu (ralenti)}** 节点：**0.5** = 慢一半，**1** = 正常，**2** = 快一倍。",
   "例如：**{N:Vitesse du jeu (ralenti)}**（**0.3**）→ **{N:Attendre}**（**1**）→ **{N:Vitesse du jeu (ralenti)}**（**1**）。",
   "之后把它设回 **1**：速度会一直保持，直到你改它。**{N:Changer de scène}** 和 **{N:Recommencer la scène}** 也会把它设回 **1**。",
   "想要很短的一下停顿（一击、爆炸）：用 **{N:Arrêt sur image (impact)}**，例如 **0.06** 秒。游戏会自己恢复速度。"]]]],

  ["h2", "怎样改变游戏的启动画面？", "ecran-demarrage"],
  ["bloc", [["ul", [
   "**{N:Ajouter}** → **{N:Outils}** → **{N:Écran de démarrage du jeu}**。或者 **{N:Menu}** → **{N:Créer le jeu}** → **{N:Écran de démarrage du jeu}** 部分 → **{N:Créer ou modifier…}**。",
   "你可以选择：**{N:Image}**（背景、标志）、**{N:Titre et texte}**、**{N:Entrée, sortie et filtre}**、**{N:Son et durée}**（音乐）、**{N:Fait avec Yop2D Next (au choix)}**。一切都会自动保存。",
   "它会在**做好的游戏**（APK、Google Play、网页游戏）启动时、第一个场景之前显示，但用 **{N:Jouer}** 试玩时不会显示：想看它，点 **▶ {N:Voir}** 按钮。**{N:Ne pas en avoir}** 会去掉它。",
   "它不是带“开始”按钮的标题画面：那个请看 [标题画面](guide:faire-ecran-titre)。"]]]],

  ["tip", "从一个画面去另一个画面：[换场景](guide:faire-changer-scene)、[两个场景之间的过渡](guide:faire-transition)、[进入下一关](guide:faire-niveau-suivant)、[设置画面](guide:faire-reglages)、[滑块和它的值](guide:faire-curseur)。"]
 ]
}
