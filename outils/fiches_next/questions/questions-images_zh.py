# questions-images.py 的简体中文翻译（结构与 T["en"] 相同；{N:...} 保持原样）。
T = {
 "titre_page": "关于图片、动画和绘图工具的问题 | Yop2D Next",
 "description": "做动画、切分精灵图、去掉图片背景、清晰的像素画、瓦片地图、视差背景、阴影、模糊：Yop2D Next 的回答。",
 "h1": "关于图片、动画和绘图工具的问题",
 "carte": ["图片和动画", "动画、精灵图、背景、瓦片、像素画……"],
 "blocs": [
  ["p", "关于 Yop2D Next 里**图片**、**动画**和**绘图工具**的问题，每个都有简短的回答。**粗体**的名字就是你在屏幕上看到的名字。"],
  ["tip", "有看不懂的词？请看 [Yop2D 词汇表](guide:glossaire)。"],
  ["h2", "怎样做一个动画（走路、跳跃）？", "creer-animation"],
  ["bloc", [["ol", [
   "点 **{N:Ajouter}** → **{N:Outils}** → **{N:Animations}**。",
   "点 **+**，给动画起个名字（例如 **hero_walk**）。",
   "点 **{N:+ Ajouter des images (plusieurs d'un coup)}**：按顺序选图片（在 **{N:Projet}**、图库里，或者用 **{N:Importer depuis la tablette}**），然后点 **{N:Valider}**。",
   "更快的办法：从 **{N:Bibliothèque Yop2D Next}** 里拿一个“带动画”放进来的角色、一张切分好的精灵图（看下一个问题），或者用 **{N:Atelier personnage}**。",
   "让它播放：用一个行为（看“给动画起名字”那个问题），或者用 **{N:Jouer l'animation}** 节点。"]]]],
  ["h2", "怎样把一张精灵图变成动画？", "planche-animation"],
  ["bloc", [["ol", [
   "点 **{N:Ajouter}** → **{N:Outils}** → **{N:Découper une planche}**，然后选那张大图片（或者导入它）。",
   "设置 **{N:Colonnes}** 和 **{N:Lignes}**：Yop2D 已经建议了一个数字。空的格子会被跳过。",
   "选 **{N:Une animation par ligne}**（Yop2D 会建议 walk_down、walk_left 这样的名字；点 ✎ 可以改）或者 **{N:Choisir les images à la main}**（按顺序点格子）。",
   "点 **Create…** 按钮（上面写着动画的数量）：动画会出现在 **{N:Animations}** 里，也会出现在 **{N:Jouer l'animation}** 节点里。",
   "还有一个办法：**{N:RESSOURCES}** 面板，**{N:Fichiers}** 标签页，点图片 → **{N:Découper en animations}**。"]]]],
  ["h2", "怎样给动画起名字，让它们自己播放？", "noms-animations"],
  ["bloc", [["ul", [
   "用 **{N:Personnage de plateforme}** 时：名字里要有 **idle**、**walk**、**jump**、**climb** 或 **crouch**（法语词 repos、marche、saut、grimpe、accroupi 也可以）。",
   "用 **{N:Personnage vu de dessus}** 时：再加上方向，例如 **walk_up**、**walk_down**、**walk_left**、**walk_right**。",
   "有好几个角色？名字前面加上对象的名字：**hero_walk**、**villain_walk**。",
   "检查一下：**{N:⚙ Comportement de l'objet}**，**{N:ANIMATIONS JOUÉES TOUTES SEULES}** 部分。点一行就能自己选动画；**{N:(automatique, par le nom)}** 会改回按名字选。",
   "完整的做法：[随着移动播放动画](guide:faire-animations)。"]]]],
  ["h2", "怎样用节点播放动画？", "jouer-animation-noeud"],
  ["bloc", [["ul", [
   "**{N:Jouer l'animation}** 节点：选对象、动画、速度（每秒几张图）和要不要循环。例如：**{N:Au démarrage}** → **{N:Jouer l'animation}**。",
   "**{N:Arrêter l'animation}** 会回到第一张图；**{N:Pause de l'animation}** 和 **{N:Reprendre l'animation}** 让它停住、再继续；**{N:Vitesse de l'animation}** 让它变慢或变快。",
   "节点开始的动画在播放的时候，比行为自动播放的动画更优先（做攻击动作时很方便）。"]]]],
  ["h2", "怎样去掉图片的背景？", "effacer-fond"],
  ["bloc", [["ol", [
   "点 **{N:Ajouter}** → **{N:Outils}** → **{N:Retoucher une image}**，选图片。或者点一下对象，再点检查器里的 **{N:Retoucher l'image…}**。",
   "**{N:Effacer le fond}** 工具：点背景，它就变透明了。如果边上还留着一点，调一下 **{N:Tolérance}**。",
   "最后用 **{N:Gomme}** 擦干净，再用 **{N:Rogner les bords vides}** 去掉周围的空白。",
   "**{N:Enregistrer}** 会替换这张图片（用到它的对象也会一起变）；**{N:Enregistrer une copie}** 会保留原图。"]]]],
  ["h2", "为什么我的像素画是模糊的？", "pixel-art-flou"],
  ["bloc", [["ul", [
   "一张小图片被放大时会被平滑处理：像素就变模糊了。",
   "**{N:Menu}** 按钮 → **{N:Réglages du jeu}** → 勾上 **{N:Pixel art : pixels nets}**，然后点 **{N:Valider}**。像素会一直是清晰的小方块。",
   "这个设置对整个项目有效：如果你的图片是高清画的，就不要勾。"]]]],
  ["h2", "怎样用手指画草和花？", "peindre-herbe"],
  ["bloc", [["ol", [
   "在 2D 场景里，点 **{N:Ajouter}** → **{N:Outils}** → **{N:Pinceau de décor}**。",
   "**{N:Ajouter des images…}**：草、花、小石子。点一个或好几个（它们会混在一起）。",
   "一根手指 = 画，两根手指 = 移动和缩放。**{N:Gomme}** 用来擦掉。选 **{N:Devant}** 或 **{N:Derrière}** 角色。",
   "点 **{N:Terminé}**：你画的所有东西会变成一个 **{N:Décor peint}** 对象。它不会挡住任何东西，除非你勾上 **{N:Bloque les personnages}**。"]]]],
  ["h2", "怎样让树在风中摇摆？", "arbre-vent"],
  ["bloc", [["ol", [
   "点 **{N:Ajouter}** → **{N:Outils}** → **{N:Animer un décor}**，然后选树的图片（或者旗子、火焰……）。",
   "**{N:1 Squelette}** 步骤：**{N:Poser pour moi}** 会放好一串串骨头。第 1 个点固定不动，尖端动得最多。",
   "**{N:3 Animer}** 步骤：选动作（**{N:Balancer au vent}**、**{N:Drapeau, tissu}**、**{N:Flamme, bougie}**……）。",
   "**{N:4 Dans le jeu}** 步骤：勾上 **{N:Bouge dès le départ du jeu}**（不然它会一动不动），然后点 **{N:Poser dans la scène}**。"]]]],
  ["h2", "怎样做瓦片地图？", "decor-tuiles"],
  ["bloc", [["ol", [
   "在 2D 场景里，点 **{N:Ajouter}** → **{N:Décors}** → **{N:Décor en tuiles}**：会打开 **{N:Configurer les tuiles}** 窗口。",
   "**{N:Changer d'image}**：选那张满是瓦片的图片。检查 **{N:Taille d'une case}**（Yop2D 常常能猜出来）和 **{N:Taille de la carte (en cases)}**。",
   "**{N:Marquer les tuiles solides}**：点那些挡住玩家的瓦片（地面、墙），它们会变成橙色。然后点 **{N:Valider}**。",
   "在检查器里点 **{N:Peindre}**：用手指放瓦片（**{N:Gomme}**、**{N:Rectangle}**、**{N:Remplir}**、**{N:Pipette}**）。"]]]],
  ["h2", "怎样导入用 Tiled 做的关卡？", "niveau-tiled"],
  ["bloc", [["ul", [
   "把关卡（.tmx 或 .tmj）和它的瓦片图片放进一个 **.zip** 里。",
   "在 2D 场景里：**{N:Ajouter}** → **{N:Fichiers}** → **{N:Niveau Tiled}**，然后选这个 zip。",
   "每个瓦片图层会变成一个 **{N:Décor en tuiles}**。带有 \"solid\" 或 \"collision\" 属性的瓦片会变成实心的。对象图层会变成区域，它们的类型会变成标签。"]]]],
  ["h2", "怎样让对象一步一步地移动（动作）？", "mouvement-etapes"],
  ["bloc", [["ol", [
   "点 **{N:Ajouter}** → **{N:Outils}** → **{N:Créer un mouvement}**，然后选要移动的 **{N:Objet de la scène}**。",
   "点 **{N:+ Étape}**，再把对象拖到这一步它该在的地方。设置 **{N:Durée jusqu'à l'étape suivante}** 和 **{N:Allure}**（还有旋转、大小、透明度）。",
   "**{N:Voir}** 显示效果；**{N:Boucle}** 让它重新开始。点 **{N:Enregistrer}** 并起个名字。",
   "在 **{N:Blueprint}** 里：**{N:Jouer le mouvement (étapes)}**（对象 + 动作的名字）。**{N:Arrêter le mouvement}** 会让它停在原地。",
   "只是一个来回移动的平台：[会动的平台](guide:faire-plateforme-mobile)。"]]]],
  ["h2", "怎样做一个滚动得更慢的背景（视差）？", "fond-parallaxe"],
  ["bloc", [["ul", [
   "你需要一个会移动的摄像机：[跟着主角的摄像机](guide:faire-camera)。",
   "然后 **{N:Au démarrage}** → **{N:Défilement du décor (profondeur)}**：选背景对象（山、天空），写 **0.5**。它会以一半的速度滚动：看起来很远。",
   "**1** = 正常；越小 = 越远（**0** = 贴在屏幕上不动）；比 1 大 = 在前面，在近景里。",
   "每一层背景加一个节点（例如天空 0.2，山 0.5）。"]]]],
  ["h2", "怎样在对象下面加阴影？", "ombre-objet"],
  ["bloc", [["ul", [
   "**{N:Ombre sous l'objet}** 节点：对象下面一个柔和的阴影，对象移动时它会跟着。例如：给主角用 **{N:Au démarrage}** → **{N:Ombre sous l'objet}**。",
   "你可以设置它的浓淡、宽度和高度。想去掉它：用同一个节点，选**否**。",
   "用标签的话，这个标签的所有对象会一下子都有阴影。"]]]],
  ["h2", "怎样让图片变模糊（背景）？", "image-floue"],
  ["bloc", [["ul", [
   "**{N:Flou de l'objet}** 节点：给远处的布景加一点模糊（3 到 6），会更有深度感。**0** = 重新变清晰。用标签的话，整组对象都会变模糊。",
   "想让模糊一直在图片本身里：**{N:Retoucher une image}** → **{N:Contour, ombre, flou…}** → **{N:Flou}**。"]]]],
  ["tip", "想让主角走路、跳跃、停下时都有对的动画：[随着移动播放动画](guide:faire-animations)。"]
 ]
}
