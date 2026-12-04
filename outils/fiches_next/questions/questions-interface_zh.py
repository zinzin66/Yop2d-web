# questions-interface.py 的简体中文翻译（结构与 T["en"] 相同；{N:...} 保持原样）。
T = {
 "titre_page": "关于 Yop2D Next 编辑器的问题 | Yop2D Next",
 "description": "做 2D 或 3D 游戏、检查器、场景、文件、视图、网格、撤销、日志、检查我的游戏：Yop2D Next 编辑器，一个问题一个问题讲清楚。",
 "h1": "关于 Yop2D Next 编辑器的问题",
 "carte": ["关于编辑器的问题", "场景、检查器、视图、撤销、日志……"],
 "blocs": [
  ["p", "你用来做游戏的这个画面是怎么用的？这里是大家最常问的问题，每个都有简短的回答。**粗体**的名字就是你在屏幕上看到的名字。"],
  ["tip", "有看不懂的词？请看 [Yop2D 词汇表](guide:glossaire)。在找某个按钮？请看 [在哪里找到……？](guide:ou-trouver)。"],
  ["h2", "怎样做一个新游戏（2D 或 3D）？", "nouveau-jeu"],
  ["bloc", [["ol", [
   "在主页上，点 **{N:Nouveau jeu}**（或者 **{N:Mes projets}** → **{N:Nouveau jeu}**）。",
   "输入游戏的名字，然后点 **{N:Créer}**。编辑器会打开第一个空的 **2D** 场景。",
   "要做 **3D** 游戏：在左边的 **{N:RESSOURCES}** 面板里，**{N:SCÈNES}** 部分，点 **+** → **{N:Scène 3D}**，起个名字，再点 **{N:Créer}**。",
   "点这个 3D 场景（它已经打开了）→ **{N:Scène de départ du jeu}**。然后你可以删掉第一个 2D 场景。",
   "一个游戏里可以既有 2D 场景，也有 3D 场景。"]]]],
  ["h2", "检查器是做什么用的？", "inspecteur"],
  ["bloc", [["ul", [
   "就是右边的 **{N:INSPECTEUR}** 面板。点场景里的一个对象：检查器会显示**它的设置**。",
   "最上面是它的名字（点一下就能给对象改名）。下面是 **{N:⚙ Comportement de l'objet}**（它怎么动）、**{N:Position et taille}**、**{N:Devant / derrière (Z)}**、**{N:Pour les nœuds (tag, parent)}**、**{N:Réglages de l'objet}**（图片、颜色、文字……）。",
   "在 3D 场景里，检查器最上面的 ⚙ **{N:Scène}** 按钮会打开 **{N:Réglages de la scène 3D…}**。",
   "面板关上了？点屏幕右上角的箭头。在小手机上，一次只能打开一个面板。"]]]],
  ["h2", "场景的对象列表是做什么用的？", "liste-objets"],
  ["bloc", [["ul", [
   "在左边的 **{N:RESSOURCES}** 面板里，带着场景名字的“……的对象”部分会列出场景里的**所有对象**，连藏在别的对象后面的也有。最前面的那个排在最上面。",
   "点一个名字就能**选中**这个对象：它的设置会在检查器里打开。对象有 6 个或更多时，可以用 **{N:Filtrer les objets}** 按名字找对象。",
   "每个对象的右边有：**眼睛**（**{N:Visible en jeu}**）和**锁**（**{N:Verrouillé (ne bouge pas au doigt)}**）。",
   "**长按**一个对象，再把它拖到另一个对象上：它就变成那个对象的**子对象**（会一直跟着它）。放到空的地方：它就不再有父对象了。",
   "标题栏上的 **+** 会打开 **{N:Ajouter}** 窗口，用来添加对象。"]]]],
  ["h2", "怎样添加、改名、复制或删除场景？", "scenes"],
  ["bloc", [["ul", [
   "左边的 **{N:RESSOURCES}** 面板，**{N:SCÈNES}** 部分。",
   "**添加**：标题栏上的 **+** → **{N:Scène 2D}** 或 **{N:Scène 3D}** → 起个名字 → **{N:Créer}**。",
   "**打开**另一个场景：点它的名字。",
   "点**已经打开**的那个场景，会出现它的菜单：**{N:Renommer la scène}**、**{N:Dupliquer la scène}**、**{N:Scène de départ du jeu}**、**{N:Supprimer la scène}**。写着这个场景名字的节点会跟着用新名字。",
   "小心：删除场景也会删除它的对象，而且 **{N:Annuler|geste}** 不能把它找回来。要在游戏中从一个场景去另一个场景：请看 [切换场景](guide:faire-changer-scene)。"]]]],
  ["h2", "怎样选择游戏从哪个场景开始？", "scene-depart"],
  ["bloc", [["ul", [
   "打开你想要的场景，然后在 **{N:SCÈNES}** 部分再点它一下 → **{N:Scène de départ du jeu}**。它会移到列表最上面，带一个 ★。",
   "做好的游戏（APK、网页游戏）会从这个场景开始。",
   "在编辑器里，**{N:Jouer}** 会运行**正在打开**的场景，让你马上试一试。"]]]],
  ["h2", "“文件”部分是做什么用的？", "fichiers"],
  ["bloc", [["ul", [
   "在 **{N:RESSOURCES}** 面板的最下面：**你的项目里的所有东西**（图片、声音、字体、动画、视频、移动、标题、文字……），按种类排好，还有 **{N:Chercher un fichier…}**。",
   "**{N:Importer (tout)}** 会加入你自己的文件，并自动把它们排好。**+ {N:Dossier}** 可以给图片或声音建一个文件夹。",
   "点一张图片：**{N:Poser dans la scène}**、**{N:Retoucher}**、**{N:Renommer}**、**{N:Remplacer}**、**{N:Découper en animations}**、**{N:Supprimer}**。点一个声音就能听它。",
   "**长按**一个文件：**{N:Renommer}**、**{N:Supprimer}**，如果是图片、声音或字体，还有 **{N:Déplacer vers…}**（放进一个文件夹）。用到它的对象和节点会跟着改。"]]]],
  ["h2", "怎样放大缩小、在场景里移动？", "zoom-deplacer"],
  ["bloc", [["ul", [
   "**在 2D 里**：一根手指在空的地方拖动，就能移动画面；**两根手指**张开或捏合，就能放大缩小。",
   "**在 3D 里**：一根手指在空的地方拖动，会**绕着**场景转；**两根手指**可以放大缩小和移动画面。",
   "找不到东西了？**{N:Vue}** → **{N:Recentrer sur l'écran du jeu}**（在 3D 里：**{N:Recentrer sur les objets}**）。**{N:Vue}** 里也有 **{N:Zoom +}** 和 **{N:Zoom −}**。",
   "在 **{N:Blueprint}** 里：也是用两根手指，**{N:Tout voir}** 按钮会显示所有节点。"]]]],
  ["h2", "“视图”按钮是做什么用的？", "bouton-vue"],
  ["bloc", [["ul", [
   "它设置的是**你**在编辑器里看到的东西（不是游戏）：**{N:Grille aimantée}**、**{N:Recentrer sur l'écran du jeu}**、**{N:Zoom +}**、**{N:Zoom −}**。",
   "在 3D 里：**{N:Recentrer sur les objets}**、**{N:Utiliser cette vue pour le jeu}**（如果没有让镜头跟着的主角，游戏就从这个视角开始）和 **{N:Réglages de la scène 3D…}**（太阳、天空、雾、画质……）。",
   "在 2D 里，虚线框出的是游戏画面：就是玩家会看到的部分。"]]]],
  ["h2", "“吸附网格”是做什么用的？", "grille-aimantee"],
  ["bloc", [["ul", [
   "**{N:Vue}** → **{N:Grille aimantée}**：会出现一个网格，你拖动对象时，它会**吸**到网格线上。用来把平台或墙排整齐很方便。",
   "网格线之间的距离在 **{N:Menu}** → **{N:Réglages du jeu}** → **{N:Taille de la grille}** 里设置（10 到 200）。",
   "再点一次 **{N:Grille aimantée}** 就能关掉它。"]]]],
  ["h2", "做错了怎样撤销？", "annuler"],
  ["bloc", [["ul", [
   "编辑器最上面的 **{N:Annuler|geste}** 按钮；**{N:Refaire}** 会把你刚撤销的东西找回来。**{N:Blueprint}** 里也有自己的 **{N:Annuler|geste}** 和 **{N:Refaire}** 按钮。",
   "只要你一直在同一个场景里，Yop2D 会记住**最近 60 次修改**。如果你换了场景，或者去了 **{N:Blueprint}**，记录就从零开始。",
   "**{N:Annuler|geste}** 不能找回被删除的场景。"]]]],
  ["h2", "怎样在场景里贴一张便利贴？", "post-it"],
  ["bloc", [["ul", [
   "在 2D 场景里：**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Note}**。在检查器里（**{N:Texte}**）写下你的文字。",
   "便利贴**只在编辑器里看得到**：玩家永远看不到。很适合给自己留个提醒（“这里放一扇门”）。",
   "在 **{N:Blueprint}** 里，**{N:Post-it}** 按钮可以在节点中间放一张便利贴，**{N:Cadre}** 可以在一组节点外面画一个框。"]]]],
  ["h2", "“检查我的游戏”是做什么用的？", "verifier-mon-jeu"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Vérifier mon jeu}**（或者 **{N:Blueprint}** 里的 **{N:Vérifier}** 按钮）：Yop2D 会读一遍你的整个游戏，什么都不改，找出常见的错误。",
   "**{N:À CORRIGER}**：让节点不能工作的问题（没选对象、变量不存在、节点什么都没连、缺少文件……）。",
   "**{N:CONSEILS}**：常常缺少的东西（从来没用到的区域、没有音乐……）。",
   "**{N:Voir le nœud}** 或 **{N:Voir l'objet}** 会直接带你去问题所在的地方。也请看 [我的游戏不能用](guide:depannage)。"]]]],
  ["h2", "“日志”是做什么用的？", "journal"],
  ["bloc", [["ul", [
   "在 **{N:Jouer}** 的时候，它会带着时间记下**你的游戏的消息**和**节点的问题**：帮你弄明白哪里不对。",
   "打开方法：游戏中右上角的 **{N:Journal}** 按钮，或者 **{N:Menu}** → **{N:Journal}**。",
   "**{N:Noter dans le journal (pour déboguer)}** 节点会把你想要的东西写进日志（比如分数的值）：你就能看出你的某一部分节点到底有没有运行。",
   "**{N:Copier}** 会复制全部内容（拿去 Discord 或给 AI 看）；**{N:Effacer}** 会清空日志。玩你游戏的人永远看不到它。"]]]],
  ["h2", "“问 AI”是做什么用的？", "demander-ia"],
  ["bloc", [["ol", [
   "**{N:Menu}** → **{N:Demander à une IA}**（或者在 **{N:Blueprint}** 里，**{N:Aide}** → **{N:Demander à une IA}**）。",
   "选择你的 AI（ChatGPT、Gemini、Claude……）。",
   "点 **{N:Message pour l'IA}**：Yop2D 会复制一段向 AI 介绍 Yop2D 的消息。在 Blueprint 里，**{N:Mes nœuds}** 还会复制你的节点。",
   "把消息粘贴给 AI，然后写下你想做什么，以及实际发生了什么。",
   "Yop2D 自己什么都不发送：是你自己粘贴文字。"]]]],
  ["tip", "找不到你的问题？请看 [在哪里找到……？](guide:ou-trouver)、[……有什么不同？](guide:differences) 和 [我的游戏不能用](guide:depannage)。"]
 ]
}
