T = {
 "titre_page": "Fragen zu Effekten, Licht und Kamera | Yop2D Next",
 "description": "Rauch, Regen, Blitz, Retro-Filter, Tag und Nacht, Spuren, Zoom, eine Kamera, die im Level bleibt oder mit dem Finger scrollt: Effekte in Yop2D Next.",
 "h1": "Fragen zu Effekten, Licht und Kamera",
 "carte": ["Effekte, Licht und Kamera", "Rauch, Regen, Blitz, Filter, Zoom, Kamera…"],
 "blocs": [
  ["p", "Rauch, Regen, Blitze, Filter, Tageslicht und die Kamera: So machst du jeden Effekt in Yop2D Next. Die Namen in **fett** sind die, die du auf dem Bildschirm siehst."],
  ["tip", "Ein Wort, das du nicht verstehst? Sieh dir [Die Wörter von Yop2D](guide:glossaire) an."],
  ["h2", "Wie füge ich Rauch, Funken oder Feuer hinzu?", "particules-fumee"],
  ["bloc", [["ul", [
    "**Ein Effekt, der bleibt** (ein rauchender Schornstein, ein Lagerfeuer): Knopf **{N:Ajouter}** → **{N:Effets}** → **{N:Particules}**. Tippe im Inspektor auf die Zeile **{N:Effet}** und wähle **{N:Fumée}**, **{N:Étincelles}**, **{N:Feu}**… Das Objekt sprüht sie das ganze Spiel über.",
    "Um ihn während des Spiels an- oder auszuschalten: Knoten **{N:Allumer / éteindre les particules}**. Um viele auf einmal zu sprühen: **{N:Salve de particules}**.",
    "**Ein Effekt nur einmal** an irgendeinem Objekt (eine Explosion, Funken beim Antippen): Knoten **{N:Effet de particules}**, mit der Vorlage deiner Wahl. Sieh dir [Eine Explosion machen](guide:faire-explosion) an."]]]],
  ["h2", "Wie lasse ich es auf dem ganzen Bildschirm regnen oder schneien?", "pluie-neige"],
  ["bloc", [["ul", [
    "Knoten **{N:Ambiance (pluie, neige, nuit…)}**, zum Beispiel nach **{N:Au démarrage}**. Einstellung **Was fällt oder schwebt**: Regen, Gewitter (mit Blitzen), Schnee, Blütenblätter, Blätter, Glühwürmchen, Blasen, Nebel…",
    "Derselbe Knoten kann auch das **Licht** ändern (Nacht, Sonnenuntergang, Traum…) und die passenden Geräusche abspielen (Regen, Wind, Donner).",
    "Die Stimmung bleibt bis zum nächsten Knoten **{N:Ambiance (pluie, neige, nuit…)}**. Um sie zu entfernen: Wähle „keine (stoppen)“."]]]],
  ["h2", "Wie lasse ich den Bildschirm aufblitzen, wenn der Held getroffen wird?", "flash-touche"],
  ["bloc", [["ul", [
    "Knoten **{N:Flash de l'écran}**: Der ganze Bildschirm wird einfarbig (weiß, rot…) und verblasst dann von selbst. Stell die Farbe und die Dauer in Sekunden ein (0.3 = ein kurzer Blitz).",
    "Beispiel: **{N:Quand un objet touche un tag}** (der Held berührt einen Gegner) → **{N:Flash de l'écran}** in Rot.",
    "Für noch mehr Wirkung: **{N:Clignoter}** auf dem Helden oder **{N:Tremblement de la caméra}** (sieh dir [Den Bildschirm wackeln lassen](guide:faire-trembler) an)."]]]],
  ["h2", "Wie lege ich einen Filter (Retro, Schwarzweiß…) über das Spiel?", "filtre-ecran"],
  ["bloc", [["ul", [
    "Knoten **{N:Filtre d'écran}**: 32 „Looks“ für das ganze Spiel, zum Beispiel Schwarzweiß, Sepia, alter Film, Retro-VHS, Game Boy, Unter Wasser, Albtraum, Taschenlampe…",
    "**Dauer** 0 = der Filter bleibt, bis du ihn stoppst. Du kannst ihn auch in der nächsten Szene behalten.",
    "Um ihn sanft zu entfernen: Knoten **{N:Arrêter le filtre}**."]]]],
  ["h2", "Wie mache ich einen Tag-und-Nacht-Wechsel?", "jour-nuit"],
  ["bloc", [["ul", [
    "Knoten **{N:Cycle jour et nuit}** nach **{N:Au démarrage}**: Das Spiel geht von selbst vom Tag zum Abend, zur Nacht, zum Morgengrauen und wieder zum Tag.",
    "Du wählst die Länge eines ganzen Tages in Sekunden (60 bis 120 passt gut), den Anfangszeitpunkt und ob sich der Wechsel immer wiederholt. Länge 0 = den Wechsel stoppen.",
    "Füge Lampen mit **{N:Source de lumière (torche, lanterne…)}** hinzu; stell **Einschalten** auf „Nur wenn es dunkel ist“: Dann gehen sie nachts von selbst an. Sieh dir auch [Nacht mit einer Lampe machen](guide:faire-nuit-lampe) an."]]]],
  ["h2", "Wie mache ich eine Spur hinter einem Objekt?", "trainee"],
  ["bloc", [["ul", [
    "Knoten **{N:Traînée derrière l'objet}** auf dem Objekt: Es lässt Partikel hinter sich, wenn es sich bewegt (Vorlage **{N:Traînée}**, **{N:Feu}**, **{N:Étincelles}**…), mit der Farbe und Größe, die du willst.",
    "Setz ihn auf die Vorlage eines Schusses: Jeder Schuss hat dann seine Spur.",
    "Um sie zu entfernen: derselbe Knoten mit der Vorlage „Keiner“."]]]],
  ["h2", "Wie verhindere ich, dass die Kamera das Level verlässt?", "limites-camera"],
  ["bloc", [["ul", [
    "Knoten **{N:Limites de la caméra}**, direkt nach **{N:Fixer la caméra}**: Die Kamera folgt dem Helden, zeigt aber nie die leere Fläche hinter den Rändern.",
    "Schreib die Ränder deines Levels in Pixeln: **Minimales X** 0 (der linke Rand), **Maximales X** = die Breite des Levels (ein Bildschirm im Querformat ist 1920 Pixel breit: ein Level aus 3 Bildschirmen = 5760), dann **Minimales Y** und **Maximales Y** genauso.",
    "Alles auf 0 = keine Grenzen mehr. Sieh dir [Eine Kamera, die dem Helden folgt](guide:faire-camera) an."]]]],
  ["h2", "Wie zoome ich während des Spiels heran oder heraus?", "zoomer"],
  ["bloc", [["ul", [
    "Knoten **{N:Zoomer l'écran}**: **Zoom** 150 = anderthalbmal so groß, 100 = wieder normal. Der Zoom ist sanft, über die Dauer, die du wählst.",
    "**Mehr von der Szene sehen (herauszoomen)**: Schreib einen **Zoom** kleiner als 100. 50 = man sieht doppelt so viel von der Szene; das Minimum ist 30. Schreib keine negative Zahl (-50): sie bewirkt nichts. Das geht auch, wenn die Kamera dem Helden mit **{N:Fixer la caméra}** folgt.",
    "Einstellung **Richtung**: die Mitte, das Gesicht, links, rechts, oben oder unten.",
    "Die Knöpfe und Texte des HUD werden nicht größer."]]]],
  ["h2", "Wie scrolle ich die Kamera mit dem Finger, wie auf einer Karte?", "camera-doigt"],
  ["bloc", [["ul", [
    "Zuerst **{N:Limites de la caméra}** (die Größe deiner Karte), dann **{N:Faire défiler la caméra au doigt}**: Wenn der Spieler mit dem Finger über die Szene wischt, bewegt er die Kamera.",
    "Ein einfaches Antippen bleibt ein Antippen: Man kann immer noch einen Turm oder einen Knopf antippen. Knöpfe des HUD scrollen nie mit.",
    "Du kannst wählen, nur seitwärts oder nur nach oben und unten zu scrollen. Der Finger ersetzt **{N:Fixer la caméra}**."]]]],
  ["h2", "Wofür ist „{N:Douceur de la caméra}“?", "elasticite-camera"],
  ["bloc", [["ul", [
    "Der Knoten **{N:Douceur de la caméra}** stellt ein, wie schnell die Kamera das Objekt einholt, dem sie folgt (mit **{N:Fixer la caméra}**).",
    "**Folgegeschwindigkeit**: 1 = die Kamera klebt am Helden; 0.1 = sie folgt sanft, ein bisschen dahinter (das ist die Anfangseinstellung); 0.03 = sehr weich.",
    "Nimm ihn für ein Spiel, das sich ruhiger ansieht, oder im Gegenteil für eine Kamera, die den Helden nie loslässt."]]]],
  ["h2", "Wie gebe ich einem Objekt einen Stromschlag?", "decharge-electrique"],
  ["bloc", [["ul", [
    "Knoten **{N:Électrocution}** auf dem Objekt: Blitze knistern um es herum, es blinkt, wackelt und sprüht Funken.",
    "Stell die Farbe der Blitze ein, die Dauer in Sekunden (0 = endlos, für einen Elektrozaun) und die Stärke von 1 bis 3. Stärke 0 = stoppen.",
    "Beispiel: Der Held berührt eine Falle → **{N:Électrocution}** (1 Sekunde) → **{N:Attendre}** 1 Sekunde → **{N:Recommencer la scène}**."]]]],
  ["tip", "Alle diese Knoten sind im **Blueprint**, Kategorien **{N:Particules et lumières}**, **{N:Caméra}** und **{N:Effets d'écran et transitions}**. Oder schreib ein Wort (Regen, Blitz, Zoom…) in **{N:Rechercher un nœud…}**. Um mit einem Effekt von einer Szene zur anderen zu gehen: [Einen Übergang machen](guide:faire-transition)."]
 ]
}
