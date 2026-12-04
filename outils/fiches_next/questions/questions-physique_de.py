T = {
 "titre_page": "Fragen zur Physik (Objekte, die fallen, rollen, zerbrechen) | Yop2D Next",
 "description": "Seil, Kette, Schwingtür, Auto, Puppe, Bogenwurf, Explosion, fallende Zeichnungen, Schwerkraft, Material, Gewicht, Abprall: Antworten für Yop2D Next.",
 "h1": "Fragen zur Physik",
 "carte": ["Physik", "Seil, Tür, Auto, Werfen, Explosion, Schwerkraft, Material…"],
 "blocs": [
  ["p", "Kurze Antworten auf Fragen zur **realistischen Physik** in Yop2D Next: Objekte, die fallen, rollen, abprallen und aneinander hängen. Die Namen in **Fettschrift** siehst du so auf dem Bildschirm."],
  ["tip", "Fast alles hier braucht das Verhalten **{N:Physique réaliste}** (Knopf **{N:⚙ Comportement de l'objet}** im Inspektor). Um das richtige Verhalten zu wählen: [Welches Verhalten soll ich wählen?](guide:faire-choisir-comportement)."],
  ["h2", "Wie mache ich ein Seil oder eine Kette?", "corde-chaine"],
  ["bloc", [["ol", [
   "Das hängende Objekt (eine Laterne, eine Kiste): **{N:Physique réaliste}**, Typ **{N:Normal (tombe, est poussé)}**. Der Haken: ein kleines Objekt oben; es kann ohne Physik bleiben, es bewegt sich nicht.",
   "**{N:Au démarrage}** → **{N:Relier deux objets}**: Objekt A = die Laterne, **{N:Objet B}** = der Haken, **{N:Sorte de liaison}** „Seil“, und „Seil zeigen“ auf Ja, damit man es sieht.",
   "„Der Finger kann es durchschneiden“ auf Ja: Der Spieler schneidet das Seil durch, indem er mit dem Finger darüber wischt, und das Ereignis **{N:Quand une corde est coupée}** startet. Um es mit einem Knoten durchzuschneiden: **{N:Couper une liaison}**.",
   "Eine Kette, die sich biegt: mehrere Glieder mit **{N:Physique réaliste}**, jedes mit dem vorherigen durch eine Verbindung „Scharnier“ verbunden.",
   "In 3D: **{N:Attacher deux objets (3D)}**, mit **{N:Rotule (pendule, chaîne)}**."]]]],
  ["h2", "Wie mache ich eine Schwingtür oder eine Zugbrücke?", "porte-pont-levis"],
  ["bloc", [["ol", [
   "Die Tür (oder das Brett der Brücke): **{N:Physique réaliste}**, Typ **{N:Normal (tombe, est poussé)}**.",
   "**{N:Au démarrage}** → **{N:Relier deux objets}**: Objekt A = die Tür, **{N:Objet B}** leer lassen (sie hängt an der Kulisse), **{N:Sorte de liaison}** „Scharnier“, Punkt des Objekts A **Links** (die Seite des Scharniers; **Unten** für eine Zugbrücke). Gib der Verbindung einen Namen, zum Beispiel **bruecke**.",
   "Untere Grenze und Obere Grenze, in Grad: wie weit sie sich drehen kann (zum Beispiel 0 und 90, eine Vierteldrehung).",
   "Um die Brücke hochzuziehen: **{N:Régler une liaison}** (Verbindung **bruecke**, Motor: Tempo **45**; **0**, um ihn zu stoppen). Eine Tür von oben gesehen darf nicht fallen: **{N:Gravité de cet objet}** = **{N:Aucune (flotte)}**.",
   "In 3D: **{N:Attacher deux objets (3D)}**, mit **{N:Charnière verticale (porte)}** oder **{N:Charnière couchée (pont-levis, balançoire)}**. Das Objekt braucht das Verhalten **{N:Objet physique (tombe, roule, rebondit)}**."]]]],
  ["h2", "Wie mache ich ein Auto oder eine Gliederpuppe?", "voiture-pantin"],
  ["bloc", [["ol", [
   "Tippe auf **{N:Ajouter}** → **{N:Outils}** → **{N:Créer un corps}** und gib ihm einen Namen (zum Beispiel **auto**).",
   "Füge die Teile mit dem Knopf **＋** hinzu (ein Bild oder eine Form) und leg sie hin wie auf einer Zeichnung: die Karosserie und zwei Räder, oder Kopf, Brust, Arme und Beine einer Gliederpuppe.",
   "Wähle **{N:Relier}**, tippe auf zwei Teile und stell dann rechts die **{N:Sorte de liaison}** ein. Auto: **{N:Roue}**, mit **{N:Moteur}** und seiner **{N:Vitesse du moteur}**. Gliederpuppe: ein **{N:Charnière}** an jedem Ellbogen und jedem Knie.",
   "Tippe auf **{N:Essayer}**, um zu sehen, wie es fällt und rollt, dann auf **{N:Poser dans la scène}**. Während des Spiels setzt der Knoten **{N:Poser un corps (pantin, voiture…)}** noch eins hin.",
   "Um den Motor im Spiel zu starten oder zu stoppen: **{N:Régler une liaison}**, mit dem Namen aus der Zeile **{N:Nom pour les nœuds :}**. Der Spieler baut das Fahrzeug selbst? Knoten **{N:Assembler les pièces}**."]]]],
  ["h2", "Wie werfe ich ein Objekt im Bogen (wie bei Angry Birds)?", "lancer-en-cloche"],
  ["bloc", [["ol", [
   "Der Vogel und die Kisten: **{N:Physique réaliste}**, Typ **{N:Normal (tombe, est poussé)}**. Der Boden: **{N:Sol / mur}**.",
   "Ein Knopf **Werfen** (**{N:Bouton avec texte}**): **{N:Au clic sur un objet}** (**Werfen**) → **{N:Lancer (angle et vitesse)}** (Objekt **vogel**, Winkel **-45**, Startgeschwindigkeit **1500**).",
   "Die Schwerkraft macht den Rest: Der Vogel fliegt in einer Kurve und wirft die Kisten um. Winkel 0 = nach rechts, -90 = nach oben. Mehr Geschwindigkeit = weiter.",
   "Damit der Spieler Objekte mit dem Finger bewegen kann: **{N:Doigt appuyé}** → **{N:Saisir avec le doigt (physique)}**.",
   "In 3D: **{N:Lancer en cloche (3D)}** lässt das Objekt genau auf einem Ziel landen."]]]],
  ["h2", "Wie mache ich eine Explosion, die die Kisten wegschleudert?", "explosion-caisses"],
  ["bloc", [["ul", [
   "Die Kisten haben das Verhalten **{N:Physique réaliste}**: Nur diese Objekte fliegen weg.",
   "**{N:Au clic sur un objet}** (**bombe**) → **{N:Explosion (souffle physique)}** (Objekt **bombe**, Radius **400**, Kraft **1500**) → **{N:Effet de particules}** (Vorlage Explosion) → **{N:Détruire un objet}** (**bombe**).",
   "Je näher eine Kiste an der Mitte ist, desto stärker wird sie weggeschleudert, und sie fängt an, sich zu drehen. Der Knoten zerstört nichts: **{N:Détruire un objet}** lässt die Bombe verschwinden.",
   "In 3D: **{N:Souffle d'explosion (3D)}**. Die Explosion, die man sieht (Partikel, Wackeln): [Wie mache ich eine Explosion?](guide:faire-explosion)."]]]],
  ["h2", "Wie zeichne ich mit dem Finger eine Linie, die ein Objekt wird?", "dessin-objet"],
  ["bloc", [["ul", [
   "**{N:Au démarrage}** → **{N:Dessiner au doigt}** (Tinte **2500**). Wenn der Finger loslässt, wird die Linie ein echtes Physik-Objekt, das fällt und rollt.",
   "Einstellung „Die Zeichnung…“ auf „Bleibt an Ort und Stelle (fest)“: Die Linie wird eine Brücke oder eine Wand, die sich nicht bewegt.",
   "Wenn eine Linie fertig ist: Ereignis **{N:Quand un dessin est terminé}**, Objekt „# dessin“ (der Tag der Zeichnungen). Die Zeichnung ist das beteiligte Objekt. Wenn „# dessin“ noch nicht in der Liste ist, tippe auf **＋ {N:Écrire un tag…}** (die letzte Zeile) und schreib **dessin**.",
   "Die übrige Tinte (in %) steht in der Variable **encre**: **{N:À chaque image}** → **{N:Modifier un texte}** `=encre`. Um den Stift wegzulegen: **{N:Dessiner au doigt}** mit „Zeichnen beenden“."]]]],
  ["h2", "Wie stelle ich die Schwerkraft des ganzen Levels ein (auf dem Mond)?", "gravite-niveau"],
  ["bloc", [["ul", [
   "**{N:Au démarrage}** → **{N:Régler le monde physique}**: Schwerkraft nach unten **20** % für den Mond (100 = normal, 0 = Weltraum, negativ = alles fällt nach oben). Schwerkraft nach rechts macht einen Wind, der die ganze Zeit weht.",
   "Er gilt für Objekte mit **{N:Physique réaliste}** und auch für Helden und fallende Objekte aus **{N:⚙ Comportement de l'objet}** (**{N:Tombe et rebondit}**, **{N:Personnage de plateforme}**…), die zusätzlich ihre eigene Einstellung **{N:Gravité}** (**{N:Légère}**…) behalten. Der Wind (Schwerkraft nach rechts) und die Genauigkeit zählen nur für **{N:Physique réaliste}**.",
   "Nur ein einziges Objekt soll schweben (ein Luftballon): **{N:Gravité de cet objet}** = **{N:Aucune (flotte)}**, in den Einstellungen von **{N:Physique réaliste}**.",
   "In 3D: **{N:Gravité (3D)}** (30 % = auf dem Mond). Damit der Plattform-Held höher springt: [Wie ändere ich die Sprunghöhe?](guide:faire-hauteur-saut)."]]]],
  ["h2", "Wofür sind Material, Gewicht, Abprall und Haftung da?", "matiere-poids-rebond"],
  ["bloc", [["ul", [
   "Das sind die Einstellungen von **{N:Physique réaliste}**, in **{N:⚙ Comportement de l'objet}** → **{N:② SES RÉGLAGES}**.",
   "**{N:Matière}** stellt alles auf einmal ein: **{N:Bois}**, **{N:Pierre}**, **{N:Métal}** (sehr schwer), **{N:Caoutchouc}** (springt viel), **{N:Ballon}** (leicht und federnd), **{N:Glace}** (rutscht), **{N:Plume}** (ganz leicht, von der Luft gebremst).",
   "**{N:Poids}**: Ein schweres Objekt schiebt leichte weg und lässt sich kaum schieben. **{N:Rebond}**: von gar nicht bis ganz viel (ein Ball).",
   "**{N:Accroche au sol}**: **{N:Glisse}** = wie auf Eis (ein Eishockey-Puck); **{N:Accroche}** = es bleibt schnell stehen (ein Reifen). **{N:Freinage de l'air}** bremst das Objekt in der Luft.",
   "Um sie während des Spiels zu ändern: Knoten **{N:Régler un objet physique}** (in 3D: **{N:Régler un objet physique (3D)}**)."]]]],
  ["h2", "Wofür ist „Sehr schnelles Objekt (geht nie durch eine dünne Wand)“ da?", "objet-tres-rapide"],
  ["bloc", [["ul", [
   "Ein sehr schnelles Objekt (eine Kugel, ein Pfeil) kann zwischen zwei Frames des Spiels über eine dünne Wand springen: Es fliegt hindurch.",
   "Hak **{N:Objet très rapide (ne traverse jamais un mur fin)}** in den Einstellungen von **{N:Physique réaliste}** an: Yop2D prüft den ganzen Weg, und die Wand hält es auf.",
   "Hak es nur bei schnellen Objekten an: Es macht dem Handy ein bisschen mehr Arbeit. Das Kästchen gibt es nur beim Typ **{N:Normal (tombe, est poussé)}**.",
   "Für alle Objekte auf einmal: **{N:Régler le monde physique}**, Genauigkeit „Hoch“."]]]],
  ["tip", "Nichts bewegt sich? Prüf den Typ: **{N:Fixe (sol, mur, support)}** bewegt sich nie, **{N:Normal (tombe, est poussé)}** fällt und lässt sich schieben. Siehe auch [Mein Spiel funktioniert nicht](guide:depannage)."]
 ]
}
