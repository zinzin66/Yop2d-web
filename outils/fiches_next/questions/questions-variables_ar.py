T = {
 "titre_page": "أسئلة عن المتغيرات والنصوص والبيانات | Yop2D Next",
 "description": "أعداد عشوائية، حقيبة، متجر، أفضل نتيجة، لعبة جديدة، اسم اللاعب، الخطوط، عناوين جميلة، حوارات: أجوبة قصيرة في Yop2D Next، سؤالًا بسؤال.",
 "h1": "أسئلة عن المتغيرات والنصوص والبيانات",
 "carte": ["المتغيرات والنصوص والبيانات", "العشوائية، الحقيبة، المتجر، أفضل نتيجة، الخطوط…"],
 "blocs": [
  ["p", "الأسئلة الأكثر شيوعًا عن المتغيرات (النتيجة، الأرواح، المال…) والنصوص والحفظ. الأسماء المكتوبة **بخط عريض** هي التي تراها على الشاشة."],
  ["tip", "كلمة لا تفهمها؟ انظر [كلمات Yop2D](guide:glossaire). للبداية: [إنشاء متغير واستعماله](guide:faire-variable)."],

  ["h2", "كيف أمنع متغيرًا من تجاوز حدّ معيّن؟", "variable-limite"],
  ["bloc", [["ul", [
   "عقدة **{N:Garder une variable entre deux valeurs}** (فئة **{N:Variables & Inventaire}**): اختر **{N:Variable}**، ثم **الحد الأدنى** و**الحد الأقصى**. مثال: تبقى الصحة بين 0 و100.",
   "تعمل **في اللحظة التي تُشغَّل فيها**: صِلها مباشرة بعد كل **{N:Ajouter à une variable}** يغيّر هذا المتغير.",
   "لعدّاد يرجع إلى 0 (رقم في قفل)، في **{N:Ajouter à une variable}** أيضًا إعداد **العودة إلى 0 بعد**."]]]],

  ["h2", "كيف أختار عددًا عشوائيًا؟", "nombre-hasard"],
  ["bloc", [["ul", [
   "عقدة **{N:Nombre aléatoire}**: تضع عددًا عشوائيًا في **{N:Variable}** المختار. الإعداد **بين (الأدنى، الأقصى)** فيه `random(1, 6)` (نرد): غيّر العددين، مثلًا `random(1, 100)`. يمكن أن يخرج العدد الأول والعدد الأخير كلاهما.",
   "في أي صيغة: `=random(1, 6)` (مثلًا في **{N:Modifier une variable}**، أو لموقع X عشوائي).",
   "**{N:Nombre au hasard}** شيء مختلف: إنها عقدة خضراء (فئة **{N:Valeurs (fils verts)}**) لا تحفظ شيئًا. تصلها بإعداد عقدة أخرى بالزر 🔗؛ وتختار عددًا جديدًا في كل مرة."]]]],

  ["h2", "كيف أصنع حقيبة أغراض؟", "inventaire"],
  ["bloc", [["ol", [
   "أنشئ متغيرًا من متغيرات اللعبة (**{N:VARIABLES DU JEU}** ← **{N:Nouvelle variable}**)، مثلًا **sac**، من نوع **{N:Liste d'inventaire}**.",
   "عندما يلمس البطل كائنًا: **{N:Quand un objet touche un tag}** ← **{N:Ajouter à l'inventaire}** (الكائن **{N:L'objet impliqué (l'objet touché)}**، المتغير **sac**). يدخل اسم الكائن إلى الحقيبة، مرة واحدة فقط.",
   "للتحقق: **{N:Si dans l'inventaire}** (المخرجان **صحيح** / **خطأ**). للإزالة: **{N:Retirer de l'inventaire}**.",
   "لعرضها: **{N:Ajouter}** ← **{N:Éléments d'interface}** ← **{N:Grille d'inventaire}**، ثم **{N:Réglages et style…}** ← **{N:Ou les choix d'une variable liste (inventaire), lue pendant le jeu}**: اختر **sac**. كل خانة تعرض صورة المشروع التي تحمل اسم الكائن، وإلا فاسمه."]]]],
  ["tip", "هذه العقد تقرأ **اسم** الكائن المختار: يجب أن يبقى في المشهد. بعد التقاطه، أخفِه (**{N:Visibilité}**: لا) بدلًا من تدميره. مثال كامل: [مفتاح يفتح بابًا](guide:faire-cle-porte)."],

  ["h2", "كيف أدمج كائنين (عصا + قماش = شعلة)؟", "combiner-objets"],
  ["bloc", [["ul", [
   "عقدة **{N:Combiner deux objets}**: **الكائن أ**، **الكائن ب** و**اسم الكائن الناتج** (مثلًا **torche**). يختفي أ وب؛ وتظهر نسخة من الشعلة مكان أ.",
   "يجب أن يوجد الكائن الناتج في المشهد، وإلا فلن يتغير شيء: ضع شعلة وألغِ تحديد **{N:Visible en jeu}** في المفتش. أما النسخة نفسها فتكون ظاهرة.",
   "لكائنين **في الحقيبة**: عقدتا **{N:Retirer de l'inventaire}** (العصا، القماش)، ثم **{N:Ajouter à l'inventaire}** مع الشعلة المخفية."]]]],

  ["h2", "كيف أجعل اللعبة تتفاعل عندما يتغير متغير؟", "quand-variable-change"],
  ["bloc", [["ul", [
   "حدث **{N:Quand une variable change}**: اختر المتغير. ينطلق عند كل تغيير، أيًّا كان مصدره. مثال: عندما يتغير **vie** ← **{N:Modifier un texte}** `=vie`، ثم تحقّق إن كانت الصحة عند 0.",
   "لا ينطلق عند بداية اللعبة، بل فقط عندما تتغير القيمة.",
   "يعمل مع **{N:VARIABLES DU JEU}**، وليس مع متغيرات كائن."]]]],

  ["h2", "كيف أصنع متجرًا (الشراء بالقطع النقدية)؟", "boutique"],
  ["bloc", [["ol", [
   "متغير من متغيرات اللعبة **pieces** (**{N:Nombre entier}**) وزر **شراء** (**{N:Ajouter}** ← **{N:Interactifs}** ← **{N:Bouton avec texte}**).",
   "**{N:Au clic sur un objet}** (الزر) ← **{N:Si une variable…}**: **pieces**، **على الأقل**، القيمة **10** (السعر).",
   "المخرج **صحيح** ← **{N:Ajouter à une variable}**: **pieces**، **-10** ← **{N:Ajouter à l'inventaire}** (السيف، المخفي في المشهد) ← **{N:Modifier un texte}** `=pieces`.",
   "المخرج **خطأ** ← **{N:Petit message en bas de l'écran}** لتقول إن القطع النقدية لا تكفي."]]]],
  ["tip", "أغراض كثيرة؟ ضع الأسعار في جدول: انظر [صنع قائمة منتجات](guide:faire-tableau-produits)."],

  ["h2", "كيف أستعمل جدول بيانات في صيغة؟", "tableau-formule"],
  ["bloc", [["ul", [
   "اكتب `=tableau(\"Monstres\", \"Orc\", \"Vie\")`: اسم الجدول، ثم الصف، ثم العمود، بين علامتي تنصيص. الأحرف الكبيرة وعلامات التشكيل لا تهم؛ وإذا لم تكن الخانة موجودة، تكون النتيجة 0.",
   "تعمل في كل إعداد يقبل صيغة (**{N:Modifier une variable}**، **{N:Modifier un texte}**، **{N:Condition}**…). ويمكن أن يأتي الصف من متغير، دون علامتي تنصيص: `=tableau(\"Monstres\", ligne_tableau, \"Vie\")`.",
   "لإعطاء كل الأعمدة لكائن دفعة واحدة: **{N:Donner les valeurs d'une ligne (tableau)}**. الطريقة: [صنع قائمة منتجات](guide:faire-tableau-produits).",
   "بعد ذلك، كل عمود هو متغير للكائن: لتغييره، يعرضه **{N:Ajouter à une variable}** أو **{N:Modifier une variable}** في مجموعة **{N:Variables des objets (colonnes des tableaux…)}**. لا حاجة إلى إنشاء متغير للعبة بالاسم نفسه."]]]],

  ["h2", "كيف أكتب حوارات لعبتي؟", "ecrire-dialogues"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** ← **{N:Outils}** ← **{N:Textes et dialogues}**، ثم **{N:Ouvrir}**.",
   "**{N:Nouvelle phrase}**، ثم أعطها **{N:Nom de la phrase (pour les nœuds)}**: **intro.bonjour** تضع الجملة في المجموعة **intro**.",
   "اكتب الجملة بكل لغة (زر **{N:Langues}** لاختيار اللغات المعروضة). **{N:Aperçu dans le jeu}** يعرض صندوق الحوار.",
   "في **{N:Blueprint}**: **{N:Afficher un dialogue}** يكتب الجملة في كائن نص؛ وفي **{N:Dire une phrase}**، المس **{N:Prendre dans les textes du jeu}**."]]]],
  ["tip", "انظر أيضًا [كتابة نص بعدة لغات](guide:faire-langues) و[جعل شخصية تتكلم](guide:faire-parler)."],

  ["h2", "كيف أطلب من اللاعب اسمه؟", "demander-prenom"],
  ["bloc", [["ul", [
   "الطريقة الأسهل: عقدة **{N:Demander un texte au joueur (prénom…)}** (المتغير **prenom**، من نوع **{N:Texte}**). تُفتح نافذة مع لوحة المفاتيح؛ وتعمل العقد التالية عندما يلمس اللاعب OK.",
   "في **{N:Dire une phrase}**، اكتب `{prenom}` في الجملة لإظهار الاسم. وفي نص: **{N:Modifier un texte}** `=prenom`.",
   "أو خانة في مشهدك: **{N:Ajouter}** ← **{N:Éléments d'interface}** ← **{N:Champ de texte}**. في **{N:Réglages et style…}**، اختر **{N:Variable qui reçoit le texte}**، ثم استعمل حدث **{N:Quand le joueur a fini d'écrire}**."]]]],

  ["h2", "كيف أغيّر خط نص؟", "changer-police"],
  ["bloc", [["ul", [
   "المس النص، ثم في المفتش سطر **{N:Police}**: اختر خطًا من المكتبة (كل اسم مكتوب بخطه الخاص). **{N:Police normale}** يعيد الخط الأول.",
   "لزر أو عنصر واجهة: **{N:Réglages et style…}** ← **{N:Police}**.",
   "خطك الخاص (‎.ttf أو ‎.otf): قسم **{N:FICHIERS}** في اللوحة اليسرى ← **{N:Importer (tout)}**. بعدها يظهر في قائمة الخطوط.",
   "أثناء اللعب: عقدة **{N:Changer la police du texte}**."]]]],

  ["h2", "كيف أصنع عنوانًا جميلًا؟", "joli-titre"],
  ["bloc", [["ul", [
   "**{N:Ajouter}** ← **{N:Textes}** ← **{N:Titre stylisé}**. في المفتش، سطر **{N:Style}**: اختر نمطًا جاهزًا (مع خطه) أو **{N:Créer un nouveau style…}**.",
   "القلم الصغير بجانبه (**{N:Modifier ce style…}**) يضبط الحدّ الخارجي، والظل، والنيون، والبروز، والتدرّج، والانحناء…",
   "كل أنماط المشروع: **{N:Ajouter}** ← **{N:Outils}** ← **{N:Styles de titres}**."]]]],

  ["h2", "كيف أعرض رسالة صغيرة أسفل الشاشة؟", "petit-message"],
  ["bloc", [["ul", [
   "عقدة **{N:Petit message en bas de l'écran}**: اكتب **الرسالة**. تبقى نحو ثانيتين، ثم تختفي وحدها.",
   "ابدأ بـ **=** لعملية حسابية: `=\"Score \" + score`.",
   "لرسالة تنتظر أن يلمس اللاعب OK: **{N:Afficher une fenêtre d'alerte}**. لنص يبقى: كائن نص و**{N:Modifier un texte}**."]]]],

  ["h2", "كيف أصنع نصًا يكتب نفسه حرفًا بحرف؟", "lettre-par-lettre"],
  ["bloc", [["ul", [
   "عقدة **{N:Dire une phrase}**: تُكتب الجملة حرفًا بحرف في صندوق حوار. لمس الشاشة أثناء الكتابة يُظهر الجملة كاملة؛ واللمس مرة أخرى يكمل.",
   "سرعة الحروف تُضبط في **{N:Ajouter}** ← **{N:Outils}** ← **{N:Style des dialogues}**.",
   "**{N:Afficher un dialogue}** و**{N:Modifier un texte}** يعرضان النص كله دفعة واحدة. انظر [جعل شخصية تتكلم](guide:faire-parler)."]]]],

  ["h2", "كيف أصنع أفضل نتيجة (رقمًا قياسيًا)؟", "meilleur-score"],
  ["bloc", [["ol", [
   "متغيران من متغيرات اللعبة: **score** و**record** (**{N:Nombre entier}**، 0 في البداية).",
   "**{N:Au démarrage}** ← **{N:Charger les variables depuis un fichier}**: اسم الحفظ **record**، المتغيرات **record**.",
   "في نهاية اللعب ← **{N:Si une variable…}**: **score**، **أكبر من**، القيمة `=record`.",
   "المخرج **صحيح** ← **{N:Modifier une variable}**: **record**، القيمة `=score` ← **{N:Sauvegarder les variables dans un fichier}**: اسم الحفظ **record**، المتغيرات **record**.",
   "لعرضها: **{N:Modifier un texte}** `=record`."]]]],
  ["tip", "لا تنسَ **=** في `=score`: من دونها، يأخذ المتغير الكلمة «score». تفاصيل أكثر: [الاحتفاظ بالنتيجة بعد إغلاق اللعبة](guide:faire-sauvegarde)."],

  ["h2", "كيف أمحو الحفظ (لعبة جديدة)؟", "effacer-sauvegarde"],
  ["bloc", [["ul", [
   "زر **لعبة جديدة** ← **{N:Supprimer une sauvegarde}**: اكتب **اسم الحفظ** نفسه الموجود في **{N:Sauvegarder les variables dans un fichier}** (* تمحو كل عمليات حفظ اللعبة، وأفضل نتيجة أيضًا).",
   "يُمحى الملف، لكن المتغيرات تحتفظ بقيمتها خلال اللعب الحالي: أعدها بـ **{N:Modifier une variable}** (النتيجة إلى 0، الأرواح إلى 3…).",
   "زر **متابعة**: **{N:Au démarrage}** ← **{N:Si une sauvegarde existe}** ← المخرج **خطأ** ← **{N:Visibilité}**: لا (يبقى الزر مخفيًا ما دام لا يوجد شيء للمتابعة).",
   "«حفظ الحالة» أم «في ملف»؟ انظر [ما الفرق بين…؟](guide:differences)."]]]],

  ["tip", "لم تجد سؤالك؟ انظر [أين أجد…؟](guide:ou-trouver) و[لعبتي لا تعمل](guide:depannage)."]
 ]
}
