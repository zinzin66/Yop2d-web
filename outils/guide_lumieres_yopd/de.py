"""Guide « Régler les lumières » (YopNext), langue : de. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Lichter in 2D und 3D in YopNext einstellen"
MENU = "Lichter einstellen"
SOUS_TITRE = "Anleitung · mit Screenshots"
DESCRIPTION = "Nacht machen, eine Lampe platzieren und ihre Stärke in YopNext ändern, in 2D und 3D, im Editor oder mit Knoten, mit Bildern."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext, ab Testversion 276."
PIED = "YopNext · Lichter einstellen"
BLOCS = [
 ('h2', "In 2D: die Nacht und Objekte, die leuchten", '2d'),
 ('p', "In 2D ist am Anfang alles hell. Mach zuerst Nacht und wähle dann die Objekte, die Licht geben."),
 ('img', 'lumieres_1.jpg', "Der Held leuchtet 4 Meter weit, das Feuer 2,5 Meter"),
 ('img', 'lumieres/{langue}/nuit_2d.png', "Es wird Nacht, dann erhellt der Held seine Umgebung"),
 ('ul', [
  "**{N:Obscurité}**: `0` = heller Tag, `100` = ganz schwarz. Probiere `85`.",
  "**{N:Lumière}**: Wähle das Objekt, das leuchtet, dann die Entfernung in Metern. `2` = kleiner Schein, `8` = großes Licht, `0` = aus.",
 ]),
 ('tip', "Das Licht folgt dem Objekt. Für mehrere Lampen nimm einen Knoten **{N:Lumière}** pro Objekt. Um es im Spiel zu ändern, benutze diesen Knoten noch einmal mit einer anderen Zahl."),
 ('h2', "In 3D: eine Lampe platzieren", 'lampe'),
 ('p', "Tippe auf **{N:+ Ajouter...}** und öffne die Familie **{N:Lumières}**:"),
 ('ul', [
  "**{N:Lampe}**: Sie erhellt alles um sich herum.",
  "**{N:Torche}**: genauso, mit einer Flamme, und ihr Licht flackert ein wenig.",
  "**{N:Projecteur}**: Er leuchtet in eine Richtung. Drehe das Objekt zum Zielen. Das Menü **{N:Effet}** bietet **{N:Vers l'avant}**, **{N:Vers le bas}** oder **{N:Spectacle (tache nette, ombres)}**.",
 ]),
 ('p', "Tippe dann auf deine Lampe. Im Fenster **{N:Réglages}**:"),
 ('ul', [
  "**{N:Couleur}**: Sie bestimmt die Farbe **und die Stärke** des Lichts. Eine helle Farbe leuchtet stark, eine dunkle nur schwach.",
  "**{N:Largeur, hauteur, profondeur}**: Je größer das Objekt, desto weiter leuchtet es. Tippe auf **{N:▶  Jouer}**, um das Ergebnis gut zu sehen.",
 ]),
 ('img', 'lumieres_2.jpg', "Dieselbe Lampe mit drei Farben: `#ffffff`, `#808080` und `#303030`"),
 ('h2', "In 3D: Nacht machen", 'nuit-3d'),
 ('p', "Am hellen Tag sieht man eine Lampe kaum. Öffne **{N:Réglages de la scène}**, Reiter **{N:Ambiance}**:"),
 ('ul', [
  "**{N:Force}** (Teil **{N:Soleil}**): Mach sie kleiner. `0` = keine Sonne mehr.",
  "**{N:Lumière générale}**: Wähle eine sehr dunkle Farbe, zum Beispiel ein Nachtblau.",
 ]),
 ('h2', "In 3D: die Lampe im Spiel ändern", 'jeu'),
 ('p', "Der Knoten **{N:Changer la couleur}** ändert auch das Licht der Lampe. Hier tippt man auf die Lampe und sie leuchtet schwächer:"),
 ('img', 'lumieres/{langue}/lampe_couleur.png', "Ein Tippen macht die Lampe schwächer"),
 ('ul', [
  "`#ffffff`: volle Stärke, in Weiß.",
  "`#808080`: schwächer.",
  "`#303030`: sehr schwach.",
  "`#000000`: aus.",
 ]),
 ('tip', "Für ein warmes Licht probiere `#ffb060`, dann `#805830` für dasselbe, nur schwächer."),
 ('p', "Um das Licht in mehreren Schritten zu senken, setze einen Knoten **{N:Attendre}** zwischen zwei Farben:"),
 ('img', 'lumieres/{langue}/lampe_douce.png', "Die Lampe wird in zwei Schritten schwächer"),
 ('p', "Die Knoten **{N:Cacher}** und **{N:Montrer}** schalten die Lampe auch aus und ein, aber das Objekt verschwindet mit seinem Licht."),
 ('h2', "Eine flackernde Lampe", 'gresille'),
 ('p', "Die Lampe leuchtet zufällig mal stark, mal schwach, wie eine alte Glühbirne:"),
 ('img', 'lumieres/{langue}/gresille.png', "Zehnmal pro Sekunde entscheidet YopNext zufällig: stark oder schwach"),
 ('ul', [
  "**{N:Répéter toutes les}**: `0.1` Sekunden und `0` Mal, damit es nie aufhört. Verbinde den Ausgang **{N:chaque}**.",
  "**{N:Une chance sur 100}**: In `70` % der Fälle leuchtet die Lampe stark (Ausgang **{N:oui}**). Sonst leuchtet sie schwach (Ausgang **{N:non}**).",
  "Für eine fast kaputte Lampe nimm `40` %. Für völlige Aussetzer nimm `#000000` statt `#303030`.",
 ]),
 ('tip', "Für eine zitternde Flamme nimm das Objekt **{N:Torche}**: Es macht das von allein, ohne Knoten."),
 ('h2', "Wenn es nicht klappt", 'souci'),
 ('ul', [
  "**Die 3D-Lampe erhellt nichts**: Die Szene ist zu hell oder die Umgebung zu weit weg. Mach Nacht oder vergrößere die Lampe.",
  "**In 2D macht der Knoten {N:Lumière} nichts**: Der Knoten **{N:Obscurité}** fehlt oder steht auf `0`.",
  "**Die Lampe ist nicht stark genug**: Weiß `#ffffff` ist das Maximum. Stelle eine zweite Lampe daneben.",
  "**{N:Halo lumineux} erhellt die Umgebung nicht**: Das ist nur ein Schein, der um das Objekt gezeichnet wird.",
 ]),
 ('h2', "Weiter geht's", 'plus'),
 ('p', "Lies auch [Szeneneinstellungen](guide:scene) · [Die Grundlagen mit Knoten](guide:bases)"),
]
