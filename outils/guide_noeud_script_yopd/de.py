"""Guide « Créer un nœud avec un script » (YopNext), allemand (mêmes blocs que fr.py). Traduit par Claude, pas relu."""
TITRE = "Einen Knoten mit einem Skript erstellen"
MENU = "Einen Knoten mit einem Skript erstellen"
SOUS_TITRE = "Anleitung · Schritt für Schritt, mit Bildschirmfotos"
DESCRIPTION = "Mach in YopNext aus einem kleinen Lua-Skript einen Knoten: schreiben, prüfen, im Menü „+“ wiederfinden und mit anderen Knoten verbinden."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext ab Testversion 199. Die Bildschirmfotos sind auf Französisch."
PIED = "YopNext · einen Knoten mit einem Skript erstellen"
BLOCS = [
 ('h2', "Was wir vorhaben", 'but'),
 ('p', "Wir schreiben ein kleines Skript, das den Helden heilt, und benutzen es dann wie jeden anderen Knoten: den Knoten **Soigner** (heilen), mit einem Feld und zwei Ausgängen. Ist er einmal geschrieben, kann ihn jeder platzieren, ohne das Skript je zu sehen."),
 ('tip', "Bevor es losgeht: Erstelle eine Spielvariable namens `sante` (Gesundheit) mit dem Startwert 50 (Seite {N:Nœuds}, Button {N:Variables}, dann {N:+ Variable}). Das Skript benutzt sie."),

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
  "`-- node: Soigner`: der Name des Knotens im Menü „+“.",
  "`-- input: quantite = 10`: ein **Feld** auf der Karte, mit dem Startwert 10. Im Skript ist es die Variable `quantite` (Menge).",
  "`-- outputs: soigne, deja_plein`: zwei benannte **Ausgänge** (geheilt, schon voll). Das Skript wählt mit `return \"soigne\"` oder `return \"deja_plein\"`, welcher ausgelöst wird.",
 ]),

 ('h2', "3. Prüfen", 'verifier'),
 ('p', "Tippe in der Liste auf das Skript. Die Zeile ganz unten sagt, was YopNext verstanden hat: „Knoten „Soigner“ · 1 Feld(er) · 2 Ausgang/Ausgänge · Menü „+“ der Knoten“. Gibt es einen Fehler, sagt sie, welchen und in welcher Zeile."),
 ('img', 'noeud_script_3.jpg', "Das Skript wird als Knoten erkannt: 1 Feld, 2 Ausgänge"),
 ('tip', "Der Name des Knotens kommt aus der Zeile `-- node:`, nicht vom Namen der Datei. Du kannst der Datei trotzdem mit {N:Renommer} einen klaren Namen geben."),

 ('h2', "4. Den Knoten wiederfinden", 'trouver'),
 ('ol', [
  "Öffne die Seite **{N:Nœuds}** und tippe auf den Button **+**.",
  "Schreibe bei {N:Chercher :} „soi“. Dein Knoten steht auch in der Gruppe {N:Jeu et scènes}.",
 ]),
 ('img', 'noeud_script_4.jpg', "Suche nach „soi“: zwei Knoten „Soigner“ (YopNext auf Französisch)"),
 ('att', "Auf dem Bild gibt es **zwei** Knoten „Soigner“! Der **grüne** in der Liste ist dein Skript. Der **blaue** ist ein Knoten, den YopNext schon mitbringt (Felder „Punkte“ und „Maximum“); auf Deutsch heißt er „Heilen“. Nimm den grünen. Damit du nichts verwechselst, gib deinen Knoten einen Namen, den es in YopNext noch nicht gibt."),
 ('p', "Auf der platzierten Karte wählt das erste Menü das Objekt (im Skript heißt es `self`), dann kommt das Feld **quantite**. Rechts sind drei Ausgänge: **soigne**, **deja_plein** und **{N:ensuite}**."),

 ('img', 'noeud_script_5.jpg', "Deine Karte „Soigner“: das Feld quantite und die Ausgänge soigne, deja_plein, {N:ensuite}"),

 ('h2', "5. Mit anderen Knoten verbinden", 'relier'),
 ('ol', [
  "Platziere den Knoten **{N:Au démarrage}** und verbinde ihn mit **Soigner**.",
  "Verbinde den Ausgang **soigne** mit einem Knoten **{N:Afficher}**, der schreibt: „Geheilt! Gesundheit: {sante}“.",
  "Verbinde den Ausgang **deja_plein** mit einem weiteren Knoten **{N:Afficher}**, der schreibt: „Schon topfit“.",
  "Tippe auf **{N:▶  Jouer}**: Die Gesundheit steigt von 50 auf 60, und die Meldung zeigt es an.",
 ]),
 ('tip', "Ändere das Feld **quantite** auf der Karte (zum Beispiel 60): Die Gesundheit steigt höchstens auf 100, und beim nächsten Mal wird der Ausgang **deja_plein** ausgelöst."),

 ('h2', "6. Felder mit Menü", 'cases'),
 ('tip', "Ab Testversion 219."),
 ('p', "In ein Feld muss man nicht unbedingt eine Zahl schreiben. Was du nach dem `=` schreibst, bestimmt, was die Karte zeigt:"),
 ('ul', [
  "`-- input: cible = object`: ein **Menü der Objekte** der Szene. Das Skript bekommt das Objekt selbst: `cible.x`, `cible:hide()`… (oder `nil`, wenn nichts gewählt ist).",
  "`-- input: actif = yes` (oder `no`): ein Menü **Ja / Nein**. Das Skript bekommt `true` oder `false`.",
  "`-- input: mode = lent | vite`: eine **Auswahlliste**. Das Skript bekommt den gewählten Text.",
  "`-- input: compteur = variable`: das **Menü der Variablen**. Das Skript bekommt den Namen der Variable: `get(compteur)`, `set(compteur, 5)`.",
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
  "Benutzt das Skript eine Variable, die es nicht gibt (hier `sante`), nennt ein Hinweis die Zeile mit dem Problem, und das Spiel läuft weiter.",
 ]),

 ('h2', "Wie geht es weiter?", 'plus'),
 ('p', "Ein Skript kann auch ohne Knoten-Kopf **einen Wert liefern**: Platziere den grünen Knoten **{N:Valeur d'un script}** und wähle das Skript; sein Wert ist das, was das Skript mit `return` zurückgibt."),
 ('code', 'vert'),
 ('p', "Alle Befehle, die ein Skript versteht, stehen in der Anleitung [Skripte in YopNext](guide:scripts)."),
]
