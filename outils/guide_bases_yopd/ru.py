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
]
