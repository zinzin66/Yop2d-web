# questions-histoires.py 的简体中文翻译（结构与 T["en"] 相同；{N:...} 保持原样）。
T = {
 "titre_page": "关于故事和对话的问题 | Yop2D Next",
 "description": "角色、台词、选择、背景、多个结局、对话框样式、短信、语言、友情和成就：在 Yop2D Next 里做有选择的故事。",
 "h1": "关于故事和对话的问题",
 "carte": ["故事和对话", "角色、选择、结局、文字、友情……"],
 "blocs": [
  ["p", "你想讲一个让玩家做选择的故事（“视觉小说”）吗？这里是最常见问题的回答。**粗体**的名字就是你在屏幕上看到的名字。"],
  ["tip", "有看不懂的词？请看 [Yop2D 词汇表](guide:glossaire)。"],
  ["h2", "怎样创建故事里的角色？", "creer-personnages"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** 按钮 → **{N:Outils}** → **{N:Personnages d'histoire}**，然后点 **{N:Nouveau personnage}**。",
   "选 **Hana**，她已经准备好了，带着各种表情；或者点 **{N:Créer le mien}**：写名字，选颜色、声音（小小的哔哔声）和大小。",
   "点 **{N:Ajouter une émotion}**：每种表情一张图片（开心、难过、生气……）。没选表情时，就用第一张。",
   "小窍门：一张“happy_cligne”图片（闭着眼睛）和一张“happy_parle”图片（张着嘴），能让角色眨眼和说话。"]]]],
  ["h2", "怎样让角色说一句台词？", "dire-phrase"],
  ["bloc", [["ul", [
   "**{N:Dire une phrase}** 节点：选择 **谁说话**（一个角色，或者 **{N:Narrateur (personne ne parle)}**）、**表情**，然后写下 **台词**。",
   "台词会在对话框里一个字一个字地写出来；玩家点屏幕就继续（**然后** 输出）。**接下来** 设置：下一段也可以过几秒自己出现。",
   "在台词里写 `{score}`，就能显示“score”变量的值。一步一步来：[让角色说话](guide:faire-parler)。"]]]],
  ["h2", "怎样让玩家做选择？", "poser-choix"],
  ["bloc", [["ul", [
   "**{N:Poser un choix}** 节点：一个问题（可以不写）和 2 到 4 个回答，显示成大按钮。",
   "每个回答都有自己的输出（**回答 1**、**回答 2**……）：给每个回答连上故事的不同部分，故事就会像树一样分出枝杈。",
   "一个回答可以要求满足某个条件（不满足就变灰或者藏起来），还可以用倒计时限制回答的时间。一步一步来：[问一个有 2 个回答的问题](guide:faire-question)。"]]]],
  ["h2", "怎样更换故事的背景？", "changer-decor"],
  ["bloc", [["ul", [
   "**{N:Changer le décor}** 节点：选好的图片会铺满整个屏幕，在角色后面。图片空着 = 不再有背景。",
   "**过渡** 设置：淡入淡出、立刻、圆形、星形、幕布……**背景缓慢移动** 设置：很慢很慢地放大或平移，像电影一样。",
   "图片必须在你的项目里：**{N:Ajouter}** 按钮 → **{N:Fichiers}** → **{N:Importer des images}** 或 **{N:Bibliothèque Yop2D Next}**。"]]]],
  ["h2", "怎样做多个结局？", "plusieurs-fins"],
  ["bloc", [["ol", [
   "**{N:Au démarrage}** → **{N:Écran titre de l'histoire}**（标题和一张图片）。你的第一句台词连到它的 **{N:Nouvelle partie}** 输出上。",
   "在故事每条分支的最后，放一个 **{N:Terminer l'histoire}**，给这个结局起个名字（“幸福的结局”、“伤心的结局”……）。",
   "结束时，游戏会自己回到标题画面。**{N:Fins et galerie}** 按钮会显示已经找到的结局（比如 1 / 3）；其他的结局继续藏着。",
   "额外的好处：故事会自己保存；**{N:Continuer}** 按钮会从玩家离开的地方接着玩。"]]]],
  ["h2", "怎样改变对话框的样子？", "style-dialogues"],
  ["bloc", [["ul", [
   "**{N:Ajouter}** 按钮 → **{N:Outils}** → **{N:Style des dialogues}**。你也可以在节点的 **谁说话** 列表里打开它：**{N:Style des dialogues…}**。",
   "选一个做好的样式：**{N:Romance}**、**{N:Moderne}**、**{N:Hologramme}**、**{N:Manga}**、**{N:Horreur}**、**{N:Médiéval}** 或 **{N:Pixel}**。",
   "还可以设置 **{N:Place de la boîte}**（**{N:En bas}**、**{N:En haut}**、在一边，或者 **{N:Grand récit}**）、字出现的速度、小小的说话哔哔声……然后点 **{N:Valider}**。",
   "同一个窗口再往下：**{N:Mode SMS (téléphone)}**（大小、气泡颜色）、**{N:Bandeau « Succès débloqué ! »}**（位置、时长、颜色）和 **{N:Écran titre de l'histoire}**（标题的大小和颜色）。"]]]],
  ["h2", "怎样做一段像手机短信一样的对话？", "conversation-sms"],
  ["bloc", [["ul", [
   "**{N:Mode SMS (conversation sur téléphone)}** 节点：选“打开短信（聊天）”，再选给你发消息的人（他的名字和照片会出现在手机顶部）。",
   "之后，每个 **{N:Dire une phrase}** 都会变成一个短信气泡，**{N:Poser un choix}** 的回答会在手机下方选择。**{N:Narrateur (personne ne parle)}** 会在中间写一行小字（“昨晚，22:14”）。",
   "要回到平常的对话框：用同一个节点，选“回到对话框”。",
   "手机的样子（文字大小、气泡颜色）在 **{N:Style des dialogues}** 的 **{N:Mode SMS (téléphone)}** 部分设置。"]]]],
  ["h2", "怎样用多种语言写我的故事？", "histoire-langues"],
  ["bloc", [["ul", [
   "**最简单的方法**：在 **台词** 里，每种语言写一行，前面加上方括号里的语言代码（`[en] Hello!`）。请看 [用多种语言写文字](guide:faire-langues)。",
   "**长故事的话**：**{N:Ajouter}** 按钮 → **{N:Outils}** → **{N:Textes et dialogues}**。点 **{N:Nouvelle phrase}**，给它起个名字，再用每种语言写出来（用 **{N:Langues}** 按钮添加更多语言）。",
   "然后，在 **{N:Dire une phrase}** 或 **{N:Poser un choix}** 里，点 **{N:Prendre dans les textes du jeu}**，选择这句话：**{N:La phrase suivra la langue du joueur}**。"]]]],
  ["h2", "怎样计算和一个角色的友情？", "amitie"],
  ["bloc", [["ul", [
   "在一个友好的回答后面放 **{N:Amitié (cœurs)}** 节点：选择角色和要加的爱心数（−1 就是减掉一颗）。一个“+1 ❤”会往上飞，爱心会显示在左上角。",
   "之后，用 **{N:Si l'amitié…}** 节点：比如“Hana 至少 4 颗爱心”。**真** 输出连到幸福的结局，**假** 输出连到另一个结局。",
   "爱心会和存档一起保存。要把它们藏起来：在 **{N:Style des dialogues}** 里取消勾选 **{N:Cœurs d'amitié en haut à gauche}**。"]]]],
  ["h2", "怎样解锁一个成就？", "succes"],
  ["bloc", [["ul", [
   "**{N:Débloquer un succès}** 节点：写下成就的名字、一段说明和一个提示（想写的话），再选一张图片（空着 = 一颗星星）。屏幕顶部会滑出一条 **{N:Succès débloqué !}** 横幅。",
   "在发布的游戏里，每个成就的横幅**只出现一次**。你用 **{N:Jouer}** 试玩时，它每次都会出现，方便你看到。",
   "所有成就的列表在 **{N:Fins et galerie}**（标题画面）的 **{N:Succès}** 部分（例如 1 / 4）：已获得的成就会显示说明，还没获得的显示“? ? ?”和提示。"]]]],
  ["tip", "这些节点都在 **Blueprint** 里，**{N:Histoire et dialogues}** 类别中。想试试一个做好的故事，就在 Yop2D Next 里打开“我的第一个故事”引导。"]
 ]
}
