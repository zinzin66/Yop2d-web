"""Guide « Les réglages d'un objet » (YopNext), en allemand. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Die Einstellungen eines Objekts in YopNext"
MENU = "Objekteinstellungen"
SOUS_TITRE = "Anleitung · mit Screenshots"
DESCRIPTION = "Das Fenster „Einstellungen“ von YopNext, in 2D und 3D: Platz, Größe, Bild, Farbe und Deckkraft eines Objekts ändern, sein Material, und ihm einen Motorsound geben."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext, ab Testversion 254. Die Screenshots sind auf Englisch."
PIED = "YopNext · Objekteinstellungen"
BLOCS = [
 ('h2', "Wozu das gut ist", 'but'),
 ('p', "Jedes Objekt deiner Szene hat eigene Einstellungen: Name, Platz, Größe, Aussehen, Bewegungsart. Alles steht im Fenster **{N:Réglages}**, rechts."),

 ('h2', "Das Fenster öffnen", 'ouvrir'),
 ('ol', [
  "Tippe auf ein Objekt in der Szene oder auf seinen Namen in der Liste **{N:Objets de la scène}** links.",
  "Wische im Fenster, um den Rest zu sehen. Tippe auf einen gelben Titel, um einen Teil ein- oder auszuklappen.",
 ]),
 ('img', 'objet_1.jpg', "Oben der Name des Objekts. Darunter die Teile {N:Place}, {N:Apparence}, {N:Comportement} und {N:Variables}"),
 ('tip', "Du musst nichts bestätigen: Jede Änderung ist sofort in der Szene zu sehen."),

 ('h2', "Name, Bild und Tag", 'nom'),
 ('ul', [
  "**Der Stift**: den Namen ändern. Die Knoten, die das Objekt benutzen, folgen von selbst.",
  "**Das Bild-Symbol**: ein anderes Bild nehmen, in 3D ein anderes Modell. Das Objekt behält Platz, Einstellungen und Knoten.",
  "**Der Pinsel** (in 2D): das Bild mit dem Werkzeug [Retusche](guide:retouche) verbessern.",
  "**{N:Tag}**: ein Etikett, das Objekte zu einer Gruppe macht, zum Beispiel „Gegner“. Ein einziger Knoten kann dann auf die ganze Gruppe wirken.",
 ]),
 ('img', 'objet_3.jpg', "Das Bild-Symbol leuchtet: Tippe auf ein Bild in der Leiste, es ersetzt das Bild des Objekts"),

 ('h2', "{N:Place}", 'place'),
 ('ul', [
  "**{N:Position}**: wo die Mitte des Objekts ist. X geht von links nach rechts, Y von unten nach oben.",
  "**{N:Largeur, hauteur}**: die Größe. Solange die kleine **Kette** leuchtet, wird das Bild nicht verzerrt. Schalte sie aus, um nur eine Zahl zu ändern.",
  "**{N:Rotation (degrés)}**: Winkel eintippen oder Regler schieben. 90 = eine Vierteldrehung. In 3D neigen zwei weitere Zeilen das Objekt: Lies [Bewegen, drehen, neigen](guide:bandeau).",
  "**Z** (in 2D): wer vorne ist. Die größte Zahl wird vorne gezeichnet; + und − ändern sie um einen Schritt.",
 ]),
 ('tip', "Schneller mit dem Finger: am Objekt ziehen verschiebt es, die Quadrate ändern die Größe, der runde Punkt dreht es. Die Felder sind für genaue Werte da."),

 ('h2', "{N:Apparence}", 'apparence'),
 ('img', 'objet_2.jpg', "Der Teil {N:Apparence} eines Bildes, in 2D"),
 ('ul', [
  "**{N:Visible}**: Haken entfernen, um das Objekt beim Spielstart zu verstecken. Der Knoten **{N:Montrer}** lässt es erscheinen.",
  "**{N:Fixé à l'écran}** (in 2D): Das Objekt bleibt an seinem Platz, auch wenn sich die Kamera bewegt. Gut für einen Punktestand oder einen Knopf.",
  "**{N:Opacité}**: 100 % = normal, 0 % = nicht mehr zu sehen.",
  "**{N:Miroir}** und **{N:Tête en bas}** (in 2D): das Bild umdrehen.",
  "**{N:Animation au repos}**: was das Objekt abspielt, wenn es nichts tut, falls es mehrere Animationen hat.",
  "**{N:Couleur}**: färbt das Bild ein. Bei Weiß behält es seine echten Farben.",
 ]),

 ('h2', "Ein 3D-Objekt", 'trois-d'),
 ('img', 'objet_4.jpg', "Eine 3D-Form: Sie hat Breite, Höhe und Tiefe"),
 ('ul', [
  "**{N:Position}** hat die Felder X und Z. Für die Höhe ziehst du am **grünen Pfeil** in der Szene.",
  "Eine Form (Würfel, Kugel...) hat drei Maße. Ein Modell hat **{N:Taille (%)}**: 200 = doppelt so groß.",
  "**{N:Fait de l'ombre}**: Entferne den Haken bei vielen kleinen Objekten, dann läuft das Spiel flüssiger.",
 ]),

 ('h2', "{N:Matières} (in 3D)", 'matieres'),
 ('p', "Tippe auf die **glänzende Kugel** neben dem Bild-Symbol. Links siehst du das Objekt: Drehe es mit dem Finger und probiere es bei Tag oder bei Nacht."),
 ('img', 'objet_5.jpg', "Die Materialien eines Würfels"),
 ('ul', [
  "**{N:Modèle tout prêt}**: Chrom, Gold, Glas, Gummi... So geht der Anfang am schnellsten.",
  "**{N:Brillance}** und **{N:Métal}**: von matt bis spiegelnd.",
  "**{N:Lumière propre}**: Das Objekt leuchtet auch im Dunkeln. **{N:Transparence}**: Man sieht hindurch.",
  "**{N:Forme simple}** bei einer Form oder **{N:Comme dans le fichier}** bei einem Modell: alles wieder wie vorher.",
 ]),
 ('tip', "Bei einer Form ändert das Material nur dieses Objekt. Bei einem Modell ändert es alle Objekte mit diesem Modell."),

 ('h2', "Motor, Staub und Reifenspuren", 'moteur'),
 ('p', "Tippe im Teil **{N:Comportement}** auf **{N:Son du moteur...}** und wähle einen Motor: Auto, Lastwagen, Motorrad, Kart... Weitere Einstellungen erscheinen. Mit **{N:▶ Écouter}** und **{N:Accélérer}** hörst du ihn sofort."),
 ('img', 'objet_6.jpg', "Das Motorfenster: Der Klang folgt im Spiel der Geschwindigkeit des Objekts"),
 ('p', "In 3D fügt **{N:Poussière et traces...}** Erde, Rauch oder Schnee unter den Rädern und Spuren am Boden hinzu. **{N:Faire déraper}** zeigt das Ergebnis, ohne das Spiel zu starten."),
 ('img', 'objet_7.jpg', "Die Auswahl des Staubs"),
 ('p', "Die anderen Einstellungen dieses Teils stehen in der Anleitung [Verhalten](guide:comportement)."),

 ('h2', "Einen Fehler rückgängig machen", 'annuler'),
 ('p', "Oben am Bildschirm, neben den Reitern, gibt es zwei Pfeile: **↶** macht den letzten Schritt rückgängig, **↷** stellt ihn wieder her (ab Testversion 259). Sie funktionieren auf den Seiten **{N:Scène}** und **{N:Nœuds}**, bei Variablen und bei Geschichten, bis zu 60 Mal hintereinander."),
 ('p', "Jedes Werkzeug (Musik, Animation, Partikel…) hat seine eigenen Pfeile. Eine gelöschte Datei (Bild, Ton…) kommt nicht zurück."),

 ('h2', "Wenn es nicht klappt", 'souci'),
 ('ul', [
  "**Das Objekt ist unsichtbar**: Prüfe, ob **{N:Visible}** angehakt ist und ob **{N:Opacité}** nicht auf 0 % steht.",
  "**Ein anderes Objekt verdeckt es**: Gib ihm in 2D ein größeres **Z**.",
  "**Das Bild ist verzerrt**: Schalte die Kette ein, bevor du die Größe änderst.",
  "**Die Farbe stimmt nicht**: Ein Bild wird eingefärbt. Wähle Weiß, um seine Farben zurückzubekommen.",
  "**Der Winkel ändert sich im Spiel nicht**: Es ist der Startwinkel. Damit sich das Objekt dreht, nimm den Knoten **{N:Tourner}**.",
 ]),

 ('h2', "Weiter geht's", 'plus'),
 ('p', "Um einem Objekt Leben oder Punkte zu geben, lies [Variablen](guide:variables). Um die ganze Szene einzustellen, lies [Die Einstellungen der Szene](guide:scene)."),
]
