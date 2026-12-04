# ajouts_depannage.py 的简体中文翻译（结构与 T["en"] 相同；{N:...} 保持原样）。
T = {
 "blocs": [
  ["h2", "我的动画不播放", "animation-ne-se-joue-pas"],
  ["bloc", [["ul", [
    "在 **{N:Jouer l'animation}** 里，选好 **{N:Animation}**。不然，Yop2D 会在屏幕下方写：**{N:« Jouer l'animation » : aucune animation choisie.}** 动画被删掉或改了名字，会显示 **{N:Animation introuvable :}**",
    "它**只播放一次**，然后停在最后一张图上：把 **循环（是 / 否）** 设为 **是**（走路、火焰……）。",
    "两个节点**每一帧都各自开始一个不同的动画**，会让动画一直回到第一张图：只在动作改变的时候开始一次。也看看 **{N:①  Sur quoi ?}**：节点要对准正确的对象。",
    "有行为的角色（平台、巡逻……）会按照动画的名字自己换动画（**{N:Animations automatiques}**）。你的动画在播放时优先。请看 [根据动作切换动画](guide:faire-animations)。",
    "导入的 3D 模型：用 **{N:Jouer une animation du modèle (3D)}**。"]]]],
  ["h2", "我的音乐停不下来、重新开始或者播放了两次", "musique-ne-s-arrete-pas"],
  ["bloc", [["ul", [
    "**换场景时音乐会继续**：这是故意的。要关掉它：用 **{N:Arrêter la musique}**，放在换场景之前，或者放在下一个场景的 **{N:Au démarrage}** 里。",
    "**{N:Jouer la musique}** 总是**从头开始**。放在 **{N:À chaque image}** 下面，它会一直重新开始：把它放到 **{N:Au démarrage}** 下面。",
    "如果每个场景都开始同一首音乐（或者在 **{N:Recommencer la scène}** 之后），它会从头开始：只在第一个场景里开始一次。",
    "同时有两首音乐？可能有一首是用 **{N:Jouer un son}** 开始的：声音会叠在一起播放。用 **{N:Jouer la musique}** 的话，只会有一首音乐：新的会替换旧的。",
    "请看 [循环的背景音乐](guide:faire-musique)。"]]]],
  ["h2", "我听不到我的声音", "son-ne-s-entend-pas"],
  ["bloc", [["ul", [
    "游戏进行时，用手机的按键把音量调大（是媒体音量，不是铃声音量）。",
    "看看节点的 **音量**（**{N:Jouer un son}**、**{N:Jouer la musique}**）：0 = 没声音，100 = 最大。",
    "你看到 **{N:Aucun fichier son choisi.}** 或 **{N:Son introuvable ou illisible :}** 了吗？重新选一下声音。游戏能播放 .ogg、.mp3 和 .wav 文件。",
    "在 3D 里，对象的声音（检查器里的 **{N:SON AUTOUR DE LUI}** 部分）只有在它附近才听得到：把 **{N:S'entend jusqu'à (mètres)}** 调大。",
    "在 **{N:Mettre le jeu en pause}** 的时候，音乐会等到 **{N:Reprendre le jeu}**。网页游戏：请看下面的“我的网页游戏没有声音”。"]]]],
  ["h2", "我的变量的值很奇怪", "variable-valeur-bizarre"],
  ["bloc", [["ul", [
    '你把一个**词**写成了值吗（在 **{N:Modifier une variable}** 里）？如果这个词也是一个变量的名字、一个对象的名字，或者 Yop2D 认识的词（比如 `jeu`），Yop2D 会**计算**它，而不是保留这个词。把文字放在引号里：`"fini"`。',
    "**{N:Nombre entier}** 变量会取整：2.5 会变成 3。要保留小数，选 **{N:Nombre à virgule}**（在 **{N:VARIABLES DU JEU}** 里点这个变量）。",
    "数字变量放不下一个词：它会保持 0，Yop2D 会在屏幕下方告诉你。名字或消息，请选 **{N:Texte}**。",
    "游戏变量和对象的变量名字一样？对准对象的节点会改对象的那个。请看 [……有什么不同？](guide:differences) 里的“游戏变量还是对象的变量？”。",
    "要在游戏中看它的值：用 **{N:Noter dans le journal (pour déboguer)}**，然后 **{N:Menu}** → **{N:Journal}**。"]]]],
  ["h2", "我的敌人掉进了空中", "ennemi-tombe-dans-le-vide"],
  ["bloc", [["ul", [
    "给它 **{N:Patrouille (va-et-vient)}** 行为（**{N:⚙ Comportement de l'objet}** 按钮）：走到地面边缘或者碰到墙，它会自己掉头。在 **{N:Zone à plusieurs points}** 上也一样。",
    "它在 **{N:Sol / mur}** 对象上找边缘：把它放在有这个行为的平台上。",
    "一开始就把它**放在地面上**：在空中时，它要落地后才开始走。",
    "用节点移动的敌人（**{N:Avancer en continu}**、**{N:Pousser un objet}**、**{N:Glisser vers}**……）不会看脚下有没有空：它会掉下去。节点比行为优先。",
    "怎么做：[来回走动的敌人](guide:faire-patrouille)。"]]]],
  ["h2", "在别的手机上，我的对象位置不一样", "autre-telephone"],
  ["bloc", [["ul", [
    "屏幕的形状不都一样。打开 **{N:Menu}** → **{N:Réglages du jeu}** → **{N:Adapter à l'écran du joueur}**。",
    "**{N:Garder la forme}**：一切都在原位，屏幕更长时会有黑边。**{N:Étirer}**：占满整个屏幕，但图片可能会被拉长一点。",
    "**{N:Remplir}**：占满整个屏幕，什么都不拉长；两边会多出一些背景。在虚线外面也放一些背景。",
    "用 **{N:Remplir}** 时，按钮或分数要留在自己的角落：点它，然后在检查器里找 **{N:Coller au bord de l'écran}**，选它那个角的箭头（↖、↗……）。"]]]],
  ["h2", "我的 3D 游戏很慢（卡、一顿一顿的）", "jeu-3d-lent"],
  ["bloc", [["ul", [
    "点 3D 编辑器里的 **{N:Charge}** 量表：它会告诉你场景里什么最重。**{N:Tester mon appareil}** 会让它更准。",
    "**{N:Vue}** → **{N:Réglages de la scène 3D…}**：**{N:NIVEAU DE QUALITÉ}** 选 **{N:Bas}**，**{N:OMBRES}** 选 **{N:Aucune}**，**{N:DISTANCE D'AFFICHAGE}** 选 **{N:Proche}**，**{N:LUMIÈRE}** 选 **{N:Simple (rapide)}**。**{N:Limiter à 30 images par seconde}** 会让游戏更流畅。",
    "少用一些**有动画的角色**（它们最重），也少用一些灯光。一个非常精细的导入模型，可能和几十个布景一样重。",
    "给你的玩家：**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Qualité de l'image 3D}** → **{N:Bouton ⚙ du joueur (scènes 3D)}**，或者在你的选项菜单里用 **{N:Changer la qualité 3D}** 节点。"]]]],
  ["h2", "我看到“公式中有未知名称”的消息", "nom-inconnu-formule"],
  ["bloc", [["ul", [
    "完整的消息：**{N:Nom inconnu dans une formule (objet ou variable supprimé ou renommé ?) :}** 后面是出问题的名字和公式。它会出现在屏幕下方和 **{N:Journal}** 里。",
    "名字要写得和变量或对象**一模一样**，大小写也一样（`Score` 不是 `score`）。看看它还在不在：**{N:VARIABLES DU JEU}**，场景的对象列表。",
    '公式里的**文字**要放在**引号里**：`="Bravo " + prenom`。没有引号的话，Bravo 会被当成变量的名字。',
    "在公式里，对象的名字**不要有空格，也不要有重音符号**：把对象“My hero”改名为 `heros`。",
    "只能找到当前打开的场景和 HUD 里的对象：找不到别的场景里的对象。"]]]],
  ["h2", "我看到“节点在没有「等待」的情况下绕圈”的消息", "noeuds-tournent-en-rond"],
  ["bloc", [["ul", [
    "完整的消息：**{N:Des nœuds tournent en rond sans « Attendre » : la chaîne a été arrêtée.}** 有一根线回到了前面的节点，中间没有 **{N:Attendre}**：这条链会永远运行，让画面卡住。Yop2D 会把它停下，游戏的其他部分继续。",
    "在循环里加一个 **{N:Attendre}**，或者更好：用 **{N:Répéter}**（请看 [计时器](guide:faire-minuteur)）。要一直做某件事，已经有 **{N:À chaque image}** 了。",
    "类似的消息：“节点一次做的工作太多……”。一次转了太多圈（两个 **{N:Pour chaque objet (d'un tag)}** 套在一起……）：少转几圈，或者加一个 **{N:Attendre}**。",
    "**{N:Trop d'événements qui s'appellent les uns les autres (boucle arrêtée).}**：两个 **{N:Quand un événement est appelé}** 用 **{N:Appeler un événement}** 互相启动。"]]]],
  ["h2", "我导入的 3D 模型全是白色或者看不见", "modele-3d-blanc"],
  ["bloc", [["ul", [
    "最稳妥的：**.glb** 文件，它同时装着模型**和**它的图片（贴图）。**{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Importer un modèle 3D}**。",
    "**.obj** 或 **.gltf** 需要放在它旁边的文件（.mtl、图片）：导入一个同时装着模型和图片的 **.zip**。",
    "消息 **{N:Fichier 3D illisible}**：文件坏了或者不完整。重新导出成 .glb（Blender、Sketchfab……）。超过 40 MB 的模型打不开。",
    "看不见？它可能非常小或者非常大（请看下一个问题）。**{N:Vue}** → **{N:Recentrer sur les objets}** 会把视图带回场景。"]]]],
  ["h2", "我的 3D 模型太大或者太小", "modele-3d-taille"],
  ["bloc", [["ul", [
    "导入的模型保持做它的人选的大小。点它，然后点下方工具栏里的 **{N:Taille}**，或者改检查器里 **{N:Taille}** 的数字。",
    "游戏中：用 **{N:Taille (3D)}** 节点。",
    "模型**非常精细**（三角形很多）时，Yop2D 会提醒你：它会让游戏变慢。换一个简单一点的版本（“low poly”）。"]]]],
  ["h2", "我的 3D 角色倒着走（或者横着走）", "perso-3d-de-dos"],
  ["bloc", [["ul", [
    "这个模型做的时候朝着别的方向。点它：在检查器的 **{N:Devant du modèle}** 部分，试试 **{N:Derrière}**、**{N:Gauche}** 或 **{N:Droite}**，直到它往正前方走。",
    "这个设置只有导入的 3D 模型才有。"]]]],
  ["h2", "我的物理对象穿过了墙", "physique-traverse-le-mur"],
  ["bloc", [["ul", [
    "墙要能挡住：**{N:Sol / mur}** 行为、**{N:Zone à plusieurs points}**、实心的图块，或者类型为 **{N:Fixe (sol, mur, support)}** 的 **{N:Physique réaliste}** 对象。普通的布景什么都挡不住。",
    "非常快的对象（子弹、炮弹）：在 **{N:⚙ Comportement de l'objet}** 里，勾上 **{N:Objet très rapide (ne traverse jamais un mur fin)}**。",
    "**{N:Fantôme (on passe à travers, mais il sent les contacts)}** 一定要取消勾选。",
    "**{N:Déplacer un objet}** 和 **{N:Glisser vers}** 会把对象放到它们想放的地方，就算在墙里面也一样。要在不穿墙的情况下往前移动：用 **{N:Pousser (force physique)}**。"]]]],
  ["h2", "我没法对准一个副本", "copies-meme-nom"],
  ["bloc", [["ul", [
    "副本的名字是它模型的名字，后面加上“_clone_”和一个编号：每个副本的名字都不一样，但你事先不知道是什么。",
    "不要用名字来对准副本。用它们的**标签**来对准（副本会保留模型的标签）：**{N:Tags (tous les objets de ce tag)}**。",
    "在 **{N:Créer un objet}** 或 **{N:Faire apparaître une copie sur un objet}** 之后，紧接着的节点可以对准 **{N:L'objet impliqué (l'objet touché)}**：它就是刚刚出现的副本。",
    "要一个接一个地处理每个副本：用 **{N:Pour chaque objet (d'un tag)}**。"]]]],
  ["h2", "我的游戏（APK）装不上", "apk-ne-s-installe-pas"],
  ["bloc", [["ul", [
    "Android 会让你**允许**打开这个文件的应用（文件、Chrome……）**安装应用**：同意就好，不是从 Google Play 来的游戏都会这样。Play Protect 也可能提醒你：选择仍然安装。",
    "更新被拒绝？已安装的游戏是用另一个密钥签名的（另一台平板，或重新安装 Yop2D Next 之前）。恢复你保存的密钥（**{N:Menu}** → **{N:Créer le jeu}** → **{N:Ma clé de signature}** → **{N:Reprendre ma clé}**），然后重新生成游戏。如果没有保存密钥，请先卸载旧游戏（它的存档会丢失）。",
    "更新时，**{N:Numéro de version du jeu}** 绝不能比已安装的游戏小：每个新版本都把它调大（1.1、1.2……）。",
    "怎么做：[生成 APK](guide:faire-apk)。"]]]],
  ["h2", "我的网页游戏没有声音", "jeu-web-sans-son"],
  ["bloc", [["ul", [
    "浏览器会**等玩家点了屏幕**之后才播放声音。一开始就在 **{N:Au démarrage}** 里开始的音乐，可能一直没声音。",
    "先做一个带“开始”按钮的标题画面：在这次点击之后开始的音乐，马上就能听到。请看 [标题画面](guide:faire-ecran-titre)。",
    "用 **Chrome** 打开游戏，看看手机音量，再看看这个标签页有没有被静音。"]]]],
  ["h2", "我在场景里找不到一个对象了", "objet-introuvable"],
  ["bloc", [["ul", [
    "**{N:RESSOURCES}** 面板，场景的对象列表：点它的名字。这个对象会被选中，检查器会显示它的设置：改 **X** 和 **Y**，把它带回游戏画面里。",
    "对象很多？在 **{N:Filtrer les objets}** 里输入名字的一部分（有 6 个对象以上才会出现这个框）。",
    "**{N:Vue}** → **{N:Recentrer sur l'écran du jeu}**（3D 里：**{N:Recentrer sur les objets}**）会把视图带回来。",
    "名字右边有一只被划掉的眼睛 = **{N:Visible en jeu}** 没有勾选：这个对象在编辑器里是淡淡的，游戏中会被隐藏。",
    "列表里没有它？它可能在另一个场景里（**{N:SCÈNES}**），或者在 HUD 场景里。"]]]],
 ]
}
