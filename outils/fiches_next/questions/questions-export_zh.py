# questions-export.py 的简体中文翻译（结构与 T["en"] 相同；{N:...} 保持原样）。
T = {
 "titre_page": "关于导出、分享和游戏设置的问题 | Yop2D Next",
 "description": "发布到 Google Play、竖屏游戏、黑边、分辨率、分享项目、版本号、卖你的游戏：给 Yop2D Next 用户的回答。",
 "h1": "关于导出、分享和游戏设置的问题",
 "carte": ["导出、分享和游戏设置", "Google Play、竖屏、黑边、版本……"],
 "blocs": [
  ["p", "你的游戏做好了吗？这里告诉你怎样设置它、分享它、发布它。**粗体**的名字就是你在屏幕上看到的名字。"],
  ["tip", "有看不懂的词？请看 [Yop2D 词汇表](guide:glossaire)。"],
  ["h2", "怎样把我的游戏发布到 Google Play？", "google-play"],
  ["bloc", [["ol", [
   "在编辑器里：**{N:Menu}** → **{N:Créer le jeu}** → **{N:Google Play (AAB)}**。",
   "输入游戏的名字，选它的图标，检查 **{N:Numéro de version du jeu}**，然后点 **{N:Continuer}**。AAB 文件会放进**下载**（Downloads）文件夹。",
   "把这个文件上传到 Google Play Console（play.google.com/console）。你需要一个 Google 开发者账号：Google 会收一小笔费用，只收一次。",
   "文件用**你的签名密钥**签名：这就是你在 Google Play 的“上传密钥”。每次更新都必须用同一个密钥：请保存它（见下一个问题）。"]]]],
  ["tip", "想先在你的手机上试玩游戏，就先做 APK：[做出你的游戏的 APK](guide:faire-apk)。"],
  ["h2", "如何保管我的签名密钥？", "cle-signature"],
  ["p", "签名密钥是你游戏的“身份证”：一个游戏的每次更新（APK 或 Google Play）都必须使用同一个密钥。这是**你自己的**密钥，在你第一次导出时于平板上创建，不是 Yop2D Next 的密钥。"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Créer le jeu}** → **{N:Ma clé de signature}** → **{N:Sauvegarder ma clé}**。文件 **ma-cle-yop2d.p12** 会放进**下载**文件夹；**{N:Envoyer…}** 可以把它放到安全的地方（Google 云端硬盘、U 盘……）。",
   "重新安装 Yop2D Next 后或在新平板上：走同样的路径，点 **{N:Reprendre ma clé}**，然后选择这个文件。你的游戏会像以前一样更新。"]]]],
  ["attention", "永远不要把这个文件交给任何人：有了它，别人就能发布你游戏的假更新。"],
  ["h2", "怎样做竖屏（直着拿）的游戏？", "portrait"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Format du jeu}**：选 **{N:Portrait}**，然后点 **{N:Valider}**。",
   "已经放好的对象不会动：把它们重新放进新的游戏区域里。",
   "这样，做好的游戏（APK、Google Play）打开时就是竖着的。"]]]],
  ["h2", "为什么我的游戏在有些手机上有黑边？", "bandes-noires"],
  ["bloc", [["ul", [
   "手机屏幕的形状不都一样。默认情况下，游戏会保持它自己的形状：在更长的屏幕上，两边会出现黑边。",
   "想改的话：**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Adapter à l'écran du joueur}**。**{N:Étirer}** 会铺满整个屏幕，但会把图片拉宽一点。**{N:Remplir}** 会铺满整个屏幕，什么都不拉伸：布景会在两边继续延伸。",
   "用 **{N:Remplir}** 时，在场景的虚线外面也放上布景。想让按钮或分数一直在屏幕的角上：点一下它，在检查器的 **{N:Coller au bord de l'écran}** 里选一个箭头。"]]]],
  ["h2", "怎样改变游戏的大小（分辨率）？", "resolution"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Format du jeu}** → **{N:Avancé : dimensions libres}**：**{N:Résolution du jeu (largeur / hauteur)}**。",
   "默认情况下，横屏游戏是 1920 x 1080，竖屏是 1080 x 1920：几乎所有游戏这样都很好。",
   "然后游戏会自己适应每个玩家的屏幕（请看关于黑边的那个问题）。"]]]],
  ["h2", "怎样把我的项目分享给朋友？", "partager-projet"],
  ["bloc", [["ol", [
   "**{N:Menu}** → **{N:Partager le projet (.zip)}**。你的整个项目（场景、节点、图片、声音）会放进一个 .zip 文件里，在**下载**（Downloads）文件夹里。",
   "点 **{N:Envoyer…}** 把它发出去（聊天软件、邮件、云盘……）。你也可以在 **{N:Mes projets}** 里做：点项目旁边的分享图标。",
   "你的朋友打开 Yop2D Next → **{N:Mes projets}** → **{N:Importer un projet (.zip)}**，选这个文件。"]]]],
  ["tip", "这也是保存项目备份、或者把项目搬到另一台平板上的好办法。"],
  ["h2", "怎样改我的游戏的版本号？", "numero-version"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Créer le jeu}** → 选 APK、Google Play 或网页游戏：**{N:Numéro de version du jeu}** 框就在打开的窗口里。",
   "第一次：1.0。以后每出一个新版本就调高一点：1.1、1.2……",
   "APK：这样 Android 就知道这是一次更新，会把它装在旧版本上面。Google Play 不接受两次上传用同一个版本号。"]]]],
  ["h2", "“{N:Garder l'écran allumé pendant le jeu}”是做什么用的？", "ecran-allume"],
  ["bloc", [["ul", [
   "这个设置在 **{N:Créer le jeu}** 窗口里（APK、Google Play、网页游戏）。一开始就是勾着的。",
   "勾着：游戏中玩家的屏幕不会熄灭，就算他不碰屏幕也一样（要读的故事、计时器、用来看的游戏）。",
   "不勾：手机会像平常一样，过一会儿没人碰就自己熄屏。"]]]],
  ["h2", "我可以卖我的游戏吗？游戏里有 Yop2D 的标志吗？", "vendre-logo"],
  ["bloc", [["ul", [
   "Yop2D 是免费的，没有广告。你做的游戏是**你的**：你可以送给别人，也可以卖。",
   "你的游戏里**没有 Yop2D 的标志，也没有水印**。只有一个例外：如果你不选 **{N:Icône du jeu}**，应用会用 Yop2D 的图标；用 **{N:Choisir l'icône du jeu…}** 选你自己的图标。",
   "**{N:Bibliothèque Yop2D Next}** 里的图片、声音和音乐都可以用在你的游戏里。你导入的东西必须是你自己的，或者是可以免费使用的。"]]]],
  ["h2", "“{N:Cadence du jeu (pas par seconde)}”是做什么用的？", "cadence"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Cadence du jeu (pas par seconde)}**：游戏每秒让对象往前走几次。",
   "**60**（一开始的设置）：游戏在每个屏幕上都跑得一样快。**就用 60。**",
   "**{N:Auto}** 跟着屏幕走：在很快的屏幕（90 或 120 Hz）上，游戏会跑得更快。30 会让它变慢；90 和 120 会让它变快。"]]]],
  ["h2", "“{N:Prévenir le joueur si son appareil a du mal}”是做什么用的？", "appareil-lent"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Cadence du jeu (pas par seconde)}**：**{N:Prévenir le joueur si son appareil a du mal}** 这个框（一开始就是勾着的）。它对 2D 游戏也有用。",
   "在做好的游戏里，如果游戏在玩家的手机上一直太慢（8 秒），会出现一条礼貌的小消息，**只出现一次**，建议玩家关掉别的应用。",
   "如果你永远不想要这条消息，就把勾去掉。你用 **{N:Jouer}** 试玩游戏时，Yop2D 也会提醒你，还会给你建议（少一些对象、小一些的图片）。"]]]],
  ["tip", "做出你的游戏：[做出 APK](guide:faire-apk)、[做一个网页游戏](guide:faire-jeu-web)、[换图标和名字](guide:faire-icone)。"]
 ]
}
