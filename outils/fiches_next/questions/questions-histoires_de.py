T = {
 "titre_page": "Fragen zu Geschichten und Dialogen | Yop2D Next",
 "description": "Figuren, Sätze, Entscheidungen, Hintergründe, mehrere Enden, Stil der Blasen, SMS, Sprachen, Freundschaft und Erfolge: Geschichten mit Wahl in Yop2D Next.",
 "h1": "Fragen zu Geschichten und Dialogen",
 "carte": ["Geschichten und Dialoge", "Figuren, Entscheidungen, Enden, Texte, Freundschaft…"],
 "blocs": [
  ["p", "Du willst eine Geschichte erzählen, in der der Spieler Entscheidungen trifft (eine „Visual Novel“)? Hier sind die Antworten auf die häufigsten Fragen. Die Namen in **fett** sind die, die du auf dem Bildschirm siehst."],
  ["tip", "Ein Wort, das du nicht verstehst? Sieh dir [Die Wörter von Yop2D](guide:glossaire) an."],
  ["h2", "Wie erstelle ich die Figuren einer Geschichte?", "creer-personnages"],
  ["bloc", [["ol", [
    "Knopf **{N:Ajouter}** → **{N:Outils}** → **{N:Personnages d'histoire}**, dann **{N:Nouveau personnage}**.",
    "Nimm **Hana**, fertig zum Benutzen, mit ihren Gefühlen, oder tippe auf **{N:Créer le mien}**: Schreib den Namen, wähle die Farbe, die Stimme (kleine Pieptöne) und die Größe.",
    "Tippe auf **{N:Ajouter une émotion}**: ein Bild pro Gefühl (froh, traurig, wütend…). Das erste wird benutzt, wenn kein Gefühl gewählt ist.",
    "Tipp: Ein Bild „happy_cligne“ (Augen zu) und ein Bild „happy_parle“ (Mund offen) lassen die Figur blinzeln und sprechen."]]]],
  ["h2", "Wie lasse ich eine Figur einen Satz sagen?", "dire-phrase"],
  ["bloc", [["ul", [
    "Knoten **{N:Dire une phrase}**: Wähle **Wer spricht** (eine Figur oder **{N:Narrateur (personne ne parle)}**), das **Gefühl** und schreib dann **Der Satz**.",
    "Der Satz wird Buchstabe für Buchstabe ins Dialogfeld geschrieben; der Spieler tippt auf den Bildschirm, um weiterzumachen (Ausgang **Danach**). Einstellung **Weiter geht es**: Der nächste Teil kann auch nach ein paar Sekunden von selbst kommen.",
    "Schreib `{score}` in den Satz, um den Wert der Variable „score“ zu zeigen. Schritt für Schritt: [Eine Figur sprechen lassen](guide:faire-parler)."]]]],
  ["h2", "Wie lasse ich den Spieler wählen?", "poser-choix"],
  ["bloc", [["ul", [
    "Knoten **{N:Poser un choix}**: eine Frage (wenn du willst) und 2 bis 4 Antworten als große Knöpfe.",
    "Jede Antwort hat ihren eigenen Ausgang (**Antwort 1**, **Antwort 2**…): Verbinde jede mit einem anderen Teil der Geschichte, und die Geschichte verzweigt sich wie ein Baum.",
    "Eine Antwort kann eine Bedingung brauchen (sonst ist sie grau oder versteckt), und ein Timer kann die Zeit zum Antworten begrenzen. Schritt für Schritt: [Eine Frage mit 2 Antworten stellen](guide:faire-question)."]]]],
  ["h2", "Wie wechsle ich den Hintergrund der Geschichte?", "changer-decor"],
  ["bloc", [["ul", [
    "Knoten **{N:Changer le décor}**: Das gewählte Bild füllt den ganzen Bildschirm, hinter den Figuren. Leeres Bild = kein Hintergrund mehr.",
    "Einstellung **Übergang**: Überblendung, sofort, Kreis, Stern, Vorhang… Einstellung **Langsame Hintergrundbewegung**: ein ganz langsamer Zoom oder Schwenk, wie im Kino.",
    "Das Bild muss in deinem Projekt sein: Knopf **{N:Ajouter}** → **{N:Fichiers}** → **{N:Importer des images}** oder **{N:Bibliothèque Yop2D Next}**."]]]],
  ["h2", "Wie mache ich mehrere Enden?", "plusieurs-fins"],
  ["bloc", [["ol", [
    "**{N:Au démarrage}** → **{N:Écran titre de l'histoire}** (der Titel und ein Bild). Dein erster Satz wird mit seinem Ausgang **{N:Nouvelle partie}** verbunden.",
    "Setz am Ende jedes Zweigs der Geschichte **{N:Terminer l'histoire}** und gib diesem Ende einen Namen („Das schöne Ende“, „Das traurige Ende“…).",
    "Am Schluss geht das Spiel von selbst zurück zum Titelbildschirm. Der Knopf **{N:Fins et galerie}** zeigt die schon gefundenen Enden (zum Beispiel 1 / 3); die anderen bleiben versteckt.",
    "Extra: Die Geschichte speichert sich von selbst; der Knopf **{N:Continuer}** macht dort weiter, wo der Spieler aufgehört hat."]]]],
  ["h2", "Wie ändere ich das Aussehen der Dialogblasen?", "style-dialogues"],
  ["bloc", [["ul", [
    "Knopf **{N:Ajouter}** → **{N:Outils}** → **{N:Style des dialogues}**. Du kannst ihn auch aus der Liste **Wer spricht** eines Knotens öffnen: **{N:Style des dialogues…}**.",
    "Wähle einen fertigen Stil: **{N:Romance}**, **{N:Moderne}**, **{N:Hologramme}**, **{N:Manga}**, **{N:Horreur}**, **{N:Médiéval}** oder **{N:Pixel}**.",
    "Stell auch die **{N:Place de la boîte}** ein (**{N:En bas}**, **{N:En haut}**, an einer Seite oder **{N:Grand récit}**), die Geschwindigkeit der Buchstaben, die kleinen Pieptöne der Stimme… und tippe dann auf **{N:Valider}**.",
    "Weiter unten im selben Fenster: **{N:Mode SMS (téléphone)}** (Größe, Farben der Blasen), **{N:Bandeau « Succès débloqué ! »}** (Platz, Dauer, Farbe) und **{N:Écran titre de l'histoire}** (Größe und Farbe des Titels)."]]]],
  ["h2", "Wie mache ich ein Gespräch, das wie SMS aussieht?", "conversation-sms"],
  ["bloc", [["ul", [
    "Knoten **{N:Mode SMS (conversation sur téléphone)}**: Wähle „SMS einschalten (Chat)“ und die Person, die dir schreibt (ihr Name und ihr Foto erscheinen oben auf dem Handy).",
    "Danach wird jedes **{N:Dire une phrase}** zu einer SMS-Blase, und die Antworten von **{N:Poser un choix}** werden unten auf dem Handy gewählt. Der **{N:Narrateur (personne ne parle)}** schreibt eine kleine Zeile in die Mitte („Gestern Abend, 22:14“).",
    "Um zum normalen Dialogfeld zurückzukehren: derselbe Knoten mit „Zurück zum Dialogfeld“.",
    "Das Aussehen des Telefons (Textgröße, Farben der Blasen) stellst du in **{N:Style des dialogues}** ein, Teil **{N:Mode SMS (téléphone)}**."]]]],
  ["h2", "Wie schreibe ich meine Geschichte in mehreren Sprachen?", "histoire-langues"],
  ["bloc", [["ul", [
    "**Am einfachsten**: Füge in **Der Satz** eine Zeile pro Sprache hinzu, mit ihrem Kürzel in eckigen Klammern (`[en] Hello!`). Sieh dir [Einen Text in mehreren Sprachen schreiben](guide:faire-langues) an.",
    "**Für eine lange Geschichte**: Knopf **{N:Ajouter}** → **{N:Outils}** → **{N:Textes et dialogues}**. Tippe auf **{N:Nouvelle phrase}**, gib ihr einen Namen und schreib sie in jeder Sprache (Knopf **{N:Langues}**, um weitere hinzuzufügen).",
    "Tippe dann in **{N:Dire une phrase}** oder **{N:Poser un choix}** auf **{N:Prendre dans les textes du jeu}** und wähle den Satz: **{N:La phrase suivra la langue du joueur}**."]]]],
  ["h2", "Wie zähle ich die Freundschaft mit einer Figur?", "amitie"],
  ["bloc", [["ul", [
    "Knoten **{N:Amitié (cœurs)}** nach einer netten Antwort: Wähle die Figur und die Zahl der Herzen, die dazukommen (−1, um eins abzuziehen). Ein „+1 ❤“ fliegt hoch, und die Herzen erscheinen oben links.",
    "Später der Knoten **{N:Si l'amitié…}**: zum Beispiel „Hana mindestens 4 Herzen“. Ausgang **Wahr** zum schönen Ende, Ausgang **Falsch** zu einem anderen.",
    "Die Herzen werden mit dem Spielstand gespeichert. Um sie zu verstecken: Nimm das Häkchen bei **{N:Cœurs d'amitié en haut à gauche}** in **{N:Style des dialogues}** weg."]]]],
  ["h2", "Wie schalte ich einen Erfolg frei?", "succes"],
  ["bloc", [["ul", [
    "Knoten **{N:Débloquer un succès}**: Schreib den Namen des Erfolgs, eine Beschreibung und einen Hinweis (wenn du willst), und wähle ein Bild (leer = ein Stern). Ein Banner **{N:Succès débloqué !}** gleitet oben auf den Bildschirm.",
    "Im veröffentlichten Spiel erscheint das Banner **nur einmal** pro Erfolg. Wenn du mit **{N:Jouer}** testest, erscheint es jedes Mal, damit du es siehst.",
    "Die Liste aller Erfolge steht in **{N:Fins et galerie}** (Titelbildschirm), Teil **{N:Succès}** (zum Beispiel 1 / 4): Ein gewonnener Erfolg zeigt seine Beschreibung, ein noch nicht gewonnener zeigt „? ? ?“ und seinen Hinweis."]]]],
  ["tip", "Alle diese Knoten sind im **Blueprint**, Kategorie **{N:Histoire et dialogues}**. Um eine fertige Geschichte auszuprobieren, öffne in Yop2D Next die Anleitung „Meine erste Geschichte“."]
 ]
}
