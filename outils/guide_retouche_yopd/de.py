"""Guide « Retoucher une image » (YopNext), en allemand (mêmes blocs que fr.py)."""
TITRE = "Ein Bild in YopNext retuschieren"
MENU = "Retusche"
SOUS_TITRE = "Anleitung · mit Bildschirmfotos"
DESCRIPTION = "In YopNext behebt das Werkzeug Retusche kleine Fehler in einem Bild, ohne die Engine zu verlassen: einen überflüssigen Strich wegradieren, einen Hintergrund durchsichtig machen, ein Detail übermalen, zuschneiden, spiegeln, aufhellen. Du kannst darin auch Pixel-Art zeichnen, Bild für Bild."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext ab Testversion 279. Die Bildschirmfotos sind auf Französisch."
PIED = "YopNext · das Werkzeug Retusche"
BLOCS = [
 ('h2', "Wozu das gut ist", 'but'),
 ('p', "Ein importiertes Bild hat oft einen **kleinen Fehler**: einen überflüssigen Strich, einen weißen Hintergrund, der die Kulisse verdeckt, leeren Rand um die Figur, zu dunkle Farben. Das Werkzeug **{N:Retouche}** behebt ihn **direkt in YopNext**, mit dem Finger, ganz ohne Zeichenprogramm."),
 ('img', 'retouche_1.jpg', "Das Werkzeug {N:Retouche}: links das Bild, darauf die Leiste mit den 8 Werkzeugen, rechts die Einstellungen"),
 ('tip', "Das graue Schachbrettmuster hinter dem Bild gehört nicht zum Bild: Es zeigt, was **durchsichtig** ist. Im Spiel sieht man an dieser Stelle die Kulisse."),

 ('h2', "1. Ein Bild öffnen", 'ouvrir'),
 ('p', "Es gibt drei Wege, nimm den, der dir am besten passt:"),
 ('ul', [
  "**Aus der Szene**: Tippe auf ein Objekt, das eines deiner Bilder zeigt, und dann auf das **Pinsel-Symbol** unter seinem Namen, im Einstellungsfenster des Objekts.",
  "**Aus den {N:Assets}**: Öffne den Ordner **{N:Images}**, tippe auf ein Bild und dann auf **{N:Modifier}**.",
  "**Aus dem Menü {N:Outils}**: Tippe auf **{N:Retouche...}**. Wenn kein Bildobjekt ausgewählt ist, erscheinen Vorschaubilder: Tippe auf das Bild, das du retuschieren willst.",
 ]),
 ('p', "Um zu einem anderen Bild zu wechseln, ohne das Werkzeug zu schließen, tippe oben rechts auf das **Ordner-Symbol**. Das **Blatt mit einem +** gleich daneben beginnt eine neue Zeichnung."),
 ('att', "Du retuschierst die Bilder **deines Projekts** (die du importiert hast). Ein sehr großes Bild wird auf 2048 Pixel Seitenlänge verkleinert."),

 ('h2', "2. Verschieben und zoomen", 'zoom'),
 ('ul', [
  "**Zwei Finger** auseinander- oder zusammenziehen: hinein- und herauszoomen, mit jedem Werkzeug.",
  "Das Werkzeug **{N:Main}**: Ein Finger verschiebt das Bild, es wird nichts gezeichnet. Praktisch, um dich gefahrlos umzusehen.",
  "Die Schaltfläche mit dem Rahmen (rechts neben den beiden Pfeilen): wieder **das ganze Bild** sehen.",
 ]),
 ('img', 'retouche_3.jpg', "Ganz aus der Nähe siehst du jeden Pixel des Bildes: ideal, um einen Rand zu säubern"),
 ('tip', "Die Werkzeugleiste ist dir im Weg? Fasse sie an ihrem **Griff mit den drei Strichen** links an und lege sie woanders hin."),

 ('h2', "3. Die acht Werkzeuge", 'outils'),
 ('ul', [
  "**{N:Main}**: das Bild verschieben.",
  "**{N:Pinceau}**: mit der gewählten Farbe malen.",
  "**{N:Gomme}**: radieren. Was du wegradierst, wird durchsichtig.",
  "**{N:Formes}**: eine **Linie**, ein **Rechteck** oder einen **Kreis** zeichnen. Wähle die Form oben im Fenster, ziehe mit dem Finger und lass los. **{N:Contour}**: nur der Rand. **{N:Plein}**: ganz ausgefüllt.",
  "**{N:Pipette}**: Tippe auf das Bild, um **seine Farbe aufzunehmen**; das vorherige Werkzeug kommt von allein zurück.",
  "**{N:Pot}**: Tippe auf eine Fläche, sie füllt sich mit der Farbe.",
  "**{N:Fond}**: Tippe auf den Hintergrund, er wird **durchsichtig**. Das ist das richtige Werkzeug, um einen weißen Hintergrund zu entfernen.",
  "**{N:Sélection}**: Ziehe mit dem Finger einen Rahmen auf, dann **{N:Rogner}** (nur den Rahmen behalten), **{N:Effacer}** oder **{N:Remplir}**. **{N:Tout}** nimmt das ganze Bild. **{N:Copier}** oder **{N:Couper}**, dann **{N:Coller}**: Ziehe das Stück an die gewünschte Stelle, auch in ein anderes Bild, und tippe daneben, um es abzulegen.",
 ]),
 ('img', 'retouche_7.jpg', "Das Werkzeug {N:Formes}: Die Form ist schon beim Ziehen zu sehen, ihre Größe steht rechts (hier 12 × 12)"),
 ('p', "Unter den oberen Schaltflächen, rechts, zeigt die Seite **{N:Outil}** nur die Einstellungen, die für das gewählte Werkzeug wichtig sind:"),
 ('ul', [
  "**{N:Couleur}**: Tippe auf die Schaltfläche, um das Farbfenster zu öffnen, tippe auf eine fertige Farbe oder schreibe einen Code wie `#F5D94A`. Am einfachsten für eine Retusche: die **{N:Pipette}**, sie nimmt die Farbe direkt neben dem Fehler auf.",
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

 ('p', "Um **eine Farbe überall zu ändern**, ohne neu zu malen, tippe auf **{N:Remplacer une couleur...}**:"),
 ('img', 'retouche_8.jpg', "Das Rot des Herzens wird gleich weiß, in einem Bild oder in der ganzen Animation"),
 ('ol', [
  "**{N:Cette couleur}**: Tippe in der Zeichnung auf die Farbe, die du ändern willst.",
  "**{N:devient}**: Tippe auf ein Farbfeld oder auf eine andere Farbe der Zeichnung. Tippe noch einmal auf das Feld, um das Farbfenster zu öffnen.",
  "**{N:Cette image}** ändert die geöffnete Zeichnung. Bei einer Animation ändert die Schaltfläche daneben **alle Bilder** auf einmal und speichert sie sofort.",
 ]),
 ('tip', "Gefällt dir das Ergebnis nicht? Tippe nur einmal auf den Pfeil nach links, und alles ist wieder da, sogar bei einer ganzen Animation."),

 ('h2', "5. Gefahrlos Fehler machen", 'annuler'),
 ('p', "Der **Pfeil nach links** macht die letzte Aktion rückgängig, der **Pfeil nach rechts** wiederholt sie. Du kannst bis zu 30 Aktionen zurückgehen."),
 ('tip', "Solange du nicht auf **{N:Enregistrer}** getippt hast, hat sich dein Originalbild nicht verändert."),

 ('h2', "6. Speichern oder eine Kopie machen", 'enregistrer'),
 ('ul', [
  "**{N:Enregistrer}** **ersetzt** das Bild. Alle Objekte in deinem Spiel, die es zeigen, ändern sich sofort.",
  "**{N:Dupliquer}** schreibt ein **neues Bild** daneben (sein Name endet auf „Kopie“) und lässt das alte unberührt. Praktisch für eine Variante: dieselbe Figur mit einem anderen T-Shirt.",
 ]),
 ('p', "Ein kleines Sternchen (*) neben dem Bildnamen zeigt, dass es noch nicht gespeicherte Änderungen gibt. Wenn du in diesem Moment schließt, will das Kreuz ein zweites Mal angetippt werden."),
 ('att', "**{N:Enregistrer}** lässt sich nicht rückgängig machen, sobald das Werkzeug geschlossen ist. Tippe im Zweifel zuerst auf **{N:Dupliquer}**."),

 ('h2', "7. Pixel-Art zeichnen", 'pixel'),
 ('p', "Tippe auf **{N:Outils}**, dann auf **{N:Pixel art...}**. Es ist dasselbe Werkzeug, schon eingestellt zum Zeichnen **Punkt für Punkt**. Wähle **{N:Nouveau dessin}** oder **{N:Nouvelle animation}** mit 16, 32 oder 64 Pixeln Seitenlänge."),
 ('img', 'retouche_4.jpg', "{N:Pixel art...}: die Größe der Zeichnung wählen oder ein Bild des Projekts öffnen"),
 ('ul', [
  "**{N:Pixel art}**: ein eckiger Pinsel ohne Unschärfe. Er schaltet sich bei einem kleinen Bild (höchstens 64 Pixel Seitenlänge) von allein ein.",
  "**{N:Grille}**: jedes Kästchen der Zeichnung sehen.",
  "**{N:Miroir}**: Was du zeichnest, entsteht auch auf der anderen Seite. **↔**: links und rechts. **↕**: oben und unten. **+**: beides.",
  "**{N:Pixels nets}**: Im Spiel behält das vergrößerte Bild seine scharfen Quadrate, statt unscharf zu werden. Bei einer neuen Zeichnung ist das schon eingeschaltet.",
 ]),
 ('tip', "Fang klein an: 16 × 16 für eine Münze oder ein Herz, 32 × 32 für eine Figur."),
 ('att', "Eine neue Zeichnung gibt es in deinem Projekt erst nach **{N:Enregistrer}**. Du findest sie in **{N:Assets}**, Ordner **{N:Images}**."),

 ('h2', "8. Eine Animation machen", 'animer'),
 ('p', "Links zeigt die Leiste **{N:Images}** die Bilder der Animation von oben nach unten. Bei einer einzelnen Zeichnung tippe auf die Lasche, um sie zu öffnen, dann auf **+**, und gib zwei Namen ein: die Figur und die Animation. Eine Animation namens „walk“ oder „jump“ wird im richtigen Moment von allein abgespielt."),
 ('img', 'retouche_5.jpg', "Links die Leiste {N:Images}. Das vorherige Bild scheint hinter der Zeichnung durch"),
 ('ul', [
  "Tippe auf ein Vorschaubild, um dieses Bild zu zeichnen. Das Bild, das du verlässt, wird **von allein gespeichert**.",
  "**+**: eine Kopie des Bildes direkt dahinter einfügen. Ändere die Zeichnung ein wenig und mach so weiter.",
  "**Halte den Finger** auf ein Vorschaubild, um es zu verschieben.",
  "**▶**: die Animation ansehen. Die **zwei Quadrate**: das vorherige Bild durchscheinen lassen, um das nächste gut zu platzieren.",
  "**•••**: **{N:Copier}**, **{N:Coller}**, **{N:Image vide}**, **{N:Supprimer}**, das **{N:Vitesse}** und **{N:Poser dans la scène}**.",
 ]),

 ('h2', "9. Eine Farbpalette benutzen", 'palette'),
 ('p', "Gute Pixel-Art kommt oft mit **wenigen Farben** aus. Tippe auf das **Paletten-Symbol** neben dem Farbcode."),
 ('img', 'retouche_6.jpg', "Das kleine Palettenfenster"),
 ('ul', [
  "**{N:Fichier...}**: eine Palette als `.hex`, `.gpl`, `.pal` oder `.txt` importieren. Die Website [Lospec](https://lospec.com/palette-list) bietet viele an.",
  "**{N:Depuis l'image}**: eine Palette aus den Farben der Zeichnung machen.",
  "**{N:+ Ma couleur}** und **{N:Enlever}**: die gewählte Farbe hinzufügen oder eine herausnehmen.",
  "**{N:Mettre l'image dans ces couleurs}**: Jeder Pixel bekommt die ähnlichste Farbe der Palette. Der Pfeil nach links macht es rückgängig.",
 ]),

 ('h2', "10. Auf Ebenen zeichnen", 'calques'),
 ('p', "Eine **Ebene** ist ein durchsichtiges Blatt, das auf deiner Zeichnung liegt. Lege den Körper auf ein Blatt und die Augen auf ein anderes: So kannst du die Augen neu malen, ohne den Körper zu beschädigen. Tippe auf das **Symbol mit den gestapelten Blättern** neben **{N:Image}**."),
 ('img', 'retouche_9.jpg', "Drei Ebenen: der Körper, die Augen und die Krone. Gezeichnet wird auf der blauen"),
 ('ul', [
  "**+**: ein leeres Blatt obendrauf hinzufügen. Du zeichnest sofort darauf. Ein Bild hat höchstens 16 Ebenen, weniger, wenn es sehr groß ist.",
  "**Tippe auf eine Ebene**, um darauf zu zeichnen. Tippe noch einmal darauf, um ihren Namen zu ändern.",
  "**Das Auge**: die Ebene verbergen oder zeigen. Auf einer verborgenen Ebene kann man nicht zeichnen.",
  "**Die Knöpfe unten**, von links nach rechts: hinzufügen, duplizieren, nach oben, nach unten, mit der Ebene darunter **vereinen**, löschen.",
  "**{N:Opacité}**: die ganze Ebene mehr oder weniger durchsichtig machen.",
 ]),
 ('p', "Auf der Seite **{N:Image}** ändern **{N:Miroir}**, **{N:Tourner}**, **{N:Rogner le vide}** und **{N:Remplacer une couleur...}** **alle Ebenen**. **{N:Clarté}**, **{N:Contraste}** und **{N:Saturation}** ändern nur die gewählte Ebene."),
 ('tip', "In einer Animation hat jedes Bild seine eigenen Ebenen. Das **+** der Leiste **{N:Images}** kopiert das Bild mit seinen Ebenen: Du musst nur noch bewegen, was sich ändert."),
 ('p', "Im Spiel sieht man **ein einziges Bild**: die vereinten Ebenen, ohne die verborgenen. Tippe auf **{N:Enregistrer}**: Deine Ebenen werden getrennt aufbewahrt, und du findest sie wieder, wenn du das Bild erneut öffnest."),

 ('h2', "Drei häufige Retuschen", 'exemples'),
 ('ol', [
  "**Einen weißen Hintergrund entfernen**: Werkzeug **{N:Fond}**, tippe auf das Weiß. Bleibt ein heller Saum übrig, stelle die **{N:Tolérance}** etwas höher und versuche es noch einmal, oder arbeite herangezoomt mit dem Werkzeug **{N:Gomme}** nach.",
  "**Einen überflüssigen Strich wegmachen**: Zoome mit zwei Fingern heran, **{N:Pipette}** auf die Farbe daneben, dann **{N:Pinceau}** in kleiner Größe. An einem Rand nimm lieber **{N:Gomme}**.",
  "**Eine Figur, die in ihrem Bild zu klein ist**: Seite **{N:Image}**, **{N:Rogner le vide}**, dann **{N:Enregistrer}**.",
 ]),

 ('h2', "Noch mehr machen", 'plus'),
 ('p', "Dein Bild ist sauber? Erwecke es mit [dem Werkzeug Animation](guide:animation) zum Leben oder verwandle ein Gesicht in ein [animiertes Porträt](guide:portrait)."),
]
