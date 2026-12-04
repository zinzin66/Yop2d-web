# questions-personnage.py の日本語訳（形は T["en"] と同じ。{N:...} の中はフランス語のまま）。
T = {
 "titre_page": "キャラクターとそうさについての質問 | Yop2D Next",
 "description": "ジョイスティック、アクションボタン、走る、2 段ジャンプ、2 人であそぶ、ゲームパッド、パーツのキャラ、話す顔、チェックポイント、トランポリン：Yop2D Next の答え。",
 "h1": "キャラクターとそうさについての質問",
 "carte": ["キャラクターについての質問", "ジョイスティック、ボタン、2 段ジャンプ、ゲームパッド、チェックポイント…"],
 "blocs": [
  ["p", "主人公、画面のそうさボタン、主人公の動き：よく聞かれる質問に答えるよ。主人公の設定は **{N:⚙ Comportement de l'objet}** にあるよ（[動き方についての質問](guide:questions-comportement) を見てね）。"],
  ["tip", "わからない言葉がある？[Yop2D の用語集](guide:glossaire) を見てね。"],

  ["h2", "ジョイスティックを入れるには？", "ajouter-joystick"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** ボタン（+）→ **{N:Interactifs}** → **{N:Joystick}**、それから **{N:Ajouter}**。画面の左下においてね。",
    "主人公は **{N:Personnage de plateforme}** か **{N:Personnage vu de dessus}** で、**{N:Commandes}** を **{N:Joystick}** にしてね：ひとりでについていくから、ノードはいらないよ。",
    "3D では、**{N:Personnage à la 3e personne}** にはもう画面にジョイスティックがあるよ。ほかの 3D オブジェクトなら：**{N:Déplacer au joystick (3D)}** ノード。",
    "自分のノードで使うなら：**{N:Si joystick}**、または式 `=joystick.x` と `=joystick.y`（-1 から 1 まで）。"]]]],

  ["h2", "アクションボタン（うつ、ジャンプ）を入れるには？", "bouton-action"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Interactifs}** → **{N:Bouton d'action}**：ゲームパッドのような丸いボタンだよ。名前をつけてね。たとえば **shoot**。",
    "**{N:Blueprint}** で：**{N:Au clic sur un objet}**（オブジェクト **shoot**）→ したいこと：**{N:Tirer un objet}**、**{N:Jouer un son}**…",
    "指をのせているあいだ、うちつづけるなら：**{N:Doigt maintenu sur un objet}** → **{N:Pas plus d'une fois toutes les…}**（0.3 秒）→ **{N:Tirer un objet}**。",
    "ジャンプならノードはいらないよ：[ボタンでジャンプ](guide:faire-sauter-bouton)。うつなら：[たまをうつ](guide:faire-tirer)。"]]]],

  ["h2", "ボタンをおしているあいだ主人公を走らせるには？", "courir"],
  ["bloc", [["ol", [
    "**{N:Bouton d'action}** をおいて、**run** という名前にしてね。",
    "**{N:Doigt maintenu sur un objet}**（run）→ **{N:Changer le comportement}**（主人公、**{N:Vitesse}**：**{N:Rapide}**）。",
    "**{N:Fin de clic}** → **{N:Changer le comportement}**（主人公、**{N:Vitesse}**：**{N:Normale}**）：指をはなすと、また歩くよ。",
    "もっとこまかいはやさ（どろ、ボーナス）なら：**{N:⚙ Comportement de l'objet}** の **{N:La vitesse suit une variable (en %)}**。"]]]],

  ["h2", "2 段ジャンプを作るには？", "double-saut"],
  ["bloc", [["ol", [
    "主人公（**hero**）：**{N:Personnage de plateforme}** で、**{N:Bouton pour sauter}** に **jump** ボタンを入れてね（[ボタンでジャンプ](guide:faire-sauter-bouton) を見てね）。この設定で 1 回目のジャンプができるよ。",
    "**jumps** という変数を作ってね：**{N:Nombre entier}**、さいしょの数は 0。",
    "**{N:Au clic sur un objet}**（jump）→ **{N:Si au sol}**（hero）→ False の出口 → **{N:Si une variable…}**（jumps が 0 と同じ）→ True の出口 → **{N:Impulsion (saut)}**（hero、-15）→ **{N:Modifier une variable}**（jumps = 1）。",
    "**{N:À chaque image}** → **{N:Si au sol}**（hero）→ True の出口 → **{N:Modifier une variable}**（jumps = 0）：地面にもどると、また 2 回ジャンプできるよ。"]]]],

  ["h2", "1 つのタブレットで 2 人であそぶには？", "deux-joueurs"],
  ["bloc", [["ul", [
    "主人公 1：**{N:Commandes}** を **{N:Joystick}** にして、画面の左に **{N:Joystick}** をおいてね。",
    "主人公 2：**{N:Commandes}** を **{N:Boutons}** にして、ボタンを右においてね：**{N:Bouton gauche}**、**{N:Bouton droite}**、**{N:Bouton pour sauter}**…",
    "それぞれのプレイヤーが、自分のがわに指をおくよ：何本の指でも同時に使えるよ。",
    "Yop2D Next では、まだ 2 つ目のジョイスティックを 2 人目の主人公につなげられないよ：**{N:Joystick}** にした主人公は、みんな 1 つ目のジョイスティックについていくよ。"]]]],

  ["h2", "ゲームパッドであそぶには？", "manette"],
  ["bloc", [["ul", [
    "ゲームパッドをつないでね（USB ケーブルか Bluetooth）：設定はいらないよ。すぐに使えるよ。2D でも 3D でも。",
    "左のスティックや十字ボタンは、画面のジョイスティックと同じだよ：**{N:Joystick}** にした主人公がついていくよ。",
    "A ボタン = ジャンプ、B = アクション、X = 走る：名前が **jump**（または saut）、**action**、**run**（または courir）ではじまるゲームのボタンを、指でおしたのと同じになるよ。B は **{N:Au bouton Action}** イベントもはじめるよ。",
    "3D では、右のスティックでカメラが回るよ。"]]]],

  ["h2", "パーツでできた歩くキャラクターを作るには？", "personnage-morceaux"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Outils}** → **{N:Atelier personnage}**。",
    "**{N:Nouveau : découper mon image (une seule image)}**（横から見たキャラクター）、または **{N:Nouveau : j'ai déjà les morceaux (une image par morceau)}**。",
    "指でパーツを切りぬいてね（頭、体、うで、足）。それから、つなぎ目に丸をおいてね：**{N:Poser pour moi}** がかわりにやってくれるよ。",
    "**{N:3 Animer}**：ほしい **{N:Mouvements prêts}** にチェックしてね（歩く、ジャンプ、こうげき…）。",
    "**{N:4 Dans le jeu}**：**{N:Poser dans la scène}**（その場で動くよ）、または **{N:Créer les animations}**：**{N:Personnage de plateforme}** がひとりで見つけるアニメーションができるよ。"]]]],

  ["h2", "話してまばたきする顔を作るには？", "portrait"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Outils}** → **{N:Portrait animé}** → **{N:Nouveau portrait (une image d'un personnage vu de face)}**。",
    "**{N:1 Visage}**：頭、目、口のまわりをなぞってね（または **{N:Trouver pour moi}**）。**{N:2 Expressions}**：**{N:Nouvelle expression}** で、うれしい、かなしい…をふやしてね。",
    "**{N:4 Dans le jeu}** → **{N:Poser dans la scène}**：ひとりでまばたきして、首をかしげて、息をするよ。",
    "ノード：**{N:Faire parler (portrait)}**（えらんだ時間だけ口が動くよ）、**{N:Changer l'expression (portrait)}**、**{N:Pencher la tête (portrait)}**。**{N:Dire une phrase}** なら、口はもうひとりで動くよ。"]]]],

  ["h2", "キャラクターに何かを見させたり、ねらわせたりするには？", "regarder-viser"],
  ["bloc", [["ul", [
    "シーンにおいた **{N:Atelier personnage}** のキャラクターのためだよ（ただの画像ではないもの）。",
    "**{N:Regarder vers (personnage)}**：歩きながら、指やオブジェクト（**{N:Objet B}**）のほうに頭を向けるよ。",
    "**{N:Viser avec le bras (personnage)}**：うったり見せたりするために、前のうでを指やオブジェクトのほうに向けるよ。やめるには「On」をいいえにしてね。",
    "ただの画像なら、オブジェクトぜんぶが回るよ：**{N:Orienter vers}**（プレイヤーをねらうたいほう）。"]]]],

  ["h2", "主人公が地面にいるか、動いているかを知るには？", "au-sol-en-mouvement"],
  ["bloc", [["ul", [
    "**{N:Si au sol}**：オブジェクトが地面（**{N:Sol / mur}**、足場）の上にいれば True の出口、空中なら False。3D でも使えるよ。",
    "**{N:Si en mouvement}**：前の画面からオブジェクトが動いていれば True。",
    "**{N:À chaque image}** のあとか、タッチのあとにおいてね：地面にいるときだけジャンプ、歩いているときだけ足音…"]]]],

  ["h2", "主人公を最後のはた（チェックポイント）にもどすには？", "checkpoint"],
  ["bloc", [["ol", [
    "主人公の名前は **heros** だよ。**posx** と **posy** という 2 つの変数を作ってね（**{N:Nombre à virgule}**）。",
    "**{N:Au démarrage}** → **{N:Modifier une variable}**（posx、`=heros.x`）→ **{N:Modifier une variable}**（posy、`=heros.y`）。",
    "タグ **flag** のはた：**{N:Quand un objet touche un tag}**（heros、flag）→ 同じ 2 つの **{N:Modifier une variable}**。",
    "ステージのいちばん下に、タグ **void** の **{N:Zone}** をおいてね：**{N:Quand un objet touche un tag}**（heros、void）→ **{N:Déplacer un objet}**（heros、X `=posx`、Y `=posy`）。",
    "3D では、もうできあがっているよ：**{N:Point de passage}** をおいて（**{N:Ajouter}** → **{N:Formes 3D}**）、**{N:Réglages de la scène 3D}** で **{N:Vide autour des sols}** をえらんでね。落ちた主人公はひとりでそこにもどって、**{N:Quand le héros tombe}** がはじまるよ。"]]]],

  ["h2", "主人公をすごく高くとばすトランポリンを作るには？", "trampoline"],
  ["bloc", [["ul", [
    "トランポリンをおいて、タグ **trampoline** と **{N:Sol / mur}** の動き方をつけてね：主人公がその上にのるよ。",
    "**{N:Quand un objet touche un tag}**（主人公、trampoline）→ **{N:Impulsion (saut)}**（主人公、-28）。",
    "マイナスの数で上に行くよ：数が大きいほど、高くとぶよ（**{N:Moyen}** のジャンプは -18 くらい）。",
    "上から落ちてきたときだけはねるなら：同じノードの **{N:Côté touché}** の設定を、下にしてね。"]]]],

  ["tip", "1 つずつのせつめいはもうあるよ：[ボタンでジャンプ](guide:faire-sauter-bouton)、[ジャンプの高さを変える](guide:faire-hauteur-saut)、[動きに合わせたアニメーション](guide:faire-animations)、[主人公についていくカメラ](guide:faire-camera)、[上から見たゲーム](guide:faire-vue-dessus)、[落ちるオブジェクト](guide:faire-chute)。"]
 ]
}
