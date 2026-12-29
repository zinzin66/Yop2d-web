"""Page « Les bases avec les nœuds » (YopNext), langue : ru. Mini fiches de quelques nœuds. Mise en forme : voir outils/generer_yopd.py ; recettes et images : recettes.py."""
TITRE = "Основы работы с узлами"
MENU = "Основы работы с узлами"
SOUS_TITRE = "Мини-карточки: одна картинка, несколько узлов, настройки. И всё."
DESCRIPTION = "Мини-карточки для начинающих в YopNext: движение объекта, прыжок, счёт, жизни, смена сцены, звук… Картинка соединённых узлов и их настройки."
DEPUIS = "Имена **btn1**, **player**, **coin**… — это примеры: используй имена своих объектов."
PIED = "YopNext · Основы работы с узлами"
BLOCS = [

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
 ('tip', "Чтобы быстро перейти от одной сцены к другой в редакторе: коснись имени сцены вверху, затем коснись нужной сцены **дважды**. Она откроется, а окно закроется."),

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

 ('h2', "Узнать, что герой вошёл в зону", 'zone'),
 ('p', "Зона — это прямоугольник, **невидимый во время игры**. Она запускает что-то, когда **player** входит, и что-то другое, когда он выходит: сообщение, дверь, ловушку, финиш…"),
 ('img', 'bases/{langue}/zone_scene.png', "В редакторе зону видно: это выбранный зелёный прямоугольник."),
 ('img', 'bases/{langue}/zone.png', "{N:Quand se touchent} → {N:Petit message} · {N:Ne se touchent plus} → {N:Petit message}"),
 ('ul', [
  "**Сначала**: нажми **{N:+ Ajouter...}** → **{N:Zone}**. Поставь её куда хочешь и потяни за маркеры, чтобы увеличить.",
  "**{N:Quand se touchent}**: выбери **player**, **{N:Zone}**.",
  "**{N:Petit message}**: **{N:Le texte}** = **Привет!**",
  "**{N:Ne se touchent plus}**: выбери **player**, **{N:Zone}**.",
  "**{N:Petit message}**: **{N:Le texte}** = **До скорого!**",
 ]),
 ('img', 'bases/{langue}/zone_jeu.png', "Во время игры она невидима, но **player** внутри неё: появляется сообщение. Пунктир, добавленный здесь, показывает, где она."),
 ('tip', "Вместо сообщения присоедини что угодно: **{N:Détruire}**, **{N:Jouer un son}**, **{N:Aller à la scène}**…"),
 ('tip', "Зона не задерживает **player**: он проходит насквозь. Чтобы сделать невидимую стену, выбери [поведение](guide:comportement) **{N:Solide (ne bouge pas)}**. И не поворачивай зону: повёрнутая, она всё равно срабатывает так, будто стоит прямо."),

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

 ('h2', "Поставить игру на паузу", 'pause'),
 ('p', "**btn1** останавливает всё, **btn2** продолжает игру."),
 ('img', 'bases/{langue}/pause.png', "{N:Au clic sur un objet} → {N:Pause du jeu} · {N:Au clic sur un objet} → {N:Pause du jeu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: выбери **btn1**.",
  "**{N:Pause du jeu}**: выбери **{N:Mettre en pause}**.",
  "**{N:Au clic sur un objet}**: выбери **btn2**.",
  "**{N:Pause du jeu}**: выбери **{N:Reprendre}**.",
 ]),
 ('tip', "Кнопки работают и во время паузы: так можно продолжить игру."),

 ('h2', "Персонаж говорит", 'dialogue'),
 ('p', "Когда **player** касается **friend**, внизу экрана появляется фраза."),
 ('img', 'bases/{langue}/dialogue.png', "{N:Quand se touchent} → {N:Dire}"),
 ('ul', [
  "**{N:Quand se touchent}**: выбери **player**, **friend**.",
  "**{N:Dire}**: **{N:Qui parle}** = **friend**, **{N:Le texte}** = **Привет!**",
 ]),
 ('tip', "Нажми на фразу, чтобы закрыть её. Игра за ней продолжается: чтобы остановить её, возьми ещё карточку [Поставить игру на паузу](#pause)."),

 ('h2', "Сменить картинку объекта", 'changer-image'),
 ('p', "Нажатие на **btn1** даёт **player** другую картинку."),
 ('img', 'bases/{langue}/changer_image.png', "{N:Au clic sur un objet} → {N:Changer l'image}"),
 ('ul', [
  "**Сначала**: **player** — это картинка, а вторая картинка, **happy**, лежит в **{N:Assets}** твоего проекта.",
  "**{N:Au clic sur un objet}**: выбери **btn1**.",
  "**{N:Changer l'image}**: выбери **player**, **{N:Nom de l'image}** = **happy**.",
 ]),
 ('tip', "Напиши имя картинки точно так же, как в **{N:Assets}**."),

 ('h2', "Увеличить объект", 'grandir'),
 ('p', "Нажатие на **btn1** делает **player** вдвое больше за полсекунды."),
 ('img', 'bases/{langue}/grandir.png', "{N:Au clic sur un objet} → {N:Grandir en douceur}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: выбери **btn1**.",
  "**{N:Grandir en douceur}**: выбери **player**, **{N:Taille}** = 2, **{N:Secondes}** = 0.5.",
 ]),
 ('tip', "Вернуть обычный размер: 1. Уменьшить: 0.5."),

 ('h2', "Объект следует за пальцем", 'suivre-doigt'),
 ('p', "Пока палец на экране, **player** движется к нему."),
 ('img', 'bases/{langue}/suivre_doigt.png', "{N:Au démarrage} → {N:Suivre le doigt}"),
 ('ul', [
  "**{N:Suivre le doigt}**: выбери **player**, 10 m/s.",
 ]),
 ('tip', "Если убрать палец, он остановится. Чтобы он совсем перестал следовать, поставь 0 м/с."),

 ('h2', "Платформа ездит туда и обратно", 'aller-retour'),
 ('p', "С начала игры платформа проезжает 3 м, возвращается и начинает снова."),
 ('img', 'bases/{langue}/aller_retour.png', "{N:Au démarrage} → {N:Aller-retour}"),
 ('ul', [
  "**{N:Aller-retour}**: выбери **platform**, 3 m.",
 ]),
 ('tip', "Так можно сделать и врага, который патрулирует. Чтобы платформа везла игрока, лучше возьми [поведение](guide:comportement) **{N:Plateforme mobile}**: узлы не нужны."),

 ('h2', "Сохранить лучший счёт", 'record'),
 ('p', "Когда счёт больше рекорда, рекорд получает его значение."),
 ('img', 'bases/{langue}/record.png', "{N:Variable changée} → {N:Si variable} → {N:Modifier variable} · {N:Valeur de variable}"),
 ('ul', [
  "**Сначала**: создай две переменные, **score** и **record**, которые начинаются с 0.",
  "**{N:Variable changée}**: выбери **score**.",
  "**{N:Si variable}**: выбери **record**, **{N:est plus petite que}**.",
  "**{N:Modifier variable}**: выбери **record**.",
  "**{N:Valeur de variable}**: выбери **score**. Соедини его зелёный ромб с двумя полями, как на картинке.",
 ]),
 ('tip', "Чтобы рекорд вернулся в следующий раз, возьми ещё карточку [Сохранить счёт при закрытии игры](#garder-partie) с двумя изменениями: выбери **record** вместо **score** и присоедини **{N:Modifier variable}** (**score**, 0) после **{N:Reprendre la partie}**, чтобы счёт снова начинался с 0."),

 ('h2', "Вращать объект", 'tourner'),
 ('p', "С начала игры колесо вращается без остановки."),
 ('img', 'bases/{langue}/tourner.png', "{N:Au démarrage} → {N:Tourner}"),
 ('ul', [
  "**{N:Tourner}**: выбери **wheel**, 90 °/s.",
 ]),
 ('tip', "90 °/с — это один оборот за 4 секунды. С -90 оно вращается в другую сторону."),

 ('h2', "Тряска экрана", 'trembler'),
 ('p', "Когда **player** касается врага, экран трясётся и слышен удар."),
 ('img', 'bases/{langue}/trembler.png', "{N:Quand touche un tag} → {N:Tremblement} → {N:Jouer un son}"),
 ('ul', [
  "**Сначала**: напиши **enemy** в поле **{N:Tag}** каждого врага.",
  "**{N:Quand touche un tag}**: выбери **player**, **{N:Tag}** = **enemy**.",
  "**{N:Tremblement}**: 0.4 s.",
  "**{N:Jouer un son}**: выбери **{N:Coup}**.",
 ]),
 ('tip', "Пусть тряска будет короткой: хватит меньше полсекунды."),

 ('h2', "Звёзды, когда подбираешь предмет", 'etoiles'),
 ('p', "Монета исчезает в небольшом дожде из звёзд."),
 ('img', 'bases/{langue}/etoiles.png', "{N:Quand touche un tag} → {N:Salve de particules} → {N:Détruire}"),
 ('ul', [
  "**Сначала**: напиши **coin** в поле **{N:Tag}** каждой монеты.",
  "**{N:Quand touche un tag}**: выбери **player**, **{N:Tag}** = **coin**.",
  "**{N:Salve de particules}**: выбери **{N:L'objet concerné}**, **{N:Étoiles}**.",
  "**{N:Détruire}**: выбери **{N:L'objet concerné}**. Это монета, которой только что коснулись.",
 ]),
 ('tip', "**{N:Détruire}** ставь последним. Для очков присоедини в конце **{N:Ajouter à variable}**."),

 ('h2', "Переместиться в точное место", 'glisser'),
 ('p', "Нажатие на **btn1** плавно перемещает **player** в нужную точку за 1 секунду."),
 ('img', 'bases/{langue}/glisser.png', "{N:Au clic sur un objet} → {N:Glisser vers un point}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: выбери **btn1**.",
  "**{N:Glisser vers un point}**: выбери **player**, 1 s, **{N:X}** = 4, **{N:Y}** = 1.",
 ]),
 ('tip', "Точка X = 0, Y = 0 — это середина сцены. Чтобы оказаться там сразу, возьми **{N:Placer à}**."),

 ('h2', "Прыгать касанием экрана", 'toucher-ecran'),
 ('p', "Коснись экрана в любом месте: **player** прыгает."),
 ('img', 'bases/{langue}/toucher_ecran.png', "{N:Au toucher de l'écran} → {N:Sauter}"),
 ('ul', [
  "**Сначала**: поведение **player** — **{N:Tombe (gravité)}**, поведение пола — **{N:Solide (ne bouge pas)}**.",
  "**{N:Sauter}**: выбери **player**, 2 m.",
 ]),
 ('tip', "Удобно на телефоне: кнопка не нужна."),

 ('h2', "Двигаться джойстиком", 'joystick'),
 ('p', "Игрок толкает джойстик, и **player** идёт в эту сторону."),
 ('img', 'bases/{langue}/joystick.png', "{N:Au démarrage} → {N:Bouger au joystick}"),
 ('ul', [
  "**{N:Bouger au joystick}**: выбери **player**, 4 m/s.",
 ]),
 ('tip', "Джойстик сам появляется на экране во время игры. Чтобы двигаться быстрее, увеличь м/с."),

 ('h2', "Не выходить за экран", 'rester-ecran'),
 ('p', "Края экрана останавливают **player**."),
 ('img', 'bases/{langue}/rester_ecran.png', "{N:Au démarrage} → {N:Garder dans l'écran}"),
 ('ul', [
  "**{N:Garder dans l'écran}**: выбери **player**, **{N:Oui}**.",
 ]),
 ('tip', "Чтобы он появлялся с другой стороны, возьми вместо этого **{N:Traverser l'écran}**."),

 ('h2', "Положить предмет на место", 'poser'),
 ('p', "Перетащи **apple** пальцем. Если отпустить на **basket**, ты победил."),
 ('img', 'bases/{langue}/poser.png', "{N:Quand on lâche un objet} → {N:Si se touchent} → {N:Petit message}"),
 ('ul', [
  "**Сначала**: поведение **apple** — **{N:Glissé au doigt}**, где **{N:Gravité (0 = flotte)}** = 0 и **{N:Freinage}** = 10: предмет остаётся там, где его отпустили.",
  "**{N:Quand on lâche un objet}**: выбери **apple**.",
  "**{N:Si se touchent}**: выбери **apple**, **basket**.",
  "**{N:Petit message}**: **{N:Le texte}** = **Победа!**",
 ]),
 ('tip', "С выходом **{N:non}** можно вернуть предмет на место: присоедини **{N:Remettre au départ}**."),

 ('h2', "Изменить текст", 'changer-texte'),
 ('p', "Нажатие на **btn1** меняет надпись на экране."),
 ('img', 'bases/{langue}/changer_texte.png', "{N:Au clic sur un objet} → {N:Modifier le texte}"),
 ('ul', [
  "**Сначала**: добавь объект **{N:Texte}** и назови его **text**.",
  "**{N:Au clic sur un objet}**: выбери **btn1**.",
  "**{N:Modifier le texte}**: выбери **text**, **{N:Le texte}** = **Привет!**",
 ]),
 ('tip', "Чтобы показать переменную, напиши её имя в фигурных скобках, например `{score}`."),

 ('h2', "Мигать при ударе", 'clignoter'),
 ('p', "Когда **player** касается врага, он мигает 1 секунду."),
 ('img', 'bases/{langue}/clignoter.png', "{N:Quand touche un tag} → {N:Clignoter}"),
 ('ul', [
  "**Сначала**: напиши **enemy** в поле **{N:Tag}** каждого врага.",
  "**{N:Quand touche un tag}**: выбери **player**, **{N:Tag}** = **enemy**.",
  "**{N:Clignoter}**: выбери **player**, 1 s.",
 ]),
 ('tip', "Чтобы ещё и терять жизнь, возьми карточку [Потерять жизнь](#perdre-vie) и присоедини в конце **{N:Clignoter}**."),

 ('h2', "Враг, который выдерживает 3 удара", 'plusieurs-coups'),
 ('p', "Каждое нажатие на врага отнимает у него одну жизнь. После третьего он исчезает."),
 ('img', 'bases/{langue}/plusieurs_coups.png', "{N:Au démarrage} → {N:Donner de la vie} · {N:Au clic sur un objet} → {N:Enlever de la vie} · {N:Quand n'a plus de vie} → {N:Détruire}"),
 ('ul', [
  "**{N:Donner de la vie}**: выбери **enemy**, **{N:Points de vie}** = 3.",
  "**{N:Au clic sur un objet}**: выбери **enemy**.",
  "**{N:Enlever de la vie}**: выбери **enemy**, **{N:Combien}** = 1.",
  "**{N:Quand n'a plus de vie}**: выбери **enemy**.",
  "**{N:Détruire}**: выбери **enemy**.",
 ]),
 ('tip', "С пулей: начни с **{N:Quand touche un tag}**, как в карточке [Уничтожить врага пулей](#toucher-ennemi), и выбери **{N:L'objet concerné}** в **{N:Enlever de la vie}**."),

 ('h2', "Полоска жизни", 'barre-vie'),
 ('p', "Маленькая полоска над **player** показывает, сколько жизней осталось."),
 ('img', 'bases/{langue}/barre_vie.png', "{N:Au démarrage} → {N:Barre au-dessus} · {N:Variable changée} · {N:Valeur de variable}"),
 ('ul', [
  "**Сначала**: создай переменную **lives**, целое число, которое начинается с 3.",
  "**{N:Barre au-dessus}**: выбери **player**, **{N:Maximum}** = 3.",
  "**{N:Variable changée}**: выбери **lives**.",
  "**{N:Valeur de variable}**: выбери **lives**. Соедини его зелёный ромб с полем **{N:Valeur}**.",
 ]),
 ('tip', "Оба события ведут к одному узлу: полоска видна с начала и меняется с каждой потерянной жизнью. Потерять жизнь: [Потерять жизнь](#perdre-vie)."),

 ('h2', "Не стрелять слишком быстро", 'tir-delai'),
 ('p', "Даже если нажимать **btn1** очень быстро, вылетает не больше одной пули за 0,5 секунды."),
 ('img', 'bases/{langue}/tir_delai.png', "{N:Au clic sur un objet} → {N:Pas plus souvent que} → {N:Tirer}"),
 ('ul', [
  "**Сначала**: подготовь пулю, как в карточке [Выстрелить пулей](#tirer).",
  "**{N:Au clic sur un objet}**: выбери **btn1**.",
  "**{N:Pas plus souvent que}**: 0.5 s.",
  "**{N:Tirer}**: выбери **player**, **bullet**, 8 m/s.",
 ]),
 ('tip', "Присоедини **{N:Tirer}** к выходу **{N:oui}**. Подходит и для прыжка или удара мечом."),

 ('h2', "Начать заново, когда время вышло", 'temps-fini'),
 ('p', "Через 30 секунд сцена начинается заново."),
 ('img', 'bases/{langue}/temps_fini.png', "{N:Au démarrage} → {N:Compte à rebours} · {N:Fin du compte à rebours} → {N:Recommencer la scène}"),
 ('ul', [
  "**{N:Compte à rebours}**: **{N:Nom}** = **timer**, **{N:Secondes}** = 30.",
  "**{N:Fin du compte à rebours}**: **{N:Nom}** = **timer**.",
 ]),
 ('tip', "Напиши одно и то же имя в обоих узлах. Чтобы показывать секунды на экране, лучше возьми карточку [Обратный отсчёт](#temps)."),

 ('h2', "Плавно сменить сцену", 'fondu'),
 ('p', "Нажатие на **btn1**: экран становится чёрным, потом появляется новая сцена."),
 ('img', 'bases/{langue}/fondu.png', "{N:Au clic sur un objet} → {N:Aller à la scène en fondu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: выбери **btn1**.",
  "**{N:Aller à la scène en fondu}**: выбери **Level 2**, 0.5 s.",
 ]),
 ('tip', "Чтобы переход был медленнее, поставь 1 с."),

 ('h2', "Выключить и включить звук", 'couper-son'),
 ('p', "**btn1** выключает все звуки, **btn2** снова включает их."),
 ('img', 'bases/{langue}/couper_son.png', "{N:Au clic sur un objet} → {N:Volume général} · {N:Au clic sur un objet} → {N:Volume général}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: выбери **btn1**.",
  "**{N:Volume général}**: выбери **{N:Tout}**, 0 %.",
  "**{N:Au clic sur un objet}**: выбери **btn2**.",
  "**{N:Volume général}**: выбери **{N:Tout}**, 100 %.",
 ]),
 ('tip', "Чтобы выключить только музыку, выбери **{N:Musique}** вместо **{N:Tout}**."),

 ('h2', "Кнопка выхода", 'quitter'),
 ('p', "Нажатие на **btn1** закрывает игру."),
 ('img', 'bases/{langue}/quitter.png', "{N:Au clic sur un objet} → {N:Quitter le jeu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: выбери **btn1**.",
 ]),
 ('tip', "В YopNext игра останавливается, и ты возвращаешься к своему проекту."),
]
