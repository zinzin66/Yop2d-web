# ajouts_depannage.py の日本語訳（形は T["en"] と同じ。{N:...} の中はフランス語のまま）。
T = {
 "blocs": [
  ["h2", "アニメが再生されない", "animation-ne-se-joue-pas"],
  ["bloc", [["ul", [
    "**{N:Jouer l'animation}** で、**{N:Animation}** をえらんでね。えらんでないと、Yop2D が画面の下に **{N:« Jouer l'animation » : aucune animation choisie.}** と出すよ。消したアニメや名前を変えたアニメだと **{N:Animation introuvable :}** と出るよ。",
    "アニメは**1回だけ**再生されて、最後の絵で止まるよ：**ループ（はい / いいえ）** を **はい** にしてね（歩く、ほのお…）。",
    "2つのノードが**毎フレームそれぞれちがうアニメ**をはじめると、アニメがずっと最初の絵にもどってしまうよ：動きが変わったときに1回だけはじめてね。**{N:①  Sur quoi ?}** も見てね：ノードが正しいオブジェクトをねらっていないとだめだよ。",
    "ふるまい（プラットフォーム、パトロール…）をもつキャラクターは、アニメの名前を見て自分でアニメを変えるよ（**{N:Animations automatiques}**）。きみのアニメは、再生中はそちらが先だよ。[動きに合わせたアニメ](guide:faire-animations) を見てね。",
    "読みこんだ 3D モデルなら：**{N:Jouer une animation du modèle (3D)}**。"]]]],
  ["h2", "音楽が止まらない、また最初から鳴る、2回鳴る", "musique-ne-s-arrete-pas"],
  ["bloc", [["ul", [
    "音楽は**シーンを変えても鳴りつづける**よ：わざとそうなっているんだ。止めるには：**{N:Arrêter la musique}** を、シーンを変える直前か、次のシーンの **{N:Au démarrage}** の中に置いてね。",
    "**{N:Jouer la musique}** はいつも**最初から**はじまるよ。**{N:À chaque image}** の下だと、ずっと最初からやりなおしになるよ：**{N:Au démarrage}** の下に置いてね。",
    "どのシーンも同じ音楽をはじめると（または **{N:Recommencer la scène}** のあと）、最初からになるよ：最初のシーンで1回だけはじめてね。",
    "音楽が2つ同時に鳴る？たぶん1つを **{N:Jouer un son}** ではじめたんだね：音は重なって鳴るよ。**{N:Jouer la musique}** なら、音楽は1つだけ：新しい音楽が古い音楽と入れかわるよ。",
    "[ループする BGM](guide:faire-musique) を見てね。"]]]],
  ["h2", "音が聞こえない", "son-ne-s-entend-pas"],
  ["bloc", [["ul", [
    "ゲーム中に、スマホのボタンで音量を上げてね（着信音の音量じゃなくて、メディアの音量だよ）。",
    "ノードの **音量** を見てね（**{N:Jouer un son}**、**{N:Jouer la musique}**）：0 = 音なし、100 = 最大。",
    "**{N:Aucun fichier son choisi.}** や **{N:Son introuvable ou illisible :}** と出ている？音をもう一度えらんでね。ゲームで鳴らせるのは .ogg、.mp3、.wav のファイルだよ。",
    "3D では、オブジェクトの音（インスペクターの **{N:SON AUTOUR DE LUI}** のところ）は近くでしか聞こえないよ：**{N:S'entend jusqu'à (mètres)}** を大きくしてね。",
    "**{N:Mettre le jeu en pause}** の間、音楽は **{N:Reprendre le jeu}** まで待っているよ。Web ゲームなら：下の「Web ゲームの音が出ない」を見てね。"]]]],
  ["h2", "変数の値がおかしい", "variable-valeur-bizarre"],
  ["bloc", [["ul", [
    '値に**ことば**を書いた（**{N:Modifier une variable}** で）？そのことばが変数の名前やオブジェクトの名前、Yop2D が知っていることば（たとえば `jeu`）でもあると、Yop2D はことばのままにしないで**計算**してしまうよ。文字は引用符でかこんでね：`"fini"`。',
    "**{N:Nombre entier}** の変数は四捨五入するよ：2.5 は 3 になるよ。小数をのこすなら **{N:Nombre à virgule}** をえらんでね（**{N:VARIABLES DU JEU}** でその変数をタッチ）。",
    "ことばは数の変数に入らないよ：0 のままで、Yop2D が画面の下で教えてくれるよ。名前やメッセージなら **{N:Texte}** をえらんでね。",
    "ゲームの変数とオブジェクトの変数が同じ名前？オブジェクトをねらうノードは、オブジェクトのほうを変えるよ。[何がちがうの？](guide:differences) の「ゲームの変数？オブジェクトの変数？」を見てね。",
    "ゲーム中に値を見るには：**{N:Noter dans le journal (pour déboguer)}**、それから **{N:Menu}** → **{N:Journal}**。"]]]],
  ["h2", "敵が穴に落ちてしまう", "ennemi-tombe-dans-le-vide"],
  ["bloc", [["ul", [
    "**{N:Patrouille (va-et-vient)}** のふるまいをあげてね（**{N:⚙ Comportement de l'objet}** ボタン）：地面のはしやかべで、自分でふりかえるよ。**{N:Zone à plusieurs points}** の上でも同じだよ。",
    "はしを見つけるのは **{N:Sol / mur}** のオブジェクトの上だよ：このふるまいをもつ足場の上に置いてね。",
    "最初から**地面の上に**置いてね：空中にいると、着地するまで歩かないよ。",
    "ノードで動かす敵（**{N:Avancer en continu}**、**{N:Pousser un objet}**、**{N:Glisser vers}**…）は穴を見ないよ：落ちてしまうよ。ノードはふるまいより先だよ。",
    "作り方：[行ったり来たりする敵](guide:faire-patrouille)。"]]]],
  ["h2", "ほかのスマホだとオブジェクトの場所がちがう", "autre-telephone"],
  ["bloc", [["ul", [
    "画面の形はみんな同じじゃないよ。**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Adapter à l'écran du joueur}** を開いてね。",
    "**{N:Garder la forme}**：ぜんぶその場所のまま。画面が長いと黒いおびが出るよ。**{N:Étirer}**：画面いっぱい。でも絵が少しのびることがあるよ。",
    "**{N:Remplir}**：画面いっぱいで、何ものびないよ。横に背景がつづいて見えるよ。点線の外にも背景を置いておいてね。",
    "**{N:Remplir}** のとき、ボタンやスコアはすみっこにいなくちゃね：タッチして、インスペクターの **{N:Coller au bord de l'écran}** で、そのすみの矢印（↖、↗…）をえらんでね。"]]]],
  ["h2", "3D ゲームが重い（カクカクする）", "jeu-3d-lent"],
  ["bloc", [["ul", [
    "3D エディターの **{N:Charge}** メーターをタッチしてね：シーンで何がいちばん重いか教えてくれるよ。**{N:Tester mon appareil}** でもっと正確になるよ。",
    "**{N:Vue}** → **{N:Réglages de la scène 3D…}**：**{N:NIVEAU DE QUALITÉ}** を **{N:Bas}**、**{N:OMBRES}** を **{N:Aucune}**、**{N:DISTANCE D'AFFICHAGE}** を **{N:Proche}**、**{N:LUMIÈRE}** を **{N:Simple (rapide)}** に。**{N:Limiter à 30 images par seconde}** でゲームがなめらかになるよ。",
    "**動くキャラクター**（いちばん重いよ）とライトを少なくしてね。とても細かい読みこみモデルは、景色の部品なん十こ分も重いことがあるよ。",
    "プレイヤーのために：**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Qualité de l'image 3D}** → **{N:Bouton ⚙ du joueur (scènes 3D)}**、またはオプションメニューで **{N:Changer la qualité 3D}** ノードを使ってね。"]]]],
  ["h2", "「式の中に知らない名前」というメッセージが出る", "nom-inconnu-formule"],
  ["bloc", [["ul", [
    "メッセージのぜんぶ：**{N:Nom inconnu dans une formule (objet ou variable supprimé ou renommé ?) :}** のあとに、問題の名前と式が出るよ。画面の下と **{N:Journal}** に出るよ。",
    "名前は変数やオブジェクトと**まったく同じ**に書いてね。大文字と小文字もだよ（`Score` と `score` はちがうよ）。まだあるか見てね：**{N:VARIABLES DU JEU}**、シーンのオブジェクトのリスト。",
    '式の中の**文字**は**引用符でかこむ**よ：`="Bravo " + prenom`。引用符がないと、Bravo は変数の名前だと思われるよ。',
    "式の中では、オブジェクトの名前に**スペースやアクセント記号を使わない**でね：「My hero」というオブジェクトは `heros` に名前を変えてね。",
    "見つかるのは、開いているシーンと HUD のオブジェクトだけ：ほかのシーンのオブジェクトは見つからないよ。"]]]],
  ["h2", "「ノードが「待つ」なしでぐるぐる回っている」というメッセージが出る", "noeuds-tournent-en-rond"],
  ["bloc", [["ul", [
    "メッセージのぜんぶ：**{N:Des nœuds tournent en rond sans « Attendre » : la chaîne a été arrêtée.}** 線が前のノードにもどっていて、あいだに **{N:Attendre}** がないよ：このつながりは終わらずに動きつづけて、画面が固まってしまう。Yop2D はそれを止めて、ゲームのほかの部分はつづくよ。",
    "ループの中に **{N:Attendre}** を入れてね。もっといいのは **{N:Répéter}** を使うこと（[タイマー](guide:faire-minuteur) を見てね）。ずっと何かしたいなら、**{N:À chaque image}** がもうあるよ。",
    "にたメッセージ：「ノードが一度に多くの処理をしすぎました…」。一度に回る回数が多すぎるよ（**{N:Pour chaque objet (d'un tag)}** を2つ入れ子にしている…）：回数をへらすか、**{N:Attendre}** を入れてね。",
    "**{N:Trop d'événements qui s'appellent les uns les autres (boucle arrêtée).}**：2つの **{N:Quand un événement est appelé}** が **{N:Appeler un événement}** でおたがいを呼んでいるよ。"]]]],
  ["h2", "読みこんだ 3D モデルが真っ白、または見えない", "modele-3d-blanc"],
  ["bloc", [["ul", [
    "いちばん安心なのは **.glb** ファイル。モデル**と**その絵（テクスチャ）がいっしょに入っているよ。**{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Importer un modèle 3D}**。",
    "**.obj** や **.gltf** は、となりに置いてあるファイル（.mtl、絵）が必要だよ：モデルと絵がいっしょに入った **.zip** を読みこんでね。",
    "**{N:Fichier 3D illisible}** と出たら：ファイルがこわれているか、足りないよ。.glb でもう一度書き出してね（Blender、Sketchfab…）。40 MB より大きいモデルは開かないよ。",
    "見えない？とても小さいか、とても大きいのかも（次の質問を見てね）。**{N:Vue}** → **{N:Recentrer sur les objets}** で、シーンが見えるところにもどるよ。"]]]],
  ["h2", "3D モデルが大きすぎる、小さすぎる", "modele-3d-taille"],
  ["bloc", [["ul", [
    "読みこんだモデルは、作った人がきめた大きさのままだよ。タッチして、下のバーの **{N:Taille}**、またはインスペクターの **{N:Taille}** の数を変えてね。",
    "ゲーム中なら：**{N:Taille (3D)}** ノード。",
    "モデルが**とても細かい**（三角形がたくさん）と、Yop2D が教えてくれるよ：ゲームが重くなるよ。もっとかんたんな版（「ローポリ」）にしてね。"]]]],
  ["h2", "3D キャラクターが後ろむき（または横むき）に歩く", "perso-3d-de-dos"],
  ["bloc", [["ul", [
    "モデルがちがう方向をむいて作られているんだ。タッチして：インスペクターの **{N:Devant du modèle}** のところで、**{N:Derrière}**、**{N:Gauche}**、**{N:Droite}** をためして、まっすぐ前に歩くまでやってみてね。",
    "この設定は、読みこんだ 3D モデルにあるよ。"]]]],
  ["h2", "物理オブジェクトがかべをすりぬける", "physique-traverse-le-mur"],
  ["bloc", [["ul", [
    "かべは止めるものじゃないとだめだよ：**{N:Sol / mur}** のふるまい、**{N:Zone à plusieurs points}**、かたいタイル、または **{N:Fixe (sol, mur, support)}** タイプの **{N:Physique réaliste}** オブジェクト。ただの景色は何も止めないよ。",
    "とても速いオブジェクト（たま、ほうだん）：**{N:⚙ Comportement de l'objet}** で **{N:Objet très rapide (ne traverse jamais un mur fin)}** にチェックしてね。",
    "**{N:Fantôme (on passe à travers, mais il sent les contacts)}** はチェックをはずしてね。",
    "**{N:Déplacer un objet}** と **{N:Glisser vers}** は、オブジェクトをかべの中でも好きな場所に置いてしまうよ。かべを守って前に進めるなら：**{N:Pousser (force physique)}**。"]]]],
  ["h2", "コピーをねらえない", "copies-meme-nom"],
  ["bloc", [["ul", [
    "コピーの名前は、もとのモデルの名前のあとに「_clone_」と番号がつくよ：コピーごとにちがう名前だけど、前もってはわからないよ。",
    "コピーを名前でねらわないでね。**タグ**でねらってね（コピーはもとのタグをもっているよ）：**{N:Tags (tous les objets de ce tag)}**。",
    "**{N:Créer un objet}**、**{N:Faire apparaître une copie sur un objet}** のすぐあとのノードは、**{N:L'objet impliqué (l'objet touché)}** をねらえるよ：それが今あらわれたコピーだよ。",
    "コピーを1つずつ順番に動かすなら：**{N:Pour chaque objet (d'un tag)}**。"]]]],
  ["h2", "ゲーム（APK）がインストールできない", "apk-ne-s-installe-pas"],
  ["bloc", [["ul", [
    "Android は、ファイルを開くアプリ（ファイル、Chrome…）からの**インストールを許可**するように聞いてくるよ：許可してね。Google Play から来ていないゲームでは、ふつうのことだよ。Play Protect も注意を出すかも：それでもインストールをえらんでね。",
    "更新がことわられる？ すでに入っているゲームは別のキーで署名されているよ（別のタブレット、または Yop2D Next を入れ直す前）。保存したキーを戻して（**{N:Menu}** → **{N:Créer le jeu}** → **{N:Ma clé de signature}** → **{N:Reprendre ma clé}**）、ゲームを作り直そう。キーを保存していないなら、先に古いゲームを削除してね（セーブデータは消えるよ）。",
    "アップデートでは、**{N:Numéro de version du jeu}** を入っているゲームより小さくしちゃだめだよ：新しい版のたびに上げてね（1.1、1.2…）。",
    "作り方：[APK を作る](guide:faire-apk)。"]]]],
  ["h2", "Web ゲームの音が出ない", "jeu-web-sans-son"],
  ["bloc", [["ul", [
    "ブラウザは、**プレイヤーが画面をタッチするまで**音を鳴らさないよ。**{N:Au démarrage}** ですぐはじめた音楽は、鳴らないままかも。",
    "「スタート」ボタンのあるタイトル画面からはじめてね：そのタッチのあとにはじめた音楽は、すぐに聞こえるよ。[タイトル画面](guide:faire-ecran-titre) を見てね。",
    "**Chrome** でゲームを開いて、スマホの音量と、タブがミュートになっていないかを見てね。"]]]],
  ["h2", "シーンの中のオブジェクトが見つからない", "objet-introuvable"],
  ["bloc", [["ul", [
    "**{N:RESSOURCES}** パネルの、シーンのオブジェクトのリストで、その名前をタッチしてね。オブジェクトがえらばれて、インスペクターに設定が出るよ：**X** と **Y** を変えて、ゲーム画面の中にもどしてね。",
    "オブジェクトがたくさん？**{N:Filtrer les objets}** に名前の一部を書いてね（オブジェクトが 6 こ以上あると、この入力欄が出るよ）。",
    "**{N:Vue}** → **{N:Recentrer sur l'écran du jeu}**（3D では **{N:Recentrer sur les objets}**）で見えるところにもどるよ。",
    "名前の右に線のひかれた目 = **{N:Visible en jeu}** のチェックがはずれている：エディターではうすく見えて、ゲーム中はかくれているよ。",
    "リストにない？べつのシーン（**{N:SCÈNES}**）か、HUD のシーンにあるのかも。"]]]],
 ]
}
