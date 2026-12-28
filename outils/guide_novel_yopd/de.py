"""Guide « Le mode Novel » (YopD), allemand (mêmes blocs que fr.py). Traduit par Claude, pas relu."""
TITRE = "Der Novel-Modus: eine Geschichte aus Kärtchen"
MENU = "Der Novel-Modus"
SOUS_TITRE = "Überblick · mit Bildschirmfotos"
DESCRIPTION = "Baue in YopD eine Visual Novel wie einen Comic: Jedes Kärtchen ist eine echte Szene, du verbindest die Kärtchen, bestimmst, wann es weitergeht, und fügst Knoten nur hinzu, wenn du willst."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopD. Die Bildschirmfotos stammen aus Testversion 206, auf Französisch. Diese Seite wächst nach und nach."
PIED = "YopD · der Novel-Modus"
BLOCS = [
 ('h2', "Eine Geschichte, gebaut wie ein Comic", 'idee'),
 ('p', "Im Modus **{N:Novel}** ist deine Geschichte eine **Karte**: Jedes Kärtchen darauf ist eine Szene, und Pfeile verbinden sie. Du siehst deine ganze Geschichte auf einen Blick, mit ihren Wegen und ihren Enden."),
 ('p', "Jedes Kärtchen ist eine **echte YopD-Szene**: Hintergrund, Figuren, Dialog… und alles, was die Engine kann. Eine vollständige Geschichte mit Auswahlmöglichkeiten und mehreren Enden entsteht **ohne einen einzigen Knoten**. Knoten sind ein Extra, um eine Szene noch lebendiger zu machen."),

 ('h2', "1. Ein Novel-Projekt erstellen", 'creer'),
 ('ol', [
  "Tippe auf der Startseite von YopD auf **{N:+ Créer un projet...}**.",
  "Trage bei **{N:Nom du jeu}** einen Namen ein.",
  "Wähle bei **{N:Première scène}** die Option **{N:Novel}**.",
  "Wähle den Bildschirm: **{N:Paysage (couché)}** oder **{N:Portrait (debout)}**.",
  "Tippe auf **{N:Créer}**.",
 ]),
 ('img', 'novel_1.jpg', "Das Fenster {N:Nouveau projet}, {N:Novel} ist gewählt"),
 ('tip', "YopD legt für dich ein **{N:Écran titre}** (die Szene {N:Départ}) und das **{N:Menu du joueur}** an (Speicherstände, Verlauf, Auto-Lesen…). Das sind ganz normale Szenen: Ändere sie, wie du magst."),

 ('h2', "2. Die Karte der Geschichte", 'carte'),
 ('p', "Der Button **{N:Histoire}** oben öffnet die Karte. Jedes Kärtchen zeigt ein Bild seiner Szene."),
 ('img', 'novel_2.jpg', "Die Karte: {N:Écran titre}, dann „La rencontre“ (Die Begegnung), dann „Lina et Tom“ (Lina und Tom), das zu zwei Szenen führt"),
 ('ul', [
  "**Tippe** auf ein Kärtchen, um es zu wählen; **tippe noch einmal** darauf, um es zu öffnen.",
  "**Ziehe** ein Kärtchen, um es zu verschieben; ziehe den Hintergrund, um dich auf der Karte zu bewegen.",
  "Das Feld **{N:Scènes}** links: {N:+ Nouvelle}, {N:Ouvrir}, {N:Dupliquer}, {N:Renommer}, {N:Départ} (die Szene, mit der das Spiel beginnt), {N:Dupliquer sans les textes} (die Kopie behält Hintergrund, Figuren und Pfeile, aber nicht die Sätze) und {N:Supprimer}.",
  "Das **{N:Menu du joueur}** liegt abseits (mit dem Etikett „HUD“): Es erscheint über der ganzen Geschichte, du verbindest es nicht.",
 ]),

 ('h2', "3. Die Kärtchen verbinden", 'relier'),
 ('ol', [
  "Ziehe den kleinen Pfeil **▶** rechts an einem Kärtchen auf ein anderes: Die beiden Szenen sind verbunden.",
  "Lass den Pfeil an einer leeren Stelle los: YopD erstellt eine **neue Szene**, schon verbunden.",
  "Zwei Pfeile, die vom selben Kärtchen ausgehen, ergeben eine **Auswahl**: Die Linien werden orange.",
 ]),

 ('h2', "4. In einem Kärtchen: eine echte Szene", 'scene'),
 ('p', "Öffne ein Kärtchen: Es ist eine YopD-Szene mit ihrem Hintergrund und ihren Figuren. Eine Leiste unten enthält alles, was du zum Erzählen brauchst:"),
 ('img', 'novel_4.jpg', "Die Szene „Dans la maison“ (Im Haus) und die Leiste unten"),
 ('ul', [
  "**{N:Personnages}**: wer in der Szene ist.",
  "**{N:Dialogue}**: die Sätze in einer Tabelle (wer spricht, der Text, beim Antippen oder nach ein paar Sekunden).",
  "**{N:Suite de la scène|Suite}**: wann und mit welcher Szene die Geschichte weitergeht (siehe unten).",
  "**{N:Ambiance}**, **{N:Style}**: die Atmosphäre der Szene und das Aussehen der Texte.",
  "**{N:Chrono}**: begrenzte Zeit zum Antworten.",
  "**{N:Champ de texte}**: Der Spieler schreibt etwas (seinen Namen, einen Code…).",
  "**{N:Langues}**: die Geschichte in mehreren Sprachen.",
 ]),

 ('h2', "5. Das Fenster „Weiter“: wann die nächste Szene kommt", 'suite'),
 ('p', "Jeder Pfeil der Karte steht hier, mit dem Namen der Szene, zu der er führt. Bei jedem sagt **{N:quand :}**, was ihn auslöst:"),
 ('img', 'novel_5.jpg', "Die 5 Wege zur nächsten Szene"),
 ('ul', [
  "**{N:fin du dialogue}**: Es geht weiter, sobald der letzte Satz gelesen ist.",
  "**{N:une réponse}**: Ein Button erscheint, mit dem Text, den du schreibst (hier „Je vais vous aider !“, Ich helfe euch!).",
  "**{N:un chrono}**: Es geht nach ein paar Sekunden weiter.",
  "**{N:un toucher}**: Der Spieler tippt auf ein Objekt der Szene (eine Tür, einen Schlüssel…).",
  "**{N:une variable}**: Es geht weiter, wenn eine Variable den richtigen Wert hat (der richtige Code, genug Herzen…).",
 ]),
 ('p', "Unter einer Antwort ändert **{N:donne :}** eine Variable, wenn der Spieler sie wählt: zum Beispiel „amitie“ (Freundschaft) {N:ajoute} 1. So zählst du Freundschaftsherzen."),
 ('img', 'novel_3.jpg', "Zwei Antworten: Die erste gibt +1 für „amitie“"),
 ('ul', [
  "**{N:Choisir sur l'image}**: Setze die Antwort-Buttons im Bild dorthin, wo du willst.",
  "**{N:Voir la carte}**: zurück zur Karte der Geschichte.",
  "**{N:+ Lancer mon nœud}**: Statt zu einer Szene zu führen, startet der Pfeil einen deiner Knoten (zum Beispiel eine kleine Animation, bevor es weitergeht).",
 ]),
 ('tip', "All das klappt **ohne Knoten**: YopD liest die Pfeile von selbst. Eine ganze Geschichte mit Auswahlmöglichkeiten, Timern und mehreren Enden baust du mit der Karte und dem Fenster „{N:Suite de la scène|Suite}“."),

 ('h2', "6. Knoten, um mehr zu machen (wenn du willst)", 'noeuds'),
 ('p', "Da jedes Kärtchen eine echte Szene ist, kannst du ihre Seite **{N:Nœuds}** öffnen und alles hinzufügen, was YopD kann. Ein paar Ideen:"),
 ('ul', [
  "**Ein Video**: Setze ein Objekt {N:Vidéo} in die Szene, dann den Knoten {N:Jouer la vidéo} (ein Intro, eine Erinnerung, ein Fernseher…).",
  "**Animationen**: eine Figur, die hüpft, eine Tür, die aufgeht, mit {N:Jouer une animation}.",
  "**Ein Minispiel**: Eine Szene kann ein echtes kleines 2D-Spiel sein. Siehe [Ein Minispiel in deiner Geschichte](guide:novel#mini-jeu).",
  "**Die Novel-Knoten**: {N:Quand le dialogue est fini}, {N:Lancer le dialogue}, {N:Aller à la ligne du dialogue}, {N:Poser un choix}…",
 ]),
 ('p', "Was immer deine Fantasie sich ausdenkt: Die Karte erzählt die Geschichte, die Knoten machen sie lebendig."),

 ('h2', "7. Ein Minispiel in deiner Geschichte", 'mini-jeu'),
 ('p', "Ein Minispiel ist eine Szene wie jede andere: Tippe auf der Karte auf **{N:+ Nouvelle}** und baue dein Spiel darin. Wähle dann, wie es in die Geschichte kommt:"),
 ('ul', [
  "**Anstelle des Bildes** (am einfachsten): Verbinde die Szene davor mit einem Pfeil mit dem Minispiel, wie jedes andere Kärtchen.",
  "**Über dem Bild**: In der Szene der Geschichte der Knoten {N:Quand le dialogue est fini}, dann {N:Ouvrir le HUD} mit der Szene des Minispiels. Der Hintergrund bleibt dahinter.",
  "**In der Szene**: genauso, mit {N:Placer une scène} statt {N:Ouvrir le HUD}. Seine Objekte kommen in deine Szene, wie ein Prefab (den Button {N:→ Prefab} gibt es in einem Novel-Projekt nicht).",
 ]),
 ('img', 'novel_6.jpg', "Das Minispiel, geöffnet über dem Bild der Geschichte"),
 ('img', 'novel/{langue}/lancer.png', "In der Szene der Geschichte"),
 ('p', "**Zurück zur Geschichte**: Das entscheidet das Minispiel. Wenn der Spieler gewonnen hat, nimm {N:Aller à la scène} und wähle, wie es weitergeht. Variablen behalten ihren Wert: Punkte oder eine Entscheidung zählen auch danach noch."),
 ('img', 'novel/{langue}/gagner.png', "Im Minispiel: Der Spieler berührt den Bären, und die Geschichte geht weiter"),
 ('att', "Es kann nur ein HUD offen sein. Ist dein Minispiel ein HUD, öffne das **{N:Menu du joueur}** direkt vor {N:Aller à la scène} wieder, wie im Bild. Sonst beginnt das Minispiel in der nächsten Szene von vorn."),
 ('att', "Mit {N:Ouvrir le HUD} oder {N:Placer une scène} zeigt YopD seinen eigenen Joystick nicht. Füge der Szene des Minispiels einen **{N:Joystick}** und einen **{N:Bouton d'action}** hinzu."),
 ('att', "Der Pfeil „{N:une variable}“ wird nur einmal geprüft, am Ende des Dialogs. Aus einem Minispiel führt er nicht heraus: Nimm {N:Aller à la scène}."),
 ('p', "**Und in 3D?** Die Kärtchen eines Novel-Projekts sind in 2D. Um eine Geschichte und ein 3D-Spiel zu mischen, erstelle ein 2D- oder 3D-Projekt: Es nimmt beide Arten von Szenen an. Erzähle deine Geschichte mit den Knoten {N:Dire} und {N:Poser un choix}, ohne die Karte."),

 ('h2', "Wie geht es weiter?", 'plus'),
 ('p', "Möchtest du eine vollständige Geschichte sehen? Öffne auf der Startseite von YopD den Tab **{N:Exemples}** und lade „Wo ist Pompon?“ herunter: Timer, versteckter Schlüssel, Truhe mit Code, der Name des Spielers und 4 Enden."),
 ('p', "Du willst einen ganz eigenen Knoten? Lies [Einen Knoten mit einem Skript erstellen](guide:noeud-script)."),
]
