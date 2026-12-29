"""Page « Les bases avec les nœuds » (YopNext), langue : ja. Mini fiches de quelques nœuds. Mise en forme : voir outils/generer_yopd.py ; recettes et images : recettes.py."""
TITRE = "ノードの基本"
MENU = "ノードの基本"
SOUS_TITRE = "ミニカード：画像1枚、ノード数個、その設定。それだけです。"
DESCRIPTION = "YopNext 初心者向けミニカード：オブジェクトの移動、ジャンプ、スコア、ライフ、シーンの切り替え、音の再生など。つないだノードの画像と設定を紹介します。"
DEPUIS = "**btn1**、**player**、**coin** などの名前は例です。自分のオブジェクトの名前を使ってください。"
PIED = "YopNext · ノードの基本"
BLOCS = [

 ('h2', "ボタンでオブジェクトを動かす", 'deplacer-bouton'),
 ('p', "**btn1** をタップするたびに、**player** が右へ1メートル進みます。"),
 ('img', 'bases/{langue}/deplacer_bouton.png', "{N:Au clic sur un objet} → {N:Déplacer de}"),
 ('ul', [
  "**{N:Au clic sur un objet}**：選ぶもの：**btn1**。",
  "**{N:Déplacer de}**：選ぶもの：**player**、**{N:X en plus}** = 1、**{N:Y en plus}** = 0。",
 ]),
 ('tip', "左へは X = -1。上へは X = 0、Y = 1。距離の単位はメートルです。10 にすると、すぐに画面の外へ出てしまいます。"),

 ('h2', "押している間だけ進む", 'tenir'),
 ('p', "指が **btn1** の上にある間 **player** が進み、指を離すと止まります。"),
 ('img', 'bases/{langue}/tenir.png', "{N:Au clic sur un objet} → {N:Avancer} · {N:Fin de clic sur un objet} → {N:Arrêter}"),
 ('ul', [
  "**{N:Au clic sur un objet}**：選ぶもの：**btn1**。",
  "**{N:Avancer}**：選ぶもの：**player**、3 m/s。",
  "**{N:Fin de clic sur un objet}**：選ぶもの：**btn1**。",
  "**{N:Arrêter}**：選ぶもの：**player**。",
 ]),
 ('tip', "2つの短い流れに分かれています。左へ進むには -3 にします。"),

 ('h2', "ボタンでジャンプする", 'sauter'),
 ('p', "**btn1** をタップするたびに、**player** がジャンプします。"),
 ('img', 'bases/{langue}/sauter.png', "{N:Au clic sur un objet} → {N:Sauter}"),
 ('ul', [
  "**準備**：**player** の動き方は **{N:Tombe (gravité)}**、地面は **{N:Solide (ne bouge pas)}** にします。",
  "**{N:Au clic sur un objet}**：選ぶもの：**btn1**。",
  "**{N:Sauter}**：選ぶもの：**player**、2 m。",
 ]),
 ('tip', "[動き方](guide:comportement)が **{N:Personnage de plateforme}** なら、ジャンプボタンは最初からあります。ノードは不要です。"),

 ('h2', "スコアを表示する", 'afficher-score'),
 ('p', "**btn1** をタップするたびに1点増え、画面の文字は自動で変わります。"),
 ('img', 'bases/{langue}/afficher_score.png', "{N:Au clic sur un objet} → {N:Ajouter à variable}"),
 ('ul', [
  "**準備**：変数 **score** を作ります。0 から始まる整数です（[作り方](guide:variables)）。",
  "**{N:Texte}**：**{N:Texte}** オブジェクトを置き、`Score: {score}` と書きます。ゲーム中は `{score}` が数字に変わります。ノードは不要です！",
  "**{N:Au clic sur un objet}**：選ぶもの：**btn1**。",
  "**{N:Ajouter à variable}**：選ぶもの：**score**、**{N:Combien en plus}** = 1。",
 ]),
 ('tip', "どの変数でも使えます。例：`Lives: {lives}`。"),

 ('h2', "コインを拾う", 'ramasser'),
 ('p', "**player** がコインに触れると、コインが消えてスコアが1増えます。この3つのノードで、すべてのコインに使えます。"),
 ('img', 'bases/{langue}/ramasser.png', "{N:Quand touche un tag} → {N:Détruire} → {N:Ajouter à variable}"),
 ('ul', [
  "**準備**：それぞれのコインの設定で、**{N:Tag}** の欄に **coin** と書きます。複数のオブジェクトに共通の目印です。",
  "**{N:Quand touche un tag}**：選ぶもの：**player**、**{N:Tag}** = **coin**。",
  "**{N:Détruire}**：選ぶもの：**{N:L'objet concerné}**。今触れたコインのことです。",
  "**{N:Ajouter à variable}**：選ぶもの：**score**、**{N:Combien en plus}** = 1。",
 ]),
 ('tip', "音を付けるには、最後に **{N:Jouer un son}** をつなぎます。"),

 ('h2', "ライフを失う", 'perdre-vie'),
 ('p', "**player** が敵に触れると、ライフが1つ減ります。"),
 ('img', 'bases/{langue}/perdre_vie.png', "{N:Quand touche un tag} → {N:Ajouter à variable}"),
 ('ul', [
  "**準備**：3 から始まる変数 **lives** を作り、それぞれの敵の **{N:Tag}** の欄に **enemy** と書きます。",
  "**{N:Quand touche un tag}**：選ぶもの：**player**、**{N:Tag}** = **enemy**。",
  "**{N:Ajouter à variable}**：選ぶもの：**lives**、**{N:Combien en plus}** = -1。",
 ]),
 ('tip', "ライフを増やすには、-1 の代わりに 1 にします。"),

 ('h2', "ライフがなくなったら最初から始める", 'recommencer'),
 ('p', "**lives** が 0 になると、ライフが元に戻り、ゲームが最初から始まります。"),
 ('img', 'bases/{langue}/recommencer.png', "{N:Variable changée} → {N:Si variable} → {N:Recommencer le jeu}"),
 ('ul', [
  "**{N:Variable changée}**：選ぶもの：**lives**。",
  "**{N:Si variable}**：選ぶもの：**lives**、**{N:est au plus}**、0。",
 ]),
 ('tip', "最後のノードは **{N:oui}** の出口につなぎます。「ライフを失う」と組み合わせて使います。"),

 ('h2', "スコアが10になったら何かする", 'score-10'),
 ('p', "**score** が 10 になると、メッセージが出ます。"),
 ('img', 'bases/{langue}/score_10.png', "{N:Variable changée} → {N:Si variable} → {N:Petit message}"),
 ('ul', [
  "**{N:Variable changée}**：選ぶもの：**score**。",
  "**{N:Si variable}**：選ぶもの：**score**、**{N:est égale à}**、10。",
  "**{N:Petit message}**：**{N:Le texte}** = **クリア！**",
 ]),
 ('tip', "スコアが 9 から 12 に飛ぶことがあるなら、**{N:est égale à}** の代わりに **{N:est au moins}** を選びます。最後のノードは **{N:oui}** の出口につなぎます。"),

 ('h2', "シーンを切り替える", 'changer-scene'),
 ('p', "**btn1** をタップすると、別のシーンが開きます。"),
 ('img', 'bases/{langue}/changer_scene.png', "{N:Au clic sur un objet} → {N:Aller à la scène}"),
 ('ul', [
  "**準備**：2つ目のシーンを作ります。",
  "**{N:Au clic sur un objet}**：選ぶもの：**btn1**。",
  "**{N:Aller à la scène}**：選ぶもの：**Level 2**。",
 ]),
 ('tip', "なめらかに切り替えるには、**{N:Aller à la scène en fondu}** ノードを使います。"),
 ('tip', "エディターでシーンをすばやく切り替えるには、上にあるシーン名をタップし、開きたいシーンを**2回**タップします。シーンが開き、ウィンドウは閉じます。"),

 ('h2', "オブジェクトを隠す、表示する", 'cacher-montrer'),
 ('p', "**btn1** で **player** を隠し、**btn2** で元に戻します。"),
 ('img', 'bases/{langue}/cacher_montrer.png', "{N:Au clic sur un objet} → {N:Cacher} · {N:Au clic sur un objet} → {N:Montrer}"),
 ('ul', [
  "**{N:Au clic sur un objet}**：選ぶもの：**btn1**。",
  "**{N:Cacher}**：選ぶもの：**player**。",
  "**{N:Au clic sur un objet}**：選ぶもの：**btn2**。",
  "**{N:Montrer}**：選ぶもの：**player**。",
 ]),
 ('tip', "**{N:Détruire}** だとオブジェクトは完全に消えます。**{N:Cacher}** なら、また表示できます。"),

 ('h2', "音を鳴らす", 'jouer-son'),
 ('p', "**btn1** をタップするたびに音が鳴ります。"),
 ('img', 'bases/{langue}/jouer_son.png', "{N:Au clic sur un objet} → {N:Jouer un son}"),
 ('ul', [
  "**{N:Au clic sur un objet}**：選ぶもの：**btn1**。",
  "**{N:Jouer un son}**：選ぶもの：**{N:Pièce}**。",
 ]),
 ('tip', "プロジェクトに追加した音も、同じリストにあります。"),

 ('h2', "待ってから動かす", 'attendre'),
 ('p', "**btn1** をタップした2秒後に、**player** が消えます。"),
 ('img', 'bases/{langue}/attendre.png', "{N:Au clic sur un objet} → {N:Attendre} → {N:Cacher}"),
 ('ul', [
  "**{N:Au clic sur un objet}**：選ぶもの：**btn1**。",
  "**{N:Attendre}**：2 s。",
  "**{N:Cacher}**：選ぶもの：**player**。",
 ]),
 ('tip', "待っている間も、ゲームのほかの部分は動き続けます。"),

 ('h2', "弾を撃つ", 'tirer'),
 ('p', "**btn1** をタップするたびに、**player** が前に弾を撃ちます。"),
 ('img', 'bases/{langue}/tirer.png', "{N:Au clic sur un objet} → {N:Tirer}"),
 ('ul', [
  "**準備**：**bullet** オブジェクトを画面の外に置きます。これが元になり、撃つたびにコピーが作られます。",
  "**{N:Au clic sur un objet}**：選ぶもの：**btn1**。",
  "**{N:Tirer}**：選ぶもの：**player**、**bullet**、8 m/s。",
 ]),
 ('tip', "**{N:Tirer}** では、先に撃つもの、次に弾を選びます。弾は画面の外に出ると自動で消えます。"),

 ('h2', "弾で敵を倒す", 'toucher-ennemi'),
 ('p', "弾が敵に当たると、敵が消えます。"),
 ('img', 'bases/{langue}/toucher_ennemi.png', "{N:Quand touche un tag} → {N:Détruire}"),
 ('ul', [
  "**準備**：それぞれの敵の **{N:Tag}** 欄に **enemy** と書きます。",
  "**{N:Quand touche un tag}**：選ぶもの：**bullet**、**{N:Tous ses pareils}**、**{N:Tag}** = **enemy**。",
  "**{N:Détruire}**：選ぶもの：**{N:L'objet concerné}**。たった今、弾が当たった敵のことです。",
 ]),
 ('tip', "このカードは「弾を撃つ」と組み合わせて使います。得点を増やすには、最後に **{N:Ajouter à variable}** をつなぎます。"),

 ('h2', "プレイヤーを追いかける敵", 'poursuivre'),
 ('p', "ゲームが始まると、敵が **player** に向かって進み、どこまでもついてきます。"),
 ('img', 'bases/{langue}/poursuivre.png', "{N:Au démarrage} → {N:Poursuivre}"),
 ('ul', [
  "**{N:Poursuivre}**：選ぶもの：**enemy**、**player**、2 m/s。",
 ]),
 ('tip', "先に追いかけるもの、次に追いかけられるものを選びます。プレイヤーが逃げられるように、敵は遅めにしましょう。"),

 ('h2', "敵を出現させる", 'apparaitre'),
 ('p', "2秒ごとに、新しい敵が画面の上から落ちてきます。場所は毎回変わります。"),
 ('img', 'bases/{langue}/apparaitre.png', "{N:Toutes les} → {N:Créer une copie à} · {N:Nombre au hasard}"),
 ('ul', [
  "**準備**：**enemy** オブジェクトを画面の外に置き、[動き方](guide:comportement)を **{N:Tombe (gravité)}** にします。これが元になります。",
  "**{N:Toutes les}**：2 s。",
  "**{N:Créer une copie à}**：選ぶもの：**enemy**、**{N:Y}** = 5。",
  "**{N:Nombre au hasard}**：**{N:De}** = -6、**{N:À}** = 6。緑のひし形を **{N:X}** の欄につなぎます。",
 ]),
 ('tip', "緑のノードは毎回ちがう数を出します。いつも同じ場所に出したいときは、これを外して **{N:X}** に数を書きます。"),

 ('h2', "タップしたものを消す", 'toucher-detruire'),
 ('p', "風船をタップすると、風船が消えて1点入ります。"),
 ('img', 'bases/{langue}/toucher_detruire.png', "{N:Au clic sur un objet} → {N:Détruire} → {N:Ajouter à variable}"),
 ('ul', [
  "**{N:Au clic sur un objet}**：選ぶもの：**balloon**。",
  "**{N:Détruire}**：選ぶもの：**balloon**。",
  "**{N:Ajouter à variable}**：選ぶもの：**score**、**{N:Combien en plus}** = 1。",
 ]),
 ('tip', "オブジェクトはボタンと同じようにタップできます。上にボタンを置く必要はありません。"),

 ('h2', "ドアを開けるカギ", 'cle-porte'),
 ('p', "**player** がカギに触れると、カギとドアが消えます。これで通れます！"),
 ('img', 'bases/{langue}/cle_porte.png', "{N:Quand se touchent} → {N:Détruire} → {N:Détruire}"),
 ('ul', [
  "**準備**：ドアの動き方は **{N:Solide (ne bouge pas)}** です。道をふさぎます。",
  "**{N:Quand se touchent}**：選ぶもの：**player**、**key**。",
  "**{N:Détruire}**：選ぶもの：**key**。",
  "**{N:Détruire}**：選ぶもの：**door**。",
 ]),
 ('tip', "ドアの音をつけるには、最後に **{N:Jouer un son}** をつなぎます。"),

 ('h2', "ゾーンに入ったことを知る", 'zone'),
 ('p', "ゾーンは**ゲーム中は見えない**四角形です。**player** が入ったとき、出たときに何かを始められます：メッセージ、ドア、わな、ゴールなど。"),
 ('img', 'bases/{langue}/zone_scene.png', "エディターではゾーンが見えます。選択中の緑の四角形です。"),
 ('img', 'bases/{langue}/zone.png', "{N:Quand se touchent} → {N:Petit message} · {N:Ne se touchent plus} → {N:Petit message}"),
 ('ul', [
  "**準備**：**{N:+ Ajouter...}** → **{N:Zone}** をタップします。好きな場所に置き、ハンドルを引いて大きくします。",
  "**{N:Quand se touchent}**：選ぶもの：**player**、**{N:Zone}**。",
  "**{N:Petit message}**：**{N:Le texte}** = **こんにちは！**",
  "**{N:Ne se touchent plus}**：選ぶもの：**player**、**{N:Zone}**。",
  "**{N:Petit message}**：**{N:Le texte}** = **またね！**",
 ]),
 ('img', 'bases/{langue}/zone_jeu.png', "ゲーム中は見えませんが、**player** は中にいます。メッセージが出ます。ここで加えた点線がその場所です。"),
 ('tip', "メッセージの代わりに、好きなものをつなげます：**{N:Détruire}**、**{N:Jouer un son}**、**{N:Aller à la scène}** など。"),
 ('tip', "ゾーンは **player** を止めません。通り抜けます。見えない壁にするには、[動き方](guide:comportement)を **{N:Solide (ne bouge pas)}** にします。ゾーンは回転させないでください。回転させても、まっすぐなときと同じ範囲で反応します。"),

 ('h2', "落ちたらスタートに戻る", 'tomber'),
 ('p', "**player** が穴に落ちると、最初にいた場所に戻ります。"),
 ('img', 'bases/{langue}/tomber.png', "{N:Tombe dans le vide} → {N:Remettre au départ}"),
 ('ul', [
  "**{N:Tombe dans le vide}**：選ぶもの：**player**。",
  "**{N:Remettre au départ}**：選ぶもの：**player**。",
 ]),
 ('tip', "ライフも減らすには、最後に **{N:Ajouter à variable}** をつなぎ、**lives** と -1 にします。"),

 ('h2', "カメラがプレイヤーを追う", 'camera-suit'),
 ('p', "画面が **player** と一緒に動きます。画面よりずっと大きなステージが作れます。"),
 ('img', 'bases/{langue}/camera_suit.png', "{N:Au démarrage} → {N:La caméra suit}"),
 ('ul', [
  "**{N:La caméra suit}**：選ぶもの：**player**。",
 ]),
 ('tip', "シーンに背景を置きましょう。何もない背景では、カメラが動いているのがわかりません。"),

 ('h2', "カウントダウン", 'temps'),
 ('p', "時間が1秒ごとに1ずつ減り、0で止まります。"),
 ('img', 'bases/{langue}/temps.png', "{N:Toutes les} → {N:Si variable} → {N:Ajouter à variable}"),
 ('ul', [
  "**準備**：30から始まる変数 **time** を作り、**{N:Texte}** オブジェクトを置いて `Time: {time}` と書きます。",
  "**{N:Toutes les}**：1 s。",
  "**{N:Si variable}**：選ぶもの：**time**、**{N:est plus grande que}**、0。",
  "**{N:Ajouter à variable}**：選ぶもの：**time**、**{N:Combien en plus}** = -1。",
 ]),
 ('tip', "時間切れのときに何かをするには、カード「[スコアが10になったら何かする](#score-10)」を **time** と 0 で使います。最後のノードは **{N:oui}** の出口につなぎます。"),

 ('h2', "ランダムな数", 'hasard'),
 ('p', "**btn1** をタップするたびに、サイコロのように1から6までの数が出ます。"),
 ('img', 'bases/{langue}/hasard.png', "{N:Au clic sur un objet} → {N:Tirer au hasard}"),
 ('ul', [
  "**準備**：変数 **number** を作り、**{N:Texte}** オブジェクトを置いて `{number}` と書きます。",
  "**{N:Au clic sur un objet}**：選ぶもの：**btn1**。",
  "**{N:Tirer au hasard}**：選ぶもの：**number**、**{N:De}** = 1、**{N:À}** = 6。",
 ]),
 ('tip', "2分の1の確率にするには、1から2までの数にします。"),

 ('h2', "音楽を流す", 'musique'),
 ('p', "ゲームと同時に音楽が始まり、くり返し流れます。"),
 ('img', 'bases/{langue}/musique.png', "{N:Au démarrage} → {N:Jouer une musique}"),
 ('ul', [
  "**準備**：プロジェクトの **{N:Assets}** に音楽を追加するか、[音楽ツール](guide:musique)で作ります。",
  "**{N:Jouer une musique}**：選ぶもの：**game**。",
 ]),
 ('tip', "シーンが変わっても音楽は続きます。止めるには **{N:Arrêter la musique}** を使います。"),

 ('h2', "ゲームを閉じてもスコアを残す", 'garder-partie'),
 ('p', "スコアは変わるたびに保存され、ゲームを開き直すと戻ってきます。"),
 ('img', 'bases/{langue}/garder_partie.png', "{N:Variable changée} → {N:Garder la partie} · {N:Au démarrage} → {N:Reprendre la partie}"),
 ('ul', [
  "**{N:Variable changée}**：選ぶもの：**score**。",
 ]),
 ('tip', "スコアだけでなく、ゲームのすべての変数が保存されます。最初からにするには **{N:Effacer la partie gardée}** を使います。"),

 ('h2', "ゲームを一時停止する", 'pause'),
 ('p', "**btn1** ですべてが止まり、**btn2** でゲームが再開します。"),
 ('img', 'bases/{langue}/pause.png', "{N:Au clic sur un objet} → {N:Pause du jeu} · {N:Au clic sur un objet} → {N:Pause du jeu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**：選ぶもの：**btn1**。",
  "**{N:Pause du jeu}**：選ぶもの：**{N:Mettre en pause}**。",
  "**{N:Au clic sur un objet}**：選ぶもの：**btn2**。",
  "**{N:Pause du jeu}**：選ぶもの：**{N:Reprendre}**。",
 ]),
 ('tip', "一時停止中もボタンは使えます。だから再開できます。"),

 ('h2', "キャラクターに話させる", 'dialogue'),
 ('p', "**player** が **friend** に触れると、画面の下にセリフが出ます。"),
 ('img', 'bases/{langue}/dialogue.png', "{N:Quand se touchent} → {N:Dire}"),
 ('ul', [
  "**{N:Quand se touchent}**：選ぶもの：**player**、**friend**。",
  "**{N:Dire}**：**{N:Qui parle}** = **friend**、**{N:Le texte}** = **こんにちは！**",
 ]),
 ('tip', "セリフをタップすると閉じます。その間もゲームは動いています。止めたいときは、カード「[ゲームを一時停止する](#pause)」も使います。"),

 ('h2', "オブジェクトの画像を変える", 'changer-image'),
 ('p', "**btn1** をタップすると、**player** が別の画像に変わります。"),
 ('img', 'bases/{langue}/changer_image.png', "{N:Au clic sur un objet} → {N:Changer l'image}"),
 ('ul', [
  "**準備**：**player** は画像にします。2枚目の画像 **happy** もプロジェクトの **{N:Assets}** に入れておきます。",
  "**{N:Au clic sur un objet}**：選ぶもの：**btn1**。",
  "**{N:Changer l'image}**：選ぶもの：**player**、**{N:Nom de l'image}** = **happy**。",
 ]),
 ('tip', "画像の名前は **{N:Assets}** とまったく同じに書きます。"),

 ('h2', "オブジェクトを大きくする", 'grandir'),
 ('p', "**btn1** をタップすると、**player** が0.5秒で2倍の大きさになります。"),
 ('img', 'bases/{langue}/grandir.png', "{N:Au clic sur un objet} → {N:Grandir en douceur}"),
 ('ul', [
  "**{N:Au clic sur un objet}**：選ぶもの：**btn1**。",
  "**{N:Grandir en douceur}**：選ぶもの：**player**、**{N:Taille}** = 2、**{N:Secondes}** = 0.5。",
 ]),
 ('tip', "元の大きさに戻すには 1、小さくするには 0.5 にします。"),

 ('h2', "指についてくるオブジェクト", 'suivre-doigt'),
 ('p', "指が画面に触れている間、**player** が指に向かって動きます。"),
 ('img', 'bases/{langue}/suivre_doigt.png', "{N:Au démarrage} → {N:Suivre le doigt}"),
 ('ul', [
  "**{N:Suivre le doigt}**：選ぶもの：**player**、10 m/s。",
 ]),
 ('tip', "指を離すと止まります。もうついてこないようにするには 0 m/s にします。"),

 ('h2', "行ったり来たりする足場", 'aller-retour'),
 ('p', "ゲームが始まると、足場が3m進み、戻り、それをくり返します。"),
 ('img', 'bases/{langue}/aller_retour.png', "{N:Au démarrage} → {N:Aller-retour}"),
 ('ul', [
  "**{N:Aller-retour}**：選ぶもの：**platform**、3 m。",
 ]),
 ('tip', "見回りをする敵にも使えます。プレイヤーを乗せて運ぶには、[動き方](guide:comportement)の **{N:Plateforme mobile}** を使いましょう。ノードはいりません。"),

 ('h2', "ハイスコアを残す", 'record'),
 ('p', "スコアが記録を超えると、記録がその値になります。"),
 ('img', 'bases/{langue}/record.png', "{N:Variable changée} → {N:Si variable} → {N:Modifier variable} · {N:Valeur de variable}"),
 ('ul', [
  "**準備**：0から始まる変数を2つ、**score** と **record** を作ります。",
  "**{N:Variable changée}**：選ぶもの：**score**。",
  "**{N:Si variable}**：選ぶもの：**record**、**{N:est plus petite que}**。",
  "**{N:Modifier variable}**：選ぶもの：**record**。",
  "**{N:Valeur de variable}**：選ぶもの：**score**。緑のひし形を、画像のように2つの欄につなぎます。",
 ]),
 ('tip', "次に遊ぶときも記録を残すには、カード「[ゲームを閉じてもスコアを残す](#garder-partie)」も使い、2か所を変えます。**score** の代わりに **record** を選び、**{N:Reprendre la partie}** の後に **{N:Modifier variable}**（**score**、0）をつなぎます。これでスコアは0から始まります。"),

 ('h2', "オブジェクトを回転させる", 'tourner'),
 ('p', "ゲームが始まると、車輪が止まらずに回ります。"),
 ('img', 'bases/{langue}/tourner.png', "{N:Au démarrage} → {N:Tourner}"),
 ('ul', [
  "**{N:Tourner}**：選ぶもの：**wheel**、90 °/s。",
 ]),
 ('tip', "90 °/s は4秒で1回転です。-90 にすると逆に回ります。"),

 ('h2', "画面を揺らす", 'trembler'),
 ('p', "**player** が敵に触れると、画面が揺れて、ぶつかる音が鳴ります。"),
 ('img', 'bases/{langue}/trembler.png', "{N:Quand touche un tag} → {N:Tremblement} → {N:Jouer un son}"),
 ('ul', [
  "**準備**：それぞれの敵の **{N:Tag}** 欄に **enemy** と書きます。",
  "**{N:Quand touche un tag}**：選ぶもの：**player**、**{N:Tag}** = **enemy**。",
  "**{N:Tremblement}**：0.4 s。",
  "**{N:Jouer un son}**：選ぶもの：**{N:Coup}**。",
 ]),
 ('tip', "揺れは短めに。0.5秒より短くて十分です。"),

 ('h2', "取ったときに星を出す", 'etoiles'),
 ('p', "コインが小さな星をまき散らして消えます。"),
 ('img', 'bases/{langue}/etoiles.png', "{N:Quand touche un tag} → {N:Salve de particules} → {N:Détruire}"),
 ('ul', [
  "**準備**：それぞれのコインの **{N:Tag}** 欄に **coin** と書きます。",
  "**{N:Quand touche un tag}**：選ぶもの：**player**、**{N:Tag}** = **coin**。",
  "**{N:Salve de particules}**：選ぶもの：**{N:L'objet concerné}**、**{N:Étoiles}**。",
  "**{N:Détruire}**：選ぶもの：**{N:L'objet concerné}**。たった今触れたコインのことです。",
 ]),
 ('tip', "**{N:Détruire}** は最後に置きます。得点を増やすには、その後に **{N:Ajouter à variable}** をつなぎます。"),

 ('h2', "決まった場所へ動かす", 'glisser'),
 ('p', "**btn1** をタップすると、**player** が1秒かけて決めた場所へ動きます。"),
 ('img', 'bases/{langue}/glisser.png', "{N:Au clic sur un objet} → {N:Glisser vers un point}"),
 ('ul', [
  "**{N:Au clic sur un objet}**：選ぶもの：**btn1**。",
  "**{N:Glisser vers un point}**：選ぶもの：**player**、1 s、**{N:X}** = 4、**{N:Y}** = 1。",
 ]),
 ('tip', "X = 0、Y = 0 はシーンの真ん中です。一瞬で移動するには **{N:Placer à}** を使います。"),

 ('h2', "画面をタップしてジャンプ", 'toucher-ecran'),
 ('p', "画面のどこをタップしても、**player** がジャンプします。"),
 ('img', 'bases/{langue}/toucher_ecran.png', "{N:Au toucher de l'écran} → {N:Sauter}"),
 ('ul', [
  "**準備**：**player** の動き方は **{N:Tombe (gravité)}**、地面は **{N:Solide (ne bouge pas)}** にします。",
  "**{N:Sauter}**：選ぶもの：**player**、2 m。",
 ]),
 ('tip', "スマホで便利です。ボタンはいりません。"),

 ('h2', "ジョイスティックで動かす", 'joystick'),
 ('p', "プレイヤーがジョイスティックを倒すと、**player** がその向きに進みます。"),
 ('img', 'bases/{langue}/joystick.png', "{N:Au démarrage} → {N:Bouger au joystick}"),
 ('ul', [
  "**{N:Bouger au joystick}**：選ぶもの：**player**、4 m/s。",
 ]),
 ('tip', "ジョイスティックはゲーム中に自動で画面に出ます。速くするには m/s を大きくします。"),

 ('h2', "画面の外に出ないようにする", 'rester-ecran'),
 ('p', "**player** は画面の端で止まります。"),
 ('img', 'bases/{langue}/rester_ecran.png', "{N:Au démarrage} → {N:Garder dans l'écran}"),
 ('ul', [
  "**{N:Garder dans l'écran}**：選ぶもの：**player**、**{N:Oui}**。",
 ]),
 ('tip', "反対側から出てくるようにするには、代わりに **{N:Traverser l'écran}** を使います。"),

 ('h2', "正しい場所にオブジェクトを置く", 'poser'),
 ('p', "**apple** を指でドラッグします。**basket** の上で離すとクリアです。"),
 ('img', 'bases/{langue}/poser.png', "{N:Quand on lâche un objet} → {N:Si se touchent} → {N:Petit message}"),
 ('ul', [
  "**準備**：**apple** の動き方は **{N:Glissé au doigt}**、**{N:Gravité (0 = flotte)}** = 0、**{N:Freinage}** = 10 にします。離した場所にとどまります。",
  "**{N:Quand on lâche un objet}**：選ぶもの：**apple**。",
  "**{N:Si se touchent}**：選ぶもの：**apple**、**basket**。",
  "**{N:Petit message}**：**{N:Le texte}** = **クリア！**",
 ]),
 ('tip', "**{N:non}** の出口に **{N:Remettre au départ}** をつなぐと、元の場所に戻せます。"),

 ('h2', "文字を変える", 'changer-texte'),
 ('p', "**btn1** をタップすると、画面の文字が変わります。"),
 ('img', 'bases/{langue}/changer_texte.png', "{N:Au clic sur un objet} → {N:Modifier le texte}"),
 ('ul', [
  "**準備**：**{N:Texte}** のオブジェクトを追加し、**text** と名前をつけます。",
  "**{N:Au clic sur un objet}**：選ぶもの：**btn1**。",
  "**{N:Modifier le texte}**：選ぶもの：**text**、**{N:Le texte}** = **こんにちは！**",
 ]),
 ('tip', "変数を表示するには、名前を波かっこで囲んで書きます。例：`{score}`。"),

 ('h2', "当たったら点滅する", 'clignoter'),
 ('p', "**player** が敵に触れると、1秒間点滅します。"),
 ('img', 'bases/{langue}/clignoter.png', "{N:Quand touche un tag} → {N:Clignoter}"),
 ('ul', [
  "**準備**：それぞれの敵の **{N:Tag}** 欄に **enemy** と書きます。",
  "**{N:Quand touche un tag}**：選ぶもの：**player**、**{N:Tag}** = **enemy**。",
  "**{N:Clignoter}**：選ぶもの：**player**、1 s。",
 ]),
 ('tip', "ライフも減らすには、カード「[ライフを失う](#perdre-vie)」を使い、その後に **{N:Clignoter}** をつなぎます。"),

 ('h2', "3回当てると倒せる敵", 'plusieurs-coups'),
 ('p', "敵をタップするたびにライフが1つ減ります。3回目で消えます。"),
 ('img', 'bases/{langue}/plusieurs_coups.png', "{N:Au démarrage} → {N:Donner de la vie} · {N:Au clic sur un objet} → {N:Enlever de la vie} · {N:Quand n'a plus de vie} → {N:Détruire}"),
 ('ul', [
  "**{N:Donner de la vie}**：選ぶもの：**enemy**、**{N:Points de vie}** = 3。",
  "**{N:Au clic sur un objet}**：選ぶもの：**enemy**。",
  "**{N:Enlever de la vie}**：選ぶもの：**enemy**、**{N:Combien}** = 1。",
  "**{N:Quand n'a plus de vie}**：選ぶもの：**enemy**。",
  "**{N:Détruire}**：選ぶもの：**enemy**。",
 ]),
 ('tip', "弾を使うときは、カード「[弾で敵を倒す](#toucher-ennemi)」のように **{N:Quand touche un tag}** から始め、**{N:Enlever de la vie}** で **{N:L'objet concerné}** を選びます。"),

 ('h2', "ライフバー", 'barre-vie'),
 ('p', "**player** の上の小さなバーが、残りのライフを示します。"),
 ('img', 'bases/{langue}/barre_vie.png', "{N:Au démarrage} → {N:Barre au-dessus} · {N:Variable changée} · {N:Valeur de variable}"),
 ('ul', [
  "**準備**：3から始まる整数の変数 **lives** を作ります。",
  "**{N:Barre au-dessus}**：選ぶもの：**player**、**{N:Maximum}** = 3。",
  "**{N:Variable changée}**：選ぶもの：**lives**。",
  "**{N:Valeur de variable}**：選ぶもの：**lives**。緑のひし形を **{N:Valeur}** の欄につなぎます。",
 ]),
 ('tip', "2つのイベントを同じノードにつなぎます。バーは最初から表示され、ライフが減るたびに変わります。ライフの減らし方：「[ライフを失う](#perdre-vie)」。"),

 ('h2', "速く撃ちすぎないようにする", 'tir-delai'),
 ('p', "**btn1** を素早く連打しても、弾は0.5秒に1発までです。"),
 ('img', 'bases/{langue}/tir_delai.png', "{N:Au clic sur un objet} → {N:Pas plus souvent que} → {N:Tirer}"),
 ('ul', [
  "**準備**：カード「[弾を撃つ](#tirer)」のように弾を用意します。",
  "**{N:Au clic sur un objet}**：選ぶもの：**btn1**。",
  "**{N:Pas plus souvent que}**：0.5 s。",
  "**{N:Tirer}**：選ぶもの：**player**、**bullet**、8 m/s。",
 ]),
 ('tip', "**{N:Tirer}** は **{N:oui}** の出口につなぎます。ジャンプや剣の攻撃にも使えます。"),

 ('h2', "時間切れでやり直す", 'temps-fini'),
 ('p', "30秒たつと、シーンが最初から始まります。"),
 ('img', 'bases/{langue}/temps_fini.png', "{N:Au démarrage} → {N:Compte à rebours} · {N:Fin du compte à rebours} → {N:Recommencer la scène}"),
 ('ul', [
  "**{N:Compte à rebours}**：**{N:Nom}** = **timer**、**{N:Secondes}** = 30。",
  "**{N:Fin du compte à rebours}**：**{N:Nom}** = **timer**。",
 ]),
 ('tip', "2つのノードに同じ名前を書きます。秒数を画面に出すには、カード「[カウントダウン](#temps)」を使いましょう。"),

 ('h2', "なめらかにシーンを変える", 'fondu'),
 ('p', "**btn1** をタップすると、画面が黒くなり、新しいシーンが現れます。"),
 ('img', 'bases/{langue}/fondu.png', "{N:Au clic sur un objet} → {N:Aller à la scène en fondu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**：選ぶもの：**btn1**。",
  "**{N:Aller à la scène en fondu}**：選ぶもの：**Level 2**、0.5 s。",
 ]),
 ('tip', "もっとゆっくりにするには 1 s にします。"),

 ('h2', "音を消す・戻す", 'couper-son'),
 ('p', "**btn1** ですべての音が消え、**btn2** で戻ります。"),
 ('img', 'bases/{langue}/couper_son.png', "{N:Au clic sur un objet} → {N:Volume général} · {N:Au clic sur un objet} → {N:Volume général}"),
 ('ul', [
  "**{N:Au clic sur un objet}**：選ぶもの：**btn1**。",
  "**{N:Volume général}**：選ぶもの：**{N:Tout}**、0 %。",
  "**{N:Au clic sur un objet}**：選ぶもの：**btn2**。",
  "**{N:Volume général}**：選ぶもの：**{N:Tout}**、100 %。",
 ]),
 ('tip', "音楽だけを消すには、**{N:Tout}** の代わりに **{N:Musique}** を選びます。"),

 ('h2', "終了ボタン", 'quitter'),
 ('p', "**btn1** をタップするとゲームが閉じます。"),
 ('img', 'bases/{langue}/quitter.png', "{N:Au clic sur un objet} → {N:Quitter le jeu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**：選ぶもの：**btn1**。",
 ]),
 ('tip', "YopNextの中では、ゲームが止まってプロジェクトに戻ります。"),
]
