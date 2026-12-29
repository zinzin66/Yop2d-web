"""Guide « Écrire et placer un texte » (YopNext), en allemand (mêmes blocs que fr.py)."""
TITRE = "Text in deinem Spiel schreiben und platzieren"
MENU = "Text"
SOUS_TITRE = "Anleitung · mit Bildschirmfotos"
DESCRIPTION = "In YopNext schreibst du im Fenster Text einen Punktestand, eine Anweisung oder eine Nachricht, platzierst sie mit dem Finger auf der echten Szene und wählst Schrift, Farbe und Umriss."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext ab Testversion 252. Die Bildschirmfotos sind auf Französisch."
PIED = "YopNext · das Fenster Text"
BLOCS = [
 ('h2', "Was wir vorhaben", 'but'),
 ('p', "Ein Punktestand, eine Anweisung, die Beschriftung eines Knopfs: Im Fenster **Text** kannst du einen Text an einem Ort **schreiben**, **platzieren** und **verzieren**. Dabei siehst du die ganze Zeit deine echte Szene."),
 ('tip', "Für einen großen Titel mit Relief, Gold oder Flammen sieh dir lieber [Einen schönen Titel machen](guide:titres) an."),

 ('h2', "1. Das Fenster öffnen", 'ouvrir'),
 ('ol', [
  "Tippe in einer 2D-Szene auf **{N:+ Ajouter}** und setze ein Objekt **{N:Texte}** ein.",
  "**Tippe zweimal darauf**: Das Fenster öffnet sich.",
 ]),
 ('p', "Ein anderer Weg: Wähle den Text aus und tippe dann rechts in seinen Einstellungen auf **{N:Modifier le texte...}**."),
 ('img', 'texte_1.jpg', "Rechts, unter dem Textfeld: der Knopf {N:Modifier le texte...}"),
 ('p', "Das geht auch mit Knöpfen, Panels, Notizen und Sprechblasen. In einer 3D-Szene schreibst du den Text direkt in seinen Einstellungen."),

 ('h2', "2. Schreiben", 'ecrire'),
 ('ol', [
  "Bleib auf der Seite **{N:Écrire}** und tippe auf **{N:Écrire...}**: Die Tastatur öffnet sich.",
  "Schreibe deinen Text. Die Eingabetaste beginnt eine neue Zeile. Die Szene ändert sich, während du schreibst.",
  "Tippe auf **{N:Valider}**, wenn du fertig bist.",
 ]),
 ('p', "Um eine Zahl zu zeigen, die sich ändert, zum Beispiel einen Punktestand, tippe auf **{N:+ Variable}** und wähle deine Variable. Sie steht dann in geschweiften Klammern, zum Beispiel `{score}`, und das Spiel ersetzt sie durch ihren Wert."),
 ('tip', "Ein Punktestand kann sehr lang werden. Tippe auf **{N:Essai : grands nombres}**, um sofort zu sehen, ob der Platz reicht."),

 ('h2', "3. Platzieren", 'placer'),
 ('img', 'texte_2.jpg', "Die Seite {N:Placer}: Der gelbe Rahmen ist der Bildschirm des Spiels, der blaue Rahmen ist der Kasten des Textes"),
 ('ul', [
  "**Mit dem Finger**: Ziehe den Text. Rosa Hilfslinien erscheinen, wenn er genau in der Mitte ist oder passend nah an einem Rand liegt.",
  "**{N:Dans l'écran}**: Neun kleine Felder schicken ihn mit einem Tipper in eine Ecke, an einen Rand oder in die Mitte.",
  "**Die blauen Quadrate** ändern die Größe des Kastens, nicht die der Buchstaben. Ist der Kasten schmal, bricht der Text von selbst um.",
  "**Der Kreis** darüber dreht den Text.",
  "**{N:Toute la largeur}** zieht den Kasten von einem Bildschirmrand zum anderen. **{N:Ajuster au texte}** legt ihn eng um die Wörter.",
  "**{N:Dans la boîte}**: Der Text steht links, in der Mitte oder rechts, und oben, in der Mitte oder unten.",
  "**{N:Entre les lignes}** rückt die Zeilen auseinander, **{N:Marge}** lässt rund um den Text etwas Platz frei.",
 ]),
 ('p', "**{N:Voir de près}** vergrößert die Ansicht rund um den Text. Tippe noch einmal darauf, um wieder den ganzen Bildschirm zu sehen."),
 ('att', "Ein roter Streifen warnt dich, wenn der Text nicht in seinen Kasten passt oder aus dem Bildschirm ragt. Seine Knöpfe beheben das mit einem Tipper: **{N:Agrandir la boîte}**, **{N:Rapetisser}** oder **{N:Ramener dans l'écran}**."),
 ('tip', "**{N:Rapetisser pour tenir}** ist praktisch für einen Punktestand oder ein Spiel in mehreren Sprachen: Die Buchstaben werden nur dann kleiner, wenn der Platz nicht reicht."),

 ('h2', "4. Dem Text Stil geben", 'style'),
 ('img', 'texte_3.jpg', "Die Seite {N:Style}: Schrift, Größe, Farben und Umriss"),
 ('ul', [
  "**{N:Départ rapide}**: vier fertige Stile, **{N:Score}**, **{N:Dialogue}**, **{N:Comique}** und **{N:Pixel}**. So fängst du am einfachsten an.",
  "**{N:Taille}** ändert die Größe der Buchstaben.",
  "**{N:Couleur du texte}**: zwölf Farben und der Knopf **...** für jede andere Farbe.",
  "**{N:Contour}**, **{N:Ombre}** oder **{N:Sans contour}**: Mit einem dunklen Umriss bleibt der Text auf jedem Hintergrund lesbar.",
 ]),
 ('p', "Bei einem Knopf oder einem Panel stellt diese Seite nur die Schrift und die Farbe des Textes ein."),

 ('h2', "5. Eine Schrift wählen", 'police'),
 ('p', "Tippe oben auf der Seite **{N:Style}** auf **{N:Police}**. Jeder Name ist in seiner eigenen Schrift geschrieben."),
 ('img', 'texte_4.jpg', "Die 14 mitgelieferten Schriften, und {N:Importer...} für deine eigenen"),
 ('p', "Die mitgelieferten Schriften darfst du frei verwenden, in einem kostenlosen Spiel genauso wie in einem, das du verkaufst. **{N:Importer...}** nimmt eine Datei `.ttf` oder `.otf` von deinem Tablet."),
 ('p', "Du kannst die Schrift auch ändern, ohne das Fenster zu öffnen: rechts in den Einstellungen des Textes."),
 ('att', "Bevor du eine Schrift aus dem Internet importierst, prüfe, ob ihre Lizenz die Verwendung in einem Spiel erlaubt."),

 ('h2', "6. Behalten oder abbrechen", 'garder'),
 ('ul', [
  "**↶** und **↷** machen einen Schritt rückgängig oder stellen ihn wieder her, so oft du willst.",
  "**{N:Valider}** behält alles und schließt das Fenster.",
  "**{N:Annuler}** schließt das Fenster und stellt den Text wieder so her, wie er vorher war.",
 ]),
 ('p', "Im Spiel ändert der Knoten **{N:Modifier le texte}** die Wörter. Der Kasten, die Schrift und die Farben bleiben."),
]
