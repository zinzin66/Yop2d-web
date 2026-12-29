"""Guide « Choisir la langue de YopNext », in English (same blocks as fr.py)."""
TITRE = "Choosing the language of YopNext"
MENU = "Choosing the language"
SOUS_TITRE = "Guide · 13 languages, with screenshots"
DESCRIPTION = "YopNext speaks 13 languages: French, English, Spanish, German, Italian, Portuguese, Russian, Indonesian, Turkish, Arabic, Persian, Chinese and Japanese. Here is how to pick your language on first launch and how to change it later."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from test build 228 (13 languages; 9 since test build 216)."
PIED = "YopNext · choosing the language"
BLOCS = [
 ('h2', "The 13 languages of YopNext", 'langues'),
 ('p', "All of YopNext (buttons, menus, nodes, messages) exists in **13 languages**:"),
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
  "**العربية** (Arabic)",
  "**فارسی** (Persian)",
  "**中文** (Chinese)",
  "**日本語** (Japanese)",
 ]),
 ('tip', "Arabic and Persian are written from right to left: the texts are aligned on the right, the buttons stay in the same place as in the other languages."),

 ('h2', "1. On first launch", 'premier'),
 ('p', "The very first time, YopNext opens the **Language / Langue** window. Each language is written **in its own language**: you can spot yours without reading French."),
 ('ol', [
  "Tap your language.",
  "That's all: the window closes and YopNext is shown in that language.",
 ]),
 ('img', 'langue_2.jpg', "The Language / Langue window: the language in blue is the one in use"),

 ('h2', "2. Changing the language later", 'changer'),
 ('p', "You can change the language whenever you like, from the home page of YopNext (the one that shows **{N:Mes projets}**):"),
 ('ol', [
  "Tap the **gear ⚙**, at the top right: the **{N:Réglages}** window opens.",
  "On the **{N:Langue}** line, tap the button that shows the name of the current language (for example “English ›”).",
  "Tap the new language: YopNext changes at once, without restarting.",
 ]),
 ('img', 'reglages/{langue}.png', "The {N:Réglages} window: the {N:Langue} line is at the very top"),
 ('p', "When a project is open, you can also get there from the **{N:Outils}** menu: tap the line that starts with “Editor language”."),
 ('tip', "Did you pick a language you cannot read? Look for the gear ⚙ at the top right of the home page, then tap the **first button** of the small window: the list of languages comes back."),

 ('h2', "What the language changes (and does not change)", 'effet'),
 ('ul', [
  "**It changes**: every text of YopNext, including the names of the nodes.",
  "**It does not change** your projects: the names of your objects and scenes, and the texts of your game, stay as you wrote them.",
  "A project made in one language opens fine in another: nothing is lost.",
 ]),
 ('att', "The translations are recent and have not yet been checked by native speakers. A strange sentence or a word cut off? Tell us on the Yop2D Discord (the **Discord** button in {N:Réglages}): it will be fixed."),

 ('h2', "In the same window", 'reglages'),
 ('ul', [
  "**{N:Taille}**: **{N:Petite}**, **{N:Normale}**, **{N:Grande}** or **{N:Très grande}**, to set how big the texts and buttons of YopNext are. **{N:Petite}** leaves the most room for your game: it is made for PC.",
  "**{N:Statistiques anonymes}**: untick it if you do not want to send them.",
  "**{N:Guides}**: opens the help pages of YopNext (they exist in the 13 languages).",
 ]),

 ('h2', "Going further", 'plus'),
 ('p', "Want to tell a story? Read [Novel mode](guide:novel): a story can be written in several languages too."),
]
