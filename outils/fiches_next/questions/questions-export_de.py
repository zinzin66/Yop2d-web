T = {
 "titre_page": "Fragen zu Export, Teilen und Spieleinstellungen | Yop2D Next",
 "description": "Auf Google Play veröffentlichen, Spiele im Hochformat, schwarze Balken, Auflösung, Projekt teilen, Versionsnummer, Spiel verkaufen: die Antworten für Yop2D Next.",
 "h1": "Fragen zu Export, Teilen und Spieleinstellungen",
 "carte": ["Export, Teilen und Spieleinstellungen", "Google Play, Hochformat, schwarze Balken, Version…"],
 "blocs": [
  ["p", "Dein Spiel ist fertig? Hier steht, wie du es einstellst, teilst und veröffentlichst. Die Namen in **Fettschrift** siehst du so auf dem Bildschirm."],
  ["tip", "Ein Wort, das du nicht verstehst? Schau in [Die Wörter von Yop2D](guide:glossaire)."],
  ["h2", "Wie veröffentliche ich mein Spiel auf Google Play?", "google-play"],
  ["bloc", [["ol", [
   "Im Editor: **{N:Menu}** → **{N:Créer le jeu}** → **{N:Google Play (AAB)}**.",
   "Schreib den Namen des Spiels, wähle sein Symbol, prüfe die **{N:Numéro de version du jeu}** und dann **{N:Continuer}**. Die AAB-Datei kommt in den Ordner **Downloads**.",
   "Lade diese Datei in der Google Play Console hoch (play.google.com/console). Du brauchst ein Google-Entwicklerkonto: Google verlangt eine kleine Zahlung, nur einmal.",
   "Die Datei ist mit **deinem Signaturschlüssel** unterschrieben: Das ist dein „Uploadschlüssel“ für Google Play. Jedes Update muss denselben haben: Sichere ihn (nächste Frage)."]]]],
  ["tip", "Um dein Spiel zuerst auf deinem Handy auszuprobieren, mach stattdessen die APK: [Die APK deines Spiels erstellen](guide:faire-apk)."],
  ["h2", "Wie bewahre ich meinen Signaturschlüssel auf?", "cle-signature"],
  ["p", "Dein Signaturschlüssel ist der „Ausweis“ deiner Spiele: Jedes Update eines Spiels (APK oder Google Play) muss denselben Schlüssel haben. Es ist **dein** Schlüssel, beim ersten Export auf deinem Tablet erstellt: nicht der von Yop2D Next."],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Créer le jeu}** → **{N:Ma clé de signature}** → **{N:Sauvegarder ma clé}**. Die Datei **ma-cle-yop2d.p12** kommt in den Ordner **Downloads**; **{N:Envoyer…}** bringt sie in Sicherheit (Google Drive, USB-Stick…).",
   "Nach einer Neuinstallation von Yop2D Next oder auf einem neuen Tablet: derselbe Weg, **{N:Reprendre ma clé}**, dann wähle diese Datei. Deine Spiele lassen sich wie vorher aktualisieren."]]]],
  ["attention", "Gib diese Datei niemals weiter: Damit könnte jemand gefälschte Updates deiner Spiele veröffentlichen."],
  ["h2", "Wie mache ich ein Spiel im Hochformat (senkrecht)?", "portrait"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Format du jeu}**: Wähle **{N:Portrait}**, dann **{N:Valider}**.",
   "Objekte, die du schon hingelegt hast, bewegen sich nicht: Leg sie wieder in den neuen Spielbereich.",
   "Das fertige Spiel (APK, Google Play) öffnet sich dann aufrecht."]]]],
  ["h2", "Warum hat mein Spiel auf manchen Handys schwarze Balken?", "bandes-noires"],
  ["bloc", [["ul", [
   "Nicht alle Handys haben die gleiche Bildschirmform. Am Anfang behält das Spiel seine Form: Auf einem längeren Bildschirm erscheinen an den Seiten schwarze Balken.",
   "Um das zu ändern: **{N:Menu}** → **{N:Réglages du jeu}** → **{N:Adapter à l'écran du joueur}**. **{N:Étirer}** füllt den ganzen Bildschirm, macht die Bilder aber ein bisschen breiter. **{N:Remplir}** füllt den ganzen Bildschirm, ohne etwas zu verzerren: Die Kulisse geht an den Seiten weiter.",
   "Mit **{N:Remplir}** legst du auch Kulisse hinter die gestrichelten Linien der Szene. Um einen Knopf oder einen Punktestand in einer Ecke des Bildschirms zu halten: Tippe darauf und wähle im Inspektor einen Pfeil in **{N:Coller au bord de l'écran}**."]]]],
  ["h2", "Wie ändere ich die Größe (Auflösung) des Spiels?", "resolution"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Format du jeu}** → **{N:Avancé : dimensions libres}**: **{N:Résolution du jeu (largeur / hauteur)}**.",
   "Am Anfang ist das Spiel 1920 x 1080 im Querformat und 1080 x 1920 im Hochformat: Das passt für fast jedes Spiel.",
   "Das Spiel passt sich dann an den Bildschirm jedes Spielers an (siehe die Frage zu den schwarzen Balken)."]]]],
  ["h2", "Wie teile ich mein Projekt mit einem Freund?", "partager-projet"],
  ["bloc", [["ol", [
   "**{N:Menu}** → **{N:Partager le projet (.zip)}**. Dein ganzes Projekt (Szenen, Knoten, Bilder, Geräusche) kommt in eine einzige .zip-Datei im Ordner **Downloads**.",
   "Tippe auf **{N:Envoyer…}**, um sie zu verschicken (Messenger, E-Mail, Drive…). Du kannst das auch in **{N:Mes projets}** machen: das Teilen-Symbol neben dem Projekt.",
   "Dein Freund öffnet Yop2D Next → **{N:Mes projets}** → **{N:Importer un projet (.zip)}** und wählt die Datei aus."]]]],
  ["tip", "So kannst du auch gut eine Kopie deines Projekts aufheben oder es auf ein anderes Tablet bringen."],
  ["h2", "Wie ändere ich die Versionsnummer meines Spiels?", "numero-version"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Créer le jeu}** → wähle APK, Google Play oder Webspiel: Das Feld **{N:Numéro de version du jeu}** ist in dem Fenster, das sich öffnet.",
   "Beim ersten Mal: 1.0. Dann erhöhst du sie bei jeder neuen Version: 1.1, 1.2…",
   "APK: Android weiß dann, dass es ein Update ist, und installiert es über das alte. Google Play lehnt zwei Uploads mit der gleichen Nummer ab."]]]],
  ["h2", "Wofür ist „{N:Garder l'écran allumé pendant le jeu}“ da?", "ecran-allume"],
  ["bloc", [["ul", [
   "Diese Einstellung ist im Fenster **{N:Créer le jeu}** (APK, Google Play, Webspiel). Am Anfang ist sie angekreuzt.",
   "Angekreuzt: Der Bildschirm des Spielers geht während des Spiels nicht aus, auch wenn er ihn nicht berührt (eine Geschichte zum Lesen, ein Timer, ein Spiel zum Zuschauen).",
   "Nicht angekreuzt: Das Handy geht wie immer von selbst aus, nach einer Weile ohne Berührung."]]]],
  ["h2", "Darf ich mein Spiel verkaufen? Ist ein Yop2D-Logo darin?", "vendre-logo"],
  ["bloc", [["ul", [
   "Yop2D ist kostenlos und ohne Werbung. Die Spiele, die du machst, gehören **dir**: Du kannst sie verschenken oder verkaufen.",
   "In deinen Spielen gibt es **kein Yop2D-Logo und kein Wasserzeichen**. Einzige Ausnahme: Wenn du kein **{N:Icône du jeu}** wählst, benutzt die App das Yop2D-Symbol; wähle dein eigenes mit **{N:Choisir l'icône du jeu…}**.",
   "Die Bilder, Geräusche und Musik der **{N:Bibliothèque Yop2D Next}** darfst du in deinen Spielen benutzen. Die, die du importierst, müssen dir gehören oder frei benutzbar sein."]]]],
  ["h2", "Wofür ist „{N:Cadence du jeu (pas par seconde)}“ da?", "cadence"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Cadence du jeu (pas par seconde)}**: wie oft pro Sekunde das Spiel die Objekte weiterbewegt.",
   "**60** (die Einstellung am Anfang): Das Spiel läuft auf jedem Bildschirm gleich schnell. **Lass 60.**",
   "**{N:Auto}** folgt dem Bildschirm: Das Spiel läuft auf einem schnellen Bildschirm (90 oder 120 Hz) schneller. 30 macht es langsamer; 90 und 120 schneller."]]]],
  ["h2", "Wofür ist „{N:Prévenir le joueur si son appareil a du mal}“ da?", "appareil-lent"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Cadence du jeu (pas par seconde)}**: das Kästchen **{N:Prévenir le joueur si son appareil a du mal}** (am Anfang angekreuzt). Es funktioniert auch bei 2D-Spielen.",
   "Wenn das fertige Spiel auf dem Handy des Spielers wirklich zu langsam bleibt (8 Sekunden lang), rät ihm eine kleine, freundliche Meldung, **nur einmal**, die anderen Apps zu schließen.",
   "Nimm das Häkchen weg, wenn du diese Meldung nie willst. Wenn du dein Spiel mit **{N:Jouer}** ausprobierst, warnt Yop2D dich auch, mit Tipps (weniger Objekte, kleinere Bilder)."]]]],
  ["tip", "Um dein Spiel zu erstellen: [Die APK erstellen](guide:faire-apk), [Ein Webspiel erstellen](guide:faire-jeu-web), [Das Symbol und den Namen ändern](guide:faire-icone)."]
 ]
}
