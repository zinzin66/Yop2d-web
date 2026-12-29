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
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from generer_guides import FICHE_NEXT, lien_yopnext   # bandeau « écrit pour Yop2D Next, remplacée par YopNext, le successeur de Yop2D » (25/12/2026)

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
    "objets": ("🧩", {"fr": "Objets", "en": "Objects", "es": "Objetos", "de": "Objekte", "it": "Oggetti", "pt": "Objetos",
                     "ru": "Объекты", "zh": "对象", "ja": "オブジェクト", "ar": "الكائنات"}),
    "dialogues": ("💬", {"fr": "Dialogues", "en": "Dialogues", "es": "Diálogos", "de": "Dialoge", "it": "Dialoghi", "pt": "Diálogos",
                        "ru": "Диалоги", "zh": "对话", "ja": "会話", "ar": "الحوارات"}),
    "effets": ("✨", {"fr": "Effets", "en": "Effects", "es": "Efectos", "de": "Effekte", "it": "Effetti", "pt": "Efeitos",
                     "ru": "Эффекты", "zh": "特效", "ja": "エフェクト", "ar": "المؤثرات"}),
    "partager": ("📱", {"fr": "Partager son jeu", "en": "Sharing your game", "es": "Compartir tu juego", "de": "Dein Spiel teilen", "it": "Condividere il gioco",
                       "pt": "Compartilhar o jogo", "ru": "Поделиться игрой", "zh": "分享游戏", "ja": "ゲームを共有", "ar": "مشاركة لعبتك"}),
    "blueprint": ("🧠", {"fr": "Nœuds", "en": "Nodes", "es": "Nodos", "de": "Knoten", "it": "Nodi", "pt": "Nós",
                        "ru": "Узлы", "zh": "节点", "ja": "ノード", "ar": "العقد"}),
    "images": ("🎨", {"fr": "Images et animations", "en": "Images and animations", "es": "Imágenes y animaciones", "de": "Bilder und Animationen",
                     "it": "Immagini e animazioni", "pt": "Imagens e animações", "ru": "Картинки и анимации", "zh": "图片和动画", "ja": "画像とアニメ",
                     "ar": "الصور والرسوم المتحركة"}),
    "physique": ("🪨", {"fr": "Physique", "en": "Physics", "es": "Física", "de": "Physik", "it": "Fisica", "pt": "Física",
                       "ru": "Физика", "zh": "物理", "ja": "物理", "ar": "الفيزياء"}),
    "3d": ("🧊", {"fr": "3D", "en": "3D", "es": "3D", "de": "3D", "it": "3D", "pt": "3D", "ru": "3D", "zh": "3D", "ja": "3D", "ar": "ثلاثي الأبعاد"}),
    "puzzles": ("🃏", {"fr": "Puzzles et tour par tour", "en": "Puzzles and turn-based", "es": "Puzles y por turnos", "de": "Rätsel und Runden",
                      "it": "Puzzle e a turni", "pt": "Quebra-cabeças e turnos", "ru": "Головоломки и пошаговые", "zh": "益智和回合制",
                      "ja": "パズルとターン制", "ar": "الألغاز والأدوار"}),
    "donnees": ("📊", {"fr": "Données", "en": "Data", "es": "Datos", "de": "Daten", "it": "Dati", "pt": "Dados",
                      "ru": "Данные", "zh": "数据", "ja": "データ", "ar": "البيانات"}),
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
    ("faire-hauteur-saut", "perso", "📏",
     {"fr": "Comportement · aucun nœud", "en": "Behaviour · no node", "es": "Comportamiento · ningún nodo", "de": "Verhalten · kein Knoten", "it": "Comportamento · nessun nodo", "pt": "Comportamento · nenhum nó", "ru": "Поведение · без узлов", "zh": "行为 · 无需节点", "ja": "動き方 · ノードなし", "ar": "سلوك · بلا عقد"},
     "hauteur saut sauter plus haut moins haut force du saut jump height higher jump strength jump force altura salto saltar más alto sprunghöhe höher springen sprungkraft altezza salto saltare più in alto altura do pulo pular mais alto высота прыжка прыгать выше сила прыжка 跳跃高度 跳得更高 跳跃力度 ジャンプの高さ 高くジャンプ ارتفاع القفزة قفز أعلى"),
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
    ("faire-gagner", "score", "🏁",
     {"fr": "Tag + variable · 5 nœuds", "en": "Tag + variable · 5 nodes", "es": "Tag + variable · 5 nodos", "de": "Tag + Variable · 5 Knoten", "it": "Tag + variabile · 5 nodi", "pt": "Tag + variável · 5 nós", "ru": "Тег + переменная · 5 узлов", "zh": "标签 + 变量 · 5 个节点", "ja": "タグ + 変数 · ノード5つ", "ar": "وسم + متغير · 5 عقد"},
     "gagner victoire bravo fin ramasser toutes pièces niveau fini win victory collect all coins end ganar victoria gewinnen sieg vincere vittoria ganhar vitória победа выиграть 胜利 赢 勝利 クリア فوز"),
    ("faire-perdre", "score", "💀",
     {"fr": "Deux scènes · 2 nœuds", "en": "Two scenes · 2 nodes", "es": "Dos escenas · 2 nodos", "de": "Zwei Szenen · 2 Knoten", "it": "Due scene · 2 nodi", "pt": "Duas cenas · 2 nós", "ru": "Две сцены · 2 узла", "zh": "两个场景 · 2 个节点", "ja": "シーン2つ · ノード2つ", "ar": "مشهدان · 2 عقد"},
     "perdre perdu game over défaite fin rejouer recommencer lose lost play again perder derrota verlieren perdere perder проиграть поражение 失败 输 ゲームオーバー 負け خسارة"),
    ("faire-vies", "score", "💗",
     {"fr": "Variable + clignoter · 6 nœuds", "en": "Variable + blink · 6 nodes", "es": "Variable + parpadeo · 6 nodos", "de": "Variable + Blinken · 6 Knoten", "it": "Variabile + lampeggio · 6 nodi", "pt": "Variável + piscar · 6 nós", "ru": "Переменная + мигание · 6 узлов", "zh": "变量 + 闪烁 · 6 个节点", "ja": "変数 + 点滅 · ノード6つ", "ar": "متغير + وميض · 6 عقد"},
     "vies vie 3 vies cœurs touché invincible clignoter lives hearts hit blink vidas corazones leben herzen vite cuori vidas corações жизни сердца 生命 命 ライフ 残機 أرواح"),
    ("faire-niveau-suivant", "scenes", "🚪",
     {"fr": "Deux scènes · 2 nœuds", "en": "Two scenes · 2 nodes", "es": "Dos escenas · 2 nodos", "de": "Zwei Szenen · 2 Knoten", "it": "Due scene · 2 nodi", "pt": "Duas cenas · 2 nós", "ru": "Две сцены · 2 узла", "zh": "两个场景 · 2 个节点", "ja": "シーン2つ · ノード2つ", "ar": "مشهدان · 2 عقد"},
     "niveau suivant level 2 porte sortie next level door exit nivel siguiente nächstes level livello successivo próximo nível следующий уровень 下一关 关卡 次のステージ المستوى التالي"),
    ("faire-apparitions", "ennemis", "🐣",
     {"fr": "Modèle + copies · 3 nœuds", "en": "Model + copies · 3 nodes", "es": "Modelo + copias · 3 nodos", "de": "Modell + Kopien · 3 Knoten", "it": "Modello + copie · 3 nodi", "pt": "Modelo + cópias · 3 nós", "ru": "Образец + копии · 3 узла", "zh": "模型 + 复制 · 3 个节点", "ja": "モデル + コピー · ノード3つ", "ar": "نموذج + نسخ · 3 عقد"},
     "apparaître apparition spawn vague ennemis copie cloner toutes les secondes spawner wave aparecer oleada erscheinen welle comparire ondata aparecer onda появление волна 生成 刷怪 出現 ظهور"),
    ("faire-fleches", "perso", "⬅️",
     {"fr": "Comportement + 3 boutons · aucun nœud", "en": "Behaviour + 3 buttons · no node", "es": "Comportamiento + 3 botones · ningún nodo", "de": "Verhalten + 3 Knöpfe · kein Knoten", "it": "Comportamento + 3 pulsanti · nessun nodo", "pt": "Comportamento + 3 botões · nenhum nó", "ru": "Поведение + 3 кнопки · без узлов", "zh": "行为 + 3 个按钮 · 无需节点", "ja": "動き方 + ボタン3つ · ノードなし", "ar": "سلوك + 3 أزرار · بلا عقد"},
     "flèches boutons gauche droite sauter sans joystick arrows buttons left right flechas botones pfeile knöpfe frecce pulsanti setas botões стрелки кнопки 方向键 按钮 矢印 ボタン أسهم أزرار"),
    ("faire-garder-ecran", "perso", "🔲",
     {"fr": "À chaque image · 2 nœuds", "en": "Every frame · 2 nodes", "es": "En cada imagen · 2 nodos", "de": "Bei jedem Bild · 2 Knoten", "it": "A ogni fotogramma · 2 nodi", "pt": "A cada quadro · 2 nós", "ru": "Каждый кадр · 2 узла", "zh": "每一帧 · 2 个节点", "ja": "毎フレーム · ノード2つ", "ar": "كل إطار · 2 عقد"},
     "bord écran sortir rester dans l'écran limite edge screen stay inside borde pantalla rand bildschirm bordo schermo borda tela край экрана 屏幕边缘 画面の端 حافة الشاشة"),
    ("faire-vue-dessus", "perso", "🧭",
     {"fr": "Comportement · aucun nœud", "en": "Behaviour · no node", "es": "Comportamiento · ningún nodo", "de": "Verhalten · kein Knoten", "it": "Comportamento · nessun nodo", "pt": "Comportamento · nenhum nó", "ru": "Поведение · без узлов", "zh": "行为 · 无需节点", "ja": "動き方 · ノードなし", "ar": "سلوك · بلا عقد"},
     "vue de dessus top-down zelda 4 directions rpg aventure vista cenital draufsicht vista dall'alto visão de cima вид сверху 俯视 見下ろし من الأعلى"),
    ("faire-cle-porte", "objets", "🔑",
     {"fr": "Tag + variable · 5 nœuds", "en": "Tag + variable · 5 nodes", "es": "Tag + variable · 5 nodos", "de": "Tag + Variable · 5 Knoten", "it": "Tag + variabile · 5 nodi", "pt": "Tag + variável · 5 nós", "ru": "Тег + переменная · 5 узлов", "zh": "标签 + 变量 · 5 个节点", "ja": "タグ + 変数 · ノード5つ", "ar": "وسم + متغير · 5 عقد"},
     "clé porte ouvrir verrou inventaire key door open lock llave puerta schlüssel tür chiave porta chave porta ключ дверь 钥匙 门 鍵 ドア مفتاح باب"),
    ("faire-glisser", "objets", "👆",
     {"fr": "Une case à cocher · aucun nœud", "en": "One checkbox · no node", "es": "Una casilla · ningún nodo", "de": "Ein Häkchen · kein Knoten", "it": "Una casella · nessun nodo", "pt": "Uma caixa · nenhum nó", "ru": "Одна галочка · без узлов", "zh": "一个勾选框 · 无需节点", "ja": "チェック1つ · ノードなし", "ar": "خانة واحدة · بلا عقد"},
     "glisser déplacer doigt drag drop puzzle bouger arrastrar ziehen trascinare arrastar перетащить 拖动 ドラッグ سحب"),
    ("faire-plateforme-mobile", "objets", "🛗",
     {"fr": "Comportement · aucun nœud", "en": "Behaviour · no node", "es": "Comportamiento · ningún nodo", "de": "Verhalten · kein Knoten", "it": "Comportamento · nessun nodo", "pt": "Comportamento · nenhum nó", "ru": "Поведение · без узлов", "zh": "行为 · 无需节点", "ja": "動き方 · ノードなし", "ar": "سلوك · بلا عقد"},
     "plateforme mobile bouge ascenseur va-et-vient moving platform lift elevator plataforma móvil plattform aufzug piattaforma mobile elevador движущаяся платформа лифт 移动平台 电梯 動く足場 منصة متحركة"),
    ("faire-chute", "objets", "📦",
     {"fr": "Comportement · aucun nœud", "en": "Behaviour · no node", "es": "Comportamiento · ningún nodo", "de": "Verhalten · kein Knoten", "it": "Comportamento · nessun nodo", "pt": "Comportamento · nenhum nó", "ru": "Поведение · без узлов", "zh": "行为 · 无需节点", "ja": "動き方 · ノードなし", "ar": "سلوك · بلا عقد"},
     "tomber chute gravité rebondir caisse fall gravity bounce caer gravedad fallen schwerkraft cadere gravità cair gravidade падать гравитация 掉落 重力 落ちる 重力 سقوط جاذبية"),
    ("faire-cacher-montrer", "objets", "👁",
     {"fr": "Deux boutons · 2 nœuds", "en": "Two buttons · 2 nodes", "es": "Dos botones · 2 nodos", "de": "Zwei Knöpfe · 2 Knoten", "it": "Due pulsanti · 2 nodi", "pt": "Dois botões · 2 nós", "ru": "Две кнопки · 2 узла", "zh": "两个按钮 · 2 个节点", "ja": "ボタン2つ · ノード2つ", "ar": "زران · 2 عقد"},
     "cacher montrer visible invisible disparaître apparaître hide show ocultar mostrar verstecken zeigen nascondere mostrare esconder mostrar скрыть показать 隐藏 显示 隠す 表示 إخفاء إظهار"),
    ("faire-parler", "dialogues", "🗨️",
     {"fr": "Boîte de dialogue · 3 nœuds", "en": "Dialogue box · 3 nodes", "es": "Cuadro de diálogo · 3 nodos", "de": "Dialogfeld · 3 Knoten", "it": "Riquadro di dialogo · 3 nodi", "pt": "Caixa de diálogo · 3 nós", "ru": "Окно диалога · 3 узла", "zh": "对话框 · 3 个节点", "ja": "会話ボックス · ノード3つ", "ar": "مربع حوار · 3 عقد"},
     "parler dialogue bulle pnj personnage phrase talk speech npc hablar diálogo sprechen dialog parlare dialogo falar diálogo говорить диалог 说话 对话 話す 会話 حوار كلام"),
    ("faire-question", "dialogues", "❓",
     {"fr": "Question + réponses · 3 nœuds", "en": "Question + answers · 3 nodes", "es": "Pregunta + respuestas · 3 nodos", "de": "Frage + Antworten · 3 Knoten", "it": "Domanda + risposte · 3 nodi", "pt": "Pergunta + respostas · 3 nós", "ru": "Вопрос + ответы · 3 узла", "zh": "问题 + 回答 · 3 个节点", "ja": "質問 + 答え · ノード3つ", "ar": "سؤال + أجوبة · 3 عقد"},
     "question réponse choix oui non histoire visual novel answer choice pregunta respuesta frage antwort domanda risposta pergunta resposta вопрос ответ выбор 问题 选择 質問 選択 سؤال اختيار"),
    ("faire-langues", "dialogues", "🌐",
     {"fr": "Lignes [en] [es]… · 2 nœuds", "en": "[en] [es]… lines · 2 nodes", "es": "Líneas [en] [fr]… · 2 nodos", "de": "Zeilen [en] [fr]… · 2 Knoten", "it": "Righe [en] [fr]… · 2 nodi", "pt": "Linhas [en] [fr]… · 2 nós", "ru": "Строки [en] [fr]… · 2 узла", "zh": "[en] [fr]… 行 · 2 个节点", "ja": "[en] [fr]… の行 · ノード2つ", "ar": "أسطر [en] [fr]… · 2 عقد"},
     "langues traduction anglais espagnol multilingue translate languages idiomas traducción sprachen übersetzung lingue traduzione idiomas tradução языки перевод 语言 翻译 言語 翻訳 لغات ترجمة"),
    ("faire-ecran-titre", "scenes", "🏠",
     {"fr": "Scène de départ ★ · 2 nœuds", "en": "Starting scene ★ · 2 nodes", "es": "Escena inicial ★ · 2 nodos", "de": "Startszene ★ · 2 Knoten", "it": "Scena iniziale ★ · 2 nodi", "pt": "Cena inicial ★ · 2 nós", "ru": "Стартовая сцена ★ · 2 узла", "zh": "起始场景 ★ · 2 个节点", "ja": "最初のシーン ★ · ノード2つ", "ar": "مشهد البداية ★ · 2 عقد"},
     "écran titre accueil menu principal démarrage title screen main menu start pantalla de título titelbild schermata titolo tela de título титульный экран 标题画面 主菜单 タイトル画面 شاشة العنوان"),
    ("faire-transition", "scenes", "🌀",
     {"fr": "Rond, rideau… · 2 nœuds", "en": "Circle, curtain… · 2 nodes", "es": "Círculo, telón… · 2 nodos", "de": "Kreis, Vorhang… · 2 Knoten", "it": "Cerchio, sipario… · 2 nodi", "pt": "Círculo, cortina… · 2 nós", "ru": "Круг, занавес… · 2 узла", "zh": "圆形、幕布… · 2 个节点", "ja": "まる、カーテン… · ノード2つ", "ar": "دائرة، ستارة… · 2 عقد"},
     "transition fondu passage scène rond rideau fade transición übergang transizione transição переход 转场 过渡 トランジション انتقال"),
    ("faire-reglages", "scenes", "⚙️",
     {"fr": "Scène + interrupteur · 4 nœuds", "en": "Scene + switch · 4 nodes", "es": "Escena + interruptor · 4 nodos", "de": "Szene + Schalter · 4 Knoten", "it": "Scena + interruttore · 4 nodi", "pt": "Cena + interruptor · 4 nós", "ru": "Сцена + переключатель · 4 узла", "zh": "场景 + 开关 · 4 个节点", "ja": "シーン + スイッチ · ノード4つ", "ar": "مشهد + مفتاح · 4 عقد"},
     "réglages options paramètres son musique volume settings options ajustes einstellungen impostazioni configurações настройки 设置 設定 إعدادات"),
    ("faire-explosion", "effets", "💥",
     {"fr": "Particules · 3 nœuds", "en": "Particles · 3 nodes", "es": "Partículas · 3 nodos", "de": "Partikel · 3 Knoten", "it": "Particelle · 3 nodi", "pt": "Partículas · 3 nós", "ru": "Частицы · 3 узла", "zh": "粒子 · 3 个节点", "ja": "パーティクル · ノード3つ", "ar": "جسيمات · 3 عقد"},
     "explosion exploser particules boum détruire explode particles explosión partículas explosion partikel esplosione particelle explosão partículas взрыв частицы 爆炸 粒子 爆発 انفجار"),
    ("faire-trembler", "effets", "📳",
     {"fr": "Caméra · 2 nœuds", "en": "Camera · 2 nodes", "es": "Cámara · 2 nodos", "de": "Kamera · 2 Knoten", "it": "Telecamera · 2 nodi", "pt": "Câmera · 2 nós", "ru": "Камера · 2 узла", "zh": "镜头 · 2 个节点", "ja": "カメラ · ノード2つ", "ar": "كاميرا · 2 عقد"},
     "trembler secouer écran choc caméra shake screen temblar sacudir wackeln schütteln tremare scuotere tremer sacudir трясти экран 震动 屏幕 画面 揺れ اهتزاز"),
    ("faire-nuit-lampe", "effets", "🔦",
     {"fr": "Obscurité + lumière · 3 nœuds", "en": "Darkness + light · 3 nodes", "es": "Oscuridad + luz · 3 nodos", "de": "Dunkelheit + Licht · 3 Knoten", "it": "Buio + luce · 3 nodi", "pt": "Escuridão + luz · 3 nós", "ru": "Темнота + свет · 3 узла", "zh": "黑暗 + 光 · 3 个节点", "ja": "暗さ + 光 · ノード3つ", "ar": "ظلام + ضوء · 3 عقد"},
     "nuit sombre lumière lampe torche obscurité night dark light lamp torch noche luz linterna nacht licht lampe notte luce lampada noite luz lanterna ночь свет фонарь 夜晚 灯光 夜 ライト ليل ضوء مصباح"),
    ("faire-apk", "partager", "📲",
     {"fr": "Menu → Créer le jeu · aucun nœud", "en": "Menu → Create the game · no node", "es": "Menú → Crear el juego · ningún nodo", "de": "Menü → Spiel erstellen · kein Knoten", "it": "Menu → Crea il gioco · nessun nodo", "pt": "Menu → Criar o jogo · nenhum nó", "ru": "Меню → Создать игру · без узлов", "zh": "菜单 → 创建游戏 · 无需节点", "ja": "メニュー → ゲームを作る · ノードなし", "ar": "القائمة ← إنشاء اللعبة · بلا عقد"},
     "apk installer téléphone application android exporter créer le jeu install phone app export instalar teléfono installieren handy installare telefono instalar celular установить телефон 安装 手机 インストール تثبيت هاتف"),
    ("faire-jeu-web", "partager", "🌍",
     {"fr": "Un fichier .html · aucun nœud", "en": "One .html file · no node", "es": "Un archivo .html · ningún nodo", "de": "Eine .html-Datei · kein Knoten", "it": "Un file .html · nessun nodo", "pt": "Um arquivo .html · nenhum nó", "ru": "Один файл .html · без узлов", "zh": "一个 .html 文件 · 无需节点", "ja": ".html ファイル1つ · ノードなし", "ar": "ملف .html واحد · بلا عقد"},
     "web html navigateur itch.io partager lien chrome browser share navegador compartir browser teilen condividere compartilhar браузер поделиться 网页 浏览器 分享 ブラウザ 共有 متصفح مشاركة"),
    ("faire-icone", "partager", "🖼",
     {"fr": "Nom, icône, version · aucun nœud", "en": "Name, icon, version · no node", "es": "Nombre, icono, versión · ningún nodo", "de": "Name, Symbol, Version · kein Knoten", "it": "Nome, icona, versione · nessun nodo", "pt": "Nome, ícone, versão · nenhum nó", "ru": "Имя, значок, версия · без узлов", "zh": "名称、图标、版本 · 无需节点", "ja": "名前・アイコン・バージョン · ノードなし", "ar": "الاسم، الأيقونة، الإصدار · بلا عقد"},
     "icône nom version application logo icon name app icono nombre symbol name icona nome ícone nome значок имя 图标 名称 アイコン 名前 أيقونة اسم"),
    ("faire-tableau-produits", "donnees", "📋",
     {"fr": "Tableau de données · 8 nœuds", "en": "Data table · 8 nodes", "es": "Tabla de datos · 8 nodos", "de": "Datentabelle · 8 Knoten", "it": "Tabella dati · 8 nodi", "pt": "Tabela de dados · 8 nós", "ru": "Таблица данных · 8 узлов", "zh": "数据表 · 8 个节点", "ja": "データ表 · ノード8つ", "ar": "جدول بيانات · 8 عقد"},
     "tableau tableaux données liste produits magasin boutique inventaire prix stock simulation array arrays list table data products shop store inventory price tabla datos lista productos tienda precio tabelle daten liste produkte laden preis tabella dati lista prodotti negozio prezzo tabela dados lista produtos loja preço таблица данные список товары магазин цена 数据表 数组 列表 商品 商店 价格 库存 データ表 配列 リスト 商品 お店 値段 在庫 جدول بيانات قائمة منتجات متجر سعر مخزون"),
    ("faire-bord-a-bord", "objets", "🧱",
     {"fr": "Taille et position · aucun nœud", "en": "Size and position · no node", "es": "Tamaño y posición · ningún nodo", "de": "Größe und Position · kein Knoten", "it": "Dimensione e posizione · nessun nodo", "pt": "Tamanho e posição · nenhum nó", "ru": "Размер и позиция · без узлов", "zh": "大小和位置 · 无需节点", "ja": "大きさと位置 · ノードなし", "ar": "الحجم والموضع · بلا عقد"},
     "coller bord à bord côte à côte aligner chevauchent chevauchement superposent trou raccord grille aimantée fond route sol décor edge to edge side by side align overlap overlapping gap seam snap grid background road tile pegar borde lado alinear solapan hueco cuadrícula fondo kante nebeneinander ausrichten überlappen lücke raster hintergrund bordo accanto allineare sovrappongono buco griglia sfondo borda lado a lado alinhar sobrepõem buraco grade fundo вплотную рядом выровнять накладываются щель сетка фон 拼接 并排 对齐 重叠 缝隙 网格 背景 ならべる となり そろえる 重なる すき間 グリッド 背景 لصق حافة جنب محاذاة تداخل فراغ شبكة خلفية"),
    ("faire-plusieurs-objets", "interface", "🔲",
     {"fr": "Choisir · aucun nœud", "en": "Choose · no node", "es": "Elegir · ningún nodo", "de": "Wählen · kein Knoten", "it": "Scegli · nessun nodo", "pt": "Escolher · nenhum nó", "ru": "Выбрать · без узлов", "zh": "选择 · 无需节点", "ja": "選ぶ · ノードなし", "ar": "اختيار · بلا عقد"},
     "plusieurs objets groupe sélection multiple choisir cadre déplacer ensemble copier dupliquer several objects group multiple selection select move together copy duplicate varios objetos grupo selección mover juntos mehrere objekte gruppe auswahl zusammen verschieben più oggetti gruppo selezione spostare insieme vários objetos grupo seleção mover juntos несколько объектов группа выделение переместить вместе 多个对象 一组 多选 一起移动 複数 オブジェクト まとめて 選択 移動 عدة كائنات مجموعة تحديد نقل معا"),
    ("faire-variable", "donnees", "🔢",
     {"fr": "Variable · 3 nœuds", "en": "Variable · 3 nodes", "es": "Variable · 3 nodos", "de": "Variable · 3 Knoten", "it": "Variabile · 3 nodi", "pt": "Variável · 3 nós", "ru": "Переменная · 3 узла", "zh": "变量 · 3 个节点", "ja": "変数 · ノード3つ", "ar": "المتغير · 3 عقد"},
     "variable variables créer score vies argent nombre compteur valeur create lives money number counter value crear vidas dinero número contador erstellen leben geld zahl zähler creare vite soldi numero contatore criar vidas dinheiro número contador переменная создать счёт жизни деньги число 变量 创建 分数 生命 金钱 数字 変数 作る スコア ライフ お金 متغير إنشاء نقاط أرواح مال رقم"),
    ("faire-sur-quoi", "interface", "🎯",
     {"fr": "Réglages · 3 nœuds", "en": "Settings · 3 nodes", "es": "Ajustes · 3 nodos", "de": "Einstellungen · 3 Knoten", "it": "Impostazioni · 3 nodi", "pt": "Configurações · 3 nós", "ru": "Настройки · 3 узла", "zh": "设置 · 3 个节点", "ja": "設定 · ノード3つ", "ar": "الإعدادات · 3 عقد"},
     "sur quoi objet visé cible objet impliqué objet touché tag réglage nœud on what target involved object touched object node setting sobre qué objetivo objeto implicado worauf ziel beteiligtes objekt su cosa bersaglio oggetto coinvolto sobre o quê alvo objeto envolvido на что цель задействованный объект 作用对象 目标 相关对象 対象 関係するオブジェクト على ماذا الهدف الكائن المعني"),
    ("faire-choisir-comportement", "objets", "⚙️",
     {"fr": "Comportement · aucun nœud", "en": "Behaviour · no node", "es": "Comportamiento · ningún nodo", "de": "Verhalten · kein Knoten", "it": "Comportamento · nessun nodo", "pt": "Comportamento · nenhum nó", "ru": "Поведение · без узлов", "zh": "行为 · 无需节点", "ja": "ふるまい · ノードなし", "ar": "السلوك · بلا عقد"},
     "comportement choisir décor sol mur plateforme patrouille ascenseur physique vu de dessus behaviour behavior choose decor ground wall platform patrol lift physics top-down comportamiento elegir suelo pared plataforma patrulla ascensor física verhalten wählen boden wand plattform aufzug physik comportamento scegliere suolo muro piattaforma ascensore fisica comportamento escolher chão parede plataforma elevador física поведение выбрать пол стена платформа лифт физика 行为 选择 地面 墙 平台 巡逻 电梯 物理 動き方 選ぶ 地面 壁 足場 エレベーター 物理 سلوك اختيار أرض جدار منصة مصعد فيزياء"),
]

# pages de questions (04/12/2026, construire9.py) : (page, thème, icône) ; chaque question y est aussi cherchable une par une
PAGES_Q = [("questions-interface", "interface", "🎛"), ("questions-blueprint", "blueprint", "🧠"), ("questions-objets", "objets", "🧩"),
           ("questions-comportement", "objets", "⚙️"), ("questions-personnage", "perso", "🦸"), ("questions-ennemis", "ennemis", "👾"),
           ("questions-variables", "donnees", "🔢"), ("questions-scenes", "scenes", "🎬"), ("questions-sons", "sons", "🔊"),
           ("questions-images", "images", "🎨"), ("questions-effets", "effets", "✨"), ("questions-physique", "physique", "🪨"),
           ("questions-3d", "3d", "🧊"), ("questions-histoires", "dialogues", "💬"), ("questions-puzzles", "puzzles", "🃏"),
           ("questions-export", "partager", "📱")]
# pages dont les questions sont cherchables (elles n'ont pas de carte : liens en haut de la page)
PAGES_SEULES = [("ou-trouver", "interface"), ("differences", "blueprint"), ("depannage", "interface")]
QUESTIONS = {"fr": "{n} questions", "en": "{n} questions", "es": "{n} preguntas", "de": "{n} Fragen", "it": "{n} domande", "pt": "{n} perguntas",
             "ru": "Вопросов: {n}", "zh": "{n} 个问题", "ja": "質問 {n} 件", "ar": "{n} أسئلة"}

BIENTOT = []   # (thème, icône, {langue: titre}) : fiche annoncée seulement

# liens du haut vers le dictionnaire et le dépannage (02/12/2026)
AIDES = {"fr": ("Les mots de Yop2D", "Mon jeu ne marche pas"), "en": ("Yop2D words", "My game doesn't work"),
         "es": ("Las palabras de Yop2D", "Mi juego no funciona"), "de": ("Die Wörter von Yop2D", "Mein Spiel funktioniert nicht"),
         "it": ("Le parole di Yop2D", "Il mio gioco non funziona"), "pt": ("As palavras do Yop2D", "Meu jogo não funciona"),
         "ru": ("Слова Yop2D", "Моя игра не работает"), "zh": ("Yop2D 词汇", "我的游戏不工作"), "ja": ("Yop2D の用語", "ゲームが動かない"),
         "ar": ("كلمات Yop2D", "لعبتي لا تعمل")}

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
.carte.bientot{opacity:.55}.carte.q{display:none}.carte.q b{font-size:15px;font-weight:600}.compte,.note{color:var(--gris);font-size:14px;text-align:center;margin:16px 0}
footer{color:var(--gris);font-size:14px;text-align:center;padding:20px 16px;border-top:1px solid var(--bord)}
"""


def plus_aides(langue):
    """liens du haut vers « Où trouver… ? » et « Quelle différence… ? » (04/12/2026) : titre = carte de la page dans la langue"""
    r = ""
    for gid, ic in [("ou-trouver", "🔎"), ("differences", "⚖")]:
        f = os.path.join(RACINE, "guides", "source", gid, langue + ".json")
        if os.path.exists(f): r += f' · <a href="{gid}.html">{ic} {html.escape(json.load(open(f, encoding="utf-8"))["carte"][0])}</a>'
    return r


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
    def src_de(g):
        f = os.path.join(RACINE, "guides", "source", g, f"{langue}.json")
        return json.load(open(f, encoding="utf-8")) if os.path.exists(f) else None
    for g, theme, ic in PAGES_Q:
        src = src_de(g)
        if not src: continue
        n = sum(1 for b in src["blocs"] if b[0] == "h2")
        titre, resume = src["carte"][0], src["carte"][1] + " · " + QUESTIONS[langue].replace("{n}", str(n))
        cherche = " ".join([titre, src["h1"], resume]).lower()
        cartes[theme].append(f'<a class="carte" href="{g}.html" data-theme="{theme}" data-mots="{html.escape(cherche)}">'
                             f'<span class="ic">{ic}</span><span><b>{html.escape(titre)}</b><small>{html.escape(resume)}</small></span>'
                             f'<span class="fl">{"‹" if langue == "ar" else "›"}</span></a>')
    # chaque question des pages de questions : carte cachée tant que la case de recherche est vide
    for g, theme in PAGES_SEULES + [(g, t) for g, t, _ in PAGES_Q]:
        src = src_de(g)
        if not src: continue
        for b in src["blocs"]:
            if b[0] != "h2": continue
            q = b[1].replace("**", "")
            lien = f"{g}.html" + (f"#{b[2]}" if len(b) > 2 else "")
            cartes[theme].append(f'<a class="carte q" href="{lien}" data-theme="{theme}" data-mots="{html.escape((q + " " + src["carte"][0]).lower())}">'
                                 f'<span class="ic">❓</span><span><b>{html.escape(q)}</b><small>{html.escape(src["carte"][0])}</small></span>'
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
 cartes.forEach(c=>{const ok=(!theme||c.dataset.theme===theme)&&(mots.length||theme||!c.classList.contains('q'))&&mots.every(m=>sans(c.dataset.mots).includes(m));c.style.display=ok?(c.classList.contains('q')?'flex':''):'none';if(ok&&!c.classList.contains('bientot'))n++});
 secs.forEach(s=>s.style.display=[...s.querySelectorAll('.carte')].some(c=>c.style.display!=='none')?'':'none');
 compte.textContent=mots.length?(n===0?AUCUNE:(n===1?UNE:PLUSIEURS.replace('{n}',n))):'';}
q.addEventListener('input',maj);maj();chips.forEach(b=>b.addEventListener('click',()=>{chips.forEach(x=>x.classList.remove('on'));b.classList.add('on');theme=b.dataset.t;maj()}));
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
<a href="{accueil}">{"→" if langue == "ar" else "←"} Yop2D</a> · <a href="index.html">{ui["guides"]}</a> · <a href="glossaire.html">📖 {html.escape(AIDES[langue][0])}</a> · <a href="depannage.html">🛠 {html.escape(AIDES[langue][1])}</a>{plus_aides(langue)}
<h1>{html.escape(ui["titre"])}</h1>
<p class="sous">{html.escape(ui["sous"])}</p>
<p class="note">ℹ️ {lien_yopnext(html.escape(FICHE_NEXT[langue]), langue)}</p>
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
