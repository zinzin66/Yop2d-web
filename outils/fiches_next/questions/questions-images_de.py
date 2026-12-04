T = {
 "titre_page": "Fragen zu Bildern, Animationen und Zeichenwerkzeugen | Yop2D Next",
 "description": "Animation machen, Sprite-Sheet zerschneiden, Bildhintergrund entfernen, scharfe Pixel-Art, Kachelkarten, Parallax, Schatten, Unschärfe: Antworten für Yop2D Next.",
 "h1": "Fragen zu Bildern, Animationen und Zeichenwerkzeugen",
 "carte": ["Bilder und Animationen", "Animationen, Sprite-Sheets, Hintergründe, Kacheln, Pixel-Art…"],
 "blocs": [
  ["p", "Kurze Antworten auf Fragen zu **Bildern**, **Animationen** und den **Zeichenwerkzeugen** von Yop2D Next. Die Namen in **Fettschrift** siehst du so auf dem Bildschirm."],
  ["tip", "Ein Wort, das du nicht verstehst? Schau in [Die Wörter von Yop2D](guide:glossaire)."],
  ["h2", "Wie mache ich eine Animation (laufen, springen)?", "creer-animation"],
  ["bloc", [["ol", [
   "Tippe auf **{N:Ajouter}** → **{N:Outils}** → **{N:Animations}**.",
   "Tippe auf **+** und gib der Animation einen Namen (zum Beispiel **hero_walk**).",
   "Tippe auf **{N:+ Ajouter des images (plusieurs d'un coup)}**: Wähle die Bilder der Reihe nach aus (in **{N:Projet}**, der Bibliothek oder **{N:Importer depuis la tablette}**), dann **{N:Valider}**.",
   "Schneller: eine Figur aus der **{N:Bibliothèque Yop2D Next}**, die „mit ihren Animationen“ hingelegt wird, ein zerschnittenes Sprite-Sheet (nächste Frage) oder die **{N:Atelier personnage}**.",
   "Damit sie abgespielt wird: ein Verhalten (Frage „Animationen benennen“) oder der Knoten **{N:Jouer l'animation}**."]]]],
  ["h2", "Wie mache ich aus einem Sprite-Sheet eine Animation?", "planche-animation"],
  ["bloc", [["ol", [
   "Tippe auf **{N:Ajouter}** → **{N:Outils}** → **{N:Découper une planche}** und wähle dann das große Bild aus (oder importiere es).",
   "Stell **{N:Colonnes}** und **{N:Lignes}** ein: Yop2D schlägt schon eine Zahl vor. Leere Kästchen werden übersprungen.",
   "Wähle **{N:Une animation par ligne}** (Yop2D schlägt Namen wie walk_down, walk_left vor; tippe auf ✎, um sie zu ändern) oder **{N:Choisir les images à la main}** (tippe die Kästchen der Reihe nach an).",
   "Tippe auf den Knopf **Erstellen…** (die Anzahl der Animationen steht darauf): Die Animationen erscheinen in **{N:Animations}** und im Knoten **{N:Jouer l'animation}**.",
   "Auch so: Feld **{N:RESSOURCES}**, Reiter **{N:Fichiers}**, tippe auf das Bild → **{N:Découper en animations}**."]]]],
  ["h2", "Wie benenne ich Animationen, damit sie von selbst abgespielt werden?", "noms-animations"],
  ["bloc", [["ul", [
   "Mit **{N:Personnage de plateforme}**: Schreib **idle**, **walk**, **jump**, **climb** oder **crouch** in den Namen (die französischen Wörter repos, marche, saut, grimpe, accroupi gehen auch).",
   "Mit **{N:Personnage vu de dessus}**: Füge die Richtung hinzu, zum Beispiel **walk_up**, **walk_down**, **walk_left**, **walk_right**.",
   "Mehrere Figuren? Fang mit dem Namen des Objekts an: **hero_walk**, **villain_walk**.",
   "Zum Prüfen: **{N:⚙ Comportement de l'objet}**, Teil **{N:ANIMATIONS JOUÉES TOUTES SEULES}**. Tippe auf eine Zeile, um selbst eine Animation auszuwählen; **{N:(automatique, par le nom)}** wählt wieder nach dem Namen.",
   "Ganze Anleitung: [Animation, die der Bewegung folgt](guide:faire-animations)."]]]],
  ["h2", "Wie spiele ich eine Animation mit einem Knoten ab?", "jouer-animation-noeud"],
  ["bloc", [["ul", [
   "Knoten **{N:Jouer l'animation}**: Wähle das Objekt, die Animation, ihre Geschwindigkeit (Bilder pro Sekunde) und ob sie sich wiederholt. Beispiel: **{N:Au démarrage}** → **{N:Jouer l'animation}**.",
   "**{N:Arrêter l'animation}** geht zum ersten Bild zurück; **{N:Pause de l'animation}** und **{N:Reprendre l'animation}** halten sie an und lassen sie weiterlaufen; **{N:Vitesse de l'animation}** macht sie langsamer oder schneller.",
   "Eine Animation, die ein Knoten gestartet hat, hat Vorrang vor den automatischen Animationen des Verhaltens, solange sie läuft (praktisch für einen Angriff)."]]]],
  ["h2", "Wie entferne ich den Hintergrund eines Bildes?", "effacer-fond"],
  ["bloc", [["ol", [
   "Tippe auf **{N:Ajouter}** → **{N:Outils}** → **{N:Retoucher une image}** und wähle das Bild aus. Oder tippe auf das Objekt und dann im Inspektor auf **{N:Retoucher l'image…}**.",
   "Werkzeug **{N:Effacer le fond}**: Tippe auf den Hintergrund, er wird durchsichtig. Stell **{N:Tolérance}** ein, wenn noch Ränder übrig sind.",
   "Mach mit dem **{N:Gomme}** fertig, dann **{N:Rogner les bords vides}**, um den leeren Platz drumherum wegzuschneiden.",
   "**{N:Enregistrer}** ersetzt das Bild (Objekte, die es benutzen, ändern sich auch); **{N:Enregistrer une copie}** behält das Original."]]]],
  ["h2", "Warum ist meine Pixel-Art unscharf?", "pixel-art-flou"],
  ["bloc", [["ul", [
   "Ein kleines Bild, das vergrößert wird, wird geglättet: Die Pixel werden verschwommen.",
   "Knopf **{N:Menu}** → **{N:Réglages du jeu}** → kreuze **{N:Pixel art : pixels nets}** an, dann **{N:Valider}**. Die Pixel bleiben scharfe Quadrate.",
   "Diese Einstellung gilt für das ganze Projekt: Lass sie aus, wenn deine Bilder in hoher Auflösung gezeichnet sind."]]]],
  ["h2", "Wie male ich Gras und Blumen mit dem Finger?", "peindre-herbe"],
  ["bloc", [["ol", [
   "Tippe in einer 2D-Szene auf **{N:Ajouter}** → **{N:Outils}** → **{N:Pinceau de décor}**.",
   "**{N:Ajouter des images…}**: Gras, Blumen, Kieselsteine. Tippe eins oder mehrere an (sie werden gemischt).",
   "Ein Finger = malen, zwei Finger = verschieben und zoomen. **{N:Gomme}** zum Entfernen. Wähle **{N:Devant}** oder **{N:Derrière}** (vor oder hinter den Figuren).",
   "Tippe auf **{N:Terminé}**: Alles, was du gemalt hast, wird zu einem einzigen Objekt **{N:Décor peint}**. Es hält nichts auf, außer du kreuzt **{N:Bloque les personnages}** an."]]]],
  ["h2", "Wie lasse ich einen Baum im Wind schaukeln?", "arbre-vent"],
  ["bloc", [["ol", [
   "Tippe auf **{N:Ajouter}** → **{N:Outils}** → **{N:Animer un décor}** und wähle dann das Bild des Baums (oder eine Fahne, eine Flamme…).",
   "Schritt **{N:1 Squelette}**: **{N:Poser pour moi}** legt Ketten aus Knochen hin. Der 1. Punkt bleibt fest, die Spitze bewegt sich am meisten.",
   "Schritt **{N:3 Animer}**: Wähle die Bewegung (**{N:Balancer au vent}**, **{N:Drapeau, tissu}**, **{N:Flamme, bougie}**…).",
   "Schritt **{N:4 Dans le jeu}**: Kreuze **{N:Bouge dès le départ du jeu}** an (sonst bleibt er still), dann **{N:Poser dans la scène}**."]]]],
  ["h2", "Wie mache ich eine Kachelkarte?", "decor-tuiles"],
  ["bloc", [["ol", [
   "Tippe in einer 2D-Szene auf **{N:Ajouter}** → **{N:Décors}** → **{N:Décor en tuiles}**: Das Fenster **{N:Configurer les tuiles}** öffnet sich.",
   "**{N:Changer d'image}**: Wähle das Bild voller Kacheln. Prüfe **{N:Taille d'une case}** (Yop2D errät sie oft) und die **{N:Taille de la carte (en cases)}**.",
   "**{N:Marquer les tuiles solides}**: Tippe auf die Kacheln, die den Spieler aufhalten (Boden, Wände), sie werden orange. Dann **{N:Valider}**.",
   "Tippe im Inspektor auf **{N:Peindre}**: Leg die Kacheln mit dem Finger hin (**{N:Gomme}**, **{N:Rectangle}**, **{N:Remplir}**, **{N:Pipette}**)."]]]],
  ["h2", "Wie importiere ich ein Level, das mit Tiled gemacht wurde?", "niveau-tiled"],
  ["bloc", [["ul", [
   "Pack das Level (.tmx oder .tmj) und seine Kachelbilder in eine **.zip**-Datei.",
   "In einer 2D-Szene: **{N:Ajouter}** → **{N:Fichiers}** → **{N:Niveau Tiled}**, dann wähle die Zip-Datei.",
   "Jede Kachelebene wird zu einer **{N:Décor en tuiles}**. Kacheln mit der Eigenschaft „solid“ oder „collision“ werden fest. Objektebenen werden zu Zonen, mit ihrem Typ als Tag."]]]],
  ["h2", "Wie lasse ich ein Objekt in Schritten bewegen (Bewegung)?", "mouvement-etapes"],
  ["bloc", [["ol", [
   "Tippe auf **{N:Ajouter}** → **{N:Outils}** → **{N:Créer un mouvement}** und wähle dann das **{N:Objet de la scène}**, das sich bewegen soll.",
   "Tippe auf **{N:+ Étape}** und zieh das Objekt dorthin, wo es bei diesem Schritt sein soll. Stell **{N:Durée jusqu'à l'étape suivante}** und den **{N:Allure}** ein (auch Drehung, Größe, Durchsichtigkeit).",
   "**{N:Voir}** zeigt das Ergebnis; **{N:Boucle}** lässt es von vorne anfangen. Tippe auf **{N:Enregistrer}** und gib ihm einen Namen.",
   "Im **{N:Blueprint}**: **{N:Jouer le mouvement (étapes)}** (Objekt + Name der Bewegung). **{N:Arrêter le mouvement}** hält es dort an, wo es ist.",
   "Für eine einfache Plattform, die hin und her fährt: [Eine bewegliche Plattform](guide:faire-plateforme-mobile)."]]]],
  ["h2", "Wie mache ich einen Hintergrund, der langsamer scrollt (Parallax)?", "fond-parallaxe"],
  ["bloc", [["ul", [
   "Du brauchst eine Kamera, die sich bewegt: [Eine Kamera, die dem Helden folgt](guide:faire-camera).",
   "Dann **{N:Au démarrage}** → **{N:Défilement du décor (profondeur)}**: Wähle das Hintergrundobjekt (Berge, Himmel) und schreib **0.5**. Es scrollt halb so schnell: Es sieht weit weg aus.",
   "**1** = normal; kleiner = weiter weg (**0** = klebt am Bildschirm); größer als 1 = vorne, im Vordergrund.",
   "Füge einen Knoten für jede Hintergrundebene hinzu (zum Beispiel 0.2 für den Himmel, 0.5 für die Berge)."]]]],
  ["h2", "Wie lege ich einen Schatten unter ein Objekt?", "ombre-objet"],
  ["bloc", [["ul", [
   "Knoten **{N:Ombre sous l'objet}**: ein weicher Schatten unter dem Objekt, der ihm folgt, wenn es sich bewegt. Beispiel: **{N:Au démarrage}** → **{N:Ombre sous l'objet}** auf dem Helden.",
   "Du stellst seine Stärke, seine Breite und seine Höhe ein. Zum Entfernen: derselbe Knoten mit **nein**.",
   "Mit einem Tag bekommen alle Objekte des Tags auf einmal ihren Schatten."]]]],
  ["h2", "Wie mache ich ein Bild unscharf (Hintergrund)?", "image-floue"],
  ["bloc", [["ul", [
   "Knoten **{N:Flou de l'objet}**: Eine leichte Unschärfe (3 bis 6) auf der fernen Kulisse gibt Tiefe. **0** = wieder scharf. Mit einem Tag wird die ganze Gruppe unscharf.",
   "Für eine Unschärfe, die immer da ist, im Bild selbst: **{N:Retoucher une image}** → **{N:Contour, ombre, flou…}** → **{N:Flou}**."]]]],
  ["tip", "Für einen Helden, der mit der richtigen Animation läuft, springt und stehen bleibt: [Animation, die der Bewegung folgt](guide:faire-animations)."]
 ]
}
