"""Guide « Créer une musique » (YopNext), en allemand (mêmes blocs que fr.py)."""
TITRE = "Musik für dein Spiel machen"
MENU = "Musik"
SOUS_TITRE = "Anleitung · mit Bildschirmfotos"
DESCRIPTION = "In YopNext machst du mit dem Werkzeug Musik die Musik für dein Spiel, ganz ohne Notenkenntnisse: Du setzt fertige Blöcke ein, wählst aus 34 Instrumenten oder lässt YopNext eine Musik erfinden."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext ab Testversion 243. Die Bildschirmfotos sind auf Französisch."
PIED = "YopNext · das Werkzeug Musik"
BLOCS = [
 ('h2', "Was wir vorhaben", 'but'),
 ('p', "Mit dem Werkzeug **Musik** machst du die Musik für dein Spiel, **ganz ohne Notenkenntnisse**. Eine Musik besteht aus fertigen **Blöcken** (eine Melodie, Akkorde, eine Basslinie, ein Rhythmus), die du nebeneinander setzt, wie Bausteine. Jede Zeile wird von einem **Instrument** gespielt."),
 ('tip', "Du hast es eilig? Tippe auf **{N:Inventer...}**, wähle eine Stimmung und dann **{N:Créer le son}**: Deine Musik ist mit drei Tippern fertig."),

 ('h2', "1. Das Werkzeug öffnen", 'ouvrir'),
 ('p', "Tippe in einem geöffneten Projekt auf **{N:Outils}** und dann auf **{N:Musique...}**."),
 ('img', 'menus/{langue}/outils.png', "Das Menü {N:Outils}: {N:Musique...} steht in der Gruppe {N:Effets et sons}"),
 ('p', "Du kommst auch über die **{N:Assets}** dorthin: Ordner **{N:Musiques}**, Knopf **{N:Créer}**. Um eine Musik zu ändern, die du schon gemacht hast, wähle sie in diesem Ordner aus und tippe auf **{N:Modifier}**."),

 ('h2', "2. Der Bildschirm des Werkzeugs", 'ecran'),
 ('img', 'musique_2.jpg', "Eine Musik: links die Instrumente, rechts ihre Blöcke, Takt für Takt"),
 ('ul', [
  "**Links** stehen die **{N:Instruments}**: eine Zeile pro Instrument. **{N:Muet}** schaltet es stumm, **{N:Seul}** schaltet alle anderen stumm, der **grüne Regler** stellt seine Lautstärke ein.",
  "**Rechts** ist das Raster: Die nummerierten Spalten sind die **Takte** (die Zeit, die vergeht). Ein farbiges Rechteck ist ein **Block**.",
  "**Oben**: der **Name** der Musik, **{N:▶ Écouter}**, die **{N:Vitesse}**, die Anzahl der Takte (Knöpfe **–** und **+**) und **{N:Boucle}** (die Musik fängt ohne Pause wieder von vorne an).",
  "**↶** und **↷** machen einen Schritt rückgängig oder stellen ihn wieder her, so oft du willst (ab Testversion 259).",
 ]),
 ('tip', "Mit **zwei Fingern** auf dem Raster verschiebst und vergrößerst du die Ansicht. Wenn du mit einem Finger über die Spalte der Instrumente streichst, rollt sie weiter."),

 ('h2', "3. YopNext erfinden lassen", 'inventer'),
 ('ol', [
  "Tippe auf **{N:Inventer...}**.",
  "Wähle eine Stimmung: **{N:Joyeux}**, **{N:Calme}**, **{N:Mystère}**, **{N:Donjon}**, **{N:Pirate}**…",
  "Die Musik spielt sofort. Tippe noch einmal auf **dieselbe Stimmung**, um eine andere Idee zu bekommen.",
  "Wenn sie dir gefällt, tippe auf **{N:Garder celle-ci}**.",
 ]),
 ('img', 'musique_3.jpg', "{N:Inventer une musique}: eine Stimmung, und YopNext sucht die Blöcke und die Instrumente aus"),
 ('p', "Nichts geht verloren: **↶** holt deine vorherige Musik zurück."),

 ('h2', "4. Einen Block setzen", 'bloc'),
 ('ol', [
  "Tippe auf ein **leeres Feld** im Raster, in der Zeile eines Instruments.",
  "Wähle die Gruppe: **{N:Mélodies}**, **{N:Accords}** oder **{N:Lignes de basse}** (bei einem Schlagzeug: **{N:Rythmes}**).",
  "Der kleine Knopf **▶** spielt einen Block vor. Tippe auf seinen Namen, um ihn zu setzen.",
 ]),
 ('img', 'musique_4.jpg', "{N:Poser un bloc}: ▶ zum Anhören, der Name zum Setzen; die Stimmungen filtern die Liste"),
 ('p', "Tippe auf einen Block, der schon gesetzt ist, um ihn einzustellen: **{N:Modifier les notes}**, **{N:Répéter à la suite}** oder ihn entfernen. Um ihn zu **verschieben**, ziehe ihn mit dem Finger."),
 ('img', 'musique_9.jpg', "Ein gewählter Block (weißer Rahmen): seine Einstellungen erscheinen unten"),
 ('tip', "Eine schöne Musik hat oft vier Zeilen: eine Melodie, Akkorde, eine Basslinie und einen Rhythmus, alle in der **gleichen Stimmung**."),

 ('h2', "5. Das Instrument wechseln", 'instrument'),
 ('ol', [
  "Tippe links auf den **Namen eines Instruments**.",
  "Tippe auf **▶**, um es zu hören, und dann auf seinen Namen, um es zu nehmen.",
 ]),
 ('img', 'musique_5.jpg', "{N:Changer d'instrument}: 34 Instrumente, nach Gruppen sortiert"),
 ('p', "Sieben Instrumente sind **immer da** ({N:Synthé}, {N:Nappe}, {N:Basse synthé}, {N:Boîte à rythmes}…). Die **27 echten Instrumente** (Klavier, Gitarren, Geige, Flöten, Schlagzeug…) stecken in einem kleinen Modul: Tippe ein einziges Mal auf **{N:Télécharger}**, mit Internet."),
 ('p', "Für eine weitere Zeile: **{N:+ Instrument}**, ganz unten in der Spalte. Um eine Zeile zu entfernen: Tippe auf ihren Namen und dann auf **{N:Enlever cette piste}**."),

 ('h2', "6. Eigene Noten zeichnen", 'notes'),
 ('p', "Tippe im Fenster {N:Poser un bloc} auf **{N:Dessiner mes notes}** (oder bei einem gesetzten Block auf **{N:Modifier les notes}**)."),
 ('img', 'musique_6.jpg', "Die Noten eines Blocks: Je höher ein Balken liegt, desto höher klingt die Note; je länger er ist, desto länger dauert sie"),
 ('ul', [
  "**Tippe** auf ein Feld, um eine Note zu setzen. **Ziehe nach rechts**, um sie länger zu machen. **Tippe noch einmal darauf**, um sie zu entfernen.",
  "**{N:Faciles}** behält nur die Noten, die immer gut zusammen klingen: ideal für den Anfang. **{N:Blanches}** zeigt die weißen Tasten des Klaviers, **{N:Toutes (musique)|Toutes}** zeigt alles.",
  "**{N:Une idée ?}** schreibt eine kleine Melodie für dich.",
  "**{N:Défiler}**: Dein Finger verschiebt das Raster, statt zu zeichnen. Tippe noch einmal darauf, um wieder zu zeichnen.",
  "**{N:Vider}** löscht alle Noten des Blocks.",
 ]),
 ('att', "Ein Block, der mehrmals in der Musik vorkommt, ändert sich **überall**, wenn du seine Noten bearbeitest. YopNext bietet dir dann **{N:Seulement celui-ci}** an."),

 ('h2', "7. Den Ton erstellen und im Spiel hören", 'son'),
 ('ol', [
  "Tippe auf **{N:Créer le son}**: Ein Fenster öffnet sich, mit Name, Dauer und Größe der Musik.",
  "Ändere den **Namen**, wenn du willst, und tippe dann auf **{N:Valider}**. YopNext schreibt dann die Datei: ein paar Sekunden.",
  "Tippe auf **{N:Musique de cette scène}**: Die geöffnete Szene spielt dann diese Musik.",
 ]),
 ('img', 'musique_10.jpg', "Das Fenster {N:Créer le son}: der Name, dann {N:Valider} oder {N:Annuler}"),
 ('img', 'musique_7.jpg', "Die Musik ist fertig: Sie liegt in den {N:Assets}, im Ordner {N:Musiques}"),
 ('p', "Mit Knoten heißt das **{N:Jouer une musique}**: zum Beispiel **{N:Au démarrage}** → **{N:Jouer une musique}**."),
 ('tip', "Das exportierte Spiel nimmt nur den Ton mit: Es braucht weder die Instrumente noch das Werkzeug."),

 ('h2', "8. Eine neue Musik oder eine wieder öffnen", 'nouvelle'),
 ('img', 'musique_8.jpg', "Eine ganz neue Musik, nach {N:Nouvelle (musique)|Nouvelle}"),
 ('ul', [
  "**{N:Nouvelle (musique)|Nouvelle}** fängt mit einer leeren Musik neu an. Die vorherige kommt mit ↶ zurück.",
  "**{N:Ouvrir...}** zeigt die Musikstücke deines Projekts und zehn **fertige** Musikstücke zum Anhören und Verändern.",
 ]),
 ('p', "Musik, die mit Yop2D oder Yop2D Next gemacht wurde (Dateien `.musique.json`), lässt sich auch mit **{N:Ouvrir...}** öffnen."),
]
