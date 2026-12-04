# questions-sons.py 的简体中文翻译（结构与 T["en"] 相同；{N:...} 保持原样）。
T = {
 "titre_page": "关于声音、音乐和视频的问题 | Yop2D Next",
 "description": "自己做音乐和音效、停止或换音乐、静音按钮、靠近时声音更大、在游戏里放视频：Yop2D Next 的回答。",
 "h1": "关于声音、音乐和视频的问题",
 "carte": ["声音、音乐和视频", "做音乐和音效、关掉声音、加视频……"],
 "blocs": [
  ["p", "关于 Yop2D Next 里**声音**、**音乐**和**视频**的问题，每个都有简短的回答。**粗体**的名字就是你在屏幕上看到的名字。"],
  ["tip", "有看不懂的词？请看 [Yop2D 词汇表](guide:glossaire)。"],
  ["h2", "怎样做我自己的音乐？", "creer-musique"],
  ["bloc", [["ol", [
   "点 **{N:Ajouter}** → **{N:Outils}** → **{N:Créer une musique}**。",
   "点 **{N:Bloc}**（**+** 图标）：有做好的小段（安静、动作、神秘……），给 **{N:Mélodie}**、**{N:Accords}**、**{N:Ligne de basse}** 和 **{N:Batterie}** 用。点 ▶ 试听，然后点小段的名字就能拿走它：它会进到 **{N:Mes blocs}** 里，已经选好了。",
   "在它的音轨上点一个格子：小段就放在那里了。想再放一个，就在 **{N:Mes blocs}** 里点它。点 **{N:Écouter}** 听听效果。",
   "想自己写音符？用 **{N:Créer mon propre bloc…}**，或者用 **{N:Modifier le bloc}** 修改一个小段（**{N:Propose-moi une idée}** 按钮会帮你）。",
   "点 **{N:Créer le son}**：起个名字，音乐就会进到项目的声音里。用 **{N:Jouer la musique}** 节点播放它（请看 [循环播放的背景音乐](guide:faire-musique)）。"]]]],
  ["h2", "怎样用做好的音乐？", "musiques-toutes-faites"],
  ["bloc", [["ul", [
   "在 **{N:Créer une musique}** 里：**{N:Ouvrir}** 按钮 → **{N:Musiques toutes faites (à modifier)…}**。第一次需要上网。",
   "点 ▶ 试听，或者点一首音乐打开它。改改你喜欢的地方，然后点 **{N:Créer le son}**。",
   "不能上网时：**{N:Ajouter}** → **{N:Fichiers}** → **{N:Sons et musiques}** → **{N:Bibliothèque Yop2D Next}**，**{N:Musiques}** 那一类。",
   "你自己的音乐（.ogg、.mp3、.wav）：**{N:Sons et musiques}** → **{N:Importer des sons}**。"]]]],
  ["h2", "怎样停止或换音乐？", "arreter-changer-musique"],
  ["bloc", [["ul", [
   "停止：用 **{N:Arrêter la musique}** 节点（例如在游戏结束画面）。",
   "换音乐：再用一个 **{N:Jouer la musique}**，选另一首音乐。一次只能放一首音乐：新的会换掉旧的。",
   "换场景时音乐会继续放。如果下一个场景还用同一首音乐，就不要再加 **{N:Jouer la musique}**：不然它会从头开始放。",
   "**{N:Mettre le jeu en pause}** 也会暂停音乐；**{N:Reprendre le jeu}** 会让它从同一个地方继续放。"]]]],
  ["h2", "怎样做一个“关掉声音”按钮？", "bouton-son-coupe"],
  ["bloc", [["ul", [
   "**{N:Volume général}** 节点（**{N:Audio}** 类别）：**0** = 游戏里所有声音都静音，**100** = 正常音量。放一个 **{N:Interrupteur}**（**{N:Ajouter}** → **{N:Éléments d'interface}**），把它的值存到一个变量里，例如 **sound**。",
   "节点：**{N:Quand un élément d'interface change}** → **{N:Si une variable…}**（sound 至少是 1）→ **{N:Volume général}** **100**；否则 → **{N:Volume général}** **0**。",
   "**{N:Volume général}** 一下子关掉所有声音：音乐、音效、语音和视频。不用开关也行：做两个按钮 🔇 / 🔊，用 **{N:Au clic sur un objet}** → **{N:Volume général}** **0**（或 **100**）。",
   "一步一步的做法：[ON / OFF 开关](guide:faire-interrupteur)。做一个选项画面：[设置画面](guide:faire-reglages)。"]]]],
  ["h2", "怎样做一个音效（激光、跳跃、爆炸）？", "creer-bruitage"],
  ["bloc", [["ol", [
   "点 **{N:Ajouter}** → **{N:Outils}** → **{N:Créer un bruitage}**。",
   "左边是 **{N:Tout prêts (réglables à fond)}**：**{N:Laser}**、**{N:Saut}**、**{N:Pièce}**、**{N:Explosion}**……点一个声音：马上就能听到。**{N:Au hasard}** 会随便编一个。",
   "右边可以改设置（音高、长度、回声……）：每改一次，声音会再放一遍。",
   "点 **{N:Enregistrer}** 并起个名字：音效就会进到项目的声音里。用 **{N:Jouer un son}** 播放它（请看 [碰到时的音效](guide:faire-bruitage)）。"]]]],
  ["h2", "怎样让声音在靠近时变大？", "son-plus-fort-de-pres"],
  ["bloc", [["ul", [
   "**3D 里**，循环的声音（瀑布、篝火）：点一下对象，然后在检查器的 **{N:SON AUTOUR DE LUI}** 部分，选一个 **{N:Son en boucle}**，再设置 **{N:S'entend jusqu'à (mètres)}**。",
   "**3D 里**，只放一次的声音（远处的爆炸、吱吱响的门）：用 **{N:Jouer un son à cet endroit (3D)}** 节点。摄像机离得近时声音更大。",
   "**2D 中**也可以：点对象，然后在检查器的 **{N:Avancé (contour, écran)}** 部分 → **{N:Son en boucle}**，再设置 **{N:S'entend jusqu'à (pixels)}**。物体越靠近屏幕中间，声音越响。"]]]],
  ["h2", "怎样在我的游戏里放视频？", "mettre-video"],
  ["bloc", [["ol", [
   "在 2D 场景里，点 **{N:Ajouter}** → **{N:Décors}** → **{N:Vidéo}**。在 3D 场景中：**{N:Ajouter}** → **{N:Effets}** → **{N:Écran vidéo}**（场景里立着的一块屏幕）。",
   "在检查器里，点 **{N:Vidéo}** 这一行 → **{N:Importer une vidéo de la tablette…}**（最好用 .mp4）。Yop2D 会准备它：可能要等一会儿。",
   "**{N:Commence toute seule au début de la scène}** 这个框已经勾好了。你也可以勾上 **{N:En boucle}** 或 **{N:Sans le son}**。想放一段过场动画，就把对象拉大，盖满整个游戏画面。",
   "节点：**{N:Jouer la vidéo}**、**{N:Mettre la vidéo en pause}**、**{N:Arrêter la vidéo}**。开场视频放完后：**{N:Quand la vidéo est finie}** → **{N:Changer de scène}**。"]]]],
  ["tip", "想在游戏开始时放音乐：[循环播放的背景音乐](guide:faire-musique)。想在碰到对象时发出声音：[碰到时的音效](guide:faire-bruitage)。"]
 ]
}
