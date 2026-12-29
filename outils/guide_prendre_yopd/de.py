"""Guide « Prendre, tenir et lancer un objet » (YopNext), langue : de. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Ein Objekt aufheben, halten und werfen in YopNext"
MENU = "Ein Objekt aufheben und werfen"
SOUS_TITRE = "Anleitung · mit Screenshots"
DESCRIPTION = "Ein Objekt aufheben, in der Hand halten und im Bogen werfen in YopNext, in 2D, in 3D und in der Ich-Perspektive, mit Bildern der Knoten."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext, ab Testversion 280."
PIED = "YopNext · Ein Objekt aufheben und werfen"
BLOCS = [
 ('p', "Der Held berührt einen Ball: Er hebt ihn auf. Der Spieler tippt auf einen Button: Der Ball fliegt los. In 2D und in 3D geht es gleich."),
 ('img', 'prendre_1.jpg', "In 2D: der Ball in der Hand, dann geworfen"),

 ('h2', "Die Objekte vorbereiten", 'objets'),
 ('p', "Der Trick: Wir nehmen **drei Bälle**, und der Spieler glaubt, es gibt nur einen."),
 ('ul', [
  "**ball**: der Ball zum Aufheben. Schreib `ball` in sein Feld **{N:Tag}**.",
  "**held ball**: Stell ihn dorthin, wo der Held ihn halten soll, direkt neben ihn.",
  "**ball to throw**: Leg ihn auf den Boden, weit weg vom Spiel. Wähle bei **{N:Comportement}** **{N:Tombe (gravité)}**. Gib ihm keinen Tag.",
 ]),
 ('p', "Erstelle auch eine [Variable](guide:variables) `holding`, die bei `0` beginnt. `0` = die Hand ist leer, `1` = der Held hält den Ball."),
 ('p', "Beim Spielstart hängt sich der gehaltene Ball an den Helden und wird versteckt:"),
 ('img', 'prendre/{langue}/debut.png', "Der Ball folgt dem Helden überallhin"),

 ('h2', "Aufheben", 'ramasser'),
 ('p', "Der Held berührt den Ball: Er verschwindet, und der in seiner Hand erscheint."),
 ('img', 'prendre/{langue}/ramasser.png', "**{N:Si variable}**: Er nimmt nichts, wenn seine Hand schon voll ist"),
 ('p', "Wähle bei **{N:Détruire}** **{N:L'objet concerné}**: Das ist der berührte Ball. So kannst du mehrere Bälle mit demselben Tag hinlegen."),

 ('h2', "In 2D werfen", 'lancer-2d'),
 ('img', 'prendre/{langue}/lancer_2d.png', "Eine Kopie des Balls fliegt vor dem Helden los und steigt ein wenig"),
 ('ul', [
  "**{N:Bouton appuyé}**: YopNext zeigt den Button **{N:Action}** von selbst auf dem Bildschirm. Um ihn zu ändern, lies [Buttons und Oberfläche](guide:interface#hud).",
  "**{N:Tirer}**: Je höher die Geschwindigkeit, desto weiter fliegt der Ball.",
  "**{N:Pousser (angle, force)}**: `90` = nach oben. Je größer die Kraft, desto höher steigt der Ball. Für einen geraden Wurf entferne diesen Knoten.",
  "**{N:Attendre}**, dann **{N:Donner un tag}**: Nach einer halben Sekunde kann man den Ball wieder aufheben.",
 ]),

 ('h2', "In 3D werfen", 'lancer-3d'),
 ('p', "Es ist dieselbe Kette, mit zwei anderen Knoten:"),
 ('img', 'prendre/{langue}/lancer_3d.png', "Die Kopie erscheint in der Hand, dann wird sie geworfen"),
 ('ul', [
  "**{N:Faire apparaître}**: Die Kopie startet beim gehaltenen Ball.",
  "**{N:Régler la vitesse (3D)}**: **{N:Devant}** = die Weite, **{N:Vers le haut}** = der Bogen. Für einen geraden Wurf setze nach oben `0` oder `1`.",
 ]),
 ('att', "Gib dem gehaltenen Ball in 3D dieselbe **{N:Rotation (degrés)}** wie dem Helden. Sonst fliegt der Ball zur Seite oder nach hinten."),

 ('h2', "Das Objekt in der Ich-Perspektive sehen", 'yeux'),
 ('p', "Folge in [Szeneneinstellungen, Tab Kamera](guide:camera-3d#vues) deinem Helden und wähle die Ansicht **{N:Dans ses yeux}**."),
 ('img', 'prendre_2.jpg', "In 3D, durch die Augen des Helden: der Ball in der Hand, dann geworfen"),
 ('p', "Stell danach den gehaltenen Ball ein. So sieht er während des ganzen Spiels aus:"),
 ('ul', [
  "**{N:Position}**: Stell ihn vor den Helden, ein wenig zur Seite. Für die Höhe zieh am grünen Pfeil.",
  "**{N:Rotation (degrés)}**: Dreh ihn. Zum Neigen lies [Bewegen, drehen, neigen](guide:bandeau).",
  "**{N:Taille (%)}** für ein Modell, oder die drei Größen für eine Form.",
 ]),
 ('tip', "Starte das Spiel, um es zu sehen, und korrigiere dann. Bei einer Figur muss das Objekt oft recht weit vor ihr stehen, etwa 3 Meter: Näher dran sieht die Kamera es nicht."),
 ('p', "Soll dein Objekt anders gedreht sein als der Held, zum Beispiel ein Schwert? Füge einen kleinen Würfel hinzu, gedreht wie der Held. Häng auch ihn beim Spielstart an und versteck ihn. Wähle dann diesen Würfel bei **{N:Faire apparaître}**, statt des gehaltenen Balls."),

 ('h2', "Den Körper des Helden verstecken", 'corps'),
 ('p', "Mit der Ansicht **{N:Dans ses yeux}** sieht man den Körper normalerweise nicht. Stört er trotzdem, mach ihn durchsichtig:"),
 ('img', 'prendre/{langue}/corps.png', "Der Held ist unsichtbar, kann aber noch etwas aufheben"),
 ('p', "Um auch seinen Schatten zu entfernen, schalte **{N:Fait de l'ombre}** in seinen Einstellungen aus."),
 ('att', "Benutze **{N:Cacher}** nicht für den Helden: Ein verstecktes Objekt berührt nichts mehr, er könnte also nichts mehr aufheben."),

 ('h2', "Wenn es nicht klappt", 'souci'),
 ('ul', [
  "**Er hebt nichts auf**: Prüfe, ob der Tag beim Ball und im Knoten gleich geschrieben ist.",
  "**Er nimmt den Ball sofort nach dem Wurf wieder**: Der Ball zum Werfen darf keinen Tag haben, und du brauchst den Knoten **{N:Attendre}**.",
  "**Der Ball bleibt in der Luft**: Gib dem Ball zum Werfen das Verhalten **{N:Tombe (gravité)}**.",
  "**Man sieht den gehaltenen Ball nicht**: Stell ihn etwas weiter vor den Helden.",
 ]),
]
