"""Guide "Create your own particle effects" for YopNext, in German."""
TITRE = "Eigene Partikeleffekte erstellen"
MENU = "Partikeleffekte"
SOUS_TITRE = "Anleitung · Feuer, Schnee, Funken, Magie … in 2D und in 3D"
DESCRIPTION = "Mit dem Partikel-Werkzeug von YopNext machst du deine eigenen Effekte, ohne etwas zu schreiben: Du startest mit einer Vorlage (Feuer, Rauch, Schnee, Explosion …), stellst sie mit Schiebereglern ein und siehst das Ergebnis sofort. Dann setzt du den Effekt in die Szene oder startest ihn mit einem Knoten. In 2D und in 3D."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext ab Testversion 247 (das Werkzeug gibt es seit Testversion 235, 3D seit Testversion 243). Die Bildschirmfotos sind auf Französisch."
PIED = "YopNext · eigene Partikeleffekte erstellen"
BLOCS = [
 ('h2', "Was sind Partikel?", 'quoi'),
 ('p', "Ein Partikeleffekt ist **ein kleines Bild, das Dutzende Male wiederholt wird**. Es bewegt sich, wird größer, wechselt die Farbe und verschwindet dann. Mit dem Bild einer Flamme, die aufsteigt, bekommst du ein Feuer. Mit einer Flocke, die fällt, Schnee. Mit einem Stern, der in alle Richtungen fliegt, einen Zauberblitz."),
 ('p', "In YopNext machst du deine Effekte in einem eigenen Werkzeug, **ohne etwas zu schreiben**: Du schiebst Regler und siehst das Ergebnis sofort."),

 ('h2', "1. Das Werkzeug öffnen", 'ouvrir'),
 ('ol', [
  "Öffne ein Projekt und tippe in der Leiste oben auf **{N:Outils}**.",
  "Tippe auf **{N:Particules...}**: Das Fenster **{N:Particules}** öffnet sich.",
 ]),
 ('img', 'particules_1.jpg', "Das Fenster {N:Particules}: links die Vorlagen, in der Mitte die Vorschau, rechts die Einstellungen"),
 ('ul', [
  "**Links** die **{N:Modèles}** und darunter **{N:Mes effets}** (die du schon gespeichert hast).",
  "**In der Mitte** die **{N:Aperçu en direct}**: Dein Effekt lebt direkt vor dir.",
  "**Rechts** die Einstellungen auf zwei Seiten: **{N:Mouvement}** und **{N:Apparence}**.",
 ]),
 ('tip', "Auf einem Handy im Hochformat liegen dieselben Teile untereinander: oben die Vorschau, darunter die Vorlagen und die Einstellungen."),

 ('h2', "2. Mit einer Vorlage starten", 'modeles'),
 ('p', "Es gibt **12 Vorlagen**. Jeder Knopf zeigt seinen Effekt **ganz klein und in Bewegung**: Du siehst, was du wählst, bevor du tippst."),
 ('ul', [
  "Effekte, **die andauern**: {N:Feu}, {N:Fumée}, {N:Étincelles}, {N:Magie}, {N:Neige}, {N:Bulles}, {N:Pluie}, {N:Cœurs}.",
  "Effekte **mit einem einzigen Stoß**: {N:Explosion}, {N:Confettis}, {N:Poussière}, {N:Étoiles}.",
 ]),
 ('p', "Tippe auf eine Vorlage: Die Vorschau zeigt sie sofort. Du kannst sie so lassen oder komplett verändern."),

 ('h2', "3. Die Bewegung einstellen", 'mouvement'),
 ('p', "Auf der Seite **{N:Mouvement}** hat jede Zeile einen Schieberegler und zwei Knöpfe, **–** und **+**, zum genauen Einstellen:"),
 ('ul', [
  "**{N:Quantité}**: wenige oder viele Partikel.",
  "**{N:Vitesse}**: Sie starten sanft oder sehr schnell.",
  "**{N:Direction}**: nach oben, nach unten, nach links, nach rechts …",
  "**{N:Étalement}**: ein enger Strahl, ein Fächer oder alle Richtungen (360°).",
  "**{N:Durée de vie}**: wie lange ein Partikel zu sehen ist.",
  "**{N:Poids}**: Die Partikel fallen herunter (wie Funken) oder steigen auf (wie Rauch).",
  "**{N:Zone de départ}**: Alle entstehen am selben Punkt oder in einem breiten Bereich (zum Beispiel für Regen über den ganzen Bildschirm).",
 ]),
 ('tip', "Unter der Vorschau: **{N:Sans arrêt}** zeigt einen Effekt, der andauert, **{N:Une salve}** zeigt einen einzigen Stoß, **{N:Rejouer}** spielt ihn noch einmal ab, und **{N:Fond}** wechselt den Hintergrund, damit du einen hellen oder einen dunklen Effekt gut siehst."),

 ('h2', "4. Das Aussehen einstellen", 'apparence'),
 ('img', 'particules_2.jpg', "Die Seite {N:Apparence}: das Bild, die Größen, die Deckkraft, die Farben"),
 ('ul', [
  "**{N:Choisir une image...}**: das Bild, das wiederholt wird (siehe nächster Schritt).",
  "**{N:Taille au départ}** und **{N:Taille à la fin}**: Eine Flamme entsteht groß und endet klein; Rauch macht es umgekehrt.",
  "**{N:Opacité}**: gut sichtbare oder fast durchsichtige Partikel.",
  "**{N:Couleur au départ}** und **{N:Couleur à la fin}**: Jedes Partikel wechselt im Lauf seines Lebens von der einen zur anderen (erst Gelb, dann Rot für ein Feuer).",
  "**{N:Lumineux}**: Die Partikel addieren sich und leuchten, ideal für Feuer und Magie. Schalte es für Rauch oder Staub aus.",
  "**{N:Tourne}**: Jedes Partikel dreht sich um sich selbst.",
  "**{N:Couleurs au hasard}**: Jedes Partikel bekommt eine andere Farbe, wie Konfetti.",
 ]),

 ('h2', "5. Das Bild der Partikel wählen", 'image'),
 ('p', "Tippe auf **{N:Choisir une image...}**. Ein Menü ganz oben sagt, woher die gezeigten Bilder kommen:"),
 ('ul', [
  "**{N:Images fournies avec YopNext (libres de droits)}**: ein paar einfache Formen und 34 Bilder, die schon in YopNext stecken.",
  "**Ein Thema eines installierten Moduls**: zum Beispiel das Modul **Partikel** (50 Bilder: Blätter, Flocken, Tropfen, Sterne, Lichtfunkeln, Herzen, Noten …), in vier Themen sortiert.",
  "**{N:Plus d'images (Modules)...}**: bringt dich zum Tab **{N:Modules}** der Startseite, um weitere zu installieren. Speichere vorher deinen Effekt.",
 ]),
 ('img', 'particules_3.jpg', "Das Bild wählen: hier das Thema „Licht“ des Moduls Partikel"),
 ('p', "Ganz unten bietet **{N:Mes images}** die Bilder deines Projekts an, und **{N:Importer...}** holt eines von deinem Gerät."),
 ('tip', "Weiße Bilder sind am praktischsten: Sie nehmen genau die Farbe an, die du wählst. Ein Bild, das schon farbig ist, behält seine Farben, gemischt mit denen des Effekts."),
 ('p', "Das gewählte Bild wird **in deinen Effekt kopiert**: Du kannst danach das Modul oder das Bild des Projekts löschen, und der Effekt funktioniert weiter."),

 ('h2', "6. Speichern und in die Szene setzen", 'enregistrer'),
 ('ol', [
  "Tippe einen Namen in das Feld oben links (zum Beispiel „Lagerfeuer“).",
  "Tippe auf **{N:Enregistrer}**: Der Effekt erscheint in **{N:Mes effets}**.",
  "Tippe auf **{N:Poser dans la scène}**: Ein Objekt **{N:Particules}** mit deinem Effekt kommt in die Szene. Schiebe es, wohin du willst.",
 ]),
 ('p', "**{N:Nouveau}** beginnt wieder mit einem frischen Effekt; **{N:Supprimer}** entfernt den gewählten Effekt aus der Liste (du musst zweimal tippen, damit nichts aus Versehen passiert)."),
 ('p', "Später, um einen Effekt zu ändern, der schon in der Szene ist: Tippe auf das Objekt in der Szene. Im Inspektor kannst du dann in der Zeile **{N:Effet}** einen anderen wählen, und **{N:Régler cet effet...}** öffnet das Werkzeug wieder mit diesem Effekt. Nach **{N:Enregistrer}** übernimmt das Objekt in der Szene die neuen Einstellungen."),

 ('h2', "7. Einen Effekt mit Knoten starten", 'noeuds'),
 ('p', "Ein Objekt in der Szene spielt seinen Effekt die ganze Zeit. Für einen Effekt, der **in einem bestimmten Moment** kommt, nimm zwei Knoten. Deine Effekte stehen in ihrer Liste, neben denen von YopNext."),
 ('ul', [
  "**{N:Particules}**: schaltet einen andauernden Effekt auf einem Objekt ein (eine Fackel, die Feuer fängt, ein Raketenmotor).",
  "**{N:Salve de particules}**: startet einen einzigen Stoß dort, wo das Objekt ist (eine Explosion, Sterne beim Einsammeln einer Münze).",
 ]),
 ('p', "Beispiel: Sterne, wenn der Held eine Münze einsammelt."),
 ('ol', [
  "Wähle im Werkzeug die Vorlage {N:Étoiles}, stelle sie ein, gib ihr einen Namen und tippe auf **{N:Enregistrer}**.",
  "Öffne die Knoten der Münze.",
  "Füge nach dem Ereignis, das startet, wenn der Held die Münze berührt, den Knoten **{N:Salve de particules}** hinzu.",
  "Wähle in den Einstellungen des Knotens deinen Effekt in der Liste.",
 ]),
 ('tip', "Ein Effekt mit einem einzigen Stoß ({N:Explosion}, {N:Confettis}, {N:Poussière}, {N:Étoiles}) passt zu **{N:Salve de particules}**. Ein andauernder Effekt ({N:Feu}, {N:Neige}, {N:Pluie} …) passt zum Objekt oder zum Knoten **{N:Particules}**."),

 ('h2', "8. Und in 3D?", 'trois-d'),
 ('p', "Es ist **dasselbe Werkzeug**. Wenn deine Szene in 3D ist, ist die Vorschau in 3D: Ziehe den Finger darüber, um **um den Effekt herumzudrehen**."),
 ('img', 'particules_4.jpg', "Dasselbe Werkzeug in einer 3D-Szene: Mit dem Finger drehst du um den Effekt herum"),
 ('p', "Auf der Seite **{N:Mouvement}** kommen zwei Einstellungen dazu:"),
 ('ul', [
  "**{N:Avant / arrière}**: Die Partikel fliegen auch nach vorn oder nach hinten, nicht mehr nur zur Seite und nach oben.",
  "Die Form des Startbereichs: **{N:Zone de départ : un disque au sol}** (für Regen oder Schnee, der auf ein Gelände fällt) oder **{N:Zone de départ : une boule}** (für eine Explosion).",
 ]),
 ('p', "Ein gespeicherter Effekt funktioniert **in beiden Welten**: Du kannst ihn in eine 2D-Szene genauso setzen wie in eine 3D-Szene."),

 ('h2', "Ein paar Tipps", 'conseils'),
 ('ul', [
  "**Bleib sparsam.** Auf einem kleinen Handy bremsen zu viele Partikel auf einmal das Spiel. Senke zuerst die **{N:Quantité}**, dann die **{N:Durée de vie}**: Oft sieht man keinen Unterschied.",
  "**Ein schönes Feuer**: {N:Lumineux} an, Gelb am Anfang, Rot am Ende, groß am Anfang, klein am Ende.",
  "**Ein schöner Rauch**: {N:Lumineux} aus, grau, klein am Anfang, groß am Ende, wenig Deckkraft.",
  "**Regen und Schnee**: eine große {N:Zone de départ}, eine Richtung nach unten, und setze den Effekt über den Bildschirm.",
  "**↶** und **↷** machen einen Schritt rückgängig oder stellen ihn wieder her, so oft du willst (ab Testversion 259).",
 ]),

 ('h2', "Noch mehr entdecken", 'plus'),
 ('p', "Deine Effekte können auch eine Geschichte schmücken: Lies [Der Novel-Modus](guide:novel). Und um eine Figur lebendig zu machen: [Animiertes Porträt](guide:portrait)."),
]
