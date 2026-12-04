# Русский перевод questions-3d.py (та же форма, что T["en"] ; {N:...} оставлены как есть).
T = {
 "titre_page": "Вопросы о 3D | Yop2D Next",
 "description": "Сделай 3D-игру в Yop2D Next: первая игра, камера, небо, декор из блоков, свои и анимированные модели, враги, свет, машины и плавная игра на телефоне.",
 "h1": "Вопросы о 3D",
 "carte": ["Вопросы о 3D", "Камера, небо, модели, враги, машины…"],
 "blocs": [
  ["p", "3D — главная новинка Yop2D Next. 3D-сцену создают так: **{N:Nouvelle scène}** → **{N:Scène 3D}**. Настройки всей сцены (камера, небо, управление, мини-карта, качество…) прячутся за кнопкой ⚙ **{N:Scène}**, наверху **{N:INSPECTEUR}**: это окно **{N:Réglages de la scène 3D}**."],
  ["tip", "**Герой** — это объект, которым управляет игрок: объект с поведением **{N:Personnage à la 3e personne}** или **{N:Véhicule (voiture, kart… conduit au joystick)}**. Непонятное слово? Смотри [Слова Yop2D](guide:glossaire)."],

  ["h2", "Как сделать свою первую 3D-игру?", "premier-jeu-3d"],
  ["bloc", [["ol", [
    "Панель **{N:RESSOURCES}**, часть **{N:SCÈNES}**: **{N:Nouvelle scène}** → **{N:Scène 3D}**, дай ей имя, потом **{N:Créer}**.",
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Sol (plaque)}** → **{N:Ajouter}**: это земля.",
    "**{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Chevalier animé}**: первый персонаж, которого ты ставишь, становится **героем** (джойстик, прыжок, камера, которая за ним следит).",
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Pièce à ramasser}**, несколько раз. В **{N:Blueprint}**: **{N:Quand un objet touche un tag}** (объект **{N:Chevalier}**, тег **piece**) → **{N:Détruire un objet}** (объект **{N:L'objet impliqué (l'objet touché)}**).",
    "**{N:Jouer}**: джойстик слева, кнопка прыжка справа, палец в любом другом месте поворачивает камеру."]],
   ["tip", "Чтобы готовая игра начиналась с этой сцены: снова нажми на неё в списке сцен → **{N:Scène de départ du jeu}**."]]],

  ["h2", "Как в редакторе двигать, поворачивать и менять размер 3D-объекта?", "deplacer-objet-3d"],
  ["bloc", [["ul", [
    "Нажми на объект: внизу вида появляется полоска: **{N:Glisser}** (по земле), **{N:Hauteur}** (вверх, вниз), **{N:Tourner}**, **{N:Taille}**, **{N:Au sol}** (поставить обратно на землю), **{N:Copier}**.",
    "Включи инструмент, потом води пальцем в любом месте вида: объект следует за ним. С **{N:Tourner}** кнопка **{N:Crans 15°}** поворачивает маленькими шагами.",
    "Точные числа — в Инспекторе: **{N:Position (cm)}**, **{N:Rotation (degrés)}**, **{N:Taille}**. 100 см = 1 метр; Y = высота.",
    "Без инструмента: один палец на пустом месте вращает вид вокруг сцены, два пальца приближают и сдвигают вид. Несколько объектов сразу: кнопка **{N:Choisir}**."]]]],

  ["h2", "Как построить декор из блоков?", "decor-en-blocs"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Décor en blocs}**: пол из травы 16 × 16 уже готов.",
    "В Инспекторе нажми **{N:Construire…}**: окно **{N:Construire le décor en blocs}** показывает пол сверху и 3D-просмотр.",
    "Выбери блок в **{N:Blocs}** (трава, земля, камень, дерево, скат, ступеньки) и инструмент: **{N:Poser}**, **{N:Rectangle}**, **{N:Remplir}**, **{N:Gomme}**, **{N:Pipette}**. Нажимай на клеточки.",
    "**−** и **+** меняют уровень пола: поднимись на уровень выше, чтобы построить стену, башню, мост.",
    "**{N:Nouveau bloc…}**: своя форма (**{N:Cube}**, **{N:Demi-bloc}**, **{N:Rampe}**, **{N:Marches}**) и её **{N:Matière}**, или **{N:Ou un modèle de la bibliothèque 3D}**. **{N:Taille du décor}**: столбцы, ряды, уровни."]],
   ["tip", "Всё твёрдое: герой ходит по нему и поднимается по скатам и ступенькам."]]],

  ["h2", "Как сделать местность с холмами?", "terrain-collines"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Terrain}**: травяная местность 40 м с холмами. (Ещё она есть в **{N:RESSOURCES}**, вкладка **{N:Objets}**.)",
    "Инспектор, часть **{N:RELIEF}**: **{N:Hauteur des collines (mètres)}** (0 = совсем ровно), **{N:Taille des collines}** (**{N:Petites}**, **{N:Moyennes}**, **{N:Grandes}**), **{N:Taille du terrain (mètres)}**. **{N:Nouvelle forme au hasard}** рисует другие холмы.",
    "Часть **{N:MATIÈRE}**: **{N:Herbe}**, **{N:Sable}**, **{N:Neige}**, **{N:Terre}**… Герой, враги и машины поднимаются и спускаются по холмам.",
    "В том же семействе: **{N:Rampe}**, **{N:Escalier}**, **{N:Eau}**."]]]],

  ["h2", "Как загрузить 3D-модель (.glb, .fbx, .obj)?", "importer-modele-3d"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Importer un modèle 3D}** → **{N:Ajouter}**: окно **{N:Modèles 3D}** открывается на **{N:Mes modèles}**. Нажми **{N:Importer}** и выбери файл на планшете.",
    "Лучше всего **.glb** (один файл вместе с текстурами). Подходят и такие: .gltf, .fbx, .obj или **.zip**, где лежат модель и её текстуры.",
    "Модель попадает в **{N:Mes modèles}**: нажми на неё, чтобы поставить в сцену. Она есть и в **{N:RESSOURCES}** → **{N:Objets}** → **{N:Mes modèles}**.",
    "Не больше 40 МБ. Yop2D предупредит, если модель очень подробная: для персонажа старайся, чтобы было от 5 000 до 30 000 треугольников.",
    "Твой персонаж ходит боком или задом? Инспектор, строка **{N:Devant du modèle}**: попробуй **{N:Gauche}**, **{N:Droite}** или **{N:Derrière}**."]]]],

  ["h2", "Как оживить загруженного 3D-персонажа?", "animer-modele-importe"],
  ["bloc", [["ol", [
    "Загрузи модель и поставь её (вопрос выше). Нажми на неё: в Инспекторе строка **{N:Animations}** говорит, сколько у неё анимаций. Модель без анимаций стоит неподвижно.",
    "Нажми **{N:Animations}**: открывается окно **{N:Animations du modèle}**. Для каждого момента (**{N:Repos (immobile)}**, **{N:Marche}**, **{N:Course}**, **{N:Saut (départ)}**, **{N:En l'air}**, **{N:Atterrissage}**, **{N:Attaque}**) выбери одну из анимаций модели, **{N:Aucune}** или **{N:Automatique}** (Yop2D угадывает по английскому имени: idle, walk, run, jump…).",
    "Дай ей поведение (часть **{N:Comportement}**, строка **{N:Comment il bouge}**): **{N:Personnage à la 3e personne}**, **{N:Ennemi qui poursuit le héros}**… Тогда она сама играет нужную анимацию, когда идёт, бежит или прыгает.",
    "Анимация в нужный момент (помахать, станцевать, удар): узел **{N:Jouer une animation du modèle (3D)}**. Сначала выбери **{N:Objet}**, потом **{N:Animation}** в списке; **{N:En boucle}**, если она должна повторяться. Без повтора она потом возвращается к своим обычным анимациям."]]]],

  ["h2", "Как выбрать камеру: за героем, его глазами или сверху?", "choisir-camera"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** (наверху Инспектора) → часть **{N:CAMÉRA DU HÉROS}**: **{N:Derrière le héros}** (от третьего лица), **{N:Par ses yeux}** (от первого лица) или **{N:Vue de dessus}**. **{N:Distance}**: 0 = по размеру героя.",
    "Эти варианты работают, только если в сцене есть **герой** (**{N:Personnage à la 3e personne}** или **{N:Véhicule (voiture, kart… conduit au joystick)}**). Без героя игра оставляет вид из редактора: **{N:Vue}** → **{N:Utiliser cette vue pour le jeu}**.",
    "Во время игры: узел **{N:Caméra 3D du héros}** (например, его глазами, когда он входит в дом). Другие камеры: **{N:Caméra qui suit un objet (3D)}**, **{N:Caméra libre (3D)}**."]]]],

  ["h2", "Как добавить в 3D кнопки Прыжок, Бег и Действие?", "boutons-sauter-courir-action"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → часть **{N:COMMANDES DU HÉROS}**, выбор **{N:Toutes prêtes}**: Yop2D сам ставит джойстик и кнопки во время игры.",
    "Отметь **{N:Bouton Sauter}** (уже отмечено), **{N:Bouton Action (attaque, parler, ouvrir…)}**, **{N:Bouton Courir (tenir appuyé)}**. Настрой ещё **{N:Taille du joystick}**, **{N:Taille des boutons}**, **{N:Joystick à droite (gaucher)}**, **{N:Transparence}**.",
    "Кнопка Действие запускает событие **{N:Au bouton Action}** в Blueprint, с анимацией на твой выбор: **{N:Coup (épée, poing)}**, **{N:Lancer un sort}** или **{N:Aucune animation}**.",
    "Свои кнопки: выбор **{N:Celles de mon HUD}**. Поставь **{N:Joystick}** и кнопки в свою сцену HUD и назови кнопки Jump, Run, Action."]]]],

  ["h2", "Как поменять небо, время суток и туман?", "ciel-heure-brouillard"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → **{N:Réglages de la scène 3D}**: сцена рядом меняется сразу.",
    "**{N:MOMENT DE LA JOURNÉE}**: **{N:Matin}**, **{N:Midi}**, **{N:Soir}**, **{N:Nuit}** сразу задают солнце, свет и небо. Потом, если хочешь, подправь **{N:SOLEIL}** и **{N:LUMIÈRE D'AMBIANCE}**.",
    "**{N:CIEL}**: **{N:Ciel dégradé}**, **{N:Couleur unie}** или **{N:Image}** (картинка вдвое шире, чем высота, как панорамное фото).",
    "**{N:BROUILLARD}**: **{N:Épaisseur}** (0 % = нет тумана) и **{N:Couleur du brouillard}**.",
    "Во время игры: узел **{N:Ambiance 3D}** (наступает ночь, когда герой входит в лес)."]]]],

  ["h2", "Как добавить мини-карту?", "mini-carte"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → часть **{N:MINI-CARTE}**: **{N:En haut à gauche}** или **{N:En haut à droite}** (**{N:Aucune}**, чтобы убрать её).",
    "Во время игры маленькая круглая карта с видом сверху показывает 25 м вокруг героя: декор серым, враги красным, монеты жёлтым, чекпоинты синим.",
    "Она появляется только в игре, не в редакторе."]]]],

  ["h2", "Как собирать монеты в 3D?", "ramasser-3d"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Pièce à ramasser}**: крутящаяся золотая монета, сквозь неё можно пройти, с тегом **piece**. Поставь несколько (**{N:Copier}** в нижней полоске).",
    "Blueprint: **{N:Quand un objet touche un tag}**: объект = твой герой (например **{N:Chevalier}**), **{N:Tag (famille d'objets touchée)}** **piece**.",
    "→ **{N:Détruire un objet}**: объект **{N:L'objet impliqué (l'objet touché)}** → **{N:Ajouter à une variable}**: переменная **score**, 1."]],
   ["tip", "Переменную **score** создают в **{N:VARIABLES DU JEU}**: смотри [Создать и использовать переменную](guide:faire-variable). Чтобы показать её, смотри вопрос о HUD ниже."]]],

  ["h2", "Как сделать 3D-врага, который ходит дозором и нападает?", "ennemi-3d"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Squelette ennemi}**: он обходит свой участок, бежит к герою, когда его видит, и нападает вблизи. У него уже есть тег **ennemi**.",
    "Инспектор, часть **{N:Comportement}**: **{N:Vitesse (mètres par seconde)}**, **{N:Il voit le héros à (mètres, 0 = toujours)}**, **{N:Il attaque à (mètres, 0 = jamais)}**, **{N:Une attaque toutes les (secondes)}**, **{N:Longueur de sa ronde (mètres, 0 = reste à sa place)}**. Он ходит туда, куда смотрит: поменяй 2-е число (Y) в **{N:Rotation (degrés)}**.",
    "Когда он нападает, запускается событие **{N:Quand un ennemi attaque}**: соедини его с **{N:Ajouter à une variable}** (жизни, -1).",
    "Врагом может стать любая модель: **{N:Comment il bouge}** → **{N:Ennemi qui poursuit le héros}** или **{N:Ennemi qui patrouille (va-et-vient)}** (прямо туда-обратно, без погони)."]]]],

  ["h2", "Как не дать герою упасть в пустоту (или дать ему упасть)?", "tomber-dans-le-vide"],
  ["bloc", [["ul", [
    "Сначала у 3D-сцены везде есть невидимый пол: ты никогда не падаешь, даже без земли.",
    "Для игры с пропастями: ⚙ **{N:Scène}** → часть **{N:SOL}** → **{N:Vide autour des sols}**. Герой, который сходит с земли, падает. **{N:Sol invisible partout}** возвращает невидимый пол.",
    "Он возвращается к последнему **{N:Point de passage}**, которого коснулся (**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Point de passage}**), а если такого нет — на своё начальное место.",
    "При каждом падении запускается событие **{N:Quand le héros tombe}**: соедини его с **{N:Ajouter à une variable}** (жизни, -1)."]]]],

  ["h2", "Как показать счёт или жизни (HUD) в 3D-игре?", "hud-3d"],
  ["bloc", [["ol", [
    "Панель **{N:RESSOURCES}**, часть **{N:SCÈNES}**: **{N:Nouvelle scène}** → **{N:Scène 2D}**, назови её **HUD**. Добавь текст (**{N:Ajouter}** → **{N:Textes}** → **{N:Texte}**) с именем **score_label**.",
    "Blueprint сцены HUD: **{N:Quand une variable change}** (переменная **score**) → **{N:Modifier un texte}**: объект **score_label**, `=score`.",
    "Blueprint 3D-сцены: **{N:Au démarrage}** → **{N:Ouvrir un HUD}**: сцена **HUD**.",
    "**{N:Jouer}**: HUD виден поверх 3D, и текст меняется с каждым заработанным очком."]],
   ["tip", "Полоска здоровья над 3D-персонажем, без HUD: Инспектор, часть **{N:Vie}**, **{N:Au-dessus de lui (pendant le jeu)}** → **{N:Barre de vie}**."]]],

  ["h2", "Как добавить лампу, факел или прожектор?", "lumieres-3d"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Lumières}**: **{N:Lampe}** (круглый свет), **{N:Torche}** (пламя), **{N:Projecteur}** (конус света). Ещё они есть в **{N:RESSOURCES}**, вкладка **{N:Objets}**.",
    "Инспектор, часть **{N:LUMIÈRE}**: **{N:Sorte}**, **{N:Force (%)}**, **{N:Portée (m)}**, **{N:Vacille comme une flamme}**; выше — её **{N:Couleur}**.",
    "Свет лучше всего виден ночью: ⚙ **{N:Scène}** → **{N:MOMENT DE LA JOURNÉE}** → **{N:Nuit}**. Прожектор светит вниз: поверни его (**{N:Rotation (degrés)}**, X или Z). Не больше 8 источников света рядом друг с другом.",
    "Во время игры: узел **{N:Régler une lumière (3D)}**: **{N:Allumer}**, **{N:Éteindre}**, цвет, сила, дальность, плавно, с длительностью."]]]],

  ["h2", "Как поменять материал объекта (трава, дерево, металл, вода)?", "matiere-3d"],
  ["bloc", [["ul", [
    "Нажми на фигуру (куб, шар, пол, скат, местность…): Инспектор, часть **{N:MATIÈRE}**: **{N:Couleur unie}**, **{N:Herbe}**, **{N:Pierre}**, **{N:Sable}**, **{N:Bois}**, **{N:Briques}**, **{N:Terre}**, **{N:Neige}**, **{N:Métal}**. **{N:Taille du motif (mètres)}** делает узор крупнее или мельче.",
    "**{N:Brille (éclaire autour de lui)}**: для волшебного шара, кристалла, лампы.",
    "Вода — это отдельный объект: **{N:Ajouter}** → **{N:Formes 3D}** → **{N:Eau}** (прозрачная поверхность с волнами; герой в ней движется медленнее).",
    "Во время игры или на загруженной модели: узел **{N:Matière d'un objet (3D)}** (блестящий или матовый, металл, свой свет)."]]]],

  ["h2", "Как дать персонажу меч в руку?", "epee-dans-la-main"],
  ["bloc", [["ol", [
    "Поставь меч в сцену: **{N:Ajouter}** → **{N:Bibliothèque 3D}** → вкладка **{N:Armes}** (меч, большой меч, щиты) или импортированная модель. Поверни его в редакторе так, как его нужно держать.",
    "Blueprint: **{N:Au démarrage}** → **{N:Accrocher à une main (3D)}**: объект = меч, **{N:Objet B}** = персонаж (анимированная 3D-модель), **{N:Comment}**: **{N:Accrocher}**, **{N:Où}**: **{N:Main droite}**.",
    "Меч повторяет каждое движение персонажа. Другие места: **{N:Main gauche}**, **{N:Tête}** (шляпа), **{N:Dos}** (рюкзак), **{N:Pied droit}**, **{N:Pied gauche}**.",
    "Чтобы отпустить: тот же узел с **{N:Comment}**: **{N:Décrocher}**. Если рука не нашлась: напиши имя кости в **{N:Nom exact de l'os (facultatif)}**."]]]],

  ["h2", "Как сделать камеру как в кино (короткую сценку)?", "camera-cinema"],
  ["bloc", [["ul", [
    "Узел **{N:Caméra cinéma (3D)}**: **{N:Objet}** = то, что хочешь показать (открывающаяся дверь, появление босса), **{N:Durée (secondes)}**, **{N:Distance (mètres)}**, **{N:Hauteur (mètres)}**. Потом камера сама возвращается к герою.",
    "**{N:Le héros attend}** = да: игрок в это время не может двигаться. Следующие узлы запускаются после.",
    "Пример: герой касается рычага → **{N:Bouger en douceur (3D)}** (дверь поднимается) → **{N:Caméra cinéma (3D)}** на дверь.",
    "Несколько планов: **{N:Caméra à la place d'un objet (3D)}** (маленькие спрятанные объекты работают как камеры) или **{N:Caméra libre (3D)}**. **{N:Caméra 3D du héros}** потом отдаёт камеру обратно герою."]]]],

  ["h2", "Как узнать, что находится перед объектом (или видит ли он героя)?", "devant-un-objet"],
  ["bloc", [["ul", [
    "**{N:Rayon : qu'y a-t-il devant ? (3D)}**: от объекта идёт невидимый луч (**{N:Direction}**: **{N:Devant}**, **{N:Derrière}**, **{N:À gauche}**, **{N:À droite}**, **{N:En haut}**, **{N:En bas}**) на расстояние **{N:Portée (mètres)}**. Выход **{N:Touche quelque chose}**: объект, в который попал луч, становится задействованным объектом; иначе **{N:Rien}**.",
    "**{N:Seulement les objets du tag (vide = tout)}**: другие объекты не считаются (впереди стена? лазерный выстрел?).",
    "**{N:Si l'objet en voit un autre (3D)}**: видит ли объект **{N:Objet B}**? Достаточно близко, в его **{N:Champ de vision (degrés, 360 = tout autour)}**, не спрятан за стеной (**{N:Les murs cachent la vue}**). Выходы **{N:Le voit}** / **{N:Ne le voit pas}**.",
    "Ставь их после **{N:À chaque image}**, чтобы проверять всё время (стражник, который поднимает тревогу). Все объекты вокруг: **{N:Pour chaque objet proche (3D)}**."]]]],

  ["h2", "Как сделать 3D-гонки на машинах?", "jeu-de-voiture"],
  ["bloc", [["ul", [
    "Проще всего: **{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Voiture}**. Она становится героем, если героя ещё нет: джойстик вверх = газ, вниз = тормоз, потом задний ход, влево / вправо = руль. Камера встаёт позади неё.",
    "Инспектор: **{N:Vitesse maxi (mètres par seconde)}** и **{N:Maniabilité (%)}**. Своя модель машины: **{N:Comment il bouge}** → **{N:Véhicule (voiture, kart… conduit au joystick)}**.",
    "Добавь **{N:Terrain}** с холмами, несколько **{N:Caisse qui tombe}** и **{N:Ballon qui rebondit}**: машина их толкает.",
    "Примеры, которые можно открыть: начальный экран → **{N:Exemples de jeux}** → **{N:Slalom en voiture}**, **{N:Course dans les collines}**.",
    "Чтобы управлять чем-то другим (шариком, космическим кораблём): **{N:Déplacer au joystick (3D)}** и **{N:Caméra qui suit un objet (3D)}**, с **{N:Joystick}** в HUD."]]]],

  ["h2", "Как сделать 3D-игру плавнее на маленьком телефоне?", "jeu-3d-fluide"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → **{N:NIVEAU DE QUALITÉ}**: **{N:Bas}** (так начинается каждая новая 3D-сцена). И ещё: **{N:OMBRES}** **{N:Aucune}**, **{N:DISTANCE D'AFFICHAGE}** **{N:Proche}**, **{N:LUMIÈRE}** **{N:Simple (rapide)}**.",
    "Часть **{N:QUALITÉ}**: отметь **{N:Limiter à 30 images par seconde}** (ровнее, телефон меньше греется) и уменьши **{N:Finesse de l'image}**.",
    "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Qualité de l'image 3D}**: **{N:Automatique}** снижает чёткость, только если устройство игрока не справляется. **{N:Bouton ⚙ du joueur (scènes 3D)}**: игрок сам выбирает **{N:Bas}**, **{N:Moyen}** или **{N:Haut}**.",
    "Меньше объектов и анимированных персонажей, менее подробные модели. Шкала **{N:Charge}** в 3D-редакторе говорит, не слишком ли тяжела сцена для твоего устройства (зелёный, оранжевый, красный): нажми на неё, чтобы получить советы."]]]],

  ["tip", "Работает не так, как ты ждал? Смотри [Моя игра не работает](guide:depannage) и [Где найти…?](guide:ou-trouver)."]
 ]
}
