T = {
 "titre_page": "Fragen zum Verhalten des Objekts (⚙) | Yop2D Next",
 "description": "Leiter, Plattform zum Durchspringen, Aufzug, Sachen aufsammeln, Knöpfe, Kontaktzone, Animationen, Handy kippen: das ⚙-Fenster von Yop2D Next erklärt.",
 "h1": "Fragen zum Verhalten des Objekts (⚙)",
 "carte": ["Fragen zum Verhalten (⚙)", "Leiter, Aufzug, Knöpfe, Kontaktzone…"],
 "blocs": [
  ["p", "Das Fenster **{N:⚙ Comportement de l'objet}** öffnest du im Inspektor: Tippe auf ein Objekt und dann auf diesen Knopf. Hier sind die häufigsten Fragen zu seinen Einstellungen. Welches Verhalten passt? Siehe [Welches Verhalten soll ich wählen?](guide:faire-choisir-comportement)."],
  ["tip", "Ein Wort, das du nicht verstehst? Schau in [Die Wörter von Yop2D](guide:glossaire)."],
  ["h2", "Wie baue ich eine Leiter?", "echelle"],
  ["bloc", [["ol", [
    "Leg die Leiter hin (ein Bild oder ein **{N:Carré}**). Tippe darauf und dann auf **{N:⚙ Comportement de l'objet}**: Lass **{N:Décor}** gewählt und hak **{N:Une échelle}** an, im Teil **{N:③ IL EST AUSSI… (plusieurs choix)}**.",
    "Dein Held muss eine **{N:Personnage de plateforme}** sein, mit **{N:Peut grimper aux échelles}** auf **{N:oui}** (das ist am Anfang schon so).",
    "Im Spiel: Stell den Helden vor die Leiter und drück den Joystick nach oben oder unten. Mit Knöpfen: **{N:Bouton haut}** und **{N:Bouton bas}**.",
    "Um die Leiter loszulassen: Spring, oder drück den Joystick zur Seite. Die Animation **{N:Sur l'échelle}** läuft von selbst, wenn deine Figur eine hat (ein Name mit „climb“ oder „grimpe“)."]]]],
  ["tip", "Ein Held, den Knoten steuern (**{N:Commandes}** auf **{N:Aucune}**): Stelle **{N:Peut grimper aux échelles}** auf **{N:oui}**. Wenn deine Knoten ihn die Leiter hinaufbewegen, hält er sich fest und fällt nicht herunter."],
  ["h2", "Wie baue ich eine Plattform, durch die man von unten springen kann?", "traversable-par-dessous"],
  ["bloc", [["ul", [
    "Tippe auf die Plattform → **{N:⚙ Comportement de l'objet}** → **{N:Sol / mur}** und hak dann **{N:Traversable par dessous}** an.",
    "Der Held springt von unten durch sie hindurch und landet oben drauf, wie in vielen Jump-’n’-Run-Spielen.",
    "Dieses Kästchen gibt es bei **{N:Sol / mur}** und bei **{N:Ascenseur (va et vient)}**."]]]],
  ["h2", "Wie baue ich einen Aufzug?", "ascenseur"],
  ["bloc", [["ul", [
    "Wähle **{N:Ascenseur (va et vient)}**: Die Plattform bewegt sich von selbst und trägt mit, was darauf steht. Sie startet an ihrem Platz in der Szene.",
    "**{N:Il part vers}**: **{N:Le haut}**, **{N:Le bas}**, **{N:La droite}** oder **{N:La gauche}**. **{N:Distance}**: von **{N:Courte}** bis **{N:Très longue}**. Stell auch **{N:Vitesse}** und **{N:Pause à chaque bout}** ein.",
    "**{N:Il part}**: **{N:Tout de suite}** oder **{N:Quand on monte dessus}**.",
    "**{N:Si quelqu'un est écrasé}**: **{N:Le repousse}**, **{N:Recommence la scène}** oder **{N:Retire une vie}** (dafür brauchst du eine Variable „vies“).",
    "Schritt für Schritt: [Eine bewegliche Plattform](guide:faire-plateforme-mobile)."]]]],
  ["h2", "Wie mache ich ein Objekt, das man aufsammeln kann?", "ramassable"],
  ["bloc", [["ul", [
    "Gib dem Objekt einen Tag (zum Beispiel **piece**), dann: **{N:Quand un objet touche un tag}** (dein Held, Tag **piece**) → **{N:Détruire un objet}** (**{N:L'objet impliqué (l'objet touché)}**) → **{N:Ajouter à une variable}** (der Punktestand, +1).",
    "Für ein Inventar: **{N:Ajouter à l'inventaire}** (eine Variable vom Typ **{N:Liste d'inventaire}**), dann zerstör das Objekt oder versteck es mit **{N:Visibilité}**: **{N:Si dans l'inventaire}** findet es in beiden Fällen.",
    "Ganze Beispiele: [Punkte anzeigen](guide:faire-score), [Eine Tür und ein Schlüssel](guide:faire-cle-porte)."]]]],
  ["h2", "Wie spiele ich, indem ich das Handy kippe?", "pencher-telephone"],
  ["bloc", [["ul", [
    "Eine rollende Kugel: **{N:⚙ Comportement de l'objet}** → **{N:Physique réaliste}**, **{N:Type d'objet}** auf **{N:Normal (tombe, est poussé)}**, dann hak **{N:Bille : roule quand on penche le téléphone}** an. Sie rollt, ohne zu fallen (Ansicht von oben), und prallt an **{N:Sol / mur}**-Objekten ab.",
    "Eine Figur: **{N:⚙ Comportement de l'objet}** → **{N:Personnage vu de dessus}** oder **{N:Personnage de plateforme}**, dann **{N:Commandes}** auf **{N:Incliner}**. Damit eine Plattform-Figur springt, wähle einen **{N:Bouton pour sauter}**.",
    "Für eigene Knoten: `inclinaison.x` und `inclinaison.y` gehen von -1 bis 1 (zum Beispiel **{N:À chaque image}** → **{N:Pousser un objet}** mit X hinzufügen `=inclinaison.x * 6`). Die „Null“ ist die Art, wie der Spieler das Handy beim Spielstart hält. **{N:Remettre l'inclinaison à zéro}** legt sie neu fest (zum Beispiel mit einem Knopf „Zentrieren“).",
    "Du brauchst ein echtes Handy oder Tablet: Probier es mit **{N:Jouer}** aus."]]]],
  ["h2", "Wie bewege ich den Helden mit Knöpfen statt mit dem Joystick?", "commandes-boutons"],
  ["bloc", [["ol", [
    "Leg deine Knöpfe hin: **{N:Ajouter}** → **{N:Interactifs}** → **{N:Bouton d'action}** (oder irgendein Bild). Gib ihnen klare Namen: links, rechts, springen…",
    "Tippe auf den Helden → **{N:⚙ Comportement de l'objet}** → **{N:Commandes}**: **{N:Boutons}**.",
    "Wähle für jede Zeile das Objekt: **{N:Bouton gauche}**, **{N:Bouton droite}**; für einen Helden von oben oder einen, der klettert, auch **{N:Bouton haut}** und **{N:Bouton bas}**; für einen Jump-’n’-Run-Helden **{N:Bouton pour sauter}**.",
    "Im Spiel bewegt sich der Held, solange der Finger auf dem Knopf bleibt. Mehrere Finger gleichzeitig gehen auch."]]]],
  ["h2", "Wofür ist die Kontaktzone („{N:Où il se cogne}“) da?", "zone-contact"],
  ["bloc", [["ul", [
    "Das ist der Teil des Objekts, der gegen Wände stößt und andere Objekte berührt (auch für **{N:Quand un objet touche un tag}**).",
    "**{N:Tout l'objet}**: das ganze Bild. **{N:Sur mesure}**: ein Rechteck, das du selbst einstellst, kleiner als das Bild.",
    "Wo: Teil **{N:④ ZONE DE CONTACT}**, Zeile **{N:Où il se cogne}** → **{N:Sur mesure}**, dann **{N:Largeur de la zone}**, **{N:Hauteur de la zone}**, **{N:Décalage X de la zone}**, **{N:Décalage Y de la zone}**. Du kannst auch die Griffe am Objekt ziehen.",
    "Praktisch, wenn das Bild leeren Platz drumherum, Haare oder ein Schwert hat: Der Held bleibt hängen oder wird von zu weit weg getroffen."]]]],
  ["h2", "Wie wähle ich die Animationen, die von selbst laufen?", "animations-auto"],
  ["bloc", [["ul", [
    "Für eine **{N:Personnage de plateforme}** oder eine **{N:Personnage vu de dessus}**: Teil **{N:ANIMATIONS JOUÉES TOUTES SEULES}**, Zeile **{N:Animations automatiques}** auf **{N:oui}**.",
    "Yop2D findet jede Animation an ihrem Namen: „walk“ (oder marche), „idle“ (repos), „jump“ (saut), „climb“ (grimpe), „crouch“ (accroupi). Mehrere Figuren? Fang mit dem Namen des Objekts an: „hero_walk“.",
    "Um eine andere zu wählen, tippe auf die Zeile (**{N:Immobile}**, **{N:Marche}**, **{N:En l'air}**, **{N:Sur l'échelle}**, **{N:Bas au sol}**) und dann auf die Animation. **{N:Vitesse des animations}** stellt ihr Tempo ein.",
    "Bei **{N:non}** wählst du selbst mit dem Knoten **{N:Jouer l'animation}**. Schritt für Schritt: [Animation, die der Bewegung folgt](guide:faire-animations)."]]]],
  ["h2", "Wofür ist „{N:La vitesse suit une variable (en %)}“ da?", "vitesse-variable"],
  ["bloc", [["ul", [
    "Die Geschwindigkeit des Objekts folgt einer Variable, in Prozent: 100 = die Geschwindigkeit, die du eingestellt hast, 50 = halb so schnell, 0 = es bewegt sich nicht mehr, 200 = doppelt so schnell.",
    "Wo: unter **{N:Vitesse}**, Zeile **{N:La vitesse suit une variable (en %)}** → wähle deine Variable. Leg sie vorher an (zum Beispiel **energie**, Startwert 100).",
    "Dann ändern deine Knoten die Variable: im Schlamm **{N:Modifier une variable}** energie = 50; mit einem Bonus 150. Siehe [Eine Variable anlegen und benutzen](guide:faire-variable)."]]]],
  ["h2", "Wofür ist „{N:Emporte ce qui est posé dessus}“ da?", "emporte"],
  ["bloc", [["ul", [
    "Für ein Objekt **{N:Sol / mur}**, das du selbst bewegst: Der Held, der darauf steht, fährt mit, statt stehen zu bleiben und herunterzufallen.",
    "Wo: **{N:Sol / mur}**, dann hak **{N:Emporte ce qui est posé dessus}** an.",
    "Beweg diesen Boden mit **{N:Jouer le mouvement (étapes)}** (Werkzeug **{N:Créer un mouvement}**) oder **{N:Suivre le parcours}** (Werkzeug **{N:Créer un parcours}**).",
    "Einfacher: **{N:Ascenseur (va et vient)}** bewegt sich von selbst und trägt schon mit, was darauf steht."]]]],
  ["h2", "Wie ändere ich das Verhalten während des Spiels?", "changer-en-jeu"],
  ["bloc", [["ul", [
    "Mit dem Knoten **{N:Changer le comportement}** (Kategorie **{N:Mouvements & IA}**).",
    "Er ändert **{N:Comment il bouge}** (von **{N:Décor}** bis **{N:Glissé avec le doigt}**, dazu auch **{N:Ascenseur (va et vient)}** und **{N:Physique réaliste}**), das **{N:Vitesse}**, die **{N:Hauteur de saut}** und die Leiter. **{N:(ne pas changer)}** lässt den Wert, wie er ist.",
    "Beispiel: Der Spieler zieht an einem Hebel → die Kiste wechselt zu **{N:Tombe et rebondit}** und fällt herunter.",
    "Er ändert auch die **{N:Commandes}** des Helden: **{N:Joystick}**, **{N:Boutons}** oder **{N:Aucune}** (dann steuern ihn die Knoten). Für eine Geschwindigkeit, die sich sanft ändert: **{N:La vitesse suit une variable (en %)}** (siehe oben)."]]]],
  ["h2", "Wofür sind die Richtungen da (4, Iso-Ansicht, links / rechts)?", "directions"],
  ["bloc", [["ul", [
    "Das ist eine Einstellung der **{N:Personnage vu de dessus}**, Zeile **{N:Directions}**. Der Held bewegt sich immer in alle Richtungen: Diese Wahl sagt nur, welche **Animationen** er benutzt.",
    "**{N:4 (haut bas gauche droite)}**: eine Animation pro Richtung, zum Beispiel „walk_up“, „walk_down“, „walk_left“, „walk_right“ (und „idle_up“…).",
    "**{N:Vue iso}**: für eine Karte aus Rautenfeldern. 4 schräge Richtungen („walk_ne“, „walk_nw“, „walk_se“, „walk_sw“), und er läuft langsamer nach oben oder unten, wie auf einer Raute.",
    "**{N:Gauche / droite}**: eine einzige Animation, gespiegelt, wenn er nach links läuft. Schritt für Schritt: [Ein Spiel mit Ansicht von oben](guide:faire-vue-dessus)."]]]],
  ["h2", "Wie mache ich ein Spiel für 2 Spieler mit 2 Joysticks?", "deux-joysticks"],
  ["bloc", [["ul", [
    "Setze **2 {N:Joystick}** (einen links, einen rechts) und **2 Helden**, zum Beispiel 2 **{N:Personnage vu de dessus}**.",
    "Tippe auf den 1. Joystick → Inspektor → **{N:Objet piloté}**: Wähle den 1. Helden. Mach dasselbe mit dem 2. Joystick und dem 2. Helden.",
    "Im Spiel bewegt jeder Spieler seinen Helden mit seinem Joystick. Ein Held, den kein Joystick gewählt hat, folgt dem ersten freien Joystick."]]]],
  ["tip", "Für Geschwindigkeit und Sprunghöhe siehe [Die Sprunghöhe ändern](guide:faire-hauteur-saut) und [Wo finde ich…?](guide:ou-trouver). Die Figur und ihre Steuerung: [Fragen zur Figur](guide:questions-personnage)."]
 ]
}
