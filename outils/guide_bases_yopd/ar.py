"""Page « Les bases avec les nœuds » (YopNext), langue : ar. Mini fiches de quelques nœuds. Mise en forme : voir outils/generer_yopd.py ; recettes et images : recettes.py."""
TITRE = "الأساسيات باستخدام العقد"
MENU = "الأساسيات باستخدام العقد"
SOUS_TITRE = "بطاقات صغيرة: صورة واحدة، بضع عقد، والإعدادات. هذا كل شيء."
DESCRIPTION = "بطاقات صغيرة للمبتدئين في YopNext: تحريك عنصر، القفز، النقاط، الأرواح، تغيير المشهد، تشغيل صوت… صورة للعقد الموصولة وإعداداتها."
DEPUIS = "الأسماء **btn1** و**player** و**coin**… مجرد أمثلة: استخدم أسماء عناصرك."
PIED = "YopNext · الأساسيات باستخدام العقد"
BLOCS = [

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
 ('tip', "في المحرر، للانتقال بسرعة من مشهد إلى آخر: المس اسم المشهد في الأعلى، ثم المس المشهد المطلوب **مرتين**. يُفتح المشهد وتُغلق النافذة."),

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

 ('h2', "إطلاق رصاصة", 'tirer'),
 ('p', "مع كل لمسة على **btn1** يطلق **player** رصاصة أمامه."),
 ('img', 'bases/{langue}/tirer.png', "{N:Au clic sur un objet} ← {N:Tirer}"),
 ('ul', [
  "**أولًا**: ضع عنصر **bullet** خارج الشاشة. إنه النموذج: كل طلقة تصنع نسخة منه.",
  "**{N:Au clic sur un objet}**: اختر **btn1**.",
  "**{N:Tirer}**: اختر **player**، **bullet**، `8 m/s`.",
 ]),
 ('tip', "في **{N:Tirer}** اختر أولًا من يطلق، ثم الرصاصة. تختفي الرصاصة وحدها عندما تخرج من الشاشة."),

 ('h2', "تدمير عدو برصاصة", 'toucher-ennemi'),
 ('p', "عندما تلمس رصاصة عدوًا، يختفي العدو."),
 ('img', 'bases/{langue}/toucher_ennemi.png', "{N:Quand touche un tag} ← {N:Détruire}"),
 ('ul', [
  "**أولًا**: اكتب **enemy** في خانة **{N:Tag}** لكل عدو.",
  "**{N:Quand touche un tag}**: اختر **bullet**، **{N:Tous ses pareils}**، **{N:Tag}** = **enemy**.",
  "**{N:Détruire}**: اختر **{N:L'objet concerné}**. إنه العدو الذي أصيب للتو.",
 ]),
 ('tip', "هذه البطاقة مكملة لبطاقة «إطلاق رصاصة». لكسب النقاط، صِل **{N:Ajouter à variable}** في النهاية."),

 ('h2', "عدو يطارد اللاعب", 'poursuivre'),
 ('p', "منذ بداية اللعبة يتجه العدو نحو **player** ويتبعه في كل مكان."),
 ('img', 'bases/{langue}/poursuivre.png', "{N:Au démarrage} ← {N:Poursuivre}"),
 ('ul', [
  "**{N:Poursuivre}**: اختر **enemy**، **player**، `2 m/s`.",
 ]),
 ('tip', "اختر أولًا من يطارد، ثم من يُطارَد. لتعطي اللاعب فرصة، اجعل العدو أبطأ منه."),

 ('h2', "إظهار أعداء باستمرار", 'apparaitre'),
 ('p', "كل ثانيتين يسقط عدو جديد من أعلى الشاشة، وفي مكان مختلف كل مرة."),
 ('img', 'bases/{langue}/apparaitre.png', "{N:Toutes les} ← {N:Créer une copie à} · {N:Nombre au hasard}"),
 ('ul', [
  "**أولًا**: ضع عنصر **enemy** خارج الشاشة، مع [السلوك](guide:comportement) **{N:Tombe (gravité)}**. إنه النموذج.",
  "**{N:Toutes les}**: `2 s`.",
  "**{N:Créer une copie à}**: اختر **enemy**، **{N:Y}** = 5.",
  "**{N:Nombre au hasard}**: **{N:De}** = `-6`، **{N:À}** = 6. صِل المعيّن الأخضر الخاص بها بخانة **{N:X}**.",
 ]),
 ('tip', "العقدة الخضراء تعطي رقمًا مختلفًا كل مرة. ليأتي الأعداء دائمًا من المكان نفسه، احذفها واكتب رقمًا في **{N:X}**."),

 ('h2', "لمس عنصر ليختفي", 'toucher-detruire'),
 ('p', "تلمس البالون: يختفي وتكسب نقطة واحدة."),
 ('img', 'bases/{langue}/toucher_detruire.png', "{N:Au clic sur un objet} ← {N:Détruire} ← {N:Ajouter à variable}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: اختر **balloon**.",
  "**{N:Détruire}**: اختر **balloon**.",
  "**{N:Ajouter à variable}**: اختر **score**، **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "يمكن لمس العنصر مثل الزر: لا حاجة إلى وضع زر فوقه."),

 ('h2', "مفتاح يفتح بابًا", 'cle-porte'),
 ('p', "عندما يلمس **player** المفتاح، يختفي المفتاح والباب. الطريق مفتوح!"),
 ('img', 'bases/{langue}/cle_porte.png', "{N:Quand se touchent} ← {N:Détruire} ← {N:Détruire}"),
 ('ul', [
  "**أولًا**: سلوك الباب هو **{N:Solide (ne bouge pas)}**: إنه يسد الطريق.",
  "**{N:Quand se touchent}**: اختر **player**، **key**.",
  "**{N:Détruire}**: اختر **key**.",
  "**{N:Détruire}**: اختر **door**.",
 ]),
 ('tip', "لإضافة صوت باب، صِل **{N:Jouer un son}** في النهاية."),

 ('h2', "معرفة متى ندخل إلى منطقة", 'zone'),
 ('p', "المنطقة مستطيل **غير مرئي أثناء اللعب**. تُطلق شيئًا عندما يدخلها **player**، وشيئًا آخر عندما يخرج منها: رسالة، باب، فخ، خط النهاية…"),
 ('img', 'bases/{langue}/zone_scene.png', "في المحرر نرى المنطقة: إنها المستطيل الأخضر المحدد."),
 ('img', 'bases/{langue}/zone.png', "{N:Quand se touchent} ← {N:Petit message} · {N:Ne se touchent plus} ← {N:Petit message}"),
 ('ul', [
  "**أولًا**: المس **{N:+ Ajouter...}** ← **{N:Zone}**. ضعها حيث تريد، ثم اسحب مقابضها لتكبيرها.",
  "**{N:Quand se touchent}**: اختر **player**، **{N:Zone}**.",
  "**{N:Petit message}**: **{N:Le texte}** = **مرحبًا!**",
  "**{N:Ne se touchent plus}**: اختر **player**، **{N:Zone}**.",
  "**{N:Petit message}**: **{N:Le texte}** = **إلى اللقاء!**",
 ]),
 ('img', 'bases/{langue}/zone_jeu.png', "أثناء اللعب هي غير مرئية، لكن **player** داخلها فعلًا: تظهر الرسالة. الخط المتقطع المضاف هنا يبيّن مكانها."),
 ('tip', "بدلًا من الرسالة، صِل ما تريد: **{N:Détruire}**، **{N:Jouer un son}**، **{N:Aller à la scène}**…"),
 ('tip', "المنطقة لا توقف **player**: إنه يعبرها. لتجعلها جدارًا غير مرئي، اختر [السلوك](guide:comportement) **{N:Solide (ne bouge pas)}**. واترك المنطقة مستقيمة: إذا أدرتها، تبقى تتفاعل كأنها مستقيمة."),

 ('h2', "العودة إلى البداية عند السقوط", 'tomber'),
 ('p', "إذا سقط **player** في حفرة، يعود إلى المكان الذي كان فيه في البداية."),
 ('img', 'bases/{langue}/tomber.png', "{N:Tombe dans le vide} ← {N:Remettre au départ}"),
 ('ul', [
  "**{N:Tombe dans le vide}**: اختر **player**.",
  "**{N:Remettre au départ}**: اختر **player**.",
 ]),
 ('tip', "لخسارة روح أيضًا، صِل **{N:Ajouter à variable}** في النهاية، مع **lives** و `-1`."),

 ('h2', "الكاميرا تتبع اللاعب", 'camera-suit'),
 ('p', "تتحرك الصورة مع **player**: يمكن أن تكون مرحلتك أكبر بكثير من الشاشة."),
 ('img', 'bases/{langue}/camera_suit.png', "{N:Au démarrage} ← {N:La caméra suit}"),
 ('ul', [
  "**{N:La caméra suit}**: اختر **player**.",
 ]),
 ('tip', "ضع ديكورًا في المشهد. على خلفية فارغة لا نرى أن الكاميرا تتحرك."),

 ('h2', "عد تنازلي", 'temps'),
 ('p', "ينقص الوقت 1 كل ثانية ويتوقف عند 0."),
 ('img', 'bases/{langue}/temps.png', "{N:Toutes les} ← {N:Si variable} ← {N:Ajouter à variable}"),
 ('ul', [
  "**أولًا**: أنشئ متغيرًا باسم **time** يبدأ من 30، وضع عنصر **{N:Texte}** تكتب فيه `Time: {time}`.",
  "**{N:Toutes les}**: `1 s`.",
  "**{N:Si variable}**: اختر **time**، **{N:est plus grande que}**، 0.",
  "**{N:Ajouter à variable}**: اختر **time**، **{N:Combien en plus}** = `-1`.",
 ]),
 ('tip', "لفعل شيء عند انتهاء الوقت، استخدم بطاقة [فعل شيء عندما تصبح النقاط 10](#score-10)، مع **time** و 0. صِل العقدة الأخيرة بالمخرج **{N:oui}**."),

 ('h2', "رقم عشوائي", 'hasard'),
 ('p', "كل لمسة على **btn1** تسحب رقمًا من 1 إلى 6، مثل حجر النرد."),
 ('img', 'bases/{langue}/hasard.png', "{N:Au clic sur un objet} ← {N:Tirer au hasard}"),
 ('ul', [
  "**أولًا**: أنشئ متغيرًا باسم **number**، وضع عنصر **{N:Texte}** تكتب فيه `{number}`.",
  "**{N:Au clic sur un objet}**: اختر **btn1**.",
  "**{N:Tirer au hasard}**: اختر **number**، **{N:De}** = 1، **{N:À}** = 6.",
 ]),
 ('tip', "لاحتمال واحد من اثنين، اسحب رقمًا من 1 إلى 2."),

 ('h2', "إضافة موسيقى", 'musique'),
 ('p', "تبدأ الموسيقى مع اللعبة وتتكرر باستمرار."),
 ('img', 'bases/{langue}/musique.png', "{N:Au démarrage} ← {N:Jouer une musique}"),
 ('ul', [
  "**أولًا**: أضف موسيقى إلى **{N:Assets}** في مشروعك، أو اصنعها باستخدام [أداة الموسيقى](guide:musique).",
  "**{N:Jouer une musique}**: اختر **game**.",
 ]),
 ('tip', "تستمر الموسيقى عند تغيير المشهد. لإيقافها: **{N:Arrêter la musique}**."),

 ('h2', "الاحتفاظ بالنقاط عند إغلاق اللعبة", 'garder-partie'),
 ('p', "تُحفظ النقاط عند كل تغيير، وتعود عند تشغيل اللعبة من جديد."),
 ('img', 'bases/{langue}/garder_partie.png', "{N:Variable changée} ← {N:Garder la partie} · {N:Au démarrage} ← {N:Reprendre la partie}"),
 ('ul', [
  "**{N:Variable changée}**: اختر **score**.",
 ]),
 ('tip', "تُحفظ كل متغيرات اللعبة، لا النقاط فقط. للبدء من الصفر: **{N:Effacer la partie gardée}**."),

 ('h2', "إيقاف اللعبة مؤقتًا", 'pause'),
 ('p', "**btn1** يوقف كل شيء، و**btn2** يعيد تشغيل اللعبة."),
 ('img', 'bases/{langue}/pause.png', "{N:Au clic sur un objet} ← {N:Pause du jeu} · {N:Au clic sur un objet} ← {N:Pause du jeu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: اختر **btn1**.",
  "**{N:Pause du jeu}**: اختر **{N:Mettre en pause}**.",
  "**{N:Au clic sur un objet}**: اختر **btn2**.",
  "**{N:Pause du jeu}**: اختر **{N:Reprendre}**.",
 ]),
 ('tip', "تبقى الأزرار تعمل أثناء التوقف: هكذا يمكن المتابعة."),

 ('h2', "جعل شخصية تتكلم", 'dialogue'),
 ('p', "عندما يلمس **player** العنصر **friend**، تظهر جملة في أسفل الشاشة."),
 ('img', 'bases/{langue}/dialogue.png', "{N:Quand se touchent} ← {N:Dire}"),
 ('ul', [
  "**{N:Quand se touchent}**: اختر **player**، **friend**.",
  "**{N:Dire}**: **{N:Qui parle}** = **friend**، **{N:Le texte}** = **مرحبًا!**",
 ]),
 ('tip', "نلمس الجملة لإغلاقها. تستمر اللعبة خلفها: لإيقافها، استخدم أيضًا بطاقة [إيقاف اللعبة مؤقتًا](#pause)."),

 ('h2', "تغيير صورة عنصر", 'changer-image'),
 ('p', "لمسة على **btn1** تعطي **player** صورة أخرى."),
 ('img', 'bases/{langue}/changer_image.png', "{N:Au clic sur un objet} ← {N:Changer l'image}"),
 ('ul', [
  "**أولًا**: **player** صورة، وهناك صورة ثانية اسمها **happy** في **{N:Assets}** في مشروعك.",
  "**{N:Au clic sur un objet}**: اختر **btn1**.",
  "**{N:Changer l'image}**: اختر **player**، **{N:Nom de l'image}** = **happy**.",
 ]),
 ('tip', "اكتب اسم الصورة كما هو تمامًا في **{N:Assets}**."),

 ('h2', "تكبير عنصر", 'grandir'),
 ('p', "لمسة على **btn1** تجعل **player** أكبر مرتين خلال نصف ثانية."),
 ('img', 'bases/{langue}/grandir.png', "{N:Au clic sur un objet} ← {N:Grandir en douceur}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: اختر **btn1**.",
  "**{N:Grandir en douceur}**: اختر **player**، **{N:Taille}** = 2، **{N:Secondes}** = 0.5.",
 ]),
 ('tip', "للعودة إلى الحجم العادي: 1. للتصغير: `0.5`."),

 ('h2', "عنصر يتبع الإصبع", 'suivre-doigt'),
 ('p', "ما دام الإصبع على الشاشة، يتجه **player** نحوه."),
 ('img', 'bases/{langue}/suivre_doigt.png', "{N:Au démarrage} ← {N:Suivre le doigt}"),
 ('ul', [
  "**{N:Suivre le doigt}**: اختر **player**، `10 m/s`.",
 ]),
 ('tip', "عند رفع الإصبع يتوقف. وحتى لا يتبعه أبدًا، ضع `0 m/s`."),

 ('h2', "منصة تذهب وتعود", 'aller-retour'),
 ('p', "منذ بداية اللعبة تتقدم المنصة 3 أمتار، ثم تعود، ثم تبدأ من جديد."),
 ('img', 'bases/{langue}/aller_retour.png', "{N:Au démarrage} ← {N:Aller-retour}"),
 ('ul', [
  "**{N:Aller-retour}**: اختر **platform**، `3 m`.",
 ]),
 ('tip', "ينجح هذا أيضًا مع عدو يقوم بدورية. لحمل اللاعب، استخدم بالأحرى [السلوك](guide:comportement) **{N:Plateforme mobile}**: بدون أي عقدة."),

 ('h2', "الاحتفاظ بأفضل نتيجة", 'record'),
 ('p', "عندما تتجاوز النقاط الرقم القياسي، يأخذ الرقم القياسي قيمتها."),
 ('img', 'bases/{langue}/record.png', "{N:Variable changée} ← {N:Si variable} ← {N:Modifier variable} · {N:Valeur de variable}"),
 ('ul', [
  "**أولًا**: أنشئ متغيرين، **score** و**record**، يبدآن من 0.",
  "**{N:Variable changée}**: اختر **score**.",
  "**{N:Si variable}**: اختر **record**، **{N:est plus petite que}**.",
  "**{N:Modifier variable}**: اختر **record**.",
  "**{N:Valeur de variable}**: اختر **score**. صِل المعيّن الأخضر الخاص بها بالخانتين، كما في الصورة.",
 ]),
 ('tip', "لاستعادة الرقم القياسي في المرة القادمة، استخدم أيضًا بطاقة [الاحتفاظ بالنقاط عند إغلاق اللعبة](#garder-partie) مع تغييرين: اختر **record** بدلًا من **score**، وصِل **{N:Modifier variable}** (**score**، 0) بعد **{N:Reprendre la partie}**، لتبدأ النقاط من 0 من جديد."),

 ('h2', "تدوير عنصر", 'tourner'),
 ('p', "منذ بداية اللعبة تدور العجلة دون توقف."),
 ('img', 'bases/{langue}/tourner.png', "{N:Au démarrage} ← {N:Tourner}"),
 ('ul', [
  "**{N:Tourner}**: اختر **wheel**، `90 °/s`.",
 ]),
 ('tip', "السرعة `90 °/s` تعني دورة كل 4 ثوانٍ. مع `-90` تدور في الاتجاه الآخر."),

 ('h2', "هز الشاشة", 'trembler'),
 ('p', "عندما يلمس **player** عدوًا، تهتز الشاشة ونسمع ضربة."),
 ('img', 'bases/{langue}/trembler.png', "{N:Quand touche un tag} ← {N:Tremblement} ← {N:Jouer un son}"),
 ('ul', [
  "**أولًا**: اكتب **enemy** في خانة **{N:Tag}** لكل عدو.",
  "**{N:Quand touche un tag}**: اختر **player**، **{N:Tag}** = **enemy**.",
  "**{N:Tremblement}**: `0.4 s`.",
  "**{N:Jouer un son}**: اختر **{N:Coup}**.",
 ]),
 ('tip', "اجعل الاهتزاز قصيرًا: أقل من نصف ثانية يكفي."),

 ('h2', "نجوم عند الجمع", 'etoiles'),
 ('p', "تختفي القطعة وسط رشّة صغيرة من النجوم."),
 ('img', 'bases/{langue}/etoiles.png', "{N:Quand touche un tag} ← {N:Salve de particules} ← {N:Détruire}"),
 ('ul', [
  "**أولًا**: اكتب **coin** في خانة **{N:Tag}** لكل قطعة نقود.",
  "**{N:Quand touche un tag}**: اختر **player**، **{N:Tag}** = **coin**.",
  "**{N:Salve de particules}**: اختر **{N:L'objet concerné}**، **{N:Étoiles}**.",
  "**{N:Détruire}**: اختر **{N:L'objet concerné}**. إنها القطعة التي لُمست للتو.",
 ]),
 ('tip', "ضع **{N:Détruire}** في الآخر. ولإضافة النقاط، صِل بعدها **{N:Ajouter à variable}**."),

 ('h2', "الذهاب إلى مكان محدد", 'glisser'),
 ('p', "لمسة على **btn1** تجعل **player** ينزلق إلى نقطة خلال ثانية واحدة."),
 ('img', 'bases/{langue}/glisser.png', "{N:Au clic sur un objet} ← {N:Glisser vers un point}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: اختر **btn1**.",
  "**{N:Glisser vers un point}**: اختر **player**، `1 s`، **{N:X}** = 4، **{N:Y}** = 1.",
 ]),
 ('tip', "النقطة `X = 0` و `Y = 0` هي وسط المشهد. للوصول إليها دفعة واحدة، استخدم **{N:Placer à}**."),

 ('h2', "القفز بلمس الشاشة", 'toucher-ecran'),
 ('p', "نلمس الشاشة في أي مكان: يقفز **player**."),
 ('img', 'bases/{langue}/toucher_ecran.png', "{N:Au toucher de l'écran} ← {N:Sauter}"),
 ('ul', [
  "**أولًا**: سلوك **player** هو **{N:Tombe (gravité)}**، وسلوك الأرض هو **{N:Solide (ne bouge pas)}**.",
  "**{N:Sauter}**: اختر **player**، `2 m`.",
 ]),
 ('tip', "عملي على الهاتف: لا حاجة إلى زر."),

 ('h2', "التحرك بعصا التحكم", 'joystick'),
 ('p', "يدفع اللاعب عصا التحكم فيتجه **player** في ذلك الاتجاه."),
 ('img', 'bases/{langue}/joystick.png', "{N:Au démarrage} ← {N:Bouger au joystick}"),
 ('ul', [
  "**{N:Bouger au joystick}**: اختر **player**، `4 m/s`.",
 ]),
 ('tip', "تظهر عصا التحكم وحدها على الشاشة أثناء اللعب. للتحرك أسرع، ارفع قيمة `m/s`."),

 ('h2', "البقاء داخل الشاشة", 'rester-ecran'),
 ('p', "تتوقف حركة **player** عند حواف الشاشة."),
 ('img', 'bases/{langue}/rester_ecran.png', "{N:Au démarrage} ← {N:Garder dans l'écran}"),
 ('ul', [
  "**{N:Garder dans l'écran}**: اختر **player**، **{N:Oui}**.",
 ]),
 ('tip', "ليعود من الجهة الأخرى، استخدم بدلًا من ذلك **{N:Traverser l'écran}**."),

 ('h2', "وضع عنصر في المكان الصحيح", 'poser'),
 ('p', "نسحب **apple** بالإصبع. إذا تركناه فوق **basket** نفوز."),
 ('img', 'bases/{langue}/poser.png', "{N:Quand on lâche un objet} ← {N:Si se touchent} ← {N:Petit message}"),
 ('ul', [
  "**أولًا**: سلوك **apple** هو **{N:Glissé au doigt}**، مع **{N:Gravité (0 = flotte)}** = 0 و**{N:Freinage}** = 10: يبقى حيث نتركه.",
  "**{N:Quand on lâche un objet}**: اختر **apple**.",
  "**{N:Si se touchent}**: اختر **apple**، **basket**.",
  "**{N:Petit message}**: **{N:Le texte}** = **لقد فزت!**",
 ]),
 ('tip', "مع المخرج **{N:non}** يمكنك إعادة العنصر إلى مكانه: صِل **{N:Remettre au départ}**."),

 ('h2', "تغيير نص", 'changer-texte'),
 ('p', "لمسة على **btn1** تغيّر المكتوب على الشاشة."),
 ('img', 'bases/{langue}/changer_texte.png', "{N:Au clic sur un objet} ← {N:Modifier le texte}"),
 ('ul', [
  "**أولًا**: أضف عنصر **{N:Texte}** وسمّه **text**.",
  "**{N:Au clic sur un objet}**: اختر **btn1**.",
  "**{N:Modifier le texte}**: اختر **text**، **{N:Le texte}** = **مرحبًا!**",
 ]),
 ('tip', "لإظهار متغير، اكتب اسمه بين قوسين معقوفين، مثل `{score}`."),

 ('h2', "الوميض عند الإصابة", 'clignoter'),
 ('p', "عندما يلمس **player** عدوًا، يومض لمدة ثانية واحدة."),
 ('img', 'bases/{langue}/clignoter.png', "{N:Quand touche un tag} ← {N:Clignoter}"),
 ('ul', [
  "**أولًا**: اكتب **enemy** في خانة **{N:Tag}** لكل عدو.",
  "**{N:Quand touche un tag}**: اختر **player**، **{N:Tag}** = **enemy**.",
  "**{N:Clignoter}**: اختر **player**، `1 s`.",
 ]),
 ('tip', "لخسارة حياة أيضًا، استخدم بطاقة [خسارة روح](#perdre-vie) وصِل بعدها **{N:Clignoter}**."),

 ('h2', "عدو يتحمل 3 ضربات", 'plusieurs-coups'),
 ('p', "كل لمسة على العدو تنقص منه حياة. عند الثالثة يختفي."),
 ('img', 'bases/{langue}/plusieurs_coups.png', "{N:Au démarrage} ← {N:Donner de la vie} · {N:Au clic sur un objet} ← {N:Enlever de la vie} · {N:Quand n'a plus de vie} ← {N:Détruire}"),
 ('ul', [
  "**{N:Donner de la vie}**: اختر **enemy**، **{N:Points de vie}** = 3.",
  "**{N:Au clic sur un objet}**: اختر **enemy**.",
  "**{N:Enlever de la vie}**: اختر **enemy**، **{N:Combien}** = 1.",
  "**{N:Quand n'a plus de vie}**: اختر **enemy**.",
  "**{N:Détruire}**: اختر **enemy**.",
 ]),
 ('tip', "مع رصاصة: ابدأ بـ **{N:Quand touche un tag}** كما في بطاقة [تدمير عدو برصاصة](#toucher-ennemi)، واختر **{N:L'objet concerné}** في **{N:Enlever de la vie}**."),

 ('h2', "شريط الحياة", 'barre-vie'),
 ('p', "شريط صغير فوق **player** يبيّن الأرواح المتبقية."),
 ('img', 'bases/{langue}/barre_vie.png', "{N:Au démarrage} ← {N:Barre au-dessus} · {N:Variable changée} · {N:Valeur de variable}"),
 ('ul', [
  "**أولًا**: أنشئ متغيرًا اسمه **lives**، وهو عدد صحيح يبدأ من 3.",
  "**{N:Barre au-dessus}**: اختر **player**، **{N:Maximum}** = 3.",
  "**{N:Variable changée}**: اختر **lives**.",
  "**{N:Valeur de variable}**: اختر **lives**. صِل المعيّن الأخضر الخاص بها بخانة **{N:Valeur}**.",
 ]),
 ('tip', "الحدثان يذهبان إلى العقدة نفسها: يظهر الشريط من البداية ثم يتغير مع كل حياة مفقودة. لخسارة حياة: [خسارة روح](#perdre-vie)."),

 ('h2', "عدم إطلاق النار بسرعة زائدة", 'tir-delai'),
 ('p', "حتى لو لمسنا **btn1** بسرعة كبيرة، تنطلق رصاصة واحدة على الأكثر كل نصف ثانية."),
 ('img', 'bases/{langue}/tir_delai.png', "{N:Au clic sur un objet} ← {N:Pas plus souvent que} ← {N:Tirer}"),
 ('ul', [
  "**أولًا**: جهّز الرصاصة كما في بطاقة [إطلاق رصاصة](#tirer).",
  "**{N:Au clic sur un objet}**: اختر **btn1**.",
  "**{N:Pas plus souvent que}**: `0.5 s`.",
  "**{N:Tirer}**: اختر **player**، **bullet**، `8 m/s`.",
 ]),
 ('tip', "صِل **{N:Tirer}** بالمخرج **{N:oui}**. ينجح هذا أيضًا مع القفز أو ضربة السيف."),

 ('h2', "البدء من جديد عند انتهاء الوقت", 'temps-fini'),
 ('p', "بعد 30 ثانية يبدأ المشهد من جديد."),
 ('img', 'bases/{langue}/temps_fini.png', "{N:Au démarrage} ← {N:Compte à rebours} · {N:Fin du compte à rebours} ← {N:Recommencer la scène}"),
 ('ul', [
  "**{N:Compte à rebours}**: **{N:Nom}** = **timer**، **{N:Secondes}** = 30.",
  "**{N:Fin du compte à rebours}**: **{N:Nom}** = **timer**.",
 ]),
 ('tip', "اكتب الاسم نفسه في العقدتين. لإظهار الثواني على الشاشة، استخدم بالأحرى بطاقة [عد تنازلي](#temps)."),

 ('h2', "تغيير المشهد بنعومة", 'fondu'),
 ('p', "لمسة على **btn1**: تصبح الشاشة سوداء ثم يظهر المشهد الجديد."),
 ('img', 'bases/{langue}/fondu.png', "{N:Au clic sur un objet} ← {N:Aller à la scène en fondu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: اختر **btn1**.",
  "**{N:Aller à la scène en fondu}**: اختر **Level 2**، `0.5 s`.",
 ]),
 ('tip', "لانتقال أبطأ، ضع `1 s`."),

 ('h2', "إيقاف الصوت وإعادته", 'couper-son'),
 ('p', "**btn1** يوقف كل الأصوات، و**btn2** يعيدها."),
 ('img', 'bases/{langue}/couper_son.png', "{N:Au clic sur un objet} ← {N:Volume général} · {N:Au clic sur un objet} ← {N:Volume général}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: اختر **btn1**.",
  "**{N:Volume général}**: اختر **{N:Tout}**، `0 %`.",
  "**{N:Au clic sur un objet}**: اختر **btn2**.",
  "**{N:Volume général}**: اختر **{N:Tout}**، `100 %`.",
 ]),
 ('tip', "لإيقاف الموسيقى فقط، اختر **{N:Musique}** بدلًا من **{N:Tout}**."),

 ('h2', "زر للخروج", 'quitter'),
 ('p', "لمسة على **btn1** تغلق اللعبة."),
 ('img', 'bases/{langue}/quitter.png', "{N:Au clic sur un objet} ← {N:Quitter le jeu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: اختر **btn1**.",
 ]),
 ('tip', "في YopNext تتوقف اللعبة وتعود إلى مشروعك."),
]
