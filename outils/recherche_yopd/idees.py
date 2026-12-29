"""Les IDÉES de la page « Je veux faire… » de YopNext (outils/generer_recherche_yopd.py).

Une idée = ce que quelqu'un veut faire. Les exemples sont trouvés TOUT SEULS : ce sont les projets en ligne qui contiennent un des nœuds,
objets ou comportements de l'idée. Rien à changer ici quand un projet est ajouté.

I(identifiant, thème, icône, {langue: (titre, mots proches)}, réglages...)
  noeuds   : les nœuds qui font la chose (nom français exact ; un projet qui en a un est un exemple)
  aussi    : nœuds utiles, montrés, mais qui ne suffisent pas à faire un exemple
  comps    : comportements ('2d3' = 2D, comportement numéro 3 de YopNext : 1 solide, 2 tombe, 3 plateforme, 4 vu de dessus, 5 patrouille,
             6 plateforme mobile, 7 glissé au doigt)
  objets   : objets du menu « + Ajouter » (clé du projet)
  outils   : entrées du menu « Outils » (nom français exact)
  guides   : 'guide' ou 'guide#ancre'
  projets  : exemples à mettre en premier, même sans les nœuds
Un nom de nœud inconnu arrête le générateur. Les mots proches sont ce que les gens TAPENT (« tirer », « explosion »), pas les noms de YopNext.
"""

THEMES = [
    ('perso', '🏃', {'fr': 'Personnage', 'en': 'Character'}),
    ('ennemis', '👾', {'fr': 'Ennemis et combat', 'en': 'Enemies and combat'}),
    ('objets', '🧩', {'fr': 'Objets', 'en': 'Objects'}),
    ('partie', '🏆', {'fr': 'Score, vies, partie', 'en': 'Score, lives, game'}),
    ('interface', '🔘', {'fr': 'Boutons et menus', 'en': 'Buttons and menus'}),
    ('doigt', '👆', {'fr': 'Doigt et capteurs', 'en': 'Touch and sensors'}),
    ('effets', '✨', {'fr': 'Effets', 'en': 'Effects'}),
    ('camera', '🎥', {'fr': 'Caméra et scènes', 'en': 'Camera and scenes'}),
    ('sons', '🔊', {'fr': 'Sons et vidéo', 'en': 'Sound and video'}),
    ('physique', '🪨', {'fr': 'Physique', 'en': 'Physics'}),
    ('cases', '♟️', {'fr': 'Cases, cartes, puzzles', 'en': 'Grids, cards, puzzles'}),
    ('histoire', '💬', {'fr': 'Histoire et dialogues', 'en': 'Story and dialogue'}),
    ('3d', '🧊', {'fr': '3D', 'en': '3D'}),
    ('logique', '🧠', {'fr': 'Variables et scripts', 'en': 'Variables and scripts'}),
]

IDEES = []


def I(ident, theme, icone, textes, noeuds=(), aussi=(), comps=(), objets=(), outils=(), guides=(), projets=()):
    IDEES.append(dict(id=ident, theme=theme, icone=icone, textes=textes, noeuds=list(noeuds), aussi=list(aussi), comps=list(comps),
                      objets=list(objets), outils=list(outils), guides=list(guides), projets=list(projets)))


# ----- Personnage -----
I('plateforme', 'perso', '🦘', {
    'fr': ("Un héros qui court et qui saute", "sauter saut courir marcher plateforme plateformer mario niveau personnage joueur bouger déplacer gravité échelle grimper"),
    'en': ("A hero who runs and jumps", "jump jumping run walk platform platformer mario level character player move gravity ladder climb")},
  noeuds=['Sauter'], aussi=['Tombe dans le vide', 'Remettre au départ', 'Si au sol'], comps=['2d3', '3d3'], guides=['bases#sauter', 'comportement#plateforme', 'scripts#camera', 'bases#toucher-ecran'],
  projets=['lutin_pieces', 'tour_plateformes', 'balade_soleil'])
I('joystick', 'perso', '🕹️', {
    'fr': ("Déplacer un personnage au joystick", "joystick manette stick bouger déplacer marcher contrôler diriger commander vu de dessus personnage joueur héros"),
    'en': ("Move a character with the joystick", "joystick gamepad controller stick move walk control steer top-down topdown character player hero")},
  noeuds=['Bouger au joystick', 'Joystick', 'Si joystick'], comps=['2d4'], guides=['bases#joystick', 'comportement#dessus', 'scripts#manette'], projets=['cle_tresor', 'garde_voleur'])
I('animation', 'perso', '🎞️', {
    'fr': ("Animer un personnage", "animation animer animé images sprite marche repos planche dessin bouger"),
    'en': ("Animate a character", "animation animate animated frames sprite spritesheet walk idle drawing")},
  noeuds=["Jouer l'animation nommée"], aussi=["Vitesse de l'animation"], outils=['Animation...', 'Pantin...'], guides=['animation'], projets=['essai_animation', 'robi_robot'])
I('aller-doigt', 'perso', '👣', {
    'fr': ("Aller là où on touche", "aller toucher point cliquer destination chemin déplacer trouver contourner murs labyrinthe pathfinding clic"),
    'en': ("Go where the player taps", "go tap touch point click destination path move find around walls maze pathfinding")},
  noeuds=['Aller à la case', 'Glisser vers un point', 'Sauter vers'], guides=['bases#glisser', 'bases#suivre-doigt'], aussi=['Case touchée', 'Position du doigt', 'Quand arrive au bout du chemin'],
  projets=['tresor_labyrinthe'])
I('tomber', 'perso', '🕳️', {
    'fr': ("Quand le héros tombe dans le vide", "tomber vide trou chute recommencer départ mourir checkpoint réapparaître respawn"),
    'en': ("When the hero falls into the void", "fall falling void hole pit restart start die checkpoint respawn")},
  noeuds=['Tombe dans le vide'], guides=['bases#tomber'], aussi=['Remettre au départ', 'Recommencer la scène', 'Enlever de la vie'])
I('retourner', 'perso', '↔️', {
    'fr': ("Retourner un personnage à gauche ou à droite", "retourner miroir gauche droite regarder sens inverser flip"),
    'en': ("Flip a character left or right", "flip mirror left right face direction reverse")}, noeuds=['Miroir'])

# ----- Ennemis et combat -----
I('tirer', 'ennemis', '🔫', {
    'fr': ("Tirer des balles", "tirer tir balle projectile pistolet arme laser canon missile obus viser shooter shoot vaisseau"),
    'en': ("Shoot bullets", "shoot shooting bullet projectile gun weapon laser cannon missile aim shooter fire spaceship")},
  noeuds=['Tirer', 'Lancer devant soi'], guides=['bases#tirer', 'bases#toucher-ennemi', 'bases#tir-delai'], aussi=['Détruire après', 'Pas plus souvent que', 'Quand touche un tag'], projets=['pluie_asteroides', 'tourelle'])
I('viser', 'ennemis', '🎯', {
    'fr': ("Viser ou tourner vers quelque chose", "viser orienter tourner vers regarder direction angle pointer cible tourelle suivre"),
    'en': ("Aim or turn towards something", "aim turn rotate towards look at direction angle point target turret")},
  noeuds=['Orienter vers', 'Orienter vers un point', 'Angle vers'], aussi=["Régler l'angle"])
I('poursuivre', 'ennemis', '🐕', {
    'fr': ("Un ennemi qui poursuit le héros (ou qui fuit)", "poursuivre suivre chasser attraper ennemi monstre fuir s'enfuir intelligence ia"),
    'en': ("An enemy that chases the hero (or runs away)", "chase follow hunt catch enemy monster flee escape run away ai")},
  noeuds=['Poursuivre', 'Fuir', "S'approcher par les cases"], aussi=['Si plus près que', 'Distance entre'], guides=['bases#poursuivre', 'comportement#patrouille'], projets=['chat_souris'])
I('ronde', 'ennemis', '💂', {
    'fr': ("Un garde ou un ennemi qui fait sa ronde", "patrouille ronde garde aller-retour va-et-vient parcours chemin route suivre ennemi trajet"),
    'en': ("A guard or enemy on patrol", "patrol guard back and forth route path follow enemy waypoint")},
  noeuds=['Suivre le parcours', 'Aller-retour'], comps=['2d5', '3d5'], guides=['bases#aller-retour', 'comportement#patrouille'], projets=['garde_voleur', 'tour_garde'])
I('voir', 'ennemis', '👁️', {
    'fr': ("Un ennemi qui voit le héros ou réagit de près", "voir vision regard repérer détecter proche distance près alarme infiltration discret"),
    'en': ("An enemy that sees the hero or reacts up close", "see sight vision spot detect near close distance alarm stealth")},
  noeuds=['Si voit', 'Si plus près que', 'Trouver le plus proche', 'Pour chaque objet proche'], aussi=['Distance entre'], projets=['garde_voleur'])
I('vie', 'ennemis', '❤️', {
    'fr': ("Points de vie, barre de vie et dégâts", "vie vies pv santé dégâts blesser barre de vie coeur mourir mort soigner potion attaquer frapper combat"),
    'en': ("Health, health bar and damage", "life lives hp health damage hurt hit bar heart die death heal potion attack fight combat")},
  noeuds=['Barre au-dessus', "Quand n'a plus de vie", 'Donner de la vie', 'Enlever de la vie', 'Attaquer', 'Soigner', 'Dégâts autour'], guides=['bases#perdre-vie', 'bases#recommencer', 'bases#barre-vie', 'bases#plusieurs-coups', 'bases#clignoter'],
  projets=['chevalier_gobelins', 'gardien_pont'])
I('vagues', 'ennemis', '🌊', {
    'fr': ("Faire apparaître des ennemis ou des objets", "apparaître apparition vague spawn générer créer copie cloner dupliquer ennemis pluie infini"),
    'en': ("Spawn enemies or objects", "spawn spawner appear wave generate create copy clone duplicate enemies rain endless")},
  noeuds=['Créer une copie à', 'Faire apparaître'], guides=['bases#apparaitre'], aussi=['Toutes les', 'Nombre au hasard', 'Détruire après'], projets=['cueille_fleurs', 'tour_garde'])
I('defense', 'ennemis', '🏰', {
    'fr': ("Défendre une tour (tower defense)", "tower defense tour défense défendre village vagues"),
    'en': ("Tower defense", "tower defense defend turret village waves")},
  noeuds=['Trouver le plus proche'], aussi=['Attaquer', 'Suivre le parcours', 'Créer une copie à'], projets=['tour_garde'])

# ----- Objets -----
I('ramasser', 'objets', '🪙', {
    'fr': ("Ramasser des pièces ou des objets", "ramasser pièce pièces attraper collecter étoile gemme toucher disparaître bonus trésor prendre"),
    'en': ("Collect coins or items", "collect coin coins pick up pickup grab star gem touch disappear bonus treasure take")},
  noeuds=['Quand touche un tag', 'Quand se touchent'], guides=['bases#ramasser'], aussi=['Détruire', 'Ajouter à variable', 'Jouer un son'],
  projets=['lutin_pieces', 'grotte_gemmes', 'balade_camion', 'cle_tresor'])
I('toucher', 'objets', '💥', {
    'fr': ("Savoir quand deux objets se touchent", "collision contact toucher touchent cogner heurter détecter choc entrer zone"),
    'en': ("Know when two objects touch", "collision collide contact touch hit bump detect overlap enter zone")},
  noeuds=['Quand se touchent', 'Quand touche un tag', 'Si se touchent', 'Si touche un tag', 'Ne se touchent plus'], guides=['bases#ramasser', 'bases#perdre-vie'], projets=['boule_penche'])
I('zone', 'objets', '🔲', {
    'fr': ("Savoir quand on entre dans une zone", "zone entrer entre entrée sortir sortie dedans détecter détection invisible déclencher déclencheur trigger arrivée passage piège secteur endroit"),
    'en': ("Know when someone enters a zone", "zone area enter entering leave exit inside detect detection invisible trigger finish line trap region")},
  noeuds=['Quand se touchent', 'Ne se touchent plus'], guides=['bases#zone', 'comportement#decor', 'zone'], aussi=['Quand touche un tag', 'Si se touchent'])
I('detruire', 'objets', '🗑️', {
    'fr': ("Faire disparaître un objet", "détruire supprimer disparaître enlever effacer cacher montrer invisible apparaître"),
    'en': ("Make an object disappear", "destroy delete remove disappear erase hide show invisible appear")},
  noeuds=['Détruire', 'Détruire après', 'Détruire par tag', 'Cacher'], guides=['bases#toucher-detruire', 'bases#cacher-montrer', 'bases#attendre'], aussi=['Montrer', 'Fondu'])
I('mouvement', 'objets', '🎈', {
    'fr': ("Faire bouger, tourner ou flotter un objet", "bouger tourner rotation flotter glisser avancer déplacer balancer mouvement aller-retour va-et-vient"),
    'en': ("Make an object move, spin or float", "move spin rotate rotation float glide slide swing motion back and forth")},
  noeuds=['Flotter', 'Tourner', 'Aller-retour', 'Glisser vers un objet', 'Avancer', 'Jouer le mouvement'], aussi=['Régler la vitesse'], outils=['Animation...'], guides=['bases#tourner', 'bases#aller-retour', 'bases#glisser', 'bases#deplacer-bouton', 'bases#tenir', 'animation#bouger'], projets=['essai_animation'])
I('plateforme-mobile', 'objets', '🛗', {
    'fr': ("Une plateforme qui bouge, un ascenseur", "plateforme mobile ascenseur monter descendre bouge porter lift"),
    'en': ("A moving platform or a lift", "moving platform lift elevator up down carry")},
  comps=['2d6', '3d6'], aussi=['Aller-retour'], guides=['bases#aller-retour', 'comportement#mobile'], projets=['tour_plateformes'])
I('taille', 'objets', '🔍', {
    'fr': ("Changer la taille, la couleur ou l'image", "taille grandir agrandir rétrécir grossir couleur teinte colorer image changer apparence peinture remplir"),
    'en': ("Change size, colour or image", "size grow bigger shrink scale color colour tint image change look appearance paint fill")},
  noeuds=['Changer la couleur', 'Changer la taille', 'Grandir en douceur', "Changer l'image", "Prendre l'image de"], guides=['bases#grandir', 'objet#apparence', 'objet#place'], projets=['color', 'bestiaire'])
I('image', 'objets', '🖼️', {
    'fr': ("Mettre ses propres images", "image images photo dessin importer ajouter png fond personnage"),
    'en': ("Use your own images", "image images picture photo drawing import add png background")},
  noeuds=["Changer l'image", "Prendre l'image de"], outils=['Assets...', 'Bibliothèque...'], guides=['bases#changer-image', 'portrait#image'])
I('retoucher_image', 'objets', '🖌️', {
    'fr': ("Retoucher une image, enlever un fond blanc", "retoucher retouche corriger image dessin défaut gommer gomme effacer fond blanc transparent transparence pinceau peindre rogner couper recadrer découper détourer miroir tourner clarté couleur outil forme formes ligne trait droit rectangle carré rond cercle remplacer changer couleur recolorer calque calques couche couches feuille superposer"),
    'en': ("Retouch an image, remove a white background", "retouch fix edit image picture drawing flaw erase eraser white background transparent transparency brush paint crop cut trim cutout flip rotate brightness colour color tool shape shapes line straight rectangle square circle round ellipse replace change colour color recolour recolor layer layers sheet overlay stack merge")},
  outils=['Retouche...'], guides=['retouche'])
I('pixel_art', 'objets', '👾', {
    'fr': ("Dessiner et animer en pixel art", "pixel pixels art pixelart dessin dessiner point carré sprite animation animer image par image grille palette couleurs lospec 8 bits 16 32 64 rétro miroir pelure transparence flou net calque calques couche couches feuille superposer"),
    'en': ("Draw and animate pixel art", "pixel pixels art pixelart draw drawing dot square sprite animation animate frame by frame grid palette colours colors lospec 8 bit 16 32 64 retro mirror onion skin blurry sharp layer layers sheet overlay stack merge")},
  outils=['Pixel art...', 'Retouche...'], guides=['retouche#pixel', 'retouche#animer', 'retouche#palette', 'retouche#calques'])
I('prefab', 'objets', '📚', {
    'fr': ("Réutiliser le même objet partout (prefab)", "prefab prefabs bloc groupe grouper regrouper modèle réutiliser copier copie dupliquer plusieurs ensemble suivre nom vie dessus tête personnage scène dans une scène"),
    'en': ("Reuse the same object everywhere (prefab)", "prefab prefabs block group grouping template reuse copy duplicate several together follow name life above head character scene inside a scene")},
  objets=['prefab'], guides=['prefab'])
I('objet', 'objets', '🎛️', {
    'fr': ("Régler un objet (place, taille, couleur, image)", "objet réglage réglages inspecteur propriétés place position angle tourner tag nom matière opacité transparent miroir chaîne déformé moteur poussière pneus"),
    'en': ("Set up an object (position, size, colour, image)", "object setting settings inspector properties place position angle turn tag name material opacity transparent mirror chain distorted engine dust tyres")}, guides=['objet'])
I('annuler', 'objets', '↩️', {
    'fr': ("Annuler une erreur, revenir en arrière", "annuler refaire revenir arrière retour erreur trompé défaire rétablir flèche flèches undo redo ctrl z supprimé effacé par erreur récupérer"),
    'en': ("Undo a mistake, go back", "undo redo back mistake error wrong revert restore arrow arrows ctrl z deleted erased by accident recover")},
  guides=['objet#annuler', 'pc#souris'])
I('zone-contact', 'objets', '🎯', {
    'fr': ("Régler la zone de contact d'une image", "zone contact collision collisions hitbox boîte précise précision forme rond cercle rectangle polygone points contour automatique transparent vide autour toucher traverser bloque trop tôt masque"),
    'en': ("Set the contact area of an image", "contact area collision collisions hitbox collider custom accurate shape circle rectangle polygon points outline automatic transparent empty space touch mask")},
  noeuds=['Quand se touchent'], outils=['Zone de contact...'], guides=['zone', 'comportement#decor'])
I('comportement', 'objets', '⚙️', {
    'fr': ("Choisir comment un objet bouge (comportement)", "comportement façon bouger réglage réglages fenêtre solide décor traverser traversable bloquer mur sol collision capteur échelle gravité tomber patrouille plateforme sans nœud"),
    'en': ("Choose how an object moves (behaviour)", "behaviour behavior way moving setting settings window solid scenery pass through block wall floor ground collision sensor ladder gravity fall patrol platform without node")},
  noeuds=['Changer le comportement'], guides=['comportement'])
I('reglages_scene', 'effets', '🎛️', {
    'fr': ("Régler toute la scène (fond, couleurs, images par seconde)", "réglages scène fond arrière-plan couleur noir écran images seconde fps compteur qualité batterie étalonnage style cinéma contraste saturation exposition halo grain flou netteté"),
    'en': ("Set up the whole scene (background, colours, frames per second)", "settings scene background backdrop colour color black screen frames second fps counter quality battery grading style cinema contrast saturation exposure glow grain blur sharpness")},
  guides=['scene'])
I('cle-porte', 'objets', '🔑', {
    'fr': ("Une clé qui ouvre une porte", "clé porte ouvrir fermée verrou coffre serrure passer cadenas code"),
    'en': ("A key that opens a door", "key door open locked lock chest unlock pass padlock code")},
  aussi=['Quand touche un tag', 'Modifier variable', 'Si variable', 'Aller à la scène en fondu'], guides=['bases#cle-porte'], projets=['cle_tresor', 'novel_pompon'])
I('pousser', 'objets', '📦', {
    'fr': ("Pousser des caisses", "pousser caisse caisses sokoban bloc déplacer tonneau"),
    'en': ("Push crates", "push crate crates box boxes sokoban block barrel")},
  noeuds=["Avancer d'une case"], aussi=['Si la case voisine est libre'], projets=['pousse_caisses', 'camion_pousse_tout'])
I('decor-defile', 'objets', '🏞️', {
    'fr': ("Un décor qui défile en profondeur", "décor fond défile défiler défilement parallaxe parallax arrière-plan profondeur paysage nuages passage"),
    'en': ("A scrolling background with depth", "background scroll scrolling parallax depth landscape scenery clouds layers")},
  noeuds=['Défilement du décor', 'Passage dans le décor'], projets=['balade_soleil'])

# ----- Score, vies, partie -----
I('score', 'partie', '🔢', {
    'fr': ("Compter et afficher un score", "score points compter compteur afficher nombre pièces total marquer texte"),
    'en': ("Count and show a score", "score points count counter show display number coins total text")},
  noeuds=['Ajouter à variable'], aussi=['Modifier le texte', 'Afficher', 'Variable changée'], objets=['ui_compteur'], guides=['bases#afficher-score', 'bases#score-10', 'variables', 'bases#record'],
  projets=['trois_gemmes', 'cueille_fleurs', 'lutin_pieces'])
I('chrono', 'partie', '⏱️', {
    'fr': ("Un chronomètre ou un compte à rebours", "chrono chronomètre temps compte à rebours minuteur minuterie secondes limité timer durée"),
    'en': ("A timer or a countdown", "timer time countdown stopwatch clock seconds limited duration")},
  noeuds=['Compte à rebours', 'Temps restant', 'Fin du compte à rebours', 'Temps de jeu'], guides=['bases#temps', 'bases#temps-fini'], aussi=['Arrêter le compte à rebours'], projets=['cueille_fleurs'])
I('gagner', 'partie', '🏁', {
    'fr': ("Gagner, perdre et recommencer", "gagner perdre victoire défaite fin game over gameover recommencer rejouer partie niveau réussi"),
    'en': ("Win, lose and restart", "win lose victory defeat end game over gameover restart replay retry level complete")},
  noeuds=['Recommencer le jeu', 'Recommencer la scène'], guides=['bases#score-10', 'bases#recommencer', 'bases#temps-fini'], aussi=['Si variable', 'Dire'], projets=['cueille_fleurs', 'trois_gemmes', 'chat_souris'])
I('sauvegarde', 'partie', '💾', {
    'fr': ("Garder la partie ou le record", "sauvegarder sauvegarde garder enregistrer partie progression record meilleur score reprendre continuer"),
    'en': ("Save the game or the best score", "save saving saved load progress record best high score highscore resume continue")},
  noeuds=['Garder la partie', 'Reprendre la partie', 'Partie dans un emplacement'], guides=['bases#garder-partie'], aussi=['Si partie gardée', 'Effacer la partie gardée'],
  projets=['color', 'sac_aventurier'])
I('succes', 'partie', '🏅', {
    'fr': ("Débloquer des succès", "succès trophée médaille badge récompense débloquer achievement"),
    'en': ("Unlock achievements", "achievement achievements trophy medal badge reward unlock")},
  noeuds=['Débloquer un succès', 'Montrer les succès', 'Si succès débloqué'], projets=['message_minuit'])
I('pause', 'partie', '⏸️', {
    'fr': ("Mettre le jeu en pause, au ralenti", "pause arrêter stopper ralenti ralentir vitesse accélérer figer bullet time"),
    'en': ("Pause the game or slow it down", "pause stop slow motion slowmo speed up freeze bullet time")},
  noeuds=['Pause du jeu', 'Vitesse du jeu', 'Arrêt sur image'], guides=['bases#pause'])
I('deux-joueurs', 'partie', '👥', {
    'fr': ("Un jeu à deux, chacun son tour", "deux joueurs multijoueur ensemble tour par tour chacun duel adversaire ordinateur stratégie tactique"),
    'en': ("A two-player, turn-based game", "two players multiplayer together turn based turns duel opponent computer strategy tactics")},
  noeuds=['Passer au tour suivant', "Si c'est le tour de", 'Quand le tour change', 'Marquer comme ayant joué'], projets=['duel_pions'])

# ----- Boutons et menus -----
I('bouton', 'interface', '🔘', {
    'fr': ("Un bouton à toucher", "bouton cliquer clic toucher appuyer presser touche jouer action style arrondi cadre"),
    'en': ("A button to tap", "button click tap touch press key play action style rounded border")},
  noeuds=['Au clic sur un objet', 'Bouton appuyé'], aussi=['Bouton relâché'], objets=['ui_bouton'], guides=['bases#deplacer-bouton', 'bases#tenir', 'interface'], projets=['menu_jeu', 'essai_video'])
I('menu', 'interface', '📋', {
    'fr': ("Un menu, un écran titre", "menu écran titre accueil démarrer jouer options réglages onglets panneau fenêtre quitter"),
    'en': ("A menu or a title screen", "menu title screen home start play options settings tabs panel window quit")},
  noeuds=['Quitter le jeu'], aussi=['Aller à la scène', "Quand un élément d'interface change"], objets=['ui_onglets', 'ui_panneau'], guides=['bases#quitter', 'interface'],
  projets=['menu_jeu', 'color', 'lutin_pieces'])
I('reglages', 'interface', '🎚️', {
    'fr': ("Un curseur, une case à cocher, un interrupteur", "curseur slider glissière volume case cocher interrupteur réglage liste choix déroulante étoiles jauge barre progression"),
    'en': ("A slider, a checkbox, a switch", "slider volume checkbox check switch toggle setting dropdown list choice stars gauge progress bar")},
  noeuds=["Quand un élément d'interface change", 'Modifier la progression'],
  objets=['ui_curseur', 'ui_case', 'ui_interrupteur', 'ui_liste', 'ui_choix', 'ui_nombre', 'ui_etoiles', 'ui_jauge', 'barre_progression'], guides=['bases#couper-son', 'interface#curseur'], projets=['menu_jeu'])
I('ecrire', 'interface', '⌨️', {
    'fr': ("Demander au joueur d'écrire (son prénom…)", "écrire taper prénom nom clavier champ texte saisir demander réponse mot de passe"),
    'en': ("Ask the player to type (their name…)", "type write name keyboard text field input enter ask answer password")},
  noeuds=['Demander un texte', "Quand le joueur a fini d'écrire"], objets=['ui_champ'])
I('texte', 'interface', '🔤', {
    'fr': ("Afficher un texte ou un message", "texte message afficher écrire mot information bulle au-dessus notification"),
    'en': ("Show a text or a message", "text message show display write word info above notification toast")},
  noeuds=['Petit message', 'Modifier le texte', 'Afficher', 'Écrire au-dessus'], aussi=['Effacer le message', 'Ajouter au texte'], guides=['bases#changer-texte', 'texte'])
I('titre', 'interface', '🅰️', {
    'fr': ("Un beau titre, un logo de jeu", "titre logo lettres police or néon feu relief contour brillant stylé écriture nom du jeu"),
    'en': ("A beautiful title, a game logo", "title logo letters font gold neon fire relief outline shiny fancy lettering game name")},
  noeuds=['Changer la police'], outils=['Titres...'], guides=['titres', 'texte#police'])
I('inventaire', 'interface', '🎒', {
    'fr': ("Un inventaire, un sac", "inventaire sac liste objets ranger contenir boutique magasin achats"),
    'en': ("An inventory, a bag", "inventory bag backpack list items store contain shop")},
  noeuds=['Ajouter à la liste', 'Retirer de la liste', 'Si liste contient', 'Pour chaque élément'], objets=['ui_inventaire'], projets=['sac_aventurier'])
I('retour', 'interface', '◀️', {
    'fr': ("Le bouton retour du téléphone, quitter", "retour téléphone quitter fermer sortir android annuler"),
    'en': ("The phone's back button, quitting", "back phone quit close exit android undo")},
  noeuds=['Bouton retour', 'Quitter le jeu'])

# ----- Doigt et capteurs -----
I('ecran-touche', 'doigt', '👆', {
    'fr': ("Réagir quand on touche l'écran", "toucher touche écran doigt taper appuyer clic position où"),
    'en': ("React when the screen is touched", "touch tap screen finger press click position where")},
  noeuds=["Au toucher de l'écran", "Tant qu'on touche l'écran", 'Fin du toucher', 'Position du doigt'], guides=['bases#toucher-ecran', 'bases#suivre-doigt', 'scripts#manette'], projets=['feu_artifice'])
I('glisser', 'doigt', '✋', {
    'fr': ("Glisser-déposer un objet au doigt", "glisser déposer prendre lâcher déplacer attraper doigt drag drop puzzle"),
    'en': ("Drag and drop an object", "drag drop pick release move grab finger puzzle")},
  noeuds=['Quand on prend un objet', 'Quand on lâche un objet', 'Suivre le doigt'], aussi=['Mémoriser sa place', 'Revenir à sa place'],
  comps=['2d7', '3d7'], guides=['bases#poser', 'comportement#glisse'], projets=['puzzle_formes'])
I('swipe', 'doigt', '👉', {
    'fr': ("Glisser le doigt dans une direction", "glisser doigt balayer swipe direction geste haut bas gauche droite"),
    'en': ("Swipe in a direction", "swipe finger slide direction gesture up down left right")},
  noeuds=['Quand on glisse le doigt', 'Caméra au doigt'])
I('appui-long', 'doigt', '👇', {
    'fr': ("Appui long sur un objet", "appui long maintenir rester appuyé doigt posé"),
    'en': ("Long press on an object", "long press hold keep pressed finger down")},
  noeuds=['Appui long sur un objet', "Si le doigt est sur l'objet", "Tant qu'on touche l'écran"], projets=['labo_billes'])
I('pencher', 'doigt', '📱', {
    'fr': ("Pencher le téléphone pour jouer", "pencher incliner capteur téléphone tablette accéléromètre gyroscope bille boule labyrinthe"),
    'en': ("Tilt the phone to play", "tilt lean sensor phone tablet accelerometer gyroscope ball marble maze")},
  noeuds=['Bouger en penchant'], guides=['scripts#manette'], projets=['boule_penche'])
I('dessiner', 'doigt', '✏️', {
    'fr': ("Dessiner au doigt", "dessiner dessin tracer trait ligne crayon encre peindre"),
    'en': ("Draw with a finger", "draw drawing trace line pencil ink sketch")},
  noeuds=['Dessiner au doigt', 'Quand un dessin est terminé', 'Encre restante'], projets=['coup_crayon'])
I('vibrer', 'doigt', '📳', {
    'fr': ("Faire vibrer le téléphone", "vibrer vibration vibreur téléphone"),
    'en': ("Make the phone vibrate", "vibrate vibration rumble haptic phone")}, noeuds=['Vibration'])

# ----- Effets -----
I('trembler', 'effets', '📳', {
    'fr': ("Secouer l'écran", "secouer trembler tremblement écran caméra choc impact shake vibrer"),
    'en': ("Shake the screen", "shake shaking screen camera impact shock tremble")},
  noeuds=['Tremblement'], aussi=['Flash', 'Arrêt sur image'], guides=['bases#trembler', 'scripts#camera'])
I('explosion', 'effets', '💣', {
    'fr': ("Une explosion, des étincelles", "explosion exploser bombe étincelles particules confettis boum feu artifice poussière éclats fête"),
    'en': ("An explosion, sparks", "explosion explode bomb sparks particles confetti boom fireworks dust burst party")},
  noeuds=['Salve de particules', 'Explosion', 'Dégâts autour'], guides=['bases#etoiles'], aussi=['Tremblement', 'Jouer un son'], outils=['Particules...'],
  projets=['feu_artifice', 'bombes_blobs', 'labo_billes'])
I('pluie', 'effets', '🌧️', {
    'fr': ("Pluie, neige, brouillard, ambiance", "pluie pleuvoir neige neiger brouillard météo ambiance soir orage temps coucher soleil"),
    'en': ("Rain, snow, fog, mood", "rain raining snow snowing fog weather mood atmosphere evening storm sunset")},
  noeuds=['Ambiance', 'Ambiance 3D'], aussi=['Particules'], projets=['balade_soleil', 'feu_artifice'])
I('fumee', 'effets', '🔥', {
    'fr': ("Du feu, de la fumée, une traînée", "feu flamme fumée traînée torche particules magie bulles"),
    'en': ("Fire, smoke, a trail", "fire flame smoke trail torch particles magic bubbles")},
  noeuds=['Particules'], objets=['particules2d', 'forme_particules'], outils=['Particules...'], projets=['grotte_gemmes'])
I('lumiere', 'effets', '🔦', {
    'fr': ("La nuit et une lampe", "nuit noir obscurité lumière lampe torche éclairer sombre ombre grotte halo briller néon"),
    'en': ("Night and a lamp", "night dark darkness light lamp torch flashlight lighting shadow cave glow shine neon")},
  noeuds=['Obscurité', 'Lumière', 'Halo lumineux', 'Effet lumineux'], guides=['lumieres'], projets=['grotte_gemmes', 'garde_voleur'])
I('force-lampe', 'effets', '💡', {
    'fr': ("Régler la force d'une lampe, l'allumer ou l'éteindre", "intensité force puissance lumière lampe torche projecteur régler baisser augmenter allumer éteindre variateur ampoule couleur 3d nœud faible fort grésille grésiller vaciller clignoter scintiller tremble néon panne"),
    'en': ("Change the strength of a lamp, turn it on or off", "intensity strength brightness power light lamp torch spotlight dim brighten raise lower turn on off switch bulb colour color 3d node weak strong flicker flickering blink buzz sizzle neon broken faulty")},
  noeuds=['Changer la couleur', 'Une chance sur 100', 'Lumière', 'Obscurité'], objets=['forme_lampe', 'forme_torche', 'forme_projecteur'], guides=['lumieres#jeu', 'lumieres#lampe', 'lumieres#gresille'])
I('jour-nuit', 'effets', '🌗', {
    'fr': ("Le jour et la nuit qui passent", "jour nuit cycle matin soir soleil heure ciel"),
    'en': ("Day and night cycle", "day night cycle morning evening sun time sky")}, noeuds=['Cycle jour et nuit', 'Soleil (3D)'])
I('filtre', 'effets', '🎨', {
    'fr': ("Un filtre sur tout l'écran", "filtre écran noir et blanc pixel vieux film télé flou bords teinte vignette rétro"),
    'en': ("A filter over the whole screen", "filter screen black and white pixel old film tv blur edges tint vignette retro")},
  noeuds=["Filtre d'écran", "Teinte de l'écran", 'Bords assombris', 'Flash'], projets=['vitrine_yop2d'])
I('fondu', 'effets', '🌫️', {
    'fr': ("Faire apparaître en douceur, clignoter", "fondu transparent transparence opacité clignoter apparaître disparaître doucement fantôme invincible"),
    'en': ("Fade in and out, blink", "fade transparent transparency opacity blink flicker appear disappear smoothly ghost invincible")},
  noeuds=['Fondu', 'Clignoter', 'Opacité'])
I('electrique', 'effets', '⚡', {
    'fr': ("Un choc électrique, un éclair", "électrique électrocution éclair foudre orage courant choc"),
    'en': ("An electric shock, lightning", "electric electrocution lightning thunder shock current")}, noeuds=['Électrocution', 'Flash'], projets=['stand_tir'])
I('flou', 'effets', '👕', {
    'fr': ("Flou sur un objet, couleur d'équipe", "flou flouter net équipe couleur camp maillot"),
    'en': ("Blur an object, team colour", "blur blurry team color colour side shirt")}, noeuds=["Flou de l'objet", "Couleur d'équipe"])

# ----- Caméra et scènes -----
I('camera-suit', 'camera', '🎥', {
    'fr': ("Une caméra qui suit le héros", "caméra suivre suit héros niveau grand limites bords douceur"),
    'en': ("A camera that follows the hero", "camera follow follows hero big level limits edges smooth")},
  noeuds=['La caméra suit', 'Limites de la caméra', 'Douceur de la caméra'], guides=['bases#camera-suit', 'scene#camera', 'camera-3d', 'scripts#camera'], projets=['balade_soleil', 'grotte_gemmes'])
I('zoom', 'camera', '🔎', {
    'fr': ("Zoomer, déplacer la caméra", "zoom zoomer dézoomer agrandir rapprocher éloigner caméra placer regarder tourner doigt pouce autour"),
    'en': ("Zoom, move the camera", "zoom in out closer further camera place pan look turn rotate orbit finger thumb around")},
  noeuds=['Zoom', 'Placer la caméra', 'Caméra au doigt', 'Champ de vision (3D)'], guides=['camera-3d#doigt', 'scripts#camera'], projets=['essai_camera', 'cartes_postales'])
I('niveaux', 'camera', '🚪', {
    'fr': ("Passer au niveau suivant, changer de scène", "niveau niveaux scène suivant changer passer aller porte monde pièce salle"),
    'en': ("Go to the next level, change scene", "level levels scene next change go door world room")},
  noeuds=['Aller à la scène', 'Aller à la scène en fondu', 'Scène suivante', 'Scène précédente'], guides=['bases#changer-scene', 'bases#fondu'], projets=['lutin_pieces', 'cle_tresor'])
I('transition', 'camera', '🎬', {
    'fr': ("Une belle transition entre deux écrans", "transition passage fondu écran noir rideau rond tourbillon cinéma"),
    'en': ("A nice transition between two screens", "transition fade black screen curtain circle wipe swirl cinema")},
  noeuds=["Transition de l'écran", "Fondu de l'écran", 'Aller à la scène en fondu'], guides=['bases#fondu'], projets=['vitrine_yop2d', 'lutin_pieces'])
I('bords', 'camera', '🖼️', {
    'fr': ("Rester dans l'écran, sortir de l'écran", "bord bords écran sortir rester dehors limite traverser pacman hors"),
    'en': ("Stay on screen, leave the screen", "edge border screen leave stay outside limit wrap pacman off")},
  noeuds=["Garder dans l'écran", "Quand sort de l'écran", "Traverser l'écran", "Si hors de l'écran"], guides=['bases#rester-ecran'], projets=['pluie_asteroides', 'chat_souris'])

# ----- Sons et vidéo -----
I('son', 'sons', '🔊', {
    'fr': ("Jouer un bruitage", "son bruit bruitage jouer audio effet sonore"),
    'en': ("Play a sound effect", "sound sfx noise play audio effect")}, noeuds=['Jouer un son'], outils=['Bruitages...'], guides=['bases#jouer-son', 'bases#couper-son', 'bruitages'])
I('creer_bruitage', 'sons', '🎛️', {
    'fr': ("Créer mes propres bruitages", "créer fabriquer inventer bruitage son bruit effet sonore laser explosion saut pièce tir pas voix cloche grotte écho retoucher outil sfx"),
    'en': ("Make my own sound effects", "create make invent sound effect sfx noise laser explosion jump coin shot footstep voice bell cave echo edit tool")},
  noeuds=['Jouer un son'], outils=['Bruitages...'], guides=['bruitages'])
I('musique', 'sons', '🎵', {
    'fr': ("Mettre une musique, régler le volume", "musique chanson mélodie fond boucle volume baisser couper muet"),
    'en': ("Add music, set the volume", "music song melody background loop volume lower mute")},
  noeuds=['Jouer une musique', 'Volume général'], guides=['bases#musique', 'scene#physique'], projets=['color'])
I('creer_musique', 'sons', '🎹', {
    'fr': ("Créer ma propre musique", "créer composer inventer musique mélodie instrument piano guitare violon batterie notes accords rythme outil"),
    'en': ("Make my own music", "create compose invent music melody instrument piano guitar violin drums notes chords rhythm tool")},
  noeuds=['Jouer une musique'], outils=['Musique...'], guides=['musique'])
I('video', 'sons', '📺', {
    'fr': ("Montrer une vidéo", "vidéo film cinématique intro mp4 clip"),
    'en': ("Show a video", "video movie cutscene cinematic intro mp4 clip")},
  noeuds=['Jouer la vidéo', 'Quand la vidéo est finie'], aussi=['Mettre la vidéo en pause', 'Arrêter la vidéo'], objets=['video'], projets=['essai_video'])

# ----- Physique -----
I('gravite', 'physique', '🍎', {
    'fr': ("Des objets qui tombent et rebondissent", "gravité tomber rebondir rebond physique balle ballon rouler frottement glisse poids chute"),
    'en': ("Objects that fall and bounce", "gravity fall falling bounce bouncy physics ball roll friction slippery weight drop")},
  noeuds=['Rebond et frottement', 'Gravité du monde', 'Figer / libérer'], comps=['2d2', '3d2'], guides=['comportement#tombe', 'scene#physique'], projets=['labo_billes'])
I('lancer', 'physique', '🚀', {
    'fr': ("Lancer ou pousser un objet avec force", "lancer pousser force élan catapulte jeter propulser frapper vitesse"),
    'en': ("Throw or push an object with force", "throw push force launch catapult toss propel kick impulse speed")},
  noeuds=['Pousser (angle, force)', 'Pousser (3D)', 'Lancer devant soi', 'Régler la vitesse', 'Régler la vitesse (3D)'], guides=['prendre#lancer-2d', 'prendre#lancer-3d', 'scripts#camera'])
I('corde', 'physique', '🪢', {
    'fr': ("Une corde, un pont, couper une corde", "corde couper pont chaîne ressort relier attacher lier pendre pendule balancer charnière"),
    'en': ("A rope, a bridge, cutting a rope", "rope cut bridge chain spring link attach tie hang pendulum swing hinge")},
  noeuds=['Relier', 'Couper les liaisons', 'Cordes et liaisons', 'Quand une corde est coupée'], projets=['coupe_corde', 'pont_cordes'])
I('vehicule', 'physique', '🚗', {
    'fr': ("Une voiture, un véhicule qui roule", "voiture véhicule rouler roue roues moteur camion conduire course moto kart auto accélérer freiner frein pédale pédales volant tourner déraper dérapage drift suspension tremplin compteur vitesse pencher"),
    'en': ("A car, a rolling vehicle", "car vehicle drive wheel wheels motor truck driving race racing bike kart accelerate brake handbrake pedal pedals steering turn drift suspension ramp speedometer tilt")},
  noeuds=['Moteur de roue'], aussi=['Relier'], comps=['3d8'], guides=['voiture', 'objet#moteur'], projets=['essai_voiture', 'petit_bolide', 'balade_camion', 'camion_pousse_tout'])
I('accrocher', 'physique', '📎', {
    'fr': ("Accrocher un objet à un autre", "accrocher attacher coller tenir porter main arme suivre suivi"),
    'en': ("Attach an object to another", "attach stick hold carry hand weapon follow parent")}, noeuds=['Accrocher à'], guides=['prendre#objets'])

# ----- Cases, cartes, puzzles -----
I('aligner', 'cases', '💎', {
    'fr': ("Aligner 3 gemmes (match 3)", "aligner trois 3 gemmes bonbons candy crush match grille échanger"),
    'en': ("Match 3 gems", "match three 3 gems candy crush grid swap line")},
  noeuds=['Grille à aligner 3', 'Quand une pièce est alignée', 'Quand le coup est fini', "Quand l'échange est refusé", 'Montrer un coup possible'],
  projets=['trois_gemmes'])
I('cases', 'cases', '♟️', {
    'fr': ("Se déplacer case par case", "case cases grille plateau pion échecs dames damier hexagone hexagones isométrique tactique terrain"),
    'en': ("Move cell by cell", "cell cells grid board pawn chess checkers hexagon hex isometric tactics tile terrain")},
  noeuds=['Aller à la case', "Avancer d'une case", 'Montrer les cases accessibles', 'Remplir la grille', 'Forme de la grille', 'Terrain de cases'],
  aussi=['Taille des cases', 'Case touchée'], projets=['duel_pions', 'escouade', 'essai_grilles'])
I('cartes', 'cases', '🃏', {
    'fr': ("Un jeu de cartes", "cartes carte poker piocher blackjack 21 main mélanger distribuer paire"),
    'en': ("A card game", "cards card poker draw blackjack 21 hand shuffle deal pair")},
  noeuds=['Combinaison de cartes', 'Choisir au hasard par tag', 'Ranger en ligne'], projets=['vingt_et_un', 'main_poker'])
I('melanger', 'cases', '🔀', {
    'fr': ("Échanger ou mélanger des objets", "échanger mélanger places permuter taquin ordre ranger casse-tête sélectionner"),
    'en': ("Swap or shuffle objects", "swap shuffle places switch order sort puzzle select")},
  noeuds=['Échanger les places', 'Mélanger les places', 'Sélectionner'], projets=['arc_en_ciel'])
I('relier-points', 'cases', '🔗', {
    'fr': ("Relier des points de la même couleur", "relier points fils flow couleur connecter câbles tuyaux"),
    'en': ("Connect dots of the same colour", "connect dots wires flow color colour link pipes cables")},
  noeuds=['Relier les points', 'Quand une paire est reliée', 'Quand tout est relié'], projets=['relie_points'])

# ----- Histoire et dialogues -----
I('dialogue', 'histoire', '💬', {
    'fr': ("Faire parler un personnage", "dialogue parler dire phrase discussion pnj bulle personnage conversation"),
    'en': ("Make a character talk", "dialogue dialog talk say speak sentence npc bubble character conversation")},
  noeuds=['Dire', 'Montrer un personnage'], guides=['bases#dialogue', 'novel'], projets=['gardien_pont', 'porte_jardin'])
I('choix', 'histoire', '🔀', {
    'fr': ("Une réponse qui change la suite", "choix choisir réponse question quiz décision branche fin fins oui non"),
    'en': ("An answer that changes what happens", "choice choose answer question quiz decision branch ending endings yes no")},
  noeuds=['Poser un choix'], guides=['novel#suite'], projets=['porte_jardin', 'gardien_pont', 'novel_pompon'])
I('novel', 'histoire', '📖', {
    'fr': ("Un visual novel, une histoire à lire", "visual novel histoire roman bande dessinée bd raconter récit renpy lire livre"),
    'en': ("A visual novel, a story to read", "visual novel story comic tell tale renpy read book")},
  noeuds=['Mode roman', 'Changer le décor', 'Montrer un personnage'], guides=['novel'], projets=['novel_pompon', 'essai_novel', 'porte_jardin'])
I('novel-mini-jeu', 'histoire', '🕹️', {
    'fr': ("Un mini-jeu dans une histoire", "mini-jeu mini jeu minijeu visual novel histoire mélanger combiner mixer 2d 3d scène hud prefab revenir"),
    'en': ("A mini-game in a story", "mini-game minigame mini game visual novel story mix combine modes 2d 3d scene hud prefab return")},
  noeuds=['Quand le dialogue est fini', 'Placer une scène', 'Aller à la scène'], guides=['novel#mini-jeu'], projets=['novel_pompon'])
I('sms', 'histoire', '📲', {
    'fr': ("Une histoire en messages de téléphone", "sms message téléphone texto chat messagerie"),
    'en': ("A story told in text messages", "sms text message phone texting chat messaging")}, noeuds=['Mode SMS'], projets=['message_minuit'])
I('portrait', 'histoire', '🎭', {
    'fr': ("Un portrait qui cligne des yeux et parle", "portrait visage yeux cligner bouche parler tête respirer vivant avatar"),
    'en': ("A portrait that blinks and talks", "portrait face eyes blink mouth talk head breathe alive avatar")},
  noeuds=['Faire parler (portrait)', 'Pencher la tête (portrait)'], objets=['portrait'], outils=['Portrait animé...'], guides=['portrait'], projets=['essai_portrait'])

# ----- 3D -----
I('jeu-3d', '3d', '🧊', {
    'fr': ("Un jeu en 3D", "3d trois dimensions relief cube monde modèle décor"),
    'en': ("A 3D game", "3d three dimensions world cube model scenery")},
  comps=['3d1', '3d2', '3d3'], projets=['boule_chrome', 'balade_camion', 'tour_plateformes', 'bivouac'])
I('animer-3d', '3d', '🦴', {
    'fr': ("Animer un modèle 3D (coffre, porte, personnage)", "animer animation modèle 3d coffre porte ouvrir couvercle squelette os bras jambe pose image clé keyframe prêter glb marche"),
    'en': ("Animate a 3D model (chest, door, character)", "animate animation 3d model chest door open lid skeleton bones rig arm leg pose keyframe lend retarget glb walk")},
  noeuds=["Vitesse de l'animation", "Jouer l'animation nommée"], outils=['Animation 3D...'], guides=['animation-3d'], projets=['essai_anim3d'])
I('entrer-3d', '3d', '🏠', {
    'fr': ("Entrer dans une maison, passer une porte (3D)", "entrer maison porte ouvrir passer traverser arche tunnel grotte intérieur dedans creux mur bloque forme solide collision boîte 3d"),
    'en': ("Go into a house, through a door (3D)", "enter house door open go through walk arch tunnel cave inside interior hollow wall blocks solid shape collision box 3d")},
  noeuds=["Vitesse de l'animation", 'Quand se touchent'], guides=['comportement#forme', 'animation-3d'], projets=['essai_formes'])
I('pencher-3d', '3d', '📐', {
    'fr': ("Pencher, tourner, agrandir un objet 3D", "pencher incliner tourner pivoter coucher allonger redresser droit agrandir étirer taille poser au sol bouger bandeau anneau anneaux flèches toboggan pente rampe toit tonneau angle désélectionner pont-levis pont levis trappe bascule balançoire charnière pendant le jeu"),
    'en': ("Tilt, turn or resize a 3D object", "tilt lean slope incline turn rotate lay down straighten upright resize stretch scale put on ground move toolbar ring rings arrows gizmo slide ramp roof barrel angle deselect drawbridge bridge trapdoor hatch seesaw swing hinge during the game")},
  noeuds=['Pencher un objet (3D)'], guides=['bandeau', 'bandeau#angle', 'bandeau#jeu'], projets=['essai_pencher', 'essai_pont'])
I('grille-3d', '3d', '🧱', {
    'fr': ("Construire une maison, coller des pièces en 3D", "construire bâtiment maison mur murs sol route ville pièce pièces kit coller bord aligner grille aimantée quadrillage case étage pinceau rectangle gomme solide traverser pareils tous"),
    'en': ("Build a house, snap pieces together in 3D", "build building house wall walls floor road city piece pieces kit snap edge align grid cell tile storey brush rectangle eraser solid walk through identical all")},
  guides=['grille', 'grille#solide', 'comportement#forme'], projets=['essai_grille3d'])
I('vue-3d', '3d', '🎦', {
    'fr': ("Changer de vue en 3D", "vue caméra 3d première personne yeux derrière dessus troisième tourner cinéma fps"),
    'en': ("Change the view in 3D", "view camera 3d first person eyes behind above third rotate cinema fps")},
  noeuds=['Vue de la caméra (3D)', 'Caméra qui tourne (3D)', 'Plan de cinéma (3D)', 'Champ de vision (3D)'], guides=['camera-3d', 'camera-3d#jeu'], projets=['balade_camion', 'bivouac'])
I('camera-respire', '3d', '😮‍💨', {
    'fr': ("Faire respirer la caméra (jeu d'horreur)", "caméra respire respiration souffle horreur peur monter descendre doucement haut bas balancement balancer pas marche première personne incliner"),
    'en': ("Make the camera breathe (horror game)", "camera breathe breathing breath horror scary gently up down sway bob bobbing head walk steps first person tilt")},
  noeuds=['Grandir en douceur', 'Répéter toutes les', 'Attendre', 'Tremblement'], guides=['camera-3d#respiration'])
I('ciel-3d', '3d', '☀️', {
    'fr': ("Le ciel, le soleil et la lumière en 3D", "3d ciel soleil lumière ombre éclairage projecteur lampe matin soir"),
    'en': ("Sky, sun and light in 3D", "3d sky sun light shadow lighting spotlight lamp morning evening")},
  noeuds=['Ambiance 3D', 'Soleil (3D)'], objets=['forme_lampe', 'forme_projecteur'], guides=['lumieres#lampe', 'scene#ambiance'], projets=['bivouac'])
I('fluide-3d', '3d', '🐢', {
    'fr': ("Rendre un jeu 3D plus fluide", "3d fluide lent rame ramer saccade qualité performance fps"),
    'en': ("Make a 3D game smoother", "3d smooth slow lag laggy stutter quality performance fps")}, noeuds=['Qualité 3D'])

# ----- Variables et scripts -----
I('hasard', 'logique', '🎲', {
    'fr': ("Mettre du hasard", "hasard aléatoire random dé tirer au sort chance probabilité surprise"),
    'en': ("Add randomness", "random randomness dice chance luck probability surprise")},
  noeuds=['Nombre au hasard', 'Tirer au hasard', 'Une chance sur 100', 'Choisir au hasard par tag'], guides=['bases#hasard'], projets=['pluie_asteroides'])
I('variable', 'logique', '📦', {
    'fr': ("Retenir une valeur (variable)", "variable valeur retenir mémoire nombre stocker chaque objet"),
    'en': ("Remember a value (variable)", "variable value remember memory number store each object")},
  noeuds=['Modifier variable', 'Ajouter à variable', 'Valeur de variable', 'Variable changée'], guides=['bases#afficher-score', 'variables', 'scripts#variables'], projets=['potager'])
I('condition', 'logique', '❓', {
    'fr': ("Faire quelque chose seulement si…", "si condition alors sinon seulement quand vérifier comparer test"),
    'en': ("Do something only if…", "if condition then else only when check compare test")},
  noeuds=['Si variable', 'Condition', 'Selon la valeur', 'Comparer deux valeurs'], guides=['bases#score-10'], projets=['arc_en_ciel', 'menu_jeu'])
I('attendre', 'logique', '⏳', {
    'fr': ("Attendre, répéter toutes les secondes", "attendre délai pause répéter boucle chaque seconde toutes les régulièrement plus tard"),
    'en': ("Wait, repeat every second", "wait delay repeat loop every second regularly later interval")},
  noeuds=['Toutes les', 'Attendre', 'Répéter', 'À chaque image'], aussi=['Pas plus souvent que'], guides=['bases#attendre', 'scripts#attendre'])
I('tableau', 'logique', '📊', {
    'fr': ("Un tableau de données (monstres, objets…)", "tableau données ligne colonne liste monstres fiches statistiques excel"),
    'en': ("A data table (monsters, items…)", "table data row column list monsters stats sheet excel array")},
  noeuds=['Pour chaque ligne', 'Remplir depuis le tableau', 'Case du tableau'], outils=['Tableaux de données...'], projets=['bestiaire'])
I('mes-noeuds', 'logique', '🧰', {
    'fr': ("Réutiliser ses nœuds, appeler un événement", "fonction réutiliser appeler événement mes nœuds répétition bloc regrouper"),
    'en': ("Reuse nodes, call an event", "function reuse call event my nodes block group")},
  noeuds=['Lancer mon nœud', 'Appeler un événement', 'Quand on appelle'], projets=['sous_marin', 'lutin_pieces'])
I('script', 'logique', '📜', {
    'fr': ("Écrire un script (Lua)", "script scripts lua code coder programmer programmation"),
    'en': ("Write a script (Lua)", "script scripts lua code coding program programming")},
  noeuds=['Lancer un script', 'Nœud de script'], outils=['Scripts...'], guides=['scripts', 'noeud-script'], projets=['scripts_fleurs'])
I('noeud-script', 'logique', '🧬', {
    'fr': ("Créer son propre nœud", "créer inventer nouveau nœud personnalisé propre fabriquer"),
    'en': ("Create your own node", "create make new custom node own")},
  noeuds=['Nœud de script', 'Nœud de script (sorties)', 'Lancer mon nœud'], guides=['noeud-script', 'scripts#noeud'], projets=['essai_scripts5'])
I('projet', 'logique', '📤', {
    'fr': ("Publier, partager son jeu, régler l'écran", "publier partager exporter apk android web html zip copie sauvegarder google drive dropbox internet nuage cloud projet installer donner ami identifiant écran portrait paysage debout couché bandes noires taille cadre jaune"),
    'en': ("Publish or share a game, set up the screen", "publish share export apk android web html zip copy backup google drive dropbox online internet cloud project install give friend id screen portrait landscape upright sideways black bars size yellow frame")}, guides=['projet', 'projet#partager', 'projet#publier', 'projet#ecran'])
I('pc', 'logique', '💻', {
    'fr': ("Utiliser YopNext sur un PC, exporter en .exe", "pc ordinateur windows exe exécutable souris clavier installer télécharger portable bureau linux mac tablette vers pc google drive dropbox internet nuage"),
    'en': ("Use YopNext on a PC, export an .exe", "pc computer windows exe executable mouse keyboard install download laptop desktop linux mac tablet to pc google drive dropbox internet cloud")}, guides=['pc', 'pc#exe', 'pc#passer'])
I('accueil', 'logique', '🏠', {
    'fr': ("Se repérer sur l'écran d'accueil (projets, exemples, modules)", "accueil démarrage premier écran projet projets créer nouveau ouvrir renommer dupliquer supprimer copie sauvegarde récupérer version exemple module installer importer zip paramètres"),
    'en': ("Find your way on the home screen (projects, examples, modules)", "home start first screen project projects create new open rename duplicate delete backup restore version example module install import zip settings")}, guides=['accueil'])
I('langue', 'logique', '🌍', {
    'fr': ("Changer la langue de YopNext", "langue traduire traduction français anglais espagnol"),
    'en': ("Change the language of YopNext", "language translate translation english french spanish")}, guides=['langue'])
I('fichiers', 'logique', '📁', {
    'fr': ("Quels fichiers YopNext sait lire (images, sons, 3D…)", "fichier fichiers extension extensions format formats lire importer accepté refusé convertir png jpg webp gif svg ogg wav mp3 glb gltf fbx obj vrm stl mp4 webm ttf otf poids limite maximum"),
    'en': ("Which files YopNext can read (images, sounds, 3D…)", "file files extension extensions format formats read import accepted refused convert png jpg webp gif svg ogg wav mp3 glb gltf fbx obj vrm stl mp4 webm ttf otf weight limit maximum")},
  guides=['essentiel#fichiers', 'essentiel#refuses', 'essentiel#limites'])
I('unites', 'logique', '📏', {
    'fr': ("Les unités et le centre de la scène (mètres, X, Y)", "unité unités mesure mètre mètres pixel pixels degré degrés seconde centre milieu origine zéro coordonnées repère axe axes x y z position coin taille image résolution"),
    'en': ("Units and the centre of the scene (metres, X, Y)", "unit units measure metre metres meter meters pixel pixels degree degrees second centre center middle origin zero coordinates axis axes x y z position corner size image resolution")},
  guides=['essentiel#unites', 'essentiel#centre', 'essentiel#objet', 'essentiel#3d', 'essentiel#taille-images'])
I('prendre', 'objets', '🤾', {
    'fr': ("Prendre, tenir et lancer un objet", "prendre ramasser attraper saisir tenir porter main lancer jeter cloche arc balle grenade pierre arme épée première personne fps"),
    'en': ("Pick up, hold and throw an object", "pick up grab take hold carry hand throw lob toss arc ball grenade rock weapon sword first person fps")},
  noeuds=['Accrocher à'], aussi=['Quand touche un tag', 'Tirer', 'Faire apparaître', 'Régler la vitesse (3D)'], guides=['prendre', 'prendre#yeux', 'prendre#corps'])
I('hud', 'interface', '🕹️', {
    'fr': ("Changer le joystick et les boutons du joueur", "hud interface joystick manette commandes contrôles bouton saut action couleur image changer personnaliser apparence écran joueur"),
    'en': ("Change the joystick and the player's buttons", "hud ui interface joystick controls control button jump action colour color image change customize custom look screen player")},
  noeuds=['Ouvrir le HUD', 'Fermer le HUD'], aussi=['Bouton appuyé'], objets=['joystick', 'bouton_action'], guides=['interface#hud', 'interface#style'])
