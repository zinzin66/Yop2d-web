# questions-objets.py 的简体中文翻译（结构与 T["en"] 相同；{N:...} 保持原样）。
T = {
 "titre_page": "关于对象和检查器的问题 | Yop2D Next",
 "description": "游戏中可见、锁定、标签、父对象、前面 / 后面、大小、出现动画、复制、prefab、区域、销毁：Yop2D Next 的对象设置。",
 "h1": "关于对象和检查器的问题",
 "carte": ["关于对象的问题", "标签、父对象、复制、prefab、区域、颜色……"],
 "blocs": [
  ["p", "你放了一个对象，想知道它的设置是做什么用的？这里是大家最常问的问题，每个都有简短的回答。对象的设置在**检查器**里：点一下对象，再打开 **{N:INSPECTEUR}** 面板（右上角的箭头）。**粗体**的名字就是你在屏幕上看到的名字。"],
  ["tip", "有看不懂的词？请看 [Yop2D 词汇表](guide:glossaire)。在找某个按钮？请看 [在哪里找到……？](guide:ou-trouver)。"],

  ["h2", "“{N:Déplaçable avec le doigt (en jeu)}”是做什么用的？", "deplacable-doigt"],
  ["bloc", [["ul", [
    "打开以后，**玩家**在**游戏中**可以用手指抓住这个对象并拖动它（拼图块、卡片、磁铁……）。",
    "它和 **{N:⚙ Comportement de l'objet}** 里的 **{N:Glissé avec le doigt}** 行为是一样的。对象碰到墙会停下。",
    "想在玩家拿起或放下它时做点什么：用 **{N:Début du glissement}** 和 **{N:Fin du glissement}** 事件。请看 [用手指拖动对象](guide:faire-glisser)。"]]]],

  ["h2", "“{N:Verrouillé (ne bouge pas au doigt)}”是做什么用的？", "verrouille"],
  ["bloc", [["ul", [
    "就是那把**锁**：在 **{N:RESSOURCES}** 面板的对象列表里，对象名字的右边，还有检查器的最上面。",
    "锁上以后，对象在**编辑器里**就不会动了：你不会不小心用手指移动它或改变它的大小。用在背景或大块布景上很方便。",
    "选中它时，它会有一个橙色的框。它在**游戏里什么都不改变**。再点一下锁就能解锁。"]]]],

  ["h2", "“{N:Visible en jeu}”是做什么用的？", "visible-en-jeu"],
  ["bloc", [["ul", [
    "关掉以后，对象还在，但游戏开始时它是**藏起来**的。在编辑器里，它只是颜色淡一些。它也是对象列表里对象右边的那只**眼睛**。",
    "想在游戏中让它出现：用 **{N:Visibilité}** 节点（Visible = 是）。想同时加动画，请看下面的“怎样让对象慢慢出现？”。",
    "藏起来的模型常常用来做**复制品**：复制出来的对象是看得见的。请看 [隐藏和显示对象](guide:faire-cacher-montrer)。"]]]],

  ["h2", "标签（一类对象）是什么？", "tag"],
  ["bloc", [["ul", [
    "你给好几个对象起的同一个**词**，用来**一次**指定它们**全部**：“enemy”、“coin”、“wall”。在检查器的 **{N:Pour les nœuds (tag, parent)}** 部分，**{N:Tag (famille d'objets)}** 这一行设置。",
    "在节点里，不选某个对象，而是选“# enemy”：**{N:Quand un objet touche un tag}**、**{N:Détruire par tag}**、**{N:Pour chaque objet (d'un tag)}**……",
    "一个对象可以有好几个标签，用逗号隔开：“enemy, flying”。**复制品**会保留模型的标签。",
    "游戏中，**{N:Donner un tag (famille d'objets)}** 可以给它一个新标签。请看 [弄懂“作用于什么？”](guide:faire-sur-quoi)。"]]]],

  ["h2", "“{N:Objet Parent}”是做什么用的？", "objet-parent"],
  ["bloc", [["ul", [
    "这个对象会变成另一个对象的**子对象**：父对象动的时候，子对象会**跟着**动，在编辑器里和游戏里都一样。例如：角色头顶的名字或血条，角色手里的剑。",
    "检查器的 **{N:Pour les nœuds (tag, parent)}** 部分，**{N:Objet Parent}** 这一行：选择父对象（选 **{N:Aucun}** 就能分开）。",
    "更快的办法：在对象列表里，**长按**这个对象，再把它拖到父对象上。",
    "父对象被销毁时，它的子对象也会一起消失。子对象跟着父对象的**位置**走（不跟着旋转）。"]]]],

  ["h2", "怎样把一个对象放到另一个对象前面？", "devant-derriere"],
  ["bloc", [["ul", [
    "检查器的 **{N:Position et taille}** 部分，**{N:Devant / derrière (Z)}** 这一行：**{N:Devant}** 把它放到所有对象前面，**{N:Derrière}** 放到所有对象后面。",
    "中间的数字是它的位置：**数字越大，对象越靠前**。",
    "游戏中：用 **{N:Mettre devant / derrière}** 节点（越大 = 越靠前）。",
    "**{N:Interface (HUD)}** 里的对象（按钮、分数）永远在场景前面。"]]]],

  ["h2", "怎样让按钮贴在屏幕边上？", "coller-bord"],
  ["bloc", [["ol", [
    "打开 **{N:Menu}** → **{N:Réglages du jeu}** → **{N:Adapter à l'écran du joueur}**，选择 **{N:Remplir}**（游戏用满整个屏幕，没有黑边）。",
    "点一下按钮，然后在检查器里打开 **{N:Avancé (contour, écran)}** → **{N:Coller au bord de l'écran}**。",
    "点你想要的边或角的箭头（↖ ↑ ↗ ← → ↙ ↓ ↘）。“·” = 不移动。",
    "在比你的游戏更长的手机上，按钮会一直贴在那条边上。它的子对象也会跟着它。"]]]],

  ["h2", "怎样换掉对象的图片？", "changer-image"],
  ["bloc", [["ul", [
    "在编辑器里：点一下图片对象，然后在检查器的 **{N:Réglages de l'objet}** 部分：**{N:Changer l'image…}**。**{N:Retoucher l'image…}** 会打开修图工具（橡皮擦、透明背景……）。",
    "游戏中：用 **{N:Changer l'image}** 节点（例如关着的门变成开着的门）。",
    "会动的图片（走路、跳跃）要用动画。请看 [随着移动播放动画](guide:faire-animations)。"]]]],

  ["h2", "怎样改变大小又不把图片拉变形？", "taille-proportions"],
  ["bloc", [["ul", [
    "检查器的 **{N:Position et taille}** 部分：点 **{N:Taille}** 这一行末尾的小**链条**（**{N:Garder les proportions}**）。会出现 **{N:Proportions gardées}** 的提示。",
    "改宽度：高度会自己跟着变，图片不会被压扁。",
    "用 **{N:Choisir}** 选了好几个对象：**{N:Taille %}** 这一行会把它们一起放大（200 = 大一倍）。",
    "游戏中：用 **{N:Agrandir / rétrécir}** 节点，横向大小和纵向大小填**同一个**数字。"]]]],

  ["h2", "怎样让对象慢慢出现？", "apparition-douce"],
  ["bloc", [["ul", [
    "检查器 → **{N:Avancé (contour, écran)}** → **{N:Apparition / disparition animée}**：**{N:Fondu}**、**{N:Glisse depuis le haut}**（或者从下面、左边、右边）、**{N:Grandit}**、**{N:Grandit avec un rebond}**。还要设置 **{N:Durée (secondes)}**。",
    "当某个节点**显示或隐藏**这个对象时（例如 **{N:Visibilité}**），动画就会播放。选了 **{N:Aussi au début de la scène}**，开始时也会播放。",
    "另一个办法：**{N:Fondu}** 节点会慢慢改变透明度（0 = 看不见，1 = 正常）。",
    "这个设置只有 **2D** 对象才有。"]]]],

  ["h2", "怎样给对象加生命值？", "points-de-vie"],
  ["bloc", [["ul", [
    "**3D 里**：检查器的 **{N:Vie}** 部分 → **{N:Points de vie (0 = aucun)}**。**{N:Au-dessus de lui (pendant le jeu)}** 可以显示它的 **{N:Barre de vie}**、**{N:Son nom}** 或 **{N:Son nom et sa barre de vie}**。**{N:Enlever des points de vie}** 节点会减少生命值；到零时，**{N:Quand un objet n'a plus de vie}** 会开始，对象会消失。",
    "**2D 里**：检查器里没有这一行。开始时用 **{N:Donner de la vie à l'objet}**，每次被打中用 **{N:Infliger des dégâts}**（出口有“还活着”和“没有生命了”），喝药水用 **{N:Soigner}**。**{N:Enlever des points de vie}** 也能用在这个生命值上。生命值只有一个：降到零时，**{N:Quand un objet n'a plus de vie}** 也会启动（用 **{N:Infliger des dégâts}** 或 **{N:Zone de coup (combat)}** 也一样）。",
    "想给**主角**加生命并在屏幕上显示血条：请看 [做一个血条](guide:faire-barre-vie) 或 [3 条命](guide:faire-vies)。"]]]],

  ["h2", "怎样给对象加声音（瀑布、火）？", "son-objet"],
  ["bloc", [["ul", [
    "**3D 里**：检查器的 **{N:SON AUTOUR DE LUI}** 部分 → **{N:Son en boucle}**：选一个项目里的声音。设置 **{N:S'entend jusqu'à (mètres)}** 和 **{N:Volume (%)}**。",
    "游戏中，声音会在对象所在的地方循环播放：走近时声音更大。只想在同一个地方播放一次声音：用 **{N:Jouer un son à cet endroit (3D)}**。",
    "**2D 里**没有这个设置：用 **{N:Jouer un son}** 和 **{N:Jouer la musique}** 节点。请看 [循环播放音乐](guide:faire-musique)。"]]]],

  ["h2", "怎样让对象发光？", "briller"],
  ["bloc", [["ul", [
    "**2D 里**：用 **{N:Halo lumineux}** 节点（光晕的颜色和大小），例如放在奖励物品上。想要真正照亮周围的光（火把、灯笼）：用 **{N:Source de lumière (torche, lanterne…)}**。",
    "**3D 里**，对于形状（方块、球……）：检查器的 **{N:Matière}** 部分 → **{N:Brille (éclaire autour de lui)}**：它会发出自己颜色的光（水晶、魔法球）。",
    "**{N:Mélange des couleurs (effet lumineux)}** 节点设为“Additive”，也能让火焰有发光的效果。请看 [夜晚和灯](guide:faire-nuit-lampe)。"]]]],

  ["h2", "“{N:Zone}”是做什么用的？", "zone"],
  ["bloc", [["ul", [
    "一个在**游戏中看不见**的长方形，用来**发现碰触**：终点线、陷阱、出口的门。按钮 **{N:Ajouter}** → **{N:Formes de base}** → **{N:Zone}**。",
    "有对象进入时：**{N:Quand un objet en touche un autre}** 事件（A = 主角，B = 区域）。离开时：**{N:Sortie de zone}**。",
    "给好几个区域同一个标签（“trap”），就能用 **{N:Quand un objet touche un tag}** 一起看着它们。",
    "它不会挡住任何人。想要形状随意的墙，请看下一个问题。"]]]],

  ["h2", "“{N:Zone à plusieurs points}”是做什么用的？", "zone-plusieurs-points"],
  ["bloc", [["ul", [
    "一面**墙**或一个**围栏**，形状随你定（小山、山洞、湖边）。**{N:Ajouter}** → **{N:Formes de base}** → **{N:Zone à plusieurs points}**。",
    "拖动圆点来改变形状；点两个点之间的小圆点就能加一个点。在上面的工具栏里关掉 **{N:Déplacer}**，就能看到圆点。",
    "模式按钮可以在 **{N:Mode : interdit d'entrer (mur)}** 和 **{N:Mode : interdit de sortir (enclos)}** 之间切换。主角和敌人都会遵守这条边界。也可以落在上面、在上面走，就像在地面上一样（一座小山）；**{N:Patrouille (va-et-vient)}** 走到它的边缘会掉头，不会掉下去。",
    "它在游戏中是看不见的。想把它变成看得见的地面：**{N:Terrain : invisible en jeu  (touche pour le remplir)}**。"]]]],

  ["h2", "prefab 是什么？", "prefab"],
  ["bloc", [["ul", [
    "一个**场景**，像**一个对象**一样放进另一个场景里：敌人、按钮、房子……做**一次**，放到**到处**。",
    "**{N:Ajouter}** → **{N:Prefabs}** → **{N:Prefab (une scène posée ici)}**：选择要放的场景，或者 **{N:Nouvelle scène vide pour ce prefab}**。",
    "**{N:Modifier sa scène}**（检查器）会打开它的场景：**{N:Ce que tu changes dans sa scène change tous ses exemplaires.}** 它的节点在每个复制品里都有效。",
    "游戏中：**{N:Placer une copie d'une scène}** 放一个新的，**{N:Détruire les copies d'une scène}** 把它们删掉。"]]]],

  ["h2", "怎样让 prefab 的每个复制品有不同的数值？", "prefab-valeurs"],
  ["bloc", [["ul", [
    "在 prefab 的检查器里，**{N:VALEURS DE CET EXEMPLAIRE}** 部分可以改变**它自己场景里**变量的起始值。",
    "但是 Yop2D Next 现在还不能**创建**这种场景变量：只有从旧版 Yop2D 导入、本来就有这种变量的项目，才会出现这个部分。",
    "在那之前：想要一个真正不一样的复制品（更快、别的颜色），用 **{N:Dupliquer la scène}** 复制它的场景，修改复制出来的场景，再放这个新的 prefab。"]]]],

  ["h2", "怎样在游戏中创建对象的复制品？", "creer-copies"],
  ["bloc", [["ul", [
    "先放一个**模型**对象（常常是藏起来的：关掉 **{N:Visible en jeu}**），再从这 4 个节点里选一个：",
    "**{N:Créer un objet}**：复制 **{N:Objet}** 这一行里的对象，放在位置 X、Y。用来复制 **{N:L'objet impliqué (l'objet touché)}** 很方便。",
    "**{N:Créer une copie de l'objet}**：一样，但模型在 **{N:Objet B}** 里选。例如：一块石头在随机的地方掉下来，X = `random(0, 800)`。",
    "**{N:Faire apparaître une copie sur un objet}**：没有 X、Y。**{N:Objet B}**（模型）的复制品出现在对象 A（大炮、门）的**正中间**，朝向和它一样。",
    "**{N:Placer une copie d'une scène}**：复制一整个**场景**（一个 prefab），连同它的对象和节点，放在 X、Y。用 **{N:Détruire les copies d'une scène}** 删掉它们。"]],
   ["ul", [
    "用前 3 个节点时，复制品会变成 **{N:L'objet impliqué (l'objet touché)}**：下一个节点可以设置它（速度、动画……）。它是看得见的，并且在其他对象前面。",
    "复制品的**名字**和模型不一样，但会保留它的**标签**：想让它有反应（碰触、点击），要指定标签（“# enemy”），不要用名字。",
    "想发射子弹，还有 **{N:Tirer un objet}**：请看 [射击](guide:faire-tirer)。想让敌人不停地出现：[让敌人出现](guide:faire-apparitions)。"]]]],

  ["h2", "怎样销毁一个对象（或者所有敌人）？", "detruire"],
  ["bloc", [["ul", [
    "一个对象：**{N:Détruire un objet}**。碰触之后，选 **{N:L'objet impliqué (l'objet touché)}**，就能销毁被碰到的金币或敌人。",
    "同一类的所有对象：**{N:Détruire par tag}**（例如炸弹用“enemy”标签）。",
    "过一会儿再销毁：**{N:Détruire l'objet après un délai (secondes)}**（爆炸效果 0.5 秒后消失）。",
    "它的子对象（**{N:Objet Parent}**）会和它一起消失。prefab 的复制品：用 **{N:Détruire les copies d'une scène}**。"]]]],

  ["h2", "怎样把角变圆？", "arrondir-angles"],
  ["bloc", [["ul", [
    "**界面元素**（按钮、面板、列表……）：检查器 → **{N:Réglages et style…}** → **{N:Forme}**：**{N:Coins arrondis}**，然后 **{N:Arrondi des coins}**。还有 **{N:Pilule}** 和 **{N:Rond}**。",
    "**{N:Zone à plusieurs points}**（小山、斜坡）：检查器 → **{N:Arrondir les angles…}**：**{N:Un peu (petite courbe)}**、**{N:Moyen}** 或 **{N:Beaucoup (grande courbe, rampe)}**。",
    "普通的**图片**在 Yop2D Next 里不能变圆：导入之前先把它做成圆角的（角是透明的）。"]]]],

  ["h2", "怎样在游戏中改变对象的颜色？", "changer-couleur"],
  ["bloc", [["ul", [
    "**形状**（方块、圆）、**文字**或按钮：用 **{N:Modifier la couleur}** 节点。写一个颜色名（red、green、blue、yellow、black、white……）或者像 `#FF8800` 这样的代码。",
    "**图片**：**{N:Modifier la couleur}** 会给它染上选的颜色（白色 = 它本来的颜色）。用 **{N:Filtre de couleur}**（黑白、怀旧、反色；选“None”就恢复），或者用 **{N:Couleur d'équipe (remplace le rose du dessin)}** 给图画的一部分上色。",
    "想让它变透明：**{N:Fondu}** 或 **{N:Transparence}**。"]]]],

  ["h2", "怎样让对象闪烁（被打中的时候）？", "clignoter"],
  ["bloc", [["ul", [
    "用 **{N:Clignoter}** 节点：选对象、速度和时长，时长用**毫秒**（1000 = 1 秒；0 = 一直闪）。再用一个设为停止的 **{N:Clignoter}** 就能让它停下。",
    "闪烁本身**不会**让它无敌。要无敌：被打中时把变量“invincible”设为 1，**{N:Attendre}** 1 秒，再设回 0。",
    "扣一条命之前，用 **{N:Si une variable…}** 检查“invincible”是不是 0。请看 [3 条命](guide:faire-vies)。"]]]],

  ["h2", "怎样把图片翻过来（朝左看）？", "retourner-image"],
  ["bloc", [["ul", [
    "用 **{N:⚙ Comportement de l'objet}** 移动的**角色**（**{N:Personnage de plateforme}**、**{N:Patrouille (va-et-vient)}**、**{N:Personnage vu de dessus}**）会**自己**转身。只要告诉它你的图画朝哪边看：**{N:Son image regarde}** **{N:à gauche}** 或 **{N:à droite}**。",
    "其他情况：用 **{N:Effet miroir (retourner)}** 节点（Horizontal = 左 / 右，Vertical = 上 / 下）。**{N:Sens}** 设置：“翻转（每次都切换）”每运行一次就翻一次（翻两次 = 回到原样）；“已翻转”总是翻过来；“正常方向”恢复原样。",
    "想指定朝哪一边，用 **{N:Modifier une propriété}**：横向大小设为 -1（翻过来）或 1（正常）。"]]]],

  ["h2", "怎样让对象一直转个不停？", "tourner-continu"],
  ["bloc", [["ul", [
    "用 **{N:Faire tourner l'objet en continu}** 节点，例如放在 **{N:Au démarrage}** 里：速度是每秒多少度（360 = 每秒转一圈，负数 = 反方向转，0 = 停下）。锯子、轮子、螺旋桨都可以用。",
    "**3D 里**，金币或奖励物品：检查器 → **{N:Tourne sur lui-même (degrés par seconde)}**（布景或可穿过的对象）。想转一个精确的角度：用 **{N:Tourner (3D)}**。",
    "游戏暂停时，转动会停下。"]]]],

  ["h2", "怎样在游戏中把一个对象挂到另一个对象上？", "accrocher"],
  ["bloc", [["ul", [
    "让一个对象**跟着**另一个对象：用 **{N:Lier deux objets}**（A = 跟着走的那个，B = 被跟着的那个）。它就是检查器里的 **{N:Objet Parent}**，只不过是在游戏中用。B 移动**和转动**时，A 都会跟着。要放开：用同一个节点，**操作**设置选“分离：A 不再跟随任何对象”。",
    "用**物理**（钟摆、桥、绳子、汽车）：2D 里用 **{N:Relier deux objets}**（两个对象都要有物理行为），3D 里用 **{N:Attacher deux objets (3D)}**；想解开就用 **{N:Couper une liaison}** 或 **{N:Détacher (3D)}**。",
    "**3D 里**，让会动的角色手里拿着剑或火把：用 **{N:Accrocher à une main (3D)}**。"]]]],

  ["tip", "还是找不到？看看 [“怎么做？”小卡片](comment-faire.html) 和 [我的游戏不能用](guide:depannage)。"]]}
