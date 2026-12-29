"""Guide « Choisir la langue de YopNext », allemand (mêmes blocs que fr.py). Traduit par Claude, pas relu."""
TITRE = "Die Sprache von YopNext wählen"
MENU = "Die Sprache wählen"
SOUS_TITRE = "Anleitung · 13 Sprachen, mit Bildschirmfotos"
DESCRIPTION = "YopNext spricht 13 Sprachen: Französisch, Englisch, Spanisch, Deutsch, Italienisch, Portugiesisch, Russisch, Indonesisch, Türkisch, Arabisch, Persisch, Chinesisch und Japanisch. So wählst du deine Sprache beim ersten Start und änderst sie später."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext ab Testversion 228 (13 Sprachen; 9 seit Testversion 216)."
PIED = "YopNext · die Sprache wählen"
BLOCS = [
 ('h2', "Die 13 Sprachen von YopNext", 'langues'),
 ('p', "Alles in YopNext (Buttons, Menüs, Knoten, Meldungen) gibt es in **13 Sprachen**:"),
 ('ul', [
  "**Français** (Französisch)",
  "**English** (Englisch)",
  "**Español** (Spanisch)",
  "**Deutsch**",
  "**Italiano** (Italienisch)",
  "**Português** (Portugiesisch)",
  "**Русский** (Russisch)",
  "**Bahasa Indonesia** (Indonesisch)",
  "**Türkçe** (Türkisch)",
  "**العربية** (Arabisch)",
  "**فارسی** (Persisch)",
  "**中文** (Chinesisch)",
  "**日本語** (Japanisch)",
 ]),
 ('tip', "Arabisch und Persisch schreibt man von rechts nach links: Die Texte stehen rechtsbündig, die Buttons bleiben am selben Platz wie in den anderen Sprachen."),

 ('h2', "1. Beim ersten Start", 'premier'),
 ('p', "Beim allerersten Mal öffnet YopNext das Fenster **Language / Langue**. Jede Sprache steht dort **in ihrer eigenen Sprache**: Du findest deine, auch ohne Französisch zu können."),
 ('ol', [
  "Tippe auf deine Sprache.",
  "Das war's: Das Fenster schließt sich und YopNext erscheint in dieser Sprache.",
 ]),
 ('img', 'langue_2.jpg', "Das Fenster Language / Langue: Die blau markierte Sprache ist gerade eingestellt"),

 ('h2', "2. Die Sprache später ändern", 'changer'),
 ('p', "Du kannst die Sprache jederzeit ändern, und zwar auf der Startseite von YopNext (dort, wo **{N:Mes projets}** steht):"),
 ('ol', [
  "Tippe oben rechts auf das **Zahnrad ⚙**: Das Fenster **{N:Réglages}** öffnet sich.",
  "Tippe in der Zeile **{N:Langue}** auf den Button mit dem Namen der aktuellen Sprache (zum Beispiel „Deutsch ›“).",
  "Tippe auf die neue Sprache: YopNext wechselt sofort, ohne Neustart.",
 ]),
 ('img', 'reglages/{langue}.png', "Das Fenster {N:Réglages}: Die Zeile {N:Langue} steht ganz oben"),
 ('p', "Wenn ein Projekt offen ist, geht es auch über das Menü **{N:Outils}**: Tippe auf die Zeile, die mit „Sprache des Editors“ beginnt."),
 ('tip', "Hast du eine Sprache gewählt, die du nicht lesen kannst? Suche oben rechts auf der Startseite das Zahnrad ⚙ und tippe dann auf den **ersten Button** des kleinen Fensters: Die Liste der Sprachen ist wieder da."),

 ('h2', "Was die Sprache ändert (und was nicht)", 'effet'),
 ('ul', [
  "**Sie ändert** alle Texte von YopNext, auch die Namen der Knoten.",
  "**Sie ändert nicht** deine Projekte: Die Namen deiner Objekte und Szenen und die Texte deines Spiels bleiben so, wie du sie geschrieben hast.",
  "Ein Projekt, das in einer Sprache erstellt wurde, lässt sich problemlos in einer anderen öffnen: Nichts geht verloren.",
 ]),
 ('att', "Die Übersetzungen sind neu und wurden noch nicht von Muttersprachlern geprüft. Ein seltsamer Satz oder ein abgeschnittenes Wort? Sag es uns auf dem Discord von Yop2D (Button **Discord** in {N:Réglages}): Wir verbessern es."),

 ('h2', "Im selben Fenster", 'reglages'),
 ('ul', [
  "**{N:Taille}**: **{N:Petite}**, **{N:Normale}**, **{N:Grande}** oder **{N:Très grande}**, um einzustellen, wie groß die Texte und Knöpfe von YopNext sind. **{N:Petite}** lässt deinem Spiel am meisten Platz und ist für den PC gedacht.",
  "**{N:Statistiques anonymes}**: Entferne das Häkchen, wenn du keine senden möchtest.",
  "**{N:Guides}**: öffnet die Hilfeseiten von YopNext (es gibt sie in den 13 Sprachen).",
 ]),

 ('h2', "Wie geht es weiter?", 'plus'),
 ('p', "Möchtest du eine Geschichte erzählen? Lies [Der Novel-Modus](guide:novel): Auch eine Geschichte kann in mehreren Sprachen geschrieben sein."),
]
