"""Page « Les bases avec les nœuds » (YopD), langue : ru. Mini fiches de quelques nœuds. Mise en forme : voir outils/generer_yopd.py ; recettes et images : recettes.py."""
TITRE = "Основы работы с узлами"
MENU = "Основы работы с узлами"
SOUS_TITRE = "Мини-карточки: одна картинка, несколько узлов, настройки. И всё."
DESCRIPTION = "Мини-карточки для начинающих в YopD: движение объекта, прыжок, счёт, жизни, смена сцены, звук… Картинка соединённых узлов и их настройки."
DEPUIS = "Имена **btn1**, **player**, **coin**… — это примеры: используй имена своих объектов."
PIED = "YopD · Основы работы с узлами"
BLOCS = [
 ('ul', [
  "[Двигать объект кнопкой](#deplacer-bouton)",
  "[Двигаться, пока кнопка нажата](#tenir)",
  "[Прыжок по кнопке](#sauter)",
  "[Показать счёт](#afficher-score)",
  "[Подобрать монету](#ramasser)",
  "[Потерять жизнь](#perdre-vie)",
  "[Начать заново, когда жизни кончились](#recommencer)",
  "[Сделать что-то, когда счёт равен 10](#score-10)",
  "[Сменить сцену](#changer-scene)",
  "[Спрятать и показать объект](#cacher-montrer)",
  "[Воспроизвести звук](#jouer-son)",
  "[Подождать, потом действовать](#attendre)",
  "[Выстрелить пулей](#tirer)",
  "[Уничтожить врага пулей](#toucher-ennemi)",
  "[Враг преследует игрока](#poursuivre)",
  "[Появление врагов](#apparaitre)",
  "[Нажать на объект, чтобы он исчез](#toucher-detruire)",
  "[Ключ, который открывает дверь](#cle-porte)",
  "[Вернуться на старт после падения](#tomber)",
  "[Камера следует за игроком](#camera-suit)",
  "[Обратный отсчёт](#temps)",
  "[Случайное число](#hasard)",
  "[Включить музыку](#musique)",
  "[Сохранить счёт при закрытии игры](#garder-partie)",
 ]),

 ('h2', "Двигать объект кнопкой", 'deplacer-bouton'),
 ('p', "При каждом нажатии на **btn1** объект **player** сдвигается на один метр вправо."),
 ('img', 'bases/{langue}/deplacer_bouton.png', "{N:Au clic sur un objet} → {N:Déplacer de}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: выбери **btn1**.",
  "**{N:Déplacer de}**: выбери **player**, **{N:X en plus}** = 1, **{N:Y en plus}** = 0.",
 ]),
 ('tip', "Влево: X = -1. Вверх: X = 0 и Y = 1. Расстояния указаны в метрах: с числом 10 объект быстро уйдёт с экрана."),

 ('h2', "Двигаться, пока кнопка нажата", 'tenir'),
 ('p', "**player** движется, пока палец на **btn1**, и останавливается, когда палец убран."),
 ('img', 'bases/{langue}/tenir.png', "{N:Au clic sur un objet} → {N:Avancer} · {N:Fin de clic sur un objet} → {N:Arrêter}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: выбери **btn1**.",
  "**{N:Avancer}**: выбери **player**, 3 m/s.",
  "**{N:Fin de clic sur un objet}**: выбери **btn1**.",
  "**{N:Arrêter}**: выбери **player**.",
 ]),
 ('tip', "Это две отдельные короткие цепочки. Чтобы двигаться влево, поставь -3."),

 ('h2', "Прыжок по кнопке", 'sauter'),
 ('p', "При каждом нажатии на **btn1** объект **player** прыгает."),
 ('img', 'bases/{langue}/sauter.png', "{N:Au clic sur un objet} → {N:Sauter}"),
 ('ul', [
  "**Сначала**: поведение **player** — **{N:Tombe (gravité)}**, поведение земли — **{N:Solide (ne bouge pas)}**.",
  "**{N:Au clic sur un objet}**: выбери **btn1**.",
  "**{N:Sauter}**: выбери **player**, 2 m.",
 ]),
 ('tip', "С [поведением](guide:comportement) **{N:Personnage de plateforme}** кнопка прыжка уже есть: узлы не нужны."),

 ('h2', "Показать счёт", 'afficher-score'),
 ('p', "Каждое нажатие на **btn1** добавляет 1 очко, а текст на экране обновляется сам."),
 ('img', 'bases/{langue}/afficher_score.png', "{N:Au clic sur un objet} → {N:Ajouter à variable}"),
 ('ul', [
  "**Сначала**: создай переменную **score**, целое число, которое начинается с 0 ([как это сделать](guide:variables)).",
  "**{N:Texte}**: добавь объект **{N:Texte}** и напиши в нём `Score: {score}`. Во время игры `{score}` превращается в число. Узлы для этого не нужны!",
  "**{N:Au clic sur un objet}**: выбери **btn1**.",
  "**{N:Ajouter à variable}**: выбери **score**, **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "Это работает со всеми твоими переменными, например `Lives: {lives}`."),

 ('h2', "Подобрать монету", 'ramasser'),
 ('p', "Когда **player** касается монеты, она исчезает, а счёт растёт на 1. Эти 3 узла работают для всех монет."),
 ('img', 'bases/{langue}/ramasser.png', "{N:Quand touche un tag} → {N:Détruire} → {N:Ajouter à variable}"),
 ('ul', [
  "**Сначала**: в настройках каждой монеты напиши **coin** в поле **{N:Tag}**. Это общая метка для нескольких объектов.",
  "**{N:Quand touche un tag}**: выбери **player**, **{N:Tag}** = **coin**.",
  "**{N:Détruire}**: выбери **{N:L'objet concerné}**. Это монета, которой только что коснулись.",
  "**{N:Ajouter à variable}**: выбери **score**, **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "Чтобы добавить звук, присоедини в конце **{N:Jouer un son}**."),

 ('h2', "Потерять жизнь", 'perdre-vie'),
 ('p', "Когда **player** касается врага, он теряет жизнь."),
 ('img', 'bases/{langue}/perdre_vie.png', "{N:Quand touche un tag} → {N:Ajouter à variable}"),
 ('ul', [
  "**Сначала**: создай переменную **lives**, которая начинается с 3, и напиши **enemy** в поле **{N:Tag}** каждого врага.",
  "**{N:Quand touche un tag}**: выбери **player**, **{N:Tag}** = **enemy**.",
  "**{N:Ajouter à variable}**: выбери **lives**, **{N:Combien en plus}** = -1.",
 ]),
 ('tip', "Чтобы получить жизнь, сделай то же самое с 1 вместо -1."),

 ('h2', "Начать заново, когда жизни кончились", 'recommencer'),
 ('p', "Как только **lives** доходит до 0, игра начинается сначала, со всеми жизнями."),
 ('img', 'bases/{langue}/recommencer.png', "{N:Variable changée} → {N:Si variable} → {N:Recommencer le jeu}"),
 ('ul', [
  "**{N:Variable changée}**: выбери **lives**.",
  "**{N:Si variable}**: выбери **lives**, **{N:est au plus}**, 0.",
 ]),
 ('tip', "Последний узел соедини с выходом **{N:oui}**. Эта карточка дополняет «Потерять жизнь»."),

 ('h2', "Сделать что-то, когда счёт равен 10", 'score-10'),
 ('p', "Как только **score** доходит до 10, появляется сообщение."),
 ('img', 'bases/{langue}/score_10.png', "{N:Variable changée} → {N:Si variable} → {N:Petit message}"),
 ('ul', [
  "**{N:Variable changée}**: выбери **score**.",
  "**{N:Si variable}**: выбери **score**, **{N:est égale à}**, 10.",
  "**{N:Petit message}**: **{N:Le texte}** = **Победа!**",
 ]),
 ('tip', "Если счёт может перескочить с 9 на 12, выбери **{N:est au moins}** вместо **{N:est égale à}**. Последний узел соедини с выходом **{N:oui}**."),

 ('h2', "Сменить сцену", 'changer-scene'),
 ('p', "Нажатие на **btn1** открывает другую сцену."),
 ('img', 'bases/{langue}/changer_scene.png', "{N:Au clic sur un objet} → {N:Aller à la scène}"),
 ('ul', [
  "**Сначала**: создай вторую сцену.",
  "**{N:Au clic sur un objet}**: выбери **btn1**.",
  "**{N:Aller à la scène}**: выбери **Level 2**.",
 ]),
 ('tip', "Для более плавного перехода возьми узел **{N:Aller à la scène en fondu}**."),

 ('h2', "Спрятать и показать объект", 'cacher-montrer'),
 ('p', "**btn1** прячет **player**, **btn2** возвращает его."),
 ('img', 'bases/{langue}/cacher_montrer.png', "{N:Au clic sur un objet} → {N:Cacher} · {N:Au clic sur un objet} → {N:Montrer}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: выбери **btn1**.",
  "**{N:Cacher}**: выбери **player**.",
  "**{N:Au clic sur un objet}**: выбери **btn2**.",
  "**{N:Montrer}**: выбери **player**.",
 ]),
 ('tip', "С узлом **{N:Détruire}** объект исчезает навсегда. С узлом **{N:Cacher}** он может вернуться."),

 ('h2', "Воспроизвести звук", 'jouer-son'),
 ('p', "При каждом нажатии на **btn1** слышен звук."),
 ('img', 'bases/{langue}/jouer_son.png', "{N:Au clic sur un objet} → {N:Jouer un son}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: выбери **btn1**.",
  "**{N:Jouer un son}**: выбери **{N:Pièce}**.",
 ]),
 ('tip', "Звуки, добавленные в твой проект, находятся в том же списке."),

 ('h2', "Подождать, потом действовать", 'attendre'),
 ('p', "Через 2 секунды после нажатия на **btn1** объект **player** исчезает."),
 ('img', 'bases/{langue}/attendre.png', "{N:Au clic sur un objet} → {N:Attendre} → {N:Cacher}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: выбери **btn1**.",
  "**{N:Attendre}**: 2 s.",
  "**{N:Cacher}**: выбери **player**.",
 ]),
 ('tip', "Во время ожидания остальная игра продолжается."),

 ('h2', "Выстрелить пулей", 'tirer'),
 ('p', "При каждом нажатии на **btn1** **player** стреляет пулей вперёд."),
 ('img', 'bases/{langue}/tirer.png', "{N:Au clic sur un objet} → {N:Tirer}"),
 ('ul', [
  "**Сначала**: помести объект **bullet** за пределами экрана. Это образец: каждый выстрел делает его копию.",
  "**{N:Au clic sur un objet}**: выбери **btn1**.",
  "**{N:Tirer}**: выбери **player**, **bullet**, 8 m/s.",
 ]),
 ('tip', "В узле **{N:Tirer}** сначала выбери, кто стреляет, затем пулю. Пуля исчезает сама, когда вылетает за экран."),

 ('h2', "Уничтожить врага пулей", 'toucher-ennemi'),
 ('p', "Когда пуля касается врага, враг исчезает."),
 ('img', 'bases/{langue}/toucher_ennemi.png', "{N:Quand touche un tag} → {N:Détruire}"),
 ('ul', [
  "**Сначала**: напиши **enemy** в поле **{N:Tag}** каждого врага.",
  "**{N:Quand touche un tag}**: выбери **bullet**, **{N:Tous ses pareils}**, **{N:Tag}** = **enemy**.",
  "**{N:Détruire}**: выбери **{N:L'objet concerné}**. Это враг, в которого только что попали.",
 ]),
 ('tip', "Эта карточка дополняет «Выстрелить пулей». Чтобы получать очки, присоедини в конце **{N:Ajouter à variable}**."),

 ('h2', "Враг преследует игрока", 'poursuivre'),
 ('p', "С самого начала игры враг идёт к **player** и следует за ним повсюду."),
 ('img', 'bases/{langue}/poursuivre.png', "{N:Au démarrage} → {N:Poursuivre}"),
 ('ul', [
  "**{N:Poursuivre}**: выбери **enemy**, **player**, 2 m/s.",
 ]),
 ('tip', "Сначала выбери, кто преследует, затем кого. Чтобы у игрока был шанс, пусть враг будет медленнее."),

 ('h2', "Появление врагов", 'apparaitre'),
 ('p', "Каждые 2 секунды сверху экрана падает новый враг, каждый раз в другом месте."),
 ('img', 'bases/{langue}/apparaitre.png', "{N:Toutes les} → {N:Créer une copie à} · {N:Nombre au hasard}"),
 ('ul', [
  "**Сначала**: помести объект **enemy** за пределами экрана, с [поведением](guide:comportement) **{N:Tombe (gravité)}**. Это образец.",
  "**{N:Toutes les}**: 2 s.",
  "**{N:Créer une copie à}**: выбери **enemy**, **{N:Y}** = 5.",
  "**{N:Nombre au hasard}**: **{N:De}** = -6, **{N:À}** = 6. Соедини его зелёный ромб с полем **{N:X}**.",
 ]),
 ('tip', "Зелёный узел каждый раз даёт другое число. Чтобы враги появлялись всегда в одном месте, убери его и напиши число в **{N:X}**."),

 ('h2', "Нажать на объект, чтобы он исчез", 'toucher-detruire'),
 ('p', "Нажимаешь на шарик: он исчезает, и ты получаешь 1 очко."),
 ('img', 'bases/{langue}/toucher_detruire.png', "{N:Au clic sur un objet} → {N:Détruire} → {N:Ajouter à variable}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: выбери **balloon**.",
  "**{N:Détruire}**: выбери **balloon**.",
  "**{N:Ajouter à variable}**: выбери **score**, **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "На объект можно нажимать как на кнопку: класть кнопку сверху не нужно."),

 ('h2', "Ключ, который открывает дверь", 'cle-porte'),
 ('p', "Когда **player** касается ключа, ключ и дверь исчезают. Путь свободен!"),
 ('img', 'bases/{langue}/cle_porte.png', "{N:Quand se touchent} → {N:Détruire} → {N:Détruire}"),
 ('ul', [
  "**Сначала**: поведение двери — **{N:Solide (ne bouge pas)}**: она закрывает проход.",
  "**{N:Quand se touchent}**: выбери **player**, **key**.",
  "**{N:Détruire}**: выбери **key**.",
  "**{N:Détruire}**: выбери **door**.",
 ]),
 ('tip', "Чтобы добавить звук двери, присоедини в конце **{N:Jouer un son}**."),

 ('h2', "Вернуться на старт после падения", 'tomber'),
 ('p', "Если **player** падает в яму, он возвращается туда, где был в начале."),
 ('img', 'bases/{langue}/tomber.png', "{N:Tombe dans le vide} → {N:Remettre au départ}"),
 ('ul', [
  "**{N:Tombe dans le vide}**: выбери **player**.",
  "**{N:Remettre au départ}**: выбери **player**.",
 ]),
 ('tip', "Чтобы ещё и терять жизнь, присоедини в конце **{N:Ajouter à variable}**, с **lives** и -1."),

 ('h2', "Камера следует за игроком", 'camera-suit'),
 ('p', "Вид движется вместе с **player**: уровень может быть намного больше экрана."),
 ('img', 'bases/{langue}/camera_suit.png', "{N:Au démarrage} → {N:La caméra suit}"),
 ('ul', [
  "**{N:La caméra suit}**: выбери **player**.",
 ]),
 ('tip', "Добавь в сцену декорации. На пустом фоне не видно, что камера движется."),

 ('h2', "Обратный отсчёт", 'temps'),
 ('p', "Время уменьшается на 1 каждую секунду и останавливается на 0."),
 ('img', 'bases/{langue}/temps.png', "{N:Toutes les} → {N:Si variable} → {N:Ajouter à variable}"),
 ('ul', [
  "**Сначала**: создай переменную **time**, которая начинается с 30, и добавь объект **{N:Texte}**, где напиши `Time: {time}`.",
  "**{N:Toutes les}**: 1 s.",
  "**{N:Si variable}**: выбери **time**, **{N:est plus grande que}**, 0.",
  "**{N:Ajouter à variable}**: выбери **time**, **{N:Combien en plus}** = -1.",
 ]),
 ('tip', "Чтобы что-то сделать, когда время вышло, возьми карточку [Сделать что-то, когда счёт равен 10](#score-10), с **time** и 0. Последний узел присоедини к выходу **{N:oui}**."),

 ('h2', "Случайное число", 'hasard'),
 ('p', "Каждое нажатие на **btn1** выдаёт число от 1 до 6, как кубик."),
 ('img', 'bases/{langue}/hasard.png', "{N:Au clic sur un objet} → {N:Tirer au hasard}"),
 ('ul', [
  "**Сначала**: создай переменную **number** и добавь объект **{N:Texte}**, где напиши `{number}`.",
  "**{N:Au clic sur un objet}**: выбери **btn1**.",
  "**{N:Tirer au hasard}**: выбери **number**, **{N:De}** = 1, **{N:À}** = 6.",
 ]),
 ('tip', "Чтобы получить шанс один из двух, бери число от 1 до 2."),

 ('h2', "Включить музыку", 'musique'),
 ('p', "Музыка начинается вместе с игрой и повторяется по кругу."),
 ('img', 'bases/{langue}/musique.png', "{N:Au démarrage} → {N:Jouer une musique}"),
 ('ul', [
  "**Сначала**: добавь музыку в **{N:Assets}** своего проекта или создай её с помощью [инструмента «Музыка»](guide:musique).",
  "**{N:Jouer une musique}**: выбери **game**.",
 ]),
 ('tip', "Музыка продолжает играть при смене сцены. Чтобы выключить её: **{N:Arrêter la musique}**."),

 ('h2', "Сохранить счёт при закрытии игры", 'garder-partie'),
 ('p', "Счёт сохраняется при каждом изменении и возвращается, когда игру запускают снова."),
 ('img', 'bases/{langue}/garder_partie.png', "{N:Variable changée} → {N:Garder la partie} · {N:Au démarrage} → {N:Reprendre la partie}"),
 ('ul', [
  "**{N:Variable changée}**: выбери **score**.",
 ]),
 ('tip', "Сохраняются все переменные игры, а не только счёт. Чтобы начать с нуля: **{N:Effacer la partie gardée}**."),
]
