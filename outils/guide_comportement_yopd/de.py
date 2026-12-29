"""Guide « Comportement » (YopNext), en allemand. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Das Verhalten eines Objekts in YopNext"
MENU = "Verhalten"
SOUS_TITRE = "Anleitung · mit Screenshots"
DESCRIPTION = "In YopNext lässt das Verhalten ein Objekt laufen, springen, fallen oder patrouillieren, ganz ohne Knoten. Die 8 Bewegungsarten und alle ihre Einstellungen, mit Screenshots."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext, ab Testversion 254. Die Screenshots sind auf Englisch."
PIED = "YopNext · Verhalten"
BLOCS = [
 ('h2', "Wozu das gut ist", 'but'),
 ('p', "Das **Verhalten** sagt, wie sich ein Objekt im Spiel bewegt: Es blockiert, es fällt, es rennt und springt, es macht seine Runde... Du wählst aus einer Liste, stellst ein paar Zahlen ein, und es funktioniert **ganz ohne Knoten**."),
 ('p', "Die Knoten sind danach für den Rest da: Münzen zählen, ein Leben verlieren, eine Tür öffnen."),

 ('h2', "1. Das Fenster öffnen", 'ouvrir'),
 ('ol', [
  "Tippe in der Szene auf dein Objekt. Rechts öffnet sich das Fenster **{N:Réglages}**.",
  "Scrolle bis zum Teil **{N:Comportement}**. Das Menü zeigt, wie sich das Objekt bewegt: Du kannst es schon hier ändern.",
  "Tippe direkt darunter auf **{N:Réglages...}**: Das große Fenster **{N:Comportement}** öffnet sich.",
 ]),
 ('img', 'comportement_1.jpg', "Das Objekt „pantin 1“ ist ausgewählt. Rechts der Teil {N:Comportement} und sein Knopf {N:Réglages...}"),

 ('h2', "2. Das Fenster lesen", 'fenetre'),
 ('ul', [
  "**{N:Façon de bouger}**: die 8 Möglichkeiten. Ein kurzer Satz darunter erklärt die gewählte.",
  "**{N:Mouvement}**: Geschwindigkeit, Sprung, Entfernung...",
  "**{N:Physique}**: Gewicht, Rückprall, Schwerkraft...",
  "**{N:Il est aussi...}**: zusätzliche Kästchen zum Ankreuzen, zum Beispiel **{N:Une échelle}**.",
 ]),
 ('tip', "Das Fenster zeigt nur die Einstellungen, die zur aktuellen Wahl passen. Es gibt nichts zu bestätigen: Schließe es mit dem Kreuz und tippe zum Testen auf **{N:▶  Jouer}**."),

 ('h2', "Kulisse und fest", 'decor'),
 ('p', "**{N:Décor (traversable)}**: Das Objekt blockiert nichts, man geht davor oder dahinter vorbei. Richtig für einen Hintergrund, eine Wolke, eine Blume."),
 ('p', "**{N:Solide (ne bouge pas)}**: Das Objekt blockiert die anderen und bewegt sich nicht. Richtig für einen Boden, eine Wand, eine feste Kiste."),
 ('img', 'comportement_2.jpg', "Die Art {N:Solide (ne bouge pas)} und ihre drei Kästchen"),
 ('ul', [
  "**{N:Capteur (détecte, sans choc)}**: Man geht hindurch, aber Knoten wie **{N:Quand se touchent}** funktionieren trotzdem. Praktisch für eine Münze oder eine Ziellinie.",
  "**{N:Traversable par dessous}**: Die Figur springt durch die Plattform und landet darauf.",
  "**{N:Une échelle}**: Eine Figur mit **{N:Grimpe aux échelles}** kann daran hochklettern. Nimm für eine Leiter lieber **{N:Décor (traversable)}**: Ein festes Objekt versperrt den Weg.",
 ]),
 ('tip', "Berührt das Objekt andere schon im leeren Raum um die Zeichnung? Stelle seine [Kontaktzone](guide:zone) ein."),

 ('h2', "Fällt", 'tombe'),
 ('p', "Mit **{N:Tombe (gravité)}** fällt das Objekt, rollt, prallt ab und lässt sich schieben: ein Ball, eine Kiste, ein Felsen."),
 ('img', 'comportement_3.jpg', "Die Art {N:Tombe (gravité)}: Alles wird in der Spalte {N:Physique} eingestellt"),
 ('ul', [
  "**{N:Poids (densité)}**: Je größer die Zahl, desto schwerer lässt sich das Objekt schieben. Es fällt nicht schneller.",
  "**{N:Rebond (0 à 1)}**: 0 = kein Rückprall. Für einen Ball probiere `0.8`.",
  "**{N:Frottement (0 = glace)}**: 0 = es rutscht wie auf Eis.",
  "**{N:Gravité (0 = flotte)}**: 1 = normal, 2 = stärker, 0 = es schwebt, eine negative Zahl = es steigt.",
  "**{N:Freinage}** und **{N:Freinage de rotation}**: Je größer die Zahl, desto schneller wird das Objekt langsamer oder hört auf, sich zu drehen.",
  "**{N:Ne tourne pas}**: Das Objekt bleibt aufrecht, es kippt nicht um.",
  "**{N:Objet très rapide (balle)}**: ankreuzen, wenn ein sehr schnell geworfenes Objekt durch Wände geht.",
 ]),

 ('h2', "Plattform-Figur", 'plateforme'),
 ('p', "Mit **{N:Personnage de plateforme}** läuft, springt und klettert dein Held. Die Knöpfe für den Spieler erscheinen im Spiel von selbst auf dem Bildschirm."),
 ('img', 'comportement_4.jpg', "Die Art {N:Personnage de plateforme} und ihre Sprung-Einstellungen"),
 ('ul', [
  "**{N:Commandes}**: **{N:Boutons}** (die Tasten < und >), **{N:Joystick}**, **{N:Pencher}** (durch Neigen des Geräts) oder **{N:Aucune}** (deine Knoten kümmern sich darum).",
  "**{N:Vitesse (m/s)}**: 4 = sie bewegt sich 4 Meter pro Sekunde.",
  "**{N:Hauteur de saut (m)}**: Je größer die Zahl, desto höher springt sie.",
  "**{N:Sauts à la suite}**: 2 = Doppelsprung.",
  "**{N:Grimpe aux échelles}**: Sie klettert an Objekten hoch, bei denen du **{N:Une échelle}** angekreuzt hast, mit dem Joystick nach oben oder mit gehaltenem Sprungknopf.",
  "**{N:L'image se retourne}**: Das Bild schaut in die Laufrichtung. Zeichne es nach rechts gewandt.",
 ]),
 ('tip', "Kurz drücken macht einen kleinen Sprung, lange drücken einen großen."),
 ('att', "Der Boden muss auf **{N:Solide (ne bouge pas)}** stehen. Sonst fällt die Figur einfach hindurch."),

 ('h2', "Figur von oben gesehen", 'dessus'),
 ('p', "Mit **{N:Personnage vu de dessus}** bewegt sich die Figur in alle Richtungen und fällt nicht: ein Abenteuerspiel, ein Labyrinth, ein Raumschiff."),
 ('img', 'comportement_5.jpg', "Die Art {N:Personnage vu de dessus}: Der Joystick ist schon gewählt"),
 ('ul', [
  "**{N:Commandes}**: **{N:Joystick}**, **{N:Pencher}** oder **{N:Aucune}**.",
  "**{N:Directions}**: Mit **{N:4 directions}** verbietest du Diagonalen, oder du lässt nur links und rechts oder nur oben und unten zu.",
 ]),

 ('h2', "Patrouille", 'patrouille'),
 ('p', "Mit **{N:Patrouille}** geht das Objekt von selbst hin und her und dreht an einer Wand um: ein Gegner, eine Wache."),
 ('img', 'comportement_6.jpg', "Die Art {N:Patrouille} und ihre Einstellung {N:Poursuit le héros (m)}"),
 ('ul', [
  "**{N:Départ vers}**: die Seite, zu der es zuerst geht. Nach oben oder unten fliegt es.",
  "**{N:Distance (m)}**: wie weit es geht, von der Stelle aus, an die du es gesetzt hast.",
  "**{N:Pause au bout (s)}**: wie lange es wartet, bevor es zurückgeht.",
  "**{N:Demi-tour au bord du vide}**: Es fällt nicht von seiner Plattform.",
  "**{N:Poursuit le héros (m)}**: Ist der Held näher als diese Entfernung, rennt der Gegner ihm nach. 0 = nie.",
 ]),
 ('att', "Der Gegner verfolgt nur Objekte, die auf **{N:Personnage de plateforme}** stehen, und nur, wenn bei ihnen **{N:Commandes}** nicht auf **{N:Aucune}** steht."),

 ('h2', "Bewegliche Plattform", 'mobile'),
 ('p', "Mit **{N:Plateforme mobile}** fährt das Objekt hin und her und nimmt die Figur mit, die darauf steht. Für einen Aufzug stelle **{N:Départ vers}** auf **{N:Haut}**."),
 ('img', 'comportement_7.jpg', "Die Art {N:Plateforme mobile}: Geschwindigkeit, Richtung, Entfernung und Pause"),
 ('p', "Sie hält nicht an einer Wand an: Sie fährt immer ihre ganze Strecke. Kreuze **{N:Traversable par dessous}** an, wenn der Held von unten aufsteigen können soll."),

 ('h2', "Mit dem Finger gezogen", 'glisse'),
 ('p', "Mit **{N:Glissé au doigt}** nimmt der Spieler das Objekt und bewegt es mit dem Finger. Lässt er es los, fällt es. Für ein Puzzle setze **{N:Gravité (0 = flotte)}** auf 0: Es bleibt, wo man es loslässt."),

 ('h2', "In 3D", '3d'),
 ('p', "Das Fenster ist dasselbe, mit weniger Einstellungen. **{N:Personnage de plateforme}** heißt dort **{N:Personnage (joystick, saut)}**, und **{N:Personnage vu de dessus}** gibt es nicht. Ab Testversion 282 gibt es auch **{N:Voiture}**: Lies [Ein Auto bauen](guide:voiture)."),

 ('h2', "In 3D in ein Haus gehen: die feste Form", 'forme'),
 ('p', "Ab Test 271 sagt die Einstellung **{N:Forme solide}** (Spalte **{N:Physique}**), welche Form die anderen Objekte aufhält. Ein 3D-Modell, das du von **{N:Décor (traversable)}** auf **{N:Solide (ne bouge pas)}** umstellst, bekommt von selbst **{N:Exacte}**. In einem alten Projekt wählst du sie selbst."),
 ('ul', [
  "**{N:Boîte}**: ein unsichtbarer Quader um das Modell. Einfach und schnell, aber man kann nicht hinein.",
  "**{N:Exacte}**: die echte Form des Modells mit ihren Hohlräumen: Man geht durch die Tür hinein und unter dem Bogen durch.",
  "**{N:Simplifiée}**: eine Hülle ohne Hohlräume, leichter: gut für einen Felsen.",
 ]),
 ('img', 'comportement_8.jpg', "Die Tür ist offen: Der Ritter geht zwischen den beiden Häusern durch"),
 ('tip', "Mit **{N:Exacte}** hält ein animiertes Teil dort auf, wo man es sieht: Tür zu, man wird gestoppt; Tür offen, man kommt durch. Schiebt die Tür deine Figur beim Öffnen weg, drehe das Objekt um 180°."),
 ('att', "Ein Objekt mit **{N:Tombe (gravité)}** hat nie Hohlräume, auch nicht mit **{N:Exacte}**: Eine Murmel bleibt nicht in einer fallenden Schüssel."),
 ('tip', "Tipp: Um allen gleichen Objekten dieselben Einstellungen zu geben, tippe oben im Fenster auf **{N:Appliquer aux pareils}** (Testversion 276). Siehe [Bauen mit dem Raster (3D)](guide:grille)."),

 ('h2', "Im Spiel ändern", 'jeu'),
 ('p', "Der Knoten **{N:Changer le comportement}** gibt einem Objekt im laufenden Spiel eine andere Bewegungsart: eine feste Kiste, die plötzlich fällt, eine Wache, die stehen bleibt. Wenn du das Spiel stoppst, ist alles wieder wie vorher."),

 ('h2', "Wenn es nicht klappt", 'souci'),
 ('ul', [
  "**Das Objekt fällt aus dem Bild**: Darunter ist nichts Festes. Stelle den Boden auf **{N:Solide (ne bouge pas)}**.",
  "**Das Objekt fällt durch den Boden**: Schau, ob **{N:Capteur (détecte, sans choc)}** angekreuzt ist, beim Objekt oder beim Boden, und nimm das Häkchen weg.",
  "**Die Figur bewegt sich nicht**: Schau bei **{N:Commandes}** nach, vielleicht steht es auf **{N:Aucune}**, und prüfe, dass die Geschwindigkeit nicht 0 ist.",
  "**Der Gegner verfolgt niemanden**: **{N:Poursuit le héros (m)}** steht auf 0, oder der Held steht nicht auf **{N:Personnage de plateforme}**.",
  "**Die Figur klettert nicht auf die Leiter**: Es braucht zwei Kästchen, **{N:Grimpe aux échelles}** bei der Figur und **{N:Une échelle}** bei der Leiter.",
 ]),

 ('h2', "Wie es weitergeht", 'plus'),
 ('p', "Bewege die Beine deines Helden mit [dem Werkzeug Animation](guide:animation), oder lege deinen fertigen Gegner in [ein Prefab](guide:prefab), um ihn zehnmal einzusetzen."),
]
