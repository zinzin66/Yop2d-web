# Русский перевод questions-personnage.py (та же форма, что T["en"] ; {N:...} оставлены как есть).
T = {
 "titre_page": "Вопросы о персонаже и управлении | Yop2D Next",
 "description": "Джойстик, кнопка действия, бег, двойной прыжок, два игрока, геймпад, персонаж из частей, говорящий портрет, чекпоинт, батут: ответы для Yop2D Next.",
 "h1": "Вопросы о персонаже и управлении",
 "carte": ["Вопросы о персонаже", "Джойстик, кнопки, двойной прыжок, геймпад, чекпоинт…"],
 "blocs": [
  ["p", "Твой герой, его кнопки на экране и его движения: вот самые частые вопросы. Настройки героя — в **{N:⚙ Comportement de l'objet}** (смотри [Вопросы о поведении](guide:questions-comportement))."],
  ["tip", "Непонятное слово? Смотри [Слова Yop2D](guide:glossaire)."],
  ["h2", "Как добавить джойстик?", "ajouter-joystick"],
  ["bloc", [["ul", [
    "Кнопка **{N:Ajouter}** (+) → **{N:Interactifs}** → **{N:Joystick}**, потом **{N:Ajouter}**. Поставь его внизу слева на экране.",
    "Твой герой должен быть **{N:Personnage de plateforme}** или **{N:Personnage vu de dessus}**, а **{N:Commandes}** — на **{N:Joystick}**: он слушается джойстика сам, узлы не нужны.",
    "В 3D у **{N:Personnage à la 3e personne}** джойстик на экране уже есть. Для другого 3D-объекта: узел **{N:Déplacer au joystick (3D)}**.",
    "Для своих узлов: **{N:Si joystick}** или формулы `=joystick.x` и `=joystick.y` (от -1 до 1)."]]]],
  ["h2", "Как добавить кнопку действия (выстрел, прыжок)?", "bouton-action"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Interactifs}** → **{N:Bouton d'action}**: круглая кнопка, как на геймпаде. Дай ей имя, например **shoot**.",
    "В **{N:Blueprint}**: **{N:Au clic sur un objet}** (объект **shoot**) → что хочешь: **{N:Tirer un objet}**, **{N:Jouer un son}**…",
    "Чтобы стрелять, пока палец лежит на кнопке: **{N:Doigt maintenu sur un objet}** → **{N:Pas plus d'une fois toutes les…}** (0,3 секунды) → **{N:Tirer un objet}**.",
    "Для прыжка узлы не нужны: [Прыжок кнопкой](guide:faire-sauter-bouton). Для выстрела: [Выстрелить снарядом](guide:faire-tirer)."]]]],
  ["h2", "Как сделать, чтобы герой бежал, пока держишь кнопку?", "courir"],
  ["bloc", [["ol", [
    "Поставь **{N:Bouton d'action}** и назови его **run**.",
    "**{N:Doigt maintenu sur un objet}** (run) → **{N:Changer le comportement}** (твой герой, **{N:Vitesse}**: **{N:Rapide}**).",
    "**{N:Fin de clic}** → **{N:Changer le comportement}** (твой герой, **{N:Vitesse}**: **{N:Normale}**): когда палец отпускает кнопку, он снова идёт шагом.",
    "Для более точной скорости (грязь, бонус): **{N:La vitesse suit une variable (en %)}** в **{N:⚙ Comportement de l'objet}**."]]]],
  ["h2", "Как сделать двойной прыжок?", "double-saut"],
  ["bloc", [["ol", [
    "Герой (**hero**): **{N:Personnage de plateforme}**, с кнопкой **jump** в **{N:Bouton pour sauter}** (смотри [Прыжок кнопкой](guide:faire-sauter-bouton)). Эта настройка делает первый прыжок.",
    "Создай переменную **jumps**: **{N:Nombre entier}**, начальное значение 0.",
    "**{N:Au clic sur un objet}** (jump) → **{N:Si au sol}** (hero) → выход False → **{N:Si une variable…}** (jumps равно 0) → выход True → **{N:Impulsion (saut)}** (hero, -15) → **{N:Modifier une variable}** (jumps = 1).",
    "**{N:À chaque image}** → **{N:Si au sol}** (hero) → выход True → **{N:Modifier une variable}** (jumps = 0): снова на земле — снова можно прыгнуть два раза."]]]],
  ["h2", "Как играть вдвоём на одном планшете?", "deux-joueurs"],
  ["bloc", [["ul", [
    "Герой 1: **{N:Commandes}** на **{N:Joystick}**, с **{N:Joystick}** слева на экране.",
    "Герой 2: **{N:Commandes}** на **{N:Boutons}**, с его кнопками справа: **{N:Bouton gauche}**, **{N:Bouton droite}**, **{N:Bouton pour sauter}**…",
    "Каждый игрок держит пальцы на своей стороне: можно нажимать несколькими пальцами сразу.",
    "Yop2D Next пока не умеет связать второй джойстик со вторым героем: все герои на **{N:Joystick}** слушаются первого."]]]],
  ["h2", "Как играть с геймпадом?", "manette"],
  ["bloc", [["ul", [
    "Подключи геймпад (кабелем USB или по Bluetooth): ничего настраивать не надо, он сразу работает, в 2D и в 3D.",
    "Левый стик или крестовина работают как джойстик на экране: герой на **{N:Joystick}** их слушается.",
    "Кнопка A = прыжок, B = действие, X = бег: они работают как палец на кнопках твоей игры, чьё имя начинается с **jump** (или saut), **action**, **run** (или courir). B ещё запускает событие **{N:Au bouton Action}**.",
    "В 3D правый стик поворачивает камеру."]]]],
  ["h2", "Как сделать персонажа из частей, который ходит?", "personnage-morceaux"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Outils}** → **{N:Atelier personnage}**.",
    "**{N:Nouveau : découper mon image (une seule image)}** (персонаж сбоку) или **{N:Nouveau : j'ai déjà les morceaux (une image par morceau)}**.",
    "Вырежи части пальцем (голова, тело, руки, ноги), потом поставь кружочки на суставы: **{N:Poser pour moi}** сделает это за тебя.",
    "**{N:3 Animer}**: отметь нужные **{N:Mouvements prêts}** (ходьба, прыжок, атака…).",
    "**{N:4 Dans le jeu}**: **{N:Poser dans la scène}** (он анимируется прямо в игре) или **{N:Créer les animations}**: анимации, которые **{N:Personnage de plateforme}** узнаёт сам."]]]],
  ["h2", "Как сделать портрет, который говорит и моргает?", "portrait"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Outils}** → **{N:Portrait animé}** → **{N:Nouveau portrait (une image d'un personnage vu de face)}**.",
    "**{N:1 Visage}**: обведи голову, глаза и рот (или **{N:Trouver pour moi}**). **{N:2 Expressions}**: добавь радость, грусть… через **{N:Nouvelle expression}**.",
    "**{N:4 Dans le jeu}** → **{N:Poser dans la scène}**: он сам моргает, наклоняет голову и дышит.",
    "Узлы: **{N:Faire parler (portrait)}** (рот двигается выбранное время), **{N:Changer l'expression (portrait)}**, **{N:Pencher la tête (portrait)}**. С **{N:Dire une phrase}** рот и так двигается сам."]]]],
  ["h2", "Как сделать, чтобы персонаж смотрел или целился на что-то?", "regarder-viser"],
  ["bloc", [["ul", [
    "Для персонажа из **{N:Atelier personnage}**, поставленного в сцену (не простой картинки).",
    "**{N:Regarder vers (personnage)}**: он поворачивает голову к пальцу или к объекту (**{N:Objet B}**) и при этом продолжает идти.",
    "**{N:Viser avec le bras (personnage)}**: он направляет переднюю руку на палец или на объект, чтобы стрелять или показывать. Поставь « Вкл » на нет, чтобы остановить.",
    "У простой картинки поворачивается весь объект: **{N:Orienter vers}** (пушка, которая целится в игрока)."]]]],
  ["h2", "Как узнать, стоит ли герой на земле или двигается?", "au-sol-en-mouvement"],
  ["bloc", [["ul", [
    "**{N:Si au sol}**: выход True, если объект стоит на земле (**{N:Sol / mur}**, платформа), False, если он в воздухе. Работает и в 3D.",
    "**{N:Si en mouvement}**: True, если объект сдвинулся с прошлого кадра.",
    "Ставь их после **{N:À chaque image}** или после нажатия: прыгать только с земли, звук шагов только когда он идёт…"]]]],
  ["h2", "Как вернуть героя к последнему флажку (чекпоинт)?", "checkpoint"],
  ["bloc", [["ol", [
    "Твой герой называется **heros**. Создай 2 переменные **posx** и **posy** (**{N:Nombre à virgule}**).",
    "**{N:Au démarrage}** → **{N:Modifier une variable}** (posx, `=heros.x`) → **{N:Modifier une variable}** (posy, `=heros.y`).",
    "Флажок с тегом **flag**: **{N:Quand un objet touche un tag}** (heros, flag) → те же два **{N:Modifier une variable}**.",
    "**{N:Zone}** в самом низу уровня, с тегом **void**: **{N:Quand un objet touche un tag}** (heros, void) → **{N:Déplacer un objet}** (heros, X `=posx`, Y `=posy`).",
    "В 3D это уже готово: поставь **{N:Point de passage}** (**{N:Ajouter}** → **{N:Formes 3D}**) и выбери **{N:Vide autour des sols}** в **{N:Réglages de la scène 3D}**. Упавший герой сам возвращается туда, и запускается **{N:Quand le héros tombe}**."]]]],
  ["h2", "Как сделать батут, который подбрасывает героя очень высоко?", "trampoline"],
  ["bloc", [["ul", [
    "Поставь батут, дай ему тег **trampoline** и поведение **{N:Sol / mur}**: герой на него приземляется.",
    "**{N:Quand un objet touche un tag}** (hero, trampoline) → **{N:Impulsion (saut)}** (hero, -28).",
    "Отрицательное число — это вверх: чем оно больше, тем выше прыжок (прыжок **{N:Moyen}** — примерно -18).",
    "Чтобы подбрасывать, только когда он падает сверху: настройка **{N:Côté touché}** того же узла, на низ."]]]],
  ["tip", "Уже объяснено шаг за шагом: [Прыжок кнопкой](guide:faire-sauter-bouton), [Изменить высоту прыжка](guide:faire-hauteur-saut), [Анимация по движению](guide:faire-animations), [Камера, которая следит за героем](guide:faire-camera), [Игра с видом сверху](guide:faire-vue-dessus), [Объект, который падает](guide:faire-chute)."]
 ]
}
