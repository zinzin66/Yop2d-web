"""Guide « Bouger, tourner, pencher (3D) » (YopNext), langue : de. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Ein 3D-Objekt in YopNext bewegen, drehen und neigen"
MENU = "Bewegen, drehen, neigen (3D)"
SOUS_TITRE = "Anleitung · mit Screenshots"
DESCRIPTION = "Die kleine Leiste für 3D-Objekte in YopNext: bewegen, drehen, neigen, vergrößern, auf den Boden stellen. Für eine Rutsche, ein Dach oder ein liegendes Fass."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext, ab Testversion 280. Die Screenshots sind auf Französisch."
PIED = "YopNext · Bewegen, drehen, neigen (3D)"
BLOCS = [
 ('h2', "Wozu das gut ist", 'but'),
 ('p', "In einer 3D-Szene erscheint eine kleine Leiste, sobald du ein Objekt antippst. Damit kannst du es bewegen, drehen, neigen und seine Größe ändern: eine Rutsche, ein Dach, ein liegendes Fass."),
 ('img', 'bandeau_1.jpg', "Die Leiste oben: Hier ist die Rutsche ausgewählt"),

 ('h2', "Die Knöpfe der Leiste", 'boutons'),
 ('ul', [
  "**{N:Bouger}**: Ein Pfeil bewegt das Objekt nur in eine Richtung. Der gelbe Ring dreht es.",
  "**{N:Tourner}**: Der **gelbe** Ring dreht das Objekt, der **rote** neigt es nach vorn oder hinten, der **blaue** nach links oder rechts.",
  "**{N:Taille}**: Ein farbiger Würfel streckt das Objekt nur in eine Richtung. Der weiße Würfel vergrößert alles.",
  "**{N:Au sol (bandeau)|Au sol}**: stellt das Objekt auf den Boden, auch wenn es geneigt ist.",
  "**{N:Droit (bandeau)|Droit}**: Das Objekt ist nicht mehr geneigt.",
  "**X**: schließt die Leiste, und kein Objekt ist mehr ausgewählt. Praktisch, wenn es keine leere Stelle mehr zum Antippen gibt.",
 ]),
 ('img', 'bandeau_3.jpg', "Mit {N:Taille}: drei farbige Würfel und der weiße Würfel in der Mitte"),
 ('tip', "Die Leiste stört dich? Zieh sie an ihrem Griff, den 3 kleinen Strichen links. YopNext merkt sich ihren Platz."),

 ('h2', "Eine Rutsche bauen", 'pencher'),
 ('ol', [
  "Füge mit **{N:+ Ajouter...}** einen **{N:Cube}** hinzu. Strecke ihn mit **{N:Taille}** zu einem Brett.",
  "Tippe auf **{N:Tourner}** und zieh am roten Ring. Der Winkel wird angezeigt und rastet alle 15° ein.",
  "Tippe auf **{N:Bouger}** und hebe das Brett mit dem grünen Pfeil an.",
  "Wähle in **{N:Réglages}**, Bereich **{N:Comportement}**, **{N:Solide (ne bouge pas)}**.",
  "Setze eine **{N:Boule}** darüber, mit **{N:Tombe (gravité)}**. Starte das Spiel: Sie rollt bis nach unten.",
 ]),
 ('img', 'bandeau_2.jpg', "Das Brett ist mit dem roten Ring um 30° geneigt"),

 ('h2', "Ein genauer Winkel", 'angle'),
 ('p', "In **{N:Réglages}**, Bereich **{N:Place}**, gibt es drei Zeilen: **{N:Rotation (degrés)}**, **{N:Pencher en avant / en arrière}** und **{N:Pencher à gauche / à droite}**. Tippe eine Zahl ein oder zieh den Regler."),
 ('img', 'bandeau_4.jpg', "Ein Dach: eine Seite um 35 geneigt, die andere um -35"),

 ('h2', "Während des Spiels neigen", 'jeu'),
 ('p', "Der Knoten **{N:Pencher un objet (3D)}** neigt ein Objekt, während das Spiel läuft: eine Zugbrücke, eine Falltür, eine Wippe. Du brauchst YopNext ab Test 281."),
 ('ul', [
  "**{N:En avant}**, **{N:En arrière}**, **{N:À gauche}**, **{N:À droite}**: die Richtung. **{N:Tout droit}** richtet das Objekt wieder auf.",
  "**{N:Angle (°)}**: dieselbe Zahl wie in **{N:Réglages}**. **{N:Secondes}**: die Dauer der Bewegung; 0 = sofort.",
  "**{N:Ce qui ne bouge pas}**: **{N:Milieu (bascule)}** für ein Brett, **{N:Bas (pont-levis)}** für eine Brücke, **{N:Haut (trappe)}** für eine Falltür.",
 ]),
 ('img', 'bandeau_5.jpg', "Der Ritter tritt auf die gelbe Platte: Die Brücke senkt sich"),
 ('tip', "Was darauf steht, bewegt sich mit. Zum Schließen fügst du einen zweiten Knoten mit {N:Tout droit} hinzu."),

 ('h2', "Wenn es nicht klappt", 'souci'),
 ('ul', [
  "**Ich sehe die Leiste nicht**: Es gibt sie nur in einer 3D-Szene, wenn ein Objekt ausgewählt ist. Ist **{N:Pinceau}** oder ein anderes Rasterwerkzeug an, leg es weg.",
  "**Die Knöpfe sind grau**: Das Objekt hat ein Schloss, oder **{N:Déplacer}** ist oben auf dem Bildschirm ausgeschaltet.",
  "**Kein roter und kein blauer Ring**: Ein Objekt mit **{N:Personnage (joystick, saut)}** oder **{N:Patrouille}** bleibt immer aufrecht.",
  "**Die Kugel fällt durch das Brett**: Das Brett ist nicht **{N:Solide (ne bouge pas)}**.",
  "**Der Knoten neigt das Objekt nicht**: {N:Personnage (joystick, saut)} und {N:Patrouille} stehen immer aufrecht, auch im Spiel.",
 ]),

 ('h2', "Wie es weitergeht", 'plus'),
 ('p', "Öffne in **{N:Exemples}** das Online-Projekt „Test: Neigen“: eine Rutsche, ein Brett zum Neigen und ein Dach zum Fertigbauen. Und „Test: Zugbrücke“: eine Brücke, eine Falltür und eine Wippe, die sich im Spiel bewegen. Lies auch [Mit dem Raster bauen](guide:grille) und [Verhalten](guide:comportement)."),
]
