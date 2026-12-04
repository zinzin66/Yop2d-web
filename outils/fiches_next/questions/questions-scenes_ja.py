# questions-scenes.py の日本語訳（形は T["en"] と同じ。{N:...} の中はフランス語のまま）。
T = {
 "titre_page": "シーン、HUD、ゲームのメニューについての質問 | Yop2D Next",
 "description": "HUD、もう一度・やめるボタン、もどるボタン、ステージメニュー、リスト、タブ、星、ゲージ、スロー、ふるえ：Yop2D Next の答えを一歩ずつ。",
 "h1": "シーン、HUD、ゲームのメニューについての質問",
 "carte": ["シーン、HUD、メニュー", "HUD、もう一度、やめる、リスト、タブ、星…"],
 "blocs": [
  ["p", "ゲームの画面（メニュー、ステージ、おわり）と、画面のパーツ：HUD、もう一度ボタン、やめるボタン、リスト、タブ、星、ゲージ…**太字**の名前は、Yop2D Next に出ている名前だよ。"],
  ["tip", "わからない言葉がある？[Yop2D の用語集](guide:glossaire) を見てね。"],

  ["h2", "HUD って何？", "c-est-quoi-hud"],
  ["bloc", [["ul", [
   "**HUD** は、まどガラスみたいに**ゲームの上にかさねたシーン**だよ：スコア、ライフ、一時停止ボタン、ジョイスティック…自分の **{N:Blueprint}** を持っているよ。",
   "カメラといっしょに動かないし、シーンを変えても開いたままだし、ゲームが一時停止していても動くよ。3D シーンの上でも使えるよ。",
   "作り方：**{N:Nouvelle scène}** → **{N:Scène 2D}**、名前は **HUD**。ゲームのシーンの Blueprint で：**{N:Au démarrage}** → **{N:Ouvrir un HUD}**（シーン **HUD**）。**{N:Fermer le HUD}** でとじるよ。",
   "HUD は 1 つずつだよ：べつのを開くと、はじめのがとじるよ。ぜんぶの例：[一時停止メニュー](guide:faire-pause)。"]]]],

  ["h2", "「もう一度」ボタンを作るには？", "bouton-rejouer"],
  ["bloc", [["ul", [
   "ボタンをおいて（**{N:Ajouter}** → **{N:Interactifs}** → **{N:Bouton avec texte}**）、名前を **replay** にしてね。Blueprint：**{N:Au clic sur un objet}**（オブジェクト **replay**）→ **{N:Modifier une variable}**（変数 **score**、値 **0**）→ **{N:Recommencer la scène}**。",
   "**{N:Recommencer la scène}** はオブジェクトをもとの場所にもどすけど、**ゲームの変数**（スコア、ライフ…）は**もどさない**よ：上みたいに、先に自分でもどしてね。",
   "ポーズメニューの中でも、先に **{N:Reprendre le jeu}** を入れなくていいよ：**{N:Recommencer la scène}** と **{N:Changer de scène}** は、ひとりでポーズをとき、ゲームの速さもふつうにもどすよ。",
   "最初のステージからやりなおすなら：**{N:Recommencer la scène}** のかわりに **{N:Changer de scène}**（シーン **Level1**）。"]]]],

  ["h2", "「やめる」ボタンを作るには？", "bouton-quitter"],
  ["bloc", [["ul", [
   "**{N:Au clic sur un objet}**（オブジェクト **quit**）→ **{N:Quitter le jeu}**。作ったゲーム（APK、Google Play）がとじるよ。",
   "**{N:Jouer}** でためすときは、**■** ボタンと同じで、ゲームが止まるだけだよ：Yop2D は開いたままだよ。",
   "**ウェブのゲーム**では、ページは自分でとじられないよ：ゲームが最初からはじまるよ。そこではやめるボタンはいらないよ。"]]]],

  ["h2", "スマホのもどるボタンに反応するには？", "bouton-retour-telephone"],
  ["bloc", [["ul", [
   "何もしないと：もどるボタンで**ゲームが止まる**よ（作ったゲームがとじるよ）。",
   "どうなるか自分で決めるなら：シーンか HUD の Blueprint で、イベント **{N:Bouton retour pressé}**。たとえば：**{N:Bouton retour pressé}** → **{N:Mettre le jeu en pause}**、そして一時停止メニューを見せてね（[一時停止メニュー](guide:faire-pause)）。",
   "このイベントがあると、もどるボタンでゲームは**とじなくなる**よ：メニューに **{N:Quitter le jeu}** ボタンを入れてね。",
   "お話のまど（りれき、セーブ…）が開いていたら、先にそれがとじるよ。ウェブのゲームでは、キーボードの **Esc** キーが同じことをするよ。"]]]],

  ["h2", "ステージメニューを作るには（ステージをひらいていく）？", "menu-niveaux"],
  ["bloc", [["ol", [
   "ステージごとに 1 つのシーン：**Level1**、**Level2**、**Level3**。はじめは **1** のゲームの変数 **level_max** を作ってね（[変数を作る](guide:faire-variable)）。",
   "メニューのシーンで：**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Liste qui défile}**、名前は **menu**。**{N:Réglages et style…}** → **{N:Les choix (un par ligne)}**：Level1, Level2, Level3（シーンの名前そのまま）。",
   "メニューの Blueprint：**{N:Au démarrage}** → **{N:Charger les variables depuis un fichier}**。",
   "**{N:Quand un élément d'interface change}**（オブジェクト **menu**）→ **{N:Si une variable…}**（変数 **level_max**、くらべ方 **より大きい**、値 `=menu.progression`）→ はい：**{N:Aller à la scène (par son nom)}**（シーンの名前 `=menu.texte`）。いいえ：**{N:Afficher une fenêtre d'alerte}**（「まだひらいてないよ！」）。",
   "ステージ 1 のおわりに：**{N:Si une variable…}**（**level_max** が **2** より小さい）→ はい：**{N:Modifier une variable}**（**level_max**、**2**）→ **{N:Sauvegarder les variables dans un fichier}**。ステージ 2 のおわりには **3** で同じことをしてね。"]]]],
  ["tip", "`=menu.progression` はタッチした行の番号（最初は 0）、`=menu.texte` はその行の文字だよ。[ゲームをとじてもスコアをのこす](guide:faire-sauvegarde) も見てね。"],

  ["h2", "ステージのおわりの星（★★★）を作るには？", "etoiles-fin-niveau"],
  ["bloc", [["ol", [
   "おわりのシーンで：**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Étoiles}**、名前は **stars**。",
   "**{N:Réglages et style…}**：**{N:Nombre d'étoiles}** は **3**、**{N:Étoiles allumées au départ}** は **0**、そして **{N:Le joueur peut toucher les étoiles (pour noter)}** のチェックをはずしてね。",
   "Blueprint：**{N:Au démarrage}** → **{N:Définir la progression}**（オブジェクト **stars**、新しい進みぐあい `=score / 10`）。",
   "ここでは 10 点 = 星 1 つ、30 点 = 星 3 つだよ（星の数よりふえないよ）。10 はゲームに合わせて変えてね。"]]]],

  ["h2", "えらぶリスト（むずかしさ、言語）を作るには？", "liste-deroulante"],
  ["bloc", [["ul", [
   "**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Liste de choix}**。ゲームでプレイヤーがタッチすると、リストが大きく開いて、1 つえらぶよ。",
   "**{N:Réglages et style…}** → **{N:Les choix (un par ligne)}**：Easy, Normal, Hard。**{N:Choix au départ (0 = le 1er, -1 = aucun)}**：はじめに出ているもの。",
   "いちばんかんたんなのは：**{N:Variable qui reçoit la valeur (facultatif)}** → **{N:Nouvelle variable…}**（たとえば **mode**）。えらんだ文字が入るよ。反応するには：**{N:Selon la valeur}**（しらべる値 `=mode`、ケース 1 **Easy**、ケース 2 **Normal**、ケース 3 **Hard**）。",
   "ゲームの言語なら：えらぶものは **fr**、**en**、**es**…、変数は **langue**：いくつかの言語で書いた文は、このえらびに合わせて変わるよ（[いくつかの言語でテキストを書く](guide:faire-langues)）。",
   "ゲーム中にリストを変えるなら：**{N:Changer les choix d'une liste}**（えらぶものはカンマで分けてね）。"]]]],

  ["h2", "タブ（オプション / 音 / そうさ）を作るには？", "onglets"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Onglets}**。**{N:Réglages et style…}** → **{N:Les choix (un par ligne)}**：Options, Sound, Controls。",
   "タブごとに **{N:Panneau}** を 1 つおいてね（同じなかまにあるよ）。名前は **p_options**、**p_sound**、**p_controls**。",
   "ボタンやテキストをそのパネルに入れてね：左のパネルのオブジェクトのリストで、オブジェクトを長おしして、パネルの上に動かすよ（パネルの子になるよ）。",
   "タブの **{N:Réglages et style…}** → **{N:Le panneau de chaque onglet (un nom d'objet par ligne, dans le même ordre)}**：p_options, p_sound, p_controls。",
   "ゲームでタブをタッチすると、そのパネルが出て、ほかはかくれるよ。ノードはいらないよ。"]]]],

  ["h2", "チェックボックスや、1 つだけえらぶものを作るには？", "case-a-cocher-choix-unique"],
  ["bloc", [["ul", [
   "**{N:Case à cocher}**：はい / いいえ（たとえば「音楽」）。**{N:Choix unique}**：いくつかあって、1 つだけつく（Easy / Normal / Hard）。どちらも **{N:Ajouter}** → **{N:Éléments d'interface}** にあるよ。",
   "**{N:Réglages et style…}** で：**{N:Variable qui reçoit la valeur (facultatif)}**。チェックボックスは **1**（チェックあり）か **0** を入れるよ；1 つだけえらぶものは、えらんだ文字を入れるよ（**{N:Les choix (un par ligne)}** に書いたもの）。",
   "反応するには：**{N:Si une variable…}**（チェックボックス：**1** と同じ）、**{N:Selon la valeur}**（1 つだけえらぶもの）、またはイベント **{N:Quand un élément d'interface change}**。",
   "プレイヤーがパーツをタッチすると、変数が変わるよ：変数のはじめの値は、パーツと同じにしてね。スイッチも同じだよ：[オン / オフのスイッチ](guide:faire-interrupteur)。"]]]],

  ["h2", "まるいゲージ（ためる時間）を作るには？", "jauge-ronde"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Jauge ronde}**、名前は **cooldown**。**{N:Réglages et style…}**：**{N:Valeur mini}** は **0**、**{N:Valeur maxi}** は **100**。",
   "Blueprint：**{N:À chaque image}** → **{N:Ajouter à une variable}**（変数 **charge**、たす値 **1**）→ **{N:Définir la progression}**（オブジェクト **cooldown**、新しい進みぐあい `=charge`）。",
   "うつとき：**{N:Au clic sur un objet}**（自分のボタン）→ **{N:Si une variable…}**（**charge** が **100** 以上）→ はい：うって、そのあと **{N:Modifier une variable}**（**charge**、**0**）。",
   "ゲージはいちばん大きい値より上にはならないよ。はやくためたいなら、**1** のかわりに **2** をたしてね。"]]]],

  ["h2", "ボタンを灰色にするには（まだ使えない）？", "griser-bouton"],
  ["bloc", [["ul", [
   "ノード **{N:Activer / désactiver un élément}**：オブジェクト **buy**、パーツは **{N:Désactiver (grisé)}** になるよ。**{N:Activer}** でまた使えるようになって、**{N:L'inverse de maintenant}** で切りかわるよ。",
   "たとえば：**{N:Quand une variable change}**（**coins**）→ **{N:Si une variable…}**（**coins** が **10** より小さい）→ はい：使えなくする；いいえ：使えるようにする。",
   "はじめから灰色なら：**{N:Réglages et style…}** → **{N:Désactivé (grisé, ne réagit pas)}**。**{N:Bouton avec texte}** には **{N:Image quand il est désactivé}** もつけられるよ。",
   "灰色のときは、まったく反応しないよ：音もふるえもなし、**{N:Au clic sur un objet}**（ほかのタッチのイベントも）もはじまらないよ。"]]]],

  ["h2", "メッセージのまど（おしらせ）を出すには？はい / いいえなら？", "fenetre-alerte"],
  ["bloc", [["ul", [
   "ノード **{N:Afficher une fenêtre d'alerte}**：タイトル、メッセージ、そして**ボタン 1 つだけ**（はじめは OK、文字は変えられるよ）。",
   "まどが出ているあいだ、ゲームは一時停止するよ（ノードの設定だよ）。プレイヤーがボタンをタッチすると、つながりのつづきがはじまるよ。",
   "**はい / いいえ**なら：**{N:Poser un choix}**（答えが 2 つ、それぞれに道が 1 つ）。[2 つの答えがある質問をする](guide:faire-question) を見てね。または、[一時停止メニュー](guide:faire-pause) みたいに、HUD に **{N:Bouton avec texte}** を 2 つおいた自分のまどでもいいよ。"]]]],

  ["h2", "スマホをふるわせるには？", "vibrer"],
  ["bloc", [["ul", [
   "ノード **{N:Vibration}**：長さはミリ秒だよ（**100** = 小さなブルッ、**1000** = 1 秒）。たとえば：**{N:Quand un objet touche un tag}**（**hero**、**enemy**）→ **{N:Vibration}**（**200**）。",
   "画面のパーツなら：**{N:Réglages et style…}** → **{N:Vibration quand on le touche}**。",
   "**{N:Menu}** → **{N:Créer le jeu}** で、**{N:Autoriser les vibrations du jeu}** にチェックが入ったままにしてね（はじめは入っているよ）。ふるえないスマホでは何もおきないよ。"]]]],

  ["h2", "時間をおそくするには（スローモーション）？", "ralenti"],
  ["bloc", [["ul", [
   "ノード **{N:Vitesse du jeu (ralenti)}**：**0.5** = 2 ばいおそい、**1** = ふつう、**2** = 2 ばい速い。",
   "たとえば：**{N:Vitesse du jeu (ralenti)}**（**0.3**）→ **{N:Attendre}**（**1**）→ **{N:Vitesse du jeu (ralenti)}**（**1**）。",
   "あとで **1** にもどしてね：速さは、変えるまでそのままだよ。**{N:Changer de scène}** と **{N:Recommencer la scène}** でも **1** にもどるよ。",
   "とてもみじかい当たり（パンチ、ばくはつ）なら：**{N:Arrêt sur image (impact)}**、たとえば **0.06** 秒。ゲームは自分で速さをとりもどすよ。"]]]],

  ["h2", "ゲームのスタート画面を変えるには？", "ecran-demarrage"],
  ["bloc", [["ul", [
   "**{N:Ajouter}** → **{N:Outils}** → **{N:Écran de démarrage du jeu}**。または **{N:Menu}** → **{N:Créer le jeu}** → **{N:Écran de démarrage du jeu}** の部分 → **{N:Créer ou modifier…}**。",
   "えらべるのは：**{N:Image}**（背景、ロゴ）、**{N:Titre et texte}**、**{N:Entrée, sortie et filtre}**、**{N:Son et durée}**（音楽）、**{N:Fait avec Yop2D Next (au choix)}**。ぜんぶ自分で保存されるよ。",
   "**作ったゲーム**（APK、Google Play、ウェブのゲーム）がはじまるとき、最初のシーンの前に出るよ。でも **{N:Jouer}** では出ないよ：見るには **▶ {N:Voir}** ボタン。**{N:Ne pas en avoir}** でなくせるよ。",
   "これは「プレイ」ボタンのあるタイトル画面ではないよ：そっちは [タイトル画面](guide:faire-ecran-titre) を見てね。"]]]],

  ["tip", "画面から画面へ行くには：[シーンを変える](guide:faire-changer-scene)、[2 つのシーンのあいだのトランジション](guide:faire-transition)、[つぎのステージへ](guide:faire-niveau-suivant)、[設定画面](guide:faire-reglages)、[スライダーとその値](guide:faire-curseur)。"]
 ]
}
