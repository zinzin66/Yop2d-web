# questions-variables.py 的简体中文翻译（结构与 T["en"] 相同；{N:...} 保持原样）。
T = {
 "titre_page": "关于变量、文字和数据的问题 | Yop2D Next",
 "description": "随机数、物品栏、商店、最高分、新游戏、玩家名字、字体、漂亮的标题、对话：Yop2D Next 的简短回答，一个问题一个问题讲。",
 "h1": "关于变量、文字和数据的问题",
 "carte": ["变量、文字和数据", "随机、物品栏、商店、最高分、字体……"],
 "blocs": [
  ["p", "关于变量（分数、生命、金钱……）、文字和存档的常见问题。**粗体**的名字就是你在屏幕上看到的名字。"],
  ["tip", "有看不懂的词？请看 [Yop2D 词汇表](guide:glossaire)。刚开始：[创建和使用变量](guide:faire-variable)。"],
  ["h2", "怎样不让变量超过一个界限？", "variable-limite"],
  ["bloc", [["ul", [
   "**{N:Garder une variable entre deux valeurs}** 节点（**{N:Variables & Inventaire}** 类别）：选择 **{N:Variable}**，再填 **最小值** 和 **最大值**。例子：生命一直在 0 到 100 之间。",
   "它只在**运行的那一刻**起作用：把它连在每个改变这个变量的 **{N:Ajouter à une variable}** 后面。",
   "要做一个会回到 0 的计数器（比如密码锁上的一位数字），**{N:Ajouter à une variable}** 也有 **超过后回到 0** 这个设置。"]]]],
  ["h2", "怎样随机选一个数？", "nombre-hasard"],
  ["bloc", [["ul", [
   "**{N:Nombre aléatoire}** 节点：它把一个随机数放进选好的 **{N:Variable}** 里。**介于（最小，最大）** 这个设置里写的是 `random(1, 6)`（一个骰子）：改这两个数就行，比如 `random(1, 100)`。第一个数和最后一个数都可能出现。",
   "在任何公式里：`=random(1, 6)`（比如在 **{N:Modifier une variable}** 里，或者用来设一个随机的 X 位置）。",
   "**{N:Nombre au hasard}** 不一样：它是绿色节点（**{N:Valeurs (fils verts)}** 类别），什么都不保存。你用 🔗 按钮把它连到另一个节点的设置上；它每次都会选一个新的数。"]]]],
  ["h2", "怎样做物品栏？", "inventaire"],
  ["bloc", [["ol", [
   "创建一个游戏变量（**{N:VARIABLES DU JEU}** → **{N:Nouvelle variable}**），比如 **sac**，类型选 **{N:Liste d'inventaire}**。",
   "主角碰到一个对象时：**{N:Quand un objet touche un tag}** → **{N:Ajouter à l'inventaire}**（对象选 **{N:L'objet impliqué (l'objet touché)}**，变量选 **sac**）。对象的名字会放进背包，只放一次。",
   "要检查：**{N:Si dans l'inventaire}**（输出 **真** / **假**）。要拿掉：**{N:Retirer de l'inventaire}**。",
   "要显示出来：**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Grille d'inventaire}**，然后 **{N:Réglages et style…}** → **{N:Ou les choix d'une variable liste (inventaire), lue pendant le jeu}**：选 **sac**。每个格子会显示和对象同名的项目图片，没有的话就显示它的名字。"]]]],
  ["tip", "这些节点读的是所选对象的**名字**：它必须还在场景里。捡起来以后，把它藏起来（**{N:Visibilité}**：否），不要销毁它。一个完整的例子：[用钥匙打开门](guide:faire-cle-porte)。"],
  ["h2", "怎样把两个对象合成一个（木棍 + 布 = 火把）？", "combiner-objets"],
  ["bloc", [["ul", [
   "**{N:Combiner deux objets}** 节点：**对象 A**、**对象 B** 和 **结果对象名称**（比如 **torche**）。A 和 B 会消失；在 A 原来的地方出现一个火把的复制品。",
   "结果对象必须在场景里，不然什么都不会变：放一个火把，在检查器里取消勾选 **{N:Visible en jeu}**。复制出来的火把是看得见的。",
   "如果两个对象**在背包里**：用两个 **{N:Retirer de l'inventaire}**（木棍、布），然后用 **{N:Ajouter à l'inventaire}** 加入藏起来的火把。"]]]],
  ["h2", "怎样在变量改变时让游戏做出反应？", "quand-variable-change"],
  ["bloc", [["ul", [
   "**{N:Quand une variable change}** 事件：选择变量。不管是从哪里改的，每次改变它都会开始。例子：**vie** 改变时 → **{N:Modifier un texte}** `=vie`，然后检查生命是不是到 0 了。",
   "游戏刚开始时它不会启动，只有值改变时才会。",
   "它对 **{N:VARIABLES DU JEU}** 有用，对对象自己的变量没用。"]]]],
  ["h2", "怎样做商店（用金币买东西）？", "boutique"],
  ["bloc", [["ol", [
   "一个游戏变量 **pieces**（**{N:Nombre entier}**）和一个**购买**按钮（**{N:Ajouter}** → **{N:Interactifs}** → **{N:Bouton avec texte}**）。",
   "**{N:Au clic sur un objet}**（这个按钮）→ **{N:Si une variable…}**：**pieces**，**至少是**，数值 **10**（价格）。",
   "**真** 输出 → **{N:Ajouter à une variable}**：**pieces**，**-10** → **{N:Ajouter à l'inventaire}**（宝剑，藏在场景里）→ **{N:Modifier un texte}** `=pieces`。",
   "**假** 输出 → **{N:Petit message en bas de l'écran}**，告诉玩家金币不够。"]]]],
  ["tip", "东西很多？把价格放进一个表格：请看 [做一个商品列表](guide:faire-tableau-produits)。"],
  ["h2", "怎样在公式里使用数据表格？", "tableau-formule"],
  ["bloc", [["ul", [
   "写 `=tableau(\"Monstres\", \"Orc\", \"Vie\")`：先写表格名字，再写行，再写列，都加引号。大小写和重音符号没关系；如果格子不存在，结果就是 0。",
   "在所有能写公式的设置里都能用（**{N:Modifier une variable}**、**{N:Modifier un texte}**、**{N:Condition}**……）。行也可以来自一个变量，不加引号：`=tableau(\"Monstres\", ligne_tableau, \"Vie\")`。",
   "要一下子把所有列都给一个对象：**{N:Donner les valeurs d'une ligne (tableau)}**。做法：[做一个商品列表](guide:faire-tableau-produits)。",
   "之后，每一列都是这个对象的变量：要改它，**{N:Ajouter à une variable}** 或 **{N:Modifier une variable}** 会在 **{N:Variables des objets (colonnes des tableaux…)}** 这一组里列出它。不用再建一个同名的游戏变量。"]]]],
  ["h2", "怎样写游戏里的对话？", "ecrire-dialogues"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** → **{N:Outils}** → **{N:Textes et dialogues}**，然后点 **{N:Ouvrir}**。",
   "点 **{N:Nouvelle phrase}**，然后给它一个 **{N:Nom de la phrase (pour les nœuds)}**：**intro.bonjour** 会把这句话放进 **intro** 这一组。",
   "用每种语言写这句话（用 **{N:Langues}** 按钮选择显示哪些语言）。**{N:Aperçu dans le jeu}** 会显示对话框的样子。",
   "在 **{N:Blueprint}** 里：**{N:Afficher un dialogue}** 会把这句话写进一个文字对象；在 **{N:Dire une phrase}** 里，点 **{N:Prendre dans les textes du jeu}**。"]]]],
  ["tip", "也请看 [用多种语言写文字](guide:faire-langues) 和 [让角色说话](guide:faire-parler)。"],
  ["h2", "怎样问玩家的名字？", "demander-prenom"],
  ["bloc", [["ul", [
   "最简单的方法：**{N:Demander un texte au joueur (prénom…)}** 节点（变量 **prenom**，类型是 **{N:Texte}**）。会打开一个带键盘的窗口；玩家点“确定”后，后面的节点才开始。",
   "在 **{N:Dire une phrase}** 里，在句子中写 `{prenom}` 就能显示名字。在文字里：**{N:Modifier un texte}** `=prenom`。",
   "或者在场景里放一个输入框：**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Champ de texte}**。在 **{N:Réglages et style…}** 里，选 **{N:Variable qui reçoit le texte}**，然后用 **{N:Quand le joueur a fini d'écrire}** 事件。"]]]],
  ["h2", "怎样更改文字的字体？", "changer-police"],
  ["bloc", [["ul", [
   "点这段文字，然后在检查器里点 **{N:Police}** 这一行：从库里选一种字体（每个名字都用它自己的字体写出来）。**{N:Police normale}** 会换回原来的字体。",
   "按钮或界面元素：**{N:Réglages et style…}** → **{N:Police}**。",
   "你自己的字体（.ttf 或 .otf）：左边面板的 **{N:FICHIERS}** 部分 → **{N:Importer (tout)}**。之后它就会出现在字体列表里。",
   "在游戏中：**{N:Changer la police du texte}** 节点。"]]]],
  ["h2", "怎样做一个漂亮的标题？", "joli-titre"],
  ["bloc", [["ul", [
   "**{N:Ajouter}** → **{N:Textes}** → **{N:Titre stylisé}**。在检查器里的 **{N:Style}** 这一行：选一个做好的样式（带它自己的字体），或者 **{N:Créer un nouveau style…}**。",
   "旁边的小铅笔（**{N:Modifier ce style…}**）可以设置描边、阴影、霓虹、立体、渐变、弯曲……",
   "项目里所有的样式：**{N:Ajouter}** → **{N:Outils}** → **{N:Styles de titres}**。"]]]],
  ["h2", "怎样在屏幕下方显示一条小消息？", "petit-message"],
  ["bloc", [["ul", [
   "**{N:Petit message en bas de l'écran}** 节点：写下 **消息**。它会停留大约 2 秒，然后自己慢慢消失。",
   "要计算的话就用 **=** 开头：`=\"Score \" + score`。",
   "要一条等玩家点“确定”的消息：**{N:Afficher une fenêtre d'alerte}**。要一直留着的文字：用一个文字对象和 **{N:Modifier un texte}**。"]]]],
  ["h2", "怎样让文字一个字一个字地写出来？", "lettre-par-lettre"],
  ["bloc", [["ul", [
   "**{N:Dire une phrase}** 节点：句子会在对话框里一个字一个字地写出来。正在写的时候点屏幕，会一下子显示整句话；再点一下就继续。",
   "字出现的速度在 **{N:Ajouter}** → **{N:Outils}** → **{N:Style des dialogues}** 里设置。",
   "**{N:Afficher un dialogue}** 和 **{N:Modifier un texte}** 会一下子显示全部文字。请看 [让角色说话](guide:faire-parler)。"]]]],
  ["h2", "怎样做最高分（记录）？", "meilleur-score"],
  ["bloc", [["ol", [
   "两个游戏变量：**score** 和 **record**（**{N:Nombre entier}**，开始时是 0）。",
   "**{N:Au démarrage}** → **{N:Charger les variables depuis un fichier}**：存档名称 **record**，变量 **record**。",
   "游戏结束时 → **{N:Si une variable…}**：**score**，**大于**，数值 `=record`。",
   "**真** 输出 → **{N:Modifier une variable}**：**record**，数值 `=score` → **{N:Sauvegarder les variables dans un fichier}**：存档名称 **record**，变量 **record**。",
   "要显示出来：**{N:Modifier un texte}** `=record`。"]]]],
  ["tip", "别忘了 `=score` 里的 **=**：没有它，变量得到的就是“score”这个词。更多细节：[关掉游戏后保留分数](guide:faire-sauvegarde)。"],
  ["h2", "怎样删除存档（新游戏）？", "effacer-sauvegarde"],
  ["bloc", [["ul", [
   "**新游戏**按钮 → **{N:Supprimer une sauvegarde}**：写上和 **{N:Sauvegarder les variables dans un fichier}** 里一样的**存档名称**（写 * 会删除游戏的所有存档，最高分也会被删掉）。",
   "文件被删除了，但在这一局里变量还保留着它们的值：用 **{N:Modifier une variable}** 把它们设回去（分数设为 0，生命设为 3……）。",
   "**继续**按钮：**{N:Au démarrage}** → **{N:Si une sauvegarde existe}** → **假** 输出 → **{N:Visibilité}**：否（没有可以继续的游戏时，按钮一直藏着）。",
   "“保存状态”还是“保存到文件”？请看 [……有什么不同？](guide:differences)。"]]]],
  ["tip", "找不到你的问题？请看 [在哪里找到……？](guide:ou-trouver) 和 [我的游戏不能用](guide:depannage)。"]
 ]
}
