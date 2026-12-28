"""Guide « Créer un nœud avec un script » (YopD), en chinois simplifié (mêmes blocs que fr.py)."""
TITRE = "用脚本创建节点"
MENU = "用脚本创建节点"
SOUS_TITRE = "指南 · 一步一步来，附截图"
DESCRIPTION = "在 YopD 中，把一小段 Lua 脚本变成节点：编写脚本、检查脚本、在“+”菜单里找到它，再把它和其他节点连接起来。"
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ 适用于 YopD 测试版 199 及以后。截图为法语界面。截图里的节点叫“Soigner”（即 Heal hero）。"
PIED = "YopD · 用脚本创建节点"
BLOCS = [
 ('h2', "我们要做什么", 'but'),
 ('p', "我们来写一小段给主角治疗的脚本，然后像普通节点一样使用它：这个节点叫 **Heal hero**（法语，意思是“治疗”），有一个参数和两个出口。写好以后，任何人都可以放置它，完全不用看脚本。"),
 ('tip', "开始之前：创建一个名为 `health`（生命值）的游戏变量，初始值为 50（{N:Nœuds}页面，{N:Variables}按钮，然后点按{N:+ Variable}）。脚本会用到它。"),

 ('h2', "1. 打开脚本文件夹", 'ouvrir'),
 ('ol', [
  "点按{N:Outils}，然后点按{N:Scripts...}",
 ]),
 ('img', 'menus/{langue}/outils.png', "打开的{N:Outils}菜单，里面有{N:Scripts...}"),
 ('p', "{N:Assets} 窗口会打开，并显示{N:Scripts}文件夹。还没有写脚本时，它是空的。"),
 ('img', 'noeud_script_2.jpg', "{N:Scripts}文件夹，上方是一排按钮"),

 ('h2', "2. 编写脚本", 'ecrire'),
 ('ol', [
  "点按**{N:Créer}**，输入脚本的名称并确认：它会出现在列表里。（在测试版 219 之前，它会自动命名为“Script”。）",
  "点按**{N:Modifier}**：编写窗口会打开，并显示键盘。",
  "删除全部内容，然后输入（或粘贴）下面的脚本。",
  "点按**{N:Enregistrer}**。",
 ]),
 ('tip', "在编写窗口里，↶ 和 ↷ 键可以撤销和重做上一次输入，↻ 键可以旋转屏幕，方便竖着写（从测试版 219 起）。"),
 ('code', 'soigner'),
 ('p', "前三行是**开头说明**。正是它们把脚本变成了节点："),
 ('ul', [
  "`-- node: Heal hero`：节点在“+”菜单里的名称。",
  "`-- input: amount = 10`：卡片上的一个**参数**，初始值为 10。在脚本里，它就是变量 `amount`（数量）。",
  "`-- outputs: healed, already_full`：两个有名称的**出口**（已治疗、已经满了）。脚本用 `return \"healed\"` 或 `return \"already_full\"` 决定从哪个出口继续。",
 ]),
 ('tip', "名称由你自己决定：只有命令（`return`、`wait`、`show`……）要保持原样。同一个名称在各处要写得一样。在脚本里，最简单的是用英文字母，不带空格。"),

 ('h2', "3. 检查", 'verifier'),
 ('p', "在列表里点按这个脚本。最下面一行会告诉你 YopD 理解了什么：“节点‘Heal hero’ · 1 个参数 · 2 个出口 · 节点的‘+’菜单”。如果有错误，它会说明是什么错误、在哪一行。"),
 ('img', 'noeud_script_3.jpg', "脚本被识别为节点：1 个参数，2 个出口"),
 ('tip', "节点的名称来自 `-- node:` 这一行，而不是文件名。你仍然可以用{N:Renommer}给文件起一个清楚的名称。"),

 ('h2', "4. 找到节点", 'trouver'),
 ('ol', [
  "打开**{N:Nœuds}**页面，点按 **+** 按钮。",
  "在{N:Chercher :}里输入“heal”。你的节点也在{N:Jeu et scènes}这一类里。",
 ]),
 ('img', 'noeud_script_4.jpg', "在法语版 YopD 里搜索“soi”：绿色的是你的节点"),
 ('att', "在列表里，**绿色**的节点是你的脚本。在法语截图里，**蓝色**的节点名称相同：它是 YopD 自带的节点。为了避免混淆，给你的节点起一个 YopD 里还没有的名称。"),
 ('p', "在放好的卡片上：第一个菜单选择对象（在脚本里它叫 `self`），接着是参数 **amount**。右边有三个出口：**healed**、**already_full** 和**{N:ensuite}**。"),

 ('img', 'noeud_script/{langue}/carte.png', "你的“Heal hero”卡片：参数 amount，以及出口 healed、already_full 和{N:ensuite}"),

 ('h2', "5. 和其他节点连接", 'relier'),
 ('ol', [
  "放置节点**{N:Au démarrage}**，把它连接到 **Heal hero**。",
  "把出口 **healed** 连接到一个**{N:Afficher}**节点，内容写：“治疗好了！生命值：{health}”。",
  "把出口 **already_full** 连接到另一个**{N:Afficher}**节点，内容写：“已经很健康了”。",
  "点按**{N:▶  Jouer}**：生命值从 50 变成 60，屏幕上会显示这条消息。",
 ]),
 ('tip', "修改卡片上的参数 **amount**（例如改成 60）：生命值最多升到 100，下一次就会从出口 **already_full** 继续。"),

 ('h2', "6. 带菜单的参数", 'cases'),
 ('tip', "从测试版 219 起。"),
 ('p', "参数不一定是要输入的数字。`=` 后面写的内容决定卡片上显示什么："),
 ('ul', [
  "`-- input: target = object`：场景的**对象菜单**。脚本会得到对象本身：`target.x`、`target.visible = false`……（如果什么都没选，就是 `nil`）。",
  "`-- input: active = yes`（或 `no`）：**是 / 否**菜单。脚本会得到 `true` 或 `false`。",
  "`-- input: mode = slow | fast`：**选项列表**。脚本会得到所选的文本。",
  "`-- input: counter = variable`：**变量菜单**。脚本会得到变量的名称：`get(counter)`、`set(counter, 5)`。",
 ]),
 ('code', 'viser'),
 ('tip', "如果参数上接了绿色节点，总是以绿色节点为准，而不是菜单。"),

 ('h2', "要记住的规则", 'regles'),
 ('ul', [
  "**最多 4 个参数**（四行 `-- input:`；测试版 220 之前是 2 个）。参数可以填数字或公式；前两个还可以接绿色节点。",
  "除了“{N:ensuite}”之外，**最多 2 个出口**。",
  "如果没有 `-- outputs:` 这一行，节点就只有一个出口，和普通动作一样。",
  "如果脚本什么都不返回（没有 `return`），就只从“{N:ensuite}”继续。",
  "如果之后修改了开头说明，已经放好的卡片会自动更新（从测试版 219 起；之前的版本需要删除卡片再重新放置）。",
  "如果脚本用了不存在的变量（这里是 `health`），会有横幅提示哪一行有问题，游戏会继续运行。",
 ]),

 ('h2', "更进一步", 'plus'),
 ('p', "没有节点开头说明的脚本，也可以**给出一个值**：放置绿色节点**{N:Valeur d'un script}**并选择脚本；它的值就是脚本用 `return` 返回的内容。"),
 ('code', 'vert'),
 ('p', "脚本能理解的所有指令都在指南 [YopD 中的脚本](guide:scripts)里。"),
]
