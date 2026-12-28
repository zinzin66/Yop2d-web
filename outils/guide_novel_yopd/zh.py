"""Guide « Le mode Novel » (YopD), en chinois simplifié (mêmes blocs que fr.py)."""
TITRE = "Novel 模式：用卡片讲故事"
MENU = "Novel 模式"
SOUS_TITRE = "介绍 · 附截图"
DESCRIPTION = "在 YopD 中，像画漫画一样制作视觉小说：每张卡片都是一个真正的场景，把卡片连接起来，决定什么时候进入下一张，想用节点时再添加节点。"
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ 适用于 YopD。截图来自测试版 206，界面为法语。本页会逐步补充。"
PIED = "YopD · Novel 模式"
BLOCS = [
 ('h2', "像漫画一样搭建的故事", 'idee'),
 ('p', "在 **{N:Novel}** 模式里，你的故事是一张**地图**：每张卡片是一个场景，用箭头连接起来。整个故事的路线和结局一目了然。"),
 ('p', "每张卡片都是 YopD 里**真正的场景**：背景、角色、对话……以及引擎能做到的一切。一个有选项、有多个结局的完整故事，**不用一个节点**就能做出来。节点是额外的工具，让场景更加生动。"),

 ('h2', "1. 创建 Novel 项目", 'creer'),
 ('ol', [
  "在 YopD 首页，点按**{N:+ Créer un projet...}**。",
  "输入**{N:Nom du jeu}**。",
  "在**{N:Première scène}**中，选择 **{N:Novel}**。",
  "选择屏幕方向：**{N:Paysage (couché)}**或**{N:Portrait (debout)}**。",
  "点按**{N:Créer}**。",
 ]),
 ('img', 'novel_1.jpg', "{N:Nouveau projet}窗口，已选择 {N:Novel}（截图为法语界面）"),
 ('tip', "YopD 会自动准备好**{N:Écran titre}**（作为{N:Départ}的场景）和**{N:Menu du joueur}**（存档、历史记录、自动播放……）。它们都是普通场景：你可以随意修改。"),

 ('h2', "2. 故事地图", 'carte'),
 ('p', "上方的**{N:Histoire}**按钮会打开地图。每张卡片都显示它的场景画面。"),
 ('img', 'novel_2.jpg', "地图：先是{N:Écran titre}，然后是“La rencontre”（相遇），再到“Lina et Tom”（Lina 和 Tom），它通向两个场景"),
 ('ul', [
  "**点按**卡片选中它；**再点按一次**打开它。",
  "**拖动**卡片可以移动它；拖动空白处可以在地图里移动。",
  "左边的**{N:Scènes}**面板：{N:+ Nouvelle}、{N:Ouvrir}、{N:Dupliquer}、{N:Renommer}、{N:Départ}（游戏从这个场景开始）、{N:Dupliquer sans les textes}（副本保留背景、角色和箭头，但不保留台词）和{N:Supprimer}。",
  "**{N:Menu du joueur}**单独放在一边（带“HUD”标签）：它显示在整个故事的上层，不需要连接。",
 ]),

 ('h2', "3. 连接卡片", 'relier'),
 ('ol', [
  "把卡片右边的小箭头 **▶** 拖到另一张卡片上：两个场景就连接好了。",
  "把箭头放到空白处：YopD 会创建一个**新场景**，并且已经连接好。",
  "从同一张卡片引出两个箭头，就形成一个**选项**：连线会变成橙色。",
 ]),

 ('h2', "4. 卡片里面：一个真正的场景", 'scene'),
 ('p', "打开一张卡片：它就是 YopD 的一个场景，有背景，有角色。底部有一排按钮，讲故事需要的东西都在这里："),
 ('img', 'novel_4.jpg', "场景“Dans la maison”（在屋子里）和底部的按钮栏"),
 ('ul', [
  "**{N:Personnages}**：谁在这个场景里。",
  "**{N:Dialogue}**：所有台词，排在一个表格里（谁说话、文本、点按后或几秒后继续）。",
  "**{N:Suite de la scène|Suite}**：什么时候、去哪个场景（见下文）。",
  "**{N:Ambiance}**、**{N:Style}**：场景的气氛和文字的外观。",
  "**{N:Chrono}**：限时回答。",
  "**{N:Champ de texte}**：让玩家输入文字（名字、密码……）。",
  "**{N:Langues}**：用多种语言讲故事。",
 ]),

 ('h2', "5. “后续”窗口：什么时候进入下一个场景", 'suite'),
 ('p', "地图上的每个箭头都会出现在这里，并标出它通向的场景名称。对每个箭头，**{N:quand :}** 决定由什么来触发它："),
 ('img', 'novel_5.jpg', "进入下一个场景的 5 种方式"),
 ('ul', [
  "**{N:fin du dialogue}**：读完最后一句台词就继续。",
  "**{N:une réponse}**：出现一个按钮，上面是你写的文字（这里是“Je vais vous aider !”，意思是“我来帮你们！”）。",
  "**{N:un chrono}**：几秒钟后继续。",
  "**{N:un toucher}**：玩家点按场景里的一个对象（门、钥匙……）。",
  "**{N:une variable}**：变量达到正确的值时继续（密码正确、爱心足够……）。",
 ]),
 ('p', "在一个回答下面，**{N:donne :}** 会在玩家选择它时修改一个变量：例如让“amitie”（友情）{N:ajoute} 1。友情爱心就是这样计算的。"),
 ('img', 'novel_3.jpg', "两个回答：第一个让“amitie”+1"),
 ('ul', [
  "**{N:Choisir sur l'image}**：把回答按钮放到图片上你想要的位置。",
  "**{N:Voir la carte}**：回到故事地图。",
  "**{N:+ Lancer mon nœud}**：箭头不去下一个场景，而是运行你的一个节点（例如先播放一小段动画再继续）。",
 ]),
 ('tip', "这一切都**不需要节点**：YopD 会自动读取箭头。一个完整的故事，包括选项、倒计时和多个结局，用地图和“{N:Suite de la scène|Suite}”窗口就能做好。"),

 ('h2', "6. 用节点更进一步（如果你想的话）", 'noeuds'),
 ('p', "因为每张卡片都是真正的场景，你可以打开它的**{N:Nœuds}**页面，添加 YopD 能做的任何东西。给你几个点子："),
 ('ul', [
  "**视频**：在场景里放一个{N:Vidéo}对象，再用节点{N:Jouer la vidéo}（片头、回忆、电视画面……）。",
  "**动画**：蹦蹦跳跳的角色、打开的门，用节点{N:Jouer une animation}。",
  "**小游戏**：一个场景可以是一个真正的 2D 小游戏。请看[故事里的小游戏](guide:novel#mini-jeu)。",
  "**Novel 专用节点**：{N:Quand le dialogue est fini}、{N:Lancer le dialogue}、{N:Aller à la ligne du dialogue}、{N:Poser un choix}……",
 ]),
 ('p', "尽情发挥你的想象力：地图讲述故事，节点赋予它生命。"),

 ('h2', "7. 故事里的小游戏", 'mini-jeu'),
 ('p', "小游戏也是一个普通的场景：在地图上点按**{N:+ Nouvelle}**，在里面制作你的游戏。然后选择它怎样进入故事："),
 ('ul', [
  "**代替图片**（最简单）：像其他卡片一样，用箭头把前一个场景连到小游戏。",
  "**在图片上面**：在故事场景里，用{N:Quand le dialogue est fini}节点，再用{N:Ouvrir le HUD}并选择小游戏的场景。背景会留在后面。",
  "**在场景里面**：做法相同，但用{N:Placer une scène}代替{N:Ouvrir le HUD}。它的对象会像预制体一样加进你的场景（Novel 项目里没有{N:→ Prefab}按钮）。",
 ]),
 ('img', 'novel_6.jpg', "小游戏在故事图片上面打开"),
 ('img', 'novel/{langue}/lancer.png', "在故事场景里"),
 ('p', "**回到故事**由小游戏决定。玩家获胜时，使用{N:Aller à la scène}并选择后面的场景。变量会保留它们的值：分数或选择之后仍然有效。"),
 ('img', 'novel/{langue}/gagner.png', "在小游戏里：玩家碰到小熊，故事就继续"),
 ('att', "同时只能打开一个 HUD。如果你的小游戏是 HUD，请像图中那样，在{N:Aller à la scène}之前重新打开**{N:Menu du joueur}**。否则小游戏会在下一个场景里重新开始。"),
 ('att', "使用{N:Ouvrir le HUD}或{N:Placer une scène}时，YopD 不会显示自带的摇杆。请在小游戏的场景里添加一个**{N:Joystick}**和一个**{N:Bouton d'action}**。"),
 ('att', "“{N:une variable}”箭头只在对话结束时检查一次。它不能让玩家离开小游戏：请用{N:Aller à la scène}。"),
 ('p', "**那 3D 呢？**Novel 项目的卡片都是 2D 的。想把故事和 3D 游戏放在一起，请创建 2D 或 3D 项目：两种场景它都支持。用{N:Dire}和{N:Poser un choix}节点讲故事，只是没有地图。"),

 ('h2', "更进一步", 'plus'),
 ('p', "想看一个完整的故事，请打开 YopD 首页的**{N:Exemples}**标签页，下载“Pompon 在哪里？”：里面有倒计时、藏起来的钥匙、密码箱、玩家的名字和 4 个结局。"),
 ('p', "想要一个完全属于你自己的节点？请看[用脚本创建节点](guide:noeud-script)。"),
]
