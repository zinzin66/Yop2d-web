"""Les RÉGLAGES de YopNext pour la page « Je veux faire… » : une fiche par réglage de l'Inspecteur (fenêtre « Réglages ») et de « Comportement », et de la fenêtre
« Écran du jeu » (lieu 'ecran', menu Projet).

G(identifiant, lieu, noms, {langue: (explication, visible seulement si… ou None, mots proches[, titre])})
  lieu   : une clé de LIEUX (le chemin est écrit tout seul) ; 'compo' = fenêtre « Comportement »
  noms   : les textes français EXACTS de YopNext que la fiche explique ; le premier est le titre (traduit tout seul). Une icône sans texte : [] + un titre.
Pour le lieu 'compo', l'identifiant est 'c-' + la clé du réglage dans REGLAGES_COMPO ; les façons de bouger, « 2D seulement », la valeur de départ et les
choix sont ajoutés tout seuls d'après reglages.json. Les choix des menus de l'Inspecteur aussi.
{N:nom français} = le nom exact de YopNext dans la langue de la page.
Les mots proches sont ce que les gens TAPENT, pas les noms de YopNext.

CONTRÔLE : python3 outils/generer_reglages_yopd.py <clone de YopNext>   lit le code de YopNext, refait reglages.json et dit quel réglage n'a pas de fiche.
"""

LIEUX = [  # (clé, titre du groupe, chemin après « choisis l'objet »)
    ('haut', {'fr': "Tout en haut", 'en': "At the top"}, ['Réglages']),
    ('place', {'fr': "{N:Place}", 'en': "{N:Place}"}, ['Réglages', 'Place']),
    ('apparence', {'fr': "{N:Apparence}", 'en': "{N:Apparence}"}, ['Réglages', 'Apparence']),
    ('comportement', {'fr': "{N:Comportement}", 'en': "{N:Comportement}"}, ['Réglages', 'Comportement']),
    ('compo', {'fr': "Fenêtre {N:Comportement}", 'en': "{N:Comportement} window"}, ['Réglages', 'Comportement', 'Réglages...']),
    ('variables', {'fr': "{N:Variables}", 'en': "{N:Variables}"}, ['Réglages', 'Variables']),
    ('ecran', {'fr': "{N:Écran du jeu}", 'en': "{N:Écran du jeu}"}, ['Projet', 'Écran du jeu...']),   # tout le projet, pas un objet
]

TEXTES_REGLAGES = {
    'fr': dict(titre="Le réglage", tous="Réglages", objet="Réglages d'un objet", projet="en haut à gauche", choisir="Choisis l'objet dans la scène", droite="à droite", haut="tout en haut", seulement="Visible seulement :",
               facons="pour", deuxd="en 2D", troisd="en 3D", depart="Au départ :", choix="Choix :", coche="coché", pas_coche="pas coché",
               verbes="changer modifier régler rendre donner choisir voir trouver trouve réglage option trop x"),   # verbes : ignorés pour chercher un réglage
    'en': dict(titre="The setting", tous="Settings", objet="Object settings", projet="top left", choisir="Pick the object in the scene", droite="on the right", haut="at the top", seulement="Only shown:",
               facons="for", deuxd="in 2D", troisd="in 3D", depart="At first:", choix="Choices:", coche="ticked", pas_coche="not ticked",
               verbes="change edit set adjust give choose pick see find setting option put another too x"),
}

# Textes du code de YopNext qui n'ont pas besoin de fiche : lettres des axes, titres de fenêtre et de colonne, boutons déjà expliqués ailleurs
SANS_FICHE = {'X', 'Y', '+', '−', '—', 'Auto', 'Aucun', 'Réglages', 'Automatique', "Rien à régler ici."}

REGLAGES = []


def G(ident, lieu, noms, textes):
    REGLAGES.append(dict(id=ident, lieu=lieu, noms=list(noms), textes=textes))


# ---------- En haut de l'Inspecteur
G('renommer', 'haut', [], {
    'fr': ("Touche le crayon, sous le nom de l'objet. Les nœuds qui utilisent cet objet suivent le nouveau nom.", None,
           "renommer nom nommer appeler rebaptiser crayon", "Renommer (l'icône crayon)"),
    'en': ("Tap the pencil, under the object's name. The nodes that use this object follow the new name.", None,
           "rename name pencil", "Rename (the pencil icon)")})
G('changer-image', 'haut', [], {
    'fr': ("Touche l'icône à côté du crayon, puis choisis une autre image (ou un autre modèle en 3D). L'objet garde son nom, sa place, ses réglages et ses nœuds.",
           "pour une image, une forme ou un modèle 3D (pas pour un texte ou un élément d'interface).",
           "changer remplacer image dessin skin apparence modèle sprite autre", "Changer l'image ou le modèle (l'icône à côté du crayon)"),
    'en': ("Tap the icon next to the pencil, then pick another image (or another model in 3D). The object keeps its name, place, settings and nodes.",
           "for an image, a shape or a 3D model (not for a text or an interface element).",
           "change replace swap image picture skin model sprite another", "Change the image or the model (the icon next to the pencil)")})
G('matieres', 'haut', [], {
    'fr': ("Touche l'icône en forme de boule brillante : couleur, métal, reflets, relief du modèle.", "en 3D, pour un modèle ou une forme.",
           "matière matières métal métallique brillant brillance reflet reflets relief texture verre plastique réaliste mat", "Matières (l'icône boule brillante)"),
    'en': ("Tap the shiny ball icon: colour, metal, reflections and relief of the model.", "in 3D, for a model or a shape.",
           "material materials metal metallic shiny shine gloss reflection relief texture glass plastic realistic matte", "Materials (the shiny ball icon)")})
G('retouche', 'haut', [], {
    'fr': ("Touche le pinceau : l'outil {N:Retouche...} s'ouvre avec cette image. On peut gommer, effacer un fond, rogner, changer les couleurs.",
           "en 2D, pour une image de ton projet.", "retoucher retouche gomme gommer pinceau rogner découper fond blanc effacer image", "Retoucher l'image (l'icône pinceau)"),
    'en': ("Tap the brush: the {N:Retouche...} tool opens with this image. You can erase, remove a background, crop, change the colours.",
           "in 2D, for an image of your project.", "retouch eraser erase brush crop cut white background remove image", "Retouch the image (the brush icon)")})
G('tag', 'haut', ['Tag'], {
    'fr': ("Une étiquette pour ranger des objets dans un groupe, par exemple « ennemi ». Les nœuds comme « {N:Quand touche un tag} » agissent alors sur tout le "
           "groupe. Pour plusieurs tags, sépare-les par des virgules.", None, "tag tags étiquette groupe catégorie famille regrouper ennemis tous"),
    'en': ("A label that puts objects in a group, for example “enemy”. Nodes such as “{N:Quand touche un tag}” then work on the whole group. "
           "For several tags, separate them with commas.", None, "tag tags label group category family enemies all")})
G('reglages-scene', 'haut', ['Réglages de la scène...'], {
    'fr': ("Ouvre les réglages de toute la scène : couleur du fond ou ciel, lumière, brouillard, soleil, gravité, musique, caméra au départ, images par seconde. "
           "Ce bouton est là même si aucun objet n'est choisi.", None,
           "scène fond ciel couleur arrière brouillard soleil lumière gravité musique caméra suivre fps images seconde qualité décor"),
    'en': ("Opens the settings of the whole scene: background colour or sky, light, fog, sun, gravity, music, starting camera, frames per second. "
           "This button is there even when no object is picked.", None,
           "scene background sky colour color fog sun light gravity music camera follow fps frames second quality")})

# ---------- Place
G('position', 'place', ['Position', 'Coin haut gauche (pixels)'], {
    'fr': ("L'endroit exact de l'objet, en mètres (une image de 100 pixels fait 1 mètre). Les nombres désignent son milieu. En 3D, les cases sont X et Z : pour la "
           "hauteur, tire la flèche verte dans la scène. Dans un projet importé de Yop2D, ce sont des pixels, comptés depuis le coin en haut à gauche.", None,
           "position place placer endroit coordonnées x y aligner déplacer précis exact bouger hauteur monter descendre"),
    'en': ("The exact spot of the object, in metres (a 100 pixel image is 1 metre). The numbers give its centre. In 3D, the boxes are X and Z: for the height, "
           "drag the green arrow in the scene. In a project imported from Yop2D, these are pixels, counted from the top left corner.", None,
           "position place spot coordinates x y align move precise exact height up down")})
G('dimensions', 'place', ['Largeur, hauteur', 'Largeur, hauteur, profondeur', 'Largeur, hauteur (pixels)'], {
    'fr': ("La taille de l'objet, en mètres. Tant que la petite chaîne est allumée, les autres nombres suivent pour ne pas déformer l'objet.",
           "en 2D, et en 3D pour les formes (cube, boule…). Un modèle 3D a {N:Taille (%)} à la place.",
           "taille largeur hauteur profondeur agrandir rétrécir grandir réduire grand petit étirer dimension dimensions grossir", "Largeur, hauteur (la taille)"),
    'en': ("The size of the object, in metres. While the small chain is on, the other numbers follow so that the object is not distorted.",
           "in 2D, and in 3D for shapes (cube, ball…). A 3D model has {N:Taille (%)} instead.",
           "size width height depth bigger smaller enlarge shrink grow big small stretch dimension dimensions scale resize", "Width, height (the size)")})
G('chaine', 'place', [], {
    'fr': ("Le bouton chaîne, au bout de {N:Largeur, hauteur}. Allumé : l'objet garde ses proportions. Éteint : tu peux changer seulement la largeur ou seulement la "
           "hauteur. Au départ, il est allumé.", "là où il y a {N:Largeur, hauteur}.",
           "proportions proportion chaîne garder déformer étirer largeur hauteur seulement ratio écraser aplatir", "Garder les proportions (l'icône chaîne)"),
    'en': ("The chain button, at the end of {N:Largeur, hauteur}. On: the object keeps its proportions. Off: you can change only the width or only the height. "
           "It is on at first.", "where {N:Largeur, hauteur} is shown.",
           "proportions proportion chain keep distort stretch width height only ratio aspect squash flatten lock", "Keep the proportions (the chain icon)")})
G('taille-3d', 'place', ['Taille (%)'], {
    'fr': ("La taille d'un modèle 3D : 100 = sa taille normale, 200 = deux fois plus grand, 50 = deux fois plus petit.", "en 3D, pour un modèle (les formes ont une largeur et une hauteur).",
           "taille agrandir rétrécir grandir réduire grossir grand petit modèle 3d échelle pourcentage"),
    'en': ("The size of a 3D model: 100 = its normal size, 200 = twice as big, 50 = half as big.", "in 3D, for a model (shapes have a width and a height).",
           "size bigger smaller enlarge shrink grow big small model 3d scale percent resize")})
G('rotation', 'place', ['Rotation (degrés)'], {
    'fr': ("Tourne l'objet dans l'éditeur : tape un angle (90 = un quart de tour) ou fais glisser le curseur. Pour qu'il tourne pendant le jeu, utilise le nœud "
           "« {N:Tourner} ».", None, "tourner rotation pivoter incliner pencher angle degrés orienter sens"),
    'en': ("Turns the object in the editor: type an angle (90 = a quarter turn) or drag the slider. To make it turn during the game, use the “{N:Tourner}” node.",
           None, "turn rotate rotation tilt lean angle degrees orient spin")})
G('pencher', 'place', ['Pencher en avant / en arrière', 'Pencher à gauche / à droite'], {
    'fr': ("Penche l'objet dans l'éditeur, de -180 à 180 degrés : 90 = un quart de tour. On peut aussi tirer l'anneau rouge ou bleu, avec « {N:Tourner} » dans le petit bandeau. "
           "Un personnage ou une patrouille reste toujours debout.", "en 3D.", "pencher incliner coucher allonger pente toboggan toit rampe avant arrière gauche droite angle degrés"),
    'en': ("Tilts the object in the editor, from -180 to 180 degrees: 90 = a quarter turn. You can also drag the red or blue ring, with “{N:Tourner}” in the small toolbar. "
           "A character or a patrol always stands upright.", "in 3D.", "tilt lean incline lay down slope slide roof ramp forward backward left right angle degrees")})
G('z', 'place', ['Z'], {
    'fr': ("Qui est dessiné devant qui. L'objet qui a le plus grand nombre passe devant. Les boutons + et − l'avancent ou le reculent d'un cran.", "en 2D.",
           "devant derrière dessus dessous premier plan arrière ordre calque couche profondeur caché superposer z avant recouvre masque", "Z (devant ou derrière)"),
    'en': ("Who is drawn in front of whom. The object with the highest number goes in front. The + and − buttons move it one step forward or back.", "in 2D.",
           "front behind back above below foreground background order layer layers depth hidden overlap z forward covers", "Z (in front or behind)")})

# ---------- Apparence
G('visible', 'apparence', ['Visible'], {
    'fr': ("Décoché, l'objet est caché dès le début du jeu. Pour le faire apparaître plus tard : le nœud « {N:Montrer} ». Pour le cacher pendant le jeu : « {N:Cacher} ».",
           None, "visible invisible cacher caché masquer montrer afficher apparaître disparaître départ début"),
    'en': ("Unticked, the object is hidden from the start of the game. To make it appear later: the “{N:Montrer}” node. To hide it during the game: “{N:Cacher}”.",
           None, "visible invisible hide hidden show appear disappear start beginning")})
G('fixe', 'apparence', ["Fixé à l'écran"], {
    'fr': ("L'objet reste à la même place sur l'écran, même quand la caméra bouge. À cocher pour le score, les vies, les boutons, le joystick.", "en 2D.",
           "fixer fixé fixe écran caméra score bouge suit reste collé accroché interface hud bouton joystick vies coin"),
    'en': ("The object stays at the same place on the screen, even when the camera moves. Tick it for the score, the lives, the buttons, the joystick.", "in 2D.",
           "fix fixed screen camera score moves follows stays stick stuck interface hud button joystick lives corner")})
G('pixels-nets', 'apparence', ['Pixels nets'], {
    'fr': ("Coché, les pixels de l'image restent bien carrés quand elle est agrandie, au lieu de devenir flous. Pour le pixel art. Pour toutes les images d'un coup : "
           "{N:Écran du jeu...}, puis {N:Pixels nets : toutes les images}.", "en 2D, pour une image de ton projet.", "pixel pixels pixel art net nette nets flou floue image rétro 8 bits agrandir carré"),
    'en': ("Ticked, the pixels of the image stay square when it is enlarged, instead of turning blurry. For pixel art. For all the images at once: "
           "{N:Écran du jeu...}, then {N:Pixels nets : toutes les images}.", "in 2D, for an image of your project.", "pixel pixels pixel art sharp crisp blurry blur image retro 8 bit enlarge square")})
G('opacite', 'apparence', ['Opacité', 'Opacité : %1 %'], {
    'fr': ("Plus le curseur est à gauche, plus l'objet est transparent. 100 % = normal, 0 % = on ne le voit plus. Pendant le jeu : le nœud « {N:Opacité} » ou "
           "« {N:Fondu} ».", None, "opacité transparent transparence invisible fantôme translucide estomper voir travers"),
    'en': ("The further left the slider, the more see-through the object. 100% = normal, 0% = you cannot see it. During the game: the “{N:Opacité}” or “{N:Fondu}” node.",
           None, "opacity transparent transparency see through ghost translucent alpha invisible fade")})
G('miroir', 'apparence', ['Miroir', 'Tête en bas'], {
    'fr': ("{N:Miroir} retourne l'image entre la gauche et la droite. {N:Tête en bas} la retourne entre le haut et le bas. Touche encore pour annuler.", "en 2D.",
           "miroir image dessin retourner retourne inverser gauche droite envers regarder sens symétrie tête bas haut"),
    'en': ("{N:Miroir} flips the image left to right. {N:Tête en bas} flips it top to bottom. Tap again to undo.", "in 2D.",
           "mirror image picture flip flipped reverse left right face facing direction symmetry upside down")})
G('animation-repos', 'apparence', ['Animation au repos'], {
    'fr': ("L'animation que l'objet joue quand il ne fait rien.", "si l'objet a plusieurs animations.", "animation repos attente immobile arrêt défaut jouer personnage"),
    'en': ("The animation the object plays when it is doing nothing.", "if the object has several animations.", "animation idle rest still default play character standing")})
G('mouvement', 'apparence', ['Mouvement'], {
    'fr': ("Un mouvement fait avec l'outil {N:Animation...} (bouger, tourner, grossir…), que l'objet joue tout seul.", "en 2D, quand ton projet a au moins un mouvement.",
           "mouvement animation clés bouger tout seul trajet flotter balancer"),
    'en': ("A movement made with the {N:Animation...} tool (move, turn, grow…), which the object plays by itself.", "in 2D, when your project has at least one movement.",
           "movement motion animation keys keyframes move itself path float swing")})
G('texte', 'apparence', ['Le texte', 'Modifier le texte...'], {
    'fr': ("Ce qui est écrit sur l'objet. {N:Modifier le texte...} ouvre une grande fenêtre pour l'écrire et le mettre en forme. Pour montrer une variable, écris son nom entre "
           "accolades : {score}.", "pour un texte, un bouton avec texte, un panneau, une bulle, un compteur, une note ou un champ de texte.",
           "texte écrire écrit mot mots phrase modifier changer bouton message afficher variable score accolades"),
    'en': ("What is written on the object. {N:Modifier le texte...} opens a large window to write and format it. To show a variable, write its name between curly brackets: "
           "{score}.", "for a text, a button with text, a panel, a bubble, a counter, a note or a text field.",
           "text write written word words sentence edit change button message show display variable score brackets")})
G('police', 'apparence', ['Police'], {
    'fr': ("La forme des lettres : une police fournie, ou une police à toi (« Importer… », fichier .ttf ou .otf). Pour un bouton ou un panneau, la police est dans "
           "{N:Style...}.", "pour un texte.", "police font lettres écriture caractère caractères typographie ttf otf"),
    'en': ("The shape of the letters: a font that comes with YopNext, or your own (“Import…”, .ttf or .otf file). For a button or a panel, the font is in {N:Style...}.",
           "for a text.", "font fonts letters typeface lettering typography ttf otf")})
G('alignement', 'apparence', ['À gauche', 'Au centre', 'À droite'], {
    'fr': ("De quel côté le texte est aligné. Utile pour un score qui grandit : aligné à gauche, son début ne bouge pas.", "pour un texte.",
           "aligner alignement centrer centre milieu gauche droite texte", "Alignement du texte"),
    'en': ("Which side the text is aligned to. Useful for a score that gets longer: aligned left, its beginning does not move.", "for a text.",
           "align alignment centre center middle left right text", "Text alignment")})
G('contour', 'apparence', ['Contour', 'Ombre', 'Sans contour'], {
    'fr': ("Un trait autour des lettres, ou une ombre derrière elles, pour qu'on lise le texte sur n'importe quel fond.", "pour un texte.",
           "contour bord trait ombre lettres texte lisible illisible lire fond autour", "Contour ou ombre du texte"),
    'en': ("A line around the letters, or a shadow behind them, so that the text can be read on any background.", "for a text.",
           "outline border stroke shadow letters text readable unreadable read background around", "Text outline or shadow")})
G('bouton-fait', 'apparence', ['Ce bouton fait'], {
    'fr': ("Ce que fait le bouton quand le joueur appuie : sauter, faire l'action, aller à gauche ou à droite.", "pour un {N:Bouton d'action}.",
           "bouton action saut sauter gauche droite manette commande touche"),
    'en': ("What the button does when the player presses it: jump, do the action, go left or right.", "for an action button ({N:Bouton d'action}).",
           "button action jump left right gamepad control key")})
G('depart-allume', 'apparence', ['Allumé au départ', 'Coché au départ'], {
    'fr': ("L'élément est-il déjà allumé (ou coché) quand le jeu commence ?", "pour un interrupteur, une case à cocher ou un bouton ON / OFF.",
           "allumé éteint coché départ début interrupteur case activé"),
    'en': ("Is the element already on (or ticked) when the game starts?", "for a switch, a checkbox or an ON / OFF button.",
           "on off ticked checked start beginning switch toggle checkbox enabled")})
G('texte-gris', 'apparence', ['Texte en gris'], {
    'fr': ("Le petit texte d'exemple qu'on voit dans le champ tant qu'il est vide, comme « Ton prénom ».", "pour un {N:Champ de texte}.",
           "gris exemple indication champ vide texte prénom aide"),
    'en': ("The small example text seen in the field while it is empty, such as “Your name”.", "for a text field ({N:Champ de texte}).",
           "grey gray example hint placeholder empty field text name")})
G('variable-champ', 'apparence', ['Variable', 'Liste'], {
    'fr': ("{N:Champ de texte} : la variable où va ce que le joueur écrit. Liste, onglets, inventaire : la variable liste qui donne les choix ; elle remplace {N:Les choix}.",
           "pour un {N:Champ de texte} ou un élément à choix (liste, onglets, inventaire…).",
           "variable liste champ réponse ranger inventaire choix lier relier prénom enregistrer", "Variable ou liste d'un élément d'interface"),
    'en': ("Text field: the variable that receives what the player writes. List, tabs, inventory: the list variable that gives the choices; it replaces {N:Les choix}.",
           "for a text field or an element with choices (list, tabs, inventory…).",
           "variable list field answer store inventory choices link bind name save", "Variable or list of an interface element")})
G('clavier', 'apparence', ['Clavier'], {
    'fr': ("Ce que le joueur peut écrire : des lettres, seulement des chiffres, ou un mot de passe (des étoiles cachent les lettres).", "pour un {N:Champ de texte}.",
           "clavier chiffres nombres lettres mot passe code secret étoiles champ"),
    'en': ("What the player can write: letters, digits only, or a password (stars hide the letters).", "for a text field ({N:Champ de texte}).",
           "keyboard digits numbers letters password code secret stars field")})
G('choix', 'apparence', ['Les choix', 'Choix au départ'], {
    'fr': ("Écris les choix en les séparant par des virgules : Facile, Normal, Difficile. {N:Choix au départ} dit lequel est pris quand le jeu commence.",
           "pour une liste de choix, un choix unique, des onglets, une liste qui défile ou une grille d'inventaire.",
           "choix options liste onglets facile difficile difficulté virgule virgules proposer départ défaut menu"),
    'en': ("Write the choices separated by commas: Easy, Normal, Hard. {N:Choix au départ} says which one is taken when the game starts.",
           "for a choice list, a single choice, tabs, a scrolling list or an inventory grid.",
           "choice choices options list tabs easy hard difficulty comma commas start default menu")})
G('grille', 'apparence', ['Colonnes, lignes'], {
    'fr': ("Le nombre de cases de l'inventaire : en largeur, puis en hauteur.", "pour une {N:Grille d'inventaire}.", "colonnes lignes cases inventaire grille sac nombre"),
    'en': ("The number of slots of the inventory: across, then down.", "for an inventory grid ({N:Grille d'inventaire}).", "columns rows slots cells inventory grid bag number")})
G('progression', 'apparence', ['Départ, min, max'], {
    'fr': ("Trois nombres : la valeur au début du jeu, la plus petite et la plus grande. Pour une barre de vie pleine : 100, 0, 100. Pendant le jeu, change-la avec "
           "le nœud « {N:Modifier la progression} ».", "pour une barre de progression, un curseur, un nombre − / +, une jauge ronde, des étoiles ou un compteur de vitesse.",
           "départ minimum maximum min max valeur barre vie progression jauge curseur étoiles plein remplir limite"),
    'en': ("Three numbers: the value when the game starts, the smallest and the largest. For a full health bar: 100, 0, 100. During the game, change it with the "
           "“{N:Modifier la progression}” node.", "for a progress bar, a slider, a number − / +, a round gauge, stars or a speedometer.",
           "start minimum maximum min max value bar health life progress gauge slider stars full fill limit")})
G('on-off', 'apparence', ['Bouton ON / OFF'], {
    'fr': ("Oui : le bouton reste enfoncé quand on le touche, et se relève quand on le touche encore. Pratique pour couper le son.", "pour un bouton.",
           "bouton on off enfoncé rester allumé éteint basculer interrupteur son couper"),
    'en': ("Yes: the button stays down when tapped, and comes back up when tapped again. Handy to mute the sound.", "for a button.",
           "button on off stay pressed down toggle switch mute sound")})
G('question', 'apparence', ['Question à poser'], {
    'fr': ("La question écrite en haut de la fenêtre où le joueur tape sa réponse.", "pour un {N:Champ de texte}.", "question demander réponse titre fenêtre champ prénom"),
    'en': ("The question written at the top of the window where the player types the answer.", "for a text field ({N:Champ de texte}).", "question ask answer title window field name")})
G('vider', 'apparence', ['Vider quand on le touche'], {
    'fr': ("Oui : l'ancien texte s'efface dès que le joueur touche le champ.", "pour un {N:Champ de texte}.", "vider effacer ancien texte champ toucher"),
    'en': ("Yes: the old text is erased as soon as the player taps the field.", "for a text field ({N:Champ de texte}).", "empty clear erase old text field tap")})
G('lettres-max', 'apparence', ['Lettres max (0 = libre)'], {
    'fr': ("Le nombre de lettres que le joueur peut écrire au plus. 0 = pas de limite.", "pour un {N:Champ de texte}.", "lettres maximum limite longueur nombre caractères long"),
    'en': ("The largest number of letters the player can write. 0 = no limit.", "for a text field ({N:Champ de texte}).", "letters maximum limit length number characters long")})
G('pas', 'apparence', ['De combien − et + changent'], {
    'fr': ("Ce qu'un appui sur − ou + enlève ou ajoute : 1, 5, 10…", "pour un {N:Nombre − / +}.", "pas ajouter enlever plus moins combien nombre quantité"),
    'en': ("What one press on − or + takes away or adds: 1, 5, 10…", "for a number − / + ({N:Nombre − / +}).", "step add remove plus minus much number quantity")})
G('etoiles', 'apparence', ['Le joueur peut les toucher'], {
    'fr': ("Oui : le joueur donne une note en touchant les étoiles. Non : elles servent seulement à montrer un résultat, comme à la fin d'un niveau.", "pour des étoiles.",
           "étoiles étoile note noter toucher résultat fin niveau"),
    'en': ("Yes: the player gives a rating by tapping the stars. No: they only show a result, such as at the end of a level.", "for stars.",
           "stars star rating rate tap result end level")})
G('effet', 'apparence', ['Effet'], {
    'fr': ("Particules : feu, fumée, pluie, neige… ou un effet à toi (★), que « Régler cet effet... » permet de changer. Eau : simple, ou miroir qui reflète le décor. "
           "Projecteur : le sens de la lumière.", "pour des particules ; en 3D, aussi pour l'eau et le projecteur.",
           "effet particules feu fumée étincelles magie pluie neige bulles poussière eau reflet miroir projecteur lumière"),
    'en': ("Particles: fire, smoke, rain, snow… or an effect of yours (★), which “Adjust this effect...” lets you change. Water: simple, or a mirror that reflects the scenery. "
           "Spotlight: where the light points.", "for particles; in 3D, also for water and the spotlight.",
           "effect particles fire smoke sparks magic rain snow bubbles dust water reflection mirror spotlight light")})
G('bulle', 'apparence', ['Pointe vers', 'Accrochée'], {
    'fr': ("{N:Pointe vers} : le personnage que montre la pointe de la bulle. {N:Accrochée} : au-dessus, à droite ou à gauche de lui, la bulle le suit pendant le jeu. "
           "La forme et la taille des lettres sont dans {N:Style...}.", "pour une {N:Bulle}.", "bulle bd pointe pointer personnage parle suivre accrocher accrochée dialogue"),
    'en': ("{N:Pointe vers}: the character the tail of the bubble points to. {N:Accrochée}: above, to the right or to the left, the bubble follows them during the game. "
           "The shape and the letter size are in {N:Style...}.", "for a bubble ({N:Bulle}).", "bubble speech comic tail point character talk follow attach attached dialogue")})
G('video', 'apparence', ['Vidéo', 'Jouer au démarrage', 'En boucle', 'Volume (%)'], {
    'fr': ("Choisis une vidéo du dossier Vidéos de ton projet. Règle ensuite si elle part toute seule, si elle recommence sans fin, et la force du son.",
           "pour un objet {N:Vidéo}.", "vidéo film cinématique jouer lancer démarrage automatique boucle recommencer volume son"),
    'en': ("Pick a video from the Videos folder of your project. Then set whether it starts by itself, whether it repeats forever, and how loud it is.",
           "for a {N:Vidéo} object.", "video movie film cutscene play start automatic loop repeat volume sound")})
G('portrait', 'apparence', ['Portrait'], {
    'fr': ("Le portrait animé que montre l'objet. On le fabrique avec l'outil {N:Portrait animé...}.", "pour un objet {N:Portrait}.", "portrait visage animé choisir personnage"),
    'en': ("The animated portrait the object shows. You make it with the {N:Portrait animé...} tool.", "for a {N:Portrait} object.", "portrait face animated pick character")})
G('style-titre', 'apparence', ['Style du titre', 'Modifier le titre...', '+ Ligne'], {
    'fr': ("Donne au texte une belle allure : relief, 3D, lueur, animation. Les carrés changent ses couleurs, {N:Modifier le titre...} ouvre l'outil complet, {N:+ Ligne} "
           "ajoute une ligne au texte.", "pour un texte, en 2D.", "titre style joli beau relief néon lueur brillant lettres 3d animé logo ligne"),
    'en': ("Makes the text look great: relief, 3D, glow, animation. The squares change its colours, {N:Modifier le titre...} opens the full tool, {N:+ Ligne} adds a line "
           "to the text.", "for a text, in 2D.", "title style pretty nice relief neon glow shiny letters 3d animated logo line")})
G('couleur', 'apparence', ['Couleur'], {
    'fr': ("Touche le carré pour choisir une couleur. Une image est teintée : en blanc, elle garde ses vraies couleurs.",
           "en 2D pour tous les objets, en 3D pour les formes et les lumières. Un modèle 3D se colore avec ses matières.",
           "couleur couleurs colorer teinte teinter peindre rouge bleu vert foncer éclaircir"),
    'en': ("Tap the square to pick a colour. An image is tinted: in white, it keeps its real colours.",
           "in 2D for every object, in 3D for shapes and lights. A 3D model is coloured with its materials.",
           "colour color colours colors tint paint red blue green darken lighten")})
G('couleur-fond', 'apparence', ['Couleur du fond'], {
    'fr': ("La couleur de la partie vide de la barre. {N:Couleur} change la partie pleine.", "pour une {N:Barre de progression}.", "couleur fond barre vide vie progression"),
    'en': ("The colour of the empty part of the bar. {N:Couleur} changes the filled part.", "for a progress bar ({N:Barre de progression}).",
           "colour color background bar empty health life progress")})
G('style', 'apparence', ['Style...'], {
    'fr': ("Ouvre l'allure de l'élément : couleur du texte, police, cadre et son épaisseur, coins arrondis. Selon l'élément, aussi : image d'un bouton, forme d'une bulle…",
           "en 2D, pour un bouton, un panneau, une bulle, un compteur, un champ de texte, une liste…",
           "style coins arrondis arrondi rond cadre bord bordure épaisseur bouton panneau police texte couleur icône image forme bulle"),
    'en': ("Opens the look of the element: text colour, font, frame and its thickness, rounded corners. Depending on the element, also: the image of a button, the shape of a bubble…",
           "in 2D, for a button, a panel, a bubble, a counter, a text field, a list…",
           "style rounded corners round frame border edge thickness button panel font text colour color icon image shape bubble")})
G('ombre', 'apparence', ["Fait de l'ombre"], {
    'fr': ("Coché, l'objet projette une ombre sur le sol. Décoche-le pour les petits objets nombreux : le jeu est plus fluide.", "en 3D.",
           "ombre ombres sol projeter lumière fluide lent"),
    'en': ("Ticked, the object casts a shadow on the ground. Untick it for small, numerous objects: the game runs more smoothly.", "in 3D.",
           "shadow shadows ground cast light smooth slow")})

# ---------- Comportement (Inspecteur)
G('comportement', 'comportement', ['Comportement', 'Façon de bouger', 'Réglages...'], {
    'fr': ("La façon de bouger de l'objet, sans aucun nœud : décor traversable, solide, tombe, personnage, patrouille, plateforme mobile, glissé au doigt… "
           "{N:Réglages...} ouvre ensuite la vitesse, le saut, le poids, le rebond.", None,
           "comportement solide mur sol traverser traverse bloquer collision tomber personnage patrouille plateforme gravité physique bouger facon"),
    'en': ("How the object moves, without any node: scenery you can walk through, solid, falls, character, patrol, moving platform, dragged with a finger… "
           "{N:Réglages...} then opens the speed, the jump, the weight, the bounce.", None,
           "behaviour behavior solid wall floor ground walk through block collision fall character patrol platform gravity physics move")})
G('moteur', 'comportement', ['Son du moteur...'], {
    'fr': ("Un bruit de moteur qui monte et descend avec la vitesse de l'objet : voiture, moto, camion, kart…", "pour tout objet, sauf les textes et l'interface.",
           "moteur son bruit voiture moto camion kart course accélérer vroum"),
    'en': ("An engine sound that rises and falls with the speed of the object: car, motorbike, truck, kart…", "for any object except texts and the interface.",
           "engine motor sound noise car motorbike truck kart race accelerate")})
G('roues', 'comportement', ['Poussière et traces...'], {
    'fr': ("La poussière que soulèvent les roues et les traces de pneus au sol.", "en 3D.", "poussière traces pneus roues voiture fumée dérapage course sol"),
    'en': ("The dust raised by the wheels and the tyre marks on the ground.", "in 3D.", "dust marks tracks tyre tire wheels car smoke skid race ground")})

# ---------- Fenêtre « Comportement » (façons de bouger, départ et choix : ajoutés tout seuls)
G('c-commandes', 'compo', ['Commandes'], {
    'fr': ("Comment le joueur dirige le personnage. {N:Boutons} : les boutons < et >. {N:Pencher} : en penchant l'appareil. {N:Aucune} : le joueur ne le dirige pas, tes nœuds "
           "s'en occupent. Vu de dessus et en 3D, {N:Boutons} devient {N:Joystick}.", None, "commandes commander contrôler contrôles diriger boutons joystick pencher manette aucune joueur"),
    'en': ("How the player steers the character. {N:Boutons}: the < and > buttons. {N:Pencher}: by tilting the device. {N:Aucune}: the player does not steer it, your nodes do. "
           "Seen from above and in 3D, {N:Boutons} becomes {N:Joystick}.", None, "controls control steer buttons joystick tilt gamepad none player")})
G('c-vitesse', 'compo', ['Vitesse (m/s)'], {
    'fr': ("Plus le nombre est grand, plus l'objet va vite. 4 = il avance de 4 mètres par seconde.", None,
           "vitesse vite rapide lent accélérer ralentir plus courir marcher personnage ennemi plateforme"),
    'en': ("The larger the number, the faster the object. 4 = it moves 4 metres per second.", None,
           "speed fast faster slow slower quick run walk character enemy platform velocity")})
G('c-saut', 'compo', ['Hauteur de saut (m)'], {
    'fr': ("Plus le nombre est grand, plus le personnage saute haut. 0 = il ne saute pas.", None, "saut sauter saute haut hauteur force puissance bas"),
    'en': ("The larger the number, the higher the character jumps. 0 = it does not jump.", None, "jump jumps jumping high higher height force power low")})
G('c-sauts', 'compo', ['Sauts à la suite'], {
    'fr': ("Combien de fois le personnage peut sauter sans toucher le sol. 2 = double saut.", None, "double triple saut sauter deux fois air suite"),
    'en': ("How many times the character can jump without touching the ground. 2 = double jump.", None, "double triple jump twice air multiple row")})
G('c-grimpe', 'compo', ['Grimpe aux échelles'], {
    'fr': ("Coché, le personnage monte aux échelles. L'échelle est un autre objet, où l'on coche {N:Une échelle}.", None, "grimper grimpe échelle échelles monter escalader liane"),
    'en': ("Ticked, the character climbs ladders. The ladder is another object, on which you tick {N:Une échelle}.", None, "climb ladder ladders up vine")})
G('c-directions', 'compo', ['Directions'], {
    'fr': ("Dans quels sens le personnage peut aller. {N:4 directions} = pas de diagonale, comme dans les vieux jeux.", None, "directions direction diagonale quatre 4 gauche droite haut bas seulement"),
    'en': ("Which ways the character can go. {N:4 directions} = no diagonals, like in old games.", None, "directions direction diagonal four 4 left right up down only")})
G('c-sens', 'compo', ['Départ vers'], {
    'fr': ("De quel côté l'objet part en premier. Vers le haut ou le bas, une patrouille vole. En 3D, il y a aussi {N:Vers le fond} et {N:Vers nous}.", None,
           "départ sens direction côté gauche droite haut bas ascenseur voler patrouille plateforme"),
    'en': ("Which way the object goes first. Upwards or downwards, a patrol flies. In 3D there are also {N:Vers le fond} and {N:Vers nous}.", None,
           "start way direction side left right up down lift elevator fly patrol platform")})
G('c-distance', 'compo', ['Distance (m)'], {
    'fr': ("Jusqu'où l'objet va avant de faire demi-tour, en mètres.", None, "distance loin longueur aller retour trajet demi tour patrouille plateforme ennemi"),
    'en': ("How far the object goes before turning back, in metres.", None, "distance far length back forth path turn patrol platform enemy")})
G('c-pause', 'compo', ['Pause au bout (s)'], {
    'fr': ("Combien de secondes l'objet attend avant de repartir dans l'autre sens. 0 = il repart tout de suite.", None, "pause attendre attente arrêt bout secondes repartir patrouille plateforme"),
    'en': ("How many seconds the object waits before going back the other way. 0 = it leaves at once.", None, "pause wait stop end seconds patrol platform")})
G('c-bord', 'compo', ['Demi-tour au bord du vide'], {
    'fr': ("Coché, l'ennemi fait demi-tour avant de tomber de sa plateforme.", None, "bord vide tomber tombe demi tour ennemi plateforme trou"),
    'en': ("Ticked, the enemy turns back before falling off its platform.", None, "edge fall falls falling turn back enemy platform hole ledge")})
G('c-chasse', 'compo', ['Poursuit le héros (m)'], {
    'fr': ("À moins de cette distance, l'ennemi quitte sa ronde et court après le héros. 0 = jamais. Le héros est l'objet réglé sur {N:Personnage de plateforme} (en 3D : "
           "{N:Personnage (joystick, saut)}) ; il ne doit pas avoir {N:Commandes} sur {N:Aucune}.", None,
           "poursuivre poursuit suivre suit chasser attaquer ennemi héros joueur approcher distance voir monstre"),
    'en': ("Closer than this distance, the enemy leaves its round and runs after the hero. 0 = never. The hero is the object set to {N:Personnage de plateforme} (in 3D: "
           "{N:Personnage (joystick, saut)}); its {N:Commandes} must not be {N:Aucune}.", None,
           "chase chases follow follows hunt attack enemy hero player near distance see monster")})
G('c-retourne', 'compo', ["L'image se retourne"], {
    'fr': ("Coché, une image fixe se tourne du côté où l'objet avance. Dessine-la tournée vers la droite.", None, "retourner retourne regarder regarde côté gauche droite envers sens marche image"),
    'en': ("Ticked, a still image turns to the side the object is moving. Draw it facing right.", None, "flip flips turn face facing side left right backwards walk image")})
G('c-poids', 'compo', ['Poids (densité)'], {
    'fr': ("Plus le nombre est grand, plus l'objet est lourd et difficile à pousser. Il ne tombe pas plus vite : pour ça, change {N:Gravité (0 = flotte)}.", None,
           "poids lourd léger masse pousser densité"),
    'en': ("The larger the number, the heavier the object and the harder it is to push. It does not fall faster: for that, change {N:Gravité (0 = flotte)}.", None,
           "weight heavy light mass push density")})
G('c-rebond', 'compo', ['Rebond (0 à 1)'], {
    'fr': ("0 = l'objet ne rebondit pas ; 1 = il remonte presque aussi haut. Pour un ballon, essaie 0,8.", None, "rebond rebondir rebondit balle ballon élastique trampoline"),
    'en': ("0 = the object does not bounce; 1 = it comes back up almost as high. For a ball, try 0.8.", None, "bounce bounces bouncy bouncing ball elastic trampoline")})
G('c-frottement', 'compo', ['Frottement (0 = glace)'], {
    'fr': ("0 = ça glisse comme sur la glace ; un grand nombre = ça accroche.", None, "frottement glisser glisse glace glissant accrocher adhérence"),
    'en': ("0 = it slides like on ice; a large number = it grips.", None, "friction slide slides ice slippery grip")})
G('c-forme_solide', 'compo', ['Forme solide'], {
    'fr': ("La forme qui bloque les autres objets. {N:Boîte} : une boîte autour du modèle. {N:Exacte} : la vraie forme, avec ses creux (entrer dans une maison, passer une porte ouverte). "
           "{N:Simplifiée} : une enveloppe sans creux. Ce qui tombe n'a jamais de creux.", "en 3D, pour un modèle.", "forme solide collision boîte exacte simplifiée creux entrer maison porte arche tunnel intérieur bloque invisible"),
    'en': ("The shape that blocks the other objects. {N:Boîte}: a box around the model. {N:Exacte}: the real shape, hollows included (go into a house, through an open door). "
           "{N:Simplifiée}: a wrapping without hollows. Whatever falls never has hollows.", "in 3D, for a model.", "solid shape collision collider box exact simplified hollow enter house door arch tunnel inside blocks invisible")})
G('c-voiture_commandes', 'compo', ['Commandes'], {
    'fr': ("Comment le joueur conduit la voiture. {N:Joystick seul} : haut = accélérer, bas = freiner. {N:Aucune} : elle reste garée, ou ce sont tes nœuds qui la font rouler.", None, "voiture commandes conduire flèches pédales joystick pencher incliner téléphone volant manette"),
    'en': ("How the player drives the car. {N:Joystick seul}: up = accelerate, down = brake. {N:Aucune}: it stays parked, or your nodes drive it.", None, "car controls drive arrows pedals joystick tilt phone steering wheel")})
G('c-voiture_modele', 'compo', ['Modèle'], {
    'fr': ("Un modèle tout prêt : il remplit d'un coup les six nombres (vitesse, accélération, freins, braquage, adhérence, suspension). Choisis-le d'abord, puis change les nombres.", None, "voiture modèle course camion kart tout-terrain petite réglage tout prêt"),
    'en': ("A ready-made preset: it fills in all six numbers at once (speed, acceleration, brakes, steering, grip, suspension). Choose it first, then change the numbers.", None, "car preset race truck kart off-road small ready-made")})
G('c-voiture_vitesse', 'compo', ['Vitesse (km/h)'], {
    'fr': ("La plus grande vitesse de la voiture, en kilomètres par heure.", None, "voiture vitesse maximum rapide lente vite km/h"),
    'en': ("The top speed of the car, in kilometres per hour.", None, "car speed top maximum fast slow km/h")})
G('c-voiture_accel', 'compo', ['Accélération'], {
    'fr': ("Plus le nombre est grand, plus la voiture prend vite de la vitesse.", None, "voiture accélération accélérer démarrer puissance moteur nerveuse lente"),
    'en': ("The bigger the number, the faster the car gains speed.", None, "car acceleration accelerate start power engine quick slow")})
G('c-voiture_frein', 'compo', ['Freins'], {
    'fr': ("Plus le nombre est grand, plus la voiture s'arrête court.", None, "voiture frein freins freiner arrêter stopper distance"),
    'en': ("The bigger the number, the shorter the car takes to stop.", None, "car brake brakes braking stop distance")})
G('c-voiture_braquage', 'compo', ['Braquage (°)'], {
    'fr': ("De combien les roues avant tournent. Plus le nombre est grand, plus la voiture tourne court.", None, "voiture braquage tourner virage volant roues direction court serré"),
    'en': ("How far the front wheels turn. The bigger the number, the tighter the car turns.", None, "car steering turn bend corner wheel tight direction")})
G('c-voiture_adherence', 'compo', ['Adhérence (%)'], {
    'fr': ("Comment les pneus tiennent la route. Petit nombre : la voiture glisse et dérape. Grand nombre : elle colle au sol.", None, "voiture adhérence glisser glisse déraper dérapage drift pneus route glace verglas colle"),
    'en': ("How well the tyres hold the road. Small number: the car slides and drifts. Big number: it sticks to the ground.", None, "car grip slide slip skid drift tyres road ice sticks")})
G('c-voiture_suspension', 'compo', ['Suspension (%)'], {
    'fr': ("Petit nombre : molle, la voiture se balance. Grand nombre : dure, comme une voiture de course.", None, "voiture suspension ressort amortisseur molle dure rebondir balancer secouer bosse"),
    'en': ("Small number: soft, the car sways. Big number: stiff, like a race car.", None, "car suspension spring shock absorber soft stiff bounce sway bump")})
G('c-voiture_remet', 'compo', ['Se remet sur ses roues'], {
    'fr': ("Coché : si la voiture est retournée, elle se redresse toute seule après 2 secondes.", None, "voiture retournée renversée toit redresser remettre roues bloquée tonneau"),
    'en': ("Ticked: if the car is upside down, it gets back up by itself after 2 seconds.", None, "car upside down flipped roof upright wheels stuck roll over")})
G('c-gravite', 'compo', ['Gravité (0 = flotte)'], {
    'fr': ("1 = l'objet tombe normalement, 2 = plus fort, 0 = il flotte, un nombre négatif = il monte. Pour changer la gravité de toute la scène : {N:Réglages de la scène...}.", None,
           "gravité tomber tombe flotter flotte espace lune monter vite chute"),
    'en': ("1 = the object falls normally, 2 = harder, 0 = it floats, a negative number = it rises. To change the gravity of the whole scene: {N:Réglages de la scène...}.", None,
           "gravity fall falls float floats space moon rise fast drop")})
G('c-frein', 'compo', ['Freinage'], {
    'fr': ("Plus le nombre est grand, plus l'objet lancé ralentit vite tout seul. 0 = il n'est pas freiné.", None, "frein freinage freiner ralentir arrêter glisser lancé air"),
    'en': ("The larger the number, the sooner a thrown object slows down by itself. 0 = it is not slowed.", None, "brake braking slow stop slide thrown air drag damping")})
G('c-frein_tour', 'compo', ['Freinage de rotation'], {
    'fr': ("La même chose pour un objet qui tourne : plus le nombre est grand, plus il arrête vite de tourner.", None, "frein freinage rotation tourner toupie roue arrêter"),
    'en': ("The same for an object that spins: the larger the number, the sooner it stops spinning.", None, "brake braking rotation spin spinning turn wheel stop")})
G('c-droit', 'compo', ['Ne tourne pas'], {
    'fr': ("Coché, l'objet reste droit : il ne bascule pas et ne roule pas quand il tombe ou qu'on le pousse.", None, "tourner bascule basculer renverser rouler droit debout tomber pencher"),
    'en': ("Ticked, the object stays upright: it does not tip over or roll when it falls or is pushed.", None, "turn tip topple roll upright straight stand fall tilt rotate")})
G('c-rapide', 'compo', ['Objet très rapide (balle)'], {
    'fr': ("À cocher si un objet lancé très vite passe à travers les murs.", None, "traverse traverser murs mur travers balle projectile rapide tir"),
    'en': ("Tick it if an object thrown very fast goes through the walls.", None, "through wall walls bullet projectile fast shot tunnel")})
G('c-capteur', 'compo', ['Capteur (détecte, sans choc)'], {
    'fr': ("Coché, on passe à travers l'objet, mais les nœuds comme « {N:Quand se touchent} » marchent quand même. Pratique pour une pièce ou une ligne d'arrivée.", None,
           "capteur détecter traverser zone pièce arrivée contact collision sans choc trigger"),
    'en': ("Ticked, you go through the object, but nodes such as “{N:Quand se touchent}” still work. Handy for a coin or a finish line.", None,
           "sensor detect through zone coin finish contact collision trigger")})
G('c-dessous', 'compo', ['Traversable par dessous'], {
    'fr': ("Coché, le personnage saute à travers la plateforme par dessous et se pose dessus.", None, "traverser plateforme dessous dessus sauter travers monter"),
    'en': ("Ticked, the character jumps through the platform from below and lands on it.", None, "through platform below above jump up one way")})
G('c-echelle', 'compo', ['Une échelle'], {
    'fr': ("Coché, l'objet devient une échelle : un personnage qui a {N:Grimpe aux échelles} peut y monter.", None, "échelle échelles grimper monter liane corde"),
    'en': ("Ticked, the object becomes a ladder: a character with {N:Grimpe aux échelles} can climb it.", None, "ladder ladders climb up vine rope")})

# ---------- Variables
G('variables', 'variables', ['+ Variable', 'Variables'], {
    'fr': ("Les variables qui appartiennent à cet objet : par exemple « vie », une par ennemi. {N:+ Variable} en crée une.", None,
           "variable variables vie vies points ennemi chaque propre nombre objet"),
    'en': ("The variables that belong to this object: for example “health”, one per enemy. {N:+ Variable} creates one.", None,
           "variable variables health life lives points enemy each own number object")})

# ---------- Projet → « Écran du jeu... » (les choix des menus sont ajoutés tout seuls)
G('ecran-forme', 'ecran', ["Forme de l'écran"], {
    'fr': ("Le jeu se joue couché (paysage) ou debout (portrait). C'est le même choix pour toutes les scènes. Tu peux aussi le choisir en créant le projet.", None,
           "portrait paysage debout couché vertical horizontal orientation sens mode tourner format forme écran téléphone"),
    'en': ("The game is played sideways (landscape) or upright (portrait). It is the same choice for every scene. You can also pick it when you create the project.", None,
           "portrait landscape upright sideways vertical horizontal orientation mode rotate format shape screen phone")})
G('ecran-taille', 'ecran', ["Taille de l'écran (toutes les scènes)"], {
    'fr': ("La taille du cadre jaune, en pixels : ce que voit le joueur. Un nombre plus grand montre plus de décor, et les objets paraissent plus petits. Une image de cette "
           "taille remplit tout l'écran. Un projet neuf couché est en 1600 × 900.", "en 2D.",
           "taille écran résolution pixels pixel dimension dimensions cadre jaune scène format 1920 1080 1280 720 1600 900 zoom fond grand petit"),
    'en': ("The size of the yellow frame, in pixels: what the player sees. A larger number shows more scenery, and the objects look smaller. An image of this size fills the "
           "whole screen. A new landscape project is 1600 × 900.", "in 2D.",
           "size screen resolution pixels pixel dimension dimensions yellow frame scene format 1920 1080 1280 720 1600 900 zoom background big small")})
G('ecran-adapter', 'ecran', ["Adapter à l'écran du joueur"], {
    'fr': ("Ce qui se passe quand l'écran du joueur n'a pas la même forme que ton cadre jaune. {N:Garder la forme} : on voit exactement le cadre, avec des bandes noires autour. "
           "{N:Étirer} : tout l'écran est rempli, les images peuvent être un peu déformées. {N:Remplir} : tout l'écran est rempli sans déformer, on voit le décor autour du "
           "cadre. Au départ : {N:Garder la forme}.", "en 2D.",
           "bandes bande noires noire bord bords côtés plein écran remplir étirer déformé adapter téléphone tablette joueur"),
    'en': ("What happens when the player's screen does not have the same shape as your yellow frame. {N:Garder la forme}: exactly the frame is shown, with black bars around it. "
           "{N:Étirer}: the whole screen is filled, the images may be slightly distorted. {N:Remplir}: the whole screen is filled without distortion, the scenery around the frame "
           "is visible. At first: {N:Garder la forme}.", "in 2D.",
           "black bars bar edge edges sides full fullscreen screen fill stretch distorted adapt fit phone tablet player")})
G('ecran-vitesse', 'ecran', ["Vitesse de « Déplacer de »"], {
    'fr': ("Utile si le nœud « {N:Déplacer de} » est lancé par « {N:À chaque image} ». {N:La même partout} : les objets vont à la même vitesse sur tous les appareils. "
           "{N:Selon l'appareil} : ils vont plus vite sur un appareil rapide. Un projet neuf est sur {N:La même partout}, un ancien projet sur {N:Selon l'appareil}.", None,
           "vitesse appareil appareils téléphone tablette différente différent pareille même plus vite rapide lent déplacer fps images seconde"),
    'en': ("Useful if the “{N:Déplacer de}” node is started by “{N:À chaque image}”. {N:La même partout}: the objects move at the same speed on every device. "
           "{N:Selon l'appareil}: they move faster on a fast device. A new project uses {N:La même partout}, an old project {N:Selon l'appareil}.", None,
           "speed device devices phone tablet different same faster fast slow move fps frames second")})
G('ecran-cadre', 'ecran', ["Voir le cadre"], {
    'fr': ("Ramène la vue de l'éditeur sur le cadre jaune. Utile quand tu es perdu dans la scène. Le milieu du cadre est le point X 0, Y 0.", "en 2D.",
           "cadre jaune perdu retrouver revenir vue centre centrer milieu zéro scène voir recentrer"),
    'en': ("Brings the editor view back to the yellow frame. Useful when you are lost in the scene. The middle of the frame is the point X 0, Y 0.", "in 2D.",
           "yellow frame lost find back view centre center middle zero scene see recenter")})
