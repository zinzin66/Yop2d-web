"""Guide « Les variables » (YopNext), en allemand. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Variablen in YopNext"
MENU = "Variablen"
SOUS_TITRE = "Anleitung · mit Screenshots"
DESCRIPTION = "Eine Variable in YopNext erstellen, um Punkte oder Leben zu zählen oder sich einen Namen zu merken: Variable des Spiels, der Szene oder eines Objekts, mit Screenshots."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext, ab Testversion 254. Die Screenshots sind auf Englisch."
PIED = "YopNext · Variablen"
BLOCS = [
 ('h2', "Wozu das gut ist", 'but'),
 ('p', "Eine Variable ist eine **Schachtel mit einem Namen**, die sich im Spiel einen Wert merkt: die Punkte, die Leben, den gefundenen Schlüssel, den Namen des Spielers. Knoten ändern, was darin ist."),

 ('h2', "Spiel, Szene oder Objekt?", 'portee'),
 ('ul', [
  "**{N:Jeu}**: Der Wert bleibt beim Szenenwechsel erhalten. Das ist richtig für Punkte oder Leben.",
  "**{N:Scène}**: Sie gilt nur für diese Szene und beginnt jedes Mal neu. Zum Beispiel die Münzen dieses Levels.",
  "**{N:Objet}**: Jedes Objekt hat seine eigene. Zum Beispiel „Leben“ für jeden Gegner.",
 ]),
 ('tip', "Unsicher? Nimm **{N:Jeu}**: Das geht überall."),

 ('h2', "Eine Variable erstellen", 'creer'),
 ('ol', [
  "Tippe links unter der Liste **{N:Objets de la scène}** auf **{N:Variables...}**",
  "Tippe auf **{N:+ Variable}**: Ein kleines Fenster öffnet sich.",
  "Wähle **{N:Jeu}**, **{N:Scène}** oder **{N:Objet}**. Der Knopf **{N:Objet}** ist da, wenn ein Objekt ausgewählt ist.",
  "Schreibe ihren Namen, zum Beispiel Punkte, und wähle ihre Art.",
  "**{N:Départ}**: ihr Wert, wenn das Spiel beginnt. Tippe dann auf **{N:Valider}**.",
 ]),
 ('img', 'variables_2.jpg', "Eine neue Variable mit den 5 Arten"),

 ('h2', "Die 5 Arten", 'sortes'),
 ('ul', [
  "**{N:Nombre entier}**: 0, 3, 100. Für Punkte, Leben, Münzen.",
  "**{N:Nombre à virgule}**: 1.5 oder 0.25. Für eine Geschwindigkeit, eine Dauer.",
  "**{N:Texte}**: ein Wort oder ein Satz, zum Beispiel ein Name.",
  "**{N:Oui / Non}**: Die Tür ist offen oder nicht.",
  "**{N:Liste}**: mehrere Dinge hintereinander, wie ein Inventar. Trenne sie am Start mit Kommas: Apfel, Schlüssel.",
 ]),

 ('h2', "Das Fenster {N:Variables}", 'fenetre'),
 ('img', 'variables_1.jpg', "Das Fenster {N:Variables}: die des Spiels, dann der Szene, dann des ausgewählten Objekts"),
 ('ul', [
  "Tippe auf eine Variable, um sie zu ändern. Änderst du ihren Namen, folgen die Knoten von selbst.",
  "**{N:Supprimer}** musst du zweimal antippen. YopNext sagt dir vorher, wie viele Knoten sie benutzen.",
 ]),

 ('h2', "Für ein einzelnes Objekt", 'objet'),
 ('ol', [
  "Tippe auf das Objekt in der Szene.",
  "Tippe ganz unten im Fenster **{N:Réglages}** auf **{N:+ Variable}**.",
  "Gib einen Namen und einen Startwert ein, dann tippe auf **{N:Valider}**.",
 ]),
 ('img', 'variables_3.jpg', "Vom Objekt aus geöffnet, sagt das Fenster, für wen die Variable ist"),
 ('tip', "Wenn du das Objekt kopierst, hat die Kopie dieselbe Variable mit eigenem Wert."),

 ('h2', "Sie benutzen", 'servir'),
 ('ul', [
  "**{N:Modifier variable}**: einen Wert setzen. **{N:Ajouter à variable}**: 1 Punkt dazu, mit −1 ein Leben weniger.",
  "**{N:Si variable}**: etwas nur tun, wenn zum Beispiel die Punkte über 10 sind.",
  "**{N:Variable changée}**: startet, sobald sich der Wert ändert.",
 ]),
 ('tip', "Um sie dem Spieler zu zeigen, schreibe ihren Namen in geschweiften Klammern in einen Text: `{Punkte}`. Für die eines Objekts: `{Gegner.Leben}`."),
 ('p', "Für einen schnellen Test hake **{N:Visible en jeu}** an: Name und Wert stehen dann oben auf dem Bildschirm. Das geht für Variablen des Spiels und der Szene, nicht für die eines Objekts."),

 ('h2', "Wenn es nicht klappt", 'souci'),
 ('ul', [
  "**Der Name wird abgelehnt**: Er beginnt mit einem Buchstaben, ohne Sonderzeichen. Ein Leerzeichen wird zum Unterstrich _.",
  "**Die Punkte gehen auf null zurück**, wenn du die Szene wechselst: Es ist eine Variable der Szene. Öffne sie und wähle **{N:Jeu}**.",
  "**Ein Knoten ist rot**: Seine Variable wurde gelöscht. Wähle im Knoten eine andere.",
  "**Alles beginnt neu**, wenn man das Spiel schließt: Das ist normal. Um die Werte zu behalten, nimm die Knoten **{N:Garder la partie}** und **{N:Reprendre la partie}**.",
 ]),

 ('h2', "Weiter geht's", 'plus'),
 ('p', "Um einen schönen Punktestand auf den Bildschirm zu schreiben, lies [Text](guide:texte). Für die anderen Einstellungen lies [Die Einstellungen eines Objekts](guide:objet)."),
]
