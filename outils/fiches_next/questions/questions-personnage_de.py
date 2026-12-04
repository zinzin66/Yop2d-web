T = {
 "titre_page": "Fragen zur Figur und zur Steuerung | Yop2D Next",
 "description": "Joystick, Aktionstaste, Rennen, Doppelsprung, zwei Spieler, Gamepad, Figur aus Teilen, sprechendes Porträt, Kontrollpunkt, Trampolin: Antworten für Yop2D Next.",
 "h1": "Fragen zur Figur und zur Steuerung",
 "carte": ["Fragen zur Figur", "Joystick, Knöpfe, Doppelsprung, Gamepad, Kontrollpunkt…"],
 "blocs": [
  ["p", "Dein Held, seine Steuerung auf dem Bildschirm und seine Bewegungen: Hier sind die häufigsten Fragen. Die Einstellungen des Helden sind in **{N:⚙ Comportement de l'objet}** (siehe [Fragen zum Verhalten](guide:questions-comportement))."],
  ["tip", "Ein Wort, das du nicht verstehst? Schau in [Die Wörter von Yop2D](guide:glossaire)."],
  ["h2", "Wie füge ich einen Joystick hinzu?", "ajouter-joystick"],
  ["bloc", [["ul", [
    "Knopf **{N:Ajouter}** (+) → **{N:Interactifs}** → **{N:Joystick}**, dann **{N:Ajouter}**. Leg ihn unten links auf den Bildschirm.",
    "Dein Held muss eine **{N:Personnage de plateforme}** oder eine **{N:Personnage vu de dessus}** sein, mit **{N:Commandes}** auf **{N:Joystick}**: Er folgt ihm von selbst, du brauchst keinen Knoten.",
    "In 3D hat die **{N:Personnage à la 3e personne}** ihren Joystick schon auf dem Bildschirm. Für ein anderes 3D-Objekt: der Knoten **{N:Déplacer au joystick (3D)}**.",
    "Für deine eigenen Knoten: **{N:Si joystick}** oder die Formeln `=joystick.x` und `=joystick.y` (von -1 bis 1)."]]]],
  ["h2", "Wie füge ich eine Aktionstaste hinzu (schießen, springen)?", "bouton-action"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Interactifs}** → **{N:Bouton d'action}**: ein runder Knopf, wie auf einem Gamepad. Gib ihm einen Namen, zum Beispiel **schiessen**.",
    "Im **{N:Blueprint}**: **{N:Au clic sur un objet}** (Objekt **schiessen**) → was du willst: **{N:Tirer un objet}**, **{N:Jouer un son}**…",
    "Um weiterzuschießen, solange der Finger draufbleibt: **{N:Doigt maintenu sur un objet}** → **{N:Pas plus d'une fois toutes les…}** (0,3 Sekunden) → **{N:Tirer un objet}**.",
    "Zum Springen brauchst du keinen Knoten: [Mit einem Knopf springen](guide:faire-sauter-bouton). Zum Schießen: [Ein Geschoss abfeuern](guide:faire-tirer)."]]]],
  ["h2", "Wie lasse ich den Helden rennen, solange ein Knopf gedrückt ist?", "courir"],
  ["bloc", [["ol", [
    "Leg eine **{N:Bouton d'action}** hin und nenn sie **rennen**.",
    "**{N:Doigt maintenu sur un objet}** (rennen) → **{N:Changer le comportement}** (dein Held, **{N:Vitesse}**: **{N:Rapide}**).",
    "**{N:Fin de clic}** → **{N:Changer le comportement}** (dein Held, **{N:Vitesse}**: **{N:Normale}**): Wenn der Finger loslässt, geht er wieder.",
    "Für feinere Geschwindigkeiten (Schlamm, Bonus): **{N:La vitesse suit une variable (en %)}** in **{N:⚙ Comportement de l'objet}**."]]]],
  ["h2", "Wie mache ich einen Doppelsprung?", "double-saut"],
  ["bloc", [["ol", [
    "Der Held (**held**): **{N:Personnage de plateforme}**, mit einem Knopf **springen** in **{N:Bouton pour sauter}** (siehe [Mit einem Knopf springen](guide:faire-sauter-bouton)). Diese Einstellung macht den ersten Sprung.",
    "Leg eine Variable **sprünge** an: **{N:Nombre entier}**, Startwert 0.",
    "**{N:Au clic sur un objet}** (springen) → **{N:Si au sol}** (held) → Ausgang Falsch → **{N:Si une variable…}** (sprünge gleich 0) → Ausgang Wahr → **{N:Impulsion (saut)}** (held, -15) → **{N:Modifier une variable}** (sprünge = 1).",
    "**{N:À chaque image}** → **{N:Si au sol}** (held) → Ausgang Wahr → **{N:Modifier une variable}** (sprünge = 0): Wieder am Boden kann er wieder zweimal springen."]]]],
  ["h2", "Wie spielen zwei Spieler auf demselben Tablet?", "deux-joueurs"],
  ["bloc", [["ul", [
    "Held 1: **{N:Commandes}** auf **{N:Joystick}**, mit einem **{N:Joystick}** links auf dem Bildschirm.",
    "Held 2: **{N:Commandes}** auf **{N:Boutons}**, mit seinen Knöpfen rechts: **{N:Bouton gauche}**, **{N:Bouton droite}**, **{N:Bouton pour sauter}**…",
    "Jeder Spieler legt seine Finger auf seine eigene Seite: Mehrere Finger gleichzeitig gehen.",
    "Yop2D Next kann noch keinen zweiten Joystick mit einem zweiten Helden verbinden: Alle Helden mit **{N:Joystick}** folgen dem ersten."]]]],
  ["h2", "Wie spiele ich mit einem Gamepad?", "manette"],
  ["bloc", [["ul", [
    "Schließ das Gamepad an (USB-Kabel oder Bluetooth): Du musst nichts einstellen, es geht sofort, in 2D und in 3D.",
    "Der linke Stick oder das Steuerkreuz wirken wie der Joystick auf dem Bildschirm: Der Held mit **{N:Joystick}** folgt ihnen.",
    "Taste A = springen, B = Aktion, X = rennen: Sie wirken wie ein Finger auf den Knöpfen deines Spiels, deren Name mit **jump** (oder saut), **action**, **run** (oder courir) anfängt. B startet auch das Ereignis **{N:Au bouton Action}**.",
    "In 3D dreht der rechte Stick die Kamera."]]]],
  ["h2", "Wie mache ich eine Figur aus Teilen, die läuft?", "personnage-morceaux"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Outils}** → **{N:Atelier personnage}**.",
    "**{N:Nouveau : découper mon image (une seule image)}** (eine Figur von der Seite) oder **{N:Nouveau : j'ai déjà les morceaux (une image par morceau)}**.",
    "Schneide die Teile mit dem Finger aus (Kopf, Körper, Arme, Beine), dann setz die Kreise auf die Gelenke: **{N:Poser pour moi}** macht das für dich.",
    "**{N:3 Animer}**: Hak die **{N:Mouvements prêts}** an, die du willst (gehen, springen, angreifen…).",
    "**{N:4 Dans le jeu}**: **{N:Poser dans la scène}** (sie wird live animiert) oder **{N:Créer les animations}**: Animationen, die die **{N:Personnage de plateforme}** von selbst erkennt."]]]],
  ["h2", "Wie mache ich ein Porträt, das spricht und blinzelt?", "portrait"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Outils}** → **{N:Portrait animé}** → **{N:Nouveau portrait (une image d'un personnage vu de face)}**.",
    "**{N:1 Visage}**: Zeichne um den Kopf, die Augen und den Mund herum (oder **{N:Trouver pour moi}**). **{N:2 Expressions}**: Füge fröhlich, traurig… mit **{N:Nouvelle expression}** hinzu.",
    "**{N:4 Dans le jeu}** → **{N:Poser dans la scène}**: Es blinzelt, neigt den Kopf und atmet von selbst.",
    "Knoten: **{N:Faire parler (portrait)}** (der Mund bewegt sich für die gewählte Zeit), **{N:Changer l'expression (portrait)}**, **{N:Pencher la tête (portrait)}**. Mit **{N:Dire une phrase}** bewegt sich der Mund schon von selbst."]]]],
  ["h2", "Wie lasse ich eine Figur auf etwas schauen oder zielen?", "regarder-viser"],
  ["bloc", [["ul", [
    "Für eine Figur aus der **{N:Atelier personnage}**, die in der Szene liegt (kein einfaches Bild).",
    "**{N:Regarder vers (personnage)}**: Sie dreht den Kopf zum Finger oder zu einem Objekt (**{N:Objet B}**), ohne mit dem Laufen aufzuhören.",
    "**{N:Viser avec le bras (personnage)}**: Sie zeigt mit dem vorderen Arm auf den Finger oder das Objekt, zum Schießen oder Zeigen. Stell „An“ auf nein, um aufzuhören.",
    "Bei einem einfachen Bild dreht sich das ganze Objekt: **{N:Orienter vers}** (ein Geschützturm, der auf den Spieler zielt)."]]]],
  ["h2", "Woher weiß ich, ob der Held am Boden ist oder sich bewegt?", "au-sol-en-mouvement"],
  ["bloc", [["ul", [
    "**{N:Si au sol}**: Ausgang Wahr, wenn das Objekt auf einem Boden steht (**{N:Sol / mur}**, Plattform), Falsch, wenn es in der Luft ist. Geht auch in 3D.",
    "**{N:Si en mouvement}**: Wahr, wenn sich das Objekt seit dem letzten Frame bewegt hat.",
    "Setz sie hinter **{N:À chaque image}** oder hinter ein Tippen: nur am Boden springen, Schrittgeräusche nur beim Gehen…"]]]],
  ["h2", "Wie lasse ich den Helden an der letzten Fahne wieder erscheinen (Kontrollpunkt)?", "checkpoint"],
  ["bloc", [["ol", [
    "Dein Held heißt **heros**. Leg 2 Variablen **posx** und **posy** an (**{N:Nombre à virgule}**).",
    "**{N:Au démarrage}** → **{N:Modifier une variable}** (posx, `=heros.x`) → **{N:Modifier une variable}** (posy, `=heros.y`).",
    "Eine Fahne mit dem Tag **fahne**: **{N:Quand un objet touche un tag}** (heros, fahne) → dieselben zwei **{N:Modifier une variable}**.",
    "Eine **{N:Zone}** ganz unten im Level, mit dem Tag **leere**: **{N:Quand un objet touche un tag}** (heros, leere) → **{N:Déplacer un objet}** (heros, X `=posx`, Y `=posy`).",
    "In 3D ist das schon fertig: Leg einen **{N:Point de passage}** hin (**{N:Ajouter}** → **{N:Formes 3D}**) und wähle **{N:Vide autour des sols}** in **{N:Réglages de la scène 3D}**. Ein Held, der herunterfällt, kommt von selbst dorthin zurück, und **{N:Quand le héros tombe}** startet."]]]],
  ["h2", "Wie mache ich ein Trampolin, das den Helden ganz hoch schickt?", "trampoline"],
  ["bloc", [["ul", [
    "Leg das Trampolin hin, gib ihm den Tag **trampolin** und das Verhalten **{N:Sol / mur}**: Der Held landet darauf.",
    "**{N:Quand un objet touche un tag}** (held, trampolin) → **{N:Impulsion (saut)}** (held, -28).",
    "Eine negative Zahl geht nach oben: Je größer sie ist, desto höher der Sprung (ein Sprung auf **{N:Moyen}** ist ungefähr -18).",
    "Damit es nur federt, wenn er von oben draufspringt: die Einstellung **{N:Côté touché}** desselben Knotens, auf unten."]]]],
  ["tip", "Schon Schritt für Schritt erklärt: [Mit einem Knopf springen](guide:faire-sauter-bouton), [Die Sprunghöhe ändern](guide:faire-hauteur-saut), [Animation, die der Bewegung folgt](guide:faire-animations), [Eine Kamera, die dem Helden folgt](guide:faire-camera), [Ein Spiel mit Ansicht von oben](guide:faire-vue-dessus), [Ein Objekt, das fällt](guide:faire-chute)."]
 ]
}
