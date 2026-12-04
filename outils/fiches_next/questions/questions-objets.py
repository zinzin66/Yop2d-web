# Questions « objets et Inspecteur » pour Yop2D Next (fiches O-1 à O-25 de PROPOSITION_FICHES.md). Voir CONSIGNES.md.
# Vérifié dans le code de Next (04/12/2026) : editeur_scene.gd (Inspecteur), jeu.gd / moteur_jeu.gd (nœuds), fenetre_style_ui.gd.
T = {}
T["fr"] = {
 "titre_page": "Questions sur les objets et l'Inspecteur | Yop2D Next",
 "description": "Visible en jeu, verrouillé, tag, objet parent, devant / derrière, taille, apparition, copies, prefabs, zones, détruire : les réglages des objets de Yop2D Next.",
 "h1": "Questions sur les objets et l'Inspecteur",
 "carte": ["Questions sur les objets", "Tag, parent, copies, prefabs, zones, couleur…"],
 "blocs": [
  ["p", "Tu as posé un objet et tu te demandes à quoi servent ses réglages ? Voici les questions les plus posées, avec une réponse courte. Les réglages d'un objet sont dans l'**Inspecteur** : touche l'objet, puis ouvre le panneau **{N:INSPECTEUR}** (flèche en haut à droite). Les noms en **gras** sont ceux que tu vois à l'écran."],
  ["tip", "Un mot que tu ne comprends pas ? Voir [Les mots de Yop2D](guide:glossaire). Tu cherches un bouton ? Voir [Où trouver… ?](guide:ou-trouver)."],

  ["h2", "À quoi sert « {N:Déplaçable avec le doigt (en jeu)} » ?", "deplacable-doigt"],
  ["bloc", [["ul", [
    "Allumé, le **joueur** peut attraper l'objet et le faire glisser au doigt **pendant la partie** (une pièce de puzzle, une carte, un aimant…).",
    "C'est la même chose que le comportement **{N:Glissé avec le doigt}** de **{N:⚙ Comportement de l'objet}**. L'objet s'arrête contre les murs.",
    "Pour réagir quand le joueur le prend ou le lâche : événements **{N:Début du glissement}** et **{N:Fin du glissement}**. Voir [Faire glisser un objet au doigt](guide:faire-glisser)."]]]],

  ["h2", "À quoi sert « {N:Verrouillé (ne bouge pas au doigt)} » ?", "verrouille"],
  ["bloc", [["ul", [
    "C'est le **cadenas**, à droite de l'objet dans la liste des objets du panneau **{N:RESSOURCES}**, et en haut de l'Inspecteur.",
    "Fermé, l'objet ne bougera plus **dans l'éditeur** : tu ne peux plus le déplacer ni changer sa taille au doigt par erreur. Pratique pour un fond ou un grand décor.",
    "Il s'entoure en orange quand tu le choisis. Ça ne change **rien dans le jeu**. Touche encore le cadenas pour le déverrouiller."]]]],

  ["h2", "À quoi sert « {N:Visible en jeu} » ?", "visible-en-jeu"],
  ["bloc", [["ul", [
    "Éteint, l'objet est bien là, mais **caché** au début du jeu. Dans l'éditeur, il est juste plus pâle. C'est aussi l'**œil** à droite de l'objet dans la liste des objets.",
    "Pour le montrer pendant le jeu : nœud **{N:Visibilité}** (Visible = oui). Pour l'animer en même temps, voir plus bas « faire apparaître un objet en douceur ».",
    "Un modèle caché sert souvent à faire des **copies** : les copies, elles, sont visibles. Voir [Cacher et montrer un objet](guide:faire-cacher-montrer)."]]]],

  ["h2", "C'est quoi un tag (famille d'objets) ?", "tag"],
  ["bloc", [["ul", [
    "Un **mot** que tu donnes à plusieurs objets pour les viser **tous d'un coup** : « ennemi », « piece », « mur ». Il se règle dans l'Inspecteur, partie **{N:Pour les nœuds (tag, parent)}**, ligne **{N:Tag (famille d'objets)}**.",
    "Dans les nœuds, choisis « # ennemi » au lieu d'un objet : **{N:Quand un objet touche un tag}**, **{N:Détruire par tag}**, **{N:Pour chaque objet (d'un tag)}**…",
    "Un objet peut avoir plusieurs tags, séparés par des virgules : « ennemi, volant ». Les **copies** gardent le tag de leur modèle.",
    "Pendant le jeu, **{N:Donner un tag (famille d'objets)}** en donne un nouveau. Voir [Comprendre « Sur quoi ? »](guide:faire-sur-quoi)."]]]],

  ["h2", "À quoi sert « {N:Objet Parent} » ?", "objet-parent"],
  ["bloc", [["ul", [
    "L'objet devient l'**enfant** d'un autre : quand le parent bouge, l'enfant le **suit**, dans l'éditeur et dans le jeu. Exemples : un nom ou une barre de vie au-dessus d'un personnage, une épée dans sa main.",
    "Inspecteur, partie **{N:Pour les nœuds (tag, parent)}**, ligne **{N:Objet Parent}** : choisis le parent (**{N:Aucun}** pour le détacher).",
    "Plus rapide : dans la liste des objets, **appui long** sur l'objet, puis glisse-le sur son parent.",
    "Quand le parent est détruit, ses enfants disparaissent avec lui. L'enfant suit la **place** du parent (pas sa rotation)."]]]],

  ["h2", "Comment mettre un objet devant un autre ?", "devant-derriere"],
  ["bloc", [["ul", [
    "Inspecteur, partie **{N:Position et taille}**, ligne **{N:Devant / derrière (Z)}** : **{N:Devant}** le passe devant tous les autres, **{N:Derrière}** derrière tous les autres.",
    "Le nombre au milieu, c'est sa place : **plus il est grand, plus l'objet est devant**.",
    "Pendant le jeu : nœud **{N:Mettre devant / derrière}** (plus grand = devant).",
    "Les objets de l'**{N:Interface (HUD)}** (boutons, score) restent toujours devant la scène."]]]],

  ["h2", "Comment coller un bouton au bord de l'écran ?", "coller-bord"],
  ["bloc", [["ol", [
    "Va dans **{N:Menu}** → **{N:Réglages du jeu}** → **{N:Adapter à l'écran du joueur}** et choisis **{N:Remplir}** (le jeu prend tout l'écran, sans bandes noires).",
    "Touche le bouton, puis dans l'Inspecteur ouvre **{N:Avancé (contour, écran)}** → **{N:Coller au bord de l'écran}**.",
    "Touche la flèche du bord ou du coin voulu (↖ ↑ ↗ ← → ↙ ↓ ↘). « · » = il ne bouge pas.",
    "Sur un téléphone plus allongé que ton jeu, le bouton reste collé à ce bord. Ses enfants le suivent."]]]],

  ["h2", "Comment changer l'image d'un objet ?", "changer-image"],
  ["bloc", [["ul", [
    "Dans l'éditeur : touche l'objet image, puis dans l'Inspecteur, partie **{N:Réglages de l'objet}** : **{N:Changer l'image…}**. **{N:Retoucher l'image…}** ouvre l'outil de retouche (gomme, fond transparent…).",
    "Pendant le jeu : nœud **{N:Changer l'image}** (par exemple une porte fermée qui devient ouverte).",
    "Pour une image qui bouge (marche, saut) : des animations. Voir [Animer selon le mouvement](guide:faire-animations)."]]]],

  ["h2", "Comment changer la taille sans déformer ?", "taille-proportions"],
  ["bloc", [["ul", [
    "Inspecteur, partie **{N:Position et taille}** : touche la petite **chaîne** au bout de la ligne **{N:Taille}** (**{N:Garder les proportions}**). Le message **{N:Proportions gardées}** s'affiche.",
    "Change la largeur : la hauteur suit toute seule, l'image ne s'écrase pas.",
    "Plusieurs objets choisis avec **{N:Choisir}** : la ligne **{N:Taille %}** les agrandit tous ensemble (200 = deux fois plus grands).",
    "Pendant le jeu : nœud **{N:Agrandir / rétrécir}**, avec le **même** nombre pour la taille horizontale et la taille verticale."]]]],

  ["h2", "Comment faire apparaître un objet en douceur ?", "apparition-douce"],
  ["bloc", [["ul", [
    "Inspecteur → **{N:Avancé (contour, écran)}** → **{N:Apparition / disparition animée}** : **{N:Fondu}**, **{N:Glisse depuis le haut}** (ou le bas, la gauche, la droite), **{N:Grandit}**, **{N:Grandit avec un rebond}**. Règle aussi la **{N:Durée (secondes)}**.",
    "L'animation se joue quand un nœud **montre ou cache** l'objet (**{N:Visibilité}**, par exemple). Avec **{N:Aussi au début de la scène}**, elle se joue aussi au départ.",
    "Autre moyen : le nœud **{N:Fondu}** change doucement la transparence (0 = invisible, 1 = normal).",
    "Ce réglage existe pour les objets **2D**."]]]],

  ["h2", "Comment donner des points de vie à un objet ?", "points-de-vie"],
  ["bloc", [["ul", [
    "**En 3D** : Inspecteur, partie **{N:Vie}** → **{N:Points de vie (0 = aucun)}**. **{N:Au-dessus de lui (pendant le jeu)}** peut montrer sa **{N:Barre de vie}**, **{N:Son nom}**, ou **{N:Son nom et sa barre de vie}**. Le nœud **{N:Enlever des points de vie}** les fait baisser ; à zéro, **{N:Quand un objet n'a plus de vie}** part et l'objet disparaît.",
    "**En 2D** : il n'y a pas cette ligne dans l'Inspecteur. Au démarrage, mets **{N:Donner de la vie à l'objet}**, puis **{N:Infliger des dégâts}** à chaque coup (sorties « encore en vie » et « plus de vie ») et **{N:Soigner}** pour une potion. **{N:Enlever des points de vie}** marche aussi sur cette vie. Il n'y a qu'une seule vie : quand elle tombe à zéro, **{N:Quand un objet n'a plus de vie}** part aussi (avec **{N:Infliger des dégâts}** ou **{N:Zone de coup (combat)}** aussi).",
    "Pour la vie du **héros** avec une barre à l'écran : [Faire une barre de vie](guide:faire-barre-vie) ou [3 vies](guide:faire-vies)."]]]],

  ["h2", "Comment donner un son à un objet (cascade, feu) ?", "son-objet"],
  ["bloc", [["ul", [
    "**En 3D** : Inspecteur, partie **{N:SON AUTOUR DE LUI}** → **{N:Son en boucle}** : choisis un son du projet. Règle **{N:S'entend jusqu'à (mètres)}** et **{N:Volume (%)}**.",
    "Pendant le jeu, le son tourne en boucle à la place de l'objet : plus fort quand on s'approche. Pour un son joué une seule fois au même endroit : **{N:Jouer un son à cet endroit (3D)}**.",
    "**En 2D**, ce réglage n'existe pas : utilise les nœuds **{N:Jouer un son}** et **{N:Jouer la musique}**. Voir [Une musique en boucle](guide:faire-musique)."]]]],

  ["h2", "Comment faire briller un objet ?", "briller"],
  ["bloc", [["ul", [
    "**En 2D** : nœud **{N:Halo lumineux}** (couleur et taille du halo), par exemple sur un bonus. Pour une vraie lumière qui éclaire autour (torche, lanterne) : **{N:Source de lumière (torche, lanterne…)}**.",
    "**En 3D**, pour une forme (cube, boule…) : Inspecteur, partie **{N:Matière}** → **{N:Brille (éclaire autour de lui)}** : elle brille de sa couleur (cristal, boule de magie).",
    "Le nœud **{N:Mélange des couleurs (effet lumineux)}** en « Additif » donne aussi un effet de lumière à une flamme. Voir [La nuit et une lampe](guide:faire-nuit-lampe)."]]]],

  ["h2", "À quoi sert une « {N:Zone} » ?", "zone"],
  ["bloc", [["ul", [
    "Un rectangle **invisible dans le jeu** qui sert à **détecter un contact** : une ligne d'arrivée, un piège, une porte de sortie. Bouton **{N:Ajouter}** → **{N:Formes de base}** → **{N:Zone}**.",
    "Quand un objet y entre : événement **{N:Quand un objet en touche un autre}** (A = le héros, B = la zone). Quand il en sort : **{N:Sortie de zone}**.",
    "Donne un tag à plusieurs zones (« piege ») pour toutes les surveiller avec **{N:Quand un objet touche un tag}**.",
    "Elle ne bloque personne. Pour un mur de forme libre, voir la question suivante."]]]],

  ["h2", "À quoi sert « {N:Zone à plusieurs points} » ?", "zone-plusieurs-points"],
  ["bloc", [["ul", [
    "Un **mur** ou un **enclos** de la forme que tu veux (une colline, une grotte, le bord d'un lac). **{N:Ajouter}** → **{N:Formes de base}** → **{N:Zone à plusieurs points}**.",
    "Tire les ronds pour changer la forme ; touche le petit rond entre deux points pour en ajouter un. Éteins **{N:Déplacer}** dans la barre du haut pour voir les ronds.",
    "Le bouton du mode change de sorte : **{N:Mode : interdit d'entrer (mur)}** ou **{N:Mode : interdit de sortir (enclos)}**. Le héros et les ennemis respectent la limite. On peut aussi se poser et marcher dessus, comme sur un sol (une colline) ; la **{N:Patrouille (va-et-vient)}** fait demi-tour à son bord au lieu de tomber.",
    "Elle est invisible en jeu. Pour en faire un sol que l'on voit : **{N:Terrain : invisible en jeu  (touche pour le remplir)}**."]]]],

  ["h2", "C'est quoi un prefab ?", "prefab"],
  ["bloc", [["ul", [
    "Une **scène posée comme un seul objet** dans une autre scène : un ennemi, un bouton, une maison… fait **une fois**, posé **partout**.",
    "**{N:Ajouter}** → **{N:Prefabs}** → **{N:Prefab (une scène posée ici)}** : choisis la scène à poser, ou **{N:Nouvelle scène vide pour ce prefab}**.",
    "**{N:Modifier sa scène}** (Inspecteur) ouvre sa scène : **{N:Ce que tu changes dans sa scène change tous ses exemplaires.}** Ses nœuds marchent dans chaque exemplaire.",
    "Pendant le jeu : **{N:Placer une copie d'une scène}** en pose un nouveau, **{N:Détruire les copies d'une scène}** les enlève."]]]],

  ["h2", "Comment donner des valeurs différentes à chaque exemplaire d'un prefab ?", "prefab-valeurs"],
  ["bloc", [["ul", [
    "Dans l'Inspecteur d'un prefab, la partie **{N:VALEURS DE CET EXEMPLAIRE}** permet de changer la valeur de départ des variables **propres à sa scène**.",
    "Mais Yop2D Next ne sait pas encore **créer** ces variables de scène : cette partie n'apparaît que pour un projet importé de l'ancien Yop2D qui en avait.",
    "En attendant : pour un exemplaire vraiment différent (plus rapide, autre couleur), copie sa scène avec **{N:Dupliquer la scène}**, change la copie, et pose ce nouveau prefab."]]]],

  ["h2", "Comment créer des copies d'un objet pendant le jeu ?", "creer-copies"],
  ["bloc", [["ul", [
    "Pose un objet **modèle** (souvent caché : **{N:Visible en jeu}** éteint), puis choisis un de ces 4 nœuds :",
    "**{N:Créer un objet}** : copie l'objet de la ligne **{N:Objet}** et la pose à la position X, Y. Pratique pour copier **{N:L'objet impliqué (l'objet touché)}**.",
    "**{N:Créer une copie de l'objet}** : pareil, mais le modèle se choisit dans **{N:Objet B}**. Exemple : une pierre qui tombe à un endroit au hasard, X = `random(0, 800)`.",
    "**{N:Faire apparaître une copie sur un objet}** : pas de X, Y. La copie de **{N:Objet B}** (le modèle) apparaît au **milieu** de l'objet A (un canon, une porte), tournée comme lui.",
    "**{N:Placer une copie d'une scène}** : copie toute une **scène** (un prefab) avec ses objets et ses nœuds, à X, Y. On les enlève avec **{N:Détruire les copies d'une scène}**."]],
   ["ul", [
    "Avec les 3 premiers, la copie devient **{N:L'objet impliqué (l'objet touché)}** : le nœud suivant peut la régler (vitesse, animation…). Elle est visible et devant les autres.",
    "La copie a un **autre nom** que le modèle mais garde son **tag** : pour la faire réagir (contact, toucher), vise le tag (« # ennemi »), pas le nom.",
    "Pour lancer un projectile, il y a aussi **{N:Tirer un objet}** : voir [Tirer](guide:faire-tirer). Pour des ennemis qui arrivent sans arrêt : [Faire apparaître des ennemis](guide:faire-apparitions)."]]]],

  ["h2", "Comment détruire un objet (ou tous les ennemis) ?", "detruire"],
  ["bloc", [["ul", [
    "Un seul objet : **{N:Détruire un objet}**. Après un contact, choisis **{N:L'objet impliqué (l'objet touché)}** pour détruire la pièce ou l'ennemi touché.",
    "Tous les objets d'une famille : **{N:Détruire par tag}** (par exemple le tag « ennemi » pour une bombe).",
    "Plus tard : **{N:Détruire l'objet après un délai (secondes)}** (une explosion qui disparaît après 0,5 seconde).",
    "Ses enfants (**{N:Objet Parent}**) disparaissent avec lui. Les copies d'un prefab : **{N:Détruire les copies d'une scène}**."]]]],

  ["h2", "Comment arrondir les angles ?", "arrondir-angles"],
  ["bloc", [["ul", [
    "Un **élément d'interface** (bouton, panneau, liste…) : Inspecteur → **{N:Réglages et style…}** → **{N:Forme}** : **{N:Coins arrondis}**, puis **{N:Arrondi des coins}**. Il y a aussi **{N:Pilule}** et **{N:Rond}**.",
    "Une **{N:Zone à plusieurs points}** (colline, rampe) : Inspecteur → **{N:Arrondir les angles…}** : **{N:Un peu (petite courbe)}**, **{N:Moyen}** ou **{N:Beaucoup (grande courbe, rampe)}**.",
    "Une **image** simple ne s'arrondit pas dans Yop2D Next : prépare-la arrondie (avec des coins transparents) avant de l'importer."]]]],

  ["h2", "Comment changer la couleur d'un objet en jeu ?", "changer-couleur"],
  ["bloc", [["ul", [
    "Une **forme** (carré, rond), un **texte** ou un bouton : nœud **{N:Modifier la couleur}**. Écris un nom (rouge, vert, bleu, jaune, noir, blanc…) ou un code comme `#FF8800`.",
    "Une **image** : **{N:Modifier la couleur}** la teinte de la couleur choisie (blanc = ses vraies couleurs). Utilise **{N:Filtre de couleur}** (noir et blanc, sépia, inversion ; « Aucun » pour revenir), ou **{N:Couleur d'équipe (remplace le rose du dessin)}** pour colorer une partie du dessin.",
    "Pour qu'elle devienne transparente : **{N:Fondu}** ou **{N:Transparence}**."]]]],

  ["h2", "Comment faire clignoter un objet (quand il est touché) ?", "clignoter"],
  ["bloc", [["ul", [
    "Nœud **{N:Clignoter}** : choisis l'objet, la vitesse et la durée **en millisecondes** (1000 = 1 seconde ; 0 = sans fin). Un autre **{N:Clignoter}** réglé pour arrêter le stoppe.",
    "Le clignotement ne rend **pas** invincible tout seul. Pour ça : une variable « invincible » mise à 1 au moment du coup, **{N:Attendre}** 1 seconde, puis remise à 0.",
    "Avant d'enlever une vie, **{N:Si une variable…}** vérifie que « invincible » vaut 0. Voir [3 vies](guide:faire-vies)."]]]],

  ["h2", "Comment retourner une image (regarder à gauche) ?", "retourner-image"],
  ["bloc", [["ul", [
    "Un **personnage** qui bouge avec **{N:⚙ Comportement de l'objet}** (**{N:Personnage de plateforme}**, **{N:Patrouille (va-et-vient)}**, **{N:Personnage vu de dessus}**) se retourne **tout seul**. Dis seulement de quel côté regarde ton dessin : **{N:Son image regarde}** **{N:à gauche}** ou **{N:à droite}**.",
    "Sinon : nœud **{N:Effet miroir (retourner)}** (Horizontal = gauche / droite, Vertical = haut / bas). Réglage **{N:Sens}** : « Inverser (change à chaque fois) » retourne l'image à chaque passage (deux fois = retour au départ) ; « Retourné » la met toujours à l'envers ; « À l'endroit (normal) » la remet comme au départ.",
    "Pour choisir un côté précis, **{N:Modifier une propriété}** : la taille horizontale à -1 (retournée) ou à 1 (normale)."]]]],

  ["h2", "Comment faire tourner un objet sans arrêt ?", "tourner-continu"],
  ["bloc", [["ul", [
    "Nœud **{N:Faire tourner l'objet en continu}**, par exemple dans **{N:Au démarrage}** : vitesse en degrés par seconde (360 = un tour par seconde, négatif = dans l'autre sens, 0 = arrêter). Une scie, une roue, une hélice.",
    "**En 3D**, pour une pièce ou un bonus : Inspecteur → **{N:Tourne sur lui-même (degrés par seconde)}** (objet décor ou traversable). Pour tourner d'un angle précis : **{N:Tourner (3D)}**.",
    "La rotation s'arrête quand le jeu est en pause."]]]],

  ["h2", "Comment accrocher un objet à un autre en jeu ?", "accrocher"],
  ["bloc", [["ul", [
    "Pour qu'un objet en **suive** un autre : **{N:Lier deux objets}** (A = celui qui suit, B = celui qu'il suit). C'est l'**{N:Objet Parent}** de l'Inspecteur, mais pendant le jeu. A suit B quand il bouge **et quand il tourne**. Pour le lâcher : le même nœud, réglage **Action** = « Détacher : A ne suit plus personne ».",
    "Avec la **physique** (pendule, pont, corde, voiture) : **{N:Relier deux objets}** en 2D (les deux objets ont le comportement physique), **{N:Attacher deux objets (3D)}** en 3D ; **{N:Couper une liaison}** ou **{N:Détacher (3D)}** pour décrocher.",
    "**En 3D**, une épée ou une torche dans la main d'un personnage animé : **{N:Accrocher à une main (3D)}**."]]]],

  ["tip", "Tu ne trouves pas ? Regarde les [fiches « Comment faire ? »](comment-faire.html) et [Mon jeu ne marche pas](guide:depannage)."]]}

T["en"] = {
 "titre_page": "Questions about objects and the Inspector | Yop2D Next",
 "description": "Visible in game, locked, tag, parent object, front / back, size, appearing, copies, prefabs, zones, destroying: the object settings of Yop2D Next.",
 "h1": "Questions about objects and the Inspector",
 "carte": ["Questions about objects", "Tag, parent, copies, prefabs, zones, color…"],
 "blocs": [
  ["p", "You placed an object and wonder what its settings are for? Here are the most asked questions, with a short answer. An object's settings are in the **Inspector**: tap the object, then open the **{N:INSPECTEUR}** panel (arrow at the top right). Names in **bold** are the ones you see on the screen."],
  ["tip", "A word you don't understand? See [Yop2D words](guide:glossaire). Looking for a button? See [Where is…?](guide:ou-trouver)."],

  ["h2", "What is « {N:Déplaçable avec le doigt (en jeu)} » for?", "deplacable-doigt"],
  ["bloc", [["ul", [
    "When on, the **player** can grab the object and drag it with a finger **during the game** (a puzzle piece, a card, a magnet…).",
    "It is the same as the **{N:Glissé avec le doigt}** behavior in **{N:⚙ Comportement de l'objet}**. The object stops against walls.",
    "To react when the player picks it up or lets it go: events **{N:Début du glissement}** and **{N:Fin du glissement}**. See [Drag an object with a finger](guide:faire-glisser)."]]]],

  ["h2", "What is « {N:Verrouillé (ne bouge pas au doigt)} » for?", "verrouille"],
  ["bloc", [["ul", [
    "It is the **padlock**, to the right of the object in the object list of the **{N:RESSOURCES}** panel, and at the top of the Inspector.",
    "When closed, the object no longer moves **in the editor**: you can't move it or resize it with your finger by mistake. Handy for a background or a big scenery.",
    "It gets an orange frame when you select it. It changes **nothing in the game**. Tap the padlock again to unlock it."]]]],

  ["h2", "What is « {N:Visible en jeu} » for?", "visible-en-jeu"],
  ["bloc", [["ul", [
    "When off, the object is there, but **hidden** when the game starts. In the editor, it is just paler. It is also the **eye** to the right of the object in the object list.",
    "To show it during the game: node **{N:Visibilité}** (Visible = yes). To animate it at the same time, see « make an object appear smoothly » below.",
    "A hidden model is often used to make **copies**: the copies are visible. See [Hide and show an object](guide:faire-cacher-montrer)."]]]],

  ["h2", "What is a tag (object family)?", "tag"],
  ["bloc", [["ul", [
    "A **word** you give to several objects to target them **all at once**: « enemy », « coin », « wall ». Set it in the Inspector, part **{N:Pour les nœuds (tag, parent)}**, line **{N:Tag (famille d'objets)}**.",
    "In the nodes, choose « # enemy » instead of an object: **{N:Quand un objet touche un tag}**, **{N:Détruire par tag}**, **{N:Pour chaque objet (d'un tag)}**…",
    "An object can have several tags, separated by commas: « enemy, flying ». **Copies** keep the tag of their model.",
    "During the game, **{N:Donner un tag (famille d'objets)}** gives a new one. See [Understand « On what? »](guide:faire-sur-quoi)."]]]],

  ["h2", "What is « {N:Objet Parent} » for?", "objet-parent"],
  ["bloc", [["ul", [
    "The object becomes the **child** of another one: when the parent moves, the child **follows** it, in the editor and in the game. Examples: a name or a health bar above a character, a sword in their hand.",
    "Inspector, part **{N:Pour les nœuds (tag, parent)}**, line **{N:Objet Parent}**: choose the parent (**{N:Aucun}** to detach it).",
    "Faster: in the object list, **long press** the object, then drag it onto its parent.",
    "When the parent is destroyed, its children disappear with it. The child follows the parent's **position** (not its rotation)."]]]],

  ["h2", "How do I put an object in front of another?", "devant-derriere"],
  ["bloc", [["ul", [
    "Inspector, part **{N:Position et taille}**, line **{N:Devant / derrière (Z)}**: **{N:Devant}** puts it in front of all the others, **{N:Derrière}** behind all the others.",
    "The number in the middle is its place: **the bigger it is, the more the object is in front**.",
    "During the game: node **{N:Mettre devant / derrière}** (bigger = in front).",
    "Objects of the **{N:Interface (HUD)}** (buttons, score) always stay in front of the scene."]]]],

  ["h2", "How do I stick a button to the edge of the screen?", "coller-bord"],
  ["bloc", [["ol", [
    "Go to **{N:Menu}** → **{N:Réglages du jeu}** → **{N:Adapter à l'écran du joueur}** and choose **{N:Remplir}** (the game uses the whole screen, without black bars).",
    "Tap the button, then in the Inspector open **{N:Avancé (contour, écran)}** → **{N:Coller au bord de l'écran}**.",
    "Tap the arrow of the edge or corner you want (↖ ↑ ↗ ← → ↙ ↓ ↘). « · » = it doesn't move.",
    "On a phone longer than your game, the button stays stuck to that edge. Its children follow it."]]]],

  ["h2", "How do I change the image of an object?", "changer-image"],
  ["bloc", [["ul", [
    "In the editor: tap the image object, then in the Inspector, part **{N:Réglages de l'objet}**: **{N:Changer l'image…}**. **{N:Retoucher l'image…}** opens the retouch tool (eraser, transparent background…).",
    "During the game: node **{N:Changer l'image}** (for example a closed door that becomes open).",
    "For an image that moves (walk, jump): animations. See [Animate with the movement](guide:faire-animations)."]]]],

  ["h2", "How do I change the size without stretching?", "taille-proportions"],
  ["bloc", [["ul", [
    "Inspector, part **{N:Position et taille}**: tap the small **chain** at the end of the **{N:Taille}** line (**{N:Garder les proportions}**). The message **{N:Proportions gardées}** appears.",
    "Change the width: the height follows by itself, the image is not squashed.",
    "Several objects selected with **{N:Choisir}**: the **{N:Taille %}** line enlarges them all together (200 = twice as big).",
    "During the game: node **{N:Agrandir / rétrécir}**, with the **same** number for the horizontal size and the vertical size."]]]],

  ["h2", "How do I make an object appear smoothly?", "apparition-douce"],
  ["bloc", [["ul", [
    "Inspector → **{N:Avancé (contour, écran)}** → **{N:Apparition / disparition animée}**: **{N:Fondu}**, **{N:Glisse depuis le haut}** (or bottom, left, right), **{N:Grandit}**, **{N:Grandit avec un rebond}**. Also set the **{N:Durée (secondes)}**.",
    "The animation plays when a node **shows or hides** the object (**{N:Visibilité}**, for example). With **{N:Aussi au début de la scène}**, it also plays at the start.",
    "Another way: the **{N:Fondu}** node changes the transparency smoothly (0 = invisible, 1 = normal).",
    "This setting exists for **2D** objects."]]]],

  ["h2", "How do I give health points to an object?", "points-de-vie"],
  ["bloc", [["ul", [
    "**In 3D**: Inspector, part **{N:Vie}** → **{N:Points de vie (0 = aucun)}**. **{N:Au-dessus de lui (pendant le jeu)}** can show its **{N:Barre de vie}**, **{N:Son nom}**, or **{N:Son nom et sa barre de vie}**. The **{N:Enlever des points de vie}** node lowers them; at zero, **{N:Quand un objet n'a plus de vie}** starts and the object disappears.",
    "**In 2D**: this line is not in the Inspector. At start, use **{N:Donner de la vie à l'objet}**, then **{N:Infliger des dégâts}** at each hit (outputs « still alive » and « no more life ») and **{N:Soigner}** for a potion. **{N:Enlever des points de vie}** also works on this life. There is only one life: when it drops to zero, **{N:Quand un objet n'a plus de vie}** starts too (also with **{N:Infliger des dégâts}** or **{N:Zone de coup (combat)}**).",
    "For the **hero**'s life with a bar on the screen: [Make a health bar](guide:faire-barre-vie) or [3 lives](guide:faire-vies)."]]]],

  ["h2", "How do I give a sound to an object (waterfall, fire)?", "son-objet"],
  ["bloc", [["ul", [
    "**In 3D**: Inspector, part **{N:SON AUTOUR DE LUI}** → **{N:Son en boucle}**: choose a sound of the project. Set **{N:S'entend jusqu'à (mètres)}** and **{N:Volume (%)}**.",
    "During the game, the sound loops where the object is: louder when you get closer. For a sound played only once at the same place: **{N:Jouer un son à cet endroit (3D)}**.",
    "**In 2D**, this setting doesn't exist: use the **{N:Jouer un son}** and **{N:Jouer la musique}** nodes. See [Looping music](guide:faire-musique)."]]]],

  ["h2", "How do I make an object glow?", "briller"],
  ["bloc", [["ul", [
    "**In 2D**: node **{N:Halo lumineux}** (color and size of the glow), for example on a bonus. For a real light that lights up around it (torch, lantern): **{N:Source de lumière (torche, lanterne…)}**.",
    "**In 3D**, for a shape (cube, ball…): Inspector, part **{N:Matière}** → **{N:Brille (éclaire autour de lui)}**: it glows with its color (crystal, magic ball).",
    "The **{N:Mélange des couleurs (effet lumineux)}** node set to « Additive » also gives a light effect to a flame. See [Night and a lamp](guide:faire-nuit-lampe)."]]]],

  ["h2", "What is a « {N:Zone} » for?", "zone"],
  ["bloc", [["ul", [
    "A rectangle **invisible in the game** used to **detect a contact**: a finish line, a trap, an exit door. Button **{N:Ajouter}** → **{N:Formes de base}** → **{N:Zone}**.",
    "When an object enters it: event **{N:Quand un objet en touche un autre}** (A = the hero, B = the zone). When it leaves: **{N:Sortie de zone}**.",
    "Give a tag to several zones (« trap ») to watch them all with **{N:Quand un objet touche un tag}**.",
    "It doesn't block anyone. For a wall of free shape, see the next question."]]]],

  ["h2", "What is « {N:Zone à plusieurs points} » for?", "zone-plusieurs-points"],
  ["bloc", [["ul", [
    "A **wall** or an **enclosure** of the shape you want (a hill, a cave, the edge of a lake). **{N:Ajouter}** → **{N:Formes de base}** → **{N:Zone à plusieurs points}**.",
    "Drag the circles to change the shape; tap the small circle between two points to add one. Turn off **{N:Déplacer}** in the top bar to see the circles.",
    "The mode button switches between **{N:Mode : interdit d'entrer (mur)}** and **{N:Mode : interdit de sortir (enclos)}**. The hero and the enemies respect the limit. You can also land and walk on it, like on a ground (a hill); **{N:Patrouille (va-et-vient)}** turns around at its edge instead of falling.",
    "It is invisible in the game. To make it a ground you can see: **{N:Terrain : invisible en jeu  (touche pour le remplir)}**."]]]],

  ["h2", "What is a prefab?", "prefab"],
  ["bloc", [["ul", [
    "A **scene placed as a single object** in another scene: an enemy, a button, a house… made **once**, placed **everywhere**.",
    "**{N:Ajouter}** → **{N:Prefabs}** → **{N:Prefab (une scène posée ici)}**: choose the scene to place, or **{N:Nouvelle scène vide pour ce prefab}**.",
    "**{N:Modifier sa scène}** (Inspector) opens its scene: **{N:Ce que tu changes dans sa scène change tous ses exemplaires.}** Its nodes work in every copy.",
    "During the game: **{N:Placer une copie d'une scène}** places a new one, **{N:Détruire les copies d'une scène}** removes them."]]]],

  ["h2", "How do I give different values to each copy of a prefab?", "prefab-valeurs"],
  ["bloc", [["ul", [
    "In a prefab's Inspector, the **{N:VALEURS DE CET EXEMPLAIRE}** part lets you change the starting value of the variables **of its own scene**.",
    "But Yop2D Next can't **create** these scene variables yet: this part only appears for a project imported from the old Yop2D that had some.",
    "Meanwhile: for a really different copy (faster, other color), copy its scene with **{N:Dupliquer la scène}**, change the copy, and place this new prefab."]]]],

  ["h2", "How do I create copies of an object during the game?", "creer-copies"],
  ["bloc", [["ul", [
    "Place a **model** object (often hidden: **{N:Visible en jeu}** off), then choose one of these 4 nodes:",
    "**{N:Créer un objet}**: copies the object of the **{N:Objet}** line and places it at position X, Y. Handy to copy **{N:L'objet impliqué (l'objet touché)}**.",
    "**{N:Créer une copie de l'objet}**: the same, but the model is chosen in **{N:Objet B}**. Example: a stone that falls at a random place, X = `random(0, 800)`.",
    "**{N:Faire apparaître une copie sur un objet}**: no X, Y. The copy of **{N:Objet B}** (the model) appears in the **middle** of object A (a cannon, a door), turned like it.",
    "**{N:Placer une copie d'une scène}**: copies a whole **scene** (a prefab) with its objects and its nodes, at X, Y. Remove them with **{N:Détruire les copies d'une scène}**."]],
   ["ul", [
    "With the first 3, the copy becomes **{N:L'objet impliqué (l'objet touché)}**: the next node can set it up (speed, animation…). It is visible and in front of the others.",
    "The copy has **another name** than the model but keeps its **tag**: to make it react (contact, touch), target the tag (« # enemy »), not the name.",
    "To launch a projectile, there is also **{N:Tirer un objet}**: see [Shoot](guide:faire-tirer). For enemies that keep coming: [Make enemies appear](guide:faire-apparitions)."]]]],

  ["h2", "How do I destroy an object (or all the enemies)?", "detruire"],
  ["bloc", [["ul", [
    "One object: **{N:Détruire un objet}**. After a contact, choose **{N:L'objet impliqué (l'objet touché)}** to destroy the coin or the enemy that was touched.",
    "All the objects of a family: **{N:Détruire par tag}** (for example the tag « enemy » for a bomb).",
    "Later: **{N:Détruire l'objet après un délai (secondes)}** (an explosion that disappears after 0.5 second).",
    "Its children (**{N:Objet Parent}**) disappear with it. The copies of a prefab: **{N:Détruire les copies d'une scène}**."]]]],

  ["h2", "How do I round the corners?", "arrondir-angles"],
  ["bloc", [["ul", [
    "An **interface element** (button, panel, list…): Inspector → **{N:Réglages et style…}** → **{N:Forme}**: **{N:Coins arrondis}**, then **{N:Arrondi des coins}**. There are also **{N:Pilule}** and **{N:Rond}**.",
    "A **{N:Zone à plusieurs points}** (hill, ramp): Inspector → **{N:Arrondir les angles…}**: **{N:Un peu (petite courbe)}**, **{N:Moyen}** or **{N:Beaucoup (grande courbe, rampe)}**.",
    "A simple **image** can't be rounded in Yop2D Next: prepare it rounded (with transparent corners) before importing it."]]]],

  ["h2", "How do I change the color of an object in the game?", "changer-couleur"],
  ["bloc", [["ul", [
    "A **shape** (square, circle), a **text** or a button: node **{N:Modifier la couleur}**. Write a name (red, green, blue, yellow, black, white…) or a code like `#FF8800`.",
    "An **image**: **{N:Modifier la couleur}** tints it with the chosen color (white = its real colors). Use **{N:Filtre de couleur}** (black and white, sepia, inversion; « None » to go back), or **{N:Couleur d'équipe (remplace le rose du dessin)}** to color a part of the drawing.",
    "To make it transparent: **{N:Fondu}** or **{N:Transparence}**."]]]],

  ["h2", "How do I make an object blink (when it is hit)?", "clignoter"],
  ["bloc", [["ul", [
    "Node **{N:Clignoter}**: choose the object, the speed and the duration **in milliseconds** (1000 = 1 second; 0 = endless). Another **{N:Clignoter}** set to stop stops it.",
    "Blinking does **not** make it invincible by itself. For that: a variable « invincible » set to 1 when it is hit, **{N:Attendre}** 1 second, then set back to 0.",
    "Before removing a life, **{N:Si une variable…}** checks that « invincible » is 0. See [3 lives](guide:faire-vies)."]]]],

  ["h2", "How do I flip an image (look to the left)?", "retourner-image"],
  ["bloc", [["ul", [
    "A **character** that moves with **{N:⚙ Comportement de l'objet}** (**{N:Personnage de plateforme}**, **{N:Patrouille (va-et-vient)}**, **{N:Personnage vu de dessus}**) turns around **by itself**. Just say which way your drawing looks: **{N:Son image regarde}** **{N:à gauche}** or **{N:à droite}**.",
    "Otherwise: node **{N:Effet miroir (retourner)}** (Horizontal = left / right, Vertical = up / down). **{N:Sens}** setting: “Flip (changes each time)” flips the image each time it runs (twice = back to the start); “Flipped” always turns it the other way; “Normal way” puts it back as it was.",
    "To choose a precise side, **{N:Modifier une propriété}**: the horizontal size at -1 (flipped) or at 1 (normal)."]]]],

  ["h2", "How do I make an object spin non-stop?", "tourner-continu"],
  ["bloc", [["ul", [
    "Node **{N:Faire tourner l'objet en continu}**, for example in **{N:Au démarrage}**: speed in degrees per second (360 = one turn per second, negative = the other way, 0 = stop). A saw, a wheel, a propeller.",
    "**In 3D**, for a coin or a bonus: Inspector → **{N:Tourne sur lui-même (degrés par seconde)}** (scenery or pass-through object). To turn by a precise angle: **{N:Tourner (3D)}**.",
    "The spinning stops when the game is paused."]]]],

  ["h2", "How do I attach an object to another one in the game?", "accrocher"],
  ["bloc", [["ul", [
    "So that an object **follows** another one: **{N:Lier deux objets}** (A = the one that follows, B = the one it follows). It is the **{N:Objet Parent}** of the Inspector, but during the game. A follows B when B moves **and when it turns**. To let go: the same node, **Action** setting = “Detach: A no longer follows anything”.",
    "With **physics** (pendulum, bridge, rope, car): **{N:Relier deux objets}** in 2D (both objects have the physics behavior), **{N:Attacher deux objets (3D)}** in 3D; **{N:Couper une liaison}** or **{N:Détacher (3D)}** to unhook.",
    "**In 3D**, a sword or a torch in the hand of an animated character: **{N:Accrocher à une main (3D)}**."]]]],

  ["tip", "Can't find it? Look at the [« How to? » sheets](comment-faire.html) and [My game doesn't work](guide:depannage)."]]}
