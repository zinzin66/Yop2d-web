# questions-variables.py の日本語訳（形は T["en"] と同じ。{N:...} の中はフランス語のまま）。
T = {
 "titre_page": "変数、テキスト、データについての質問 | Yop2D Next",
 "description": "ランダムな数、持ち物、お店、最高記録、はじめから、プレイヤーの名前、フォント、きれいなタイトル、会話：Yop2D Next の質問にみじかく答えるよ。",
 "h1": "変数、テキスト、データについての質問",
 "carte": ["変数、テキスト、データ", "ランダム、持ち物、お店、最高記録、フォント…"],
 "blocs": [
  ["p", "変数（スコア、ライフ、お金…）、テキスト、セーブについて、よくある質問だよ。**太字**の名前は、画面に出ている名前だよ。"],
  ["tip", "わからない言葉がある？[Yop2D の用語集](guide:glossaire) を見てね。まずは：[変数を作って使う](guide:faire-variable)。"],

  ["h2", "変数が決めた数をこえないようにするには？", "variable-limite"],
  ["bloc", [["ul", [
   "**{N:Garder une variable entre deux valeurs}** ノード（**{N:Variables & Inventaire}** のグループ）：**{N:Variable}** を選んで、**最小値**と**最大値**を書こう。例：ライフは 0 から 100 の間のまま。",
   "このノードは**動いたそのとき**に効くよ：この変数を変える **{N:Ajouter à une variable}** のすぐあとに、毎回つなごう。",
   "0 にもどるカウンター（カギの数字）なら、**{N:Ajouter à une variable}** に **これをこえたら0にもどす** という設定もあるよ。"]]]],

  ["h2", "ランダムな数を出すには？", "nombre-hasard"],
  ["bloc", [["ul", [
   "**{N:Nombre aléatoire}** ノード：選んだ **{N:Variable}** にランダムな数を入れるよ。**（最小, 最大）の間** の設定には `random(1, 6)`（サイコロ）が入っているよ：2 つの数を変えよう。たとえば `random(1, 100)`。最初の数もさいごの数も出るよ。",
   "どんな式でも：`=random(1, 6)`（たとえば **{N:Modifier une variable}** の中や、ランダムな X の位置に）。",
   "**{N:Nombre au hasard}** はべつのものだよ：何もしまわない緑のノード（**{N:Valeurs (fils verts)}** のグループ）。🔗 ボタンでほかのノードの設定につなぐと、毎回新しい数を出すよ。"]]]],

  ["h2", "持ち物（インベントリ）を作るには？", "inventaire"],
  ["bloc", [["ol", [
   "ゲームの変数を作ろう（**{N:VARIABLES DU JEU}** → **{N:Nouvelle variable}**）。たとえば **sac** で、種類は **{N:Liste d'inventaire}**。",
   "主人公がものにさわったら：**{N:Quand un objet touche un tag}** → **{N:Ajouter à l'inventaire}**（オブジェクトは **{N:L'objet impliqué (l'objet touché)}**、変数は **sac**）。そのオブジェクトの名前が、1 回だけバッグに入るよ。",
   "たしかめるには：**{N:Si dans l'inventaire}**（出口は **真** / **偽**）。出すには：**{N:Retirer de l'inventaire}**。",
   "画面に出すには：**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Grille d'inventaire}**、それから **{N:Réglages et style…}** → **{N:Ou les choix d'une variable liste (inventaire), lue pendant le jeu}**：**sac** を選ぼう。マスにはそれぞれ、オブジェクトと同じ名前のプロジェクトの画像が出るよ。なければ、名前が出るよ。"]]]],
  ["tip", "このノードは、選んだオブジェクトの**名前**を読むよ：そのオブジェクトはシーンに残っていないとだめだよ。拾ったら、消すかわりにかくそう（**{N:Visibilité}**：いいえ）。くわしい例：[ドアとカギ](guide:faire-cle-porte)。"],

  ["h2", "2 つのオブジェクトを合わせるには（ぼう + 布 = たいまつ）？", "combiner-objets"],
  ["bloc", [["ul", [
   "**{N:Combiner deux objets}** ノード：**オブジェクト A**、**オブジェクト B**、**結果オブジェクトの名前**（たとえば **torche**）。A と B が消えて、A があった場所にたいまつのコピーが出るよ。",
   "結果のオブジェクトはシーンにないとだめだよ。ないと何も変わらないよ：たいまつをおいて、インスペクターで **{N:Visible en jeu}** のチェックを外そう。コピーのほうは見えるよ。",
   "**バッグの中の** 2 つのものなら：**{N:Retirer de l'inventaire}** を 2 回（ぼう、布）、それからかくしたたいまつで **{N:Ajouter à l'inventaire}**。"]]]],

  ["h2", "変数が変わったときにゲームが反応するには？", "quand-variable-change"],
  ["bloc", [["ul", [
   "**{N:Quand une variable change}** イベント：変数を選ぼう。どこで変わっても、変わるたびに動くよ。例：**vie** が変わったら → **{N:Modifier un texte}** `=vie`、それからライフが 0 かたしかめる。",
   "ゲームが始まったときには動かないよ。値が変わったときだけだよ。",
   "**{N:VARIABLES DU JEU}** で使えるよ。オブジェクトの変数では使えないよ。"]]]],

  ["h2", "お店（コインで買う）を作るには？", "boutique"],
  ["bloc", [["ol", [
   "ゲームの変数 **pieces**（**{N:Nombre entier}**）と、**買う** ボタン（**{N:Ajouter}** → **{N:Interactifs}** → **{N:Bouton avec texte}**）。",
   "**{N:Au clic sur un objet}**（ボタン）→ **{N:Si une variable…}**：**pieces**、**いじょう**、あたい **10**（ねだん）。",
   "出口 **真** → **{N:Ajouter à une variable}**：**pieces**、**-10** → **{N:Ajouter à l'inventaire}**（シーンにかくした剣）→ **{N:Modifier un texte}** `=pieces`。",
   "出口 **偽** → **{N:Petit message en bas de l'écran}** で、コインがたりないと知らせよう。"]]]],
  ["tip", "売るものがたくさん？ねだんを表に入れよう：[商品のリストを作る](guide:faire-tableau-produits) を見てね。"],

  ["h2", "式の中でデータの表を使うには？", "tableau-formule"],
  ["bloc", [["ul", [
   "`=tableau(\"Monstres\", \"Orc\", \"Vie\")` と書こう：表の名前、行、列の順で、それぞれ \" \" でかこむよ。大文字やアクセントはどちらでもいいよ。そのマスがなければ、答えは 0 だよ。",
   "式が使えるどの設定でも使えるよ（**{N:Modifier une variable}**、**{N:Modifier un texte}**、**{N:Condition}**…）。行は変数から取ってもいいよ（\" \" なしで）：`=tableau(\"Monstres\", ligne_tableau, \"Vie\")`。",
   "オブジェクトに列をぜんぶいっぺんにあたえるには：**{N:Donner les valeurs d'une ligne (tableau)}**。やり方：[商品のリストを作る](guide:faire-tableau-produits)。",
   "そのあと、列はどれもオブジェクトの変数になるよ：変えるときは、**{N:Ajouter à une variable}** や **{N:Modifier une variable}** の **{N:Variables des objets (colonnes des tableaux…)}** のグループにあるよ。同じ名前のゲームの変数を作らなくていいよ。"]]]],

  ["h2", "ゲームの会話を書くには？", "ecrire-dialogues"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** → **{N:Outils}** → **{N:Textes et dialogues}**、それから **{N:Ouvrir}**。",
   "**{N:Nouvelle phrase}**、それから **{N:Nom de la phrase (pour les nœuds)}** をつけよう：**intro.bonjour** にすると、文が **intro** グループに入るよ。",
   "それぞれの言語で文を書こう（**{N:Langues}** ボタンで、どの言語を出すか選べるよ）。**{N:Aperçu dans le jeu}** で会話ボックスが見られるよ。",
   "**{N:Blueprint}** で：**{N:Afficher un dialogue}** は文をテキストのオブジェクトに書くよ。**{N:Dire une phrase}** では、**{N:Prendre dans les textes du jeu}** をタッチしよう。"]]]],
  ["tip", "[いくつもの言語の文章](guide:faire-langues) と [キャラクターをしゃべらせる](guide:faire-parler) も見てね。"],

  ["h2", "プレイヤーに名前を聞くには？", "demander-prenom"],
  ["bloc", [["ul", [
   "いちばんかんたんなのは：**{N:Demander un texte au joueur (prénom…)}** ノード（変数は **prenom**、種類は **{N:Texte}**）。キーボードつきのウィンドウが開くよ。プレイヤーが OK をタッチすると、次のノードが動くよ。",
   "**{N:Dire une phrase}** では、文の中に `{prenom}` と書くと、名前が出るよ。テキストなら：**{N:Modifier un texte}** `=prenom`。",
   "シーンの中の入力欄でもいいよ：**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Champ de texte}**。**{N:Réglages et style…}** で **{N:Variable qui reçoit le texte}** を選んで、**{N:Quand le joueur a fini d'écrire}** イベントを使おう。"]]]],

  ["h2", "テキストのフォントを変えるには？", "changer-police"],
  ["bloc", [["ul", [
   "テキストをタッチして、インスペクターの **{N:Police}** の行：ライブラリからフォントを選ぼう（名前はそれぞれ、そのフォントで書いてあるよ）。**{N:Police normale}** で最初のフォントにもどるよ。",
   "ボタンや UI 部品なら：**{N:Réglages et style…}** → **{N:Police}**。",
   "自分のフォント（.ttf か .otf）：左のパネルの **{N:FICHIERS}** の部分 → **{N:Importer (tout)}**。そうすると、フォントのリストに出るよ。",
   "ゲームの間に：**{N:Changer la police du texte}** ノード。"]]]],

  ["h2", "きれいなタイトルを作るには？", "joli-titre"],
  ["bloc", [["ul", [
   "**{N:Ajouter}** → **{N:Textes}** → **{N:Titre stylisé}**。インスペクターの **{N:Style}** の行で、できあいのスタイル（フォントつき）を選ぶか、**{N:Créer un nouveau style…}**。",
   "となりの小さなえんぴつ（**{N:Modifier ce style…}**）で、ふちどり、かげ、ネオン、もりあがり、グラデーション、カーブ…を決められるよ。",
   "プロジェクトのスタイルぜんぶ：**{N:Ajouter}** → **{N:Outils}** → **{N:Styles de titres}**。"]]]],

  ["h2", "画面の下に小さなメッセージを出すには？", "petit-message"],
  ["bloc", [["ul", [
   "**{N:Petit message en bas de l'écran}** ノード：**メッセージ**を書こう。2 秒くらい出て、ひとりでに消えるよ。",
   "計算するなら **=** から始めよう：`=\"Score \" + score`。",
   "プレイヤーが OK をタッチするまで待つメッセージなら：**{N:Afficher une fenêtre d'alerte}**。ずっと出ているテキストなら：テキストのオブジェクトと **{N:Modifier un texte}**。"]]]],

  ["h2", "1 文字ずつ書かれていくテキストを作るには？", "lettre-par-lettre"],
  ["bloc", [["ul", [
   "**{N:Dire une phrase}** ノード：文が会話ボックスに 1 文字ずつ書かれるよ。書いている間に画面をタッチすると文がぜんぶ出て、もう一度タッチすると先に進むよ。",
   "文字の速さは **{N:Ajouter}** → **{N:Outils}** → **{N:Style des dialogues}** で決めるよ。",
   "**{N:Afficher un dialogue}** と **{N:Modifier un texte}** は、文をぜんぶいっぺんに出すよ。[キャラクターをしゃべらせる](guide:faire-parler) を見てね。"]]]],

  ["h2", "最高記録（ハイスコア）を作るには？", "meilleur-score"],
  ["bloc", [["ol", [
   "ゲームの変数を 2 つ：**score** と **record**（**{N:Nombre entier}**、最初は 0）。",
   "**{N:Au démarrage}** → **{N:Charger les variables depuis un fichier}**：セーブ名 **record**、変数 **record**。",
   "ゲームのおわりに → **{N:Si une variable…}**：**score**、**より大きい**、あたい `=record`。",
   "出口 **真** → **{N:Modifier une variable}**：**record**、あたい `=score` → **{N:Sauvegarder les variables dans un fichier}**：セーブ名 **record**、変数 **record**。",
   "画面に出すには：**{N:Modifier un texte}** `=record`。"]]]],
  ["tip", "`=score` の **=** を忘れないでね：ないと、変数に「score」という言葉が入っちゃうよ。くわしくは：[スコアを残す（セーブ）](guide:faire-sauvegarde)。"],

  ["h2", "セーブを消すには（はじめから）？", "effacer-sauvegarde"],
  ["bloc", [["ul", [
   "**はじめから** ボタン → **{N:Supprimer une sauvegarde}**：**{N:Sauvegarder les variables dans un fichier}** と同じ **セーブ名** を書こう（* にすると、ゲームのセーブがぜんぶ消えるよ。最高記録もね）。",
   "ファイルは消えるけど、いまのゲームの間は、変数は値をおぼえたままだよ：**{N:Modifier une variable}** で元にもどそう（スコアは 0、ライフは 3…）。",
   "**つづきから** ボタン：**{N:Au démarrage}** → **{N:Si une sauvegarde existe}** → 出口 **偽** → **{N:Visibilité}**：いいえ（つづきがない間は、ボタンはかくれたままだよ）。",
   "「状態をセーブ」と「ファイルに」のどっち？[何がちがうの？](guide:differences) を見てね。"]]]],

  ["tip", "質問が見つからない？[どこにあるの？](guide:ou-trouver) と [ゲームが動かない](guide:depannage) を見てね。"]
 ]
}
