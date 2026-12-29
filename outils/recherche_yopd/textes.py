"""Textes de la page « Je veux faire… » de YopNext (outils/generer_recherche_yopd.py). Ici : fr et en.
Les autres langues : langues/<langue>.txt (une idée de plus dans idees.py = une ligne de plus dans chacun de ces fichiers).
{n} = un nombre. MOTS_VIDES = les petits mots que la recherche ignore."""

TEXTES = {
    'fr': dict(
        menu="Chercher", titre="Je veux faire…", sous="Dis ce que tu veux faire dans ton jeu : YopNext te montre les tutoriels, les exemples et les nœuds.",
        description="Cherche ce que tu veux faire dans ton jeu (sauter, tirer, secouer l'écran, dialogue…) : YopNext te montre les tutoriels, les exemples à ouvrir et les nœuds à utiliser.",
        case="Ex. : secouer l'écran, tirer, porte…", effacer="Effacer", idees="Choisis une idée", tout="Tout",
        tutos="Tutoriels", exemples="Exemples dans YopNext", noeuds="Nœuds utiles", proches="Voir aussi",
        pas_tuto="Pas encore de tutoriel sur ce sujet : le mieux est d'ouvrir un exemple.",
        pas_exemple="Pas encore d'exemple en ligne sur ce sujet.",
        ouvrir="Ces exemples s'ouvrent dans l'application YopNext : sur la page d'accueil, touche **{N:Exemples}**, puis tape le nom de l'exemple.",
        cest_quoi="C'est quoi ?", regarde="Regarde :", essai="à partir de l'essai {n}",
        chercher_noeud="Dans YopNext, le bouton « + » de la page des nœuds les retrouve par leur nom. Touche un nœud ici pour voir les exemples qui l'utilisent.",
        sans_noeud="Sans nœud : dans la scène, choisis l'objet, puis {N:Comportement}", ajouter="À poser dans la scène avec « {N:+ Ajouter} »", outil="Dans le menu {N:Outils}",
        rien="Rien trouvé pour « {q} ».", rien2="Essaie un mot plus simple, choisis une idée ci-dessous, ou demande sur", presque="Rien d'exact pour « {q} ». Voici le plus proche ; sinon, demande sur",
        pied="YopNext, le prochain Yop2D"),
    'en': dict(
        menu="Search", titre="I want to make…", sous="Say what you want to do in your game: YopNext shows you the tutorials, the examples and the nodes.",
        description="Search for what you want to do in your game (jump, shoot, shake the screen, dialogue…): YopNext shows you the tutorials, the examples to open and the nodes to use.",
        case="E.g. shake the screen, shoot, door…", effacer="Clear", idees="Pick an idea", tout="All",
        tutos="Tutorials", exemples="Examples inside YopNext", noeuds="Useful nodes", proches="See also",
        pas_tuto="No tutorial on this topic yet: the best way is to open an example.",
        pas_exemple="No online example on this topic yet.",
        ouvrir="These examples open in the YopNext app: on the home page, tap **{N:Exemples}**, then type the name of the example.",
        cest_quoi="What is it?", regarde="Look at:", essai="from build {n}",
        chercher_noeud="In YopNext, the “+” button of the nodes page finds them by name. Tap a node here to see the examples that use it.",
        sans_noeud="Without nodes: in the scene, pick the object, then {N:Comportement}", ajouter="Place it in the scene with “{N:+ Ajouter}”", outil="In the {N:Outils} menu",
        rien="Nothing found for “{q}”.", rien2="Try a simpler word, pick an idea below, or ask on", presque="No exact match for “{q}”. Here is the closest; otherwise, ask on",
        pied="YopNext, the next Yop2D"),
}

MOTS_VIDES = {
    'fr': "je j veux voudrais voudrai peux peut on comment faire fait fais mettre met avoir avec sans dans sur sous un une des de du d le la les l ce cet cette ces mon ma mes "
          "son sa ses notre nos leur au aux a à et ou où en y qui que qu quoi pour par est sont être il elle ils elles se s ne n pas plus très jeu jeux yopd moteur "
          "quand lorsque comme chose quelque autre moi créer ajouter utiliser besoin aide objet objets inspecteur me te",
    'en': "i want would like to can could how do does make making made have get with without in on under a an the this that these those my its his her their our at and or of "
          "for by is are be it he she they not when while as thing something some other me game games yopd engine create add use using need help please object objects inspector",
}
