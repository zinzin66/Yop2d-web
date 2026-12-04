# ajouts_differences.py 的简体中文翻译（结构与 T["en"] 相同；{N:...} 保持原样）。
T = {
 "blocs": [
  ["h2", "{N:Au démarrage}、{N:À chaque image} 还是 {N:À chaque nouvelle scène}？", "demarrage-chaque-image"],
  ["bloc", [["ul", [
    "**{N:Au démarrage}**：场景开始时运行**一次**（在 **{N:Recommencer la scène}** 之后会再运行一次）。例如：分数归 0、音乐、摆好敌人。",
    "**{N:À chaque image}**：**不停地**运行，每秒大约 60 次。例如：跟着手指走的文字、检查是否 `vies <= 0`。千万不要在里面放声音、音乐或者创建对象。",
    "**{N:À chaque nouvelle scène}**：每次打开一个场景时运行，在 **HUD** 里也会运行，HUD 从一个场景到下一个场景一直开着。例如：在 HUD 里，每一关都把秒表归零。在普通场景里，用 **{N:Au démarrage}** 就够了。",
    "要每隔一段时间做一次（每 2 秒）：用 **{N:Répéter}**。"]]]],
  ["h2", "{N:Condition}、{N:Si une variable…} 还是 {N:Si / Sinon}？", "condition-si-variable-si-sinon"],
  ["bloc", [["ul", [
    "**{N:Si une variable…}**：最简单。你选变量，在列表里选比较方式（至少、至多、等于……），再选数字：什么都不用写。例如：如果 `vies` 至多为 0 → **真** → 输了。它只能比较数字。",
    '**{N:Condition}**：你自己**写**比较，公式能写的都能用：`score >= 10`、`player.x > 500`、`prenom = "Léa"`。输出有 **真**、**假** 和 **然后**（之后，两种情况都会走）。',
    "**{N:Si / Sinon}**：连着**两个**条件：第 1 个为真走 **如果**，否则第 2 个为真走 **否则如果**，都不是就走 **否则**。例如：按分数给金牌、银牌或铜牌。",
    "每个数字一个输出（1、2、3……），最多 6 种情况：用 **{N:Selon la valeur}**。"]]]],
  ["h2", "{N:Déplacer un objet}、{N:Glisser vers}、{N:Pousser un objet}、{N:Pousser selon un angle} 还是 {N:Pousser (force physique)}？", "deplacer-glisser-pousser"],
  ["bloc", [["ul", [
    "**{N:Déplacer un objet}**：把对象一下子**瞬移**到 X、Y。例如：把玩家放回起点。",
    "**{N:Glisser vers}**：在选好的时间里，把它**平滑地**带到 X、Y；后面的节点不会等它。例如：滑进屏幕的菜单。这两个都会穿过墙。",
    "**{N:Pousser un objet}**：让它移动**一小步**（把 X 和 Y 加到它的位置上）；角色碰到墙会停下。重复它（**{N:Doigt maintenu sur un objet}**、**{N:À chaque image}**）就能往前走。例如：屏幕上移动英雄的箭头按钮。",
    "**{N:Pousser selon un angle}**：把它朝一个方向**送出去**（0 = 右，90 = 下，180 = 左，270 = 上）：它会滑动、变慢，然后停下；碰到墙也会停。原本不会掉落的对象不会开始掉落。例如：把玩家斜着弹出去的弹簧。",
    "**{N:Pousser (force physique)}**：只用于 **{N:Physique réaliste}** 对象：真正的力。“一击”= 一下子推一把（踢一脚）；“持续推力”= 每一帧都要重复（火箭、风）。"]]]],
  ["h2", "{N:Arrêter l'objet}、{N:Stopper les mouvements} 还是 {N:Arrêter le mouvement}？", "arreter-stopper"],
  ["bloc", [["ul", [
    "**{N:Arrêter l'objet}**：马上去掉它的速度和推力，也会停下 **{N:Avancer en continu}**、**{N:Poursuivre un objet}** 和 **{N:Fuir un objet}**。例如：被冰冻魔法冻住的敌人。",
    "**{N:Stopper les mouvements}**：上面这些全部，**再加上** **{N:Aller vers un objet (chemin)}**、**{N:Faire tourner l'objet en continu}** 和 **{N:Jouer le mouvement (étapes)}**。最完整的一个。例如：输了的时候把一切都冻住。",
    "**{N:Arrêter le mouvement}**：**只**停下 **{N:Jouer le mouvement (étapes)}**（用 **{N:Créer un mouvement}** 做的动作）。例如：点一个按钮时，让移动的桥停下来。",
    "这三个都停不下 **{N:Suivre le parcours}**（用 **{N:Arrêter le parcours}**）和 **{N:Glisser vers}**。行为（摇杆、**{N:Patrouille (va-et-vient)}**……）会继续：要改它，用 **{N:Changer le comportement}**。"]]]],
  ["h2", "{N:Nombre aléatoire}（节点）、{N:Nombre au hasard}（绿线）还是 random()？", "nombre-aleatoire-hasard"],
  ["bloc", [["ul", [
    "**{N:Nombre aléatoire}**（**{N:Variables & Inventaire}** 类别）：把一个随机数放**进变量**的节点。例如：掷骰子，把 `random(1, 6)` 放进变量 `de`。",
    "`random(1, 6)`：可以写**在任何公式里**，前面加 = 号：`=random(1, 6)`。例如：金币的 X，`=random(0, 800)`。",
    "**{N:Nombre au hasard}**（**{N:Valeurs (fils verts)}** 类别）：一个绿色节点（一个值），用 **{N:Brancher une valeur}** 接到某个设置上，什么都不用写。每次都会重新抽一次。",
    "这三个都给出**整数**，两头的数都包括在内：`random(1, 6)` 会给出 1、2、3、4、5 或 6。"]]]],
  ["h2", "{N:Transparence}、{N:Fondu} 还是 {N:Fondu de l'écran}？", "transparence-fondu"],
  ["bloc", [["ul", [
    "**{N:Transparence}**：**一下子**改变对象的透明度（0 = 看不见，1 = 正常）。例如：0.5 的幽灵。",
    "**{N:Fondu}**：一样的效果，但在选好的时间里**慢慢地**变；后面的节点不会等它。例如：1 秒内消失的标题。",
    "**{N:Fondu de l'écran}**：**整个屏幕**慢慢变成一种颜色，或者再变回来；从一个场景到下一个场景都会继续。例如：两关之间变黑。",
    "用 **{N:Transparence}** 或 **{N:Fondu}** 变得看不见的对象**还是能被点到**：要真正藏起来，用 **{N:Visibilité}**。",
    "带形状的（圆、星星……）：用 **{N:Transition de l'écran (rond, étoile…)}** 或 **{N:Changer de scène avec transition}**。"]]]],
  ["h2", "{N:Objet Parent}、{N:Lier deux objets}、{N:Relier deux objets}（物理）还是 {N:Attacher deux objets (3D)}？", "parent-lier-relier-attacher"],
  ["bloc", [["ul", [
    "**{N:Objet Parent}**（检查器的 **{N:Pour les nœuds (tag, parent)}** 部分）：对象变成另一个对象的**子对象**，在编辑器里和游戏中都到处跟着它；父对象藏起来，它也会一起藏起来。也可以：在对象列表里长按它的名字，再把它拖到父对象上。例如：角色头上的帽子。",
    "**{N:Lier deux objets}**（**{N:Objets (créer, détruire, tirer)}** 类别）：一样的效果，但是在**游戏中**：对象 A 变成 B 的子对象（跟着 B 走，也跟着它转）。例如：英雄捡起一把剑，剑就跟着他走。要放开：**操作**设置选“分离：A 不再跟随任何对象”。",
    "**{N:Relier deux objets}**（**{N:Physique}** 类别）：真正的**物理**连接，2D 的（铰链、杆子、弹簧、绳子、轮子……），用在 **{N:Physique réaliste}** 对象之间：它们会摆动、拉扯、弹跳。例如：钟摆、木板桥。**{N:Couper une liaison}** 会把它断开。",
    "**{N:Attacher deux objets (3D)}**：同样的东西，但是在 **3D** 里（铰链、球形关节、弹簧、焊接），用在 3D 物理对象之间；**{N:Détacher (3D)}** 会把它们分开。例如：会摆动的门。要把东西拿在手里：用 **{N:Accrocher à une main (3D)}**。"]]]],
  ["h2", "{N:Mettre le jeu en pause}、{N:Vitesse du jeu (ralenti)} 还是 {N:Arrêt sur image (impact)}？", "pause-ralenti-arret"],
  ["bloc", [["ul", [
    "**{N:Mettre le jeu en pause}**：场景会停下（移动、计时器、音乐），直到 **{N:Reprendre le jeu}**（或者换场景）。暂停按钮要放在 HUD 里。例如：暂停菜单，请看 [暂停菜单](guide:faire-pause)。",
    "**{N:Vitesse du jeu (ralenti)}**：整个游戏变慢或变快（1 = 正常，0.5 = 慢动作，2 = 快一倍），并且**一直保持**，直到你再设回 1，或者换场景为止。例如：英雄跳过大魔王时的慢动作。",
    "**{N:Arrêt sur image (impact)}**：让（差不多）整个游戏定住**很短的一会儿**，然后游戏**自己**继续。例如：敌人爆炸时停 0.06 秒，让这一击更有力。"]]]],
  ["h2", "游戏变量、场景变量还是对象变量？", "variable-jeu-objet"],
  ["bloc", [["ul", [
    "**游戏变量**（**{N:VARIABLES DU JEU}**，或者节点设置里的 **{N:Nouvelle variable…}**）：整个游戏**只有一个值**，从一个场景到下一个场景都会保留。例如：`score`、`vies`。",
    "**场景变量**（**{N:Nouvelle variable}** → **{N:De cette scène}**）：只存在于这个场景中，**每次打开场景时都会恢复为初始值**。例如：这一关要打败的敌人数量。",
    "**对象的变量**：**每个对象都有自己的**，每个副本也有。例如：每个敌人的 `vie`（生命）。它要用节点来创建：**{N:Donner de la vie à l'objet}**（`vie`）、**{N:Modifier une statistique}**（名字随你取）或者 **{N:Donner les valeurs d'une ligne (tableau)}**。",
    "不用节点创建：点一下对象，然后在检查器的 **{N:Pour les nœuds (tag, parent)}** → **{N:VARIABLES DE L'OBJET}** → **{N:Ajouter une variable}**（名称、类型、初始值）。",
    "在公式里读取它：对象的名字、一个点，再加变量：`=ennemi.vie`，或者用 `=implique.vie` 表示相关对象（被碰到的对象）。",
    "要改它：用 **{N:Modifier une statistique}**；要检查它：用 **{N:Si la statistique…}**。也请看 [创建和使用变量](guide:faire-variable)。",
    "**{N:Ajouter à une variable}** 和 **{N:Modifier une variable}** 也能改它：在 **{N:Variable}** 列表里，从 **{N:Variables des objets (colonnes des tableaux…)}** 这一组中选它，并在 **{N:①  Sur quoi ?}** 里对准这个对象。"]]]],
  ["h2", "{N:Sauvegarder l'état} 还是 {N:Sauvegarder les variables dans un fichier}？", "sauvegarder-etat-fichier"],
  ["bloc", [["ul", [
    "**{N:Sauvegarder l'état}**：游戏中的一个**检查点**。它把场景里的对象和游戏变量记在内存里；**{N:Restaurer l'état}** 会把一切恢复成那一刻的样子。一次只有一个检查点，关掉游戏就全没了。例如：关卡中间的旗子。",
    "**{N:Sauvegarder les variables dans un fichier}**：把变量写**在手机上**：玩家再次打开游戏时，它们还在。**{N:Charger les variables depuis un fichier}** 会把它们取回来。对象的位置不会保留。例如：最高分、到达的关卡。",
    "怎么做：[保留分数（存档）](guide:faire-sauvegarde)。"]]]],
  ["h2", "{N:Tombe et rebondit} 还是 {N:Physique réaliste}？", "tombe-physique-realiste"],
  ["bloc", [["ul", [
    "**{N:Tombe et rebondit}**（在 **{N:⚙ Comportement de l'objet}** 里）：简单又轻巧。对象直直地往下掉，弹得高一点或低一点（**{N:Rebond}**、**{N:Gravité}**），落在 **{N:Sol / mur}** 对象上停下。它不会转，也不会滚。例如：掉下来的水果、弹跳的金币。",
    "**{N:Physique réaliste}**：和真实世界一样。对象会滚、会转、能叠起来、会推别的对象。设置：**{N:Type d'objet}**、**{N:Matière}**（木头、冰、橡胶……）、**{N:Poids}**、**{N:Rebond}**……例如：一堆倒塌的箱子。",
    "只有 **{N:Physique réaliste}** 对象能用 **{N:Relier deux objets}**、**{N:Pousser (force physique)}**、**{N:Explosion (souffle physique)}** 和 **{N:Au choc (physique)}**。"]]]],
 ]
}
