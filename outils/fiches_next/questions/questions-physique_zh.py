# questions-physique.py 的简体中文翻译（结构与 T["en"] 相同；{N:...} 保持原样）。
T = {
 "titre_page": "关于物理的问题（会掉、会滚、会碎的东西） | Yop2D Next",
 "description": "绳子、链子、会摆的门、小车、布偶人、抛出弧线、爆炸、会掉下来的画、重力、材质、重量、弹跳：Yop2D Next 的回答。",
 "h1": "关于物理的问题",
 "carte": ["物理", "绳子、门、小车、抛东西、爆炸、重力、材质……"],
 "blocs": [
  ["p", "关于 Yop2D Next 里**真实物理**的问题，每个都有简短的回答：会掉、会滚、会弹、会互相连在一起的东西。**粗体**的名字就是你在屏幕上看到的名字。"],
  ["tip", "这里几乎所有东西都需要 **{N:Physique réaliste}** 行为（检查器里的 **{N:⚙ Comportement de l'objet}** 按钮）。想选对行为：[该选哪种行为？](guide:faire-choisir-comportement)。"],
  ["h2", "怎样做一根绳子或一条链子？", "corde-chaine"],
  ["bloc", [["ol", [
   "挂着的东西（一盏灯笼、一个箱子）：**{N:Physique réaliste}**，类型 **{N:Normal (tombe, est poussé)}**。挂钩：上面的一个小对象；它可以没有物理，它不会动。",
   "**{N:Au démarrage}** → **{N:Relier deux objets}**：对象 A = 灯笼，**{N:Objet B}** = 挂钩，**{N:Sorte de liaison}**“绳子”，再把“显示绳子”设为是，就能看到它。",
   "把“手指可以剪断”设为是：玩家用手指划过绳子就能把它剪断，并且会触发 **{N:Quand une corde est coupée}** 事件。想用节点剪断：用 **{N:Couper une liaison}**。",
   "会弯的链子：好几节 **{N:Physique réaliste}** 的链环，每一节都用“铰链”连到前一节上。",
   "在 3D 里：用 **{N:Attacher deux objets (3D)}**，选 **{N:Rotule (pendule, chaîne)}**。"]]]],
  ["h2", "怎样做一扇会摆的门或一座吊桥？", "porte-pont-levis"],
  ["bloc", [["ol", [
   "门（或桥板）：**{N:Physique réaliste}**，类型 **{N:Normal (tombe, est poussé)}**。",
   "**{N:Au démarrage}** → **{N:Relier deux objets}**：对象 A = 门，**{N:Objet B}** 空着（它挂在场景上），**{N:Sorte de liaison}**“铰链”，对象 A 的点选**左边**（合页那一边；吊桥选**下面**）。给这个连接起个名字，比如 **bridge**。",
   "下限和上限，用度数表示：它能转多少（比如 0 和 90，就是转四分之一圈）。",
   "想把桥升起来：用 **{N:Régler une liaison}**（连接 **bridge**，马达：速度 **45**；**0** 就停下）。从上面看的门不能掉下去：**{N:Gravité de cet objet}** = **{N:Aucune (flotte)}**。",
   "在 3D 里：用 **{N:Attacher deux objets (3D)}**，选 **{N:Charnière verticale (porte)}** 或 **{N:Charnière couchée (pont-levis, balançoire)}**。这个对象需要 **{N:Objet physique (tombe, roule, rebondit)}** 行为。"]]]],
  ["h2", "怎样做一辆小车或一个布偶人？", "voiture-pantin"],
  ["bloc", [["ol", [
   "点 **{N:Ajouter}** → **{N:Outils}** → **{N:Créer un corps}**，再起个名字（比如 **car**）。",
   "用 **＋** 按钮加上各个部分（一张图片或一个形状），像画画一样摆好：车身和两个轮子，或者布偶人的头、胸、手臂和腿。",
   "选 **{N:Relier}**，点两个部分，然后在右边设置 **{N:Sorte de liaison}**。小车：**{N:Roue}**，加上 **{N:Moteur}** 和它的 **{N:Vitesse du moteur}**。布偶人：每个手肘和每个膝盖放一个 **{N:Charnière}**。",
   "点 **{N:Essayer}** 看它掉下来和滚动，然后点 **{N:Poser dans la scène}**。在游戏中，**{N:Poser un corps (pantin, voiture…)}** 节点可以再放一个。",
   "想在游戏中启动或停止马达：用 **{N:Régler une liaison}**，名字填 **{N:Nom pour les nœuds :}** 那一行写的名字。想让玩家自己造车？用 **{N:Assembler les pièces}** 节点。"]]]],
  ["h2", "怎样把一个东西抛出一条弧线（像愤怒的小鸟那样）？", "lancer-en-cloche"],
  ["bloc", [["ol", [
   "小鸟和箱子：**{N:Physique réaliste}**，类型 **{N:Normal (tombe, est poussé)}**。地面：**{N:Sol / mur}**。",
   "一个 **Throw** 按钮（**{N:Bouton avec texte}**）：**{N:Au clic sur un objet}**（**Throw**）→ **{N:Lancer (angle et vitesse)}**（对象 **bird**，角度 **-45**，起始速度 **1500**）。",
   "剩下的交给重力：小鸟会飞出一条弧线，把箱子撞倒。角度 0 = 向右，-90 = 向上。速度越大 = 飞得越远。",
   "想让玩家用手指拖动东西：**{N:Doigt appuyé}** → **{N:Saisir avec le doigt (physique)}**。",
   "在 3D 里：**{N:Lancer en cloche (3D)}** 能让东西正好落在目标上。"]]]],
  ["h2", "怎样做一个能把箱子炸飞的爆炸？", "explosion-caisses"],
  ["bloc", [["ul", [
   "箱子要有 **{N:Physique réaliste}** 行为：只有这些对象会被炸飞。",
   "**{N:Au clic sur un objet}**（**bomb**）→ **{N:Explosion (souffle physique)}**（对象 **bomb**，半径 **400**，力度 **1500**）→ **{N:Effet de particules}**（爆炸模板）→ **{N:Détruire un objet}**（**bomb**）。",
   "箱子离中心越近，被抛得越用力，还会转起来。这个节点什么都不会销毁：是 **{N:Détruire un objet}** 让炸弹消失的。",
   "在 3D 里：用 **{N:Souffle d'explosion (3D)}**。看得见的爆炸（粒子、震动）：[怎样做一个爆炸？](guide:faire-explosion)。"]]]],
  ["h2", "怎样用手指画一条线，让它变成一个东西？", "dessin-objet"],
  ["bloc", [["ul", [
   "**{N:Au démarrage}** → **{N:Dessiner au doigt}**（墨水 **2500**）。手指一松开，这条线就变成一个真正的物理对象，会掉下来、会滚。",
   "把“画好的线……”设置设为“留在原地（固定）”：这条线就变成一座不会动的桥或一堵墙。",
   "一条线画完时：用 **{N:Quand un dessin est terminé}** 事件，对象选“# dessin”（画的标签）。画出来的线就是相关的对象。如果列表里还没有“# dessin”，点 **＋ {N:Écrire un tag…}**（最后一行），写上 **dessin**。",
   "剩下的墨水（百分比）在 **encre** 变量里：**{N:À chaque image}** → **{N:Modifier un texte}** `=encre`。想收起铅笔：用 **{N:Dessiner au doigt}**，选“停止画画”。"]]]],
  ["h2", "怎样设置整个关卡的重力（在月球上）？", "gravite-niveau"],
  ["bloc", [["ul", [
   "**{N:Au démarrage}** → **{N:Régler le monde physique}**：向下的重力设为 **20** %，就是在月球上（100 = 正常，0 = 太空，负数 = 所有东西往上掉）。向右的重力就像一直在吹的风。",
   "它对 **{N:Physique réaliste}** 对象有效，也对 **{N:⚙ Comportement de l'objet}** 里的主角和会掉落的对象有效（**{N:Tombe et rebondit}**、**{N:Personnage de plateforme}**……），它们还会保留自己的 **{N:Gravité}** 设置（**{N:Légère}**……）。风（向右的重力）和精度只对 **{N:Physique réaliste}** 有效。",
   "只想让一个东西飘起来（一个气球）：在 **{N:Physique réaliste}** 的设置里，**{N:Gravité de cet objet}** = **{N:Aucune (flotte)}**。",
   "在 3D 里：用 **{N:Gravité (3D)}**（30 % = 在月球上）。想让平台游戏的主角跳得更高：[怎样改变跳跃高度？](guide:faire-hauteur-saut)。"]]]],
  ["h2", "材质、重量、弹跳和抓地力是做什么用的？", "matiere-poids-rebond"],
  ["bloc", [["ul", [
   "它们是 **{N:Physique réaliste}** 的设置，在 **{N:⚙ Comportement de l'objet}** → **{N:② SES RÉGLAGES}** 里。",
   "**{N:Matière}** 一下子设好所有东西：**{N:Bois}**、**{N:Pierre}**、**{N:Métal}**（很重）、**{N:Caoutchouc}**（弹得很高）、**{N:Ballon}**（又轻又会弹）、**{N:Glace}**（会滑）、**{N:Plume}**（很轻，会被空气减慢）。",
   "**{N:Poids}**：重的东西能推动轻的东西，自己却很难被推动。**{N:Rebond}**：从完全不弹到弹得很高（一个球）。",
   "**{N:Accroche au sol}**：**{N:Glisse}** = 像在冰上一样（冰球）；**{N:Accroche}** = 它很快就停下（轮胎）。**{N:Freinage de l'air}** 会让对象在空中慢下来。",
   "想在游戏中改变它们：用 **{N:Régler un objet physique}** 节点（3D 里：**{N:Régler un objet physique (3D)}**）。"]]]],
  ["h2", "“非常快的对象（永远不会穿过薄墙）”是做什么用的？", "objet-tres-rapide"],
  ["bloc", [["ul", [
   "一个非常快的东西（子弹、箭）可能在游戏的两帧之间跳过一堵薄墙：它就穿过去了。",
   "在 **{N:Physique réaliste}** 的设置里勾选 **{N:Objet très rapide (ne traverse jamais un mur fin)}**：Yop2D 会检查整条路，墙就能挡住它。",
   "只给很快的东西勾选：它会让手机多干一点活。这个勾选框只有 **{N:Normal (tombe, est poussé)}** 类型才有。",
   "想一次设置所有对象：用 **{N:Régler le monde physique}**，精度选“高”。"]]]],
  ["tip", "什么都不动？检查一下类型：**{N:Fixe (sol, mur, support)}** 永远不会动，**{N:Normal (tombe, est poussé)}** 会掉下来，也能被推动。也请看 [我的游戏不能用](guide:depannage)。"]
 ]
}
