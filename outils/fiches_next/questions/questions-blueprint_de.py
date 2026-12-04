T = {
 "titre_page": "Fragen zum Blueprint und zu den Knoten | Yop2D Next",
 "description": "Knoten hinzufügen und verbinden, aufräumen, in eine andere Szene kopieren, Formeln, Aktionen wiederholen, eigene Knoten: der Blueprint von Yop2D Next erklärt.",
 "h1": "Fragen zum Blueprint und zu den Knoten",
 "carte": ["Der Blueprint und die Knoten", "Hinzufügen, verbinden, aufräumen, Formeln, wiederholen, meine Knoten…"],
 "blocs": [
  ["p", "Der **{N:Blueprint}** ist der Bildschirm, auf dem du die Knoten setzt, die dein Spiel lebendig machen. Hier sind die Antworten auf die häufigsten Fragen. Die Namen in **fett** sind die, die du auf dem Bildschirm siehst."],
  ["tip", "Ein Wort, das du nicht verstehst? Sieh dir [Die Wörter von Yop2D](guide:glossaire) an."],

  ["h2", "Wie füge ich einen Knoten hinzu?", "ajouter-noeud"],
  ["bloc", [["ul", [
   "Tippe im **{N:Blueprint}** auf den **Pfeil oben links**: Die Liste **{N:NŒUDS}** öffnet sich.",
   "Schreib ein einfaches Wort in **{N:Rechercher un nœud…}** (springen, Ton, Leben…) oder öffne eine Kategorie. Die Knoten, die du zuletzt benutzt hast, stehen unter **{N:RÉCENTS}**.",
   "Tippe auf den Knoten: Er erscheint in der Mitte des Bildschirms, und sein Einstellungsfenster öffnet sich (wenn er Einstellungen hat).",
   "Noch ein Weg: Zieh deinen Finger vom Ausgangskreis eines Knotens weg und lass an einer leeren Stelle los. Die Liste **{N:Et ensuite ?}** öffnet sich: Der Knoten, den du wählst, wird gesetzt **und ist schon verbunden**."]]]],

  ["h2", "Wie verbinde ich zwei Knoten (und schneide ein Kabel durch)?", "relier-noeuds"],
  ["bloc", [["ul", [
   "Zieh deinen Finger vom **rechten Kreis** eines Knotens (seinem Ausgang) zum Kreis **{N:Entrer}** links am nächsten Knoten. Ein Kabel erscheint: Der 2. Knoten läuft nach dem 1.",
   "Ein Ausgang hat **nur ein Kabel**: Wenn du ihn woanders anschließt, verschwindet das alte Kabel. Um mehrere Dinge zu tun, setz die Knoten hintereinander oder nimm **{N:Séquence}**.",
   "Um ein Kabel durchzuschneiden: Zieh sein Ende aus dem Kreis **{N:Entrer}**, in dem es steckt, und lass es an einer leeren Stelle los. Die Meldung **{N:Fil coupé}** erscheint.",
   "Ein Knoten, den kein Kabel mit einem Ereignis (wie **{N:Au démarrage}**) verbindet, läuft nie."]]]],

  ["h2", "Warum stehen manche Knoten unter „{N:Nœuds 3D seulement}“?", "noeuds-3d"],
  ["bloc", [["ul", [
   "Diese Knoten (**{N:Caméra 3D}**, **{N:Mouvements 3D}**, **{N:Physique 3D}**…) sind für **3D-Szenen** gemacht. In einer 2D-Szene bringen sie nichts.",
   "In einer 2D-Szene ist dieser Teil **unten in der Liste zugeklappt**, damit er dich nicht stört. Tippe darauf, um ihn zu öffnen.",
   "In einer 3D-Szene ist er **oben in der Liste offen**. Die anderen Knoten (**{N:NŒUDS 2D ET 3D}**) funktionieren auch in 3D."]]]],

  ["h2", "Wie räume ich einen unordentlichen Blueprint auf?", "ranger-blueprint"],
  ["bloc", [["ul", [
   "Tippe in der oberen Leiste auf **{N:Ranger}**: Jedes Ereignis und alles, was danach kommt, wird von links nach rechts in eine Reihe gebracht.",
   "Gefällt dir das Ergebnis nicht? **{N:Annuler|geste}** setzt die Knoten wieder dahin, wo sie waren.",
   "**{N:Tout voir}** zeigt alle Knoten auf einmal. Um Knoten unter einem Titel zu sammeln: **{N:Cadre}** (siehe die Frage zum Notizzettel weiter unten)."]]]],

  ["h2", "Wie kopiere ich Knoten in eine andere Szene?", "copier-autre-scene"],
  ["bloc", [["ol", [
   "Tippe auf **{N:Choisir}** und dann auf die Knoten, die du kopieren willst (oder zieh den Finger über eine leere Stelle, um einen Rahmen um sie zu zeichnen).",
   "Tippe auf **{N:Copier}** und dann auf **{N:Terminé}**.",
   "Wechsle die Szene mit dem Knopf, der den **Namen der Szene** (▾) zeigt, oben im **{N:Blueprint}**.",
   "Tippe auf **{N:Coller}**: Zieh die Knoten an ihren Platz und tippe dann auf **{N:Terminé}**. Das geht auch in einem anderen Projekt.",
   "Prüf das Zielobjekt in **{N:①  Sur quoi ?}**: Die neue Szene hat vielleicht kein Objekt mit demselben Namen."]]]],

  ["h2", "Wofür ist ein Notizzettel im Blueprint?", "post-it"],
  ["bloc", [["ul", [
   "Ein **{N:Post-it}** ist eine Notiz für dich („hier verliert der Spieler ein Leben“). Er ändert **nichts** am Spiel.",
   "Tippe in der oberen Leiste auf **{N:Post-it}**, schreib einen **{N:Titre}** und einen **{N:Texte}** und wähle eine **{N:Couleur}**. Tippe später darauf, um ihn zu ändern; **{N:Retirer}** löscht ihn.",
   "Der kleine Knopf **–** klappt ihn zu einem kleinen „i“-Symbol zusammen.",
   "**{N:Cadre}** zeichnet einen Rahmen um Knoten, mit einem Titel und einer Erklärung (Knopf **?**). Wenn du den Rahmen verschiebst, wandern die Knoten darin mit."]]]],

  ["h2", "Wie schreibe ich eine Formel (=score + 1)?", "formule"],
  ["bloc", [["ul", [
   "Fang in einer Einstellung mit **=** an: `=score + 1` ergibt den Wert der Variable score plus 1. Ohne **=** zeigt eine Text-Einstellung genau das, was du geschrieben hast, Wort für Wort.",
   "Beispiele, die funktionieren: `=random(1, 6)` (eine Zahl von 1 bis 6, die 6 gehört dazu), `=player.x + 50` (die Position des Objekts player plus 50), `=\"Score : \" + score`, `=distance(player, boss)`.",
   "Auf einem breiten Bildschirm (Tablet) ist die Spalte **{N:VALEURS À INSÉRER}** links im Einstellungsfenster: Tippe auf ein Feld und dann auf einen Wert (**{N:Le hasard (1 à 6)}**, eine Variable, die Position eines Objekts). Er wird zur Formel hinzugefügt, ohne Tippen.",
   "In **{N:Condition}** brauchst du kein **=**: Schreib `score >= 10`. Um zwischen den verschiedenen Prüf-Knoten zu wählen, sieh dir [Was ist der Unterschied zwischen…?](guide:differences) an."]]]],

  ["h2", "Was sind grüne Knoten und grüne Kabel?", "fils-verts"],
  ["bloc", [["ul", [
   "Ein grüner Knoten (Kategorie **{N:Valeurs (fils verts)}**) macht allein nichts: Er **rechnet eine Zahl aus**, während das Spiel läuft (**{N:Nombre au hasard}**, **{N:Valeur d'un objet}**, **{N:Calcul}**, **{N:Distance entre 2 objets}**…).",
   "Sein grünes Kabel ersetzt eine Einstellung eines anderen Knotens: Zum Beispiel kommt die Geschwindigkeit aus **{N:Nombre au hasard}**.",
   "Zum Hinzufügen: Tippe im Einstellungsfenster neben der Einstellung auf **{N:Brancher une valeur}** und wähle dann den grünen Knoten. Oder zieh die Raute ◆ eines grünen Knotens auf einen Knoten: **{N:Brancher sur quel réglage ?}**.",
   "Zum Entfernen: **{N:Débrancher}** (✕). Eine Formel macht oft dasselbe schneller: Sieh dir die Frage zu den Formeln an."]]]],

  ["h2", "Wie mache ich etwas alle 2 Sekunden?", "toutes-les-2-secondes"],
  ["bloc", [["ol", [
   "Verbinde **{N:Au démarrage}** → **{N:Répéter}**.",
   "Stell **{N:Répéter}** ein: 2 Sekunden zwischen jedem Mal und die Anzahl der Male (0 = endlos). Gib ihm einen Namen (zum Beispiel „regen“), wenn du ihn später stoppen willst.",
   "Verbinde seinen mittleren Ausgang („Jedes Mal“) mit deiner Aktion: **{N:Créer un objet}**, **{N:Jouer un son}**…",
   "Zum Stoppen: **{N:Arrêter un minuteur}** mit demselben Namen (leer = alle Timer).",
   "Setz ihn nicht unter **{N:À chaque image}**. Um etwas **nur einmal** nach einer Weile zu tun: **{N:Attendre}**. Ein ganzes Beispiel: [Gegner erscheinen lassen](guide:faire-apparitions)."]]]],

  ["h2", "Wofür ist der Knoten „{N:Séquence}“?", "sequence"],
  ["bloc", [["ul", [
   "Er lässt seine Ausgänge **1, 2, 3, 4** nacheinander laufen, ausgehend von einem einzigen Ereignis.",
   "Beispiel: **{N:Au démarrage}** → **{N:Séquence}**: 1 = den Spieler hinsetzen, 2 = die Musik starten, 3 = den Punktestand zeigen.",
   "Praktisch, weil ein Ausgang nur ein Kabel hat: **{N:Séquence}** gibt dir 4 ordentliche Startpunkte. Ein Ausgang ohne Kabel wird übersprungen.",
   "Achtung: Ein **{N:Attendre}** in Zweig 1 hält Zweig 2 nicht auf. Um zu warten, setz die Knoten hintereinander."]]]],

  ["h2", "Wofür ist der Knoten „{N:Selon la valeur}“?", "selon-la-valeur"],
  ["bloc", [["ul", [
   "Er wählt **einen Ausgang** je nach einem Wert, statt mehrere Prüfungen zu stapeln.",
   "Schreib den Wert, der geprüft wird (zum Beispiel `=bonus`, eine Variable), und bis zu 6 Fälle (1, 2, 3… oder Wörter: Schwert, Bogen).",
   "Der Knoten folgt dem Ausgang des ersten passenden Falls: 1 = Schwert, 2 = Bogen, 3 = Zauberstab. Wenn kein Fall passt, folgt er **{N:Aucun}**.",
   "Danach geht es über seinen letzten Ausgang („Danach“) weiter, egal welcher Fall es war."]]]],

  ["h2", "Wofür ist „{N:Pas plus d'une fois toutes les…}“ (damit sich etwas nicht zu schnell wiederholt)?", "cooldown"],
  ["bloc", [["ul", [
   "Er lässt eine Aktion **höchstens einmal** pro Wartezeit (in Sekunden) durch. Perfekt für einen Schuss oder einen Sprung, den man nicht dauernd drücken soll.",
   "Beispiel: **{N:Au clic sur un objet}** (Feuerknopf) → **{N:Pas plus d'une fois toutes les…}** 0.5 → Ausgang **{N:Prêt}** → **{N:Tirer un objet}**.",
   "Zu früh? Der Knoten folgt dem anderen Ausgang („Noch nicht“): Lass ihn leer oder spiel einen kleinen Ton.",
   "Wenn du ein Objekt in **{N:①  Sur quoi ?}** wählst, hat jedes Objekt seine eigene Wartezeit (jeder Gegner schießt in seinem eigenen Takt). Sieh dir auch [Schießen](guide:faire-tirer) an."]]]],

  ["h2", "Wie mache ich „für jeden Gegner…“?", "pour-chaque-ennemi"],
  ["bloc", [["ul", [
   "Am einfachsten: Viele Knoten nehmen **{N:Tags (tous les objets de ce tag)}** in **{N:①  Sur quoi ?}** an. Der Knoten wirkt dann auf **alle** Gegner auf einmal.",
   "Um die Gegner **einen nach dem anderen** zu behandeln (prüfen, zählen): **{N:Pour chaque objet (d'un tag)}**. Schreib den Tag (enemy).",
   "Sein Ausgang **{N:Pour chacun}** läuft einmal pro Gegner. Jedes Mal wird dieser Gegner zu **{N:L'objet impliqué (l'objet touché)}**: Wähle ihn in **{N:①  Sur quoi ?}** der nächsten Knoten. Beispiel für eine Prüfung: **{N:Condition}** `implique.x > 500`.",
   "Wenn alle dran waren, folgt er **{N:Fini}**. Sieh dir auch [Mehrere Objekte, die dasselbe tun](guide:faire-plusieurs-objets) an."]]]],

  ["h2", "Wie schicke ich eine „Nachricht“, um dieselben Knoten von mehreren Stellen aus zu starten?", "message-evenement"],
  ["bloc", [["ul", [
   "In Yop2D hat nicht jedes Objekt seine eigenen Knoten: Jede Szene hat **einen Blueprint** für alle ihre Objekte.",
   "Setz ein Ereignis **{N:Quand un événement est appelé}** und gib ihm einen Namen (verloren). Setz die Knoten, die laufen sollen, darunter.",
   "Überall im selben **{N:Blueprint}** startet **{N:Appeler un événement}** mit demselben Namen diese Knoten. Prefabs, die in der Szene stehen, hören es auch.",
   "Zwischen der Szene und dem HUD (zwei Blueprints): Ändere eine Spielvariable und fang sie mit **{N:Quand une variable change}** auf. Für Knoten, die du in **jeder** Szene benutzen kannst: siehe die nächste Frage."]]]],

  ["h2", "Wie baue ich meinen eigenen Knoten?", "mon-noeud"],
  ["bloc", [["ol", [
   "Tippe im **{N:Blueprint}** auf den Knopf, der den **Namen der Szene** (▾) zeigt, dann auf **{N:Créer mon nœud…}** und gib ihm einen Namen (LebenVerlieren). Das geht auch im Feld **{N:RESSOURCES}** des Editors, Teil **{N:MES NŒUDS}**.",
   "Ein neuer Blueprint öffnet sich, mit **{N:Au démarrage}**: Dort beginnt dein Knoten. Setz die Knoten, die laufen sollen, darunter.",
   "Wenn du willst: **{N:Réglages de mon nœud}** → **{N:Ajouter une entrée}** (zum Beispiel „points“). Schreib in deinem Knoten `=points`.",
   "Geh zurück zu deiner Szene (derselbe Knopf ▾). Nimm **{N:Lancer un de mes nœuds}** und wähle deinen Knoten: Er funktioniert in jeder Szene des Projekts."]]]],

  ["tip", "Alle Knoten, einer nach dem anderen: im **{N:Blueprint}**, Knopf **{N:Aide}** → **{N:Tous les nœuds expliqués}**. Ein Knoten, der nichts tut? Sieh dir [Mein Spiel funktioniert nicht](guide:depannage) an."]
 ]
}
