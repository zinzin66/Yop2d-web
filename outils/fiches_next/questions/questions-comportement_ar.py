T = {
 "titre_page": "أسئلة عن سلوك الكائن (⚙) | Yop2D Next",
 "description": "سلّم، منصة تعبرها من الأسفل، مصعد، أشياء تُلتقط، أزرار، منطقة الاصطدام، الحركات، إمالة الهاتف: نافذة ⚙ في Yop2D Next بشرح بسيط.",
 "h1": "أسئلة عن سلوك الكائن (⚙)",
 "carte": ["أسئلة عن السلوك (⚙)", "سلّم، مصعد، أزرار، منطقة الاصطدام…"],
 "blocs": [
  ["p", "تُفتح نافذة **{N:⚙ Comportement de l'objet}** من المفتش: المس كائنًا، ثم هذا الزر. هذه أكثر الأسئلة عن إعداداتها. لتختار السلوك المناسب، انظر [أي سلوك أختار؟](guide:faire-choisir-comportement)."],
  ["tip", "كلمة لا تفهمها؟ انظر [كلمات Yop2D](guide:glossaire)."],
  ["h2", "كيف أصنع سلّمًا؟", "echelle"],
  ["bloc", [["ol", [
   "ضع السلّم (صورة أو **{N:Carré}**). المسه، ثم **{N:⚙ Comportement de l'objet}**: أبقِ **{N:Décor}** وضع علامة على **{N:Une échelle}**، في جزء **{N:③ IL EST AUSSI… (plusieurs choix)}**.",
   "يجب أن يكون بطلك **{N:Personnage de plateforme}**، مع **{N:Peut grimper aux échelles}** على **{N:oui}** (هو كذلك من البداية).",
   "في اللعبة: ضع البطل أمام السلّم وادفع عصا التحكم إلى الأعلى أو الأسفل. بالأزرار: **{N:Bouton haut}** و**{N:Bouton bas}**.",
   "لتترك السلّم: اقفز، أو ادفع عصا التحكم إلى الجانب. حركة **{N:Sur l'échelle}** تعمل وحدها إن كانت لشخصيتك واحدة (اسم فيه « climb » أو « grimpe »)."]]]],
  ["tip", "بطل تحركه العقد (**{N:Commandes}** على **{N:Aucune}**): اجعل **{N:Peut grimper aux échelles}** على **{N:oui}**. عندما تحركه عقدك إلى أعلى السلم، يتمسك به ولا يسقط."],
  ["h2", "كيف أصنع منصة أعبرها بالقفز من الأسفل؟", "traversable-par-dessous"],
  ["bloc", [["ul", [
   "المس المنصة ← **{N:⚙ Comportement de l'objet}** ← **{N:Sol / mur}**، ثم ضع علامة على **{N:Traversable par dessous}**.",
   "يقفز البطل عبرها من الأسفل ويهبط فوقها، كما في كثير من ألعاب المنصات.",
    "هذا المربع موجود في **{N:Sol / mur}** وفي **{N:Ascenseur (va et vient)}**."]]]],
  ["h2", "كيف أصنع مصعدًا؟", "ascenseur"],
  ["bloc", [["ul", [
   "اختر **{N:Ascenseur (va et vient)}**: تتحرك المنصة وحدها وتحمل ما يقف عليها. تبدأ من مكانها في المشهد.",
   "**{N:Il part vers}**: **{N:Le haut}** أو **{N:Le bas}** أو **{N:La droite}** أو **{N:La gauche}**. **{N:Distance}**: من **{N:Courte}** إلى **{N:Très longue}**. واضبط أيضًا **{N:Vitesse}** و**{N:Pause à chaque bout}**.",
   "**{N:Il part}**: **{N:Tout de suite}**، أو **{N:Quand on monte dessus}**.",
   "**{N:Si quelqu'un est écrasé}**: **{N:Le repousse}** أو **{N:Recommence la scène}** أو **{N:Retire une vie}** (تحتاج إلى متغير « vies »).",
   "خطوة بخطوة: [منصة تتحرك](guide:faire-plateforme-mobile)."]]]],
  ["h2", "كيف أصنع شيئًا يمكن التقاطه؟", "ramassable"],
  ["bloc", [["ul", [
   "أعطِ الكائن وسمًا (مثلًا **piece**)، ثم: **{N:Quand un objet touche un tag}** (بطلك، الوسم **piece**) ← **{N:Détruire un objet}** (**{N:L'objet impliqué (l'objet touché)}**) ← **{N:Ajouter à une variable}** (النقاط، ‎+1).",
   "لصنع حقيبة أغراض: **{N:Ajouter à l'inventaire}** (متغير من نوع **{N:Liste d'inventaire}**)، ثم دمّر الكائن أو أخفِه بـ **{N:Visibilité}**: **{N:Si dans l'inventaire}** يجده في الحالتين.",
   "أمثلة كاملة: [عرض النقاط](guide:faire-score)، [باب ومفتاح](guide:faire-cle-porte)."]]]],
  ["h2", "كيف ألعب بإمالة الهاتف؟", "pencher-telephone"],
  ["bloc", [["ul", [
   "كرة تتدحرج: **{N:⚙ Comportement de l'objet}** ← **{N:Physique réaliste}**، و**{N:Type d'objet}** على **{N:Normal (tombe, est poussé)}**، ثم ضع علامة على **{N:Bille : roule quand on penche le téléphone}**. تتدحرج دون أن تسقط (منظر من الأعلى) وترتدّ عن كائنات **{N:Sol / mur}**.",
    "شخصية: **{N:⚙ Comportement de l'objet}** ← **{N:Personnage vu de dessus}** أو **{N:Personnage de plateforme}**، ثم **{N:Commandes}** على **{N:Incliner}**. لكي تقفز شخصية المنصات، اختر **{N:Bouton pour sauter}**.",
    "لعقدك الخاصة: `inclinaison.x` و`inclinaison.y` بين -1 و1 (مثلًا **{N:À chaque image}** ← **{N:Pousser un objet}** مع إضافة X `=inclinaison.x * 6`). «الصفر» هو طريقة إمساك اللاعب للهاتف عند بدء اللعبة. **{N:Remettre l'inclinaison à zéro}** يعيد ضبطه (مثلًا بزر «إعادة التوسيط»).",
   "تحتاج إلى هاتف أو جهاز لوحي حقيقي: جرّب بـ **{N:Jouer}**."]]]],
  ["h2", "كيف أحرّك البطل بالأزرار بدل عصا التحكم؟", "commandes-boutons"],
  ["bloc", [["ol", [
   "ضع أزرارك: **{N:Ajouter}** ← **{N:Interactifs}** ← **{N:Bouton d'action}** (أو أي صورة). أعطها أسماء واضحة: يسار، يمين، قفز…",
   "المس البطل ← **{N:⚙ Comportement de l'objet}** ← **{N:Commandes}**: **{N:Boutons}**.",
   "اختر الكائن لكل سطر: **{N:Bouton gauche}**، **{N:Bouton droite}**؛ لبطل يُرى من الأعلى أو يتسلّق، أيضًا **{N:Bouton haut}** و**{N:Bouton bas}**؛ لبطل منصات، **{N:Bouton pour sauter}**.",
   "في اللعبة، يتحرك البطل ما دام الإصبع على الزر. عدة أصابع معًا تعمل."]]]],
  ["h2", "ما فائدة منطقة الاصطدام (« {N:Où il se cogne} »)؟", "zone-contact"],
  ["bloc", [["ul", [
   "هي جزء الكائن الذي يصطدم بالجدران ويلمس الكائنات الأخرى (وأيضًا لـ **{N:Quand un objet touche un tag}**).",
   "**{N:Tout l'objet}**: الصورة كلها. **{N:Sur mesure}**: مستطيل تضبطه أنت، أصغر من الصورة.",
   "أين: جزء **{N:④ ZONE DE CONTACT}**، سطر **{N:Où il se cogne}** ← **{N:Sur mesure}**، ثم **{N:Largeur de la zone}** و**{N:Hauteur de la zone}** و**{N:Décalage X de la zone}** و**{N:Décalage Y de la zone}**. يمكنك أيضًا سحب المقابض على الكائن.",
   "مفيدة عندما يكون حول الصورة فراغ، أو شعر، أو سيف: يعلق البطل، أو يُصاب من بعيد جدًا."]]]],
  ["h2", "كيف أختار الحركات التي تعمل وحدها؟", "animations-auto"],
  ["bloc", [["ul", [
   "لـ **{N:Personnage de plateforme}** أو **{N:Personnage vu de dessus}**: جزء **{N:ANIMATIONS JOUÉES TOUTES SEULES}**، سطر **{N:Animations automatiques}** على **{N:oui}**.",
   "يجد Yop2D كل حركة من اسمها: « walk » (أو marche)، « idle » (repos)، « jump » (saut)، « climb » (grimpe)، « crouch » (accroupi). عدة شخصيات؟ ابدأ باسم الكائن: « hero_walk ».",
   "لتختار حركة أخرى، المس السطر (**{N:Immobile}**، **{N:Marche}**، **{N:En l'air}**، **{N:Sur l'échelle}**، **{N:Bas au sol}**)، ثم الحركة. **{N:Vitesse des animations}** يضبط سرعتها.",
   "على **{N:non}**، تختار أنت بعقدة **{N:Jouer l'animation}**. خطوة بخطوة: [حركة تتبع التنقل](guide:faire-animations)."]]]],
  ["h2", "ما فائدة « {N:La vitesse suit une variable (en %)} »؟", "vitesse-variable"],
  ["bloc", [["ul", [
   "سرعة الكائن تتبع متغيرًا، بالنسبة المئوية: 100 = السرعة التي ضبطتها، 50 = نصف السرعة، 0 = يتوقف عن الحركة، 200 = ضعف السرعة.",
   "أين: تحت **{N:Vitesse}**، سطر **{N:La vitesse suit une variable (en %)}** ← اختر متغيرك. أنشئه أولًا (مثلًا **energy**، قيمته في البداية 100).",
   "ثم تغيّر عُقدك المتغير: في الوحل، **{N:Modifier une variable}** ‏energy = 50؛ مع مكافأة، 150. انظر [إنشاء متغير واستعماله](guide:faire-variable)."]]]],
  ["h2", "ما فائدة « {N:Emporte ce qui est posé dessus} »؟", "emporte"],
  ["bloc", [["ul", [
   "لـ **{N:Sol / mur}** تحرّكه أنت: البطل الواقف عليه يتحرك معه، بدل أن يبقى في مكانه ويسقط.",
   "أين: **{N:Sol / mur}**، ثم ضع علامة على **{N:Emporte ce qui est posé dessus}**.",
   "حرّك هذه الأرض بـ **{N:Jouer le mouvement (étapes)}** (أداة **{N:Créer un mouvement}**) أو **{N:Suivre le parcours}** (أداة **{N:Créer un parcours}**).",
   "أبسط: **{N:Ascenseur (va et vient)}** يتحرك وحده ويحمل من قبل ما يقف عليه."]]]],
  ["h2", "كيف أغيّر السلوك أثناء اللعب؟", "changer-en-jeu"],
  ["bloc", [["ul", [
   "عقدة **{N:Changer le comportement}** (فئة **{N:Mouvements & IA}**).",
   "تغيّر **{N:Comment il bouge}** (من **{N:Décor}** إلى **{N:Glissé avec le doigt}**، وأيضًا **{N:Ascenseur (va et vient)}** و**{N:Physique réaliste}**)، و**{N:Vitesse}**، و**{N:Hauteur de saut}**، والسلّم. **{N:(ne pas changer)}** يُبقي القيمة.",
   "مثال: يسحب اللاعب ذراعًا ← يصبح الصندوق **{N:Tombe et rebondit}** ويسقط.",
   "وتغيّر أيضًا **{N:Commandes}** البطل: **{N:Joystick}** أو **{N:Boutons}** أو **{N:Aucune}** (عندها تقود العُقد البطل). لسرعة تتغيّر بهدوء: **{N:La vitesse suit une variable (en %)}** (في الأعلى)."]]]],
  ["h2", "ما فائدة الاتجاهات (4، منظر iso، يسار / يمين)؟", "directions"],
  ["bloc", [["ul", [
   "هو إعداد لـ **{N:Personnage vu de dessus}**، سطر **{N:Directions}**. البطل يتحرك دائمًا في كل الاتجاهات: هذا الاختيار يحدد أي **حركات** يستعمل.",
   "**{N:4 (haut bas gauche droite)}**: حركة لكل اتجاه، مثلًا « walk_up »، « walk_down »، « walk_left »، « walk_right » (و« idle_up »…).",
   "**{N:Vue iso}**: لخريطة من بلاطات على شكل معيّن. 4 اتجاهات مائلة (« walk_ne »، « walk_nw »، « walk_se »، « walk_sw ») ويتحرك إلى الأعلى أو الأسفل أبطأ، كما على معيّن.",
   "**{N:Gauche / droite}**: حركة واحدة فقط، تنقلب عندما يذهب يسارًا. خطوة بخطوة: [لعبة بمنظر من الأعلى](guide:faire-vue-dessus)."]]]],
  ["h2", "كيف أصنع لعبة للاعبَين بعصوَي تحكم؟", "deux-joysticks"],
  ["bloc", [["ul", [
    "ضع **2 {N:Joystick}** (واحدة يسارًا وواحدة يمينًا) و**بطلَين**، مثلًا 2 **{N:Personnage vu de dessus}**.",
    "المس عصا التحكم الأولى ← المفتش ← **{N:Objet piloté}**: اختر البطل الأول. افعل الشيء نفسه مع العصا الثانية والبطل الثاني.",
    "في اللعبة، يحرك كل لاعب بطله بعصاه. البطل الذي لم تختره أي عصا يتبع أول عصا تحكم حرة."]]]],
  ["tip", "للسرعة وارتفاع القفز، انظر [تغيير ارتفاع القفز](guide:faire-hauteur-saut) و[أين أجد…؟](guide:ou-trouver). الشخصية وأزرار التحكم بها: [أسئلة عن الشخصية](guide:questions-personnage)."],
 ]
}
