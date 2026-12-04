T = {
 "titre_page": "Fragen zu Rätseln, Karten und rundenbasierten Spielen | Yop2D Next",
 "description": "Drei gewinnt, Memory, Kartenspiele, Punkte verbinden, Würfeln, rundenbasierte Spiele, Computergegner, Nebel des Krieges, Sechsecke: fertige Knoten in Yop2D Next.",
 "h1": "Fragen zu Rätseln, Karten und rundenbasierten Spielen",
 "carte": ["Rätsel, Karten und Rundenspiele", "Drei gewinnt, Memory, Karten, Würfel, Strategie…"],
 "blocs": [
  ["p", "Yop2D Next hat fertige Knoten für Rätselspiele, Kartenspiele und Strategiespiele. Die Namen in **Fettschrift** siehst du so auf dem Bildschirm."],
  ["tip", "Ein Wort, das du nicht verstehst? Schau in [Die Wörter von Yop2D](guide:glossaire)."],
  ["h2", "Wie mache ich ein Drei-gewinnt-Spiel (wie Candy Crush)?", "aligner-3"],
  ["bloc", [["ol", [
   "Leg ein Objekt als Spielbrett hin (zum Beispiel ein **{N:Carré}**) und ein paar Vorbild-Objekte: die Steine (mindestens 3, einer pro Farbe), außerhalb des Bildschirms.",
   "**{N:Au démarrage}** → **{N:Remplir la grille}**: Objekt = das Spielbrett, die Anzahl der Spalten und Zeilen und die Namen der Steine, durch Kommas getrennt. Am Anfang gibt es nie eine fertige Reihe.",
   "**{N:Doigt appuyé}** → **{N:Jouer sur la grille (aligner 3)}** (Objekt = das Spielbrett). Der Spieler tauscht zwei benachbarte Steine; Steine in einer Reihe verschwinden, die anderen fallen nach unten.",
   "Ein Ausgang startet für jeden Stein in einer Reihe (um Punkte zu geben), ein anderer, wenn der Zug fertig ist (um Züge zu zählen). Ein „Mischen“-Knopf: **{N:Mélanger la grille}**."]]]],
  ["tip", "Um ein ganzes Spiel zu sehen: **{N:Accueil}** → **{N:Exemples de jeux}** → „Candy match“."],
  ["h2", "Wie mache ich ein Memory (Paare finden)?", "memory"],
  ["bloc", [["ul", [
   "Jede Karte = ein Bild (ihre Vorderseite) mit dem Tag „carte“. Leg ein Bild ihrer Rückseite darüber, mit dem Tag „dos“, und wähle die Karte als sein **{N:Objet Parent}** (Inspektor, Teil **{N:Pour les nœuds (tag, parent)}**).",
   "**{N:Au démarrage}** → **{N:Mélanger les places}** auf „# carte“: Die Karten tauschen ihre Plätze, ihre Rückseiten folgen ihnen.",
   "**{N:Au clic sur un objet}** auf „# dos“ → **{N:Visibilité}** (das beteiligte Objekt, nein): Die Karte wird umgedreht. Dann merken sich Variablen die erste Karte, um sie mit der zweiten zu vergleichen.",
   "Am einfachsten: Öffne das fertige Beispiel **{N:Accueil}** → **{N:Exemples de jeux}** → „Memory cards“ und schau dir seinen **{N:Blueprint}** an."]]]],
  ["h2", "Wie mache ich ein Kartenspiel (Poker, Karten ziehen, Karten auswählen)?", "jeu-cartes"],
  ["bloc", [["ul", [
   "Jede Karte = ein Bild mit dem Tag des Stapels („paquet“). Gib ihr ihren **Wert** (2 bis 14, das Ass ist 14) und ihre **Farbe** (eine Zahl pro Farbe) mit **{N:Modifier une statistique}**.",
   "**{N:Piocher des cartes}** füllt die Hand des Spielers bis zu der Anzahl, die du willst, und legt die Karten in eine Reihe.",
   "**{N:Ranger les cartes}** bringt die Hand wieder in Ordnung; die ausgewählten Karten (Tag „choisie“) werden ein bisschen angehoben.",
   "**{N:Combinaison de cartes (poker)}** schaut sich die ausgewählten Karten an und geht durch den richtigen Ausgang: Paar, Drilling, Straße, Flush, Full House…",
   "Ganzes Beispiel: **{N:Exemples de jeux}** → „Asse und Joker“."]]]],
  ["h2", "Wie mache ich ein „Punkte verbinden“-Spiel?", "relier-points"],
  ["bloc", [["ol", [
   "Leg ein Objekt als Gitter hin (ein **{N:Carré}**) und Punkte darauf: Formen **{N:Rond}** mit dem Tag „point“. Zwei Punkte der **gleichen Farbe** sind ein Paar.",
   "**{N:Doigt appuyé}** → **{N:Relier les points}**: Objekt = das Gitter, die Anzahl der Spalten und Zeilen.",
   "Der Spieler zieht einen Draht von einem Punkt zu seinem Zwilling, Kästchen für Kästchen. Ein Ausgang startet für jedes verbundene Paar, ein anderer, wenn alles verbunden ist (nächstes Level!)."]]]],
  ["tip", "Ganzes Beispiel: **{N:Exemples de jeux}** → „Verbinde die Punkte“."],
  ["h2", "Wie würfle ich?", "lancer-de"],
  ["bloc", [["ol", [
   "Erstelle eine Variable „dice“ (**{N:Nouvelle variable}**).",
   "Ein „Würfeln“-Knopf: **{N:Au clic sur un objet}** → **{N:Modifier une variable}** „dice“ = `=random(1, 6)`: eine Zahl von 1 bis 6, die 6 ist dabei.",
   "**{N:Modifier un texte}** = `=dice`, um das Ergebnis zu zeigen.",
   "Um eine Spielfigur um so viele Felder zu bewegen: **{N:Répéter}** (Anzahl `=dice`) → jedes Mal → **{N:Déplacer le pion d'une case}**."]]]],
  ["tip", "Eine fertige Vorlage: **{N:Accueil}** → **{N:Comment faire ?}** → „Wenn / Sonst: würfeln“."],
  ["h2", "Wie mache ich ein rundenbasiertes Spiel (Strategie)?", "tour-par-tour"],
  ["bloc", [["ol", [
   "Leg eine **{N:Décor en tuiles}** (die Karte) und deine Einheiten hin: Tag „joueur“ für deine, „ennemi“ für die anderen.",
   "**{N:Au démarrage}** → **{N:Donner une fiche d'unité}** für jede Einheit (Leben, Angriff, Bewegung…), dann **{N:Passer au tour suivant}** (Teams „joueur,ennemi“).",
   "Antippen einer Einheit: **{N:Si c'est le tour de…}** „joueur“ → **{N:Sélectionner l'objet}** → **{N:Montrer les cases accessibles}**.",
   "Antippen der Karte: **{N:Si la case est accessible}** → **{N:Aller à la case (chemin)}**. Dann **{N:Attaquer}**, **{N:Marquer comme ayant joué}** und **{N:Passer au tour suivant}**.",
   "Am Anfang jeder Runde startet das **{N:Quand un événement est appelé}** „tour_joueur“ oder „tour_ennemi“ von selbst: Dort lässt du jedes Team spielen."]]]],
  ["tip", "Alle diese Knoten sind in der Kategorie **{N:Tour par tour (stratégie)}**. Beispiel Schritt für Schritt: **{N:Exemples de jeux}** → „Tactics tutorial“."],
  ["h2", "Wie lasse ich in einem rundenbasierten Spiel den Computer spielen?", "ordinateur-joue"],
  ["bloc", [["ul", [
   "Im **{N:Quand un événement est appelé}** „tour_ennemi“: **{N:Jouer comme un ordinateur (IA)}** auf der gegnerischen Einheit, mit den Tags der Gegner, auf die sie zielen soll („joueur“).",
   "Die Einheit sucht sich selbst das beste Feld aus und geht dorthin. Wähle ihren Stil: angriffslustig, vorsichtig oder verteidigend.",
   "Wenn sie angekommen ist, wird das gewählte Ziel zum beteiligten Objekt: Verbinde **{N:Attaquer}** (die Einheit greift das beteiligte Objekt an), dann **{N:Passer au tour suivant}**.",
   "Die Einheit braucht ein Datenblatt (**{N:Donner une fiche d'unité}**): Der Computer benutzt ihre Bewegung und ihre Reichweite."]]]],
  ["h2", "Wie mache ich einen Nebel des Krieges?", "brouillard"],
  ["bloc", [["ul", [
   "**{N:Mettre à jour le brouillard de guerre}**: Die Felder, die dein Team nicht sehen kann, werden dunkel, und versteckte Gegner verschwinden.",
   "Schreib das Tag deines Teams („joueur“) und das Tag der Gegner, die versteckt werden sollen („ennemi“). Jede Einheit sieht 3 Felder um sich herum (das kannst du ändern).",
   "Lass diesen Knoten am Anfang jeder Runde und nach jeder Bewegung noch einmal laufen.",
   "**{N:Enlever le brouillard de guerre}** zeigt die ganze Karte (zum Beispiel am Ende des Spiels)."]]]],
  ["h2", "Wie gebe ich Einheiten Werte (Angriff, Verteidigung, Munition)?", "statistiques"],
  ["bloc", [["ul", [
   "**{N:Donner une fiche d'unité}** (unter **{N:Au démarrage}**): Leben, Angriff, Verteidigung, Bewegung und Reichweite. Du kannst sie überall lesen, zum Beispiel `=archer.attaque`.",
   "Ein eigener Wert (Munition, Mana, Rüstung…): **{N:Modifier une statistique}** zählt etwas dazu, zieht etwas ab oder setzt ihn fest. Er wird von selbst erstellt.",
   "Zum Prüfen: **{N:Si la statistique…}** (zum Beispiel „Munition größer als 0“ vor dem Schießen).",
   "**{N:Attaquer}** benutzt diese Datenblätter von selbst: Schaden = Angriff des Angreifers minus Verteidigung des Ziels."]]]],
  ["h2", "Wie mache ich Sechseck- oder isometrische (Rauten-)Felder?", "hexagones"],
  ["bloc", [["ul", [
   "Mit einer **{N:Décor en tuiles}**: Tippe darauf, dann im Inspektor **{N:Configurer les tuiles}** → **{N:Forme des cases}**: **{N:Carrées}**, **{N:Hexagones (plat en haut)}**, **{N:Hexagones (pointe en haut)}** oder **{N:Losanges (vue iso)}**.",
   "Ohne Kachel-Kulisse: **{N:Au démarrage}** → **{N:Forme de la grille (hexagones, isométrique)}**, und leg die Bilder deiner Felder selbst hin.",
   "Danach folgen alle Gitter-Knoten der gewählten Form: **{N:Montrer les cases accessibles}**, **{N:Aller à la case (chemin)}**, **{N:Déplacer le pion d'une case}**, **{N:Placer sur une case (colonne, ligne)}**…"]]]],
  ["tip", "Du findest einen Knoten nicht? Schau im **{N:Blueprint}** in die Kategorien **{N:Puzzles et cartes}** und **{N:Tour par tour (stratégie)}** oder lies [Mein Spiel funktioniert nicht](guide:depannage)."]
 ]
}
