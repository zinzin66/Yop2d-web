"""Menus déroulants PAR THÈME des aides de YopNext (25/12/2026, demande de l'utilisateur : plus lisible que plein de petites cartes).
AIDES : l'accueil YopNext et le menu « Aides » de chaque page ('noeuds' = la page « Tous les nœuds »). FICHES : la page « Les bases avec les nœuds »
(ancres des mini fiches, dans l'ordre de la page). NOUVELLE AIDE ou NOUVELLE FICHE = l'ajouter ici, sinon generer_yopd.py s'arrête et le dit.
Hors fr / en : traduits par Claude, PAS RELUS."""
AIDES = [
    ('🚀', 'debuter', ['accueil', 'bases', 'essentiel', 'langue']),
    ('🧩', 'noeuds', ['noeuds', 'variables', 'scripts', 'noeud-script']),
    ('🎮', 'objets', ['objet', 'comportement', 'zone', 'voiture', 'prendre', 'prefab', 'interface', 'scene', 'lumieres', 'camera-3d', 'bandeau', 'grille']),
    ('🎨', 'images', ['texte', 'titres', 'retouche', 'animation', 'animation-3d', 'particules', 'bruitages', 'musique']),
    ('📖', 'histoires', ['novel', 'portrait']),
    ('📦', 'partager', ['projet', 'pc']),
]
FICHES = [
    ('🏃', 'bouger', ['deplacer-bouton', 'tenir', 'joystick', 'sauter', 'toucher-ecran', 'suivre-doigt', 'glisser', 'aller-retour', 'tourner', 'tomber', 'rester-ecran']),
    ('👾', 'ennemis', ['poursuivre', 'apparaitre', 'tirer', 'toucher-ennemi', 'plusieurs-coups', 'tir-delai']),
    ('⭐', 'score', ['afficher-score', 'ramasser', 'score-10', 'record', 'garder-partie', 'perdre-vie', 'clignoter', 'barre-vie', 'recommencer']),
    ('📦', 'objets_f', ['cacher-montrer', 'toucher-detruire', 'cle-porte', 'zone', 'poser', 'changer-image', 'grandir', 'changer-texte']),
    ('🎬', 'jeu', ['changer-scene', 'fondu', 'camera-suit', 'dialogue', 'pause', 'attendre', 'temps', 'temps-fini', 'hasard', 'quitter']),
    ('🔊', 'sons', ['jouer-son', 'couper-son', 'musique', 'trembler', 'etoiles']),
]
_CLES = ['debuter', 'noeuds', 'objets', 'images', 'histoires', 'partager', 'bouger', 'ennemis', 'score', 'objets_f', 'jeu', 'sons']
_T = {
    'fr': "Débuter|Nœuds, variables et scripts|Objets et scènes|Images, textes et musique|Histoires et portraits|Partager son jeu, YopNext sur PC|Bouger|Ennemis et tirs|Score et vies|Agir sur les objets|Scènes et déroulement du jeu|Sons et effets",
    'en': "Getting started|Nodes, variables and scripts|Objects and scenes|Images, text and music|Stories and portraits|Sharing your game, YopNext on PC|Moving|Enemies and shooting|Score and lives|Changing objects|Scenes and game flow|Sounds and effects",
    'es': "Empezar|Nodos, variables y scripts|Objetos y escenas|Imágenes, textos y música|Historias y retratos|Compartir tu juego, YopNext en PC|Moverse|Enemigos y disparos|Puntuación y vidas|Actuar sobre los objetos|Escenas y desarrollo del juego|Sonidos y efectos",
    'de': "Erste Schritte|Knoten, Variablen und Skripte|Objekte und Szenen|Bilder, Texte und Musik|Geschichten und Porträts|Spiel teilen, YopNext auf dem PC|Bewegen|Gegner und Schießen|Punkte und Leben|Objekte verändern|Szenen und Spielablauf|Töne und Effekte",
    'it': "Per iniziare|Nodi, variabili e script|Oggetti e scene|Immagini, testi e musica|Storie e ritratti|Condividere il gioco, YopNext su PC|Muoversi|Nemici e spari|Punteggio e vite|Agire sugli oggetti|Scene e svolgimento del gioco|Suoni ed effetti",
    'pt': "Começar|Nós, variáveis e scripts|Objetos e cenas|Imagens, textos e música|Histórias e retratos|Compartilhar o jogo, YopNext no PC|Mover|Inimigos e tiros|Pontuação e vidas|Agir sobre os objetos|Cenas e andamento do jogo|Sons e efeitos",
    'ru': "Первые шаги|Узлы, переменные и скрипты|Объекты и сцены|Картинки, тексты и музыка|Истории и портреты|Поделиться игрой, YopNext на ПК|Движение|Враги и стрельба|Счёт и жизни|Действия с объектами|Сцены и ход игры|Звуки и эффекты",
    'id': "Mulai|Node, variabel, dan skrip|Objek dan adegan|Gambar, teks, dan musik|Cerita dan potret|Membagikan game, YopNext di PC|Bergerak|Musuh dan tembakan|Skor dan nyawa|Mengubah objek|Adegan dan jalannya permainan|Suara dan efek",
    'tr': "Başlangıç|Düğümler, değişkenler ve betikler|Nesneler ve sahneler|Resimler, yazılar ve müzik|Hikâyeler ve portreler|Oyununu paylaş, PC'de YopNext|Hareket|Düşmanlar ve ateş etme|Skor ve canlar|Nesneleri değiştirme|Sahneler ve oyunun akışı|Sesler ve efektler",
    'zh': "入门|节点、变量和脚本|物体和场景|图片、文字和音乐|故事和肖像|分享游戏、电脑版 YopNext|移动|敌人和射击|分数和生命|改变物体|场景和游戏流程|声音和特效",
    'ja': "はじめに|ノード・変数・スクリプト|オブジェクトとシーン|画像・文字・音楽|物語とポートレート|ゲームの共有、PC版YopNext|動かす|敵と射撃|スコアとライフ|オブジェクトを変える|シーンとゲームの流れ|音とエフェクト",
    'ar': "البداية|العُقد والمتغيرات والسكربتات|العناصر والمشاهد|الصور والنصوص والموسيقى|القصص والصور الناطقة|مشاركة اللعبة وYopNext على الحاسوب|الحركة|الأعداء وإطلاق النار|النقاط والأرواح|التحكم في العناصر|المشاهد وسير اللعبة|الأصوات والمؤثرات",
    'fa': "شروع|گره‌ها، متغیرها و اسکریپت‌ها|اشیا و صحنه‌ها|تصویر، متن و موسیقی|داستان‌ها و پرتره‌ها|اشتراک‌گذاری بازی، YopNext روی رایانه|حرکت|دشمن‌ها و شلیک|امتیاز و جان‌ها|تغییر اشیا|صحنه‌ها و روند بازی|صداها و جلوه‌ها",
}
THEMES = {l: dict(zip(_CLES, t.split('|'))) for l, t in _T.items()}
assert all(len(t) == len(_CLES) for t in THEMES.values())


def verifier(liste, attendus, quoi):
    """Chaque aide (ou fiche) est rangée dans un thème, une seule fois."""
    ranges = [x for _, _, noms in liste for x in noms]
    if sorted(ranges) != sorted(attendus):
        raise SystemExit('outils/themes_yopd.py, %s : à ranger dans un thème %s ; inconnus ou en double %s'
                         % (quoi, sorted(set(attendus) - set(ranges)), sorted(x for x in set(ranges) if x not in attendus or ranges.count(x) > 1)))
