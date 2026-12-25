"""Guide « Boutons et interface » (YopD), en allemand. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Buttons, Schieberegler und Balken: die Oberfläche in YopD"
MENU = "Buttons und Oberfläche"
SOUS_TITRE = "Anleitung · mit Screenshots"
DESCRIPTION = "Oberflächen-Elemente in YopD platzieren und einstellen: Button mit Text, Schieberegler, Schalter, Fortschrittsbalken, ihre Farbe und ihr Stil, mit Screenshots."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopD, ab Testversion 254."
PIED = "YopD · Buttons und Oberfläche"
BLOCS = [
 ('h2', "Wozu das gut ist", 'but'),
 ('p', "Oberflächen-Elemente sind das, was der Spieler auf dem Bildschirm antippt oder liest: ein Button, ein Schieberegler, ein Lebensbalken, ein Zähler."),

 ('h2', "Ein Element platzieren", 'poser'),
 ('ol', [
  "Tippe in einer 2D-Szene auf **{N:+ Ajouter}**.",
  "Wähle ein Element, zum Beispiel **{N:Bouton avec texte}**, **{N:Curseur}**, **{N:Interrupteur}**, **{N:Case à cocher}** oder **{N:Barre de progression}**.",
  "Zieh es an seinen Platz und stell es rechts im Fenster **{N:Réglages}** ein.",
 ]),
 ('tip', "Wenn sich die Kamera in deinem Spiel bewegt, kreuze **{N:Fixé à l'écran}** an: Das Element bleibt an seinem Platz auf dem Bildschirm."),

 ('h2', "Einen Button einstellen", 'bouton'),
 ('img', 'interface_1.jpg', "Die Einstellungen eines Buttons im Teil {N:Apparence}"),
 ('ul', [
  "**{N:Le texte}**: was darauf steht. Der Button **{N:Modifier le texte...}** öffnet das große Fenster, erklärt in [Text](guide:texte).",
  "**{N:Bouton ON / OFF}**: bei Ja bleibt der Button gedrückt, wie ein Schalter.",
  "**{N:Couleur}**: die Farbe des Buttons.",
 ]),

 ('h2', "Den Stil ändern", 'style'),
 ('p', "Unter der Farbe öffnet der Button **{N:Style...}** ein kleines Fenster."),
 ('img', 'interface_2.jpg', "Das Stilfenster eines Buttons"),
 ('ul', [
  "**{N:Couleur du texte}**: **{N:Auto}** wählt von selbst helle oder dunkle Buchstaben.",
  "**{N:Police}**: die Schrift des Textes.",
  "**{N:Couleur du cadre}**: eine Linie um den Button. Bei Dicke 0 gibt es keine Linie.",
  "**Abgerundete Ecken**: von eckig bis ganz rund.",
  "**{N:Image}**: ein Bild im Button, neben dem Text, darüber oder allein.",
 ]),
 ('p', "**{N:Style de départ}** stellt alles wie am Anfang ein."),
 ('p', "Ab Testversion 260 haben auch die anderen Elemente ihren Button **{N:Style...}**, mit eigenen Einstellungen:"),
 ('ul', [
  "**{N:Barre de progression}**: Rahmen, runde Ecken und **{N:Image}**: Der Balken wird zu deinem Bild, das nach und nach sichtbar wird.",
  "**{N:Interrupteur}** und **{N:Curseur}**: Rahmen, runde Ecken, **{N:Couleur de la piste}** und **{N:Couleur du rond}**.",
  "**{N:Case à cocher}**: Rahmen, runde Ecken und **{N:Couleur du signe}**.",
  "**{N:Étoiles}**: **{N:Étoiles vides}** und **{N:Image}**, um den Stern durch deine Zeichnung zu ersetzen.",
  "**{N:Joystick}**: **{N:Couleur de la boule}**, **{N:Image du socle}** und **{N:Image de la boule}**.",
  "**{N:Bouton d'action}**: Textfarbe, Schrift, Rahmen, **{N:Texte (vide = auto)}** und Bild.",
 ]),

 ('h2', "Ein Schieberegler oder ein Balken", 'curseur'),
 ('p', "**{N:Départ, min, max}**: der Wert am Spielanfang, der kleinste und der größte."),
 ('img', 'interface_3.jpg', "Ein Schieberegler, der bei 25 beginnt, zwischen 0 und 100"),

 ('h2', "Eine Farbe wählen", 'couleur'),
 ('p', "Nimm eine fertige Farbe, zieh den Finger durch das große Quadrat oder schreib ihren Code. Die Pipette nimmt eine Farbe aus der Szene."),
 ('img', 'interface_4.jpg', "Die Farbauswahl, geöffnet über {N:Couleur}"),

 ('h2', "Mit Knoten verbinden", 'noeuds'),
 ('ul', [
  "**{N:Au clic sur un objet}**: Der Spieler tippt auf einen Button.",
  "**{N:Quand un élément d'interface change}**: Der Spieler hat einen Schalter, ein Kontrollkästchen oder einen Schieberegler geändert.",
  "**{N:Valeur d'un objet}**, eingestellt auf **{N:Progression}**: den Wert eines Schiebereglers oder Balkens lesen.",
  "**{N:Modifier la progression}**: einen Balken füllen oder leeren.",
 ]),

 ('h2', "Wenn es nicht klappt", 'souci'),
 ('ul', [
  "**Der Button macht nichts**: Er braucht einen Knoten **{N:Au clic sur un objet}**.",
  "**Der Button ist verdeckt**: Gib ihm ein größeres **Z**.",
  "**Kein Button für den Stil**: Aktualisiere YopD (Testversion 260 oder neuer). In einer 3D-Szene gibt es ihn nicht.",
 ]),

 ('h2', "Weiter geht's", 'plus'),
 ('p', "Für Platz, Größe und Deckkraft lies [Objekteinstellungen](guide:objet). Um Punkte oder eine Auswahl zu merken, lies [Variablen](guide:variables)."),
]
