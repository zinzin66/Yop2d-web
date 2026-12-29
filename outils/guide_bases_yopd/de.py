"""Page « Les bases avec les nœuds » (YopNext), langue : de. Mini fiches de quelques nœuds. Mise en forme : voir outils/generer_yopd.py ; recettes et images : recettes.py."""
TITRE = "Die Grundlagen mit Knoten"
MENU = "Die Grundlagen mit Knoten"
SOUS_TITRE = "Mini-Karten: ein Bild, ein paar Knoten, die Einstellungen. Das ist alles."
DESCRIPTION = "Mini-Karten für den Einstieg in YopNext: ein Objekt bewegen, springen, Punkte, Leben, Szene wechseln, Ton abspielen… Ein Bild der verbundenen Knoten und ihre Einstellungen."
DEPUIS = "Die Namen **btn1**, **player**, **coin**… sind Beispiele: Nimm die Namen deiner Objekte."
PIED = "YopNext · Die Grundlagen mit Knoten"
BLOCS = [

 ('h2', "Ein Objekt mit einem Knopf bewegen", 'deplacer-bouton'),
 ('p', "Bei jedem Tippen auf **btn1** geht **player** einen Meter nach rechts."),
 ('img', 'bases/{langue}/deplacer_bouton.png', "{N:Au clic sur un objet} → {N:Déplacer de}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: wähle **btn1**.",
  "**{N:Déplacer de}**: wähle **player**, **{N:X en plus}** = 1, **{N:Y en plus}** = 0.",
 ]),
 ('tip', "Nach links: X = -1. Nach oben: X = 0 und Y = 1. Die Entfernungen sind in Metern: Mit 10 wäre das Objekt schnell aus dem Bild."),

 ('h2', "Sich bewegen, solange man drückt", 'tenir'),
 ('p', "**player** bewegt sich, solange der Finger auf **btn1** bleibt, und hält an, wenn man ihn hebt."),
 ('img', 'bases/{langue}/tenir.png', "{N:Au clic sur un objet} → {N:Avancer} · {N:Fin de clic sur un objet} → {N:Arrêter}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: wähle **btn1**.",
  "**{N:Avancer}**: wähle **player**, 3 m/s.",
  "**{N:Fin de clic sur un objet}**: wähle **btn1**.",
  "**{N:Arrêter}**: wähle **player**.",
 ]),
 ('tip', "Das sind zwei kleine getrennte Ketten. Nach links geht es mit -3."),

 ('h2', "Mit einem Knopf springen", 'sauter'),
 ('p', "Bei jedem Tippen auf **btn1** springt **player**."),
 ('img', 'bases/{langue}/sauter.png', "{N:Au clic sur un objet} → {N:Sauter}"),
 ('ul', [
  "**Vorher**: Das Verhalten von **player** ist **{N:Tombe (gravité)}**, das des Bodens ist **{N:Solide (ne bouge pas)}**.",
  "**{N:Au clic sur un objet}**: wähle **btn1**.",
  "**{N:Sauter}**: wähle **player**, 2 m.",
 ]),
 ('tip', "Mit dem [Verhalten](guide:comportement) **{N:Personnage de plateforme}** ist der Sprungknopf schon da: Du brauchst keinen Knoten."),

 ('h2', "Die Punkte anzeigen", 'afficher-score'),
 ('p', "Jedes Tippen auf **btn1** gibt 1 Punkt, und der Text auf dem Bildschirm ändert sich von selbst."),
 ('img', 'bases/{langue}/afficher_score.png', "{N:Au clic sur un objet} → {N:Ajouter à variable}"),
 ('ul', [
  "**Vorher**: Erstelle eine Variable **score**, eine ganze Zahl, die bei 0 beginnt ([so geht es](guide:variables)).",
  "**{N:Texte}**: Setze ein Objekt **{N:Texte}** und schreibe `Score: {score}` hinein. Im Spiel wird `{score}` zur Zahl. Ganz ohne Knoten!",
  "**{N:Au clic sur un objet}**: wähle **btn1**.",
  "**{N:Ajouter à variable}**: wähle **score**, **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "Das klappt mit allen deinen Variablen, zum Beispiel `Lives: {lives}`."),

 ('h2', "Eine Münze einsammeln", 'ramasser'),
 ('p', "Wenn **player** eine Münze berührt, verschwindet sie und die Punkte steigen um 1. Diese 3 Knoten reichen für alle Münzen."),
 ('img', 'bases/{langue}/ramasser.png', "{N:Quand touche un tag} → {N:Détruire} → {N:Ajouter à variable}"),
 ('ul', [
  "**Vorher**: Schreibe in den Einstellungen jeder Münze **coin** in das Feld **{N:Tag}**. Das ist ein Etikett, das mehrere Objekte teilen.",
  "**{N:Quand touche un tag}**: wähle **player**, **{N:Tag}** = **coin**.",
  "**{N:Détruire}**: wähle **{N:L'objet concerné}**. Das ist die Münze, die gerade berührt wurde.",
  "**{N:Ajouter à variable}**: wähle **score**, **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "Für einen Ton verbinde am Ende **{N:Jouer un son}**."),

 ('h2', "Ein Leben verlieren", 'perdre-vie'),
 ('p', "Wenn **player** einen Gegner berührt, verliert er ein Leben."),
 ('img', 'bases/{langue}/perdre_vie.png', "{N:Quand touche un tag} → {N:Ajouter à variable}"),
 ('ul', [
  "**Vorher**: Erstelle eine Variable **lives**, die bei 3 beginnt, und schreibe **enemy** in das Feld **{N:Tag}** jedes Gegners.",
  "**{N:Quand touche un tag}**: wähle **player**, **{N:Tag}** = **enemy**.",
  "**{N:Ajouter à variable}**: wähle **lives**, **{N:Combien en plus}** = -1.",
 ]),
 ('tip', "Um ein Leben zu gewinnen, nimm 1 statt -1."),

 ('h2', "Neu starten, wenn keine Leben mehr da sind", 'recommencer'),
 ('p', "Sobald **lives** bei 0 ist, beginnt das Spiel von vorn, mit allen Leben."),
 ('img', 'bases/{langue}/recommencer.png', "{N:Variable changée} → {N:Si variable} → {N:Recommencer le jeu}"),
 ('ul', [
  "**{N:Variable changée}**: wähle **lives**.",
  "**{N:Si variable}**: wähle **lives**, **{N:est au plus}**, 0.",
 ]),
 ('tip', "Verbinde den letzten Knoten mit dem Ausgang **{N:oui}**. Diese Karte gehört zu „Ein Leben verlieren“."),

 ('h2', "Etwas tun, wenn die Punkte 10 erreichen", 'score-10'),
 ('p', "Sobald **score** bei 10 ist, erscheint eine Nachricht."),
 ('img', 'bases/{langue}/score_10.png', "{N:Variable changée} → {N:Si variable} → {N:Petit message}"),
 ('ul', [
  "**{N:Variable changée}**: wähle **score**.",
  "**{N:Si variable}**: wähle **score**, **{N:est égale à}**, 10.",
  "**{N:Petit message}**: **{N:Le texte}** = **Gewonnen!**",
 ]),
 ('tip', "Wenn die Punkte von 9 auf 12 springen können, wähle **{N:est au moins}** statt **{N:est égale à}**. Verbinde den letzten Knoten mit dem Ausgang **{N:oui}**."),

 ('h2', "Die Szene wechseln", 'changer-scene'),
 ('p', "Ein Tippen auf **btn1** öffnet eine andere Szene."),
 ('img', 'bases/{langue}/changer_scene.png', "{N:Au clic sur un objet} → {N:Aller à la scène}"),
 ('ul', [
  "**Vorher**: Erstelle die zweite Szene.",
  "**{N:Au clic sur un objet}**: wähle **btn1**.",
  "**{N:Aller à la scène}**: wähle **Level 2**.",
 ]),
 ('tip', "Für einen sanfteren Wechsel nimm den Knoten **{N:Aller à la scène en fondu}**."),
 ('tip', "Im Editor kommst du schnell von einer Szene zur anderen: Tippe oben auf den Namen der Szene, dann tippe **zweimal** auf die gewünschte Szene. Sie öffnet sich und das Fenster schließt sich."),

 ('h2', "Ein Objekt verstecken und zeigen", 'cacher-montrer'),
 ('p', "**btn1** versteckt **player**, **btn2** holt ihn zurück."),
 ('img', 'bases/{langue}/cacher_montrer.png', "{N:Au clic sur un objet} → {N:Cacher} · {N:Au clic sur un objet} → {N:Montrer}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: wähle **btn1**.",
  "**{N:Cacher}**: wähle **player**.",
  "**{N:Au clic sur un objet}**: wähle **btn2**.",
  "**{N:Montrer}**: wähle **player**.",
 ]),
 ('tip', "Mit **{N:Détruire}** ist das Objekt endgültig weg. Mit **{N:Cacher}** kann es zurückkommen."),

 ('h2', "Einen Ton abspielen", 'jouer-son'),
 ('p', "Bei jedem Tippen auf **btn1** hört man einen Ton."),
 ('img', 'bases/{langue}/jouer_son.png', "{N:Au clic sur un objet} → {N:Jouer un son}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: wähle **btn1**.",
  "**{N:Jouer un son}**: wähle **{N:Pièce}**.",
 ]),
 ('tip', "Die Töne, die du deinem Projekt hinzugefügt hast, stehen in derselben Liste."),

 ('h2', "Warten, dann handeln", 'attendre'),
 ('p', "2 Sekunden nach dem Tippen auf **btn1** verschwindet **player**."),
 ('img', 'bases/{langue}/attendre.png', "{N:Au clic sur un objet} → {N:Attendre} → {N:Cacher}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: wähle **btn1**.",
  "**{N:Attendre}**: 2 s.",
  "**{N:Cacher}**: wähle **player**.",
 ]),
 ('tip', "Während des Wartens läuft der Rest des Spiels weiter."),

 ('h2', "Eine Kugel schießen", 'tirer'),
 ('p', "Bei jedem Tipp auf **btn1** schießt **player** eine Kugel nach vorn."),
 ('img', 'bases/{langue}/tirer.png', "{N:Au clic sur un objet} → {N:Tirer}"),
 ('ul', [
  "**Vorher**: Setze ein Objekt **bullet** außerhalb des Bildschirms. Es ist die Vorlage: Jeder Schuss macht eine Kopie davon.",
  "**{N:Au clic sur un objet}**: wähle **btn1**.",
  "**{N:Tirer}**: wähle **player**, **bullet**, 8 m/s.",
 ]),
 ('tip', "In **{N:Tirer}** wählst du zuerst, wer schießt, dann die Kugel. Die Kugel verschwindet von selbst, wenn sie den Bildschirm verlässt."),

 ('h2', "Einen Gegner mit einer Kugel zerstören", 'toucher-ennemi'),
 ('p', "Wenn eine Kugel einen Gegner berührt, verschwindet der Gegner."),
 ('img', 'bases/{langue}/toucher_ennemi.png', "{N:Quand touche un tag} → {N:Détruire}"),
 ('ul', [
  "**Vorher**: Schreibe **enemy** in das Feld **{N:Tag}** jedes Gegners.",
  "**{N:Quand touche un tag}**: wähle **bullet**, **{N:Tous ses pareils}**, **{N:Tag}** = **enemy**.",
  "**{N:Détruire}**: wähle **{N:L'objet concerné}**. Das ist der Gegner, der gerade getroffen wurde.",
 ]),
 ('tip', "Diese Karte gehört zu „Eine Kugel schießen“. Für Punkte verbinde am Ende **{N:Ajouter à variable}**."),

 ('h2', "Ein Gegner, der den Spieler verfolgt", 'poursuivre'),
 ('p', "Sobald das Spiel beginnt, läuft der Gegner auf **player** zu und folgt ihm überallhin."),
 ('img', 'bases/{langue}/poursuivre.png', "{N:Au démarrage} → {N:Poursuivre}"),
 ('ul', [
  "**{N:Poursuivre}**: wähle **enemy**, **player**, 2 m/s.",
 ]),
 ('tip', "Wähle zuerst, wer verfolgt, dann, wer verfolgt wird. Lass den Gegner langsamer als den Spieler, damit dieser eine Chance hat."),

 ('h2', "Gegner erscheinen lassen", 'apparaitre'),
 ('p', "Alle 2 Sekunden fällt ein neuer Gegner vom oberen Bildschirmrand, nie an derselben Stelle."),
 ('img', 'bases/{langue}/apparaitre.png', "{N:Toutes les} → {N:Créer une copie à} · {N:Nombre au hasard}"),
 ('ul', [
  "**Vorher**: Setze ein Objekt **enemy** außerhalb des Bildschirms, mit dem [Verhalten](guide:comportement) **{N:Tombe (gravité)}**. Es ist die Vorlage.",
  "**{N:Toutes les}**: 2 s.",
  "**{N:Créer une copie à}**: wähle **enemy**, **{N:Y}** = 5.",
  "**{N:Nombre au hasard}**: **{N:De}** = -6, **{N:À}** = 6. Verbinde seine grüne Raute mit dem Feld **{N:X}**.",
 ]),
 ('tip', "Der grüne Knoten liefert jedes Mal eine andere Zahl. Sollen die Gegner immer an derselben Stelle kommen, entferne ihn und schreibe eine Zahl in **{N:X}**."),

 ('h2', "Ein Objekt antippen, damit es verschwindet", 'toucher-detruire'),
 ('p', "Du tippst auf den Ballon: Er verschwindet und du bekommst 1 Punkt."),
 ('img', 'bases/{langue}/toucher_detruire.png', "{N:Au clic sur un objet} → {N:Détruire} → {N:Ajouter à variable}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: wähle **balloon**.",
  "**{N:Détruire}**: wähle **balloon**.",
  "**{N:Ajouter à variable}**: wähle **score**, **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "Ein Objekt lässt sich wie ein Button antippen: Du musst keinen Button darüberlegen."),

 ('h2', "Ein Schlüssel, der eine Tür öffnet", 'cle-porte'),
 ('p', "Wenn **player** den Schlüssel berührt, verschwinden Schlüssel und Tür. Der Weg ist frei!"),
 ('img', 'bases/{langue}/cle_porte.png', "{N:Quand se touchent} → {N:Détruire} → {N:Détruire}"),
 ('ul', [
  "**Vorher**: Das Verhalten der Tür ist **{N:Solide (ne bouge pas)}**: Sie versperrt den Weg.",
  "**{N:Quand se touchent}**: wähle **player**, **key**.",
  "**{N:Détruire}**: wähle **key**.",
  "**{N:Détruire}**: wähle **door**.",
 ]),
 ('tip', "Für ein Türgeräusch verbinde am Ende **{N:Jouer un son}**."),

 ('h2', "Wissen, wann jemand eine Zone betritt", 'zone'),
 ('p', "Eine Zone ist ein Rechteck, das **im Spiel unsichtbar** ist. Sie löst etwas aus, wenn **player** hineingeht, und etwas anderes, wenn er herauskommt: eine Nachricht, eine Tür, eine Falle, das Ziel…"),
 ('img', 'bases/{langue}/zone_scene.png', "Im Editor sieht man die Zone: Es ist das ausgewählte grüne Rechteck."),
 ('img', 'bases/{langue}/zone.png', "{N:Quand se touchent} → {N:Petit message} · {N:Ne se touchent plus} → {N:Petit message}"),
 ('ul', [
  "**Vorher**: Tippe auf **{N:+ Ajouter...}** → **{N:Zone}**. Setze sie, wohin du willst, und ziehe an ihren Griffen, um sie zu vergrößern.",
  "**{N:Quand se touchent}**: wähle **player**, **{N:Zone}**.",
  "**{N:Petit message}**: **{N:Le texte}** = **Hallo!**",
  "**{N:Ne se touchent plus}**: wähle **player**, **{N:Zone}**.",
  "**{N:Petit message}**: **{N:Le texte}** = **Bis bald!**",
 ]),
 ('img', 'bases/{langue}/zone_jeu.png', "Im Spiel ist sie unsichtbar, aber **player** ist wirklich darin: Die Nachricht erscheint. Die gestrichelte Linie, hier hinzugefügt, zeigt, wo sie ist."),
 ('tip', "Statt der Nachricht kannst du verbinden, was du willst: **{N:Détruire}**, **{N:Jouer un son}**, **{N:Aller à la scène}**…"),
 ('tip', "Die Zone hält **player** nicht auf: Er geht hindurch. Für eine unsichtbare Wand wähle das [Verhalten](guide:comportement) **{N:Solide (ne bouge pas)}**. Und lass die Zone gerade: Wenn du sie drehst, reagiert sie weiter so, als wäre sie gerade."),

 ('h2', "Nach einem Sturz zurück zum Start", 'tomber'),
 ('p', "Wenn **player** in ein Loch fällt, kehrt er dorthin zurück, wo er am Anfang war."),
 ('img', 'bases/{langue}/tomber.png', "{N:Tombe dans le vide} → {N:Remettre au départ}"),
 ('ul', [
  "**{N:Tombe dans le vide}**: wähle **player**.",
  "**{N:Remettre au départ}**: wähle **player**.",
 ]),
 ('tip', "Soll er auch ein Leben verlieren, verbinde am Ende **{N:Ajouter à variable}** mit **lives** und -1."),

 ('h2', "Die Kamera folgt dem Spieler", 'camera-suit'),
 ('p', "Die Ansicht bewegt sich mit **player**: Dein Level kann viel größer als der Bildschirm sein."),
 ('img', 'bases/{langue}/camera_suit.png', "{N:Au démarrage} → {N:La caméra suit}"),
 ('ul', [
  "**{N:La caméra suit}**: wähle **player**.",
 ]),
 ('tip', "Setze eine Kulisse in die Szene. Vor leerem Hintergrund sieht man nicht, dass sich die Kamera bewegt."),

 ('h2', "Ein Countdown", 'temps'),
 ('p', "Die Zeit sinkt jede Sekunde um 1 und bleibt bei 0 stehen."),
 ('img', 'bases/{langue}/temps.png', "{N:Toutes les} → {N:Si variable} → {N:Ajouter à variable}"),
 ('ul', [
  "**Vorher**: Erstelle eine Variable **time**, die bei 30 beginnt, und setze ein Objekt **{N:Texte}**, in das du `Time: {time}` schreibst.",
  "**{N:Toutes les}**: 1 s.",
  "**{N:Si variable}**: wähle **time**, **{N:est plus grande que}**, 0.",
  "**{N:Ajouter à variable}**: wähle **time**, **{N:Combien en plus}** = -1.",
 ]),
 ('tip', "Soll etwas passieren, wenn die Zeit um ist, nimm die Karte [Etwas tun, wenn die Punkte 10 erreichen](#score-10), mit **time** und 0. Verbinde den letzten Knoten mit dem Ausgang **{N:oui}**."),

 ('h2', "Eine Zufallszahl", 'hasard'),
 ('p', "Jeder Tipp auf **btn1** zieht eine Zahl von 1 bis 6, wie ein Würfel."),
 ('img', 'bases/{langue}/hasard.png', "{N:Au clic sur un objet} → {N:Tirer au hasard}"),
 ('ul', [
  "**Vorher**: Erstelle eine Variable **number** und setze ein Objekt **{N:Texte}**, in das du `{number}` schreibst.",
  "**{N:Au clic sur un objet}**: wähle **btn1**.",
  "**{N:Tirer au hasard}**: wähle **number**, **{N:De}** = 1, **{N:À}** = 6.",
 ]),
 ('tip', "Für eine Chance von eins zu zwei ziehe eine Zahl von 1 bis 2."),

 ('h2', "Musik einbauen", 'musique'),
 ('p', "Die Musik beginnt mit dem Spiel und läuft in Schleife."),
 ('img', 'bases/{langue}/musique.png', "{N:Au démarrage} → {N:Jouer une musique}"),
 ('ul', [
  "**Vorher**: Füge den **{N:Assets}** deines Projekts eine Musik hinzu oder erstelle sie mit dem [Musik-Werkzeug](guide:musique).",
  "**{N:Jouer une musique}**: wähle **game**.",
 ]),
 ('tip', "Die Musik läuft beim Szenenwechsel weiter. Zum Ausschalten: **{N:Arrêter la musique}**."),

 ('h2', "Die Punkte behalten, wenn das Spiel geschlossen wird", 'garder-partie'),
 ('p', "Die Punkte werden bei jeder Änderung gespeichert und sind beim nächsten Start wieder da."),
 ('img', 'bases/{langue}/garder_partie.png', "{N:Variable changée} → {N:Garder la partie} · {N:Au démarrage} → {N:Reprendre la partie}"),
 ('ul', [
  "**{N:Variable changée}**: wähle **score**.",
 ]),
 ('tip', "Alle Variablen des Spiels werden gespeichert, nicht nur die Punkte. Um bei null zu beginnen: **{N:Effacer la partie gardée}**."),

 ('h2', "Das Spiel pausieren", 'pause'),
 ('p', "**btn1** hält alles an, **btn2** lässt das Spiel weiterlaufen."),
 ('img', 'bases/{langue}/pause.png', "{N:Au clic sur un objet} → {N:Pause du jeu} · {N:Au clic sur un objet} → {N:Pause du jeu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: wähle **btn1**.",
  "**{N:Pause du jeu}**: wähle **{N:Mettre en pause}**.",
  "**{N:Au clic sur un objet}**: wähle **btn2**.",
  "**{N:Pause du jeu}**: wähle **{N:Reprendre}**.",
 ]),
 ('tip', "Buttons funktionieren auch in der Pause: So kann man weiterspielen."),

 ('h2', "Eine Figur sprechen lassen", 'dialogue'),
 ('p', "Wenn **player** **friend** berührt, erscheint unten auf dem Bildschirm ein Satz."),
 ('img', 'bases/{langue}/dialogue.png', "{N:Quand se touchent} → {N:Dire}"),
 ('ul', [
  "**{N:Quand se touchent}**: wähle **player**, **friend**.",
  "**{N:Dire}**: **{N:Qui parle}** = **friend**, **{N:Le texte}** = **Hallo!**",
 ]),
 ('tip', "Ein Tipp auf den Satz schließt ihn. Das Spiel läuft dahinter weiter: Um es anzuhalten, nimm auch die Karte [Das Spiel pausieren](#pause)."),

 ('h2', "Das Bild eines Objekts ändern", 'changer-image'),
 ('p', "Ein Tipp auf **btn1** gibt **player** ein anderes Bild."),
 ('img', 'bases/{langue}/changer_image.png', "{N:Au clic sur un objet} → {N:Changer l'image}"),
 ('ul', [
  "**Vorher**: **player** ist ein Bild, und ein zweites Bild, **happy**, liegt in den **{N:Assets}** deines Projekts.",
  "**{N:Au clic sur un objet}**: wähle **btn1**.",
  "**{N:Changer l'image}**: wähle **player**, **{N:Nom de l'image}** = **happy**.",
 ]),
 ('tip', "Schreibe den Bildnamen genau so wie in den **{N:Assets}**."),

 ('h2', "Ein Objekt vergrößern", 'grandir'),
 ('p', "Ein Tipp auf **btn1** macht **player** in einer halben Sekunde doppelt so groß."),
 ('img', 'bases/{langue}/grandir.png', "{N:Au clic sur un objet} → {N:Grandir en douceur}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: wähle **btn1**.",
  "**{N:Grandir en douceur}**: wähle **player**, **{N:Taille}** = 2, **{N:Secondes}** = 0.5.",
 ]),
 ('tip', "Zurück zur normalen Größe: 1. Zum Verkleinern: 0.5."),

 ('h2', "Ein Objekt, das dem Finger folgt", 'suivre-doigt'),
 ('p', "Solange der Finger auf dem Bildschirm liegt, bewegt sich **player** zu ihm hin."),
 ('img', 'bases/{langue}/suivre_doigt.png', "{N:Au démarrage} → {N:Suivre le doigt}"),
 ('ul', [
  "**{N:Suivre le doigt}**: wähle **player**, 10 m/s.",
 ]),
 ('tip', "Hebst du den Finger, bleibt es stehen. Damit es gar nicht mehr folgt, stelle 0 m/s ein."),

 ('h2', "Eine Plattform, die hin und her fährt", 'aller-retour'),
 ('p', "Sobald das Spiel beginnt, fährt die Plattform 3 m, kommt zurück und beginnt von vorn."),
 ('img', 'bases/{langue}/aller_retour.png', "{N:Au démarrage} → {N:Aller-retour}"),
 ('ul', [
  "**{N:Aller-retour}**: wähle **platform**, 3 m.",
 ]),
 ('tip', "Das geht auch für einen Gegner auf Patrouille. Soll sie den Spieler tragen, nimm lieber das [Verhalten](guide:comportement) **{N:Plateforme mobile}**: ganz ohne Knoten."),

 ('h2', "Den Highscore behalten", 'record'),
 ('p', "Wenn die Punkte den Rekord übertreffen, übernimmt der Rekord ihren Wert."),
 ('img', 'bases/{langue}/record.png', "{N:Variable changée} → {N:Si variable} → {N:Modifier variable} · {N:Valeur de variable}"),
 ('ul', [
  "**Vorher**: Erstelle zwei Variablen, **score** und **record**, die bei 0 beginnen.",
  "**{N:Variable changée}**: wähle **score**.",
  "**{N:Si variable}**: wähle **record**, **{N:est plus petite que}**.",
  "**{N:Modifier variable}**: wähle **record**.",
  "**{N:Valeur de variable}**: wähle **score**. Verbinde seine grüne Raute mit beiden Feldern, wie auf dem Bild.",
 ]),
 ('tip', "Damit der Rekord beim nächsten Mal wieder da ist, nimm auch die Karte [Die Punkte behalten, wenn das Spiel geschlossen wird](#garder-partie) mit zwei Änderungen: Wähle **record** statt **score**, und verbinde **{N:Modifier variable}** (**score**, 0) nach **{N:Reprendre la partie}**, damit die Punkte wieder bei 0 beginnen."),

 ('h2', "Ein Objekt drehen", 'tourner'),
 ('p', "Sobald das Spiel beginnt, dreht sich das Rad ohne Pause."),
 ('img', 'bases/{langue}/tourner.png', "{N:Au démarrage} → {N:Tourner}"),
 ('ul', [
  "**{N:Tourner}**: wähle **wheel**, 90 °/s.",
 ]),
 ('tip', "90 °/s ist eine Umdrehung in 4 Sekunden. Mit -90 dreht es sich andersherum."),

 ('h2', "Den Bildschirm wackeln lassen", 'trembler'),
 ('p', "Wenn **player** einen Gegner berührt, wackelt der Bildschirm und man hört einen Schlag."),
 ('img', 'bases/{langue}/trembler.png', "{N:Quand touche un tag} → {N:Tremblement} → {N:Jouer un son}"),
 ('ul', [
  "**Vorher**: Schreibe **enemy** in das Feld **{N:Tag}** jedes Gegners.",
  "**{N:Quand touche un tag}**: wähle **player**, **{N:Tag}** = **enemy**.",
  "**{N:Tremblement}**: 0.4 s.",
  "**{N:Jouer un son}**: wähle **{N:Coup}**.",
 ]),
 ('tip', "Halte das Wackeln kurz: Weniger als eine halbe Sekunde genügt."),

 ('h2', "Sterne beim Einsammeln", 'etoiles'),
 ('p', "Die Münze verschwindet in einem kleinen Sternenregen."),
 ('img', 'bases/{langue}/etoiles.png', "{N:Quand touche un tag} → {N:Salve de particules} → {N:Détruire}"),
 ('ul', [
  "**Vorher**: Schreibe **coin** in das Feld **{N:Tag}** jeder Münze.",
  "**{N:Quand touche un tag}**: wähle **player**, **{N:Tag}** = **coin**.",
  "**{N:Salve de particules}**: wähle **{N:L'objet concerné}**, **{N:Étoiles}**.",
  "**{N:Détruire}**: wähle **{N:L'objet concerné}**. Das ist die Münze, die gerade berührt wurde.",
 ]),
 ('tip', "Setze **{N:Détruire}** ans Ende. Für Punkte verbinde danach **{N:Ajouter à variable}**."),

 ('h2', "Zu einer genauen Stelle gehen", 'glisser'),
 ('p', "Ein Tipp auf **btn1** lässt **player** in 1 Sekunde zu einem Punkt gleiten."),
 ('img', 'bases/{langue}/glisser.png', "{N:Au clic sur un objet} → {N:Glisser vers un point}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: wähle **btn1**.",
  "**{N:Glisser vers un point}**: wähle **player**, 1 s, **{N:X}** = 4, **{N:Y}** = 1.",
 ]),
 ('tip', "Der Punkt X = 0, Y = 0 ist die Mitte der Szene. Um sofort dort zu sein, nimm **{N:Placer à}**."),

 ('h2', "Springen durch Tippen auf den Bildschirm", 'toucher-ecran'),
 ('p', "Du tippst irgendwo auf den Bildschirm: **player** springt."),
 ('img', 'bases/{langue}/toucher_ecran.png', "{N:Au toucher de l'écran} → {N:Sauter}"),
 ('ul', [
  "**Vorher**: Das Verhalten von **player** ist **{N:Tombe (gravité)}**, das des Bodens ist **{N:Solide (ne bouge pas)}**.",
  "**{N:Sauter}**: wähle **player**, 2 m.",
 ]),
 ('tip', "Praktisch auf dem Handy: kein Button nötig."),

 ('h2', "Mit einem Joystick bewegen", 'joystick'),
 ('p', "Der Spieler drückt den Joystick, und **player** geht in diese Richtung."),
 ('img', 'bases/{langue}/joystick.png', "{N:Au démarrage} → {N:Bouger au joystick}"),
 ('ul', [
  "**{N:Bouger au joystick}**: wähle **player**, 4 m/s.",
 ]),
 ('tip', "Der Joystick erscheint im Spiel von selbst auf dem Bildschirm. Für mehr Tempo erhöhe die m/s."),

 ('h2', "Im Bildschirm bleiben", 'rester-ecran'),
 ('p', "**player** wird von den Bildschirmrändern aufgehalten."),
 ('img', 'bases/{langue}/rester_ecran.png', "{N:Au démarrage} → {N:Garder dans l'écran}"),
 ('ul', [
  "**{N:Garder dans l'écran}**: wähle **player**, **{N:Oui}**.",
 ]),
 ('tip', "Soll es auf der anderen Seite wieder hereinkommen, nimm stattdessen **{N:Traverser l'écran}**."),

 ('h2', "Ein Objekt an die richtige Stelle legen", 'poser'),
 ('p', "Man zieht **apple** mit dem Finger. Lässt man es auf **basket** los, ist es geschafft."),
 ('img', 'bases/{langue}/poser.png', "{N:Quand on lâche un objet} → {N:Si se touchent} → {N:Petit message}"),
 ('ul', [
  "**Vorher**: Das Verhalten von **apple** ist **{N:Glissé au doigt}**, mit **{N:Gravité (0 = flotte)}** = 0 und **{N:Freinage}** = 10: Es bleibt dort, wo man es loslässt.",
  "**{N:Quand on lâche un objet}**: wähle **apple**.",
  "**{N:Si se touchent}**: wähle **apple**, **basket**.",
  "**{N:Petit message}**: **{N:Le texte}** = **Gewonnen!**",
 ]),
 ('tip', "Mit dem Ausgang **{N:non}** kannst du das Objekt zurücklegen: Verbinde **{N:Remettre au départ}**."),

 ('h2', "Einen Text ändern", 'changer-texte'),
 ('p', "Ein Tipp auf **btn1** ändert, was auf dem Bildschirm steht."),
 ('img', 'bases/{langue}/changer_texte.png', "{N:Au clic sur un objet} → {N:Modifier le texte}"),
 ('ul', [
  "**Vorher**: Füge ein Objekt **{N:Texte}** hinzu und nenne es **text**.",
  "**{N:Au clic sur un objet}**: wähle **btn1**.",
  "**{N:Modifier le texte}**: wähle **text**, **{N:Le texte}** = **Hallo!**",
 ]),
 ('tip', "Um eine Variable zu zeigen, schreibe ihren Namen in geschweifte Klammern, zum Beispiel `{score}`."),

 ('h2', "Blinken bei einem Treffer", 'clignoter'),
 ('p', "Wenn **player** einen Gegner berührt, blinkt es 1 Sekunde lang."),
 ('img', 'bases/{langue}/clignoter.png', "{N:Quand touche un tag} → {N:Clignoter}"),
 ('ul', [
  "**Vorher**: Schreibe **enemy** in das Feld **{N:Tag}** jedes Gegners.",
  "**{N:Quand touche un tag}**: wähle **player**, **{N:Tag}** = **enemy**.",
  "**{N:Clignoter}**: wähle **player**, 1 s.",
 ]),
 ('tip', "Um auch ein Leben zu verlieren, nimm die Karte [Ein Leben verlieren](#perdre-vie) und verbinde danach **{N:Clignoter}**."),

 ('h2', "Ein Gegner, der 3 Treffer aushält", 'plusieurs-coups'),
 ('p', "Jeder Tipp auf den Gegner nimmt ihm ein Leben. Beim dritten verschwindet er."),
 ('img', 'bases/{langue}/plusieurs_coups.png', "{N:Au démarrage} → {N:Donner de la vie} · {N:Au clic sur un objet} → {N:Enlever de la vie} · {N:Quand n'a plus de vie} → {N:Détruire}"),
 ('ul', [
  "**{N:Donner de la vie}**: wähle **enemy**, **{N:Points de vie}** = 3.",
  "**{N:Au clic sur un objet}**: wähle **enemy**.",
  "**{N:Enlever de la vie}**: wähle **enemy**, **{N:Combien}** = 1.",
  "**{N:Quand n'a plus de vie}**: wähle **enemy**.",
  "**{N:Détruire}**: wähle **enemy**.",
 ]),
 ('tip', "Mit einer Kugel: Beginne mit **{N:Quand touche un tag}**, wie in der Karte [Einen Gegner mit einer Kugel zerstören](#toucher-ennemi), und wähle **{N:L'objet concerné}** in **{N:Enlever de la vie}**."),

 ('h2', "Ein Lebensbalken", 'barre-vie'),
 ('p', "Ein kleiner Balken über **player** zeigt die übrigen Leben."),
 ('img', 'bases/{langue}/barre_vie.png', "{N:Au démarrage} → {N:Barre au-dessus} · {N:Variable changée} · {N:Valeur de variable}"),
 ('ul', [
  "**Vorher**: Erstelle eine Variable **lives**, eine ganze Zahl, die bei 3 beginnt.",
  "**{N:Barre au-dessus}**: wähle **player**, **{N:Maximum}** = 3.",
  "**{N:Variable changée}**: wähle **lives**.",
  "**{N:Valeur de variable}**: wähle **lives**. Verbinde seine grüne Raute mit dem Feld **{N:Valeur}**.",
 ]),
 ('tip', "Beide Ereignisse führen zum selben Knoten: Der Balken ist von Anfang an da und ändert sich mit jedem verlorenen Leben. Ein Leben verlieren: [Ein Leben verlieren](#perdre-vie)."),

 ('h2', "Nicht zu schnell schießen", 'tir-delai'),
 ('p', "Auch wenn man sehr schnell auf **btn1** tippt, fliegt höchstens alle 0,5 Sekunden eine Kugel los."),
 ('img', 'bases/{langue}/tir_delai.png', "{N:Au clic sur un objet} → {N:Pas plus souvent que} → {N:Tirer}"),
 ('ul', [
  "**Vorher**: Bereite die Kugel vor wie in der Karte [Eine Kugel schießen](#tirer).",
  "**{N:Au clic sur un objet}**: wähle **btn1**.",
  "**{N:Pas plus souvent que}**: 0.5 s.",
  "**{N:Tirer}**: wähle **player**, **bullet**, 8 m/s.",
 ]),
 ('tip', "Verbinde **{N:Tirer}** mit dem Ausgang **{N:oui}**. Das geht auch für einen Sprung oder einen Schwerthieb."),

 ('h2', "Neu starten, wenn die Zeit um ist", 'temps-fini'),
 ('p', "Nach 30 Sekunden beginnt die Szene von vorn."),
 ('img', 'bases/{langue}/temps_fini.png', "{N:Au démarrage} → {N:Compte à rebours} · {N:Fin du compte à rebours} → {N:Recommencer la scène}"),
 ('ul', [
  "**{N:Compte à rebours}**: **{N:Nom}** = **timer**, **{N:Secondes}** = 30.",
  "**{N:Fin du compte à rebours}**: **{N:Nom}** = **timer**.",
 ]),
 ('tip', "Schreibe in beide Knoten denselben Namen. Um die Sekunden auf dem Bildschirm zu zeigen, nimm lieber die Karte [Ein Countdown](#temps)."),

 ('h2', "Sanft die Szene wechseln", 'fondu'),
 ('p', "Ein Tipp auf **btn1**: Der Bildschirm wird schwarz, dann erscheint die neue Szene."),
 ('img', 'bases/{langue}/fondu.png', "{N:Au clic sur un objet} → {N:Aller à la scène en fondu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: wähle **btn1**.",
  "**{N:Aller à la scène en fondu}**: wähle **Level 2**, 0.5 s.",
 ]),
 ('tip', "Für einen langsameren Wechsel stelle 1 s ein."),

 ('h2', "Den Ton aus- und einschalten", 'couper-son'),
 ('p', "**btn1** schaltet alle Töne aus, **btn2** schaltet sie wieder ein."),
 ('img', 'bases/{langue}/couper_son.png', "{N:Au clic sur un objet} → {N:Volume général} · {N:Au clic sur un objet} → {N:Volume général}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: wähle **btn1**.",
  "**{N:Volume général}**: wähle **{N:Tout}**, 0 %.",
  "**{N:Au clic sur un objet}**: wähle **btn2**.",
  "**{N:Volume général}**: wähle **{N:Tout}**, 100 %.",
 ]),
 ('tip', "Um nur die Musik auszuschalten, wähle **{N:Musique}** statt **{N:Tout}**."),

 ('h2', "Ein Button zum Beenden", 'quitter'),
 ('p', "Ein Tipp auf **btn1** schließt das Spiel."),
 ('img', 'bases/{langue}/quitter.png', "{N:Au clic sur un objet} → {N:Quitter le jeu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: wähle **btn1**.",
 ]),
 ('tip', "In YopNext hält das Spiel an und du kommst zu deinem Projekt zurück."),
]
