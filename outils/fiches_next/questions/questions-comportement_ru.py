# Русский перевод questions-comportement.py (та же форма, что T["en"] ; {N:...} оставлены как есть).
T = {
 "titre_page": "Вопросы о поведении объекта (⚙) | Yop2D Next",
 "description": "Лестница, платформа насквозь снизу, лифт, подбираемые предметы, кнопки, зона касания, анимации, наклон телефона: всё об окне ⚙ в Yop2D Next простыми словами.",
 "h1": "Вопросы о поведении объекта (⚙)",
 "carte": ["Вопросы о поведении (⚙)", "Лестница, лифт, кнопки, зона касания…"],
 "blocs": [
  ["p", "Окно **{N:⚙ Comportement de l'objet}** открывается из Инспектора: нажми на объект, потом на эту кнопку. Вот самые частые вопросы о его настройках. Чтобы выбрать подходящее поведение, смотри [Какое поведение выбрать?](guide:faire-choisir-comportement)."],
  ["tip", "Непонятное слово? Смотри [Слова Yop2D](guide:glossaire)."],
  ["h2", "Как сделать лестницу?", "echelle"],
  ["bloc", [["ol", [
    "Поставь лестницу (картинку или **{N:Carré}**). Нажми на неё, потом **{N:⚙ Comportement de l'objet}**: оставь **{N:Décor}** и отметь **{N:Une échelle}** в части **{N:③ IL EST AUSSI… (plusieurs choix)}**.",
    "Твой герой должен быть **{N:Personnage de plateforme}**, и **{N:Peut grimper aux échelles}** должно стоять на **{N:oui}** (так уже стоит с самого начала).",
    "В игре: поставь героя перед лестницей и толкни джойстик вверх или вниз. С кнопками: **{N:Bouton haut}** и **{N:Bouton bas}**.",
    "Чтобы слезть с лестницы: прыгни или толкни джойстик вбок. Анимация **{N:Sur l'échelle}** играет сама, если она есть у твоего персонажа (имя с « climb » или « grimpe »)."]]]],
  ["tip", "Герой, которым управляют узлы (**{N:Commandes}**: **{N:Aucune}**): поставь **{N:Peut grimper aux échelles}** на **{N:oui}**. Когда твои узлы поднимают его по лестнице, он держится за неё и не падает."],
  ["h2", "Как сделать платформу, сквозь которую можно запрыгнуть снизу?", "traversable-par-dessous"],
  ["bloc", [["ul", [
    "Нажми на платформу → **{N:⚙ Comportement de l'objet}** → **{N:Sol / mur}**, потом отметь **{N:Traversable par dessous}**.",
    "Герой пролетает сквозь неё снизу и встаёт сверху, как во многих платформерах.",
    "Эта галочка есть у **{N:Sol / mur}** и у **{N:Ascenseur (va et vient)}**."]]]],
  ["h2", "Как сделать лифт?", "ascenseur"],
  ["bloc", [["ul", [
    "Выбери **{N:Ascenseur (va et vient)}**: платформа двигается сама и везёт то, что на ней стоит. Она начинает с того места, где стоит в сцене.",
    "**{N:Il part vers}**: **{N:Le haut}**, **{N:Le bas}**, **{N:La droite}** или **{N:La gauche}**. **{N:Distance}**: от **{N:Courte}** до **{N:Très longue}**. Настрой ещё **{N:Vitesse}** и **{N:Pause à chaque bout}**.",
    "**{N:Il part}**: **{N:Tout de suite}** или **{N:Quand on monte dessus}**.",
    "**{N:Si quelqu'un est écrasé}**: **{N:Le repousse}**, **{N:Recommence la scène}** или **{N:Retire une vie}** (нужна переменная « vies »).",
    "Шаг за шагом: [Движущаяся платформа](guide:faire-plateforme-mobile)."]]]],
  ["h2", "Как сделать предмет, который можно подобрать?", "ramassable"],
  ["bloc", [["ul", [
    "Дай предмету тег (например **piece**), потом: **{N:Quand un objet touche un tag}** (твой герой, тег **piece**) → **{N:Détruire un objet}** (**{N:L'objet impliqué (l'objet touché)}**) → **{N:Ajouter à une variable}** (счёт, +1).",
    "Для инвентаря: **{N:Ajouter à l'inventaire}** (переменная типа **{N:Liste d'inventaire}**), потом уничтожь предмет или спрячь его узлом **{N:Visibilité}**: **{N:Si dans l'inventaire}** найдёт его в обоих случаях.",
    "Полные примеры: [Показать счёт](guide:faire-score), [Дверь и ключ](guide:faire-cle-porte)."]]]],
  ["h2", "Как играть, наклоняя телефон?", "pencher-telephone"],
  ["bloc", [["ul", [
    "Катящийся шарик: **{N:⚙ Comportement de l'objet}** → **{N:Physique réaliste}**, **{N:Type d'objet}** на **{N:Normal (tombe, est poussé)}**, потом отметь **{N:Bille : roule quand on penche le téléphone}**. Он катится и не падает (вид сверху) и отскакивает от объектов **{N:Sol / mur}**.",
    "Персонаж: **{N:⚙ Comportement de l'objet}** → **{N:Personnage vu de dessus}** или **{N:Personnage de plateforme}**, затем **{N:Commandes}**: **{N:Incliner}**. Чтобы персонаж-платформер прыгал, выбери **{N:Bouton pour sauter}**.",
    "Для своих узлов: `inclinaison.x` и `inclinaison.y` идут от -1 до 1 (например, **{N:À chaque image}** → **{N:Pousser un objet}** с «Добавить X» `=inclinaison.x * 6`). «Ноль» — это то, как игрок держит телефон при запуске игры. **{N:Remettre l'inclinaison à zéro}** задаёт его заново (например, кнопкой «Выровнять»).",
    "Нужен настоящий телефон или планшет: попробуй через **{N:Jouer}**."]]]],
  ["h2", "Как двигать героя кнопками, а не джойстиком?", "commandes-boutons"],
  ["bloc", [["ol", [
    "Поставь свои кнопки: **{N:Ajouter}** → **{N:Interactifs}** → **{N:Bouton d'action}** (или любую картинку). Дай им понятные имена: влево, вправо, прыжок…",
    "Нажми на героя → **{N:⚙ Comportement de l'objet}** → **{N:Commandes}**: **{N:Boutons}**.",
    "Выбери объект для каждой строки: **{N:Bouton gauche}**, **{N:Bouton droite}**; для героя с видом сверху или того, кто лазает, ещё **{N:Bouton haut}** и **{N:Bouton bas}**; для героя платформера — **{N:Bouton pour sauter}**.",
    "В игре герой двигается, пока палец лежит на кнопке. Можно нажимать несколькими пальцами сразу."]]]],
  ["h2", "Зачем нужна зона касания (« {N:Où il se cogne} »)?", "zone-contact"],
  ["bloc", [["ul", [
    "Это часть объекта, которая упирается в стены и касается других объектов (и для **{N:Quand un objet touche un tag}** тоже).",
    "**{N:Tout l'objet}**: вся картинка. **{N:Sur mesure}**: прямоугольник, который ты задаёшь сам, меньше картинки.",
    "Где: часть **{N:④ ZONE DE CONTACT}**, строка **{N:Où il se cogne}** → **{N:Sur mesure}**, потом **{N:Largeur de la zone}**, **{N:Hauteur de la zone}**, **{N:Décalage X de la zone}**, **{N:Décalage Y de la zone}**. Можно ещё тянуть за ручки на самом объекте.",
    "Это полезно, когда вокруг картинки пустое место, волосы или меч: герой застревает или его задевают слишком издалека."]]]],
  ["h2", "Как выбрать анимации, которые играют сами?", "animations-auto"],
  ["bloc", [["ul", [
    "Для **{N:Personnage de plateforme}** или **{N:Personnage vu de dessus}**: часть **{N:ANIMATIONS JOUÉES TOUTES SEULES}**, строка **{N:Animations automatiques}** на **{N:oui}**.",
    "Yop2D находит каждую анимацию по имени: « walk » (или marche), « idle » (repos), « jump » (saut), « climb » (grimpe), « crouch » (accroupi). Несколько персонажей? Начни с имени объекта: « hero_walk ».",
    "Чтобы выбрать другую, нажми на строку (**{N:Immobile}**, **{N:Marche}**, **{N:En l'air}**, **{N:Sur l'échelle}**, **{N:Bas au sol}**), потом на анимацию. **{N:Vitesse des animations}** задаёт их скорость.",
    "На **{N:non}** ты выбираешь сам узлом **{N:Jouer l'animation}**. Шаг за шагом: [Анимация по движению](guide:faire-animations)."]]]],
  ["h2", "Зачем нужно « {N:La vitesse suit une variable (en %)} »?", "vitesse-variable"],
  ["bloc", [["ul", [
    "Скорость объекта следует за переменной, в процентах: 100 = скорость, которую ты задал, 50 = вдвое медленнее, 0 = он не двигается, 200 = вдвое быстрее.",
    "Где: под **{N:Vitesse}**, строка **{N:La vitesse suit une variable (en %)}** → выбери свою переменную. Сначала создай её (например **energy**, начальное значение 100).",
    "Потом твои узлы меняют переменную: в грязи **{N:Modifier une variable}** energy = 50; с бонусом — 150. Смотри [Создать и использовать переменную](guide:faire-variable)."]]]],
  ["h2", "Зачем нужно « {N:Emporte ce qui est posé dessus} »?", "emporte"],
  ["bloc", [["ul", [
    "Для **{N:Sol / mur}**, который ты двигаешь сам: герой, стоящий на нём, едет вместе с ним, а не остаётся на месте и не падает.",
    "Где: **{N:Sol / mur}**, потом отметь **{N:Emporte ce qui est posé dessus}**.",
    "Двигай эту землю узлом **{N:Jouer le mouvement (étapes)}** (инструмент **{N:Créer un mouvement}**) или **{N:Suivre le parcours}** (инструмент **{N:Créer un parcours}**).",
    "Проще: **{N:Ascenseur (va et vient)}** двигается сам и уже везёт то, что на нём стоит."]]]],
  ["h2", "Как поменять поведение во время игры?", "changer-en-jeu"],
  ["bloc", [["ul", [
    "Узел **{N:Changer le comportement}** (категория **{N:Mouvements & IA}**).",
    "Он меняет **{N:Comment il bouge}** (от **{N:Décor}** до **{N:Glissé avec le doigt}**, а также **{N:Ascenseur (va et vient)}** и **{N:Physique réaliste}**), **{N:Vitesse}**, **{N:Hauteur de saut}** и лестницу. **{N:(ne pas changer)}** оставляет как было.",
    "Пример: игрок дёргает рычаг → ящик становится **{N:Tombe et rebondit}** и падает.",
    "Он также меняет **{N:Commandes}** героя: **{N:Joystick}**, **{N:Boutons}** или **{N:Aucune}** (тогда героем управляют узлы). Чтобы скорость менялась плавно: **{N:La vitesse suit une variable (en %)}** (выше)."]]]],
  ["h2", "Зачем нужны направления (4, вид iso, влево / вправо)?", "directions"],
  ["bloc", [["ul", [
    "Это настройка **{N:Personnage vu de dessus}**, строка **{N:Directions}**. Герой всегда ходит во все стороны: этот выбор говорит, какие **анимации** он использует.",
    "**{N:4 (haut bas gauche droite)}**: по одной анимации на каждое направление, например « walk_up », « walk_down », « walk_left », « walk_right » (и « idle_up »…).",
    "**{N:Vue iso}**: для карты из ромбов. 4 диагональных направления (« walk_ne », « walk_nw », « walk_se », « walk_sw »), и вверх-вниз он идёт медленнее, как по ромбу.",
    "**{N:Gauche / droite}**: одна анимация, она отражается, когда герой идёт влево. Шаг за шагом: [Игра с видом сверху](guide:faire-vue-dessus)."]]]],
  ["h2", "Как сделать игру на двоих с 2 джойстиками?", "deux-joysticks"],
  ["bloc", [["ul", [
    "Поставь **2 {N:Joystick}** (один слева, другой справа) и **2 героев**, например 2 **{N:Personnage vu de dessus}**.",
    "Коснись 1-го джойстика → Инспектор → **{N:Objet piloté}**: выбери 1-го героя. Сделай то же со 2-м джойстиком и 2-м героем.",
    "В игре каждый игрок двигает своего героя своим джойстиком. Герой, которого не выбрал ни один джойстик, следует за первым свободным джойстиком."]]]],
  ["tip", "Про скорость и высоту прыжка смотри [Изменить высоту прыжка](guide:faire-hauteur-saut) и [Где найти…?](guide:ou-trouver). Персонаж и его управление: [Вопросы о персонаже](guide:questions-personnage)."]
 ]
}
