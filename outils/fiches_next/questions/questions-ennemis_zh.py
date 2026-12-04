# questions-ennemis.py 的简体中文翻译（结构与 T["en"] 相同；{N:...} 保持原样）。
T = {
 "titre_page": "关于敌人和战斗的问题 | Yop2D Next",
 "description": "掉一条命、跳到敌人头上、会射击、会逃跑或沿路线走的敌人、追踪导弹、Boss、格斗游戏、塔防：Yop2D Next 的回答。",
 "h1": "关于敌人和战斗的问题",
 "carte": ["敌人和战斗", "掉命、会射击的敌人、Boss、格斗、塔防……"],
 "blocs": [
  ["p", "关于 Yop2D Next 里**敌人**、**射击**和**战斗**的问题，每个都有简短的回答。**粗体**的名字就是你在屏幕上看到的名字。"],
  ["tip", "有看不懂的词？请看 [Yop2D 词汇表](guide:glossaire)。"],
  ["h2", "敌人碰到主角时，怎样掉一条命？", "perdre-vie-ennemi"],
  ["bloc", [["ul", [
   "创建一个游戏变量 **lives**（**{N:Nouvelle variable}** 按钮，初始值 3），再给你的敌人加上 **enemy** 标签（检查器里的 **{N:Tag (famille d'objets)}** 那一行）。",
   "节点：**{N:Quand un objet touche un tag}**（对象 **hero**，标签 **enemy**）→ **{N:Ajouter à une variable}**（**lives**，**-1**）→ **{N:Clignoter}**（对象 **hero**，时长 **1500**）。",
   "每次碰到，这个事件只会触发一次：就算主角一直贴着敌人，也只会掉一条命，不会把命全掉光。",
   "在 3D 里，追着主角的敌人靠近时会自己攻击：用 **{N:Quand un ennemi attaque}** 事件。",
   "完整的做法，包括命数文字和游戏结束：[怎样有 3 条命？](guide:faire-vies)。"]]]],
  ["h2", "怎样跳到敌人头上把它消灭？", "sauter-sur-ennemi"],
  ["bloc", [["ol", [
   "主角是 **{N:Personnage de plateforme}** 行为。敌人有 **enemy** 标签（比如一个 **{N:Patrouille (va-et-vient)}** 的敌人）。",
   "**{N:Quand un objet touche un tag}**：对象 **hero**，标签 **enemy**，**{N:Côté touché}** =“对象的底部（站在东西上）”。只有主角的底部碰到敌人时，事件才会触发。",
   "然后：**{N:Détruire un objet}**（对象 = **{N:L'objet impliqué (l'objet touché)}**，也就是被踩扁的敌人）→ **{N:Impulsion (saut)}**（对象 **hero**，力度 **-12**）：主角会弹起来。",
   "想在敌人从侧面碰到你时掉一条命：再加两个 **{N:Quand un objet touche un tag}**，一个用左边，一个用右边。不要用“任何地方”：不然跳到它头上也会掉命。"]]]],
  ["h2", "怎样让敌人自己射击？", "ennemi-qui-tire"],
  ["bloc", [["ol", [
   "子弹模板：一个名叫 **enemy_shot** 的小对象，带 **enemy_shot** 标签。把它放在屏幕外面，并取消勾选 **{N:Visible en jeu}**：每次射击，Yop2D 都会复制一个。",
   "**{N:Au démarrage}** → **{N:Répéter}**（每 **2** 秒，次数 **0** = 一直重复）。",
   "“每一次”出口 → **{N:Tirer un objet}**：对象 A **enemy**，**{N:Objet B}** **hero**，模板名 **enemy_shot**，**{N:Direction}**“朝向一个对象（在对象 B 里选）”。子弹会飞向主角。",
   "子弹碰到主角时：**{N:Quand un objet touche un tag}**（**hero**，**enemy_shot**）→ **{N:Détruire un objet}**（相关的对象：子弹）→ **{N:Ajouter à une variable}**（**lives**，**-1**）。",
   "有好几个敌人？在 **{N:Tirer un objet}** 里，对象 A 选“# enemy”：带这个标签的每个对象都会射击。更多细节：[怎样发射子弹？](guide:faire-tirer)。"]]]],
  ["h2", "怎样做一个会逃跑的敌人？", "ennemi-qui-fuit"],
  ["bloc", [["ul", [
   "**{N:Au démarrage}** → **{N:Fuir un objet}**：对象 A = 逃跑的那个（一只小鸡），**{N:Objet B}** = 主角，速度 **3**。",
   "它会自己一直躲开主角，碰到墙会停下。",
   "为了不让它跑出屏幕：用 **{N:Garder dans l'écran}**。想让它停下（被抓到了）：用 **{N:Arrêter l'objet}**。",
   "反过来，追着你跑的敌人：用 **{N:Poursuivre un objet}**（请看 [追着主角的敌人](guide:faire-poursuite)）。"]]]],
  ["h2", "怎样做一个会在迷宫里找路的敌人？", "ennemi-labyrinthe"],
  ["bloc", [["ul", [
   "**{N:Au démarrage}** → **{N:Aller vers un objet (chemin)}**：对象 A = 幽灵，**{N:Objet B}** = 主角。一次就够了：主角移动时，路线会重新算。",
   "它会自己一格一格找出最短的路，并绕过墙：**{N:Sol / mur}** 对象和瓦片场景里的 **{N:Tuiles solides}**。",
   "碰到主角时，会走“到达”出口。斜着走 = 是：它也会斜着移动。想让它停下：用 **{N:Arrêter le chemin}**。",
   "想去一个确定的地点（不是朝一个对象）：用 **{N:Aller à un point (chemin)}**。"]]]],
  ["h2", "怎样让敌人沿着一条路线走？", "ennemi-suit-chemin"],
  ["bloc", [["ol", [
   "点 **{N:Ajouter}** → **{N:Outils}** → **{N:Créer un parcours}**。填一个 **{N:Nom du parcours}**（比如 **road**）。",
   "用 **{N:Poser des points}**，在场景里一个点一个点地点，从起点点到终点。▶ **{N:Voir passer}** 会显示路线。一个点有好几个出口，就是一个岔路口。",
   "在 Blueprint 里：**{N:Au démarrage}** → **{N:Suivre le parcours}**（对象 = 敌人，路线 **road**，速度 **150**）。它会被放到起点，然后一个点一个点地走。",
   "走到路线终点时，会走“到达终点”出口。想早点让它停下：用 **{N:Arrêter le parcours}**。3D 里：用 **{N:Suivre un parcours (3D)}**。",
   "只需要简单地来回走？请看 [来回走的敌人](guide:faire-patrouille)。"]]]],
  ["h2", "怎样做一个会追着目标飞的导弹？", "missile-guide"],
  ["bloc", [["ul", [
   "模板：一个藏起来的对象，名叫 **missile**，放在屏幕外面，图片朝**右**。给它加上 **missile** 标签。",
   "**{N:Lancer un missile guidé (courbe)}**：对象 A = 发射的那个，**{N:Objet B}** = 目标，模板名 **missile**。导弹先直着飞，然后一点一点转向目标：飞出一条真正的弧线。",
   "转弯小（2）= 弧线很大；转弯大（8）= 它转得很急。到了它的寿命结束时，如果什么都没打中，它会自己爆炸。",
   "导弹碰到东西时什么都不会做：加上 **{N:Quand un objet touche un tag}**（目标，标签 **missile**）→ **{N:Détruire un objet}**（相关的对象）→ 掉一条命。"]]]],
  ["h2", "怎样做一个有血条的 Boss？", "boss-barre-vie"],
  ["bloc", [["ol", [
   "Boss 名叫 **boss**。血条：**{N:Ajouter}** → **{N:Interface (HUD)}** → **{N:Barre de progression}**，名叫 **boss_bar**，**{N:Valeur maxi}** 20，**{N:Valeur de départ}** 20。",
   "**{N:Au démarrage}** → **{N:Donner de la vie à l'objet}**（对象 **boss**，生命值 **20**）。",
   "**{N:Quand un objet touche un tag}**（对象 **boss**，标签 **bullet**）→ **{N:Détruire un objet}**（相关的对象：子弹）→ **{N:Infliger des dégâts}**（对象 **boss**，伤害 **1**）。",
   "“还活着”出口 → **{N:Définir la progression}**（对象 **boss_bar**，新进度 `=boss.vie`）。“没有生命了”出口：Boss 消失 → **{N:Changer de scène}**，去你的胜利画面。",
   "在 3D 里更短：在 Boss 的检查器里，**{N:Vie}** 部分，设置 **{N:Points de vie (0 = aucun)}**，并把 **{N:Au-dessus de lui (pendant le jeu)}** 设为 **{N:Barre de vie}**。然后用 **{N:Enlever des points de vie}** 和 **{N:Quand un objet n'a plus de vie}** 事件。"]]]],
  ["h2", "怎样朝屏幕上我点的地方射击？", "tirer-vers-doigt"],
  ["bloc", [["ul", [
   "**{N:Fin de clic}** → **{N:Tirer un objet}**：对象 A **hero**，模板名 **bullet**，**{N:Direction}**“朝向手指（点屏幕的地方）”。",
   "子弹从主角飞向最后点的地方。按在摇杆上的手指不算：你可以一边移动一边瞄准。",
   "3D 里也能用：子弹会平着飞，飞向地面上被点的地方。",
   "子弹模板、速度、别的方向：[怎样发射子弹？](guide:faire-tirer)。"]]]],
  ["h2", "怎样做一个格斗游戏（出拳、攻击区域）？", "jeu-de-combat"],
  ["bloc", [["ol", [
   "对手有 **enemy** 标签。**{N:Au démarrage}** → **{N:Donner de la vie à l'objet}**（对象 **opponent**，生命值 **100**）。",
   "一个 **Punch** 按钮（**{N:Bouton avec texte}**）：**{N:Au clic sur un objet}**（**Punch**）→ **{N:Jouer l'animation}**（主角，它的攻击动画）→ **{N:Zone de coup (combat)}**（对象 **hero**）。",
   "区域的设置：被打的是 **enemy**，伤害 **0**（下一个节点负责扣生命）。把“在游戏中显示区域”设为是，就能看到它的大小并调整。这个区域会出现在主角前面，只在出拳的那一下出现。",
   "“打中了”出口 → **{N:Infliger des dégâts}**（对象 = 相关的对象，也就是被打中的对手；伤害 **10**）。“还活着” → **{N:Arrêt sur image (impact)}** 和 **{N:Jouer un son}**。“没有生命了” → 被打倒了：比如用 **{N:Changer de scène}**。",
   "对手会还手？在它身上做同样的事，用一个 **{N:Répéter}** 来启动，被打的选主角的标签（也要给主角生命）。"]]]],
  ["h2", "怎样做一个塔防游戏？", "tower-defense"],
  ["bloc", [["ol", [
   "敌人的路线：**{N:Ajouter}** → **{N:Outils}** → **{N:Créer un parcours}**，名叫 **road**（请看上面的“沿着一条路线走”）。",
   "屏幕外面放两个模板，取消勾选 **{N:Visible en jeu}**：**enemy**（标签 **enemy**）和 **bullet**（标签 **bullet**）。",
   "一波一波的敌人：**{N:Au démarrage}** → **{N:Répéter}**（每 2 秒）→ **{N:Faire apparaître une copie sur un objet}**（对象 A 和 **{N:Objet B}** = **enemy**）→ **{N:Suivre le parcours}**（相关的对象 = 复制出来的那个，**road**）。“到达终点”出口 → **{N:Ajouter à une variable}**（**lives**，**-1**）→ **{N:Détruire un objet}**（相关的对象）。",
   "一座塔：**{N:Au démarrage}** → **{N:Répéter}**（每 1 秒）→ **{N:Choisir une cible}**（对象 **tower**，标签 **enemy**，最近的那个，射程 **300** 像素）→“找到目标” → **{N:Tirer un objet}**（对象 A **tower**，**{N:Objet B}** = 相关的对象，模板 **bullet**，方向“朝向一个对象”）。塔从来不会瞄准隐藏的对象：屏幕外面的模板 **enemy** 不会被选中。",
   "子弹打中了：**{N:Quand un objet touche un tag}**（对象“# enemy”，标签 **bullet**）→ **{N:Détruire un objet}**（相关的对象：子弹）→ **{N:Détruire un objet}**（**{N:L'objet de l'événement}**：敌人）。"]]]],
  ["tip", "想让敌人自己出现，请看 [让敌人出现](guide:faire-apparitions)；主角的血条，请看 [做一个血条](guide:faire-barre-vie)。"]
 ]
}
