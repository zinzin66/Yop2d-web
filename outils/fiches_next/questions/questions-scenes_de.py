T = {
 "titre_page": "Fragen zu Szenen, HUD und Spielmenüs | Yop2D Next",
 "description": "HUD, Knöpfe Nochmal und Beenden, Zurück-Taste, Level-Menü, Listen, Reiter, Sterne, Anzeigen, Zeitlupe, Vibration: die Antworten für Yop2D Next, Schritt für Schritt.",
 "h1": "Fragen zu Szenen, HUD und Spielmenüs",
 "carte": ["Szenen, HUD und Menüs", "HUD, Nochmal, Beenden, Listen, Reiter, Sterne…"],
 "blocs": [
  ["p", "Die Bildschirme deines Spiels (Menüs, Level, das Ende) und die Oberflächenelemente: HUD, Knöpfe Nochmal und Beenden, Listen, Reiter, Sterne, Anzeigen… Die Namen in **Fettschrift** siehst du so in Yop2D Next."],
  ["tip", "Ein Wort, das du nicht verstehst? Schau in [Die Wörter von Yop2D](guide:glossaire)."],

  ["h2", "Was ist ein HUD?", "c-est-quoi-hud"],
  ["bloc", [["ul", [
   "Ein **HUD** ist eine **Szene, die über dem Spiel liegt**, wie eine Glasscheibe: Punktestand, Leben, Pause-Knopf, Joystick… Es hat seinen eigenen **{N:Blueprint}**.",
   "Es bewegt sich nicht mit der Kamera, bleibt offen, wenn du die Szene wechselst, und funktioniert auch, wenn das Spiel pausiert ist. Es funktioniert auch über einer 3D-Szene.",
   "So machst du eins: **{N:Nouvelle scène}** → **{N:Scène 2D}**, nenne sie **HUD**. Im Blueprint der Spielszene: **{N:Au démarrage}** → **{N:Ouvrir un HUD}** (Szene **HUD**). **{N:Fermer le HUD}** schließt es.",
   "Immer nur ein HUD: Wenn du ein anderes öffnest, wird das erste geschlossen. Ganzes Beispiel: [Ein Pausenmenü](guide:faire-pause)."]]]],

  ["h2", "Wie mache ich einen „Nochmal“-Knopf?", "bouton-rejouer"],
  ["bloc", [["ul", [
   "Füge einen Knopf hinzu (**{N:Ajouter}** → **{N:Interactifs}** → **{N:Bouton avec texte}**) mit dem Namen **nochmal**. Blueprint: **{N:Au clic sur un objet}** (Objekt **nochmal**) → **{N:Modifier une variable}** (Variable **score**, Wert **0**) → **{N:Recommencer la scène}**.",
   "**{N:Recommencer la scène}** stellt die Objekte wieder an ihren Platz, aber **nicht die Spielvariablen** (Punktestand, Leben…): Setz sie vorher selbst zurück, wie oben.",
   "In einem Pausenmenü brauchst du vorher kein **{N:Reprendre le jeu}**: **{N:Recommencer la scène}** und **{N:Changer de scène}** heben die Pause von selbst auf und stellen das Spieltempo wieder normal.",
   "Um ab dem ersten Level neu zu spielen: **{N:Changer de scène}** (Szene **Level1**) statt **{N:Recommencer la scène}**."]]]],

  ["h2", "Wie mache ich einen „Beenden“-Knopf?", "bouton-quitter"],
  ["bloc", [["ul", [
   "**{N:Au clic sur un objet}** (Objekt **beenden**) → **{N:Quitter le jeu}**. Das fertige Spiel (APK, Google Play) schließt sich.",
   "Wenn du es mit **{N:Jouer}** ausprobierst, hält es nur das Spiel an, wie der Knopf **■**: Yop2D bleibt offen.",
   "In einem **Webspiel** kann sich eine Seite nicht selbst schließen: Das Spiel startet wieder von vorne. Dort brauchst du keinen Beenden-Knopf."]]]],

  ["h2", "Wie reagiere ich auf die Zurück-Taste des Handys?", "bouton-retour-telephone"],
  ["bloc", [["ul", [
   "Wenn du nichts machst: Die Zurück-Taste **beendet das Spiel** (das fertige Spiel schließt sich).",
   "Um zu bestimmen, was passiert: das Ereignis **{N:Bouton retour pressé}** im Blueprint der Szene oder des HUD. Beispiel: **{N:Bouton retour pressé}** → **{N:Mettre le jeu en pause}**, dann zeigst du dein Pausenmenü ([Ein Pausenmenü](guide:faire-pause)).",
   "Sobald es dieses Ereignis gibt, **schließt** die Zurück-Taste das Spiel **nicht mehr**: Füge deinem Menü einen Knopf **{N:Quitter le jeu}** hinzu.",
   "Wenn ein Geschichtenfenster (Verlauf, Spielstände…) offen ist, schließt es sich zuerst. In einem Webspiel macht die Taste **Esc** auf der Tastatur dasselbe."]]]],

  ["h2", "Wie mache ich ein Level-Menü (mit Levels zum Freischalten)?", "menu-niveaux"],
  ["bloc", [["ol", [
   "Eine Szene pro Level: **Level1**, **Level2**, **Level3**. Erstelle eine Spielvariable **max_level**, die am Anfang **1** ist ([Eine Variable erstellen](guide:faire-variable)).",
   "In der Menüszene: **{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Liste qui défile}** mit dem Namen **menu**. **{N:Réglages et style…}** → **{N:Les choix (un par ligne)}**: Level1, Level2, Level3 (die genauen Namen der Szenen).",
   "Blueprint des Menüs: **{N:Au démarrage}** → **{N:Charger les variables depuis un fichier}**.",
   "**{N:Quand un élément d'interface change}** (Objekt **menu**) → **{N:Si une variable…}** (Variable **max_level**, Vergleich **ist größer als**, Wert `=menu.progression`) → Wahr: **{N:Aller à la scène (par son nom)}** (Name der Szene `=menu.texte`). Falsch: **{N:Afficher une fenêtre d'alerte}** („Noch nicht freigeschaltet!“).",
   "Am Ende von Level 1: **{N:Si une variable…}** (**max_level** ist kleiner als **2**) → Wahr: **{N:Modifier une variable}** (**max_level**, **2**) → **{N:Sauvegarder les variables dans un fichier}**. Genauso mit **3** am Ende von Level 2."]]]],
  ["tip", "`=menu.progression` ist die Nummer der angetippten Zeile (0 für die erste), `=menu.texte` ihr Text. Siehe auch [Den Punktestand nach dem Schließen behalten](guide:faire-sauvegarde)."],

  ["h2", "Wie mache ich Sterne am Ende eines Levels (★★★)?", "etoiles-fin-niveau"],
  ["bloc", [["ol", [
   "In der Endszene: **{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Étoiles}** mit dem Namen **sterne**.",
   "**{N:Réglages et style…}**: **{N:Nombre d'étoiles}** **3**, **{N:Étoiles allumées au départ}** **0**, und nimm das Häkchen bei **{N:Le joueur peut toucher les étoiles (pour noter)}** weg.",
   "Blueprint: **{N:Au démarrage}** → **{N:Définir la progression}** (Objekt **sterne**, Neuer Fortschritt `=score / 10`).",
   "Hier gilt: 10 Punkte = 1 Stern, 30 Punkte = 3 Sterne (nie mehr als die Anzahl der Sterne). Ändere die 10 für dein Spiel."]]]],

  ["h2", "Wie mache ich eine Auswahlliste (Schwierigkeit, Sprache)?", "liste-deroulante"],
  ["bloc", [["ul", [
   "**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Liste de choix}**. Im Spiel tippt der Spieler darauf: Die Liste öffnet sich groß und er wählt etwas aus.",
   "**{N:Réglages et style…}** → **{N:Les choix (un par ligne)}**: Leicht, Normal, Schwer. **{N:Choix au départ (0 = le 1er, -1 = aucun)}**: das, was am Anfang angezeigt wird.",
   "Am einfachsten: **{N:Variable qui reçoit la valeur (facultatif)}** → **{N:Nouvelle variable…}** (z. B. **mode**). Sie bekommt den gewählten Text. Um zu reagieren: **{N:Selon la valeur}** (Zu prüfender Wert `=mode`, Fall 1 **Leicht**, Fall 2 **Normal**, Fall 3 **Schwer**).",
   "Für die Sprache des Spiels: Auswahl **fr**, **en**, **es**… und die Variable **langue**: Sätze, die in mehreren Sprachen geschrieben sind, folgen dieser Wahl ([Einen Text in mehreren Sprachen schreiben](guide:faire-langues)).",
   "Um die Liste während des Spiels zu ändern: **{N:Changer les choix d'une liste}** (Auswahlmöglichkeiten durch Kommas getrennt)."]]]],

  ["h2", "Wie mache ich Reiter (Optionen / Ton / Steuerung)?", "onglets"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Onglets}**. **{N:Réglages et style…}** → **{N:Les choix (un par ligne)}**: Optionen, Ton, Steuerung.",
   "Leg ein **{N:Panneau}** pro Reiter hin (gleiche Kategorie) mit den Namen **p_optionen**, **p_ton**, **p_steuerung**.",
   "Leg deine Knöpfe und Texte in ihr Feld: In der Objektliste des linken Felds drückst du lange auf das Objekt und ziehst es dann auf das Feld (es wird sein Kind).",
   "In den **{N:Réglages et style…}** der Reiter → **{N:Le panneau de chaque onglet (un nom d'objet par ligne, dans le même ordre)}**: p_optionen, p_ton, p_steuerung.",
   "Im Spiel zeigt ein Tippen auf einen Reiter sein Feld und versteckt die anderen. Du musst keinen Knoten hinzufügen."]]]],

  ["h2", "Wie mache ich ein Kästchen zum Ankreuzen oder eine Einzelauswahl?", "case-a-cocher-choix-unique"],
  ["bloc", [["ul", [
   "**{N:Case à cocher}**: ja / nein (z. B. „Musik“). **{N:Choix unique}**: mehrere Möglichkeiten, nur eine leuchtet (Leicht / Normal / Schwer). Beide sind in **{N:Ajouter}** → **{N:Éléments d'interface}**.",
   "In **{N:Réglages et style…}**: **{N:Variable qui reçoit la valeur (facultatif)}**. Das Kästchen legt **1** (angekreuzt) oder **0** hinein; die Einzelauswahl legt den Text der Wahl hinein (geschrieben in **{N:Les choix (un par ligne)}**).",
   "Um zu reagieren: **{N:Si une variable…}** (Kästchen: ist gleich **1**), **{N:Selon la valeur}** (Einzelauswahl) oder das Ereignis **{N:Quand un élément d'interface change}**.",
   "Die Variable ändert sich, wenn der Spieler auf das Element tippt: Gib ihr denselben Startwert wie dem Element. Genauso bei einem Schalter: [Ein EIN / AUS-Schalter](guide:faire-interrupteur)."]]]],

  ["h2", "Wie mache ich eine runde Anzeige (Abklingzeit)?", "jauge-ronde"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Jauge ronde}** mit dem Namen **cooldown**. **{N:Réglages et style…}**: **{N:Valeur mini}** **0**, **{N:Valeur maxi}** **100**.",
   "Blueprint: **{N:À chaque image}** → **{N:Ajouter à une variable}** (Variable **charge**, Hinzuzufügender Wert **1**) → **{N:Définir la progression}** (Objekt **cooldown**, Neuer Fortschritt `=charge`).",
   "Beim Schießen: **{N:Au clic sur un objet}** (dein Knopf) → **{N:Si une variable…}** (**charge** ist mindestens **100**) → Wahr: schießen, dann **{N:Modifier une variable}** (**charge**, **0**).",
   "Die Anzeige geht nie über ihren Höchstwert. Für eine schnellere Abklingzeit addierst du **2** statt **1**."]]]],

  ["h2", "Wie mache ich einen Knopf grau (noch nicht verfügbar)?", "griser-bouton"],
  ["bloc", [["ul", [
   "Der Knoten **{N:Activer / désactiver un élément}**: Objekt **kaufen**, Das Element wird **{N:Désactiver (grisé)}**. **{N:Activer}** macht es wieder benutzbar, **{N:L'inverse de maintenant}** schaltet es um.",
   "Beispiel: **{N:Quand une variable change}** (**muenzen**) → **{N:Si une variable…}** (**muenzen** ist kleiner als **10**) → Wahr: ausschalten; Falsch: einschalten.",
   "Grau von Anfang an: **{N:Réglages et style…}** → **{N:Désactivé (grisé, ne réagit pas)}**. Eine **{N:Bouton avec texte}** kann auch ein eigenes Bild dafür haben: **{N:Image quand il est désactivé}**.",
   "Wenn er grau ist, reagiert er gar nicht mehr: kein Geräusch, keine Vibration, und **{N:Au clic sur un objet}** (wie die anderen Berührungs-Ereignisse) startet nicht."]]]],

  ["h2", "Wie zeige ich ein Meldungsfenster (Warnung)? Und für Ja / Nein?", "fenetre-alerte"],
  ["bloc", [["ul", [
   "Der Knoten **{N:Afficher une fenêtre d'alerte}**: ein Titel, eine Nachricht und **nur ein Knopf** (am Anfang OK, du kannst seinen Text ändern).",
   "Das Spiel pausiert, solange das Fenster angezeigt wird (eine Einstellung des Knotens). Der Rest der Kette startet, wenn der Spieler auf den Knopf tippt.",
   "Für **Ja / Nein**: **{N:Poser un choix}** (zwei Antworten, ein Weg für jede), siehe [Eine Frage mit 2 Antworten stellen](guide:faire-question). Oder dein eigenes Fenster mit zwei **{N:Bouton avec texte}** in einem HUD, wie [das Pausenmenü](guide:faire-pause)."]]]],

  ["h2", "Wie lasse ich das Handy vibrieren?", "vibrer"],
  ["bloc", [["ul", [
   "Der Knoten **{N:Vibration}**: die Dauer in Millisekunden (**100** = ein kleiner Stoß, **1000** = 1 Sekunde). Beispiel: **{N:Quand un objet touche un tag}** (**held**, **gegner**) → **{N:Vibration}** (**200**).",
   "Für ein Oberflächenelement: **{N:Réglages et style…}** → **{N:Vibration quand on le touche}**.",
   "In **{N:Menu}** → **{N:Créer le jeu}** muss das Kästchen **{N:Autoriser les vibrations du jeu}** angekreuzt bleiben (am Anfang ist es das). Ein Handy ohne Vibration macht nichts."]]]],

  ["h2", "Wie verlangsame ich die Zeit (Zeitlupe)?", "ralenti"],
  ["bloc", [["ul", [
   "Der Knoten **{N:Vitesse du jeu (ralenti)}**: **0.5** = halb so schnell, **1** = normal, **2** = doppelt so schnell.",
   "Beispiel: **{N:Vitesse du jeu (ralenti)}** (**0.3**) → **{N:Attendre}** (**1**) → **{N:Vitesse du jeu (ralenti)}** (**1**).",
   "Stell sie danach wieder auf **1**: Die Geschwindigkeit bleibt, bis du sie änderst. **{N:Changer de scène}** und **{N:Recommencer la scène}** stellen sie auch wieder auf **1**.",
   "Für einen ganz kurzen Treffer (ein Schlag, eine Explosion): **{N:Arrêt sur image (impact)}**, zum Beispiel **0.06** Sekunden. Das Spiel bekommt seine Geschwindigkeit von selbst zurück."]]]],

  ["h2", "Wie ändere ich den Startbildschirm des Spiels?", "ecran-demarrage"],
  ["bloc", [["ul", [
   "**{N:Ajouter}** → **{N:Outils}** → **{N:Écran de démarrage du jeu}**. Oder **{N:Menu}** → **{N:Créer le jeu}** → Teil **{N:Écran de démarrage du jeu}** → **{N:Créer ou modifier…}**.",
   "Du wählst: **{N:Image}** (Hintergrund, Logo), **{N:Titre et texte}**, **{N:Entrée, sortie et filtre}**, **{N:Son et durée}** (Musik), **{N:Fait avec Yop2D Next (au choix)}**. Alles wird von selbst gespeichert.",
   "Er erscheint, wenn das **fertige Spiel** startet (APK, Google Play, Webspiel), vor der ersten Szene, aber nicht mit **{N:Jouer}**: Um ihn zu sehen, gibt es den Knopf **▶ {N:Voir}**. **{N:Ne pas en avoir}** entfernt ihn.",
   "Das ist nicht der Titelbildschirm mit einem Spielen-Knopf: Dafür siehe [Ein Titelbildschirm](guide:faire-ecran-titre)."]]]],

  ["tip", "Um von einem Bildschirm zum anderen zu kommen: [Die Szene wechseln](guide:faire-changer-scene), [Ein Übergang zwischen zwei Szenen](guide:faire-transition), [Ins nächste Level kommen](guide:faire-niveau-suivant), [Ein Einstellungsbildschirm](guide:faire-reglages), [Ein Schieberegler und sein Wert](guide:faire-curseur)."]
 ]
}
