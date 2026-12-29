"""Guide « Boutons et interface » (YopNext), en allemand. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Buttons, Schieberegler und Balken: die Oberfläche in YopNext"
MENU = "Buttons und Oberfläche"
SOUS_TITRE = "Anleitung · mit Screenshots"
DESCRIPTION = "Oberflächen-Elemente in YopNext platzieren und einstellen: Button mit Text, Schieberegler, Schalter, Fortschrittsbalken, ihre Farbe und ihr Stil, mit Screenshots."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext, ab Testversion 254."
PIED = "YopNext · Buttons und Oberfläche"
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
 ('tip', "Auch der Joystick und der Aktionsknopf haben **{N:Style...}** (ab Testversion 260): Farben, Bild für Sockel und Kugel, Text und Bild des Buttons."),

 ('h2', "Den Joystick und die Buttons des Spielers ändern", 'hud'),
 ('p', "YopNext zeigt von selbst einen Joystick und einen Sprung-Button. Für deine eigenen mach ein **HUD**: eine Szene, die über dem Spiel liegt."),
 ('img', 'interface_5.jpg', "Ein Joystick und zwei Buttons in unseren Farben, über einem 3D-Spiel"),
 ('ol', [
  "Erstelle eine **2D-Szene** (auch wenn dein Spiel in 3D ist) und nenne sie `HUD`.",
  "Füge **{N:Joystick}** und ein- oder mehrmals **{N:Bouton d'action}** hinzu. Stell sie hin, wo du willst.",
  "Wähle für jeden Button seine Aufgabe bei **{N:Ce bouton fait}**: **{N:Saut}**, **{N:Action}**...",
  "Tippe auf **{N:Style...}**, um Farben, Bilder und Text zu ändern.",
  "Füge in der Spielszene diese zwei Knoten hinzu:",
 ]),
 ('img', 'prendre/{langue}/hud.png', "Das HUD öffnet sich mit dem Spiel"),
 ('p', "Joystick und Button von YopNext verschwinden: Deine ersetzen sie. Der Knoten **{N:Bouton appuyé}**, auf **{N:Action}** gestellt, startet, was du willst. Beispiel: [Ein Objekt aufheben und werfen](guide:prendre)."),
 ('tip', "Setz auch die Punkte oder den Lebensbalken in dieses HUD: Sie bleiben auf dem Bildschirm."),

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
  "**Kein Button für den Stil**: Die Szene ist in 3D.",
 ]),

 ('h2', "Weiter geht's", 'plus'),
 ('p', "Für Platz, Größe und Deckkraft lies [Objekteinstellungen](guide:objet). Um Punkte oder eine Auswahl zu merken, lies [Variablen](guide:variables)."),
]
