"""Page « Les bases avec les nœuds » (YopNext), langue : zh. Mini fiches de quelques nœuds. Mise en forme : voir outils/generer_yopd.py ; recettes et images : recettes.py."""
TITRE = "用节点做基础功能"
MENU = "用节点做基础功能"
SOUS_TITRE = "迷你卡片：一张图、几个节点、它们的设置。就这么简单。"
DESCRIPTION = "YopNext 新手迷你卡片：移动对象、跳跃、分数、生命、切换场景、播放声音……每张卡片都有已连接节点的图片和设置。"
DEPUIS = "**btn1**、**player**、**coin** 等名称只是示例：请使用你自己对象的名称。"
PIED = "YopNext · 用节点做基础功能"
BLOCS = [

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
 ('tip', "在编辑器里快速切换场景：点一下上方的场景名称，再**连点两次**想要的场景。它会打开，窗口也会关闭。"),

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

 ('h2', "发射子弹", 'tirer'),
 ('p', "每次点击 **btn1**，**player** 就向前方发射一颗子弹。"),
 ('img', 'bases/{langue}/tirer.png', "{N:Au clic sur un objet} → {N:Tirer}"),
 ('ul', [
  "**先做**：把一个 **bullet** 对象放在屏幕外。它是模板：每次发射都会复制它。",
  "**{N:Au clic sur un objet}**：选择 **btn1**。",
  "**{N:Tirer}**：选择 **player**，**bullet**，8 m/s。",
 ]),
 ('tip', "在 **{N:Tirer}** 里，先选择谁来发射，再选择子弹。子弹飞出屏幕后会自动消失。"),

 ('h2', "用子弹消灭敌人", 'toucher-ennemi'),
 ('p', "子弹碰到敌人时，敌人消失。"),
 ('img', 'bases/{langue}/toucher_ennemi.png', "{N:Quand touche un tag} → {N:Détruire}"),
 ('ul', [
  "**先做**：在每个敌人的 **{N:Tag}** 框中写 **enemy**。",
  "**{N:Quand touche un tag}**：选择 **bullet**，**{N:Tous ses pareils}**，**{N:Tag}** = **enemy**。",
  "**{N:Détruire}**：选择 **{N:L'objet concerné}**。它就是刚刚被打中的敌人。",
 ]),
 ('tip', "这张卡片与“发射子弹”配合使用。想得分，就在最后连接 **{N:Ajouter à variable}**。"),

 ('h2', "追赶玩家的敌人", 'poursuivre'),
 ('p', "游戏一开始，敌人就朝 **player** 走去，并一直跟着它。"),
 ('img', 'bases/{langue}/poursuivre.png', "{N:Au démarrage} → {N:Poursuivre}"),
 ('ul', [
  "**{N:Poursuivre}**：选择 **enemy**，**player**，2 m/s。",
 ]),
 ('tip', "先选择谁来追，再选择追谁。为了给玩家机会，让敌人比玩家慢一些。"),

 ('h2', "让敌人不断出现", 'apparaitre'),
 ('p', "每隔 2 秒，就有一个新敌人从屏幕上方落下，每次位置都不同。"),
 ('img', 'bases/{langue}/apparaitre.png', "{N:Toutes les} → {N:Créer une copie à} · {N:Nombre au hasard}"),
 ('ul', [
  "**先做**：把一个 **enemy** 对象放在屏幕外，[行为](guide:comportement)设为 **{N:Tombe (gravité)}**。它是模板。",
  "**{N:Toutes les}**：2 s。",
  "**{N:Créer une copie à}**：选择 **enemy**，**{N:Y}** = 5。",
  "**{N:Nombre au hasard}**：**{N:De}** = -6，**{N:À}** = 6。把它的绿色菱形连接到 **{N:X}** 框。",
 ]),
 ('tip', "绿色节点每次给出不同的数字。如果想让敌人总在同一个位置出现，就去掉它，在 **{N:X}** 里写一个数字。"),

 ('h2', "点击物体让它消失", 'toucher-detruire'),
 ('p', "点击气球：它消失，得 1 分。"),
 ('img', 'bases/{langue}/toucher_detruire.png', "{N:Au clic sur un objet} → {N:Détruire} → {N:Ajouter à variable}"),
 ('ul', [
  "**{N:Au clic sur un objet}**：选择 **balloon**。",
  "**{N:Détruire}**：选择 **balloon**。",
  "**{N:Ajouter à variable}**：选择 **score**，**{N:Combien en plus}** = 1。",
 ]),
 ('tip', "物体可以像按钮一样点击：不用在上面放按钮。"),

 ('h2', "用钥匙开门", 'cle-porte'),
 ('p', "**player** 碰到钥匙时，钥匙和门都消失。可以通过了！"),
 ('img', 'bases/{langue}/cle_porte.png', "{N:Quand se touchent} → {N:Détruire} → {N:Détruire}"),
 ('ul', [
  "**先做**：门的行为是 **{N:Solide (ne bouge pas)}**：它挡住去路。",
  "**{N:Quand se touchent}**：选择 **player**，**key**。",
  "**{N:Détruire}**：选择 **key**。",
  "**{N:Détruire}**：选择 **door**。",
 ]),
 ('tip', "想要开门声，就在最后连接 **{N:Jouer un son}**。"),

 ('h2', "知道什么时候进入一个区域", 'zone'),
 ('p', "区域是一个**游戏中看不见**的矩形。**player** 进入时触发一件事，离开时触发另一件事：提示、门、陷阱、终点……"),
 ('img', 'bases/{langue}/zone_scene.png', "在编辑器里能看到区域：就是被选中的绿色矩形。"),
 ('img', 'bases/{langue}/zone.png', "{N:Quand se touchent} → {N:Petit message} · {N:Ne se touchent plus} → {N:Petit message}"),
 ('ul', [
  "**先做**：点 **{N:+ Ajouter...}** → **{N:Zone}**。放到想要的位置，再拉动控制点把它放大。",
  "**{N:Quand se touchent}**：选择 **player**，**{N:Zone}**。",
  "**{N:Petit message}**：**{N:Le texte}** = **你好！**",
  "**{N:Ne se touchent plus}**：选择 **player**，**{N:Zone}**。",
  "**{N:Petit message}**：**{N:Le texte}** = **再见！**",
 ]),
 ('img', 'bases/{langue}/zone_jeu.png', "游戏中它看不见，但 **player** 确实在里面：提示出现了。这里加上的虚线标出了它的位置。"),
 ('tip', "不用提示也行，可以连接任何节点：**{N:Détruire}**、**{N:Jouer un son}**、**{N:Aller à la scène}**……"),
 ('tip', "区域不会挡住 **player**：它会直接穿过。想做一面看不见的墙，就选择[行为](guide:comportement) **{N:Solide (ne bouge pas)}**。另外不要旋转区域：旋转后，它仍然按没有旋转的样子来检测。"),

 ('h2', "掉下去就回到起点", 'tomber'),
 ('p', "如果 **player** 掉进洞里，就会回到开始时的位置。"),
 ('img', 'bases/{langue}/tomber.png', "{N:Tombe dans le vide} → {N:Remettre au départ}"),
 ('ul', [
  "**{N:Tombe dans le vide}**：选择 **player**。",
  "**{N:Remettre au départ}**：选择 **player**。",
 ]),
 ('tip', "想同时失去一条命，就在最后连接 **{N:Ajouter à variable}**，使用 **lives** 和 -1。"),

 ('h2', "摄像机跟随玩家", 'camera-suit'),
 ('p', "画面随着 **player** 移动：你的关卡可以比屏幕大得多。"),
 ('img', 'bases/{langue}/camera_suit.png', "{N:Au démarrage} → {N:La caméra suit}"),
 ('ul', [
  "**{N:La caméra suit}**：选择 **player**。",
 ]),
 ('tip', "在场景里放一些布景。背景是空的，就看不出摄像机在移动。"),

 ('h2', "倒计时", 'temps'),
 ('p', "时间每秒减 1，到 0 停止。"),
 ('img', 'bases/{langue}/temps.png', "{N:Toutes les} → {N:Si variable} → {N:Ajouter à variable}"),
 ('ul', [
  "**先做**：创建一个从 30 开始的变量 **time**，再放一个 **{N:Texte}** 对象，里面写 `Time: {time}`。",
  "**{N:Toutes les}**：1 s。",
  "**{N:Si variable}**：选择 **time**，**{N:est plus grande que}**，0。",
  "**{N:Ajouter à variable}**：选择 **time**，**{N:Combien en plus}** = -1。",
 ]),
 ('tip', "想在时间用完时做点什么，请用卡片[分数到 10 时做某件事](#score-10)，换成 **time** 和 0。最后一个节点要连接到 **{N:oui}** 出口。"),

 ('h2', "随机数字", 'hasard'),
 ('p', "每次点击 **btn1**，就像掷骰子一样抽出 1 到 6 的数字。"),
 ('img', 'bases/{langue}/hasard.png', "{N:Au clic sur un objet} → {N:Tirer au hasard}"),
 ('ul', [
  "**先做**：创建变量 **number**，再放一个 **{N:Texte}** 对象，里面写 `{number}`。",
  "**{N:Au clic sur un objet}**：选择 **btn1**。",
  "**{N:Tirer au hasard}**：选择 **number**，**{N:De}** = 1，**{N:À}** = 6。",
 ]),
 ('tip', "想要二分之一的机会，就抽 1 到 2 的数字。"),

 ('h2', "播放背景音乐", 'musique'),
 ('p', "音乐随游戏开始，并循环播放。"),
 ('img', 'bases/{langue}/musique.png', "{N:Au démarrage} → {N:Jouer une musique}"),
 ('ul', [
  "**先做**：在项目的 **{N:Assets}** 里添加一首音乐，或用[音乐工具](guide:musique)自己创作。",
  "**{N:Jouer une musique}**：选择 **game**。",
 ]),
 ('tip', "切换场景时音乐会继续。要停止：**{N:Arrêter la musique}**。"),

 ('h2', "关闭游戏后保留分数", 'garder-partie'),
 ('p', "每次分数变化都会保存，重新打开游戏时分数会恢复。"),
 ('img', 'bases/{langue}/garder_partie.png', "{N:Variable changée} → {N:Garder la partie} · {N:Au démarrage} → {N:Reprendre la partie}"),
 ('ul', [
  "**{N:Variable changée}**：选择 **score**。",
 ]),
 ('tip', "保存的是游戏的所有变量，不只是分数。想从零开始：**{N:Effacer la partie gardée}**。"),

 ('h2', "暂停游戏", 'pause'),
 ('p', "**btn1** 让一切停下，**btn2** 让游戏继续。"),
 ('img', 'bases/{langue}/pause.png', "{N:Au clic sur un objet} → {N:Pause du jeu} · {N:Au clic sur un objet} → {N:Pause du jeu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**：选择 **btn1**。",
  "**{N:Pause du jeu}**：选择 **{N:Mettre en pause}**。",
  "**{N:Au clic sur un objet}**：选择 **btn2**。",
  "**{N:Pause du jeu}**：选择 **{N:Reprendre}**。",
 ]),
 ('tip', "暂停时按钮仍然有效：所以才能继续游戏。"),

 ('h2', "让角色说话", 'dialogue'),
 ('p', "**player** 碰到 **friend** 时，屏幕下方出现一句话。"),
 ('img', 'bases/{langue}/dialogue.png', "{N:Quand se touchent} → {N:Dire}"),
 ('ul', [
  "**{N:Quand se touchent}**：选择 **player**，**friend**。",
  "**{N:Dire}**：**{N:Qui parle}** = **friend**，**{N:Le texte}** = **你好！**",
 ]),
 ('tip', "点击这句话就能关闭它。游戏在后面继续运行：想停下来，请再用卡片[暂停游戏](#pause)。"),

 ('h2', "更换物体的图片", 'changer-image'),
 ('p', "点击 **btn1**，**player** 就换成另一张图片。"),
 ('img', 'bases/{langue}/changer_image.png', "{N:Au clic sur un objet} → {N:Changer l'image}"),
 ('ul', [
  "**先做**：**player** 是一张图片，第二张图片 **happy** 也在项目的 **{N:Assets}** 里。",
  "**{N:Au clic sur un objet}**：选择 **btn1**。",
  "**{N:Changer l'image}**：选择 **player**，**{N:Nom de l'image}** = **happy**。",
 ]),
 ('tip', "图片名字要和 **{N:Assets}** 里的完全一样。"),

 ('h2', "放大物体", 'grandir'),
 ('p', "点击 **btn1**，**player** 在半秒内变成两倍大。"),
 ('img', 'bases/{langue}/grandir.png', "{N:Au clic sur un objet} → {N:Grandir en douceur}"),
 ('ul', [
  "**{N:Au clic sur un objet}**：选择 **btn1**。",
  "**{N:Grandir en douceur}**：选择 **player**，**{N:Taille}** = 2，**{N:Secondes}** = 0.5。",
 ]),
 ('tip', "恢复正常大小：1。缩小：0.5。"),

 ('h2', "跟随手指的物体", 'suivre-doigt'),
 ('p', "只要手指放在屏幕上，**player** 就朝手指移动。"),
 ('img', 'bases/{langue}/suivre_doigt.png', "{N:Au démarrage} → {N:Suivre le doigt}"),
 ('ul', [
  "**{N:Suivre le doigt}**：选择 **player**，10 m/s。",
 ]),
 ('tip', "抬起手指，它就停下。想让它完全不再跟随，就设为 0 m/s。"),

 ('h2', "来回移动的平台", 'aller-retour'),
 ('p', "游戏一开始，平台前进 3 米，再返回，然后重复。"),
 ('img', 'bases/{langue}/aller_retour.png', "{N:Au démarrage} → {N:Aller-retour}"),
 ('ul', [
  "**{N:Aller-retour}**：选择 **platform**，3 m。",
 ]),
 ('tip', "也可以用于巡逻的敌人。如果要载着玩家移动，最好用[行为](guide:comportement) **{N:Plateforme mobile}**：不需要任何节点。"),

 ('h2', "保留最高分", 'record'),
 ('p', "分数超过纪录时，纪录就变成这个分数。"),
 ('img', 'bases/{langue}/record.png', "{N:Variable changée} → {N:Si variable} → {N:Modifier variable} · {N:Valeur de variable}"),
 ('ul', [
  "**先做**：创建两个从 0 开始的变量：**score** 和 **record**。",
  "**{N:Variable changée}**：选择 **score**。",
  "**{N:Si variable}**：选择 **record**，**{N:est plus petite que}**。",
  "**{N:Modifier variable}**：选择 **record**。",
  "**{N:Valeur de variable}**：选择 **score**。把它的绿色菱形连接到两个框，如图所示。",
 ]),
 ('tip', "想在下次打开时找回纪录，请再用卡片[关闭游戏后保留分数](#garder-partie)，并做两处改动：选择 **record** 而不是 **score**；在 **{N:Reprendre la partie}** 后面连接 **{N:Modifier variable}**（**score**，0），让分数重新从 0 开始。"),

 ('h2', "让物体旋转", 'tourner'),
 ('p', "游戏一开始，轮子就不停地转动。"),
 ('img', 'bases/{langue}/tourner.png', "{N:Au démarrage} → {N:Tourner}"),
 ('ul', [
  "**{N:Tourner}**：选择 **wheel**，90 °/s。",
 ]),
 ('tip', "90 °/s 就是 4 秒转一圈。用 -90 就朝反方向转。"),

 ('h2', "让屏幕震动", 'trembler'),
 ('p', "**player** 碰到敌人时，屏幕震动，并听到撞击声。"),
 ('img', 'bases/{langue}/trembler.png', "{N:Quand touche un tag} → {N:Tremblement} → {N:Jouer un son}"),
 ('ul', [
  "**先做**：在每个敌人的 **{N:Tag}** 框中写 **enemy**。",
  "**{N:Quand touche un tag}**：选择 **player**，**{N:Tag}** = **enemy**。",
  "**{N:Tremblement}**：0.4 s。",
  "**{N:Jouer un son}**：选择 **{N:Coup}**。",
 ]),
 ('tip', "震动要短：不到半秒就够了。"),

 ('h2', "捡东西时冒出星星", 'etoiles'),
 ('p', "金币在一小阵星星中消失。"),
 ('img', 'bases/{langue}/etoiles.png', "{N:Quand touche un tag} → {N:Salve de particules} → {N:Détruire}"),
 ('ul', [
  "**先做**：在每枚金币的 **{N:Tag}** 框中写 **coin**。",
  "**{N:Quand touche un tag}**：选择 **player**，**{N:Tag}** = **coin**。",
  "**{N:Salve de particules}**：选择 **{N:L'objet concerné}**，**{N:Étoiles}**。",
  "**{N:Détruire}**：选择 **{N:L'objet concerné}**。它就是刚刚被碰到的金币。",
 ]),
 ('tip', "把 **{N:Détruire}** 放在最后。想加分，就在后面连接 **{N:Ajouter à variable}**。"),

 ('h2', "移动到指定位置", 'glisser'),
 ('p', "点击 **btn1**，**player** 在 1 秒内滑到一个点。"),
 ('img', 'bases/{langue}/glisser.png', "{N:Au clic sur un objet} → {N:Glisser vers un point}"),
 ('ul', [
  "**{N:Au clic sur un objet}**：选择 **btn1**。",
  "**{N:Glisser vers un point}**：选择 **player**，1 s，**{N:X}** = 4，**{N:Y}** = 1。",
 ]),
 ('tip', "X = 0、Y = 0 是场景的中心。想一下子到达，请用 **{N:Placer à}**。"),

 ('h2', "点击屏幕就跳", 'toucher-ecran'),
 ('p', "点击屏幕任何地方：**player** 就跳起来。"),
 ('img', 'bases/{langue}/toucher_ecran.png', "{N:Au toucher de l'écran} → {N:Sauter}"),
 ('ul', [
  "**先做**：**player** 的行为是 **{N:Tombe (gravité)}**，地面的行为是 **{N:Solide (ne bouge pas)}**。",
  "**{N:Sauter}**：选择 **player**，2 m。",
 ]),
 ('tip', "在手机上很方便：不需要按钮。"),

 ('h2', "用摇杆移动", 'joystick'),
 ('p', "玩家推动摇杆，**player** 就朝那个方向走。"),
 ('img', 'bases/{langue}/joystick.png', "{N:Au démarrage} → {N:Bouger au joystick}"),
 ('ul', [
  "**{N:Bouger au joystick}**：选择 **player**，4 m/s。",
 ]),
 ('tip', "游戏中摇杆会自动出现在屏幕上。想走得更快，就调高 m/s。"),

 ('h2', "不离开屏幕", 'rester-ecran'),
 ('p', "**player** 会被屏幕边缘挡住。"),
 ('img', 'bases/{langue}/rester_ecran.png', "{N:Au démarrage} → {N:Garder dans l'écran}"),
 ('ul', [
  "**{N:Garder dans l'écran}**：选择 **player**，**{N:Oui}**。",
 ]),
 ('tip', "想让它从另一边出来，请改用 **{N:Traverser l'écran}**。"),

 ('h2', "把物体放到正确的位置", 'poser'),
 ('p', "用手指拖动 **apple**。在 **basket** 上松开就赢了。"),
 ('img', 'bases/{langue}/poser.png', "{N:Quand on lâche un objet} → {N:Si se touchent} → {N:Petit message}"),
 ('ul', [
  "**先做**：**apple** 的行为是 **{N:Glissé au doigt}**，**{N:Gravité (0 = flotte)}** = 0，**{N:Freinage}** = 10：松手后它会停在原地。",
  "**{N:Quand on lâche un objet}**：选择 **apple**。",
  "**{N:Si se touchent}**：选择 **apple**，**basket**。",
  "**{N:Petit message}**：**{N:Le texte}** = **你赢了！**",
 ]),
 ('tip', "用 **{N:non}** 出口可以把物体放回原位：连接 **{N:Remettre au départ}**。"),

 ('h2', "更改文字", 'changer-texte'),
 ('p', "点击 **btn1**，屏幕上的文字就会改变。"),
 ('img', 'bases/{langue}/changer_texte.png', "{N:Au clic sur un objet} → {N:Modifier le texte}"),
 ('ul', [
  "**先做**：添加一个 **{N:Texte}** 物体，命名为 **text**。",
  "**{N:Au clic sur un objet}**：选择 **btn1**。",
  "**{N:Modifier le texte}**：选择 **text**，**{N:Le texte}** = **你好！**",
 ]),
 ('tip', "想显示变量，把它的名字写在花括号里，例如 `{score}`。"),

 ('h2', "被碰到时闪烁", 'clignoter'),
 ('p', "**player** 碰到敌人时，会闪烁 1 秒。"),
 ('img', 'bases/{langue}/clignoter.png', "{N:Quand touche un tag} → {N:Clignoter}"),
 ('ul', [
  "**先做**：在每个敌人的 **{N:Tag}** 框中写 **enemy**。",
  "**{N:Quand touche un tag}**：选择 **player**，**{N:Tag}** = **enemy**。",
  "**{N:Clignoter}**：选择 **player**，1 s。",
 ]),
 ('tip', "想同时失去一条命，请用卡片[失去一条命](#perdre-vie)，并在后面连接 **{N:Clignoter}**。"),

 ('h2', "能承受 3 次攻击的敌人", 'plusieurs-coups'),
 ('p', "每点击敌人一次，它就少一条命。第 3 次时它消失。"),
 ('img', 'bases/{langue}/plusieurs_coups.png', "{N:Au démarrage} → {N:Donner de la vie} · {N:Au clic sur un objet} → {N:Enlever de la vie} · {N:Quand n'a plus de vie} → {N:Détruire}"),
 ('ul', [
  "**{N:Donner de la vie}**：选择 **enemy**，**{N:Points de vie}** = 3。",
  "**{N:Au clic sur un objet}**：选择 **enemy**。",
  "**{N:Enlever de la vie}**：选择 **enemy**，**{N:Combien}** = 1。",
  "**{N:Quand n'a plus de vie}**：选择 **enemy**。",
  "**{N:Détruire}**：选择 **enemy**。",
 ]),
 ('tip', "用子弹时：像卡片[用子弹消灭敌人](#toucher-ennemi)那样从 **{N:Quand touche un tag}** 开始，并在 **{N:Enlever de la vie}** 中选择 **{N:L'objet concerné}**。"),

 ('h2', "生命条", 'barre-vie'),
 ('p', "**player** 上方的小条显示剩余的生命。"),
 ('img', 'bases/{langue}/barre_vie.png', "{N:Au démarrage} → {N:Barre au-dessus} · {N:Variable changée} · {N:Valeur de variable}"),
 ('ul', [
  "**先做**：创建变量 **lives**，它是从 3 开始的整数。",
  "**{N:Barre au-dessus}**：选择 **player**，**{N:Maximum}** = 3。",
  "**{N:Variable changée}**：选择 **lives**。",
  "**{N:Valeur de variable}**：选择 **lives**。把它的绿色菱形连接到 **{N:Valeur}** 框。",
 ]),
 ('tip', "两个事件连到同一个节点：生命条一开始就在，每失去一条命就变化。失去生命的方法：[失去一条命](#perdre-vie)。"),

 ('h2', "不要射击太快", 'tir-delai'),
 ('p', "即使很快地点击 **btn1**，每 0.5 秒最多发射一颗子弹。"),
 ('img', 'bases/{langue}/tir_delai.png', "{N:Au clic sur un objet} → {N:Pas plus souvent que} → {N:Tirer}"),
 ('ul', [
  "**先做**：像卡片[发射子弹](#tirer)那样准备好子弹。",
  "**{N:Au clic sur un objet}**：选择 **btn1**。",
  "**{N:Pas plus souvent que}**：0.5 s。",
  "**{N:Tirer}**：选择 **player**，**bullet**，8 m/s。",
 ]),
 ('tip', "**{N:Tirer}** 要连接到 **{N:oui}** 出口。也适用于跳跃或挥剑。"),

 ('h2', "时间到了就重新开始", 'temps-fini'),
 ('p', "30 秒后，场景重新开始。"),
 ('img', 'bases/{langue}/temps_fini.png', "{N:Au démarrage} → {N:Compte à rebours} · {N:Fin du compte à rebours} → {N:Recommencer la scène}"),
 ('ul', [
  "**{N:Compte à rebours}**：**{N:Nom}** = **timer**，**{N:Secondes}** = 30。",
  "**{N:Fin du compte à rebours}**：**{N:Nom}** = **timer**。",
 ]),
 ('tip', "两个节点里要写同一个名字。想在屏幕上显示秒数，请改用卡片[倒计时](#temps)。"),

 ('h2', "平滑地切换场景", 'fondu'),
 ('p', "点击 **btn1**：屏幕变黑，然后出现新场景。"),
 ('img', 'bases/{langue}/fondu.png', "{N:Au clic sur un objet} → {N:Aller à la scène en fondu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**：选择 **btn1**。",
  "**{N:Aller à la scène en fondu}**：选择 **Level 2**，0.5 s。",
 ]),
 ('tip', "想切换得慢一些，就设为 1 s。"),

 ('h2', "关闭和打开声音", 'couper-son'),
 ('p', "**btn1** 关闭所有声音，**btn2** 重新打开。"),
 ('img', 'bases/{langue}/couper_son.png', "{N:Au clic sur un objet} → {N:Volume général} · {N:Au clic sur un objet} → {N:Volume général}"),
 ('ul', [
  "**{N:Au clic sur un objet}**：选择 **btn1**。",
  "**{N:Volume général}**：选择 **{N:Tout}**，0 %。",
  "**{N:Au clic sur un objet}**：选择 **btn2**。",
  "**{N:Volume général}**：选择 **{N:Tout}**，100 %。",
 ]),
 ('tip', "只想关闭音乐，就选择 **{N:Musique}**，而不是 **{N:Tout}**。"),

 ('h2', "退出按钮", 'quitter'),
 ('p', "点击 **btn1** 就关闭游戏。"),
 ('img', 'bases/{langue}/quitter.png', "{N:Au clic sur un objet} → {N:Quitter le jeu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**：选择 **btn1**。",
 ]),
 ('tip', "在 YopNext 中，游戏会停止，并回到你的项目。"),
]
