"""Guide « YopD sur PC » (YopD), langue : zh. Mise en forme : voir outils/generer_yopd.py. Traduit par Claude, PAS RELU."""
TITRE = "电脑版 YopD（Windows）：安装与导出 .exe"
MENU = "电脑版 YopD"
SOUS_TITRE = "教程 · Windows 版"
DESCRIPTION = "YopD 也有适用于 Windows 10 和 11 的电脑版：安装电脑版，把项目从平板转到电脑，并把游戏导出为 .exe。"
DEPUIS = "ℹ️ 适用于 Windows 上的 YopD，从 Windows 测试版 6 开始。"
PIED = "YopD · 电脑版 YopD"
BLOCS = [
 ('h2', "有什么用", 'but'),
 ('p', "它和 Android 上的 YopD 一样，只是可以用鼠标和大屏幕。你可以在平板上开始做游戏，再到电脑上继续。电脑版还能制作 Windows 游戏，只有一个 **.exe** 文件。"),
 ('att', "这是测试版。请保留项目的副本，遇到问题请在 [Discord](https://discord.gg/nHqCcqHZNQ) 告诉我们。"),

 ('h2', "安装 YopD", 'installer'),
 ('ol', [
  "检查你的电脑：需要 64 位的 Windows 10 或 11。",
  "在 [Discord](https://discord.gg/nHqCcqHZNQ) 下载 Windows 版的 zip 文件。",
  "右键点击 zip，然后选择“全部解压缩”。不要直接在 zip 里启动 YopD。",
  "打开 `YopD` 文件夹，双击 `YopD.exe`。",
 ]),
 ('tip', "让 `YopD.pak` 留在 `YopD.exe` 旁边：YopD 启动时需要它。"),

 ('h2', "鼠标和键盘", 'souris'),
 ('ul', [
  "**滚轮**：缩放，在场景和节点页面都可以用。",
  "**按住右键或中键**：移动场景的视图。",
  "**F11 键**：进入或退出全屏。",
  "**Esc 键**：停止你正在试玩的游戏。注意：如果没有游戏在运行，它会关闭 YopD。请先保存项目。",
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
 ('att', "用 Windows 测试版 7 保存的项目，在 Android（254 和 255 版）上可能会丢失 YopD 自带的 5 张图片：小精灵、箱子、球、金币和星星。你自己的图片不受影响。"),

 ('h2', "在电脑上发布游戏", 'publier'),
 ('p', "打开 **{N:Projet}** → **{N:Publier le jeu (APK, page web)...}**。"),
 ('ul', [
  "**{N:Exporter le jeu pour Windows (.exe)}**：适用于 Windows 电脑的游戏。这个按钮只有电脑版才有。",
  "**{N:Exporter le jeu web (un fichier HTML)}**：可以在浏览器中打开的网页。",
  "**{N:Exporter le jeu en APK (Android)}**：电脑版暂时还不行。请把项目转到 Android 设备，在那里导出 APK。",
 ]),

 ('h2', ".exe 游戏", 'exe'),
 ('ul', [
  "**只有一个文件**，约 30-40 MB。直接交给玩家即可，玩家不需要 YopD。",
  "**全屏**：游戏以全屏启动。F11 切换模式。Esc 先退出全屏，再关闭游戏。",
  "**图标**：在项目中添加一张名为 `icon` 的图片。否则游戏使用 YopD 的图标。",
  "**Windows 的警告**：玩家可能会看到“Windows 已保护你的电脑”，因为文件没有签名。请提前告诉玩家。",
  "**新版本**：保持相同的游戏名称，玩家就能找回自己的存档。",
 ]),

 ('h2', "电脑版暂时还不能做的事", 'limites'),
 ('ul', [
  "**制作 APK**：需要 Android 设备。",
  "**播放视频**：目前只能在 Android 和网页游戏中播放。",
  "**在 YopD 里写脚本**：脚本会在 Windows 记事本中打开。",
 ]),

 ('h2', "如果不能用", 'souci'),
 ('ul', [
  "**“Windows 已保护你的电脑”**：测试版没有签名。如果文件确实来自我们的 Discord，请选择“更多信息”，然后选择“仍要运行”。",
  "**YopD 无法启动**：检查 zip 是否已解压，以及 `YopD.pak` 是否在 `YopD.exe` 旁边。",
  "**运行很慢，或者有问题**：把 `YopD.exe` 旁边的 `DIAGNOSTIC.txt` 文件通过 [Discord](https://discord.gg/nHqCcqHZNQ) 发给我们。里面没有任何个人信息。",
 ]),

 ('h2', "了解更多", 'plus'),
 ('p', "关于游戏屏幕和其他导出方式，请看[项目菜单](guide:projet)。关于管理项目，请看[主页](guide:accueil)。"),
]
