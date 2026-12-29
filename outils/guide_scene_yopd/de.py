"""Guide « Réglages de la scène » (YopNext), en allemand. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Die Szeneneinstellungen in YopNext"
MENU = "Szeneneinstellungen"
SOUS_TITRE = "Anleitung · mit Screenshots"
DESCRIPTION = "Das Fenster für die Szeneneinstellungen in YopNext: Bilder pro Sekunde, eine Kamera, die dem Helden folgt, Hintergrund, Himmel, Schwerkraft, Musik und Bildstil, ganz ohne Knoten."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext, ab Testversion 254. Die Screenshots sind auf Englisch."
PIED = "YopNext · Szeneneinstellungen"
BLOCS = [
 ('h2', "Wozu das gut ist", 'but'),
 ('p', "Dieses Fenster regelt, was **die ganze Szene** betrifft und nicht ein einzelnes Objekt: Kamera, Hintergrund, Schwerkraft, Musik, Farben des Bildes."),

 ('h2', "Das Fenster öffnen", 'ouvrir'),
 ('ol', [
  "Tippe rechts im Fenster **{N:Réglages}** oben auf **{N:Réglages de la scène...}**. Der Knopf ist auch da, wenn kein Objekt ausgewählt ist.",
  "Tippe auf einen der 5 Reiter: **{N:Affichage}**, **{N:Caméra}**, **{N:Ambiance}**, **{N:Physique, son}** oder **{N:Image}**.",
 ]),
 ('img', 'scene_1.jpg', "Der Knopf {N:Réglages de la scène...} steht direkt unter dem Namen und dem Tag des Objekts"),
 ('tip', "So **beginnt** die Szene. Ein Knoten kann es später im Spiel ändern, und der Knoten hat Vorrang."),

 ('h2', "{N:Affichage}", 'affichage'),
 ('p', "Achtung: Dieser Reiter gilt für **das ganze Spiel**, die anderen nur für die geöffnete Szene."),
 ('img', 'scene_2.jpg', "Der Reiter {N:Affichage}"),
 ('ul', [
  "**{N:Images par seconde}**: **{N:Maximum}** für das flüssigste Bild, 60 oder 30, um Akku zu sparen.",
  "**{N:Montrer les images par seconde}**: ein kleiner Zähler im Spiel, praktisch, um zu sehen, ob es ruckelt.",
  "**{N:Le joueur peut changer la qualité}**: Im Spiel erscheint ein Zahnrad, und der Spieler wählt selbst.",
  "**{N:Qualité 3D}** (in 3D): Mit **{N:Automatique}** sinkt die Qualität von selbst, wenn das Gerät Mühe hat.",
 ]),

 ('h2', "{N:Caméra}", 'camera'),
 ('p', "Damit die Kamera deinem Helden folgt, wähle ihn bei **{N:Suivre l'objet}** aus. Das ist alles."),
 ('img', 'scene_3.jpg', "Der Reiter {N:Caméra} einer 2D-Szene"),
 ('img', 'scene_6.jpg', "Der Reiter {N:Caméra} einer 3D-Szene"),
 ('ul', [
  "**{N:Vue}** (in 3D): **{N:Comme dans l'éditeur}**, **{N:Derrière lui}**, **{N:Dans ses yeux}** oder **{N:De dessus}**. Dafür musst du zuerst ein Objekt zum Folgen wählen.",
  "**{N:Champ de vision}** (in 3D): Eine große Zahl zeigt mehr Umgebung, eine kleine zoomt heran.",
  "**{N:Distance de vue}** (in 3D): Was weiter weg ist, wird nicht mehr gezeichnet.",
  "**{N:Garder la vue actuelle}** (in 3D): Das Spiel beginnt immer mit der Ansicht, die du gerade im Editor hast.",
 ]),
 ('p', "Alles über die 4 Ansichten steht in [Kamera einer 3D-Szene](guide:camera-3d)."),

 ('h2', "{N:Ambiance}", 'ambiance'),
 ('p', "**In 2D** gibt es nur eine Einstellung: **{N:Fond pendant le jeu}**. Tippe auf **{N:Changer}**, um eine andere Farbe als Schwarz zu nehmen. Du siehst sie, wenn du das Spiel startest."),
 ('p', "**In 3D** wähle zuerst einen Himmel aus den Vorschaubildern: Licht und Nebel passen sich von selbst an. Danach kannst du nachbessern:"),
 ('img', 'scene_7.jpg', "Der Reiter {N:Ambiance} einer 3D-Szene"),
 ('ul', [
  "**{N:Ciel}**: die Farbe des Himmels, wenn du **{N:Couleur unie}** gewählt hast.",
  "**{N:Lumière générale}**: das Licht in schattigen Bereichen.",
  "**{N:Brouillard}**: von **{N:Aucun}** bis dicht.",
  "**{N:Soleil}**: Höhe, Richtung und Stärke. Tief am Horizont wirft sie lange Schatten.",
 ]),

 ('h2', "{N:Physique, son}", 'physique'),
 ('p', "Hier stellst du ein, wie Objekte fallen und was man hört."),
 ('img', 'scene_4.jpg', "Der Reiter {N:Physique, son}"),
 ('ul', [
  "**{N:Gravité}**: Je größer die Zahl, desto schneller fällt alles. 0 = alles schwebt.",
  "**{N:Musique}**: eine Musik aus deinen Assets, **{N:Silence}** oder **{N:Rien ne change}**, um die der vorigen Szene zu behalten.",
  "**{N:Volume}**: die Lautstärke der Musik.",
 ]),

 ('h2', "{N:Image}", 'image'),
 ('p', "Dieser Reiter verändert die Farben des ganzen Bildes, wie im Kino. Beginne mit **{N:Style tout prêt}**, zum Beispiel **{N:Cinéma}** oder **{N:Rêve}**, und verändere danach die Regler, wenn du magst."),
 ('img', 'scene_5.jpg', "Der Reiter {N:Image} und seine erste Seite, {N:Couleurs et netteté}"),
 ('ul', [
  "**{N:Bords lissés}**: Die Ränder der Objekte wirken weniger stufig.",
  "**{N:Exposition}**: Das Bild wird heller oder dunkler.",
  "**{N:Saturation}**: 100 = normal, 0 = schwarz-weiß.",
  "**{N:Température}**: links kalte Farben, rechts warme Farben.",
  "**{N:Lumières et objectif}**: die zweite Seite, mit leuchtenden Lichtern, dunklen Ecken, Körnung und Bewegungsunschärfe (nur im Spiel sichtbar).",
 ]),
 ('tip', "Um alles auf einmal zu entfernen, wähle den Stil **{N:Aucun effet}**."),

 ('h2', "Wenn es nicht klappt", 'souci'),
 ('ul', [
  "**Die Kamera folgt dem Helden nicht**: **{N:Suivre l'objet}** steht noch auf **{N:Aucun}**, oder ein Knoten ändert die Kamera.",
  "**Der Hintergrund bleibt im Spiel schwarz**: Ändere in 2D **{N:Fond pendant le jeu}** im Reiter **{N:Ambiance}**.",
  "**Man hört die Musik nicht**: Prüfe **{N:Musique}** und **{N:Volume}**, dann den Ton des Geräts.",
  "**Das Spiel ruckelt**: Wähle den Stil **{N:Aucun effet}** und stelle in 3D **{N:Qualité 3D}** auf **{N:Basse}**.",
 ]),

 ('h2', "Wie es weitergeht", 'plus'),
 ('p', "Um ein einzelnes Objekt einzustellen, lies [Das Verhalten eines Objekts](guide:comportement). Um eigene Musik zu machen, lies [Musik erstellen](guide:musique)."),
]
