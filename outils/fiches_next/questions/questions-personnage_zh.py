# questions-personnage.py 的简体中文翻译（结构与 T["en"] 相同；{N:...} 保持原样）。
T = {
 "titre_page": "关于角色和操作的问题 | Yop2D Next",
 "description": "摇杆、动作按钮、奔跑、二段跳、两个玩家、手柄、分块的角色、会说话的头像、存档点、蹦床：Yop2D Next 的回答。",
 "h1": "关于角色和操作的问题",
 "carte": ["关于角色的问题", "摇杆、按钮、二段跳、手柄、存档点……"],
 "blocs": [
  ["p", "你的主角、屏幕上的操作按钮和它的动作：这里是大家最常问的问题。主角的设置在 **{N:⚙ Comportement de l'objet}** 里（请看 [关于行为的问题](guide:questions-comportement)）。"],
  ["tip", "有看不懂的词？请看 [Yop2D 词汇表](guide:glossaire)。"],
  ["h2", "怎样加一个摇杆？", "ajouter-joystick"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** 按钮（+）→ **{N:Interactifs}** → **{N:Joystick}**，然后点 **{N:Ajouter}**。把它放在屏幕左下角。",
    "你的主角必须是 **{N:Personnage de plateforme}** 或 **{N:Personnage vu de dessus}**，并且 **{N:Commandes}** 设为 **{N:Joystick}**：它会自己跟着摇杆走，不需要节点。",
    "在 3D 里，**{N:Personnage à la 3e personne}** 屏幕上已经有自己的摇杆了。别的 3D 对象：用 **{N:Déplacer au joystick (3D)}** 节点。",
    "给你自己的节点用：**{N:Si joystick}**，或者公式 `=joystick.x` 和 `=joystick.y`（在 -1 到 1 之间）。"]]]],
  ["h2", "怎样加一个动作按钮（射击、跳跃）？", "bouton-action"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Interactifs}** → **{N:Bouton d'action}**：一个圆按钮，就像手柄上的一样。给它起个名字，比如 **shoot**。",
    "在 **{N:Blueprint}** 里：**{N:Au clic sur un objet}**（对象 **shoot**）→ 你想做的事：**{N:Tirer un objet}**、**{N:Jouer un son}**……",
    "想让手指按着就一直射击：**{N:Doigt maintenu sur un objet}** → **{N:Pas plus d'une fois toutes les…}**（0.3 秒）→ **{N:Tirer un objet}**。",
    "跳跃不需要节点：[用按钮跳跃](guide:faire-sauter-bouton)。射击：[发射子弹](guide:faire-tirer)。"]]]],
  ["h2", "怎样让主角在按住按钮时奔跑？", "courir"],
  ["bloc", [["ol", [
    "放一个 **{N:Bouton d'action}**，起名叫 **run**。",
    "**{N:Doigt maintenu sur un objet}**（run）→ **{N:Changer le comportement}**（你的主角，**{N:Vitesse}**：**{N:Rapide}**）。",
    "**{N:Fin de clic}** → **{N:Changer le comportement}**（你的主角，**{N:Vitesse}**：**{N:Normale}**）：手指一松开，它就又开始走路。",
    "想要更细的速度（泥地、奖励）：用 **{N:⚙ Comportement de l'objet}** 里的 **{N:La vitesse suit une variable (en %)}**。"]]]],
  ["h2", "怎样做二段跳？", "double-saut"],
  ["bloc", [["ol", [
    "主角（**hero**）：**{N:Personnage de plateforme}**，在 **{N:Bouton pour sauter}** 里放一个 **jump** 按钮（请看 [用按钮跳跃](guide:faire-sauter-bouton)）。这个设置负责第一次跳。",
    "创建一个 **jumps** 变量：**{N:Nombre entier}**，初始值 0。",
    "**{N:Au clic sur un objet}**（jump）→ **{N:Si au sol}**（hero）→ 假的出口 → **{N:Si une variable…}**（jumps 等于 0）→ 真的出口 → **{N:Impulsion (saut)}**（hero，-15）→ **{N:Modifier une variable}**（jumps = 1）。",
    "**{N:À chaque image}** → **{N:Si au sol}**（hero）→ 真的出口 → **{N:Modifier une variable}**（jumps = 0）：回到地面后，它又可以跳两次了。"]]]],
  ["h2", "两个玩家怎样在同一台平板上玩？", "deux-joueurs"],
  ["bloc", [["ul", [
    "主角 1：**{N:Commandes}** 设为 **{N:Joystick}**，屏幕左边放一个 **{N:Joystick}**。",
    "主角 2：**{N:Commandes}** 设为 **{N:Boutons}**，按钮放在右边：**{N:Bouton gauche}**、**{N:Bouton droite}**、**{N:Bouton pour sauter}**……",
    "每个玩家把手指放在自己那一边：同时用好几根手指也可以。",
    "Yop2D Next 现在还不能把第二个摇杆连到第二个主角上：设为 **{N:Joystick}** 的主角都会跟着第一个摇杆走。"]]]],
  ["h2", "怎样用手柄玩？", "manette"],
  ["bloc", [["ul", [
    "连上手柄（USB 线或蓝牙）：什么都不用设置，马上就能用，2D 和 3D 都可以。",
    "左摇杆或方向键的作用和屏幕上的摇杆一样：设为 **{N:Joystick}** 的主角会跟着它们走。",
    "A 键 = 跳，B 键 = 动作，X 键 = 跑：它们就像手指按在你游戏里名字以 **jump**（或 saut）、**action**、**run**（或 courir）开头的按钮上。B 键也会启动 **{N:Au bouton Action}** 事件。",
    "在 3D 里，右摇杆用来转动摄像机。"]]]],
  ["h2", "怎样做一个分块的、会走路的角色？", "personnage-morceaux"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Outils}** → **{N:Atelier personnage}**。",
    "**{N:Nouveau : découper mon image (une seule image)}**（一个从侧面看的角色），或者 **{N:Nouveau : j'ai déjà les morceaux (une image par morceau)}**。",
    "用手指把各个部分剪出来（头、身体、手臂、腿），然后把圆圈放在关节上：**{N:Poser pour moi}** 会帮你放好。",
    "**{N:3 Animer}**：勾选你想要的 **{N:Mouvements prêts}**（走路、跳跃、攻击……）。",
    "**{N:4 Dans le jeu}**：**{N:Poser dans la scène}**（它会实时动起来），或者 **{N:Créer les animations}**：做出 **{N:Personnage de plateforme}** 能自己认出来的动画。"]]]],
  ["h2", "怎样做一个会说话、会眨眼的头像？", "portrait"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Outils}** → **{N:Portrait animé}** → **{N:Nouveau portrait (une image d'un personnage vu de face)}**。",
    "**{N:1 Visage}**：沿着头、眼睛和嘴巴画一圈（或者点 **{N:Trouver pour moi}**）。**{N:2 Expressions}**：用 **{N:Nouvelle expression}** 加上开心、难过……",
    "**{N:4 Dans le jeu}** → **{N:Poser dans la scène}**：它会自己眨眼、歪头和呼吸。",
    "节点：**{N:Faire parler (portrait)}**（嘴巴在你选的时间里动），**{N:Changer l'expression (portrait)}**，**{N:Pencher la tête (portrait)}**。用 **{N:Dire une phrase}** 时，嘴巴已经会自己动了。"]]]],
  ["h2", "怎样让角色看着或瞄准某个东西？", "regarder-viser"],
  ["bloc", [["ul", [
    "给用 **{N:Atelier personnage}** 做的、放在场景里的角色用（不是普通图片）。",
    "**{N:Regarder vers (personnage)}**：它会把头转向手指或某个对象（**{N:Objet B}**），一边走一边转。",
    "**{N:Viser avec le bras (personnage)}**：它会把前面的手臂指向手指或那个对象，用来射击或指东西。把“开”设为否就停下来。",
    "普通图片的话，会整个对象一起转：用 **{N:Orienter vers}**（一个瞄准玩家的炮塔）。"]]]],
  ["h2", "怎样知道主角是在地上还是在动？", "au-sol-en-mouvement"],
  ["bloc", [["ul", [
    "**{N:Si au sol}**：对象站在地面上（**{N:Sol / mur}**、平台）时走真的出口，在空中时走假的出口。3D 里也能用。",
    "**{N:Si en mouvement}**：如果对象从上一帧以来动过了，就是真。",
    "把它们放在 **{N:À chaque image}** 后面，或者点击之后：只在地上才能跳，只在走路时才有脚步声……"]]]],
  ["h2", "怎样让主角回到最后一面旗子那里（存档点）？", "checkpoint"],
  ["bloc", [["ol", [
    "你的主角名叫 **heros**。创建 2 个变量 **posx** 和 **posy**（**{N:Nombre à virgule}**）。",
    "**{N:Au démarrage}** → **{N:Modifier une variable}**（posx，`=heros.x`）→ **{N:Modifier une variable}**（posy，`=heros.y`）。",
    "一面带 **flag** 标签的旗子：**{N:Quand un objet touche un tag}**（heros，flag）→ 同样的两个 **{N:Modifier une variable}**。",
    "在关卡最下面放一个 **{N:Zone}**，带 **void** 标签：**{N:Quand un objet touche un tag}**（heros，void）→ **{N:Déplacer un objet}**（heros，X `=posx`，Y `=posy`）。",
    "在 3D 里已经做好了：放一个 **{N:Point de passage}**（**{N:Ajouter}** → **{N:Formes 3D}**），然后在 **{N:Réglages de la scène 3D}** 里选 **{N:Vide autour des sols}**。主角掉下去会自己回到那里，并且会启动 **{N:Quand le héros tombe}**。"]]]],
  ["h2", "怎样做一个把主角弹得很高的蹦床？", "trampoline"],
  ["bloc", [["ul", [
    "放好蹦床，给它 **trampoline** 标签和 **{N:Sol / mur}** 行为：主角会落在上面。",
    "**{N:Quand un objet touche un tag}**（hero，trampoline）→ **{N:Impulsion (saut)}**（hero，-28）。",
    "负数是往上：数字越大，跳得越高（**{N:Moyen}** 的跳跃大约是 -18）。",
    "想只在主角掉到上面时才弹：把同一个节点的 **{N:Côté touché}** 设置设为下面。"]]]],
  ["tip", "已经一步一步讲过的：[用按钮跳跃](guide:faire-sauter-bouton)、[改变跳跃高度](guide:faire-hauteur-saut)、[跟着动作变的动画](guide:faire-animations)、[跟着主角的摄像机](guide:faire-camera)、[俯视视角的游戏](guide:faire-vue-dessus)、[会掉下来的对象](guide:faire-chute)。"]
 ]
}
