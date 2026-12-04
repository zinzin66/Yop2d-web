T = {
 "titre_page": "أسئلة عن المشاهد وواجهة HUD وقوائم اللعبة | Yop2D Next",
 "description": "واجهة HUD، زرّا «العب مجددًا» و«خروج»، زر الرجوع، قائمة المراحل، قوائم، تبويبات، نجوم، عدّادات، حركة بطيئة، اهتزاز: الأجوبة في Yop2D Next، خطوة بخطوة.",
 "h1": "أسئلة عن المشاهد وواجهة HUD وقوائم اللعبة",
 "carte": ["المشاهد وواجهة HUD والقوائم", "HUD، العب مجددًا، خروج، قوائم، تبويبات، نجوم…"],
 "blocs": [
  ["p", "شاشات لعبتك (القوائم، المراحل، النهاية) وعناصر الواجهة: واجهة HUD، زرّا «العب مجددًا» و«خروج»، القوائم، التبويبات، النجوم، العدّادات… الأسماء المكتوبة **بخط عريض** هي التي تراها في Yop2D Next."],
  ["tip", "كلمة لا تفهمها؟ انظر [كلمات Yop2D](guide:glossaire)."],

  ["h2", "ما هي واجهة HUD؟", "c-est-quoi-hud"],
  ["bloc", [["ul", [
   "واجهة **HUD** هي **مشهد موضوع فوق اللعبة**، مثل لوح زجاج: النتيجة، الأرواح، زر الإيقاف المؤقت، عصا التحكم… لها **{N:Blueprint}** خاص بها.",
   "لا تتحرك مع الكاميرا، وتبقى مفتوحة عندما تغيّر المشهد، وتظل تعمل أثناء إيقاف اللعبة مؤقتًا. وتعمل أيضًا فوق مشهد ثلاثي الأبعاد.",
   "لتصنع واحدة: **{N:Nouvelle scène}** ← **{N:Scène 2D}**، وسمّها **HUD**. في Blueprint مشهد اللعبة: **{N:Au démarrage}** ← **{N:Ouvrir un HUD}** (المشهد **HUD**). **{N:Fermer le HUD}** يغلقها.",
   "واجهة HUD واحدة في كل مرة: فتح واجهة أخرى يغلق الأولى. مثال كامل: [قائمة إيقاف مؤقت](guide:faire-pause)."]]]],

  ["h2", "كيف أصنع زر «العب مجددًا»؟", "bouton-rejouer"],
  ["bloc", [["ul", [
   "أضف زرًّا (**{N:Ajouter}** ← **{N:Interactifs}** ← **{N:Bouton avec texte}**) اسمه **replay**. في Blueprint: **{N:Au clic sur un objet}** (الكائن **replay**) ← **{N:Modifier une variable}** (المتغيّر **score**، القيمة **0**) ← **{N:Recommencer la scène}**.",
   "**{N:Recommencer la scène}** يعيد الكائنات إلى أماكنها، لكن **ليس متغيّرات اللعبة** (النتيجة، الأرواح…): أعدها أنت أولًا، كما في الأعلى.",
   "في قائمة الإيقاف المؤقت، لا حاجة إلى **{N:Reprendre le jeu}** قبلها: **{N:Recommencer la scène}** و**{N:Changer de scène}** يرفعان الإيقاف المؤقت وحدهما ويعيدان سرعة اللعبة إلى طبيعتها.",
   "لتلعب من جديد من المرحلة الأولى: **{N:Changer de scène}** (المشهد **Level1**) بدلًا من **{N:Recommencer la scène}**."]]]],

  ["h2", "كيف أصنع زر «خروج»؟", "bouton-quitter"],
  ["bloc", [["ul", [
   "**{N:Au clic sur un objet}** (الكائن **quit**) ← **{N:Quitter le jeu}**. تُغلق اللعبة المصنوعة (APK، Google Play).",
   "عندما تجرّبها بـ **{N:Jouer}**، يوقف اللعبة فقط، مثل زر **■**: يبقى Yop2D مفتوحًا.",
   "في **لعبة ويب**، لا تستطيع الصفحة أن تغلق نفسها: تبدأ اللعبة من جديد من أولها. لا حاجة إلى زر خروج هناك."]]]],

  ["h2", "كيف أتفاعل مع زر الرجوع في الهاتف؟", "bouton-retour-telephone"],
  ["bloc", [["ul", [
   "إذا لم تفعل شيئًا: زر الرجوع **يوقف اللعبة** (تُغلق اللعبة المصنوعة).",
   "لتختار ما يحدث: الحدث **{N:Bouton retour pressé}**، في Blueprint المشهد أو واجهة HUD. مثال: **{N:Bouton retour pressé}** ← **{N:Mettre le jeu en pause}**، ثم اعرض قائمة الإيقاف المؤقت ([قائمة إيقاف مؤقت](guide:faire-pause)).",
   "بمجرد وجود هذا الحدث، **لا يعود** زر الرجوع يغلق اللعبة: أضف زر **{N:Quitter le jeu}** إلى قائمتك.",
   "إذا كانت نافذة قصة مفتوحة (السجل، الحفظ…)، فإنها تُغلق أولًا. في لعبة ويب، مفتاح **Esc** في لوحة المفاتيح يفعل الشيء نفسه."]]]],

  ["h2", "كيف أصنع قائمة مراحل (مع مراحل تُفتح)؟", "menu-niveaux"],
  ["bloc", [["ol", [
   "مشهد لكل مرحلة: **Level1**، **Level2**، **Level3**. اصنع متغيّر لعبة **level_max** يساوي **1** في البداية ([اصنع متغيّرًا](guide:faire-variable)).",
   "في مشهد القائمة: **{N:Ajouter}** ← **{N:Éléments d'interface}** ← **{N:Liste qui défile}**، اسمها **menu**. **{N:Réglages et style…}** ← **{N:Les choix (un par ligne)}**: Level1، Level2، Level3 (الأسماء الدقيقة للمشاهد).",
   "Blueprint القائمة: **{N:Au démarrage}** ← **{N:Charger les variables depuis un fichier}**.",
   "**{N:Quand un élément d'interface change}** (الكائن **menu**) ← **{N:Si une variable…}** (المتغيّر **level_max**، المقارنة **أكبر من**، القيمة `=menu.progression`) ← صحيح: **{N:Aller à la scène (par son nom)}** (اسم المشهد `=menu.texte`). خطأ: **{N:Afficher une fenêtre d'alerte}** («لم تُفتح بعد!»).",
   "في نهاية المرحلة 1: **{N:Si une variable…}** (**level_max** أصغر من **2**) ← صحيح: **{N:Modifier une variable}** (**level_max**، **2**) ← **{N:Sauvegarder les variables dans un fichier}**. الشيء نفسه مع **3** في نهاية المرحلة 2."]]]],
  ["tip", "`=menu.progression` هو رقم السطر الذي لُمس (0 للأول)، و`=menu.texte` نصّه. انظر أيضًا [احتفظ بالنتيجة بعد إغلاق اللعبة](guide:faire-sauvegarde)."],

  ["h2", "كيف أصنع نجوم نهاية المرحلة (★★★)؟", "etoiles-fin-niveau"],
  ["bloc", [["ol", [
   "في مشهد النهاية: **{N:Ajouter}** ← **{N:Éléments d'interface}** ← **{N:Étoiles}**، اسمها **stars**.",
   "**{N:Réglages et style…}**: **{N:Nombre d'étoiles}** **3**، **{N:Étoiles allumées au départ}** **0**، وأزل التأشير عن **{N:Le joueur peut toucher les étoiles (pour noter)}**.",
   "Blueprint: **{N:Au démarrage}** ← **{N:Définir la progression}** (الكائن **stars**، التقدّم الجديد `=score / 10`).",
   "هنا، 10 نقاط = نجمة واحدة، 30 نقطة = 3 نجوم (لا أكثر أبدًا من عدد النجوم). غيّر الرقم 10 حسب لعبتك."]]]],

  ["h2", "كيف أصنع قائمة منسدلة (الصعوبة، اللغة)؟", "liste-deroulante"],
  ["bloc", [["ul", [
   "**{N:Ajouter}** ← **{N:Éléments d'interface}** ← **{N:Liste de choix}**. في اللعبة، يلمسها اللاعب: تُفتح القائمة كبيرة، ويختار واحدًا.",
   "**{N:Réglages et style…}** ← **{N:Les choix (un par ligne)}**: سهل، عادي، صعب. **{N:Choix au départ (0 = le 1er, -1 = aucun)}**: الاختيار الذي يظهر في البداية.",
   "الأبسط: **{N:Variable qui reçoit la valeur (facultatif)}** ← **{N:Nouvelle variable…}** (مثلًا **mode**). يستقبل النص المختار. للتفاعل: **{N:Selon la valeur}** (القيمة التي تُختبر `=mode`، الحالة 1 **سهل**، الحالة 2 **عادي**، الحالة 3 **صعب**).",
   "للغة اللعبة: الاختيارات **fr**، **en**، **ar**… والمتغيّر **langue**: الجمل المكتوبة بعدة لغات تتبع هذا الاختيار ([اكتب نصًا بعدة لغات](guide:faire-langues)).",
   "لتغيير القائمة أثناء اللعب: **{N:Changer les choix d'une liste}** (الاختيارات مفصولة بفواصل)."]]]],

  ["h2", "كيف أصنع تبويبات (خيارات / صوت / تحكّم)؟", "onglets"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** ← **{N:Éléments d'interface}** ← **{N:Onglets}**. **{N:Réglages et style…}** ← **{N:Les choix (un par ligne)}**: خيارات، صوت، تحكّم.",
   "ضع **{N:Panneau}** لكل تبويب (من الفئة نفسها)، أسماؤها **p_options**، **p_sound**، **p_controls**.",
   "ضع أزرارك ونصوصك في لوحتها: في قائمة الكائنات في اللوحة اليسرى، اضغط مطوّلًا على الكائن، ثم اسحبه فوق اللوحة (يصبح ابنها).",
   "في **{N:Réglages et style…}** الخاصة بالتبويبات ← **{N:Le panneau de chaque onglet (un nom d'objet par ligne, dans le même ordre)}**: p_options، p_sound، p_controls.",
   "في اللعبة، لمس تبويب يُظهر لوحته ويخفي الأخرى. لا حاجة إلى إضافة أي عقدة."]]]],

  ["h2", "كيف أصنع خانة تأشير أو اختيارًا واحدًا؟", "case-a-cocher-choix-unique"],
  ["bloc", [["ul", [
   "**{N:Case à cocher}**: نعم / لا (مثلًا «الموسيقى»). **{N:Choix unique}**: عدة اختيارات، واحد فقط مضاء (سهل / عادي / صعب). كلاهما في **{N:Ajouter}** ← **{N:Éléments d'interface}**.",
   "في **{N:Réglages et style…}**: **{N:Variable qui reçoit la valeur (facultatif)}**. خانة التأشير تضع فيه **1** (مؤشَّر عليها) أو **0**؛ والاختيار الواحد يضع نص الاختيار (المكتوب في **{N:Les choix (un par ligne)}**).",
   "للتفاعل: **{N:Si une variable…}** (خانة التأشير: يساوي **1**)، **{N:Selon la valeur}** (الاختيار الواحد)، أو الحدث **{N:Quand un élément d'interface change}**.",
   "يتغيّر المتغيّر عندما يلمس اللاعب العنصر: أعطه قيمة البداية نفسها التي للعنصر. الشيء نفسه مع المفتاح: [مفتاح تشغيل / إيقاف](guide:faire-interrupteur)."]]]],

  ["h2", "كيف أصنع عدّادًا دائريًا (وقت انتظار)؟", "jauge-ronde"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** ← **{N:Éléments d'interface}** ← **{N:Jauge ronde}**، اسمه **cooldown**. **{N:Réglages et style…}**: **{N:Valeur mini}** **0**، **{N:Valeur maxi}** **100**.",
   "Blueprint: **{N:À chaque image}** ← **{N:Ajouter à une variable}** (المتغيّر **charge**، القيمة المضافة **1**) ← **{N:Définir la progression}** (الكائن **cooldown**، التقدّم الجديد `=charge`).",
   "عند الإطلاق: **{N:Au clic sur un objet}** (زرّك) ← **{N:Si une variable…}** (**charge** يساوي **100** على الأقل) ← صحيح: أطلق، ثم **{N:Modifier une variable}** (**charge**، **0**).",
   "لا يتجاوز العدّاد أبدًا قيمته القصوى. لوقت انتظار أسرع، أضف **2** بدلًا من **1**."]]]],

  ["h2", "كيف أجعل زرًّا رماديًا (غير متاح بعد)؟", "griser-bouton"],
  ["bloc", [["ul", [
   "عقدة **{N:Activer / désactiver un élément}**: الكائن **buy**، يصبح العنصر **{N:Désactiver (grisé)}**. **{N:Activer}** يجعله قابلًا للاستعمال من جديد، و**{N:L'inverse de maintenant}** يقلبه.",
   "مثال: **{N:Quand une variable change}** (**coins**) ← **{N:Si une variable…}** (**coins** أصغر من **10**) ← صحيح: عطّله؛ خطأ: فعّله.",
   "رمادي من البداية: **{N:Réglages et style…}** ← **{N:Désactivé (grisé, ne réagit pas)}**. ويمكن أيضًا لـ **{N:Bouton avec texte}** أن تكون له **{N:Image quand il est désactivé}**.",
   "عندما يكون رماديًا، لا يتفاعل أبدًا: لا صوت، ولا اهتزاز، ولا يعمل **{N:Au clic sur un objet}** (مثل أحداث اللمس الأخرى)."]]]],

  ["h2", "كيف أعرض نافذة رسالة (تنبيه)؟ وماذا عن نعم / لا؟", "fenetre-alerte"],
  ["bloc", [["ul", [
   "عقدة **{N:Afficher une fenêtre d'alerte}**: عنوان، ورسالة، و**زر واحد فقط** (OK في البداية، ويمكنك تغيير نصّه).",
   "تتوقف اللعبة مؤقتًا ما دامت النافذة ظاهرة (إعداد في العقدة). يبدأ باقي السلسلة عندما يلمس اللاعب الزر.",
   "لـ **نعم / لا**: **{N:Poser un choix}** (جوابان، طريق لكل واحد)، انظر [اطرح سؤالًا بجوابين](guide:faire-question). أو نافذتك الخاصة بزرّي **{N:Bouton avec texte}** في واجهة HUD، مثل [قائمة الإيقاف المؤقت](guide:faire-pause)."]]]],

  ["h2", "كيف أجعل الهاتف يهتز؟", "vibrer"],
  ["bloc", [["ul", [
   "عقدة **{N:Vibration}**: المدة بالميلي ثانية (**100** = هزّة صغيرة، **1000** = ثانية واحدة). مثال: **{N:Quand un objet touche un tag}** (**hero**، **enemy**) ← **{N:Vibration}** (**200**).",
   "لعنصر واجهة: **{N:Réglages et style…}** ← **{N:Vibration quand on le touche}**.",
   "في **{N:Menu}** ← **{N:Créer le jeu}**، يجب أن تبقى خانة **{N:Autoriser les vibrations du jeu}** مؤشَّرًا عليها (وهي كذلك في البداية). الهاتف الذي لا يهتز لا يفعل شيئًا."]]]],

  ["h2", "كيف أبطّئ الوقت (حركة بطيئة)؟", "ralenti"],
  ["bloc", [["ul", [
   "عقدة **{N:Vitesse du jeu (ralenti)}**: **0.5** = أبطأ مرتين، **1** = عادي، **2** = أسرع مرتين.",
   "مثال: **{N:Vitesse du jeu (ralenti)}** (**0.3**) ← **{N:Attendre}** (**1**) ← **{N:Vitesse du jeu (ralenti)}** (**1**).",
   "أعِدها إلى **1** بعد ذلك: تبقى السرعة حتى تغيّرها. و**{N:Changer de scène}** و**{N:Recommencer la scène}** يعيدانها أيضًا إلى **1**.",
   "لضربة قصيرة جدًا (لكمة، انفجار): **{N:Arrêt sur image (impact)}**، مثلًا **0.06** ثانية. تستعيد اللعبة سرعتها وحدها."]]]],

  ["h2", "كيف أغيّر شاشة بداية اللعبة؟", "ecran-demarrage"],
  ["bloc", [["ul", [
   "**{N:Ajouter}** ← **{N:Outils}** ← **{N:Écran de démarrage du jeu}**. أو **{N:Menu}** ← **{N:Créer le jeu}** ← جزء **{N:Écran de démarrage du jeu}** ← **{N:Créer ou modifier…}**.",
   "أنت تختار: **{N:Image}** (خلفية، شعار)، **{N:Titre et texte}**، **{N:Entrée, sortie et filtre}**، **{N:Son et durée}** (موسيقى)، **{N:Fait avec Yop2D Next (au choix)}**. كل شيء يُحفظ وحده.",
   "تظهر عندما تبدأ **اللعبة المصنوعة** (APK، Google Play، لعبة ويب)، قبل المشهد الأول، لكن ليس مع **{N:Jouer}**: لتراها، زر **▶ {N:Voir}**. **{N:Ne pas en avoir}** يزيلها.",
   "إنها ليست شاشة العنوان التي فيها زر «العب»: لتلك، انظر [شاشة عنوان](guide:faire-ecran-titre)."]]]],

  ["tip", "للانتقال من شاشة إلى أخرى: [غيّر المشهد](guide:faire-changer-scene)، [انتقال بين مشهدين](guide:faire-transition)، [انتقل إلى المرحلة التالية](guide:faire-niveau-suivant)، [شاشة إعدادات](guide:faire-reglages)، [شريط تمرير وقيمته](guide:faire-curseur)."]
 ]
}
