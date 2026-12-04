T = {
 "titre_page": "Fragen zu Objekten und zum Inspektor | Yop2D Next",
 "description": "Sichtbar im Spiel, gesperrt, Tag, Elternobjekt, vorne / hinten, Größe, Erscheinen, Kopien, Prefabs, Zonen, Zerstören: die Objekteinstellungen von Yop2D Next.",
 "h1": "Fragen zu Objekten und zum Inspektor",
 "carte": ["Fragen zu Objekten", "Tag, Eltern, Kopien, Prefabs, Zonen, Farbe…"],
 "blocs": [
  ["p", "Du hast ein Objekt hingelegt und fragst dich, wofür seine Einstellungen gut sind? Hier sind die häufigsten Fragen, jeweils mit einer kurzen Antwort. Die Einstellungen eines Objekts sind im **Inspektor**: Tippe auf das Objekt und öffne dann das Feld **{N:INSPECTEUR}** (Pfeil oben rechts). Die Namen in **Fettschrift** siehst du so auf dem Bildschirm."],
  ["tip", "Ein Wort, das du nicht verstehst? Schau in [Die Wörter von Yop2D](guide:glossaire). Du suchst einen Knopf? Schau in [Wo finde ich…?](guide:ou-trouver)."],

  ["h2", "Wofür ist „{N:Déplaçable avec le doigt (en jeu)}“ da?", "deplacable-doigt"],
  ["bloc", [["ul", [
    "Wenn es an ist, kann der **Spieler** das Objekt **während des Spiels** mit dem Finger greifen und ziehen (ein Puzzleteil, eine Karte, einen Magneten…).",
    "Das ist dasselbe wie das Verhalten **{N:Glissé avec le doigt}** in **{N:⚙ Comportement de l'objet}**. Das Objekt bleibt an Wänden stehen.",
    "Um zu reagieren, wenn der Spieler es nimmt oder loslässt: die Ereignisse **{N:Début du glissement}** und **{N:Fin du glissement}**. Siehe [Ein Objekt mit dem Finger bewegen](guide:faire-glisser)."]]]],

  ["h2", "Wofür ist „{N:Verrouillé (ne bouge pas au doigt)}“ da?", "verrouille"],
  ["bloc", [["ul", [
    "Das ist das **Schloss** rechts neben dem Objekt in der Objektliste des Felds **{N:RESSOURCES}** und oben im Inspektor.",
    "Wenn es zu ist, bewegt sich das Objekt **im Editor** nicht mehr: Du kannst es nicht aus Versehen mit dem Finger verschieben oder seine Größe ändern. Praktisch für einen Hintergrund oder eine große Kulisse.",
    "Wenn du es auswählst, bekommt es einen orangen Rahmen. Es ändert **nichts im Spiel**. Tippe noch einmal auf das Schloss, um es zu entsperren."]]]],

  ["h2", "Wofür ist „{N:Visible en jeu}“ da?", "visible-en-jeu"],
  ["bloc", [["ul", [
    "Wenn es aus ist, ist das Objekt da, aber beim Spielstart **versteckt**. Im Editor ist es nur blasser. Es ist auch das **Auge** rechts neben dem Objekt in der Objektliste.",
    "Um es während des Spiels zu zeigen: Knoten **{N:Visibilité}** (Sichtbar = ja). Um es dabei zu animieren, siehe „ein Objekt sanft erscheinen lassen“ weiter unten.",
    "Ein verstecktes Vorbild wird oft benutzt, um **Kopien** zu machen: Die Kopien sind sichtbar. Siehe [Ein Objekt verstecken und zeigen](guide:faire-cacher-montrer)."]]]],

  ["h2", "Was ist ein Tag (Objektfamilie)?", "tag"],
  ["bloc", [["ul", [
    "Ein **Wort**, das du mehreren Objekten gibst, um sie **alle auf einmal** anzusprechen: „gegner“, „münze“, „wand“. Du stellst es im Inspektor ein, Teil **{N:Pour les nœuds (tag, parent)}**, Zeile **{N:Tag (famille d'objets)}**.",
    "In den Knoten wählst du „# gegner“ statt eines Objekts: **{N:Quand un objet touche un tag}**, **{N:Détruire par tag}**, **{N:Pour chaque objet (d'un tag)}**…",
    "Ein Objekt kann mehrere Tags haben, getrennt durch Kommas: „gegner, fliegt“. **Kopien** behalten das Tag ihres Vorbilds.",
    "Während des Spiels gibt **{N:Donner un tag (famille d'objets)}** ein neues Tag. Siehe [„Worauf?“ verstehen](guide:faire-sur-quoi)."]]]],

  ["h2", "Wofür ist „{N:Objet Parent}“ da?", "objet-parent"],
  ["bloc", [["ul", [
    "Das Objekt wird das **Kind** eines anderen: Wenn sich das Elternobjekt bewegt, **folgt** ihm das Kind, im Editor und im Spiel. Beispiele: ein Name oder eine Lebensleiste über einer Figur, ein Schwert in ihrer Hand.",
    "Inspektor, Teil **{N:Pour les nœuds (tag, parent)}**, Zeile **{N:Objet Parent}**: Wähle das Elternobjekt (**{N:Aucun}**, um es zu lösen).",
    "Schneller: In der Objektliste **drückst du lange** auf das Objekt und ziehst es dann auf sein Elternobjekt.",
    "Wenn das Elternobjekt zerstört wird, verschwinden seine Kinder mit ihm. Das Kind folgt der **Position** des Elternobjekts (nicht seiner Drehung)."]]]],

  ["h2", "Wie lege ich ein Objekt vor ein anderes?", "devant-derriere"],
  ["bloc", [["ul", [
    "Inspektor, Teil **{N:Position et taille}**, Zeile **{N:Devant / derrière (Z)}**: **{N:Devant}** legt es vor alle anderen, **{N:Derrière}** hinter alle anderen.",
    "Die Zahl in der Mitte ist sein Platz: **Je größer sie ist, desto weiter vorne ist das Objekt**.",
    "Während des Spiels: Knoten **{N:Mettre devant / derrière}** (größer = vorne).",
    "Objekte der **{N:Interface (HUD)}** (Knöpfe, Punktestand) bleiben immer vor der Szene."]]]],

  ["h2", "Wie klebe ich einen Knopf an den Bildschirmrand?", "coller-bord"],
  ["bloc", [["ol", [
    "Geh zu **{N:Menu}** → **{N:Réglages du jeu}** → **{N:Adapter à l'écran du joueur}** und wähle **{N:Remplir}** (das Spiel nutzt den ganzen Bildschirm, ohne schwarze Balken).",
    "Tippe auf den Knopf und öffne dann im Inspektor **{N:Avancé (contour, écran)}** → **{N:Coller au bord de l'écran}**.",
    "Tippe auf den Pfeil des Rands oder der Ecke, die du willst (↖ ↑ ↗ ← → ↙ ↓ ↘). „·“ = er bewegt sich nicht.",
    "Auf einem Handy, das länger ist als dein Spiel, bleibt der Knopf an diesem Rand kleben. Seine Kinder folgen ihm."]]]],

  ["h2", "Wie ändere ich das Bild eines Objekts?", "changer-image"],
  ["bloc", [["ul", [
    "Im Editor: Tippe auf das Bildobjekt, dann im Inspektor, Teil **{N:Réglages de l'objet}**: **{N:Changer l'image…}**. **{N:Retoucher l'image…}** öffnet das Werkzeug zum Bearbeiten (Radiergummi, durchsichtiger Hintergrund…).",
    "Während des Spiels: Knoten **{N:Changer l'image}** (zum Beispiel eine geschlossene Tür, die offen wird).",
    "Für ein Bild, das sich bewegt (laufen, springen): Animationen. Siehe [Animation je nach Bewegung](guide:faire-animations)."]]]],

  ["h2", "Wie ändere ich die Größe, ohne das Bild zu verzerren?", "taille-proportions"],
  ["bloc", [["ul", [
    "Inspektor, Teil **{N:Position et taille}**: Tippe auf die kleine **Kette** am Ende der Zeile **{N:Taille}** (**{N:Garder les proportions}**). Die Meldung **{N:Proportions gardées}** erscheint.",
    "Ändere die Breite: Die Höhe folgt von selbst, das Bild wird nicht zusammengedrückt.",
    "Mehrere Objekte mit **{N:Choisir}** ausgewählt: Die Zeile **{N:Taille %}** vergrößert sie alle zusammen (200 = doppelt so groß).",
    "Während des Spiels: Knoten **{N:Agrandir / rétrécir}**, mit der **gleichen** Zahl für die waagerechte und die senkrechte Größe."]]]],

  ["h2", "Wie lasse ich ein Objekt sanft erscheinen?", "apparition-douce"],
  ["bloc", [["ul", [
    "Inspektor → **{N:Avancé (contour, écran)}** → **{N:Apparition / disparition animée}**: **{N:Fondu}**, **{N:Glisse depuis le haut}** (oder unten, links, rechts), **{N:Grandit}**, **{N:Grandit avec un rebond}**. Stell auch die **{N:Durée (secondes)}** ein.",
    "Die Animation läuft, wenn ein Knoten das Objekt **zeigt oder versteckt** (zum Beispiel **{N:Visibilité}**). Mit **{N:Aussi au début de la scène}** läuft sie auch am Anfang.",
    "Eine andere Möglichkeit: Der Knoten **{N:Fondu}** ändert die Durchsichtigkeit sanft (0 = unsichtbar, 1 = normal).",
    "Diese Einstellung gibt es für **2D**-Objekte."]]]],

  ["h2", "Wie gebe ich einem Objekt Lebenspunkte?", "points-de-vie"],
  ["bloc", [["ul", [
    "**In 3D**: Inspektor, Teil **{N:Vie}** → **{N:Points de vie (0 = aucun)}**. **{N:Au-dessus de lui (pendant le jeu)}** kann seine **{N:Barre de vie}**, **{N:Son nom}** oder **{N:Son nom et sa barre de vie}** zeigen. Der Knoten **{N:Enlever des points de vie}** zieht welche ab; bei null startet **{N:Quand un objet n'a plus de vie}** und das Objekt verschwindet.",
    "**In 2D**: Diese Zeile gibt es im Inspektor nicht. Benutze am Anfang **{N:Donner de la vie à l'objet}**, dann bei jedem Treffer **{N:Infliger des dégâts}** (Ausgänge „noch am Leben“ und „kein Leben mehr“) und **{N:Soigner}** für einen Heiltrank. **{N:Enlever des points de vie}** funktioniert auch mit diesem Leben. Es gibt nur ein Leben: Fällt es auf null, startet auch **{N:Quand un objet n'a plus de vie}** (auch mit **{N:Infliger des dégâts}** oder **{N:Zone de coup (combat)}**).",
    "Für das Leben des **Helden** mit einer Leiste auf dem Bildschirm: [Eine Lebensleiste machen](guide:faire-barre-vie) oder [3 Leben](guide:faire-vies)."]]]],

  ["h2", "Wie gebe ich einem Objekt ein Geräusch (Wasserfall, Feuer)?", "son-objet"],
  ["bloc", [["ul", [
    "**In 3D**: Inspektor, Teil **{N:SON AUTOUR DE LUI}** → **{N:Son en boucle}**: Wähle ein Geräusch aus dem Projekt. Stell **{N:S'entend jusqu'à (mètres)}** und **{N:Volume (%)}** ein.",
    "Während des Spiels läuft das Geräusch in Schleife dort, wo das Objekt ist: lauter, wenn du näher kommst. Für ein Geräusch, das nur einmal an derselben Stelle spielt: **{N:Jouer un son à cet endroit (3D)}**.",
    "**In 2D** gibt es diese Einstellung nicht: Benutze die Knoten **{N:Jouer un son}** und **{N:Jouer la musique}**. Siehe [Musik in Schleife](guide:faire-musique)."]]]],

  ["h2", "Wie lasse ich ein Objekt leuchten?", "briller"],
  ["bloc", [["ul", [
    "**In 2D**: Knoten **{N:Halo lumineux}** (Farbe und Größe des Leuchtens), zum Beispiel auf einem Bonus. Für ein echtes Licht, das die Umgebung erhellt (Fackel, Laterne): **{N:Source de lumière (torche, lanterne…)}**.",
    "**In 3D**, für eine Form (Würfel, Kugel…): Inspektor, Teil **{N:Matière}** → **{N:Brille (éclaire autour de lui)}**: Es leuchtet in seiner Farbe (Kristall, Zauberkugel).",
    "Der Knoten **{N:Mélange des couleurs (effet lumineux)}** auf „Additive“ gibt einer Flamme auch einen Leuchteffekt. Siehe [Nacht und Lampe](guide:faire-nuit-lampe)."]]]],

  ["h2", "Wofür ist eine „{N:Zone}“ da?", "zone"],
  ["bloc", [["ul", [
    "Ein Rechteck, das **im Spiel unsichtbar** ist und eine **Berührung erkennt**: eine Ziellinie, eine Falle, eine Ausgangstür. Knopf **{N:Ajouter}** → **{N:Formes de base}** → **{N:Zone}**.",
    "Wenn ein Objekt hineingeht: Ereignis **{N:Quand un objet en touche un autre}** (A = der Held, B = die Zone). Wenn es herausgeht: **{N:Sortie de zone}**.",
    "Gib mehreren Zonen ein Tag („falle“), um sie alle mit **{N:Quand un objet touche un tag}** zu überwachen.",
    "Sie hält niemanden auf. Für eine Wand mit freier Form, siehe die nächste Frage."]]]],

  ["h2", "Wofür ist „{N:Zone à plusieurs points}“ da?", "zone-plusieurs-points"],
  ["bloc", [["ul", [
    "Eine **Wand** oder ein **Gehege** in der Form, die du willst (ein Hügel, eine Höhle, das Ufer eines Sees). **{N:Ajouter}** → **{N:Formes de base}** → **{N:Zone à plusieurs points}**.",
    "Zieh die Kreise, um die Form zu ändern; tippe auf den kleinen Kreis zwischen zwei Punkten, um einen hinzuzufügen. Schalte **{N:Déplacer}** in der oberen Leiste aus, um die Kreise zu sehen.",
    "Der Modus-Knopf wechselt zwischen **{N:Mode : interdit d'entrer (mur)}** und **{N:Mode : interdit de sortir (enclos)}**. Der Held und die Gegner halten sich an die Grenze. Man kann auch darauf landen und laufen, wie auf einem Boden (ein Hügel); **{N:Patrouille (va-et-vient)}** kehrt an ihrem Rand um, statt herunterzufallen.",
    "Sie ist im Spiel unsichtbar. Um daraus einen Boden zu machen, den man sieht: **{N:Terrain : invisible en jeu  (touche pour le remplir)}**."]]]],

  ["h2", "Was ist ein Prefab?", "prefab"],
  ["bloc", [["ul", [
    "Eine **Szene, die als ein einziges Objekt** in eine andere Szene gelegt wird: ein Gegner, ein Knopf, ein Haus… **einmal** gemacht, **überall** hingelegt.",
    "**{N:Ajouter}** → **{N:Prefabs}** → **{N:Prefab (une scène posée ici)}**: Wähle die Szene, die du hinlegen willst, oder **{N:Nouvelle scène vide pour ce prefab}**.",
    "**{N:Modifier sa scène}** (Inspektor) öffnet seine Szene: **{N:Ce que tu changes dans sa scène change tous ses exemplaires.}** Seine Knoten funktionieren in jeder Kopie.",
    "Während des Spiels: **{N:Placer une copie d'une scène}** legt eine neue hin, **{N:Détruire les copies d'une scène}** entfernt sie."]]]],

  ["h2", "Wie gebe ich jeder Kopie eines Prefabs andere Werte?", "prefab-valeurs"],
  ["bloc", [["ul", [
    "Im Inspektor eines Prefabs kannst du im Teil **{N:VALEURS DE CET EXEMPLAIRE}** den Startwert der Variablen **seiner eigenen Szene** ändern.",
    "Aber Yop2D Next kann diese Szenenvariablen noch nicht **erstellen**: Dieser Teil erscheint nur bei einem Projekt, das aus dem alten Yop2D übernommen wurde und welche hatte.",
    "Bis dahin: Für eine wirklich andere Kopie (schneller, andere Farbe) kopierst du ihre Szene mit **{N:Dupliquer la scène}**, änderst die Kopie und legst dieses neue Prefab hin."]]]],

  ["h2", "Wie erstelle ich während des Spiels Kopien eines Objekts?", "creer-copies"],
  ["bloc", [["ul", [
    "Leg ein **Vorbild**-Objekt hin (oft versteckt: **{N:Visible en jeu}** aus) und wähle dann einen dieser 4 Knoten:",
    "**{N:Créer un objet}**: kopiert das Objekt aus der Zeile **{N:Objet}** und legt es an die Position X, Y. Praktisch, um **{N:L'objet impliqué (l'objet touché)}** zu kopieren.",
    "**{N:Créer une copie de l'objet}**: dasselbe, aber das Vorbild wird in **{N:Objet B}** gewählt. Beispiel: ein Stein, der an einer zufälligen Stelle herunterfällt, X = `random(0, 800)`.",
    "**{N:Faire apparaître une copie sur un objet}**: kein X, Y. Die Kopie von **{N:Objet B}** (dem Vorbild) erscheint in der **Mitte** von Objekt A (eine Kanone, eine Tür) und ist gedreht wie es.",
    "**{N:Placer une copie d'une scène}**: kopiert eine ganze **Szene** (ein Prefab) mit ihren Objekten und Knoten an X, Y. Entferne sie mit **{N:Détruire les copies d'une scène}**."]],
   ["ul", [
    "Bei den ersten 3 wird die Kopie zu **{N:L'objet impliqué (l'objet touché)}**: Der nächste Knoten kann sie einstellen (Geschwindigkeit, Animation…). Sie ist sichtbar und vor den anderen.",
    "Die Kopie hat **einen anderen Namen** als das Vorbild, behält aber sein **Tag**: Damit sie reagiert (Berührung, Antippen), sprich das Tag an („# gegner“), nicht den Namen.",
    "Um ein Geschoss abzufeuern, gibt es auch **{N:Tirer un objet}**: Siehe [Schießen](guide:faire-tirer). Für Gegner, die immer wieder kommen: [Gegner erscheinen lassen](guide:faire-apparitions)."]]]],

  ["h2", "Wie zerstöre ich ein Objekt (oder alle Gegner)?", "detruire"],
  ["bloc", [["ul", [
    "Ein Objekt: **{N:Détruire un objet}**. Nach einer Berührung wählst du **{N:L'objet impliqué (l'objet touché)}**, um die berührte Münze oder den berührten Gegner zu zerstören.",
    "Alle Objekte einer Familie: **{N:Détruire par tag}** (zum Beispiel das Tag „gegner“ für eine Bombe).",
    "Später: **{N:Détruire l'objet après un délai (secondes)}** (eine Explosion, die nach 0.5 Sekunden verschwindet).",
    "Seine Kinder (**{N:Objet Parent}**) verschwinden mit ihm. Die Kopien eines Prefabs: **{N:Détruire les copies d'une scène}**."]]]],

  ["h2", "Wie runde ich die Ecken ab?", "arrondir-angles"],
  ["bloc", [["ul", [
    "Ein **Oberflächenelement** (Knopf, Feld, Liste…): Inspektor → **{N:Réglages et style…}** → **{N:Forme}**: **{N:Coins arrondis}**, dann **{N:Arrondi des coins}**. Es gibt auch **{N:Pilule}** und **{N:Rond}**.",
    "Eine **{N:Zone à plusieurs points}** (Hügel, Rampe): Inspektor → **{N:Arrondir les angles…}**: **{N:Un peu (petite courbe)}**, **{N:Moyen}** oder **{N:Beaucoup (grande courbe, rampe)}**.",
    "Ein einfaches **Bild** kann man in Yop2D Next nicht abrunden: Bereite es abgerundet vor (mit durchsichtigen Ecken), bevor du es importierst."]]]],

  ["h2", "Wie ändere ich die Farbe eines Objekts im Spiel?", "changer-couleur"],
  ["bloc", [["ul", [
    "Eine **Form** (Quadrat, Kreis), ein **Text** oder ein Knopf: Knoten **{N:Modifier la couleur}**. Schreib einen Namen (red, green, blue, yellow, black, white…) oder einen Code wie `#FF8800`.",
    "Ein **Bild**: **{N:Modifier la couleur}** tönt es in der gewählten Farbe (weiß = seine echten Farben). Benutze **{N:Filtre de couleur}** (schwarz-weiß, Sepia, umgekehrt; „None“, um zurückzugehen) oder **{N:Couleur d'équipe (remplace le rose du dessin)}**, um einen Teil der Zeichnung einzufärben.",
    "Um es durchsichtig zu machen: **{N:Fondu}** oder **{N:Transparence}**."]]]],

  ["h2", "Wie lasse ich ein Objekt blinken (wenn es getroffen wird)?", "clignoter"],
  ["bloc", [["ul", [
    "Knoten **{N:Clignoter}**: Wähle das Objekt, die Geschwindigkeit und die Dauer **in Millisekunden** (1000 = 1 Sekunde; 0 = ohne Ende). Ein weiteres **{N:Clignoter}**, das auf Stopp steht, hält es an.",
    "Blinken macht es **nicht** von selbst unverwundbar. Dafür: eine Variable „unverwundbar“, die bei einem Treffer auf 1 gesetzt wird, **{N:Attendre}** 1 Sekunde, dann wieder auf 0.",
    "Bevor ein Leben abgezogen wird, prüft **{N:Si une variable…}**, dass „unverwundbar“ 0 ist. Siehe [3 Leben](guide:faire-vies)."]]]],

  ["h2", "Wie spiegle ich ein Bild (nach links schauen)?", "retourner-image"],
  ["bloc", [["ul", [
    "Eine **Figur**, die sich mit **{N:⚙ Comportement de l'objet}** bewegt (**{N:Personnage de plateforme}**, **{N:Patrouille (va-et-vient)}**, **{N:Personnage vu de dessus}**), dreht sich **von selbst** um. Sag nur, wohin deine Zeichnung schaut: **{N:Son image regarde}** **{N:à gauche}** oder **{N:à droite}**.",
    "Sonst: Knoten **{N:Effet miroir (retourner)}** (Waagerecht = links / rechts, Senkrecht = oben / unten). Einstellung **{N:Sens}**: „Umkehren (wechselt jedes Mal)“ spiegelt das Bild bei jedem Durchlauf (zweimal = zurück zum Anfang); „Gespiegelt“ dreht es immer andersherum; „Normal herum“ stellt es wieder wie am Anfang.",
    "Um eine genaue Seite zu wählen, **{N:Modifier une propriété}**: die waagerechte Größe auf -1 (gespiegelt) oder auf 1 (normal)."]]]],

  ["h2", "Wie lasse ich ein Objekt ohne Pause drehen?", "tourner-continu"],
  ["bloc", [["ul", [
    "Knoten **{N:Faire tourner l'objet en continu}**, zum Beispiel in **{N:Au démarrage}**: Geschwindigkeit in Grad pro Sekunde (360 = eine Umdrehung pro Sekunde, negativ = andersherum, 0 = Stopp). Eine Säge, ein Rad, ein Propeller.",
    "**In 3D**, für eine Münze oder einen Bonus: Inspektor → **{N:Tourne sur lui-même (degrés par seconde)}** (Kulisse oder durchlässiges Objekt). Um um einen genauen Winkel zu drehen: **{N:Tourner (3D)}**.",
    "Das Drehen hört auf, wenn das Spiel pausiert ist."]]]],

  ["h2", "Wie hänge ich im Spiel ein Objekt an ein anderes?", "accrocher"],
  ["bloc", [["ul", [
    "Damit ein Objekt einem anderen **folgt**: **{N:Lier deux objets}** (A = das, das folgt, B = das, dem es folgt). Das ist das **{N:Objet Parent}** aus dem Inspektor, aber während des Spiels. A folgt B, wenn B sich bewegt **und wenn es sich dreht**. Zum Loslassen: derselbe Knoten, Einstellung **Aktion** = „Lösen: A folgt niemandem mehr“.",
    "Mit **Physik** (Pendel, Brücke, Seil, Auto): **{N:Relier deux objets}** in 2D (beide Objekte haben das Physik-Verhalten), **{N:Attacher deux objets (3D)}** in 3D; **{N:Couper une liaison}** oder **{N:Détacher (3D)}** zum Lösen.",
    "**In 3D**, ein Schwert oder eine Fackel in der Hand einer animierten Figur: **{N:Accrocher à une main (3D)}**."]]]],

  ["tip", "Nicht gefunden? Schau in die [„Wie geht das?“-Karten](comment-faire.html) und in [Mein Spiel funktioniert nicht](guide:depannage)."]]}
