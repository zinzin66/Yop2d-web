#!/usr/bin/env python3
"""Écrit yopd/modules.json : la liste des MODULES de YopNext (page d'accueil de YopNext, onglet « Modules »), à partir des packs du site.

Un module = un pack de packs/ (le même zip) + ses textes dans les 13 langues de YopNext. Le zip n'est PAS recopié.
MODULES ci-dessous : quels packs sont des modules, leur catégorie (sons, images, 3d, outils), l'essai minimal de YopNext.
Les textes en 9 langues viennent de packs/packs.json et du zip (index.json) ; ceux qui manquent (id, tr, ar, fa) sont ici.
Vignettes : yopd/module_<id>.png (640 x 360), dessinées ici à partir des images du pack.
Relancé tout seul par le robot des packs (.github/workflows/packs.yml) : un pack modifié = « Mettre à jour » dans YopNext.

Nouveau module : une entrée dans MODULES (avec tous ses textes), puis : python3 outils/generer_modules_yopd.py
"""
import glob, io, json, os, zipfile
from PIL import Image, ImageDraw

RACINE = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
LANGUES = 'fr en es de it pt ru zh ja id tr ar fa'.split()
RESTE = ['id', 'tr', 'ar', 'fa']  # les langues de YopNext que les packs n'ont pas (traduites par Claude, PAS RELUES)

POUR_JEUX = dict(zip(LANGUES, ['Pour vos jeux', 'For your games', 'Para tus juegos', 'Für deine Spiele', 'Per i tuoi giochi', 'Para seus jogos',
    'Для ваших игр', '用于你的游戏', 'ゲーム用', 'Untuk game Anda', 'Oyunlarınız için', 'لألعابك', 'برای بازی‌های شما']))

MODULES = [
    {'id': 'bruitages', 'categorie': 'sons', 'essai_min': 239, 'libre': True,
     'nom': ['Efek suara', 'Ses efektleri', 'مؤثرات صوتية', 'جلوه‌های صوتی'],
     'description': [
         '435 efek suara gratis: suara retro, klik antarmuka, benturan, langkah kaki, pintu dan benda, suara “Game over”, “Level up”… (Kenney, CC0).',
         '435 ücretsiz ses efekti: retro sesler, arayüz tıklamaları, çarpmalar, ayak sesleri, kapılar ve nesneler, “Game over”, “Level up” sesleri… (Kenney, CC0).',
         '435 مؤثرًا صوتيًا مجانيًا: أصوات قديمة الطراز، نقرات الواجهة، ارتطامات، خطوات، أبواب وأشياء، أصوات «Game over» و«Level up»… (Kenney, CC0).',
         '۴۳۵ جلوهٔ صوتی رایگان: صداهای رترو، کلیک‌های رابط، ضربه‌ها، قدم‌ها، درها و اشیا، صدای «Game over» و «Level up»… (Kenney, CC0).'],
     'themes': {
         'Impacts': ['Benturan dan pukulan', 'Çarpma ve darbeler', 'ارتطامات وضربات', 'برخوردها و ضربه‌ها'],
         'Interface': ['Antarmuka (klik, menu)', 'Arayüz (tıklamalar, menüler)', 'الواجهة (نقرات، قوائم)', 'رابط (کلیک‌ها، منوها)'],
         'Objets': ['Benda dan dekor (pintu, buku, koin)', 'Nesneler ve dekor (kapı, kitap, para)', 'أشياء وديكور (أبواب، كتب، نقود)', 'اشیا و دکور (در، کتاب، سکه)'],
         'Pas': ['Langkah kaki (berbagai lantai)', 'Ayak sesleri (çeşitli zeminler)', 'خطوات (أرضيات مختلفة)', 'قدم‌ها (کف‌های گوناگون)'],
         'Retro': ['Retro (laser, bonus, lompat)', 'Retro (lazer, bonus, zıplama)', 'ريترو (ليزر، مكافآت، قفزات)', 'رترو (لیزر، جایزه، پرش)'],
         'Voix_femme': ['Suara wanita (Inggris)', 'Kadın sesi (İngilizce)', 'صوت امرأة (إنجليزي)', 'صدای زن (انگلیسی)'],
         'Voix_homme': ['Suara pria (Inggris)', 'Erkek sesi (İngilizce)', 'صوت رجل (إنجليزي)', 'صدای مرد (انگلیسی)']}},
    {'id': 'effets', 'categorie': 'images', 'essai_min': 239, 'libre': True,
     'nom': ['Efek khusus', 'Özel efektler', 'مؤثرات خاصة', 'جلوه‌های ویژه'],
     'description': [
         'Ledakan, benturan, pusaran, cincin, api beranimasi + gambar partikel (Brackeys, Sinestesia, CC0).',
         'Hareketli patlamalar, darbeler, girdap, halkalar, ateş + parçacık resimleri (Brackeys, Sinestesia, CC0).',
         'انفجارات وضربات ودوامة وحلقات ونار متحركة + صور للجسيمات (Brackeys, Sinestesia, CC0).',
         'انفجار، ضربه، گرداب، حلقه و آتش متحرک + تصویرهای ذرات (Brackeys, Sinestesia, CC0).'],
     'themes': {'Animations': ['Animasi', 'Animasyonlar', 'رسوم متحركة', 'انیمیشن‌ها'], 'Particules': ['Partikel', 'Parçacıklar', 'جسيمات', 'ذرات']}},
    {'id': 'emojis', 'categorie': 'images', 'essai_min': 239, 'libre': False,  # Apache 2.0 : la licence suit dans le projet
     'nom': ['Emoji', 'Emojiler', 'رموز تعبيرية', 'ایموجی‌ها'],
     'description': [
         '1056 emoji berupa gambar (128 px, latar transparan): wajah, hati, tangan, hewan, makanan, benda, simbol… Noto Emoji dari Google, lisensi Apache 2.0.',
         'Resim olarak 1056 emoji (128 px, saydam arka plan): yüzler, kalpler, eller, hayvanlar, yiyecekler, nesneler, simgeler… Google Noto Emoji, Apache 2.0 lisansı.',
         '1056 رمزًا تعبيريًا كصور (128 بكسل، خلفية شفافة): وجوه، قلوب، أيدٍ، حيوانات، طعام، أشياء، رموز… Noto Emoji من Google، رخصة Apache 2.0.',
         '۱۰۵۶ ایموجی به‌صورت تصویر (۱۲۸ پیکسل، پس‌زمینهٔ شفاف): چهره، قلب، دست، حیوان، خوراکی، اشیا، نماد… Noto Emoji از Google، مجوز Apache 2.0.'],
     'themes': {
         'Activites': ['Olahraga, permainan, dan musik', 'Spor, oyun ve müzik', 'رياضة وألعاب وموسيقى', 'ورزش، بازی و موسیقی'],
         'Animaux': ['Hewan', 'Hayvanlar', 'حيوانات', 'حیوانات'],
         'Coeurs': ['Hati, bintang, dan pesta', 'Kalpler, yıldızlar ve kutlama', 'قلوب ونجوم واحتفالات', 'قلب، ستاره و جشن'],
         'Mains': ['Tangan dan tubuh', 'Eller ve vücut', 'أيدٍ وجسم', 'دست و بدن'],
         'Nature': ['Alam, cuaca, dan langit', 'Doğa, hava ve gökyüzü', 'طبيعة وطقس وسماء', 'طبیعت، هوا و آسمان'],
         'Nourriture': ['Makanan dan minuman', 'Yiyecek ve içecek', 'طعام ومشروبات', 'خوراکی و نوشیدنی'],
         'Objets': ['Benda, alat, dan pakaian', 'Nesneler, aletler ve giysiler', 'أشياء وأدوات وملابس', 'اشیا، ابزار و لباس'],
         'Personnes': ['Orang dan fantasi', 'İnsanlar ve fantastik', 'أشخاص وخيال', 'آدم‌ها و فانتزی'],
         'Symboles': ['Simbol, panah, dan tanda', 'Simgeler, oklar ve işaretler', 'رموز وأسهم وعلامات', 'نماد، پیکان و نشانه'],
         'Visages': ['Wajah dan emosi', 'Yüzler ve duygular', 'وجوه ومشاعر', 'چهره و احساس'],
         'Voyage': ['Kendaraan dan tempat', 'Ulaşım ve yerler', 'مواصلات وأماكن', 'وسیله و مکان']}},
    # Trois packs rangés pour YopNext (zips de yopd/modules/ faits par outils/creer_modules_packs_yopd.py, à relancer AVANT ce script).
    # Textes : fr en es de it pt ru zh ja id tr ar fa, traduits par Claude, PAS RELUS.
    {'id': 'personnages', 'zip': 'yopd/modules/personnages-', 'categorie': 'images', 'essai_min': 240, 'libre': True,
     'noms': ['Personnages pour histoires', 'Story characters', 'Personajes para historias', 'Figuren für Geschichten', 'Personaggi per storie',
         'Personagens para histórias', 'Персонажи для историй', '故事角色', '物語のキャラクター', 'Tokoh cerita', 'Hikâye karakterleri', 'شخصيات للقصص', 'شخصیت‌های داستان'],
     'pours': ['Pour vos histoires', 'For your stories', 'Para tus historias', 'Für deine Geschichten', 'Per le tue storie', 'Para suas histórias',
         'Для ваших историй', '用于你的故事', '物語用', 'Untuk cerita Anda', 'Hikâyeleriniz için', 'لقصصك', 'برای داستان‌های شما'],
     'descriptions': [
         '4 personnages dessinés avec leurs émotions : Angie, Iris le fantôme, Lucy et Pen (Lucy et Pen ont 2 tenues). 43 images à ajouter à votre projet, pour le mode Novel (DoubleFree, CC0).',
         '4 drawn characters with their emotions: Angie, Iris the ghost, Lucy and Pen (2 outfits each for Lucy and Pen). 43 images to add to your project, for Novel mode (DoubleFree, CC0).',
         '4 personajes dibujados con sus emociones: Angie, Iris la fantasma, Lucy y Pen (Lucy y Pen con 2 atuendos cada personaje). 43 imágenes para añadir a tu proyecto, para el modo Novel (DoubleFree, CC0).',
         '4 gezeichnete Figuren mit ihren Gefühlen: Angie, der Geist Iris, Lucy und Pen (Lucy und Pen mit je 2 Outfits). 43 Bilder für dein Projekt, für den Novel-Modus (DoubleFree, CC0).',
         '4 personaggi disegnati con le loro emozioni: Angie, Iris il fantasma, Lucy e Pen (2 abiti ciascuno per Lucy e Pen). 43 immagini da aggiungere al progetto, per la modalità Novel (DoubleFree, CC0).',
         '4 personagens desenhados com suas emoções: Angie, Iris a fantasma, Lucy e Pen (2 roupas para cada, Lucy e Pen). 43 imagens para adicionar ao seu projeto, para o modo Novel (DoubleFree, CC0).',
         '4 нарисованных персонажа с эмоциями: Энджи, призрак Айрис, Люси и Пен (у Люси и Пен по 2 наряда). 43 картинки для вашего проекта, для режима Novel (DoubleFree, CC0).',
         '4 个手绘角色和他们的表情：Angie、幽灵 Iris、Lucy 和 Pen（Lucy 和 Pen 各有 2 套服装）。43 张图片，可添加到项目，用于 Novel 模式（DoubleFree，CC0）。',
         '表情つきのキャラクター4人：Angie、幽霊の Iris、Lucy、Pen（Lucy と Pen は衣装2種類ずつ）。プロジェクトに追加できる画像43枚、Novel モード用（DoubleFree、CC0）。',
         '4 tokoh bergambar dengan emosinya: Angie, Iris si hantu, Lucy, dan Pen (Lucy dan Pen masing-masing 2 pakaian). 43 gambar untuk ditambahkan ke proyek Anda, untuk mode Novel (DoubleFree, CC0).',
         'Duygularıyla çizilmiş 4 karakter: Angie, hayalet Iris, Lucy ve Pen (Lucy ve Pen için 2’şer kıyafet). Projenize ekleyebileceğiniz 43 resim, Novel modu için (DoubleFree, CC0).',
         '4 شخصيات مرسومة بمشاعرها: Angie والشبح Iris وLucy وPen (زيّان لكل من Lucy وPen). 43 صورة تضيفها إلى مشروعك، لوضع Novel (DoubleFree, CC0).',
         '۴ شخصیت نقاشی‌شده با احساساتشان: Angie، Iris شبح، Lucy و Pen (هر کدام از Lucy و Pen با ۲ لباس). ۴۳ تصویر برای افزودن به پروژه، برای حالت Novel (DoubleFree, CC0).'],
     'themes13': {
         'personnages/Angie': ['Angie'] * 13, 'personnages/Iris': ['Iris'] * 13, 'personnages/Lucy': ['Lucy'] * 13, 'personnages/Pen': ['Pen'] * 13,
         'personnages/Lucy_robe_rouge': ['Lucy (robe rouge)', 'Lucy (red dress)', 'Lucy (vestido rojo)', 'Lucy (rotes Kleid)', 'Lucy (vestito rosso)',
             'Lucy (vestido vermelho)', 'Lucy (красное платье)', 'Lucy（红裙）', 'Lucy（赤いドレス）', 'Lucy (gaun merah)', 'Lucy (kırmızı elbise)', 'Lucy (فستان أحمر)', 'Lucy (لباس قرمز)'],
         'personnages/Pen_costume': ['Pen (costume)', 'Pen (suit)', 'Pen (traje)', 'Pen (Anzug)', 'Pen (completo)', 'Pen (terno)', 'Pen (костюм)', 'Pen（西装）',
             'Pen（スーツ）', 'Pen (setelan jas)', 'Pen (takım elbise)', 'Pen (بدلة)', 'Pen (کت‌وشلوار)']}},
    {'id': 'heros', 'zip': 'yopd/modules/heros-', 'categorie': 'images', 'essai_min': 240, 'libre': True,
     'noms': ['Héros et monstres animés', 'Animated heroes and monsters', 'Héroes y monstruos animados', 'Animierte Helden und Monster', 'Eroi e mostri animati',
         'Heróis e monstros animados', 'Анимированные герои и монстры', '动画英雄与怪物', '動く勇者とモンスター', 'Pahlawan dan monster beranimasi', 'Hareketli kahramanlar ve canavarlar',
         'أبطال ووحوش متحركة', 'قهرمان‌ها و هیولاهای متحرک'],
     'pours': list(POUR_JEUX.values()),
     'descriptions': [
         '30 héros, dragons et monstres en pixel art. Chacun a 5 animations : arrêt, marche, attaque, touché, mort (Open Duelyst, CC0).',
         '30 pixel-art heroes, dragons and monsters. Each has 5 animations: idle, walk, attack, hit, death (Open Duelyst, CC0).',
         '30 héroes, dragones y monstruos en pixel art. Cada uno tiene 5 animaciones: quieto, caminar, ataque, golpe recibido, muerte (Open Duelyst, CC0).',
         '30 Helden, Drachen und Monster als Pixel-Art. Jede Figur hat 5 Animationen: Stehen, Gehen, Angriff, Treffer, Tod (Open Duelyst, CC0).',
         '30 eroi, draghi e mostri in pixel art. Ognuno ha 5 animazioni: fermo, camminata, attacco, colpito, morte (Open Duelyst, CC0).',
         '30 heróis, dragões e monstros em pixel art. Cada um tem 5 animações: parado, andar, ataque, atingido, morte (Open Duelyst, CC0).',
         '30 героев, драконов и монстров в пиксель-арте. У каждого 5 анимаций: покой, ходьба, атака, ранение, смерть (Open Duelyst, CC0).',
         '30 个像素风英雄、龙和怪物。每个都有 5 种动画：待机、行走、攻击、受击、死亡（Open Duelyst，CC0）。',
         'ドット絵の勇者・ドラゴン・モンスター30体。それぞれ5つのアニメーションつき：待機、歩く、攻撃、ダメージ、倒れる（Open Duelyst、CC0）。',
         '30 pahlawan, naga, dan monster pixel art. Masing-masing punya 5 animasi: diam, jalan, serang, terkena, mati (Open Duelyst, CC0).',
         'Piksel sanatıyla 30 kahraman, ejderha ve canavar. Her birinin 5 animasyonu var: duruş, yürüyüş, saldırı, darbe alma, ölüm (Open Duelyst, CC0).',
         '30 بطلًا وتنينًا ووحشًا بفن البكسل. لكل منها 5 رسوم متحركة: وقوف، مشي، هجوم، إصابة، موت (Open Duelyst, CC0).',
         '۳۰ قهرمان، اژدها و هیولای پیکسلی. هر کدام ۵ انیمیشن دارد: ایستادن، راه رفتن، حمله، ضربه خوردن، مرگ (Open Duelyst, CC0).'],
     'themes13': {
         'heros/Heros': ['Héros', 'Heroes', 'Héroes', 'Helden', 'Eroi', 'Heróis', 'Герои', '英雄', '勇者', 'Pahlawan', 'Kahramanlar', 'أبطال', 'قهرمان‌ها'],
         'heros/Creatures': ['Monstres et dragons', 'Monsters and dragons', 'Monstruos y dragones', 'Monster und Drachen', 'Mostri e draghi', 'Monstros e dragões',
             'Монстры и драконы', '怪物与龙', 'モンスターとドラゴン', 'Monster dan naga', 'Canavarlar ve ejderhalar', 'وحوش وتنانين', 'هیولاها و اژدهاها']}},
    {'id': 'donjon', 'zip': 'yopd/modules/donjon-', 'categorie': 'images', 'essai_min': 240, 'libre': True,
     'noms': ['Donjon à construire', 'Dungeon builder', 'Mazmorra para construir', 'Dungeon-Baukasten', 'Dungeon da costruire', 'Masmorra para montar',
         'Подземелье-конструктор', '地牢拼装', 'ダンジョン組み立て', 'Perakit ruang bawah tanah', 'Zindan yapım seti', 'زنزانة للبناء', 'سیاه‌چال ساختنی'],
     'pours': list(POUR_JEUX.values()),
     'descriptions': [
         "Des salles vues de haut, à construire case par case : sols, trappes, piège à pics, murs et portes, coffres, torches… et 4 squelettes qui marchent dans 4 directions. Une case = 192 x 144 (KayKit, CC0).",
         'Rooms seen from above, built tile by tile: floors, trapdoors, spike trap, walls and doors, chests, torches… and 4 skeletons walking in 4 directions. One tile = 192 x 144 (KayKit, CC0).',
         'Salas vistas desde arriba, para construir casilla a casilla: suelos, trampillas, trampa de pinchos, muros y puertas, cofres, antorchas… y 4 esqueletos que caminan en 4 direcciones. Una casilla = 192 x 144 (KayKit, CC0).',
         'Räume von oben, Feld für Feld gebaut: Böden, Falltüren, Stachelfalle, Wände und Türen, Truhen, Fackeln… und 4 Skelette, die in 4 Richtungen gehen. Ein Feld = 192 x 144 (KayKit, CC0).',
         "Stanze viste dall'alto, da costruire casella per casella: pavimenti, botole, trappola a punte, muri e porte, forzieri, torce… e 4 scheletri che camminano in 4 direzioni. Una casella = 192 x 144 (KayKit, CC0).",
         'Salas vistas de cima, para montar casa por casa: pisos, alçapões, armadilha de espinhos, paredes e portas, baús, tochas… e 4 esqueletos que andam em 4 direções. Uma casa = 192 x 144 (KayKit, CC0).',
         'Комнаты с видом сверху, собираются клетка за клеткой: полы, люки, ловушка с шипами, стены и двери, сундуки, факелы… и 4 скелета, которые ходят в 4 направлениях. Клетка = 192 x 144 (KayKit, CC0).',
         '俯视房间，一格一格搭建：地板、活板门、尖刺陷阱、墙和门、宝箱、火把…还有 4 个能朝 4 个方向行走的骷髅。一格 = 192 x 144（KayKit，CC0）。',
         '上から見た部屋を1マスずつ組み立てます：床、落とし戸、トゲの罠、壁と扉、宝箱、たいまつ…4方向に歩くガイコツ4体つき。1マス = 192 x 144（KayKit、CC0）。',
         'Ruangan tampak atas, disusun petak demi petak: lantai, pintu jebakan, jebakan duri, dinding dan pintu, peti, obor… dan 4 kerangka yang berjalan ke 4 arah. Satu petak = 192 x 144 (KayKit, CC0).',
         'Yukarıdan görünen, kare kare kurulan odalar: zeminler, kapaklar, dikenli tuzak, duvarlar ve kapılar, sandıklar, meşaleler… ve 4 yöne yürüyen 4 iskelet. Bir kare = 192 x 144 (KayKit, CC0).',
         'غرف تُرى من الأعلى وتُبنى مربعًا مربعًا: أرضيات، أبواب سرية، فخ أشواك، جدران وأبواب، صناديق، مشاعل… و4 هياكل عظمية تمشي في 4 اتجاهات. المربع = 192 × 144 (KayKit, CC0).',
         'اتاق‌هایی از نمای بالا که خانه‌به‌خانه ساخته می‌شوند: کف، دریچه، تلهٔ خاردار، دیوار و در، صندوق، مشعل… و ۴ اسکلت که در ۴ جهت راه می‌روند. هر خانه = ۱۹۲ × ۱۴۴ (KayKit, CC0).'],
     'themes13': {
         'donjon/Sols': ['Sols', 'Floors', 'Suelos', 'Böden', 'Pavimenti', 'Pisos', 'Полы', '地板', '床', 'Lantai', 'Zeminler', 'أرضيات', 'کف‌ها'],
         'donjon/Murs': ['Murs et portes', 'Walls and doors', 'Muros y puertas', 'Wände und Türen', 'Muri e porte', 'Paredes e portas', 'Стены и двери', '墙和门', '壁と扉',
             'Dinding dan pintu', 'Duvarlar ve kapılar', 'جدران وأبواب', 'دیوارها و درها'],
         'donjon/Objets': ['Objets', 'Objects', 'Objetos', 'Gegenstände', 'Oggetti', 'Objetos', 'Предметы', '物品', 'アイテム', 'Benda', 'Nesneler', 'أشياء', 'اشیا'],
         'donjon/Squelettes': ['Squelettes', 'Skeletons', 'Esqueletos', 'Skelette', 'Scheletri', 'Esqueletos', 'Скелеты', '骷髅', 'ガイコツ', 'Kerangka', 'İskeletler', 'هياكل عظمية', 'اسکلت‌ها']}},
    # Pas un pack : un zip fait exprès pour YopNext (yopd/modules/), par outils_essai/musique/module.py du dépôt yopd. Tous ses textes sont ici.
    {'id': 'instruments', 'zip': 'yopd/modules/instruments-', 'categorie': 'sons', 'essai_min': 242, 'libre': True,
     'noms': ['Instruments de musique', 'Musical instruments', 'Instrumentos musicales', 'Musikinstrumente', 'Strumenti musicali', 'Instrumentos musicais',
         'Музыкальные инструменты', '乐器', '楽器', 'Alat musik', 'Müzik aletleri', 'آلات موسيقية', 'سازهای موسیقی'],
     'pours': ["Pour l'outil Musique", 'For the Music tool', 'Para la herramienta Música', 'Für das Musik-Werkzeug', 'Per lo strumento Musica', 'Para a ferramenta Música',
         'Для инструмента «Музыка»', '用于音乐工具', '音楽ツール用', 'Untuk alat Musik', 'Müzik aracı için', 'لأداة الموسيقى', 'برای ابزار موسیقی'],
     'descriptions': [
         '27 vrais instruments pour créer vos musiques : piano, guitares, harpe, violon, flûtes, saxophone, trompette, xylophone, basses, batterie… (CC0).',
         '27 real instruments to create your music: piano, guitars, harp, violin, flutes, saxophone, trumpet, xylophone, basses, drums… (CC0).',
         '27 instrumentos reales para crear tu música: piano, guitarras, arpa, violín, flautas, saxofón, trompeta, xilófono, bajos, batería… (CC0).',
         '27 echte Instrumente für deine Musik: Klavier, Gitarren, Harfe, Geige, Flöten, Saxofon, Trompete, Xylofon, Bässe, Schlagzeug… (CC0).',
         '27 strumenti veri per creare la tua musica: pianoforte, chitarre, arpa, violino, flauti, sassofono, tromba, xilofono, bassi, batteria… (CC0).',
         '27 instrumentos reais para criar suas músicas: piano, violões e guitarra, harpa, violino, flautas, saxofone, trompete, xilofone, baixos, bateria… (CC0).',
         '27 настоящих инструментов для вашей музыки: пианино, гитары, арфа, скрипка, флейты, саксофон, труба, ксилофон, басы, ударные… (CC0).',
         '27 种真实乐器，用来创作音乐：钢琴、吉他、竖琴、小提琴、长笛、萨克斯、小号、木琴、贝斯、鼓…（CC0）。',
         '音楽を作るための本物の楽器27種：ピアノ、ギター、ハープ、バイオリン、フルート、サックス、トランペット、木琴、ベース、ドラム…（CC0）。',
         '27 alat musik asli untuk membuat musik Anda: piano, gitar, harpa, biola, seruling, saksofon, trompet, silofon, bas, drum… (CC0).',
         'Müziklerinizi yaratmak için 27 gerçek enstrüman: piyano, gitarlar, arp, keman, flütler, saksafon, trompet, ksilofon, baslar, davul… (CC0).',
         '27 آلة حقيقية لتأليف موسيقاك: بيانو، غيتارات، قيثارة، كمان، نايات، ساكسوفون، بوق، زيلوفون، باص، طبول… (CC0).',
         '۲۷ ساز واقعی برای ساختن موسیقی شما: پیانو، گیتار، چنگ، ویولن، فلوت، ساکسیفون، ترومپت، زیلوفون، بیس، درامز… (CC0).']},
    # Pas un pack non plus : 50 images de particules dessinées par outils/creer_module_particules_yopd.py (le relancer AVANT ce script).
    # L'outil « Particules » de YopNext propose les thèmes des modules installés dans son choix d'image (essai qui suit le 244) ;
    # avant, les images sont dans la Bibliothèque YopNext comme celles des autres modules. Textes traduits par Claude, PAS RELUS.
    {'id': 'particules', 'zip': 'yopd/modules/particules-', 'categorie': 'images', 'essai_min': 240, 'libre': True,
     'noms': ['Particules', 'Particles', 'Partículas', 'Partikel', 'Particelle', 'Partículas', 'Частицы', '粒子', 'パーティクル', 'Partikel', 'Parçacıklar', 'جسيمات', 'ذرات'],
     'pours': ["Pour l'outil Particules", 'For the Particles tool', 'Para la herramienta Partículas', 'Für das Partikel-Werkzeug', 'Per lo strumento Particelle',
         'Para a ferramenta Partículas', 'Для инструмента «Частицы»', '用于粒子工具', 'パーティクルツール用', 'Untuk alat Partikel', 'Parçacıklar aracı için',
         'لأداة الجسيمات', 'برای ابزار ذرات'],
     'descriptions': [
         '50 images pour vos effets de particules : feuilles, flocons, gouttes, étoiles, éclats de lumière, formes, cœurs, notes, confettis… Blanches, pour prendre la couleur de votre effet (CC0).',
         '50 images for your particle effects: leaves, snowflakes, drops, stars, sparkles of light, shapes, hearts, notes, confetti… White, so they take the colour of your effect (CC0).',
         '50 imágenes para tus efectos de partículas: hojas, copos, gotas, estrellas, destellos de luz, formas, corazones, notas, confeti… Blancas, para tomar el color de tu efecto (CC0).',
         '50 Bilder für deine Partikeleffekte: Blätter, Schneeflocken, Tropfen, Sterne, Lichtfunken, Formen, Herzen, Noten, Konfetti… Weiß, damit sie die Farbe deines Effekts annehmen (CC0).',
         '50 immagini per i tuoi effetti di particelle: foglie, fiocchi, gocce, stelle, bagliori di luce, forme, cuori, note, coriandoli… Bianche, per prendere il colore del tuo effetto (CC0).',
         '50 imagens para seus efeitos de partículas: folhas, flocos, gotas, estrelas, brilhos de luz, formas, corações, notas, confetes… Brancas, para ganhar a cor do seu efeito (CC0).',
         '50 картинок для эффектов частиц: листья, снежинки, капли, звёзды, вспышки света, фигуры, сердца, ноты, конфетти… Белые, чтобы принимать цвет вашего эффекта (CC0).',
         '50 张粒子效果图片：树叶、雪花、水滴、星星、光芒、形状、爱心、音符、彩纸…白色，可染成你的效果颜色（CC0）。',
         'パーティクル効果用の画像50枚：葉、雪の結晶、しずく、星、光のきらめき、図形、ハート、音符、紙吹雪…白色なので、効果の色に染まります（CC0）。',
         '50 gambar untuk efek partikel Anda: daun, kepingan salju, tetesan, bintang, kilau cahaya, bentuk, hati, not, konfeti… Putih, agar mengikuti warna efek Anda (CC0).',
         'Parçacık efektleriniz için 50 resim: yapraklar, kar taneleri, damlalar, yıldızlar, ışık parıltıları, şekiller, kalpler, notalar, konfeti… Beyaz, efektinizin rengini alsınlar diye (CC0).',
         '50 صورة لمؤثرات الجسيمات: أوراق، ندف ثلج، قطرات، نجوم، ومضات ضوء، أشكال، قلوب، نوتات، قصاصات ملونة… بيضاء لتأخذ لون مؤثرك (CC0).',
         '۵۰ تصویر برای جلوه‌های ذرات شما: برگ، دانهٔ برف، قطره، ستاره، درخشش نور، شکل، قلب، نت، کاغذ رنگی… سفید، تا رنگ جلوهٔ شما را بگیرند (CC0).'],
     'themes13': {
         'particules/Nature': ['Nature', 'Nature', 'Naturaleza', 'Natur', 'Natura', 'Natureza', 'Природа', '自然', '自然', 'Alam', 'Doğa', 'طبيعة', 'طبیعت'],
         'particules/Lumiere': ['Lumière', 'Light', 'Luz', 'Licht', 'Luce', 'Luz', 'Свет', '光', '光', 'Cahaya', 'Işık', 'ضوء', 'نور'],
         'particules/Formes': ['Formes', 'Shapes', 'Formas', 'Formen', 'Forme', 'Formas', 'Фигуры', '形状', '図形', 'Bentuk', 'Şekiller', 'أشكال', 'شکل‌ها'],
         'particules/Fete': ['Fête', 'Party', 'Fiesta', 'Party', 'Festa', 'Festa', 'Праздник', '派对', 'パーティー', 'Pesta', 'Parti', 'احتفال', 'جشن']}},
]


def textes(base, reste):
    r = dict(base, **dict(zip(RESTE, reste)))
    assert len(reste) == len(RESTE) and all(r.get(l) for l in LANGUES), base
    return {l: r[l] for l in LANGUES}


def vignette(m, z, noms):
    """640 x 360 : des images du pack sur fond sombre ; pour des sons, une onde."""
    im = Image.new('RGBA', (640, 360), (22, 26, 32, 255))
    if m['categorie'] == 'sons':
        d = ImageDraw.Draw(im)
        hauteurs = [30, 70, 120, 190, 240, 150, 90, 170, 260, 220, 130, 80, 140, 200, 110, 60, 100, 160, 120, 70, 40]
        for i, h in enumerate(hauteurs):
            x = 320 + (i - len(hauteurs) // 2) * 24
            d.rounded_rectangle((x - 7, 180 - h // 2, x + 7, 180 + h // 2), 7, fill=(86, 200, 232, 255))
    else:
        choix = m.get('choix') or noms
        for i in range(8):
            v = Image.open(io.BytesIO(z.read(choix[i * len(choix) // 8]))).convert('RGBA')
            v.thumbnail((136, 136), Image.LANCZOS)
            x, y = 80 + (i % 4) * 160, 95 + (i // 4) * 170
            im.alpha_composite(v, (x - v.width // 2, y - v.height // 2))
    sortie = io.BytesIO()
    im.convert('RGB').quantize(128).save(sortie, 'PNG', optimize=True)
    return sortie.getvalue()


def ecrire(chemin, octets):
    if not os.path.exists(chemin) or open(chemin, 'rb').read() != octets:
        open(chemin, 'wb').write(octets)


packs = {p['id']: p for p in json.load(open(os.path.join(RACINE, 'packs', 'packs.json'), encoding='utf-8'))['packs']}
liste = []
for m in MODULES:
    if 'zip' in m:
        chemin, = glob.glob(os.path.join(RACINE, m['zip'] + '*.zip'))
        with zipfile.ZipFile(chemin) as z:
            place = sum(i.file_size for i in z.infolist())
            ids = [t['id'] for t in json.loads(z.read('index.json'))['themes']]
        assert sorted(ids) == sorted(m.get('themes13', {})), 'Thèmes sans traduction : ' + m['id']
        assert all(len(v) == len(LANGUES) for v in m.get('themes13', {}).values())
        with open(os.path.join(RACINE, 'yopd', 'module_%s.png' % m['id']), 'rb'):
            pass  # Sa vignette est faite à la main (elle ne change pas)
        n = os.path.basename(chemin)
        liste.append({'id': m['id'], 'version': n[len(m['id']) + 1:-4], 'fichier': 'yopd/modules/' + n, 'taille': os.path.getsize(chemin), 'place': place,
                      'vignette': 'module_%s.png' % m['id'], 'categorie': m['categorie'], 'essai_min': m['essai_min'], 'libre': m['libre'],
                      'nom': dict(zip(LANGUES, m['noms'])), 'pour': dict(zip(LANGUES, m['pours'])), 'description': dict(zip(LANGUES, m['descriptions'])),
                      'themes': {k: dict(zip(LANGUES, v)) for k, v in m.get('themes13', {}).items()}})
        continue
    p = packs[m['id']]
    with zipfile.ZipFile(os.path.join(RACINE, 'packs', p['fichier'])) as z:
        index = json.loads(z.read('index.json'))
        place = sum(i.file_size for i in z.infolist())
        noms = []
        themes = {}
        for t in index['themes']:
            court = t['id'].split('/')[-1]
            assert court in m['themes'], 'Thème sans traduction : ' + t['id']
            themes[t['id']] = textes(t['nom'], m['themes'][court])
            if t['type'] == 'image':
                # Pour une animation : une image du milieu (la première est souvent vide)
                noms += [e['ap'][len(e['ap']) // 3] if e['t'] == 'anim' else e['c'] for e in t['e'] if e['t'] == 'anim' or m['id'] != 'effets']
        ecrire(os.path.join(RACINE, 'yopd', 'module_%s.png' % m['id']), vignette(m, z, noms))
    liste.append({'id': m['id'], 'version': p['version'], 'fichier': 'packs/' + p['fichier'], 'taille': p['taille'], 'place': place,
                  'vignette': 'module_%s.png' % m['id'], 'categorie': m['categorie'], 'essai_min': m['essai_min'], 'libre': m['libre'],
                  'nom': textes(p['nom'], m['nom']), 'pour': POUR_JEUX, 'description': textes(p['description'], m['description']), 'themes': themes})
ecrire(os.path.join(RACINE, 'yopd', 'modules.json'),
       (json.dumps({'version': 1, 'modules': liste}, ensure_ascii=False, indent=1) + '\n').encode('utf-8'))
print(len(liste), 'module(s) :', ', '.join('%s (%.1f Mo)' % (m['id'], m['taille'] / 1048576) for m in liste))
