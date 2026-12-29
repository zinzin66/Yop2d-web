TITRE = "Einen Soundeffekt für dein Spiel machen"
MENU = "Soundeffekte"
SOUS_TITRE = "Anleitung · mit Screenshots"
DESCRIPTION = "In YopNext machst du mit dem Werkzeug Soundeffekte die Töne für dein Spiel: Laser, Sprung, Münze, Explosion… Ton antippen, anhören, ändern und ins Spiel übernehmen. 29 fertige Töne und 435 echte aufgenommene Klänge."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext, ab Testversion 284."
PIED = "YopNext · das Werkzeug Soundeffekte"
BLOCS = [
 ('h2', "Ein Ton in drei Schritten", 'rapide'),
 ('ol', [
  "Tippe auf **{N:Outils}** und dann auf **{N:Bruitages...}**.",
  "Tippe in der Liste links auf einen Ton, zum Beispiel **{N:Laser}**: Du hörst ihn sofort.",
  "Gefällt er dir? Tippe auf **{N:Créer le son}** und dann auf **{N:Valider}**. Er ist in deinem Projekt.",
 ]),
 ('img', 'menus/{langue}/outils.png', "Das Menü {N:Outils}: {N:Bruitages...} steht in der Gruppe {N:Effets et sons}"),

 ('h2', "Einen Ton aussuchen", 'choisir'),
 ('img', 'bruitages/{langue}/1.png', "Links die Liste der Töne. Rechts das Bild des Tons und seine Einstellungen"),
 ('ul', [
  "Tippe auf den Namen einer Gruppe, um sie auf- oder zuzuklappen: **{N:Tirs et coups}**, **{N:Personnage}**, **{N:Gagner et perdre}**, **{N:Boutons et menus}**, **{N:Décor (bruitage)|Décor}**.",
  "**{N:Au hasard}** erfindet einen Ton. Tippe noch einmal auf denselben Knopf: Du bekommst einen anderen.",
  "**{N:Varier un peu}** behält deinen Ton, ändert ihn aber ein wenig.",
  "**{N:▶ Écouter}** spielt ihn noch einmal ab. Du kannst auch auf sein Bild tippen.",
  "**↶** und **↷** machen einen Schritt rückgängig oder stellen ihn wieder her: Beim Ausprobieren geht nichts verloren.",
 ]),
 ('tip', "Auf einem hochkant gehaltenen Handy sind die Liste und die Einstellungen nicht zusammen zu sehen: Wechsle mit **{N:Choisir}** und **{N:Régler}** zwischen beiden."),

 ('h2', "Den Ton ändern", 'regler'),
 ('p', "Zieh einen Regler und lass ihn dann los: Du hörst das Ergebnis."),
 ('ul', [
  "**{N:Quel son ?}**: woraus der Ton gemacht ist. Zum Beispiel **{N:Console (son)|Console}** für ein altes Videospiel, **{N:Souffle}** für Wind oder eine Explosion, **{N:Métal (son)|Métal}** für eine Glocke.",
  "**{N:Hauteur (bruitage)|Hauteur}**: tief oder hoch.",
  "**{N:Glissement (bruitage)|Glissement}**: Der Ton wird höher (ein Sprung) oder tiefer (ein Laser).",
  "**{N:Durée (bruitage)|Durée}**: kurz oder lang.",
  "**{N:Souffle mélangé}**: mischt Rauschen dazu, der Ton klingt rauer.",
  "**{N:Vibrato (la note tremble)}**: Der Ton zittert.",
 ]),

 ('h2', "Wo hört man ihn?", 'lieu'),
 ('p', "Unter den Reglern versetzt **{N:Où l'entend-on ?}** den Ton mit einem einzigen Tipper an einen anderen Ort: **{N:Petite pièce}**, **{N:Grotte}**, **{N:Au loin}**, **{N:Radio}**, **{N:Sous l'eau}**, **{N:Derrière un mur}**, **{N:Console rétro}** oder **{N:Robot}**. **{N:Sans effet}** nimmt alles wieder weg."),

 ('h2', "Echte aufgenommene Klänge", 'vrais'),
 ('p', "Tippe ganz unten in der Liste auf **{N:Télécharger}**: Du bekommst 435 echte Klänge (Aufprall, Schritte, Stimmen…). Internet brauchst du nur ein einziges Mal."),
 ('img', 'bruitages/{langue}/3.png', "{N:Vrais sons enregistrés} und die Knöpfe unter {N:Où l'entend-on ?}"),
 ('ul', [
  "**{N:Hauteur (demi-tons)}**: tiefer oder höher.",
  "**{N:Vitesse (bruitage)|Vitesse}**: langsamer oder schneller.",
  "**{N:Couper le début}** und **{N:Couper la fin}**: Behalte nur das gute Stück.",
 ]),
 ('tip', "Das Feld **{N:Chercher}** findet einen Ton über seinen Namen. Die echten Klänge haben englische Namen: Probiere `wood` (Holz), `metal` (Metall) oder `glass` (Glas)."),

 ('h2', "Alle Einstellungen", 'tout'),
 ('p', "Für gute Töne brauchst du sie nicht. Wenn du weitergehen willst, tippe auf **{N:Tous les réglages}** und dann auf den Namen eines Bereichs, um ihn zu öffnen."),
 ('img', 'bruitages/{langue}/2.png', "{N:Tous les réglages}: Das Wort „{N:réglé}“ zeigt die Bereiche, in denen du etwas verändert hast"),
 ('ul', [
  "**{N:Le son de départ}**: zum Beispiel **{N:Saut de note (demi-tons)}**, das kleine, höhere „Ding“ einer Münze.",
  "**{N:Le volume au fil du son}**: Der Ton setzt plötzlich oder sanft ein, er verklingt schnell oder langsam.",
  "**{N:Un 2e son mélangé}**: zwei Klänge gleichzeitig, für ein volleres Geräusch.",
  "**{N:Filtre (son)|Filtre}**: dumpfer, dünner oder wie am Telefon.",
  "**{N:Effets (son)|Effets}**: der Raum, das Echo, die Verzerrung, der Retro-Klang.",
  "**{N:Répéter (son)|Répéter}**: Der Ton wird mehrmals gespielt, wie Schritte.",
  "**{N:Pour finir}**: die Lautstärke und **{N:Jouer à l'envers}**.",
 ]),

 ('h2', "Den Ton im Spiel hören", 'jeu'),
 ('p', "Dein Ton liegt in den **{N:Assets}**, im Ordner **{N:Sons}**. Um ihn abzuspielen, nimm den Knoten **{N:Jouer un son}** und wähle deinen Ton in seiner Liste."),
 ('img', 'bases/{langue}/jouer_son.png', "Bei jedem Tipp auf den Knopf hört man den Ton"),
 ('p', "Sind Knoten neu für dich? Lies [Einen Ton abspielen](guide:bases#jouer-son)."),

 ('h2', "Einen fertigen Ton nachträglich ändern", 'modifier'),
 ('ol', [
  "Tippe auf **{N:Outils}**, dann auf **{N:Assets...}**, und öffne den Ordner **{N:Sons}**.",
  "Wähle deinen Ton und tippe auf **{N:Modifier}**. Alle seine Einstellungen sind wieder da.",
  "Ändere ihn und tippe dann auf **{N:Créer le son}** und **{N:Valider}**.",
 ]),
 ('p', "Gleicher Name: Der neue Ton ersetzt den alten, überall in deinem Spiel. Anderer Name: Du behältst beide."),
 ('tip', "Deine Töne findest du auch im Werkzeug, in der Gruppe **{N:Mes bruitages}**."),

 ('h2', "Wenn es nicht klappt", 'souci'),
 ('ul', [
  "**{N:Modifier} lehnt meinen Ton ab**: Er wurde nicht mit diesem Werkzeug gemacht. Nur Töne, die hier entstanden sind, lassen sich ändern.",
  "**Das Werkzeug sagt, dass das Modul fehlt**: Dein Ton beruht auf einem echten aufgenommenen Klang. Tippe in der Liste auf **{N:Télécharger}**. Im Spiel funktioniert der Ton auch ohne das Modul.",
  "**Ich möchte einen längeren Ton**: Ein Soundeffekt dauert höchstens 12 Sekunden. Für Musik lies [Musik](guide:musique).",
 ]),
]
