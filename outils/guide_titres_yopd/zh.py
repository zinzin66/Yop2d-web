"""Guide « Faire un beau titre » (YopNext), en chinois simplifié (mêmes blocs que fr.py)."""
TITRE = "给你的游戏做一个漂亮的标题"
MENU = "标题"
SOUS_TITRE = "指南 · 附截图"
DESCRIPTION = "在 YopNext 中，标题工具能把文字变成游戏标志：12 种模板、成套的颜色、立体感、字里的图片和动画，一个节点都不用。"
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ 适用于 YopNext 测试版 252 及以后。截图为法语界面。"
PIED = "YopNext · 标题工具"
BLOCS = [
 ('h2', "我们要做什么", 'but'),
 ('p', "**{N:Titres}**工具能把几个字变成**真正的游戏标题**：金色、冰块或火焰的字，带有立体感、阴影，甚至还有动画。一切都是点一点就能完成，**不需要任何画图软件**。"),
 ('tip', "赶时间？打开工具，写下你的标题，点按一个模板，再点按**{N:Poser dans la scène}**。这样就好了。"),

 ('h2', "1. 打开工具", 'ouvrir'),
 ('p', "在 2D 场景里，点按**{N:Outils}**，然后点按**{N:Titres...}**。"),
 ('img', 'menus/{langue}/outils.png', "{N:Outils}菜单：{N:Titres...}在{N:Images et décors}这一组里"),
 ('p', "场景里已经有文本了？打开[文本窗口](guide:texte)的**{N:Style}**页面，点按**{N:En faire un titre...}**：工具打开时，你的文字已经在里面了。"),

 ('h2', "2. 写标题，选模板", 'modele'),
 ('ol', [
  "在图片上方的输入框里写下你的标题。**{N:+ Ligne}**可以加一行，最多四行。",
  "在左边的十二种**{N:Modèles}**里点按一种：每一种都用它自己的样式来显示。",
  "用两根手指在图片上放大或移动画面。**{N:Ajuster}**让画面恢复原位，**{N:Fond}**改变后面的颜色，用来检查标题是不是一直看得清。",
 ]),
 ('img', 'titres_1.jpg', "{N:Dessin animé}模板和{N:Couleurs}页面"),
 ('tip', "点按图片里标题的某个部分，比如它的描边：工具会自动打开对应的设置。"),

 ('h2', "3. 颜色", 'couleurs'),
 ('ul', [
  "**{N:Un toucher, tout change}**：十二组搭配得很好看的颜色。先从这里开始。",
  "**{N:Surprends-moi}**会随机改变一切：模板、颜色、字体、形状和动画。再点一次，就会换一个新点子。",
  "**{N:L'intérieur des lettres}**：**{N:Uni}**、**{N:Dégradé}**、**{N:Métal}**或**{N:Image}**。",
  "再往下，每个按钮只改变一种颜色：上部、下部、描边、阴影……",
 ]),

 ('h2', "4. 字的形状", 'lettres'),
 ('img', 'titres_2.jpg', "{N:Lettres}页面：形状、间距和字体"),
 ('ul', [
  "**{N:Droit}**、**{N:Arc}**、**{N:Vague}**、**{N:Gonflé}**或**{N:Dansant}**：整行字的形状。",
  "**{N:Entre les lettres}**和**{N:Entre les lignes}**让文字变松或变紧，**{N:Penché}**让字斜过来。",
  "**{N:Police}**改变字的样子。你也可以用自己的字体。",
 ]),

 ('h2', "5. 特效", 'effets'),
 ('img', 'titres_3.jpg', "{N:Effets}页面：点按 ON 或 OFF 来打开或关闭，点按名字来调整"),
 ('p', "一共有七种：**{N:Contour}**、**{N:Deuxième contour}**、**{N:Épaisseur 3D}**、**{N:Bord en relief}**、**{N:Brillance}**、**{N:Ombre}**和**{N:Lueur}**。"),
 ('tip', "常常只要一圈深色的描边和一个阴影，标题在哪里都能看得清。"),

 ('h2', "6. 在字里放图片", 'image'),
 ('img', 'titres_4.jpg', "{N:Image}页面：熔岩、木头、草地、星星、石头、虎纹和圆点"),
 ('p', "点按一张图片：它就会填满这些字。**{N:Mes images...}**显示你项目里的图片。"),

 ('h2', "7. 让标题动起来", 'animer'),
 ('img', 'titres_5.jpg', "{N:Animer}页面：动画会在图片里播放"),
 ('ul', [
  "**{N:Reflet}**：一道光从字上扫过。",
  "**{N:Respire}**：标题轻轻地变大又变小。",
  "**{N:Flotte}**：它会上下浮动。",
  "**{N:Arrive}**：它在场景开始时出现。",
  "**{N:Néon}**：它像霓虹灯招牌一样闪烁。",
 ]),
 ('p', "**{N:Vitesse}**调节快慢。动画在游戏里会自己播放，**一个节点都不用**。"),

 ('h2', "8. 把它放进游戏", 'poser'),
 ('ol', [
  "给你的样式起个名字（左上角）。",
  "点按**{N:Poser dans la scène}**：标题会出现在场景里，它的样式保存在**{N:Mes titres}**中。",
  "把它拖到合适的位置，和其他对象一样。",
 ]),
 ('ul', [
  "你是从**场景里已有的**文本开始的吗？那就点按**{N:Enregistrer}**：这个文本会换上新样式。点按{N:Poser dans la scène}的话，会多出第二个标题。",
  "在**{N:Bibliothèque...}**里，选择**{N:Titres}**会显示你的标题和各种模板：点一下就能放上去。",
 ]),
 ('p', "标题仍然是真正的文本：**{N:Modifier le texte}**节点可以用，像 `{score}` 这样的分数也可以用。想变回普通的字，就在它的设置里，把**{N:Style du titre}**选为**{N:Aucun}**。"),
 ('att', "标题可以放在 2D 场景里，或者放在 HUD（固定显示在游戏画面最上层的内容）里，但不能放在 3D 场景的对象中间。"),
]
