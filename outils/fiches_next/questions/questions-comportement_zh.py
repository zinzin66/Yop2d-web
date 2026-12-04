# questions-comportement.py 的简体中文翻译（结构与 T["en"] 相同；{N:...} 保持原样）。
T = {
 "titre_page": "关于对象行为（⚙）的问题 | Yop2D Next",
 "description": "梯子、从下面能穿过的平台、电梯、能捡起的东西、按钮、碰撞区域、动画、倾斜手机：Yop2D Next 的 ⚙ 窗口讲解。",
 "h1": "关于对象行为（⚙）的问题",
 "carte": ["关于行为（⚙）的问题", "梯子、电梯、按钮、碰撞区域……"],
 "blocs": [
  ["p", "**{N:⚙ Comportement de l'objet}** 窗口在检查器里打开：点一下对象，再点这个按钮。这里是大家最常问的关于它的设置的问题。想选对行为，请看 [该选哪种行为？](guide:faire-choisir-comportement)。"],
  ["tip", "有看不懂的词？请看 [Yop2D 词汇表](guide:glossaire)。"],
  ["h2", "怎样做一个梯子？", "echelle"],
  ["bloc", [["ol", [
    "放好梯子（一张图片或一个 **{N:Carré}**）。点它，再点 **{N:⚙ Comportement de l'objet}**：保持 **{N:Décor}**，并在 **{N:③ IL EST AUSSI… (plusieurs choix)}** 那一部分勾选 **{N:Une échelle}**。",
    "你的主角必须是 **{N:Personnage de plateforme}**，并且 **{N:Peut grimper aux échelles}** 设为 **{N:oui}**（一开始就已经是了）。",
    "在游戏里：让主角站在梯子前面，把摇杆往上或往下推。用按钮的话：**{N:Bouton haut}** 和 **{N:Bouton bas}**。",
    "想离开梯子：跳一下，或者把摇杆往旁边推。如果你的角色有 **{N:Sur l'échelle}** 动画（名字里有“climb”或“grimpe”），它会自己播放。"]]]],
  ["tip", "由节点控制的主角（**{N:Commandes}** 设为 **{N:Aucune}**）：把 **{N:Peut grimper aux échelles}** 设为 **{N:oui}**。当你的节点让它沿梯子往上移动时，它会抓住梯子，不会掉下来。"],
  ["h2", "怎样做一个能从下面跳穿过去的平台？", "traversable-par-dessous"],
  ["bloc", [["ul", [
    "点平台 → **{N:⚙ Comportement de l'objet}** → **{N:Sol / mur}**，然后勾选 **{N:Traversable par dessous}**。",
    "主角从下面跳上来会穿过它，然后落在上面，就像很多平台游戏里一样。",
    "这个勾选框在 **{N:Sol / mur}** 和 **{N:Ascenseur (va et vient)}** 中都有。"]]]],
  ["h2", "怎样做一个电梯？", "ascenseur"],
  ["bloc", [["ul", [
    "选 **{N:Ascenseur (va et vient)}**：平台会自己移动，并带着站在上面的东西一起走。它从它在场景里的位置出发。",
    "**{N:Il part vers}**：**{N:Le haut}**、**{N:Le bas}**、**{N:La droite}** 或 **{N:La gauche}**。**{N:Distance}**：从 **{N:Courte}** 到 **{N:Très longue}**。还可以设置 **{N:Vitesse}** 和 **{N:Pause à chaque bout}**。",
    "**{N:Il part}**：**{N:Tout de suite}**，或者 **{N:Quand on monte dessus}**。",
    "**{N:Si quelqu'un est écrasé}**：**{N:Le repousse}**、**{N:Recommence la scène}** 或 **{N:Retire une vie}**（需要一个“vies”变量）。",
    "一步一步来：[会动的平台](guide:faire-plateforme-mobile)。"]]]],
  ["h2", "怎样做一个能捡起来的东西？", "ramassable"],
  ["bloc", [["ul", [
    "给这个对象一个标签（比如 **piece**），然后：**{N:Quand un objet touche un tag}**（你的主角，标签 **piece**）→ **{N:Détruire un objet}**（**{N:L'objet impliqué (l'objet touché)}**）→ **{N:Ajouter à une variable}**（分数，+1）。",
    "想做背包：用 **{N:Ajouter à l'inventaire}**（一个 **{N:Liste d'inventaire}** 类型的变量），然后销毁这个对象，或者用 **{N:Visibilité}** 把它藏起来：两种情况下 **{N:Si dans l'inventaire}** 都能找到它。",
    "完整的例子：[显示分数](guide:faire-score)、[门和钥匙](guide:faire-cle-porte)。"]]]],
  ["h2", "怎样靠倾斜手机来玩？", "pencher-telephone"],
  ["bloc", [["ul", [
    "滚动的小球：**{N:⚙ Comportement de l'objet}** → **{N:Physique réaliste}**，**{N:Type d'objet}** 设为 **{N:Normal (tombe, est poussé)}**，然后勾选 **{N:Bille : roule quand on penche le téléphone}**。它会滚动但不会掉下去（俯视视角），碰到 **{N:Sol / mur}** 对象会弹回来。",
    "角色：**{N:⚙ Comportement de l'objet}** → **{N:Personnage vu de dessus}** 或 **{N:Personnage de plateforme}**，然后把 **{N:Commandes}** 设为 **{N:Incliner}**。想让平台角色跳跃，请选择一个 **{N:Bouton pour sauter}**。",
    "用于你自己的节点：`inclinaison.x` 和 `inclinaison.y` 的范围是 -1 到 1（例如 **{N:À chaque image}** → **{N:Pousser un objet}**，增加 X 为 `=inclinaison.x * 6`）。“零点”就是游戏开始时玩家拿手机的姿势。**{N:Remettre l'inclinaison à zéro}** 会重新设定它（例如用一个“重新校准”按钮）。",
    "你需要一台真正的手机或平板：用 **{N:Jouer}** 来试。"]]]],
  ["h2", "怎样用按钮代替摇杆来移动主角？", "commandes-boutons"],
  ["bloc", [["ol", [
    "放好你的按钮：**{N:Ajouter}** → **{N:Interactifs}** → **{N:Bouton d'action}**（或者任何一张图片）。给它们起清楚的名字：左、右、跳……",
    "点主角 → **{N:⚙ Comportement de l'objet}** → **{N:Commandes}**：**{N:Boutons}**。",
    "每一行选一个对象：**{N:Bouton gauche}**、**{N:Bouton droite}**；俯视的主角或会爬的主角，还要选 **{N:Bouton haut}** 和 **{N:Bouton bas}**；平台游戏的主角，还要选 **{N:Bouton pour sauter}**。",
    "在游戏里，只要手指按在按钮上，主角就会一直走。同时用好几根手指也可以。"]]]],
  ["h2", "碰撞区域（“{N:Où il se cogne}”）是做什么用的？", "zone-contact"],
  ["bloc", [["ul", [
    "它是对象会撞到墙、会碰到别的对象的那一部分（**{N:Quand un objet touche un tag}** 也用它）。",
    "**{N:Tout l'objet}**：整张图片。**{N:Sur mesure}**：你自己设的一个长方形，比图片小。",
    "在哪里：**{N:④ ZONE DE CONTACT}** 部分，**{N:Où il se cogne}** 那一行 → **{N:Sur mesure}**，然后是 **{N:Largeur de la zone}**、**{N:Hauteur de la zone}**、**{N:Décalage X de la zone}**、**{N:Décalage Y de la zone}**。你也可以直接拖动对象上的小把手。",
    "当图片周围有空白、头发或一把剑时很有用：不然主角会卡住，或者离得很远就被打到。"]]]],
  ["h2", "怎样选择自己播放的动画？", "animations-auto"],
  ["bloc", [["ul", [
    "对 **{N:Personnage de plateforme}** 或 **{N:Personnage vu de dessus}**：在 **{N:ANIMATIONS JOUÉES TOUTES SEULES}** 部分，把 **{N:Animations automatiques}** 那一行设为 **{N:oui}**。",
    "Yop2D 会按名字找到每个动画：“walk”（或 marche）、“idle”（repos）、“jump”（saut）、“climb”（grimpe）、“crouch”（accroupi）。有好几个角色？名字前面加上对象的名字：“hero_walk”。",
    "想换一个，就点那一行（**{N:Immobile}**、**{N:Marche}**、**{N:En l'air}**、**{N:Sur l'échelle}**、**{N:Bas au sol}**），再选动画。**{N:Vitesse des animations}** 设置它们的速度。",
    "设为 **{N:non}** 时，你自己用 **{N:Jouer l'animation}** 节点来选。一步一步来：[跟着动作变的动画](guide:faire-animations)。"]]]],
  ["h2", "“{N:La vitesse suit une variable (en %)}”是做什么用的？", "vitesse-variable"],
  ["bloc", [["ul", [
    "对象的速度跟着一个变量走，用百分比表示：100 = 你设的速度，50 = 慢一半，0 = 不动了，200 = 快一倍。",
    "在哪里：在 **{N:Vitesse}** 下面，**{N:La vitesse suit une variable (en %)}** 那一行 → 选你的变量。要先创建它（比如 **energy**，初始值 100）。",
    "然后让你的节点去改这个变量：在泥里，**{N:Modifier une variable}** energy = 50；拿到奖励时，150。请看 [创建和使用变量](guide:faire-variable)。"]]]],
  ["h2", "“{N:Emporte ce qui est posé dessus}”是做什么用的？", "emporte"],
  ["bloc", [["ul", [
    "给你自己去移动的 **{N:Sol / mur}** 用：站在上面的主角会跟着它一起动，而不是留在原地掉下去。",
    "在哪里：**{N:Sol / mur}**，然后勾选 **{N:Emporte ce qui est posé dessus}**。",
    "用 **{N:Jouer le mouvement (étapes)}**（工具 **{N:Créer un mouvement}**）或 **{N:Suivre le parcours}**（工具 **{N:Créer un parcours}**）来移动这块地面。",
    "更简单的办法：**{N:Ascenseur (va et vient)}** 会自己动，而且本来就会带着站在上面的东西。"]]]],
  ["h2", "怎样在游戏中改变行为？", "changer-en-jeu"],
  ["bloc", [["ul", [
    "用 **{N:Changer le comportement}** 节点（分类 **{N:Mouvements & IA}**）。",
    "它可以改 **{N:Comment il bouge}**（从 **{N:Décor}** 到 **{N:Glissé avec le doigt}**，还有 **{N:Ascenseur (va et vient)}** 和 **{N:Physique réaliste}**）、**{N:Vitesse}**、**{N:Hauteur de saut}** 和梯子。**{N:(ne pas changer)}** 会保持原来的值。",
    "例子：玩家拉下一个拉杆 → 箱子变成 **{N:Tombe et rebondit}**，然后掉下来。",
    "它也能改主角的 **{N:Commandes}**：**{N:Joystick}**、**{N:Boutons}** 或 **{N:Aucune}**（这时由节点来控制主角）。想让速度慢慢变化：用 **{N:La vitesse suit une variable (en %)}**（见上面）。"]]]],
  ["h2", "方向（4 个、等距视角、左 / 右）是做什么用的？", "directions"],
  ["bloc", [["ul", [
    "这是 **{N:Personnage vu de dessus}** 的一个设置，在 **{N:Directions}** 那一行。主角总是可以往所有方向走：这个选择决定它用哪些**动画**。",
    "**{N:4 (haut bas gauche droite)}**：每个方向一个动画，比如“walk_up”、“walk_down”、“walk_left”、“walk_right”（还有“idle_up”……）。",
    "**{N:Vue iso}**：给菱形格子的地图用。4 个斜方向（“walk_ne”、“walk_nw”、“walk_se”、“walk_sw”），往上或往下走得慢一些，就像在菱形上一样。",
    "**{N:Gauche / droite}**：只有一个动画，往左走时会翻过来。一步一步来：[俯视视角的游戏](guide:faire-vue-dessus)。"]]]],
  ["h2", "怎样用 2 个摇杆做双人游戏？", "deux-joysticks"],
  ["bloc", [["ul", [
    "放 **2 个 {N:Joystick}**（一个在左，一个在右）和 **2 个主角**，例如 2 个 **{N:Personnage vu de dessus}**。",
    "点第 1 个摇杆 → 检查器 → **{N:Objet piloté}**：选择第 1 个主角。对第 2 个摇杆和第 2 个主角做同样的事。",
    "游戏中，每个玩家用自己的摇杆移动自己的主角。没有被任何摇杆选择的主角会跟随第一个空闲的摇杆。"]]]],
  ["tip", "速度和跳跃高度，请看 [改变跳跃高度](guide:faire-hauteur-saut) 和 [在哪里找到……？](guide:ou-trouver)。角色和它的操作：[关于角色的问题](guide:questions-personnage)。"]
 ]
}
