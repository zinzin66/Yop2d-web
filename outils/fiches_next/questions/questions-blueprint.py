# Questions « Blueprint et nœuds » pour Yop2D Next (fiches B-2, B-3, B-6, B-7, B-9, B-10, B-11, B-12, B-14, B-15, B-16, B-18,
# B-19, B-20 et DC-5 de PROPOSITION_FICHES.md). Voir CONSIGNES.md.
# B-8 retirée (on ne peut pas désactiver un nœud) ; B-13 et B-17 : page « differences ».
T = {}
T["fr"] = {
 "titre_page": "Questions sur le Blueprint et les nœuds | Yop2D Next",
 "description": "Ajouter et relier des nœuds, ranger, copier dans une autre scène, écrire une formule, répéter une action, créer ton propre nœud : le Blueprint de Yop2D Next.",
 "h1": "Questions sur le Blueprint et les nœuds",
 "carte": ["Le Blueprint et les nœuds", "Ajouter, relier, ranger, formules, répéter, mes nœuds…"],
 "blocs": [
  ["p", "Le **{N:Blueprint}**, c'est l'écran où tu poses les nœuds qui font vivre ton jeu. Voici les réponses aux questions les plus fréquentes. Les noms en **gras** sont ceux que tu vois à l'écran."],
  ["tip", "Un mot que tu ne comprends pas ? Voir [Les mots de Yop2D](guide:glossaire)."],

  ["h2", "Comment ajouter un nœud ?", "ajouter-noeud"],
  ["bloc", [["ul", [
   "Dans le **{N:Blueprint}**, touche la **flèche en haut à gauche** : la liste **{N:NŒUDS}** s'ouvre.",
   "Écris un mot simple dans **{N:Rechercher un nœud…}** (saut, son, vie…), ou ouvre une catégorie. Les derniers nœuds utilisés sont dans **{N:RÉCENTS}**.",
   "Touche le nœud : il se pose au milieu de l'écran et sa fenêtre de réglage s'ouvre (s'il a des réglages).",
   "Autre façon : glisse le doigt depuis le rond de sortie d'un nœud et lâche dans le vide. La liste **{N:Et ensuite ?}** s'ouvre : le nœud choisi est posé **et déjà relié**."]]]],

  ["h2", "Comment relier deux nœuds (et couper un fil) ?", "relier-noeuds"],
  ["bloc", [["ul", [
   "Glisse le doigt depuis le **rond de droite** d'un nœud (sa sortie) jusqu'au rond **{N:Entrer}**, à gauche du nœud suivant. Un fil apparaît : le 2e nœud se lancera après le 1er.",
   "Une sortie n'a qu'**un seul fil** : si tu la relies ailleurs, l'ancien fil disparaît. Pour faire plusieurs choses, mets les nœuds à la suite, ou utilise **{N:Séquence}**.",
   "Pour couper un fil : tire son bout hors du rond **{N:Entrer}** où il est branché, et lâche-le dans un endroit vide. Le message **{N:Fil coupé}** apparaît.",
   "Un nœud qu'aucun fil ne relie à un événement (comme **{N:Au démarrage}**) ne se lance jamais."]]]],

  ["h2", "Pourquoi certains nœuds sont dans « {N:Nœuds 3D seulement} » ?", "noeuds-3d"],
  ["bloc", [["ul", [
   "Ces nœuds (**{N:Caméra 3D}**, **{N:Mouvements 3D}**, **{N:Physique 3D}**…) sont faits pour les **scènes 3D**. Dans une scène 2D, ils ne servent pas.",
   "Dans une scène 2D, cette partie est **repliée en bas** de la liste, pour ne pas te gêner. Touche-la pour l'ouvrir.",
   "Dans une scène 3D, elle est **ouverte en haut** de la liste. Les autres nœuds (**{N:NŒUDS 2D ET 3D}**) marchent aussi en 3D."]]]],

  ["h2", "Comment ranger un Blueprint en désordre ?", "ranger-blueprint"],
  ["bloc", [["ul", [
   "Touche **{N:Ranger}** dans la barre du haut : chaque événement et sa suite sont rangés en ligne, de gauche à droite.",
   "Le résultat ne te plaît pas ? **{N:Annuler|geste}** remet les nœuds comme avant.",
   "**{N:Tout voir}** montre tous les nœuds d'un coup. Pour regrouper des nœuds sous un titre : **{N:Cadre}** (voir la question sur le post-it plus bas)."]]]],

  ["h2", "Comment copier des nœuds dans une autre scène ?", "copier-autre-scene"],
  ["bloc", [["ol", [
   "Touche **{N:Choisir}**, puis les nœuds à copier (ou glisse le doigt dans le vide pour les entourer).",
   "Touche **{N:Copier}**, puis **{N:Terminé}**.",
   "Change de scène avec le bouton qui porte le **nom de la scène** (▾), en haut du **{N:Blueprint}**.",
   "Touche **{N:Coller}** : fais glisser les nœuds à leur place, puis **{N:Terminé}**. Ça marche aussi dans un autre projet.",
   "Vérifie l'objet visé dans **{N:①  Sur quoi ?}** : la nouvelle scène n'a peut-être pas d'objet du même nom."]]]],

  ["h2", "À quoi sert un post-it dans le Blueprint ?", "post-it"],
  ["bloc", [["ul", [
   "Un **{N:Post-it}**, c'est une note pour toi (« ici, le joueur perd une vie »). Il ne change **rien** au jeu.",
   "Touche **{N:Post-it}** dans la barre du haut, écris un **{N:Titre}** et un **{N:Texte}**, choisis une **{N:Couleur}**. Touche-le plus tard pour le modifier ; **{N:Retirer}** l'efface.",
   "Le petit bouton **–** le replie en une petite icône « i ».",
   "**{N:Cadre}** entoure des nœuds avec un titre et une explication (bouton **?**). Déplacer le cadre emmène les nœuds qui sont dedans."]]]],

  ["h2", "Comment écrire une formule (=score + 1) ?", "formule"],
  ["bloc", [["ul", [
   "Dans un réglage, commence par **=** : `=score + 1` donne la valeur de la variable score, plus 1. Sans **=**, un réglage de texte affiche ce que tu as écrit, mot pour mot.",
   "Exemples qui marchent : `=random(1, 6)` (un nombre de 1 à 6, 6 compris), `=player.x + 50` (la position de l'objet player, plus 50), `=\"Score : \" + score`, `=distance(player, boss)`.",
   "Sur un écran assez large (tablette), la colonne **{N:VALEURS À INSÉRER}** est à gauche de la fenêtre de réglage : touche un champ, puis une valeur (**{N:Le hasard (1 à 6)}**, une variable, la position d'un objet). Elle s'ajoute à la formule, sans rien taper.",
   "Dans **{N:Condition}**, pas besoin de **=** : écris `score >= 10`. Pour choisir entre plusieurs nœuds de test, voir [Quelle différence entre… ?](guide:differences)."]]]],

  ["h2", "C'est quoi les nœuds verts et les fils verts ?", "fils-verts"],
  ["bloc", [["ul", [
   "Un nœud vert (catégorie **{N:Valeurs (fils verts)}**) ne fait rien tout seul : il **calcule un nombre** pendant le jeu (**{N:Nombre au hasard}**, **{N:Valeur d'un objet}**, **{N:Calcul}**, **{N:Distance entre 2 objets}**…).",
   "Son fil vert remplace un réglage d'un autre nœud : par exemple la vitesse vient de **{N:Nombre au hasard}**.",
   "Pour en mettre un : dans la fenêtre de réglage, touche **{N:Brancher une valeur}** à côté du réglage, puis choisis le nœud vert. Ou glisse le losange ◆ d'un nœud vert sur un nœud : **{N:Brancher sur quel réglage ?}**.",
   "Pour l'enlever : **{N:Débrancher}** (✕). Une formule fait souvent la même chose plus vite : voir la question sur les formules."]]]],

  ["h2", "Comment faire une action toutes les 2 secondes ?", "toutes-les-2-secondes"],
  ["bloc", [["ol", [
   "Relie **{N:Au démarrage}** → **{N:Répéter}**.",
   "Règle **{N:Répéter}** : 2 secondes entre deux fois, et le nombre de fois (0 = sans fin). Donne-lui un nom (par exemple « pluie ») si tu veux l'arrêter plus tard.",
   "Relie sa sortie du milieu (« À chaque fois ») à ton action : **{N:Créer un objet}**, **{N:Jouer un son}**…",
   "Pour l'arrêter : **{N:Arrêter un minuteur}** avec le même nom (vide = tous les minuteurs).",
   "Ne le mets pas sous **{N:À chaque image}**. Pour faire une chose **une seule fois** après un temps : **{N:Attendre}**. Exemple complet : [Faire apparaître des ennemis](guide:faire-apparitions)."]]]],

  ["h2", "À quoi sert le nœud « {N:Séquence} » ?", "sequence"],
  ["bloc", [["ul", [
   "Il lance ses sorties **1, 2, 3, 4** l'une après l'autre, depuis un seul événement.",
   "Exemple : **{N:Au démarrage}** → **{N:Séquence}** : 1 = placer le joueur, 2 = lancer la musique, 3 = afficher le score.",
   "Utile car une sortie n'a qu'un seul fil : **{N:Séquence}** te donne 4 départs bien rangés. Une sortie sans fil est ignorée.",
   "Attention : un **{N:Attendre}** dans la suite 1 ne retarde pas la suite 2. Pour attendre, mets les nœuds à la suite."]]]],

  ["h2", "À quoi sert le nœud « {N:Selon la valeur} » ?", "selon-la-valeur"],
  ["bloc", [["ul", [
   "Il choisit **une sortie** selon une valeur, au lieu d'empiler plusieurs tests.",
   "Écris la valeur à tester (par exemple `=bonus`, une variable) et jusqu'à 6 cas (1, 2, 3… ou des mots : épée, arc).",
   "Le nœud suit la sortie du premier cas égal : 1 = épée, 2 = arc, 3 = baguette. Si aucun cas n'est égal, il suit **{N:Aucun}**.",
   "Après, il continue par sa dernière sortie (« Ensuite »), quel que soit le cas."]]]],

  ["h2", "À quoi sert « {N:Pas plus d'une fois toutes les…} » (empêcher de répéter trop vite) ?", "cooldown"],
  ["bloc", [["ul", [
   "Il laisse passer une action **au plus une fois** par délai, en secondes. Parfait pour un tir ou un saut qu'on ne peut pas enchaîner.",
   "Exemple : **{N:Au clic sur un objet}** (bouton de tir) → **{N:Pas plus d'une fois toutes les…}** 0.5 → sortie **{N:Prêt}** → **{N:Tirer un objet}**.",
   "Trop tôt ? Le nœud suit l'autre sortie (« Pas encore ») : laisse-la vide, ou joue un petit son.",
   "Si tu choisis un objet dans **{N:①  Sur quoi ?}**, chaque objet a son propre délai (chaque ennemi tire à son rythme). Voir aussi [Tirer](guide:faire-tirer)."]]]],

  ["h2", "Comment faire « pour chaque ennemi… » ?", "pour-chaque-ennemi"],
  ["bloc", [["ul", [
   "Le plus simple : beaucoup de nœuds acceptent **{N:Tags (tous les objets de ce tag)}** dans **{N:①  Sur quoi ?}**. Le nœud agit alors sur **tous** les ennemis d'un coup.",
   "Pour traiter les ennemis **un par un** (tester, compter) : **{N:Pour chaque objet (d'un tag)}**. Écris le tag (ennemi).",
   "Sa sortie **{N:Pour chacun}** part une fois par ennemi. À chaque passage, cet ennemi devient **{N:L'objet impliqué (l'objet touché)}** : choisis-le dans **{N:①  Sur quoi ?}** des nœuds suivants. Exemple de test : **{N:Condition}** `implique.x > 500`.",
   "Quand tous sont passés, il suit **{N:Fini}**. Voir aussi [Plusieurs objets qui font la même chose](guide:faire-plusieurs-objets)."]]]],

  ["h2", "Comment envoyer un « message » pour lancer les mêmes nœuds depuis plusieurs endroits ?", "message-evenement"],
  ["bloc", [["ul", [
   "Dans Yop2D, les objets n'ont pas chacun leurs nœuds : chaque scène a **un seul Blueprint** pour tous ses objets.",
   "Pose un événement **{N:Quand un événement est appelé}** et donne-lui un nom (perdu). Mets dessous les nœuds à lancer.",
   "Partout dans le même **{N:Blueprint}**, **{N:Appeler un événement}** avec le même nom lance ces nœuds. Les prefabs posés dans la scène l'entendent aussi.",
   "Entre la scène et le HUD (deux Blueprints) : change une variable du jeu, et attrape-la avec **{N:Quand une variable change}**. Pour des nœuds utilisables dans **toutes** les scènes : la question suivante."]]]],

  ["h2", "Comment créer mon propre nœud ?", "mon-noeud"],
  ["bloc", [["ol", [
   "Dans le **{N:Blueprint}**, touche le bouton qui porte le **nom de la scène** (▾), puis **{N:Créer mon nœud…}** et donne-lui un nom (PerdreVie). Aussi dans le panneau **{N:RESSOURCES}** de l'éditeur, partie **{N:MES NŒUDS}**.",
   "Un nouveau Blueprint s'ouvre, avec **{N:Au démarrage}** : c'est là que ton nœud commence. Pose dessous les nœuds à faire.",
   "Facultatif : **{N:Réglages de mon nœud}** → **{N:Ajouter une entrée}** (par exemple « points »). Dans ton nœud, écris `=points`.",
   "Reviens dans ta scène (même bouton ▾). Utilise **{N:Lancer un de mes nœuds}** et choisis ton nœud : il marche dans toutes les scènes du projet."]]]],

  ["tip", "Tous les nœuds, un par un : dans le **{N:Blueprint}**, bouton **{N:Aide}** → **{N:Tous les nœuds expliqués}**. Un nœud qui ne fait rien ? Voir [Mon jeu ne marche pas](guide:depannage)."]
 ]
}

T["en"] = {
 "titre_page": "Questions about the Blueprint and nodes | Yop2D Next",
 "description": "Add and connect nodes, tidy up, copy to another scene, write a formula, repeat an action, create your own node: the Blueprint of Yop2D Next explained.",
 "h1": "Questions about the Blueprint and nodes",
 "carte": ["The Blueprint and nodes", "Add, connect, tidy up, formulas, repeat, my nodes…"],
 "blocs": [
  ["p", "The **{N:Blueprint}** is the screen where you place the nodes that bring your game to life. Here are the answers to the most common questions. Names in **bold** are the ones you see on the screen."],
  ["tip", "A word you don't understand? See [The words of Yop2D](guide:glossaire)."],

  ["h2", "How do I add a node?", "ajouter-noeud"],
  ["bloc", [["ul", [
   "In the **{N:Blueprint}**, tap the **arrow at the top left**: the **{N:NŒUDS}** list opens.",
   "Type a simple word in **{N:Rechercher un nœud…}** (jump, sound, health…), or open a category. The nodes you used last are in **{N:RÉCENTS}**.",
   "Tap the node: it appears in the middle of the screen and its settings window opens (if it has settings).",
   "Another way: drag your finger from a node's output circle and let go in an empty spot. The **{N:Et ensuite ?}** list opens: the node you choose is placed **and already connected**."]]]],

  ["h2", "How do I connect two nodes (and cut a wire)?", "relier-noeuds"],
  ["bloc", [["ul", [
   "Drag your finger from a node's **right circle** (its output) to the **{N:Entrer}** circle on the left of the next node. A wire appears: the 2nd node will run after the 1st.",
   "An output has **only one wire**: if you connect it somewhere else, the old wire goes away. To do several things, put the nodes one after another, or use **{N:Séquence}**.",
   "To cut a wire: drag its end out of the **{N:Entrer}** circle it is plugged into, and let go in an empty spot. The message **{N:Fil coupé}** appears.",
   "A node that no wire connects to an event (like **{N:Au démarrage}**) never runs."]]]],

  ["h2", "Why are some nodes in \"{N:Nœuds 3D seulement}\"?", "noeuds-3d"],
  ["bloc", [["ul", [
   "These nodes (**{N:Caméra 3D}**, **{N:Mouvements 3D}**, **{N:Physique 3D}**…) are made for **3D scenes**. In a 2D scene, they are no use.",
   "In a 2D scene, this part is **folded at the bottom** of the list, so it stays out of your way. Tap it to open it.",
   "In a 3D scene, it is **open at the top** of the list. The other nodes (**{N:NŒUDS 2D ET 3D}**) work in 3D too."]]]],

  ["h2", "How do I tidy up a messy Blueprint?", "ranger-blueprint"],
  ["bloc", [["ul", [
   "Tap **{N:Ranger}** in the top bar: each event and what follows it are lined up, from left to right.",
   "Don't like the result? **{N:Annuler|geste}** puts the nodes back the way they were.",
   "**{N:Tout voir}** shows all the nodes at once. To group nodes under a title: **{N:Cadre}** (see the sticky note question below)."]]]],

  ["h2", "How do I copy nodes to another scene?", "copier-autre-scene"],
  ["bloc", [["ol", [
   "Tap **{N:Choisir}**, then the nodes to copy (or drag your finger in an empty spot to draw a box around them).",
   "Tap **{N:Copier}**, then **{N:Terminé}**.",
   "Switch scenes with the button that shows the **scene name** (▾), at the top of the **{N:Blueprint}**.",
   "Tap **{N:Coller}**: drag the nodes into place, then **{N:Terminé}**. It also works in another project.",
   "Check the target object in **{N:①  Sur quoi ?}**: the new scene may not have an object with the same name."]]]],

  ["h2", "What is a sticky note for in the Blueprint?", "post-it"],
  ["bloc", [["ul", [
   "A **{N:Post-it}** is a note for you (\"here, the player loses a life\"). It changes **nothing** in the game.",
   "Tap **{N:Post-it}** in the top bar, write a **{N:Titre}** and a **{N:Texte}**, pick a **{N:Couleur}**. Tap it later to change it; **{N:Retirer}** deletes it.",
   "The small **–** button folds it into a small \"i\" icon.",
   "**{N:Cadre}** draws a box around nodes, with a title and an explanation (**?** button). Moving the frame moves the nodes inside it."]]]],

  ["h2", "How do I write a formula (=score + 1)?", "formule"],
  ["bloc", [["ul", [
   "In a setting, start with **=**: `=score + 1` gives the value of the score variable, plus 1. Without **=**, a text setting shows exactly what you typed, word for word.",
   "Examples that work: `=random(1, 6)` (a number from 1 to 6, 6 included), `=player.x + 50` (the position of the player object, plus 50), `=\"Score : \" + score`, `=distance(player, boss)`.",
   "On a wide enough screen (tablet), the **{N:VALEURS À INSÉRER}** column is on the left of the settings window: tap a field, then a value (**{N:Le hasard (1 à 6)}**, a variable, an object's position). It is added to the formula, no typing needed.",
   "In **{N:Condition}**, you don't need **=**: write `score >= 10`. To choose between the different test nodes, see [What's the difference between…?](guide:differences)."]]]],

  ["h2", "What are green nodes and green wires?", "fils-verts"],
  ["bloc", [["ul", [
   "A green node (**{N:Valeurs (fils verts)}** category) does nothing on its own: it **works out a number** during the game (**{N:Nombre au hasard}**, **{N:Valeur d'un objet}**, **{N:Calcul}**, **{N:Distance entre 2 objets}**…).",
   "Its green wire replaces a setting of another node: for example, the speed comes from **{N:Nombre au hasard}**.",
   "To add one: in the settings window, tap **{N:Brancher une valeur}** next to the setting, then pick the green node. Or drag a green node's ◆ diamond onto a node: **{N:Brancher sur quel réglage ?}**.",
   "To remove it: **{N:Débrancher}** (✕). A formula often does the same thing faster: see the question about formulas."]]]],

  ["h2", "How do I do something every 2 seconds?", "toutes-les-2-secondes"],
  ["bloc", [["ol", [
   "Connect **{N:Au démarrage}** → **{N:Répéter}**.",
   "Set **{N:Répéter}**: 2 seconds between each time, and the number of times (0 = endless). Give it a name (for example \"rain\") if you want to stop it later.",
   "Connect its middle output (\"Each time\") to your action: **{N:Créer un objet}**, **{N:Jouer un son}**…",
   "To stop it: **{N:Arrêter un minuteur}** with the same name (empty = all timers).",
   "Don't put it under **{N:À chaque image}**. To do something **just once** after a while: **{N:Attendre}**. Full example: [Make enemies appear](guide:faire-apparitions)."]]]],

  ["h2", "What is the \"{N:Séquence}\" node for?", "sequence"],
  ["bloc", [["ul", [
   "It runs its outputs **1, 2, 3, 4** one after another, from a single event.",
   "Example: **{N:Au démarrage}** → **{N:Séquence}**: 1 = place the player, 2 = start the music, 3 = show the score.",
   "Handy because an output has only one wire: **{N:Séquence}** gives you 4 neat starting points. An output with no wire is skipped.",
   "Careful: a **{N:Attendre}** in branch 1 does not delay branch 2. To wait, put the nodes one after another."]]]],

  ["h2", "What is the \"{N:Selon la valeur}\" node for?", "selon-la-valeur"],
  ["bloc", [["ul", [
   "It picks **one output** depending on a value, instead of stacking several tests.",
   "Write the value to test (for example `=bonus`, a variable) and up to 6 cases (1, 2, 3… or words: sword, bow).",
   "The node follows the output of the first matching case: 1 = sword, 2 = bow, 3 = wand. If no case matches, it follows **{N:Aucun}**.",
   "Afterwards, it goes on through its last output (\"Then\"), whatever the case."]]]],

  ["h2", "What is \"{N:Pas plus d'une fois toutes les…}\" for (stop something repeating too fast)?", "cooldown"],
  ["bloc", [["ul", [
   "It lets an action through **at most once** per delay, in seconds. Perfect for a shot or a jump that can't be spammed.",
   "Example: **{N:Au clic sur un objet}** (fire button) → **{N:Pas plus d'une fois toutes les…}** 0.5 → **{N:Prêt}** output → **{N:Tirer un objet}**.",
   "Too soon? The node follows the other output (\"Not yet\"): leave it empty, or play a small sound.",
   "If you pick an object in **{N:①  Sur quoi ?}**, each object has its own delay (each enemy shoots at its own pace). See also [Shoot](guide:faire-tirer)."]]]],

  ["h2", "How do I do \"for each enemy…\"?", "pour-chaque-ennemi"],
  ["bloc", [["ul", [
   "The easiest way: many nodes accept **{N:Tags (tous les objets de ce tag)}** in **{N:①  Sur quoi ?}**. The node then acts on **all** the enemies at once.",
   "To handle the enemies **one by one** (test them, count them): **{N:Pour chaque objet (d'un tag)}**. Write the tag (enemy).",
   "Its **{N:Pour chacun}** output runs once per enemy. Each time, that enemy becomes **{N:L'objet impliqué (l'objet touché)}**: pick it in **{N:①  Sur quoi ?}** of the next nodes. Test example: **{N:Condition}** `implique.x > 500`.",
   "When they have all been through, it follows **{N:Fini}**. See also [Several objects doing the same thing](guide:faire-plusieurs-objets)."]]]],

  ["h2", "How do I send a \"message\" to run the same nodes from several places?", "message-evenement"],
  ["bloc", [["ul", [
   "In Yop2D, objects don't each have their own nodes: each scene has **one Blueprint** for all its objects.",
   "Place a **{N:Quand un événement est appelé}** event and give it a name (lost). Put the nodes to run under it.",
   "Anywhere in the same **{N:Blueprint}**, **{N:Appeler un événement}** with the same name runs these nodes. Prefabs placed in the scene hear it too.",
   "Between the scene and the HUD (two Blueprints): change a game variable, and catch it with **{N:Quand une variable change}**. For nodes you can use in **every** scene: see the next question."]]]],

  ["h2", "How do I create my own node?", "mon-noeud"],
  ["bloc", [["ol", [
   "In the **{N:Blueprint}**, tap the button that shows the **scene name** (▾), then **{N:Créer mon nœud…}** and give it a name (LoseLife). Also in the editor's **{N:RESSOURCES}** panel, **{N:MES NŒUDS}** part.",
   "A new Blueprint opens, with **{N:Au démarrage}**: that is where your node starts. Put the nodes to run under it.",
   "Optional: **{N:Réglages de mon nœud}** → **{N:Ajouter une entrée}** (for example \"points\"). In your node, write `=points`.",
   "Go back to your scene (same ▾ button). Use **{N:Lancer un de mes nœuds}** and pick your node: it works in every scene of the project."]]]],

  ["tip", "All the nodes, one by one: in the **{N:Blueprint}**, **{N:Aide}** button → **{N:Tous les nœuds expliqués}**. A node that does nothing? See [My game doesn't work](guide:depannage)."]
 ]
}
