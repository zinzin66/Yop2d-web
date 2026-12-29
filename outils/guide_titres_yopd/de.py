"""Guide « Faire un beau titre » (YopNext), en allemand (mêmes blocs que fr.py)."""
TITRE = "Einen schönen Titel für dein Spiel machen"
MENU = "Titel"
SOUS_TITRE = "Anleitung · mit Bildschirmfotos"
DESCRIPTION = "In YopNext macht das Werkzeug Titel aus einem Text ein Spiel-Logo: 12 Vorlagen, Farbpaletten, Relief, Bilder in den Buchstaben und Animationen, ohne einen einzigen Knoten."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext ab Testversion 252. Die Bildschirmfotos sind auf Französisch."
PIED = "YopNext · das Werkzeug Titel"
BLOCS = [
 ('h2', "Was wir vorhaben", 'but'),
 ('p', "Das Werkzeug **{N:Titres}** macht aus ein paar Wörtern einen **echten Spieltitel**: Buchstaben aus Gold, Eis oder Flammen, mit Relief, Schatten und sogar einer Animation. Du tippst einfach alles an, **ganz ohne Zeichenprogramm**."),
 ('tip', "Du hast es eilig? Öffne das Werkzeug, schreibe deinen Titel, tippe auf eine Vorlage und dann auf **{N:Poser dans la scène}**. Das ist alles."),

 ('h2', "1. Das Werkzeug öffnen", 'ouvrir'),
 ('p', "Tippe in einer 2D-Szene auf **{N:Outils}** und dann auf **{N:Titres...}**."),
 ('img', 'menus/{langue}/outils.png', "Das Menü {N:Outils}: {N:Titres...} steht in der Gruppe {N:Images et décors}"),
 ('p', "Du hast schon einen Text in deiner Szene? Öffne das [Fenster Text](guide:texte), Seite **{N:Style}**, und tippe auf **{N:En faire un titre...}**: Das Werkzeug öffnet sich mit deinen Wörtern."),

 ('h2', "2. Schreiben und eine Vorlage wählen", 'modele'),
 ('ol', [
  "Schreibe deinen Titel in das Feld über dem Bild. **{N:+ Ligne}** fügt eine Zeile hinzu, bis zu vier.",
  "Tippe links auf eine der zwölf **{N:Modèles}**: Jede ist in ihrem eigenen Stil geschrieben.",
  "Mit zwei Fingern auf dem Bild vergrößerst oder verschiebst du die Ansicht. **{N:Ajuster}** setzt sie zurück, **{N:Fond}** ändert die Farbe dahinter, damit du prüfen kannst, ob der Titel lesbar bleibt.",
 ]),
 ('img', 'titres_1.jpg', "Die Vorlage {N:Dessin animé} und die Seite {N:Couleurs}"),
 ('tip', "Tippe im Bild auf einen Teil des Titels, zum Beispiel auf seinen Umriss: Das Werkzeug öffnet von selbst die passende Einstellung."),

 ('h2', "3. Die Farben", 'couleurs'),
 ('ul', [
  "**{N:Un toucher, tout change}**: zwölf Farbgruppen, die gut zusammenpassen. Fang damit an.",
  "**{N:Surprends-moi}** ändert alles zufällig: Vorlage, Farben, Schrift, Form und Animation. Tippe noch einmal für eine andere Idee.",
  "**{N:L'intérieur des lettres}**: **{N:Uni}**, **{N:Dégradé}**, **{N:Métal}** oder **{N:Image}**.",
  "Darunter ändert jeder Knopf eine einzige Farbe: oben, unten, den Umriss, den Schatten…",
 ]),

 ('h2', "4. Die Form der Buchstaben", 'lettres'),
 ('img', 'titres_2.jpg', "Die Seite {N:Lettres}: Form, Abstand und Schrift"),
 ('ul', [
  "**{N:Droit}**, **{N:Arc}**, **{N:Vague}**, **{N:Gonflé}** oder **{N:Dansant}**: die Form der ganzen Zeile.",
  "**{N:Entre les lettres}** und **{N:Entre les lignes}** machen die Abstände größer oder kleiner, **{N:Penché}** neigt die Buchstaben.",
  "**{N:Police}** ändert das Aussehen der Buchstaben. Du kannst auch eine eigene Schrift nehmen.",
 ]),

 ('h2', "5. Die Effekte", 'effets'),
 ('img', 'titres_3.jpg', "Die Seite {N:Effets}: Tippe auf ON oder OFF, um einen Effekt ein- oder auszuschalten, und auf seinen Namen, um ihn einzustellen"),
 ('p', "Es gibt sieben: **{N:Contour}**, **{N:Deuxième contour}**, **{N:Épaisseur 3D}**, **{N:Bord en relief}**, **{N:Brillance}**, **{N:Ombre}** und **{N:Lueur}**."),
 ('tip', "Ein dunkler Umriss und ein Schatten reichen oft aus, damit ein Titel überall lesbar ist."),

 ('h2', "6. Ein Bild in den Buchstaben", 'image'),
 ('img', 'titres_4.jpg', "Die Seite {N:Image}: Lava, Holz, Gras, Sterne, Stein, Tiger und Punkte"),
 ('p', "Tippe auf ein Bild: Es füllt die Buchstaben. **{N:Mes images...}** zeigt die Bilder aus deinem Projekt."),

 ('h2', "7. Den Titel animieren", 'animer'),
 ('img', 'titres_5.jpg', "Die Seite {N:Animer}: Die Animation läuft im Bild"),
 ('ul', [
  "**{N:Reflet}**: Ein Licht zieht über die Buchstaben.",
  "**{N:Respire}**: Der Titel wird sanft größer und kleiner.",
  "**{N:Flotte}**: Er bewegt sich auf und ab.",
  "**{N:Arrive}**: Er erscheint am Anfang der Szene.",
  "**{N:Néon}**: Er flackert wie eine Leuchtreklame.",
 ]),
 ('p', "**{N:Vitesse}** stellt ein, wie schnell es geht. Die Animation läuft im Spiel **ohne einen einzigen Knoten**."),

 ('h2', "8. Den Titel ins Spiel bringen", 'poser'),
 ('ol', [
  "Gib deinem Stil einen Namen, oben links.",
  "Tippe auf **{N:Poser dans la scène}**: Der Titel erscheint in der Szene, und sein Stil wird unter **{N:Mes titres}** aufbewahrt.",
  "Ziehe ihn an seinen Platz, wie jedes andere Objekt.",
 ]),
 ('ul', [
  "Du hast mit einem Text angefangen, der **schon in der Szene** ist? Dann tippe lieber auf **{N:Enregistrer}**: Dieser Text übernimmt den Stil. {N:Poser dans la scène} würde einen zweiten hinzufügen.",
  "In der **{N:Bibliothèque...}** zeigt die Auswahl **{N:Titres}** deine Titel und die Vorlagen: Ein Tipper setzt sie ein.",
 ]),
 ('p', "Ein Titel bleibt ein echter Text: Der Knoten **{N:Modifier le texte}** funktioniert, und ein Punktestand wie `{score}` auch. Damit er wieder einfache Buchstaben bekommt, wähle in seinen Einstellungen **{N:Aucun}** bei **{N:Style du titre}**."),
 ('att', "Titel setzt du in eine 2D-Szene oder in ein HUD (die feste Anzeige über dem Spiel), nicht zwischen die Objekte einer 3D-Szene."),
]
