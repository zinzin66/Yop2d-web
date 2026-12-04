# Glossar und Fehlerhilfe von Yop2D Next : Deutsch (gleiche Schlüssel wie F5["en"] in textes5.py).
F5 = dict(
 glo_t="Die Wörter von Yop2D (Glossar) | Yop2D",
 glo_d="Tag, Variable, Szene, HUD, Knoten, Ereignis… Alle Wörter von Yop2D einfach erklärt, mit einem Beispiel.",
 glo_h1="Die Wörter von Yop2D",
 glo_c=["Die Wörter von Yop2D", "Tag, Variable, Szene, HUD… einfach erklärt."],
 glo_i="Ein Wort hält dich auf? Hier sind die Wörter, die dir in Yop2D begegnen, in zwei Zeilen erklärt, mit einem Beispiel.",
 glo_h_jeu="Dein Spiel", glo_h_obj="Die Objekte", glo_h_noe="Die Knoten", glo_h_fin="Dein Spiel teilen",
 jeu=[
  "**Projekt**: dein ganzes Spiel (seine Szenen, Bilder, Töne und Knoten). Du findest es unter „Meine Projekte“.",
  "**{N:Scène}**: ein Bildschirm deines Spiels. Beispiel: ein Menü, Level 1, Level 2, ein Bildschirm „Verloren“.",
  "**{N:Scène de départ du jeu}**: die Szene, die sich beim Start des Spiels öffnet. Sie hat einen ★ in der Liste der Szenen.",
  "**HUD**: eine Szene, die **über** das Spiel gelegt wird, für alles, was immer auf dem Bildschirm bleibt: Punkte, Leben, Knöpfe. Sie wird mit **{N:ouvrir_hud}** geöffnet.",
  "**x- und y-Koordinaten**: wo ein Objekt ist. **x** geht von links nach rechts, **y** von oben nach unten (größeres y = weiter unten).",
 ],
 obj=[
  "**{N:Objet}**: alles, was du in eine Szene setzt: ein Bild, ein Text, ein Knopf, ein Joystick, eine Form…",
  "**{N:Inspecteur}**: das Feld, das die Einstellungen des ausgewählten Objekts zeigt: Name, Größe, Farbe, Bild, Tag…",
  "**Verhalten**: die Art, wie sich ein Objekt von selbst bewegt, gewählt unter **{N:comp_bouton}**. Beispiel: **{N:comp_plateforme}**, **{N:comp_sol}**, **{N:comp_patrouille}**.",
  "**Tag**: eine Familie von Objekten. Alle Münzen haben den Tag **piece**: ein einziger Knoten funktioniert für alle. Zeile **{N:Tag (famille d'objets)}** im Inspektor.",
  "**Animation**: eine Folge von Bildern, die ein Objekt lebendig macht (gehen, springen…). Die Figuren aus der **{N:Bibliothèque}** kommen mit ihren Animationen.",
  "**{N:Bibliothèque}**: die fertigen Bilder, Töne und Musikstücke von Yop2D, frei nutzbar in deinen Spielen.",
  "**Vorlage und Kopie**: ein verstecktes Objekt, das als Vorlage dient; das Spiel macht während der Partie **Kopien** davon (Schüsse, auftauchende Gegner…).",
  "**Prefab**: ein fertiges Objekt (mit seinen Bildern und Knoten), das du zu deinem Projekt hinzufügst, wie ein animierter Knopf oder eine Lebensleiste.",
 ],
 noe=[
  "**{N:Blueprint}**: der Bildschirm, auf dem du die Knoten verbindest. Er ist das „Gehirn“ der Szene.",
  "**Knoten**: ein Block, der genau eine Sache macht: „{N:jouer_son}“, „{N:detruire_objet}“, „{N:ajouter_variable}“…",
  "**Ereignis**: der Knoten, der eine Kette **startet**: „{N:NoeudEventStart}“, „{N:NoeudEventClicObjet}“, „{N:tag}“, „{N:img}“…",
  "**Kabel (verbinden)**: die Linie zwischen zwei Knoten. Der Ausgang eines Knotens geht zum Eingang des nächsten: Sie laufen in dieser Reihenfolge.",
  "**Ausgang**: ein Knoten kann mehrere Ausgänge haben. Beispiel: „{N:si_variable}“ hat **{N:si_variable>port_vrai}** und **{N:si_variable>port_faux}**.",
  "**{N:Variable}**: eine Kiste, die eine Zahl oder einen Text aufbewahrt: die Punkte, die Leben, das Geld. Sie ändert sich mit „{N:ajouter_variable}“ oder „{N:modifier_variable}“.",
  "**Formel**: ein berechneter Wert, der mit **=** beginnt. Beispiel: `=score` schreibt den Wert der Variable score, `=score + 1` zählt 1 dazu.",
  "**{N:L'objet impliqué (l'objet touché)}**: das Objekt, das gerade das Ereignis ausgelöst hat. Beispiel: die Münze, die der Held gerade berührt hat.",
 ],
 fin=[
  "**APK**: die Datei einer Android-App. Dein Spiel wird zu einer echten App zum Installieren (siehe [Die APK erstellen](guide:faire-apk)).",
  "**Webspiel (HTML)**: dein Spiel in einer einzigen Datei, die im Browser läuft (siehe [Ein Webspiel zum Teilen](guide:faire-jeu-web)).",
 ],
 glo_tip="Du suchst, wie man etwas macht? Die [Rezepte „Wie mache ich…?“](comment-faire.html) zeigen die Schritte, einen nach dem anderen.",
 dep_t="Mein Spiel funktioniert nicht: die Lösungen | Yop2D",
 dep_d="Nichts passiert, die Berührung funktioniert nicht, die Variable geht nicht auf null zurück… Die häufigsten Probleme in Yop2D und wie du sie löst.",
 dep_h1="Mein Spiel funktioniert nicht: die Lösungen",
 dep_c=["Mein Spiel funktioniert nicht", "Die häufigsten Probleme und wie du sie löst."],
 dep_i="Die Probleme, auf die Anfänger am häufigsten stoßen, und wie du sie löst. Such das, das deinem ähnelt.",
 pb=[
  ["Nichts passiert, wenn ich spiele", [
   "Jede Kette von Knoten muss **mit einem Ereignis beginnen** („{N:NoeudEventStart}“, „{N:NoeudEventClicObjet}“…). Ein einzelner Knoten, der mit nichts verbunden ist, macht nichts.",
   "Prüfe, ob du im **{N:Blueprint} der richtigen Szene** bist: Jede Szene hat ihren eigenen.",
   "Prüfe die **Kabel**: Der Ausgang des Knotens davor muss zum Eingang des nächsten gehen.",
  ]],
  ["Die Berührung zwischen zwei Objekten funktioniert nicht", [
   "Der Tag muss im Inspektor und in „{N:tag}“ **genau gleich** geschrieben sein: kein Großbuchstabe zu viel, kein Leerzeichen, kein anderer Akzent.",
   "Mehrere Tags für ein Objekt? Trenne sie mit einem **Komma**: `ennemi, danger`.",
   "Die Berührung löst nur **am Anfang** des Kontakts aus: Wenn sich beide Objekte schon beim Start berühren, passiert nichts.",
  ]],
  ["Der Text zeigt „score“ statt der Zahl", [
   "Schreib **`=score`** mit dem Zeichen **=** davor: Ohne es schreibt Yop2D das Wort einfach so hin.",
  ]],
  ["Die Variable geht beim Neustart nicht auf null zurück", [
   "„{N:recommencer_scene}“ stellt die Objekte wieder an ihren Platz, aber **nicht die Variablen des Spiels**.",
   "Füge direkt davor „{N:modifier_variable}“ hinzu, um die Variable auf ihren Startwert zurückzusetzen (siehe [Eine Lebensleiste](guide:faire-barre-vie)).",
  ]],
  ["Die Knöpfe reagieren während der Pause nicht mehr", [
   "Während der Pause reagiert die Spielszene nicht mehr. Die Knöpfe müssen in einem **HUD** sein, einer Szene, die über das Spiel gelegt wird (siehe [Ein Pausenmenü](guide:faire-pause)).",
  ]],
  ["Meine Figur fällt durch den Boden", [
   "Der Boden muss das Verhalten **{N:comp_sol}** haben (unter **{N:comp_bouton}**).",
   "Die Figur muss ein Verhalten haben, das den Boden kennt: **{N:comp_plateforme}**.",
  ]],
  ["Meine Figur bewegt sich nicht mit dem Joystick", [
   "In der Szene muss ein Objekt **{N:fa_joystick}** sein (**{N:Ajouter}** → **{N:Interactifs}** → **{N:fa_joystick}**).",
   "Die Figur muss das Verhalten **{N:comp_plateforme}** oder **{N:comp_dessus}** haben, mit der Zeile **{N:comp_commandes}** auf **{N:comp_joystick}**.",
  ]],
  ["Meine Kopien erscheinen nicht", [
   "In „{N:generer_clone}“ ist das **{N:Objet}** der Ort, an dem die Kopie erscheint, und das **{N:Objet B}** die Vorlage, die kopiert wird.",
   "Die Vorlage darf versteckt sein (**{N:Visible en jeu}** ohne Häkchen): Die Kopien sind sichtbar.",
  ]],
  ["Mein Spiel startet in der falschen Szene", [
   "Tippe in der Liste noch einmal auf die richtige Szene, dann auf **{N:Scène de départ du jeu}**: Daneben erscheint ein ★.",
  ]],
  ["Das Spiel wird langsam oder eine Aktion wiederholt sich ohne Ende", [
   "„{N:img}“ läuft etwa 60-mal pro Sekunde: Setz dort keinen Knoten hin, der Objekte erstellt oder einen Ton abspielt.",
   "Um ab und zu etwas zu tun, nimm lieber „{N:repeter}“ (siehe [Ein Timer](guide:faire-minuteur)).",
  ]],
 ],
 dep_ia="Nichts gefunden? Beschreib dein Problem einer KI mit der Anleitung [Hilfe von einer KI bekommen](guide:aide-ia), oder stell deine Frage auf Discord.",
 dep_glo="Ein Wort, das du nicht verstehst? Sieh dir [Die Wörter von Yop2D](guide:glossaire) an.",
)
