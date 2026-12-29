"""Guide « Réglages de la scène » (YopNext), en japonais. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "YopNext のシーンの設定"
MENU = "シーンの設定"
SOUS_TITRE = "ガイド · スクリーンショット付き"
DESCRIPTION = "YopNext のシーン設定ウィンドウ：1 秒あたりのコマ数、主人公を追うカメラ、背景、空、重力、音楽、画面のスタイルを、ノードなしで決められます。"
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext テスト版 254 以降。スクリーンショットは英語です。"
PIED = "YopNext · シーンの設定"
BLOCS = [
 ('h2', "何に使うの？", 'but'),
 ('p', "このウィンドウでは、1 つのオブジェクトではなく**シーン全体**のことを決めます。カメラ、背景、重力、音楽、画面の色などです。"),

 ('h2', "ウィンドウを開く", 'ouvrir'),
 ('ol', [
  "右の **{N:Réglages}** ウィンドウで、上のほうにある **{N:Réglages de la scène...}** をタッチします。オブジェクトを選んでいなくても、このボタンはあります。",
  "5 つのタブのどれかをタッチします：**{N:Affichage}**、**{N:Caméra}**、**{N:Ambiance}**、**{N:Physique, son}**、**{N:Image}**。",
 ]),
 ('img', 'scene_1.jpg', "{N:Réglages de la scène...} ボタンは、オブジェクトの名前とタグのすぐ下にあります"),
 ('tip', "これはシーンが**始まるとき**の状態です。ゲーム中にノードで変えることもでき、そのときはノードが優先されます。"),

 ('h2', "{N:Affichage}", 'affichage'),
 ('p', "注意：このタブは**ゲーム全体**に効きます。ほかのタブは、開いているシーンだけに効きます。"),
 ('img', 'scene_2.jpg', "{N:Affichage} タブ"),
 ('ul', [
  "**{N:Images par seconde}**：**{N:Maximum}** がいちばんなめらかです。60 や 30 にすると電池が長持ちします。",
  "**{N:Montrer les images par seconde}**：ゲーム中に小さな数字が出ます。重くなっていないか確かめるのに便利です。",
  "**{N:Le joueur peut changer la qualité}**：ゲーム中に歯車が出て、プレイヤーが自分で選べます。",
  "**{N:Qualité 3D}**（3D）：**{N:Automatique}** にすると、端末が苦しいときに自動で画質が下がります。",
 ]),

 ('h2', "{N:Caméra}", 'camera'),
 ('p', "カメラに主人公を追わせるには、**{N:Suivre l'objet}** で主人公を選びます。それだけです。"),
 ('img', 'scene_3.jpg', "2D シーンの {N:Caméra} タブ"),
 ('img', 'scene_6.jpg', "3D シーンの {N:Caméra} タブ"),
 ('ul', [
  "**{N:Vue}**（3D）：**{N:Comme dans l'éditeur}**、**{N:Derrière lui}**、**{N:Dans ses yeux}**、**{N:De dessus}**。先に、追うオブジェクトを選んでください。",
  "**{N:Champ de vision}**（3D）：数字が大きいと広く見え、小さいとズームになります。",
  "**{N:Distance de vue}**（3D）：これより遠い景色は描かれません。",
  "**{N:Garder la vue actuelle}**（3D）：ゲームはいつも、今エディターで見ている視点から始まります。",
 ]),
 ('p', "4 つの視点について詳しくは[3D シーンのカメラ](guide:camera-3d)を読んでください。"),

 ('h2', "{N:Ambiance}", 'ambiance'),
 ('p', "**2D** の設定は 1 つだけ、**{N:Fond pendant le jeu}** です。**{N:Changer}** をタッチすると、黒以外の色を選べます。色はゲームを始めると見えます。"),
 ('p', "**3D** では、まず小さな画像から空を選びます。光と霧は自動で合わせられます。そのあとで調整できます："),
 ('img', 'scene_7.jpg', "3D シーンの {N:Ambiance} タブ"),
 ('ul', [
  "**{N:Ciel}**：**{N:Couleur unie}** を選んだときの空の色。",
  "**{N:Lumière générale}**：影になっている所の明るさ。",
  "**{N:Brouillard}**：**{N:Aucun}** から濃い霧まで。",
  "**{N:Soleil}**：高さ、向き、強さ。地平線に近いと影が長くなります。",
 ]),

 ('h2', "{N:Physique, son}", 'physique'),
 ('p', "ここでは、オブジェクトの落ち方と、聞こえる音を決めます。"),
 ('img', 'scene_4.jpg', "{N:Physique, son} タブ"),
 ('ul', [
  "**{N:Gravité}**：数字が大きいほど、何でも速く落ちます。0 = 何でも浮かびます。",
  "**{N:Musique}**：アセットの音楽、**{N:Silence}**、または前のシーンの音楽を続ける **{N:Rien ne change}**。",
  "**{N:Volume}**：音楽の音量。",
 ]),

 ('h2', "{N:Image}", 'image'),
 ('p', "このタブは、映画のように画面全体の色を変えます。まず **{N:Style tout prêt}** から、たとえば **{N:Cinéma}** や **{N:Rêve}** を選び、必要ならスライダーで調整します。"),
 ('img', 'scene_5.jpg', "{N:Image} タブと最初のページ {N:Couleurs et netteté}"),
 ('ul', [
  "**{N:Bords lissés}**：オブジェクトのふちのギザギザが目立たなくなります。",
  "**{N:Exposition}**：画面が明るく、または暗くなります。",
  "**{N:Saturation}**：100 = ふつう、0 = 白黒。",
  "**{N:Température}**：左は冷たい色、右は暖かい色。",
  "**{N:Lumières et objectif}**：2 ページ目です。光のにじみ、暗い四隅、粒子、スピードのぶれ（ゲーム中だけ見えます）があります。",
 ]),
 ('tip', "全部まとめて消すには、**{N:Aucun effet}** のスタイルを選びます。"),

 ('h2', "うまくいかないとき", 'souci'),
 ('ul', [
  "**カメラが主人公を追わない**：**{N:Suivre l'objet}** が **{N:Aucun}** のままか、ノードがカメラを変えています。",
  "**ゲーム中の背景が黒いまま**：2D では、**{N:Ambiance}** タブの **{N:Fond pendant le jeu}** を変えます。",
  "**音楽が聞こえない**：**{N:Musique}** と **{N:Volume}**、それから端末の音量を確かめます。",
  "**ゲームが重い**：**{N:Aucun effet}** のスタイルを選び、3D では **{N:Qualité 3D}** を **{N:Basse}** にします。",
 ]),

 ('h2', "さらに先へ", 'plus'),
 ('p', "オブジェクト 1 つを設定するには [オブジェクトの動き方](guide:comportement)、音楽を作るには [音楽を作る](guide:musique) を読んでください。"),
]
