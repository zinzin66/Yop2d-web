T = {
 "titre_page": "Fragen zu 3D | Yop2D Next",
 "description": "Ein 3D-Spiel mit Yop2D Next: erstes Spiel, Kamera, Himmel, Blockkulisse, importierte und animierte Modelle, Gegner, Lichter, Autos, flüssiger auf dem Handy.",
 "h1": "Fragen zu 3D",
 "carte": ["Fragen zu 3D", "Kamera, Himmel, Modelle, Gegner, Autos…"],
 "blocs": [
  ["p", "3D ist die große Neuheit von Yop2D Next. Eine 3D-Szene legst du mit **{N:Nouvelle scène}** → **{N:Scène 3D}** an. Die Einstellungen der ganzen Szene (Kamera, Himmel, Steuerung, Minikarte, Qualität…) findest du hinter dem Knopf ⚙ **{N:Scène}**, oben im **{N:INSPECTEUR}**: das Fenster **{N:Réglages de la scène 3D}**."],
  ["tip", "Der **Held** ist das Objekt, das der Spieler steuert: ein Objekt mit dem Verhalten **{N:Personnage à la 3e personne}** oder **{N:Véhicule (voiture, kart… conduit au joystick)}**. Ein Wort, das du nicht verstehst? Schau in [Die Wörter von Yop2D](guide:glossaire)."],

  ["h2", "Wie mache ich mein erstes 3D-Spiel?", "premier-jeu-3d"],
  ["bloc", [["ol", [
    "Feld **{N:RESSOURCES}**, Teil **{N:SCÈNES}**: **{N:Nouvelle scène}** → **{N:Scène 3D}**, gib ihr einen Namen, dann **{N:Créer}**.",
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Sol (plaque)}** → **{N:Ajouter}**: der Boden.",
    "**{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Chevalier animé}**: Die erste Figur, die du hinlegst, wird der **Held** (Joystick, Springen, Kamera, die ihm folgt).",
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Pièce à ramasser}**, mehrmals. Im **{N:Blueprint}**: **{N:Quand un objet touche un tag}** (Objekt **{N:Chevalier}**, Tag **piece**) → **{N:Détruire un objet}** (Objekt **{N:L'objet impliqué (l'objet touché)}**).",
    "**{N:Jouer}**: Joystick links, Sprungknopf rechts, ein Finger irgendwo anders dreht die Kamera."]],
   ["tip", "Damit das fertige Spiel mit dieser Szene startet: Tippe sie in der Szenenliste noch einmal an → **{N:Scène de départ du jeu}**."]]],

  ["h2", "Wie verschiebe, drehe oder vergrößere ich ein Objekt in 3D im Editor?", "deplacer-objet-3d"],
  ["bloc", [["ul", [
    "Tippe auf das Objekt: Unten in der Ansicht erscheint eine Leiste: **{N:Glisser}** (über den Boden), **{N:Hauteur}** (hoch, runter), **{N:Tourner}**, **{N:Taille}**, **{N:Au sol}** (zurück auf den Boden stellen), **{N:Copier}**.",
    "Schalte ein Werkzeug ein und wische dann mit einem Finger irgendwo in der Ansicht: Das Objekt folgt. Bei **{N:Tourner}** dreht der Knopf **{N:Crans 15°}** in kleinen Schritten.",
    "Die genauen Zahlen sind im Inspektor: **{N:Position (cm)}**, **{N:Rotation (degrés)}**, **{N:Taille}**. 100 cm = 1 Meter; Y = Höhe.",
    "Ohne Werkzeug: Ein Finger auf einer leeren Stelle dreht sich um die Szene, zwei Finger zoomen und verschieben die Ansicht. Mehrere Objekte auf einmal: Knopf **{N:Choisir}**."]]]],

  ["h2", "Wie baue ich eine Kulisse Block für Block?", "decor-en-blocs"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Décor en blocs}**: Ein Grasboden mit 16 × 16 Feldern ist schon da.",
    "Tippe im Inspektor auf **{N:Construire…}**: Das Fenster **{N:Construire le décor en blocs}** zeigt den Boden von oben und eine 3D-Vorschau.",
    "Wähle einen Block in **{N:Blocs}** (Gras, Erde, Stein, Holz, Rampe, Treppe) und ein Werkzeug: **{N:Poser}**, **{N:Rectangle}**, **{N:Remplir}**, **{N:Gomme}**, **{N:Pipette}**. Tippe auf die Felder.",
    "**−** und **+** ändern die Etage: Geh eine Etage höher, um eine Mauer, einen Turm, eine Brücke zu bauen.",
    "**{N:Nouveau bloc…}**: deine eigene Form (**{N:Cube}**, **{N:Demi-bloc}**, **{N:Rampe}**, **{N:Marches}**) und ihr **{N:Matière}**, oder **{N:Ou un modèle de la bibliothèque 3D}**. **{N:Taille du décor}**: Spalten, Zeilen, Etagen."]],
   ["tip", "Alles ist fest: Der Held läuft darauf und klettert die Rampen und Treppen hoch."]]],

  ["h2", "Wie mache ich ein Gelände mit Hügeln?", "terrain-collines"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Terrain}**: ein Grasgelände von 40 m mit Hügeln. (Auch unter **{N:RESSOURCES}**, Reiter **{N:Objets}**.)",
    "Inspektor, Teil **{N:RELIEF}**: **{N:Hauteur des collines (mètres)}** (0 = ganz flach), **{N:Taille des collines}** (**{N:Petites}**, **{N:Moyennes}**, **{N:Grandes}**), **{N:Taille du terrain (mètres)}**. **{N:Nouvelle forme au hasard}** zaubert andere Hügel.",
    "Teil **{N:MATIÈRE}**: **{N:Herbe}**, **{N:Sable}**, **{N:Neige}**, **{N:Terre}**… Der Held, die Gegner und die Autos fahren die Hügel hoch und runter.",
    "In derselben Familie: **{N:Rampe}**, **{N:Escalier}**, **{N:Eau}**."]]]],

  ["h2", "Wie importiere ich ein 3D-Modell (.glb, .fbx, .obj)?", "importer-modele-3d"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Importer un modèle 3D}** → **{N:Ajouter}**: Das Fenster **{N:Modèles 3D}** öffnet sich bei **{N:Mes modèles}**. Tippe auf **{N:Importer}** und wähle die Datei auf deinem Tablet.",
    "**.glb** ist am besten (eine einzige Datei mit ihren Texturen). Diese gehen auch: .gltf, .fbx, .obj oder eine **.zip**, die das Modell und seine Texturen enthält.",
    "Das Modell kommt in **{N:Mes modèles}**: Tippe darauf, um es in die Szene zu setzen. Du findest es auch in **{N:RESSOURCES}** → **{N:Objets}** → **{N:Mes modèles}**.",
    "Höchstens 40 MB. Yop2D warnt dich, wenn das Modell sehr fein ist: Für eine Figur sind 5.000 bis 30.000 Dreiecke gut.",
    "Deine Figur läuft seitwärts oder rückwärts? Inspektor, Zeile **{N:Devant du modèle}**: Probier **{N:Gauche}**, **{N:Droite}** oder **{N:Derrière}**."]]]],

  ["h2", "Wie animiere ich eine 3D-Figur, die ich importiert habe?", "animer-modele-importe"],
  ["bloc", [["ol", [
    "Importier dein Modell und setz es hin (Frage oben). Tippe darauf: Im Inspektor sagt die Zeile **{N:Animations}**, wie viele es hat. Ein Modell ohne Animation bleibt still stehen.",
    "Tippe auf **{N:Animations}**: Das Fenster **{N:Animations du modèle}** öffnet sich. Wähle für jeden Moment (**{N:Repos (immobile)}**, **{N:Marche}**, **{N:Course}**, **{N:Saut (départ)}**, **{N:En l'air}**, **{N:Atterrissage}**, **{N:Attaque}**) eine Animation des Modells, **{N:Aucune}** oder **{N:Automatique}** (Yop2D rät am englischen Namen: idle, walk, run, jump…).",
    "Gib ihm ein Verhalten (Teil **{N:Comportement}**, Zeile **{N:Comment il bouge}**): **{N:Personnage à la 3e personne}**, **{N:Ennemi qui poursuit le héros}**… Dann spielt es von selbst die richtige Animation, wenn es geht, rennt oder springt.",
    "Eine Animation zu einem bestimmten Moment (winken, tanzen, schlagen): Knoten **{N:Jouer une animation du modèle (3D)}**. Wähle zuerst das **{N:Objet}**, dann die **{N:Animation}** in der Liste; **{N:En boucle}**, wenn sie sich wiederholen soll. Ohne Schleife geht es danach zu seinen normalen Animationen zurück."]]]],

  ["h2", "Wie wähle ich die Kamera: hinter dem Helden, mit seinen Augen oder von oben?", "choisir-camera"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** (oben im Inspektor) → Teil **{N:CAMÉRA DU HÉROS}**: **{N:Derrière le héros}** (dritte Person), **{N:Par ses yeux}** (erste Person) oder **{N:Vue de dessus}**. **{N:Distance}**: 0 = passend zur Größe des Helden.",
    "Diese Auswahl geht nur, wenn die Szene einen **Helden** hat (**{N:Personnage à la 3e personne}** oder **{N:Véhicule (voiture, kart… conduit au joystick)}**). Ohne Helden behält das Spiel die Ansicht des Editors: **{N:Vue}** → **{N:Utiliser cette vue pour le jeu}**.",
    "Während des Spiels: Knoten **{N:Caméra 3D du héros}** (zum Beispiel: mit seinen Augen, wenn er ein Haus betritt). Andere Kameras: **{N:Caméra qui suit un objet (3D)}**, **{N:Caméra libre (3D)}**."]]]],

  ["h2", "Wie füge ich in 3D Knöpfe zum Springen, Rennen und für Aktionen hinzu?", "boutons-sauter-courir-action"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → Teil **{N:COMMANDES DU HÉROS}**, Auswahl **{N:Toutes prêtes}**: Yop2D legt den Joystick und die Knöpfe während des Spiels hin.",
    "Hak **{N:Bouton Sauter}** (schon angehakt), **{N:Bouton Action (attaque, parler, ouvrir…)}**, **{N:Bouton Courir (tenir appuyé)}** an. Stell auch **{N:Taille du joystick}**, **{N:Taille des boutons}**, **{N:Joystick à droite (gaucher)}**, **{N:Transparence}** ein.",
    "Der Aktion-Knopf startet das Ereignis **{N:Au bouton Action}** im Blueprint, mit einer Animation deiner Wahl: **{N:Coup (épée, poing)}**, **{N:Lancer un sort}** oder **{N:Aucune animation}**.",
    "Deine eigenen Knöpfe: Auswahl **{N:Celles de mon HUD}**. Leg einen **{N:Joystick}** und Knöpfe in deine HUD-Szene und nenn die Knöpfe Jump, Run, Action."]]]],

  ["h2", "Wie ändere ich den Himmel, die Tageszeit und den Nebel?", "ciel-heure-brouillard"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → **{N:Réglages de la scène 3D}**: Die Szene daneben ändert sich sofort mit.",
    "**{N:MOMENT DE LA JOURNÉE}**: **{N:Matin}**, **{N:Midi}**, **{N:Soir}**, **{N:Nuit}** stellen Sonne, Licht und Himmel auf einmal ein. Danach kannst du **{N:SOLEIL}** und **{N:LUMIÈRE D'AMBIANCE}** anpassen, wenn du magst.",
    "**{N:CIEL}**: **{N:Ciel dégradé}**, **{N:Couleur unie}** oder **{N:Image}** (ein Bild, das doppelt so breit wie hoch ist, wie ein Panoramafoto).",
    "**{N:BROUILLARD}**: **{N:Épaisseur}** (0 % = keiner) und **{N:Couleur du brouillard}**.",
    "Während des Spiels: Knoten **{N:Ambiance 3D}** (die Nacht kommt, wenn der Held in den Wald geht)."]]]],

  ["h2", "Wie füge ich eine Minikarte hinzu?", "mini-carte"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → Teil **{N:MINI-CARTE}**: **{N:En haut à gauche}** oder **{N:En haut à droite}** (**{N:Aucune}**, um sie wegzunehmen).",
    "Während des Spiels zeigt eine kleine runde Karte von oben 25 m um den Helden herum: Kulisse in Grau, Gegner in Rot, Münzen in Gelb, Kontrollpunkte in Blau.",
    "Sie erscheint nur im Spiel, nicht im Editor."]]]],

  ["h2", "Wie sammle ich in 3D Münzen ein?", "ramasser-3d"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Pièce à ramasser}**: eine sich drehende Goldmünze, durch die man durchlaufen kann, mit dem Tag **piece**. Leg mehrere hin (**{N:Copier}** in der unteren Leiste).",
    "Blueprint: **{N:Quand un objet touche un tag}**: Objekt = dein Held (zum Beispiel **{N:Chevalier}**), **{N:Tag (famille d'objets touchée)}** **piece**.",
    "→ **{N:Détruire un objet}**: Objekt **{N:L'objet impliqué (l'objet touché)}** → **{N:Ajouter à une variable}**: Variable **score**, 1."]],
   ["tip", "Die Variable **score** legst du in **{N:VARIABLES DU JEU}** an: siehe [Eine Variable anlegen und benutzen](guide:faire-variable). Um sie anzuzeigen, siehe die HUD-Frage weiter unten."]]],

  ["h2", "Wie mache ich einen 3D-Gegner, der seine Runde läuft und angreift?", "ennemi-3d"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Squelette ennemi}**: Er läuft seine Runde, rennt zum Helden, wenn er ihn sieht, und greift aus der Nähe an. Er hat schon den Tag **ennemi**.",
    "Inspektor, Teil **{N:Comportement}**: **{N:Vitesse (mètres par seconde)}**, **{N:Il voit le héros à (mètres, 0 = toujours)}**, **{N:Il attaque à (mètres, 0 = jamais)}**, **{N:Une attaque toutes les (secondes)}**, **{N:Longueur de sa ronde (mètres, 0 = reste à sa place)}**. Er läuft in die Richtung, in die er schaut: Ändere die 2. Zahl (Y) von **{N:Rotation (degrés)}**.",
    "Wenn er angreift, startet das Ereignis **{N:Quand un ennemi attaque}**: Verbinde es mit **{N:Ajouter à une variable}** (Leben, -1).",
    "Jedes Modell kann ein Gegner werden: **{N:Comment il bouge}** → **{N:Ennemi qui poursuit le héros}** oder **{N:Ennemi qui patrouille (va-et-vient)}** (gerade hin und her, ohne zu verfolgen)."]]]],

  ["h2", "Wie verhindere ich, dass der Held ins Leere fällt (oder lasse ihn fallen)?", "tomber-dans-le-vide"],
  ["bloc", [["ul", [
    "Am Anfang hat eine 3D-Szene überall einen unsichtbaren Boden: Man fällt nie, auch ohne Boden.",
    "Für ein Spiel mit Lücken: ⚙ **{N:Scène}** → Teil **{N:SOL}** → **{N:Vide autour des sols}**. Ein Held, der den Boden verlässt, fällt. **{N:Sol invisible partout}** bringt den unsichtbaren Boden zurück.",
    "Er kommt zum letzten **{N:Point de passage}** zurück, den er berührt hat (**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Point de passage}**), sonst an seinen Startplatz.",
    "Bei jedem Sturz startet das Ereignis **{N:Quand le héros tombe}**: Verbinde es mit **{N:Ajouter à une variable}** (Leben, -1)."]]]],

  ["h2", "Wie zeige ich Punkte oder Leben (ein HUD) in einem 3D-Spiel an?", "hud-3d"],
  ["bloc", [["ol", [
    "Feld **{N:RESSOURCES}**, Teil **{N:SCÈNES}**: **{N:Nouvelle scène}** → **{N:Scène 2D}**, nenn sie **HUD**. Füge einen Text hinzu (**{N:Ajouter}** → **{N:Textes}** → **{N:Texte}**) mit dem Namen **score_label**.",
    "Blueprint des HUD: **{N:Quand une variable change}** (Variable **score**) → **{N:Modifier un texte}**: Objekt **score_label**, `=score`.",
    "Blueprint der 3D-Szene: **{N:Au démarrage}** → **{N:Ouvrir un HUD}**: Szene **HUD**.",
    "**{N:Jouer}**: Das HUD erscheint über der 3D-Welt, und der Text ändert sich bei jedem gewonnenen Punkt."]],
   ["tip", "Ein Lebensbalken über einer 3D-Figur, ohne HUD: Inspektor, Teil **{N:Vie}**, **{N:Au-dessus de lui (pendant le jeu)}** → **{N:Barre de vie}**."]]],

  ["h2", "Wie füge ich eine Lampe, eine Fackel oder einen Scheinwerfer hinzu?", "lumieres-3d"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Lumières}**: **{N:Lampe}** (rundes Licht), **{N:Torche}** (Flamme), **{N:Projecteur}** (Lichtkegel). Auch unter **{N:RESSOURCES}**, Reiter **{N:Objets}**.",
    "Inspektor, Teil **{N:LUMIÈRE}**: **{N:Sorte}**, **{N:Force (%)}**, **{N:Portée (m)}**, **{N:Vacille comme une flamme}**; weiter oben seine **{N:Couleur}**.",
    "Ein Licht sieht man nachts am besten: ⚙ **{N:Scène}** → **{N:MOMENT DE LA JOURNÉE}** → **{N:Nuit}**. Ein Scheinwerfer leuchtet nach unten: Dreh ihn (**{N:Rotation (degrés)}**, X oder Z). Nicht mehr als 8 Lichter nah beieinander.",
    "Während des Spiels: Knoten **{N:Régler une lumière (3D)}**: **{N:Allumer}**, **{N:Éteindre}**, Farbe, Stärke, Reichweite, sanft mit einer Dauer."]]]],

  ["h2", "Wie ändere ich das Material eines Objekts (Gras, Holz, Metall, Wasser)?", "matiere-3d"],
  ["bloc", [["ul", [
    "Tippe auf eine Form (Würfel, Kugel, Boden, Rampe, Gelände…): Inspektor, Teil **{N:MATIÈRE}**: **{N:Couleur unie}**, **{N:Herbe}**, **{N:Pierre}**, **{N:Sable}**, **{N:Bois}**, **{N:Briques}**, **{N:Terre}**, **{N:Neige}**, **{N:Métal}**. **{N:Taille du motif (mètres)}** macht das Muster größer oder enger.",
    "**{N:Brille (éclaire autour de lui)}**: für eine Zauberkugel, einen Kristall, eine Lampe.",
    "Wasser ist ein eigenes Objekt: **{N:Ajouter}** → **{N:Formes 3D}** → **{N:Eau}** (eine durchsichtige Fläche mit Wellen; der Held bewegt sich darin langsamer).",
    "Während des Spiels oder bei einem importierten Modell: Knoten **{N:Matière d'un objet (3D)}** (glänzend oder matt, Metall, eigenes Licht)."]]]],

  ["h2", "Wie gebe ich der Figur ein Schwert in die Hand?", "epee-dans-la-main"],
  ["bloc", [["ol", [
    "Leg das Schwert in die Szene: **{N:Ajouter}** → **{N:Bibliothèque 3D}** → Reiter **{N:Armes}** (Schwert, großes Schwert, Schilde) oder ein importiertes Modell. Dreh es im Editor so, wie es gehalten werden soll.",
    "Blueprint: **{N:Au démarrage}** → **{N:Accrocher à une main (3D)}**: Objekt = das Schwert, **{N:Objet B}** = die Figur (ein animiertes 3D-Modell), **{N:Comment}**: **{N:Accrocher}**, **{N:Où}**: **{N:Main droite}**.",
    "Das Schwert folgt jeder Bewegung der Figur. Andere Stellen: **{N:Main gauche}**, **{N:Tête}** (ein Hut), **{N:Dos}** (eine Tasche), **{N:Pied droit}**, **{N:Pied gauche}**.",
    "Zum Loslassen: derselbe Knoten mit **{N:Comment}**: **{N:Décrocher}**. Wenn die Hand nicht gefunden wird: Schreib den Namen des Knochens in **{N:Nom exact de l'os (facultatif)}**."]]]],

  ["h2", "Wie mache ich eine Filmkamera (eine kurze Zwischenszene)?", "camera-cinema"],
  ["bloc", [["ul", [
    "Knoten **{N:Caméra cinéma (3D)}**: **{N:Objet}** = was du zeigen willst (eine Tür, die aufgeht, ein Boss, der kommt), **{N:Durée (secondes)}**, **{N:Distance (mètres)}**, **{N:Hauteur (mètres)}**. Danach geht die Kamera von selbst zum Helden zurück.",
    "**{N:Le héros attend}** = ja: Der Spieler kann sich in dieser Zeit nicht bewegen. Die nächsten Knoten starten danach.",
    "Beispiel: Der Held berührt einen Hebel → **{N:Bouger en douceur (3D)}** (die Tür geht hoch) → **{N:Caméra cinéma (3D)}** auf die Tür.",
    "Mehrere Einstellungen: **{N:Caméra à la place d'un objet (3D)}** (kleine versteckte Objekte dienen als Kameras) oder **{N:Caméra libre (3D)}**. **{N:Caméra 3D du héros}** gibt die Kamera danach dem Helden zurück."]]]],

  ["h2", "Woher weiß ich, was vor einem Objekt ist (oder ob es den Helden sieht)?", "devant-un-objet"],
  ["bloc", [["ul", [
    "**{N:Rayon : qu'y a-t-il devant ? (3D)}**: Ein unsichtbarer Strahl geht vom Objekt aus (**{N:Direction}**: **{N:Devant}**, **{N:Derrière}**, **{N:À gauche}**, **{N:À droite}**, **{N:En haut}**, **{N:En bas}**) bis zur **{N:Portée (mètres)}**. Ausgang **{N:Touche quelque chose}**: Das getroffene Objekt wird das beteiligte Objekt; sonst **{N:Rien}**.",
    "**{N:Seulement les objets du tag (vide = tout)}**: Andere Objekte werden nicht beachtet (eine Wand davor? ein Laserschuss?).",
    "**{N:Si l'objet en voit un autre (3D)}**: Sieht das Objekt **{N:Objet B}**? Nah genug, in seinem **{N:Champ de vision (degrés, 360 = tout autour)}**, nicht hinter einer Wand versteckt (**{N:Les murs cachent la vue}**). Ausgänge **{N:Le voit}** / **{N:Ne le voit pas}**.",
    "Setz sie hinter **{N:À chaque image}**, um die ganze Zeit zu prüfen (ein Wächter, der Alarm schlägt). Alle Objekte ringsum: **{N:Pour chaque objet proche (3D)}**."]]]],

  ["h2", "Wie mache ich ein 3D-Autospiel?", "jeu-de-voiture"],
  ["bloc", [["ul", [
    "Am einfachsten: **{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Voiture}**. Es wird der Held, wenn es noch keinen gibt: Joystick nach oben = Gas geben, nach unten = bremsen und dann rückwärts, links / rechts = lenken. Die Kamera geht hinter das Auto.",
    "Inspektor: **{N:Vitesse maxi (mètres par seconde)}** und **{N:Maniabilité (%)}**. Dein eigenes Automodell: **{N:Comment il bouge}** → **{N:Véhicule (voiture, kart… conduit au joystick)}**.",
    "Füge ein **{N:Terrain}** mit Hügeln hinzu, ein paar **{N:Caisse qui tombe}** und **{N:Ballon qui rebondit}**: Das Auto schiebt sie weg.",
    "Beispiele zum Öffnen: Startbildschirm → **{N:Exemples de jeux}** → **{N:Slalom en voiture}**, **{N:Course dans les collines}**.",
    "Um etwas anderes zu steuern (eine Murmel, ein Raumschiff): **{N:Déplacer au joystick (3D)}** und **{N:Caméra qui suit un objet (3D)}**, mit einem **{N:Joystick}** im HUD."]]]],

  ["h2", "Wie läuft mein 3D-Spiel auf einem kleinen Handy flüssiger?", "jeu-3d-fluide"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → **{N:NIVEAU DE QUALITÉ}**: **{N:Bas}** (so beginnt jede neue 3D-Szene). Und: **{N:OMBRES}** **{N:Aucune}**, **{N:DISTANCE D'AFFICHAGE}** **{N:Proche}**, **{N:LUMIÈRE}** **{N:Simple (rapide)}**.",
    "Teil **{N:QUALITÉ}**: Hak **{N:Limiter à 30 images par seconde}** an (ruhiger, das Handy wird weniger warm) und senke **{N:Finesse de l'image}**.",
    "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Qualité de l'image 3D}**: **{N:Automatique}** senkt die Schärfe nur, wenn das Gerät des Spielers nicht mitkommt. **{N:Bouton ⚙ du joueur (scènes 3D)}**: Der Spieler wählt selbst **{N:Bas}**, **{N:Moyen}** oder **{N:Haut}**.",
    "Weniger Objekte und animierte Figuren, weniger feine Modelle. Die Anzeige **{N:Charge}** im 3D-Editor sagt dir, ob deine Szene zu schwer für dein Gerät ist (grün, orange, rot): Tippe darauf, um Tipps zu bekommen."]]]],

  ["tip", "Es klappt nicht wie gedacht? Siehe [Mein Spiel funktioniert nicht](guide:depannage) und [Wo finde ich…?](guide:ou-trouver)."]
 ]
}
