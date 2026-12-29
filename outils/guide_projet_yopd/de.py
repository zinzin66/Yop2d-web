"""Guide « Le menu Projet » (YopNext), en allemand. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Das Menü Projekt in YopNext: Bildschirm, Teilen und Veröffentlichen"
MENU = "Menü Projekt"
SOUS_TITRE = "Anleitung · mit Screenshots"
DESCRIPTION = "In YopNext stellt das Menü Projekt den Spielbildschirm ein, speichert das Projekt als Zip-Datei und erstellt dein Spiel als Android-APK oder Webseite."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext, ab Testversion 254. Die Screenshots sind auf Englisch."
PIED = "YopNext · Menü Projekt"
BLOCS = [
 ('h2', "Wozu das gut ist", 'but'),
 ('p', "Alles, was das ganze Spiel betrifft, steht im Menü **{N:Projet}** oben links."),
 ('img', 'menus/{langue}/projet.png', "Das Menü {N:Projet}, oben der Name des Projekts"),

 ('h2', "Der Spielbildschirm", 'ecran'),
 ('p', "Im Fenster **{N:Écran du jeu...}** wählst du, was der Spieler sieht."),
 ('img', 'projet_2.jpg', "Der gelbe Rahmen in der Szene zeigt, was der Spieler sieht"),
 ('ul', [
  "**{N:Forme de l'écran}**: quer oder hochkant. Die Wahl gilt für alle Szenen.",
  "**{N:Taille de l'écran (toutes les scènes)}**: die Größe des gelben Rahmens in Pixeln. Ein Bild dieser Größe füllt ihn ganz aus.",
  "**{N:Adapter à l'écran du joueur}**: wenn der Bildschirm des Spielers eine andere Form hat. **{N:Garder la forme}** setzt schwarze Balken, **{N:Étirer}** verzerrt die Bilder etwas, **{N:Remplir}** zeigt die Kulisse um den Rahmen herum.",
  "**{N:Vitesse de « Déplacer de »}**: wähle **{N:La même partout}**, dann bewegen sich Objekte auf allen Geräten gleich schnell.",
 ]),
 ('tip', "Wähle die Form am Anfang. Wenn du sie später änderst, musst du die Objekte neu platzieren."),

 ('h2', "Das Projekt teilen", 'partager'),
 ('p', "Mit dem Fenster **{N:Partager le projet (zip)...}** behältst du eine Kopie oder gibst dein Projekt jemandem, der YopNext hat."),
 ('img', 'projet_3.jpg', "Ein Projekt exportieren oder importieren"),
 ('ul', [
  "**{N:Exporter le projet (zip)}**: das ganze Projekt in einer Datei, mit Bildern und Klängen. Wähle, wo sie gespeichert wird.",
  "**{N:Importer un projet (zip)...}**: das erhaltene Projekt kommt zu deinen Projekten dazu. Das geöffnete ändert sich nicht.",
 ]),
 ('tip', "Mach ab und zu eine Kopie und bewahre sie nicht nur auf deinem Tablet auf."),
 ('tip', "**Projekte im Internet aufbewahren**: Wähle beim Exportieren **Google Drive** oder **Dropbox** in dem Fenster, das nach dem Speicherort fragt (die App muss installiert sein). Geht dein Tablet kaputt, ist dein Projekt noch da."),

 ('h2', "Das Spiel veröffentlichen", 'publier'),
 ('p', "Das Fenster **{N:Publier le jeu (APK, page web)...}** erstellt das fertige Spiel: Der Spieler braucht YopNext nicht."),
 ('img', 'projet_4.jpg', "Der Name des Spiels, dann ein Button für jede Art von Spiel"),
 ('ul', [
  "**{N:Nom du jeu}**: der Name unter dem Symbol.",
  "**{N:Identifiant Android (vide = automatique)}**: lass das Feld leer, YopNext kümmert sich darum. Wenn du es ausfüllst, schreibe Wörter ohne Umlaute und Leerzeichen, getrennt durch Punkte: `meinname.meinspiel`.",
  "**{N:Exporter le jeu en APK (Android)}**: eine Datei zum Installieren auf einem Android-Handy oder -Tablet.",
  "**{N:Exporter le jeu web (un fichier HTML)}**: eine Seite, die sich im Browser öffnet, auf dem Computer oder dem Handy.",
  "**{N:Exporter le jeu pour Windows (.exe)}**: ein Spiel für Windows, nur in der PC-Version von YopNext. Lies [YopNext auf dem PC](guide:pc).",
 ]),
 ('tip', "Um ein schon installiertes Spiel zu aktualisieren, behalte denselben Namen und dieselbe ID und exportiere es mit derselben Installation von YopNext."),

 ('h2', "Wenn es nicht klappt", 'souci'),
 ('ul', [
  "**Schwarze Balken um das Spiel**: Der Bildschirm hat nicht die Form des Rahmens. Probiere **{N:Remplir}**.",
  "**Android will die APK nicht installieren**: Erlaube die Installation unbekannter Apps, wenn es danach fragt.",
  "**Keine Musik im Webspiel**: Tippe einmal auf den Bildschirm, der Browser wartet darauf.",
  "**Die ID wird abgelehnt**: Sie braucht mindestens zwei Wörter, getrennt durch einen Punkt.",
 ]),

 ('h2', "Weiter geht's", 'plus'),
 ('p', "Um das Projekt zu wechseln, lies [Der Startbildschirm](guide:accueil). Um eine einzelne Szene einzustellen, lies [Szeneneinstellungen](guide:scene)."),
]
