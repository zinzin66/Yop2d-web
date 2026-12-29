"""Guide « Animer un modèle 3D » (YopNext), langue : de. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Ein 3D-Modell in YopNext animieren"
MENU = "3D-Animation"
SOUS_TITRE = "Anleitung · mit Screenshots"
DESCRIPTION = "Eine Truhe öffnen, einen Roboter winken lassen, die Arme einer Figur bewegen: Das Werkzeug 3D-Animation von YopNext animiert ein 3D-Modell mit dem Finger, ohne weitere Programme."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext, ab Testversion 267. Die Screenshots sind auf Französisch."
PIED = "YopNext · 3D-Animation"
BLOCS = [
 ('h2', "Wozu das gut ist", 'but'),
 ('p', "Ein 3D-Modell kommt oft ohne Bewegung. Mit dem Werkzeug **{N:Animation 3D}** bringst du es direkt in YopNext in Bewegung. Es gibt 3 Wege:"),
 ('ul', [
  "**{N:Pièces}**: ein Teil des Modells bewegen, zum Beispiel den Deckel einer Truhe, eine Tür oder ein Rad.",
  "**{N:Squelette}**: Arme, Beine oder Kopf einer Figur beugen, die schon Knochen hat.",
  "**{N:Prêter une animation}**: die Bewegung einer Figur auf eine andere kopieren.",
 ]),

 ('h2', "Das Werkzeug öffnen", 'ouvrir'),
 ('ol', [
  "Tippe oben auf **{N:Outils}**, dann auf **{N:Animation 3D...}**.",
  "Tippe im Fenster **{N:Choisir un modèle}** auf das Bild des Modells, das du animieren willst.",
  "Wähle den Reiter **{N:Pièces}** oder **{N:Squelette}**.",
 ]),
 ('img', 'menus/{langue}/outils.png', "{N:Animation 3D...} steht im Menü {N:Outils}"),
 ('img', 'anim3d_2.jpg', "Alle 3D-Modelle des Projekts mit Bild"),
 ('tip', "Die Liste ist leer? Importiere zuerst ein Modell in den Assets. Die möglichen Formate stehen in [Das Wichtigste](guide:essentiel)."),

 ('h2', "Der Bildschirm des Werkzeugs", 'ecran'),
 ('img', 'anim3d_3.jpg', "Links die Teile, in der Mitte das Modell, rechts die Einstellungen, unten die Zeit"),
 ('ul', [
  "**Links**: die Liste der Teile oder Knochen. Du kannst das Teil auch am Modell antippen. Eine gelbe Kugel zeigt das gewählte Teil.",
  "**In der Mitte**: Ziehe mit dem Finger, um das Modell zu drehen.",
  "**Rechts**: die Regler des Teils. Die Seite **{N:Tourner}** neigt oder dreht es, die Seite **{N:Déplacer, taille}** verschiebt es oder macht es größer oder kleiner.",
  "**Unten**: die Schlüsselbilder. Ein Schlüsselbild ist eine Pose zu einem bestimmten Zeitpunkt. YopNext berechnet die Bewegung zwischen zwei Posen von selbst.",
 ]),

 ('h2', "Beispiel: eine Truhe, die sich öffnet", 'coffre'),
 ('ol', [
  "Öffne das Modell der Truhe und tippe auf **{N:Nouvelle}**: Du bekommst 3 Schlüsselbilder bei 0, 0,5 und 1 Sekunde.",
  "Tippe auf das letzte (1), dann auf **{N:− Image clé}**. Es bleiben 2: geschlossen, dann offen.",
  "Tippe auf das Schlüsselbild 0,5, dann links in der Liste auf den Deckel.",
  "Ziehe den Regler **{N:Pencher en avant / en arrière}**, bis der Deckel offen ist.",
  "Entferne das Häkchen bei **{N:En boucle}**: Die Truhe öffnet sich einmal und bleibt offen.",
  "Tippe auf **{N:Lecture}** zum Ansehen, dann auf **{N:Enregistrer}**.",
 ]),
 ('img', 'anim3d_5.jpg', "Der Deckel ist im 2. Schlüsselbild nach hinten geneigt, {N:En boucle} ist ausgeschaltet"),
 ('tip', "Um das Ergebnis sofort zu sehen, öffne das Online-Projekt „3D-Animations-Test“ (Seite **{N:Exemples}**): Tippe auf die Truhe, sie öffnet sich. Der Roboter winkt dir zu."),

 ('h2', "Die Zeit einstellen", 'temps'),
 ('ul', [
  "Jedes Schlüsselbild zeigt seinen Zeitpunkt in Sekunden. **Ziehe es**, damit es schneller oder langsamer geht. Das erste bleibt bei 0.",
  "Ziehe das **letzte** nach rechts, um die Animation zu verlängern.",
  "**{N:+ Image clé}** fügt eine Pose hinzu, **{N:− Image clé}** entfernt die gewählte.",
  "Der gelbe Strich zeigt, wo die Wiedergabe gerade ist.",
  "Ein Fehler? Die Pfeile **↶** und **↷** machen rückgängig und wiederholen.",
 ]),

 ('h2', "Eine Figur mit ihrem Skelett bewegen", 'squelette'),
 ('img', 'anim3d_4.jpg', "Unter {N:Squelette} zeigt die Liste die Knochen der Figur"),
 ('ol', [
  "Wähle im Reiter **{N:Squelette}** ein Schlüsselbild, dann einen Knochen, zum Beispiel den Oberarm.",
  "Stelle die Regler rechts ein. Alles, was an diesem Knochen hängt, folgt ihm: Die Hand folgt dem Arm.",
  "**{N:Copier la pose de l'autre côté}** macht dasselbe mit dem anderen Arm oder dem anderen Bein.",
 ]),

 ('h2', "Eine Animation leihen", 'preter'),
 ('p', "Leihen heißt: **eine Bewegung von einer Figur auf eine andere kopieren**. Zum Beispiel kann das Skelett vor Freude die Arme heben, der Ritter kann gar nichts. Du leihst dem Ritter diese Bewegung: Jetzt kann er sie auch, und das Skelett verliert nichts. Probiere es mit dem Online-Projekt „3D-Animations-Test“:"),
 ('ol', [
  "Tippe in **{N:Animation 3D...}** auf den **Ritter**: Er soll etwas lernen.",
  "Tippe auf den Reiter **{N:Prêter une animation}**.",
  "Wähle bei **{N:Autre modèle}** das **Skelett**: Es kann die Bewegung schon.",
  "Tippe unter **{N:Ses animations}** auf **Cheer** („jubeln“).",
  "Tippe auf **{N:Prêter à ce modèle}**, dann auf **{N:Lecture}**: Der Ritter bewegt sich.",
  "Tippe auf **{N:Enregistrer}** und starte das Spiel: Er bewegt sich auch im Spiel.",
 ]),
 ('img', 'anim3d_6.jpg', "Rechts: Das Skelett ist gewählt, dann seine Animation „Cheer“"),
 ('img', 'anim3d_7.jpg', "Der Ritter macht jetzt die Bewegung des Skeletts"),
 ('att', "Beide Figuren müssen die **gleichen Knochennamen** haben. Das ist oft so, wenn sie aus demselben Paket stammen. Eine geliehene Animation kann umbenannt, gekürzt, verlängert oder gelöscht werden, aber nicht Pose für Pose bearbeitet."),

 ('h2', "Im Spiel", 'jeu'),
 ('p', "Heißt die Animation „idle“, „walk“, „run“ oder „jump“, spielt das Spiel sie von selbst im richtigen Moment. Ist sie die einzige Animation des Modells, läuft sie von Anfang an."),
 ('p', "**Die Truhe beim Antippen öffnen**: **{N:Au démarrage}** → **{N:Vitesse de l'animation}** auf 0, und die Truhe wartet. Dann **{N:Au clic sur un objet}** → **{N:Vitesse de l'animation}** auf 1, und sie öffnet sich."),
 ('p', "Um eine bestimmte von mehreren Animationen zu starten, nimm den Knoten **{N:Jouer l'animation nommée}** und schreibe ihren Namen."),

 ('h2', "Wenn es nicht klappt", 'souci'),
 ('ul', [
  "**Der Reiter {N:Squelette} ist leer**: Dieses Modell hat keine Knochen. Das Werkzeug erstellt keine: Nimm **{N:Pièces}**.",
  "**Es gibt nur ein Teil**: Das Modell ist aus einem Stück, sein Deckel oder seine Tür kann sich nicht einzeln bewegen.",
  "**Die Truhe schließt sich immer wieder**: Entferne das Häkchen bei **{N:En boucle}**.",
  "**Die Animation kann nicht geliehen werden**: Die Knochen der beiden Modelle haben nicht die gleichen Namen.",
  "**Auf dem Handy ist es eng**: Drehe es ins Querformat.",
 ]),

 ('h2', "Mehr dazu", 'plus'),
 ('p', "Um eine 2D-Figur zu animieren, lies [Animation](guide:animation). Um ein 3D-Objekt in der Szene einzustellen, lies [Objekteinstellungen](guide:objet)."),
]
