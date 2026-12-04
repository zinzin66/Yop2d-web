T = {
 "blocs": [
  ["h2", "{N:Au démarrage}, {N:À chaque image} oder {N:À chaque nouvelle scène}?", "demarrage-chaque-image"],
  ["bloc", [["ul", [
    "**{N:Au démarrage}**: **einmal**, wenn die Szene startet (und wieder nach **{N:Recommencer la scène}**). Zum Beispiel: Punktestand auf 0, Musik, Gegner aufstellen.",
    "**{N:À chaque image}**: **ununterbrochen**, etwa 60-mal pro Sekunde. Zum Beispiel: ein Text, der dem Finger folgt, prüfen, ob `vies <= 0`. Setz nie einen Sound, eine Musik oder das Erstellen von Objekten hinein.",
    "**{N:À chaque nouvelle scène}**: jedes Mal, wenn sich eine Szene öffnet, auch im **HUD**, das von einer Szene zur nächsten offen bleibt. Zum Beispiel: im HUD die Stoppuhr bei jedem Level zurücksetzen. In einer normalen Szene reicht **{N:Au démarrage}**.",
    "Um ab und zu etwas zu tun (alle 2 Sekunden): **{N:Répéter}**."]]]],
  ["h2", "{N:Condition}, {N:Si une variable…} oder {N:Si / Sinon}?", "condition-si-variable-si-sinon"],
  ["bloc", [["ul", [
    "**{N:Si une variable…}**: der einfachste. Du wählst die Variable, den Vergleich in einer Liste (ist mindestens, ist höchstens, ist gleich…) und die Zahl: Du musst nichts schreiben. Zum Beispiel: wenn `vies` höchstens 0 ist → **Wahr** → verloren. Er vergleicht nur Zahlen.",
    "**{N:Condition}**: Du **schreibst** den Vergleich, mit allem, was eine Formel kann: `score >= 10`, `player.x > 500`, `prenom = \"Léa\"`. Ausgänge **Wahr**, **Falsch** und **Danach** (hinterher, in beiden Fällen).",
    "**{N:Si / Sinon}**: **zwei** Bedingungen hintereinander: **Wenn** die 1. wahr ist, sonst **Sonst wenn** die 2. wahr ist, sonst **Sonst**. Zum Beispiel: Gold-, Silber- oder Bronzemedaille je nach Punktestand.",
    "Ein Ausgang pro Zahl (1, 2, 3…), bis zu 6 Fälle: **{N:Selon la valeur}**."]]]],
  ["h2", "{N:Déplacer un objet}, {N:Glisser vers}, {N:Pousser un objet}, {N:Pousser selon un angle} oder {N:Pousser (force physique)}?", "deplacer-glisser-pousser"],
  ["bloc", [["ul", [
    "**{N:Déplacer un objet}**: **teleportiert** das Objekt sofort nach X, Y. Zum Beispiel: den Spieler zurück an den Start setzen.",
    "**{N:Glisser vers}**: bringt es **sanft** nach X, Y, in der gewählten Zeit; die nächsten Knoten warten nicht. Zum Beispiel: ein Menü, das in den Bildschirm gleitet. Diese beiden gehen durch Wände.",
    "**{N:Pousser un objet}**: bewegt es um einen **kleinen Schritt** (X und Y werden zu seiner Position addiert); eine Figur bleibt an Wänden stehen. Wiederhole ihn (**{N:Doigt maintenu sur un objet}**, **{N:À chaque image}**), um voranzukommen. Zum Beispiel: ein Pfeil auf dem Bildschirm, der den Helden bewegt.",
    "**{N:Pousser selon un angle}**: **schickt** es in eine Richtung (0 = rechts, 90 = unten, 180 = links, 270 = oben): Es gleitet, wird langsamer und bleibt dann stehen; eine Wand hält es auch an. Ein Objekt, das nicht gefallen ist, fängt nicht an zu fallen. Zum Beispiel: eine Feder, die den Spieler schräg wegschleudert.",
    "**{N:Pousser (force physique)}**: nur für ein Objekt mit **{N:Physique réaliste}**: eine echte Kraft. „Ein Stoß“ = ein sofortiger Schubs (ein Tritt); „Dauerschub“ = in jedem Frame wiederholen (Rakete, Wind)."]]]],
  ["h2", "{N:Arrêter l'objet}, {N:Stopper les mouvements} oder {N:Arrêter le mouvement}?", "arreter-stopper"],
  ["bloc", [["ul", [
    "**{N:Arrêter l'objet}**: nimmt ihm sofort Tempo und Schübe und stoppt auch **{N:Avancer en continu}**, **{N:Poursuivre un objet}** und **{N:Fuir un objet}**. Zum Beispiel: ein Gegner, der von einem Eiszauber eingefroren wird.",
    "**{N:Stopper les mouvements}**: all das, **und dazu** **{N:Aller vers un objet (chemin)}**, **{N:Faire tourner l'objet en continu}** und **{N:Jouer le mouvement (étapes)}**. Der vollständigste. Zum Beispiel: alles einfrieren, wenn das Spiel verloren ist.",
    "**{N:Arrêter le mouvement}**: stoppt **nur** **{N:Jouer le mouvement (étapes)}** (eine Bewegung, die mit **{N:Créer un mouvement}** gemacht wurde). Zum Beispiel: eine bewegliche Brücke anhalten, wenn ein Knopf angetippt wird.",
    "Keiner der drei stoppt **{N:Suivre le parcours}** (nimm **{N:Arrêter le parcours}**) oder **{N:Glisser vers}**. Das Verhalten (Joystick, **{N:Patrouille (va-et-vient)}**…) läuft weiter: Um es zu ändern, nimm **{N:Changer le comportement}**."]]]],
  ["h2", "{N:Nombre aléatoire} (Knoten), {N:Nombre au hasard} (grünes Kabel) oder random()?", "nombre-aleatoire-hasard"],
  ["bloc", [["ul", [
    "**{N:Nombre aléatoire}** (Kategorie **{N:Variables & Inventaire}**): ein Knoten, der eine Zufallszahl **in eine Variable** legt. Zum Beispiel: ein Würfelwurf, `random(1, 6)` in die Variable `de`.",
    "`random(1, 6)`: zum Schreiben **in jede Formel**, mit dem Zeichen =: `=random(1, 6)`. Zum Beispiel: das X einer Münze, `=random(0, 800)`.",
    "**{N:Nombre au hasard}** (Kategorie **{N:Valeurs (fils verts)}**): ein grüner Knoten (ein Wert), den du mit **{N:Brancher une valeur}** an eine Einstellung anschließt, ohne etwas zu schreiben. Er wird jedes Mal neu gezogen.",
    "Alle drei geben **ganze Zahlen**, beide Grenzen eingeschlossen: `random(1, 6)` gibt 1, 2, 3, 4, 5 oder 6."]]]],
  ["h2", "{N:Transparence}, {N:Fondu} oder {N:Fondu de l'écran}?", "transparence-fondu"],
  ["bloc", [["ul", [
    "**{N:Transparence}**: ändert die Transparenz eines Objekts **sofort** (0 = unsichtbar, 1 = normal). Zum Beispiel: ein Geist auf 0.5.",
    "**{N:Fondu}**: dasselbe, aber **sanft**, in der gewählten Zeit; die nächsten Knoten warten nicht. Zum Beispiel: ein Titel, der in 1 Sekunde verschwindet.",
    "**{N:Fondu de l'écran}**: **Der ganze Bildschirm** wird zu einer Farbe oder kommt zurück; es geht von einer Szene zur nächsten weiter. Zum Beispiel: Abblenden auf Schwarz zwischen zwei Levels.",
    "Ein Objekt, das mit **{N:Transparence}** oder **{N:Fondu}** unsichtbar gemacht wurde, **reagiert noch auf Berührungen**: Um es wirklich zu verstecken, nimm **{N:Visibilité}**.",
    "Mit einer Form (Kreis, Stern…): **{N:Transition de l'écran (rond, étoile…)}** oder **{N:Changer de scène avec transition}**."]]]],
  ["h2", "{N:Objet Parent}, {N:Lier deux objets}, {N:Relier deux objets} (Physik) oder {N:Attacher deux objets (3D)}?", "parent-lier-relier-attacher"],
  ["bloc", [["ul", [
    "**{N:Objet Parent}** (Inspektor, Bereich **{N:Pour les nœuds (tag, parent)}**): Das Objekt wird das **Kind** eines anderen und folgt ihm überallhin, im Editor und im Spiel; es wird mit ihm versteckt. Es geht auch so: lange auf seinen Namen in der Objektliste drücken und ihn dann auf das Elternobjekt ziehen. Zum Beispiel: ein Hut auf einer Figur.",
    "**{N:Lier deux objets}** (Kategorie **{N:Objets (créer, détruire, tirer)}**): dasselbe **während des Spiels**: Objekt A wird das Kind von B (es folgt B und dreht sich mit). Zum Beispiel: Der Held hebt ein Schwert auf, das ihm dann folgt. Einstellung **Aktion** „Lösen: A folgt niemandem mehr“ zum Loslassen.",
    "**{N:Relier deux objets}** (Kategorie **{N:Physique}**): eine echte **physikalische** Verbindung in 2D (Scharnier, Stange, Feder, Seil, Rad…) zwischen Objekten mit **{N:Physique réaliste}**: Sie schwingen, ziehen, federn. Zum Beispiel: ein Pendel, eine Brücke aus Brettern. **{N:Couper une liaison}** löst sie wieder.",
    "**{N:Attacher deux objets (3D)}**: dasselbe in **3D** (Scharnier, Kugelgelenk, Feder, verschweißt), mit 3D-Physik-Objekten; **{N:Détacher (3D)}** trennt sie. Zum Beispiel: eine Tür, die schwingt. Um ein Objekt in der Hand zu halten: **{N:Accrocher à une main (3D)}**."]]]],
  ["h2", "{N:Mettre le jeu en pause}, {N:Vitesse du jeu (ralenti)} oder {N:Arrêt sur image (impact)}?", "pause-ralenti-arret"],
  ["bloc", [["ul", [
    "**{N:Mettre le jeu en pause}**: Die Szene hält an (Bewegungen, Timer, Musik) bis **{N:Reprendre le jeu}** (oder einem Szenenwechsel). Die Pause-Knöpfe kommen in ein HUD. Zum Beispiel: ein Pausenmenü, sieh dir [Ein Pausenmenü](guide:faire-pause) an.",
    "**{N:Vitesse du jeu (ralenti)}**: Das ganze Spiel läuft langsamer oder schneller (1 = normal, 0.5 = Zeitlupe, 2 = doppelt so schnell) und **bleibt so**, bis du wieder 1 einstellst oder die Szene wechselt. Zum Beispiel: Zeitlupe, wenn der Held über den Boss springt.",
    "**{N:Arrêt sur image (impact)}**: friert (fast) das ganze Spiel für einen **ganz kurzen Moment** ein, dann geht das Spiel **von selbst** weiter. Zum Beispiel: 0.06 Sekunden, wenn ein Gegner explodiert, damit der Treffer mehr Wucht hat."]]]],
  ["h2", "Spiel-, Szenen- oder Objektvariable?", "variable-jeu-objet"],
  ["bloc", [["ul", [
    "**Spielvariable** (**{N:VARIABLES DU JEU}**, oder **{N:Nouvelle variable…}** in den Einstellungen eines Knotens): **ein einziger Wert** für das ganze Spiel, der von einer Szene zur nächsten bleibt. Zum Beispiel: `score`, `vies`.",
    "**Szenenvariable** (**{N:Nouvelle variable}** → **{N:De cette scène}**): Es gibt sie nur in dieser Szene, und sie **bekommt bei jedem Öffnen der Szene wieder ihren Startwert**. Zum Beispiel: die Zahl der Gegner, die in diesem Level besiegt werden müssen.",
    "**Objektvariable**: **Jedes Objekt hat seine eigene**, und jede Kopie auch. Zum Beispiel: das Leben (`vie`) jedes Gegners. Man erstellt sie mit einem Knoten: **{N:Donner de la vie à l'objet}** (`vie`), **{N:Modifier une statistique}** (ein Name, wie du willst) oder **{N:Donner les valeurs d'une ligne (tableau)}**.",
    "Ohne Knoten anlegen: Tippe auf das Objekt, dann im Inspektor **{N:Pour les nœuds (tag, parent)}** → **{N:VARIABLES DE L'OBJET}** → **{N:Ajouter une variable}** (Name, Typ, Startwert).",
    "Um sie in einer Formel zu lesen: der Name des Objekts, ein Punkt, dann die Variable: `=ennemi.vie`, oder `=implique.vie` für das beteiligte Objekt (das berührte Objekt).",
    "Um sie zu ändern: **{N:Modifier une statistique}**; um sie zu prüfen: **{N:Si la statistique…}**. Sieh dir auch [Eine Variable erstellen und benutzen](guide:faire-variable) an.",
    "**{N:Ajouter à une variable}** und **{N:Modifier une variable}** ändern sie auch: Wähle sie in der Liste **{N:Variable}** in der Gruppe **{N:Variables des objets (colonnes des tableaux…)}** und ziele in **{N:①  Sur quoi ?}** auf das Objekt."]]]],
  ["h2", "{N:Sauvegarder l'état} oder {N:Sauvegarder les variables dans un fichier}?", "sauvegarder-etat-fichier"],
  ["bloc", [["ul", [
    "**{N:Sauvegarder l'état}**: ein **Checkpoint** während des Spiels. Er merkt sich die Objekte der Szene und die Spielvariablen; **{N:Restaurer l'état}** stellt alles wieder so her, wie es in diesem Moment war. Nur ein Checkpoint auf einmal, und alles ist weg, wenn das Spiel geschlossen wird. Zum Beispiel: eine Fahne in der Mitte des Levels.",
    "**{N:Sauvegarder les variables dans un fichier}**: schreibt die Variablen **auf das Handy**: Sie sind noch da, wenn der Spieler das Spiel wieder öffnet. **{N:Charger les variables depuis un fichier}** holt sie zurück. Die Position der Objekte wird nicht gespeichert. Zum Beispiel: der beste Punktestand, das erreichte Level.",
    "So geht's: [Den Punktestand behalten (speichern)](guide:faire-sauvegarde)."]]]],
  ["h2", "{N:Tombe et rebondit} oder {N:Physique réaliste}?", "tombe-physique-realiste"],
  ["bloc", [["ul", [
    "**{N:Tombe et rebondit}** (in **{N:⚙ Comportement de l'objet}**): einfach und leicht. Das Objekt fällt gerade nach unten, prallt mehr oder weniger ab (**{N:Rebond}**, **{N:Gravité}**) und bleibt auf Objekten mit **{N:Sol / mur}** liegen. Es dreht sich nicht und rollt nicht. Zum Beispiel: eine fallende Frucht, eine hüpfende Münze.",
    "**{N:Physique réaliste}**: wie im echten Leben. Das Objekt rollt, dreht sich, stapelt sich, schiebt die anderen. Einstellungen: **{N:Type d'objet}**, **{N:Matière}** (Holz, Eis, Gummi…), **{N:Poids}**, **{N:Rebond}**… Zum Beispiel: ein Kistenstapel, der einstürzt.",
    "Nur Objekte mit **{N:Physique réaliste}** funktionieren mit **{N:Relier deux objets}**, **{N:Pousser (force physique)}**, **{N:Explosion (souffle physique)}** und **{N:Au choc (physique)}**."]]]],
 ],
}
