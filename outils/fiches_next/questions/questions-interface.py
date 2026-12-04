# Questions « éditeur » pour Yop2D Next (fiches I-7, I-8, I-11, I-14, I-15, I-16, I-17, I-18, I-22, I-23, I-24, I-25, I-26, I-27
# de PROPOSITION_FICHES.md). Les autres questions « I- » sont dans la page ou-trouver. Voir CONSIGNES.md.
T = {}
T["fr"] = {
 "titre_page": "Questions sur l'éditeur de Yop2D Next | Yop2D Next",
 "description": "Créer un jeu 2D ou 3D, l'Inspecteur, les scènes, les fichiers, la vue, la grille, annuler, le Journal, Vérifier mon jeu : l'éditeur de Yop2D Next expliqué.",
 "h1": "Questions sur l'éditeur de Yop2D Next",
 "carte": ["Questions sur l'éditeur", "Scènes, Inspecteur, vue, annuler, Journal…"],
 "blocs": [
  ["p", "Comment marche l'écran où tu construis ton jeu ? Voici les questions les plus posées, avec une réponse courte. Les noms en **gras** sont ceux que tu vois à l'écran."],
  ["tip", "Un mot que tu ne comprends pas ? Voir [Les mots de Yop2D](guide:glossaire). Tu cherches un bouton ? Voir [Où trouver… ?](guide:ou-trouver)."],

  ["h2", "Comment créer un nouveau jeu (2D ou 3D) ?", "nouveau-jeu"],
  ["bloc", [["ol", [
    "Sur l'accueil, touche **{N:Nouveau jeu}** (ou **{N:Mes projets}** → **{N:Nouveau jeu}**).",
    "Écris le nom de ton jeu, puis **{N:Créer}**. L'éditeur s'ouvre sur une première scène **2D** vide.",
    "Pour un jeu **3D** : dans le panneau **{N:RESSOURCES}** (à gauche), partie **{N:SCÈNES}**, touche **+** → **{N:Scène 3D}**, donne-lui un nom, puis **{N:Créer}**.",
    "Touche cette scène 3D (déjà ouverte) → **{N:Scène de départ du jeu}**. Tu peux ensuite supprimer la scène 2D du début.",
    "Un même jeu peut mélanger des scènes 2D et des scènes 3D."]]]],

  ["h2", "À quoi sert l'Inspecteur ?", "inspecteur"],
  ["bloc", [["ul", [
    "C'est le panneau **{N:INSPECTEUR}**, à droite. Touche un objet dans la scène : l'Inspecteur montre **ses réglages**.",
    "En haut, son nom (touche-le pour le renommer). Puis **{N:⚙ Comportement de l'objet}** (comment il bouge), **{N:Position et taille}**, **{N:Devant / derrière (Z)}**, **{N:Pour les nœuds (tag, parent)}**, **{N:Réglages de l'objet}** (image, couleur, texte…).",
    "Dans une scène 3D, le bouton ⚙ **{N:Scène}** en haut de l'Inspecteur ouvre les **{N:Réglages de la scène 3D…}**.",
    "Panneau fermé ? Touche la flèche en haut à droite de l'écran. Sur un petit téléphone, un seul panneau s'ouvre à la fois."]]]],

  ["h2", "À quoi sert la liste des objets de la scène ?", "liste-objets"],
  ["bloc", [["ul", [
    "Dans le panneau **{N:RESSOURCES}** (à gauche), la partie « OBJETS DE » et le nom de ta scène montre **tous les objets** de la scène, même ceux cachés derrière les autres. Le plus en avant est en haut.",
    "Touche un nom pour **choisir** l'objet : ses réglages s'ouvrent dans l'Inspecteur. À partir de 6 objets, **{N:Filtrer les objets}** retrouve un objet par son nom.",
    "À droite de chaque objet : l'**œil** (**{N:Visible en jeu}**) et le **cadenas** (**{N:Verrouillé (ne bouge pas au doigt)}**).",
    "**Appui long** sur un objet, puis glisse-le sur un autre : il devient son **enfant** (il le suit partout). Lâché dans le vide : il n'a plus de parent.",
    "Le **+** du bandeau ouvre la fenêtre **{N:Ajouter}** pour en ajouter un."]]]],

  ["h2", "Comment ajouter, renommer, copier ou supprimer une scène ?", "scenes"],
  ["bloc", [["ul", [
    "Panneau **{N:RESSOURCES}** (à gauche), partie **{N:SCÈNES}**.",
    "**Ajouter** : le **+** du bandeau → **{N:Scène 2D}** ou **{N:Scène 3D}** → un nom → **{N:Créer}**.",
    "**Ouvrir** une autre scène : touche son nom.",
    "Touche la scène **déjà ouverte** pour son menu : **{N:Renommer la scène}**, **{N:Dupliquer la scène}**, **{N:Scène de départ du jeu}**, **{N:Supprimer la scène}**. Les nœuds qui citent la scène suivent son nouveau nom.",
    "Attention : supprimer une scène efface aussi ses objets, et **{N:Annuler|geste}** ne la fait pas revenir. Pour passer d'une scène à l'autre en jeu : [Changer de scène](guide:faire-changer-scene)."]]]],

  ["h2", "Comment choisir la scène où commence le jeu ?", "scene-depart"],
  ["bloc", [["ul", [
    "Ouvre la scène voulue, puis touche-la encore dans la partie **{N:SCÈNES}** → **{N:Scène de départ du jeu}**. Elle passe en tête de la liste, avec une ★.",
    "C'est la scène par laquelle commence le jeu créé (APK, jeu web).",
    "**{N:Jouer}**, dans l'éditeur, lance la scène **ouverte**, pour l'essayer tout de suite."]]]],

  ["h2", "À quoi sert la partie « FICHIERS » ?", "fichiers"],
  ["bloc", [["ul", [
    "Tout en bas du panneau **{N:RESSOURCES}** : **tout ce que ton projet contient** (images, sons, polices, animations, vidéos, mouvements, titres, textes…), rangé par sorte, avec **{N:Chercher un fichier…}**.",
    "**{N:Importer (tout)}** ajoute tes propres fichiers et les range tout seul. **+ {N:Dossier}** crée un dossier pour les images ou les sons.",
    "Touche une image : **{N:Poser dans la scène}**, **{N:Retoucher}**, **{N:Renommer}**, **{N:Remplacer}**, **{N:Découper en animations}**, **{N:Supprimer}**. Touche un son pour l'écouter.",
    "**Appui long** sur un fichier : **{N:Renommer}**, **{N:Supprimer}**, et pour une image, un son ou une police **{N:Déplacer vers…}** (dans un dossier). Les objets et les nœuds qui l'utilisent suivent."]]]],

  ["h2", "Comment zoomer et me déplacer dans la scène ?", "zoom-deplacer"],
  ["bloc", [["ul", [
    "**En 2D** : glisse un doigt dans le vide pour déplacer la vue ; écarte ou rapproche **deux doigts** pour zoomer.",
    "**En 3D** : un doigt dans le vide **tourne autour** de la scène ; **deux doigts** zooment et déplacent la vue.",
    "Perdu ? **{N:Vue}** → **{N:Recentrer sur l'écran du jeu}** (en 3D : **{N:Recentrer sur les objets}**). **{N:Vue}** a aussi **{N:Zoom +}** et **{N:Zoom −}**.",
    "Dans le **{N:Blueprint}** : deux doigts aussi, et le bouton **{N:Tout voir}** montre tous les nœuds."]]]],

  ["h2", "À quoi sert le bouton « Vue » ?", "bouton-vue"],
  ["bloc", [["ul", [
    "Il règle ce que **tu** vois dans l'éditeur (pas le jeu) : **{N:Grille aimantée}**, **{N:Recentrer sur l'écran du jeu}**, **{N:Zoom +}**, **{N:Zoom −}**.",
    "En 3D : **{N:Recentrer sur les objets}**, **{N:Utiliser cette vue pour le jeu}** (le jeu commence avec cette vue, s'il n'y a pas de héros que la caméra suit) et **{N:Réglages de la scène 3D…}** (soleil, ciel, brouillard, qualité…).",
    "En 2D, les pointillés montrent l'écran du jeu : ce que verra le joueur."]]]],

  ["h2", "À quoi sert « Grille aimantée » ?", "grille-aimantee"],
  ["bloc", [["ul", [
    "**{N:Vue}** → **{N:Grille aimantée}** : une grille apparaît et, quand tu glisses un objet, il **se cale** sur ses lignes. Pratique pour aligner des plateformes ou des murs.",
    "L'écart entre les lignes se règle dans **{N:Menu}** → **{N:Réglages du jeu}** → **{N:Taille de la grille}** (de 10 à 200).",
    "Touche **{N:Grille aimantée}** encore une fois pour l'enlever."]]]],

  ["h2", "Comment annuler une erreur ?", "annuler"],
  ["bloc", [["ul", [
    "Bouton **{N:Annuler|geste}** en haut de l'éditeur ; **{N:Refaire}** remet ce que tu viens d'annuler. Le **{N:Blueprint}** a aussi ses boutons **{N:Annuler|geste}** et **{N:Refaire}**.",
    "Yop2D se souvient des **60 derniers changements**, tant que tu restes dans la même scène. Si tu changes de scène ou passes au **{N:Blueprint}**, la liste repart de zéro.",
    "**{N:Annuler|geste}** ne fait pas revenir une scène supprimée."]]]],

  ["h2", "Comment poser un post-it dans ma scène ?", "post-it"],
  ["bloc", [["ul", [
    "Dans une scène 2D : **{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Note}**. Écris ton texte dans l'Inspecteur (**{N:Texte}**).",
    "La note est **visible seulement dans l'éditeur** : le joueur ne la voit jamais. Idéal pour te laisser un rappel (« ici, mettre une porte »).",
    "Dans le **{N:Blueprint}**, le bouton **{N:Post-it}** pose une note au milieu des nœuds, et **{N:Cadre}** entoure un groupe de nœuds."]]]],

  ["h2", "À quoi sert « Vérifier mon jeu » ?", "verifier-mon-jeu"],
  ["bloc", [["ul", [
    "**{N:Menu}** → **{N:Vérifier mon jeu}** (ou le bouton **{N:Vérifier}** du **{N:Blueprint}**) : Yop2D lit tout ton jeu, sans rien changer, et cherche les erreurs fréquentes.",
    "**{N:À CORRIGER}** : ce qui empêche un nœud de marcher (aucun objet choisi, variable qui n'existe pas, nœud relié à rien, fichier introuvable…).",
    "**{N:CONSEILS}** : ce qui manque souvent (zone qui ne sert à rien, pas de musique…).",
    "**{N:Voir le nœud}** ou **{N:Voir l'objet}** t'emmène tout droit au problème. Voir aussi [Mon jeu ne marche pas](guide:depannage)."]]]],

  ["h2", "À quoi sert le « Journal » ?", "journal"],
  ["bloc", [["ul", [
    "Il note, avec l'heure, les **messages de ton jeu** et les **problèmes des nœuds** pendant **{N:Jouer}** : pour comprendre ce qui ne marche pas.",
    "Pour l'ouvrir : le bouton **{N:Journal}** en haut à droite pendant la partie, ou **{N:Menu}** → **{N:Journal}**.",
    "Le nœud **{N:Noter dans le journal (pour déboguer)}** y écrit ce que tu veux (ex. la valeur du score) : tu vois si une partie de tes nœuds s'est bien lancée.",
    "**{N:Copier}** copie tout (pour le montrer sur Discord ou à une IA) ; **{N:Effacer}** vide le journal. Le joueur de ton jeu ne le voit jamais."]]]],

  ["h2", "À quoi sert « Demander à une IA » ?", "demander-ia"],
  ["bloc", [["ol", [
    "**{N:Menu}** → **{N:Demander à une IA}** (ou, dans le **{N:Blueprint}**, **{N:Aide}** → **{N:Demander à une IA}**).",
    "Choisis ton IA (ChatGPT, Gemini, Claude…).",
    "Touche **{N:Message pour l'IA}** : Yop2D copie un message qui explique Yop2D à l'IA. Depuis le Blueprint, **{N:Mes nœuds}** copie aussi tes nœuds.",
    "Colle le message dans l'IA, puis écris ce que tu veux faire et ce qui se passe à la place.",
    "Yop2D n'envoie rien tout seul : c'est toi qui colles le texte."]]]],

  ["tip", "Tu ne trouves pas ta question ? Regarde [Où trouver… ?](guide:ou-trouver), [Quelle différence entre… ?](guide:differences) et [Mon jeu ne marche pas](guide:depannage)."]
 ]
}

T["en"] = {
 "titre_page": "Questions about the Yop2D Next editor | Yop2D Next",
 "description": "Make a 2D or 3D game, the Inspector, scenes, files, the view, the grid, undo, the Log, Check my game: the Yop2D Next editor explained, one question at a time.",
 "h1": "Questions about the Yop2D Next editor",
 "carte": ["Questions about the editor", "Scenes, Inspector, view, undo, Log…"],
 "blocs": [
  ["p", "How does the screen where you build your game work? Here are the most asked questions, each with a short answer. Names in **bold** are the ones you see on the screen."],
  ["tip", "A word you don't understand? See [Yop2D words](guide:glossaire). Looking for a button? See [Where is…?](guide:ou-trouver)."],

  ["h2", "How do I make a new game (2D or 3D)?", "nouveau-jeu"],
  ["bloc", [["ol", [
    "On the home screen, tap **{N:Nouveau jeu}** (or **{N:Mes projets}** → **{N:Nouveau jeu}**).",
    "Type the name of your game, then **{N:Créer}**. The editor opens on a first, empty **2D** scene.",
    "For a **3D** game: in the **{N:RESSOURCES}** panel (on the left), **{N:SCÈNES}** part, tap **+** → **{N:Scène 3D}**, give it a name, then **{N:Créer}**.",
    "Tap this 3D scene (already open) → **{N:Scène de départ du jeu}**. You can then delete the first 2D scene.",
    "One game can mix 2D scenes and 3D scenes."]]]],

  ["h2", "What is the Inspector for?", "inspecteur"],
  ["bloc", [["ul", [
    "It is the **{N:INSPECTEUR}** panel, on the right. Tap an object in the scene: the Inspector shows **its settings**.",
    "At the top, its name (tap it to rename the object). Then **{N:⚙ Comportement de l'objet}** (how it moves), **{N:Position et taille}**, **{N:Devant / derrière (Z)}**, **{N:Pour les nœuds (tag, parent)}**, **{N:Réglages de l'objet}** (picture, color, text…).",
    "In a 3D scene, the ⚙ **{N:Scène}** button at the top of the Inspector opens the **{N:Réglages de la scène 3D…}**.",
    "Panel closed? Tap the arrow at the top right of the screen. On a small phone, only one panel opens at a time."]]]],

  ["h2", "What is the list of the scene's objects for?", "liste-objets"],
  ["bloc", [["ul", [
    "In the **{N:RESSOURCES}** panel (on the left), the « OBJECTS OF » part with the name of your scene shows **all the objects** of the scene, even those hidden behind others. The one most in front is at the top.",
    "Tap a name to **choose** the object: its settings open in the Inspector. From 6 objects on, **{N:Filtrer les objets}** finds an object by its name.",
    "On the right of each object: the **eye** (**{N:Visible en jeu}**) and the **padlock** (**{N:Verrouillé (ne bouge pas au doigt)}**).",
    "**Long press** an object, then drag it onto another one: it becomes its **child** (it follows it everywhere). Dropped on empty space: it has no parent any more.",
    "The **+** of the title bar opens the **{N:Ajouter}** window to add one."]]]],

  ["h2", "How do I add, rename, copy or delete a scene?", "scenes"],
  ["bloc", [["ul", [
    "**{N:RESSOURCES}** panel (on the left), **{N:SCÈNES}** part.",
    "**Add**: the **+** of the title bar → **{N:Scène 2D}** or **{N:Scène 3D}** → a name → **{N:Créer}**.",
    "**Open** another scene: tap its name.",
    "Tap the scene that is **already open** for its menu: **{N:Renommer la scène}**, **{N:Dupliquer la scène}**, **{N:Scène de départ du jeu}**, **{N:Supprimer la scène}**. The nodes that name the scene follow its new name.",
    "Careful: deleting a scene also deletes its objects, and **{N:Annuler|geste}** does not bring it back. To go from one scene to another during the game: [Change scene](guide:faire-changer-scene)."]]]],

  ["h2", "How do I choose the scene where the game starts?", "scene-depart"],
  ["bloc", [["ul", [
    "Open the scene you want, then tap it again in the **{N:SCÈNES}** part → **{N:Scène de départ du jeu}**. It moves to the top of the list, with a ★.",
    "The finished game (APK, web game) starts with this scene.",
    "**{N:Jouer}**, in the editor, starts the **open** scene, so you can try it right away."]]]],

  ["h2", "What is the « FILES » part for?", "fichiers"],
  ["bloc", [["ul", [
    "At the very bottom of the **{N:RESSOURCES}** panel: **everything your project contains** (pictures, sounds, fonts, animations, videos, movements, titles, texts…), sorted by kind, with **{N:Chercher un fichier…}**.",
    "**{N:Importer (tout)}** adds your own files and sorts them by itself. **+ {N:Dossier}** makes a folder for pictures or sounds.",
    "Tap a picture: **{N:Poser dans la scène}**, **{N:Retoucher}**, **{N:Renommer}**, **{N:Remplacer}**, **{N:Découper en animations}**, **{N:Supprimer}**. Tap a sound to listen to it.",
    "**Long press** a file: **{N:Renommer}**, **{N:Supprimer}**, and for a picture, a sound or a font **{N:Déplacer vers…}** (into a folder). The objects and nodes that use it follow."]]]],

  ["h2", "How do I zoom and move around the scene?", "zoom-deplacer"],
  ["bloc", [["ul", [
    "**In 2D**: drag one finger on empty space to move the view; spread or pinch **two fingers** to zoom.",
    "**In 3D**: one finger on empty space **turns around** the scene; **two fingers** zoom and move the view.",
    "Lost? **{N:Vue}** → **{N:Recentrer sur l'écran du jeu}** (in 3D: **{N:Recentrer sur les objets}**). **{N:Vue}** also has **{N:Zoom +}** and **{N:Zoom −}**.",
    "In the **{N:Blueprint}**: two fingers too, and the **{N:Tout voir}** button shows all the nodes."]]]],

  ["h2", "What is the « View » button for?", "bouton-vue"],
  ["bloc", [["ul", [
    "It sets what **you** see in the editor (not the game): **{N:Grille aimantée}**, **{N:Recentrer sur l'écran du jeu}**, **{N:Zoom +}**, **{N:Zoom −}**.",
    "In 3D: **{N:Recentrer sur les objets}**, **{N:Utiliser cette vue pour le jeu}** (the game starts with this view, if there is no hero for the camera to follow) and **{N:Réglages de la scène 3D…}** (sun, sky, fog, quality…).",
    "In 2D, the dotted lines show the game screen: what the player will see."]]]],

  ["h2", "What is « Snap to grid » for?", "grille-aimantee"],
  ["bloc", [["ul", [
    "**{N:Vue}** → **{N:Grille aimantée}**: a grid appears and, when you drag an object, it **snaps** to its lines. Handy to line up platforms or walls.",
    "The space between the lines is set in **{N:Menu}** → **{N:Réglages du jeu}** → **{N:Taille de la grille}** (from 10 to 200).",
    "Tap **{N:Grille aimantée}** once more to remove it."]]]],

  ["h2", "How do I undo a mistake?", "annuler"],
  ["bloc", [["ul", [
    "The **{N:Annuler|geste}** button at the top of the editor; **{N:Refaire}** brings back what you just undid. The **{N:Blueprint}** has its own **{N:Annuler|geste}** and **{N:Refaire}** buttons too.",
    "Yop2D remembers the **last 60 changes**, as long as you stay in the same scene. If you change scene or go to the **{N:Blueprint}**, the list starts again from zero.",
    "**{N:Annuler|geste}** does not bring back a deleted scene."]]]],

  ["h2", "How do I put a sticky note in my scene?", "post-it"],
  ["bloc", [["ul", [
    "In a 2D scene: **{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Note}**. Type your text in the Inspector (**{N:Texte}**).",
    "The note is **only visible in the editor**: the player never sees it. Great to leave yourself a reminder (« put a door here »).",
    "In the **{N:Blueprint}**, the **{N:Post-it}** button puts a note among the nodes, and **{N:Cadre}** draws a frame around a group of nodes."]]]],

  ["h2", "What is « Check my game » for?", "verifier-mon-jeu"],
  ["bloc", [["ul", [
    "**{N:Menu}** → **{N:Vérifier mon jeu}** (or the **{N:Vérifier}** button of the **{N:Blueprint}**): Yop2D reads your whole game, without changing anything, and looks for common mistakes.",
    "**{N:À CORRIGER}**: what stops a node from working (no object chosen, a variable that does not exist, a node linked to nothing, a missing file…).",
    "**{N:CONSEILS}**: what is often missing (a zone that is never used, no music…).",
    "**{N:Voir le nœud}** or **{N:Voir l'objet}** takes you straight to the problem. See also [My game doesn't work](guide:depannage)."]]]],

  ["h2", "What is the « Log » for?", "journal"],
  ["bloc", [["ul", [
    "It writes down, with the time, the **messages of your game** and the **problems of the nodes** during **{N:Jouer}**: to understand what does not work.",
    "To open it: the **{N:Journal}** button at the top right during the game, or **{N:Menu}** → **{N:Journal}**.",
    "The **{N:Noter dans le journal (pour déboguer)}** node writes what you want in it (for example the value of the score): you see whether a part of your nodes really ran.",
    "**{N:Copier}** copies everything (to show it on Discord or to an AI); **{N:Effacer}** empties the log. The player of your game never sees it."]]]],

  ["h2", "What is « Ask an AI » for?", "demander-ia"],
  ["bloc", [["ol", [
    "**{N:Menu}** → **{N:Demander à une IA}** (or, in the **{N:Blueprint}**, **{N:Aide}** → **{N:Demander à une IA}**).",
    "Choose your AI (ChatGPT, Gemini, Claude…).",
    "Tap **{N:Message pour l'IA}**: Yop2D copies a message that explains Yop2D to the AI. From the Blueprint, **{N:Mes nœuds}** also copies your nodes.",
    "Paste the message into the AI, then write what you want to do and what happens instead.",
    "Yop2D sends nothing by itself: you are the one who pastes the text."]]]],

  ["tip", "Can't find your question? Look at [Where is…?](guide:ou-trouver), [What is the difference between…?](guide:differences) and [My game doesn't work](guide:depannage)."]
 ]
}
