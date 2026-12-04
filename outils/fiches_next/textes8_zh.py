# textes8.py 的简体中文翻译（结构与 T8["en"] 相同；{N:...} 保持原样）。
T8 = {
 "ou-trouver": {
  "titre_page": "在哪里找到……？Yop2D Next 的按钮和菜单 | Yop2D Next",
  "description": "“运行”按钮、Blueprint、语言、工具、游戏设置、保存节点在哪里……Yop2D Next 的按钮和菜单，一个一个讲清楚。",
  "h1": "在哪里找到……？Yop2D 的按钮",
  "carte": ["在哪里找到……？", "“运行”按钮、语言、工具、设置……"],
  "blocs": [
   ["p", "在找某个按钮或菜单？这里告诉你 Yop2D Next 里每样东西在哪儿。**粗体**的名字就是你在屏幕上看到的名字。"],
   ["tip", "有看不懂的词？请看 [Yop2D 词汇表](guide:glossaire)。"],
   ["h2", "运行我的游戏的按钮在哪里？"],
   ["bloc", [["ul", [
    "在场景编辑器的最上面，工具栏的最后：**{N:Jouer}**，旁边是 **{N:Blueprint}** 和 **{N:Menu}**。**{N:Blueprint}** 里也有自己的 **{N:Jouer}** 按钮。",
    "要停止游戏：点屏幕右上角的圆形 **■** 按钮。",
    "**{N:Jouer}** 会运行编辑器里**正在打开**的场景，让你试一试。做好的游戏（APK、网页游戏）则从 **{N:Scène de départ du jeu}** 开始。"]]]],
   ["h2", "在哪里更改 Yop2D 的语言？"],
   ["bloc", [["ul", [
    "在主页的最上面：**地球**形状的按钮 🌐。Yop2D 有 12 种语言。",
    "第一次打开时，Yop2D 会建议使用你手机的语言。",
    "**你的游戏**给玩家用的语言是另一回事：见 [用多种语言写文字](guide:faire-langues)。"]]]],
   ["h2", "Blueprint（节点）在哪里？"],
   ["bloc", [["ul", [
    "场景编辑器最上面的 **{N:Blueprint}** 按钮。每个场景都有自己的 Blueprint。",
    "在 Blueprint 里，点**左上角的箭头**打开节点列表。点列表里的一个节点：它会放到画面中间。",
    "要回到场景：点 **{N:Scène}** 按钮。"]]]],
   ["h2", "怎样往场景里添加对象？"],
   ["bloc", [["ul", [
    "编辑器最上面的 **{N:Ajouter}** 按钮（**+** 图标）。",
    "选一个类别：**{N:Formes de base}**、**{N:Textes}**、**{N:Interactifs}**、**{N:Interface (HUD)}**、**{N:Éléments d'interface}**、**{N:Effets}**、**{N:Décors}**、**{N:Prefabs}**、**{N:Fichiers}**、**{N:Outils}**。在 3D 场景里，还有 **{N:Formes 3D}**、**{N:Modèles 3D}** 和 **{N:Lumières}**（地形、水、汽车、灯……）。",
    "你也可以在搜索框里写一个词（按钮、摇杆、文字……）。点对象，然后点 **{N:Ajouter}**。",
    "最近添加的对象在 **{N:Récents}** 里。点 ☆ 可以把对象放进 **{N:Favoris}**。"]]]],
   ["h2", "工具（音乐、音效、表格、动画……）在哪里？"],
   ["bloc", [["ul", [
    "**{N:Ajouter}** 按钮 → **{N:Outils}** 类别：**{N:Animations}**、**{N:Créer une musique}**、**{N:Créer un bruitage}**、**{N:Tableaux de données}**、**{N:Retoucher une image}**、**{N:Découper une planche}**、**{N:Créer un mouvement}**、**{N:Créer un parcours}**、**{N:Créer un corps}**、**{N:Textes et dialogues}**、**{N:Journal}**……",
    "要导入你自己的图片和声音：**{N:Fichiers}** 类别（**{N:Importer des images}**、**{N:Sons et musiques}**、**{N:Bibliothèque Yop2D Next}**）。"]]]],
   ["h2", "游戏设置、“制作游戏”和“分享”在哪里？"],
   ["bloc", [["ul", [
    "编辑器最上面的 **{N:Menu}** 按钮：**{N:Réglages du jeu}**（竖屏或横屏、图标、画面质量……）、**{N:Vérifier mon jeu}**、**{N:Journal}**、**{N:Demander à une IA}**、**{N:Créer le jeu}**（APK、Google Play、网页游戏）、**{N:Partager le projet (.zip)}**、**{N:Mes projets}**。"]]]],
   ["h2", "在哪里设置角色的速度和跳跃？"],
   ["bloc", [["ul", [
    "**2D 中**：点角色，然后点检查器里的 **{N:⚙ Comportement de l'objet}** 按钮：**{N:Vitesse}** 和 **{N:Hauteur de saut}** 两行。",
    "**3D 中**：点角色。在检查器的 **{N:Comportement}** 部分：**{N:Vitesse (mètres par seconde)}** 和 **{N:Hauteur de saut}**。",
    "游戏进行中：用 **{N:Changer le comportement}** 节点。也可以看 [改变跳跃高度](guide:faire-hauteur-saut)。"]]]],
   ["h2", "保存游戏进度的节点在哪里？"],
   ["bloc", [["ul", [
    "在 **{N:Blueprint}** 的节点列表里，**{N:Variables & Inventaire}** 类别：**{N:Sauvegarder les variables dans un fichier}**、**{N:Charger les variables depuis un fichier}**、**{N:Si une sauvegarde existe}**、**{N:Supprimer une sauvegarde}**。",
    "或者在 **{N:Rechercher un nœud…}** 里输入“保存”。",
    "做法：[关掉游戏后保留分数](guide:faire-sauvegarde)。"]]]],
   ["h2", "游戏的变量在哪里？"],
   ["bloc", [["ul", [
    "在编辑器的 **{N:RESSOURCES}** 面板里，**{N:VARIABLES DU JEU}** 部分。点 **{N:Nouvelle variable}** 就能新建一个。",
    "你也可以在设置节点时新建一个（**{N:Ajouter à une variable}**、**{N:Modifier une variable}**……）：**{N:Nouvelle variable…}**。",
    "做法：[创建和使用变量](guide:faire-variable)。"]]]],
   ["h2", "在哪里找到我的项目？"],
   ["bloc", [["ul", [
    "主页 → **{N:Mes projets}**。在编辑器里：**{N:Menu}** → **{N:Mes projets}**。",
    "每次修改后，你的项目都会**自动**保存。你也可以随时点 **{N:Enregistrer}** 按钮保存。"]]]],
   ["h2", "在哪里找到现成的图片、声音和音乐？"],
   ["bloc", [["ul", [
    "主页 → **{N:Bibliothèque}**，或者在编辑器里：**{N:Ajouter}** → **{N:Fichiers}** → **{N:Bibliothèque Yop2D Next}**。你可以在游戏里自由使用它们。"]]]],
   ["h2", "在哪里看节点的说明？"],
   ["bloc", [["ul", [
    "在 **{N:Blueprint}** 里：**{N:Aide}** 按钮 → **{N:Tous les nœuds expliqués}**。",
    "在节点列表里，**{N:Rechercher un nœud…}** 也会搜索说明文字：写下你想做的事（跳、声音、生命……）。"]]]],
   ["h2", "示例、指南和模板在哪里？"],
   ["bloc", [["ul", [
    "主页 → **{N:Exemples de jeux}**：{N:Des jeux complets à ouvrir et à modifier}。",
    "主页 → **{N:Apprendre}**：{N:Guides pas à pas, aide des nœuds, vidéos}。",
    "主页 → **{N:Comment faire ?}**：{N:Sauter, tirer, ramasser, un menu pause : un petit projet par idée}。"]]]],
   ["tip", "还是找不到？也看看 [“怎么做？”小卡片](comment-faire.html) 和 [我的游戏不能用](guide:depannage)。"]]},

 "differences": {
  "titre_page": "……有什么不同？看起来很像的节点 | Yop2D Next",
  "description": "切换场景还是下一个场景？碰撞 A/B 还是对象碰到标签？点击对象还是按住对象？Yop2D Next 里看起来很像的节点，简单比较。",
  "h1": "……有什么不同？",
  "carte": ["……有什么不同？", "看起来很像的节点，比一比。"],
  "blocs": [
   ["p", "有些节点看起来很像。这里说明每个节点是做什么的，让你第一次就选对。"],
   ["h2", "切换场景、按名字去场景，还是下一个场景？"],
   ["bloc", [["ul", [
    "**{N:Changer de scène}**：你从列表里选场景。最简单，适合“开始”或“菜单”按钮。",
    "**{N:Aller à la scène (par son nom)}**：你**写出**场景的名字，或者写一个能得出这个名字的公式（例如保存在变量里的名字）。",
    "**{N:Scène suivante}** 和 **{N:Scène précédente}**：场景列表里紧跟在后面（或前面）的场景。用来连接关卡很方便：把它们按顺序排好。",
    "**{N:Changer de scène avec transition}**：和 **{N:Changer de scène}** 一样，但带一个效果（圆圈、星星、帘子……）。",
    "这些节点会结束这条链：接下来要发生的事，在新场景的 **{N:Au démarrage}** 里设置。"]]]],
   ["h2", "碰撞 A/B、对象碰到标签，还是离开区域？"],
   ["bloc", [["ul", [
    "**{N:Quand un objet en touche un autre}**：两个指定的对象。A 刚开始碰到 B 时触发一次。它也是“进入区域”用的事件。",
    "**{N:Quand un objet touche un tag}**：一个对象碰到**一整类**对象（所有金币、所有敌人）。被碰到的对象会成为 **{N:L'objet impliqué (l'objet touché)}**：下一个节点可以只对它起作用（例如把它销毁）。有一个设置可以只算某一边的接触（上、下、左、右）。",
    "**{N:Sortie de zone}**：正好相反：A **不再**碰到 B 时触发。",
    "最常用的是 **{N:Quand un objet touche un tag}**，用于金币、敌人、尖刺。"]]]],
   ["h2", "点击对象、点击对象结束、按住对象，还是手指按下？"],
   ["bloc", [["ul", [
    "**{N:Au clic sur un objet}**：手指一碰到对象就触发。适合按钮。",
    "**{N:Fin de clic sur un objet}**：手指在对象上方**抬起**时触发。",
    "**{N:Doigt maintenu sur un objet}**：只要手指**一直**按在对象上，每一帧都会重复。适合需要一直按住的按钮（加速、奔跑）。",
    "**{N:Doigt appuyé}** 和 **{N:Fin de clic}**：一样，但在屏幕上**任何地方**都算。",
    "只有手指下面**最前面**的对象才会收到触摸：见 [我的游戏不能用](guide:depannage)。"]]]],
   ["h2", "小提示、提醒窗口、显示对话，还是说一句话？"],
   ["bloc", [["ul", [
    "**{N:Petit message en bas de l'écran}**：在屏幕下方显示几秒钟（“+1 生命”）。不用点任何东西。",
    "**{N:Afficher une fenêtre d'alerte}**：一个有标题、消息和按钮的窗口。游戏可以暂停；玩家点按钮后，后面的节点才会继续。",
    "**{N:Afficher un dialogue}**：把游戏文字里的一句话写进一个文字对象，用的是玩家的语言。",
    "**{N:Dire une phrase}**：用于故事。角色在对话框里说话，一个字一个字地出现，还带着表情；玩家点屏幕继续。"]]]],
   ["tip", "想看每个节点的详细说明：**{N:Blueprint}** 的 **{N:Aide}** 按钮 → **{N:Tous les nœuds expliqués}**。"]]},

 "faire-plusieurs-objets": {
  "titre_page": "怎样一次移动多个对象？ | Yop2D Next",
  "description": "在 Yop2D Next 中：选中多个对象（用手指画框），一起移动、复制、制作副本，或一次全部设置，2D 和 3D 都可以。",
  "h1": "怎样一次移动多个对象？",
  "carte": ["一次移动多个对象", "选中、移动、复制一组对象。"],
  "etapes": [["选择", "点编辑器最上面的 {N:Choisir}。"], ["对象", "用手指画一个框，或者一个一个点对象。"], ["一起动", "拖动其中一个：整组都会跟着动。然后点 {N:Terminé}。"]],
  "blocs": [
   ["p", "一面由 20 块砖做成的墙、一片森林、一个 3D 场景：不用一个一个移动，**把它们全部选中**，一下子就能移动。"],
   ["besoin", ["一个有好几个对象的 2D 或 3D 场景。"]],
   ["h2", "选中对象"],
   ["bloc", [["ol", [
    "点编辑器最上面的 **{N:Choisir}**（在 **{N:Vue}** 旁边）。",
    "用手指画一个**框**：框里的所有对象都会被选中。",
    "点一个对象可以把它**加入**选择；再点一次就**取消**。",
    "底部栏的 **{N:Tout}** 会选中场景里的所有对象。"]]]],
   ["h2", "移动和修改它们"],
   ["bloc", [["ul", [
    "拖动选中的**其中一个**对象：**整组**都会移动。",
    "底部栏：**{N:Copier}**、**{N:Coller}**、**{N:Dupliquer}**、**{N:Supprimer}**。在 3D 中，还有 **{N:Glisser}**、**{N:Hauteur}**、**{N:Tourner}**、**{N:Taille}** 和 **{N:Au sol}**。",
    "在检查器里，**{N:Ensemble}** 部分可以一次设置所有对象：移动它们、旋转它们、改变大小、给它们同一个标签或同一种颜色、隐藏或锁定它们。",
    "完成后：点 **{N:Terminé}**。"]]]],
   ["h2", "节点"],
   ["p", "不需要节点：一切都在编辑器里完成。"],
   ["tip", "想在游戏中对这些对象一起做事，就给它们**同一个标签**（**{N:Tag (famille d'objets)}** 这一行），然后在节点里选这个标签：见 [“作用于什么？”有什么用](guide:faire-sur-quoi)。"]]},

 "faire-variable": {
  "titre_page": "怎样创建和使用变量？ | Yop2D Next",
  "description": "在 Yop2D Next 中，不用写代码：创建一个变量（分数、生命、金钱、名字），用节点改变它，显示在屏幕上，并检查它。",
  "h1": "怎样创建和使用变量？",
  "carte": ["创建和使用变量", "分数、生命、金钱：创建、改变、显示。"],
  "etapes": [["创建", "{N:VARIABLES DU JEU} → {N:Nouvelle variable}。"], ["改变", "{N:Ajouter à une variable} 或 {N:Modifier une variable}。"], ["显示", "{N:Modifier un texte}，写 =score。"], ["检查", "{N:Si une variable…}。"]],
  "blocs": [
   ["p", "**变量**就是一个有名字的盒子，在游戏中保存一个数字或一段文字：分数、生命、金钱、玩家的名字。"],
   ["besoin", ["在 Yop2D Next 里打开一个项目。"]],
   ["h2", "第 1 步：创建变量"],
   ["bloc", [["ol", [
    "在 **{N:RESSOURCES}** 面板的 **{N:VARIABLES DU JEU}** 部分，点 **{N:Nouvelle variable}**。",
    "**{N:Nom (sans espace)}**：例如 **score**。名字以字母开头，不能有空格或符号。",
    "**{N:Type}**：**{N:Nombre entier}**（分数、生命）、**{N:Nombre à virgule}**（速度、时间）、**{N:Texte}**（一个名字）、**{N:Oui / Non}**（门开着还是关着）、**{N:Liste d'inventaire}**（捡到的物品）。",
    "**{N:Valeur de départ}**：例如分数是 **0**，生命是 **3**。然后点 **{N:Valider}**。"]]]],
   ["tip", "你也可以在设置节点时创建变量：变量列表最下面的 **{N:Nouvelle variable…}**。"],
   ["h2", "第 2 步：改变它"],
   ["bloc", [["ul", [
    "**{N:Ajouter à une variable}**：加上一个数（分数加 1），或减去一个数（生命减 1，写 −1）。",
    "**{N:Modifier une variable}**：设成一个确定的值（每关开始时生命 = 3）。"]]]],
   ["h2", "第 3 步：显示它"],
   ["p", "放一个文字对象，然后用 **{N:Modifier un texte}**，写 `=score`。**=** 号一定要写：没有它，文字会显示“score”这个词。"],
   ["h2", "第 4 步：检查它"],
   ["bloc", [["ul", [
    "**{N:Si une variable…}**：例如，如果 **vies**（生命）小于或等于 0 → 输了。",
    "**{N:Quand une variable change}**：变量一改变就触发的事件。"]]]],
   ["h2", "节点"],
   ["p", "例子：主角捡到一枚金币，分数加 1 并显示出来。"],
   ["chaine", [["ev", "{N:Quand un objet touche un tag}", "主角 · piece"], ["→"], ["n", "{N:Ajouter à une variable}", "score · 1"], ["→"], ["n", "{N:Modifier un texte}", "分数文字 · =score"]]],
   ["h2", "试一试"],
   ["p", "点 **{N:Jouer}**，去捡金币：数字会往上涨。"],
   ["tip", "“{N:Recommencer la scène}”**不会**把变量恢复成初始值：在它前面加一个“{N:Modifier une variable}”（见 [我的游戏不能用](guide:depannage)）。"]]},

 "faire-sur-quoi": {
  "titre_page": "节点设置里的“作用于什么？”有什么用？ | Yop2D Next",
  "description": "在 Yop2D Next 中：选择节点作用的对象。按名字选一个对象、相关对象（被碰到的对象）、事件的对象，或某个标签的所有对象。",
  "h1": "节点设置里的“作用于什么？”有什么用？",
  "carte": ["“作用于什么？”有什么用", "选择目标：它的名字、被碰到的对象、一个标签。"],
  "etapes": [["打开", "在 Blueprint 里点节点的框。"], ["作用于什么？", "{N:Objet} 这一行：选择目标对象。"], ["设置", "设置节点要做的事。"]],
  "blocs": [
   ["p", "在 **{N:Blueprint}** 里点一个节点的框，会打开一个分成两部分的窗口：**{N:①  Sur quoi ?}**（节点作用的对象）和 **{N:②  Réglages}**（节点做什么：速度、时长、文字……）。如果节点不作用于任何对象（例如 **{N:Attendre}**），就只有设置部分。"],
   ["h2", "“对象”这一行的选项"],
   ["bloc", [["ul", [
    "**按名字选一个对象**：节点只对这个对象起作用。",
    "**{N:L'objet impliqué (l'objet touché)}**：事件刚刚碰到的对象，或者玩家刚刚用手指点到的对象。例如：主角捡到的金币、被子弹打中的敌人。",
    "**{N:L'objet de l'événement}**：在事件里选的那个对象。在 **{N:Quand un objet touche un tag}** 里，就是去碰别人的那个（通常是主角）。",
    "**{N:L'objet sélectionné (unité choisie)}**：在回合制游戏里，玩家选中的那个单位。",
    "**{N:Tags (tous les objets de ce tag)}**：“# ennemi” = 节点对带有这个标签的**所有**对象起作用。",
    "**其他场景**里的对象（例如 HUD）排在更下面，按场景分开。"]]]],
   ["p", "在**事件**里，列表只有名字和标签：因为相关对象还不存在。"],
   ["h2", "节点"],
   ["p", "例子：一个节点就能管**所有**金币。因为用了相关对象，只有被碰到的那枚金币会消失。"],
   ["chaine", [["ev", "{N:Quand un objet touche un tag}", "主角 · piece"], ["→"], ["n", "{N:Détruire un objet}", "{N:L'objet impliqué (l'objet touché)}"], ["→"], ["n", "{N:Ajouter à une variable}", "score · 1"]]],
   ["p", "有些节点还有第二行 **{N:Objet B}**：例如要复制的模板，或要瞄准的目标。"],
   ["h2", "试一试"],
   ["p", "放几枚带 **piece** 标签的金币，点 **{N:Jouer}**，去捡它们：每枚金币会一个接一个消失。"],
   ["tip", "标签在每个地方都必须写得一模一样（大小写、重音、空格）：见 [我的游戏不能用](guide:depannage)。"]]},

 "faire-choisir-comportement": {
  "titre_page": "我的对象该选哪种行为？ | Yop2D Next",
  "description": "在 Yop2D Next 中：装饰、地面 / 墙、会掉落和反弹、平台角色、巡逻、俯视角色……对象的行为一个一个讲清楚，2D 和 3D 都有。",
  "h1": "我的对象该选哪种行为？",
  "carte": ["该选哪种行为？", "装饰、地面、主角、敌人、电梯：选对的那个。"],
  "etapes": [["打开", "点对象，然后点 {N:⚙ Comportement de l'objet}。"], ["选择", "在 {N:① COMMENT IL BOUGE ? (un seul choix)} 里只选一个。"], ["设置", "在 {N:② SES RÉGLAGES} 里设置速度、跳跃、操作方式。"]],
  "blocs": [
   ["p", "**行为**决定一个对象自己怎么动：一面不动的墙、一个会走会跳的主角、一个来回走的敌人……这些都不需要节点。"],
   ["besoin", ["一个有对象的 2D 场景（3D 在下面讲）。"]],
   ["h2", "打开窗口"],
   ["p", "点对象，然后点检查器里的 **{N:⚙ Comportement de l'objet}** 按钮。**{N:① COMMENT IL BOUGE ? (un seul choix)}** 部分："],
   ["bloc", [["ul", [
    "**{N:Décor}**：{N:Ne bouge pas, ne gêne personne}。一朵云、背景里的一棵树。",
    "**{N:Sol / mur}**：{N:Ne bouge pas, on marche dessus, on s'y cogne}。地面、平台、墙。",
    "**{N:Tombe et rebondit}**：{N:Caisse, ballon, rocher…}",
    "**{N:Personnage de plateforme}**：{N:Marche, saute, grimpe aux échelles (vu de côté)}。平台游戏里的主角。",
    "**{N:Patrouille (va-et-vient)}**：{N:Marche tout seul d'un côté puis de l'autre : idéal pour un ennemi}",
    "**{N:Personnage vu de dessus}**：{N:Va dans toutes les directions (aussi en vue iso)}。从上面往下看的游戏里的主角。",
    "**{N:Glissé avec le doigt}**：{N:Le joueur le déplace en le touchant}",
    "**{N:Ascenseur (va et vient)}**：{N:Une plateforme qui bouge toute seule et emporte ce qui est posé dessus}",
    "**{N:Physique réaliste}**：{N:Chute, rebonds, poids, empilements : comme dans la vraie vie}"]]]],
   ["h2", "设置和更多选项"],
   ["bloc", [["ul", [
    "**{N:② SES RÉGLAGES}**：根据你的选择，有 **{N:Commandes}**（摇杆或按钮）、**{N:Vitesse}**、**{N:Hauteur de saut}**……",
    "**{N:③ IL EST AUSSI… (plusieurs choix)}**：**{N:Une échelle}**；如果是地面，还有 **{N:Traversable par dessous}** 和 **{N:Emporte ce qui est posé dessus}**。",
    "**{N:④ ZONE DE CONTACT}**：对象会撞到东西的那一部分（如果你的主角被卡住，这里很有用）。"]]]],
   ["h2", "在 3D 中"],
   ["p", "点对象。在检查器的 **{N:Comportement}** 部分，**{N:Comment il bouge}** 这一行：**{N:Décor (solide)}**、**{N:Traversable (pièce à ramasser, zone…)}**、**{N:Personnage à la 3e personne}**、**{N:Ennemi qui patrouille (va-et-vient)}**、**{N:Ennemi qui poursuit le héros}**、**{N:Véhicule (voiture, kart… conduit au joystick)}**、**{N:Objet physique (tombe, roule, rebondit)}**、**{N:Plateforme qui bouge (va-et-vient, ascenseur)}**。"],
   ["h2", "节点"],
   ["p", "想在**游戏进行中**改变行为（速度、跳跃等）：用 **{N:Changer le comportement}** 节点。"],
   ["tip", "{N:Les nœuds sont prioritaires : si un nœud déplace l'objet (Déplacer, Pousser, Glisser vers, Impulsion, Modifier x / y), il fait ce que le nœud dit, même si le comportement ou l'ascenseur dit autre chose.}"]]},

 "_dep": [
  ["点我的对象时没有反应", [
   "只有手指下面**最前面**的对象才会收到触摸。如果有文字、图片、区域或面板盖在上面，它会抢走触摸：把你的对象放到前面（**{N:Mettre devant}**），或者把另一个移开。",
   "**HUD** 里的对象总是比场景里的对象优先。",
   "隐藏的对象（取消勾选 **{N:Visible en jeu}**，或被 **{N:Visibilité}** 隐藏）收不到触摸。",
   "在 **{N:Au clic sur un objet}** 里，检查选的对象：名字对不对，或者 **# 标签**对不对。",
   "手指放在摇杆上不算点击。"]],
  ["我的角色不会跳", [
   "它必须有 **{N:Personnage de plateforme}** 行为（**{N:⚙ Comportement de l'objet}** 按钮）。",
   "它只有**站在地面上**时才能跳：一个 **{N:Sol / mur}** 对象、实心的图块……",
   "如果选了 **{N:Bouton pour sauter}**，就只有这个按钮能让它跳。否则，把摇杆**往上**推就会跳。",
   "如果 **{N:Commandes}** 设成了 **{N:Aucune}**，就由你的节点来控制它：用 **{N:Impulsion (saut)}** 让它跳。",
   "在 3D 中：**{N:Comportement}** 部分设为 **{N:Personnage à la 3e personne}**，并且 **{N:Hauteur de saut}** 要大于 0。",
   "跳得太低？见 [改变跳跃高度](guide:faire-hauteur-saut)。"]],
  ["我的角色卡在墙里或角落里", [
   "它的接触区域大概太大了（头发、剑、图画周围的空白）。",
   "**{N:⚙ Comportement de l'objet}** → **{N:④ ZONE DE CONTACT}** → **{N:Où il se cogne}**：选 **{N:Sur mesure}**。把 **{N:Largeur de la zone}** 和 **{N:Hauteur de la zone}** 调小，让它贴合身体。",
   "**{N:Décalage X de la zone}** 和 **{N:Décalage Y de la zone}** 可以移动这个区域（例如移到脚边）。"]],
  ["3D 摄像机的设置没有效果", [
   "**{N:CAMÉRA DU HÉROS}** 部分（**{N:Derrière le héros}**、**{N:Par ses yeux}**、**{N:Vue de dessus}**）只有在场景里有**主角**时才起作用。",
   "点你的角色。在检查器的 **{N:Comportement}** 部分：选 **{N:Personnage à la 3e personne}**（或 **{N:Véhicule (voiture, kart… conduit au joystick)}**）。",
   "没有主角时，游戏会用编辑器里的视角：先摆好视角，然后点 **{N:Vue}** → **{N:Utiliser cette vue pour le jeu}**。"]],
  ["某个节点什么都不做", [
   "打开 **{N:Journal}**（**{N:Menu}** → **{N:Journal}**，或者游戏中的 **{N:Journal}** 按钮）：节点的问题都写在那里，还有时间。",
   "在 **{N:Blueprint}** 里，**{N:Vérifier}** 按钮会找出常见的错误。",
   "看看 **{N:①  Sur quoi ?}**：目标对象还在吗？改了名字或删掉的对象就找不到了。",
   "节点必须用连线连到一个事件上（见上面的“运行时什么都没发生”）。"]],
 ],
 "_dep_scene": "编辑器里的 **{N:Jouer}** 会运行**正在打开**的场景，让你试一试。做好的游戏（APK、网页游戏）从标着 ★ 的场景开始。",
}
