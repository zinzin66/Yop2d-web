"""Guide "Create an animation" for YopNext, in German (same blocks as en.py). Translated by Claude, NOT PROOFREAD."""
TITRE = "Eine Animation erstellen"
MENU = "Animation"
SOUS_TITRE = "Anleitung · Bilder wie im Zeichentrickfilm, Spritesheets, bewegte Objekte"
DESCRIPTION = "Mit dem Animations-Werkzeug von YopNext lässt du eine Figur aus mehreren Bildern oder einem Spritesheet laufen, und du bewegst jedes Objekt der Szene, indem du es mit dem Finger ziehst. Ohne etwas zu schreiben, mit einer Vorschau in der echten Szene."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext ab Testversion 248. Das Animations-Werkzeug funktioniert in 2D-Szenen. Die Bildschirmfotos sind auf Französisch."
PIED = "YopNext · eine Animation erstellen"
BLOCS = [
 ('h2', "Zwei Arten von Animationen", 'deux'),
 ('p', "Um ein Spiel zum Leben zu erwecken, brauchst du zwei verschiedene Dinge. In YopNext findest du sie in **einem einzigen Werkzeug**:"),
 ('ul', [
  "**{N:Avec plusieurs images}**: wie im Zeichentrickfilm. Fast gleiche Zeichnungen folgen sehr schnell aufeinander, und es sieht so aus, als ob die Figur läuft. Sie läuft **auf der Stelle**.",
  "**{N:Faire bouger un objet}**: Das Objekt bewegt sich vorwärts, dreht sich, wird größer oder verschwindet. Du zeigst, wo es zu bestimmten Zeitpunkten sein soll, und YopNext macht den Rest des Weges.",
 ]),
 ('p', "Und du kannst **beides mischen**: ein Pinguin, der mit seinen Füßen läuft, während er den Bildschirm überquert (siehe Schritt 5)."),

 ('h2', "1. Das Werkzeug öffnen", 'ouvrir'),
 ('ol', [
  "Öffne ein 2D-Projekt und tippe in der Leiste oben auf **{N:Outils}**.",
  "Tippe auf **{N:Animation...}**: Das Fenster öffnet sich und zeigt zwei Karten.",
 ]),
 ('img', 'animation_1.jpg', "Die zwei Karten des Animations-Werkzeugs"),
 ('p', "Der Knopf **{N:Modifier une animation...}** unter den Karten öffnet eine Animation wieder, die du schon gemacht hast."),
 ('tip', "Du möchtest die Arme und Beine einer Figur beugen, die aus einzelnen Teilen gezeichnet ist? Dafür gibt es ein anderes Werkzeug: **{N:Outils}**, dann **{N:Pantin...}**. Und für ein sprechendes Gesicht lies [Animiertes Porträt](guide:portrait)."),

 ('h2', "2. Eine Animation mit mehreren Bildern", 'images'),
 ('p', "Tippe auf die Karte **{N:Avec plusieurs images}** und folge diesen Schritten:"),
 ('ol', [
  "Gib der Animation einen Namen („walk“, „idle“, „jump“ …) und gib auch der Figur einen Namen.",
  "Tippe auf **{N:+ Images...}** und wähle deine Zeichnungen. Wenn ihre Namen aufeinander folgen (walk_1, walk_2 …), nimmt **{N:Toute la série}** alle auf einmal. **{N:Importer...}** holt Bilder von deinem Gerät.",
  "Die Bilder stehen unten in einer Reihe. Tippe eines an, um es auszuwählen. Mit **{N:◀ Plus tôt}** oder **{N:Plus tard ▶}** verschiebst du es, dazu gibt es **{N:Dupliquer}** und **{N:Enlever}**.",
  "Stelle **{N:Images par seconde}** ein: Eine kleine Zahl ist langsam, eine große Zahl ist schnell. Zwischen 8 und 12 sieht das Laufen schon schön aus.",
  "Wähle, was **{N:À la fin}** passiert (siehe gleich darunter).",
  "Tippe auf **{N:Enregistrer}** und dann auf **{N:Poser dans la scène}**, wenn du ein neues Objekt möchtest, das diese Animation abspielt.",
 ]),
 ('img', 'animation_2.jpg', "Der laufende Pinguin: in der Mitte die Vorschau, unten die Bilder in der richtigen Reihenfolge"),
 ('tip', "Manche Namen sind magisch: Eine Animation mit dem Namen „walk“ oder „jump“ wird **von selbst** abgespielt, wenn die Figur läuft oder springt, ganz ohne Knoten."),
 ('p', "Bei **{N:À la fin}** hast du drei Möglichkeiten:"),
 ('ul', [
  "**{N:En boucle}**: Die Animation beginnt immer wieder von vorn (laufen, atmen).",
  "**{N:S'arrêter}**: Sie bleibt beim letzten Bild stehen (hinfallen, eine Truhe öffnen).",
  "**{N:Aller-retour}**: Sie läuft rückwärts und dann wieder vorwärts (Gras im Wind).",
 ]),

 ('h2', "3. Ein Spritesheet zerschneiden", 'planche'),
 ('p', "Im Internet sind oft alle Zeichnungen einer Figur **in einem einzigen großen Bild** gesammelt: Das ist ein Spritesheet. YopNext zerschneidet es für dich."),
 ('ol', [
  "Tippe auf der Seite aus Schritt 2 auf **{N:Découper une planche...}** und wähle das Bild.",
  "YopNext findet die Anzahl bei **{N:Colonnes}** und **{N:Lignes}** von selbst. Wenn das Raster nicht passt, korrigiere es mit **–** und **+**. **{N:Trouver pour moi}** startet die Suche neu.",
  "Am Anfang wird nur die erste Zeile behalten, denn oft gibt es eine Animation pro Zeile. Tippe auf eine andere Zeile oder auf **{N:Toutes}**, um das ganze Spritesheet zu behalten.",
  "Tippe auf ein Feld, um es zu behalten oder wegzulassen. Leere Felder sind schon weggelassen.",
  "Sieh dir die Vorschau an und tippe dann auf **{N:Créer l'animation}**.",
 ]),
 ('img', 'animation_3.jpg', "Ein Spritesheet mit 6 Spalten und 2 Zeilen, automatisch zerschnitten. Die erste Zeile wird behalten"),
 ('att', "Ein Spritesheet muss einen **durchsichtigen** Hintergrund haben. Ist der Hintergrund weiß oder farbig, findet YopNext die Felder trotzdem, aber der Hintergrund bleibt um die Figur herum sichtbar."),

 ('h2', "4. Ein Objekt bewegen", 'bouger'),
 ('p', "Tippe in der Szene auf das Objekt, das sich bewegen soll, dann auf **{N:Outils}**, **{N:Animation...}** und die Karte **{N:Faire bouger un objet}**. Du kannst es auch später in der Liste auswählen: Rechts zeigt **{N:Objets de la scène}** alles, was du schon platziert hast (Bilder, Texte, Knöpfe, Partikel …), und **{N:Images du projet}** zeigt deine Bilder."),
 ('img', 'animation_4.jpg', "Die Liste, in der du wählst, was sich bewegt: Jedes Objekt der Szene hat sein Bild"),
 ('p', "Alles beruht auf **Schlüsseln**. Ein Schlüssel ist wie ein Foto des Objekts zu einem bestimmten Zeitpunkt: wo es ist, wie groß es ist, wie schräg es steht. Zwischen zwei Schlüsseln bewegt YopNext das Objekt von selbst."),
 ('ol', [
  "Unten ist die Zeitleiste. Der erste Schlüssel, bei 0 Sekunden, ist der Start. Der **rote Strich** zeigt den Zeitpunkt, an dem du gerade bist.",
  "Zieh den roten Strich zum gewünschten Zeitpunkt, zum Beispiel 1 Sekunde.",
  "**Zieh das Objekt** in der Vorschau: Am roten Strich entsteht von selbst ein Schlüssel.",
  "Schieb den roten Strich weiter und bewege das Objekt noch einmal: Das ist der nächste Schlüssel. Der Weg wird in der Vorschau gezeichnet.",
  "Tippe auf **{N:▶ Lire}**, um es dir anzusehen.",
  "Schreib einen Namen, tippe auf **{N:Enregistrer}** und dann auf **{N:Poser dans la scène}**: Das Objekt macht diese Bewegung, wenn das Spiel startet.",
 ]),
 ('img', 'animation_5.jpg', "Der Weg des Pinguins in der echten Szene. Die Kreise auf der Zeitleiste sind die Schlüssel"),
 ('p', "Um einen Schlüssel zu ändern, tippe auf seinen Kreis. Du kannst diesen Kreis nach links oder rechts ziehen, damit der Schlüssel früher oder später kommt, oder die Einstellungen rechts benutzen:"),
 ('ul', [
  "**{N:Rotation}**: Das Objekt neigt sich oder macht eine ganze Drehung.",
  "**{N:Taille}**: Es wird größer oder kleiner. Am Start ist es immer so groß wie in der Szene.",
  "**{N:Transparence}**: Es verschwindet oder erscheint nach und nach.",
  "**{N:Départ en douceur}**: Es fährt langsam an, statt auf einen Schlag loszulegen.",
  "**{N:Retourner l'image}**: Ab diesem Schlüssel schaut es in die andere Richtung. Praktisch zum Umkehren.",
  "**{N:Enlever la clé}**: Der Schlüssel verschwindet. Nur der erste bleibt immer.",
 ]),
 ('tip', "Wenn der Bildschirm klein ist, **schieb das Menü rechts nach oben**: Der Knopf **{N:Changer l'objet...}** ist ganz unten. Und **{N:Voir la scène} : {N:non}** blendet die Umgebung aus, wenn sie dich stört."),
 ('p', "Links wiederholt **{N:En boucle}** die Bewegung ohne Ende, **{N:Durée}** stellt ihre Länge ein, und **↶** geht einen Schritt zurück, wenn du dich vertan hast. **↷** stellt den rückgängig gemachten Schritt wieder her (ab Testversion 259)."),

 ('h2', "5. Laufen und dabei vorankommen: die Bilderblöcke", 'blocs'),
 ('p', "Eine Figur, die gleitet, ohne die Füße zu bewegen, sieht komisch aus. Deshalb fügst du ihre Animation **in** die Bewegung ein:"),
 ('ol', [
  "Setz den roten Strich dorthin, wo sie zu laufen beginnt.",
  "Tippe auf **{N:+ Images}** und wähle eine Animation, zum Beispiel „walk“. Unter der Zeitleiste erscheint ein Block.",
  "Zieh den Block, um ihn zu verschieben. Zieh an seinen Rändern, um ihn länger zu machen: Die Animation wiederholt sich, solange der Block dauert.",
  "Füge dahinter weitere Blöcke hinzu: laufen, springen, laufen …",
 ]),
 ('p', "Tippe auf einen Block, um **{N:Vitesse}** und **{N:Durée}** einzustellen oder um **{N:Changer l'animation...}** zu benutzen. Zwischen zwei Blöcken zeigt die Figur wieder ihre normale Animation."),
 ('tip', "Das Projekt **Animations-Test** auf der Startseite von YopNext, Reiter **{N:Exemples}**, zeigt das alles: Ein Pinguin läuft, springt, dreht sich um und kommt zurück. Öffne seine Bewegung „promenade“ mit **{N:Modifier une animation...}**, um zu sehen, wie sie gemacht ist."),

 ('h2', "6. Eine Animation mit einem Knoten starten", 'noeuds'),
 ('p', "Eine Bewegung, die in der Szene platziert ist, startet von selbst am Anfang des Spiels. Um sie **zu einem bestimmten Zeitpunkt** zu starten, nimmst du Knoten:"),
 ('ul', [
  "**{N:Jouer l'animation nommée}**: Schreib den Namen deiner Animation oder deiner Bewegung hinein. Du kannst wählen, wie sie abgespielt wird: **{N:Une fois}** oder **{N:En boucle}**.",
  "**{N:Jouer le mouvement}** und **{N:Arrêter le mouvement}**: für die Bewegungen aus Schritt 4.",
 ]),
 ('p', "Beispiel: Ein Stern dreht sich, wenn du ihn antippst."),
 ('ol', [
  "Mach mit dem Werkzeug eine Bewegung namens „spin“: Der Stern steigt ein wenig auf, wird größer und macht eine ganze Drehung. Stelle **{N:En boucle}** auf „{N:non}“ und tippe auf **{N:Enregistrer}**, ohne sie in die Szene zu setzen.",
  "Öffne die Knoten und füge das Ereignis **{N:Au clic sur un objet}** hinzu, eingestellt auf den Stern.",
  "Verbinde es mit dem Knoten **{N:Jouer l'animation nommée}**, eingestellt auf den Stern, mit dem Namen „spin“.",
  "Starte das Spiel und tippe auf den Stern.",
 ]),
 ('att', "Hat das Objekt eine Animation **und** eine Bewegung mit demselben Namen, spielt der Knoten die Animation ab. Gib ihnen verschiedene Namen."),

 ('h2', "Wo sind meine Animationen?", 'ou'),
 ('p', "Im Fenster **{N:Assets}**, Ordner **{N:Animations}**. Jede Animation ist dort **eine einzige Zeile**, auch wenn sie zwanzig Bilder hat. Tippe sie an und dann auf **{N:Modifier}**: Das Werkzeug öffnet sich direkt mit dieser Animation."),

 ('h2', "Ein paar Tipps", 'conseils'),
 ('ul', [
  "**Weniger Schlüssel sehen schöner aus.** Zwei oder drei Schlüssel ergeben oft eine weichere Bewegung als zehn.",
  "**Für eine Schleife ohne Ruck** muss der letzte Schlüssel wie der erste aussehen.",
  "**Deine Bilder müssen alle gleich groß sein**, sonst zittert die Figur. Bei einem Spritesheet, das YopNext zerschnitten hat, gibt es dieses Problem nie.",
  "**Für einen Gegner, der hin und her läuft**, brauchst du keine Schlüssel: Die Bewegungsart **{N:Patrouille}** reicht aus.",
 ]),
]
