# questions-3d.py 的简体中文翻译（结构与 T["en"] 相同；{N:...} 保持原样）。
T = {
 "titre_page": "关于 3D 的问题 | Yop2D Next",
 "description": "用 Yop2D Next 做 3D 游戏：第一个游戏、摄像机、天空、方块场景、导入和动起来的模型、敌人、灯光、小车，还有让手机上的游戏更流畅。",
 "h1": "关于 3D 的问题",
 "carte": ["关于 3D 的问题", "摄像机、天空、模型、敌人、小车……"],
 "blocs": [
  ["p", "3D 是 Yop2D Next 最大的新功能。用 **{N:Nouvelle scène}** → **{N:Scène 3D}** 创建一个 3D 场景。整个场景的设置（摄像机、天空、操作、小地图、画质……）在 **{N:INSPECTEUR}** 顶部的 ⚙ **{N:Scène}** 按钮后面：也就是 **{N:Réglages de la scène 3D}** 窗口。"],
  ["tip", "**主角**就是玩家控制的那个对象：一个有 **{N:Personnage à la 3e personne}** 或 **{N:Véhicule (voiture, kart… conduit au joystick)}** 行为的对象。有看不懂的词？请看 [Yop2D 词汇表](guide:glossaire)。"],

  ["h2", "怎样做我的第一个 3D 游戏？", "premier-jeu-3d"],
  ["bloc", [["ol", [
    "**{N:RESSOURCES}** 面板，**{N:SCÈNES}** 部分：**{N:Nouvelle scène}** → **{N:Scène 3D}**，起个名字，然后点 **{N:Créer}**。",
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Sol (plaque)}** → **{N:Ajouter}**：这是地面。",
    "**{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Chevalier animé}**：你放的第一个角色会成为**主角**（摇杆、跳跃、跟着他的摄像机）。",
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Pièce à ramasser}**，多放几次。在 **{N:Blueprint}** 里：**{N:Quand un objet touche un tag}**（对象 **{N:Chevalier}**，标签 **piece**）→ **{N:Détruire un objet}**（对象 **{N:L'objet impliqué (l'objet touché)}**）。",
    "**{N:Jouer}**：左边是摇杆，右边是跳跃按钮，手指放在别的地方就能转动摄像机。"]],
   ["tip", "想让做好的游戏从这个场景开始：在场景列表里再点一下它 → **{N:Scène de départ du jeu}**。"]]],

  ["h2", "在编辑器里怎样移动、旋转或缩放 3D 对象？", "deplacer-objet-3d"],
  ["bloc", [["ul", [
    "点一下对象：视图下面会出现一条工具栏：**{N:Glisser}**（沿着地面）、**{N:Hauteur}**（上、下）、**{N:Tourner}**、**{N:Taille}**、**{N:Au sol}**（放回地面上）、**{N:Copier}**。",
    "打开一个工具，然后用手指在视图里随便哪里滑动：对象就会跟着动。用 **{N:Tourner}** 时，**{N:Crans 15°}** 按钮可以一小步一小步地转。",
    "准确的数字在检查器里：**{N:Position (cm)}**、**{N:Rotation (degrés)}**、**{N:Taille}**。100 cm = 1 米；Y = 高度。",
    "不用工具时：一根手指按在空白处可以绕着场景转，两根手指可以缩放和移动视图。想一次选好几个对象：用 **{N:Choisir}** 按钮。"]]]],

  ["h2", "怎样用方块一块一块地搭场景？", "decor-en-blocs"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Décor en blocs}**：已经有一块 16 × 16 的草地了。",
    "在检查器里点 **{N:Construire…}**：**{N:Construire le décor en blocs}** 窗口会显示从上面看的地面和一个 3D 预览。",
    "在 **{N:Blocs}** 里选一种方块（草、泥土、石头、木头、斜坡、台阶），再选一个工具：**{N:Poser}**、**{N:Rectangle}**、**{N:Remplir}**、**{N:Gomme}**、**{N:Pipette}**。然后点格子。",
    "**−** 和 **+** 用来换层：往上一层，就能搭墙、塔或桥。",
    "**{N:Nouveau bloc…}**：做你自己的形状（**{N:Cube}**、**{N:Demi-bloc}**、**{N:Rampe}**、**{N:Marches}**）和它的 **{N:Matière}**，或者 **{N:Ou un modèle de la bibliothèque 3D}**。**{N:Taille du décor}**：列数、行数、层数。"]],
   ["tip", "所有东西都是实心的：主角可以在上面走，还能爬上斜坡和台阶。"]]],

  ["h2", "怎样做有小山的地形？", "terrain-collines"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Terrain}**：一块 40 米、有小山的草地。（在 **{N:RESSOURCES}** 的 **{N:Objets}** 标签页里也有。）",
    "检查器，**{N:RELIEF}** 部分：**{N:Hauteur des collines (mètres)}**（0 = 完全平的）、**{N:Taille des collines}**（**{N:Petites}**、**{N:Moyennes}**、**{N:Grandes}**）、**{N:Taille du terrain (mètres)}**。**{N:Nouvelle forme au hasard}** 会画出别的小山。",
    "**{N:MATIÈRE}** 部分：**{N:Herbe}**、**{N:Sable}**、**{N:Neige}**、**{N:Terre}**……主角、敌人和小车都能在小山上爬上爬下。",
    "同一类里还有：**{N:Rampe}**、**{N:Escalier}**、**{N:Eau}**。"]]]],

  ["h2", "怎样导入 3D 模型（.glb、.fbx、.obj）？", "importer-modele-3d"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Importer un modèle 3D}** → **{N:Ajouter}**：**{N:Modèles 3D}** 窗口会打开在 **{N:Mes modèles}**。点 **{N:Importer}**，在你的平板上选文件。",
    "**.glb** 最好（一个文件就带着它的贴图）。这些也可以：.gltf、.fbx、.obj，或者一个装着模型和贴图的 **.zip**。",
    "模型会进到 **{N:Mes modèles}** 里：点它就能把它放进场景。在 **{N:RESSOURCES}** → **{N:Objets}** → **{N:Mes modèles}** 里也能找到它。",
    "最大 40 MB。如果模型太精细，Yop2D 会提醒你：一个角色最好在 5,000 到 30,000 个三角形之间。",
    "你的角色侧着走或倒着走？在检查器的 **{N:Devant du modèle}** 那一行：试试 **{N:Gauche}**、**{N:Droite}** 或 **{N:Derrière}**。"]]]],

  ["h2", "怎样让我导入的 3D 角色动起来？", "animer-modele-importe"],
  ["bloc", [["ol", [
    "导入你的模型并放好（见上一个问题）。点它：在检查器里，**{N:Animations}** 那一行会告诉你它有几个动画。没有动画的模型会一直不动。",
    "点 **{N:Animations}**：**{N:Animations du modèle}** 窗口会打开。每个时刻（**{N:Repos (immobile)}**、**{N:Marche}**、**{N:Course}**、**{N:Saut (départ)}**、**{N:En l'air}**、**{N:Atterrissage}**、**{N:Attaque}**）都选一个模型的动画，或者 **{N:Aucune}**，或者 **{N:Automatique}**（Yop2D 会根据英文名字猜：idle、walk、run、jump……）。",
    "给它一个行为（**{N:Comportement}** 部分，**{N:Comment il bouge}** 那一行）：**{N:Personnage à la 3e personne}**、**{N:Ennemi qui poursuit le héros}**……这样它走、跑、跳的时候，就会自己播放对的动画。",
    "想在某个时刻放一个动画（挥手、跳舞、出拳）：用 **{N:Jouer une animation du modèle (3D)}** 节点。先选 **{N:Objet}**，再在列表里选 **{N:Animation}**；要重复播放就选 **{N:En boucle}**。不循环的话，放完会回到它平时的动画。"]]]],

  ["h2", "怎样选摄像机：在主角后面、用他的眼睛看，还是从上面看？", "choisir-camera"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}**（在检查器顶部）→ **{N:CAMÉRA DU HÉROS}** 部分：**{N:Derrière le héros}**（第三人称）、**{N:Par ses yeux}**（第一人称）或 **{N:Vue de dessus}**。**{N:Distance}**：0 = 根据主角的大小来定。",
    "只有场景里有**主角**（**{N:Personnage à la 3e personne}** 或 **{N:Véhicule (voiture, kart… conduit au joystick)}**）时，这些选择才有用。没有主角的话，游戏会用编辑器的视角：**{N:Vue}** → **{N:Utiliser cette vue pour le jeu}**。",
    "在游戏中：用 **{N:Caméra 3D du héros}** 节点（比如：主角走进房子时，换成用他的眼睛看）。别的摄像机：**{N:Caméra qui suit un objet (3D)}**、**{N:Caméra libre (3D)}**。"]]]],

  ["h2", "在 3D 里怎样加跳跃、奔跑和动作按钮？", "boutons-sauter-courir-action"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → **{N:COMMANDES DU HÉROS}** 部分，选 **{N:Toutes prêtes}**：游戏中 Yop2D 会自己放好摇杆和按钮。",
    "勾选 **{N:Bouton Sauter}**（已经勾好了）、**{N:Bouton Action (attaque, parler, ouvrir…)}**、**{N:Bouton Courir (tenir appuyé)}**。还可以设置 **{N:Taille du joystick}**、**{N:Taille des boutons}**、**{N:Joystick à droite (gaucher)}**、**{N:Transparence}**。",
    "动作按钮会在 Blueprint 里启动 **{N:Au bouton Action}** 事件，并播放你选的动画：**{N:Coup (épée, poing)}**、**{N:Lancer un sort}** 或 **{N:Aucune animation}**。",
    "用你自己的按钮：选 **{N:Celles de mon HUD}**。在你的 HUD 场景里放一个 **{N:Joystick}** 和几个按钮，按钮分别起名叫 Jump、Run、Action。"]]]],

  ["h2", "怎样改变天空、一天中的时间和雾？", "ciel-heure-brouillard"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → **{N:Réglages de la scène 3D}**：旁边的场景会马上跟着变。",
    "**{N:MOMENT DE LA JOURNÉE}**：**{N:Matin}**、**{N:Midi}**、**{N:Soir}**、**{N:Nuit}** 会一下子设好太阳、光线和天空。想的话，再调 **{N:SOLEIL}** 和 **{N:LUMIÈRE D'AMBIANCE}**。",
    "**{N:CIEL}**：**{N:Ciel dégradé}**、**{N:Couleur unie}** 或 **{N:Image}**（一张宽是高的两倍的图片，像全景照片那样）。",
    "**{N:BROUILLARD}**：**{N:Épaisseur}**（0 % = 没有雾）和 **{N:Couleur du brouillard}**。",
    "在游戏中：用 **{N:Ambiance 3D}** 节点（主角走进森林时天黑了）。"]]]],

  ["h2", "怎样加一个小地图？", "mini-carte"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → **{N:MINI-CARTE}** 部分：**{N:En haut à gauche}** 或 **{N:En haut à droite}**（选 **{N:Aucune}** 就去掉它）。",
    "在游戏中，一个从上面看的圆形小地图会显示主角周围 25 米：场景是灰色，敌人是红色，金币是黄色，存档点是蓝色。",
    "它只在游戏中出现，编辑器里看不到。"]]]],

  ["h2", "在 3D 里怎样捡金币？", "ramasser-3d"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Pièce à ramasser}**：一枚会转的金币，可以穿过去，带 **piece** 标签。多放几枚（用下面工具栏的 **{N:Copier}**）。",
    "Blueprint：**{N:Quand un objet touche un tag}**：对象 = 你的主角（比如 **{N:Chevalier}**），**{N:Tag (famille d'objets touchée)}** **piece**。",
    "→ **{N:Détruire un objet}**：对象 **{N:L'objet impliqué (l'objet touché)}** → **{N:Ajouter à une variable}**：变量 **score**，1。"]],
   ["tip", "**score** 变量在 **{N:VARIABLES DU JEU}** 里创建：请看 [创建和使用变量](guide:faire-variable)。想把它显示出来，请看下面关于 HUD 的问题。"]]],

  ["h2", "怎样做一个会巡逻、会攻击的 3D 敌人？", "ennemi-3d"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Squelette ennemi}**：它会走自己的巡逻路线，看到主角就朝他跑过去，靠近了就攻击。它已经有 **ennemi** 标签了。",
    "检查器，**{N:Comportement}** 部分：**{N:Vitesse (mètres par seconde)}**、**{N:Il voit le héros à (mètres, 0 = toujours)}**、**{N:Il attaque à (mètres, 0 = jamais)}**、**{N:Une attaque toutes les (secondes)}**、**{N:Longueur de sa ronde (mètres, 0 = reste à sa place)}**。它会朝着它面对的方向走：改 **{N:Rotation (degrés)}** 的第 2 个数字（Y）。",
    "它攻击时，会启动 **{N:Quand un ennemi attaque}** 事件：把它连到 **{N:Ajouter à une variable}**（lives，-1）。",
    "任何模型都可以变成敌人：**{N:Comment il bouge}** → **{N:Ennemi qui poursuit le héros}**，或者 **{N:Ennemi qui patrouille (va-et-vient)}**（直直地来回走，不追人）。"]]]],

  ["h2", "怎样不让主角掉进空中（或者让他掉下去）？", "tomber-dans-le-vide"],
  ["bloc", [["ul", [
    "一开始，3D 场景到处都有一块看不见的地面：就算没有地面，你也永远不会掉下去。",
    "想做有坑的游戏：⚙ **{N:Scène}** → **{N:SOL}** 部分 → **{N:Vide autour des sols}**。主角走出地面就会掉下去。**{N:Sol invisible partout}** 会把看不见的地面放回来。",
    "他会回到他碰到的最后一个 **{N:Point de passage}**（**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Point de passage}**），没有的话就回到起点。",
    "每次掉下去，都会启动 **{N:Quand le héros tombe}** 事件：把它连到 **{N:Ajouter à une variable}**（lives，-1）。"]]]],

  ["h2", "怎样在 3D 游戏上显示分数或命数（HUD）？", "hud-3d"],
  ["bloc", [["ol", [
    "**{N:RESSOURCES}** 面板，**{N:SCÈNES}** 部分：**{N:Nouvelle scène}** → **{N:Scène 2D}**，起名叫 **HUD**。加一个文字（**{N:Ajouter}** → **{N:Textes}** → **{N:Texte}**），名叫 **score_label**。",
    "HUD 的 Blueprint：**{N:Quand une variable change}**（变量 **score**）→ **{N:Modifier un texte}**：对象 **score_label**，`=score`。",
    "3D 场景的 Blueprint：**{N:Au démarrage}** → **{N:Ouvrir un HUD}**：场景 **HUD**。",
    "**{N:Jouer}**：HUD 会显示在 3D 上面，每得一分，文字就会变。"]],
   ["tip", "想在 3D 角色头上显示血条，不用 HUD：检查器，**{N:Vie}** 部分，**{N:Au-dessus de lui (pendant le jeu)}** → **{N:Barre de vie}**。"]]],

  ["h2", "怎样加一盏灯、一个火把或一个聚光灯？", "lumieres-3d"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Lumières}**：**{N:Lampe}**（圆形的光）、**{N:Torche}**（火焰）、**{N:Projecteur}**（锥形的光）。在 **{N:RESSOURCES}** 的 **{N:Objets}** 标签页里也有。",
    "检查器，**{N:LUMIÈRE}** 部分：**{N:Sorte}**、**{N:Force (%)}**、**{N:Portée (m)}**、**{N:Vacille comme une flamme}**；再往上是它的 **{N:Couleur}**。",
    "灯光在晚上最明显：⚙ **{N:Scène}** → **{N:MOMENT DE LA JOURNÉE}** → **{N:Nuit}**。聚光灯是往下照的：把它转一下（**{N:Rotation (degrés)}**，X 或 Z）。靠得很近的灯不要超过 8 盏。",
    "在游戏中：用 **{N:Régler une lumière (3D)}** 节点：**{N:Allumer}**、**{N:Éteindre}**、颜色、亮度、照多远，还可以设一个时长让它慢慢变。"]]]],

  ["h2", "怎样改变对象的材质（草、木头、金属、水）？", "matiere-3d"],
  ["bloc", [["ul", [
    "点一个形状（方块、球、地面、斜坡、地形……）：检查器，**{N:MATIÈRE}** 部分：**{N:Couleur unie}**、**{N:Herbe}**、**{N:Pierre}**、**{N:Sable}**、**{N:Bois}**、**{N:Briques}**、**{N:Terre}**、**{N:Neige}**、**{N:Métal}**。**{N:Taille du motif (mètres)}** 让花纹变大或变密。",
    "**{N:Brille (éclaire autour de lui)}**：给魔法球、水晶、灯用。",
    "水是一个单独的对象：**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Eau}**（一个透明、有波纹的水面；主角在水里会走得慢一些）。",
    "在游戏中，或者给导入的模型用：**{N:Matière d'un objet (3D)}** 节点（亮的或不亮的、金属、自己发光）。"]]]],

  ["h2", "怎样把一把剑放到角色手里？", "epee-dans-la-main"],
  ["bloc", [["ol", [
    "把剑放进场景：**{N:Ajouter}** → **{N:Bibliothèque 3D}** → **{N:Armes}** 标签（剑、大剑、盾牌），或者导入的模型。在编辑器里把它转到该握着的方向。",
    "Blueprint：**{N:Au démarrage}** → **{N:Accrocher à une main (3D)}**：对象 = 剑，**{N:Objet B}** = 角色（一个会动的 3D 模型），**{N:Comment}**：**{N:Accrocher}**，**{N:Où}**：**{N:Main droite}**。",
    "剑会跟着角色的每一个动作。别的位置：**{N:Main gauche}**、**{N:Tête}**（一顶帽子）、**{N:Dos}**（一个包）、**{N:Pied droit}**、**{N:Pied gauche}**。",
    "想放下：用同一个节点，**{N:Comment}** 选 **{N:Décrocher}**。如果找不到手：在 **{N:Nom exact de l'os (facultatif)}** 里写上骨骼的名字。"]]]],

  ["h2", "怎样做一个电影摄像机（一小段过场）？", "camera-cinema"],
  ["bloc", [["ul", [
    "**{N:Caméra cinéma (3D)}** 节点：**{N:Objet}** = 你想展示的东西（一扇正在打开的门、一个出场的 Boss），**{N:Durée (secondes)}**、**{N:Distance (mètres)}**、**{N:Hauteur (mètres)}**。之后摄像机会自己回到主角身上。",
    "**{N:Le héros attend}** = 是：这段时间玩家不能动。后面的节点会在之后开始。",
    "例子：主角碰到一个拉杆 → **{N:Bouger en douceur (3D)}**（门升上去）→ 对着门用 **{N:Caméra cinéma (3D)}**。",
    "好几个镜头：用 **{N:Caméra à la place d'un objet (3D)}**（藏起来的小对象当作摄像机）或 **{N:Caméra libre (3D)}**。然后用 **{N:Caméra 3D du héros}** 把摄像机还给主角。"]]]],

  ["h2", "怎样知道一个对象前面有什么（或者它能不能看到主角）？", "devant-un-objet"],
  ["bloc", [["ul", [
    "**{N:Rayon : qu'y a-t-il devant ? (3D)}**：一道看不见的光线从对象出发（**{N:Direction}**：**{N:Devant}**、**{N:Derrière}**、**{N:À gauche}**、**{N:À droite}**、**{N:En haut}**、**{N:En bas}**），一直到 **{N:Portée (mètres)}**。**{N:Touche quelque chose}** 出口：被碰到的对象就成了相关的对象；不然就走 **{N:Rien}**。",
    "**{N:Seulement les objets du tag (vide = tout)}**：别的对象都不管（前面有墙吗？激光打中了吗？）。",
    "**{N:Si l'objet en voit un autre (3D)}**：这个对象能看到 **{N:Objet B}** 吗？要离得够近，在它的 **{N:Champ de vision (degrés, 360 = tout autour)}** 里，并且没有被墙挡住（**{N:Les murs cachent la vue}**）。出口是 **{N:Le voit}** / **{N:Ne le voit pas}**。",
    "把它们放在 **{N:À chaque image}** 后面，就能一直检查（一个会拉警报的守卫）。周围所有的对象：用 **{N:Pour chaque objet proche (3D)}**。"]]]],

  ["h2", "怎样做一个 3D 赛车游戏？", "jeu-de-voiture"],
  ["bloc", [["ul", [
    "最简单的办法：**{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Voiture}**。如果还没有主角，它就会成为主角：摇杆往上 = 加速，往下 = 刹车然后倒车，左 / 右 = 转弯。摄像机会移到它后面。",
    "检查器：**{N:Vitesse maxi (mètres par seconde)}** 和 **{N:Maniabilité (%)}**。用你自己的小车模型：**{N:Comment il bouge}** → **{N:Véhicule (voiture, kart… conduit au joystick)}**。",
    "加一块有小山的 **{N:Terrain}**，再放一些 **{N:Caisse qui tombe}** 和 **{N:Ballon qui rebondit}**：小车会推动它们。",
    "可以打开看的例子：开始画面 → **{N:Exemples de jeux}** → **{N:Slalom en voiture}**、**{N:Course dans les collines}**。",
    "想开别的东西（一颗弹珠、一艘飞船）：用 **{N:Déplacer au joystick (3D)}** 和 **{N:Caméra qui suit un objet (3D)}**，HUD 里放一个 **{N:Joystick}**。"]]]],

  ["h2", "怎样让我的 3D 游戏在小手机上更流畅？", "jeu-3d-fluide"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → **{N:NIVEAU DE QUALITÉ}**：**{N:Bas}**（每个新 3D 场景一开始就是这个）。还有：**{N:OMBRES}** 选 **{N:Aucune}**，**{N:DISTANCE D'AFFICHAGE}** 选 **{N:Proche}**，**{N:LUMIÈRE}** 选 **{N:Simple (rapide)}**。",
    "**{N:QUALITÉ}** 部分：勾选 **{N:Limiter à 30 images par seconde}**（更稳定，手机也没那么热），并调低 **{N:Finesse de l'image}**。",
    "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Qualité de l'image 3D}**：**{N:Automatique}** 只在玩家的设备跟不上时才降低清晰度。**{N:Bouton ⚙ du joueur (scènes 3D)}**：让玩家自己选 **{N:Bas}**、**{N:Moyen}** 或 **{N:Haut}**。",
    "对象和会动的角色少一点，模型简单一点。3D 编辑器里的 **{N:Charge}** 指示条会告诉你场景对你的设备来说是不是太重了（绿、橙、红）：点它就能看到建议。"]]]],

  ["tip", "和你想的不一样？请看 [我的游戏不能用](guide:depannage) 和 [在哪里找到……？](guide:ou-trouver)。"]
 ]
}
