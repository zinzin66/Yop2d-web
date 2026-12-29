TITRE = "Ein Auto zum Fahren in YopNext bauen"
MENU = "Ein Auto bauen (3D)"
SOUS_TITRE = "Anleitung · mit Screenshots"
DESCRIPTION = "Ein 3D-Auto, das in YopNext beschleunigt, bremst, driftet und springt, ganz ohne Knoten: Steuerung, 5 Vorlagen, Einstellungen, dein eigenes 3D-Modell."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext, ab Testversion 282. Die Screenshots sind auf Französisch."
PIED = "YopNext · Ein Auto bauen (3D)"
BLOCS = [

 ('h2', "Das fertige Auto", 'prete'),
 ('ol', [
  "Tippe in einer 3D-Szene auf **{N:+ Ajouter...}**, dann auf **{N:Voiture}**.",
  "Tippe auf **{N:▶  Jouer}**. Es fährt **ohne einen einzigen Knoten**, und die Kamera folgt ihm.",
 ]),
 ('img', 'voiture_1.jpg', "Das Testprojekt: der kleine Laster, seine Steuerung und ein Tacho"),

 ('h2', "Fahren", 'conduire'),
 ('ul', [
  "**{N:Accélérer}**: Es fährt vorwärts. **{N:Freiner}**: Es bremst. Lass den Finger darauf: Es fährt rückwärts.",
  "**<** und **>**: Es lenkt.",
  "**{N:Frein à main}** in einer Kurve: Es driftet.",
  "Am PC: die Pfeiltasten und die Leertaste für die Handbremse.",
 ]),
 ('img', 'voiture_2.jpg', "Eine Kurve mit {N:Frein à main}: Es rutscht und hinterlässt Spuren"),

 ('h2', "Die Einstellungen", 'reglages'),
 ('p', "Wähle das Auto. Tippe in **{N:Réglages}**, Bereich **{N:Comportement}**, auf **{N:Réglages...}**."),
 ('img', 'voiture_3.jpg', "Die Bewegungsart {N:Voiture} und ihre Einstellungen"),
 ('ul', [
  "**{N:Commandes}**: **{N:Flèches et pédales}**, **{N:Joystick et pédales}**, **{N:Joystick seul}** (oben = Gas, unten = Bremse) oder **{N:Pencher l'appareil}**.",
  "**{N:Modèle}**: **{N:Petite voiture}**, **{N:Voiture de course}**, **{N:Tout-terrain}**, **{N:Camion}** oder **{N:Kart}**. Füllt alle sechs Zahlen auf einmal aus.",
  "**{N:Adhérence (%)}**: Je kleiner die Zahl, desto mehr rutscht es.",
  "**{N:Suspension (%)}**: kleine Zahl = weich, es schaukelt. Große Zahl = hart.",
  "**{N:Braquage (°)}**: Je größer die Zahl, desto enger lenkt es.",
  "**{N:Se remet sur ses roues}**: Liegt es auf dem Dach, richtet es sich nach 2 Sekunden von selbst auf.",
 ]),
 ('tip', "Wähle zuerst die Vorlage und ändere dann die Zahlen: Eine neue Vorlage ersetzt sie alle."),

 ('h2', "Mit deinem eigenen 3D-Modell", 'modele'),
 ('ol', [
  "Importiere dein Modell und setze es in die Szene.",
  "Wähle in **{N:Réglages}**, Bereich **{N:Comportement}**, **{N:Voiture}**.",
 ]),
 ('p', "Die Räder drehen sich, wenn sie einzelne Teile sind, deren Name mit `wheel` oder `roue` beginnt. Sonst fährt das Auto trotzdem, aber die Räder stehen still."),

 ('h2', "Ein Auto ohne Spieler", 'seule'),
 ('p', "Stelle **{N:Commandes}** auf **{N:Aucune}**: Das Auto bleibt geparkt. Damit es von selbst fährt, verbinde **{N:Au démarrage}** mit dem Knoten **{N:Avancer}**: 5 = 5 Meter pro Sekunde, also 18 km/h."),

 ('h2', "Geräusch, Staub und Tacho", 'bruit'),
 ('ul', [
  "**{N:Son du moteur...}**: das Motorgeräusch, am Anfang aus. Lies [Motor, Staub und Spuren](guide:objet#moteur).",
  "**{N:Poussière et traces...}**: beim fertigen Auto schon an.",
  "**{N:Compteur de vitesse}**: Füge ihn in deine HUD-Szene ein. Er zeigt das Tempo des Objekts, dem die Kamera folgt.",
 ]),
 ('img', 'voiture_4.jpg', "Es springt von der Rampe"),

 ('h2', "Wenn es nicht klappt", 'souci'),
 ('ul', [
  "**{N:Voiture} steht nicht in der Liste**: Das gibt es nur in einer 3D-Szene.",
  "**Es fährt rückwärts, wenn ich Gas gebe**: Die Vorderseite deines Modells ist auf der falschen Seite. Drehe es in einem 3D-Programm um oder nimm ein anderes.",
  "**Es fährt durch eine Wand**: Stelle die Wand auf **{N:Solide (ne bouge pas)}**.",
  "**Die Kamera folgt ihm nicht**: Wähle es in **{N:Réglages de la scène...}**, Bereich **{N:Caméra}**, bei **{N:Suivre l'objet}**.",
  "**Das Auto eines alten Projekts driftet nicht**: Es ist noch eine Figur. Wähle in **{N:Comportement}** **{N:Voiture}**.",
 ]),

 ('h2', "Wie es weitergeht", 'plus'),
 ('p', "Öffne in **{N:Exemples}** das Online-Projekt „Autotest“: eine Rampe, ein Slalom, Kisten und Bodenwellen. Lies auch [Kamera einer 3D-Szene](guide:camera-3d) und [Verhalten](guide:comportement)."),
]
