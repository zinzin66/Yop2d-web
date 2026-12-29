"""Guide « YopNext sur PC » (YopNext), langue : de. Mise en forme : voir outils/generer_yopd.py. Traduit par Claude, PAS RELU."""
TITRE = "YopNext auf dem PC (Windows): installieren und als .exe exportieren"
MENU = "YopNext auf dem PC"
SOUS_TITRE = "Anleitung · Windows-Version"
DESCRIPTION = "YopNext gibt es auch für PCs mit Windows 10 und 11: die PC-Version installieren, ein Projekt vom Tablet auf den PC bringen und das Spiel als .exe exportieren."
DEPUIS = "ℹ️ Für YopNext unter Windows, ab Windows-Testversion 11."
PIED = "YopNext · YopNext auf dem PC"
BLOCS = [
 ('h2', "Wozu das gut ist", 'but'),
 ('p', "Es ist dasselbe YopNext wie auf Android, mit Maus und großem Bildschirm. Du kannst ein Spiel auf dem Tablet beginnen und am PC weitermachen. Die PC-Version kann auch ein Spiel für Windows erstellen, in einer einzigen **.exe**-Datei."),
 ('tip', "Die PC-Version wird mit jeder Testversion besser. Denk daran, eine Kopie deiner Projekte zu behalten."),

 ('h2', "YopNext installieren", 'installer'),
 ('ol', [
  "Prüfe deinen PC: Nötig ist Windows 10 oder 11 mit 64 Bit.",
  "Lade die Windows-Version (eine Zip-Datei) auf [der YopNext-Seite](accueil:essai) herunter.",
  "Klicke mit der rechten Maustaste auf die Zip-Datei, dann auf „Alle extrahieren“. Starte YopNext nicht aus der Zip-Datei heraus.",
  "Öffne den Ordner `YopNext` und doppelklicke auf `YopNext.exe`.",
 ]),
 ('tip', "Lass `YopNext.pak` neben `YopNext.exe` liegen: YopNext braucht die Datei zum Starten."),

 ('h2', "Maus und Tastatur", 'souris'),
 ('ul', [
  "**Das Mausrad**: zoomen, in der Szene und auf der Seite der Knoten.",
  "**Rechte oder mittlere Taste gedrückt halten**: die Ansicht der Szene verschieben.",
  "**Die Taste F11**: Vollbild ein- oder ausschalten.",
  "**Die Taste Esc**: hält das Spiel an, das du gerade testest. Im Editor schließt sie, was offen ist, eins nach dem anderen: ein Menü, dann ein Fenster.",
  "**Strg + Z und Strg + Y**: rückgängig machen und wiederherstellen.",
  "**Ein Bild oder einen Ton importieren**: Das gewohnte Windows-Fenster öffnet sich zur Auswahl der Datei.",
 ]),

 ('h2', "Vom Tablet auf den PC", 'passer'),
 ('p', "Ein Projekt wandert in einer Zip-Datei von einem Gerät zum anderen."),
 ('ol', [
  "Auf dem Tablet: **{N:Projet}** → **{N:Partager le projet (zip)...}** → **{N:Exporter le projet (zip)}**.",
  "Kopiere die Zip-Datei auf den PC (USB-Kabel, USB-Stick, E-Mail…).",
  "Auf dem PC: Wähle auf dem Startbildschirm **{N:Importer (zip)...}**.",
 ]),
 ('tip', "Vom PC auf das Tablet geht es genauso. Das importierte Projekt ist eine Kopie: Arbeite immer nur auf einem Gerät."),
 ('tip', "**Ohne Kabel, übers Internet**: Wähle beim Exportieren **Google Drive** oder **Dropbox** in dem Fenster, das nach dem Speicherort fragt (die App muss installiert sein). Lade die Zip-Datei am PC von deren Website herunter und importiere sie."),

 ('h2', "Das Spiel am PC veröffentlichen", 'publier'),
 ('p', "Öffne **{N:Projet}** → **{N:Publier le jeu (.exe, page web)...}**. Am PC kannst du ein Windows-Spiel (.exe) oder ein Webspiel erstellen:"),
 ('ul', [
  "✅ **{N:Exporter le jeu pour Windows (.exe)}**: ein Spiel für Windows-PCs. YopNext auf Android hat diesen Knopf nicht.",
  "✅ **{N:Exporter le jeu web (un fichier HTML)}**: eine Seite, die sich im Browser öffnet.",
  "❌ **{N:Exporter le jeu en APK (Android)}**: am PC noch nicht möglich. Bring dein Projekt auf ein Android-Gerät und exportiere die APK dort.",
 ]),

 ('h2', "Das Spiel als .exe", 'exe'),
 ('ul', [
  "**Eine einzige Datei**, etwa 30-40 MB groß. Gib sie so weiter, wie sie ist: Der Spieler braucht YopNext nicht.",
  "**Vollbild**: Das Spiel startet im Vollbild. F11 wechselt den Modus. Esc verlässt das Vollbild und schließt danach das Spiel.",
  "**Das Symbol**: Füge deinem Projekt ein Bild mit dem Namen `icon` hinzu. Sonst nimmt das Spiel das Symbol von YopNext.",
  "**Die Warnung von Windows**: Der Spieler sieht vielleicht „Der Computer wurde durch Windows geschützt“, weil die Datei nicht signiert ist. Sag ihm vorher Bescheid.",
  "**Eine neue Version**: Behalte denselben Spielnamen, dann findet der Spieler seine Spielstände wieder.",
 ]),

 ('h2', "Am PC noch nicht möglich", 'limites'),
 ('ul', [
  "**Eine APK erstellen**: Dafür brauchst du ein Android-Gerät.",
  "**Videos abspielen**: Sie laufen vorerst nur auf Android und im Webspiel.",
  "**Ein Skript in YopNext schreiben**: Es öffnet sich im Windows-Editor (Notepad).",
 ]),

 ('h2', "Wenn es nicht klappt", 'souci'),
 ('ul', [
  "**„Der Computer wurde durch Windows geschützt“**: Die Testversion ist nicht signiert. Wenn deine Datei wirklich von unserer Website oder unserem Discord stammt, wähle „Weitere Informationen“ und dann „Trotzdem ausführen“.",
  "**YopNext startet nicht**: Prüfe, ob die Zip-Datei entpackt ist und `YopNext.pak` neben `YopNext.exe` liegt.",
  "**Es ist langsam oder etwas stimmt nicht**: Schick uns die Datei `DIAGNOSTIC.txt`, die neben `YopNext.exe` liegt, auf [Discord](https://discord.gg/nHqCcqHZNQ). Sie enthält nichts Persönliches.",
 ]),

 ('h2', "Wie es weitergeht", 'plus'),
 ('p', "Zum Spielbildschirm und den anderen Exporten lies [Menü Projekt](guide:projet). Zum Verwalten deiner Projekte lies [Der Startbildschirm](guide:accueil)."),
]
