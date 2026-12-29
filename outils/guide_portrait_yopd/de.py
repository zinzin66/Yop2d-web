"""Guide « Portrait animé » (YopNext), allemand (mêmes blocs que fr.py). Traduit par Claude, pas relu."""
TITRE = "Das animierte Porträt: ein Bild, das blinzelt und spricht"
MENU = "Animiertes Porträt"
SOUS_TITRE = "Anleitung · mit Video und Bildschirmfotos"
DESCRIPTION = "In YopNext wird aus einem einzigen Bild einer Figur, die man von vorne sieht, ein lebendiges Porträt: Es blinzelt, atmet, neigt den Kopf und spricht. Du umkreist Kopf, Augen und Mund mit dem Finger."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext ab Testversion 210. Das Video und die Bildschirmfotos stammen aus Testversion 211, auf Französisch."
PIED = "YopNext · das animierte Porträt"
BLOCS = [
 ('h2', "Was wir vorhaben", 'but'),
 ('p', "Aus **einem einzigen Bild** einer Figur macht YopNext ein lebendiges Porträt: Es **blinzelt**, **atmet**, **neigt den Kopf** und **spricht** (der Mund geht auf und zu). Du zeigst YopNext nur, wo Kopf, Augen, Mund und Hals sind."),
 ('video', 'k1eGkgPxdeE', "Das Video: ein animiertes Porträt von Anfang bis Ende"),
 ('tip', "Wähle ein Bild, auf dem man die Figur **von vorne sieht**, mit weit offenen Augen. Mit durchsichtigem Hintergrund wird das Ergebnis sauberer."),

 ('h2', "1. Das Bild der Figur importieren", 'image'),
 ('ol', [
  "Öffne die **{N:Assets}**, dann den Ordner **{N:Images}**.",
  "Tippe auf **{N:Importer...}** und wähle das Bild auf deinem Tablet.",
 ]),
 ('img', 'portrait_1.jpg', "Das Bild „femme1“ (Frau 1) im Ordner {N:Images}"),

 ('h2', "2. Das Werkzeug „Animiertes Porträt“ öffnen", 'ouvrir'),
 ('ol', [
  "Scrolle, immer noch in den {N:Assets}, nach unten bis zum Ordner **{N:Portraits}**.",
  "Tippe auf **{N:Créer}**.",
 ]),
 ('img', 'portrait_2.jpg', "Der Ordner {N:Portraits}, noch leer, und der Button {N:Créer}"),
 ('p', "Du kannst das Werkzeug auch über **{N:Outils}** → **{N:Portrait animé...}** öffnen. Um ein fertiges Porträt zu ändern, wähle es in {N:Portraits} und tippe auf **{N:Modifier}**."),

 ('h2', "3. Bild wählen und Namen geben", 'choisir'),
 ('ol', [
  "Tippe auf **{N:Image...}**: Die Bilder des Projekts erscheinen als Vorschau. Tippe auf deins.",
  "Trage bei **{N:Nom}** einen Namen ein (hier „Portrait“).",
 ]),
 ('img', 'portrait_3.jpg', "Das Werkzeug {N:Portrait animé}: links die Buttons, oben die 5 Teile, unten die Werkzeugleiste"),
 ('p', "Oben sind fünf Tabs: **{N:Tête}**, **{N:Œil gauche}**, **{N:Œil droit}**, **{N:Bouche}** und **{N:Cou}**. Ein Häkchen ✓ erscheint, wenn ein Teil fertig ist."),

 ('h2', "4. Kopf, Augen und Mund umkreisen", 'entourer'),
 ('p', "Beginne mit dem Tab **{N:Tête}**. Mit der Werkzeugleiste unten zeichnest du den Umriss:"),
 ('ul', [
  "**{N:Points (outil)|Points}**: Tippe auf das Bild, um einen Punkt zu setzen. Ziehe einen Punkt, um ihn anzupassen. Ziehe einen **kleinen Kreis** (in der Mitte einer Seite), um einen Punkt hinzuzufügen.",
  "**{N:Entourer}**: Fahre mit dem Finger in einem Zug um den Teil herum.",
  "**{N:Main}**: verschiebt das Bild, ohne etwas zu zeichnen.",
  "**{N:Bouger}**: verschiebt einen ganzen Teil auf einmal (zum Beispiel ein falsch sitzendes Auge).",
  "**{N:Enlever}**: Tippe auf einen Punkt, ohne den Finger zu bewegen: Er wird weiß. {N:Enlever} löscht ihn.",
  "**↶** und **↷** machen einen Schritt rückgängig oder stellen ihn wieder her, so oft du willst (ab Testversion 259). **{N:Tout voir}**: zeigt das ganze Bild.",
 ]),
 ('tip', "Zum **Zoomen** spreizt du zwei Finger auf dem Bild, egal welches Werkzeug gewählt ist. Beim Zoomen wird nichts gezeichnet."),
 ('img', 'portrait_4.jpg', "Der Umriss des linken Auges aus Punkten: Der weiße Punkt ist gewählt, {N:Enlever} ist bereit"),
 ('p', "Ist der Kopf umkreist, setzt YopNext Augen und Mund beim ersten Mal **von selbst** (der Button **{N:Trouver pour moi}** macht dasselbe). Prüfe jeden Tab und verbessere, was falsch sitzt. Tippe im Bild auf ein Auge oder den Mund, um direkt zu diesem Teil zu springen."),
 ('att', "Umkreise den Kopf **großzügig**, mit den Haaren: Eine Strähne, die aus dem Umriss herausragt, bleibt stehen, wenn sich der Kopf neigt."),
 ('img', 'portrait_5.jpg', "Alle Teile sind fertig: Jeder Tab hat sein Häkchen ✓"),
 ('p', "Letzter Tab, **{N:Cou}**: Unter dem Kinn sitzt ein gelber Punkt. Um ihn herum neigt sich der Kopf. Verschiebe ihn, wenn nötig."),

 ('h2', "5. Testen, speichern, in die Szene setzen", 'finir'),
 ('ul', [
  "**{N:Essayer}**: Das Porträt wird lebendig (Blinzeln, Atmen, Kopfneigen). **{N:Retoucher}** führt zurück zum Umriss.",
  "**{N:Parler}**: Der Mund geht auf und zu, damit du ihn prüfen kannst.",
  "**{N:Enregistrer}**: Das Porträt kommt in den Ordner {N:Portraits} der {N:Assets}.",
  "**{N:Poser dans la scène}**: Ein Objekt **{N:Portrait}** erscheint in der Szene, schon animiert.",
 ]),
 ('tip', "Das Porträt ist eine einzige Datei, mitsamt seinem Bild: Es ist in deinem exportierten Spiel automatisch dabei."),

 ('h2', "6. Mit Knoten sprechen lassen", 'noeuds'),
 ('p', "Ganz von allein blinzelt und atmet das Porträt und neigt ab und zu den Kopf. Für mehr gibt es zwei Knoten:"),
 ('ul', [
  "**{N:Faire parler (portrait)}**: Der Mund bewegt sich so viele Sekunden lang, wie du wählst (0 = das Porträt verstummt).",
  "**{N:Pencher la tête (portrait)}**: {N:À gauche}, {N:À droite}, {N:Tout droit} oder {N:Toute seule}.",
 ]),
 ('p', "Zum Beispiel: **{N:Au démarrage}** → **{N:Faire parler (portrait)}** für 3 Sekunden, während ein Text erscheint."),

 ('h2', "Wie geht es weiter?", 'plus'),
 ('p', "Ein Porträt ist perfekt für Geschichten: Lies [Der Novel-Modus](guide:novel), um eine Geschichte aus Kärtchen zu bauen."),
]
