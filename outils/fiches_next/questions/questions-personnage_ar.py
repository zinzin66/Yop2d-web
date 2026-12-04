T = {
 "titre_page": "أسئلة عن الشخصية وأزرار التحكم | Yop2D Next",
 "description": "عصا التحكم، زر الحركة، الركض، القفزة المزدوجة، لاعبان، يد التحكم، شخصية من قطع، وجه يتكلم، نقطة حفظ، منصة قفز: كل الأجوبة في Yop2D Next.",
 "h1": "أسئلة عن الشخصية وأزرار التحكم",
 "carte": ["أسئلة عن الشخصية", "عصا التحكم، الأزرار، القفزة المزدوجة، يد التحكم، نقطة الحفظ…"],
 "blocs": [
  ["p", "بطلك، وأزرار التحكم به على الشاشة، وحركاته: هذه أكثر الأسئلة. إعدادات البطل موجودة في **{N:⚙ Comportement de l'objet}** (انظر [أسئلة عن السلوك](guide:questions-comportement))."],
  ["tip", "كلمة لا تفهمها؟ انظر [كلمات Yop2D](guide:glossaire)."],
  ["h2", "كيف أضيف عصا تحكم؟", "ajouter-joystick"],
  ["bloc", [["ul", [
   "زر **{N:Ajouter}** (+) ← **{N:Interactifs}** ← **{N:Joystick}**، ثم **{N:Ajouter}**. ضعها أسفل الشاشة على اليسار.",
   "يجب أن يكون بطلك **{N:Personnage de plateforme}** أو **{N:Personnage vu de dessus}**، مع **{N:Commandes}** على **{N:Joystick}**: يتبعها وحده، بلا حاجة إلى عقدة.",
   "في الثلاثي الأبعاد، **{N:Personnage à la 3e personne}** له من قبل عصا تحكم على الشاشة. لكائن ثلاثي الأبعاد آخر: عقدة **{N:Déplacer au joystick (3D)}**.",
   "لعُقدك الخاصة: **{N:Si joystick}**، أو المعادلتان ‏`=joystick.x` و‏`=joystick.y` (من ‎-1 إلى 1)."]]]],
  ["h2", "كيف أضيف زر حركة (إطلاق، قفز)؟", "bouton-action"],
  ["bloc", [["ul", [
   "**{N:Ajouter}** ← **{N:Interactifs}** ← **{N:Bouton d'action}**: زر مستدير، مثل زر يد التحكم. سمّه، مثلًا **shoot**.",
   "في **{N:Blueprint}**: **{N:Au clic sur un objet}** (الكائن **shoot**) ← ما تريد: **{N:Tirer un objet}**، **{N:Jouer un son}**…",
   "لتستمر في الإطلاق ما دام الإصبع عليه: **{N:Doigt maintenu sur un objet}** ← **{N:Pas plus d'une fois toutes les…}** (‏0.3 ثانية) ← **{N:Tirer un objet}**.",
   "للقفز، لا حاجة إلى عقدة: [القفز بزر](guide:faire-sauter-bouton). للإطلاق: [إطلاق قذيفة](guide:faire-tirer)."]]]],
  ["h2", "كيف أجعل البطل يركض ما دام الزر مضغوطًا؟", "courir"],
  ["bloc", [["ol", [
   "ضع **{N:Bouton d'action}** وسمّه **run**.",
   "**{N:Doigt maintenu sur un objet}** (run) ← **{N:Changer le comportement}** (بطلك، **{N:Vitesse}**: **{N:Rapide}**).",
   "**{N:Fin de clic}** ← **{N:Changer le comportement}** (بطلك، **{N:Vitesse}**: **{N:Normale}**): عندما يرتفع الإصبع، يعود إلى المشي.",
   "لسرعات أدق (وحل، مكافأة): **{N:La vitesse suit une variable (en %)}**، في **{N:⚙ Comportement de l'objet}**."]]]],
  ["h2", "كيف أصنع قفزة مزدوجة؟", "double-saut"],
  ["bloc", [["ol", [
   "البطل (**hero**): **{N:Personnage de plateforme}**، مع زر **jump** في **{N:Bouton pour sauter}** (انظر [القفز بزر](guide:faire-sauter-bouton)). هذا الإعداد يقوم بالقفزة الأولى.",
   "أنشئ متغيرًا **jumps**: **{N:Nombre entier}**، قيمته في البداية 0.",
   "**{N:Au clic sur un objet}** (jump) ← **{N:Si au sol}** (hero) ← مخرج «خطأ» ← **{N:Si une variable…}** (jumps يساوي 0) ← مخرج «صحيح» ← **{N:Impulsion (saut)}** (hero، ‎-15) ← **{N:Modifier une variable}** (jumps = 1).",
   "**{N:À chaque image}** ← **{N:Si au sol}** (hero) ← مخرج «صحيح» ← **{N:Modifier une variable}** (jumps = 0): عندما يعود إلى الأرض، يستطيع القفز مرتين من جديد."]]]],
  ["h2", "كيف يلعب لاعبان على الجهاز اللوحي نفسه؟", "deux-joueurs"],
  ["bloc", [["ul", [
   "البطل 1: **{N:Commandes}** على **{N:Joystick}**، مع **{N:Joystick}** على يسار الشاشة.",
   "البطل 2: **{N:Commandes}** على **{N:Boutons}**، مع أزراره على اليمين: **{N:Bouton gauche}**، **{N:Bouton droite}**، **{N:Bouton pour sauter}**…",
   "كل لاعب يضع أصابعه في جهته: عدة أصابع معًا تعمل.",
   "لا يستطيع Yop2D Next بعد ربط عصا تحكم ثانية ببطل ثانٍ: الأبطال الذين على **{N:Joystick}** يتبعون كلهم العصا الأولى."]]]],
  ["h2", "كيف ألعب بيد تحكم؟", "manette"],
  ["bloc", [["ul", [
   "صِل يد التحكم (سلك USB أو بلوتوث): لا شيء تضبطه، تعمل فورًا، في الثنائي والثلاثي الأبعاد.",
   "العصا اليسرى أو أزرار الاتجاهات تعمل مثل عصا التحكم على الشاشة: البطل الذي على **{N:Joystick}** يتبعها.",
   "الزر A = قفز، B = حركة، X = ركض: تعمل مثل إصبع على أزرار لعبتك التي يبدأ اسمها بـ **jump** (أو saut)، **action**، **run** (أو courir). الزر B يبدأ أيضًا حدث **{N:Au bouton Action}**.",
   "في الثلاثي الأبعاد، العصا اليمنى تدير الكاميرا."]]]],
  ["h2", "كيف أصنع شخصية من قطع تمشي؟", "personnage-morceaux"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** ← **{N:Outils}** ← **{N:Atelier personnage}**.",
   "**{N:Nouveau : découper mon image (une seule image)}** (شخصية تُرى من الجانب)، أو **{N:Nouveau : j'ai déjà les morceaux (une image par morceau)}**.",
   "قصّ القطع بإصبعك (الرأس، الجسم، الذراعان، الساقان)، ثم ضع الدوائر على المفاصل: **{N:Poser pour moi}** يفعل ذلك عنك.",
   "**{N:3 Animer}**: ضع علامة على **{N:Mouvements prêts}** التي تريدها (مشي، قفز، هجوم…).",
   "**{N:4 Dans le jeu}**: **{N:Poser dans la scène}** (يتحرك مباشرة)، أو **{N:Créer les animations}**: حركات يتعرّف عليها **{N:Personnage de plateforme}** وحده."]]]],
  ["h2", "كيف أصنع وجهًا يتكلم ويرمش؟", "portrait"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** ← **{N:Outils}** ← **{N:Portrait animé}** ← **{N:Nouveau portrait (une image d'un personnage vu de face)}**.",
   "**{N:1 Visage}**: ارسم حول الرأس والعينين والفم (أو **{N:Trouver pour moi}**). **{N:2 Expressions}**: أضف فرحان، حزين… بـ **{N:Nouvelle expression}**.",
   "**{N:4 Dans le jeu}** ← **{N:Poser dans la scène}**: يرمش، ويميل رأسه ويتنفس وحده.",
   "العُقد: **{N:Faire parler (portrait)}** (يتحرك الفم للمدة المختارة)، **{N:Changer l'expression (portrait)}**، **{N:Pencher la tête (portrait)}**. مع **{N:Dire une phrase}**، يتحرك الفم وحده من قبل."]]]],
  ["h2", "كيف أجعل شخصية تنظر إلى شيء أو تصوّب نحوه؟", "regarder-viser"],
  ["bloc", [["ul", [
   "لشخصية من **{N:Atelier personnage}** موضوعة في المشهد (لا صورة بسيطة).",
   "**{N:Regarder vers (personnage)}**: تدير رأسها نحو الإصبع أو نحو كائن (**{N:Objet B}**)، دون أن تتوقف عن المشي.",
   "**{N:Viser avec le bras (personnage)}**: توجّه ذراعها الأمامية نحو الإصبع أو الكائن، لتطلق أو لتشير. اضبط « تشغيل » على لا لتتوقف.",
   "لصورة بسيطة، يدور الكائن كله: **{N:Orienter vers}** (برج يصوّب نحو اللاعب)."]]]],
  ["h2", "كيف أعرف إن كان البطل على الأرض أو يتحرك؟", "au-sol-en-mouvement"],
  ["bloc", [["ul", [
   "**{N:Si au sol}**: مخرج «صحيح» إن كان الكائن واقفًا على أرض (**{N:Sol / mur}**، منصة)، «خطأ» إن كان في الهواء. يعمل أيضًا في الثلاثي الأبعاد.",
   "**{N:Si en mouvement}**: «صحيح» إن تحرك الكائن منذ الصورة السابقة.",
   "ضعهما بعد **{N:À chaque image}** أو بعد لمسة: القفز فقط على الأرض، أصوات الخطوات فقط عندما يمشي…"]]]],
  ["h2", "كيف أجعل البطل يعود إلى آخر علم (نقطة حفظ)؟", "checkpoint"],
  ["bloc", [["ol", [
   "اسم بطلك **heros**. أنشئ متغيرين **posx** و**posy** (**{N:Nombre à virgule}**).",
   "**{N:Au démarrage}** ← **{N:Modifier une variable}** (posx، ‏`=heros.x`) ← **{N:Modifier une variable}** (posy، ‏`=heros.y`).",
   "علم بالوسم **flag**: **{N:Quand un objet touche un tag}** (heros، flag) ← نفس عقدتي **{N:Modifier une variable}**.",
   "**{N:Zone}** في أسفل المرحلة تمامًا، بالوسم **void**: **{N:Quand un objet touche un tag}** (heros، void) ← **{N:Déplacer un objet}** (heros، X ‏`=posx`، Y ‏`=posy`).",
   "في الثلاثي الأبعاد، الأمر جاهز: ضع **{N:Point de passage}** (**{N:Ajouter}** ← **{N:Formes 3D}**) واختر **{N:Vide autour des sols}** في **{N:Réglages de la scène 3D}**. البطل الذي يسقط يعود إلى هناك وحده، ويبدأ **{N:Quand le héros tombe}**."]]]],
  ["h2", "كيف أصنع منصة قفز ترسل البطل عاليًا جدًا؟", "trampoline"],
  ["bloc", [["ul", [
   "ضع منصة القفز، وأعطها الوسم **trampoline** وسلوك **{N:Sol / mur}**: يهبط البطل عليها.",
   "**{N:Quand un objet touche un tag}** (hero، trampoline) ← **{N:Impulsion (saut)}** (hero، ‎-28).",
   "العدد السالب يصعد: كلما كبر، كانت القفزة أعلى (قفزة **{N:Moyen}** حوالي ‎-18).",
   "ليرتدّ فقط عندما يسقط عليها: إعداد **{N:Côté touché}** في العقدة نفسها، على الأسفل."]]]],
  ["tip", "مشروح من قبل خطوة بخطوة: [القفز بزر](guide:faire-sauter-bouton)، [تغيير ارتفاع القفز](guide:faire-hauteur-saut)، [حركة تتبع التنقل](guide:faire-animations)، [كاميرا تتبع البطل](guide:faire-camera)، [لعبة بمنظر من الأعلى](guide:faire-vue-dessus)، [كائن يسقط](guide:faire-chute)."],
 ]
}
