"""Guide « L'écran d'accueil » (YopNext), en allemand. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Der Startbildschirm von YopNext"
MENU = "Der Startbildschirm"
SOUS_TITRE = "Anleitung · mit Screenshots"
DESCRIPTION = "Der erste Bildschirm von YopNext: Projekte finden, ein Spiel erstellen, ein Beispiel öffnen, ein Modul installieren und Sprache oder Größe der Knöpfe einstellen."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext ab Testversion 254. Die Bilder sind auf Englisch."
PIED = "YopNext · Der Startbildschirm"
BLOCS = [
 ('h2', "Wozu das gut ist", 'but'),
 ('p', "Das ist der erste Bildschirm von YopNext. Oben gibt es 3 Reiter: **{N:Mes projets}**, **{N:Exemples}** und **{N:Modules}**. Links wählst du aus, rechts siehst du die Einzelheiten und die Knöpfe."),
 ('img', 'accueil_1.jpg', "Der Reiter {N:Mes projets}: links die Projekte, rechts das gewählte Projekt"),

 ('h2', "{N:Mes projets}", 'projets'),
 ('p', "Tippe auf ein Projekt, um es zu wählen. Tippe noch einmal darauf, um es zu öffnen. Rechts:"),
 ('ul', [
  "**{N:Ouvrir}**: das Projekt bearbeiten. **{N:▶  Jouer}**: das Spiel sofort starten.",
  "**{N:Renommer...}**: den Namen ändern.",
  "**{N:Dupliquer}**: eine Kopie machen, praktisch vor einer großen Änderung.",
  "**{N:Copies...}**: YopNext behält von selbst die 3 letzten Versionen, eine pro 10 Minuten Arbeit. Tippe auf **{N:Revenir à cette version}**, um eine alte Version zurückzuholen.",
  "**{N:Supprimer}**: YopNext fragt zuerst, ob du sicher bist.",
  "**{N:Importer (zip)...}**, oben: ein YopNext-Projekt hinzufügen, das du als .zip-Datei bekommen hast.",
 ]),
 ('att', "Ein gelöschtes Projekt ist **für immer** weg, mit seinen Kopien."),

 ('h2', "{N:Nouveau projet}", 'nouveau'),
 ('ol', [
  "Tippe oben auf **{N:+ Créer un projet...}**",
  "Schreib den Namen deines Spiels.",
  "Wähle die erste Szene: **2D**, **3D** oder **{N:Novel}** (eine Geschichte mit Entscheidungen).",
  "Wähle den Bildschirm, **{N:Paysage (couché)}** oder **{N:Portrait (debout)}**, und tippe auf **{N:Créer}**.",
 ]),
 ('img', 'accueil_2.jpg', "Das Fenster {N:Nouveau projet}"),
 ('tip', "Falscher Bildschirm? Das lässt sich später im Projekt ändern: **{N:Projet}** → **{N:Écran du jeu...}**"),

 ('h2', "{N:Exemples}", 'exemples'),
 ('p', "Fertige Spiele und Demos, zum Öffnen und Spielen oder um zu sehen, wie sie funktionieren."),
 ('img', 'accueil_3.jpg', "Der Reiter {N:Exemples}: rechts das gewählte Beispiel"),
 ('ol', [
  "Finde ein Beispiel mit den Filtern oder mit **{N:Chercher}**.",
  "Tippe darauf, um die Beschreibung zu lesen, dann auf **{N:Ouvrir}**. Wenn nötig, wird es heruntergeladen.",
  "Deine Kopie ist jetzt in **{N:Mes projets}**: Du kannst alles darin ändern.",
 ]),
 ('tip', "Ein ✓ zeigt die Beispiele, die schon auf deinem Gerät sind. **{N:Ouvrir}** öffnet deine Kopie wieder; **{N:Nouvelle copie}** beginnt neu mit dem ursprünglichen Beispiel."),

 ('h2', "{N:Modules}", 'modules'),
 ('p', "Mehr Bilder, Klänge und Instrumente für deine Spiele. Du installierst nur, was du brauchst, und YopNext bleibt klein."),
 ('img', 'accueil_4.jpg', "Der Reiter {N:Modules}: Die Größe steht unter jedem Namen"),
 ('ol', [
  "Tippe auf ein Modul, dann auf **{N:Installer}**.",
  "Geh in deinem Projekt zu **{N:Outils}** → **{N:Assets...}** → **{N:Bibliothèque YopNext}**. Die Instrumente sind in **{N:Outils}** → **{N:Musique...}**",
  "Nimm, was du brauchst: Es wird in dein Projekt kopiert.",
 ]),
 ('tip', "Du kannst ein Modul löschen, um Platz zu gewinnen: Deine Projekte behalten, was sie schon benutzen."),

 ('h2', "{N:Réglages} ⚙", 'reglages'),
 ('p', "Tippe oben rechts auf das Zahnrad ⚙."),
 ('img', 'reglages/{langue}.png', "Das Fenster {N:Réglages}"),
 ('ul', [
  "**{N:Langue}**: 13 Sprachen zur Auswahl. Siehe [Die Sprache wählen](guide:langue).",
  "**{N:Taille}**: **{N:Petite}**, **{N:Normale}**, **{N:Grande}** oder **{N:Très grande}**, um einzustellen, wie groß die Texte und Knöpfe von YopNext sind. **{N:Petite}** lässt deinem Spiel am meisten Platz und ist für den PC gedacht. Deine Spiele ändern sich nicht.",
  "**{N:Statistiques anonymes}**: Entferne das Häkchen, wenn du nichts senden möchtest.",
  "**{N:Guides}** und **Discord**: Hilfen lesen oder eine Frage stellen.",
 ]),

 ('h2', "Wenn es nicht klappt", 'souci'),
 ('ul', [
  "**Die Liste der Beispiele ist fast leer**: Du brauchst Internet. Prüfe die Verbindung und tippe auf ↻.",
  "**„{N:Mettez YopNext à jour}“ steht in Rot da**: Dieses Beispiel braucht eine neuere Version von YopNext als deine.",
  "**Die Texte sind zu klein**: Tippe auf ⚙ und wähle **{N:Grande}** bei **{N:Taille}**.",
  "**Das Projekt ist nach einem Fehler kaputt**: Wähle es und tippe auf **{N:Copies...}**",
 ]),

 ('h2', "Weiter geht's", 'plus'),
 ('p', "Um deine erste Szene einzustellen, lies [Die Einstellungen der Szene](guide:scene). Um deinen Helden zu bewegen, lies [Das Verhalten eines Objekts](guide:comportement)."),
]
