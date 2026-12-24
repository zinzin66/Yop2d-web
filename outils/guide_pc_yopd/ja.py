"""Guide « YopD sur PC » (YopD), langue : ja. Mise en forme : voir outils/generer_yopd.py. Traduit par Claude, PAS RELU."""
TITRE = "パソコン版 YopD（Windows）：インストールと .exe の書き出し"
MENU = "パソコン版 YopD"
SOUS_TITRE = "ガイド · Windows 版"
DESCRIPTION = "YopD には Windows 10 / 11 のパソコン版もあります。インストール、タブレットからパソコンへのプロジェクトの移動、ゲームの .exe 書き出しを説明します。"
DEPUIS = "ℹ️ Windows 版 YopD、Windows テスト版 6 以降が対象です。"
PIED = "YopD · パソコン版 YopD"
BLOCS = [
 ('h2', "できること", 'but'),
 ('p', "Android 版と同じ YopD を、マウスと大きな画面で使えます。タブレットで作り始めたゲームを、パソコンで続けられます。パソコン版では、Windows 用のゲームを 1 つの **.exe** ファイルとして作ることもできます。"),
 ('att', "これはテスト版です。プロジェクトのコピーを残しておき、うまくいかないことは [Discord](https://discord.gg/nHqCcqHZNQ) で教えてください。"),

 ('h2', "YopD をインストールする", 'installer'),
 ('ol', [
  "パソコンを確認します。64 ビットの Windows 10 または 11 が必要です。",
  "[Discord](https://discord.gg/nHqCcqHZNQ) で Windows 版の zip ファイルをダウンロードします。",
  "zip を右クリックして「すべて展開」を選びます。zip の中から YopD を起動しないでください。",
  "`YopD` フォルダーを開き、`YopD.exe` をダブルクリックします。",
 ]),
 ('tip', "`YopD.pak` は `YopD.exe` と同じ場所に置いたままにしてください。起動に必要です。"),

 ('h2', "マウスとキーボード", 'souris'),
 ('ul', [
  "**ホイール**：シーンでもノードのページでも、拡大・縮小できます。",
  "**右ボタンまたは中央ボタンを押したまま動かす**：シーンの表示位置を動かします。",
  "**F11 キー**：全画面表示にする、または元に戻します。",
  "**画像や音の読み込み**：いつもの Windows のウィンドウが開き、ファイルを選べます。",
 ]),

 ('h2', "タブレットからパソコンへ", 'passer'),
 ('p', "プロジェクトは zip ファイルで別の端末に移します。"),
 ('ol', [
  "タブレットで：**{N:Projet}** → **{N:Partager le projet (zip)...}** → **{N:Exporter le projet (zip)}**。",
  "zip ファイルをパソコンにコピーします（USB ケーブル、USB メモリ、メールなど）。",
  "パソコンで：ホーム画面で **{N:Importer (zip)...}** を選びます。",
 ]),
 ('tip', "パソコンからタブレットへも同じ方法です。読み込んだプロジェクトはコピーなので、作業は一度に 1 台だけで行いましょう。"),

 ('h2', "パソコンからゲームを公開する", 'publier'),
 ('p', "**{N:Projet}** → **{N:Publier le jeu (APK, page web)...}** を開きます。"),
 ('ul', [
  "**{N:Exporter le jeu pour Windows (.exe)}**：Windows パソコン用のゲームです。このボタンはパソコン版にだけあります。",
  "**{N:Exporter le jeu web (un fichier HTML)}**：ブラウザーで開くページです。",
  "**{N:Exporter le jeu en APK (Android)}**：パソコンではまだできません。プロジェクトを Android 端末に移し、そこで APK を書き出してください。",
 ]),

 ('h2', ".exe のゲーム", 'exe'),
 ('ul', [
  "**ファイルは 1 つだけ**で、約 40 MB です。そのまま渡せます。遊ぶ人に YopD は必要ありません。",
  "**全画面**：ゲームは全画面で始まります。F11 で切り替えます。Esc で全画面を終了し、もう一度押すとゲームを閉じます。",
  "**アイコン**：`icon` という名前の画像をプロジェクトに追加します。ない場合は YopD のアイコンになります。",
  "**Windows の警告**：ファイルに署名がないため、「Windows によって PC が保護されました」と表示されることがあります。遊ぶ人に伝えておきましょう。",
  "**新しいバージョン**：ゲームの名前を変えなければ、セーブデータはそのまま使えます。",
 ]),

 ('h2', "パソコンではまだできないこと", 'limites'),
 ('ul', [
  "**APK を作る**：Android 端末が必要です。",
  "**動画の再生**：今のところ、Android と Web ゲームでだけ動きます。",
  "**YopD の中でスクリプトを書く**：スクリプトは Windows のメモ帳で開きます。",
 ]),

 ('h2', "うまくいかないとき", 'souci'),
 ('ul', [
  "**「Windows によって PC が保護されました」**：テスト版には署名がありません。確かに私たちの Discord から入手したファイルなら、「詳細情報」、「実行」の順に選びます。",
  "**YopD が起動しない**：zip を展開したか、`YopD.pak` が `YopD.exe` と同じ場所にあるかを確認してください。",
  "**遅い、または不具合がある**：`YopD.exe` と同じ場所にある `DIAGNOSTIC.txt` を [Discord](https://discord.gg/nHqCcqHZNQ) で送ってください。個人的な情報は入っていません。",
 ]),

 ('h2', "もっと知りたいとき", 'plus'),
 ('p', "ゲームの画面とほかの書き出しは [プロジェクトメニュー](guide:projet) を、プロジェクトの管理は [ホーム画面](guide:accueil) を読んでください。"),
]
