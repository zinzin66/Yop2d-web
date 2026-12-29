"""Guide « YopNext sur PC » (YopNext), langue : zh. Mise en forme : voir outils/generer_yopd.py. Traduit par Claude, PAS RELU."""
TITRE = "电脑版 YopNext（Windows）：安装与导出 .exe"
MENU = "电脑版 YopNext"
SOUS_TITRE = "教程 · Windows 版"
DESCRIPTION = "YopNext 也有适用于 Windows 10 和 11 的电脑版：安装电脑版，把项目从平板转到电脑，并把游戏导出为 .exe。"
DEPUIS = "ℹ️ 适用于 Windows 上的 YopNext，从 Windows 测试版 11 开始。"
PIED = "YopNext · 电脑版 YopNext"
BLOCS = [
 ('h2', "有什么用", 'but'),
 ('p', "它和 Android 上的 YopNext 一样，只是可以用鼠标和大屏幕。你可以在平板上开始做游戏，再到电脑上继续。电脑版还能制作 Windows 游戏，只有一个 **.exe** 文件。"),
 ('tip', "电脑版在每个测试版中都会变得更好。记得保留项目的副本。"),

 ('h2', "安装 YopNext", 'installer'),
 ('ol', [
  "检查你的电脑：需要 64 位的 Windows 10 或 11。",
  "在 [YopNext 页面](accueil:essai)下载 Windows 版（zip 文件）。",
  "右键点击 zip，然后选择“全部解压缩”。不要直接在 zip 里启动 YopNext。",
  "打开 `YopNext` 文件夹，双击 `YopNext.exe`。",
 ]),
 ('tip', "让 `YopNext.pak` 留在 `YopNext.exe` 旁边：YopNext 启动时需要它。"),

 ('h2', "鼠标和键盘", 'souris'),
 ('ul', [
  "**滚轮**：缩放，在场景和节点页面都可以用。",
  "**按住右键或中键**：移动场景的视图。",
  "**F11 键**：进入或退出全屏。",
  "**Esc 键**：停止你正在试玩的游戏。在编辑器里，它会逐个关闭打开的内容：先是菜单，然后是窗口。",
  "**Ctrl + Z 和 Ctrl + Y**：撤销和重做。",
  "**导入图片或声音**：会打开 Windows 常用的窗口来选择文件。",
 ]),

 ('h2', "从平板到电脑", 'passer'),
 ('p', "项目通过 zip 文件从一台设备转到另一台。"),
 ('ol', [
  "在平板上：**{N:Projet}** → **{N:Partager le projet (zip)...}** → **{N:Exporter le projet (zip)}**。",
  "把 zip 文件复制到电脑（USB 线、U 盘、邮件……）。",
  "在电脑上：在主页选择 **{N:Importer (zip)...}**。",
 ]),
 ('tip', "从电脑到平板也一样。导入的项目是一个副本：同一时间只在一台设备上修改。"),
 ('tip', "**不用数据线，通过网络**：导出时，在询问文件保存位置的窗口里选择 **Google Drive** 或 **Dropbox**（需要已安装该应用）。在电脑上从它们的网站下载 zip，然后导入。"),

 ('h2', "在电脑上发布游戏", 'publier'),
 ('p', "打开 **{N:Projet}** → **{N:Publier le jeu (.exe, page web)...}**。在电脑上，你可以制作 Windows 游戏（.exe）或网页游戏："),
 ('ul', [
  "✅ **{N:Exporter le jeu pour Windows (.exe)}**：适用于 Windows 电脑的游戏。Android 版 YopNext 没有这个按钮。",
  "✅ **{N:Exporter le jeu web (un fichier HTML)}**：可以在浏览器中打开的网页。",
  "❌ **{N:Exporter le jeu en APK (Android)}**：电脑版暂时还不行。请把项目转到 Android 设备，在那里导出 APK。",
 ]),

 ('h2', ".exe 游戏", 'exe'),
 ('ul', [
  "**只有一个文件**，约 30-40 MB。直接交给玩家即可，玩家不需要 YopNext。",
  "**全屏**：游戏以全屏启动。F11 切换模式。Esc 先退出全屏，再关闭游戏。",
  "**图标**：在项目中添加一张名为 `icon` 的图片。否则游戏使用 YopNext 的图标。",
  "**Windows 的警告**：玩家可能会看到“Windows 已保护你的电脑”，因为文件没有签名。请提前告诉玩家。",
  "**新版本**：保持相同的游戏名称，玩家就能找回自己的存档。",
 ]),

 ('h2', "电脑版暂时还不能做的事", 'limites'),
 ('ul', [
  "**制作 APK**：需要 Android 设备。",
  "**播放视频**：目前只能在 Android 和网页游戏中播放。",
  "**在 YopNext 里写脚本**：脚本会在 Windows 记事本中打开。",
 ]),

 ('h2', "如果不能用", 'souci'),
 ('ul', [
  "**“Windows 已保护你的电脑”**：测试版没有签名。如果文件确实来自我们的网站或 Discord，请选择“更多信息”，然后选择“仍要运行”。",
  "**YopNext 无法启动**：检查 zip 是否已解压，以及 `YopNext.pak` 是否在 `YopNext.exe` 旁边。",
  "**运行很慢，或者有问题**：把 `YopNext.exe` 旁边的 `DIAGNOSTIC.txt` 文件通过 [Discord](https://discord.gg/nHqCcqHZNQ) 发给我们。里面没有任何个人信息。",
 ]),

 ('h2', "了解更多", 'plus'),
 ('p', "关于游戏屏幕和其他导出方式，请看[项目菜单](guide:projet)。关于管理项目，请看[主页](guide:accueil)。"),
]
