"""Guide des scripts (YopD), allemand (mêmes blocs que fr.py). Traduit par Claude, pas relu."""
TITRE = "Skripte in YopD"
SOUS_TITRE = "Anleitung · mehr als Knoten"
DESCRIPTION = "Kleine Skripte in YopD schreiben: ein Skript erstellen, es mit einem Knoten starten, Variablen, Objekte, Joystick, Kamera, und wie aus einem Skript ein Knoten wird."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopD ab Testversion 202. Skripte sind freiwillig: Du kannst ganz YopD benutzen, ohne eine einzige Zeile zu schreiben."
TABLE = ("Was du schreibst", "Was es macht")
PIED = "YopD · Anleitung zu den Skripten"
BLOCS = [
 ('h2', "Was ist ein Skript?", 'quoi'),
 ('p', "Ein Skript ist ein kurzer Text, der YopD Zeile für Zeile Befehle gibt. Es macht dieselbe Arbeit wie Knoten, aber mit ein paar Zeilen statt vielen Karten. Die Befehle schreibt man in allen Sprachen **auf Englisch**, genau so, wie sie sind."),
 ('p', "Skripte und Knoten arbeiten **zusammen**: Ein Knoten startet ein Skript, das Skript liest und ändert dieselben Variablen wie die Knoten, und ein Skript kann sogar selbst zu einem Knoten werden, den jeder platzieren kann, ohne den Text zu sehen."),
 ('tip', "Du musst nicht alles lernen: In YopD zeigt {N:Outils} → {N:Aide} → {N:Scripts (aide)...} die Liste aller Befehle, jeweils mit einer kurzen Erklärung."),

 ('h2', "1. Dein erstes Skript erstellen", 'creer'),
 ('ol', [
  "Tippe auf {N:Outils} → {N:Scripts...}: Das Fenster {N:Assets} öffnet sich beim Ordner **{N:Scripts}**.",
  "Tippe auf **{N:Créer}**: Ein Beispielskript erscheint in der Liste.",
  "Tippe auf **{N:Modifier}**: Das Schreibfenster öffnet sich, mit der Tastatur. Über der Tastatur findest du eine Reihe mit nützlichen Zeichen ( ) \" = + − …",
  "Lösche das Beispiel, schreibe die Zeile hier unten und tippe dann auf **{N:Enregistrer}**.",
 ]),
 ('code', 'premier'),
 ('p', "Wenn du in der Liste auf ein Skript tippst, liest YopD es noch einmal: Es sagt dir, dass das Skript richtig geschrieben ist, oder zeigt den Fehler und die Nummer der Zeile."),
 ('h2', "Im Hochformat schreiben, auf dem Handy", 'debout'),
 ('p', "Das Schreibfenster hat oben 3 Tasten: **↶** macht die letzte Eingabe rückgängig, **↷** stellt sie wieder her, und **↻** dreht den Bildschirm, damit du **im Hochformat** schreiben kannst (ab Testversion 219). Im Hochformat ist der Bildschirm höher: Du siehst mehr Zeilen und die Tastatur stört weniger, das ist auf dem Handy viel bequemer. Wenn du das Fenster schließt, dreht sich der Bildschirm von selbst zurück ins Querformat."),
 ('video', 'uVZj8gs9XNE', "Das Video: mit der Taste ↻ ein Skript im Hochformat schreiben"),
 ('img', 'scripts_ecrire_couche.jpg', "Das Schreibfenster im Querformat, mit ↶ ↷ ↻ oben (Bildschirmfoto auf Französisch)"),
 ('img', 'scripts_ecrire_debout.jpg', "Dasselbe Skript nach ↻: Der Bildschirm ist im Hochformat"),
 ('tip', "Mit **{N:Fermer}** verlierst du deine Arbeit nie aus Versehen: Wurde der Text geändert, fragt YopD vor dem Schließen „{N:Fermer sans enregistrer ?}“."),

 ('h2', "2. Es mit einem Knoten starten", 'lancer'),
 ('ol', [
  "Öffne die Seite **{N:Nœuds}**.",
  "Platziere den Knoten **{N:Au démarrage}**, dann den Knoten **{N:Lancer un script}** (Gruppe {N:Jeu et scènes}), und verbinde sie.",
  "Auf der Karte wählt das **erste Menü** ein Objekt und das **zweite** das Skript.",
  "Starte das Spiel: Der Hinweis „Hello!“ (Hallo!) erscheint.",
 ]),
 ('tip', "Das Objekt aus dem ersten Menü heißt im Skript **`self`**. Es ist „das Objekt, mit dem das Skript arbeitet“."),

 ('h2', "3. Variablen", 'variables'),
 ('p', "Eine Variable des Spiels oder der Szene schreibt man **mit ihrem Namen**, wie in den Knoten. Ändert das Skript sie, sehen Texte wie „Punkte: {score}“ und die Knoten das sofort. Das Wort `local` erstellt eine Variable, die es nur im Skript gibt."),
 ('code', 'variables'),
 ('p', "Enthält der Name ein Leerzeichen oder einen Umlaut, benutze `get(\"my name\")` und `set(\"my name\", 5)`."),

 ('h2', "4. Objekte", 'objets'),
 ('p', "`self` ist das Objekt des Knotens. `object(\"Door\")` findet ein Objekt über seinen Namen (hier „Door“, Tür), und `objects(\"enemy\")` liefert alle Objekte mit diesem Tag (hier „enemy“, Gegner). Nach einem Punkt liest oder änderst du, was du willst: Position, Winkel, Größe, sichtbar, Text…"),
 ('code', 'objets'),
 ('p', "Positionen und Größen sind in **Metern**, wie in den Knoten (100 Pixel eines Bilds = 1 Meter)."),

 ('h2', "5. Ein kurzes Skript oder eins, das weiterläuft", 'dure'),
 ('p', "Ein gewöhnliches Skript erledigt seine Arbeit **auf einmal**, dann ist es fertig. Soll etwas **in jedem Bild** passieren (drehen, vorwärtsgehen, überwachen), schreibe eine Funktion namens `update`. YopD ruft sie immer wieder auf; `dt` ist die Zeit seit dem vorigen Bild."),
 ('code', 'update'),
 ('p', "Ein Skript, das weiterläuft, stoppt mit dem Knoten **{N:Arrêter un script}**, mit dem Befehl `stop()` im Skript, wenn sein Objekt zerstört wird oder wenn die Szene wechselt."),

 ('h2', "6. Warten", 'attendre'),
 ('p', "`wait(1)` lässt das Skript 1 Sekunde schlafen. Das Spiel selbst läuft weiter. Danach macht das Skript in der nächsten Zeile weiter: praktisch für einen Countdown oder eine kleine Inszenierung."),
 ('code', 'wait'),
 ('att', "`wait` funktioniert weder in `update` noch in einem grünen Knoten: YopD sagt es dir in einem Hinweis."),

 ('h2', "7. Joystick, Finger und Tasten", 'manette'),
 ('p', "Ein Skript liest den Joystick mit `joystick_x` und `joystick_y` (von −1 bis 1), den Finger mit `touch_x`, `touch_y` und `touching`, das geneigte Gerät mit `tilt_x` und `tilt_y`. `button(\"jump\")` sagt, ob eine Spieltaste gedrückt ist: `\"left\"`, `\"right\"`, `\"jump\"` oder `\"action\"`."),
 ('code', 'manette'),
 ('tip', "Der Joystick und die Tasten erscheinen von selbst auf dem Bildschirm, sobald ein Skript sie benutzt."),

 ('p', "Ab Testversion 219 weiß ein Skript auch, **welches Objekt unter dem Finger ist**: `self.touched` sagt, ob der Finger auf dem Objekt ist, `touched_object` liefert das berührte Objekt (oder `nil`, wenn es keins gibt) und `object_at(x, y)` das Objekt an einer Stelle. Dieselben Wörter funktionieren in Formeln, und es gibt die Knoten **{N:Si le doigt est sur l'objet}** und **{N:Objet sous le doigt}**. Ab Testversion 220 kann ein Skript, das auf einem Objekt läuft, auch eine Funktion `on_tap()` haben: Sie läuft einmal, in dem Moment, in dem der Finger dieses Objekt berührt."),
 ('code', 'doigt'),

 ('h2', "8. Kamera, Springen, Schieben", 'camera'),
 ('p', "Mit `camera(self)` folgt die Kamera dem Objekt, `camera(0, 0)` setzt sie an eine Stelle, `camera()` lässt sie fest stehen. `zoom` und `shake` stellen den Zoom ein und lassen den Bildschirm wackeln. `self:jump(2)` lässt das Objekt springen und `self:push(90, 5)` schiebt es (Winkel, Kraft): Sie machen genau dasselbe wie die gleichnamigen Knoten."),
 ('code', 'camera'),

 ('h2', "9. Aus einem Skript wird ein Knoten", 'noeud'),
 ('p', "Beginnt ein Skript mit einem **Kopf**, erscheint es von selbst im Menü „+“ der Knoten, in Türkis. Ein Anfänger kann es dann wie jeden anderen Knoten platzieren, ohne den Text je zu sehen."),
 ('code', 'noeud'),
 ('ul', [
  "`-- node: Heal hero`: der Name des Knotens (hier „heilen“).",
  "`-- input: amount = 10`: ein **Feld** auf der Karte, mit seinem Startwert. Im Skript ist es eine Variable mit diesem Namen. Höchstens vier Felder (zwei vor Testversion 220).",
  "`-- outputs: healed, already_full`: zwei benannte **Ausgänge**. Das Skript wählt mit `return \"healed\"`. Höchstens zwei Ausgänge, dazu „{N:ensuite}“.",
 ]),
 ('tip', "Die Namen bestimmst du selbst, in jeder Sprache: Nur die Befehle (`return`, `wait`, `show`…) bleiben, wie sie sind. Schreibe denselben Namen überall gleich; am einfachsten ohne Leerzeichen und ohne Umlaute."),
 ('p', "Ein Skript kann auch einem grünen Knoten **einen Wert liefern**. Platziere den grünen Knoten **{N:Valeur d'un script}** und wähle das Skript: Sein Wert ist das, was das Skript mit `return` zurückgibt."),
 ('code', 'vert'),
 ('att', "Der grüne Knoten **liest das Skript jedes Mal von vorn**, wenn sein Wert gebraucht wird, in einem Zug: `update` wird dabei nicht aufgerufen, und die `local`-Variablen beginnen wieder bei null. Er sieht auch nicht die Variablen eines Skripts, das mit {N:Lancer un script} gestartet wurde: Jeder Start hat seine eigenen. Um den Knoten einen in `update` berechneten Wert zu geben, lege ihn in einer Spiel- oder Szenenvariable ab (im Fenster {N:Variables} angelegt): Die Knoten lesen sie direkt."),
 ('code', 'partager'),

 ('h2', "10. Wenn es nicht klappt", 'erreurs'),
 ('ul', [
  "Ein Tippfehler macht das Spiel nie kaputt: Ein Hinweis sagt, **welches Skript**, **welche Zeile** und warum, dann läuft das Spiel weiter.",
  "Ein Skript, das endlos läuft, stoppt YopD von selbst.",
  "`print(n)` schreibt während des Spiels einen Wert ins Protokoll des Fensters {N:Variables}: praktisch, um zu verstehen, was passiert.",
  "Ein Skript kommt nicht an die Dateien oder das Handy heran: Es steuert nur das Spiel.",
 ]),

 ('h2', "11. Ein vollständiges Beispiel", 'exemple'),
 ('p', "Öffne auf der Startseite von YopD im Tab **{N:Exemples}** das Beispiel **Blumenregen (Skripte)**: ein ganzes kleines Spiel aus 3 Knoten und 2 Skripten, Zeile für Zeile erklärt. Öffne den Ordner {N:Scripts} der {N:Assets}, um sie zu lesen, und ändere dann eine Zahl, um zu sehen, was passiert."),

 ('h2', "Alle Befehle", 'ordres'),
 ('ordres',),
]
ORDRES = {
 'bases': "Die Grundlagen", 'jeu': "Das Spiel", 'objets': "Die Objekte", 'camera': "Die Kamera",
 'o_note': "Eine Notiz für dich: YopD liest sie nicht", 'o_local': "Eine Variable nur für das Skript", 'o_var': "Eine Variable des Spiels oder der Szene",
 'o_get': "Dasselbe, über den Namen (Leerzeichen, Umlaute)", 'o_if': "Wenn… sonst", 'o_for': "10-mal wiederholen", 'o_tap': "Wenn das Objekt angetippt wird (Testversion 220)", 'o_update': "In jedem Bild",
 'o_wait': "1,5 Sekunden warten, dann weiter", 'o_stop': "Dieses Skript stoppen", 'o_random': "Eine Zufallszahl von 1 bis 6",
 'o_time': "Die Spielzeit in Sekunden", 'o_calc': "Eine YopD-Formel", 'o_joy': "Der Joystick, von −1 bis 1", 'o_touch': "Wo der Finger ist; berührt er den Bildschirm?", 'o_touched_object': "Das Objekt unter dem Finger; das Objekt an dieser Stelle (Testversion 219)",
 'o_tilt': "Das geneigte Gerät", 'o_button': "Ist diese Spieltaste gedrückt?",
 'o_message': "Ein Hinweis für 2 Sekunden", 'o_show': "Ein großer Text; ihn löschen", 'o_print': "Ins Protokoll schreiben",
 'o_sound': "Einen Ton abspielen (sein Name oder 1 bis 4)", 'o_music': "Eine Musik abspielen; sie stoppen", 'o_scene': "Zu einer Szene gehen",
 'o_call': "Löst das Ereignis „{N:Quand on appelle}“ aus", 'o_run': "Startet einen von „Meine Knoten“",
 'o_self': "Das im Knoten gewählte Objekt", 'o_other': "Das andere Objekt, nach einer Berührung", 'o_object': "Ein Objekt über seinen Namen",
 'o_objects': "Alle Objekte mit einem Tag; alle Objekte", 'o_create': "Eine Kopie des Objekts", 'o_pos': "Seine Position",
 'o_taille': "Seine Breite, seine Höhe", 'o_size': "Sein Maßstab (1 = normal), sein Winkel", 'o_opacity': "Seine Deckkraft (0 bis 100); sichtbar oder nicht",
 'o_text': "Sein Text, sein Tag, sein Name", 'o_life': "Sein Leben; eine Variable des Objekts", 'o_speed': "Seine Geschwindigkeit",
 'o_touches': "Berühren sich diese beiden Objekte?", 'o_touched': "Ist der Finger darauf? (Testversion 219)", 'o_push': "Schieben (Winkel, Kraft); springen", 'o_destroy': "Es zerstören; gibt es das Objekt noch?",
 'o_camera': "Die Kamera folgt dem Objekt; steht an einer Stelle; bleibt fest", 'o_camxy': "Wo die Kamera ist", 'o_zoom': "Zoom; wackeln (Sekunden)",
}
