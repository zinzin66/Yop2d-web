T = {
 "titre_page": "Fragen zu Variablen, Texten und Daten | Yop2D Next",
 "description": "Zufallszahlen, Inventar, Laden, Rekord, neues Spiel, Name des Spielers, Schriften, schöne Titel, Dialoge: kurze Antworten für Yop2D Next, Frage für Frage.",
 "h1": "Fragen zu Variablen, Texten und Daten",
 "carte": ["Variablen, Texte und Daten", "Zufall, Inventar, Laden, Rekord, Schriften…"],
 "blocs": [
  ["p", "Die häufigsten Fragen zu Variablen (Punktestand, Leben, Geld…), Texten und Speicherständen. Die Namen in **fett** sind die, die du auf dem Bildschirm siehst."],
  ["tip", "Ein Wort, das du nicht verstehst? Sieh dir [Die Wörter von Yop2D](guide:glossaire) an. Zum Anfangen: [Eine Variable erstellen und benutzen](guide:faire-variable)."],

  ["h2", "Wie verhindere ich, dass eine Variable über eine Grenze geht?", "variable-limite"],
  ["bloc", [["ul", [
   "Knoten **{N:Garder une variable entre deux valeurs}** (Kategorie **{N:Variables & Inventaire}**): Wähle die **{N:Variable}**, dann das **Minimum** und das **Maximum**. Beispiel: Das Leben bleibt zwischen 0 und 100.",
   "Er wirkt **in dem Moment, in dem er läuft**: Verbinde ihn direkt nach jedem **{N:Ajouter à une variable}**, das diese Variable ändert.",
   "Für einen Zähler, der wieder auf 0 springt (eine Ziffer eines Zahlenschlosses), hat **{N:Ajouter à une variable}** auch die Einstellung **Zurück auf 0 nach**."]]]],

  ["h2", "Wie ziehe ich eine Zufallszahl?", "nombre-hasard"],
  ["bloc", [["ul", [
   "Knoten **{N:Nombre aléatoire}**: Er legt eine Zufallszahl in die gewählte **{N:Variable}**. Die Einstellung **Zwischen (min, max)** enthält `random(1, 6)` (ein Würfel): Ändere die beiden Zahlen, zum Beispiel `random(1, 100)`. Die erste und die letzte Zahl können beide herauskommen.",
   "In jeder Formel: `=random(1, 6)` (zum Beispiel in **{N:Modifier une variable}** oder für eine zufällige X-Position).",
   "**{N:Nombre au hasard}** ist etwas anderes: Das ist ein grüner Knoten (Kategorie **{N:Valeurs (fils verts)}**), der nichts speichert. Du verbindest ihn mit dem Knopf 🔗 mit der Einstellung eines anderen Knotens; er zieht jedes Mal eine neue Zahl."]]]],

  ["h2", "Wie mache ich ein Inventar?", "inventaire"],
  ["bloc", [["ol", [
   "Erstelle eine Spielvariable (**{N:VARIABLES DU JEU}** → **{N:Nouvelle variable}**), zum Beispiel **sac**, vom Typ **{N:Liste d'inventaire}**.",
   "Wenn der Held ein Objekt berührt: **{N:Quand un objet touche un tag}** → **{N:Ajouter à l'inventaire}** (Objekt **{N:L'objet impliqué (l'objet touché)}**, Variable **sac**). Der Name des Objekts kommt in die Tasche, nur einmal.",
   "Zum Prüfen: **{N:Si dans l'inventaire}** (Ausgänge **Wahr** / **Falsch**). Zum Herausnehmen: **{N:Retirer de l'inventaire}**.",
   "Zum Anzeigen: **{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Grille d'inventaire}**, dann **{N:Réglages et style…}** → **{N:Ou les choix d'une variable liste (inventaire), lue pendant le jeu}**: Wähle **sac**. Jedes Feld zeigt das Bild des Projekts, das den Namen des Objekts hat, sonst seinen Namen."]]]],
  ["tip", "Diese Knoten lesen den **Namen** des gewählten Objekts: Es muss noch in der Szene sein. Versteck es nach dem Aufheben (**{N:Visibilité}**: nein), statt es zu zerstören. Ein ganzes Beispiel: [Ein Schlüssel, der eine Tür öffnet](guide:faire-cle-porte)."],

  ["h2", "Wie kombiniere ich zwei Objekte (Stock + Tuch = Fackel)?", "combiner-objets"],
  ["bloc", [["ul", [
   "Knoten **{N:Combiner deux objets}**: **Objekt A**, **Objekt B** und **Name des Ergebnisobjekts** (zum Beispiel **torche**). A und B verschwinden; eine Kopie der Fackel erscheint dort, wo A war.",
   "Das Ergebnisobjekt muss in der Szene existieren, sonst passiert nichts: Setz eine Fackel hin und nimm im Inspektor das Häkchen bei **{N:Visible en jeu}** weg. Die Kopie selbst ist sichtbar.",
   "Für zwei Objekte **in der Tasche**: zweimal **{N:Retirer de l'inventaire}** (Stock, Tuch), dann **{N:Ajouter à l'inventaire}** mit der versteckten Fackel."]]]],

  ["h2", "Wie reagiert das Spiel, wenn sich eine Variable ändert?", "quand-variable-change"],
  ["bloc", [["ul", [
   "Ereignis **{N:Quand une variable change}**: Wähle die Variable. Es startet bei jeder Änderung, egal woher sie kommt. Beispiel: wenn sich **vie** ändert → **{N:Modifier un texte}** `=vie`, dann prüfen, ob das Leben auf 0 ist.",
   "Es startet nicht, wenn das Spiel beginnt, nur wenn sich der Wert ändert.",
   "Es funktioniert mit den **{N:VARIABLES DU JEU}**, nicht mit den Variablen eines Objekts."]]]],

  ["h2", "Wie mache ich einen Laden (mit Münzen kaufen)?", "boutique"],
  ["bloc", [["ol", [
   "Eine Spielvariable **pieces** (**{N:Nombre entier}**) und ein Knopf **Kaufen** (**{N:Ajouter}** → **{N:Interactifs}** → **{N:Bouton avec texte}**).",
   "**{N:Au clic sur un objet}** (der Knopf) → **{N:Si une variable…}**: **pieces**, **ist mindestens**, Wert **10** (der Preis).",
   "Ausgang **Wahr** → **{N:Ajouter à une variable}**: **pieces**, **-10** → **{N:Ajouter à l'inventaire}** (das Schwert, in der Szene versteckt) → **{N:Modifier un texte}** `=pieces`.",
   "Ausgang **Falsch** → **{N:Petit message en bas de l'écran}**, um zu sagen, dass die Münzen nicht reichen."]]]],
  ["tip", "Viele Sachen zu verkaufen? Schreib die Preise in eine Tabelle: siehe [Eine Produktliste machen](guide:faire-tableau-produits)."],

  ["h2", "Wie benutze ich eine Datentabelle in einer Formel?", "tableau-formule"],
  ["bloc", [["ul", [
   "Schreib `=tableau(\"Monstres\", \"Orc\", \"Vie\")`: den Namen der Tabelle, dann die Zeile, dann die Spalte, in Anführungszeichen. Groß- und Kleinschreibung und Akzente sind egal; wenn das Feld nicht existiert, ist das Ergebnis 0.",
   "Das geht in jeder Einstellung, die eine Formel annimmt (**{N:Modifier une variable}**, **{N:Modifier un texte}**, **{N:Condition}**…). Die Zeile kann aus einer Variable kommen, ohne Anführungszeichen: `=tableau(\"Monstres\", ligne_tableau, \"Vie\")`.",
   "Um einem Objekt alle Spalten auf einmal zu geben: **{N:Donner les valeurs d'une ligne (tableau)}**. Anleitung: [Eine Produktliste machen](guide:faire-tableau-produits).",
   "Danach ist jede Spalte eine Variable des Objekts: Um sie zu ändern, bieten **{N:Ajouter à une variable}** oder **{N:Modifier une variable}** sie in der Gruppe **{N:Variables des objets (colonnes des tableaux…)}** an. Du musst keine Spielvariable mit demselben Namen erstellen."]]]],

  ["h2", "Wie schreibe ich die Dialoge meines Spiels?", "ecrire-dialogues"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** → **{N:Outils}** → **{N:Textes et dialogues}**, dann **{N:Ouvrir}**.",
   "**{N:Nouvelle phrase}**, dann gib ihr einen **{N:Nom de la phrase (pour les nœuds)}**: **intro.bonjour** steckt den Satz in die Gruppe **intro**.",
   "Schreib den Satz in jeder Sprache (Knopf **{N:Langues}**, um zu wählen, welche angezeigt werden). **{N:Aperçu dans le jeu}** zeigt das Dialogfeld.",
   "Im **{N:Blueprint}**: **{N:Afficher un dialogue}** schreibt den Satz in ein Textobjekt; in **{N:Dire une phrase}** tippst du auf **{N:Prendre dans les textes du jeu}**."]]]],
  ["tip", "Sieh dir auch [Einen Text in mehreren Sprachen schreiben](guide:faire-langues) und [Eine Figur sprechen lassen](guide:faire-parler) an."],

  ["h2", "Wie frage ich den Spieler nach seinem Namen?", "demander-prenom"],
  ["bloc", [["ul", [
   "Am einfachsten: Knoten **{N:Demander un texte au joueur (prénom…)}** (Variable **prenom**, vom Typ **{N:Texte}**). Ein Fenster mit der Tastatur öffnet sich; die nächsten Knoten starten, wenn der Spieler auf OK tippt.",
   "Schreib in **{N:Dire une phrase}** `{prenom}` in den Satz, um den Namen zu zeigen. In einem Text: **{N:Modifier un texte}** `=prenom`.",
   "Oder ein Feld in deiner Szene: **{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Champ de texte}**. Wähle in **{N:Réglages et style…}** die **{N:Variable qui reçoit le texte}** und nimm dann das Ereignis **{N:Quand le joueur a fini d'écrire}**."]]]],

  ["h2", "Wie ändere ich die Schrift eines Textes?", "changer-police"],
  ["bloc", [["ul", [
   "Tippe auf den Text, dann im Inspektor auf die Zeile **{N:Police}**: Wähle eine Schrift aus der Bibliothek (jeder Name ist in seiner eigenen Schrift geschrieben). **{N:Police normale}** holt die Anfangsschrift zurück.",
   "Für einen Knopf oder ein Oberflächen-Element: **{N:Réglages et style…}** → **{N:Police}**.",
   "Deine eigene Schrift (.ttf oder .otf): Teil **{N:FICHIERS}** im linken Feld → **{N:Importer (tout)}**. Danach erscheint sie in der Liste der Schriften.",
   "Während des Spiels: Knoten **{N:Changer la police du texte}**."]]]],

  ["h2", "Wie mache ich einen schönen Titel?", "joli-titre"],
  ["bloc", [["ul", [
   "**{N:Ajouter}** → **{N:Textes}** → **{N:Titre stylisé}**. Im Inspektor, Zeile **{N:Style}**: Wähle einen fertigen Stil (mit seiner Schrift) oder **{N:Créer un nouveau style…}**.",
   "Der kleine Stift daneben (**{N:Modifier ce style…}**) stellt Umriss, Schatten, Neon, Relief, Farbverlauf, Biegung… ein.",
   "Alle Stile des Projekts: **{N:Ajouter}** → **{N:Outils}** → **{N:Styles de titres}**."]]]],

  ["h2", "Wie zeige ich eine kurze Nachricht unten auf dem Bildschirm?", "petit-message"],
  ["bloc", [["ul", [
   "Knoten **{N:Petit message en bas de l'écran}**: Schreib die **Nachricht**. Sie bleibt etwa 2 Sekunden und verschwindet dann von selbst.",
   "Fang mit **=** an, wenn gerechnet werden soll: `=\"Score \" + score`.",
   "Für eine Nachricht, die wartet, bis der Spieler auf OK tippt: **{N:Afficher une fenêtre d'alerte}**. Für einen Text, der stehen bleibt: ein Textobjekt und **{N:Modifier un texte}**."]]]],

  ["h2", "Wie mache ich einen Text, der sich Buchstabe für Buchstabe schreibt?", "lettre-par-lettre"],
  ["bloc", [["ul", [
   "Knoten **{N:Dire une phrase}**: Der Satz wird Buchstabe für Buchstabe in ein Dialogfeld geschrieben. Wenn man währenddessen auf den Bildschirm tippt, erscheint der ganze Satz; noch einmal tippen geht weiter.",
   "Die Geschwindigkeit der Buchstaben stellst du unter **{N:Ajouter}** → **{N:Outils}** → **{N:Style des dialogues}** ein.",
   "**{N:Afficher un dialogue}** und **{N:Modifier un texte}** zeigen den ganzen Text auf einmal. Sieh dir [Eine Figur sprechen lassen](guide:faire-parler) an."]]]],

  ["h2", "Wie mache ich einen Rekord (Bestwert)?", "meilleur-score"],
  ["bloc", [["ol", [
   "Zwei Spielvariablen: **score** und **record** (**{N:Nombre entier}**, am Anfang 0).",
   "**{N:Au démarrage}** → **{N:Charger les variables depuis un fichier}**: Name des Speicherstands **record**, Variablen **record**.",
   "Am Ende der Partie → **{N:Si une variable…}**: **score**, **ist größer als**, Wert `=record`.",
   "Ausgang **Wahr** → **{N:Modifier une variable}**: **record**, Wert `=score` → **{N:Sauvegarder les variables dans un fichier}**: Name des Speicherstands **record**, Variablen **record**.",
   "Zum Anzeigen: **{N:Modifier un texte}** `=record`."]]]],
  ["tip", "Vergiss das **=** in `=score` nicht: Ohne es bekommt die Variable das Wort „score“. Mehr dazu: [Den Punktestand nach dem Schließen des Spiels behalten](guide:faire-sauvegarde)."],

  ["h2", "Wie lösche ich den Speicherstand (Neues Spiel)?", "effacer-sauvegarde"],
  ["bloc", [["ul", [
   "Knopf **Neues Spiel** → **{N:Supprimer une sauvegarde}**: Schreib denselben **Namen des Speicherstands** wie in **{N:Sauvegarder les variables dans un fichier}** (* löscht alle Speicherstände des Spiels, auch den Rekord).",
   "Die Datei ist gelöscht, aber die Variablen behalten ihren Wert in der laufenden Partie: Setz sie mit **{N:Modifier une variable}** zurück (Punktestand auf 0, Leben auf 3…).",
   "Knopf **Weiterspielen**: **{N:Au démarrage}** → **{N:Si une sauvegarde existe}** → Ausgang **Falsch** → **{N:Visibilité}**: nein (der Knopf bleibt versteckt, solange es nichts zum Weiterspielen gibt).",
   "„Den Zustand speichern“ oder „in eine Datei“? Sieh dir [Was ist der Unterschied zwischen…?](guide:differences) an."]]]],

  ["tip", "Deine Frage ist nicht dabei? Sieh dir [Wo finde ich…?](guide:ou-trouver) und [Mein Spiel funktioniert nicht](guide:depannage) an."]
 ]
}
