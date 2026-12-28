"""Guide « Créer un nœud avec un script » (YopD), allemand (mêmes blocs que fr.py). Traduit par Claude, pas relu."""
TITRE = "Einen Knoten mit einem Skript erstellen"
MENU = "Einen Knoten mit einem Skript erstellen"
SOUS_TITRE = "Anleitung · Schritt für Schritt, mit Bildschirmfotos"
DESCRIPTION = "Mach in YopD aus einem kleinen Lua-Skript einen Knoten: schreiben, prüfen, im Menü „+“ wiederfinden und mit anderen Knoten verbinden."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopD ab Testversion 199. Die Bildschirmfotos sind auf Französisch. Dort heißt der Knoten „Soigner“ (Heal hero)."
PIED = "YopD · einen Knoten mit einem Skript erstellen"
BLOCS = [
 ('h2', "Was wir vorhaben", 'but'),
 ('p', "Wir schreiben ein kleines Skript, das den Helden heilt, und benutzen es dann wie jeden anderen Knoten: den Knoten **Heal hero** (heilen), mit einem Feld und zwei Ausgängen. Ist er einmal geschrieben, kann ihn jeder platzieren, ohne das Skript je zu sehen."),
 ('tip', "Bevor es losgeht: Erstelle eine Spielvariable namens `health` (Gesundheit) mit dem Startwert 50 (Seite {N:Nœuds}, Button {N:Variables}, dann {N:+ Variable}). Das Skript benutzt sie."),

 ('h2', "1. Den Ordner der Skripte öffnen", 'ouvrir'),
 ('ol', [
  "Tippe auf {N:Outils}, dann auf {N:Scripts...}.",
 ]),
 ('img', 'menus/{langue}/outils.png', "Das Menü {N:Outils}, offen bei {N:Scripts...}"),
 ('p', "Das Fenster {N:Assets} öffnet sich beim Ordner {N:Scripts}. Er bleibt leer, solange kein Skript geschrieben ist."),
 ('img', 'noeud_script_2.jpg', "Der Ordner {N:Scripts} mit der Reihe von Buttons oben"),

 ('h2', "2. Das Skript schreiben", 'ecrire'),
 ('ol', [
  "Tippe auf **{N:Créer}**, gib den Namen des Skripts ein und bestätige: Es erscheint in der Liste. (Vor Testversion 219 heißt es einfach „Script“.)",
  "Tippe auf **{N:Modifier}**: Das Schreibfenster öffnet sich, mit der Tastatur.",
  "Lösche alles und schreibe (oder füge ein) das Skript hier unten.",
  "Tippe auf **{N:Enregistrer}**.",
 ]),
 ('tip', "Im Schreibfenster machen die Tasten ↶ und ↷ die letzte Eingabe rückgängig oder stellen sie wieder her, und ↻ dreht den Bildschirm, damit du im Hochformat schreiben kannst (ab Testversion 219)."),
 ('code', 'soigner'),
 ('p', "Die ersten drei Zeilen sind der **Kopf**. Er macht aus dem Skript einen Knoten:"),
 ('ul', [
  "`-- node: Heal hero`: der Name des Knotens im Menü „+“.",
  "`-- input: amount = 10`: ein **Feld** auf der Karte, mit dem Startwert 10. Im Skript ist es die Variable `amount` (Menge).",
  "`-- outputs: healed, already_full`: zwei benannte **Ausgänge** (geheilt, schon voll). Das Skript wählt mit `return \"healed\"` oder `return \"already_full\"`, welcher ausgelöst wird.",
 ]),
 ('tip', "Die Namen bestimmst du selbst, in jeder Sprache: Nur die Befehle (`return`, `wait`, `show`…) bleiben, wie sie sind. Schreibe denselben Namen überall gleich; am einfachsten ohne Leerzeichen und ohne Umlaute."),

 ('h2', "3. Prüfen", 'verifier'),
 ('p', "Tippe in der Liste auf das Skript. Die Zeile ganz unten sagt, was YopD verstanden hat: „Knoten „Heal hero“ · 1 Feld(er) · 2 Ausgang/Ausgänge · Menü „+“ der Knoten“. Gibt es einen Fehler, sagt sie, welchen und in welcher Zeile."),
 ('img', 'noeud_script_3.jpg', "Das Skript wird als Knoten erkannt: 1 Feld, 2 Ausgänge"),
 ('tip', "Der Name des Knotens kommt aus der Zeile `-- node:`, nicht vom Namen der Datei. Du kannst der Datei trotzdem mit {N:Renommer} einen klaren Namen geben."),

 ('h2', "4. Den Knoten wiederfinden", 'trouver'),
 ('ol', [
  "Öffne die Seite **{N:Nœuds}** und tippe auf den Button **+**.",
  "Schreibe bei {N:Chercher :} „heal“. Dein Knoten steht auch in der Gruppe {N:Jeu et scènes}.",
 ]),
 ('img', 'noeud_script_4.jpg', "Die Suche im französischen YopD („soi“): Dein Knoten ist der grüne"),
 ('att', "In der Liste ist der **grüne** Knoten dein Skript. Auf dem französischen Bild heißt der **blaue** genauso: Das ist ein Knoten, den YopD schon mitbringt. Damit du nichts verwechselst, gib deinen Knoten einen Namen, den es in YopD noch nicht gibt."),
 ('p', "Auf der platzierten Karte wählt das erste Menü das Objekt (im Skript heißt es `self`), dann kommt das Feld **amount**. Rechts sind drei Ausgänge: **healed**, **already_full** und **{N:ensuite}**."),

 ('img', 'noeud_script/{langue}/carte.png', "Deine Karte „Heal hero“: das Feld amount und die Ausgänge healed, already_full, {N:ensuite}"),

 ('h2', "5. Mit anderen Knoten verbinden", 'relier'),
 ('ol', [
  "Platziere den Knoten **{N:Au démarrage}** und verbinde ihn mit **Heal hero**.",
  "Verbinde den Ausgang **healed** mit einem Knoten **{N:Afficher}**, der schreibt: „Geheilt! Gesundheit: {health}“.",
  "Verbinde den Ausgang **already_full** mit einem weiteren Knoten **{N:Afficher}**, der schreibt: „Schon topfit“.",
  "Tippe auf **{N:▶  Jouer}**: Die Gesundheit steigt von 50 auf 60, und die Meldung zeigt es an.",
 ]),
 ('tip', "Ändere das Feld **amount** auf der Karte (zum Beispiel 60): Die Gesundheit steigt höchstens auf 100, und beim nächsten Mal wird der Ausgang **already_full** ausgelöst."),

 ('h2', "6. Felder mit Menü", 'cases'),
 ('tip', "Ab Testversion 219."),
 ('p', "In ein Feld muss man nicht unbedingt eine Zahl schreiben. Was du nach dem `=` schreibst, bestimmt, was die Karte zeigt:"),
 ('ul', [
  "`-- input: target = object`: ein **Menü der Objekte** der Szene. Das Skript bekommt das Objekt selbst: `target.x`, `target.visible = false`… (oder `nil`, wenn nichts gewählt ist).",
  "`-- input: active = yes` (oder `no`): ein Menü **Ja / Nein**. Das Skript bekommt `true` oder `false`.",
  "`-- input: mode = slow | fast`: eine **Auswahlliste**. Das Skript bekommt den gewählten Text.",
  "`-- input: counter = variable`: das **Menü der Variablen**. Das Skript bekommt den Namen der Variable: `get(counter)`, `set(counter, 5)`.",
 ]),
 ('code', 'viser'),
 ('tip', "Ein grüner Knoten, der am Feld angeschlossen ist, hat immer Vorrang vor dem Menü."),

 ('h2', "Regeln zum Merken", 'regles'),
 ('ul', [
  "**Höchstens 4 Felder** (vier Zeilen `-- input:`; 2 vor Testversion 220). Ein Feld nimmt eine Zahl oder eine Formel an; die ersten beiden nehmen auch einen grünen Knoten an.",
  "**Höchstens 2 Ausgänge**, dazu „{N:ensuite}“.",
  "Ohne die Zeile `-- outputs:` hat der Knoten nur einen Ausgang, wie eine gewöhnliche Aktion.",
  "Gibt das Skript nichts zurück (kein `return`), wird nur „{N:ensuite}“ ausgelöst.",
  "Änderst du später den Kopf, passen sich schon platzierte Karten von selbst an (ab Testversion 219; davor: Karte löschen und neu platzieren).",
  "Benutzt das Skript eine Variable, die es nicht gibt (hier `health`), nennt ein Hinweis die Zeile mit dem Problem, und das Spiel läuft weiter.",
 ]),

 ('h2', "Wie geht es weiter?", 'plus'),
 ('p', "Ein Skript kann auch ohne Knoten-Kopf **einen Wert liefern**: Platziere den grünen Knoten **{N:Valeur d'un script}** und wähle das Skript; sein Wert ist das, was das Skript mit `return` zurückgibt."),
 ('code', 'vert'),
 ('p', "Alle Befehle, die ein Skript versteht, stehen in der Anleitung [Skripte in YopD](guide:scripts)."),
]
