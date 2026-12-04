# questions-puzzles.py 的简体中文翻译（结构与 T["en"] 相同；{N:...} 保持原样）。
T = {
 "titre_page": "关于益智游戏、卡牌和回合制游戏的问题 | Yop2D Next",
 "description": "三消、记忆翻牌、卡牌游戏、连线、掷骰子、回合制游戏、电脑玩家、战争迷雾、六边形格子：Yop2D Next 里做好的节点。",
 "h1": "关于益智游戏、卡牌和回合制游戏的问题",
 "carte": ["益智、卡牌和回合制游戏", "三消、记忆翻牌、卡牌、骰子、策略……"],
 "blocs": [
  ["p", "Yop2D Next 有现成的节点，可以做益智游戏、卡牌游戏和策略游戏。**粗体**的名字就是你在屏幕上看到的名字。"],
  ["tip", "有看不懂的词？请看 [Yop2D 词汇表](guide:glossaire)。"],
  ["h2", "怎样做一个三消游戏（像 Candy Crush 那样）？", "aligner-3"],
  ["bloc", [["ol", [
   "放一个对象当棋盘（例如一个 **{N:Carré}**），再放几个模型对象：就是棋子（至少 3 个，每种颜色一个），放在屏幕外面。",
   "**{N:Au démarrage}** → **{N:Remplir la grille}**：对象 = 棋盘，填上列数和行数，再写上棋子的名字，用逗号隔开。开始时永远不会已经连成一排。",
   "**{N:Doigt appuyé}** → **{N:Jouer sur la grille (aligner 3)}**（对象 = 棋盘）。玩家交换两个相邻的棋子；连成一排的棋子会消失，其他的会掉下来。",
   "每消掉一个棋子，就会走一个出口（用来加分）；这一步走完时，会走另一个出口（用来数步数）。“洗牌”按钮：用 **{N:Mélanger la grille}**。"]]]],
  ["tip", "想看一个完整的游戏：**{N:Accueil}** → **{N:Exemples de jeux}** → “Candy match”。"],
  ["h2", "怎样做一个记忆翻牌游戏（找成对的牌）？", "memory"],
  ["bloc", [["ul", [
   "每张牌 = 一张图片（它的正面），标签是“carte”。在上面盖一张背面的图片，标签是“dos”，再把这张牌选为它的 **{N:Objet Parent}**（检查器的 **{N:Pour les nœuds (tag, parent)}** 部分）。",
   "**{N:Au démarrage}** → 对“# carte”用 **{N:Mélanger les places}**：牌会换位置，背面跟着它们走。",
   "对“# dos”用 **{N:Au clic sur un objet}** → **{N:Visibilité}**（被涉及的对象，否）：牌就翻过来了。然后用变量记住第一张牌，好和第二张牌比较。",
   "最简单的办法：打开做好的例子 **{N:Accueil}** → **{N:Exemples de jeux}** → “Memory cards”，看看它的 **{N:Blueprint}**。"]]]],
  ["h2", "怎样做卡牌游戏（扑克、抽牌、选牌）？", "jeu-cartes"],
  ["bloc", [["ul", [
   "每张牌 = 一张图片，带着牌堆的标签（“paquet”）。用 **{N:Modifier une statistique}** 给它**点数**（2 到 14，A 是 14）和**花色**（每种花色一个数字）。",
   "**{N:Piocher des cartes}** 会把玩家手里的牌补到你想要的张数，并把牌排成一排。",
   "**{N:Ranger les cartes}** 会把手里的牌重新排好；选中的牌（标签“choisie”）会稍微抬高一点。",
   "**{N:Combinaison de cartes (poker)}** 会看选中的牌，然后从对的出口出去：对子、三条、顺子、同花、葫芦……",
   "完整的例子：**{N:Exemples de jeux}** → “Aces and Jokers”。"]]]],
  ["h2", "怎样做一个“连线”游戏？", "relier-points"],
  ["bloc", [["ol", [
   "放一个对象当格子板（一个 **{N:Carré}**），在上面放点：**{N:Rond}** 形状，标签是“point”。两个**颜色一样**的点是一对。",
   "**{N:Doigt appuyé}** → **{N:Relier les points}**：对象 = 格子板，填上列数和行数。",
   "玩家从一个点拉一条线到和它一样的点，一格一格地拉。每连好一对，就会走一个出口；全部连好时，会走另一个出口（下一关！）。"]]]],
  ["tip", "完整的例子：**{N:Exemples de jeux}** → “Connect the Dots”。"],
  ["h2", "怎样掷骰子？", "lancer-de"],
  ["bloc", [["ol", [
   "创建一个变量“dice”（**{N:Nouvelle variable}**）。",
   "一个“掷”按钮：**{N:Au clic sur un objet}** → **{N:Modifier une variable}** “dice” = `=random(1, 6)`：从 1 到 6 的一个数字，包括 6。",
   "用 **{N:Modifier un texte}** = `=dice` 显示结果。",
   "想让棋子走这么多格：**{N:Répéter}**（次数 `=dice`）→ 每一次 → **{N:Déplacer le pion d'une case}**。"]]]],
  ["tip", "做好的模板：**{N:Accueil}** → **{N:Comment faire ?}** → “If / Else: roll a die”。"],
  ["h2", "怎样做回合制游戏（策略）？", "tour-par-tour"],
  ["bloc", [["ol", [
   "放一个 **{N:Décor en tuiles}**（地图）和你的单位：你的单位标签是“joueur”，其他的是“ennemi”。",
   "**{N:Au démarrage}** → 给每个单位用 **{N:Donner une fiche d'unité}**（生命、攻击、移动……），然后用 **{N:Passer au tour suivant}**（队伍“joueur,ennemi”）。",
   "点一个单位：**{N:Si c'est le tour de…}** “joueur” → **{N:Sélectionner l'objet}** → **{N:Montrer les cases accessibles}**。",
   "点地图：**{N:Si la case est accessible}** → **{N:Aller à la case (chemin)}**。然后 **{N:Attaquer}**、**{N:Marquer comme ayant joué}**，再 **{N:Passer au tour suivant}**。",
   "每个回合开始时，**{N:Quand un événement est appelé}** “tour_joueur” 或 “tour_ennemi” 会自己开始：就在那里让每个队伍行动。"]]]],
  ["tip", "这些节点都在 **{N:Tour par tour (stratégie)}** 分类里。一步一步的例子：**{N:Exemples de jeux}** → “Tactics tutorial”。"],
  ["h2", "怎样在回合制游戏里让电脑来玩？", "ordinateur-joue"],
  ["bloc", [["ul", [
   "在 **{N:Quand un événement est appelé}** “tour_ennemi” 里：给敌人单位用 **{N:Jouer comme un ordinateur (IA)}**，写上要瞄准的敌人的标签（“joueur”）。",
   "单位会自己选最好的格子并走过去。选它的风格：进攻、小心或防守。",
   "到了以后，被选中的目标会变成被涉及的对象：接上 **{N:Attaquer}**（单位攻击被涉及的对象），然后 **{N:Passer au tour suivant}**。",
   "单位需要一张卡（**{N:Donner une fiche d'unité}**）：电脑会用它的移动距离和攻击范围。"]]]],
  ["h2", "怎样做战争迷雾？", "brouillard"],
  ["bloc", [["ul", [
   "**{N:Mettre à jour le brouillard de guerre}**：你的队伍看不到的格子会变暗，藏起来的敌人会消失。",
   "写上你的队伍的标签（“joueur”）和要藏起来的敌人的标签（“ennemi”）。每个单位能看到周围 3 格（可以改）。",
   "每个回合开始时和每次移动后，都要再运行一次这个节点。",
   "**{N:Enlever le brouillard de guerre}** 会显示整张地图（例如游戏结束时）。"]]]],
  ["h2", "怎样给单位加属性（攻击、防御、弹药）？", "statistiques"],
  ["bloc", [["ul", [
   "**{N:Donner une fiche d'unité}**（放在 **{N:Au démarrage}** 下面）：生命、攻击、防御、移动和攻击范围。你可以在任何地方读取它们，例如 `=archer.attaque`。",
   "你自己的属性（弹药、魔法值、护甲……）：**{N:Modifier une statistique}** 可以加、减或者直接设置。它会自己被创建。",
   "检查它：用 **{N:Si la statistique…}**（例如射击前检查“弹药大于 0”）。",
   "**{N:Attaquer}** 会自己用这些卡：伤害 = 攻击者的攻击 减去 目标的防御。"]]]],
  ["h2", "怎样做六边形或等距（菱形）格子？", "hexagones"],
  ["bloc", [["ul", [
   "用 **{N:Décor en tuiles}**：点一下它，然后在检查器里 **{N:Configurer les tuiles}** → **{N:Forme des cases}**：**{N:Carrées}**、**{N:Hexagones (plat en haut)}**、**{N:Hexagones (pointe en haut)}** 或 **{N:Losanges (vue iso)}**。",
   "不用瓦片布景：**{N:Au démarrage}** → **{N:Forme de la grille (hexagones, isométrique)}**，然后自己放格子的图片。",
   "之后所有格子节点都会按选好的形状来：**{N:Montrer les cases accessibles}**、**{N:Aller à la case (chemin)}**、**{N:Déplacer le pion d'une case}**、**{N:Placer sur une case (colonne, ligne)}**……"]]]],
  ["tip", "找不到某个节点？在 **{N:Blueprint}** 里看看 **{N:Puzzles et cartes}** 和 **{N:Tour par tour (stratégie)}** 分类，或者读读 [我的游戏不能用](guide:depannage)。"]
 ]
}
