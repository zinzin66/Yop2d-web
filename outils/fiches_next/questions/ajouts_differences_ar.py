# الترجمة العربية لـ ajouts_differences.py (نفس شكل T["en"] ؛ {N:...} كما هي).
T = {
 "blocs": [
  ["h2", "{N:Au démarrage} أم {N:À chaque image} أم {N:À chaque nouvelle scène}؟", "demarrage-chaque-image"],
  ["bloc", [["ul", [
    "**{N:Au démarrage}**: **مرة واحدة**، عندما يبدأ المشهد (ومرة أخرى بعد **{N:Recommencer la scène}**). مثال: النقاط على 0، الموسيقى، وضع الأعداء في أماكنهم.",
    "**{N:À chaque image}**: **بلا توقف**، نحو 60 مرة في الثانية. مثال: نص يتبع الإصبع، التحقق من `vies <= 0`. لا تضع فيه أبدًا صوتًا أو موسيقى أو صنع كائنات.",
    "**{N:À chaque nouvelle scène}**: في كل مرة يُفتح فيها مشهد، وأيضًا في واجهة **HUD** التي تبقى مفتوحة من مشهد إلى آخر. مثال: في واجهة HUD، إعادة ساعة الإيقاف إلى الصفر في كل مستوى. في مشهد عادي يكفي **{N:Au démarrage}**.",
    "لتفعل شيئًا من وقت لآخر (كل ثانيتين): **{N:Répéter}**."]]]],
  ["h2", "{N:Condition} أم {N:Si une variable…} أم {N:Si / Sinon}؟", "condition-si-variable-si-sinon"],
  ["bloc", [["ul", [
    "**{N:Si une variable…}**: الأبسط. تختار المتغير، والمقارنة من قائمة (على الأقل، على الأكثر، يساوي…) والرقم: لا شيء تكتبه. مثال: إذا كان `vies` على الأكثر 0 ← **صحيح** ← خسارة. لا يقارن إلا الأرقام.",
    "**{N:Condition}**: **تكتب** المقارنة بنفسك، مع كل ما تسمح به الصيغة: `score >= 10`، `player.x > 500`، `prenom = \"Léa\"`. المخرجات **صحيح** و**خطأ** و**بعد ذلك** (بعدها، في الحالتين).",
    "**{N:Si / Sinon}**: **شرطان** متتاليان: **إذا** كان الأول صحيحًا، وإلا **وإلا إذا** كان الثاني صحيحًا، وإلا **وإلا**. مثال: ميدالية ذهبية أو فضية أو برونزية حسب النقاط.",
    "مخرج لكل رقم (1، 2، 3…)، حتى 6 حالات: **{N:Selon la valeur}**."]]]],
  ["h2", "{N:Déplacer un objet} أم {N:Glisser vers} أم {N:Pousser un objet} أم {N:Pousser selon un angle} أم {N:Pousser (force physique)}؟", "deplacer-glisser-pousser"],
  ["bloc", [["ul", [
    "**{N:Déplacer un objet}**: **ينقل** الكائن فورًا إلى X وY. مثال: إعادة اللاعب إلى نقطة البداية.",
    "**{N:Glisser vers}**: يأخذه **بنعومة** إلى X وY، خلال الوقت المختار؛ والعقد التالية لا تنتظر. مثال: قائمة تنزلق إلى داخل الشاشة. هاتان العقدتان تعبران الجدران.",
    "**{N:Pousser un objet}**: يحرّكه **خطوة صغيرة** (تُضاف X وY إلى موقعه)؛ والشخصية تتوقف أمام الجدران. كرّرها (**{N:Doigt maintenu sur un objet}**، **{N:À chaque image}**) ليتقدم. مثال: سهم على الشاشة يحرّك البطل.",
    "**{N:Pousser selon un angle}**: **يرسله** في اتجاه (0 = اليمين، 90 = الأسفل، 180 = اليسار، 270 = الأعلى): ينزلق ويتباطأ ثم يتوقف؛ والجدار يوقفه أيضًا. الكائن الذي لم يكن يسقط لا يبدأ بالسقوط. مثال: نابض يرمي اللاعب بشكل مائل.",
    "**{N:Pousser (force physique)}**: فقط لكائن **{N:Physique réaliste}**: قوة حقيقية. «ضربة» = دفعة فورية (ركلة)؛ «دفع مستمر» = تُكرَّر في كل إطار (صاروخ، رياح)."]]]],
  ["h2", "{N:Arrêter l'objet} أم {N:Stopper les mouvements} أم {N:Arrêter le mouvement}؟", "arreter-stopper"],
  ["bloc", [["ul", [
    "**{N:Arrêter l'objet}**: يلغي فورًا سرعته ودفعاته، وأيضًا **{N:Avancer en continu}** و**{N:Poursuivre un objet}** و**{N:Fuir un objet}**. مثال: عدو جمّدته تعويذة جليد.",
    "**{N:Stopper les mouvements}**: كل ذلك، **وأيضًا** **{N:Aller vers un objet (chemin)}** و**{N:Faire tourner l'objet en continu}** و**{N:Jouer le mouvement (étapes)}**. الأكمل. مثال: تجميد كل شيء عند خسارة اللعبة.",
    "**{N:Arrêter le mouvement}**: يوقف **فقط** **{N:Jouer le mouvement (étapes)}** (حركة صُنعت بـ **{N:Créer un mouvement}**). مثال: إيقاف جسر متحرك عند لمس زر.",
    "لا واحدة من الثلاث توقف **{N:Suivre le parcours}** (استعمل **{N:Arrêter le parcours}**) ولا **{N:Glisser vers}**. السلوك (عصا التحكم، **{N:Patrouille (va-et-vient)}**…) يستمر: لتغييره، **{N:Changer le comportement}**."]]]],
  ["h2", "{N:Nombre aléatoire} (عقدة) أم {N:Nombre au hasard} (سلك أخضر) أم random()؟", "nombre-aleatoire-hasard"],
  ["bloc", [["ul", [
    "**{N:Nombre aléatoire}** (فئة **{N:Variables & Inventaire}**): عقدة تضع رقمًا عشوائيًا **في متغير**. مثال: رمي نرد، `random(1, 6)` في المتغير `de`.",
    "`random(1, 6)`: تكتبها **في أي صيغة**، مع علامة =: `=random(1, 6)`. مثال: X لقطعة نقدية، `=random(0, 800)`.",
    "**{N:Nombre au hasard}** (فئة **{N:Valeurs (fils verts)}**): عقدة خضراء (قيمة) توصلها بإعداد عن طريق **{N:Brancher une valeur}**، دون كتابة أي شيء. يُسحب رقم جديد في كل مرة.",
    "الثلاث تعطي **أعدادًا صحيحة**، والحدّان داخلان: `random(1, 6)` يعطي 1 أو 2 أو 3 أو 4 أو 5 أو 6."]]]],
  ["h2", "{N:Transparence} أم {N:Fondu} أم {N:Fondu de l'écran}؟", "transparence-fondu"],
  ["bloc", [["ul", [
    "**{N:Transparence}**: يغيّر شفافية الكائن **فورًا** (0 = غير مرئي، 1 = عادي). مثال: شبح على 0.5.",
    "**{N:Fondu}**: الشيء نفسه **بنعومة**، خلال الوقت المختار؛ والعقد التالية لا تنتظر. مثال: عنوان يختفي في ثانية واحدة.",
    "**{N:Fondu de l'écran}**: **الشاشة كلها** تتلاشى إلى لون، أو تعود؛ ويستمر ذلك من مشهد إلى آخر. مثال: تلاشٍ إلى الأسود بين مستويين.",
    "الكائن الذي صار غير مرئي بـ **{N:Transparence}** أو **{N:Fondu}** **ما زال يستقبل اللمسات**: لإخفائه حقًا، **{N:Visibilité}**.",
    "مع شكل (دائرة، نجمة…): **{N:Transition de l'écran (rond, étoile…)}** أو **{N:Changer de scène avec transition}**."]]]],
  ["h2", "{N:Objet Parent} أم {N:Lier deux objets} أم {N:Relier deux objets} (فيزياء) أم {N:Attacher deux objets (3D)}؟", "parent-lier-relier-attacher"],
  ["bloc", [["ul", [
    "**{N:Objet Parent}** (المفتش، جزء **{N:Pour les nœuds (tag, parent)}**): يصبح الكائن **ابنًا** لكائن آخر ويتبعه في كل مكان، في المحرر وفي اللعبة؛ ويختفي معه. وأيضًا: اضغط طويلًا على اسمه في قائمة الكائنات، ثم اسحبه إلى الأب. مثال: قبعة على شخصية.",
    "**{N:Lier deux objets}** (فئة **{N:Objets (créer, détruire, tirer)}**): الشيء نفسه، **أثناء اللعب**: الكائن A يصبح ابنًا لـ B (يتبعه ويدور معه). مثال: البطل يلتقط سيفًا، فيتبعه السيف بعد ذلك. إعداد **الإجراء** «فصل: A لا يتبع أي شيء بعد الآن» لفكّه.",
    "**{N:Relier deux objets}** (فئة **{N:Physique}**): رابط **فيزيائي** حقيقي، في البعدين (مفصلة، قضيب، نابض، حبل، عجلة…)، بين كائنات **{N:Physique réaliste}**: تتأرجح، تشد، ترتد. مثال: بندول، جسر من الألواح. **{N:Couper une liaison}** يفكّه.",
    "**{N:Attacher deux objets (3D)}**: الشيء نفسه في **الأبعاد الثلاثة** (مفصلة، مفصل كروي، نابض، ملحوم)، مع كائنات فيزيائية ثلاثية الأبعاد؛ و**{N:Détacher (3D)}** يفصلها. مثال: باب يتأرجح. لتمسك شيئًا في اليد: **{N:Accrocher à une main (3D)}**."]]]],
  ["h2", "{N:Mettre le jeu en pause} أم {N:Vitesse du jeu (ralenti)} أم {N:Arrêt sur image (impact)}؟", "pause-ralenti-arret"],
  ["bloc", [["ul", [
    "**{N:Mettre le jeu en pause}**: يتوقف المشهد (الحركات، المؤقتات، الموسيقى) حتى **{N:Reprendre le jeu}** (أو تغيير المشهد). أزرار الإيقاف المؤقت توضع في واجهة HUD. مثال: قائمة إيقاف مؤقت، انظر [قائمة إيقاف مؤقت](guide:faire-pause).",
    "**{N:Vitesse du jeu (ralenti)}**: اللعبة كلها تصبح أبطأ أو أسرع (1 = عادي، 0.5 = حركة بطيئة، 2 = أسرع مرتين) و**تبقى كذلك** حتى تضع 1 من جديد، أو حتى يتغيّر المشهد. مثال: حركة بطيئة عندما يقفز البطل فوق الزعيم.",
    "**{N:Arrêt sur image (impact)}**: يجمّد (تقريبًا) اللعبة كلها **لحظة قصيرة جدًا**، ثم تستمر اللعبة **وحدها**. مثال: 0.06 ثانية عندما ينفجر عدو، لتعطي الضربة قوة أكبر."]]]],
  ["h2", "متغير اللعبة أم المشهد أم الكائن؟", "variable-jeu-objet"],
  ["bloc", [["ul", [
    "**متغير اللعبة** (**{N:VARIABLES DU JEU}**، أو **{N:Nouvelle variable…}** في إعدادات العقدة): **قيمة واحدة** للعبة كلها، تبقى من مشهد إلى آخر. مثال: `score`، `vies`.",
    "**متغير المشهد** (**{N:Nouvelle variable}** ← **{N:De cette scène}**): لا يوجد إلا في هذا المشهد، و**يعود إلى قيمته الأولى في كل مرة يُفتح فيها المشهد**. مثلًا: عدد الأعداء الذين يجب هزيمتهم في هذا المستوى.",
    "**متغير الكائن**: **لكل كائن متغيره**، ولكل نسخة أيضًا. مثال: `vie` (الصحة) لكل عدو. يُصنع بعقدة: **{N:Donner de la vie à l'objet}** (`vie`)، أو **{N:Modifier une statistique}** (أي اسم تريده) أو **{N:Donner les valeurs d'une ligne (tableau)}**.",
    "لإنشائه دون عقدة: المس الكائن، ثم في المفتش **{N:Pour les nœuds (tag, parent)}** ← **{N:VARIABLES DE L'OBJET}** ← **{N:Ajouter une variable}** (الاسم، النوع، القيمة الأولى).",
    "لتقرأه في صيغة: اسم الكائن، ثم نقطة، ثم المتغير: `=ennemi.vie`، أو `=implique.vie` للكائن المعني (الكائن الملموس).",
    "لتغييره: **{N:Modifier une statistique}**؛ ولاختباره: **{N:Si la statistique…}**. انظر أيضًا [صنع متغير واستعماله](guide:faire-variable).",
    "**{N:Ajouter à une variable}** و**{N:Modifier une variable}** يغيّرانه أيضًا: في قائمة **{N:Variable}**، اختره من مجموعة **{N:Variables des objets (colonnes des tableaux…)}**، واستهدف الكائن في **{N:①  Sur quoi ?}**."]]]],
  ["h2", "{N:Sauvegarder l'état} أم {N:Sauvegarder les variables dans un fichier}؟", "sauvegarder-etat-fichier"],
  ["bloc", [["ul", [
    "**{N:Sauvegarder l'état}**: **نقطة حفظ** أثناء اللعب. تحتفظ في الذاكرة بكائنات المشهد ومتغيرات اللعبة؛ و**{N:Restaurer l'état}** يعيد كل شيء كما كان في تلك اللحظة. نقطة حفظ واحدة فقط في كل مرة، ويضيع كل شيء عند إغلاق اللعبة. مثال: علم في منتصف المستوى.",
    "**{N:Sauvegarder les variables dans un fichier}**: يكتب المتغيرات **على الهاتف**: تبقى موجودة عندما يفتح اللاعب اللعبة من جديد. و**{N:Charger les variables depuis un fichier}** يسترجعها. مواقع الكائنات لا تُحفظ. مثال: أفضل نتيجة، المستوى الذي وصل إليه.",
    "طريقة العمل: [الاحتفاظ بالنقاط (الحفظ)](guide:faire-sauvegarde)."]]]],
  ["h2", "{N:Tombe et rebondit} أم {N:Physique réaliste}؟", "tombe-physique-realiste"],
  ["bloc", [["ul", [
    "**{N:Tombe et rebondit}** (في **{N:⚙ Comportement de l'objet}**): بسيط وخفيف. يسقط الكائن إلى الأسفل مباشرة، ويرتد قليلًا أو كثيرًا (**{N:Rebond}**، **{N:Gravité}**) ويتوقف على كائنات **{N:Sol / mur}**. لا يدور ولا يتدحرج. مثال: فاكهة تسقط، قطعة نقدية ترتد.",
    "**{N:Physique réaliste}**: كما في الحياة الحقيقية. الكائن يتدحرج، يدور، يتكدس، يدفع الآخرين. الإعدادات: **{N:Type d'objet}**، **{N:Matière}** (خشب، جليد، مطاط…)، **{N:Poids}**، **{N:Rebond}**… مثال: كومة صناديق تنهار.",
    "كائنات **{N:Physique réaliste}** فقط تعمل مع **{N:Relier deux objets}** و**{N:Pousser (force physique)}** و**{N:Explosion (souffle physique)}** و**{N:Au choc (physique)}**."]]]]
 ]
}
