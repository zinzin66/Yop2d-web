"""Guide « Caméra d'une scène 3D » (YopNext), langue : de. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Die Kamera einer 3D-Szene in YopNext einstellen"
MENU = "Kamera einer 3D-Szene"
SOUS_TITRE = "Anleitung · mit Screenshots"
DESCRIPTION = "Die Ansicht eines 3D-Spiels in YopNext wählen: hinter dem Helden, durch seine Augen, von oben oder wie im Editor, ganz ohne Knoten."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext, ab Testversion 254. Die Screenshots sind auf Französisch."
PIED = "YopNext · Kamera einer 3D-Szene"
BLOCS = [
 ('h2', "Wozu das gut ist", 'but'),
 ('p', "Du wählst, wie der Spieler dein 3D-Spiel sieht: hinter dem Helden, durch seine Augen, von oben... Du brauchst dafür **keinen Knoten**."),

 ('h2', "Das Fenster öffnen", 'ouvrir'),
 ('img', 'camera3d_1.jpg', "Der Knopf {N:Réglages de la scène...} ist rechts, unter dem Tag des Objekts"),
 ('ol', [
  "Tippe im Fenster **{N:Réglages}** rechts auf **{N:Réglages de la scène...}** und dann auf den Reiter **{N:Caméra}**.",
  "Wähle bei **{N:Suivre l'objet}** deinen Helden oder dein Auto.",
  "Wähle bei **{N:Vue}** eine der 4 Ansichten und starte dann das Spiel, um sie zu sehen.",
 ]),

 ('h2', "Die 4 Ansichten", 'vues'),
 ('ul', [
  "**{N:Comme dans l'éditeur}**: Die Kamera behält den Winkel aus dem Editor und folgt dem Objekt.",
  "**{N:Derrière lui}**: Die Kamera bleibt in seinem Rücken und dreht sich mit. Praktisch für ein Rennen oder ein Abenteuer.",
  "**{N:Dans ses yeux}**: Man sieht, was es sieht. Praktisch zum Erkunden oder für ein Schießspiel.",
  "**{N:De dessus}**: Die Kamera schaut direkt über ihm auf den Boden. Praktisch für ein Labyrinth.",
 ]),
 ('img', 'camera3d_3.jpg', "Das Menü {N:Vue} mit seinen 4 Möglichkeiten"),
 ('tip', "Probiere sie nacheinander aus und behalte die, die dir gefällt. Der Abstand passt sich von selbst an die Größe des Objekts an."),

 ('h2', "Breiter oder weiter sehen", 'champ'),
 ('img', 'camera3d_2.jpg', "Der Reiter {N:Caméra} einer 3D-Szene"),
 ('ul', [
  "**{N:Champ de vision}**: Eine große Zahl zeigt mehr Umgebung, eine kleine zoomt heran. Am Anfang: 50°.",
  "**{N:Distance de vue}**: Was weiter weg ist, wird nicht mehr gezeichnet. Eine kleine Zahl kann das Spiel flüssiger machen. Am Anfang: 300 m.",
 ]),

 ('h2', "Die Startansicht wählen", 'depart'),
 ('p', "Diese Knöpfe helfen, wenn **{N:Suivre l'objet}** auf **{N:Aucun}** steht, oder mit der Ansicht **{N:Comme dans l'éditeur}**. Ohne sie startet das Spiel mit der Ansicht, die du im Editor hast, wenn du auf Spielen tippst."),
 ('ul', [
  "**{N:Garder la vue actuelle}**: Stelle zuerst die Ansicht in der Szene so ein, wie du willst. Das Spiel startet dann immer von dort.",
  "**{N:Revoir la vue gardée}**: Der Editor kehrt zu dieser Ansicht zurück.",
  "**{N:Oublier la vue gardée}**: Das Spiel startet wieder mit der Ansicht des Editors.",
 ]),

 ('h2', "Die Ansicht im Spiel wechseln", 'jeu'),
 ('p', "Der Knoten **{N:Vue de la caméra (3D)}** wechselt die Ansicht, wann du willst, zum Beispiel beim Tippen auf einen Knopf. Er hat dieselben Möglichkeiten; **{N:Vue normale}** stellt die Kamera wieder wie im Editor ein."),

 ('h2', "Die Kamera mit dem Finger drehen", 'doigt'),
 ('p', "Ab Test 278: Ein Daumen lässt den Helden laufen, der andere dreht die Kamera um ihn herum."),
 ('ol', [
  "Setze im Reiter **{N:Caméra}** das Häkchen bei **{N:Tourner la caméra au doigt}**.",
  "Starte das Spiel: ein Daumen auf dem Joystick, der andere gleitet irgendwo sonst über den Bildschirm.",
 ]),
 ('img', 'camera3d_4.jpg', "Ein Daumen auf dem Joystick, der andere gleitet: Die Kamera dreht sich um den Ritter"),
 ('ul', [
  "**Die Kamera folgt dem Helden immer**, und der Joystick führt ihn dorthin, wohin sie schaut.",
  "**Mögliche Ansichten**: **{N:Comme dans l'éditeur}**, **{N:Derrière lui}** und **{N:Dans ses yeux}**. Bei **{N:De dessus}** dreht der Finger nichts.",
  "**Nahe an einer festen Wand** rückt die Kamera näher oder steigt über den Helden. Ein Objekt, das nicht fest ist, hält sie nicht auf.",
  "**Während des Spiels**: Der Knoten **{N:Caméra au doigt}** mit der Auswahl **{N:Autour du héros (3D)}** schaltet es ein, wann du willst; **{N:Non}** schaltet es aus.",
 ]),

 ('h2', "Eine Kamera, die atmet", 'respiration'),
 ('p', "In einem Horrorspiel kann sich die Ansicht sanft heben und senken, wie beim Atmen. Mit der Ansicht **{N:Dans ses yeux}** ist die Kamera auf Augenhöhe des Helden: Wird er ein klein wenig größer, geht die Ansicht nach oben."),
 ('img', 'camera3d/{langue}/respiration.png', "Der Held wächst 2 Sekunden lang und bekommt dann seine Größe zurück"),
 ('ul', [
  "**{N:Répéter toutes les}**: `4` Sekunden und `0` Mal, damit es nie aufhört. Verbinde den Ausgang **{N:chaque}**. Der erste Atemzug beginnt nach 4 Sekunden.",
  "**{N:Grandir en douceur}**: Wähle deinen Helden. Größe `1.05` nach oben, dann `1` zurück nach unten. Dezenter: `1.02`. Stärker: `1.08`.",
  "Für einen Helden außer Atem nimm `2` Sekunden bei **{N:Répéter toutes les}** und `1` Sekunde in den drei anderen Knoten. Die Regel: **{N:Répéter toutes les}** dauert doppelt so lange wie die anderen.",
 ]),
 ('tip', "Für einen Schreckmoment nimm zusätzlich den Knoten **{N:Tremblement}**: Das ist ein Ruckeln, keine sanfte Bewegung. Noch kein Knoten neigt die Kamera."),

 ('h2', "Wenn es nicht klappt", 'souci'),
 ('ul', [
  "**Die gewählte Ansicht ändert nichts**: **{N:Suivre l'objet}** steht noch auf **{N:Aucun}**.",
  "**Im Editor bewegt sich nichts**: Das ist normal, die gewählte Ansicht siehst du nur im laufenden Spiel.",
  "**Die Ansicht wechselt im Spiel von selbst**: Ein Kamera-Knoten kommt nach dieser Einstellung, und der Knoten gewinnt.",
  "**Die Umgebung verschwindet in der Ferne**: Erhöhe **{N:Distance de vue}** und schau auch nach dem Nebel im Reiter **{N:Ambiance}**.",
 ]),

 ('h2', "Wie es weitergeht", 'plus'),
 ('p', "Für Himmel, Sonne und Nebel lies [Die Szeneneinstellungen](guide:scene). Um deinen Helden zu bewegen, lies [Das Verhalten eines Objekts](guide:comportement)."),
]
