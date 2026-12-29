"""Guide « Comportement » (YopNext), en japonais. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "YopNext のオブジェクトの動き方"
MENU = "動き方"
SOUS_TITRE = "ガイド · スクリーンショット付き"
DESCRIPTION = "YopNext では、オブジェクトの動き方を選ぶだけで、ノードなしで歩く、跳ぶ、落ちる、見回るができます。8 種類の動き方とすべての設定を、画像付きで説明します。"
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext テスト版 254 以降。スクリーンショットは英語です。"
PIED = "YopNext · 動き方"
BLOCS = [
 ('h2', "何に使うの？", 'but'),
 ('p', "**動き方**は、ゲーム中にオブジェクトがどう動くかを決めます。道をふさぐ、落ちる、走って跳ぶ、見回る……。リストから選んで数字をいくつか決めれば、**ノードなしで**動きます。"),
 ('p', "ノードはそのほかのことに使います。コインを数える、ライフを減らす、ドアを開けるなどです。"),

 ('h2', "1. ウィンドウを開く", 'ouvrir'),
 ('ol', [
  "シーンのオブジェクトをタッチします。右に **{N:Réglages}** ウィンドウが開きます。",
  "**{N:Comportement}** の部分まで下にスクロールします。メニューに今の動き方が表示され、ここでも変更できます。",
  "すぐ下の **{N:Réglages...}** をタッチすると、大きな **{N:Comportement}** ウィンドウが開きます。",
 ]),
 ('img', 'comportement_1.jpg', "オブジェクト「pantin 1」を選んだところ。右に {N:Comportement} の部分と {N:Réglages...} ボタン"),

 ('h2', "2. ウィンドウの見方", 'fenetre'),
 ('ul', [
  "**{N:Façon de bouger}**：8 つの選択肢。下の短い文が、選んだものを説明します。",
  "**{N:Mouvement}**：速さ、ジャンプ、距離など。",
  "**{N:Physique}**：重さ、はね返り、重力など。",
  "**{N:Il est aussi...}**：追加のチェック項目。たとえば **{N:Une échelle}**。",
 ]),
 ('tip', "今の動き方に必要な設定だけが表示されます。決定ボタンはありません。× で閉じて、**{N:▶  Jouer}** をタッチして試しましょう。"),

 ('h2', "背景と固いもの", 'decor'),
 ('p', "**{N:Décor (traversable)}**：何もふさがず、前や後ろを通れます。背景、雲、花に向いています。"),
 ('p', "**{N:Solide (ne bouge pas)}**：ほかのオブジェクトをふさぎ、動きません。地面、壁、動かない箱に向いています。"),
 ('img', 'comportement_2.jpg', "{N:Solide (ne bouge pas)} と 3 つのチェック項目"),
 ('ul', [
  "**{N:Capteur (détecte, sans choc)}**：通り抜けられますが、**{N:Quand se touchent}** のようなノードは働きます。コインやゴールラインに便利です。",
  "**{N:Traversable par dessous}**：キャラクターが下から足場を通り抜けて、上に乗れます。",
  "**{N:Une échelle}**：**{N:Grimpe aux échelles}** がオンのキャラクターが登れます。はしごには **{N:Décor (traversable)}** がおすすめです。固いオブジェクトは道をふさぐからです。",
 ]),
 ('tip', "絵のまわりの空白で当たってしまうときは、[当たり判定](guide:zone)を設定しましょう。"),

 ('h2', "落ちる", 'tombe'),
 ('p', "**{N:Tombe (gravité)}** を選ぶと、落ちる、転がる、はねる、押される動きをします。ボール、箱、岩などです。"),
 ('img', 'comportement_3.jpg', "{N:Tombe (gravité)}：設定はすべて {N:Physique} の列にあります"),
 ('ul', [
  "**{N:Poids (densité)}**：数字が大きいほど押しにくくなります。速く落ちるわけではありません。",
  "**{N:Rebond (0 à 1)}**：0 = はねない。ボールなら `0.8` を試しましょう。",
  "**{N:Frottement (0 = glace)}**：0 = 氷の上のようにすべります。",
  "**{N:Gravité (0 = flotte)}**：1 = ふつう、2 = 強い、0 = 浮かぶ、マイナス = 上がっていく。",
  "**{N:Freinage}** と **{N:Freinage de rotation}**：数字が大きいほど、早く減速し、早く回転が止まります。",
  "**{N:Ne tourne pas}**：まっすぐ立ったまま、倒れません。",
  "**{N:Objet très rapide (balle)}**：とても速く投げたオブジェクトが壁を抜けるときにチェックします。",
 ]),

 ('h2', "横スクロールのキャラクター", 'plateforme'),
 ('p', "**{N:Personnage de plateforme}** を選ぶと、主人公が歩き、跳び、登ります。プレイヤー用のボタンは、ゲーム中に自動で画面に出ます。"),
 ('img', 'comportement_4.jpg', "{N:Personnage de plateforme} とジャンプの設定"),
 ('ul', [
  "**{N:Commandes}**：**{N:Boutons}**（< と > のボタン）、**{N:Joystick}**、**{N:Pencher}**（本体を傾ける）、**{N:Aucune}**（ノードで動かす）。",
  "**{N:Vitesse (m/s)}**：4 = 1 秒に 4 メートル進みます。",
  "**{N:Hauteur de saut (m)}**：数字が大きいほど高く跳びます。",
  "**{N:Sauts à la suite}**：2 = 二段ジャンプ。",
  "**{N:Grimpe aux échelles}**：**{N:Une échelle}** をチェックしたオブジェクトを登ります。ジョイスティックを上に倒すか、ジャンプボタンを押し続けます。",
  "**{N:L'image se retourne}**：画像が進む方向を向きます。右向きに描いてください。",
 ]),
 ('tip', "短く押すと小さなジャンプ、長く押すと大きなジャンプになります。"),
 ('att', "地面は **{N:Solide (ne bouge pas)}** にしてください。そうしないと、キャラクターが通り抜けて落ちます。"),

 ('h2', "見下ろし型のキャラクター", 'dessus'),
 ('p', "**{N:Personnage vu de dessus}** を選ぶと、どの方向にも動け、落ちません。冒険ゲーム、迷路、宇宙船などに。"),
 ('img', 'comportement_5.jpg', "{N:Personnage vu de dessus}：ジョイスティックが最初から選ばれています"),
 ('ul', [
  "**{N:Commandes}**：**{N:Joystick}**、**{N:Pencher}**、**{N:Aucune}**。",
  "**{N:Directions}**：**{N:4 directions}** でななめ移動をなくせます。左右だけ、上下だけにもできます。",
 ]),

 ('h2', "見回り", 'patrouille'),
 ('p', "**{N:Patrouille}** を選ぶと、自分で行ったり来たりし、壁で引き返します。敵や見張りに。"),
 ('img', 'comportement_6.jpg', "{N:Patrouille} と {N:Poursuit le héros (m)} の設定"),
 ('ul', [
  "**{N:Départ vers}**：最初に進む向き。上か下にすると、飛びます。",
  "**{N:Distance (m)}**：置いた場所からどこまで進むか。",
  "**{N:Pause au bout (s)}**：引き返す前に待つ時間。",
  "**{N:Demi-tour au bord du vide}**：足場から落ちません。",
  "**{N:Poursuit le héros (m)}**：主人公がこの距離より近づくと、敵が追いかけます。0 = 追いかけません。",
 ]),
 ('att', "敵が追いかけるのは **{N:Personnage de plateforme}** のオブジェクトだけです。その **{N:Commandes}** が **{N:Aucune}** のときは追いかけません。"),

 ('h2', "動く足場", 'mobile'),
 ('p', "**{N:Plateforme mobile}** を選ぶと、行ったり来たりし、上に乗ったキャラクターを運びます。エレベーターにするには、**{N:Départ vers}** を **{N:Haut}** にします。"),
 ('img', 'comportement_7.jpg', "{N:Plateforme mobile}：速さ、向き、距離、休み時間"),
 ('p', "壁では止まらず、いつも決めた距離を全部進みます。主人公が下から乗れるようにするには、**{N:Traversable par dessous}** をチェックします。"),

 ('h2', "指で動かす", 'glisse'),
 ('p', "**{N:Glissé au doigt}** を選ぶと、プレイヤーが指でつかんで動かせます。放すと落ちます。パズルなら **{N:Gravité (0 = flotte)}** を 0 にすると、放した場所にとどまります。"),

 ('h2', "3D では", '3d'),
 ('p', "ウィンドウは同じですが、設定は少なめです。**{N:Personnage de plateforme}** は **{N:Personnage (joystick, saut)}** という名前になり、**{N:Personnage vu de dessus}** はありません。テスト版282からは **{N:Voiture}** もあります。[車を作る](guide:voiture)を読んでください。"),

 ('h2', "3D で家の中に入る：当たり判定の形", 'forme'),
 ('p', "テスト版 271 から、**{N:Forme solide}** の設定（**{N:Physique}** の列）で、ほかのオブジェクトをさえぎる形を決められます。3D モデルを **{N:Décor (traversable)}** から **{N:Solide (ne bouge pas)}** に変えると、自動で **{N:Exacte}** になります。古いプロジェクトでは自分で選んでください。"),
 ('ul', [
  "**{N:Boîte}**：モデルを囲む見えない箱。単純で速いですが、中には入れません。",
  "**{N:Exacte}**：くぼみも含めたモデルの本当の形。ドアから中に入ったり、アーチの下をくぐったりできます。",
  "**{N:Simplifiée}**：くぼみのない包み。軽いので岩などに向いています。",
 ]),
 ('img', 'comportement_8.jpg', "ドアが開いています：騎士が 2 軒の家の間を通ります"),
 ('tip', "**{N:Exacte}** では、動く部品は見えている場所でさえぎります。ドアが閉まっていれば止まり、開いていれば通れます。開くときにドアがキャラクターを押す場合は、オブジェクトを 180° 回してください。"),
 ('att', "**{N:Tombe (gravité)}** のオブジェクトには、**{N:Exacte}** を選んでもくぼみはありません。落ちていくお椀の中にビー玉は残りません。"),
 ('tip', "ヒント：同じオブジェクトすべてに同じ設定を付けるには、ウィンドウの上の **{N:Appliquer aux pareils}** をタップします（テスト版 276）。[グリッドで建てる（3D）](guide:grille) を見てください。"),

 ('h2', "ゲーム中に変える", 'jeu'),
 ('p', "**{N:Changer le comportement}** ノードを使うと、ゲームの途中で動き方を変えられます。固い箱が落ち始める、見張りが止まる、などです。ゲームを止めると、すべて元に戻ります。"),

 ('h2', "うまくいかないとき", 'souci'),
 ('ul', [
  "**オブジェクトが画面の外へ落ちる**：下に固いものがありません。地面を **{N:Solide (ne bouge pas)}** にします。",
  "**オブジェクトが地面を通り抜ける**：オブジェクトか地面の **{N:Capteur (détecte, sans choc)}** がチェックされていないか見て、外します。",
  "**キャラクターが動かない**：**{N:Commandes}** が **{N:Aucune}** になっていないか、速さが 0 になっていないか確かめます。",
  "**敵がだれも追いかけない**：**{N:Poursuit le héros (m)}** が 0 か、主人公が **{N:Personnage de plateforme}** になっていません。",
  "**キャラクターがはしごを登らない**：チェックが 2 つ必要です。キャラクターに **{N:Grimpe aux échelles}**、はしごに **{N:Une échelle}**。",
 ]),

 ('h2', "さらに先へ", 'plus'),
 ('p', "[アニメーションツール](guide:animation)で主人公の足を動かしたり、設定した敵を [Prefab](guide:prefab) にして何度も置いたりしましょう。"),
]
