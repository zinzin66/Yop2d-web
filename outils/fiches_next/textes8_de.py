# Texte von Lot 1 (04/12/2026) auf Deutsch, siehe construire8.py (gleiche Form wie T8["en"] in textes8.py ; die {N:...} bleiben so).
T8 = {
 "ou-trouver": {
  "titre_page": "Wo finde ich…? Die Knöpfe und Menüs von Yop2D Next | Yop2D Next",
  "description": "Wo ist der Knopf Spielen, der Blueprint, die Sprache, die Werkzeuge, die Spieleinstellungen, die Knoten zum Speichern… Die Knöpfe und Menüs von Yop2D Next, einer nach dem anderen.",
  "h1": "Wo finde ich…? Die Knöpfe von Yop2D",
  "carte": ["Wo finde ich…?", "Den Knopf Spielen, die Sprache, die Werkzeuge, die Einstellungen…"],
  "blocs": [
   ["p", "Du suchst einen Knopf oder ein Menü? Hier steht, wo alles in Yop2D Next ist. Die Namen in **fett** sind die, die du auf dem Bildschirm siehst."],
   ["tip", "Ein Wort, das du nicht verstehst? Sieh dir [Die Wörter von Yop2D](guide:glossaire) an."],
   ["h2", "Wo ist der Knopf, um mein Spiel zu spielen?"],
   ["bloc", [["ul", [
    "Oben im Szenen-Editor, am Ende der Leiste: **{N:Jouer}**, neben **{N:Blueprint}** und **{N:Menu}**. Der **{N:Blueprint}** hat auch einen eigenen Knopf **{N:Jouer}**.",
    "Um die Partie zu beenden: der runde Knopf **■**, oben rechts auf dem Bildschirm.",
    "**{N:Jouer}** startet die Szene, die im Editor **offen** ist, um sie auszuprobieren. Das fertige Spiel (APK, Web-Spiel) beginnt dagegen mit der **{N:Scène de départ du jeu}**."]]]],
   ["h2", "Wo ändere ich die Sprache von Yop2D?"],
   ["bloc", [["ul", [
    "Auf dem Startbildschirm, oben: der Knopf in Form einer **Weltkugel** 🌐. Yop2D gibt es in 12 Sprachen.",
    "Beim allerersten Start schlägt Yop2D die Sprache deines Handys vor.",
    "Die Sprache **deines Spiels**, für deine Spieler, ist etwas anderes: siehe [Ein Text in mehreren Sprachen](guide:faire-langues)."]]]],
   ["h2", "Wo ist der Blueprint (die Knoten)?"],
   ["bloc", [["ul", [
    "Knopf **{N:Blueprint}** oben im Szenen-Editor. Jede Szene hat ihren eigenen Blueprint.",
    "Im Blueprint öffnet sich die Liste der Knoten mit dem **Pfeil oben links**. Tippe auf einen Knoten in der Liste: Er wird in die Mitte gesetzt.",
    "Um zur Szene zurückzugehen: Knopf **{N:Scène}**."]]]],
   ["h2", "Wie füge ich ein Objekt in die Szene ein?"],
   ["bloc", [["ul", [
    "Knopf **{N:Ajouter}** (Symbol **+**) oben im Editor.",
    "Wähle eine Kategorie: **{N:Formes de base}**, **{N:Textes}**, **{N:Interactifs}**, **{N:Interface (HUD)}**, **{N:Éléments d'interface}**, **{N:Effets}**, **{N:Décors}**, **{N:Prefabs}**, **{N:Fichiers}**, **{N:Outils}**. In einer 3D-Szene gibt es auch **{N:Formes 3D}**, **{N:Modèles 3D}** und **{N:Lumières}** (Gelände, Wasser, Auto, Lampen…).",
    "Du kannst auch ein Wort in die Suche schreiben (Knopf, Joystick, Text…). Tippe auf das Objekt, dann auf **{N:Ajouter}**.",
    "Die zuletzt hinzugefügten Objekte sind unter **{N:Récents}**. Tippe auf ☆, um ein Objekt zu den **{N:Favoris}** zu legen."]]]],
   ["h2", "Wo sind die Werkzeuge (Musik, Geräusche, Tabellen, Animationen…)?"],
   ["bloc", [["ul", [
    "Knopf **{N:Ajouter}** → Kategorie **{N:Outils}**: **{N:Animations}**, **{N:Créer une musique}**, **{N:Créer un bruitage}**, **{N:Tableaux de données}**, **{N:Retoucher une image}**, **{N:Découper une planche}**, **{N:Créer un mouvement}**, **{N:Créer un parcours}**, **{N:Créer un corps}**, **{N:Textes et dialogues}**, **{N:Journal}**…",
    "Um deine eigenen Bilder und Töne zu importieren: Kategorie **{N:Fichiers}** (**{N:Importer des images}**, **{N:Sons et musiques}**, **{N:Bibliothèque Yop2D Next}**)."]]]],
   ["h2", "Wo sind die Spieleinstellungen, „Spiel erstellen“ und „Teilen“?"],
   ["bloc", [["ul", [
    "Knopf **{N:Menu}** oben im Editor: **{N:Réglages du jeu}** (Hochformat oder Querformat, Symbol, Bildqualität…), **{N:Vérifier mon jeu}**, **{N:Journal}**, **{N:Demander à une IA}**, **{N:Créer le jeu}** (APK, Google Play, Web-Spiel), **{N:Partager le projet (.zip)}**, **{N:Mes projets}**."]]]],
   ["h2", "Wo stelle ich das Tempo und den Sprung meiner Figur ein?"],
   ["bloc", [["ul", [
    "**In 2D**: Tippe auf die Figur, dann im Inspektor auf den Knopf **{N:⚙ Comportement de l'objet}**: Zeilen **{N:Vitesse}** und **{N:Hauteur de saut}**.",
    "**In 3D**: Tippe auf die Figur. Im Inspektor, Teil **{N:Comportement}**: **{N:Vitesse (mètres par seconde)}** und **{N:Hauteur de saut}**.",
    "Während des Spiels: Knoten **{N:Changer le comportement}**. Siehe auch [Die Sprunghöhe ändern](guide:faire-hauteur-saut)."]]]],
   ["h2", "Wo sind die Knoten, um die Partie zu speichern?"],
   ["bloc", [["ul", [
    "In der Liste der Knoten im **{N:Blueprint}**, Kategorie **{N:Variables & Inventaire}**: **{N:Sauvegarder les variables dans un fichier}**, **{N:Charger les variables depuis un fichier}**, **{N:Si une sauvegarde existe}**, **{N:Supprimer une sauvegarde}**.",
    "Oder schreib „speichern“ in **{N:Rechercher un nœud…}**.",
    "Anleitung: [Den Punktestand behalten (speichern)](guide:faire-sauvegarde)."]]]],
   ["h2", "Wo sind die Variablen des Spiels?"],
   ["bloc", [["ul", [
    "Im Feld **{N:RESSOURCES}** des Editors, Teil **{N:VARIABLES DU JEU}**. **{N:Nouvelle variable}** erstellt eine neue.",
    "Du kannst auch eine in den Einstellungen eines Knotens erstellen (**{N:Ajouter à une variable}**, **{N:Modifier une variable}**…): **{N:Nouvelle variable…}**.",
    "Anleitung: [Eine Variable erstellen und benutzen](guide:faire-variable)."]]]],
   ["h2", "Wo finde ich meine Projekte?"],
   ["bloc", [["ul", [
    "Startbildschirm → **{N:Mes projets}**. Im Editor: **{N:Menu}** → **{N:Mes projets}**.",
    "Dein Projekt wird nach jeder Änderung **von selbst** gespeichert. Der Knopf **{N:Enregistrer}** speichert auch, wann du willst."]]]],
   ["h2", "Wo finde ich fertige Bilder, Töne und Musik?"],
   ["bloc", [["ul", [
    "Startbildschirm → **{N:Bibliothèque}**, oder im Editor: **{N:Ajouter}** → **{N:Fichiers}** → **{N:Bibliothèque Yop2D Next}**. Du darfst sie frei in deinen Spielen benutzen."]]]],
   ["h2", "Wo finde ich die Erklärung eines Knotens?"],
   ["bloc", [["ul", [
    "Im **{N:Blueprint}**: Knopf **{N:Aide}** → **{N:Tous les nœuds expliqués}**.",
    "In der Liste der Knoten sucht **{N:Rechercher un nœud…}** auch in den Beschreibungen: Schreib, was du machen willst (springen, Ton, Leben…)."]]]],
   ["h2", "Wo sind die Beispiele, die Anleitungen und die Vorlagen?"],
   ["bloc", [["ul", [
    "Startbildschirm → **{N:Exemples de jeux}**: {N:Des jeux complets à ouvrir et à modifier}.",
    "Startbildschirm → **{N:Apprendre}**: {N:Guides pas à pas, aide des nœuds, vidéos}.",
    "Startbildschirm → **{N:Comment faire ?}**: {N:Sauter, tirer, ramasser, un menu pause : un petit projet par idée}."]]]],
   ["tip", "Du findest es nicht? Sieh dir auch die [Rezepte „Wie mache ich…?“](comment-faire.html) und [Mein Spiel funktioniert nicht](guide:depannage) an."]]},

 "differences": {
  "titre_page": "Was ist der Unterschied zwischen…? Knoten, die sich ähneln | Yop2D Next",
  "description": "Szene wechseln oder Nächste Szene? Kollision A/B oder Wenn Objekt Tag berührt? Beim Tippen auf Objekt oder Gedrückt auf Objekt? Die Knoten von Yop2D Next, die sich ähneln, einfach verglichen.",
  "h1": "Was ist der Unterschied zwischen…?",
  "carte": ["Was ist der Unterschied zwischen…?", "Knoten, die sich ähneln, verglichen."],
  "blocs": [
   ["p", "Manche Knoten sehen sich ähnlich. Hier steht, wofür jeder da ist, damit du gleich beim ersten Mal den richtigen wählst."],
   ["h2", "Szene wechseln, Zur Szene gehen (mit Namen) oder Nächste Szene?"],
   ["bloc", [["ul", [
    "**{N:Changer de scène}**: Du wählst die Szene in einer Liste. Am einfachsten, für einen Knopf „Spielen“ oder „Menü“.",
    "**{N:Aller à la scène (par son nom)}**: Du **schreibst** den Namen der Szene, oder eine Formel, die diesen Namen ergibt (zum Beispiel einen Namen, der in einer Variable steht).",
    "**{N:Scène suivante}** und **{N:Scène précédente}**: die Szene direkt danach (oder direkt davor) in der Liste der Szenen. Praktisch, um Level nacheinander zu spielen: Ordne sie in der richtigen Reihenfolge.",
    "**{N:Changer de scène avec transition}**: wie **{N:Changer de scène}**, mit einem Effekt (Kreis, Stern, Vorhang…).",
    "Diese Knoten beenden die Kette: Was danach passieren soll, stellst du in **{N:Au démarrage}** der neuen Szene ein."]]]],
   ["h2", "Kollision A/B, Wenn Objekt Tag berührt oder Zone verlassen?"],
   ["bloc", [["ul", [
    "**{N:Quand un objet en touche un autre}**: zwei bestimmte Objekte. Löst einmal aus, wenn A anfängt, B zu berühren. Das ist auch das Ereignis für „in eine Zone gehen“.",
    "**{N:Quand un objet touche un tag}**: ein Objekt gegen **eine ganze Familie** von Objekten (alle Münzen, alle Gegner). Das berührte Objekt wird zu **{N:L'objet impliqué (l'objet touché)}**: Der nächste Knoten kann nur auf dieses Objekt wirken (es zum Beispiel zerstören). Eine Einstellung begrenzt die Berührung auf eine Seite (oben, unten, links, rechts).",
    "**{N:Sortie de zone}**: das Gegenteil: löst aus, wenn A **aufhört**, B zu berühren.",
    "Am meisten benutzt: **{N:Quand un objet touche un tag}**, für Münzen, Gegner, Stacheln."]]]],
   ["h2", "Beim Tippen auf Objekt, Ende des Tippens auf Objekt, Gedrückt auf Objekt oder Finger gedrückt?"],
   ["bloc", [["ul", [
    "**{N:Au clic sur un objet}**: sobald der Finger das Objekt berührt. Für einen Knopf.",
    "**{N:Fin de clic sur un objet}**: wenn der Finger über dem Objekt **hochgehoben** wird.",
    "**{N:Doigt maintenu sur un objet}**: wiederholt sich bei jedem Bild, **solange** der Finger auf dem Objekt bleibt. Für einen Knopf, den man gedrückt hält (schneller werden, rennen).",
    "**{N:Doigt appuyé}** und **{N:Fin de clic}**: genauso, aber **irgendwo** auf dem Bildschirm.",
    "Nur das Objekt, das **ganz vorne** unter dem Finger ist, bekommt die Berührung: siehe [Mein Spiel funktioniert nicht](guide:depannage)."]]]],
   ["h2", "Kleine Nachricht, Hinweisfenster, Dialog anzeigen oder Einen Satz sagen?"],
   ["bloc", [["ul", [
    "**{N:Petit message en bas de l'écran}**: ein paar Sekunden unten auf dem Bildschirm („+1 Leben“). Nichts zu tippen.",
    "**{N:Afficher une fenêtre d'alerte}**: ein Fenster mit einem Titel, einer Nachricht und einem Knopf. Das Spiel kann pausieren; es geht weiter, wenn der Spieler auf den Knopf tippt.",
    "**{N:Afficher un dialogue}**: schreibt einen Satz aus den Texten des Spiels in ein Text-Objekt, in der Sprache des Spielers.",
    "**{N:Dire une phrase}**: für Geschichten. Die Figur spricht in einer Sprechblase, Buchstabe für Buchstabe, mit ihrem Gefühl; der Spieler tippt auf den Bildschirm, um weiterzumachen."]]]],
   ["tip", "Für die Einzelheiten jedes Knotens: Knopf **{N:Aide}** im **{N:Blueprint}** → **{N:Tous les nœuds expliqués}**."]]},

 "faire-plusieurs-objets": {
  "titre_page": "Wie bewege ich mehrere Objekte auf einmal? | Yop2D Next",
  "description": "In Yop2D Next: mehrere Objekte auswählen (Rahmen mit dem Finger), sie zusammen bewegen, kopieren, verdoppeln oder alle auf einmal einstellen, in 2D und in 3D.",
  "h1": "Wie bewege ich mehrere Objekte auf einmal?",
  "carte": ["Mehrere Objekte auf einmal bewegen", "Eine Gruppe von Objekten auswählen, bewegen, kopieren."],
  "etapes": [["Auswählen", "Tippe oben im Editor auf {N:Choisir}."], ["Die Objekte", "Zieh mit dem Finger einen Rahmen, oder tippe die Objekte eins nach dem anderen an."], ["Zusammen", "Schieb eins davon: Die ganze Gruppe folgt. Dann {N:Terminé}."]],
  "blocs": [
   ["p", "Eine Mauer aus 20 Blöcken, ein Wald, eine 3D-Landschaft: Statt sie einzeln zu bewegen, **wähl sie alle aus** und beweg sie mit einer einzigen Bewegung."],
   ["besoin", ["eine 2D- oder 3D-Szene mit mehreren Objekten."]],
   ["h2", "Die Objekte auswählen"],
   ["bloc", [["ol", [
    "Tippe oben im Editor auf **{N:Choisir}** (neben **{N:Vue}**).",
    "Zieh mit dem Finger einen **Rahmen**: Alle Objekte darin sind ausgewählt.",
    "Tippe auf ein Objekt, um es zur Auswahl **hinzuzufügen**; tippe noch einmal darauf, um es **wegzunehmen**.",
    "**{N:Tout}**, in der unteren Leiste, wählt alle Objekte der Szene aus."]]]],
   ["h2", "Sie bewegen und ändern"],
   ["bloc", [["ul", [
    "Schieb **eins** der ausgewählten Objekte: **Die ganze Gruppe** bewegt sich.",
    "Untere Leiste: **{N:Copier}**, **{N:Coller}**, **{N:Dupliquer}**, **{N:Supprimer}**. In 3D gibt es auch **{N:Glisser}**, **{N:Hauteur}**, **{N:Tourner}**, **{N:Taille}** und **{N:Au sol}**.",
    "Im Inspektor stellt der Teil **{N:Ensemble}** alle Objekte auf einmal ein: sie verschieben, drehen, ihre Größe ändern, ihnen den gleichen Tag oder die gleiche Farbe geben, sie verstecken oder sperren.",
    "Wenn du fertig bist: **{N:Terminé}**."]]]],
   ["h2", "Die Knoten"],
   ["p", "Kein Knoten nötig: Alles passiert im Editor."],
   ["tip", "Um während des Spiels auf alle diese Objekte zu wirken, gib ihnen den **gleichen Tag** (Zeile **{N:Tag (famille d'objets)}**) und wähl dann diesen Tag in den Knoten: siehe [Wofür ist „Worauf?“ da](guide:faire-sur-quoi)."]]},

 "faire-variable": {
  "titre_page": "Wie erstelle und benutze ich eine Variable? | Yop2D Next",
  "description": "In Yop2D Next, ohne Code: eine Variable erstellen (Punkte, Leben, Geld, Vorname), sie mit Knoten ändern, sie auf dem Bildschirm zeigen und sie prüfen.",
  "h1": "Wie erstelle und benutze ich eine Variable?",
  "carte": ["Eine Variable erstellen und benutzen", "Punkte, Leben, Geld: erstellen, ändern, zeigen."],
  "etapes": [["Erstellen", "{N:VARIABLES DU JEU} → {N:Nouvelle variable}."], ["Ändern", "{N:Ajouter à une variable} oder {N:Modifier une variable}."], ["Zeigen", "{N:Modifier un texte} mit =score."], ["Prüfen", "{N:Si une variable…}."]],
  "blocs": [
   ["p", "Eine **Variable** ist eine Kiste mit einem Namen, die während der Partie eine Zahl oder einen Text behält: die Punkte, die Leben, das Geld, den Vornamen des Spielers."],
   ["besoin", ["ein offenes Projekt in Yop2D Next."]],
   ["h2", "Schritt 1: die Variable erstellen"],
   ["bloc", [["ol", [
    "Im Feld **{N:RESSOURCES}**, Teil **{N:VARIABLES DU JEU}**, tippe auf **{N:Nouvelle variable}**.",
    "**{N:Nom (sans espace)}**: zum Beispiel **score**. Der Name beginnt mit einem Buchstaben, ohne Leerzeichen und ohne Zeichen.",
    "**{N:Type}**: **{N:Nombre entier}** (Punkte, Leben), **{N:Nombre à virgule}** (Tempo, Zeit), **{N:Texte}** (ein Vorname), **{N:Oui / Non}** (eine Tür offen oder zu), **{N:Liste d'inventaire}** (die aufgesammelten Dinge).",
    "**{N:Valeur de départ}**: zum Beispiel **0** für die Punkte, **3** für die Leben. Dann **{N:Valider}**."]]]],
   ["tip", "Du kannst die Variable auch erstellen, während du einen Knoten einstellst: **{N:Nouvelle variable…}**, unten in der Liste der Variablen."],
   ["h2", "Schritt 2: sie ändern"],
   ["bloc", [["ul", [
    "**{N:Ajouter à une variable}**: zählt eine Zahl dazu (1 zu den Punkten) oder zieht eine ab (−1 bei den Leben).",
    "**{N:Modifier une variable}**: setzt einen genauen Wert (Leben = 3 am Anfang eines Levels)."]]]],
   ["h2", "Schritt 3: sie zeigen"],
   ["p", "Setz ein Text-Objekt in die Szene und benutze dann **{N:Modifier un texte}** mit `=score`. Das Zeichen **=** muss sein: Ohne es zeigt der Text das Wort „score“."],
   ["h2", "Schritt 4: sie prüfen"],
   ["bloc", [["ul", [
    "**{N:Si une variable…}**: zum Beispiel, wenn **vies** (Leben) kleiner oder gleich 0 ist → verloren.",
    "**{N:Quand une variable change}**: ein Ereignis, das auslöst, sobald sich die Variable ändert."]]]],
   ["h2", "Die Knoten"],
   ["p", "Beispiel: Der Held sammelt eine Münze auf, die Punkte steigen um 1 und werden angezeigt."],
   ["chaine", [["ev", "{N:Quand un objet touche un tag}", "Held · piece"], ["→"], ["n", "{N:Ajouter à une variable}", "score · 1"], ["→"], ["n", "{N:Modifier un texte}", "PunkteText · =score"]]],
   ["h2", "Probier es aus"],
   ["p", "Tippe auf **{N:Jouer}** und sammle Münzen: Die Zahl steigt."],
   ["tip", "„{N:Recommencer la scène}“ setzt die Variablen **nicht** auf ihren Startwert zurück: Füge „{N:Modifier une variable}“ direkt davor hinzu (siehe [Mein Spiel funktioniert nicht](guide:depannage))."]]},

 "faire-sur-quoi": {
  "titre_page": "Wofür ist „Worauf?“ in den Einstellungen eines Knotens da? | Yop2D Next",
  "description": "In Yop2D Next: das Objekt wählen, auf das ein Knoten wirkt. Ein Objekt mit seinem Namen, das beteiligte Objekt (das berührte Objekt), das Objekt des Ereignisses oder alle Objekte mit einem Tag.",
  "h1": "Wofür ist „Worauf?“ in den Einstellungen eines Knotens da?",
  "carte": ["Wofür ist „Worauf?“ da", "Das Ziel wählen: sein Name, das berührte Objekt, ein Tag."],
  "etapes": [["Öffnen", "Tippe im Blueprint auf den Rahmen des Knotens."], ["Worauf?", "Zeile {N:Objet}: Wähl das Ziel-Objekt."], ["Einstellungen", "Stell ein, was der Knoten macht."]],
  "blocs": [
   ["p", "Wenn du im **{N:Blueprint}** auf den Rahmen eines Knotens tippst, öffnet sich ein Fenster mit zwei Teilen: **{N:①  Sur quoi ?}** (das Objekt, auf das der Knoten wirkt) und **{N:②  Réglages}** (was der Knoten macht: Tempo, Dauer, Text…). Wenn der Knoten auf kein Objekt wirkt (zum Beispiel **{N:Attendre}**), gibt es nur die Einstellungen."],
   ["h2", "Die Möglichkeiten der Zeile „Objekt“"],
   ["bloc", [["ul", [
    "**Ein Objekt mit seinem Namen**: Der Knoten wirkt auf dieses Objekt, und nur auf dieses.",
    "**{N:L'objet impliqué (l'objet touché)}**: das Objekt, das das Ereignis gerade berührt hat, oder das der Spieler gerade mit dem Finger angetippt hat. Beispiel: die Münze, die der Held aufsammelt, der Gegner, den ein Schuss trifft.",
    "**{N:L'objet de l'événement}**: das Objekt, das im Ereignis selbst gewählt ist. In **{N:Quand un objet touche un tag}** ist es das Objekt, das berührt (oft der Held).",
    "**{N:L'objet sélectionné (unité choisie)}**: in einem rundenbasierten Spiel die Einheit, die der Spieler gewählt hat.",
    "**{N:Tags (tous les objets de ce tag)}**: „# ennemi“ = Der Knoten wirkt auf **alle** Objekte mit diesem Tag.",
    "Die Objekte **anderer Szenen** (zum Beispiel das HUD) stehen weiter unten, nach Szene geordnet."]]]],
   ["p", "In einem **Ereignis** bietet die Liste nur Namen und Tags an: Das beteiligte Objekt gibt es noch nicht."],
   ["h2", "Die Knoten"],
   ["p", "Beispiel: ein einziger Knoten für **alle** Münzen. Dank des beteiligten Objekts verschwindet nur die berührte Münze."],
   ["chaine", [["ev", "{N:Quand un objet touche un tag}", "Held · piece"], ["→"], ["n", "{N:Détruire un objet}", "{N:L'objet impliqué (l'objet touché)}"], ["→"], ["n", "{N:Ajouter à une variable}", "score · 1"]]],
   ["p", "Manche Knoten haben eine zweite Zeile, **{N:Objet B}**: zum Beispiel die Vorlage, die kopiert wird, oder das Ziel, auf das gezielt wird."],
   ["h2", "Probier es aus"],
   ["p", "Setz mehrere Münzen mit dem Tag **piece** in die Szene, tippe auf **{N:Jouer}** und sammle sie: Eine nach der anderen verschwindet."],
   ["tip", "Ein Tag muss überall genau gleich geschrieben sein (Großbuchstaben, Akzente, Leerzeichen): siehe [Mein Spiel funktioniert nicht](guide:depannage)."]]},

 "faire-choisir-comportement": {
  "titre_page": "Welches Verhalten wähle ich für mein Objekt? | Yop2D Next",
  "description": "In Yop2D Next: Kulisse, Boden / Wand, Fällt und springt ab, Plattform-Figur, Patrouille, Figur von oben… die Verhalten der Objekte erklärt, in 2D und in 3D.",
  "h1": "Welches Verhalten wähle ich für mein Objekt?",
  "carte": ["Welches Verhalten wählen?", "Kulisse, Boden, Held, Gegner, Aufzug: die richtige Wahl."],
  "etapes": [["Öffnen", "Tippe auf das Objekt, dann auf {N:⚙ Comportement de l'objet}."], ["Wählen", "Eine einzige Wahl in {N:① COMMENT IL BOUGE ? (un seul choix)}."], ["Einstellen", "Tempo, Sprung, Steuerung in {N:② SES RÉGLAGES}."]],
  "blocs": [
   ["p", "Das **Verhalten** sagt, wie sich ein Objekt von selbst bewegt: eine Wand, die sich nicht bewegt, ein Held, der läuft und springt, ein Gegner, der hin und her geht… Dafür brauchst du keinen Knoten."],
   ["besoin", ["eine 2D-Szene mit einem Objekt (3D wird weiter unten erklärt)."]],
   ["h2", "Das Fenster öffnen"],
   ["p", "Tippe auf das Objekt, dann im Inspektor auf den Knopf **{N:⚙ Comportement de l'objet}**. Teil **{N:① COMMENT IL BOUGE ? (un seul choix)}**:"],
   ["bloc", [["ul", [
    "**{N:Décor}**: {N:Ne bouge pas, ne gêne personne}. Eine Wolke, ein Baum im Hintergrund.",
    "**{N:Sol / mur}**: {N:Ne bouge pas, on marche dessus, on s'y cogne}. Der Boden, die Plattformen, die Wände.",
    "**{N:Tombe et rebondit}**: {N:Caisse, ballon, rocher…}",
    "**{N:Personnage de plateforme}**: {N:Marche, saute, grimpe aux échelles (vu de côté)}. Dein Held in einem Plattformspiel.",
    "**{N:Patrouille (va-et-vient)}**: {N:Marche tout seul d'un côté puis de l'autre : idéal pour un ennemi}",
    "**{N:Personnage vu de dessus}**: {N:Va dans toutes les directions (aussi en vue iso)}. Der Held eines Spiels, das von oben gesehen wird.",
    "**{N:Glissé avec le doigt}**: {N:Le joueur le déplace en le touchant}",
    "**{N:Ascenseur (va et vient)}**: {N:Une plateforme qui bouge toute seule et emporte ce qui est posé dessus}",
    "**{N:Physique réaliste}**: {N:Chute, rebonds, poids, empilements : comme dans la vraie vie}"]]]],
   ["h2", "Die Einstellungen und die Kästchen dazu"],
   ["bloc", [["ul", [
    "**{N:② SES RÉGLAGES}**: je nach Wahl **{N:Commandes}** (Joystick oder Knöpfe), **{N:Vitesse}**, **{N:Hauteur de saut}**…",
    "**{N:③ IL EST AUSSI… (plusieurs choix)}**: **{N:Une échelle}**; für einen Boden auch **{N:Traversable par dessous}** und **{N:Emporte ce qui est posé dessus}**.",
    "**{N:④ ZONE DE CONTACT}**: der Teil des Objekts, der irgendwo anstößt (nützlich, wenn dein Held stecken bleibt)."]]]],
   ["h2", "In 3D"],
   ["p", "Tippe auf das Objekt. Im Inspektor, Teil **{N:Comportement}**, Zeile **{N:Comment il bouge}**: **{N:Décor (solide)}**, **{N:Traversable (pièce à ramasser, zone…)}**, **{N:Personnage à la 3e personne}**, **{N:Ennemi qui patrouille (va-et-vient)}**, **{N:Ennemi qui poursuit le héros}**, **{N:Véhicule (voiture, kart… conduit au joystick)}**, **{N:Objet physique (tombe, roule, rebondit)}**, **{N:Plateforme qui bouge (va-et-vient, ascenseur)}**."],
   ["h2", "Die Knoten"],
   ["p", "Um das Verhalten **während des Spiels** zu ändern (Tempo, Sprung …): Knoten **{N:Changer le comportement}**."],
   ["tip", "{N:Les nœuds sont prioritaires : si un nœud déplace l'objet (Déplacer, Pousser, Glisser vers, Impulsion, Modifier x / y), il fait ce que le nœud dit, même si le comportement ou l'ascenseur dit autre chose.}"]]},

 "_dep": [
  ["Mein Objekt reagiert nicht, wenn ich darauf tippe", [
   "Nur das Objekt, das **ganz vorne** unter dem Finger ist, bekommt die Berührung. Ein Text, ein Bild, eine Zone oder ein Feld darüber nimmt sie ihm weg: Hol dein Objekt nach vorne (**{N:Mettre devant}**) oder schieb das andere weg.",
   "Ein Objekt im **HUD** kommt immer vor den Objekten der Szene.",
   "Ein verstecktes Objekt (**{N:Visible en jeu}** ohne Häkchen, oder versteckt mit **{N:Visibilité}**) bekommt keine Berührung.",
   "Prüfe in **{N:Au clic sur un objet}** das gewählte Objekt: den richtigen Namen oder den richtigen **# Tag**.",
   "Ein Finger auf einem Joystick zählt nicht als Tippen."]],
  ["Meine Figur springt nicht", [
   "Sie muss das Verhalten **{N:Personnage de plateforme}** haben (Knopf **{N:⚙ Comportement de l'objet}**).",
   "Sie springt nur, wenn sie **auf einem Boden steht**: ein Objekt **{N:Sol / mur}**, feste Kacheln…",
   "Wenn **{N:Bouton pour sauter}** gewählt ist, lässt nur dieser Knopf sie springen. Sonst springt sie, wenn man den Joystick **nach oben** drückt.",
   "Wenn **{N:Commandes}** auf **{N:Aucune}** steht, steuern deine Knoten sie: Lass sie mit **{N:Impulsion (saut)}** springen.",
   "In 3D: Teil **{N:Comportement}** auf **{N:Personnage à la 3e personne}**, und **{N:Hauteur de saut}** größer als 0.",
   "Sprung zu klein? Siehe [Die Sprunghöhe ändern](guide:faire-hauteur-saut)."]],
  ["Meine Figur bleibt in Wänden oder Ecken stecken", [
   "Ihre Berührungszone ist wahrscheinlich zu groß (Haare, Schwert, leerer Platz um die Zeichnung).",
   "**{N:⚙ Comportement de l'objet}** → **{N:④ ZONE DE CONTACT}** → **{N:Où il se cogne}**: **{N:Sur mesure}**. Mach **{N:Largeur de la zone}** und **{N:Hauteur de la zone}** kleiner, damit sie zum Körper passen.",
   "**{N:Décalage X de la zone}** und **{N:Décalage Y de la zone}** verschieben die Zone (zum Beispiel zu den Füßen hin)."]],
  ["Die Einstellungen der 3D-Kamera ändern nichts", [
   "Der Teil **{N:CAMÉRA DU HÉROS}** (**{N:Derrière le héros}**, **{N:Par ses yeux}**, **{N:Vue de dessus}**) funktioniert nur, wenn die Szene einen **Helden** hat.",
   "Tippe auf deine Figur. Im Inspektor, Teil **{N:Comportement}**: **{N:Personnage à la 3e personne}** (oder **{N:Véhicule (voiture, kart… conduit au joystick)}**).",
   "Ohne Helden behält das Spiel die Ansicht des Editors: Richte sie ein, dann **{N:Vue}** → **{N:Utiliser cette vue pour le jeu}**."]],
  ["Ein Knoten macht nichts", [
   "Öffne das **{N:Journal}** (**{N:Menu}** → **{N:Journal}**, oder der Knopf **{N:Journal}** während der Partie): Dort stehen die Probleme der Knoten, mit der Uhrzeit.",
   "Im **{N:Blueprint}** sucht der Knopf **{N:Vérifier}** nach häufigen Fehlern.",
   "Sieh bei **{N:①  Sur quoi ?}** nach: Gibt es das Ziel-Objekt noch? Ein umbenanntes oder gelöschtes Objekt wird nicht mehr gefunden.",
   "Der Knoten muss mit Kabeln an ein Ereignis angeschlossen sein (siehe „Nichts passiert, wenn ich spiele“, weiter oben)."]],
 ],
 "_dep_scene": "**{N:Jouer}** startet im Editor die **offene** Szene, um sie auszuprobieren. Das fertige Spiel (APK, Web-Spiel) beginnt mit der Szene, die mit ★ markiert ist.",
}
