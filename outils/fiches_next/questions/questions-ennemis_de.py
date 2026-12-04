T = {
 "titre_page": "Fragen zu Gegnern und Kämpfen | Yop2D Next",
 "description": "Ein Leben verlieren, auf einen Gegner springen, Gegner, die schießen, fliehen oder einem Weg folgen, Lenkraketen, ein Boss, Kampfspiel, Tower Defense: Antworten.",
 "h1": "Fragen zu Gegnern und Kämpfen",
 "carte": ["Gegner und Kämpfe", "Leben verlieren, schießende Gegner, ein Boss, Kampf, Tower Defense…"],
 "blocs": [
  ["p", "Kurze Antworten auf Fragen zu **Gegnern**, zum **Schießen** und zum **Kämpfen** in Yop2D Next. Die Namen in **Fettschrift** siehst du so auf dem Bildschirm."],
  ["tip", "Ein Wort, das du nicht verstehst? Schau in [Die Wörter von Yop2D](guide:glossaire)."],
  ["h2", "Wie verliere ich ein Leben, wenn ein Gegner den Helden berührt?", "perdre-vie-ennemi"],
  ["bloc", [["ul", [
   "Leg eine Spielvariable **leben** an (Knopf **{N:Nouvelle variable}**, Startwert 3) und gib deinen Gegnern den Tag **gegner** (Zeile **{N:Tag (famille d'objets)}** im Inspektor).",
   "Knoten: **{N:Quand un objet touche un tag}** (Objekt **held**, Tag **gegner**) → **{N:Ajouter à une variable}** (**leben**, **-1**) → **{N:Clignoter}** (Objekt **held**, Dauer **1500**).",
   "Dieses Ereignis startet nur einmal pro Berührung: Der Held verliert ein Leben, nicht alle, auch wenn er am Gegner kleben bleibt.",
   "In 3D greift ein Gegner, der den Helden verfolgt, von selbst an, wenn er nah ist: Nimm das Ereignis **{N:Quand un ennemi attaque}**.",
   "Das ganze Rezept, mit dem Text für die Leben und dem Spielende: [Wie bekomme ich 3 Leben?](guide:faire-vies)."]]]],
  ["h2", "Wie besiege ich einen Gegner, indem ich auf ihn springe?", "sauter-sur-ennemi"],
  ["bloc", [["ol", [
   "Der Held hat das Verhalten **{N:Personnage de plateforme}**. Der Gegner hat den Tag **gegner** (zum Beispiel ein Gegner mit **{N:Patrouille (va-et-vient)}**).",
   "**{N:Quand un objet touche un tag}**: Objekt **held**, Tag **gegner**, **{N:Côté touché}** = „Die Unterseite (steht darauf)“. Das Ereignis startet nur, wenn die Unterseite des Helden den Gegner berührt.",
   "Dann: **{N:Détruire un objet}** (Objekt = **{N:L'objet impliqué (l'objet touché)}**, der plattgemachte Gegner) → **{N:Impulsion (saut)}** (Objekt **held**, Kraft **-12**): Der Held federt hoch.",
   "Um ein Leben zu verlieren, wenn der Gegner dich von der Seite berührt: noch zwei **{N:Quand un objet touche un tag}**, eins für die linke Seite, eins für die rechte. Nicht „Überall“: Sonst würde auch ein Sprung auf seinen Kopf ein Leben kosten."]]]],
  ["h2", "Wie lasse ich einen Gegner von selbst schießen?", "ennemi-qui-tire"],
  ["bloc", [["ol", [
   "Das Modell für den Schuss: ein kleines Objekt namens **gegner_schuss**, mit dem Tag **gegner_schuss**. Leg es außerhalb des Bildschirms hin und nimm den Haken bei **{N:Visible en jeu}** weg: Yop2D macht für jeden Schuss eine Kopie davon.",
   "**{N:Au démarrage}** → **{N:Répéter}** (alle **2** Sekunden, Anzahl **0** = endlos).",
   "Ausgang „Jedes Mal“ → **{N:Tirer un objet}**: Objekt A **gegner**, **{N:Objet B}** **held**, Modellname **gegner_schuss**, **{N:Direction}** „Zu einem Objekt (in Objekt B gewählt)“. Der Schuss fliegt zum Helden.",
   "Wenn der Schuss den Helden berührt: **{N:Quand un objet touche un tag}** (**held**, **gegner_schuss**) → **{N:Détruire un objet}** (das beteiligte Objekt: der Schuss) → **{N:Ajouter à une variable}** (**leben**, **-1**).",
   "Mehrere Gegner? Wähle in **{N:Tirer un objet}** bei Objekt A „# gegner“: Jedes Objekt mit diesem Tag schießt. Mehr dazu: [Wie schieße ich ein Geschoss ab?](guide:faire-tirer)."]]]],
  ["h2", "Wie mache ich einen Gegner, der wegläuft?", "ennemi-qui-fuit"],
  ["bloc", [["ul", [
   "**{N:Au démarrage}** → **{N:Fuir un objet}**: Objekt A = der, der wegläuft (ein Huhn), **{N:Objet B}** = der Held, Geschwindigkeit **3**.",
   "Es entfernt sich von selbst vom Helden, ohne Ende, und bleibt an Wänden stehen.",
   "Damit es nicht aus dem Bildschirm läuft: **{N:Garder dans l'écran}**. Um es anzuhalten (es wurde gefangen): **{N:Arrêter l'objet}**.",
   "Das Gegenteil, ein Gegner, der dir nachläuft: **{N:Poursuivre un objet}** (siehe [Ein Gegner, der den Helden verfolgt](guide:faire-poursuite))."]]]],
  ["h2", "Wie mache ich einen Gegner, der seinen Weg durch ein Labyrinth findet?", "ennemi-labyrinthe"],
  ["bloc", [["ul", [
   "**{N:Au démarrage}** → **{N:Aller vers un objet (chemin)}**: Objekt A = das Gespenst, **{N:Objet B}** = der Held. Einmal reicht: Der Weg wird neu berechnet, wenn sich der Held bewegt.",
   "Es findet von selbst den kürzesten Weg, Feld für Feld, und geht um Wände herum: Objekte mit **{N:Sol / mur}** und die **{N:Tuiles solides}** einer Kachel-Kulisse.",
   "Der Ausgang „Angekommen“ startet, wenn es den Helden berührt. Diagonalen = ja: Es läuft auch schräg. Um es anzuhalten: **{N:Arrêter le chemin}**.",
   "Um zu einer genauen Stelle zu gehen (nicht zu einem Objekt): **{N:Aller à un point (chemin)}**."]]]],
  ["h2", "Wie lasse ich einen Gegner einem Weg folgen?", "ennemi-suit-chemin"],
  ["bloc", [["ol", [
   "Tippe auf **{N:Ajouter}** → **{N:Outils}** → **{N:Créer un parcours}**. Gib einen **{N:Nom du parcours}** ein (zum Beispiel **strasse**).",
   "Tippe mit **{N:Poser des points}** Punkt für Punkt in die Szene, vom Anfang bis zum Ende. ▶ **{N:Voir passer}** zeigt die Strecke. Ein Punkt mit mehreren Ausgängen ist eine Kreuzung.",
   "Im Blueprint: **{N:Au démarrage}** → **{N:Suivre le parcours}** (Objekt = der Gegner, Weg **strasse**, Geschwindigkeit **150**). Er wird an den Anfang gesetzt und geht dann von Punkt zu Punkt.",
   "Der Ausgang „Am Ende angekommen“ startet am Ende des Wegs. Um ihn früher anzuhalten: **{N:Arrêter le parcours}**. In 3D: **{N:Suivre un parcours (3D)}**.",
   "Ein einfaches Hin und Her reicht? Siehe [Ein Gegner, der hin und her läuft](guide:faire-patrouille)."]]]],
  ["h2", "Wie mache ich eine Rakete, die ihrem Ziel folgt?", "missile-guide"],
  ["bloc", [["ul", [
   "Das Modell: ein verstecktes Objekt namens **rakete**, außerhalb des Bildschirms, dessen Bild nach **rechts** schaut. Gib ihm den Tag **rakete**.",
   "**{N:Lancer un missile guidé (courbe)}**: Objekt A = der, der schießt, **{N:Objet B}** = das Ziel, Modellname **rakete**. Die Rakete startet gerade und dreht sich dann nach und nach zum Ziel: eine echte Kurve.",
   "Kleine Drehung (2) = weite Kurve; große Drehung (8) = sie dreht scharf. Am Ende ihrer Lebensdauer explodiert sie von selbst, wenn sie nichts getroffen hat.",
   "Die Rakete tut nichts, wenn sie etwas berührt: Füge **{N:Quand un objet touche un tag}** hinzu (das Ziel, Tag **rakete**) → **{N:Détruire un objet}** (das beteiligte Objekt) → ein Leben verlieren."]]]],
  ["h2", "Wie mache ich einen Boss mit Lebensbalken?", "boss-barre-vie"],
  ["bloc", [["ol", [
   "Der Boss heißt **boss**. Der Balken: **{N:Ajouter}** → **{N:Interface (HUD)}** → **{N:Barre de progression}**, mit dem Namen **boss_balken**, mit **{N:Valeur maxi}** 20 und **{N:Valeur de départ}** 20.",
   "**{N:Au démarrage}** → **{N:Donner de la vie à l'objet}** (Objekt **boss**, Lebenspunkte **20**).",
   "**{N:Quand un objet touche un tag}** (Objekt **boss**, Tag **kugel**) → **{N:Détruire un objet}** (das beteiligte Objekt: die Kugel) → **{N:Infliger des dégâts}** (Objekt **boss**, Schaden **1**).",
   "Ausgang „Noch am Leben“ → **{N:Définir la progression}** (Objekt **boss_balken**, Neuer Fortschritt `=boss.vie`). Ausgang „Keine Leben mehr“: Der Boss verschwindet → **{N:Changer de scène}** zu deinem Siegesbildschirm.",
   "In 3D geht es kürzer: Im Inspektor des Bosses, Teil **{N:Vie}**, stell **{N:Points de vie (0 = aucun)}** ein und **{N:Au-dessus de lui (pendant le jeu)}** = **{N:Barre de vie}**. Dann **{N:Enlever des points de vie}** und das Ereignis **{N:Quand un objet n'a plus de vie}**."]]]],
  ["h2", "Wie schieße ich zu der Stelle, die ich auf dem Bildschirm berühre?", "tirer-vers-doigt"],
  ["bloc", [["ul", [
   "**{N:Fin de clic}** → **{N:Tirer un objet}**: Objekt A **held**, Modellname **kugel**, **{N:Direction}** „Zum Finger (wo der Bildschirm berührt wird)“.",
   "Die Kugel fliegt vom Helden zur zuletzt berührten Stelle. Ein Finger auf einem Joystick zählt nicht: Du kannst gleichzeitig laufen und zielen.",
   "Das geht auch in 3D: Der Schuss fliegt flach zur berührten Stelle auf dem Boden.",
   "Das Modell der Kugel, die Geschwindigkeit, die anderen Richtungen: [Wie schieße ich ein Geschoss ab?](guide:faire-tirer)."]]]],
  ["h2", "Wie mache ich ein Kampfspiel (Schläge, Trefferzonen)?", "jeu-de-combat"],
  ["bloc", [["ol", [
   "Der Gegner hat den Tag **gegner**. **{N:Au démarrage}** → **{N:Donner de la vie à l'objet}** (Objekt **gegner**, Lebenspunkte **100**).",
   "Ein Knopf **Schlag** (**{N:Bouton avec texte}**): **{N:Au clic sur un objet}** (**Schlag**) → **{N:Jouer l'animation}** (der Held, seine Angriffsanimation) → **{N:Zone de coup (combat)}** (Objekt **held**).",
   "Einstellungen der Zone: Wer getroffen wird **gegner**, Schaden **0** (der nächste Knoten zieht das Leben ab). Stell „Zone im Spiel zeigen“ auf Ja, um ihre Größe zu sehen und sie anzupassen. Die Zone erscheint vor dem Helden, nur für die Zeit des Schlags.",
   "Ausgang „Getroffen“ → **{N:Infliger des dégâts}** (Objekt = das beteiligte Objekt, der getroffene Gegner; Schaden **10**). „Noch am Leben“ → **{N:Arrêt sur image (impact)}** und **{N:Jouer un son}**. „Keine Leben mehr“ → der K.o.: zum Beispiel **{N:Changer de scène}**.",
   "Der Gegner schlägt zurück? Dasselbe bei ihm, gestartet von einem **{N:Répéter}**, mit Wer getroffen wird = der Tag des Helden (und der Held bekommt auch Leben)."]]]],
  ["h2", "Wie mache ich ein Tower-Defense-Spiel?", "tower-defense"],
  ["bloc", [["ol", [
   "Der Weg der Gegner: **{N:Ajouter}** → **{N:Outils}** → **{N:Créer un parcours}**, mit dem Namen **strasse** (siehe „einem Weg folgen“ weiter oben).",
   "Zwei Modelle außerhalb des Bildschirms, ohne Haken bei **{N:Visible en jeu}**: **gegner** (Tag **gegner**) und **kugel** (Tag **kugel**).",
   "Die Wellen: **{N:Au démarrage}** → **{N:Répéter}** (alle 2 s) → **{N:Faire apparaître une copie sur un objet}** (Objekt A und **{N:Objet B}** = **gegner**) → **{N:Suivre le parcours}** (das beteiligte Objekt = die Kopie, **strasse**). Ausgang „Am Ende angekommen“ → **{N:Ajouter à une variable}** (**leben**, **-1**) → **{N:Détruire un objet}** (das beteiligte Objekt).",
   "Ein Turm: **{N:Au démarrage}** → **{N:Répéter}** (alle 1 s) → **{N:Choisir une cible}** (Objekt **turm**, Tag **gegner**, der nächste, Reichweite in Pixeln **300**) → „Ziel gefunden“ → **{N:Tirer un objet}** (Objekt A **turm**, **{N:Objet B}** = das beteiligte Objekt, Modell **kugel**, Richtung „Zu einem Objekt“). Der Turm zielt nie auf ein verstecktes Objekt: Das Modell **gegner** außerhalb des Bildschirms wird nicht anvisiert.",
   "Die Kugel trifft: **{N:Quand un objet touche un tag}** (Objekt „# gegner“, Tag **kugel**) → **{N:Détruire un objet}** (das beteiligte Objekt: die Kugel) → **{N:Détruire un objet}** (**{N:L'objet de l'événement}**: der Gegner)."]]]],
  ["tip", "Für Gegner, die von selbst erscheinen, siehe [Gegner, die erscheinen](guide:faire-apparitions); für den Lebensbalken des Helden [Ein Lebensbalken](guide:faire-barre-vie)."]
 ]
}
