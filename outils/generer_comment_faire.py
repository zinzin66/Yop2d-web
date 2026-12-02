#!/usr/bin/env python3
"""Page « Comment faire ? » (01/12/2026, maquette validée par l'utilisateur) : UNE page par langue qui range les fiches
« Comment faire » (guides/source/faire-*/<langue>.json, Yop2D Next) par thème, avec une case de recherche en direct
(titre, résumé et mots proches : « volume » trouve le curseur) et des pastilles de thèmes.

Résultat : guides/comment-faire.html (français) et guides/<langue>/comment-faire.html.
Nouvelle fiche : l'ajouter à FICHES (thème, icône, résumé, mots proches) ; une fiche annoncée seulement : à BIENTOT.
Utilisation : python3 outils/generer_comment_faire.py   (après generer_guides.py)
"""
import html
import json
import os

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://zinzin66.github.io/Yop2d-web/"
LANGUES = ["fr", "en", "es", "de", "it", "pt", "ru", "zh", "ja", "ar"]

THEMES = {
    "interface": ("🎛", {"fr": "Interface", "en": "Interface", "es": "Interfaz", "de": "Oberfläche", "it": "Interfaccia", "pt": "Interface",
                        "ru": "Интерфейс", "zh": "界面", "ja": "UI", "ar": "الواجهة"}),
    "score": ("⭐", {"fr": "Score et vies", "en": "Score and lives", "es": "Puntos y vidas", "de": "Punkte und Leben", "it": "Punteggio e vite",
                    "pt": "Pontos e vidas", "ru": "Счёт и жизни", "zh": "分数和生命", "ja": "スコアとライフ", "ar": "النقاط والأرواح"}),
    "scenes": ("🎬", {"fr": "Scènes et menus", "en": "Scenes and menus", "es": "Escenas y menús", "de": "Szenen und Menüs", "it": "Scene e menu",
                     "pt": "Cenas e menus", "ru": "Сцены и меню", "zh": "场景和菜单", "ja": "シーンとメニュー", "ar": "المشاهد والقوائم"}),
    "perso": ("🦸", {"fr": "Personnage", "en": "Character", "es": "Personaje", "de": "Figur", "it": "Personaggio", "pt": "Personagem",
                    "ru": "Персонаж", "zh": "角色", "ja": "キャラクター", "ar": "الشخصية"}),
    "ennemis": ("👾", {"fr": "Ennemis", "en": "Enemies", "es": "Enemigos", "de": "Gegner", "it": "Nemici", "pt": "Inimigos",
                      "ru": "Враги", "zh": "敌人", "ja": "敵", "ar": "الأعداء"}),
    "sons": ("🔊", {"fr": "Sons et musique", "en": "Sound and music", "es": "Sonido y música", "de": "Ton und Musik", "it": "Suoni e musica",
                   "pt": "Som e música", "ru": "Звук и музыка", "zh": "声音和音乐", "ja": "音と音楽", "ar": "الصوت والموسيقى"}),
    "sauvegarde": ("💾", {"fr": "Sauvegarde", "en": "Saving", "es": "Guardar", "de": "Speichern", "it": "Salvataggio", "pt": "Salvar",
                         "ru": "Сохранение", "zh": "存档", "ja": "セーブ", "ar": "الحفظ"}),
}

# (fiche, thème, icône, résumé, mots proches pour la recherche)
FICHES = [
    ("faire-curseur", "interface", "🎚",
     {"fr": "Curseur + texte · 2 nœuds", "en": "Slider + text · 2 nodes", "es": "Control + texto · 2 nodos", "de": "Regler + Text · 2 Knoten",
      "it": "Cursore + testo · 2 nodi", "pt": "Controle + texto · 2 nós", "ru": "Ползунок + текст · 2 узла", "zh": "滑块 + 文字 · 2 个节点",
      "ja": "スライダー + テキスト · ノード2つ", "ar": "منزلق + نص · عقدتان"},
     "volume son musique réglage barre valeur slider curseur nombre volumen sonido lautstärke regler suono volume som громкость звук 音量 声音 音 ボリューム الصوت"),
    ("faire-score", "score", "🏆",
     {"fr": "Variable + texte · 3 nœuds", "en": "Variable + text · 3 nodes", "es": "Variable + texto · 3 nodos", "de": "Variable + Text · 3 Knoten",
      "it": "Variabile + testo · 3 nodi", "pt": "Variável + texto · 3 nós", "ru": "Переменная + текст · 3 узла", "zh": "变量 + 文字 · 3 个节点",
      "ja": "変数 + テキスト · ノード3つ", "ar": "متغير + نص · 3 عقد"},
     "points score compteur pièce pièces coin coins counter puntos monedas punkte münzen punti monete pontos moedas очки монеты 分数 积分 金币 点数 コイン 得点 نقاط"),
    ("faire-changer-scene", "scenes", "🚪",
     {"fr": "Menu → jeu · 2 nœuds", "en": "Menu → game · 2 nodes", "es": "Menú → juego · 2 nodos", "de": "Menü → Spiel · 2 Knoten",
      "it": "Menu → gioco · 2 nodi", "pt": "Menu → jogo · 2 nós", "ru": "Меню → игра · 2 узла", "zh": "菜单 → 游戏 · 2 个节点",
      "ja": "メニュー → ゲーム · ノード2つ", "ar": "قائمة ← لعبة · عقدتان"},
     "menu niveau level écran bouton jouer play start écran titre nivel pantalla botón ebene bildschirm livello schermata nível tela уровень экран кнопка 关卡 菜单 按钮 レベル 画面 ボタン مستوى زر"),
    ("faire-interrupteur", "interface", "🔘",
     {"fr": "Interrupteur + variable · 4 nœuds", "en": "Switch + variable · 4 nodes", "es": "Interruptor + variable · 4 nodos", "de": "Schalter + Variable · 4 Knoten",
      "it": "Interruttore + variabile · 4 nodi", "pt": "Interruptor + variável · 4 nós", "ru": "Переключатель + переменная · 4 узла", "zh": "开关 + 变量 · 4 个节点",
      "ja": "スイッチ + 変数 · ノード4つ", "ar": "مفتاح + متغير · 4 عقد"},
     "on off allumer éteindre couper son musique case bouton switch toggle sound music encender apagar música schalter musik ton accendere spegnere musica ligar desligar música выключатель музыка звук 开关 音乐 声音 スイッチ 音楽 تشغيل إيقاف موسيقى"),
    ("faire-pause", "interface", "⏸",
     {"fr": "HUD + 2 boutons · 7 nœuds", "en": "HUD + 2 buttons · 7 nodes", "es": "HUD + 2 botones · 7 nodos", "de": "HUD + 2 Schaltflächen · 7 Knoten",
      "it": "HUD + 2 pulsanti · 7 nodi", "pt": "HUD + 2 botões · 7 nós", "ru": "HUD + 2 кнопки · 7 узлов", "zh": "HUD + 2 个按钮 · 7 个节点",
      "ja": "HUD + ボタン2つ · ノード7つ", "ar": "HUD + زران · 7 عقد"},
     "pause reprendre arrêter figer stop menu hud resume freeze pausa reanudar menú weiter anhalten riprendere continuar пауза продолжить меню 暂停 继续 菜单 ポーズ 再開 メニュー إيقاف استئناف قائمة"),
    ("faire-barre-vie", "score", "❤️",
     {"fr": "Variable + barre · 6 nœuds", "en": "Variable + bar · 6 nodes", "es": "Variable + barra · 6 nodos", "de": "Variable + Leiste · 6 Knoten",
      "it": "Variabile + barra · 6 nodi", "pt": "Variável + barra · 6 nós", "ru": "Переменная + полоска · 6 узлов", "zh": "变量 + 生命条 · 6 个节点",
      "ja": "変数 + バー · ノード6つ", "ar": "متغير + شريط · 6 عقد"},
     "vie vies santé points de vie pv dégâts barre progression perdre health life hp damage bar vida salud daño leben schaden vita danni vida dano здоровье жизнь урон 生命 血量 伤害 ライフ 体力 ダメージ صحة حياة ضرر"),
    ("faire-minuteur", "score", "⏱",
     {"fr": "Variable + texte · 5 nœuds", "en": "Variable + text · 5 nodes", "es": "Variable + texto · 5 nodos", "de": "Variable + Text · 5 Knoten",
      "it": "Variabile + testo · 5 nodi", "pt": "Variável + texto · 5 nós", "ru": "Переменная + текст · 5 узлов", "zh": "变量 + 文字 · 5 个节点",
      "ja": "変数 + テキスト · ノード5つ", "ar": "متغير + نص · 5 عقد"},
     "temps chrono chronomètre compte à rebours secondes timer countdown time seconds tiempo cuenta atrás zeit countdown sekunden tempo conto alla rovescia cronômetro время отсчёт секунды 时间 倒计时 秒 時間 カウントダウン 秒 وقت عد تنازلي ثواني"),
    ("faire-camera", "perso", "🎥",
     {"fr": "Caméra · 2 nœuds", "en": "Camera · 2 nodes", "es": "Cámara · 2 nodos", "de": "Kamera · 2 Knoten", "it": "Telecamera · 2 nodi", "pt": "Câmera · 2 nós", "ru": "Камера · 2 узла", "zh": "镜头 · 2 个节点", "ja": "カメラ · ノード2つ", "ar": "كاميرا · 2 عقد"},
     "caméra suivre suit défiler scrolling camera follow scroll niveau grand cámara seguir kamera folgen telecamera seguire câmera seguir камера следовать 镜头 跟随 摄像机 カメラ 追従 كاميرا تتبع"),
    ("faire-animations", "perso", "🏃",
     {"fr": "Comportement · aucun nœud", "en": "Behaviour · no node", "es": "Comportamiento · ningún nodo", "de": "Verhalten · kein Knoten", "it": "Comportamento · nessun nodo", "pt": "Comportamento · nenhum nó", "ru": "Поведение · без узлов", "zh": "行为 · 无需节点", "ja": "動き方 · ノードなし", "ar": "سلوك · بلا عقد"},
     "animation animations marche marcher courir saut sauter repos sprite walk run jump idle animación caminar animation laufen animazione camminare animação andar анимация ходьба прыжок 动画 走 跳 アニメ 歩く ジャンプ حركة متحركة مشي قفز"),
    ("faire-sauter-bouton", "perso", "🦘",
     {"fr": "Comportement + bouton · aucun nœud", "en": "Behaviour + button · no node", "es": "Comportamiento + botón · ningún nodo", "de": "Verhalten + Knopf · kein Knoten", "it": "Comportamento + pulsante · nessun nodo", "pt": "Comportamento + botão · nenhum nó", "ru": "Поведение + кнопка · без узлов", "zh": "行为 + 按钮 · 无需节点", "ja": "動き方 + ボタン · ノードなし", "ar": "سلوك + زر · بلا عقد"},
     "sauter saut bouton plateforme joystick jump button platformer saltar botón springen knopf saltare pulsante pular botão прыжок прыгать кнопка 跳 跳跃 按钮 ジャンプ ボタン قفز زر"),
    ("faire-patrouille", "ennemis", "↔️",
     {"fr": "Comportement · aucun nœud", "en": "Behaviour · no node", "es": "Comportamiento · ningún nodo", "de": "Verhalten · kein Knoten", "it": "Comportamento · nessun nodo", "pt": "Comportamento · nenhum nó", "ru": "Поведение · без узлов", "zh": "行为 · 无需节点", "ja": "動き方 · ノードなし", "ar": "سلوك · بلا عقد"},
     "ennemi patrouille aller retour va-et-vient demi-tour garde enemy patrol back forth enemigo patrulla gegner patrouille nemico pattuglia inimigo patrulha враг патруль 敌人 巡逻 来回 敵 パトロール عدو دورية"),
    ("faire-poursuite", "ennemis", "🏹",
     {"fr": "Ennemi + héros · 2 nœuds", "en": "Enemy + hero · 2 nodes", "es": "Enemigo + héroe · 2 nodos", "de": "Gegner + Held · 2 Knoten", "it": "Nemico + eroe · 2 nodi", "pt": "Inimigo + herói · 2 nós", "ru": "Враг + герой · 2 узла", "zh": "敌人 + 主角 · 2 个节点", "ja": "敵 + 主人公 · ノード2つ", "ar": "عدو + بطل · 2 عقد"},
     "ennemi poursuivre poursuite suivre chasser attraper enemy chase follow enemigo perseguir gegner verfolgen nemico inseguire inimigo perseguir враг преследовать 敌人 追赶 追逐 敵 追いかける عدو مطاردة"),
    ("faire-tirer", "ennemis", "🔫",
     {"fr": "Modèle + bouton · 2 nœuds", "en": "Model + button · 2 nodes", "es": "Modelo + botón · 2 nodos", "de": "Modell + Knopf · 2 Knoten", "it": "Modello + pulsante · 2 nodi", "pt": "Modelo + botão · 2 nós", "ru": "Образец + кнопка · 2 узла", "zh": "模型 + 按钮 · 2 个节点", "ja": "モデル + ボタン · ノード2つ", "ar": "نموذج + زر · 2 عقد"},
     "tirer tir balle projectile feu arme shoot bullet fire disparar bala fuego schießen kugel feuer sparare proiettile fuoco atirar bala fogo стрелять пуля огонь 射击 子弹 开火 撃つ 弾 発射 إطلاق رصاصة"),
    ("faire-bruitage", "sons", "🔔",
     {"fr": "Tag + son · 2 nœuds", "en": "Tag + sound · 2 nodes", "es": "Tag + sonido · 2 nodos", "de": "Tag + Geräusch · 2 Knoten", "it": "Tag + suono · 2 nodi", "pt": "Tag + som · 2 nós", "ru": "Тег + звук · 2 узла", "zh": "标签 + 声音 · 2 个节点", "ja": "タグ + 音 · ノード2つ", "ar": "وسم + صوت · 2 عقد"},
     "son bruitage effet sonore contact toucher pièce sound effect sfx touch coin sonido efecto geräusch soundeffekt suono effetto som efeito звук эффект касание 音效 声音 碰到 効果音 音 صوت مؤثر"),
    ("faire-musique", "sons", "🎵",
     {"fr": "Musique en boucle · 2 nœuds", "en": "Looping music · 2 nodes", "es": "Música en bucle · 2 nodos", "de": "Musik in Schleife · 2 Knoten", "it": "Musica in loop · 2 nodi", "pt": "Música em loop · 2 nós", "ru": "Музыка по кругу · 2 узла", "zh": "循环音乐 · 2 个节点", "ja": "ループ音楽 · ノード2つ", "ar": "موسيقى متكررة · 2 عقد"},
     "musique fond boucle ambiance bgm music background loop música fondo bucle musik hintergrund schleife musica sottofondo música fundo музыка фон цикл 音乐 背景 循环 音楽 BGM ループ موسيقى خلفية"),
    ("faire-sauvegarde", "sauvegarde", "💾",
     {"fr": "Fichier de sauvegarde · 7 nœuds", "en": "Save file · 7 nodes", "es": "Archivo de guardado · 7 nodos", "de": "Speicherdatei · 7 Knoten", "it": "File di salvataggio · 7 nodi", "pt": "Arquivo de salvamento · 7 nós", "ru": "Файл сохранения · 7 узлов", "zh": "存档文件 · 7 个节点", "ja": "セーブファイル · ノード7つ", "ar": "ملف حفظ · 7 عقد"},
     "sauvegarde sauvegarder garder score meilleur score record fermer rouvrir charger save load high score guardar cargar récord speichern laden highscore salvare caricare salvar carregar recorde сохранить загрузить рекорд 存档 保存 读取 最高分 セーブ ロード ハイスコア حفظ تحميل"),
]

BIENTOT = []   # (thème, icône, {langue: titre}) : fiche annoncée seulement

UI = {
    "fr": dict(titre="Comment faire ?", sous="Des fiches courtes pour Yop2D Next", cherche="Que veux-tu faire ? (curseur, score, menu…)", tout="Tout",
               bientot="Bientôt", aucune="Aucune fiche pour ce mot. Essaie un autre mot, ou demande sur Discord.", une="1 fiche trouvée", plusieurs="{n} fiches trouvées",
               note="Tape un mot dans la case : seules les fiches qui correspondent restent.", meta="Fiches courtes « Comment faire » pour Yop2D Next, sans code : curseur, score, changer de scène… avec recherche.",
               guides="Tous les guides"),
    "en": dict(titre="How do I…?", sous="Short recipes for Yop2D Next", cherche="What do you want to do? (slider, score, menu…)", tout="All",
               bientot="Coming soon", aucune="No recipe for this word. Try another word, or ask on Discord.", une="1 recipe found", plusieurs="{n} recipes found",
               note="Type a word in the box: only the matching recipes stay.", meta="Short no-code “How do I” recipes for Yop2D Next: slider, score, change scene… with search.",
               guides="All guides"),
    "es": dict(titre="¿Cómo se hace?", sous="Fichas cortas para Yop2D Next", cherche="¿Qué quieres hacer? (control, puntos, menú…)", tout="Todo",
               bientot="Pronto", aucune="Ninguna ficha para esta palabra. Prueba otra, o pregunta en Discord.", une="1 ficha encontrada", plusieurs="{n} fichas encontradas",
               note="Escribe una palabra en la casilla: solo quedan las fichas que coinciden.", meta="Fichas cortas «¿Cómo se hace?» para Yop2D Next, sin código: control deslizante, puntos, cambiar de escena… con búsqueda.",
               guides="Todas las guías"),
    "de": dict(titre="Wie geht das?", sous="Kurze Anleitungen für Yop2D Next", cherche="Was möchtest du machen? (Regler, Punkte, Menü…)", tout="Alle",
               bientot="Bald", aucune="Keine Anleitung zu diesem Wort. Versuch ein anderes oder frag auf Discord.", une="1 Anleitung gefunden", plusieurs="{n} Anleitungen gefunden",
               note="Schreib ein Wort ins Feld: nur passende Anleitungen bleiben.", meta="Kurze „Wie geht das?“-Anleitungen für Yop2D Next ohne Code: Schieberegler, Punkte, Szenenwechsel… mit Suche.",
               guides="Alle Anleitungen"),
    "it": dict(titre="Come si fa?", sous="Schede brevi per Yop2D Next", cherche="Cosa vuoi fare? (cursore, punteggio, menu…)", tout="Tutto",
               bientot="Presto", aucune="Nessuna scheda per questa parola. Provane un'altra o chiedi su Discord.", une="1 scheda trovata", plusieurs="{n} schede trovate",
               note="Scrivi una parola nella casella: restano solo le schede che corrispondono.", meta="Schede brevi «Come si fa?» per Yop2D Next, senza codice: cursore, punteggio, cambiare scena… con ricerca.",
               guides="Tutte le guide"),
    "pt": dict(titre="Como fazer?", sous="Fichas curtas para o Yop2D Next", cherche="O que você quer fazer? (controle, pontos, menu…)", tout="Tudo",
               bientot="Em breve", aucune="Nenhuma ficha para esta palavra. Tente outra ou pergunte no Discord.", une="1 ficha encontrada", plusieurs="{n} fichas encontradas",
               note="Digite uma palavra na caixa: só ficam as fichas que combinam.", meta="Fichas curtas «Como fazer?» para o Yop2D Next, sem código: controle deslizante, pontos, mudar de cena… com busca.",
               guides="Todos os guias"),
    "ru": dict(titre="Как сделать?", sous="Короткие инструкции для Yop2D Next", cherche="Что ты хочешь сделать? (ползунок, счёт, меню…)", tout="Все",
               bientot="Скоро", aucune="Нет инструкций по этому слову. Попробуй другое или спроси в Discord.", une="Найдена 1 инструкция", plusieurs="Найдено инструкций: {n}",
               note="Напиши слово в поле: останутся только подходящие инструкции.", meta="Короткие инструкции «Как сделать?» для Yop2D Next без кода: ползунок, счёт, смена сцены… с поиском.",
               guides="Все руководства"),
    "zh": dict(titre="怎么做？", sous="Yop2D Next 简短教程", cherche="你想做什么？（滑块、分数、菜单……）", tout="全部",
               bientot="即将推出", aucune="没有找到这个词的教程。换个词试试，或在 Discord 上提问。", une="找到 1 个教程", plusieurs="找到 {n} 个教程",
               note="在框里输入一个词：只留下相关的教程。", meta="Yop2D Next 的简短「怎么做」教程，无需代码：滑块、分数、切换场景……可搜索。",
               guides="所有指南"),
    "ja": dict(titre="どうやるの？", sous="Yop2D Next のかんたんレシピ", cherche="何をしたい？（スライダー、スコア、メニュー…）", tout="すべて",
               bientot="準備中", aucune="この言葉のレシピはありません。別の言葉をためすか、Discord で聞いてね。", une="1 件見つかりました", plusieurs="{n} 件見つかりました",
               note="欄に言葉を入れると、合うレシピだけが残ります。", meta="Yop2D Next の「どうやるの？」かんたんレシピ（コードなし）：スライダー、スコア、シーン切り替え…検索つき。",
               guides="すべてのガイド"),
    "ar": dict(titre="كيف أفعل؟", sous="بطاقات قصيرة لـ Yop2D Next", cherche="ماذا تريد أن تفعل؟ (منزلق، نقاط، قائمة…)", tout="الكل",
               bientot="قريبًا", aucune="لا توجد بطاقة لهذه الكلمة. جرّب كلمة أخرى أو اسأل على Discord.", une="بطاقة واحدة", plusieurs="{n} بطاقات",
               note="اكتب كلمة في الخانة: تبقى البطاقات المطابقة فقط.", meta="بطاقات قصيرة «كيف أفعل؟» لـ Yop2D Next بلا برمجة: منزلق، نقاط، تغيير المشهد… مع بحث.",
               guides="كل الأدلة"),
}

CSS = """
:root{--fond:#121821;--carte:#1e2635;--bord:#2e3a52;--texte:#e8ecf2;--gris:#9aa6b8;--neon:#4cc9f0;--or:#f2c46b}
@media (prefers-color-scheme:light){:root:not([data-theme="dark"]){--fond:#f4f6fa;--carte:#fff;--bord:#d6dce8;--texte:#1b2230;--gris:#5b6578;--neon:#0f7fae;--or:#9a6a00}}
*{box-sizing:border-box}body{margin:0;background:var(--fond);color:var(--texte);font-family:Inter,system-ui,sans-serif;line-height:1.45}
header{background:var(--carte);border-bottom:1px solid var(--bord);padding:18px 16px 16px}
.w{max-width:720px;margin:0 auto}a{color:var(--neon)}header a{text-decoration:none;font-size:15px}
h1{font-size:26px;margin:8px 0 2px}.sous{color:var(--gris);margin:0 0 14px}
.cherche{width:100%;font-size:18px;padding:13px 14px 13px 44px;border-radius:14px;border:2px solid var(--neon);background:var(--fond);color:var(--texte);
 background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='22' height='22' viewBox='0 0 24 24' fill='none' stroke='%239aa6b8' stroke-width='2.4'%3E%3Ccircle cx='11' cy='11' r='7'/%3E%3Cpath d='M20 20l-4-4'/%3E%3C/svg%3E");
 background-repeat:no-repeat;background-position:14px center}
html[dir="rtl"] .cherche{padding:13px 44px 13px 14px;background-position:calc(100% - 14px) center}
.chips{display:flex;gap:8px;overflow-x:auto;padding:14px 16px 4px;scrollbar-width:none}.chips::-webkit-scrollbar{display:none}
.chip{white-space:nowrap;border:1px solid var(--bord);border-radius:20px;padding:8px 14px;font-size:15px;color:var(--texte);background:var(--carte);cursor:pointer;font-family:inherit}
.chip.on{border-color:var(--neon);color:var(--neon)}
main{padding:0 16px 30px}.sec{color:var(--or);font-weight:700;margin:18px 0 6px;font-size:16px}
.carte{display:flex;align-items:center;gap:12px;margin:8px 0;background:var(--carte);border:1px solid var(--bord);border-radius:14px;padding:13px 14px;
 color:var(--texte);text-decoration:none}.carte:hover{border-color:var(--neon)}
.ic{width:40px;height:40px;border-radius:10px;display:flex;align-items:center;justify-content:center;font-size:21px;flex:none;background:var(--fond)}
.carte b{font-size:16px;display:block}.carte small{color:var(--gris);font-size:13px}.fl{margin-inline-start:auto;color:var(--gris);font-size:22px}
.carte.bientot{opacity:.55}.compte,.note{color:var(--gris);font-size:14px;text-align:center;margin:16px 0}
footer{color:var(--gris);font-size:14px;text-align:center;padding:20px 16px;border-top:1px solid var(--bord)}
"""


def lien_fiche(fiche, langue):
    return f"{fiche}.html"


def page(langue):
    ui = UI[langue]
    base = "" if langue == "fr" else "../"
    accueil = f"{base}../fr/index.html" if langue == "fr" else (f"{base}../index.html" if langue == "en" else f"{base}../{langue}/index.html")
    cartes = {t: [] for t in THEMES}
    for fiche, theme, ic, resume, mots in FICHES:
        src = json.load(open(os.path.join(RACINE, "guides", "source", fiche, f"{langue}.json"), encoding="utf-8"))
        titre = src["carte"][0]
        cherche = " ".join([titre, src["h1"], resume[langue], mots]).lower()
        cartes[theme].append(f'<a class="carte" href="{lien_fiche(fiche, langue)}" data-theme="{theme}" data-mots="{html.escape(cherche)}">'
                             f'<span class="ic">{ic}</span><span><b>{html.escape(titre)}</b><small>{html.escape(resume[langue])}</small></span>'
                             f'<span class="fl">{"‹" if langue == "ar" else "›"}</span></a>')
    for theme, ic, titres in BIENTOT:
        t = titres[langue]
        cartes[theme].append(f'<div class="carte bientot" data-theme="{theme}" data-mots="{html.escape(t.lower())}">'
                             f'<span class="ic">{ic}</span><span><b>{html.escape(t)}</b><small>{ui["bientot"]}</small></span></div>')
    corps = "".join(f'<section data-theme="{t}"><div class="sec">{THEMES[t][0]} {THEMES[t][1][langue]}</div>' + "".join(c) + "</section>"
                    for t, c in cartes.items())
    chips = f'<button class="chip on" data-t="">{ui["tout"]}</button>' + "".join(
        f'<button class="chip" data-t="{t}">{v[0]} {v[1][langue]}</button>' for t, v in THEMES.items())
    url = SITE + (f"guides/comment-faire.html" if langue == "fr" else f"guides/{langue}/comment-faire.html")
    alternates = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}guides/{"" if l == "fr" else l + "/"}comment-faire.html">' for l in LANGUES)
    script = """
const q=document.getElementById('q'),cartes=[...document.querySelectorAll('.carte')],secs=[...document.querySelectorAll('section')],
 chips=[...document.querySelectorAll('.chip')],compte=document.getElementById('compte');let theme='';
const sans=s=>s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase();
function maj(){const mots=sans(q.value.trim()).split(/\\s+/).filter(Boolean);let n=0;
 cartes.forEach(c=>{const ok=(!theme||c.dataset.theme===theme)&&mots.every(m=>sans(c.dataset.mots).includes(m));c.style.display=ok?'':'none';if(ok&&!c.classList.contains('bientot'))n++});
 secs.forEach(s=>s.style.display=[...s.querySelectorAll('.carte')].some(c=>c.style.display!=='none')?'':'none');
 compte.textContent=mots.length?(n===0?AUCUNE:(n===1?UNE:PLUSIEURS.replace('{n}',n))):'';}
q.addEventListener('input',maj);chips.forEach(b=>b.addEventListener('click',()=>{chips.forEach(x=>x.classList.remove('on'));b.classList.add('on');theme=b.dataset.t;maj()}));
"""
    script = (f"const AUCUNE={json.dumps(ui['aucune'])},UNE={json.dumps(ui['une'])},PLUSIEURS={json.dumps(ui['plusieurs'])};" + script)
    return f"""<!doctype html>
<html lang="{langue}"{' dir="rtl"' if langue == "ar" else ''}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(ui["titre"])} | Yop2D Next</title>
<meta name="description" content="{html.escape(ui["meta"])}">
<link rel="canonical" href="{url}">
{alternates}
<style>{CSS}</style>
</head>
<body>
<header><div class="w">
<a href="{accueil}">{"→" if langue == "ar" else "←"} Yop2D</a> · <a href="index.html">{ui["guides"]}</a>
<h1>{html.escape(ui["titre"])}</h1>
<p class="sous">{html.escape(ui["sous"])}</p>
<input id="q" class="cherche" type="search" placeholder="{html.escape(ui["cherche"])}" autocomplete="off" aria-label="{html.escape(ui["cherche"])}">
</div></header>
<div class="w"><nav class="chips">{chips}</nav>
<main>{corps}
<p id="compte" class="compte" aria-live="polite"></p>
<p class="note">{html.escape(ui["note"])}</p>
</main></div>
<footer>Yop2D · <a href="{accueil}">zinzin66.github.io/Yop2d-web</a></footer>
<script>{script}</script>
</body>
</html>
"""


def main():
    for l in LANGUES:
        chemin = os.path.join(RACINE, "guides", "comment-faire.html" if l == "fr" else os.path.join(l, "comment-faire.html"))
        with open(chemin, "w", encoding="utf-8") as f:
            f.write(page(l))
    print("comment-faire : 10 pages")


if __name__ == "__main__":
    main()
