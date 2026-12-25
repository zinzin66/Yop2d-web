"""Page « Les bases avec les nœuds » (YopD), langue : zh. Mini fiches de quelques nœuds. Mise en forme : voir outils/generer_yopd.py ; recettes et images : recettes.py."""
TITRE = "用节点做基础功能"
MENU = "用节点做基础功能"
SOUS_TITRE = "迷你卡片：一张图、几个节点、它们的设置。就这么简单。"
DESCRIPTION = "YopD 新手迷你卡片：移动对象、跳跃、分数、生命、切换场景、播放声音……每张卡片都有已连接节点的图片和设置。"
DEPUIS = "**btn1**、**player**、**coin** 等名称只是示例：请使用你自己对象的名称。"
PIED = "YopD · 用节点做基础功能"
BLOCS = [
 ('ul', [
  "[用按钮移动对象](#deplacer-bouton)",
  "[按住时一直移动](#tenir)",
  "[用按钮跳跃](#sauter)",
  "[显示分数](#afficher-score)",
  "[捡金币](#ramasser)",
  "[失去一条命](#perdre-vie)",
  "[没有生命时重新开始](#recommencer)",
  "[分数到 10 时做某件事](#score-10)",
  "[切换场景](#changer-scene)",
  "[隐藏和显示对象](#cacher-montrer)",
  "[播放声音](#jouer-son)",
  "[等待，然后行动](#attendre)",
 ]),

 ('h2', "用按钮移动对象", 'deplacer-bouton'),
 ('p', "每次点按 **btn1**，**player** 就向右移动一米。"),
 ('img', 'bases/{langue}/deplacer_bouton.png', "{N:Au clic sur un objet} → {N:Déplacer de}"),
 ('ul', [
  "**{N:Au clic sur un objet}**：选择 **btn1**。",
  "**{N:Déplacer de}**：选择 **player**，**{N:X en plus}** = 1，**{N:Y en plus}** = 0。",
 ]),
 ('tip', "向左：X = -1。向上：X = 0，Y = 1。距离以米为单位：如果填 10，对象很快就会离开屏幕。"),

 ('h2', "按住时一直移动", 'tenir'),
 ('p', "手指按住 **btn1** 时，**player** 一直移动；松开手指就停下。"),
 ('img', 'bases/{langue}/tenir.png', "{N:Au clic sur un objet} → {N:Avancer} · {N:Fin de clic sur un objet} → {N:Arrêter}"),
 ('ul', [
  "**{N:Au clic sur un objet}**：选择 **btn1**。",
  "**{N:Avancer}**：选择 **player**，3 m/s。",
  "**{N:Fin de clic sur un objet}**：选择 **btn1**。",
  "**{N:Arrêter}**：选择 **player**。",
 ]),
 ('tip', "这是两条分开的小链。要向左移动，请填 -3。"),

 ('h2', "用按钮跳跃", 'sauter'),
 ('p', "每次点按 **btn1**，**player** 就跳一下。"),
 ('img', 'bases/{langue}/sauter.png', "{N:Au clic sur un objet} → {N:Sauter}"),
 ('ul', [
  "**先做**：**player** 的行为是 **{N:Tombe (gravité)}**，地面的行为是 **{N:Solide (ne bouge pas)}**。",
  "**{N:Au clic sur un objet}**：选择 **btn1**。",
  "**{N:Sauter}**：选择 **player**，2 m。",
 ]),
 ('tip', "使用 **{N:Personnage de plateforme}** [行为](guide:comportement) 时，跳跃按钮已经有了：不需要任何节点。"),

 ('h2', "显示分数", 'afficher-score'),
 ('p', "每次点按 **btn1** 加 1 分，屏幕上的文字会自动更新。"),
 ('img', 'bases/{langue}/afficher_score.png', "{N:Au clic sur un objet} → {N:Ajouter à variable}"),
 ('ul', [
  "**先做**：创建变量 **score**，它是从 0 开始的整数（[怎么做](guide:variables)）。",
  "**{N:Texte}**：放一个 **{N:Texte}** 对象，在里面写 `Score: {score}`。游戏中 `{score}` 会变成数字。这一步不需要节点！",
  "**{N:Au clic sur un objet}**：选择 **btn1**。",
  "**{N:Ajouter à variable}**：选择 **score**，**{N:Combien en plus}** = 1。",
 ]),
 ('tip', "所有变量都可以这样显示，例如 `Lives: {lives}`。"),

 ('h2', "捡金币", 'ramasser'),
 ('p', "**player** 碰到金币时，金币消失，分数加 1。这 3 个节点对所有金币都有效。"),
 ('img', 'bases/{langue}/ramasser.png', "{N:Quand touche un tag} → {N:Détruire} → {N:Ajouter à variable}"),
 ('ul', [
  "**先做**：在每枚金币的设置里，在 **{N:Tag}** 框中写 **coin**。这是多个对象共用的标签。",
  "**{N:Quand touche un tag}**：选择 **player**，**{N:Tag}** = **coin**。",
  "**{N:Détruire}**：选择 **{N:L'objet concerné}**。它就是刚刚被碰到的金币。",
  "**{N:Ajouter à variable}**：选择 **score**，**{N:Combien en plus}** = 1。",
 ]),
 ('tip', "想加声音，就在最后连接 **{N:Jouer un son}**。"),

 ('h2', "失去一条命", 'perdre-vie'),
 ('p', "**player** 碰到敌人时，失去一条命。"),
 ('img', 'bases/{langue}/perdre_vie.png', "{N:Quand touche un tag} → {N:Ajouter à variable}"),
 ('ul', [
  "**先做**：创建从 3 开始的变量 **lives**，并在每个敌人的 **{N:Tag}** 框中写 **enemy**。",
  "**{N:Quand touche un tag}**：选择 **player**，**{N:Tag}** = **enemy**。",
  "**{N:Ajouter à variable}**：选择 **lives**，**{N:Combien en plus}** = -1。",
 ]),
 ('tip', "想增加一条命，把 -1 换成 1 就行。"),

 ('h2', "没有生命时重新开始", 'recommencer'),
 ('p', "**lives** 一到 0，游戏就从头开始，生命全部恢复。"),
 ('img', 'bases/{langue}/recommencer.png', "{N:Variable changée} → {N:Si variable} → {N:Recommencer le jeu}"),
 ('ul', [
  "**{N:Variable changée}**：选择 **lives**。",
  "**{N:Si variable}**：选择 **lives**，**{N:est au plus}**，0。",
 ]),
 ('tip', "最后一个节点要连接到 **{N:oui}** 出口。这张卡片与“失去一条命”配合使用。"),

 ('h2', "分数到 10 时做某件事", 'score-10'),
 ('p', "**score** 一到 10，就显示一条消息。"),
 ('img', 'bases/{langue}/score_10.png', "{N:Variable changée} → {N:Si variable} → {N:Petit message}"),
 ('ul', [
  "**{N:Variable changée}**：选择 **score**。",
  "**{N:Si variable}**：选择 **score**，**{N:est égale à}**，10。",
  "**{N:Petit message}**：**{N:Le texte}** = **你赢了！**",
 ]),
 ('tip', "如果分数可能从 9 直接变成 12，请选择 **{N:est au moins}**，不要选 **{N:est égale à}**。最后一个节点要连接到 **{N:oui}** 出口。"),

 ('h2', "切换场景", 'changer-scene'),
 ('p', "点按 **btn1** 打开另一个场景。"),
 ('img', 'bases/{langue}/changer_scene.png', "{N:Au clic sur un objet} → {N:Aller à la scène}"),
 ('ul', [
  "**先做**：创建第二个场景。",
  "**{N:Au clic sur un objet}**：选择 **btn1**。",
  "**{N:Aller à la scène}**：选择 **Level 2**。",
 ]),
 ('tip', "想要更柔和的切换，请使用 **{N:Aller à la scène en fondu}** 节点。"),

 ('h2', "隐藏和显示对象", 'cacher-montrer'),
 ('p', "**btn1** 隐藏 **player**，**btn2** 让它再次出现。"),
 ('img', 'bases/{langue}/cacher_montrer.png', "{N:Au clic sur un objet} → {N:Cacher} · {N:Au clic sur un objet} → {N:Montrer}"),
 ('ul', [
  "**{N:Au clic sur un objet}**：选择 **btn1**。",
  "**{N:Cacher}**：选择 **player**。",
  "**{N:Au clic sur un objet}**：选择 **btn2**。",
  "**{N:Montrer}**：选择 **player**。",
 ]),
 ('tip', "用 **{N:Détruire}**，对象会永远消失。用 **{N:Cacher}**，它还可以回来。"),

 ('h2', "播放声音", 'jouer-son'),
 ('p', "每次点按 **btn1** 都会听到一个声音。"),
 ('img', 'bases/{langue}/jouer_son.png', "{N:Au clic sur un objet} → {N:Jouer un son}"),
 ('ul', [
  "**{N:Au clic sur un objet}**：选择 **btn1**。",
  "**{N:Jouer un son}**：选择 **{N:Pièce}**。",
 ]),
 ('tip', "你添加到项目里的声音也在同一个列表中。"),

 ('h2', "等待，然后行动", 'attendre'),
 ('p', "点按 **btn1** 2 秒后，**player** 消失。"),
 ('img', 'bases/{langue}/attendre.png', "{N:Au clic sur un objet} → {N:Attendre} → {N:Cacher}"),
 ('ul', [
  "**{N:Au clic sur un objet}**：选择 **btn1**。",
  "**{N:Attendre}**：2 s。",
  "**{N:Cacher}**：选择 **player**。",
 ]),
 ('tip', "等待期间，游戏的其他部分继续运行。"),
]
