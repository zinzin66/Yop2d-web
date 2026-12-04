# questions-export.py の日本語訳（形は T["en"] と同じ。{N:...} の中はフランス語のまま）。
T = {
 "titre_page": "書き出し、共有、ゲームの設定についての質問 | Yop2D Next",
 "description": "Google Play に出す、たて画面のゲーム、黒いおび、解像度、プロジェクトの共有、バージョン番号、ゲームを売る：Yop2D Next を使う人への答え。",
 "h1": "書き出し、共有、ゲームの設定についての質問",
 "carte": ["書き出し、共有、ゲームの設定", "Google Play、たて画面、黒いおび、バージョン…"],
 "blocs": [
  ["p", "ゲームができた？設定のしかた、共有のしかた、出し方を教えるよ。**太字**の名前は、画面に出ている名前だよ。"],
  ["tip", "わからない言葉がある？[Yop2D の用語集](guide:glossaire) を見てね。"],
  ["h2", "ゲームを Google Play に出すには？", "google-play"],
  ["bloc", [["ol", [
   "エディターで：**{N:Menu}** → **{N:Créer le jeu}** → **{N:Google Play (AAB)}**。",
   "ゲームの名前を書いて、アイコンをえらんで、**{N:Numéro de version du jeu}** をたしかめて、**{N:Continuer}**。AAB ファイルは **Download**（ダウンロード）フォルダに入るよ。",
   "このファイルを Google Play Console（play.google.com/console）にアップロードしてね。Google の開発者アカウントがいるよ：Google に少しお金をはらうよ。1 回だけだよ。",
   "ファイルはタブレットのかぎでサインされるよ：つぎからのアップロードも**同じ機械**からしてね。"]]]],
  ["tip", "先にスマホでゲームをためしたいなら、かわりに APK を作ってね：[ゲームの APK を作る](guide:faire-apk)。"],
  ["h2", "たて画面のゲームを作るには？", "portrait"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Format du jeu}**：**{N:Portrait}** をえらんで、**{N:Valider}**。",
   "もうおいてあるオブジェクトは動かないよ：新しいゲームの場所の中にもどしてね。",
   "作ったゲーム（APK、Google Play）は、たてで開くようになるよ。"]]]],
  ["h2", "スマホによって、ゲームに黒いおびが出るのはなぜ？", "bandes-noires"],
  ["bloc", [["ul", [
   "スマホの画面の形は、みんな同じじゃないよ。はじめは、ゲームは自分の形をまもるよ：長い画面だと、よこに黒いおびが出るよ。",
   "変えるには：**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Adapter à l'écran du joueur}**。**{N:Étirer}** は画面ぜんぶを使うけど、画像が少しよこに広がるよ。**{N:Remplir}** は何ものばさずに画面ぜんぶを使うよ：よこに景色がつづくよ。",
   "**{N:Remplir}** にしたら、シーンの点線の外にも景色をおいてね。ボタンやスコアを画面の角にのこしたいなら：それをタッチして、インスペクターの **{N:Coller au bord de l'écran}** で矢印をえらんでね。"]]]],
  ["h2", "ゲームの大きさ（解像度）を変えるには？", "resolution"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Format du jeu}** → **{N:Avancé : dimensions libres}**：**{N:Résolution du jeu (largeur / hauteur)}**。",
   "はじめは、よこ画面で 1920 x 1080、たて画面で 1080 x 1920 だよ：ほとんどのゲームはこれでだいじょうぶ。",
   "ゲームは、プレイヤーそれぞれの画面に合わせてくれるよ（黒いおびの質問を見てね）。"]]]],
  ["h2", "プロジェクトを友だちに送るには？", "partager-projet"],
  ["bloc", [["ol", [
   "**{N:Menu}** → **{N:Partager le projet (.zip)}**。プロジェクトぜんぶ（シーン、ノード、画像、音）が、1 つの .zip ファイルになって、**Download**（ダウンロード）フォルダに入るよ。",
   "**{N:Envoyer…}** をタッチして送ってね（メッセージアプリ、メール、ドライブ…）。**{N:Mes projets}** からもできるよ：プロジェクトのとなりの共有マーク。",
   "友だちは Yop2D Next を開いて → **{N:Mes projets}** → **{N:Importer un projet (.zip)}**、そしてファイルをえらぶよ。"]]]],
  ["tip", "プロジェクトのコピーをとっておいたり、べつのタブレットにうつしたりするのにも、いいやり方だよ。"],
  ["h2", "ゲームのバージョン番号を変えるには？", "numero-version"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Créer le jeu}** → APK、Google Play、ウェブのゲームのどれかをえらんでね：開いたまどに **{N:Numéro de version du jeu}** があるよ。",
   "はじめは 1.0。新しいバージョンを作るたびに上げてね：1.1、1.2…",
   "APK：Android がアップデートだとわかって、古いのの上にインストールするよ。Google Play は、同じ番号のアップロードを 2 回はうけつけないよ。"]]]],
  ["h2", "「{N:Garder l'écran allumé pendant le jeu}」は何のため？", "ecran-allume"],
  ["bloc", [["ul", [
   "この設定は **{N:Créer le jeu}** のまど（APK、Google Play、ウェブのゲーム）にあるよ。はじめはチェックが入っているよ。",
   "チェックあり：ゲーム中は、プレイヤーがさわらなくても画面が消えないよ（読むお話、タイマー、見るだけのゲーム）。",
   "チェックなし：いつもどおり、しばらくさわらないとスマホが自分で消えるよ。"]]]],
  ["h2", "ゲームを売ってもいい？Yop2D のロゴは入るの？", "vendre-logo"],
  ["bloc", [["ul", [
   "Yop2D は無料で、広告もないよ。作ったゲームは**きみのもの**だよ：あげても、売ってもいいよ。",
   "ゲームに **Yop2D のロゴやすかしは入らない**よ。ひとつだけ：**{N:Icône du jeu}** をえらばないと、アプリは Yop2D のアイコンになるよ；**{N:Choisir l'icône du jeu…}** で自分のをえらんでね。",
   "**{N:Bibliothèque Yop2D}** の画像、音、音楽は、ゲームに使っていいよ。自分で読みこむものは、きみが作ったものか、自由に使えるものにしてね。"]]]],
  ["h2", "「{N:Cadence du jeu (pas par seconde)}」は何のため？", "cadence"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Cadence du jeu (pas par seconde)}**：ゲームが 1 秒に何回オブジェクトを進めるか、だよ。",
   "**60**（はじめの設定）：どの画面でも、ゲームが同じ速さで動くよ。**60 のままにしてね。**",
   "**{N:Auto}** は画面に合わせるよ：速い画面（90 か 120 Hz）だと、ゲームも速くなるよ。30 だとおそく、90 と 120 だと速くなるよ。"]]]],
  ["h2", "「{N:Prévenir le joueur si son appareil a du mal}」は何のため？", "appareil-lent"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Cadence du jeu (pas par seconde)}**：**{N:Prévenir le joueur si son appareil a du mal}** のチェック（はじめは入っているよ）。2D のゲームでも使えるよ。",
   "作ったゲームで、プレイヤーのスマホでゲームが本当におそすぎるまま（8 秒）だと、ていねいな小さなメッセージが、ほかのアプリをとじるようにすすめるよ。**1 回だけ**だよ。",
   "このメッセージがいらないなら、チェックをはずしてね。**{N:Jouer}** でゲームをためすときは、Yop2D もヒントといっしょに教えてくれるよ（オブジェクトをへらす、画像を小さくする）。"]]]],
  ["tip", "ゲームを作るには：[APK を作る](guide:faire-apk)、[ウェブのゲームを作る](guide:faire-jeu-web)、[アイコンと名前を変える](guide:faire-icone)。"]
 ]
}
