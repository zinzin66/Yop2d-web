T = {
 "titre_page": "Fragen zum Editor von Yop2D Next | Yop2D Next",
 "description": "2D- oder 3D-Spiel anlegen, Inspektor, Szenen, Dateien, Ansicht, Raster, Rückgängig, Protokoll, Mein Spiel prüfen: der Editor von Yop2D Next, Frage für Frage.",
 "h1": "Fragen zum Editor von Yop2D Next",
 "carte": ["Fragen zum Editor", "Szenen, Inspektor, Ansicht, Rückgängig, Protokoll…"],
 "blocs": [
  ["p", "Wie funktioniert der Bildschirm, auf dem du dein Spiel baust? Hier sind die häufigsten Fragen, jede mit einer kurzen Antwort. Die Namen in **fett** sind die, die du auf dem Bildschirm siehst."],
  ["tip", "Ein Wort, das du nicht verstehst? Sieh dir [Die Wörter von Yop2D](guide:glossaire) an. Du suchst einen Knopf? Sieh dir [Wo finde ich…?](guide:ou-trouver) an."],

  ["h2", "Wie lege ich ein neues Spiel an (2D oder 3D)?", "nouveau-jeu"],
  ["bloc", [["ol", [
    "Tippe auf dem Startbildschirm auf **{N:Nouveau jeu}** (oder **{N:Mes projets}** → **{N:Nouveau jeu}**).",
    "Schreib den Namen deines Spiels und tippe auf **{N:Créer}**. Der Editor öffnet sich mit einer ersten, leeren **2D**-Szene.",
    "Für ein **3D**-Spiel: Im Feld **{N:RESSOURCES}** (links), Teil **{N:SCÈNES}**, tippe auf **+** → **{N:Scène 3D}**, gib ihr einen Namen und tippe auf **{N:Créer}**.",
    "Tippe auf diese 3D-Szene (sie ist schon offen) → **{N:Scène de départ du jeu}**. Danach kannst du die erste 2D-Szene löschen.",
    "Ein Spiel kann 2D-Szenen und 3D-Szenen mischen."]]]],

  ["h2", "Wofür ist der Inspektor?", "inspecteur"],
  ["bloc", [["ul", [
    "Das ist das Feld **{N:INSPECTEUR}** rechts. Tippe auf ein Objekt in der Szene: Der Inspektor zeigt **seine Einstellungen**.",
    "Oben steht sein Name (tippe darauf, um das Objekt umzubenennen). Dann **{N:⚙ Comportement de l'objet}** (wie es sich bewegt), **{N:Position et taille}**, **{N:Devant / derrière (Z)}**, **{N:Pour les nœuds (tag, parent)}**, **{N:Réglages de l'objet}** (Bild, Farbe, Text…).",
    "In einer 3D-Szene öffnet der Knopf ⚙ **{N:Scène}** oben im Inspektor die **{N:Réglages de la scène 3D…}**.",
    "Feld zu? Tippe auf den Pfeil oben rechts auf dem Bildschirm. Auf einem kleinen Handy ist immer nur ein Feld auf einmal offen."]]]],

  ["h2", "Wofür ist die Liste der Objekte der Szene?", "liste-objets"],
  ["bloc", [["ul", [
    "Im Feld **{N:RESSOURCES}** (links) zeigt der Teil „OBJEKTE VON“ mit dem Namen deiner Szene **alle Objekte** der Szene, auch die, die hinter anderen versteckt sind. Das vorderste steht ganz oben.",
    "Tippe auf einen Namen, um das Objekt zu **wählen**: Seine Einstellungen öffnen sich im Inspektor. Ab 6 Objekten findet **{N:Filtrer les objets}** ein Objekt über seinen Namen.",
    "Rechts neben jedem Objekt: das **Auge** (**{N:Visible en jeu}**) und das **Schloss** (**{N:Verrouillé (ne bouge pas au doigt)}**).",
    "**Lange tippen** auf ein Objekt und es dann auf ein anderes ziehen: Es wird sein **Kind** (es folgt ihm überallhin). Ins Leere fallen lassen: Es hat keinen Elternteil mehr.",
    "Das **+** in der Titelleiste öffnet das Fenster **{N:Ajouter}**, um eins hinzuzufügen."]]]],

  ["h2", "Wie füge ich eine Szene hinzu, benenne sie um, kopiere oder lösche sie?", "scenes"],
  ["bloc", [["ul", [
    "Feld **{N:RESSOURCES}** (links), Teil **{N:SCÈNES}**.",
    "**Hinzufügen**: das **+** der Titelleiste → **{N:Scène 2D}** oder **{N:Scène 3D}** → ein Name → **{N:Créer}**.",
    "Eine andere Szene **öffnen**: Tippe auf ihren Namen.",
    "Tippe auf die Szene, die **schon offen** ist, für ihr Menü: **{N:Renommer la scène}**, **{N:Dupliquer la scène}**, **{N:Scène de départ du jeu}**, **{N:Supprimer la scène}**. Die Knoten, die die Szene nennen, übernehmen ihren neuen Namen.",
    "Achtung: Wenn du eine Szene löschst, sind auch ihre Objekte weg, und **{N:Annuler|geste}** holt sie nicht zurück. Um im Spiel von einer Szene zur anderen zu gehen: [Die Szene wechseln](guide:faire-changer-scene)."]]]],

  ["h2", "Wie wähle ich die Szene, mit der das Spiel beginnt?", "scene-depart"],
  ["bloc", [["ul", [
    "Öffne die Szene, die du willst, und tippe dann noch einmal im Teil **{N:SCÈNES}** auf sie → **{N:Scène de départ du jeu}**. Sie rutscht ganz nach oben in die Liste, mit einem ★.",
    "Das fertige Spiel (APK, Web-Spiel) beginnt mit dieser Szene.",
    "**{N:Jouer}** im Editor startet die **offene** Szene, damit du sie sofort ausprobieren kannst."]]]],

  ["h2", "Wofür ist der Teil „DATEIEN“?", "fichiers"],
  ["bloc", [["ul", [
    "Ganz unten im Feld **{N:RESSOURCES}**: **alles, was dein Projekt enthält** (Bilder, Töne, Schriften, Animationen, Videos, Bewegungen, Titel, Texte…), nach Art sortiert, mit **{N:Chercher un fichier…}**.",
    "**{N:Importer (tout)}** fügt deine eigenen Dateien hinzu und sortiert sie von selbst. **+ {N:Dossier}** legt einen Ordner für Bilder oder Töne an.",
    "Tippe auf ein Bild: **{N:Poser dans la scène}**, **{N:Retoucher}**, **{N:Renommer}**, **{N:Remplacer}**, **{N:Découper en animations}**, **{N:Supprimer}**. Tippe auf einen Ton, um ihn anzuhören.",
    "**Lange tippen** auf eine Datei: **{N:Renommer}**, **{N:Supprimer}** und bei einem Bild, einem Ton oder einer Schrift **{N:Déplacer vers…}** (in einen Ordner). Die Objekte und Knoten, die sie benutzen, ziehen mit."]]]],

  ["h2", "Wie zoome ich und bewege mich in der Szene?", "zoom-deplacer"],
  ["bloc", [["ul", [
    "**In 2D**: Zieh einen Finger über eine leere Stelle, um die Ansicht zu verschieben; spreize oder schließe **zwei Finger**, um zu zoomen.",
    "**In 3D**: Ein Finger auf einer leeren Stelle **dreht** dich um die Szene; **zwei Finger** zoomen und verschieben die Ansicht.",
    "Verirrt? **{N:Vue}** → **{N:Recentrer sur l'écran du jeu}** (in 3D: **{N:Recentrer sur les objets}**). In **{N:Vue}** gibt es auch **{N:Zoom +}** und **{N:Zoom −}**.",
    "Im **{N:Blueprint}**: auch mit zwei Fingern, und der Knopf **{N:Tout voir}** zeigt alle Knoten."]]]],

  ["h2", "Wofür ist der Knopf „Ansicht“?", "bouton-vue"],
  ["bloc", [["ul", [
    "Er stellt ein, was **du** im Editor siehst (nicht das Spiel): **{N:Grille aimantée}**, **{N:Recentrer sur l'écran du jeu}**, **{N:Zoom +}**, **{N:Zoom −}**.",
    "In 3D: **{N:Recentrer sur les objets}**, **{N:Utiliser cette vue pour le jeu}** (das Spiel beginnt mit dieser Ansicht, wenn es keinen Helden gibt, dem die Kamera folgt) und **{N:Réglages de la scène 3D…}** (Sonne, Himmel, Nebel, Qualität…).",
    "In 2D zeigen die gestrichelten Linien den Spielbildschirm: das, was der Spieler sehen wird."]]]],

  ["h2", "Wofür ist „Am Raster ausrichten“?", "grille-aimantee"],
  ["bloc", [["ul", [
    "**{N:Vue}** → **{N:Grille aimantée}**: Ein Raster erscheint, und wenn du ein Objekt ziehst, **rastet** es an den Linien ein. Praktisch, um Plattformen oder Wände in eine Reihe zu bringen.",
    "Den Abstand zwischen den Linien stellst du unter **{N:Menu}** → **{N:Réglages du jeu}** → **{N:Taille de la grille}** ein (von 10 bis 200).",
    "Tippe noch einmal auf **{N:Grille aimantée}**, um es wieder auszuschalten."]]]],

  ["h2", "Wie mache ich einen Fehler rückgängig?", "annuler"],
  ["bloc", [["ul", [
    "Der Knopf **{N:Annuler|geste}** oben im Editor; **{N:Refaire}** holt zurück, was du gerade rückgängig gemacht hast. Der **{N:Blueprint}** hat auch eigene Knöpfe **{N:Annuler|geste}** und **{N:Refaire}**.",
    "Yop2D merkt sich die **letzten 60 Änderungen**, solange du in derselben Szene bleibst. Wenn du die Szene wechselst oder in den **{N:Blueprint}** gehst, fängt die Liste wieder bei null an.",
    "**{N:Annuler|geste}** holt keine gelöschte Szene zurück."]]]],

  ["h2", "Wie klebe ich einen Notizzettel in meine Szene?", "post-it"],
  ["bloc", [["ul", [
    "In einer 2D-Szene: **{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Note}**. Schreib deinen Text im Inspektor (**{N:Texte}**).",
    "Die Notiz ist **nur im Editor sichtbar**: Der Spieler sieht sie nie. Super, um dir selbst etwas zu merken („hier eine Tür hinsetzen“).",
    "Im **{N:Blueprint}** setzt der Knopf **{N:Post-it}** eine Notiz zwischen die Knoten, und **{N:Cadre}** zeichnet einen Rahmen um eine Gruppe von Knoten."]]]],

  ["h2", "Wofür ist „Mein Spiel prüfen“?", "verifier-mon-jeu"],
  ["bloc", [["ul", [
    "**{N:Menu}** → **{N:Vérifier mon jeu}** (oder der Knopf **{N:Vérifier}** im **{N:Blueprint}**): Yop2D liest dein ganzes Spiel, ohne etwas zu ändern, und sucht nach häufigen Fehlern.",
    "**{N:À CORRIGER}**: was einen Knoten am Funktionieren hindert (kein Objekt gewählt, eine Variable, die es nicht gibt, ein Knoten, der mit nichts verbunden ist, eine fehlende Datei…).",
    "**{N:CONSEILS}**: was oft fehlt (eine Zone, die nie benutzt wird, keine Musik…).",
    "**{N:Voir le nœud}** oder **{N:Voir l'objet}** bringt dich direkt zum Problem. Sieh dir auch [Mein Spiel funktioniert nicht](guide:depannage) an."]]]],

  ["h2", "Wofür ist das „Protokoll“?", "journal"],
  ["bloc", [["ul", [
    "Es schreibt mit Uhrzeit die **Meldungen deines Spiels** und die **Probleme der Knoten** während **{N:Jouer}** auf: So verstehst du, was nicht funktioniert.",
    "Zum Öffnen: der Knopf **{N:Journal}** oben rechts während des Spiels, oder **{N:Menu}** → **{N:Journal}**.",
    "Der Knoten **{N:Noter dans le journal (pour déboguer)}** schreibt hinein, was du willst (zum Beispiel den Wert des Punktestands): So siehst du, ob ein Teil deiner Knoten wirklich gelaufen ist.",
    "**{N:Copier}** kopiert alles (um es auf Discord oder einer KI zu zeigen); **{N:Effacer}** leert das Protokoll. Der Spieler deines Spiels sieht es nie."]]]],

  ["h2", "Wofür ist „Eine KI fragen“?", "demander-ia"],
  ["bloc", [["ol", [
    "**{N:Menu}** → **{N:Demander à une IA}** (oder im **{N:Blueprint}**: **{N:Aide}** → **{N:Demander à une IA}**).",
    "Wähle deine KI (ChatGPT, Gemini, Claude…).",
    "Tippe auf **{N:Message pour l'IA}**: Yop2D kopiert eine Nachricht, die der KI Yop2D erklärt. Vom Blueprint aus kopiert **{N:Mes nœuds}** auch deine Knoten.",
    "Füge die Nachricht in die KI ein und schreib dann, was du machen willst und was stattdessen passiert.",
    "Yop2D schickt nichts von selbst: Du bist es, der den Text einfügt."]]]],

  ["tip", "Deine Frage ist nicht dabei? Sieh dir [Wo finde ich…?](guide:ou-trouver), [Was ist der Unterschied zwischen…?](guide:differences) und [Mein Spiel funktioniert nicht](guide:depannage) an."]
 ]
}
