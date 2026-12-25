"""Page « Les bases avec les nœuds » (YopD), langue : fa. Mini fiches de quelques nœuds. Mise en forme : voir outils/generer_yopd.py ; recettes et images : recettes.py."""
TITRE = "مبانی کار با گره‌ها"
MENU = "مبانی کار با گره‌ها"
SOUS_TITRE = "کارت‌های کوچک: یک تصویر، چند گره و تنظیماتشان. همین."
DESCRIPTION = "کارت‌های کوچک برای شروع کار با YopD: حرکت دادن شیء، پرش، امتیاز، جان، تغییر صحنه، پخش صدا… تصویر گره‌های وصل‌شده و تنظیمات آن‌ها."
DEPUIS = "نام‌های **btn1**، **player**، **coin**… فقط نمونه‌اند: نام شیءهای خودت را بگذار."
PIED = "YopD · مبانی کار با گره‌ها"
BLOCS = [
 ('ul', [
  "[حرکت دادن شیء با دکمه](#deplacer-bouton)",
  "[حرکت تا وقتی دکمه فشرده است](#tenir)",
  "[پرش با دکمه](#sauter)",
  "[نمایش امتیاز](#afficher-score)",
  "[برداشتن سکه](#ramasser)",
  "[از دست دادن جان](#perdre-vie)",
  "[شروع دوباره وقتی جانی نمانده](#recommencer)",
  "[انجام کاری وقتی امتیاز ۱۰ شد](#score-10)",
  "[تغییر صحنه](#changer-scene)",
  "[پنهان کردن و نشان دادن شیء](#cacher-montrer)",
  "[پخش صدا](#jouer-son)",
  "[صبر کردن و سپس انجام کار](#attendre)",
 ]),

 ('h2', "حرکت دادن شیء با دکمه", 'deplacer-bouton'),
 ('p', "با هر لمس **btn1**، شیء **player** یک متر به راست می‌رود."),
 ('img', 'bases/{langue}/deplacer_bouton.png', "{N:Au clic sur un objet} ← {N:Déplacer de}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: انتخاب کن: **btn1**.",
  "**{N:Déplacer de}**: انتخاب کن: **player**، **{N:X en plus}** = 1، **{N:Y en plus}** = 0.",
 ]),
 ('tip', "به چپ: `X = -1`. به بالا: `X = 0` و `Y = 1`. فاصله‌ها به متر است: با ۱۰، شیء زود از صفحه بیرون می‌رود."),

 ('h2', "حرکت تا وقتی دکمه فشرده است", 'tenir'),
 ('p', "تا وقتی انگشت روی **btn1** است، **player** حرکت می‌کند و با برداشتن انگشت می‌ایستد."),
 ('img', 'bases/{langue}/tenir.png', "{N:Au clic sur un objet} ← {N:Avancer} · {N:Fin de clic sur un objet} ← {N:Arrêter}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: انتخاب کن: **btn1**.",
  "**{N:Avancer}**: انتخاب کن: **player**، `3 m/s`.",
  "**{N:Fin de clic sur un objet}**: انتخاب کن: **btn1**.",
  "**{N:Arrêter}**: انتخاب کن: **player**.",
 ]),
 ('tip', "این‌ها دو زنجیرهٔ کوچک جدا هستند. برای رفتن به چپ، `-3` بگذار."),

 ('h2', "پرش با دکمه", 'sauter'),
 ('p', "با هر لمس **btn1**، شیء **player** می‌پرد."),
 ('img', 'bases/{langue}/sauter.png', "{N:Au clic sur un objet} ← {N:Sauter}"),
 ('ul', [
  "**اول**: رفتار **player** باید **{N:Tombe (gravité)}** و رفتار زمین **{N:Solide (ne bouge pas)}** باشد.",
  "**{N:Au clic sur un objet}**: انتخاب کن: **btn1**.",
  "**{N:Sauter}**: انتخاب کن: **player**، `2 m`.",
 ]),
 ('tip', "با [رفتار](guide:comportement) **{N:Personnage de plateforme}** دکمهٔ پرش از قبل هست: هیچ گره‌ای لازم نیست."),

 ('h2', "نمایش امتیاز", 'afficher-score'),
 ('p', "هر لمس **btn1** یک امتیاز اضافه می‌کند و متن روی صفحه خودش عوض می‌شود."),
 ('img', 'bases/{langue}/afficher_score.png', "{N:Au clic sur un objet} ← {N:Ajouter à variable}"),
 ('ul', [
  "**اول**: متغیری به نام **score** بساز؛ عدد صحیحی که از ۰ شروع می‌شود ([روش کار](guide:variables)).",
  "**{N:Texte}**: یک شیء **{N:Texte}** بگذار و در آن `Score: {score}` بنویس. هنگام بازی، `{score}` به عدد تبدیل می‌شود. بدون هیچ گره‌ای!",
  "**{N:Au clic sur un objet}**: انتخاب کن: **btn1**.",
  "**{N:Ajouter à variable}**: انتخاب کن: **score**، **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "این کار با همهٔ متغیرهایت شدنی است، مثلاً `Lives: {lives}`."),

 ('h2', "برداشتن سکه", 'ramasser'),
 ('p', "وقتی **player** به سکه‌ای می‌خورد، سکه ناپدید می‌شود و امتیاز ۱ واحد بالا می‌رود. این ۳ گره برای همهٔ سکه‌ها کافی است."),
 ('img', 'bases/{langue}/ramasser.png', "{N:Quand touche un tag} ← {N:Détruire} ← {N:Ajouter à variable}"),
 ('ul', [
  "**اول**: در تنظیمات هر سکه، در خانهٔ **{N:Tag}** بنویس **coin**. این برچسبی مشترک میان چند شیء است.",
  "**{N:Quand touche un tag}**: انتخاب کن: **player**، **{N:Tag}** = **coin**.",
  "**{N:Détruire}**: انتخاب کن: **{N:L'objet concerné}**. همان سکه‌ای است که تازه لمس شده.",
  "**{N:Ajouter à variable}**: انتخاب کن: **score**، **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "برای افزودن صدا، در پایان **{N:Jouer un son}** را وصل کن."),

 ('h2', "از دست دادن جان", 'perdre-vie'),
 ('p', "وقتی **player** به دشمنی می‌خورد، یک جان از دست می‌دهد."),
 ('img', 'bases/{langue}/perdre_vie.png', "{N:Quand touche un tag} ← {N:Ajouter à variable}"),
 ('ul', [
  "**اول**: متغیری به نام **lives** بساز که از ۳ شروع شود و در خانهٔ **{N:Tag}** هر دشمن بنویس **enemy**.",
  "**{N:Quand touche un tag}**: انتخاب کن: **player**، **{N:Tag}** = **enemy**.",
  "**{N:Ajouter à variable}**: انتخاب کن: **lives**، **{N:Combien en plus}** = `-1`.",
 ]),
 ('tip', "برای گرفتن جان، همین کار را با ۱ به‌جای `-1` انجام بده."),

 ('h2', "شروع دوباره وقتی جانی نمانده", 'recommencer'),
 ('p', "همین که **lives** به ۰ برسد، بازی با همهٔ جان‌ها از اول شروع می‌شود."),
 ('img', 'bases/{langue}/recommencer.png', "{N:Variable changée} ← {N:Si variable} ← {N:Recommencer le jeu}"),
 ('ul', [
  "**{N:Variable changée}**: انتخاب کن: **lives**.",
  "**{N:Si variable}**: انتخاب کن: **lives**، **{N:est au plus}**، 0.",
 ]),
 ('tip', "گرهٔ آخر را به خروجی **{N:oui}** وصل کن. این کارت مکمل «از دست دادن جان» است."),

 ('h2', "انجام کاری وقتی امتیاز ۱۰ شد", 'score-10'),
 ('p', "همین که **score** به ۱۰ برسد، پیامی نشان داده می‌شود."),
 ('img', 'bases/{langue}/score_10.png', "{N:Variable changée} ← {N:Si variable} ← {N:Petit message}"),
 ('ul', [
  "**{N:Variable changée}**: انتخاب کن: **score**.",
  "**{N:Si variable}**: انتخاب کن: **score**، **{N:est égale à}**، 10.",
  "**{N:Petit message}**: **{N:Le texte}** = **بردی!**",
 ]),
 ('tip', "اگر امتیاز ممکن است از ۹ به ۱۲ بپرد، به‌جای **{N:est égale à}** گزینهٔ **{N:est au moins}** را انتخاب کن. گرهٔ آخر را به خروجی **{N:oui}** وصل کن."),

 ('h2', "تغییر صحنه", 'changer-scene'),
 ('p', "لمس **btn1** صحنهٔ دیگری را باز می‌کند."),
 ('img', 'bases/{langue}/changer_scene.png', "{N:Au clic sur un objet} ← {N:Aller à la scène}"),
 ('ul', [
  "**اول**: صحنهٔ دوم را بساز.",
  "**{N:Au clic sur un objet}**: انتخاب کن: **btn1**.",
  "**{N:Aller à la scène}**: انتخاب کن: **Level 2**.",
 ]),
 ('tip', "برای تغییر نرم‌تر، از گرهٔ **{N:Aller à la scène en fondu}** استفاده کن."),

 ('h2', "پنهان کردن و نشان دادن شیء", 'cacher-montrer'),
 ('p', "**btn1** شیء **player** را پنهان می‌کند و **btn2** آن را برمی‌گرداند."),
 ('img', 'bases/{langue}/cacher_montrer.png', "{N:Au clic sur un objet} ← {N:Cacher} · {N:Au clic sur un objet} ← {N:Montrer}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: انتخاب کن: **btn1**.",
  "**{N:Cacher}**: انتخاب کن: **player**.",
  "**{N:Au clic sur un objet}**: انتخاب کن: **btn2**.",
  "**{N:Montrer}**: انتخاب کن: **player**.",
 ]),
 ('tip', "با **{N:Détruire}** شیء برای همیشه از بین می‌رود. با **{N:Cacher}** می‌تواند برگردد."),

 ('h2', "پخش صدا", 'jouer-son'),
 ('p', "با هر لمس **btn1** صدایی شنیده می‌شود."),
 ('img', 'bases/{langue}/jouer_son.png', "{N:Au clic sur un objet} ← {N:Jouer un son}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: انتخاب کن: **btn1**.",
  "**{N:Jouer un son}**: انتخاب کن: **{N:Pièce}**.",
 ]),
 ('tip', "صداهایی که به پروژه‌ات افزوده‌ای هم در همین فهرست هستند."),

 ('h2', "صبر کردن و سپس انجام کار", 'attendre'),
 ('p', "۲ ثانیه پس از لمس **btn1**، شیء **player** ناپدید می‌شود."),
 ('img', 'bases/{langue}/attendre.png', "{N:Au clic sur un objet} ← {N:Attendre} ← {N:Cacher}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: انتخاب کن: **btn1**.",
  "**{N:Attendre}**: `2 s`.",
  "**{N:Cacher}**: انتخاب کن: **player**.",
 ]),
 ('tip', "در مدت انتظار، بقیهٔ بازی ادامه دارد."),
]
