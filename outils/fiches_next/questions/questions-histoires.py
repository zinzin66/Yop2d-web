# Questions « histoires et dialogues » pour Yop2D Next (fiches H-1 à H-10 de PROPOSITION_FICHES.md). Voir CONSIGNES.md.
T = {}
T["fr"] = {
 "titre_page": "Questions sur les histoires et les dialogues | Yop2D Next",
 "description": "Personnages, phrases, choix, décors, plusieurs fins, style des bulles, SMS, langues, amitié et succès : faire une histoire à choix dans Yop2D Next.",
 "h1": "Questions sur les histoires et les dialogues",
 "carte": ["Histoires et dialogues", "Personnages, choix, fins, SMS, amitié…"],
 "blocs": [
  ["p", "Tu veux raconter une histoire où le joueur fait des choix (un « visual novel ») ? Voici les réponses aux questions les plus fréquentes. Les noms en **gras** sont ceux que tu vois à l'écran."],
  ["tip", "Un mot que tu ne comprends pas ? Voir [Les mots de Yop2D](guide:glossaire)."],
  ["h2", "Comment créer les personnages d'une histoire ?", "creer-personnages"],
  ["bloc", [["ol", [
    "Bouton **{N:Ajouter}** → **{N:Outils}** → **{N:Personnages d'histoire}**, puis **{N:Nouveau personnage}**.",
    "Prends **Hana**, toute prête avec ses émotions, ou touche **{N:Créer le mien}** : écris son prénom, choisis sa couleur, sa voix (petits bips) et sa taille.",
    "Touche **{N:Ajouter une émotion}** : une image par émotion (contente, triste, fâchée…). La première sert quand aucune émotion n'est choisie.",
    "Astuce : une image « contente_cligne » (yeux fermés) et une « contente_parle » (bouche ouverte) font cligner des yeux et parler le personnage."]]]],
  ["h2", "Comment faire dire une phrase à un personnage ?", "dire-phrase"],
  ["bloc", [["ul", [
    "Nœud **{N:Dire une phrase}** : choisis **Qui parle** (un personnage, ou **{N:Narrateur (personne ne parle)}**), son **Émotion**, puis écris **La phrase**.",
    "La phrase s'écrit lettre par lettre dans la boîte de dialogue ; le joueur touche l'écran pour passer à la suite (sortie **Ensuite**). Réglage **La suite vient** : la suite peut aussi venir toute seule après quelques secondes.",
    "Écris `{score}` dans la phrase pour montrer la valeur de la variable « score ». Mode d'emploi : [Faire parler un personnage](guide:faire-parler)."]]]],
  ["h2", "Comment proposer un choix au joueur ?", "poser-choix"],
  ["bloc", [["ul", [
    "Nœud **{N:Poser un choix}** : une question (facultative) et 2 à 4 réponses en gros boutons.",
    "Chaque réponse a sa sortie (**Réponse 1**, **Réponse 2**…) : branche une suite différente sur chacune, l'histoire se sépare comme un arbre.",
    "Une réponse peut demander une condition (sinon elle est grisée ou cachée), et un minuteur peut limiter le temps pour répondre. Mode d'emploi : [Poser une question avec 2 réponses](guide:faire-question)."]]]],
  ["h2", "Comment changer le décor de l'histoire ?", "changer-decor"],
  ["bloc", [["ul", [
    "Nœud **{N:Changer le décor}** : l'image choisie remplit tout l'écran, derrière les personnages. Image vide = plus de décor.",
    "Réglage **Passage** : en fondu, d'un coup, en rond, en étoile, en rideau… Réglage **Mouvement lent du décor** : un zoom ou un glissement très lent, comme au cinéma.",
    "L'image doit être dans ton projet : bouton **{N:Ajouter}** → **{N:Fichiers}** → **{N:Importer des images}** ou **{N:Bibliothèque Yop2D Next}**."]]]],
  ["h2", "Comment faire plusieurs fins ?", "plusieurs-fins"],
  ["bloc", [["ol", [
    "**{N:Au démarrage}** → **{N:Écran titre de l'histoire}** (le titre et une image). Ta première phrase se branche sur sa sortie **{N:Nouvelle partie}**.",
    "Au bout de chaque branche de l'histoire, mets **{N:Terminer l'histoire}** et donne un nom à cette fin (« La belle fin », « La fin triste »…).",
    "À la fin, le jeu revient tout seul à l'écran titre. Le bouton **{N:Fins et galerie}** montre les fins déjà trouvées (par exemple 1 / 3) ; les autres restent cachées.",
    "Bonus : l'histoire est sauvegardée toute seule ; le bouton **{N:Continuer}** reprend la partie là où le joueur l'a laissée."]]]],
  ["h2", "Comment changer l'allure des bulles de dialogue ?", "style-dialogues"],
  ["bloc", [["ul", [
    "Bouton **{N:Ajouter}** → **{N:Outils}** → **{N:Style des dialogues}**. Tu peux aussi l'ouvrir depuis la liste **Qui parle** d'un nœud : **{N:Style des dialogues…}**.",
    "Choisis un style tout prêt : **{N:Romance}**, **{N:Moderne}**, **{N:Hologramme}**, **{N:Manga}**, **{N:Horreur}**, **{N:Médiéval}** ou **{N:Pixel}**.",
    "Règle aussi la **{N:Place de la boîte}** (**{N:En bas}**, **{N:En haut}**, sur un côté ou **{N:Grand récit}**), la vitesse des lettres, les petits bips de voix… puis touche **{N:Valider}**.",
    "Plus bas dans la même fenêtre : **{N:Mode SMS (téléphone)}** (taille, couleurs des bulles), **{N:Bandeau « Succès débloqué ! »}** (place, durée, couleur) et **{N:Écran titre de l'histoire}** (taille et couleur du titre)."]]]],
  ["h2", "Comment faire une conversation façon SMS ?", "conversation-sms"],
  ["bloc", [["ul", [
    "Nœud **{N:Mode SMS (conversation sur téléphone)}** : choisis « Activer les SMS (conversation) » et la personne qui t'écrit (son nom et sa photo s'affichent en haut du téléphone).",
    "Ensuite, chaque **{N:Dire une phrase}** devient une bulle de SMS, et les réponses de **{N:Poser un choix}** se choisissent en bas du téléphone. Le **{N:Narrateur (personne ne parle)}** écrit une petite légende au milieu (« Hier soir, 22:14 »).",
    "Pour revenir à la boîte de dialogue habituelle : le même nœud avec « Revenir à la boîte de dialogue ».",
    "L'allure du téléphone (taille du texte, couleurs des bulles) se règle dans **{N:Style des dialogues}**, partie **{N:Mode SMS (téléphone)}**."]]]],
  ["h2", "Comment écrire mon histoire en plusieurs langues ?", "histoire-langues"],
  ["bloc", [["ul", [
    "**Le plus simple** : dans **La phrase**, ajoute une ligne par langue, avec son code entre crochets (`[en] Hello!`). Voir [Écrire un texte en plusieurs langues](guide:faire-langues).",
    "**Pour une longue histoire** : bouton **{N:Ajouter}** → **{N:Outils}** → **{N:Textes et dialogues}**. Touche **{N:Nouvelle phrase}**, donne-lui un nom et écris-la dans chaque langue (bouton **{N:Langues}** pour en ajouter).",
    "Puis, dans **{N:Dire une phrase}** ou **{N:Poser un choix}**, touche **{N:Prendre dans les textes du jeu}** et choisis la phrase : **{N:La phrase suivra la langue du joueur}**."]]]],
  ["h2", "Comment compter l'amitié avec un personnage ?", "amitie"],
  ["bloc", [["ul", [
    "Nœud **{N:Amitié (cœurs)}** après une réponse gentille : choisis le personnage et le nombre de cœurs en plus (−1 pour en enlever). Un « +1 ❤ » s'envole et les cœurs s'affichent en haut à gauche.",
    "Plus tard, nœud **{N:Si l'amitié…}** : par exemple « Hana au moins 4 cœurs ». Sortie **Vrai** vers la belle fin, sortie **Faux** vers une autre.",
    "Les cœurs sont gardés avec la partie sauvegardée. Pour les cacher : décoche **{N:Cœurs d'amitié en haut à gauche}** dans **{N:Style des dialogues}**."]]]],
  ["h2", "Comment débloquer un succès ?", "succes"],
  ["bloc", [["ul", [
    "Nœud **{N:Débloquer un succès}** : écris le nom du succès, une description et un indice (si tu veux), et choisis une image (vide = une étoile). Un bandeau **{N:Succès débloqué !}** glisse en haut de l'écran.",
    "Dans le jeu publié, le bandeau ne s'affiche qu'**une seule fois** par succès. Quand tu essaies avec **{N:Jouer}**, il s'affiche à chaque fois, pour que tu le voies.",
    "La liste de tous les succès est dans **{N:Fins et galerie}** (écran titre), partie **{N:Succès}** (par exemple 1 / 4) : un succès gagné montre sa description, un succès pas encore gagné montre « ? ? ? » et son indice."]]]],
  ["tip", "Tous ces nœuds sont dans le **Blueprint**, catégorie **{N:Histoire et dialogues}**. Pour essayer une histoire toute faite, ouvre le guide « Ma première histoire » dans Yop2D Next."]
 ]
}
T["en"] = {
 "titre_page": "Questions about stories and dialogues | Yop2D Next",
 "description": "Characters, lines, choices, backgrounds, several endings, bubble style, text messages, languages, friendship and achievements: choice stories in Yop2D Next.",
 "h1": "Questions about stories and dialogues",
 "carte": ["Stories and dialogues", "Characters, choices, endings, texts, friendship…"],
 "blocs": [
  ["p", "Do you want to tell a story where the player makes choices (a \"visual novel\")? Here are the answers to the most common questions. Names in **bold** are the ones you see on the screen."],
  ["tip", "A word you don't understand? See [Yop2D words](guide:glossaire)."],
  ["h2", "How do I create the characters of a story?", "creer-personnages"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** button → **{N:Outils}** → **{N:Personnages d'histoire}**, then **{N:Nouveau personnage}**.",
    "Take **Hana**, ready to use with her emotions, or tap **{N:Créer le mien}**: write the name, choose the color, the voice (little beeps) and the size.",
    "Tap **{N:Ajouter une émotion}**: one picture per emotion (happy, sad, angry…). The first one is used when no emotion is chosen.",
    "Tip: a picture \"happy_cligne\" (eyes closed) and a picture \"happy_parle\" (mouth open) make the character blink and talk."]]]],
  ["h2", "How do I make a character say a line?", "dire-phrase"],
  ["bloc", [["ul", [
    "**{N:Dire une phrase}** node: choose **Who speaks** (a character, or **{N:Narrateur (personne ne parle)}**), the **Emotion**, then write **The line**.",
    "The line is written letter by letter in the dialogue box; the player taps the screen to go on (output **Then**). **Next comes** setting: the next part can also come by itself after a few seconds.",
    "Write `{score}` in the line to show the value of the \"score\" variable. Step by step: [Make a character talk](guide:faire-parler)."]]]],
  ["h2", "How do I give the player a choice?", "poser-choix"],
  ["bloc", [["ul", [
    "**{N:Poser un choix}** node: a question (optional) and 2 to 4 answers as big buttons.",
    "Each answer has its own output (**Answer 1**, **Answer 2**…): connect a different part of the story to each one, and the story splits like a tree.",
    "An answer can require a condition (otherwise it is greyed out or hidden), and a timer can limit the time to answer. Step by step: [Ask a question with 2 answers](guide:faire-question)."]]]],
  ["h2", "How do I change the background of the story?", "changer-decor"],
  ["bloc", [["ul", [
    "**{N:Changer le décor}** node: the chosen picture fills the whole screen, behind the characters. Empty picture = no more background.",
    "**Transition** setting: fade, at once, circle, star, curtain… **Slow background movement** setting: a very slow zoom or pan, like in a movie.",
    "The picture must be in your project: **{N:Ajouter}** button → **{N:Fichiers}** → **{N:Importer des images}** or **{N:Bibliothèque Yop2D Next}**."]]]],
  ["h2", "How do I make several endings?", "plusieurs-fins"],
  ["bloc", [["ol", [
    "**{N:Au démarrage}** → **{N:Écran titre de l'histoire}** (the title and a picture). Your first line connects to its **{N:Nouvelle partie}** output.",
    "At the end of each branch of the story, put **{N:Terminer l'histoire}** and give this ending a name (\"The happy ending\", \"The sad ending\"…).",
    "At the end, the game goes back to the title screen by itself. The **{N:Fins et galerie}** button shows the endings already found (for example 1 / 3); the others stay hidden.",
    "Bonus: the story saves itself; the **{N:Continuer}** button picks up the game where the player left it."]]]],
  ["h2", "How do I change the look of the dialogue bubbles?", "style-dialogues"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** button → **{N:Outils}** → **{N:Style des dialogues}**. You can also open it from the **Who speaks** list of a node: **{N:Style des dialogues…}**.",
    "Choose a ready-made style: **{N:Romance}**, **{N:Moderne}**, **{N:Hologramme}**, **{N:Manga}**, **{N:Horreur}**, **{N:Médiéval}** or **{N:Pixel}**.",
    "Also set the **{N:Place de la boîte}** (**{N:En bas}**, **{N:En haut}**, on one side or **{N:Grand récit}**), the speed of the letters, the little voice beeps… then tap **{N:Valider}**.",
    "Further down in the same window: **{N:Mode SMS (téléphone)}** (size, bubble colors), **{N:Bandeau « Succès débloqué ! »}** (place, duration, color) and **{N:Écran titre de l'histoire}** (title size and color)."]]]],
  ["h2", "How do I make a conversation that looks like text messages?", "conversation-sms"],
  ["bloc", [["ul", [
    "**{N:Mode SMS (conversation sur téléphone)}** node: choose \"Turn text messages on (chat)\" and the person who writes to you (their name and photo appear at the top of the phone).",
    "After that, each **{N:Dire une phrase}** becomes a text bubble, and the answers of **{N:Poser un choix}** are picked at the bottom of the phone. The **{N:Narrateur (personne ne parle)}** writes a small caption in the middle (\"Last night, 22:14\").",
    "To go back to the usual dialogue box: the same node with \"Back to the dialogue box\".",
    "The look of the phone (text size, bubble colors) is set in **{N:Style des dialogues}**, **{N:Mode SMS (téléphone)}** part."]]]],
  ["h2", "How do I write my story in several languages?", "histoire-langues"],
  ["bloc", [["ul", [
    "**The easiest way**: in **The line**, add one line per language, with its code in square brackets (`[en] Hello!`). See [Write a text in several languages](guide:faire-langues).",
    "**For a long story**: **{N:Ajouter}** button → **{N:Outils}** → **{N:Textes et dialogues}**. Tap **{N:Nouvelle phrase}**, give it a name and write it in each language (**{N:Langues}** button to add more).",
    "Then, in **{N:Dire une phrase}** or **{N:Poser un choix}**, tap **{N:Prendre dans les textes du jeu}** and choose the sentence: **{N:La phrase suivra la langue du joueur}**."]]]],
  ["h2", "How do I count friendship with a character?", "amitie"],
  ["bloc", [["ul", [
    "**{N:Amitié (cœurs)}** node after a kind answer: choose the character and the number of hearts to add (−1 to remove one). A \"+1 ❤\" flies up and the hearts show at the top left.",
    "Later, **{N:Si l'amitié…}** node: for example \"Hana at least 4 hearts\". Output **True** to the happy ending, output **False** to another one.",
    "The hearts are kept with the saved game. To hide them: untick **{N:Cœurs d'amitié en haut à gauche}** in **{N:Style des dialogues}**."]]]],
  ["h2", "How do I unlock an achievement?", "succes"],
  ["bloc", [["ul", [
    "**{N:Débloquer un succès}** node: write the name of the achievement, a description and a hint (if you want), and choose a picture (empty = a star). A **{N:Succès débloqué !}** banner slides in at the top of the screen.",
    "In the published game, the banner shows **only once** per achievement. When you try it with **{N:Jouer}**, it shows every time, so you can see it.",
    "The list of all the achievements is in **{N:Fins et galerie}** (title screen), **{N:Succès}** part (for example 1 / 4): an achievement won shows its description, one not won yet shows “? ? ?” and its hint."]]]],
  ["tip", "All these nodes are in the **Blueprint**, category **{N:Histoire et dialogues}**. To try a ready-made story, open the \"My first story\" guide in Yop2D Next."]
 ]
}
