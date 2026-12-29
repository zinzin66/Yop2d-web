"""Page « Les bases avec les nœuds » (YopNext), langue : fa. Mini fiches de quelques nœuds. Mise en forme : voir outils/generer_yopd.py ; recettes et images : recettes.py."""
TITRE = "مبانی کار با گره‌ها"
MENU = "مبانی کار با گره‌ها"
SOUS_TITRE = "کارت‌های کوچک: یک تصویر، چند گره و تنظیماتشان. همین."
DESCRIPTION = "کارت‌های کوچک برای شروع کار با YopNext: حرکت دادن شیء، پرش، امتیاز، جان، تغییر صحنه، پخش صدا… تصویر گره‌های وصل‌شده و تنظیمات آن‌ها."
DEPUIS = "نام‌های **btn1**، **player**، **coin**… فقط نمونه‌اند: نام شیءهای خودت را بگذار."
PIED = "YopNext · مبانی کار با گره‌ها"
BLOCS = [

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
 ('tip', "در ویرایشگر، برای رفتن سریع از یک صحنه به صحنهٔ دیگر: نام صحنه را در بالا لمس کن، سپس صحنهٔ دلخواه را **دو بار** لمس کن. صحنه باز و پنجره بسته می‌شود."),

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

 ('h2', "شلیک گلوله", 'tirer'),
 ('p', "با هر لمس **btn1**، شیء **player** گلوله‌ای به جلو شلیک می‌کند."),
 ('img', 'bases/{langue}/tirer.png', "{N:Au clic sur un objet} ← {N:Tirer}"),
 ('ul', [
  "**اول**: یک شیء **bullet** بیرون از صفحه بگذار. این الگو است: هر شلیک یک کپی از آن می‌سازد.",
  "**{N:Au clic sur un objet}**: انتخاب کن: **btn1**.",
  "**{N:Tirer}**: انتخاب کن: **player**، **bullet**، `8 m/s`.",
 ]),
 ('tip', "در **{N:Tirer}** اول شلیک‌کننده و بعد گلوله را انتخاب کن. گلوله وقتی از صفحه بیرون برود خودش ناپدید می‌شود."),

 ('h2', "نابود کردن دشمن با گلوله", 'toucher-ennemi'),
 ('p', "وقتی گلوله‌ای به دشمن بخورد، دشمن ناپدید می‌شود."),
 ('img', 'bases/{langue}/toucher_ennemi.png', "{N:Quand touche un tag} ← {N:Détruire}"),
 ('ul', [
  "**اول**: در خانهٔ **{N:Tag}** هر دشمن بنویس **enemy**.",
  "**{N:Quand touche un tag}**: انتخاب کن: **bullet**، **{N:Tous ses pareils}**، **{N:Tag}** = **enemy**.",
  "**{N:Détruire}**: انتخاب کن: **{N:L'objet concerné}**. همان دشمنی است که تازه گلوله خورده.",
 ]),
 ('tip', "این کارت مکمل «شلیک گلوله» است. برای گرفتن امتیاز، در پایان **{N:Ajouter à variable}** را وصل کن."),

 ('h2', "دشمنی که بازیکن را تعقیب می‌کند", 'poursuivre'),
 ('p', "از شروع بازی، دشمن به سمت **player** می‌رود و همه‌جا دنبالش می‌کند."),
 ('img', 'bases/{langue}/poursuivre.png', "{N:Au démarrage} ← {N:Poursuivre}"),
 ('ul', [
  "**{N:Poursuivre}**: انتخاب کن: **enemy**، **player**، `2 m/s`.",
 ]),
 ('tip', "اول تعقیب‌کننده و بعد کسی را که تعقیب می‌شود انتخاب کن. برای اینکه بازیکن شانس داشته باشد، دشمن را کندتر از او بگذار."),

 ('h2', "ظاهر کردن دشمن‌ها", 'apparaitre'),
 ('p', "هر ۲ ثانیه دشمن تازه‌ای از بالای صفحه می‌افتد، هر بار در جایی دیگر."),
 ('img', 'bases/{langue}/apparaitre.png', "{N:Toutes les} ← {N:Créer une copie à} · {N:Nombre au hasard}"),
 ('ul', [
  "**اول**: یک شیء **enemy** با [رفتار](guide:comportement) **{N:Tombe (gravité)}** بیرون از صفحه بگذار. این الگو است.",
  "**{N:Toutes les}**: `2 s`.",
  "**{N:Créer une copie à}**: انتخاب کن: **enemy**، **{N:Y}** = 5.",
  "**{N:Nombre au hasard}**: **{N:De}** = `-6`، **{N:À}** = 6. لوزی سبز آن را به خانهٔ **{N:X}** وصل کن.",
 ]),
 ('tip', "گرهٔ سبز هر بار عدد متفاوتی می‌دهد. اگر می‌خواهی دشمن‌ها همیشه از یک جا بیایند، آن را بردار و در **{N:X}** عددی بنویس."),

 ('h2', "لمس شیء برای ناپدید کردن آن", 'toucher-detruire'),
 ('p', "بادکنک را لمس می‌کنی: ناپدید می‌شود و ۱ امتیاز می‌گیری."),
 ('img', 'bases/{langue}/toucher_detruire.png', "{N:Au clic sur un objet} ← {N:Détruire} ← {N:Ajouter à variable}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: انتخاب کن: **balloon**.",
  "**{N:Détruire}**: انتخاب کن: **balloon**.",
  "**{N:Ajouter à variable}**: انتخاب کن: **score**، **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "شیء را می‌شود مثل دکمه لمس کرد: لازم نیست رویش دکمه بگذاری."),

 ('h2', "کلیدی که در را باز می‌کند", 'cle-porte'),
 ('p', "وقتی **player** به کلید بخورد، کلید و در ناپدید می‌شوند. راه باز است!"),
 ('img', 'bases/{langue}/cle_porte.png', "{N:Quand se touchent} ← {N:Détruire} ← {N:Détruire}"),
 ('ul', [
  "**اول**: رفتار در باید **{N:Solide (ne bouge pas)}** باشد: راه را می‌بندد.",
  "**{N:Quand se touchent}**: انتخاب کن: **player**، **key**.",
  "**{N:Détruire}**: انتخاب کن: **key**.",
  "**{N:Détruire}**: انتخاب کن: **door**.",
 ]),
 ('tip', "برای صدای در، در پایان **{N:Jouer un son}** را وصل کن."),

 ('h2', "فهمیدن اینکه کسی وارد یک ناحیه شده", 'zone'),
 ('p', "ناحیه یک مستطیل است که **در بازی دیده نمی‌شود**. وقتی **player** وارد آن شود کاری را شروع می‌کند، و وقتی بیرون برود کاری دیگر: پیام، در، تله، خط پایان…"),
 ('img', 'bases/{langue}/zone_scene.png', "در ویرایشگر ناحیه دیده می‌شود: همان مستطیل سبز انتخاب‌شده."),
 ('img', 'bases/{langue}/zone.png', "{N:Quand se touchent} ← {N:Petit message} · {N:Ne se touchent plus} ← {N:Petit message}"),
 ('ul', [
  "**اول**: **{N:+ Ajouter...}** ← **{N:Zone}** را لمس کن. آن را هر جا می‌خواهی بگذار، بعد دستگیره‌هایش را بکش تا بزرگ شود.",
  "**{N:Quand se touchent}**: انتخاب کن: **player**، **{N:Zone}**.",
  "**{N:Petit message}**: **{N:Le texte}** = **سلام!**",
  "**{N:Ne se touchent plus}**: انتخاب کن: **player**، **{N:Zone}**.",
  "**{N:Petit message}**: **{N:Le texte}** = **به امید دیدار!**",
 ]),
 ('img', 'bases/{langue}/zone_jeu.png', "در بازی دیده نمی‌شود، ولی **player** واقعاً داخل آن است: پیام ظاهر می‌شود. خط‌چینی که اینجا اضافه شده جای آن را نشان می‌دهد."),
 ('tip', "به جای پیام، هر چه می‌خواهی وصل کن: **{N:Détruire}**، **{N:Jouer un son}**، **{N:Aller à la scène}**…"),
 ('tip', "ناحیه جلوی **player** را نمی‌گیرد: از آن رد می‌شود. برای ساختن یک دیوار نامرئی، [رفتار](guide:comportement) **{N:Solide (ne bouge pas)}** را انتخاب کن. ناحیه را هم صاف نگه دار: اگر آن را بچرخانی، باز هم طوری واکنش نشان می‌دهد که انگار صاف است."),

 ('h2', "برگشت به شروع هنگام افتادن", 'tomber'),
 ('p', "اگر **player** در چاله‌ای بیفتد، به جایی که در آغاز بود برمی‌گردد."),
 ('img', 'bases/{langue}/tomber.png', "{N:Tombe dans le vide} ← {N:Remettre au départ}"),
 ('ul', [
  "**{N:Tombe dans le vide}**: انتخاب کن: **player**.",
  "**{N:Remettre au départ}**: انتخاب کن: **player**.",
 ]),
 ('tip', "برای اینکه یک جان هم کم شود، در پایان **{N:Ajouter à variable}** را با **lives** و `-1` وصل کن."),

 ('h2', "دوربین دنبال بازیکن", 'camera-suit'),
 ('p', "نما همراه **player** حرکت می‌کند: مرحله‌ات می‌تواند خیلی بزرگ‌تر از صفحه باشد."),
 ('img', 'bases/{langue}/camera_suit.png', "{N:Au démarrage} ← {N:La caméra suit}"),
 ('ul', [
  "**{N:La caméra suit}**: انتخاب کن: **player**.",
 ]),
 ('tip', "در صحنه دکور بگذار. روی پس‌زمینهٔ خالی، حرکت دوربین دیده نمی‌شود."),

 ('h2', "شمارش معکوس", 'temps'),
 ('p', "زمان هر ثانیه ۱ واحد کم می‌شود و روی ۰ می‌ایستد."),
 ('img', 'bases/{langue}/temps.png', "{N:Toutes les} ← {N:Si variable} ← {N:Ajouter à variable}"),
 ('ul', [
  "**اول**: متغیری به نام **time** بساز که از ۳۰ شروع شود و یک شیء **{N:Texte}** بگذار که در آن `Time: {time}` نوشته‌ای.",
  "**{N:Toutes les}**: `1 s`.",
  "**{N:Si variable}**: انتخاب کن: **time**، **{N:est plus grande que}**، 0.",
  "**{N:Ajouter à variable}**: انتخاب کن: **time**، **{N:Combien en plus}** = `-1`.",
 ]),
 ('tip', "برای انجام کاری هنگام تمام شدن زمان، از کارت [انجام کاری وقتی امتیاز ۱۰ شد](#score-10) با **time** و ۰ استفاده کن. گرهٔ آخر را به خروجی **{N:oui}** وصل کن."),

 ('h2', "عدد تصادفی", 'hasard'),
 ('p', "هر لمس **btn1** مثل تاس عددی از ۱ تا ۶ می‌دهد."),
 ('img', 'bases/{langue}/hasard.png', "{N:Au clic sur un objet} ← {N:Tirer au hasard}"),
 ('ul', [
  "**اول**: متغیری به نام **number** بساز و یک شیء **{N:Texte}** بگذار که در آن `{number}` نوشته‌ای.",
  "**{N:Au clic sur un objet}**: انتخاب کن: **btn1**.",
  "**{N:Tirer au hasard}**: انتخاب کن: **number**، **{N:De}** = 1، **{N:À}** = 6.",
 ]),
 ('tip', "برای شانس یک از دو، عددی از ۱ تا ۲ بگیر."),

 ('h2', "گذاشتن موسیقی", 'musique'),
 ('p', "موسیقی با بازی شروع می‌شود و پیوسته تکرار می‌شود."),
 ('img', 'bases/{langue}/musique.png', "{N:Au démarrage} ← {N:Jouer une musique}"),
 ('ul', [
  "**اول**: یک موسیقی به **{N:Assets}** پروژه‌ات اضافه کن یا آن را با [ابزار موسیقی](guide:musique) بساز.",
  "**{N:Jouer une musique}**: انتخاب کن: **game**.",
 ]),
 ('tip', "با تغییر صحنه، موسیقی ادامه دارد. برای قطع آن: **{N:Arrêter la musique}**."),

 ('h2', "نگه داشتن امتیاز پس از بستن بازی", 'garder-partie'),
 ('p', "امتیاز با هر تغییر ذخیره می‌شود و وقتی بازی دوباره اجرا شود برمی‌گردد."),
 ('img', 'bases/{langue}/garder_partie.png', "{N:Variable changée} ← {N:Garder la partie} · {N:Au démarrage} ← {N:Reprendre la partie}"),
 ('ul', [
  "**{N:Variable changée}**: انتخاب کن: **score**.",
 ]),
 ('tip', "همهٔ متغیرهای بازی ذخیره می‌شوند، نه فقط امتیاز. برای شروع از صفر: **{N:Effacer la partie gardée}**."),

 ('h2', "توقف موقت بازی", 'pause'),
 ('p', "**btn1** همه‌چیز را نگه می‌دارد و **btn2** بازی را ادامه می‌دهد."),
 ('img', 'bases/{langue}/pause.png', "{N:Au clic sur un objet} ← {N:Pause du jeu} · {N:Au clic sur un objet} ← {N:Pause du jeu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: انتخاب کن: **btn1**.",
  "**{N:Pause du jeu}**: انتخاب کن: **{N:Mettre en pause}**.",
  "**{N:Au clic sur un objet}**: انتخاب کن: **btn2**.",
  "**{N:Pause du jeu}**: انتخاب کن: **{N:Reprendre}**.",
 ]),
 ('tip', "دکمه‌ها هنگام توقف هم کار می‌کنند: برای همین می‌شود ادامه داد."),

 ('h2', "حرف زدن شخصیت", 'dialogue'),
 ('p', "وقتی **player** به **friend** بخورد، جمله‌ای پایین صفحه نشان داده می‌شود."),
 ('img', 'bases/{langue}/dialogue.png', "{N:Quand se touchent} ← {N:Dire}"),
 ('ul', [
  "**{N:Quand se touchent}**: انتخاب کن: **player**، **friend**.",
  "**{N:Dire}**: **{N:Qui parle}** = **friend**، **{N:Le texte}** = **سلام!**",
 ]),
 ('tip', "برای بستن جمله، آن را لمس می‌کنیم. بازی پشت آن ادامه دارد: برای نگه داشتن بازی، از کارت [توقف موقت بازی](#pause) هم استفاده کن."),

 ('h2', "عوض کردن تصویر شیء", 'changer-image'),
 ('p', "لمس **btn1** تصویر دیگری به **player** می‌دهد."),
 ('img', 'bases/{langue}/changer_image.png', "{N:Au clic sur un objet} ← {N:Changer l'image}"),
 ('ul', [
  "**اول**: **player** یک تصویر است و تصویر دوم، **happy**، در **{N:Assets}** پروژه‌ات قرار دارد.",
  "**{N:Au clic sur un objet}**: انتخاب کن: **btn1**.",
  "**{N:Changer l'image}**: انتخاب کن: **player**، **{N:Nom de l'image}** = **happy**.",
 ]),
 ('tip', "نام تصویر را دقیقاً مثل **{N:Assets}** بنویس."),

 ('h2', "بزرگ کردن شیء", 'grandir'),
 ('p', "لمس **btn1** شیء **player** را در نیم ثانیه دو برابر بزرگ می‌کند."),
 ('img', 'bases/{langue}/grandir.png', "{N:Au clic sur un objet} ← {N:Grandir en douceur}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: انتخاب کن: **btn1**.",
  "**{N:Grandir en douceur}**: انتخاب کن: **player**، **{N:Taille}** = 2، **{N:Secondes}** = 0.5.",
 ]),
 ('tip', "برای برگشت به اندازهٔ عادی: ۱. برای کوچک کردن: `0.5`."),

 ('h2', "شیئی که دنبال انگشت می‌رود", 'suivre-doigt'),
 ('p', "تا وقتی انگشت روی صفحه است، **player** به سمت آن می‌رود."),
 ('img', 'bases/{langue}/suivre_doigt.png', "{N:Au démarrage} ← {N:Suivre le doigt}"),
 ('ul', [
  "**{N:Suivre le doigt}**: انتخاب کن: **player**، `10 m/s`.",
 ]),
 ('tip', "با برداشتن انگشت می‌ایستد. برای اینکه دیگر اصلاً دنبال نکند، `0 m/s` بگذار."),

 ('h2', "سکویی که می‌رود و برمی‌گردد", 'aller-retour'),
 ('p', "از شروع بازی، سکو ۳ متر جلو می‌رود، برمی‌گردد و دوباره شروع می‌کند."),
 ('img', 'bases/{langue}/aller_retour.png', "{N:Au démarrage} ← {N:Aller-retour}"),
 ('ul', [
  "**{N:Aller-retour}**: انتخاب کن: **platform**، `3 m`.",
 ]),
 ('tip', "برای دشمنی که گشت می‌زند هم خوب است. برای حمل بازیکن، بهتر است از [رفتار](guide:comportement) **{N:Plateforme mobile}** استفاده کنی: بدون هیچ گره‌ای."),

 ('h2', "نگه داشتن بهترین امتیاز", 'record'),
 ('p', "وقتی امتیاز از رکورد بیشتر شود، رکورد همان مقدار را می‌گیرد."),
 ('img', 'bases/{langue}/record.png', "{N:Variable changée} ← {N:Si variable} ← {N:Modifier variable} · {N:Valeur de variable}"),
 ('ul', [
  "**اول**: دو متغیر به نام **score** و **record** بساز که از ۰ شروع شوند.",
  "**{N:Variable changée}**: انتخاب کن: **score**.",
  "**{N:Si variable}**: انتخاب کن: **record**، **{N:est plus petite que}**.",
  "**{N:Modifier variable}**: انتخاب کن: **record**.",
  "**{N:Valeur de variable}**: انتخاب کن: **score**. لوزی سبز آن را مثل تصویر به هر دو خانه وصل کن.",
 ]),
 ('tip', "برای اینکه رکورد دفعهٔ بعد هم باشد، از کارت [نگه داشتن امتیاز پس از بستن بازی](#garder-partie) هم با دو تغییر استفاده کن: به‌جای **score**، **record** را انتخاب کن و **{N:Modifier variable}** (**score**، ۰) را پس از **{N:Reprendre la partie}** وصل کن تا امتیاز دوباره از ۰ شروع شود."),

 ('h2', "چرخاندن شیء", 'tourner'),
 ('p', "از شروع بازی، چرخ بی‌وقفه می‌چرخد."),
 ('img', 'bases/{langue}/tourner.png', "{N:Au démarrage} ← {N:Tourner}"),
 ('ul', [
  "**{N:Tourner}**: انتخاب کن: **wheel**، `90 °/s`.",
 ]),
 ('tip', "سرعت `90 °/s` یعنی یک دور در ۴ ثانیه. با `-90` برعکس می‌چرخد."),

 ('h2', "لرزاندن صفحه", 'trembler'),
 ('p', "وقتی **player** به دشمنی بخورد، صفحه می‌لرزد و صدای ضربه شنیده می‌شود."),
 ('img', 'bases/{langue}/trembler.png', "{N:Quand touche un tag} ← {N:Tremblement} ← {N:Jouer un son}"),
 ('ul', [
  "**اول**: در خانهٔ **{N:Tag}** هر دشمن بنویس **enemy**.",
  "**{N:Quand touche un tag}**: انتخاب کن: **player**، **{N:Tag}** = **enemy**.",
  "**{N:Tremblement}**: `0.4 s`.",
  "**{N:Jouer un son}**: انتخاب کن: **{N:Coup}**.",
 ]),
 ('tip', "لرزش را کوتاه نگه دار: کمتر از نیم ثانیه کافی است."),

 ('h2', "ستاره هنگام برداشتن", 'etoiles'),
 ('p', "سکه با پاشیدن چند ستارهٔ کوچک ناپدید می‌شود."),
 ('img', 'bases/{langue}/etoiles.png', "{N:Quand touche un tag} ← {N:Salve de particules} ← {N:Détruire}"),
 ('ul', [
  "**اول**: در خانهٔ **{N:Tag}** هر سکه بنویس **coin**.",
  "**{N:Quand touche un tag}**: انتخاب کن: **player**، **{N:Tag}** = **coin**.",
  "**{N:Salve de particules}**: انتخاب کن: **{N:L'objet concerné}**، **{N:Étoiles}**.",
  "**{N:Détruire}**: انتخاب کن: **{N:L'objet concerné}**. همان سکه‌ای است که تازه لمس شده.",
 ]),
 ('tip', "**{N:Détruire}** را آخر بگذار. برای امتیاز، پس از آن **{N:Ajouter à variable}** را وصل کن."),

 ('h2', "رفتن به جای مشخص", 'glisser'),
 ('p', "لمس **btn1** شیء **player** را در ۱ ثانیه به یک نقطه می‌لغزاند."),
 ('img', 'bases/{langue}/glisser.png', "{N:Au clic sur un objet} ← {N:Glisser vers un point}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: انتخاب کن: **btn1**.",
  "**{N:Glisser vers un point}**: انتخاب کن: **player**، `1 s`، **{N:X}** = 4، **{N:Y}** = 1.",
 ]),
 ('tip', "نقطهٔ `X = 0` و `Y = 0` وسط صحنه است. برای رسیدن در یک لحظه، از **{N:Placer à}** استفاده کن."),

 ('h2', "پرش با لمس صفحه", 'toucher-ecran'),
 ('p', "هر جای صفحه را لمس کنی، **player** می‌پرد."),
 ('img', 'bases/{langue}/toucher_ecran.png', "{N:Au toucher de l'écran} ← {N:Sauter}"),
 ('ul', [
  "**اول**: رفتار **player** باید **{N:Tombe (gravité)}** و رفتار زمین **{N:Solide (ne bouge pas)}** باشد.",
  "**{N:Sauter}**: انتخاب کن: **player**، `2 m`.",
 ]),
 ('tip', "روی گوشی راحت است: دکمه لازم نیست."),

 ('h2', "حرکت با جوی‌استیک", 'joystick'),
 ('p', "بازیکن جوی‌استیک را هل می‌دهد و **player** به همان سمت می‌رود."),
 ('img', 'bases/{langue}/joystick.png', "{N:Au démarrage} ← {N:Bouger au joystick}"),
 ('ul', [
  "**{N:Bouger au joystick}**: انتخاب کن: **player**، `4 m/s`.",
 ]),
 ('tip', "جوی‌استیک هنگام بازی خودش روی صفحه ظاهر می‌شود. برای سرعت بیشتر، مقدار `m/s` را بالا ببر."),

 ('h2', "ماندن داخل صفحه", 'rester-ecran'),
 ('p', "لبه‌های صفحه جلوی **player** را می‌گیرند."),
 ('img', 'bases/{langue}/rester_ecran.png', "{N:Au démarrage} ← {N:Garder dans l'écran}"),
 ('ul', [
  "**{N:Garder dans l'écran}**: انتخاب کن: **player**، **{N:Oui}**.",
 ]),
 ('tip', "برای اینکه از طرف دیگر برگردد، به‌جای آن از **{N:Traverser l'écran}** استفاده کن."),

 ('h2', "گذاشتن شیء در جای درست", 'poser'),
 ('p', "**apple** را با انگشت می‌کشیم. اگر روی **basket** رها شود، برده‌ای."),
 ('img', 'bases/{langue}/poser.png', "{N:Quand on lâche un objet} ← {N:Si se touchent} ← {N:Petit message}"),
 ('ul', [
  "**اول**: رفتار **apple** باید **{N:Glissé au doigt}** باشد، با **{N:Gravité (0 = flotte)}** = ۰ و **{N:Freinage}** = ۱۰: همان‌جا که رها شود می‌ماند.",
  "**{N:Quand on lâche un objet}**: انتخاب کن: **apple**.",
  "**{N:Si se touchent}**: انتخاب کن: **apple**، **basket**.",
  "**{N:Petit message}**: **{N:Le texte}** = **بردی!**",
 ]),
 ('tip', "با خروجی **{N:non}** می‌توانی شیء را به جایش برگردانی: **{N:Remettre au départ}** را وصل کن."),

 ('h2', "عوض کردن یک متن", 'changer-texte'),
 ('p', "لمس **btn1** نوشتهٔ روی صفحه را عوض می‌کند."),
 ('img', 'bases/{langue}/changer_texte.png', "{N:Au clic sur un objet} ← {N:Modifier le texte}"),
 ('ul', [
  "**اول**: یک شیء **{N:Texte}** اضافه کن و نامش را **text** بگذار.",
  "**{N:Au clic sur un objet}**: انتخاب کن: **btn1**.",
  "**{N:Modifier le texte}**: انتخاب کن: **text**، **{N:Le texte}** = **سلام!**",
 ]),
 ('tip', "برای نشان دادن یک متغیر، نامش را بین آکولاد بنویس، مثلاً `{score}`."),

 ('h2', "چشمک زدن هنگام ضربه", 'clignoter'),
 ('p', "وقتی **player** به دشمنی بخورد، ۱ ثانیه چشمک می‌زند."),
 ('img', 'bases/{langue}/clignoter.png', "{N:Quand touche un tag} ← {N:Clignoter}"),
 ('ul', [
  "**اول**: در خانهٔ **{N:Tag}** هر دشمن بنویس **enemy**.",
  "**{N:Quand touche un tag}**: انتخاب کن: **player**، **{N:Tag}** = **enemy**.",
  "**{N:Clignoter}**: انتخاب کن: **player**، `1 s`.",
 ]),
 ('tip', "برای از دست دادن یک جان هم، از کارت [از دست دادن جان](#perdre-vie) استفاده کن و پس از آن **{N:Clignoter}** را وصل کن."),

 ('h2', "دشمنی که ۳ ضربه تحمل می‌کند", 'plusieurs-coups'),
 ('p', "هر لمس دشمن یک جان از او کم می‌کند. با سومی ناپدید می‌شود."),
 ('img', 'bases/{langue}/plusieurs_coups.png', "{N:Au démarrage} ← {N:Donner de la vie} · {N:Au clic sur un objet} ← {N:Enlever de la vie} · {N:Quand n'a plus de vie} ← {N:Détruire}"),
 ('ul', [
  "**{N:Donner de la vie}**: انتخاب کن: **enemy**، **{N:Points de vie}** = 3.",
  "**{N:Au clic sur un objet}**: انتخاب کن: **enemy**.",
  "**{N:Enlever de la vie}**: انتخاب کن: **enemy**، **{N:Combien}** = 1.",
  "**{N:Quand n'a plus de vie}**: انتخاب کن: **enemy**.",
  "**{N:Détruire}**: انتخاب کن: **enemy**.",
 ]),
 ('tip', "با گلوله: مثل کارت [نابود کردن دشمن با گلوله](#toucher-ennemi) با **{N:Quand touche un tag}** شروع کن و در **{N:Enlever de la vie}** گزینهٔ **{N:L'objet concerné}** را انتخاب کن."),

 ('h2', "نوار جان", 'barre-vie'),
 ('p', "نوار کوچکی بالای **player** جان‌های باقی‌مانده را نشان می‌دهد."),
 ('img', 'bases/{langue}/barre_vie.png', "{N:Au démarrage} ← {N:Barre au-dessus} · {N:Variable changée} · {N:Valeur de variable}"),
 ('ul', [
  "**اول**: متغیری به نام **lives** بساز، عددی صحیح که از ۳ شروع شود.",
  "**{N:Barre au-dessus}**: انتخاب کن: **player**، **{N:Maximum}** = 3.",
  "**{N:Variable changée}**: انتخاب کن: **lives**.",
  "**{N:Valeur de variable}**: انتخاب کن: **lives**. لوزی سبز آن را به خانهٔ **{N:Valeur}** وصل کن.",
 ]),
 ('tip', "هر دو رویداد به یک گره می‌روند: نوار از اول هست و با هر جان ازدست‌رفته تغییر می‌کند. برای از دست دادن جان: [از دست دادن جان](#perdre-vie)."),

 ('h2', "زیاد تند شلیک نکردن", 'tir-delai'),
 ('p', "حتی اگر **btn1** را خیلی تند لمس کنی، هر نیم ثانیه حداکثر یک گلوله شلیک می‌شود."),
 ('img', 'bases/{langue}/tir_delai.png', "{N:Au clic sur un objet} ← {N:Pas plus souvent que} ← {N:Tirer}"),
 ('ul', [
  "**اول**: گلوله را مثل کارت [شلیک گلوله](#tirer) آماده کن.",
  "**{N:Au clic sur un objet}**: انتخاب کن: **btn1**.",
  "**{N:Pas plus souvent que}**: `0.5 s`.",
  "**{N:Tirer}**: انتخاب کن: **player**، **bullet**، `8 m/s`.",
 ]),
 ('tip', "**{N:Tirer}** را به خروجی **{N:oui}** وصل کن. برای پرش یا ضربهٔ شمشیر هم خوب است."),

 ('h2', "شروع دوباره با تمام شدن زمان", 'temps-fini'),
 ('p', "پس از ۳۰ ثانیه صحنه از نو شروع می‌شود."),
 ('img', 'bases/{langue}/temps_fini.png', "{N:Au démarrage} ← {N:Compte à rebours} · {N:Fin du compte à rebours} ← {N:Recommencer la scène}"),
 ('ul', [
  "**{N:Compte à rebours}**: **{N:Nom}** = **timer**، **{N:Secondes}** = 30.",
  "**{N:Fin du compte à rebours}**: **{N:Nom}** = **timer**.",
 ]),
 ('tip', "در هر دو گره یک نام بنویس. برای نشان دادن ثانیه‌ها روی صفحه، بهتر است از کارت [شمارش معکوس](#temps) استفاده کنی."),

 ('h2', "عوض کردن نرم صحنه", 'fondu'),
 ('p', "لمس **btn1**: صفحه سیاه می‌شود و بعد صحنهٔ تازه ظاهر می‌شود."),
 ('img', 'bases/{langue}/fondu.png', "{N:Au clic sur un objet} ← {N:Aller à la scène en fondu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: انتخاب کن: **btn1**.",
  "**{N:Aller à la scène en fondu}**: انتخاب کن: **Level 2**، `0.5 s`.",
 ]),
 ('tip', "برای گذر آهسته‌تر، `1 s` بگذار."),

 ('h2', "قطع و وصل صدا", 'couper-son'),
 ('p', "**btn1** همهٔ صداها را قطع می‌کند و **btn2** دوباره وصل می‌کند."),
 ('img', 'bases/{langue}/couper_son.png', "{N:Au clic sur un objet} ← {N:Volume général} · {N:Au clic sur un objet} ← {N:Volume général}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: انتخاب کن: **btn1**.",
  "**{N:Volume général}**: انتخاب کن: **{N:Tout}**، `0 %`.",
  "**{N:Au clic sur un objet}**: انتخاب کن: **btn2**.",
  "**{N:Volume général}**: انتخاب کن: **{N:Tout}**، `100 %`.",
 ]),
 ('tip', "برای قطع فقط موسیقی، به‌جای **{N:Tout}** گزینهٔ **{N:Musique}** را انتخاب کن."),

 ('h2', "دکمهٔ خروج", 'quitter'),
 ('p', "لمس **btn1** بازی را می‌بندد."),
 ('img', 'bases/{langue}/quitter.png', "{N:Au clic sur un objet} ← {N:Quitter le jeu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: انتخاب کن: **btn1**.",
 ]),
 ('tip', "در YopNext بازی می‌ایستد و به پروژه‌ات برمی‌گردی."),
]
