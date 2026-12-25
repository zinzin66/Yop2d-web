"""Page « Les bases avec les nœuds » (YopD), langue : ar. Mini fiches de quelques nœuds. Mise en forme : voir outils/generer_yopd.py ; recettes et images : recettes.py."""
TITRE = "الأساسيات باستخدام العقد"
MENU = "الأساسيات باستخدام العقد"
SOUS_TITRE = "بطاقات صغيرة: صورة واحدة، بضع عقد، والإعدادات. هذا كل شيء."
DESCRIPTION = "بطاقات صغيرة للمبتدئين في YopD: تحريك عنصر، القفز، النقاط، الأرواح، تغيير المشهد، تشغيل صوت… صورة للعقد الموصولة وإعداداتها."
DEPUIS = "الأسماء **btn1** و**player** و**coin**… مجرد أمثلة: استخدم أسماء عناصرك."
PIED = "YopD · الأساسيات باستخدام العقد"
BLOCS = [
 ('ul', [
  "[تحريك عنصر بزر](#deplacer-bouton)",
  "[التقدم ما دام الزر مضغوطًا](#tenir)",
  "[القفز بزر](#sauter)",
  "[عرض النقاط](#afficher-score)",
  "[جمع قطعة نقود](#ramasser)",
  "[خسارة روح](#perdre-vie)",
  "[البدء من جديد عند نفاد الأرواح](#recommencer)",
  "[فعل شيء عندما تصبح النقاط 10](#score-10)",
  "[تغيير المشهد](#changer-scene)",
  "[إخفاء عنصر وإظهاره](#cacher-montrer)",
  "[تشغيل صوت](#jouer-son)",
  "[الانتظار ثم الفعل](#attendre)",
 ]),

 ('h2', "تحريك عنصر بزر", 'deplacer-bouton'),
 ('p', "مع كل لمسة على **btn1** يتقدم **player** مترًا واحدًا إلى اليمين."),
 ('img', 'bases/{langue}/deplacer_bouton.png', "{N:Au clic sur un objet} ← {N:Déplacer de}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: اختر **btn1**.",
  "**{N:Déplacer de}**: اختر **player**، **{N:X en plus}** = 1، **{N:Y en plus}** = 0.",
 ]),
 ('tip', "إلى اليسار: `X = -1`. إلى الأعلى: `X = 0` و `Y = 1`. المسافات بالمتر: مع 10 سيخرج العنصر بسرعة من الشاشة."),

 ('h2', "التقدم ما دام الزر مضغوطًا", 'tenir'),
 ('p', "يتقدم **player** ما دام الإصبع على **btn1**، ويتوقف عند رفعه."),
 ('img', 'bases/{langue}/tenir.png', "{N:Au clic sur un objet} ← {N:Avancer} · {N:Fin de clic sur un objet} ← {N:Arrêter}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: اختر **btn1**.",
  "**{N:Avancer}**: اختر **player**، `3 m/s`.",
  "**{N:Fin de clic sur un objet}**: اختر **btn1**.",
  "**{N:Arrêter}**: اختر **player**.",
 ]),
 ('tip', "هاتان سلسلتان صغيرتان منفصلتان. للذهاب إلى اليسار ضع `-3`."),

 ('h2', "القفز بزر", 'sauter'),
 ('p', "مع كل لمسة على **btn1** يقفز **player**."),
 ('img', 'bases/{langue}/sauter.png', "{N:Au clic sur un objet} ← {N:Sauter}"),
 ('ul', [
  "**أولًا**: سلوك **player** هو **{N:Tombe (gravité)}**، وسلوك الأرض هو **{N:Solide (ne bouge pas)}**.",
  "**{N:Au clic sur un objet}**: اختر **btn1**.",
  "**{N:Sauter}**: اختر **player**، `2 m`.",
 ]),
 ('tip', "مع [السلوك](guide:comportement) **{N:Personnage de plateforme}** يكون زر القفز موجودًا أصلًا: لا حاجة إلى أي عقدة."),

 ('h2', "عرض النقاط", 'afficher-score'),
 ('p', "كل لمسة على **btn1** تضيف نقطة واحدة، والنص على الشاشة يتغير وحده."),
 ('img', 'bases/{langue}/afficher_score.png', "{N:Au clic sur un objet} ← {N:Ajouter à variable}"),
 ('ul', [
  "**أولًا**: أنشئ متغيرًا باسم **score**، وهو عدد صحيح يبدأ من 0 ([الطريقة](guide:variables)).",
  "**{N:Texte}**: ضع عنصر **{N:Texte}** واكتب فيه `Score: {score}`. أثناء اللعب يتحول `{score}` إلى الرقم. بدون أي عقدة!",
  "**{N:Au clic sur un objet}**: اختر **btn1**.",
  "**{N:Ajouter à variable}**: اختر **score**، **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "ينجح هذا مع كل متغيراتك، مثلًا `Lives: {lives}`."),

 ('h2', "جمع قطعة نقود", 'ramasser'),
 ('p', "عندما يلمس **player** قطعة نقود، تختفي وتزيد النقاط بمقدار 1. هذه العقد الثلاث تكفي لكل القطع."),
 ('img', 'bases/{langue}/ramasser.png', "{N:Quand touche un tag} ← {N:Détruire} ← {N:Ajouter à variable}"),
 ('ul', [
  "**أولًا**: في إعدادات كل قطعة، اكتب **coin** في خانة **{N:Tag}**. إنها علامة مشتركة بين عدة عناصر.",
  "**{N:Quand touche un tag}**: اختر **player**، **{N:Tag}** = **coin**.",
  "**{N:Détruire}**: اختر **{N:L'objet concerné}**. إنها القطعة التي لُمست للتو.",
  "**{N:Ajouter à variable}**: اختر **score**، **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "لإضافة صوت، صِل **{N:Jouer un son}** في النهاية."),

 ('h2', "خسارة روح", 'perdre-vie'),
 ('p', "عندما يلمس **player** عدوًا، يخسر روحًا."),
 ('img', 'bases/{langue}/perdre_vie.png', "{N:Quand touche un tag} ← {N:Ajouter à variable}"),
 ('ul', [
  "**أولًا**: أنشئ متغيرًا باسم **lives** يبدأ من 3، واكتب **enemy** في خانة **{N:Tag}** لكل عدو.",
  "**{N:Quand touche un tag}**: اختر **player**، **{N:Tag}** = **enemy**.",
  "**{N:Ajouter à variable}**: اختر **lives**، **{N:Combien en plus}** = `-1`.",
 ]),
 ('tip', "لكسب روح، افعل الشيء نفسه مع 1 بدلًا من `-1`."),

 ('h2', "البدء من جديد عند نفاد الأرواح", 'recommencer'),
 ('p', "حالما يصل **lives** إلى 0، تبدأ اللعبة من جديد مع كل الأرواح."),
 ('img', 'bases/{langue}/recommencer.png', "{N:Variable changée} ← {N:Si variable} ← {N:Recommencer le jeu}"),
 ('ul', [
  "**{N:Variable changée}**: اختر **lives**.",
  "**{N:Si variable}**: اختر **lives**، **{N:est au plus}**، 0.",
 ]),
 ('tip', "صِل العقدة الأخيرة بالمخرج **{N:oui}**. هذه البطاقة مكملة لبطاقة «خسارة روح»."),

 ('h2', "فعل شيء عندما تصبح النقاط 10", 'score-10'),
 ('p', "حالما يصل **score** إلى 10، تظهر رسالة."),
 ('img', 'bases/{langue}/score_10.png', "{N:Variable changée} ← {N:Si variable} ← {N:Petit message}"),
 ('ul', [
  "**{N:Variable changée}**: اختر **score**.",
  "**{N:Si variable}**: اختر **score**، **{N:est égale à}**، 10.",
  "**{N:Petit message}**: **{N:Le texte}** = **لقد فزت!**",
 ]),
 ('tip', "إذا كان ممكنًا أن تقفز النقاط من 9 إلى 12، فاختر **{N:est au moins}** بدلًا من **{N:est égale à}**. صِل العقدة الأخيرة بالمخرج **{N:oui}**."),

 ('h2', "تغيير المشهد", 'changer-scene'),
 ('p', "لمسة على **btn1** تفتح مشهدًا آخر."),
 ('img', 'bases/{langue}/changer_scene.png', "{N:Au clic sur un objet} ← {N:Aller à la scène}"),
 ('ul', [
  "**أولًا**: أنشئ المشهد الثاني.",
  "**{N:Au clic sur un objet}**: اختر **btn1**.",
  "**{N:Aller à la scène}**: اختر **Level 2**.",
 ]),
 ('tip', "لانتقال أنعم، استخدم العقدة **{N:Aller à la scène en fondu}**."),

 ('h2', "إخفاء عنصر وإظهاره", 'cacher-montrer'),
 ('p', "**btn1** يخفي **player**، و**btn2** يعيده."),
 ('img', 'bases/{langue}/cacher_montrer.png', "{N:Au clic sur un objet} ← {N:Cacher} · {N:Au clic sur un objet} ← {N:Montrer}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: اختر **btn1**.",
  "**{N:Cacher}**: اختر **player**.",
  "**{N:Au clic sur un objet}**: اختر **btn2**.",
  "**{N:Montrer}**: اختر **player**.",
 ]),
 ('tip', "مع **{N:Détruire}** يختفي العنصر نهائيًا. ومع **{N:Cacher}** يمكنه أن يعود."),

 ('h2', "تشغيل صوت", 'jouer-son'),
 ('p', "مع كل لمسة على **btn1** نسمع صوتًا."),
 ('img', 'bases/{langue}/jouer_son.png', "{N:Au clic sur un objet} ← {N:Jouer un son}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: اختر **btn1**.",
  "**{N:Jouer un son}**: اختر **{N:Pièce}**.",
 ]),
 ('tip', "الأصوات التي أضفتها إلى مشروعك موجودة في القائمة نفسها."),

 ('h2', "الانتظار ثم الفعل", 'attendre'),
 ('p', "بعد ثانيتين من اللمس على **btn1** يختفي **player**."),
 ('img', 'bases/{langue}/attendre.png', "{N:Au clic sur un objet} ← {N:Attendre} ← {N:Cacher}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: اختر **btn1**.",
  "**{N:Attendre}**: `2 s`.",
  "**{N:Cacher}**: اختر **player**.",
 ]),
 ('tip', "أثناء الانتظار تستمر بقية اللعبة."),
]
