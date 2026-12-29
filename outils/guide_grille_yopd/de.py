"""Guide « Construire avec la grille (3D) » (YopNext), langue : de. Mise en forme : voir outils/generer_yopd.py. Traduit par Claude, PAS RELU."""
TITRE = "Bauen mit dem Einrastraster in YopNext"
MENU = "Bauen mit dem Raster (3D)"
SOUS_TITRE = "Anleitung · mit Screenshots"
DESCRIPTION = "Baue in YopNext ein Haus oder eine Straße in 3D: Das Raster setzt die Teile Kante an Kante, mit Pinsel, Rechteck und Radierer, und die Wände sind fest."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext, ab Testversion 276. Die Screenshots sind auf Französisch."
PIED = "YopNext · Bauen mit dem Raster (3D)"
BLOCS = [
 ('h2', "Wozu das gut ist", 'but'),
 ('p', "In einer 3D-Szene setzt das Raster die Teile Kante an Kante: Wände, Böden, Straßen. Du baust ein Haus, ohne jede Position von Hand einzustellen."),

 ('h2', "Das Raster einschalten", 'allumer'),
 ('img', 'grille_1.jpg', "Das Fenster {N:Grille aimantée}: Oben ist der Raster-Knopf blau"),
 ('ol', [
  "Öffne eine 3D-Szene und tippe oben auf den Raster-Knopf neben **{N:Déplacer}**. Er wird blau und das Fenster öffnet sich.",
  "Tippe auf eine Wand deines Gebäudes.",
  "Tippe auf **{N:Comme l'objet}** unter **{N:Taille des cases}**, dann unter **{N:Hauteur d'un étage}**: Das Raster übernimmt die Größe dieser Wand.",
 ]),
 ('tip', "Das Einschalten verschiebt nichts. Das Kreuz schließt das Fenster, aber das Raster bleibt an: Tippe auf den Raster-Knopf, um das Fenster wieder zu sehen, und noch einmal zum Ausschalten."),

 ('h2', "Ein Teil setzen", 'placer'),
 ('ul', [
  "**Mit dem Finger ziehen**: Das Teil rastet in den Feldern ein.",
  "**{N:Tourner d'un quart}**: Das Teil dreht sich um 90°.",
  "**{N:Dupliquer à côté}**: Eine Kopie landet direkt daneben, Kante an Kante.",
  "**{N:Étage}**: Wähle das Stockwerk mit − und +. Neue Objekte kommen dorthin, und **{N:Y poser l'objet}** setzt das gewählte Teil dorthin.",
 ]),

 ('h2', "Schneller bauen: Pinsel, Rechteck, Radierer", 'pinceau'),
 ('p', "Tippe zuerst auf das Teil, das du kopieren willst, dann wähle ein Werkzeug:"),
 ('ul', [
  "**{N:Pinceau}**: Ziehe den Finger, die Teile landen darunter.",
  "**{N:Rectangle}**: Ziehe von einer Ecke zur anderen. Eine Wand läuft rundherum, ein Boden füllt alles.",
  "**{N:Gomme}**: Fahre über die Teile, die weg sollen. Nur die gleichen wie das zuerst berührte verschwinden.",
 ]),
 ('img', 'grille_2.jpg', "Mit dem Pinsel landen die Böden nebeneinander"),
 ('img', 'grille_3.jpg', "Mit dem Rechteck: Die Wände laufen rundherum, dann füllt der Boden"),
 ('tip', "**↶** macht einen ganzen Strich auf einmal rückgängig. Um beim Malen die Ansicht zu bewegen, nimm zwei Finger. Um das Werkzeug wegzulegen, tippe es noch einmal an."),

 ('h2', "Feste Wände auf einen Schlag", 'solide'),
 ('p', "Ist das Raster an, kommt ein neues 3D-Modell schon als **{N:Solide (ne bouge pas)}**, mit der Form **{N:Exacte}**: Die Wand hält den Spieler auf, die Tür lässt ihn durch. Die Kopien auch. Ist das Raster aus, kommt es als **{N:Décor (traversable)}**."),
 ('p', "Dein Gebäude steht schon? Stelle nur ein Teil ein:"),
 ('ol', [
  "Tippe auf eine Wand. In **{N:Réglages}**, Teil **{N:Comportement}**, tippe auf **{N:Réglages...}**.",
  "Wähle **{N:Solide (ne bouge pas)}**.",
  "Tippe oben im Fenster auf **{N:Appliquer aux pareils}**. Alle Wände aus diesem Modell bekommen dieselben Einstellungen.",
 ]),
 ('img', 'grille_4.jpg', "Die Zahl sagt, wie viele weitere Teile eingestellt werden"),
 ('tip', "Mach das für jede Art von Teil: Boden, Tür, Fenster. Dieser Knopf geht auch in 2D. Bei einer einfachen Form (Würfel, Kreis...) werden nur Teile mit gleicher Farbe und Größe eingestellt."),

 ('h2', "Wenn es nicht klappt", 'souci'),
 ('ul', [
  "**Ich sehe den Raster-Knopf nicht**: Es gibt ihn nur in einer 3D-Szene.",
  "**Zwischen den Teilen bleibt eine Lücke**: Die Felder haben nicht die Größe des Teils. Tippe auf das Teil, dann auf **{N:Comme l'objet}**.",
  "**Der Radierer lässt ein Teil stehen**: Es hat ein Schloss. Entferne es in der Objektliste.",
  "**Der Pinsel nimmt kein Prefab**: Nimm **{N:Dupliquer à côté}**.",
  "**Man kann nicht mehr durchs Gras laufen**: Es kam fest an. Stelle es wieder auf **{N:Décor (traversable)}**.",
 ]),

 ('h2', "Wie es weitergeht", 'plus'),
 ('p', "Öffne in **{N:Exemples}** das Online-Projekt „Test: Einrastraster“: ein fertiges Haus und Teile zum Zusammensetzen. Lies auch [Verhalten](guide:comportement) und [Prefab](guide:prefab)."),
]
