# textes8.py の日本語訳（形は T8["en"] と同じ。{N:...} はそのまま）。
T8 = {
 "ou-trouver": {
  "titre_page": "どこにあるの？Yop2D Next のボタンとメニュー | Yop2D Next",
  "description": "プレイボタン、Blueprint、言語、ツール、ゲームの設定、セーブのノードはどこ？Yop2D Next のボタンとメニューを 1 つずつ紹介。",
  "h1": "どこにあるの？Yop2D のボタン",
  "carte": ["どこにあるの？", "プレイボタン、言語、ツール、設定…"],
  "blocs": [
   ["p", "ボタンやメニューをさがしてる？Yop2D Next のどこに何があるかをまとめたよ。**太字**の名前は、画面に出ている名前だよ。"],
   ["tip", "わからない言葉がある？[Yop2D の用語集](guide:glossaire) を見てね。"],
   ["h2", "ゲームを遊ぶボタンはどこ？"],
   ["bloc", [["ul", [
    "シーンエディターのいちばん上、バーのはしにある **{N:Jouer}**。**{N:Blueprint}** と **{N:Menu}** のとなりだよ。**{N:Blueprint}** にも **{N:Jouer}** ボタンがあるよ。",
    "ゲームを止めるには：画面の右上にある丸い **■** ボタン。",
    "**{N:Jouer}** は、エディターで**開いている**シーンを動かして、ためすためのものだよ。できあがったゲーム（APK、Web ゲーム）は **{N:Scène de départ du jeu}** から始まるよ。"]]]],
   ["h2", "Yop2D の言語はどこで変えるの？"],
   ["bloc", [["ul", [
    "ホーム画面のいちばん上：**地球**の形のボタン 🌐。Yop2D は 12 の言語で使えるよ。",
    "はじめて開いたとき、Yop2D はきみのスマホの言語をすすめてくれるよ。",
    "**きみのゲーム**の、プレイヤー向けの言語は別のことだよ：[いくつもの言語でテキストを書く](guide:faire-langues) を見てね。"]]]],
   ["h2", "Blueprint（ノード）はどこ？"],
   ["bloc", [["ul", [
    "シーンエディターのいちばん上の **{N:Blueprint}** ボタン。シーンごとに自分の Blueprint があるよ。",
    "Blueprint では、**左上の矢印**でノードのリストが開くよ。リストのノードをタッチすると、まん中に置かれるよ。",
    "シーンにもどるには：**{N:Scène}** ボタン。"]]]],
   ["h2", "シーンにオブジェクトを足すには？"],
   ["bloc", [["ul", [
    "エディターのいちばん上の **{N:Ajouter}** ボタン（**+** のアイコン）。",
    "グループを選ぼう：**{N:Formes de base}**、**{N:Textes}**、**{N:Interactifs}**、**{N:Interface (HUD)}**、**{N:Éléments d'interface}**、**{N:Effets}**、**{N:Décors}**、**{N:Prefabs}**、**{N:Fichiers}**、**{N:Outils}**。3D のシーンには **{N:Formes 3D}**、**{N:Modèles 3D}**、**{N:Lumières}** もあるよ（地面、水、車、ランプ…）。",
    "さがす欄に言葉を書いてもいいよ（ボタン、ジョイスティック、テキスト…）。オブジェクトをタッチして、**{N:Ajouter}**。",
    "さいきん足したオブジェクトは **{N:Récents}** にあるよ。☆ をタッチすると、オブジェクトが **{N:Favoris}** に入るよ。"]]]],
   ["h2", "ツール（音楽、効果音、表、アニメーション…）はどこ？"],
   ["bloc", [["ul", [
    "**{N:Ajouter}** ボタン → **{N:Outils}** グループ：**{N:Animations}**、**{N:Créer une musique}**、**{N:Créer un bruitage}**、**{N:Tableaux de données}**、**{N:Retoucher une image}**、**{N:Découper une planche}**、**{N:Créer un mouvement}**、**{N:Créer un parcours}**、**{N:Créer un corps}**、**{N:Textes et dialogues}**、**{N:Journal}**…",
    "自分の画像や音を入れるには：**{N:Fichiers}** グループ（**{N:Importer des images}**、**{N:Sons et musiques}**、**{N:Bibliothèque Yop2D Next}**）。"]]]],
   ["h2", "ゲームの設定、「ゲームを作る」「シェア」はどこ？"],
   ["bloc", [["ul", [
    "エディターのいちばん上の **{N:Menu}** ボタン：**{N:Réglages du jeu}**（たて向きか横向きか、アイコン、画像の質…）、**{N:Vérifier mon jeu}**、**{N:Journal}**、**{N:Demander à une IA}**、**{N:Créer le jeu}**（APK、Google Play、Web ゲーム）、**{N:Partager le projet (.zip)}**、**{N:Mes projets}**。"]]]],
   ["h2", "キャラクターの速さとジャンプはどこで決めるの？"],
   ["bloc", [["ul", [
    "**2D では**：キャラクターをタッチして、インスペクターの **{N:⚙ Comportement de l'objet}** ボタン：**{N:Vitesse}** と **{N:Hauteur de saut}** の行。",
    "**3D では**：キャラクターをタッチ。インスペクターの **{N:Comportement}** のところ：**{N:Vitesse (mètres par seconde)}** と **{N:Hauteur de saut}**。",
    "ゲームの間に変えるなら：**{N:Changer le comportement}** ノード。[ジャンプの高さを変える](guide:faire-hauteur-saut) も見てね。"]]]],
   ["h2", "ゲームをセーブするノードはどこ？"],
   ["bloc", [["ul", [
    "**{N:Blueprint}** のノードのリストの、**{N:Variables & Inventaire}** グループ：**{N:Sauvegarder les variables dans un fichier}**、**{N:Charger les variables depuis un fichier}**、**{N:Si une sauvegarde existe}**、**{N:Supprimer une sauvegarde}**。",
    "または **{N:Rechercher un nœud…}** に「セーブ」と書こう。",
    "やり方：[ゲームを閉じてもスコアを残す](guide:faire-sauvegarde)。"]]]],
   ["h2", "ゲームの変数はどこ？"],
   ["bloc", [["ul", [
    "エディターの **{N:RESSOURCES}** パネルの、**{N:VARIABLES DU JEU}** のところ。**{N:Nouvelle variable}** で 1 つ作れるよ。",
    "ノードの設定から作ることもできるよ（**{N:Ajouter à une variable}**、**{N:Modifier une variable}**…）：**{N:Nouvelle variable…}**。",
    "やり方：[変数を作って使う](guide:faire-variable)。"]]]],
   ["h2", "自分のプロジェクトはどこ？"],
   ["bloc", [["ul", [
    "ホーム → **{N:Mes projets}**。エディターからなら：**{N:Menu}** → **{N:Mes projets}**。",
    "プロジェクトは、何かを変えるたびに**自動で**保存されるよ。**{N:Enregistrer}** ボタンで、好きなときに保存することもできるよ。"]]]],
   ["h2", "できあいの画像、音、音楽はどこ？"],
   ["bloc", [["ul", [
    "ホーム → **{N:Bibliothèque}**、またはエディターで：**{N:Ajouter}** → **{N:Fichiers}** → **{N:Bibliothèque Yop2D Next}**。きみのゲームで自由に使えるよ。"]]]],
   ["h2", "ノードの説明はどこ？"],
   ["bloc", [["ul", [
    "**{N:Blueprint}** で：**{N:Aide}** ボタン → **{N:Tous les nœuds expliqués}**。",
    "ノードのリストの **{N:Rechercher un nœud…}** は、説明の中もさがしてくれるよ：やりたいことを書こう（ジャンプ、音、ライフ…）。"]]]],
   ["h2", "サンプル、ガイド、テンプレートはどこ？"],
   ["bloc", [["ul", [
    "ホーム → **{N:Exemples de jeux}**：{N:Des jeux complets à ouvrir et à modifier}。",
    "ホーム → **{N:Apprendre}**：{N:Guides pas à pas, aide des nœuds, vidéos}。",
    "ホーム → **{N:Comment faire ?}**：{N:Sauter, tirer, ramasser, un menu pause : un petit projet par idée}。"]]]],
   ["tip", "見つからない？[「どうやるの？」レシピ](comment-faire.html) と [ゲームが動かない](guide:depannage) も見てね。"]]},

 "differences": {
  "titre_page": "何がちがうの？にているノード | Yop2D Next",
  "description": "シーンを変える？次のシーン？衝突 A/B？タグにふれたら？オブジェクトをクリック？オブジェクトを長押し？Yop2D Next のにているノードを、かんたんにくらべるよ。",
  "h1": "何がちがうの？",
  "carte": ["何がちがうの？", "にているノードをくらべよう。"],
  "blocs": [
   ["p", "にているノードがあるよね。それぞれ何に使うのかを説明するよ。1 回で正しいノードを選べるようにね。"],
   ["h2", "シーンを変える、名前でシーンへ行く、次のシーン：どれ？"],
   ["bloc", [["ul", [
    "**{N:Changer de scène}**：リストからシーンを選ぶよ。いちばんかんたん。「スタート」や「メニュー」のボタンに使おう。",
    "**{N:Aller à la scène (par son nom)}**：シーンの名前を**書く**よ。その名前になる式でもいいよ（たとえば変数にしまっておいた名前）。",
    "**{N:Scène suivante}** と **{N:Scène précédente}**：シーンのリストで、すぐ後（またはすぐ前）のシーン。ステージをつなげるのにべんり：シーンを順番にならべておこう。",
    "**{N:Changer de scène avec transition}**：**{N:Changer de scène}** と同じだけど、効果つき（丸、星、カーテン…）。",
    "これらのノードでつながりは終わるよ：そのあとに起きることは、新しいシーンの **{N:Au démarrage}** で決めよう。"]]]],
   ["h2", "衝突 A/B、タグにふれたら、ゾーンから出たら：どれ？"],
   ["bloc", [["ul", [
    "**{N:Quand un objet en touche un autre}**：決まった 2 つのオブジェクト。A が B にふれはじめたとき、1 回だけ動くよ。「ゾーンに入る」ときのイベントもこれだよ。",
    "**{N:Quand un objet touche un tag}**：1 つのオブジェクトと、オブジェクトの**グループ全体**（コインぜんぶ、敵ぜんぶ）。ふれたオブジェクトは **{N:L'objet impliqué (l'objet touché)}** になるよ：次のノードは、それだけに何かできるよ（たとえば消す）。設定で、ふれる向きを 1 つにしぼれるよ（上、下、左、右）。",
    "**{N:Sortie de zone}**：その反対：A が B に**ふれなくなった**ときに動くよ。",
    "いちばんよく使うのは **{N:Quand un objet touche un tag}**：コイン、敵、トゲに使おう。"]]]],
   ["h2", "オブジェクトをクリック、クリックの終わり、長押し、指でおす：どれ？"],
   ["bloc", [["ul", [
    "**{N:Au clic sur un objet}**：指がオブジェクトにふれたらすぐ。ボタンに使おう。",
    "**{N:Fin de clic sur un objet}**：オブジェクトの上で指を**はなした**とき。",
    "**{N:Doigt maintenu sur un objet}**：指がオブジェクトにのっている**間ずっと**、毎フレームくり返すよ。おしたままにするボタン（スピードアップ、走る）に使おう。",
    "**{N:Doigt appuyé}** と **{N:Fin de clic}**：同じだけど、画面の**どこでも**いいよ。",
    "指の下で**いちばん前**にあるオブジェクトだけがタッチを受けるよ：[ゲームが動かない](guide:depannage) を見てね。"]]]],
   ["h2", "小さなメッセージ、お知らせウィンドウ、会話を表示、セリフを言う：どれ？"],
   ["bloc", [["ul", [
    "**{N:Petit message en bas de l'écran}**：画面の下に数秒だけ出るよ（「ライフ +1」）。タッチするものはないよ。",
    "**{N:Afficher une fenêtre d'alerte}**：タイトル、メッセージ、ボタンのあるウィンドウ。ゲームを止めることもできるよ。プレイヤーがボタンをタッチすると、続きが動くよ。",
    "**{N:Afficher un dialogue}**：ゲームのテキストから 1 文を、プレイヤーの言語でテキストオブジェクトに書くよ。",
    "**{N:Dire une phrase}**：お話用。キャラクターが会話のボックスで、1 文字ずつ、気持ちといっしょに話すよ。プレイヤーが画面をタッチすると続くよ。"]]]],
   ["tip", "ノードを 1 つずつくわしく知るには：**{N:Blueprint}** の **{N:Aide}** ボタン → **{N:Tous les nœuds expliqués}**。"]]},

 "faire-plusieurs-objets": {
  "titre_page": "いくつものオブジェクトをいっぺんに動かすには？ | Yop2D Next",
  "description": "Yop2D Next で：いくつものオブジェクトを選んで（指でわくをかく）、いっしょに動かしたり、コピーしたり、複製したり、まとめて設定したりするよ。2D でも 3D でも。",
  "h1": "いくつものオブジェクトをいっぺんに動かすには？",
  "carte": ["いくつものオブジェクトをいっぺんに動かす", "オブジェクトのまとまりを選ぶ、動かす、コピーする。"],
  "etapes": [["選ぶ", "エディターのいちばん上の {N:Choisir} をタッチ。"], ["オブジェクト", "指でわくをかくか、オブジェクトを 1 つずつタッチ。"], ["いっしょに", "1 つをドラッグ：まとまり全体がついてくるよ。それから {N:Terminé}。"]],
  "blocs": [
   ["p", "20 個のブロックでできたかべ、森、3D の景色：1 つずつ動かすかわりに、**ぜんぶ選んで**、1 回で動かそう。"],
   ["besoin", ["オブジェクトがいくつもある 2D か 3D のシーン。"]],
   ["h2", "オブジェクトを選ぶ"],
   ["bloc", [["ol", [
    "エディターのいちばん上の **{N:Choisir}** をタッチ（**{N:Vue}** のとなり）。",
    "指で**わく**をかこう：中にあるオブジェクトがぜんぶ選ばれるよ。",
    "オブジェクトをタッチすると選んだものに**足す**よ。もう一度タッチすると**外す**よ。",
    "下のバーの **{N:Tout}** で、シーンのオブジェクトがぜんぶ選ばれるよ。"]]]],
   ["h2", "動かす、変える"],
   ["bloc", [["ul", [
    "選んだオブジェクトの **1 つ**をドラッグ：**まとまり全体**が動くよ。",
    "下のバー：**{N:Copier}**、**{N:Coller}**、**{N:Dupliquer}**、**{N:Supprimer}**。3D では **{N:Glisser}**、**{N:Hauteur}**、**{N:Tourner}**、**{N:Taille}**、**{N:Au sol}** もあるよ。",
    "インスペクターの **{N:Ensemble}** のところで、ぜんぶのオブジェクトをいっぺんに設定できるよ：ずらす、回す、大きさを変える、同じタグや同じ色にする、かくす、ロックする。",
    "終わったら：**{N:Terminé}**。"]]]],
   ["h2", "ノード"],
   ["p", "ノードはいらないよ：ぜんぶエディターでできるよ。"],
   ["tip", "ゲームの間にこれらのオブジェクトぜんぶに何かしたいなら、**同じタグ**をつけて（**{N:Tag (famille d'objets)}** の行）、ノードでそのタグを選ぼう：[「何に？」は何のため？](guide:faire-sur-quoi) を見てね。"]]},

 "faire-variable": {
  "titre_page": "変数を作って使うには？ | Yop2D Next",
  "description": "Yop2D Next で、コードなし：変数（スコア、ライフ、お金、名前）を作って、ノードで変えて、画面に出して、たしかめよう。",
  "h1": "変数を作って使うには？",
  "carte": ["変数を作って使う", "スコア、ライフ、お金：作る、変える、出す。"],
  "etapes": [["作る", "{N:VARIABLES DU JEU} → {N:Nouvelle variable}。"], ["変える", "{N:Ajouter à une variable} か {N:Modifier une variable}。"], ["出す", "{N:Modifier un texte} に =score。"], ["たしかめる", "{N:Si une variable…}。"]],
  "blocs": [
   ["p", "**変数**は名前のついた箱で、ゲームの間、数や文字をしまっておくよ：スコア、ライフ、お金、プレイヤーの名前。"],
   ["besoin", ["Yop2D Next で開いたプロジェクト。"]],
   ["h2", "ステップ 1：変数を作る"],
   ["bloc", [["ol", [
    "**{N:RESSOURCES}** パネルの **{N:VARIABLES DU JEU}** のところで、**{N:Nouvelle variable}** をタッチ。",
    "**{N:Nom (sans espace)}**：たとえば **score**。名前は文字から始めて、スペースや記号は入れないでね。",
    "**{N:Type}**：**{N:Nombre entier}**（スコア、ライフ）、**{N:Nombre à virgule}**（速さ、時間）、**{N:Texte}**（名前）、**{N:Oui / Non}**（ドアが開いているか、しまっているか）、**{N:Liste d'inventaire}**（拾ったもの）。",
    "**{N:Valeur de départ}**：たとえばスコアは **0**、ライフは **3**。それから **{N:Valider}**。"]]]],
   ["tip", "ノードを設定するときに変数を作ることもできるよ：変数のリストのいちばん下の **{N:Nouvelle variable…}**。"],
   ["h2", "ステップ 2：変える"],
   ["bloc", [["ul", [
    "**{N:Ajouter à une variable}**：数を足すよ（スコアに 1）、または引くよ（ライフに −1）。",
    "**{N:Modifier une variable}**：決まった値にするよ（ステージの始めにライフ = 3）。"]]]],
   ["h2", "ステップ 3：画面に出す"],
   ["p", "テキストのオブジェクトを置いて、**{N:Modifier un texte}** に `=score` と書こう。**=** はかならずつけてね：ないと、テキストに「score」という言葉がそのまま出るよ。"],
   ["h2", "ステップ 4：たしかめる"],
   ["bloc", [["ul", [
    "**{N:Si une variable…}**：たとえば、**vies**（ライフ）が 0 以下なら → ゲームオーバー。",
    "**{N:Quand une variable change}**：変数が変わったらすぐに動くイベント。"]]]],
   ["h2", "ノード"],
   ["p", "例：主人公がコインを拾うと、スコアが 1 上がって画面に出るよ。"],
   ["chaine", [["ev", "{N:Quand un objet touche un tag}", "主人公 · piece"], ["→"], ["n", "{N:Ajouter à une variable}", "score · 1"], ["→"], ["n", "{N:Modifier un texte}", "スコアのテキスト · =score"]]],
   ["h2", "やってみよう"],
   ["p", "**{N:Jouer}** をタッチして、コインを拾おう：数が上がるよ。"],
   ["tip", "「{N:Recommencer la scène}」は変数を最初の値に**もどさない**よ：そのすぐ前に「{N:Modifier une variable}」を足そう（[ゲームが動かない](guide:depannage) を見てね）。"]]},

 "faire-sur-quoi": {
  "titre_page": "ノードの設定の「何に？」は何のため？ | Yop2D Next",
  "description": "Yop2D Next で：ノードが動かすオブジェクトを選ぼう。名前で選ぶオブジェクト、かかわったオブジェクト（ふれたオブジェクト）、イベントのオブジェクト、またはタグのついたオブジェクトぜんぶ。",
  "h1": "ノードの設定の「何に？」は何のため？",
  "carte": ["「何に？」は何のため？", "ねらうものを選ぼう：名前、ふれたオブジェクト、タグ。"],
  "etapes": [["開く", "Blueprint でノードのわくをタッチ。"], ["何に？", "{N:Objet} の行：ねらうオブジェクトを選ぼう。"], ["設定", "ノードがすることを決めよう。"]],
  "blocs": [
   ["p", "**{N:Blueprint}** でノードのわくをタッチすると、2 つに分かれたウィンドウが開くよ：**{N:①  Sur quoi ?}**（ノードが動かすオブジェクト）と **{N:②  Réglages}**（ノードがすること：速さ、時間、テキスト…）。ノードがどのオブジェクトも動かさないときは（たとえば **{N:Attendre}**）、設定だけだよ。"],
   ["h2", "「オブジェクト」の行の選び方"],
   ["bloc", [["ul", [
    "**名前で選ぶオブジェクト**：ノードはそのオブジェクトだけに効くよ。",
    "**{N:L'objet impliqué (l'objet touché)}**：イベントがたったいまふれたオブジェクト、またはプレイヤーがたったいま指でタッチしたオブジェクト。例：主人公が拾うコイン、弾が当たった敵。",
    "**{N:L'objet de l'événement}**：イベントそのもので選んだオブジェクト。**{N:Quand un objet touche un tag}** では、ふれた側のオブジェクトだよ（たいてい主人公）。",
    "**{N:L'objet sélectionné (unité choisie)}**：ターン制のゲームで、プレイヤーが選んだユニット。",
    "**{N:Tags (tous les objets de ce tag)}**：「# ennemi」＝そのタグのついたオブジェクト**ぜんぶ**にノードが効くよ。",
    "**ほかのシーン**のオブジェクト（たとえば HUD）は、下の方にシーンごとにならんでいるよ。"]]]],
   ["p", "**イベント**では、リストに名前とタグしか出ないよ：かかわったオブジェクトは、まだいないからね。"],
   ["h2", "ノード"],
   ["p", "例：1 つのノードで、コイン**ぜんぶ**に使えるよ。かかわったオブジェクトのおかげで、ふれたコインだけが消えるよ。"],
   ["chaine", [["ev", "{N:Quand un objet touche un tag}", "主人公 · piece"], ["→"], ["n", "{N:Détruire un objet}", "{N:L'objet impliqué (l'objet touché)}"], ["→"], ["n", "{N:Ajouter à une variable}", "score · 1"]]],
   ["p", "2 つ目の行 **{N:Objet B}** があるノードもあるよ：たとえばコピーするお手本や、ねらう相手。"],
   ["h2", "やってみよう"],
   ["p", "**piece** タグのコインをいくつか置いて、**{N:Jouer}** をタッチして拾おう：1 枚ずつ順番に消えるよ。"],
   ["tip", "タグはどこでも**まったく同じ**に書こう（大文字、アクセント、スペース）：[ゲームが動かない](guide:depannage) を見てね。"]]},

 "faire-choisir-comportement": {
  "titre_page": "オブジェクトにはどの動き方を選べばいいの？ | Yop2D Next",
  "description": "Yop2D Next で：かざり、地面 / かべ、落ちてはねる、横スクロールのキャラクター、行ったり来たり、上から見たキャラクター…オブジェクトの動き方を 2D と 3D で説明するよ。",
  "h1": "オブジェクトにはどの動き方を選べばいいの？",
  "carte": ["どの動き方を選ぶ？", "かざり、地面、主人公、敵、エレベーター：ぴったりのものを。"],
  "etapes": [["開く", "オブジェクトをタッチして、{N:⚙ Comportement de l'objet}。"], ["選ぶ", "{N:① COMMENT IL BOUGE ? (un seul choix)} で 1 つだけ選ぶ。"], ["設定", "{N:② SES RÉGLAGES} で速さ、ジャンプ、操作を決める。"]],
  "blocs": [
   ["p", "**動き方**は、オブジェクトがひとりでにどう動くかを決めるよ：動かないかべ、歩いてジャンプする主人公、行ったり来たりする敵…。これにノードはいらないよ。"],
   ["besoin", ["オブジェクトが 1 つある 2D のシーン（3D は下で説明するよ）。"]],
   ["h2", "ウィンドウを開く"],
   ["p", "オブジェクトをタッチして、インスペクターの **{N:⚙ Comportement de l'objet}** ボタン。**{N:① COMMENT IL BOUGE ? (un seul choix)}** のところ："],
   ["bloc", [["ul", [
    "**{N:Décor}**：{N:Ne bouge pas, ne gêne personne}。雲、うしろの木。",
    "**{N:Sol / mur}**：{N:Ne bouge pas, on marche dessus, on s'y cogne}。地面、足場、かべ。",
    "**{N:Tombe et rebondit}**：{N:Caisse, ballon, rocher…}",
    "**{N:Personnage de plateforme}**：{N:Marche, saute, grimpe aux échelles (vu de côté)}。横スクロールのゲームの主人公。",
    "**{N:Patrouille (va-et-vient)}**：{N:Marche tout seul d'un côté puis de l'autre : idéal pour un ennemi}",
    "**{N:Personnage vu de dessus}**：{N:Va dans toutes les directions (aussi en vue iso)}。上から見るゲームの主人公。",
    "**{N:Glissé avec le doigt}**：{N:Le joueur le déplace en le touchant}",
    "**{N:Ascenseur (va et vient)}**：{N:Une plateforme qui bouge toute seule et emporte ce qui est posé dessus}",
    "**{N:Physique réaliste}**：{N:Chute, rebonds, poids, empilements : comme dans la vraie vie}"]]]],
   ["h2", "設定と、ほかのチェック"],
   ["bloc", [["ul", [
    "**{N:② SES RÉGLAGES}**：選んだものによって、**{N:Commandes}**（ジョイスティックかボタン）、**{N:Vitesse}**、**{N:Hauteur de saut}**…",
    "**{N:③ IL EST AUSSI… (plusieurs choix)}**：**{N:Une échelle}**。地面なら **{N:Traversable par dessous}** と **{N:Emporte ce qui est posé dessus}** もあるよ。",
    "**{N:④ ZONE DE CONTACT}**：オブジェクトの、ぶつかる部分（主人公が引っかかるときに役立つよ）。"]]]],
   ["h2", "3D では"],
   ["p", "オブジェクトをタッチ。インスペクターの **{N:Comportement}** のところ、**{N:Comment il bouge}** の行：**{N:Décor (solide)}**、**{N:Traversable (pièce à ramasser, zone…)}**、**{N:Personnage à la 3e personne}**、**{N:Ennemi qui patrouille (va-et-vient)}**、**{N:Ennemi qui poursuit le héros}**、**{N:Véhicule (voiture, kart… conduit au joystick)}**、**{N:Objet physique (tombe, roule, rebondit)}**、**{N:Plateforme qui bouge (va-et-vient, ascenseur)}**。"],
   ["h2", "ノード"],
   ["p", "**ゲームの間に**動き方（速さ、ジャンプなど）を変えるなら：**{N:Changer le comportement}** ノード。"],
   ["tip", "{N:Les nœuds sont prioritaires : si un nœud déplace l'objet (Déplacer, Pousser, Glisser vers, Impulsion, Modifier x / y), il fait ce que le nœud dit, même si le comportement ou l'ascenseur dit autre chose.}"]]},

 "_dep": [
  ["オブジェクトをタッチしても反応しない", [
   "指の下で**いちばん前**にあるオブジェクトだけがタッチを受けるよ。テキスト、画像、ゾーン、パネルが上にのっていると、そっちがタッチを取ってしまうよ：きみのオブジェクトを前に出すか（**{N:Mettre devant}**）、もう一方を動かそう。",
   "**HUD** のオブジェクトは、いつもシーンのオブジェクトより先だよ。",
   "かくれたオブジェクト（**{N:Visible en jeu}** のチェックを外した、または **{N:Visibilité}** でかくした）はタッチを受けないよ。",
   "**{N:Au clic sur un objet}** で選んだオブジェクトをたしかめよう：正しい名前か、正しい **# タグ**か。",
   "ジョイスティックにのせた指は、クリックにならないよ。"]],
  ["キャラクターがジャンプしない", [
   "**{N:Personnage de plateforme}** の動き方が必要だよ（**{N:⚙ Comportement de l'objet}** ボタン）。",
   "ジャンプできるのは**地面の上にいるときだけ**：**{N:Sol / mur}** のオブジェクト、かたいタイル…",
   "**{N:Bouton pour sauter}** を選んでいると、そのボタンでしかジャンプしないよ。選んでいなければ、ジョイスティックを**上に**たおすとジャンプするよ。",
   "**{N:Commandes}** が **{N:Aucune}** なら、きみのノードが動かすよ：**{N:Impulsion (saut)}** でジャンプさせよう。",
   "3D では：**{N:Comportement}** のところを **{N:Personnage à la 3e personne}** にして、**{N:Hauteur de saut}** を 0 より大きくしよう。",
   "ジャンプが低すぎる？[ジャンプの高さを変える](guide:faire-hauteur-saut) を見てね。"]],
  ["キャラクターがかべやすみに引っかかる", [
   "ぶつかるゾーンが大きすぎるのかも（かみの毛、剣、絵のまわりのすき間）。",
   "**{N:⚙ Comportement de l'objet}** → **{N:④ ZONE DE CONTACT}** → **{N:Où il se cogne}**：**{N:Sur mesure}**。**{N:Largeur de la zone}** と **{N:Hauteur de la zone}** を小さくして、体にぴったり合わせよう。",
   "**{N:Décalage X de la zone}** と **{N:Décalage Y de la zone}** でゾーンを動かせるよ（たとえば足の方へ）。"]],
  ["3D カメラの設定を変えても何も変わらない", [
   "**{N:CAMÉRA DU HÉROS}** のところ（**{N:Derrière le héros}**、**{N:Par ses yeux}**、**{N:Vue de dessus}**）は、シーンに**主人公**がいるときだけ効くよ。",
   "キャラクターをタッチ。インスペクターの **{N:Comportement}** のところ：**{N:Personnage à la 3e personne}**（または **{N:Véhicule (voiture, kart… conduit au joystick)}**）。",
   "主人公がいないと、ゲームはエディターの見え方のままだよ：見え方を決めてから、**{N:Vue}** → **{N:Utiliser cette vue pour le jeu}**。"]],
  ["ノードが何もしない", [
   "**{N:Journal}** を開こう（**{N:Menu}** → **{N:Journal}**、またはゲーム中の **{N:Journal}** ボタン）：ノードの問題が、時間といっしょに書いてあるよ。",
   "**{N:Blueprint}** の **{N:Vérifier}** ボタンが、よくあるまちがいをさがしてくれるよ。",
   "**{N:①  Sur quoi ?}** を見よう：ねらうオブジェクトはまだある？名前を変えたり消したりしたオブジェクトは、もう見つからないよ。",
   "ノードは、線でイベントにつながっていないとだめだよ（上の「遊んでも何も起きない」を見てね）。"]],
 ],
 "_dep_scene": "エディターの **{N:Jouer}** は、**開いている**シーンを動かして、ためすためのものだよ。できあがったゲーム（APK、Web ゲーム）は ★ のついたシーンから始まるよ。",
}
