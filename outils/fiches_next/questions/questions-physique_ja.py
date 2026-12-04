# questions-physique.py の日本語訳（形は T["en"] と同じ。{N:...} の中はフランス語のまま）。
T = {
 "titre_page": "物理（落ちる・ころがる・こわれるもの）についての質問 | Yop2D Next",
 "description": "ロープ、くさり、ゆれるドア、車、あやつり人形、山なりに投げる、ばくはつ、落ちる絵、重力、そざい、重さ、はねかえり：Yop2D Next の答え。",
 "h1": "物理についての質問",
 "carte": ["物理", "ロープ、ドア、車、投げる、ばくはつ、重力、そざい…"],
 "blocs": [
  ["p", "Yop2D Next の**ほんものみたいな物理**についての質問に、みじかく答えるよ：落ちる、ころがる、はねる、つながるオブジェクト。**太字**の名前は、画面に出ている名前だよ。"],
  ["tip", "ここにあることは、ほとんど **{N:Physique réaliste}** の動き方がいるよ（インスペクターの **{N:⚙ Comportement de l'objet}** ボタン）。ちょうどいい動き方をえらぶなら：[どの動き方をえらぶ？](guide:faire-choisir-comportement)。"],

  ["h2", "ロープやくさりを作るには？", "corde-chaine"],
  ["bloc", [["ol", [
    "ぶらさがるもの（ランタン、箱）：**{N:Physique réaliste}**、タイプ **{N:Normal (tombe, est poussé)}**。フック：上にある小さなオブジェクト。物理なしでいいよ、動かないから。",
    "**{N:Au démarrage}** → **{N:Relier deux objets}**：オブジェクト A = ランタン、**{N:Objet B}** = フック、**{N:Sorte de liaison}** 「ロープ」、ロープを見るなら「ロープを見せる」をはいにしてね。",
    "「指で切れる」をはいにすると：プレイヤーが指でロープの上をなぞると切れて、**{N:Quand une corde est coupée}** イベントが動くよ。ノードで切るなら：**{N:Couper une liaison}**。",
    "曲がるくさり：**{N:Physique réaliste}** の輪をいくつも用意して、それぞれを前の輪に「ちょうつがい」でつなげてね。",
    "3D では：**{N:Attacher deux objets (3D)}**、**{N:Rotule (pendule, chaîne)}** で。"]]]],

  ["h2", "ゆれるドアやはね橋を作るには？", "porte-pont-levis"],
  ["bloc", [["ol", [
    "ドア（または橋の板）：**{N:Physique réaliste}**、タイプ **{N:Normal (tombe, est poussé)}**。",
    "**{N:Au démarrage}** → **{N:Relier deux objets}**：オブジェクト A = ドア、**{N:Objet B}** は空のまま（景色にぶらさがるよ）、**{N:Sorte de liaison}** 「ちょうつがい」、オブジェクト A の点は**左**（ちょうつがいのがわ。はね橋なら**下**）。つなぎに名前をつけてね。たとえば **bridge**。",
    "下のげんかいと上のげんかい（角度）：どこまで回れるか（たとえば 0 と 90 で、4 分の 1 回り）。",
    "橋を上げるなら：**{N:Régler une liaison}**（つなぎ **bridge**、モーター：はやさ **45**。止めるなら **0**）。上から見たドアは落ちてはいけないよ：**{N:Gravité de cet objet}** = **{N:Aucune (flotte)}**。",
    "3D では：**{N:Attacher deux objets (3D)}**、**{N:Charnière verticale (porte)}** か **{N:Charnière couchée (pont-levis, balançoire)}** で。オブジェクトには **{N:Objet physique (tombe, roule, rebondit)}** の動き方がいるよ。"]]]],

  ["h2", "車やあやつり人形を作るには？", "voiture-pantin"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Outils}** → **{N:Créer un corps}** をタッチして、名前をつけてね（たとえば **car**）。",
    "**＋** ボタンでパーツをふやして（画像か形）、絵みたいにならべてね：車体と 2 つのタイヤ、または人形の頭、むね、うで、足。",
    "**{N:Relier}** をえらんで、2 つのパーツをタッチして、右の **{N:Sorte de liaison}** を決めてね。車：**{N:Roue}**、**{N:Moteur}** とその **{N:Vitesse du moteur}** で。人形：ひじとひざに **{N:Charnière}**。",
    "**{N:Essayer}** をタッチすると、落ちてころがるのが見られるよ。それから **{N:Poser dans la scène}**。ゲーム中は、**{N:Poser un corps (pantin, voiture…)}** ノードでもう 1 つおけるよ。",
    "ゲーム中にモーターを動かす・止めるなら：**{N:Régler une liaison}** で、**{N:Nom pour les nœuds :}** の行に書いた名前を使ってね。プレイヤーが乗り物を組み立てる？**{N:Assembler les pièces}** ノード。"]]]],

  ["h2", "オブジェクトを山なりに投げるには（アングリーバードみたいに）？", "lancer-en-cloche"],
  ["bloc", [["ol", [
    "鳥と箱：**{N:Physique réaliste}**、タイプ **{N:Normal (tombe, est poussé)}**。地面：**{N:Sol / mur}**。",
    "**Throw** ボタン（**{N:Bouton avec texte}**）：**{N:Au clic sur un objet}**（**Throw**）→ **{N:Lancer (angle et vitesse)}**（オブジェクト **bird**、角度 **-45**、さいしょのはやさ **1500**）。",
    "あとは重力がやってくれるよ：鳥はカーブをえがいてとんで、箱をたおすよ。角度 0 = 右、-90 = 上。はやいほど遠くへとぶよ。",
    "プレイヤーが指でオブジェクトを動かせるようにするなら：**{N:Doigt appuyé}** → **{N:Saisir avec le doigt (physique)}**。",
    "3D では：**{N:Lancer en cloche (3D)}** で、オブジェクトがちょうど目当てに落ちるよ。"]]]],

  ["h2", "箱をふきとばすばくはつを作るには？", "explosion-caisses"],
  ["bloc", [["ul", [
    "箱には **{N:Physique réaliste}** の動き方をつけてね：ふきとぶのは、このオブジェクトだけだよ。",
    "**{N:Au clic sur un objet}**（**bomb**）→ **{N:Explosion (souffle physique)}**（オブジェクト **bomb**、半径 **400**、力 **1500**）→ **{N:Effet de particules}**（ばくはつの見本）→ **{N:Détruire un objet}**（**bomb**）。",
    "まんなかに近い箱ほど強くとばされて、くるくる回りはじめるよ。このノードは何もこわさないよ：ばくだんを消すのは **{N:Détruire un objet}** だよ。",
    "3D では：**{N:Souffle d'explosion (3D)}**。目に見えるばくはつ（つぶ、ゆれ）は：[ばくはつを作るには？](guide:faire-explosion)。"]]]],

  ["h2", "指でかいた線をオブジェクトにするには？", "dessin-objet"],
  ["bloc", [["ul", [
    "**{N:Au démarrage}** → **{N:Dessiner au doigt}**（インク **2500**）。指をはなすと、線がほんものの物理オブジェクトになって、落ちてころがるよ。",
    "「絵は…」の設定を「その場にのこる（固定）」にすると：線は動かない橋やかべになるよ。",
    "線がかきおわったら：**{N:Quand un dessin est terminé}** イベント、オブジェクト「# dessin」（絵のタグ）。絵はかかわったオブジェクトだよ。リストに「# dessin」がまだないなら、**＋ {N:Écrire un tag…}**（いちばん下の行）をタッチして **dessin** と書いてね。",
    "のこりのインク（%）は **encre** 変数に入っているよ：**{N:À chaque image}** → **{N:Modifier un texte}** `=encre`。えんぴつをしまうなら：**{N:Dessiner au doigt}** で「かくのをやめる」。"]]]],

  ["h2", "ステージぜんぶの重力を決めるには（月の上みたいに）？", "gravite-niveau"],
  ["bloc", [["ul", [
    "**{N:Au démarrage}** → **{N:Régler le monde physique}**：下向きの重力を **20** % にすると月の上だよ（100 = ふつう、0 = 宇宙、マイナス = みんな上に落ちる）。右向きの重力にすると、ずっとふいている風になるよ。",
    "**{N:Physique réaliste}** のオブジェクトにきくよ。**{N:⚙ Comportement de l'objet}** の主人公や落ちるオブジェクト（**{N:Tombe et rebondit}**、**{N:Personnage de plateforme}**…）にもきくよ。こちらは自分の **{N:Gravité}** の設定（**{N:Légère}**…）ももっているよ。風（右むきの重力）と正確さは **{N:Physique réaliste}** だけだよ。",
    "ういているオブジェクトが 1 つだけ（ふうせん）なら：**{N:Physique réaliste}** の設定で **{N:Gravité de cet objet}** = **{N:Aucune (flotte)}**。",
    "3D では：**{N:Gravité (3D)}**（30 % = 月の上）。アクションゲームの主人公をもっと高くジャンプさせるなら：[ジャンプの高さを変えるには？](guide:faire-hauteur-saut)。"]]]],

  ["h2", "そざい、重さ、はねかえり、すべりにくさは何のため？", "matiere-poids-rebond"],
  ["bloc", [["ul", [
    "**{N:Physique réaliste}** の設定だよ。**{N:⚙ Comportement de l'objet}** → **{N:② SES RÉGLAGES}** にあるよ。",
    "**{N:Matière}** は、ぜんぶいっぺんに決めるよ：**{N:Bois}**、**{N:Pierre}**、**{N:Métal}**（とても重い）、**{N:Caoutchouc}**（よくはねる）、**{N:Ballon}**（軽くてよくはねる）、**{N:Glace}**（すべる）、**{N:Plume}**（とても軽くて、空気でゆっくりになる）。",
    "**{N:Poids}**：重いオブジェクトは軽いものをおして、自分はなかなかおされないよ。**{N:Rebond}**：ぜんぜんはねない、からよくはねる（ボール）まで。",
    "**{N:Accroche au sol}**：**{N:Glisse}** = 氷の上みたい（ホッケーのパック）、**{N:Accroche}** = すぐ止まる（タイヤ）。**{N:Freinage de l'air}** は空中でオブジェクトをゆっくりにするよ。",
    "ゲーム中に変えるなら：**{N:Régler un objet physique}** ノード（3D では **{N:Régler un objet physique (3D)}**）。"]]]],

  ["h2", "「とてもはやいオブジェクト（うすいかべをぜったいにすりぬけない）」は何のため？", "objet-tres-rapide"],
  ["bloc", [["ul", [
    "とてもはやいオブジェクト（たま、や）は、ゲームの 2 つの画面のあいだに、うすいかべをとびこえてしまうことがあるよ：すりぬけちゃうんだ。",
    "**{N:Physique réaliste}** の設定で **{N:Objet très rapide (ne traverse jamais un mur fin)}** にチェックしてね：Yop2D がとちゅうの道をぜんぶしらべて、かべで止まるよ。",
    "チェックするのは、はやいオブジェクトだけにしてね：スマホの仕事が少しふえるからね。このチェックは **{N:Normal (tombe, est poussé)}** タイプにしかないよ。",
    "ぜんぶのオブジェクトにいっぺんにするなら：**{N:Régler le monde physique}**、正確さ「高い」。"]]]],

  ["tip", "何も動かない？タイプを見てね：**{N:Fixe (sol, mur, support)}** はぜったいに動かない、**{N:Normal (tombe, est poussé)}** は落ちて、おされるよ。[ゲームが動かない](guide:depannage) も見てね。"]
 ]
}
