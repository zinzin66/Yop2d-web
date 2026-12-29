"""Fiche « L'essentiel à savoir » (YopNext), en allemand. Mise en forme : voir outils/generer_yopd.py. Traduit par Claude, PAS RELU."""
TITRE = "Das Wichtigste zu YopNext: Dateien, Einheiten, Positionen"
MENU = "Das Wichtigste"
SOUS_TITRE = "Ein Merkblatt zum Griffbereithalten"
DESCRIPTION = "Die Dateien, die YopNext lesen kann (Bilder, Töne, Musik, 3D, Videos, Schriften), die Einheiten (Meter, Sekunden, Grad), die Mitte der Szene und der Objekte, die Grenzen."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext, ab Testversion 264."
PIED = "YopNext · Das Wichtigste"
BLOCS = [
 ('h2', "In 10 Zeilen", 'resume'),
 ('ul', [
  "**Entfernungen sind in Metern**, nicht in Pixeln. 100 Pixel eines Bildes = 1 Meter.",
  "**Der Punkt 0 ; 0 ist in der Mitte des Spielbildschirms**, nicht in einer Ecke.",
  "**X geht nach rechts, Y geht nach oben.** In 3D geht Z in die Tiefe.",
  "**Die Position eines 2D-Objekts ist seine Mitte.** In 3D ist es meistens die Unterseite des Objekts, die auf dem Boden steht.",
  "**Zeit ist in Sekunden**, Geschwindigkeit in Metern pro Sekunde, Winkel in Grad.",
  "**Bilder**: PNG, JPG oder WebP.",
  "**Töne und Musik**: OGG, WAV oder MP3.",
  "**3D-Modelle**: GLB, GLTF, FBX, OBJ, VRM oder STL, oder eine `.zip` mit Modellen.",
  "**Videos**: MP4 oder WebM. **Schriften**: TTF oder OTF.",
  "**Eine Rechnung beginnt mit** `=`: `=score + 1`.",
 ]),

 ('h2', "Dateien, die YopNext lesen kann", 'fichiers'),
 ('p', "Du fügst sie mit **{N:Outils}** → **{N:Assets...}** hinzu: Wähle links den richtigen Ordner und tippe dann auf **{N:Importer...}**. Du kannst mehrere auf einmal nehmen."),
 ('table', ["Wofür", "Erlaubte Dateien", "Gut zu wissen"], [
  ["Bilder", "`.png` `.jpg` `.webp` `.bmp`", "Ordner **{N:Images}**. Nimm für eine Figur ein PNG: Es behält den durchsichtigen Hintergrund."],
  ["2D-Animationen", "Dieselben wie bei Bildern", "Ordner **{N:Animations}**. Mehrere nummerierte Bilder oder ein Spritesheet, das das Animations-Werkzeug zerschneidet."],
  ["Töne", "`.ogg` `.wav` `.mp3`", "Ordner **{N:Sons}**. Für kurze Geräusche: Sprung, Münze, Explosion."],
  ["Musik", "`.ogg` `.wav` `.mp3`", "Ordner **{N:Musiques}**. Musik wiederholt sich von selbst."],
  ["3D-Modelle", "`.glb` `.gltf` `.fbx` `.obj` `.vrm` `.stl` `.zip`", "Ordner **{N:Modèles 3D}**. Ein Modell aus mehreren Dateien: Wähle sie **alle zusammen** aus, oder seine `.zip`. YopNext macht daraus von selbst ein GLB."],
  ["Videos", "`.mp4` `.webm`", "Ordner **{N:Vidéos}**. Sie laufen auf Android und in einem Webspiel, noch nicht auf dem PC."],
  ["Schriften", "`.ttf` `.otf`", "Ordner **{N:Polices}**. Um die Buchstaben eines Textes zu ändern."],
  ["Skripte", "`.lua`", "Ordner **{N:Scripts}**. Kein Muss: Knoten reichen aus."],
  ["Prefabs", "`.prefab`", "Ordner **{N:Prefabs}**. Fertige Objekte, mit YopNext gemacht."],
  ["3D-Gelände", "`.map3d`", "Ordner **{N:Maps 3D}**. Landschaften, mit YopNext gemacht."],
  ["Ein ganzes Projekt", "`.zip`", "Ein geteiltes YopNext-Projekt. Es wird auf dem Startbildschirm geöffnet."],
 ]),
 ('tip', "Eine Datei darf höchstens **50 MB** groß sein. Ein Bild mit mehr als 2048 Pixeln wird automatisch auf 2048 verkleinert."),

 ('h2', "Meine Datei steht nicht in der Liste", 'refuses'),
 ('table', ["Du hast", "Mach stattdessen das"], [
  ["Ein animiertes `.gif`", "Nur das erste Bild wird gelesen. Mach daraus mehrere nummerierte PNG-Dateien."],
  ["`.svg`, `.psd`", "Speichere deine Zeichnung in deinem Zeichenprogramm als PNG."],
  ["`.blend`, `.dae`, `.3ds`, `.usdz`", "Öffne das Modell in Blender (kostenlos, am Computer) und exportiere es als GLB."],
  ["`.m4a`, `.flac`, `.mid`", "Wandle die Datei in OGG oder MP3 um."],
  ["`.mov`, `.avi`", "Wandle das Video in MP4 um."],
  ["Ein `.zip` voller Bilder", "Entpacke es zuerst und importiere dann die Bilder."],
 ]),

 ('h2', "Die Einheiten", 'unites'),
 ('table', ["Was", "Einheit", "Beispiel"], [
  ["Position, Entfernung, Größe", "Meter", "2.5 = zweieinhalb Meter oder 250 Pixel eines Bildes"],
  ["Zeit", "Sekunden", "0.5 = eine halbe Sekunde"],
  ["Geschwindigkeit", "Meter pro Sekunde", "4 = die Startgeschwindigkeit einer Figur"],
  ["Sprunghöhe", "Meter", "2.5 = die Höhe am Anfang"],
  ["Winkel", "Grad", "90 = eine Vierteldrehung, 360 = eine ganze Drehung"],
  ["Drehgeschwindigkeit", "Grad pro Sekunde", "180 = eine Drehung in 2 Sekunden"],
  ["Deckkraft, Lautstärke", "von 0 bis 100 %", "0 = unsichtbar oder stumm, 100 = normal"],
  ["Vergrößerung", "wievielmal", "1 = normal, 2 = doppelt so groß, 0.5 = halb so groß"],
  ["Kamera-Zoom", "wievielmal", "1 = normal, 2 = doppelt so nah"],
  ["Schwerkraft", "m/s²", "9.81 = wie auf der Erde, 0 = alles schwebt"],
  ["Farbe", "Code `#RRGGBB`", "`#FF0000` = Rot, `#FFFFFF` = Weiß"],
  ["Joystick, geneigtes Gerät", "von -1 bis 1", "-1 = ganz links oder unten, 0 = in Ruhe, 1 = ganz rechts oder oben"],
 ]),

 ('h2', "Die Mitte der Szene in 2D", 'centre'),
 ('img', 'essentiel_scene.png', "Der gelbe Rahmen zeigt, was der Spieler sieht. Hier: 1600 × 900, also 16 mal 9 Meter"),
 ('ul', [
  "**X = 0 und Y = 0** ist die Mitte des gelben Rahmens.",
  "**Nach rechts wird X größer**; nach links wird es negativ.",
  "**Nach oben wird Y größer**; nach unten wird es negativ.",
  "Diese Zahlen stehen im Inspektor, in der Zeile **{N:Position}**.",
 ]),
 ('table', ["{N:Taille de l'écran (toutes les scènes)}", "In Metern", "X geht von", "Y geht von"], [
  ["1280 × 720", "12.8 × 7.2", "-6.4 bis 6.4", "-3.6 bis 3.6"],
  ["1600 × 900 (am Anfang)", "16 × 9", "-8 bis 8", "-4.5 bis 4.5"],
  ["1920 × 1080", "19.2 × 10.8", "-9.6 bis 9.6", "-5.4 bis 5.4"],
 ]),
 ('p', "Für ein Spiel im Hochformat vertauschst du die beiden Zahlen: 900 × 1600 ergibt 9 mal 16 Meter. Das wählst du in **{N:Projet}** → **{N:Écran du jeu...}**."),
 ('tip', "Um ein Objekt außerhalb des Bildschirms zu verstecken, setze X auf 20: Das liegt bei allen drei Größen draußen."),

 ('h2', "Die Mitte eines Objekts und die Winkel", 'objet'),
 ('img', 'essentiel_objets.png', "Links die Mitte eines 2D-Objekts. Rechts die Drehrichtung der Winkel"),
 ('ul', [
  "**In 2D ist die Position die der Mitte** des Objekts, nicht die seiner Ecke. Um diesen Punkt dreht es sich und wächst es.",
  "**0° zeigt nach rechts, 90° nach oben.** Ein positiver Winkel dreht gegen den Uhrzeigersinn.",
  "**Um den Rand zu berühren**, denke an das halbe Objekt: Ist es 2 Meter breit, berührt es den rechten Rand (X = 8), wenn sein X 7 ist.",
  "**Um es auf einen Boden zu stellen**, zähle seine halbe Höhe zur Höhe der Bodenoberkante dazu.",
 ]),

 ('h2', "Positionen in 3D", '3d'),
 ('img', 'essentiel_3d.png', "X nach rechts, Y nach oben, Z in die Tiefe. Der rote Punkt: die Position des Würfels, unten"),
 ('ul', [
  "**X**: links und rechts. **Y**: die Höhe. **Z**: in die Tiefe (plus) oder zu uns hin (minus).",
  "**Der Boden liegt auf Höhe 0.**",
  "**Ein Würfel, eine Kugel oder ein Zylinder von YopNext** hat die Position unten: Auf Höhe 0 steht das Objekt auf dem Boden.",
  "**Ein GLB-Modell** behält den Ursprung, den sein Autor gewählt hat, oft zwischen den Füßen. 1 Einheit in der Datei = 1 Meter.",
  "**Im Inspektor** zeigt **{N:Position}** X und Z. Die Höhe änderst du mit dem grünen Pfeil.",
  "**In Knoten** wie **{N:Placer à}** oder **{N:Déplacer de}** ist die zweite Zahl in 3D Z. Für die Höhe gibt es **{N:Hauteur (3D)}**.",
  "**In 3D dreht sich ein Objekt um sich selbst** wie ein Kreisel. Von oben gesehen dreht ein positiver Winkel im Uhrzeigersinn.",
 ]),

 ('h2', "Welche Größe für meine Bilder?", 'taille-images'),
 ('table', ["Für", "Empfohlene Größe", "Im Spiel"], [
  ["Einen Hintergrund über den ganzen Bildschirm", "1600 × 900 oder 1920 × 1080", "16 × 9 m oder 19.2 × 10.8 m"],
  ["Eine Figur", "200 bis 400 Pixel hoch", "2 bis 4 m"],
  ["Eine Münze, ein kleines Objekt", "100 Pixel", "1 m"],
 ]),
 ('ul', [
  "**Wenn du ein Bild einfügst**, macht YopNext es zuerst 1.5 Meter lang, damit es auf den Bildschirm passt. Ändere danach **{N:Largeur, hauteur}** im Inspektor.",
  "**Ein zu kleines Bild wird unscharf**, wenn du es vergrößerst. Zeichne lieber etwas zu groß. Für Pixel-Art schalte **{N:Pixels nets}** ein: [siehe Anleitung Retusche](guide:retouche).",
  "**Nimm Bilder in vernünftiger Größe**: Viele sehr große Bilder füllen den Speicher im Handy des Spielers.",
 ]),

 ('h2', "Was ist vorne?", 'devant'),
 ('p', "In 2D ist das **Z** im Inspektor keine Entfernung: Es ist die Reihenfolge beim Zeichnen. **Das größte Z ist vorne.** Setze zum Beispiel den Hintergrund auf 0 und den Helden auf 10. In 3D zählt der echte Platz der Objekte."),

 ('h2', "Einen Wert in einen Knoten schreiben", 'valeurs'),
 ('ul', [
  "**Eine Zahl**: `12`, `2.5` oder `-3`. Ein Komma geht auch: `2,5`.",
  "**Eine Rechnung** beginnt mit `=`: `=score * 2`.",
  "**Ein Wert in einem Text** steht in geschweiften Klammern: `{score}` zeigt die Punkte an.",
  "**Ja oder Nein** schreibst du in einer Rechnung als `yes` oder `no`.",
  "**Gezählt wird ab 1**: Das erste Element einer Liste hat die Nummer 1.",
  "**Eine Zufallszahl**: `=random(1, 6)` ergibt 1, 2, 3, 4, 5 oder 6.",
  "**Die Wörter für Rechnungen sind englisch**, in jeder Sprache. Du findest sie alle in **{N:Outils}** → **{N:Formules (aide)...}**.",
 ]),
 ('tip', "Du musst keine Rechnungen schreiben: Tippe auf die kleine grüne Raute ◆ eines Feldes, um einen grünen Knoten daran anzuschließen."),

 ('h2', "Die Grenzen", 'limites'),
 ('table', ["Was", "Höchstens"], [
  ["Größe einer importierten Datei", "50 MB"],
  ["Dateien, die auf einmal importiert werden", "200"],
  ["Objekte in einer Szene", "3000 (viel weniger, damit das Spiel flüssig bleibt)"],
  ["Knoten in einer Szene", "3000"],
  ["Dreiecke in einem 3D-Modell", "300.000 (für eine Figur sind weniger als 20.000 empfohlen)"],
  ["Animationen in einem 3D-Modell", "200"],
  ["Videos, die gleichzeitig laufen", "4"],
  ["Musikstücke, die gleichzeitig laufen", "1 (Töne können sich mischen)"],
 ]),

 ('h2', "Was YopNext erstellt", 'exports'),
 ('table', ["Datei", "Für wen"], [
  ["`.apk`", "Ein Spiel zum Installieren auf Android 8 oder neuer. Du erstellst es mit YopNext auf Android."],
  ["`.html`", "Ein Spiel in einer einzigen Datei, die sich im Browser öffnet."],
  ["`.exe`", "Ein Spiel für Windows 10 oder 11. Du erstellst es mit YopNext auf dem PC."],
  ["`.zip`", "Dein Projekt, zum Sichern oder Weitergeben an jemanden, der YopNext hat."],
 ]),
 ('p', "Alles steht im Menü **{N:Projet}**: siehe [Menü Projekt](guide:projet)."),

 ('h2', "Tastatur-Tasten in einem Spiel", 'clavier'),
 ('p', "Am PC ersetzen diese Tasten die Knöpfe auf dem Bildschirm:"),
 ('ul', [
  "**Pfeiltasten**: links, rechts und Joystick.",
  "**Leertaste**: der Knopf Sprung.",
  "**Eingabetaste**: der Knopf Aktion.",
 ]),

 ('h2', "Wenn es nicht klappt", 'souci'),
 ('ul', [
  "**Mein Objekt ist verschwunden**: Vielleicht hast du Pixel eingegeben. X = 500 heißt 500 Meter nach rechts! Setze **{N:Position}** wieder auf 0 und 0.",
  "**Mein Objekt geht nach unten statt nach oben**: In YopNext heißt nach oben, dass Y größer wird.",
  "**Mein Objekt ist viel zu schnell**: Eine Geschwindigkeit von 200 heißt 200 Meter pro Sekunde. Versuche es mit 4.",
  "**Mein 3D-Modell wird abgelehnt**: Lies die Meldung von YopNext. Oft fehlt eine Datei des Modells, oder das Modell ist zu groß oder komprimiert.",
  "**Mein 3D-Modell ist ganz weiß oder grau**: Wahrscheinlich fehlten die Bilder. Importiere es noch einmal und wähle auch die Bilder aus, oder seine `.zip`.",
  "**Mein Bild hat einen weißen Hintergrund**: Ein JPG kann nicht durchsichtig sein. Nimm ein PNG.",
 ]),

 ('h2', "Weiter geht's", 'plus'),
 ('p', "Für deine ersten Knoten lies [Die Grundlagen mit Knoten](guide:bases). Für jedes Feld im Inspektor lies [Die Einstellungen eines Objekts](guide:objet). Für Bilder, die sich bewegen, lies [Eine Animation erstellen](guide:animation)."),
]
