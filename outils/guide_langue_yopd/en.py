"""Guide « Choisir la langue de YopD », in English (same blocks as fr.py)."""
TITRE = "Choosing the language of YopD"
MENU = "Choosing the language"
SOUS_TITRE = "Guide · 9 languages, with a video and screenshots"
DESCRIPTION = "YopD speaks 9 languages: French, English, Spanish, German, Italian, Portuguese, Russian, Indonesian and Turkish. Here is how to pick your language on first launch and how to change it later."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopD, from test build 216 (9 languages). The screenshots come from test build 217, in French."
PIED = "YopD · choosing the language"
BLOCS = [
 ('video', 'SoxYGfU5Tuw', "The video: changing the language of YopD, with the examples translated too"),
 ('h2', "The 9 languages of YopD", 'langues'),
 ('p', "All of YopD (buttons, menus, nodes, messages) exists in **9 languages**:"),
 ('ul', [
  "**Français** (French)",
  "**English**",
  "**Español** (Spanish)",
  "**Deutsch** (German)",
  "**Italiano** (Italian)",
  "**Português** (Portuguese)",
  "**Русский** (Russian)",
  "**Bahasa Indonesia** (Indonesian)",
  "**Türkçe** (Turkish)",
 ]),
 ('tip', "More languages will come. Those written from right to left, such as Arabic and Persian, are planned for later."),

 ('h2', "1. On first launch", 'premier'),
 ('p', "The very first time, YopD opens the **Language / Langue** window. Each language is written **in its own language**: you can spot yours without reading French."),
 ('ol', [
  "Tap your language.",
  "That's all: the window closes and YopD is shown in that language.",
 ]),
 ('img', 'langue_2.jpg', "The Language / Langue window: the language in blue is the one in use"),

 ('h2', "2. Changing the language later", 'changer'),
 ('p', "You can change the language whenever you like, from the home page of YopD (the one that shows **{N:Mes projets}**):"),
 ('ol', [
  "Tap the **gear ⚙**, at the top right: the **{N:Réglages}** window opens.",
  "On the **{N:Langue}** line, tap the button that shows the name of the current language (for example “English ›”).",
  "Tap the new language: YopD changes at once, without restarting.",
 ]),
 ('img', 'langue_1.jpg', "The {N:Réglages} window: the {N:Langue} line is at the very top"),
 ('p', "When a project is open, you can also get there from the **{N:Outils}** menu: tap the line that starts with “Editor language”."),
 ('tip', "Did you pick a language you cannot read? Look for the gear ⚙ at the top right of the home page, then tap the **first button** of the small window: the list of languages comes back."),

 ('h2', "What the language changes (and does not change)", 'effet'),
 ('ul', [
  "**It changes**: every text of YopD, including the names of the nodes.",
  "**It does not change** your projects: the names of your objects and scenes, and the texts of your game, stay as you wrote them.",
  "A project made in one language opens fine in another: nothing is lost.",
 ]),
 ('att', "The translations are recent and have not yet been checked by native speakers. A strange sentence or a word cut off? Tell us on the Yop2D Discord (the **Discord** button in {N:Réglages}): it will be fixed."),

 ('h2', "In the same window", 'reglages'),
 ('ul', [
  "**{N:Taille}**: {N:Normale}, {N:Grande} or {N:Très grande}, to make the buttons and texts of YopD bigger.",
  "**{N:Statistiques anonymes}**: untick it if you do not want to send them.",
  "**{N:Guides}**: opens the help pages of YopD (they are in French, English, Portuguese and Russian; other languages get English).",
 ]),

 ('h2', "Going further", 'plus'),
 ('p', "Want to tell a story? Read [Novel mode](guide:novel): a story can be written in several languages too."),
]
