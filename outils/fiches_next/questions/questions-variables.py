# Questions « variables, textes et données » pour Yop2D Next (fiches V-4 à V-18 de PROPOSITION_FICHES.md). Voir CONSIGNES.md.
# V-1, V-3 : fiche faire-variable ; V-2, V-19 : page differences.
T = {}
T["fr"] = {
 "titre_page": "Questions sur les variables, les textes et les données | Yop2D Next",
 "description": "Hasard, inventaire, boutique, meilleur score, nouvelle partie, prénom du joueur, police, joli titre, dialogues : les réponses courtes de Yop2D Next.",
 "h1": "Questions sur les variables, les textes et les données",
 "carte": ["Variables, textes et données", "Hasard, inventaire, boutique, record, polices…"],
 "blocs": [
  ["p", "Les questions qu'on pose le plus sur les variables (score, vies, argent…), les textes et les sauvegardes. Les noms en **gras** sont ceux que tu vois à l'écran."],
  ["tip", "Un mot que tu ne comprends pas ? Voir [Les mots de Yop2D](guide:glossaire). Pour commencer : [Créer et utiliser une variable](guide:faire-variable)."],

  ["h2", "Comment empêcher une variable de dépasser une limite ?", "variable-limite"],
  ["bloc", [["ul", [
   "Nœud **{N:Garder une variable entre deux valeurs}** (catégorie **{N:Variables & Inventaire}**) : choisis la **{N:Variable}**, puis le **Minimum** et le **Maximum**. Exemple : la vie reste entre 0 et 100.",
   "Il agit **au moment où il passe** : branche-le juste après chaque **{N:Ajouter à une variable}** qui change cette variable.",
   "Pour un compteur qui repart à 0 (un chiffre de cadenas), **{N:Ajouter à une variable}** a aussi le réglage **Revenir à 0 après**."]]]],

  ["h2", "Comment tirer un nombre au hasard ?", "nombre-hasard"],
  ["bloc", [["ul", [
   "Nœud **{N:Nombre aléatoire}** : il met un nombre au hasard dans la **{N:Variable}** choisie. Le réglage **Entre (min, max)** contient `random(1, 6)` (un dé) : change les deux nombres, par exemple `random(1, 100)`. Le premier et le dernier nombre peuvent sortir.",
   "Dans n'importe quelle formule : `=random(1, 6)` (par exemple dans **{N:Modifier une variable}**, ou pour une position X au hasard).",
   "**{N:Nombre au hasard}** est différent : c'est un nœud vert (catégorie **{N:Valeurs (fils verts)}**) qui ne range rien. On le branche sur le réglage d'un autre nœud avec le bouton 🔗 ; il tire un nouveau nombre à chaque fois."]]]],

  ["h2", "Comment faire un inventaire ?", "inventaire"],
  ["bloc", [["ol", [
   "Crée une variable du jeu (**{N:VARIABLES DU JEU}** → **{N:Nouvelle variable}**), par exemple **sac**, de type **{N:Liste d'inventaire}**.",
   "Quand le héros touche un objet : **{N:Quand un objet touche un tag}** → **{N:Ajouter à l'inventaire}** (Objet **{N:L'objet impliqué (l'objet touché)}**, Variable **sac**). Le nom de l'objet entre dans le sac, une seule fois.",
   "Pour tester : **{N:Si dans l'inventaire}** (sorties **Vrai** / **Faux**). Pour enlever : **{N:Retirer de l'inventaire}**.",
   "Pour le montrer : **{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Grille d'inventaire}**, puis **{N:Réglages et style…}** → **{N:Ou les choix d'une variable liste (inventaire), lue pendant le jeu}** : choisis **sac**. Chaque case montre l'image du projet qui porte le nom de l'objet, sinon son nom."]]]],
  ["tip", "Ces nœuds lisent le **nom** de l'objet choisi : il doit encore être dans la scène. Après l'avoir ramassé, cache-le (**{N:Visibilité}** : non) au lieu de le détruire. Un exemple complet : [Une clé qui ouvre une porte](guide:faire-cle-porte)."],

  ["h2", "Comment combiner deux objets (bâton + chiffon = torche) ?", "combiner-objets"],
  ["bloc", [["ul", [
   "Nœud **{N:Combiner deux objets}** : **Objet A**, **Objet B** et **Nom de l'objet résultat** (par exemple **torche**). A et B disparaissent ; une copie de la torche apparaît à la place de A.",
   "L'objet résultat doit exister dans la scène, sinon rien ne change : pose une torche et décoche **{N:Visible en jeu}** dans l'Inspecteur. La copie, elle, est visible.",
   "Pour deux objets **du sac** : deux **{N:Retirer de l'inventaire}** (bâton, chiffon), puis **{N:Ajouter à l'inventaire}** avec la torche cachée."]]]],

  ["h2", "Comment faire réagir le jeu quand une variable change ?", "quand-variable-change"],
  ["bloc", [["ul", [
   "Événement **{N:Quand une variable change}** : choisis la variable. Il se lance à chaque changement, d'où qu'il vienne. Exemple : quand **vie** change → **{N:Modifier un texte}** `=vie`, puis tester si la vie est à 0.",
   "Il ne se lance pas au démarrage du jeu, seulement quand la valeur change.",
   "Il marche avec les **{N:VARIABLES DU JEU}**, pas avec les variables d'un objet."]]]],

  ["h2", "Comment faire une boutique (acheter avec des pièces) ?", "boutique"],
  ["bloc", [["ol", [
   "Une variable du jeu **pieces** (**{N:Nombre entier}**) et un bouton **Acheter** (**{N:Ajouter}** → **{N:Interactifs}** → **{N:Bouton avec texte}**).",
   "**{N:Au clic sur un objet}** (le bouton) → **{N:Si une variable…}** : **pieces**, **est au moins**, Valeur **10** (le prix).",
   "Sortie **Vrai** → **{N:Ajouter à une variable}** : **pieces**, **-10** → **{N:Ajouter à l'inventaire}** (l'épée, cachée dans la scène) → **{N:Modifier un texte}** `=pieces`.",
   "Sortie **Faux** → **{N:Petit message en bas de l'écran}** pour dire qu'il manque des pièces."]]]],
  ["tip", "Beaucoup d'articles ? Range les prix dans un tableau : voir [Faire une liste de produits](guide:faire-tableau-produits)."],

  ["h2", "Comment utiliser un tableau de données dans une formule ?", "tableau-formule"],
  ["bloc", [["ul", [
   "Écris `=tableau(\"Monstres\", \"Orc\", \"Vie\")` : le nom du tableau, puis la ligne, puis la colonne, entre guillemets. Les majuscules et les accents ne comptent pas ; si la case n'existe pas, le résultat est 0.",
   "Ça marche dans tous les réglages qui acceptent une formule (**{N:Modifier une variable}**, **{N:Modifier un texte}**, **{N:Condition}**…). La ligne peut venir d'une variable, sans guillemets : `=tableau(\"Monstres\", ligne_tableau, \"Vie\")`.",
   "Pour donner d'un coup toutes les colonnes à un objet : **{N:Donner les valeurs d'une ligne (tableau)}**. Mode d'emploi : [Faire une liste de produits](guide:faire-tableau-produits).",
   "Ensuite, chaque colonne est une variable de l'objet : pour la changer, **{N:Ajouter à une variable}** ou **{N:Modifier une variable}** la proposent dans le groupe **{N:Variables des objets (colonnes des tableaux…)}**. Pas besoin de créer une variable du jeu du même nom."]]]],

  ["h2", "Comment écrire les dialogues de mon jeu ?", "ecrire-dialogues"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** → **{N:Outils}** → **{N:Textes et dialogues}**, puis **{N:Ouvrir}**.",
   "**{N:Nouvelle phrase}**, puis donne-lui un **{N:Nom de la phrase (pour les nœuds)}** : **intro.bonjour** range la phrase dans le groupe **intro**.",
   "Écris la phrase dans chaque langue (bouton **{N:Langues}** pour choisir celles qui sont montrées). **{N:Aperçu dans le jeu}** montre la boîte de dialogue.",
   "Dans le **{N:Blueprint}** : **{N:Afficher un dialogue}** écrit la phrase dans un objet texte ; dans **{N:Dire une phrase}**, touche **{N:Prendre dans les textes du jeu}**."]]]],
  ["tip", "Voir aussi [Écrire un texte en plusieurs langues](guide:faire-langues) et [Faire parler un personnage](guide:faire-parler)."],

  ["h2", "Comment demander son prénom au joueur ?", "demander-prenom"],
  ["bloc", [["ul", [
   "Le plus simple : nœud **{N:Demander un texte au joueur (prénom…)}** (Variable **prenom**, de type **{N:Texte}**). Une fenêtre avec le clavier s'ouvre ; la suite part quand le joueur touche OK.",
   "Dans **{N:Dire une phrase}**, écris `{prenom}` dans la phrase pour montrer le prénom. Dans un texte : **{N:Modifier un texte}** `=prenom`.",
   "Ou un champ dans ta scène : **{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Champ de texte}**. Dans **{N:Réglages et style…}**, choisis la **{N:Variable qui reçoit le texte}**, puis utilise l'événement **{N:Quand le joueur a fini d'écrire}**."]]]],

  ["h2", "Comment changer la police d'un texte ?", "changer-police"],
  ["bloc", [["ul", [
   "Touche le texte, puis dans l'Inspecteur la ligne **{N:Police}** : choisis une police de la bibliothèque (chaque nom est écrit dans sa police). **{N:Police normale}** remet celle de départ.",
   "Pour un bouton ou un élément d'interface : **{N:Réglages et style…}** → **{N:Police}**.",
   "Ta propre police (.ttf ou .otf) : partie **{N:FICHIERS}** du panneau de gauche → **{N:Importer (tout)}**. Elle apparaît ensuite dans la liste des polices.",
   "Pendant le jeu : nœud **{N:Changer la police du texte}**."]]]],

  ["h2", "Comment faire un joli titre ?", "joli-titre"],
  ["bloc", [["ul", [
   "**{N:Ajouter}** → **{N:Textes}** → **{N:Titre stylisé}**. Dans l'Inspecteur, ligne **{N:Style}** : choisis un style tout prêt (avec sa police) ou **{N:Créer un nouveau style…}**.",
   "Le petit crayon à côté (**{N:Modifier ce style…}**) règle le contour, l'ombre, le néon, le relief, le dégradé, la courbure…",
   "Tous les styles du projet : **{N:Ajouter}** → **{N:Outils}** → **{N:Styles de titres}**."]]]],

  ["h2", "Comment afficher un petit message en bas de l'écran ?", "petit-message"],
  ["bloc", [["ul", [
   "Nœud **{N:Petit message en bas de l'écran}** : écris le **Message**. Il reste environ 2 secondes, puis s'efface tout seul.",
   "Commence par **=** pour un calcul : `=\"Score \" + score`.",
   "Pour un message qui attend que le joueur touche OK : **{N:Afficher une fenêtre d'alerte}**. Pour un texte qui reste : un objet texte et **{N:Modifier un texte}**."]]]],

  ["h2", "Comment faire un texte qui s'écrit lettre par lettre ?", "lettre-par-lettre"],
  ["bloc", [["ul", [
   "Nœud **{N:Dire une phrase}** : la phrase s'écrit lettre par lettre dans une boîte de dialogue. Toucher l'écran pendant l'écriture montre toute la phrase ; toucher encore passe à la suite.",
   "La vitesse des lettres se règle dans **{N:Ajouter}** → **{N:Outils}** → **{N:Style des dialogues}**.",
   "**{N:Afficher un dialogue}** et **{N:Modifier un texte}**, eux, affichent le texte d'un seul coup. Voir [Faire parler un personnage](guide:faire-parler)."]]]],

  ["h2", "Comment faire un meilleur score (record) ?", "meilleur-score"],
  ["bloc", [["ol", [
   "Deux variables du jeu : **score** et **record** (**{N:Nombre entier}**, 0 au départ).",
   "**{N:Au démarrage}** → **{N:Charger les variables depuis un fichier}** : Nom de la sauvegarde **record**, Variables **record**.",
   "À la fin de la partie → **{N:Si une variable…}** : **score**, **est plus grand que**, Valeur `=record`.",
   "Sortie **Vrai** → **{N:Modifier une variable}** : **record**, Valeur `=score` → **{N:Sauvegarder les variables dans un fichier}** : Nom de la sauvegarde **record**, Variables **record**.",
   "Pour l'afficher : **{N:Modifier un texte}** `=record`."]]]],
  ["tip", "N'oublie pas le **=** dans `=score` : sans lui, la variable reçoit le mot « score ». Plus de détails : [Garder le score après avoir fermé le jeu](guide:faire-sauvegarde)."],

  ["h2", "Comment effacer la sauvegarde (Nouvelle partie) ?", "effacer-sauvegarde"],
  ["bloc", [["ul", [
   "Bouton **Nouvelle partie** → **{N:Supprimer une sauvegarde}** : écris le même **Nom de la sauvegarde** que dans **{N:Sauvegarder les variables dans un fichier}** (* efface toutes les sauvegardes du jeu, le record aussi).",
   "Le fichier est effacé, mais les variables gardent leur valeur pendant la partie en cours : remets-les avec **{N:Modifier une variable}** (score à 0, vies à 3…).",
   "Bouton **Continuer** : **{N:Au démarrage}** → **{N:Si une sauvegarde existe}** → sortie **Faux** → **{N:Visibilité}** : non (le bouton est caché tant qu'il n'y a rien à reprendre).",
   "« Sauvegarder l'état » ou « dans un fichier » ? Voir [Quelle différence entre… ?](guide:differences)."]]]],

  ["tip", "Tu ne trouves pas ta question ? Regarde [Où trouver… ?](guide:ou-trouver) et [Mon jeu ne marche pas](guide:depannage)."]
 ]
}

T["en"] = {
 "titre_page": "Questions about variables, texts and data | Yop2D Next",
 "description": "Random numbers, inventory, shop, high score, new game, player name, fonts, nice titles, dialogues: short answers for Yop2D Next, one question at a time.",
 "h1": "Questions about variables, texts and data",
 "carte": ["Variables, texts and data", "Random, inventory, shop, high score, fonts…"],
 "blocs": [
  ["p", "The most common questions about variables (score, lives, money…), texts and saves. The names in **bold** are the ones you see on the screen."],
  ["tip", "A word you don't understand? See [Yop2D words](guide:glossaire). To start: [Create and use a variable](guide:faire-variable)."],

  ["h2", "How do I stop a variable from going past a limit?", "variable-limite"],
  ["bloc", [["ul", [
   "Node **{N:Garder une variable entre deux valeurs}** (category **{N:Variables & Inventaire}**): choose the **{N:Variable}**, then the **Minimum** and the **Maximum**. Example: life stays between 0 and 100.",
   "It works **at the moment it runs**: connect it right after each **{N:Ajouter à une variable}** that changes this variable.",
   "For a counter that goes back to 0 (a padlock digit), **{N:Ajouter à une variable}** also has the setting **Back to 0 after**."]]]],

  ["h2", "How do I pick a random number?", "nombre-hasard"],
  ["bloc", [["ul", [
   "Node **{N:Nombre aléatoire}**: it puts a random number in the chosen **{N:Variable}**. The setting **Between (min, max)** contains `random(1, 6)` (a dice): change the two numbers, for example `random(1, 100)`. The first and the last number can both come out.",
   "In any formula: `=random(1, 6)` (for example in **{N:Modifier une variable}**, or for a random X position).",
   "**{N:Nombre au hasard}** is different: it is a green node (category **{N:Valeurs (fils verts)}**) that stores nothing. You connect it to another node's setting with the 🔗 button; it picks a new number every time."]]]],

  ["h2", "How do I make an inventory?", "inventaire"],
  ["bloc", [["ol", [
   "Create a game variable (**{N:VARIABLES DU JEU}** → **{N:Nouvelle variable}**), for example **sac**, of type **{N:Liste d'inventaire}**.",
   "When the hero touches an object: **{N:Quand un objet touche un tag}** → **{N:Ajouter à l'inventaire}** (Object **{N:L'objet impliqué (l'objet touché)}**, Variable **sac**). The object's name goes into the bag, only once.",
   "To check: **{N:Si dans l'inventaire}** (outputs **True** / **False**). To remove: **{N:Retirer de l'inventaire}**.",
   "To show it: **{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Grille d'inventaire}**, then **{N:Réglages et style…}** → **{N:Ou les choix d'une variable liste (inventaire), lue pendant le jeu}**: choose **sac**. Each slot shows the project image that has the object's name, otherwise its name."]]]],
  ["tip", "These nodes read the **name** of the chosen object: it must still be in the scene. After picking it up, hide it (**{N:Visibilité}**: no) instead of destroying it. A full example: [A key that opens a door](guide:faire-cle-porte)."],

  ["h2", "How do I combine two objects (stick + cloth = torch)?", "combiner-objets"],
  ["bloc", [["ul", [
   "Node **{N:Combiner deux objets}**: **Object A**, **Object B** and **Result object name** (for example **torche**). A and B disappear; a copy of the torch appears where A was.",
   "The result object must exist in the scene, otherwise nothing changes: place a torch and untick **{N:Visible en jeu}** in the Inspector. The copy itself is visible.",
   "For two objects **in the bag**: two **{N:Retirer de l'inventaire}** (stick, cloth), then **{N:Ajouter à l'inventaire}** with the hidden torch."]]]],

  ["h2", "How do I make the game react when a variable changes?", "quand-variable-change"],
  ["bloc", [["ul", [
   "Event **{N:Quand une variable change}**: choose the variable. It starts at every change, wherever it comes from. Example: when **vie** changes → **{N:Modifier un texte}** `=vie`, then check if life is at 0.",
   "It does not start when the game begins, only when the value changes.",
   "It works with the **{N:VARIABLES DU JEU}**, not with an object's variables."]]]],

  ["h2", "How do I make a shop (buy with coins)?", "boutique"],
  ["bloc", [["ol", [
   "A game variable **pieces** (**{N:Nombre entier}**) and a **Buy** button (**{N:Ajouter}** → **{N:Interactifs}** → **{N:Bouton avec texte}**).",
   "**{N:Au clic sur un objet}** (the button) → **{N:Si une variable…}**: **pieces**, **is at least**, Value **10** (the price).",
   "Output **True** → **{N:Ajouter à une variable}**: **pieces**, **-10** → **{N:Ajouter à l'inventaire}** (the sword, hidden in the scene) → **{N:Modifier un texte}** `=pieces`.",
   "Output **False** → **{N:Petit message en bas de l'écran}** to say there are not enough coins."]]]],
  ["tip", "Lots of items? Put the prices in a table: see [Make a list of products](guide:faire-tableau-produits)."],

  ["h2", "How do I use a data table in a formula?", "tableau-formule"],
  ["bloc", [["ul", [
   "Write `=tableau(\"Monstres\", \"Orc\", \"Vie\")`: the table name, then the row, then the column, in quotes. Capital letters and accents don't matter; if the cell does not exist, the result is 0.",
   "It works in every setting that accepts a formula (**{N:Modifier une variable}**, **{N:Modifier un texte}**, **{N:Condition}**…). The row can come from a variable, without quotes: `=tableau(\"Monstres\", ligne_tableau, \"Vie\")`.",
   "To give all the columns to an object at once: **{N:Donner les valeurs d'une ligne (tableau)}**. How-to: [Make a list of products](guide:faire-tableau-produits).",
   "After that, each column is a variable of the object: to change it, **{N:Ajouter à une variable}** or **{N:Modifier une variable}** offer it in the **{N:Variables des objets (colonnes des tableaux…)}** group. No need to create a game variable with the same name."]]]],

  ["h2", "How do I write the dialogues of my game?", "ecrire-dialogues"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** → **{N:Outils}** → **{N:Textes et dialogues}**, then **{N:Ouvrir}**.",
   "**{N:Nouvelle phrase}**, then give it a **{N:Nom de la phrase (pour les nœuds)}**: **intro.bonjour** puts the sentence in the group **intro**.",
   "Write the sentence in each language (button **{N:Langues}** to choose which ones are shown). **{N:Aperçu dans le jeu}** shows the dialogue box.",
   "In the **{N:Blueprint}**: **{N:Afficher un dialogue}** writes the sentence in a text object; in **{N:Dire une phrase}**, tap **{N:Prendre dans les textes du jeu}**."]]]],
  ["tip", "See also [Write a text in several languages](guide:faire-langues) and [Make a character talk](guide:faire-parler)."],

  ["h2", "How do I ask the player for their name?", "demander-prenom"],
  ["bloc", [["ul", [
   "The easiest way: node **{N:Demander un texte au joueur (prénom…)}** (Variable **prenom**, of type **{N:Texte}**). A window with the keyboard opens; the next nodes start when the player taps OK.",
   "In **{N:Dire une phrase}**, write `{prenom}` in the sentence to show the name. In a text: **{N:Modifier un texte}** `=prenom`.",
   "Or a field in your scene: **{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Champ de texte}**. In **{N:Réglages et style…}**, choose the **{N:Variable qui reçoit le texte}**, then use the event **{N:Quand le joueur a fini d'écrire}**."]]]],

  ["h2", "How do I change the font of a text?", "changer-police"],
  ["bloc", [["ul", [
   "Tap the text, then in the Inspector the line **{N:Police}**: choose a font from the library (each name is written in its own font). **{N:Police normale}** brings back the starting one.",
   "For a button or an interface element: **{N:Réglages et style…}** → **{N:Police}**.",
   "Your own font (.ttf or .otf): **{N:FICHIERS}** part of the left panel → **{N:Importer (tout)}**. It then shows up in the list of fonts.",
   "During the game: node **{N:Changer la police du texte}**."]]]],

  ["h2", "How do I make a nice title?", "joli-titre"],
  ["bloc", [["ul", [
   "**{N:Ajouter}** → **{N:Textes}** → **{N:Titre stylisé}**. In the Inspector, line **{N:Style}**: choose a ready-made style (with its font) or **{N:Créer un nouveau style…}**.",
   "The small pencil next to it (**{N:Modifier ce style…}**) sets the outline, shadow, neon, relief, gradient, curve…",
   "All the styles of the project: **{N:Ajouter}** → **{N:Outils}** → **{N:Styles de titres}**."]]]],

  ["h2", "How do I show a small message at the bottom of the screen?", "petit-message"],
  ["bloc", [["ul", [
   "Node **{N:Petit message en bas de l'écran}**: write the **Message**. It stays about 2 seconds, then fades away by itself.",
   "Start with **=** for a calculation: `=\"Score \" + score`.",
   "For a message that waits for the player to tap OK: **{N:Afficher une fenêtre d'alerte}**. For a text that stays: a text object and **{N:Modifier un texte}**."]]]],

  ["h2", "How do I make a text that writes itself letter by letter?", "lettre-par-lettre"],
  ["bloc", [["ul", [
   "Node **{N:Dire une phrase}**: the sentence is written letter by letter in a dialogue box. Tapping the screen while it writes shows the whole sentence; tapping again goes on.",
   "The speed of the letters is set in **{N:Ajouter}** → **{N:Outils}** → **{N:Style des dialogues}**.",
   "**{N:Afficher un dialogue}** and **{N:Modifier un texte}** show the whole text at once. See [Make a character talk](guide:faire-parler)."]]]],

  ["h2", "How do I make a high score (record)?", "meilleur-score"],
  ["bloc", [["ol", [
   "Two game variables: **score** and **record** (**{N:Nombre entier}**, 0 at the start).",
   "**{N:Au démarrage}** → **{N:Charger les variables depuis un fichier}**: Save name **record**, Variables **record**.",
   "At the end of the game → **{N:Si une variable…}**: **score**, **is greater than**, Value `=record`.",
   "Output **True** → **{N:Modifier une variable}**: **record**, Value `=score` → **{N:Sauvegarder les variables dans un fichier}**: Save name **record**, Variables **record**.",
   "To show it: **{N:Modifier un texte}** `=record`."]]]],
  ["tip", "Don't forget the **=** in `=score`: without it, the variable gets the word \"score\". More details: [Keep the score after closing the game](guide:faire-sauvegarde)."],

  ["h2", "How do I erase the save (New game)?", "effacer-sauvegarde"],
  ["bloc", [["ul", [
   "**New game** button → **{N:Supprimer une sauvegarde}**: write the same **Save name** as in **{N:Sauvegarder les variables dans un fichier}** (* erases all the saves of the game, the high score too).",
   "The file is erased, but the variables keep their value during the current game: reset them with **{N:Modifier une variable}** (score to 0, lives to 3…).",
   "**Continue** button: **{N:Au démarrage}** → **{N:Si une sauvegarde existe}** → output **False** → **{N:Visibilité}**: no (the button stays hidden while there is nothing to continue).",
   "\"Save the state\" or \"to a file\"? See [What is the difference between…?](guide:differences)."]]]],

  ["tip", "Can't find your question? Look at [Where is…?](guide:ou-trouver) and [My game doesn't work](guide:depannage)."]
 ]
}
