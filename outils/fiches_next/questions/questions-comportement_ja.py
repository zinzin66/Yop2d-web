# questions-comportement.py の日本語訳（形は T["en"] と同じ。{N:...} の中はフランス語のまま）。
T = {
 "titre_page": "オブジェクトの動き方（⚙）についての質問 | Yop2D Next",
 "description": "はしご、下からすりぬける足場、エレベーター、ひろえるもの、ボタン、ぶつかる場所、アニメーション、スマホをかたむける：Yop2D Next の ⚙ ウィンドウのせつめい。",
 "h1": "オブジェクトの動き方（⚙）についての質問",
 "carte": ["動き方（⚙）についての質問", "はしご、エレベーター、ボタン、ぶつかる場所…"],
 "blocs": [
  ["p", "**{N:⚙ Comportement de l'objet}** ウィンドウは、インスペクターから開くよ：オブジェクトをタッチして、このボタンをタッチしてね。ここでは、その設定についてよく聞かれる質問に答えるよ。ちょうどいい動き方をえらぶなら、[どの動き方をえらぶ？](guide:faire-choisir-comportement) を見てね。"],
  ["tip", "わからない言葉がある？[Yop2D の用語集](guide:glossaire) を見てね。"],

  ["h2", "はしごを作るには？", "echelle"],
  ["bloc", [["ol", [
    "はしごをおいてね（画像か **{N:Carré}**）。それをタッチして、**{N:⚙ Comportement de l'objet}**：**{N:Décor}** のままにして、**{N:③ IL EST AUSSI… (plusieurs choix)}** の部分で **{N:Une échelle}** にチェックしてね。",
    "主人公は **{N:Personnage de plateforme}** で、**{N:Peut grimper aux échelles}** が **{N:oui}** になっていないといけないよ（さいしょからそうなっているよ）。",
    "ゲームの中で：主人公をはしごの前において、ジョイスティックを上か下にたおしてね。ボタンなら：**{N:Bouton haut}** と **{N:Bouton bas}**。",
    "はしごからはなれるには：ジャンプするか、ジョイスティックを横にたおしてね。キャラクターに **{N:Sur l'échelle}** のアニメーションがあれば（名前に「climb」か「grimpe」が入っているもの）、ひとりでに動くよ。"]]]],
  ["tip", "ノードで動かす主人公（**{N:Commandes}** が **{N:Aucune}**）：**{N:Peut grimper aux échelles}** を **{N:oui}** にしてね。ノードがはしごの上へ動かすと、はしごにつかまって落ちないよ。"],

  ["h2", "下からジャンプですりぬけられる足場を作るには？", "traversable-par-dessous"],
  ["bloc", [["ul", [
    "足場をタッチ → **{N:⚙ Comportement de l'objet}** → **{N:Sol / mur}**、それから **{N:Traversable par dessous}** にチェックしてね。",
    "主人公は下からジャンプしてすりぬけて、上にのるよ。たくさんのアクションゲームと同じだよ。",
    "このチェックは **{N:Sol / mur}** と **{N:Ascenseur (va et vient)}** にあるよ。"]]]],

  ["h2", "エレベーターを作るには？", "ascenseur"],
  ["bloc", [["ul", [
    "**{N:Ascenseur (va et vient)}** をえらんでね：足場がひとりで動いて、上にのっているものを運ぶよ。シーンにおいた場所から出発するよ。",
    "**{N:Il part vers}**：**{N:Le haut}**、**{N:Le bas}**、**{N:La droite}**、**{N:La gauche}**。**{N:Distance}**：**{N:Courte}** から **{N:Très longue}** まで。**{N:Vitesse}** と **{N:Pause à chaque bout}** も決めてね。",
    "**{N:Il part}**：**{N:Tout de suite}**、または **{N:Quand on monte dessus}**。",
    "**{N:Si quelqu'un est écrasé}**：**{N:Le repousse}**、**{N:Recommence la scène}**、**{N:Retire une vie}**（「vies」という変数がいるよ）。",
    "1 つずつ見るなら：[動く足場](guide:faire-plateforme-mobile)。"]]]],

  ["h2", "ひろえるものを作るには？", "ramassable"],
  ["bloc", [["ul", [
    "オブジェクトにタグをつけて（たとえば **piece**）、それから：**{N:Quand un objet touche un tag}**（主人公、タグ **piece**）→ **{N:Détruire un objet}**（**{N:L'objet impliqué (l'objet touché)}**）→ **{N:Ajouter à une variable}**（スコア、+1）。",
    "持ちもの（インベントリ）にするなら：**{N:Ajouter à l'inventaire}**（タイプが **{N:Liste d'inventaire}** の変数）、それからオブジェクトを消すか、**{N:Visibilité}** でかくしてね：どちらでも **{N:Si dans l'inventaire}** はちゃんと見つけるよ。",
    "ぜんぶ入ったれい：[スコアを見せる](guide:faire-score)、[ドアとカギ](guide:faire-cle-porte)。"]]]],

  ["h2", "スマホをかたむけてあそぶには？", "pencher-telephone"],
  ["bloc", [["ul", [
    "ころがるボール：**{N:⚙ Comportement de l'objet}** → **{N:Physique réaliste}**、**{N:Type d'objet}** を **{N:Normal (tombe, est poussé)}** にして、**{N:Bille : roule quand on penche le téléphone}** にチェックしてね。落ちずにころがって（上から見た画面）、**{N:Sol / mur}** のオブジェクトではねかえるよ。",
    "キャラクター：**{N:⚙ Comportement de l'objet}** → **{N:Personnage vu de dessus}** か **{N:Personnage de plateforme}**、それから **{N:Commandes}** を **{N:Incliner}** にしてね。プラットフォームのキャラクターをジャンプさせるには **{N:Bouton pour sauter}** を選んでね。",
    "自分のノードで使うには：`inclinaison.x` と `inclinaison.y` は -1 から 1（たとえば **{N:À chaque image}** → **{N:Pousser un objet}** で X に加える `=inclinaison.x * 6`）。「ゼロ」は、ゲーム開始時にプレイヤーがスマホを持っている向きだよ。**{N:Remettre l'inclinaison à zéro}** でやり直せるよ（たとえば「中央に戻す」ボタンで）。",
    "ほんもののスマホかタブレットがいるよ：**{N:Jouer}** でためしてね。"]]]],

  ["h2", "ジョイスティックのかわりにボタンで主人公を動かすには？", "commandes-boutons"],
  ["bloc", [["ol", [
    "ボタンをおいてね：**{N:Ajouter}** → **{N:Interactifs}** → **{N:Bouton d'action}**（どんな画像でもいいよ）。わかりやすい名前をつけてね：left、right、jump…",
    "主人公をタッチ → **{N:⚙ Comportement de l'objet}** → **{N:Commandes}**：**{N:Boutons}**。",
    "行ごとにオブジェクトをえらんでね：**{N:Bouton gauche}**、**{N:Bouton droite}**。上から見た主人公や、のぼる主人公なら **{N:Bouton haut}** と **{N:Bouton bas}** も。アクションゲームの主人公なら **{N:Bouton pour sauter}**。",
    "ゲームの中では、指がボタンにのっているあいだ、主人公が動くよ。何本の指でも同時に使えるよ。"]]]],

  ["h2", "ぶつかる場所（「{N:Où il se cogne}」）は何のため？", "zone-contact"],
  ["bloc", [["ul", [
    "オブジェクトの中で、かべにぶつかったり、ほかのオブジェクトにさわったりする部分だよ（**{N:Quand un objet touche un tag}** でも使うよ）。",
    "**{N:Tout l'objet}**：画像ぜんぶ。**{N:Sur mesure}**：自分で決める四角で、画像より小さくできるよ。",
    "どこにある？：**{N:④ ZONE DE CONTACT}** の部分、**{N:Où il se cogne}** の行 → **{N:Sur mesure}**、それから **{N:Largeur de la zone}**、**{N:Hauteur de la zone}**、**{N:Décalage X de la zone}**、**{N:Décalage Y de la zone}**。オブジェクトの上のつまみを動かしてもいいよ。",
    "画像のまわりにすきまがあるとき、かみの毛や剣があるときにべんりだよ：主人公がひっかかったり、遠くからあたったりしなくなるよ。"]]]],

  ["h2", "ひとりでに動くアニメーションをえらぶには？", "animations-auto"],
  ["bloc", [["ul", [
    "**{N:Personnage de plateforme}** か **{N:Personnage vu de dessus}** なら：**{N:ANIMATIONS JOUÉES TOUTES SEULES}** の部分、**{N:Animations automatiques}** の行を **{N:oui}** にしてね。",
    "Yop2D は名前でアニメーションを見つけるよ：「walk」（または marche）、「idle」（repos）、「jump」（saut）、「climb」（grimpe）、「crouch」（accroupi）。キャラクターがいくつもいる？オブジェクトの名前からはじめてね：「hero_walk」。",
    "べつのアニメーションにするなら、行（**{N:Immobile}**、**{N:Marche}**、**{N:En l'air}**、**{N:Sur l'échelle}**、**{N:Bas au sol}**）をタッチして、アニメーションをえらんでね。**{N:Vitesse des animations}** でそのはやさを決めるよ。",
    "**{N:non}** にすると、**{N:Jouer l'animation}** ノードで自分でえらぶよ。1 つずつ見るなら：[動きに合わせたアニメーション](guide:faire-animations)。"]]]],

  ["h2", "「{N:La vitesse suit une variable (en %)}」は何のため？", "vitesse-variable"],
  ["bloc", [["ul", [
    "オブジェクトのはやさが、変数のパーセントにしたがうよ：100 = 決めたはやさ、50 = 半分のはやさ、0 = 動かない、200 = 2 ばいのはやさ。",
    "どこにある？：**{N:Vitesse}** の下、**{N:La vitesse suit une variable (en %)}** の行 → 変数をえらんでね。先に変数を作っておいてね（たとえば **energy**、さいしょの数は 100）。",
    "あとはノードで変数を変えるよ：どろの中なら **{N:Modifier une variable}** energy = 50、ボーナスなら 150。[変数を作って使う](guide:faire-variable) を見てね。"]]]],

  ["h2", "「{N:Emporte ce qui est posé dessus}」は何のため？", "emporte"],
  ["bloc", [["ul", [
    "自分で動かす **{N:Sol / mur}** のためだよ：上にのっている主人公も一緒に動くよ。そうしないと、主人公はその場にのこって落ちてしまうよ。",
    "どこにある？：**{N:Sol / mur}**、それから **{N:Emporte ce qui est posé dessus}** にチェックしてね。",
    "この地面は **{N:Jouer le mouvement (étapes)}**（ツール **{N:Créer un mouvement}**）か **{N:Suivre le parcours}**（ツール **{N:Créer un parcours}**）で動かしてね。",
    "もっとかんたん：**{N:Ascenseur (va et vient)}** はひとりで動いて、上にのっているものも運んでくれるよ。"]]]],

  ["h2", "ゲームのとちゅうで動き方を変えるには？", "changer-en-jeu"],
  ["bloc", [["ul", [
    "**{N:Changer le comportement}** ノード（なかま **{N:Mouvements & IA}**）だよ。",
    "**{N:Comment il bouge}**（**{N:Décor}** から **{N:Glissé avec le doigt}** まで、それに **{N:Ascenseur (va et vient)}** と **{N:Physique réaliste}** も）、**{N:Vitesse}**、**{N:Hauteur de saut}**、はしごを変えられるよ。**{N:(ne pas changer)}** はそのままにするよ。",
    "れい：プレイヤーがレバーを引く → 箱が **{N:Tombe et rebondit}** になって落ちる。",
    "主人公の **{N:Commandes}** も変えられるよ：**{N:Joystick}**、**{N:Boutons}**、**{N:Aucune}**（このときはノードが主人公を動かすよ）。はやさをなめらかに変えるなら：**{N:La vitesse suit une variable (en %)}**（上を見てね）。"]]]],

  ["h2", "向き（4、ななめから見た画面、左 / 右）は何のため？", "directions"],
  ["bloc", [["ul", [
    "**{N:Personnage vu de dessus}** の設定で、**{N:Directions}** の行だよ。主人公はいつでもどの方向にも動けるよ：これは、どの**アニメーション**を使うかを決めるものだよ。",
    "**{N:4 (haut bas gauche droite)}**：方向ごとに 1 つのアニメーション。たとえば「walk_up」「walk_down」「walk_left」「walk_right」（と「idle_up」…）。",
    "**{N:Vue iso}**：ひし形のマスのマップのため。ななめの 4 方向（「walk_ne」「walk_nw」「walk_se」「walk_sw」）で、ひし形の上のように、上や下にはゆっくり動くよ。",
    "**{N:Gauche / droite}**：アニメーションは 1 つだけで、左に行くときは左右がはんたいになるよ。1 つずつ見るなら：[上から見たゲーム](guide:faire-vue-dessus)。"]]]],

  ["h2", "2つのジョイスティックで2人用ゲームを作るには？", "deux-joysticks"],
  ["bloc", [["ul", [
    "**{N:Joystick}** を **2つ**（左に1つ、右に1つ）と **主人公を2人**（たとえば **{N:Personnage vu de dessus}** を2つ）置いてね。",
    "1つ目のジョイスティックをタップ → インスペクター → **{N:Objet piloté}**：1人目の主人公を選ぶ。2つ目のジョイスティックと2人目の主人公も同じようにしてね。",
    "ゲームでは、それぞれのプレイヤーが自分のジョイスティックで自分の主人公を動かすよ。どのジョイスティックにも選ばれていない主人公は、最初の空いているジョイスティックについていくよ。"]]]],
  ["tip", "はやさやジャンプの高さは、[ジャンプの高さを変える](guide:faire-hauteur-saut) と [どこにあるの？](guide:ou-trouver) を見てね。キャラクターとそのそうさは：[キャラクターについての質問](guide:questions-personnage)。"]
 ]
}
