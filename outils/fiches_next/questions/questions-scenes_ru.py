# Русский перевод questions-scenes.py (та же форма, что T["en"] ; {N:...} оставлены как есть).
T = {
 "titre_page": "Вопросы о сценах, HUD и меню игры | Yop2D Next",
 "description": "HUD, кнопки «Ещё раз» и «Выход», кнопка «назад», меню уровней, списки, вкладки, звёзды, шкалы, замедление, вибрация: ответы для Yop2D Next по шагам.",
 "h1": "Вопросы о сценах, HUD и меню игры",
 "carte": ["Сцены, HUD и меню", "HUD, «Ещё раз», «Выход», списки, вкладки, звёзды…"],
 "blocs": [
  ["p", "Экраны твоей игры (меню, уровни, конец) и элементы интерфейса: HUD, кнопки «Ещё раз» и «Выход», списки, вкладки, звёзды, шкалы… Названия **жирным** — это те, что ты видишь в Yop2D Next."],
  ["tip", "Непонятное слово? Смотри [Слова Yop2D](guide:glossaire)."],

  ["h2", "Что такое HUD?", "c-est-quoi-hud"],
  ["bloc", [["ul", [
   "**HUD** — это **сцена поверх игры**, как стекло в окне: счёт, жизни, кнопка паузы, джойстик… У неё свой **{N:Blueprint}**.",
   "Она не двигается вместе с камерой, остаётся открытой, когда меняется сцена, и работает даже на паузе. Она работает и поверх 3D-сцены.",
   "Как сделать: **{N:Nouvelle scène}** → **{N:Scène 2D}**, назови её **HUD**. В Blueprint игровой сцены: **{N:Au démarrage}** → **{N:Ouvrir un HUD}** (Сцена **HUD**). **{N:Fermer le HUD}** закрывает его.",
   "Один HUD за раз: если открыть другой, первый закроется. Полный пример: [Меню паузы](guide:faire-pause)."]]]],

  ["h2", "Как сделать кнопку «Ещё раз»?", "bouton-rejouer"],
  ["bloc", [["ul", [
   "Добавь кнопку (**{N:Ajouter}** → **{N:Interactifs}** → **{N:Bouton avec texte}**) с именем **replay**. Blueprint: **{N:Au clic sur un objet}** (Объект **replay**) → **{N:Modifier une variable}** (Переменная **score**, Значение **0**) → **{N:Recommencer la scène}**.",
   "**{N:Recommencer la scène}** ставит объекты на места, но **не сбрасывает переменные игры** (счёт, жизни…): сначала верни их сам, как выше.",
   "В меню паузы не нужно сначала ставить **{N:Reprendre le jeu}**: **{N:Recommencer la scène}** и **{N:Changer de scène}** сами снимают паузу и возвращают обычную скорость игры.",
   "Чтобы играть снова с первого уровня: **{N:Changer de scène}** (Сцена **Level1**) вместо **{N:Recommencer la scène}**."]]]],

  ["h2", "Как сделать кнопку «Выход»?", "bouton-quitter"],
  ["bloc", [["ul", [
   "**{N:Au clic sur un objet}** (Объект **quit**) → **{N:Quitter le jeu}**. Готовая игра (APK, Google Play) закрывается.",
   "Когда ты пробуешь игру кнопкой **{N:Jouer}**, это только останавливает игру, как кнопка **■**: Yop2D остаётся открытым.",
   "В **веб-игре** страница не может закрыть сама себя: игра начинается сначала. Там кнопка «Выход» не нужна."]]]],

  ["h2", "Как отвечать на кнопку «назад» телефона?", "bouton-retour-telephone"],
  ["bloc", [["ul", [
   "Если ничего не делать: кнопка «назад» **останавливает игру** (готовая игра закрывается).",
   "Чтобы выбрать, что будет: событие **{N:Bouton retour pressé}**, в Blueprint сцены или HUD. Пример: **{N:Bouton retour pressé}** → **{N:Mettre le jeu en pause}**, потом покажи своё меню паузы ([Меню паузы](guide:faire-pause)).",
   "Как только это событие есть, кнопка «назад» **больше не закрывает** игру: добавь в меню кнопку **{N:Quitter le jeu}**.",
   "Если открыто окно истории (журнал, сохранения…), сначала закрывается оно. В веб-игре клавиша **Esc** на клавиатуре делает то же самое."]]]],

  ["h2", "Как сделать меню уровней (с уровнями, которые надо открыть)?", "menu-niveaux"],
  ["bloc", [["ol", [
   "Одна сцена на уровень: **Level1**, **Level2**, **Level3**. Создай переменную игры **level_max**, которая в начале равна **1** ([Создать переменную](guide:faire-variable)).",
   "В сцене меню: **{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Liste qui défile}**, с именем **menu**. **{N:Réglages et style…}** → **{N:Les choix (un par ligne)}**: Level1, Level2, Level3 (точные имена сцен).",
   "Blueprint меню: **{N:Au démarrage}** → **{N:Charger les variables depuis un fichier}**.",
   "**{N:Quand un élément d'interface change}** (Объект **menu**) → **{N:Si une variable…}** (Переменная **level_max**, Сравнение **больше чем**, Значение `=menu.progression`) → Истина: **{N:Aller à la scène (par son nom)}** (Имя сцены `=menu.texte`). Ложь: **{N:Afficher une fenêtre d'alerte}** («Ещё не открыто!»).",
   "В конце уровня 1: **{N:Si une variable…}** (**level_max** меньше чем **2**) → Истина: **{N:Modifier une variable}** (**level_max**, **2**) → **{N:Sauvegarder les variables dans un fichier}**. То же самое с **3** в конце уровня 2."]]]],
  ["tip", "`=menu.progression` — это номер нажатой строки (0 для первой), `=menu.texte` — её текст. Смотри ещё [Сохранить счёт после закрытия игры](guide:faire-sauvegarde)."],

  ["h2", "Как сделать звёзды в конце уровня (★★★)?", "etoiles-fin-niveau"],
  ["bloc", [["ol", [
   "В сцене конца: **{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Étoiles}**, с именем **stars**.",
   "**{N:Réglages et style…}**: **{N:Nombre d'étoiles}** **3**, **{N:Étoiles allumées au départ}** **0**, и сними галочку **{N:Le joueur peut toucher les étoiles (pour noter)}**.",
   "Blueprint: **{N:Au démarrage}** → **{N:Définir la progression}** (Объект **stars**, Новый прогресс `=score / 10`).",
   "Здесь 10 очков = 1 звезда, 30 очков = 3 звезды (никогда не больше числа звёзд). Поменяй 10 под свою игру."]]]],

  ["h2", "Как сделать выпадающий список (сложность, язык)?", "liste-deroulante"],
  ["bloc", [["ul", [
   "**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Liste de choix}**. В игре игрок нажимает на неё: список открывается крупно, он выбирает.",
   "**{N:Réglages et style…}** → **{N:Les choix (un par ligne)}**: Легко, Нормально, Сложно. **{N:Choix au départ (0 = le 1er, -1 = aucun)}**: тот, что виден в начале.",
   "Проще всего: **{N:Variable qui reçoit la valeur (facultatif)}** → **{N:Nouvelle variable…}** (например, **mode**). Она получает выбранный текст. Чтобы ответить: **{N:Selon la valeur}** (Проверяемое значение `=mode`, Случай 1 **Легко**, Случай 2 **Нормально**, Случай 3 **Сложно**).",
   "Для языка игры: варианты **fr**, **en**, **es**… и переменная **langue**: фразы, написанные на нескольких языках, следуют этому выбору ([Текст на нескольких языках](guide:faire-langues)).",
   "Чтобы изменить список во время игры: **{N:Changer les choix d'une liste}** (варианты через запятую)."]]]],

  ["h2", "Как сделать вкладки (Настройки / Звук / Управление)?", "onglets"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Onglets}**. **{N:Réglages et style…}** → **{N:Les choix (un par ligne)}**: Настройки, Звук, Управление.",
   "Поставь по **{N:Panneau}** на каждую вкладку (та же категория), с именами **p_options**, **p_sound**, **p_controls**.",
   "Положи кнопки и тексты в их панель: в списке объектов левой панели нажми на объект и держи, потом перетащи его на панель (он станет её ребёнком).",
   "В **{N:Réglages et style…}** вкладок → **{N:Le panneau de chaque onglet (un nom d'objet par ligne, dans le même ordre)}**: p_options, p_sound, p_controls.",
   "В игре нажатие на вкладку показывает её панель и прячет остальные. Узлы добавлять не нужно."]]]],

  ["h2", "Как сделать флажок или выбор одного варианта?", "case-a-cocher-choix-unique"],
  ["bloc", [["ul", [
   "**{N:Case à cocher}**: да / нет (например, «Музыка»). **{N:Choix unique}**: несколько вариантов, горит только один (Легко / Нормально / Сложно). Оба есть в **{N:Ajouter}** → **{N:Éléments d'interface}**.",
   "В **{N:Réglages et style…}**: **{N:Variable qui reçoit la valeur (facultatif)}**. Флажок кладёт туда **1** (отмечен) или **0**; выбор одного варианта кладёт текст варианта (написанный в **{N:Les choix (un par ligne)}**).",
   "Чтобы ответить: **{N:Si une variable…}** (флажок: равно **1**), **{N:Selon la valeur}** (выбор одного варианта) или событие **{N:Quand un élément d'interface change}**.",
   "Переменная меняется, когда игрок нажимает на элемент: дай ей то же начальное значение, что у элемента. С переключателем так же: [Переключатель ВКЛ / ВЫКЛ](guide:faire-interrupteur)."]]]],

  ["h2", "Как сделать круглую шкалу (перезарядка)?", "jauge-ronde"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Jauge ronde}**, с именем **cooldown**. **{N:Réglages et style…}**: **{N:Valeur mini}** **0**, **{N:Valeur maxi}** **100**.",
   "Blueprint: **{N:À chaque image}** → **{N:Ajouter à une variable}** (Переменная **charge**, Добавляемое значение **1**) → **{N:Définir la progression}** (Объект **cooldown**, Новый прогресс `=charge`).",
   "При выстреле: **{N:Au clic sur un objet}** (твоя кнопка) → **{N:Si une variable…}** (**charge** не меньше **100**) → Истина: выстрел, потом **{N:Modifier une variable}** (**charge**, **0**).",
   "Шкала никогда не поднимается выше своего максимума. Для быстрой перезарядки добавляй **2** вместо **1**."]]]],

  ["h2", "Как сделать кнопку серой (пока недоступна)?", "griser-bouton"],
  ["bloc", [["ul", [
   "Узел **{N:Activer / désactiver un élément}**: Объект **buy**, Элемент становится **{N:Désactiver (grisé)}**. **{N:Activer}** снова делает его рабочим, **{N:L'inverse de maintenant}** переключает его.",
   "Пример: **{N:Quand une variable change}** (**coins**) → **{N:Si une variable…}** (**coins** меньше чем **10**) → Истина: отключить; Ложь: включить.",
   "Серая с самого начала: **{N:Réglages et style…}** → **{N:Désactivé (grisé, ne réagit pas)}**. У **{N:Bouton avec texte}** может быть ещё **{N:Image quand il est désactivé}**.",
   "Серая кнопка совсем не реагирует: ни звука, ни вибрации, и **{N:Au clic sur un objet}** (как и другие события касания) не срабатывает."]]]],

  ["h2", "Как показать окно с сообщением (предупреждение)? А для Да / Нет?", "fenetre-alerte"],
  ["bloc", [["ul", [
   "Узел **{N:Afficher une fenêtre d'alerte}**: заголовок, сообщение и **только одна кнопка** (сначала OK, её текст можно изменить).",
   "Пока окно открыто, игра на паузе (это настройка узла). Остальная цепочка запускается, когда игрок нажимает кнопку.",
   "Для **Да / Нет**: **{N:Poser un choix}** (два ответа, у каждого свой путь), смотри [Вопрос с 2 ответами](guide:faire-question). Или своё окно с двумя **{N:Bouton avec texte}** в HUD, как [меню паузы](guide:faire-pause)."]]]],

  ["h2", "Как заставить телефон вибрировать?", "vibrer"],
  ["bloc", [["ul", [
   "Узел **{N:Vibration}**: длительность в миллисекундах (**100** = лёгкий толчок, **1000** = 1 секунда). Пример: **{N:Quand un objet touche un tag}** (**hero**, **enemy**) → **{N:Vibration}** (**200**).",
   "Для элемента интерфейса: **{N:Réglages et style…}** → **{N:Vibration quand on le touche}**.",
   "В **{N:Menu}** → **{N:Créer le jeu}** галочка **{N:Autoriser les vibrations du jeu}** должна оставаться (сначала она стоит). Телефон без вибромотора ничего не делает."]]]],

  ["h2", "Как замедлить время (замедленная съёмка)?", "ralenti"],
  ["bloc", [["ul", [
   "Узел **{N:Vitesse du jeu (ralenti)}**: **0.5** = в два раза медленнее, **1** = обычно, **2** = в два раза быстрее.",
   "Пример: **{N:Vitesse du jeu (ralenti)}** (**0.3**) → **{N:Attendre}** (**1**) → **{N:Vitesse du jeu (ralenti)}** (**1**).",
   "Потом верни **1**: скорость остаётся, пока ты её не изменишь. **{N:Changer de scène}** и **{N:Recommencer la scène}** тоже возвращают её к **1**.",
   "Для очень короткого удара (удар, взрыв): **{N:Arrêt sur image (impact)}**, например **0.06** секунды. Игра сама возвращает свою скорость."]]]],

  ["h2", "Как изменить экран запуска игры?", "ecran-demarrage"],
  ["bloc", [["ul", [
   "**{N:Ajouter}** → **{N:Outils}** → **{N:Écran de démarrage du jeu}**. Или **{N:Menu}** → **{N:Créer le jeu}** → часть **{N:Écran de démarrage du jeu}** → **{N:Créer ou modifier…}**.",
   "Ты выбираешь: **{N:Image}** (фон, логотип), **{N:Titre et texte}**, **{N:Entrée, sortie et filtre}**, **{N:Son et durée}** (музыка), **{N:Fait avec Yop2D Next (au choix)}**. Всё сохраняется само.",
   "Он показывается, когда запускается **готовая игра** (APK, Google Play, веб-игра), перед первой сценой, но не при **{N:Jouer}**: чтобы его увидеть, есть кнопка **▶ {N:Voir}**. **{N:Ne pas en avoir}** убирает его.",
   "Это не заставка с кнопкой «Играть»: для неё смотри [Заставка игры](guide:faire-ecran-titre)."]]]],

  ["tip", "Чтобы переходить с экрана на экран: [Сменить сцену](guide:faire-changer-scene), [Переход между двумя сценами](guide:faire-transition), [Следующий уровень](guide:faire-niveau-suivant), [Экран настроек](guide:faire-reglages), [Ползунок и его значение](guide:faire-curseur)."]
 ]
}
