"""Guide « Prefab » (YopNext), en allemand. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Ein Prefab in YopNext erstellen"
MENU = "Prefab"
SOUS_TITRE = "Anleitung · mit Screenshots"
DESCRIPTION = "In YopNext ist ein Prefab eine Szene, die zu einem einzigen Objekt wird: eine Figur mit ihrem Namen, ein Gegner, ein Knopf... Einmal bauen, dann überall einsetzen, mitsamt den Knoten."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext, ab Testversion 254. Die Screenshots sind auf Französisch."
PIED = "YopNext · die Prefabs"
BLOCS = [
 ('h2', "Wozu das gut ist", 'but'),
 ('p', "Ein **Prefab** ist eine kleine Szene, die du **wie ein einziges Objekt** in eine andere setzt. Du baust deinen Gegner, deinen Knopf oder deine Figur **nur einmal** und setzt sie dann so oft ein, wie du willst. Bilder, Texte, Knoten und Variablen kommen mit."),
 ('p', "Das Beispiel in dieser Anleitung: eine Figur mit ihrem Namen über dem Kopf. Bewegt sich die Figur, folgt der Name."),

 ('h2', "1. Die Szene des Prefabs vorbereiten", 'preparer'),
 ('ol', [
  "Tippe oben auf den Namen der Szene: Das Fenster **{N:Scènes}** öffnet sich. Tippe auf **{N:+ Scène 2D}**.",
  "Tippe auf **{N:Renommer...}** und gib einen klaren Namen ein, zum Beispiel „player“: So wird das Prefab heißen.",
  "Setze in dieser Szene zuerst die **Figur** ein, dann den **Text** über ihren Kopf. Füge Knoten hinzu, wenn du welche brauchst.",
  "Öffne das Fenster **{N:Scènes}** noch einmal, wähle deine Szene und tippe auf **{N:→ Prefab}**. Fertig.",
 ]),
 ('img', 'prefab_1.jpg', "Die Szene „player“ und das Fenster {N:Scènes}: Der Knopf {N:→ Prefab} ist rechts"),
 ('att', "Setze die Figur **zuerst** ein. Das erste Objekt der Szene führt: Im Spiel folgen ihm alle anderen."),

 ('h2', "2. Das Prefab in dein Spiel setzen", 'poser'),
 ('ol', [
  "Öffne die Szene deines Spiels und tippe auf **{N:+ Ajouter...}**.",
  "Wähle in der Gruppe **{N:Prefabs}** den Eintrag **{N:Prefab (une scène posée ici)}** und tippe auf **{N:Ajouter}**.",
  "Unten öffnet sich eine Leiste mit all deinen Prefabs. Tippe auf deines: Es erscheint in der Mitte der Ansicht, vor allem, was schon da ist.",
 ]),
 ('img', 'prefab_2.jpg', "Die Gruppe {N:Prefabs} im Fenster zum Hinzufügen"),
 ('img', 'prefab_3.jpg', "Die Leiste mit den Prefabs, unten. In der Liste belegt „player“ nur eine Zeile"),

 ('h2', "3. Ein einziger Block", 'bloc'),
 ('p', "Das eingesetzte Prefab verhält sich wie **ein einziges Objekt**. Ein orangefarbener Rahmen umgibt es. Ziehst, drehst oder vergrößerst du es, macht alles darin mit."),
 ('img', 'prefab_4.jpg', "Der Block „player“ aufgeklappt: Sein Bild und sein Text stehen darunter"),
 ('ul', [
  "**Das kleine „+“** am Ende der Zeile zeigt die enthaltenen Objekte, „−“ klappt sie wieder zu. Tippe eines an, um es **einzeln** einzustellen oder zu verschieben.",
  "**{N:Dupliquer}** setzt das Prefab ein zweites Mal direkt daneben, mit seinen Knoten.",
  "**{N:Supprimer}** entfernt den ganzen Block.",
  "**{N:Défaire}** löst den Block auf: Seine Objekte werden wieder normale Objekte.",
 ]),

 ('h2', "4. Während des Spiels", 'jeu'),
 ('p', "Der Knopf **{N:En jeu : ensemble}** ist schon eingestellt: Läuft die Figur los, geht ihr Name mit, **ganz ohne Knoten**."),
 ('img', 'prefab_5.jpg', "Das laufende Spiel: Der Name bleibt über der Figur"),
 ('p', "Soll sich jedes Objekt für sich bewegen? Tippe auf diesen Knopf: Er wird zu **{N:En jeu : libres}**."),
 ('att', "Die Objekte folgen den **Bewegungen** des ersten. Dreht es sich im Spiel oder ändert es seine Größe, machen die anderen das nicht mit."),

 ('h2', "5. Ein Prefab ändern", 'modifier'),
 ('p', "Öffne seine Szene, ändere, was du willst, und das war's: Beim nächsten Einsetzen ist das Prefab auf dem neuesten Stand."),
 ('att', "**Schon eingesetzte** Exemplare ändern sich nicht. Lösche sie und setze das Prefab neu ein, um die neue Version zu bekommen."),

 ('h2', "Ein paar Ideen", 'idees'),
 ('ul', [
  "**Eine Figur und ihre Leben**: Schreibe `{life}` in den Text, um die Variable „life“ anzuzeigen. Die Zahl bleibt über dem Kopf.",
  "**Ein Gegner**: sein Bild und die Knoten, die ihn laufen lassen. Setze ihn zehnmal in dein Level.",
  "**Ein Menüknopf**: Hintergrund, Text und der Knoten, der die Szene wechselt, fertig für alle deine Bildschirme.",
 ]),

 ('h2', "Wenn es nicht klappt", 'souci'),
 ('ul', [
  "**Die Objekte bewegen sich einzeln**: Dieses Prefab wurde vor der Testversion 254 eingesetzt. Lösche seine Objekte und setze es neu ein.",
  "**Das Prefab ist in der Leiste grau**: Ein 2D-Prefab gehört in eine 2D-Szene, ein 3D-Prefab in eine 3D-Szene.",
 ]),

 ('h2', "Wie es weitergeht", 'plus'),
 ('p', "Erwecke deine Figur mit [dem Werkzeug Animation](guide:animation) zum Leben oder verschönere ihren Namen mit [dem Textfenster](guide:texte)."),
]
