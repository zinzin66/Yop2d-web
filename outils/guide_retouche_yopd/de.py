"""Guide « Retoucher une image » (YopD), en allemand (mêmes blocs que fr.py)."""
TITRE = "Ein Bild in YopD retuschieren"
MENU = "Retusche"
SOUS_TITRE = "Anleitung · mit Bildschirmfotos"
DESCRIPTION = "In YopD behebt das Werkzeug Retusche kleine Fehler in einem Bild, ohne die Engine zu verlassen: einen überflüssigen Strich wegradieren, einen Hintergrund durchsichtig machen, ein Detail übermalen, zuschneiden, spiegeln, aufhellen."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopD ab Testversion 253. Die Bildschirmfotos sind auf Französisch."
PIED = "YopD · das Werkzeug Retusche"
BLOCS = [
 ('h2', "Wozu das gut ist", 'but'),
 ('p', "Ein importiertes Bild hat oft einen **kleinen Fehler**: einen überflüssigen Strich, einen weißen Hintergrund, der die Kulisse verdeckt, leeren Rand um die Figur, zu dunkle Farben. Das Werkzeug **{N:Retouche}** behebt ihn **direkt in YopD**, mit dem Finger, ganz ohne Zeichenprogramm."),
 ('img', 'retouche_1.jpg', "Das Werkzeug {N:Retouche}: links das Bild, darauf die Leiste mit den 7 Werkzeugen, rechts die Einstellungen"),
 ('tip', "Das graue Schachbrettmuster hinter dem Bild gehört nicht zum Bild: Es zeigt, was **durchsichtig** ist. Im Spiel sieht man an dieser Stelle die Kulisse."),

 ('h2', "1. Ein Bild öffnen", 'ouvrir'),
 ('p', "Es gibt drei Wege, nimm den, der dir am besten passt:"),
 ('ul', [
  "**Aus der Szene**: Tippe auf ein Objekt, das eines deiner Bilder zeigt, und dann auf das **Pinsel-Symbol** unter seinem Namen, im Einstellungsfenster des Objekts.",
  "**Aus den {N:Assets}**: Öffne den Ordner **{N:Images}**, tippe auf ein Bild und dann auf **{N:Modifier}**.",
  "**Aus dem Menü {N:Outils}**: Tippe auf **{N:Retouche...}**. Wenn kein Bildobjekt ausgewählt ist, erscheinen Vorschaubilder: Tippe auf das Bild, das du retuschieren willst.",
 ]),
 ('p', "Um zu einem anderen Bild zu wechseln, ohne das Werkzeug zu schließen, tippe oben rechts auf **{N:Image...}**."),
 ('att', "Du retuschierst die Bilder **deines Projekts** (die du importiert hast). Ein sehr großes Bild wird auf 2048 Pixel Seitenlänge verkleinert."),

 ('h2', "2. Verschieben und zoomen", 'zoom'),
 ('ul', [
  "**Zwei Finger** auseinander- oder zusammenziehen: hinein- und herauszoomen, mit jedem Werkzeug.",
  "Das Werkzeug **{N:Main}**: Ein Finger verschiebt das Bild, es wird nichts gezeichnet. Praktisch, um dich gefahrlos umzusehen.",
  "Die Schaltfläche mit dem Rahmen (rechts neben den beiden Pfeilen): wieder **das ganze Bild** sehen.",
 ]),
 ('img', 'retouche_3.jpg', "Ganz aus der Nähe siehst du jeden Pixel des Bildes: ideal, um einen Rand zu säubern"),
 ('tip', "Die Werkzeugleiste ist dir im Weg? Fasse sie an ihrem **Griff mit den drei Strichen** links an und lege sie woanders hin."),

 ('h2', "3. Die sieben Werkzeuge", 'outils'),
 ('ul', [
  "**{N:Main}**: das Bild verschieben.",
  "**{N:Pinceau}**: mit der gewählten Farbe malen.",
  "**{N:Gomme}**: radieren. Was du wegradierst, wird durchsichtig.",
  "**{N:Pipette}**: Tippe auf das Bild, um **seine Farbe aufzunehmen**; das vorherige Werkzeug kommt von allein zurück.",
  "**{N:Pot}**: Tippe auf eine Fläche, sie füllt sich mit der Farbe.",
  "**{N:Fond}**: Tippe auf den Hintergrund, er wird **durchsichtig**. Das ist das richtige Werkzeug, um einen weißen Hintergrund zu entfernen.",
  "**{N:Sélection}**: Ziehe mit dem Finger einen Rahmen auf, dann **{N:Rogner}** (nur den Rahmen behalten), **{N:Effacer}** oder **{N:Remplir}**. **{N:Tout}** nimmt das ganze Bild.",
 ]),
 ('p', "Unter den oberen Schaltflächen, rechts, zeigt die Seite **{N:Outil}** nur die Einstellungen, die für das gewählte Werkzeug wichtig sind:"),
 ('ul', [
  "**{N:Couleur}**: 16 fertige Farben oder ein Code wie `#F5D94A`. Am einfachsten für eine Retusche: die **{N:Pipette}**, sie nimmt die Farbe direkt neben dem Fehler auf.",
  "**{N:Taille}**: von 1 Pixel (ein Detail) bis 200 Pixel (eine große Fläche). Die Schaltflächen **−** und **+** ändern die Größe Schritt für Schritt.",
  "**{N:Opacité}**: Bei 100 deckt der Strich alles ab; niedriger scheint durch, was darunter liegt.",
  "**{N:Bord net}** / **{N:Bord doux}**: Tippe auf die Schaltfläche, um zu wechseln. Scharf für Pixel-Art, weich für eine glatte Zeichnung.",
  "**{N:Tolérance}** (für {N:Pot} und {N:Fond}): Bei 0 wird nur die genaue Farbe genommen; höher auch ähnliche Farben. Stelle sie höher, wenn der Hintergrund nicht aus einer einzigen Farbe besteht.",
  "**{N:Zone touchée}** / **{N:Toute l'image}**: nur die Fläche füllen, auf die du tippst, oder alle Stellen mit dieser Farbe auf einmal.",
 ]),

 ('h2', "4. Das ganze Bild ändern", 'image'),
 ('p', "Tippe auf **{N:Image}** (neben **{N:Outil}**), um die Einstellungen zu sehen, die das gesamte Bild betreffen:"),
 ('img', 'retouche_2.jpg', "Die Seite {N:Image}"),
 ('ul', [
  "**{N:Miroir}**: das Bild von links nach rechts spiegeln. **{N:Tête en bas}**: von oben nach unten.",
  "**{N:Tourner}**: eine Vierteldrehung.",
  "**{N:Rogner le vide}**: den durchsichtigen leeren Rand ringsum entfernen. Das Objekt hat dann die echte Größe der Zeichnung, und seine Berührungen sind genauer.",
  "**{N:Clarté}**, **{N:Contraste}**, **{N:Saturation}**: Ziehe einen Regler, das Ergebnis siehst du sofort. **{N:Valider}** behält es, **{N:Remettre}** stellt den alten Zustand wieder her.",
 ]),

 ('h2', "5. Gefahrlos Fehler machen", 'annuler'),
 ('p', "Der **Pfeil nach links** macht die letzte Aktion rückgängig, der **Pfeil nach rechts** wiederholt sie. Du kannst bis zu 30 Aktionen zurückgehen."),
 ('tip', "Solange du nicht auf **{N:Enregistrer}** getippt hast, hat sich dein Originalbild nicht verändert."),

 ('h2', "6. Speichern oder eine Kopie machen", 'enregistrer'),
 ('ul', [
  "**{N:Enregistrer}** **ersetzt** das Bild. Alle Objekte in deinem Spiel, die es zeigen, ändern sich sofort.",
  "**{N:Copie}** schreibt ein **neues Bild** daneben (sein Name endet auf „Kopie“) und lässt das alte unberührt. Praktisch für eine Variante: dieselbe Figur mit einem anderen T-Shirt.",
 ]),
 ('p', "Ein kleines Sternchen (*) neben dem Bildnamen zeigt, dass es noch nicht gespeicherte Änderungen gibt. Wenn du in diesem Moment schließt, will das Kreuz ein zweites Mal angetippt werden."),
 ('att', "**{N:Enregistrer}** lässt sich nicht rückgängig machen, sobald das Werkzeug geschlossen ist. Mach im Zweifel zuerst eine **{N:Copie}**."),

 ('h2', "Drei häufige Retuschen", 'exemples'),
 ('ol', [
  "**Einen weißen Hintergrund entfernen**: Werkzeug **{N:Fond}**, tippe auf das Weiß. Bleibt ein heller Saum übrig, stelle die **{N:Tolérance}** etwas höher und versuche es noch einmal, oder arbeite herangezoomt mit dem Werkzeug **{N:Gomme}** nach.",
  "**Einen überflüssigen Strich wegmachen**: Zoome mit zwei Fingern heran, **{N:Pipette}** auf die Farbe daneben, dann **{N:Pinceau}** in kleiner Größe. An einem Rand nimm lieber **{N:Gomme}**.",
  "**Eine Figur, die in ihrem Bild zu klein ist**: Seite **{N:Image}**, **{N:Rogner le vide}**, dann **{N:Enregistrer}**.",
 ]),

 ('h2', "Noch mehr machen", 'plus'),
 ('p', "Dein Bild ist sauber? Erwecke es mit [dem Werkzeug Animation](guide:animation) zum Leben oder verwandle ein Gesicht in ein [animiertes Porträt](guide:portrait)."),
]
