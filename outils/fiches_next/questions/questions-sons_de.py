T = {
 "titre_page": "Fragen zu Geräuschen, Musik und Video | Yop2D Next",
 "description": "Eigene Musik und Geräusche machen, die Musik stoppen oder wechseln, ein Knopf für Ton aus, lauter aus der Nähe, ein Video im Spiel: die Antworten für Yop2D Next.",
 "h1": "Fragen zu Geräuschen, Musik und Video",
 "carte": ["Geräusche, Musik und Video", "Musik und Geräusche machen, Ton aus, ein Video einfügen…"],
 "blocs": [
  ["p", "Kurze Antworten auf Fragen zu **Geräuschen**, **Musik** und **Video** in Yop2D Next. Die Namen in **Fettschrift** siehst du so auf dem Bildschirm."],
  ["tip", "Ein Wort, das du nicht verstehst? Schau in [Die Wörter von Yop2D](guide:glossaire)."],
  ["h2", "Wie mache ich meine eigene Musik?", "creer-musique"],
  ["bloc", [["ol", [
   "Tippe auf **{N:Ajouter}** → **{N:Outils}** → **{N:Créer une musique}**.",
   "Tippe auf **{N:Bloc}** (Symbol **+**): fertige Blöcke (ruhig, Action, geheimnisvoll…) für die **{N:Mélodie}**, die **{N:Accords}**, die **{N:Ligne de basse}** und das **{N:Batterie}**. Tippe auf ▶ zum Anhören, dann auf den Namen eines Blocks, um ihn zu nehmen: Er kommt in **{N:Mes blocs}** und ist schon ausgewählt.",
   "Tippe auf ein Kästchen in seiner Spur: Der Block wird dort hingelegt. Um einen anderen hinzulegen, tippe ihn in **{N:Mes blocs}** an. Tippe auf **{N:Écouter}**, um das Ergebnis zu hören.",
   "Du willst eigene Noten schreiben? **{N:Créer mon propre bloc…}** oder **{N:Modifier le bloc}**, um einen Block zu ändern (der Knopf **{N:Propose-moi une idée}** hilft dir).",
   "Tippe auf **{N:Créer le son}**: Gib ihr einen Namen, und die Musik kommt zu den Geräuschen des Projekts. Spiel sie mit dem Knoten **{N:Jouer la musique}** ab (siehe [Hintergrundmusik in Schleife](guide:faire-musique))."]]]],
  ["h2", "Wie benutze ich die fertige Musik?", "musiques-toutes-faites"],
  ["bloc", [["ul", [
   "In **{N:Créer une musique}**: Knopf **{N:Ouvrir}** → **{N:Musiques toutes faites (à modifier)…}**. Beim ersten Mal brauchst du Internet.",
   "Tippe auf ▶ zum Anhören oder auf ein Musikstück, um es zu öffnen. Ändere, was du willst, und tippe dann auf **{N:Créer le son}**.",
   "Ohne Internet: **{N:Ajouter}** → **{N:Fichiers}** → **{N:Sons et musiques}** → **{N:Bibliothèque Yop2D Next}**, Familie **{N:Musiques}**.",
   "Deine eigene Musik (.ogg, .mp3, .wav): **{N:Sons et musiques}** → **{N:Importer des sons}**."]]]],
  ["h2", "Wie stoppe oder wechsle ich die Musik?", "arreter-changer-musique"],
  ["bloc", [["ul", [
   "Zum Stoppen: Knoten **{N:Arrêter la musique}** (zum Beispiel auf dem „Spiel vorbei“-Bildschirm).",
   "Zum Wechseln: ein weiteres **{N:Jouer la musique}** mit einem anderen Musikstück. Es spielt immer nur eine Musik: Die neue ersetzt die alte.",
   "Die Musik spielt weiter, wenn du die Szene wechselst. Wenn die nächste Szene dieselbe Musik behält, füge **{N:Jouer la musique}** nicht noch einmal hinzu: Sie würde wieder von vorne anfangen.",
   "**{N:Mettre le jeu en pause}** pausiert auch die Musik; **{N:Reprendre le jeu}** lässt sie an derselben Stelle weiterspielen."]]]],
  ["h2", "Wie mache ich einen „Ton aus“-Knopf?", "bouton-son-coupe"],
  ["bloc", [["ul", [
   "Knoten **{N:Volume général}** (Kategorie **{N:Audio}**): **0** = alle Töne des Spiels verstummen, **100** = normale Lautstärke. Leg einen **{N:Interrupteur}** hin (**{N:Ajouter}** → **{N:Éléments d'interface}**) und speichere seinen Wert in einer Variablen, zum Beispiel **ton**.",
   "Knoten: **{N:Quand un élément d'interface change}** → **{N:Si une variable…}** (ton ist mindestens 1) → **{N:Volume général}** **100**; sonst → **{N:Volume général}** **0**.",
   "**{N:Volume général}** schaltet alles auf einmal stumm: Musik, Geräusche, Stimmen und Videos. Ohne Schalter: zwei Knöpfe 🔇 / 🔊 mit **{N:Au clic sur un objet}** → **{N:Volume général}** **0** (oder **100**).",
   "Anleitung Schritt für Schritt: [Ein EIN / AUS-Schalter](guide:faire-interrupteur). Für einen Optionsbildschirm: [Ein Einstellungsbildschirm](guide:faire-reglages)."]]]],
  ["h2", "Wie mache ich ein Geräusch (Laser, Sprung, Explosion)?", "creer-bruitage"],
  ["bloc", [["ol", [
   "Tippe auf **{N:Ajouter}** → **{N:Outils}** → **{N:Créer un bruitage}**.",
   "Links, **{N:Tout prêts (réglables à fond)}**: **{N:Laser}**, **{N:Saut}**, **{N:Pièce}**, **{N:Explosion}**… Tippe auf ein Geräusch: Du hörst es sofort. **{N:Au hasard}** erfindet eins.",
   "Rechts änderst du die Einstellungen (Tonhöhe, Länge, Echo…): Das Geräusch spielt nach jeder Änderung noch einmal.",
   "Tippe auf **{N:Enregistrer}** und gib ihm einen Namen: Das Geräusch kommt zu den Geräuschen des Projekts. Spiel es mit **{N:Jouer un son}** ab (siehe [Ein Geräusch bei Berührung](guide:faire-bruitage))."]]]],
  ["h2", "Wie mache ich ein Geräusch, das aus der Nähe lauter wird?", "son-plus-fort-de-pres"],
  ["bloc", [["ul", [
   "**In 3D**, ein Geräusch in Schleife (Wasserfall, Lagerfeuer): Tippe auf das Objekt, dann im Inspektor, Teil **{N:SON AUTOUR DE LUI}**, wähle bei **{N:Son en boucle}** ein Geräusch und stell **{N:S'entend jusqu'à (mètres)}** ein.",
   "**In 3D**, ein Geräusch, das einmal spielt (eine ferne Explosion, eine knarrende Tür): Knoten **{N:Jouer un son à cet endroit (3D)}**. Es ist lauter, wenn die Kamera nah ist.",
   "**In 2D** auch: Tippe auf das Objekt, dann im Inspektor, Teil **{N:Avancé (contour, écran)}** → **{N:Son en boucle}**, und stelle **{N:S'entend jusqu'à (pixels)}** ein. Der Ton ist lauter, wenn das Objekt nahe der Bildschirmmitte ist."]]]],
  ["h2", "Wie füge ich ein Video in mein Spiel ein?", "mettre-video"],
  ["bloc", [["ol", [
   "Tippe in einer 2D-Szene auf **{N:Ajouter}** → **{N:Décors}** → **{N:Vidéo}**. In einer 3D-Szene: **{N:Ajouter}** → **{N:Effets}** → **{N:Écran vidéo}** (ein stehender Bildschirm in der Szene).",
   "Tippe im Inspektor auf die Zeile **{N:Vidéo}** → **{N:Importer une vidéo de la tablette…}** (.mp4 empfohlen). Yop2D bereitet es vor: Das kann einen Moment dauern.",
   "Das Kästchen **{N:Commence toute seule au début de la scène}** ist schon angekreuzt. Du kannst auch **{N:En boucle}** oder **{N:Sans le son}** ankreuzen. Für eine Zwischensequenz ziehst du das Objekt über den ganzen Spielbildschirm.",
   "Knoten: **{N:Jouer la vidéo}**, **{N:Mettre la vidéo en pause}**, **{N:Arrêter la vidéo}**. Nach dem Intro: **{N:Quand la vidéo est finie}** → **{N:Changer de scène}**."]]]],
  ["tip", "Um Musik beim Spielstart zu spielen: [Hintergrundmusik in Schleife](guide:faire-musique). Für ein Geräusch, wenn du ein Objekt berührst: [Ein Geräusch bei Berührung](guide:faire-bruitage)."]
 ]
}
