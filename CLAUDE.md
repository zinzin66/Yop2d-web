# Yop2D — site web (mémoire pour Claude)

Site officiel de Yop2D, moteur de jeu 2D no-code pour Android, publié avec
GitHub Pages : `https://zinzin66.github.io/Yop2d-web/` (branche `main`).
Le code du moteur est dans le dépôt **PRIVÉ** `zinzin66/yop2d-moteur` (branche la plus avancée :
`Yop2d-animation`). Le dépôt **public** `zinzin66/yop2d` ne contient QUE les versions publiées
(Releases, fichier `Yop2D.apk`) : le bouton « Télécharger » du site et la recherche de mises à jour
du moteur lisent ses Releases. Ne jamais y mettre de code (depuis le 29/09/2026).

## YOPNEXT A SON PROPRE SITE (29/12/2026, décision de l'utilisateur : plus de « yop2d », « yopd » ni de pseudo dans l'adresse)
Site : `https://yopnext.github.io/`, dépôt public `yopnext/yopnext.github.io` (organisation GitHub `yopnext`, créée par l'utilisateur). Pages, aides, projets et modules en ligne,
textes, générateurs et TÉLÉCHARGEMENTS (Releases) de YopNext : TOUT EST LÀ-BAS, lire son CLAUDE.md. Lu par l'application à partir de la version 289 (Windows 37).
ICI, `yopd/` est GELÉ : ses pages envoient vers le nouveau site ; `projets.json`, `modules.json`, zips et vignettes restent pour les anciennes applications (ne rien y ajouter, ne pas supprimer).
`outils/yopnext.py` = ce que le site de Yop2D dit de YopNext. TOUTES LES NOTES CI-DESSOUS sur `yopd/`, `outils/*_yopd*`, les aides et les Releases de YopD / YopNext sont de l'HISTOIRE :
les mêmes règles valent dans le nouveau dépôt, avec les noms sans « _yopd » (`generer_yopd.py` -> `generer_site.py`, `yopd/projets.json` -> `enligne/projets.json`).

CE QU'IL RESTE À FAIRE POUR YOPNEXT : `A_FAIRE.md` du dépôt privé `zinzin66/yopd`, seule liste à jour (31/12/2026). Les « à faire » sur YopD plus bas, `SORTIE_YOPD.md` et les `PROJET_*_YOPD.md` sont de l'histoire.

## YOPD S'APPELLE YOPNEXT (28/12/2026, décision de l'utilisateur ; essai 288, validé le 29/12)
Tout nouveau texte écrit « YopNext » (13 langues). Les notes ci-dessous disent encore YopD : c'est la même appli. Ne pas confondre avec « Yop2D Next » (ancienne version de test).
GARDÉ : les adresses `/yopd/` (l'appli les lit), les noms de fichiers et de scripts en minuscules. Une demande écrite AVANT le changement de nom et fusionnée après :
lancer `python3 outils/renommer_yopnext.py`, puis `generer_yopd.py <clone>`, `generer_accueil.py`, `generer_llms_full.py`.
Logo `yopd/logo_yopnext.png` (petit : barre du haut), icône `yopd/icone_yopnext.png` ; `logo_yopd.png` reste pour les anciens liens. RENOMME (accueil_yopd.py) = la phrase « YopNext s'appelait YopD »
sous les boutons (hors fr / en PAS RELUE), à enlever quand les testeurs seront passés à YopNext.
FICHIERS À PUBLIER dans les Releases de CE dépôt (remplace les noms donnés plus bas) : `YopNext.apk` (« latest », étiquette `yopnext-288`) et `YopNext-Windows.zip` (« pre-release », étiquette
`yopnext-windows-36`). Les boutons acceptent aussi les anciens noms (`YopD.apk`, `YopD-Windows.zip`) et additionnent leurs téléchargements. PAS FAIT : les captures montrent encore « YopD ».

## DÉCISION DU 23/12/2026 : YOPD REMPLACE NEXT (et, petit à petit, Yop2D)
Phrase de l'utilisateur : « YopD remplace Next. Et petit à petit va remplacer Yop2D. » Yop2D Next ne sortira pas : tout le nouveau travail
est pour YOPD (`yopd/`). La décision du 02/12 ci-dessous est gardée pour mémoire.
YOPD DANS LES FICHIERS POUR IA (23/12/2026, l'ancienne règle « PAS dans llms.txt » est ANNULÉE) : `outils/llms_yopd.py` fabrique la section
« YopD » de `llms.txt` (courte, appelée par generer_accueil.py) et de `llms-full.txt` (à la fin : les aides anglaises en entier, le tableau
des ordres de script, les projets en ligne ; appelée par generer_llms_full.py). NOUVELLE AIDE YOPD ou NOUVEAU PROJET EN LIGNE = relancer
`generer_accueil.py` PUIS `generer_llms_full.py`. Faits à dire aux IA (STATUT du script) : en test, pas sur Google Play, pas de date,
remplace Next, l'appli à installer aujourd'hui reste Yop2D ; pour YopD seulement, les scripts Lua sont permis. Les phrases
« Yop2D Next, bientôt disponible » de ces 2 fichiers sont corrigées (« ancienne version de test, remplacée par YopD »).
ON NE PARLE PAS D'IMPORT (24/12/2026, demande de l'utilisateur) : Yop2D et YopD sont DEUX PROJETS DISTINCTS, les projets de l'un ne s'ouvrent
pas dans l'autre (compatibilité « pratiquement impossible »). La puce « Vos projets du Yop2D actuel s'importent » est retirée de l'accueil YopD
(13 langues, 'toujours' de accueil_yopd.py : 4 puces), de llms.txt, llms-full.txt et du README du dépôt public. Ne plus écrire qu'on peut importer.
FAIT le 25/12/2026 (accord de l'utilisateur) : « YopD est le futur remplaçant de Yop2D » est écrit sur l'accueil de Yop2D (12 langues) et de YopD (13), même texte
(REMPLACE de outils/accueil_yopd.py ; hors fr / en PAS RELU) : encore en test, Yop2D reste disponible, deux applis séparées, projets non compatibles. À RÉÉCRIRE quand YopD sera sur Google Play.
Discussion d'origine (24/12) : annoncer franchement sur le site de Yop2D que YopD est son successeur (avis donné : dire « remplacé par »
plutôt que « abandonné », et seulement quand YopD sera en test ouvert Discord / itch.io, puis test fermé Google Play = fiche séparée).
FAIT le 25/12/2026 : sur les pages du site, plus aucun texte n'annonce la sortie de Next : NOTICE_NEXT (nœuds, 10 langues) et FICHE_NEXT (fiches « Comment faire », pages de questions,
page de recherche) disent « ancienne version de test remplacée par YopD » (hors fr / en PAS RELU). Les fiches restent : l'idée est la même dans Yop2D.

STATISTIQUES DE YOPD (24/12/2026, avant la mise au téléchargement de YopD sur GitHub) : `confidentialite.html` a une section « YopD » (fr `#yopd`, en `#yopd-en`)
qui liste ses signaux. AVIS DONNÉ à l'utilisateur (pas de refus) : YopD reste dans le MÊME projet PostHog que Yop2D (on le trie avec le filtre `app = YopD`). Ajouts faits dans YopD
(`StatsPlusYop.inl` du dépôt yopd, dans l'APK qui suit l'essai 254) : nom de l'exemple / projet en ligne / module, signal `tool_opened` (quel outil), modèle de
l'appareil, langue choisie dans YopD. NOUVEAU SIGNAL dans YopD = le dire dans cette section (fr et en).

## DÉCISION DU 02/12/2026 (REMPLACÉE le 23/12/2026) : TOUT POUR YOP2D NEXT
Le Yop2D actuel (Java) est ABANDONNÉ au profit de Yop2D Next : tous les nouveaux changements, améliorations, jeux, exemples,
tutoriels sont pour NEXT UNIQUEMENT (exemples -> `exemples_next/`, modèles Next, `guides_next/`, fiches « Comment faire » Next).
Ne plus rien ajouter pour le Yop2D actuel (ni `exemples/`, ni guides du moteur Java), sauf demande contraire de l'utilisateur.

## L'utilisateur
- Ne sait pas programmer : expliquer simplement, en français, sans jargon.
- Travaille uniquement sur une tablette Android, avec GitHub dans le navigateur.
- Quand il doit modifier un fichier lui-même, lui donner des sections complètes
  prêtes à coller, repérées par `//haut1` … `//bas1`, `//haut2` … `//bas2`.
- Les changements passent par une demande de fusion (pull request) vers `main` :
  l'utilisateur la valide avec « Merge ». Le site est à jour 1 à 2 minutes après.

## Pages
- Nouvelle vidéo YouTube : l'ajouter en tête de `VIDEOS` (`generer_accueil.py`) avec ses textes
  dans "videos" des 9 fichiers `outils/accueil/<langue>.json`, et dans le guide concerné (bloc "video").
- Accueil (présentation, comparatif avec d'autres moteurs, FAQ) en 9 langues,
  **généré** par `python3 outils/generer_accueil.py` depuis `outils/accueil/<langue>.json`.
  Anglais : `index.html` (racine) ; autres : `<langue>/index.html` (ex. `/fr/`).
  Dans les textes, `@/` = racine du site ; `{nb_noeuds}` = nombre de nœuds de l'aide (calculé) ; `{nb_exemples}` = nombre d'exemples de `exemples/exemples.json` (calculé, plus besoin d'écrire « vingt et un » à la main). La racine envoie vers `/<langue>/` si
  `?lang=xx` ou si le visiteur a déjà choisi une langue (clé `yop2d-langue`),
  sinon propose la langue du téléphone dans un bandeau. Captures : liste `IMAGES`
  du script, toutes en `.png` à la racine (depuis le 30/09/2026), dans l'ordre des blocs « vitrine » :
  interface_demarage, interface_modeles, interface_bibliotheque, interface_editeur, interface_tuiles, interface_animation,
  interface_titre, interface_text (dialogues.txt), interface_noeuds, interface_editeur_noeuds, exemples_jeux,
  et côte à côte (un élément de `IMAGES` peut être une liste) interface_editeur_telephone +
  interface_editeur_noeuds_telephone. Une image absente est masquée. Nouvelles captures fournies le 30/09/2026 :
  à refaire avec la 0.1.948 (nouvelle barre d'outils et nouvelle fenêtre de réglage) : interface_editeur,
  interface_editeur_noeuds, interface_noeuds, interface_modeles (carte du guide) et les 2 captures téléphone.
  Faits à respecter : gratuit, jamais de pub, code source fermé, jeux libres
  (donner, vendre), aucun logo/filigrane dans les jeux, Android 8+ (depuis la version 1.0.1238), hors ligne,
  APK mais pas encore AAB, statistiques PostHog (Europe) anonymes désactivables,
  « développeur indépendant » (jamais de nationalité).
- `llms.txt` : résumé en anglais pour les IA (faits, liens, liste des nœuds,
  comparatif, FAQ), **généré** en même temps que l'accueil par `generer_accueil.py`.
  Relancer ce script après un changement des guides ou des nœuds.
- `testeur.html` : page testeurs en 9 langues, **générée**
  par `python3 outils/generer_testeur.py` (textes dans le script ; une seule langue
  affichée selon `?lang=`, le dernier choix ou le téléphone). Le moteur l'ouvre avec
  `?lang=<langue du moteur>`.
  `confidentialite.html` : confidentialité.
- `aide.html` : aide ouverte depuis le moteur dans une WebView.
- `guides/` : 9 guides débutant en 9 langues, **générés** (voir « Guides » plus bas).
  Français : `guides/<guide>.html` ; autres langues : `guides/<langue>/<guide>.html`.
  Page « Tous les guides » (générée aussi) : `guides/index.html` (fr), `guides/<langue>/index.html` ;
  textes dans `TOUS` de `generer_guides.py`. Accueil et `llms.txt` y renvoient.
  `guides/move-character.html` = redirection vers `guides/en/deplacer-personnage.html`.
- `exemples/` : **exemples téléchargeables par le moteur** (depuis le 30/09/2026). `<id>.zip` (projet Yop2D) +
  `<id>.png` (vignette 300 x 300) ; textes (nom, description en 9 langues, `version`, `moteur_min` = build minimal)
  dans `outils/exemples/source.json`. `python3 outils/generer_exemples.py` écrit `exemples/exemples.json` (lu par
  l'onglet Exemples du moteur, tailles calculées) et la page `exemples/<langue>.html` ; relancer ensuite
  `generer_accueil.py` (`llms.txt` liste les exemples). Exemple modifié → augmenter sa `version` (le moteur
  retélécharge). Nouvel exemple → zip + png dans `exemples/`, entrée dans `source.json`, générer.
  Le moteur (à partir de la version qui suit la 0.1.948) n'intègre plus que Platformer et Neon shooter.
  Depuis le 02/10/2026, le zip publié s'appelle `<id>-<version>.zip` (le cache du site, ~10 min, servait l'ancien zip
  sous le même nom) : les générateurs du moteur écrivent `<id>.zip`, `generer_exemples.py` le renomme et efface les
  versions précédentes. Un exemple modifié SANS changer sa `version` ne sera pas retéléchargé.
- `modeles/` : **modèles de projet pour Yop2D Next** (depuis le 29/11/2026 : Next ne les embarque pas). `python3 outils/generer_modeles.py <clone du moteur>` lit `app/src/editeur/assets/modeles/` du moteur (branche `mise-a-jour-1-0`) et écrit `modeles/<id>-<empreinte>.zip` (projet + images/sons/polices de la bibliothèque utilisés + `modele_textes.json`, les textes `{{t:cle}}` en 9 langues), `<id>.png`, `modeles.json` (catégories + 59 modèles ; modèles « guide » sautés). Relancer après un changement des modèles du moteur.
- LANGUES DES MODÈLES (02/12/2026) : le moteur Java donne 9 langues ; ar, fa, id (catégories, noms, descriptions, textes {{t:cle}} du jeu) viennent de `outils/modeles_langues/<langue>.json` {"français": "traduction"} (traduits par Claude, PAS RELUS), ajoutés par `completer_langues` d'ajouter_modeles_next.py (les 2 scripts listent les textes sans traduction). Guides pas à pas : fa / id des étapes, noms et descriptions écrits par `outils/guides_next.py` de Next (traductions dans `outils/langues/fa.json`, `id.json` de Next) ; textes du jeu des projets de guides en 12 langues (premier_jeu, premiere_histoire, mission_victoire, mission_apk passés en version 2). Vérifié : modèles, guides, musiques = 12 langues.
- MODÈLES PROPRES À NEXT (01/12/2026) : `outils/modeles_next/<id>/` (modele.json : nom, description, catégorie, ordre, **essai_min**, textes en 10 langues ; projet/ ; vignette.png) -> `python3 outils/ajouter_modeles_next.py` (lancé aussi à la fin de generer_modeles.py) ajoute le zip, la vignette et l'entrée dans modeles/modeles.json ; les textes du projet égaux au français deviennent {{t:cle}}. Next refuse un modèle dont essai_min dépasse son numéro d'essai. Premier : tableau_monstres (Tableaux de données, généré par outils/creer_exemple_tableaux.gd de Next).
- NOM DANS NEXT (04/12/2026) : l'interface de Next dit partout « Yop2D Next » (ex. {N:Bibliothèque Yop2D Next}, {N:Réglages de Yop2D Next}) ; « le Yop2D actuel » = l'ancienne appli.
- RÈGLE (03/12/2026, rappel de l'utilisateur) : Next a **12 langues** (les 10 + persan `fa` + indonésien `id`) : tout texte pour Next (noms et
  descriptions d'exemples, nœuds…) doit les avoir. Dans Next : `outils/langues/fa.json` et `id.json` puis `ajouter_langues.py`.
  FAIT (02/12/2026) : fa / id (et ar pour les modèles) dans modeles/modeles.json, guides_next/guides_next.json, musiques/musiques.json (voir « LANGUES DES MODÈLES »).
- `exemples_next/` : **exemples propres à Yop2D Next (les jeux 3D)** (02/12/2026, décision de l'utilisateur : RIEN dans l'APK de Next, tout
  se télécharge depuis le site : jeux, exemples, tutos). Textes (nom, description 10 langues, `version`, `essai_min`, ordre) :
  `outils/exemples_next/source.json`. `python3 outils/ajouter_exemples_next.py <clone de yop2d-next>` copie `outils/exemples3d/<id>.zip` et
  `<id>.png` de Next en `exemples_next/<id>-<empreinte>.zip/.png` et écrit `exemples_next/exemples_next.json` (lu par la page Exemples de
  Next, en tête ; le Yop2D actuel ne le lit pas). 7 jeux : Château de nuit, Course dans les collines, Parcours en hauteur, Pong 3D,
  Slalom en voiture, Défense du village, Stand de tir de la fête. Pas de page HTML ni de llms.txt tant que Next n'est pas sorti.
  02/12/2026 : + « Miam ! » (2D, style couper la corde, 3 niveaux, images HD dessinées ; `essai_min` 259 = 1er essai avec les cordes
  coupables). Les jeux 2D de Next vont AUSSI dans `exemples_next/` (le dossier de Next s'appelle encore `outils/exemples3d/`). Aide des nœuds :
  événement « Quand une corde est coupée » (NoeudEventCordeCoupee, ajouté à EVENEMENTS / CIBLES de generer_aide_noeuds.py et à `next_seulement`).
  + « La nuit des squelettes » (3D, course de survie au crépuscule vue par les yeux du héros, `essai_min` 260).
  + « As et jokers » (2D, poker et jokers façon Balatro simplifié, 52 cartes dessinées, `essai_min` 262 ; nœuds « Piocher des cartes »,
  « Ranger les cartes », « Combinaison de cartes (poker) » ajoutés à l'aide et à `next_seulement`).
  + « Petit bolide » (2D, on construit son véhicule puis « Go ! », 3 niveaux, `essai_min` 264 ; nouveau nœud « Assembler les pièces »
  (physique_assembler) ajouté à l'aide et à `next_seulement`).
  03/12/2026 : « Petit bolide » passé en version 2 (« Go ! » avec le véhicule vide = message gentil, on reste dans l'atelier ; trouvé par le robot testeur de Next).
  + « Coup de crayon » (2D, style cahier, on dessine au doigt pour résoudre 4 énigmes, `essai_min` 266 ; nœud « Dessiner au doigt »
  (dessiner_doigt) et événement « Quand un dessin est terminé » (NoeudEventDessinFini, ajouté à EVENEMENTS / CIBLES de generer_aide_noeuds.py)
  ajoutés à l'aide et à `next_seulement`).
  + « Tire les tiges » (03/12/2026, petit jeu court avec Pico, 4 niveaux, `essai_min` 266, aucun nœud nouveau). Idées de petits jeux suivants :
  A_FAIRE.md de Next.
  + « Sauve Pico ! » (03/12/2026, aligner 3 pour repousser un mur à pointes, 3 niveaux, `essai_min` 266, aucun nœud nouveau).
  + « Relie les points » (03/12/2026, idée de l'utilisateur, 3 grilles, `essai_min` 274 ; nouveau nœud « Relier les points » (relier_points)
  ajouté à l'aide et à `next_seulement`).
  + « Pico et le grenier mystérieux » (03/12/2026, point & clic, 3 pièces + inventaire, `essai_min` 266, aucun nœud nouveau).
  + « Qui est qui ? » (03/12/2026, deviner l'animal secret du hibou, 16 cartes, 3 manches, `essai_min` 266, aucun nœud nouveau).
  + « Les 7 différences » (03/12/2026, 3 images chambre / jardin / plage, loupe pour un indice, `essai_min` 266, aucun nœud nouveau).
  + « Les champignons chanteurs » (03/12/2026, style Simon : répéter une mélodie qui s'allonge, record, `essai_min` 266, aucun nœud nouveau).
  « Qui est qui ? » passé en version 2 (random(a, b) inclut b : le hibou tirait parfois 17 = aucune carte).
  + « Les caisses de pommes » (03/12/2026, style Sokoban, 3 niveaux, flèches et Recommencer, `essai_min` 266, aucun nœud nouveau).
  + « Objets cachés » (03/12/2026, 2 scènes : boutique du hibou, forêt d'automne ; 8 objets chacune, loupe, chronomètre, `essai_min` 266, aucun nœud nouveau).
  + « Le chemin de Pico » (03/12/2026, jeu de plateau façon jeu de l'oie contre le hibou = l'ordinateur, 30 cases, `essai_min` 266, aucun nœud nouveau).
  + « Mon Pico » (03/12/2026, compagnon virtuel : 4 jauges, manger / laver / dormir / jouer, sauvegarde, `essai_min` 266, aucun nœud nouveau).
  + « La fête des champignons » (03/12/2026, jeu de rythme : notes qui tombent sur 4 champignons, mélodie = tableau de données « Chanson », `essai_min` 266, aucun nœud nouveau).
  + « Mini-golf » (03/12/2026, 3D, 3 trous : tout droit, virage, champignons-rebonds + mare ; viser = tirer le doigt en arrière, `essai_min` 266, aucun nœud nouveau). Liste d'exemples demandée le 03/12 : TOUTE FAITE.
  04/12/2026 : « Grand Prix du village » (id grand_prix, `essai_min` 320 : correction des chemins 3D dans Next) REMPLACE « Course dans les collines »
  (retirée de source.json) : course 3D, 3 tours contre 3 rivales ; piste / voitures / sons = Starter Kit Racing de Kenney (CC0), décors = les 3 packs
  Quaternius ; fabriqué par outils/creer_grand_prix.gd de Next (argument : les zips de packs_itch/ dézippés). Fiche questions-3d : nom écrit en clair
  dans chaque langue (pas de {N:…} : le nom d'un exemple n'est pas dans les textes de Next).
  04/12/2026 (soir) : Grand Prix refait (`essai_min` 322) : rivales solides chacune dans sa file, scène allégée (192 000 triangles au lieu de
  344 000 : plantage « Cannot allocate descriptor sets » sur un Galaxy A25 à l'ouverture, jauge à 87 % ; en qualité Bas ça marchait).
  04/12/2026 (nuit) : Grand Prix version 2 (`essai_min` 323) : écran « Choisis ta voiture » (Changer le modèle (3D)), rivales sur « Suivre un
  parcours (3D) » ; Next : « Appeler un événement » passe du HUD à la scène (et l'inverse).
- `yopd/` : **PROJETS EN LIGNE DE YOPD** (09/12/2026, nouveau moteur, dépôt privé `zinzin66/yopd`) : `projets.json` (id, fichier,
  nom / theme / description par langue, essai_min) + `<id>-<version>.zip` (projet exporté de YopD), lus par l'onglet « En ligne » de l'accueil
  de YopD. Mode d'emploi : `yopd/LISEZMOI.md`. Décision de l'utilisateur : tout ce qu'on fabrique pour YopD peut aller dans ce dépôt public.
  Premier projet : boule_penche (pencher l'appareil).
  10/12/2026 : 44 projets ; 7 exemples passés en version 2 (plus aucune formule tapée, tout en nœuds verts : feu_artifice,
  pluie_asteroides, bestiaire, cartes_postales, sous_marin ; bivouac et arc_en_ciel demandent l'essai 136). Fabriqués par
  `outils_essai/exemples/creer_exemples.py` de YopD (`exemples_en_ligne/projets_en_plus.json` = les entrées à recopier ici).
  11/12/2026 : 45 projets : + « Le menu du jeu » (menu_jeu, essai_min 142 : tous les éléments d'interface dans un menu à 3 onglets, aucune formule).
  12/12/2026 : 46 projets : + « Essai Novel » (essai_novel, thème « Mode Novel », essai_min 153 = le 1er essai de YopD qui contient le
  lecteur d'histoire ; À CORRIGER si le lecteur sort dans un autre essai). Fabriqué par `outils_essai/novel/creer_essai_novel.py` de YopD
  (Lucy et Pen du pack personnages_vn, décors aquarelle de Firefly Night, tout CC0 ; `exemples_en_ligne/projets_novel.json` = l'entrée).
  19/12/2026 : 48 projets : + « Où est Pompon ? » (novel_pompon, thème « Mode Novel », essai_min 192 : histoire complète, Lina et Tom,
  prénom, chrono, clé, coffre à code, nœud « Fouiller le pot », 4 fins). Fabriqué par `outils_essai/novel/creer_pompon_novel.py` de YopD
  (images Perchance, IA : conditions d'utilisation acceptées par l'utilisateur ; `exemples_en_ligne/projets_pompon.json` = l'entrée).
  19/12/2026 (nuit) : « Où est Pompon ? » version 2 (novel_pompon-2.zip, essai_min 193) : histoire en 4 langues (fr, en, pt, ru ; traductions
  par Claude, PAS RELUES), zones des réponses, « À cette ligne » (prénom montré à la 3e phrase, expressions). Fusion faite par Claude (accord de l'utilisateur).
  20/12/2026 : 49 projets : + « Pluie de fleurs (scripts) » (scripts_fleurs, thème « Scripts Lua », essai_min 202 : 1er exemple fait avec les
  SCRIPTS LUA de YopD, 3 nœuds et 2 scripts commentés). Fabriqué par `outils_essai/scripts/creer_exemple_scripts.py` de YopD
  (`exemples_en_ligne/projets_scripts.json` = l'entrée).
  21/12/2026 : 54 projets : + les 5 projets d'essai (essai_scripts-3 essai_min 201, essai_video-1 204, essai_effets-1 205, essai_grilles-1 206,
  essai_portrait-2 208 ; textes fr / en / pt / ru) ; VIGNETTES : clé `"vignette": "<id>-<version>.png"` (320 x 180, photo du jeu par le robot de YopD,
  mode d'emploi dans yopd/LISEZMOI.md), montrées par YopD à partir de l'essai 212. Règle : chaque nouveau projet d'essai de YopD (zip
  `exemples_en_ligne/essai_*` du dépôt yopd) vient ici avec sa vignette.
  20/12/2026 (nuit) : GUIDE « LES SCRIPTS DANS YOPD » (1er guide de YopD, demandé par l'utilisateur) : `yopd/guides/scripts.html` (fr) et
  `yopd/guides/<langue>/scripts.html` (en, pt, ru = les 4 langues de YopD ; pt / ru traduits par Claude, PAS RELUS), fabriqués par
  `python3 outils/generer_guide_scripts_yopd.py [clone de YopD]` (textes : `outils/guide_scripts_yopd/<langue>.py`, morceaux de script et
  tableau des ordres : `codes.py` ; `{N:nom français}` = nom exact d'un bouton de YopD, gardé dans `noms.json`, refait depuis le clone).
  Style = `guides/guide.css`. PAS dans le sitemap ni llms.txt, et « noindex » : YopD n'est pas sorti (à enlever à sa sortie).
  NOUVEL ORDRE DES SCRIPTS dans YopD = une ligne dans ORDRES de codes.py + son explication dans les 4 langues, puis relancer.
  Pas encore de bouton dans YopD qui ouvre ce guide (idée : dans la fenêtre « Scripts (aide) »).
  21/12/2026 : PARTIE YOPD DU SITE (demande de l'utilisateur : « inutile de cacher YopD » : que les testeurs trouvent l'aide et donner envie
  aux autres ; PLUS de « noindex », pages dans le sitemap ; PAS dans llms.txt). Page d'accueil de YopD `yopd/index.html` (fr) et
  `yopd/<langue>/index.html` (en, pt, ru) : logo `yopd/logo_yopd.png` (fourni par l'utilisateur), ce que YopD sait faire, « en test »
  (jamais « bêta »), Discord, cartes des aides ; nombre de projets en ligne lu dans yopd/projets.json. Sur CHAQUE page YopD : barre
  « YopD » + menu déroulant « Aides » + « ← Yop2D ». Lien « 🧪 YopD, le prochain Yop2D » dans le menu de l'accueil (12 langues,
  YOPD_MENU / adresse_yopd de generer_accueil.py ; es, de… -> yopd/en/) + « YopD » dans la barre. TOUT est fabriqué par
  `python3 outils/generer_yopd.py [clone de YopD]` (generer_guide_scripts_yopd.py = raccourci vers lui) ; textes de l'accueil : ACCUEIL
  de `outils/accueil_yopd.py` (21/12, soir : présentation « vendeuse » voulue par l'utilisateur : cœur en C++ = plus d'images par seconde en 3D et meilleur rendu, nouveau Novel en carte de scènes ; Ren'Py = « même ambition », pas de dénigrement ; vidéo YouTube de la course 6Cgr1sDDxPI = VIDEO de accueil_yopd.py, dans le bloc ⚡) ; PRÉSENTATION EN 12 LANGUES (21/12, décision de l'utilisateur : LANGUES_ACCUEIL de generer_yopd.py ; les 8 en plus traduites par Claude, PAS RELUES, dans ACCUEIL.update de accueil_yopd.py ; leurs liens « Aides » vont vers les guides anglais ; ar / fa de droite à gauche, « C++ » isolé par isoler()). Les GUIDES restent dans les 4 langues de YopD (avis donné : un guide montre des boutons qui n'existent qu'en 4 langues). NOUVELLE AIDE YOPD = un dossier `outils/<dossier>/` (fr, en, pt, ru .py + codes.py), une ligne dans GUIDES de generer_yopd.py
  (= ordre du menu), images dans `yopd/guides/img/`, les 4 pages au sitemap. Blocs : h2, p, ol, ul, tip, att, code, img, ordres ;
  liens `[texte](guide:autre)`. 2e guide : « Créer un nœud avec un script » (`noeud-script`, `outils/guide_noeud_script_yopd/`, 5 captures
  de l'utilisateur en français ; pt / ru traduits par Claude, PAS RELUS). PIÈGE vu sur ses captures : la recherche « soi » montre DEUX
  « Soigner » (le bleu = nœud de YopD avec Points / Maximum, le vert = le script) : le guide le dit.
  21/12/2026 (nuit) : 3e aide « Le mode Novel » (`novel`, `outils/guide_novel_yopd/`, captures `yopd/guides/img/novel_1..5.jpg` de l'essai 206 ;
  PRÉSENTATION à enrichir plus tard, demande de l'utilisateur : création Nouveau projet → Novel, carte « Histoire » (vignettes = vraies scènes,
  relier par la flèche ▶), barre du bas, fenêtre Suite (5 « quand », « donne », Choisir sur l'image, + Lancer mon nœud), nœuds facultatifs
  (vidéo, animation, mini-jeu)). Nouveau repère `{N:clé|texte}` : le français montre « texte » (le bouton « Suite » de la scène a la clé
  « Suite de la scène » dans les autres langues, car « Suite » y veut dire la suite du poker).
  22/12/2026 : RÉFÉRENCEMENT DE L'ACCUEIL YOPD (conseil d'une analyse « comme Google » : YopD est un nom neuf, sans autorité) : titre de
  page + vrai <h1> (il n'y avait que le logo) « YopD — le nouveau moteur de Yop2D », 1re phrase en gras qui fait le lien YopD → Yop2D →
  créateur de jeux, description qui commence pareil, données schema.org SoftwareApplication (name YopD, isBasedOn Yop2D). Textes 12 langues :
  NOUVEAU de accueil_yopd.py (traduits par Claude, PAS RELUS). Le lien du menu de l'accueil reste « YopD, le prochain Yop2D ».
  22/12/2026 : 4e aide « Portrait animé » (`portrait`, `outils/guide_portrait_yopd/`, captures `yopd/guides/img/portrait_1..5.jpg` de l'essai 211,
  vidéo YouTube k1eGkgPxdeE de l'utilisateur ; nouveau bloc ('video', id, légende) dans generer_yopd.py) : importer l'image, Assets → Portraits →
  Créer, Image... / Nom, 5 onglets, barre Main / Points / Entourer / Bouger / Enlever / Annuler / Tout voir, Trouver pour moi, Cou, Essayer /
  Parler / Enregistrer / Poser dans la scène, nœuds Faire parler / Pencher la tête (portrait). « Points » de l'outil = clé « Points (outil) »
  ({N:Points (outil)|Points}). À compléter quand l'essai 212 aura les expressions (PORTRAIT.md du dépôt yopd).
  21/12/2026 (nuit) : PAGE « EXEMPLES » DE YOPD (essai 215) : projets.json a une clé `"categorie"` par projet (jeux, puzzle, 3d, histoire, demo = les
  filtres de YopD ; nouveau projet = la mettre) et les 54 vignettes sont refaites en 640 x 360 (`<id>-<version>-hd.png` ; les anciennes 320 x 180 restent).
  22/12/2026 : guide des scripts, section « Écrire debout, sur un téléphone » (ancre #debout, 4 langues ; pt / ru PAS RELUS) : touches ↶ ↷ ↻ et « Fermer » de la
  fenêtre d'écriture, vidéo YouTube uVZj8gs9XNE de l'utilisateur, captures scripts_ecrire_couche.jpg / scripts_ecrire_debout.jpg. generer_yopd.py :
  une capture plus haute que large est limitée à 360 px de large.
  22/12/2026 : accueil YopD, 3e bloc « 🎭 Des portraits qui prennent vie » (demande de l'utilisateur) : textes PORTRAIT de accueil_yopd.py
  (12 langues, PAS RELUS), capture portrait_5.jpg, lien vers l'aide (anglaise pour les 8 langues sans guide : lien() de forme() utilise
  maintenant langue_guides()).
  22/12/2026 : YOPD A 9 LANGUES depuis l'essai 216 (fr, en, es, de, it, pt, ru, id, tr ; arabe / persan = plus tard, à ajouter au site quand
  YopD les aura). Accueil YopD (12 langues) : la puce « 4 langues pour l'instant » de 'toujours' devient « 9 langues » + lien vers la
  5e aide « Choisir la langue » (`langue`, `outils/guide_langue_yopd/`, captures `yopd/guides/img/langue_1..2.jpg` de l'essai 217 :
  1er démarrage, roue ⚙ → Réglages → Langue, Outils → « Langue de l'éditeur », Taille / Statistiques / Guides). Les GUIDES restent en
  fr, en, pt, ru (LANGUES de generer_yopd.py) ; le TURC n'a pas de page sur le site (proposé à l'utilisateur, pas décidé).
  22/12/2026 : guides « scripts » et « noeud-script » mis à jour pour l'ESSAI 219 de YopD (4 langues ; pt / ru PAS RELUS) : cases à menu d'un nœud de
  script (`= object`, `= yes`, `= a | b`, `= variable`), la carte suit son script, doigt sur un objet (`self.touched`, `touched_object`,
  `object_at`), nom à la création, ↶ ↷ ↻ de la fenêtre d'écriture. Projet d'essai en ligne : voir « 56 projets » plus bas.
  22/12/2026 (soir) : mêmes guides mis à jour pour l'ESSAI 220 de YopD (4 langues ; pt / ru PAS RELUS) : un nœud de script a 4 cases au plus (les 2 premières
  acceptent un nœud vert), fonction `on_tap()` d'un script (paragraphe + ligne `o_tap` du tableau des ordres). Projets d'essai
  en ligne : voir « 56 projets » juste après.
  22/12/2026 (soir) : 56 projets : + « Essai des scripts 4 » (essai_scripts4, essai_min 219 : cases à menu, doigt sur un objet) et « Essai des
  scripts 5 » (essai_scripts5, essai_min 220 : 4 cases, on_tap), vignettes -hd et textes dans les 9 langues (traduits par Claude, PAS RELUS).
  Ce sont les zips `exemples_en_ligne/essai_scripts-4.zip` et `-5.zip` du dépôt yopd, renommés `<id>-1.zip`. « Essai des scripts » (essai_scripts-3) reste.
  24/12/2026 : guide « scripts », section 9 : avertissement + exemple `partager` de codes.py (13 langues ; 11 traduites par Claude, PAS RELUES) après une question de testeur : le nœud vert « Valeur d'un script » relit le script depuis le début à chaque lecture (pas d'`update`, `local` remis à zéro, variables séparées de celles d'un script lancé) ; pour passer une valeur aux nœuds : l'écrire dans une variable du jeu / de la scène. PIÈGE : la branche par défaut du dépôt yopd n'a pas les noms du guide « prefab » : lancer `generer_yopd.py` SANS clone (noms.json) et annuler les `recherche.html` qui changent.
  OÙ ON EN EST (scripts Lua de YopD) : essais 219 et 220 validés sur tablette, guides et projets d'essai faits ; rien en attente.
  22/12/2026 (suite) : yopd/projets.json : nom / theme / description des 54 projets dans les 9 LANGUES de YopD (+ es, de, it, id, tr ; traduits
  par Claude, PAS RELUS ; noms de nœuds = ceux de bin/Data/Yop/langues/<langue>.json de YopD ; avant, ces langues voyaient l'anglais). RÈGLE :
  un nouveau projet en ligne a ses 3 textes dans les 9 langues. PAS FAIT : les textes DANS les jeux (consignes à l'écran) restent en français.
  22/12/2026 : YopD a 11 LANGUES (+ arabe `ar`, persan `fa`, essais 222 et 225) : nom / theme / description des 56 projets de yopd/projets.json traduits en ar et fa (par Claude, PAS RELUS). RÈGLE : tout nouveau projet en ligne de YopD = ses textes dans les 11 langues (fr, en, pt, ru, es, de, it, id, tr, ar, fa).
  22/12/2026 (soir) : + CHINOIS `zh` et JAPONAIS `ja` (à partir de l'essai 228 de YopD) = 13 LANGUES : les 56 projets de yopd/projets.json traduits (par Claude, PAS RELUS). RÈGLE : tout nouveau projet en ligne de YopD = ses textes dans les 13 langues.
  22/12/2026 (soir) : SITE YOPD EN CHINOIS ET JAPONAIS : les 5 GUIDES sont maintenant dans 6 langues (fr, en, pt, ru, zh, ja : LANGUES de generer_yopd.py, `zh.py` / `ja.py` de chaque `outils/guide_*_yopd/`, sitemap ; traduits par Claude, PAS RELUS). « 9 langues » -> « 13 langues » sur l'accueil YopD (12 langues) et dans le guide « langue ». NOUVELLE AIDE YOPD = 6 fichiers de textes.
  22/12/2026 (soir) : TEXTES DANS LES JEUX EN 12 LANGUES : chaque zip a une nouvelle version avec `textes.json` (YopD à partir de l'essai 229 ouvre l'exemple dans la langue de l'utilisateur ; avant : français). Fabriqué par `outils_essai/exemples/traduire_exemples.py` du dépôt yopd (textes : `traductions/<langue>.json`, par Claude, PAS RELUS). RÈGLE : un nouveau projet en ligne passe par ce script. Les vignettes restent en français.
  22/12/2026 (nuit) : LES 5 GUIDES DE YOPD DANS SES 13 LANGUES (+ es, de, it, id, tr, ar, fa ; traduits par Claude, PAS RELUS) et la présentation EN TURC (`yopd/tr/`, LANGUES_ACCUEIL = LANGUES ; l'accueil de Yop2D n'a pas le turc : son lien « ← Yop2D » va vers l'anglais). NOUVELLE AIDE YOPD (ou aide modifiée) = 13 fichiers de textes, contrôlés par `python3 outils/verifier_guides_yopd.py <langue> <clone de YopD>` (mêmes blocs, noms, codes et liens que l'anglais ; seul `get("my name")` peut différer), puis `generer_yopd.py <clone>` et le sitemap. Le bouton « Guides » de YopD ouvre la page dans les 13 langues à partir de l'essai qui suit le 231 (avant : l'anglais pour les 7 nouvelles).
  22/12/2026 (nuit) : 57 projets : + « Boule de chrome » (boule_chrome, catégorie jeux, essai_min 231, en tête de liste : la vitrine 3D de YopD ; musique
  « L'évasion fantasque » de l'utilisateur, faite avec une IA : service et droits à confirmer). Fabriqué par `outils_essai/vitrine_boule/` de YopD ; textes
  dans les 13 langues (traduits par Claude, PAS RELUS).
  23/12/2026 : 58 projets : + « Color » (color, catégorie puzzle, essai_min 232, 2e de la liste : Color Flood, remplir le tableau d'une seule couleur ;
  6 x 6, 8 x 8, 10 x 10, étoiles, records gardés, Undo ; UNIQUEMENT des nœuds ; textes du jeu EN ANGLAIS par décision de l'utilisateur, donc pas de
  `textes.json`). Sources (dessins, sons et musique calculés, générateur) : `outils/jeu_color_yopd/` (LISEZMOI.md dedans), à ranger dans le dépôt yopd.
  Textes de projets.json en 13 langues traduits par Claude, PAS RELUS. MANQUE TROUVÉ DANS YOPD : le hasard repart toujours du même point à l'ouverture
  (départ du hasard jamais changé) : les tirages sont les mêmes à chaque lancement ; contourné ici avec « Temps de jeu », à corriger dans YopD.
  23/12/2026 : 60 projets : + « Essai animation » (essai_animation, demo, essai_min 245 ; le 245 n'a pas existé, le 246 convient). Fabriqué par `outils_essai/essai_animation/` de YopD (pingouin CC0 de packs/cartoon) ; 13 langues (Claude, PAS RELUES).
  23/12/2026 : MODULES DE YOPD (essai 240) : `yopd/modules.json` + `yopd/module_<id>.png` = la liste de l'onglet « Modules » de YopD (Bruitages, Effets
  spéciaux, Emojis), fabriqués par `python3 outils/generer_modules_yopd.py` à partir de `packs/` (13 langues ; relancé par le robot des packs). NE PAS
  supprimer ces 3 packs. Suite du chantier : `PROJET_MODULES_YOPD.md`.
  23/12/2026 : 59 projets : + « Sauve qui peut, poissons ! » (sauve_poissons, catégorie puzzle, essai_min 235, en tête de liste : 1er vrai jeu 2D de YopD, en
  portrait, 20 niveaux ; on libère des poissons pliés dans le bon ordre). Fabriqué par `outils_essai/poissons/` de YopD. Textes du jeu et de projets.json en
  13 langues traduits par Claude, PAS RELUS. Vignette = morceau du niveau 8, sans texte. generer_yopd.py relancé (nombre de projets).
  23/12/2026 : PAGE « JE VEUX FAIRE… » (demande de l'utilisateur : chercher ce qu'on veut faire -> tutoriels, exemples, nœuds) : `yopd/recherche.html` (fr) et
  `yopd/<langue>/recherche.html`, bouton « 🔍 Chercher » dans la barre YopD et carte sur l'accueil YopD. DANS LES 13 LANGUES de YopD (fr et en validés par l'utilisateur ; les
  11 autres ajoutées le 23/12, traduites par Claude, PAS RELUES : `outils/recherche_yopd/langues/<langue>.txt`, contrôle : `python3 outils/recherche_yopd/langues.py <langue>` ;
  NOUVELLE IDÉE dans idees.py = une ligne dans chacun de ces 11 fichiers). Chinois / japonais : recherche.js découpe la phrase avec les mots proches et les [vides]. `python3 outils/generer_recherche_yopd.py [clone de YopD]` (lancé aussi par generer_yopd.py) OUVRE CHAQUE ZIP de
  projets.json et y lit les nœuds, objets et comportements : NOUVEAU PROJET EN LIGNE (ou nouvelle version) = RELANCER CE SCRIPT. Dossier `outils/recherche_yopd/` :
  `idees.py` (91 idées : titre + MOTS PROCHES par langue + nœuds ; une demande non trouvée vue sur Discord = ajouter ses mots ici), `textes.py`, `recherche.js`
  (poids des mots rares, fautes de frappe), `noms.json` (noms exacts des nœuds, refait avec le clone). Adresses directes pour un futur bouton dans YopD :
  `?q=mots`, `?i=<idée>`, `?n=<nom du nœud>`. BOUTON DANS YOPD (23/12/2026, à partir de l'essai 246) : Outils → « Aide » → « Je veux faire... »
  (sous-menu qui regroupe toutes les aides : recherche, Guides, Scripts (aide), Formules (aide), Discord ; `MenuAideYop.inl` du dépôt yopd). Guide « scripts » : chemin corrigé.
  24/12/2026 : FICHES DES RÉGLAGES (demande de l'utilisateur : des questions restaient sans réponse quand la réponse est un réglage de l'Inspecteur) :
  72 fiches ⚙️ (nom exact, chemin, explication, « Visible seulement », valeur de départ) dans « Je veux faire… », EN FR ET EN SEULEMENT (les 11 autres langues ne
  changent pas) : tout l'Inspecteur (fenêtre « Réglages ») et la fenêtre « Comportement ». Textes et MOTS PROCHES : `outils/recherche_yopd/reglages.py`. CONTRÔLE :
  `python3 outils/generer_reglages_yopd.py <clone de YopD>` lit le CODE de YopD, refait `reglages.json` (noms, départs, choix) et S'ARRÊTE si un réglage n'a pas
  de fiche ; puis `generer_recherche_yopd.py`. À LANCER à chaque essai de YopD qui ajoute ou renomme un réglage. Adresse directe : `?r=<id>` (pour un futur
  bouton « ? » dans YopD). PAS FAIT : fenêtres « Style » et « Réglages de la scène » (une seule fiche chacune pour l'instant), 11 autres langues.
  24/12/2026 (suite) : + 5 fiches pour Projet → « Écran du jeu... » (lieu 'ecran' de reglages.py : forme, taille, adapter, vitesse de « Déplacer de », voir le
  cadre), contrôlées elles aussi avec le code = 77 fiches. Les 24 questions d'essai ont toutes leur réponse.
  23/12/2026 (soir) : 5e MODULE « particules » (50 images de particules DESSINÉES par `python3 outils/creer_module_particules_yopd.py`, blanches, 128 x 128,
  4 thèmes Nature / Lumière / Formes / Fête, CC0 ; zip `yopd/modules/particules-<empreinte>.zip`, vignette `yopd/module_particules.png`, essai_min 240) :
  entrée « zip » dans MODULES de generer_modules_yopd.py avec la clé `themes13` (noms des thèmes en 13 langues, PAS RELUS). Lancer creer_module… PUIS
  generer_modules_yopd.py. À partir de l'essai 247, l'outil « Particules » de YopD propose ces thèmes dans son choix d'image. (Les packs Kenney n'ont pas pu
  être téléchargés par le robot : images dessinées à la place.)
  6e AIDE « Créer ses effets de particules » (`particules`, `outils/guide_particules_yopd/`, 13 langues, 11 traduites par des assistants, PAS RELUES ;
  captures `yopd/guides/img/particules_1..4.jpg` du robot de YopD, essai 247, tablette) : modèles à vignettes animées, pages Mouvement / Apparence, choix de
  l'image (fournies, thèmes des modules, Mes images), Enregistrer / Poser dans la scène, nœuds Particules et Salve de particules, la 3D. Sitemap fait.
  23/12/2026 (soir) : + 3 MODULES faits à partir des packs mais RANGÉS POUR YOPD (`yopd/modules/<id>-<empreinte>.zip` : personnages = personnages_vn,
  heros = duelyst, donjon) : `python3 outils/creer_modules_packs_yopd.py` PUIS `generer_modules_yopd.py`. Le zip d'un pack avec des .webp ou des héros
  à plusieurs animations NE MARCHE PAS tel quel dans YopD (raisons en tête du script). 13 langues, traduites par Claude, PAS RELUES.
  23/12/2026 (soir) : 6e aide « Créer une musique » (`musique`, `outils/guide_musique_yopd/`, 13 langues ; traduites par Claude, PAS RELUES) pour l'outil
  Musique de YopD (essai 243) : 9 captures `yopd/guides/img/musique_1..9.jpg` de l'utilisateur (essai 243) + `musique_10.jpg` (fenêtre « Créer le son » avec Nom, Valider / Annuler, depuis l'essai 252 : étape 7 réécrite, plus de double appui)
  Idée `creer_musique` dans la page « Je veux faire… »
  (13 langues). Sitemap : 13 pages. Le défilement de la liste des instruments est corrigé dans l'essai 247 de YopD.
  23/12/2026 (soir) : 8e aide « Créer une animation » (`animation`, `outils/guide_animation_yopd/`, 13 langues ; traduites par Claude, PAS RELUES) pour l'outil
  Animation de YopD (essai 248) : 5 captures `yopd/guides/img/animation_1..5.jpg` prises par Claude avec le projet « Essai animation ». Idées `animation` et `bouger`
  de la page « Je veux faire… » reliées à cette aide. Hors du français, les noms d'animation cités sont « walk » et « jump » (reconnus par YopD).
  23/12/2026 : 2 AIDES YOPD DE PLUS, captures de l'utilisateur (essai 252) : « Texte » (`texte`, `outils/guide_texte_yopd/`, images texte_1..4.jpg) et « Titres »
  (`titres`, `outils/guide_titres_yopd/`, images titres_1..5.jpg + texte_1.jpg), 13 langues (traduites par Claude, PAS RELUES), sitemap, recherche : idée « titre »
  ajoutée, guide relié à l'idée « texte ». PIÈGE expliqué dans l'aide : depuis « En faire un titre... », c'est « Enregistrer » qui change le texte de la scène
  (« Poser dans la scène » en ajoute un deuxième).
  23/12/2026 (nuit) : aide « Retoucher une image » (`retouche`, `outils/guide_retouche_yopd/`, 13 langues ; fr / en par Claude, les 11 autres traduites par Claude, PAS RELUES) pour
  l'outil Retouche de YopD (essai 253, validé par l'utilisateur) : 3 captures de l'utilisateur `yopd/guides/img/retouche_1..3.jpg` (1 = la gomme, 2 = page Image, 3 = de très près).
  Idée `retoucher_image` (thème Objets) dans la page « Je veux faire… » (13 langues). Sitemap : 13 pages. Pas encore de bouton « Guide » dans l'outil de YopD.
  23/12/2026 (nuit) : aide « Créer un prefab » (`prefab`, `outils/guide_prefab_yopd/`, 13 langues ; fr / en par Claude, les 11 autres traduites par Claude, PAS RELUES) pour le prefab en
  un seul bloc de YopD (essai 254, validé par l'utilisateur) : 5 captures de l'utilisateur `yopd/guides/img/prefab_1..5.jpg` (1 = fenêtre Scènes, 2 = + Ajouter, 3 = bandeau, 4 = bloc déplié,
  5 = en jeu). Idée `prefab` (thème Objets) dans « Je veux faire… ». Sitemap : 13 pages. À CHANGER si YopD a un jour le prefab « lié » (section 5 : les copies déjà posées ne changent pas).
  24/12/2026 : BOUTON « TÉLÉCHARGER L'ESSAI » sur l'accueil YopD (13 langues, textes TELECHARGER de accueil_yopd.py ; hors fr / en PAS RELUS). L'APK de
  YopD est dans les « Releases » de CE dépôt (Yop2d-web) : nouvel essai = nouvelle Release, tag `yopd-<numéro>`, fichier nommé exactement `YopD.apk`,
  « latest » coché. Lien fixe à donner sur Discord : https://github.com/zinzin66/Yop2d-web/releases/latest/download/YopD.apk. JAMAIS dans les Releases de
  zinzin66/yop2d (Yop2D y cherche ses mises à jour). La page demande à GitHub le numéro de l'essai et le total des téléchargements (toutes les
  Releases) ; sans fichier `YopD.apk` publié, le bouton est caché (DEPOT_APK / FICHIER_APK / SCRIPT_APK de generer_yopd.py).
  25/12/2026 : 2 BOUTONS (🤖 Android et 💻 Windows) ET UN COMPTEUR SOUS CHACUN (demande de l'utilisateur). Windows : fichier nommé exactement `YopD-Windows.zip`, version « pre-release »
  (JAMAIS « latest », sinon le bouton Android casse), tag `yopd-windows` ou autre. Le numéro affiché = le plus grand des numéros lus dans le NOM et le tag (« yopd-259 », « essai 11 ») :
  toujours l'écrire dans le nom. PIÈGE : remplacer le fichier d'une Release remet son compteur à zéro chez GitHub ; UNE NOUVELLE Release PAR ESSAI garde le total. Lien `(accueil:essai)` dans une
  aide = ces boutons, dans la langue de la page.
  24/12/2026 : aide « Le comportement d'un objet » (`comportement`, `outils/guide_comportement_yopd/`, 13 langues ; fr / en par Claude, les 11 autres traduites par Claude, PAS RELUES) :
  la fenêtre Comportement, les 8 façons de bouger et leurs réglages, contrôlés dans le code (essai 254). 7 captures de l'utilisateur EN ANGLAIS
  `yopd/guides/img/comportement_1..7.jpg`. Idée `comportement` (thème Objets) dans « Je veux faire… » ; 8 idées reliées à ses sections. Sitemap : 13 pages.
  PIÈGE : la branche `yopd` du dépôt yopd peut être EN RETARD sur le dernier essai (le générateur s'arrête sur un « Nom de YopD inconnu ») : prendre la
  branche la plus récente (étiquette de l'essai).
  24/12/2026 : aide « Les réglages de la scène » (`scene`, `outils/guide_scene_yopd/`, 13 langues ; fr / en par Claude, les 11 autres traduites par Claude, PAS RELUES) : les 5 onglets
  de la fenêtre, contrôlés dans le code (essai 254). 7 captures de l'utilisateur EN ANGLAIS `yopd/guides/img/scene_1..7.jpg` (2, 6 et 7 = scène 3D). Idée `reglages_scene`
  (thème Effets) dans « Je veux faire… » + 4 idées reliées. Sitemap : 13 pages. La capture de l'onglet Ambiance en 2D n'est pas montrée : un titre y est caché
  (défaut A29 d'URGENCES.md du dépôt yopd : la fenêtre ne s'agrandit pas) ; REFAIRE LES CAPTURES quand A29 sera corrigé.
  24/12/2026 : aide « L'écran d'accueil » (`accueil`, `outils/guide_accueil_yopd/`, 1re du menu, 13 langues ; fr / en par Claude, les 11 autres traduites par Claude, PAS RELUES) :
  Mes projets, Nouveau projet, Exemples, Modules, roue ⚙, contrôlés dans le code de l'essai 255. 5 captures de l'utilisateur EN ANGLAIS `yopd/guides/img/accueil_1..5.jpg`. Idée `accueil`
  dans « Je veux faire… ». Sitemap : 13 pages. Aide « langue » : `langue_2.jpg` montre maintenant les 13 langues. Défauts vus : A30 d'URGENCES.md du dépôt yopd.
25/12/2026 : aide « Caméra d'une scène 3D » (`camera-3d`, `outils/guide_camera3d_yopd/`, 13 langues ; fr / en par Claude, les 11 autres traduites par Claude, PAS RELUES), contrôlée dans le code de l'essai 257 :
  les 4 vues de Réglages de la scène → Caméra, champ de vision, distance de vue, vue de départ gardée, nœud « Vue de la caméra (3D) ». 3 captures de l'utilisateur EN FRANÇAIS `camera3d_1..3.jpg` ; PAS d'images des vues
  elles-mêmes (décision de l'utilisateur : chacun essaie). 27/12/2026 : section `#respiration` (« Une caméra qui respire » : le héros grandit et rétrécit un peu avec « Grandir en douceur », essayé par le robot, héros à l'arrêt ; 13 langues, hors fr / en PAS RELUES), image par langue `yopd/guides/img/camera3d/<langue>/` faite par `photos.py` du même dossier, idée `camera-respire` ; À CHANGER quand YopD aura « Balancement de la caméra (3D) » (A46 d'URGENCES.md du dépôt yopd).
  Lien depuis l'aide « scene », idées `vue-3d` et `camera-suit` de « Je veux faire… ». Sitemap : 13 pages.
25/12/2026 : aide « Les bases avec les nœuds » (`bases`, `outils/guide_bases_yopd/`, 2e du menu, 13 langues ; fr / en par Claude, les 11 autres traduites par Claude, PAS RELUES ; idée de l'utilisateur : ne plus
  répéter les mêmes réponses aux débutants) : 12 MINI FICHES (une image de 2 à 4 nœuds reliés + les réglages), chacune avec son lien direct (`bases.html#deplacer-bouton`, `#tenir`, `#sauter`, `#afficher-score`, `#ramasser`,
  `#perdre-vie`, `#recommencer`, `#score-10`, `#changer-scene`, `#cacher-montrer`, `#jouer-son`, `#attendre`). + 12 AUTRES (24 en tout) : `#tirer`, `#toucher-ennemi`,
  `#poursuivre`, `#apparaitre`, `#toucher-detruire`, `#cle-porte`, `#tomber`, `#camera-suit`, `#temps`, `#hasard`, `#musique`, `#garder-partie`. + 3e SÉRIE de 12 (36 en tout) :
  `#pause`, `#dialogue`, `#changer-image`, `#grandir`, `#suivre-doigt`, `#aller-retour`, `#record`, `#tourner`, `#trembler`, `#etoiles`, `#glisser`, `#toucher-ecran` + 4e SÉRIE de 12 (48 en tout) : `#joystick`, `#rester-ecran`, `#poser`, `#changer-texte`, `#clignoter`,
  `#plusieurs-coups`, `#barre-vie`, `#tir-delai`, `#temps-fini`, `#fondu`, `#couper-son`, `#quitter`. PIÈGE : un objet « Glissé au doigt » tombe, et dérive une fois lâché : Gravité 0 et Freinage 10. PIÈGE : le robot ferme un dialogue
  tout seul au bout de 0,25 s (photo à ce moment-là). PAS DE CAPTURE À DEMANDER : `recettes.py` (mode d'emploi en tête) fait jouer chaque recette par le robot de
  YopD (`essai`) puis photographie les nœuds dans les 13 langues (`photos` -> `yopd/guides/img/bases/<langue>/`) ; il faut YopD compilé pour ordinateur (`outils_essai/controle/compiler.sh` du dépôt yopd, libgl1-mesa-dev
  installé AVANT). `{langue}` dans le nom d'une image = une image par langue. NOUVELLE FICHE (question qui revient sur Discord) = une ligne dans recettes(), un bloc dans les 13 langues, relier l'idée dans idees.py.
  RÈGLES : la façon la plus simple, 3 nœuds au plus à la suite ; distances de YopD en MÈTRES (x + 10 = hors de l'écran).
28/12/2026 : aide « bases », mini fiche `#zone` « Savoir quand on entre dans une zone » (49e ; 13 langues, hors fr / en PAS RELUES) : objet Zone, « Quand se touchent » / « Ne se touchent plus », 3 images par langue (`zone`, `zone_scene`,
  `zone_jeu` : `photo_zone` de recettes.py ; le pointillé de `zone_jeu` est ajouté après coup), idée `zone` dans « Je veux faire… ». Essayé par le robot (essai 284). À CHANGER quand YopD saura détecter une zone TOURNÉE (dernière astuce : A41 point 3
  d'URGENCES.md du dépôt yopd) et aura la zone à plusieurs points (A41 point 4), la zone de contact réglable (point 1) ; Next a aussi angles arrondis, terrain rempli et « Zone de coup », pas notés dans A41.
25/12/2026 : FICHE « L'ESSENTIEL À SAVOIR » (`essentiel`, `outils/guide_essentiel_yopd/`, 3e du menu, 13 langues ; fr / en par Claude, les 11 autres traduites par Claude, PAS RELUES ; demande de l'utilisateur) : fichiers lus par YopD
  (`#fichiers`, `#refuses`), unités (`#unites`), centre de la scène et des objets (`#centre`, `#objet`), repère 3D (`#3d`), taille des images, Z, valeurs, limites, exports, touches ; contrôlée dans le code de l'essai 259. Nouveau bloc
  ('table', [entêtes], [[cellules]]) dans generer_yopd.py, verifier_guides_yopd.py et llms_yopd.py. 3 dessins SANS MOTS (les mêmes partout) : `outils/guide_essentiel_yopd/dessins.py`. Idées `fichiers` et `unites` dans « Je veux faire… ». Sitemap : 13 pages.
  26/12/2026 (essai 264) : modèles 3D .glb, .gltf, .fbx, .obj, .vrm, .stl, .zip (mise à jour en 13 langues, PAS RELUE hors fr / en). Même jour, aide « bases » : toucher deux fois une scène l'ouvre.
  À RELIRE à chaque essai de YopD qui accepte un nouveau format, change une limite ou une unité (ex. vidéos sur PC, APK depuis le PC).
26/12/2026 : aide « Animer un modèle 3D » (`animation-3d`, `outils/guide_animation3d_yopd/`, 13 langues ; fr / en et les 11 autres par Claude, PAS RELUES) pour l'outil Animation 3D de YopD (essai 267 : dans le 266, la
  liste des animations à prêter était écrasée, donc invisible) : 4 captures de l'utilisateur `anim3d_1..4.jpg` + 3 du robot de YopD (`anim3d_5..7` : `YOP_SQ_AIDE=1`, `PhotosAideSq`). Idée `animer-3d` dans « Je veux faire… ».
  Sitemap : 13 pages. 61e projet en ligne : `essai_anim3d` (essai_anim3d-3.zip, essai_min 267 : toucher le coffre l'ouvre, le robot salue, le chevalier n'a aucune animation et reçoit « Cheer » du squelette : l'exemple de la section « Prêter », que l'utilisateur ne comprenait pas ; aucun texte dans le jeu ; `outils_essai/essai_anim3d/` du dépôt yopd).
27/12/2026 : accueil YopD, bloc « 🔁 Commencez sur PC, continuez sur tablette ou téléphone » (demande de l'utilisateur ; ancre `#continuer`, 13 langues, CONTINUER de accueil_yopd.py ; hors fr / en PAS RELUS), lien vers
  l'aide « pc » section « passer », une ligne dans STATUT de llms_yopd.py. Ne PAS écrire « synchronisation » : c'est un zip, une copie. IDÉE EN DISCUSSION (rien de décidé) : projets enregistrés sur internet ; avis donné :
  l'espace Google Drive de l'utilisateur, pas un serveur à nous. ESSAYÉ PAR L'UTILISATEUR le 27/12 : exporter le zip dans Google Drive ou Dropbox marche ; conseil ajouté (13 langues, hors fr / en PAS RELU) dans les
  aides « pc » (section « passer ») et « projet » (section « partager »), mots proches « google drive, dropbox » dans « Je veux faire… ».
27/12/2026 : FORME SOLIDE EN 3D (essai 271 de YopD : on entre dans une maison, une porte ouverte laisse passer) : aide « comportement », section `#forme` + image `comportement_8.jpg` (13 langues ; hors fr / en traduites
  par Claude, PAS RELUES), idée `entrer-3d` dans « Je veux faire… », fiches des réglages « Forme solide » et « Pixels nets » (pixel art, essai 268), 62e projet en ligne `essai_formes` (essai_formes-2.zip, essai_min 271 : fabriqué par
  `outils_essai/formes_solides/creer_essai_formes.py` du dépôt yopd). À FAIRE : une aide pour le mode Pixel art de Retouche (chat « pixel art »).
27/12/2026 : aide « Retouche » REFAITE pour l'essai 273 de YopD (13 langues ; hors fr / en traduites par Claude, PAS RELUES) : boutons renommés (« Dupliquer », icône dossier, Copier / Couper / Coller, fenêtre Couleur) et 3 sections neuves
  `#pixel` (Outils → « Pixel art... »), `#animer` (panneau « Images »), `#palette`. Captures `retouche_1..6.jpg` PRISES PAR LE ROBOT de YopD, sauf la 3 (de l'utilisateur, recadrée) (petit slime dessiné par nous, garçon de packs/cartoon CC0 ; en français). Idée `pixel_art` dans « Je veux faire… » ; aide
  « essentiel » : « Pixels nets » cité là où une petite image devient floue. MISE À JOUR le 27/12 pour l'essai 277 : outil « Formes » (`#outils`) et « Remplacer une couleur » (`#image`), 13 langues (hors fr / en PAS RELUES), captures du robot refaites (1, 2, 5, 6) + `retouche_7` et `retouche_8` ; la 1 est l'ancienne photo avec la nouvelle barre d'outils posée dessus. FAIT le 27/12 pour l'essai 279 : section `#calques` + `retouche_9.jpg` (13 langues, hors fr / en PAS RELUES), captures 1, 2, 5 à 8 refaites avec l'icône des calques, mots proches « calque » dans « Je veux faire… » ; page des nœuds relue (essai 279 : « Caméra au doigt » → « Autour du héros (3D) »).
27/12/2026 : aide « Construire avec la grille (3D) » (`grille`, `outils/guide_grille_yopd/`, 13 langues ; hors fr / en traduites par Claude, PAS RELUES) pour la grille aimantée de YopD (essais 274 à 276) : allumer, placer,
  pinceau / rectangle / gomme, `#solide` (pièces déjà solides, bouton « Appliquer aux pareils »). 4 images `grille_1..4.jpg` DU ROBOT de YopD (cas `grille_3d` et `grille_pinceau`), en français. Astuce « Appliquer aux pareils » dans l'aide
  « comportement », idée `grille-3d` dans « Je veux faire… », sitemap, 63e projet en ligne `essai_grille3d` (essai_grille3d-1.zip, essai_min 274, aucun texte dans le jeu ; `outils_essai/grille3d/` du dépôt yopd).
27/12/2026 : aide « Régler les lumières » (`lumieres`, `outils/guide_lumieres_yopd/`, 13 langues ; hors fr / en traduites par Claude, PAS RELUES ; question d'un testeur : l'intensité d'une lampe par les nœuds) : 2D
  (Obscurité + Lumière), 3D (Lampe, Torche, Projecteur : la COULEUR donne aussi la force, « Changer la couleur » pendant le jeu). Images prises et essayées par le robot de YopD : `photos.py` du même dossier
  (`jeu`, `noeuds` = 4 images par langue, dont `#gresille` « Une lampe qui grésille », ajoutée le même jour, dans `yopd/guides/img/lumieres/<langue>/`). Idée `force-lampe` dans « Je veux faire… », sitemap. À CHANGER quand YopD aura le nœud « Intensité de la lampe » (A43 d'URGENCES.md du dépôt yopd).
27/12/2026 : CAMÉRA AU DOIGT EN 3D (essai 278 de YopD, validé) : section `#doigt` de l'aide « Caméra d'une scène 3D » (13 langues ; hors fr / en traduites par Claude, PAS RELUES), image `camera3d_4.jpg` (robot de YopD, doigts dessinés),
  explication du nœud « Caméra au doigt », mots proches de l'idée « zoom », 64e projet en ligne `essai_camera` (essai_camera-1.zip, essai_min 278, aucun texte dans le jeu ; `outils_essai/camera_doigt/` du dépôt yopd).
28/12/2026 : aide « Prendre, tenir et lancer un objet » (`prendre`, `outils/guide_prendre_yopd/`, 13 langues ; hors fr / en traduites par Claude, PAS RELUES ; demande d'un testeur) : 2D, 3D, première personne, cacher le corps.
  Recettes ESSAYÉES par le robot de YopD (essai 280, pas sur tablette) : `photos.py` du même dossier (`essai`, `bouton` = vrai appui sur le HUD, `jeu`, `noeuds`). Ne pas lancer deux fois `photos.py` en même temps (mêmes écrans virtuels).
  Idées `prendre` et `hud` dans « Je veux faire… », sitemap. NOUVEAU : un lien `(guide:autre#partie)` mène à une partie d'une aide (generer_yopd.py s'arrête si l'ancre n'existe pas).
  À CHANGER quand YopD aura « Objet dans la main » ou une caméra « Dans ses yeux » plus proche (A48 d'URGENCES.md du dépôt yopd).
28/12/2026 : aide « Le mode Novel », section 7 `#mini-jeu` « Un mini-jeu dans ton histoire » (13 langues ; hors fr / en traduites par Claude, PAS RELUES ; question d'un testeur : mélanger visual novel, 2D et 3D) : comme une carte, ou incrusté
  par-dessus l'image avec « Placer une scène » (PAS de HUD, trop compliqué : il fermerait le « Menu du joueur », idée de l'utilisateur), retour par « Aller à la scène ». ERREUR CORRIGÉE : l'aide disait qu'une flèche « une variable » fait sortir du mini-jeu ; elle n'est regardée qu'à la fin du dialogue. Essais et images par le robot : `photos.py` du même dossier
  (`essai`, `jeu`, `noeuds`), `yopd/guides/img/novel_6.jpg` et `img/novel/<langue>/`. Idée `novel-mini-jeu` dans « Je veux faire… ». À CHANGER quand A50 d'URGENCES.md du dépôt yopd sera fait (flèche, 3D, joystick, « → Prefab »).
27/12/2026 : aide « Bouger, tourner, pencher (3D) » (`bandeau`, `outils/guide_bandeau_yopd/`, 13 langues ; hors fr / en traduites par Claude, PAS RELUES) pour le petit bandeau des objets 3D (essai 280 de YopD, validé) :
  boutons, faire un toboggan, `#angle`. 4 captures `bandeau_1..4.jpg` DU ROBOT de YopD (cas `aide_pencher`), en français. Idée `pencher-3d` et fiche de réglage `pencher` dans « Je veux faire… », phrase dans l'aide « objet », sitemap,
  65e projet en ligne `essai_pencher` (essai_pencher-1.zip, essai_min 280, aucun texte dans le jeu ; `outils_essai/pencher/` du dépôt yopd). 28/12/2026 (essai 281, validé) : section `#jeu` « Pencher pendant le jeu » (nœud « Pencher un objet (3D) » ; 13 langues, hors fr / en PAS RELUES), image `bandeau_5.jpg` (robot), nœud ajouté à la page de tous les nœuds, 66e projet en ligne `essai_pont` (essai_pont-1.zip, essai_min 281, aucun texte dans le jeu ; `outils_essai/pencher/creer_essai_pont.py` du dépôt yopd). PIÈGE : après un nouveau nœud, lancer d'abord `generer_noeuds_yopd.py <clone>`, PUIS `generer_yopd.py`, `generer_accueil.py`, `generer_llms_full.py` (sinon ils s'arrêtent en route et llms.txt est coupé).
28/12/2026 : aide « Faire une voiture (3D) » (`voiture`, `outils/guide_voiture_yopd/`, 13 langues ; hors fr / en traduites par Claude, PAS RELUES) pour la façon de bouger « Voiture » de YopD (essai 282, validé) : voiture toute prête, conduire,
  réglages, son propre modèle 3D, voiture sans joueur. 4 captures `voiture_1..4.jpg` DU ROBOT, en français, par `photos.py` du même dossier (il refait aussi la vignette et le zip du projet en ligne). 67e projet en ligne `essai_voiture` (essai_voiture-2.zip,
  essai_min 282 ; version 2 : un post-it « La voiture roule sans nœud ! » dans la scène HUD, 13 langues, textes dans NOTE de `photos.py`, zip refait par `photos.py projet` ; YopD ne montre pas les notes en 3D ; `outils_essai/voiture/` du dépôt yopd). Idée `vehicule` et 9 fiches de réglages dans « Je veux faire… », phrase dans l'aide « comportement », sitemap. Les fiches « voiture » et « Forme solide » disent maintenant « en 3D ».
  À COMPLÉTER quand YopD aura les nœuds de la voiture (monter, descendre, arrêter, turbo) ou ses propres pédales dans le HUD.
28/12/2026 : PHOTOS DU NOUVEAU MENU « OUTILS » (essai 283 de YopD, validé : icônes et 6 groupes) dans les aides musique, titres, animation-3d, noeud-script, et du menu « Projet » (aide projet) : une image par
  langue, `yopd/guides/img/menus/<langue>/outils.png` et `projet.png`, faites par `outils/photos_menus_yopd.py` (robot de YopD ; à relancer si le menu change). Les légendes citent le GROUPE de l'outil (« Effets et sons »...), plus la colonne :
  le nombre de colonnes change selon l'écran. 11 langues traduites par Claude, PAS RELUES. `texte_1.jpg` recadrée sur les réglages du texte. PIÈGE : ne pas mettre le mot « photos » avec « menuhaut » (la fenêtre Comportement s'ouvre derrière).
28/12/2026 : aide « Créer un bruitage » (`bruitages`, `outils/guide_bruitages_yopd/`, 13 langues ; hors fr / en traduites par Claude, PAS RELUES) pour l'outil « Bruitages » de YopD (essai 284, validé) : choisir, changer, lieu, vrais sons du module,
  tous les réglages, nœud « Jouer un son », retoucher. 3 images par langue `yopd/guides/img/bruitages/<langue>/` DU ROBOT, par `photos.py` du même dossier ; photos du menu « Outils » refaites (« Bruitages... » y est). Idée `creer_bruitage` dans « Je veux faire… », sitemap.
28/12/2026 : aide « Régler la zone de contact d'un objet » (`zone`, `outils/guide_zone_yopd/`, 13 langues ; hors fr / en traduites par Claude, PAS RELUES) pour l'outil « Zone de contact » de YopD (essai 286, validé) : ouvrir (3 chemins),
  4 formes, points à la main, image ou objet seul, essayer. 4 captures `zone_1..4.jpg` DU ROBOT de YopD (cas `zone_outil`), en français. Idée `zone-contact` dans « Je veux faire… », astuce dans l'aide « comportement » (section `#decor`), sitemap.
  PAS FAIT : projet d'essai en ligne.
28/12/2026 : TAILLES DE L'INTERFACE DE YOPD DÉCALÉES (essai 287 : Petite = nouvelle, plus petite ; Normale = l'ancienne Petite ; Grande = l'ancienne Normale ; Très grande = l'ancienne Grande) : aides « accueil » et « langue »
  (13 langues ; hors fr / en traduites par Claude, PAS RELUES), photo de la fenêtre « Réglages » par langue `yopd/guides/img/reglages/<langue>.png`, faite par `outils/photo_reglages_yopd.py` (robot de YopD ; à relancer si la fenêtre change).
25/12/2026 : MENUS DÉROULANTS PAR THÈME (demande de l'utilisateur : « beaucoup plus visible que plein de petites cartes ») : `outils/themes_yopd.py` range les aides (accueil YopD + menu « Aides » de chaque
  page) et les mini fiches de « bases » (sommaire et ordre de la page fabriqués tout seuls, plus de liste à la main dans les 13 fichiers). NOUVELLE AIDE ou NOUVELLE MINI FICHE = l'ajouter dans un thème de ce
  fichier (generer_yopd.py s'arrête sinon). Bouton rond ↑ = retour au sommaire. Noms des thèmes en 13 langues (hors fr / en PAS RELUS).
24/12/2026 : 2 AIDES DE PLUS (13 langues ; fr / en par Claude, les 11 autres traduites par Claude, PAS RELUES ; contrôlées dans le code de l'essai 255) : « Les réglages d'un objet » (`objet`,
  `outils/guide_objet_yopd/`, captures `objet_1..7.jpg` : Inspecteur 2D et 3D, matières, son du moteur, poussière) et « Les variables » (`variables`, `outils/guide_variables_yopd/`, captures
  `variables_1..3.jpg`). Captures de l'utilisateur EN ANGLAIS. Idée `objet` dans « Je veux faire… », idées variable / score / taille / vehicule reliées. Sitemap : 26 pages. Défauts vus : A31 d'URGENCES.md du
  dépôt yopd (à corriger dans l'aide quand ils le seront : « Visible en jeu » ne marche pas pour une variable d'objet).
  24/12/2026 (suite) : + 2 AIDES (13 langues ; fr / en par Claude, les 11 autres traduites par Claude, PAS RELUES ; contrôlées dans le code de l'essai 255) : « Le menu Projet » (`projet`,
  `outils/guide_projet_yopd/`, captures `projet_1..4.jpg` : écran du jeu, partager en zip, publier en APK / page web) et « Boutons et interface » (`interface`, `outils/guide_interface_yopd/`,
  captures `interface_1..4.jpg`, en français et en anglais : bouton, fenêtre Style, curseur / barre, couleur, nœuds). Idée `projet` dans « Je veux faire… », idées bouton / menu / reglages reliées. Sitemap : 26 pages.
  FAIT le 28/12/2026 : aide « interface » mise à jour (les 7 éléments ont « Style... » depuis l'essai 260) et section `#hud` (son propre joystick et ses boutons), image `interface_5.jpg`.
  RESTE À FAIRE : listes / onglets / inventaire (captures à demander), si l'utilisateur veut continuer.
  24/12/2026 : aide « YopD sur PC » (`pc`, `outils/guide_pc_yopd/`, 13 langues ; fr / en par Claude, les 11 autres traduites par Claude, PAS RELUES), écrite d'après le code de
  l'essai Windows 6 (branche `zinzin/intelligent-euler-29hy3x` du dépôt yopd, `WINDOWS.md`) : installer, souris / clavier, tablette <-> PC par zip, export .exe (seulement sur PC), page web.
  PAS possible sur PC : APK, vidéos, écrire un script dans YopD. LE FICHIER WINDOWS EST DANS LES RELEASES de ce dépôt depuis le 25/12 (essai Windows 11 ; aide mise à jour : lien, touche Échap de l'essai 8, astuce « passer » enlevée). Ligne « 💻 » sous le bouton de l'accueil
  YopD (PC de accueil_yopd.py), une ligne de plus dans l'aide « projet », idée `pc` dans « Je veux faire… », STATUT de llms_yopd.py, sitemap. PAS DE CAPTURE : à demander à l'utilisateur.
  Relue avec la réponse de la conversation PC (essai Windows 7) : Échap ferme YopD si aucun jeu ne tourne ; FAIT le 25/12 : astuce 💡 de la section « passer » (5 images fournies perdues entre l'essai Windows 7 et
  Android 254 / 255) À ENLEVER quand la version Android suivante sera sortie. Pas vérifié sur un vrai PC : le .exe (son, reprise d'une partie, icône).
  24/12/2026 (demande de l'utilisateur) : petit mot 🚀 en bas de TOUTES les aides YopD (EVOLUE de accueil_yopd.py, 13 langues) : YopD s'améliore régulièrement, l'aide peut avoir un peu de retard,
  venez essayer ou poser vos questions sur Discord. RÈGLE : ne pas faire peur au lecteur (pas de ⚠️ inutile). À NOUS DE TENIR LES AIDES À JOUR régulièrement : à chaque essai de YopD, relire les aides touchées.
  À CHANGER quand la version PC saura faire un APK ou lire les vidéos (section « limites », STATUT), ou si le zip change d'adresse. Noms des boutons (noms.json) pris dans la branche PC : tant
  qu'elle n'est pas fusionnée dans `yopd`, lancer generer_yopd.py SANS clone (sinon « Exporter le jeu pour Windows (.exe) » est inconnu).
  25/12/2026 : FLÈCHES ANNULER / REFAIRE ↶ ↷ (essai 259 de YopD, Windows 11 ; demande de l'utilisateur) : les aides ne disent plus « bouton Annuler » mais **↶** et **↷**
  (13 langues ; hors fr / en traduites par Claude, PAS RELUES) : musique, animation, portrait, texte (↩ ↪ remplacés par ↶ ↷), un conseil de plus dans « particules », section
  « Annuler une erreur » (ancre `#annuler`) dans l'aide « objet » (2 flèches en haut de l'écran : Scène, Nœuds, variables, histoires, 60 fois ; un fichier supprimé ne revient pas),
  ligne Ctrl + Z / Ctrl + Y dans l'aide « pc ». Idée `annuler` (thème Objets) dans « Je veux faire… » (13 langues). Les CAPTURES montrent encore l'ancien bouton « Annuler »
  (musique_2, animation, portrait…) : à refaire quand l'utilisateur en enverra. Le repère `{N:Annuler (outil)}` n'est plus utilisé par aucune aide.
  25/12/2026 : PAGE « TOUS LES NŒUDS DE YOPD » (demande de l'utilisateur : une liste de tous les nœuds avec leurs réglages, pour les utilisateurs ET les IA) : `yopd/noeuds.html` (fr) et
  `yopd/<langue>/noeuds.html`, 331 nœuds, 1re ligne du menu « Aides », carte sur l'accueil YopD, lien depuis « Je veux faire… » (`?n=`) ; la même liste en anglais dans `llms-full.txt` (llms_yopd.py).
  `python3 outils/generer_noeuds_yopd.py [clone de YopD]` (lancé aussi par generer_yopd.py). Noms, réglages, choix, départs et sorties = lus dans le CODE (`outils/noeuds_yopd/lire_code.py` ->
  `noeuds.json`) ; explications = `outils/noeuds_yopd/fr.txt` et `en.txt`, une ligne par nœud (écrites d'après le code de l'essai 259) ; 2D / 3D seulement = `modes.txt`. NOUVEL ESSAI DE YOPD AVEC UN
  NOUVEAU NŒUD = lancer avec le clone : le script S'ARRÊTE et dit quels nœuds n'ont pas d'explication ; puis generer_accueil.py et generer_llms_full.py. DANS LES 13 LANGUES depuis le
  25/12 (les 11 autres traduites par Claude, PAS RELUES : `<langue>.txt` + `page_<langue>.json`) : un nouveau nœud = une ligne dans les 13 fichiers, contrôle : `python3 outils/noeuds_yopd/verifier.py`. Liens directs : `noeuds.html#glisser_point`, `noeuds.html?q=mots`. Défauts vus dans YopD (pas corrigés) : la case
  de « Lecture auto » s'appelle « Oui » (AideChamp coupe au 1er « = ») ; quelques mots restent en français dans les autres langues (« temps » de « Poser un choix », « tours/s »,
  textes de départ « Bravo ! » et « Épée, Arc, Bâton ») ; portugais de YopD : mélange Portugal / Brésil (ecrã / tela, câmara / câmera).
- `packs_itch/` : **PACKS DE LA BIBLIOTHÈQUE DE YOP2D NEXT** (catalogue.json ; mode d'emploi packs_itch/LISEZMOI.md). 04/12/2026 : 3 PACKS 3D
  Quaternius CC0 (village_medieval 176, nature_stylisee 68, objets_medievaux 94), zips SUR LE SITE (« zip » dans la carte = bouton « Télécharger »
  dans Next) : `python3 outils/creer_packs_quaternius.py <kits dézippés> <sortie> --site` (+ outils/vers_glb.py : .gltf -> .glb léger). 4e PACK 3D « course » (04/12/2026) : 13 modèles du Starter Kit
  Racing de Kenney (CC0) : `python3 -I outils/creer_pack_course.py <kit dézippé> <sortie> --site`. Kits = version
  gratuite de la boutique Godot (`ASSETS_GODOT.md` de Next = liste triée des 1 804 paquets ; prochains candidats dedans).
- `aide_next/` : **AIDE QU'ON CHERCHE DANS YOP2D NEXT** (04/12/2026, maquette validée par l'utilisateur) : `python3 outils/generer_aide_next.py`
  écrit `aide_next/<langue>.json` (12 langues ; fa / id = contenu anglais pour l'instant) depuis les fiches `guides/source/faire-*` (+ résumés et
  MOTS PROCHES de `FICHES` de generer_comment_faire.py), `aide/noeuds/<langue>/`, glossaire et dépannage. Lu par la recherche « Comment faire ? » et
  la fenêtre d'aide flottante de Next (aide_recherche.gd / aide_flottante.gd). RELANCER après une nouvelle fiche, un changement des guides ou des
  nœuds (Next la voit sans mise à jour Google Play). Texte des blocs en BBCode ([b], [code], [url=fiche:<id>]).
- `musiques/` : **musiques toutes faites pour l'outil Musique de Yop2D Next** (29/11/2026) : `python3 outils/creer_musiques.py` écrit `musiques/<id>.musique.json` (même format que le Yop2D actuel) + `musiques/musiques.json` (nom / description 12 langues depuis le 02/12/2026 : + persan fa, indonésien id). 10 musiques : les 7 composées pour les jeux du Yop2D actuel (calme, action, mystère, menu, joyeuse, donjon, pirate) retranscrites note par note + héroïque, boss, rêverie. Ajouter une musique = une fonction + une ligne dans MUSIQUES.
- `packs/` : **packs de la bibliothèque du moteur** (depuis le 02/10/2026, onglet « Packs à télécharger »). Un dossier
  par pack (`packs/<id>/<Dossier>/...`, `Animations/<nom>/`, `Licence.txt`, `pack.json` facultatif : voir
  `packs/LISEZMOI.md`). `python3 outils/generer_packs.py` fabrique `packs/<id>-<empreinte>.zip`, `packs/<id>.png` et
  `packs/packs.json` ; le robot `.github/workflows/packs.yml` le lance tout seul à chaque dépôt sur `main`
  (l'utilisateur peut déposer ses propres fichiers libres de droits). Packs : pirates, espace (Kenney, CC0)… ; depuis le
  10/10/2026 aussi medieval, combat_rpg, tir_dessus, tir_spatial, western (Superpowers, Pixel-boy, CC0), fabriqués par
  outils/modeles/preparer_packs_superpowers.py du moteur ; duelyst (30 héros et monstres animés repos/marche/attaque/touche/
  mort, Open Duelyst CC0, outils/modeles/preparer_pack_duelyst.py du moteur, choix dans CHOIX) ; squelettes (KayKit CC0, 3D
  rendue en images par outils/iso/preparer_pack_squelettes.py du moteur : de côté + vus de dessus 4 directions) ; donjon
  (KayKit Dungeon Remastered CC0, vue plongeante case par case : case = 192 x 144 px, cadre commun 240 x 324, grille 48 ;
  outils/iso/preparer_pack_donjon.py du moteur).

- `prefabs/` : **objets prêts à l'emploi à télécharger par le moteur** (depuis le 11/10/2026 : panneau Ressources → icône « Prefabs à télécharger »,
  ou + → Prefab → Image de l'emplacement → « Prefabs à télécharger »). Un dossier par prefab (`prefabs/<id>/` = petit projet Yop2D à UNE scène +
  `prefab.json` nom/description 9 langues, licence), mode d'emploi `prefabs/LISEZMOI.md`. `python3 outils/generer_prefabs.py` fabrique
  `prefabs/<id>-<empreinte>.zip`, `<id>.png`, `prefabs.json` ; le robot `.github/workflows/prefabs.yml` le lance tout seul à chaque dépôt sur `main`.
  Premiers prefabs (CC0, de l'utilisateur) : bouton animé rectangulaire en 6 couleurs + variante « texte animé ».
  11/10/2026 : 7 prefabs « boutons de styles » (étoile qui tourne, ninja pixel à cheval, néon, discret avec halo, verre, texte souligné,
  rond ▶) fabriqués par `python3 outils/creer_prefabs_styles.py <clone du moteur>` (images dessinées, sprites ninja Superpowers CC0, sons Yop2D,
  polices OFL) puis `generer_prefabs.py`. DOCUMENTATION FAITE le 11/10/2026 (demande de l'utilisateur) : 9e guide « prefabs » (9 langues), accueil
  (cartes « Objets prêts à l'emploi à télécharger » et « Un style de dialogue à votre goût », FAQ « Qu'est-ce qu'un prefab ? » : 24 questions,
  35 cartes), llms.txt (section prefabs lue dans prefabs/prefabs.json), sitemap. Ne pas confondre avec la carte « Scènes comme objets (prefabs) ».
  11/10/2026 (soir) : 2e lot « Interface » (4 prefabs, `python3 outils/creer_prefabs_styles.py <clone du moteur> interface`, ne pas relancer
  sans l'argument : chaque lancement refait des identifiants neufs) : `interrupteur` (ON/OFF, variable locale « etat », animation 7 images),
  `barre_vie` (remplissage = image dont la largeur suit « =vie * 6 », 3 couleurs, clignote sous 30, se remplit à zéro), `score_pop` (variable
  « score », le chiffre grossit + étincelles), `fenetre_pause` (bouton ⏸ + fenêtre Reprendre / Recommencer / Quitter, voile sombre, bouton
  retour du téléphone ; masquée par « Au démarrage »). Les formules ne nomment JAMAIS un objet (l'import renomme « _2 » sans changer les
  formules) : elles lisent la variable de l'objet visé par le nœud. Pas encore testés sur tablette ; documentation (guide, accueil) à ajouter. 11/10/2026 : dans le moteur (pas encore publié), un prefab ajouté devient une VRAIE SCÈNE du projet liée à la scène ouverte (liste des Scènes : « ↳ nom » sous la scène qui l'utilise) : guide « prefabs » et FAQ à réécrire en 9 langues quand le moteur sera validé.

## Aide (aide.html)
- Deux onglets : **Nœuds** et **Guides**.
- Contenu en JSON, un dossier par langue (fr, en, es, de, it, pt, ru, zh, ja, ar ; arabe = droite à gauche) :
  - `aide/noeuds/<langue>/NN-categorie.json` → `{ "categorie", "noeuds": [ { "nom", "schema", "role", "exemple" } ] }`
    **généré, ne pas modifier à la main** (voir plus bas) ;
  - `aide/guides/<langue>/NN-nom.json` → `{ "titre", "description", "lien" }` (écrit à la main).
- La page liste les fichiers avec l'API GitHub : un fichier ajouté sur `main`
  apparaît sans modifier `aide.html`. L'ordre suit le numéro au début du nom.
- Langue affichée : `?lang=xx` dans l'adresse (envoyé par le moteur), sinon le
  dernier choix du menu, sinon la langue du téléphone, sinon le français. Si
  une langue n'a pas de fichiers, la page affiche le français.
- Textes de la page (onglets, messages) : objet `TEXTES` dans `aide.html`.
- Couleurs : celles de `Palette.java` du moteur (variables CSS dans `:root`).

## Onglet Nœuds : généré depuis le moteur
- Script : `python3 outils/generer_aide_noeuds.py <chemin du clone de zinzin66/yop2d-moteur>`
  (branche `Yop2d-animation`). Il lit `catalogue_noeuds.json` et `lang_<langue>.json`
  du moteur (noms, catégories, réglages, sorties : exactement ceux de l'éditeur)
  et remplace tous les fichiers de `aide/noeuds/<langue>/`.
- Les 18 événements sont des classes Java : leur liste, leurs cibles et réglages
  sont recopiés en haut du script (`EVENEMENTS`, `CIBLES_EVENEMENTS`…), à mettre
  à jour si `RegistreNoeuds.java` change.
- Rôle et exemple de chaque nœud : `aide/source/descriptions/<langue>.json`,
  `{ "id": ["rôle", "exemple ou null"] }` (id = clé du catalogue ou nom de la
  classe d'événement). Pour citer un autre nœud, une sortie ou un réglage, écrire
  un repère `[[id_du_noeud]]` ou `[[lang:cle]]` (ex. `[[lang:port_ensuite]]`) :
  le script met le nom exact du moteur, entre guillemets de la langue.
- Nouveau nœud dans le moteur → relancer le script : il liste les descriptions
  manquantes (en attendant, il affiche l'anglais puis le français).
- Pages lisibles par les moteurs de recherche et les IA : `noeuds/<langue>.html`
  (tous les nœuds sur une page), générées depuis `aide/noeuds/` par
  `python3 outils/generer_pages_noeuds.py` : **à relancer après** `generer_aide_noeuds.py`.
  (L'onglet Nœuds de `aide.html` se remplit par JavaScript : les robots ne le voient pas.)

## Guides : générés
- Source : `guides/source/<guide>/<langue>.json` (titre, description, carte de
  l'onglet Guides, étapes pour le référencement, blocs du texte). Mise en forme :
  `**gras**`, `` `code` ``, `[texte](lien)`, `(guide:sauter)` pour un autre guide.
  Noms du moteur : `{{id}}` / `{{lang:cle}}` sans guillemets, `[[id]]` /
  `[[lang:cle]]` entre guillemets (mêmes repères que les descriptions des nœuds).
- Générer : `python3 outils/generer_guides.py <clone de zinzin66/yop2d-moteur>` → pages
  HTML + `aide/guides/<langue>/*.json`. Ordre des guides : liste `GUIDES` du script.
- Traduire : `python3 outils/traduire_guides.py extraire <guide>` liste les phrases
  de la version anglaise ; `appliquer <guide> <langue> fichier.txt` fabrique la
  source d'une langue (une phrase traduite par ligne, même ordre).
- Nouveau guide : écrire `fr.json` et `en.json`, l'ajouter à `GUIDES`, traduire,
  générer (la page « Tous les guides » suit), relancer `generer_accueil.py`
  (pour `llms.txt`), ajouter les pages au `sitemap.xml`.

## Tester
Pas de GitHub Pages pour une branche : tester `aide.html` en local dans un
navigateur (Playwright + Chromium préinstallé) en simulant l'API GitHub avec
les fichiers locaux, puis envoyer des captures à l'utilisateur.

## Historique
- 27/09/2026 : aide en 9 langues, menu de langue, palette du moteur, noms
  officiels des nœuds (PR #1 et #2).
- 28/09/2026 : 4 guides débutant (fr) ; onglet Nœuds reconstruit depuis le
  catalogue du moteur (115 nœuds, 9 langues) ; guides traduits en 9 langues ;
  page testeurs en 9 langues ; pages `noeuds/<langue>.html` pour le référencement ;
  accueil + comparatif + FAQ (19 questions) en 9 langues ; `llms.txt` ;
  page « Tous les guides » en 9 langues ; Yandex, Google et Bing (voir plus bas).
- 28/09/2026 (soir) : chantier « effets visuels » du moteur (branche Yop2d-animation) :
  8 nouveaux nœuds décrits en 9 langues (123 nœuds), guide « particules-effets »
  (6e guide), carte « Particules et effets d'écran » sur l'accueil.
- 28/09/2026 (nuit) : aide mise à jour pour « Tirer » (détruire hors de l'écran) et
  « Afficher un dialogue » (dialogues en plusieurs langues : `cle.fr = ...`, variable `langue`).
  Nouvel exemple du moteur « Lost on the moon » (quiz angoissant en 9 langues). L'utilisateur
  prévoit 1 ou 2 exemples de plus avant de publier une nouvelle version du moteur.
- 29/09/2026 : nœuds « Électrocution » et « Limites de la caméra » (127 nœuds) ; accueil : 5 exemples
  (Neon shooter, Neon jump, Lost on the moon, Effects showcase, Parallaxe), carte « Jeux en plusieurs
  langues », cartes particules et caméra mises à jour ; guide particules-effets : étape 4 (électrocution,
  arrêt sur image) et renvoi vers l'exemple Effects showcase. Moteur validé : build 921.
- 29/09/2026 : version 0.1.926 publiée (retours téléphones : bandeau qui défile, zoom, sélecteur de couleur
  unique, fenêtre de texte, mode « déplacer seulement » du Blueprint, choix des images d'animation par
  dossier). Accueil : carte « Un éditeur confortable » et phrase ajoutée à la carte « Sur tablette et téléphone ».
- 29/09/2026 : 1re vidéo YouTube (effets de particules, a6wVvJh9uyQ) : section vidéo en haut de l'accueil
  (liste `VIDEOS` de `generer_accueil.py`, titre/description dans "videos" de `outils/accueil/<langue>.json`,
  balises VideoObject, lien dans `llms.txt`) et bloc `["video", "id", "légende"]` dans le guide
  particules-effets (nouveau type de bloc des guides, légende traduite par `traduire_guides.py`).
  Titres et descriptions YouTube en 9 langues donnés à l'utilisateur (traductions ajoutées dans YouTube Studio).

- 30/09/2026 : recherche de chemin dans le moteur (demande d'un utilisateur Discord) : 3 nœuds « Aller vers un
  objet (chemin) », « Aller à un point (chemin) », « Arrêter le chemin » décrits en 9 langues (130 nœuds) ;
  aide, pages `noeuds/`, accueil et `llms.txt` régénérés. Côté moteur (branche Yop2d-animation) : 31 modèles
  de projet pour débutants (onglet « Modèles », 6 catégories) et 2 nouveaux exemples (Platformer, Maze chase).
- 30/09/2026 : version 0.1.933 publiée par l'utilisateur. Accueil (9 langues) : bloc vitrine « 31 modèles pour
  apprendre » (image `interface_modeles.png`), cartes « 31 modèles pour débutants » et « Recherche de chemin »,
  7 exemples, FAQ « Comment apprendre » (onglet Modèles d'abord). Captures renommées en `.png`.
- 30/09/2026 : version 0.1.935 (avis de mise à jour au démarrage, bouton orange). Nouvelles captures de
  l'utilisateur intégrées ; bloc vitrine « Textes et dialogues en plusieurs langues » (11 blocs) ; bloc
  téléphone avec 2 captures côte à côte (classe CSS `duo`).
- 30/09/2026 : noms clairs dans le moteur (Toast, Z-Order, Clamp, Scale, Glow, Blink, Cooldown... remplacés,
  « oui / non » au lieu de « true / false », millisecondes expliquées) : aide, pages `noeuds/`, guides, accueil et
  `llms.txt` régénérés depuis le catalogue du moteur (branche Yop2d-animation).
- 30/09/2026 : exemples téléchargeables : dossier `exemples/` (7 exemples, 3,4 Mo), page « Exemples » en 9 langues,
  lien sur l'accueil (bloc des exemples), `llms.txt`, `sitemap.xml`. Côté moteur : `ExemplesEnLigne.java`.
  Puis exemple « Parallaxe » retiré (jugé moche par l'utilisateur ; à refaire en MODÈLE du moteur) : 6 exemples.
- 01/10/2026 : exemples Pirate battle (PR #22) puis Candy match (style Candy Crush). Moteur : 3 nœuds « grille »
  (Remplir la grille, Jouer sur la grille (aligner 3), Mélanger la grille), catégorie « Grilles et puzzles » (133 nœuds) :
  aide, pages `noeuds/`, `llms.txt` régénérés. Candy match demande le build 956 (`moteur_min`, bonbons sous le panneau de fin). Nœuds des exemples rangés (Logique.ranger).
- 01/10/2026 : exemple « Dungeon escape » (escape game en vue iso, pack 3D Kenney Mini Dungeon rendu en images par
  `outils/iso/` du moteur), 9 exemples.
- 01/10/2026 : exemple « Dungeon walk » (vue iso, promenade au joystick, moteur_min 957 : ordre d'affichage selon la
  position, marche iso du joystick, zone de contact respectée par les murs), 10 exemples. Aide : réglage « image » des particules.
- 01/10/2026 : exemple « Climb & run » (l'animation change selon le mouvement : marche, accroupi, saut, échelles), 11 exemples.
- 01/10/2026 : RÈGLE DES FORMULES (demande de l'utilisateur : pas de code de programmeur dans les exemples) : une
  condition = une comparaison simple ; `outils/modeles/verifier_formules.py` du moteur vérifie les zips. Les 11 exemples
  réécrits (conditions « a && b » découpées en nœuds à la suite, Climb & run et Dungeon walk avec les nouveaux
  COMPORTEMENTS du moteur, cadenas avec « Revenir à 0 après ») ; moteur_min 961 (962 pour Dungeon escape).
- 01/10/2026 : aide à jour pour les COMPORTEMENTS du moteur : nœud « Changer le comportement », option « Revenir à 0
  après » de « Ajouter à une variable » ; anciens nœuds marqués "cache" dans le catalogue (activer_physique,
  changer_rebond, modifier_deplacable) retirés de l'aide par generer_aide_noeuds.py (131 nœuds). Guides « Faire sauter » et
  « Déplacer » réécrits pour la fenêtre « ⚙ Comportement de l'objet » (plus de « Physique » dans l'Inspecteur) ; nouveau
  guide « comportements » (7 guides, 3e de la liste ; noms de la fenêtre écrits en clair dans chaque langue car ils
  viennent de TextesEditeur.java du moteur, pas de lang_<langue>.json : les repères {{lang:comp_...}} ne marchent pas).
- 30/09/2026 : version 0.1.948 publiée (guide « Ton premier jeu en 5 minutes », nouvelle fenêtre de réglage
  « ① Sur quoi ? / ② Réglages » avec aides et ligne « En clair », barre d'outils réduite, style sobre bleu néon).
  Accueil (9 langues) : cartes « Ton premier jeu en 5 minutes » et « Des réglages en clair » (17 cartes),
  carte « Un éditeur simple et confortable », blocs vitrine modèles et « Le cerveau de vos jeux », FAQ « Comment apprendre ».
  Captures de l'éditeur (barre d'outils, fenêtre de réglage) à refaire par l'utilisateur avec la 0.1.948.
- 01/10/2026 : bouton « Ranger les nœuds » du Blueprint (moteur build 968, validé). SORTIE préparée (build 969, version
  normale) : accueil (9 langues) : 35 modèles, 11 exemples listés (vitrine et FAQ), carte « Comportements prêts à l'emploi »
  (remplace « Physique et comportements »), nouvelles cartes « Grilles et puzzles », « Vue isométrique », « Un Inspecteur
  clair » (20 cartes), phrase « Ranger les nœuds » dans le bloc vitrine des nœuds.
- 02/10/2026 : exemple « Memory cards » (jeu de memory, 12 exemples, moteur_min 971). Moteur : événements « Au clic sur un
  objet »… ciblables par « # tag » (l'objet touché = objet impliqué) et nœud « Mélanger les places » (132 nœuds) : aide,
  pages `noeuds/`, exemples, accueil (vitrine et FAQ : douze exemples) et `llms.txt` régénérés.
- 02/10/2026 : packs en ligne de la bibliothèque (`packs/`, générateur, robot GitHub, mode d'emploi) : Pirates et Espace.
- 02/10/2026 : comportement « Patrouille (va-et-vient) » du moteur (build 1002, pas encore publié) : aide du nœud « Changer
  le comportement », guide « comportements » (paragraphe « Un ennemi qui marche tout seul »). Accueil (9 langues) : carte
  « Mon héros animé et 4 missions » (guide intégré + missions pièces, ennemi, victoire, APK ; 21 cartes), phrase Patrouille
  dans « Comportements prêts à l'emploi », FAQ « Comment apprendre » complétée + question « reprendre une mission »
  (☰ → Missions pas à pas, Passer / ◀ ; 20 questions). Boutons cités = textes du moteur (guide_passer, gp_faire_pour_moi).
- 03/10/2026 : version 0.1.1013 publiée (GitHub, itch.io, test fermé Google Play). PR #42 (Patrouille, missions) fusionnée.
  Accueil (9 langues) : 3 nouvelles cartes « Bibliothèque Yop2D intégrée », « Découvrir l'éditeur », « Choisissez votre
  langue » (24 cartes) ; phrases ajoutées aux FAQ « images, sons et musiques » et « Comment apprendre ». `llms.txt` régénéré.
- 03/10/2026 : nouveau bloc vitrine « Une bibliothèque qui contient tout » (capture `interface_bibliotheque.png` fournie par
  l'utilisateur, 12 blocs, 3e de la liste). Bloc « modèles » corrigé : le moteur ne s'ouvre plus sur l'onglet Modèles au 1er lancement.
- 07/10/2026 : NOUVELLE VERSION (build 1039, normale + AAB ; le 1038 avait un défaut). Site (PR #43) : bloc « À l'école et pour les enfants »
  (clé « ecole » des fichiers accueil, section #school, mode école en 5 étapes, contact Discord = profil
  https://discord.com/users/557189525437153290 + nom zinzin0000 ; formulaire enseignants : FORMULAIRE_ENSEIGNANTS de
  generer_accueil.py, None tant que l'utilisateur n'a pas créé de Google Forms), FAQ 22 questions, 36 modèles, 13 exemples
  (Nexus UI), 26 cartes, 5 packs en ligne (hologramme, effets, avion, monstres, gestes ; sources préparées par
  outils/modeles/preparer_packs_en_ligne.py du moteur), aide des 5 nœuds verts.

- 08/10/2026 : SORTIE « jeux de dialogue » (build final 1045, APK + AAB) : aide et pages `noeuds/` régénérées (146 nœuds :
  Dire une phrase, Poser un choix, Changer le décor, Montrer / cacher un personnage, Terminer l'histoire, Demander un texte,
  Ambiance, Zoomer l'écran, Transition de l'écran) ; accueil (9 langues) : 37 modèles, 14 exemples (Firefly Night dans les
  listes), 2 cartes « Jeux de dialogue (visual novel) » et « Ambiances, zoom et transitions » (28 cartes), FAQ « visual novel
  comme avec Ren'Py ? » (23 questions) ; llms.txt. Pack personnages_vn et exemple Firefly Night publiés (PR #47).
- 09/10/2026 : SORTIE « visual novel complet » (build final 1062, APK + AAB) : écran titre (Continuer, Nouvelle partie,
  Fins et galerie avec photos souvenirs), sauvegarde auto + 5 emplacements, ◀ Retour, ⚙ réglages du joueur, menu ☰ repliable,
  portrait, nœuds « Amitié (cœurs) » et « Si l'amitié… » (149 nœuds), voix lue, réponses en images, 🗺 carte de l'histoire,
  guide intégré « Ma première histoire » (4e guide, cadre jaune aussi dans les fenêtres). Site : aide des nœuds, accueil
  (cartes « Un vrai visual novel, complet » et « Ma première histoire en 5 minutes », 30 cartes ; FAQ Ren'Py complétée),
  Firefly Night v2 (moteur_min 1053), llms.txt.
- 09/10/2026 : 0.1.1062 publiée (PR #50 fusionnée). Comparatif de l'accueil (9 langues) : ligne Ren'Py (5 moteurs), puce
  « histoire à choix sans script » dans « fait pour vous si », Ren'Py = meilleur choix pour un long visual novel sur ordinateur
  (rester humble : Ren'Py est la référence) ; note « octobre 2026 ».
- 10/10/2026 : 8e guide « histoire-choix » (visual novel : Hana tout prête, Dire une phrase, Poser un choix, fins + écran titre,
  amitié, pour aller plus loin) en 9 langues, sitemap, llms.txt. 2e vidéo YouTube (histoires à choix,
  JPe2HYy0XvE, 09/10/2026) : en tête de VIDEOS (accueil, llms.txt) et bloc "video" du guide histoire-choix (9 langues).
- 10/10/2026 : Mastodon https://mastodon.social/@Yop2d (MASTODON de generer_accueil.py) : <link rel="me"> dans l'en-tête,
  bouton dans « Rejoindre la communauté », lien en bas de page (rel="me" = coche verte « site vérifié » sur le profil), sameAs, llms.txt.
- 10/10/2026 : exemple « Crypt key » (15 exemples, moteur_min 1062) fait avec le pack donjon : salle case par case, trappes qui
  s'ouvrent (Répéter + Changer l'image + zone « hole » déplacée), pics, gardien squelette piloté par les nœuds (commandes « aucune »
  + Glisser vers), clé, porte en bois qui s'ouvre (nouvelles images `mur_porte_ouverte_<côté>` du pack). Générateur :
  outils/modeles/generer_exemple_crypte.py du moteur. Accueil (9 langues) : exemple dans la liste, « quinze » partout.
- 10/10/2026 : pack en ligne « cartoon » (garçon et pingouin HD animés, Segel / OpenGameArt, CC0 ; outils/modeles/
  preparer_pack_cartoon.py du moteur). Servira à la vitrine des filtres (exemple « Filters showcase », à publier à la sortie).
- 10/10/2026 : exemple « Filters showcase » (32 filtres d'écran + 19 transitions, moteur_min 1072) ajouté dans exemples/ (16 exemples) :
  les versions plus anciennes du moteur affichent « Mets Yop2D à jour pour y jouer ». Fabriqué par outils/modeles/generer_exemple_filtres.py
  du moteur. Accueil (compteurs « quinze » -> « seize ») et aide des nœuds filtres/transitions : À FAIRE à la prochaine sortie.
- 10/10/2026 (soir) : SORTIE PRÉPARÉE (moteur build 1077, version normale, APK seul, SANS AAB ; à publier : release v0.1.1077 Latest,
  Yop2D.apk, + itch.io). Site (branche ccr-e5a50d19-voomo0, PR à fusionner À LA PUBLICATION) : aide des nœuds 153 (descriptions 9 langues
  de filtre_ecran, arreter_filtre, changer_scene_transition, transition_ecran mis à jour, événement NoeudEventBoutonRetour ajouté à
  EVENEMENTS de generer_aide_noeuds.py ; catégories renumérotées : 10-transitions ... 15-filtres), pages noeuds/, accueil (9 langues :
  33 cartes dont « Filtres d'écran et transitions », « Plein écran sur tous les téléphones », « Le bouton retour du téléphone » ;
  16 exemples avec Filters showcase), llms.txt, exemple Filters showcase (moteur_min 1072).

- 07/11/2026 : SORTIE 1.0.1254 (build normal + AAB, envoyée à Google Play le 07/11, en vérification ; déploiement progressif prévu à 20 %). Cause : message Google « trop de plantages » (Android vitals : 5 utilisateurs seulement, tous sur la 1142 du canal « Tests fermés » ; une seule personne suffit à dépasser le seuil). Correctifs du moteur : boucle de nœuds sans « Attendre » arrêtée après 400 nœuds (au lieu d'un StackOverflowError), sons de la Bibliothèque et musique préparés en arrière-plan (ANR). Site (branche ccr-f7072937-okoblj, PAS de fusion avant que Google ait publié) : aide des nœuds 236 (nœud « Flou de l'objet » décrit en 9 langues, repris du moteur), pages noeuds/, accueil et llms.txt régénérés ; 59 modèles et 31 exemples déjà bons. Brouillon v1.0.1254 créé dans zinzin66/yop2d (jamais publié : AFFICHER_APK reste False).
- 07/11/2026 : analyse « que manque-t-il à Yop2D ? » (lecture du code du moteur) : la liste priorisée (export AAB des jeux, capteurs pencher / secouer, manette, partage de projet, export web, débogage en temps réel) est dans la dernière section de `DEMANDES.md`. La 3D (Star2D) a été jugée non prioritaire.
- 07/11/2026 (suite) : GUIDE « atelier-personnage » (16e/17e de la liste, 9 langues) pour l'ATELIER PERSONNAGE du moteur (Assets → bouton « Personnage » : une seule image → squelette, contours à points, tampon, animations repos / marche / course / saut / attaque / touché ; publié et validé, inclus dans la 1.0.1254 sur Google Play). Source `guides/source/atelier-personnage/<langue>.json`, noms de boutons = ceux de `TextesAtelier.java` du moteur (branche `mise-a-jour-1-0`, la plus à jour : `main` du moteur est VIEUX, ne pas s'y fier). Accueil : carte « Animer un personnage avec une seule image » (65 cartes), llms.txt (liste des outils), sitemap. Aide des nœuds vérifiée : 236 nœuds, à jour avec le moteur. Capture de l'étape 1 (squelette, en anglais) : `guides/img/atelier_squelette.jpg` ; à faire : captures des étapes Contours, Tampon, Animer, Créer.
- 02/12/2026 : PERSAN (fa, droite à gauche) et INDONÉSIEN (id) : 11e et 12e langues de Yop2D Next (PR #14 de Next, fusionnée ; traductions par Claude,
  PAS RELUES). Site : ACCUEIL seulement (`outils/accueil/fa.json`, `id.json` ; pages `fa/`, `id/` ; RTL / PAGES_EN de generer_accueil.py,
  `page_guides()` et `cartes_guides()` renvoient vers l'anglais ; « in » du navigateur = « id » ; sitemap). Guides, nœuds, exemples : en anglais.
  Phrase « bientôt dans Yop2D Next » ajoutée à `langues_interface` des 2 langues (l'appli actuelle n'a pas ces langues).
- 03/12/2026 : LISTE DE SORTIE DE YOP2D NEXT SUR GOOGLE PLAY en tête de `SORTIE.md` (6 étapes : Next prêt, identité de l'appli, test fermé, fiche, déploiement progressif, site ; décisions à prendre). La partie « ancien moteur » de `SORTIE.md` est gardée pour mémoire.

## Moteurs de recherche
- Google Search Console : propriété `https://zinzin66.github.io/Yop2d-web/`, fichiers
  `google74fcdd47f85fa058.html` et `google55621bdcee9caacd.html` (ne pas supprimer).
- Bing : `BingSiteAuth.xml`. Yandex (28/09/2026) : fichier dans le dépôt
  `zinzin66/zinzin66.github.io` (racine de l'adresse, avec `robots.txt` et une
  redirection vers `/Yop2d-web/`). Baidu : inutile tant que le site est sur GitHub
  (GitHub bloque son robot).

## Reste à faire
- FAIT (15/11/2026, demande de l'utilisateur du 09/11) : formulations positives sur le TÉLÉPHONE (« tout fonctionne au doigt, sur téléphone comme sur tablette ; la tablette est simplement plus confortable ») : accueil 10 langues (bloc vitrine « Sur tablette et téléphone » + FAQ « Sur quels appareils »), llms.txt et llms-full.txt (consigne aux IA : ne jamais dire que Yop2D est inadapté au téléphone), README.md de ce dépôt et du dépôt public zinzin66/yop2d. RÈGLE pour tout nouveau texte : ne jamais présenter le téléphone comme une limite.
- **`PROJET_NOVEL_YOPD.md`** (11/12/2026 ; COMMENCÉ le 12/12/2026 : format d'histoire validé, morceau 1 = lecteur d'histoire fait dans YopD (essai 153, validé), morceau 2 = l'image en grand (essai 154, validé ; onglet « Histoire », section « Ce qui a changé en construisant le morceau 2 »), morceau 4 = LA CARTE DE L'HISTOIRE faite le 12/12 AVANT le morceau 3 (essais 155 et 156, validée ; section « Ce qui a changé en construisant le morceau 4 »), morceau 3 = LA SUITE D'IMAGES d'un moment faite le 12/12 (essai 157 ; section « Ce qui a changé en construisant le morceau 3 » ; validée dans l'essai 157 ; morceau 5 = finitions COMMENCÉ le 12/12 : le mode « Écrire » (une ligne par image, section « Morceau 5, première finition »), validé dans l'essai 158 ; puis POUR LE JOUEUR (partie gardée + « Continuer », retour en arrière « ◀ », vitesse du texte « Aa », section « Morceau 5, deuxième finition »), sans APK, à essayer dans l'essai 159 ; puis, toujours sans APK (ON REGROUPE les essais, demande de l'utilisateur) : écran titre, SUCCÈS, CŒURS D'AMITIÉ (section « Morceau 5, suite des finitions ») ; DÉCISION : la bulle reste telle quelle pour l'instant ; reste galerie / voix ; puis 6 = choix Novel au démarrage), projet en ligne `essai_novel` ; état du code : `NOVEL.md` du dépôt yopd) ; 13/12/2026 : ESSAI 160 fabriqué = morceau 6 (« Novel » dans Nouveau projet), menu du joueur (sauvegardes, historique, Auto, volume), outil « Effets » (apparition, couleur, zoom, ambiances, couches) et bouton « Nœuds » d'un moment (les 2 demandes du testeur russophone de la 159) ; PROCHAIN ESSAI = 161 : projet du mode « Novel » de YopD (créer un visual novel comme une bande dessinée : carte de l'histoire, suite d'images, image en grand ; maquette validée par l'utilisateur, plan de construction ; DÉCISION : notre propre format d'histoire, pas inkcpp).
- **`PROJET_BRUITAGES_YOPD.md`** (28/12/2026 ; outil CONSTRUIT et VALIDÉ le même jour, essai 284 de YopD, réuni dans `yopd` ; `BRUITAGES.md` du dépôt yopd ; aide du site faite : TOUT LE PLAN DE L'OUTIL EST FAIT) : plan de l'outil « Bruitages » de YopD, maquette jouable validée par l'utilisateur (`outils/maquette_bruitages_yopd/index.html`) ; à la fin, les autres demandes des testeurs dans l'ordre validé : fenêtre du jeu sur PC (800x600…), thèmes, formats 2D.
- **`PROJET_ANIMATION_YOPD.md`** (23/12/2026 ; morceau 1 « plusieurs images + planche » : essais 236 et 238, retours corrigés ; morceau 2 « faire bouger un objet » par clés CONSTRUIT, essai 241 ; morceau 3 (blocs d'images) et « Retourner l'image » par clé CONSTRUITS, essai 244 ; morceau 4 et retours : essai 248, VALIDÉ par l'utilisateur ; aide du site faite : TOUT LE PLAN EST FAIT, suite dans `ANIMATION.md` du dépôt yopd) : plan de l'outil « Animation » de YopD (plusieurs images + planche à découper, ligne du temps à clés, blocs d'images), maquette https://claude.ai/artifact/VzgRykft9u2uYA277wXUWv validée par l'utilisateur ; YopD joue les mouvements (`MouvementYop.inl`), l'éditeur est `AnimationClesYop.inl`.
- **`PROJET_MODULES_YOPD.md`** (23/12/2026) : YopD plus léger : grand nettoyage des fichiers de démonstration (accord donné, après l'essai 236), page « Modules » (sons et instruments à télécharger ou supprimer) et outil Musique (à décider). À lire et à tenir à jour par tout chat qui reprend ce chantier.
- **`SORTIE_YOPD.md`** (14/12/2026, rien de décidé) : sortir YopD (plus léger, pour les appareils d'entrée de gamme) sur Google Play : piste A = même fiche (projets 100 % compatibles, bilan, copie de sécurité) ou piste B = appli séparée (si la compatibilité, surtout des histoires, est trop compliquée : décision de l'utilisateur). Étape 1 = vérifier que tous les nœuds du Yop2D actuel existent dans YopD. Next et YopD ne peuvent pas prendre tous les deux la fiche actuelle. 15/12/2026 : l'utilisateur vise la piste A si les projets sont compatibles (travail en cours : `COMPATIBILITE_YOP2D.md` du dépôt yopd) ; IDÉE NOTÉE : garder l'ancien Yop2D téléchargeable depuis l'aide, comme solution provisoire sans mise à jour (section « Filet de sécurité » : il faudra un autre nom de paquet).
- **`FICHES_A_FAIRE.md`** (04/12/2026, demande de l'utilisateur) : changements de Yop2D Next qui demandent une fiche d'aide (les changements internes du moteur n'y vont pas). À compléter à chaque changement visible du moteur ; cocher quand la fiche est écrite.
- **`DEFAUTS.md`** (04/12/2026) : liste unique des défauts trouvés en écrivant les fiches ou signalés par des utilisateurs (D1…D87, site / aides / Next, priorités ★). L'utilisateur dit « corrige D12 » : corriger, cocher la case avec la date, et mettre à jour la fiche d'aide qui en parle.
- **Deux fichiers à la racine du dépôt à lire en premier** : `SORTIE.md` (liste unique des gestes à faire le jour de la publication de la prochaine version du moteur : générateurs, compteurs, exemples, Android 8+, PostHog, décisions) et `DEMANDES.md` (demandes des utilisateurs : ouvertes, en cours, faites ; modèle Pong, notes dans la scène, jeu de combat, règles pour « Vérifier mon jeu »…). Ils remplacent la liste « à la sortie » éparpillée plus bas.
- EN ATTENTE (09/10/2026) : réponse d'un joueur sur des objets « pas collés aux bords de l'écran » (bandes noires quand
  l'écran est plus allongé que le jeu). Détails et solutions proposées dans le CLAUDE.md du moteur (« À corriger »).
  Si une solution est construite : mettre à jour l'accueil (carte ou FAQ) à la sortie.
- Sécurité (29/09/2026) : le dépôt du moteur était PUBLIC (code et builds visibles par tous). Il est
  maintenant privé et renommé `yop2d-moteur` ; licence « tous droits réservés » ajoutée ; nouveau
  dépôt public `yop2d` pour les téléchargements (release v0.1.921). Chaque nouvelle version publique :
  Release dans `zinzin66/yop2d` avec un fichier nommé exactement `Yop2D.apk`, tag `v0.1.<build>`.
- FAIT le 30/09/2026 (voir « Pages ») : exemples téléchargeables depuis le site. Plan d'origine : Dossier `exemples/`
  (zip + vignettes) + `exemples/exemples.json` (nom et description en 9 langues, taille, version minimale
  du moteur) ; le moteur lit la liste au démarrage, garde 1 ou 2 exemples intégrés pour le hors-ligne,
  télécharge les autres à la demande et les garde. Page « Exemples » sur le site (référencement).
- Référencement (objectif : faire connaître Yop2D partout, y compris Russie et
  Chine) : aide pour les messages de forums et vidéos. itch.io :
  https://yop2d-dev.itch.io/yop2d-no-code-game-engine
- Ajouter les 3 captures manquantes de l'accueil (voir « Pages »).
- Faire tester les étapes des guides sur tablette (projets zip de test, voir
  `Doc/MEMO_NOEUDS.md` du moteur : bouton `{ }` du Blueprint et import de zip).
- Idées de guides suivants : caméra qui suit, sons et musique, animations,
  ennemi qui poursuit, tirer, apparitions d'ennemis, dialogue, clé et porte.
- Version 0.1.921 publiée par l'utilisateur sur GitHub et itch.io (29/09/2026) : effets, nouveaux
  nœuds et 5 exemples disponibles pour tous ; on peut en faire la promotion. Captures à faire par
  l'utilisateur (vitrine des effets, Neon jump) pour l'accueil et les vidéos.
- 08/10/2026 : JEUX DE DIALOGUE dans le moteur (« visual novel », build de test 1042) : 5 nouveaux nœuds (Dire une phrase,
  Poser un choix, Changer le décor, Montrer / cacher un personnage, Terminer l'histoire), fiches Personnage, Style des
  dialogues, Hana (IAMST, CC0) et 3 décors aquarelle (Clifton Lambert, CC0) intégrés, modèle « Histoire à choix ». Exemple « Firefly Night » (Pen, Angie, Iris : pack en ligne personnages_vn = DoubleFree CC0, sans les images d’Angie blessée ; ne pas mélanger avec Hana, autre style).
  Descriptions des 5 nœuds écrites en 9 langues dans aide/source/descriptions/. À LA SORTIE : relancer
  generer_aide_noeuds.py + generer_pages_noeuds.py + generer_accueil.py (llms.txt), carte « Jeux de dialogue » sur l'accueil,
  pack en ligne des personnages de Breezy (FAIT : packs/personnages_breezy, CC0, ne pas servir à entraîner des IA). Licences : Rachel Chen et Potat0Master
  interdisent la redistribution (pas dans nos packs).
- 10/10/2026 : 3e vidéo YouTube (filtres d'écran et transitions, szUu6p-jNmY) : en tête de VIDEOS (accueil 9 langues, llms.txt).
- 11/10/2026 (soir) : descriptions des 3 nouveaux nœuds de dialogue (animer_personnage, mode_roman, scene_rejouable) écrites en 9 langues dans aide/source/descriptions (PAS ENCORE régénérées : à la sortie du moteur, lancer generer_aide_noeuds.py puis generer_pages_noeuds.py puis generer_accueil.py ; ajouter à l'accueil les cartes « Animer les personnages », « Galerie, scènes à rejouer et musiques », « Mode roman »).
- 11/10/2026 (nuit) : SORTIE PRÉPARÉE (moteur build 1088, version normale, APK seul, SANS AAB ; à publier : release v0.1.1088 Latest, Yop2D.apk, + itch.io). Site (branche ccr-e5a50d19-voomo0, PR à fusionner À LA PUBLICATION) : aide des nœuds 156 (Animer un personnage, Mode roman, Scène à rejouer), pages noeuds/, accueil (9 langues : 38 cartes dont « Animer les personnages », « Galerie, scènes à rejouer et musiques », « Mode roman » ; carte et FAQ prefab : un prefab ajouté devient sa propre scène + éléments d'interface ; FAQ visual novel complétée), guide « prefabs » réécrit (scène à part, éléments d'interface), llms.txt, 4 nouveaux prefabs d'interface déjà en ligne (PR #67). Dans le moteur : prefab = vraie scène liée, liste des Scènes avec prefabs décalés dessous, mouvement de celui qui parle réglable (durée + allure), bouton « Prefabs à télécharger » retiré de la fenêtre des assets.


- 14/10/2026 (soir) : SORTIE PRÉPARÉE (moteur : build de test 1098 validé par les testeurs avant sortie ; à publier : release Latest + itch.io + éventuellement AAB). Site (PR à fusionner À LA PUBLICATION) : aide des nœuds 158 (missile_guide, detruire_apres décrits en 9 langues), pages noeuds/, exemple « Space 1 » (exemples/space_1-1.zip, vertical, moteur_min 1098 : mettre le numéro du build de sortie si les missiles guidés ont changé), accueil (9 langues : 17 exemples, 4 nouvelles cartes « Jeux en portrait », « Missiles guidés et explosions », « Dialogues entièrement personnalisables », « Compteur de FPS et temps » = 42 cartes), llms.txt. Formules fps et delta : citées dans la carte, pas de page d'aide à part (elles sont dans la liste « Temps et jeu » du moteur).

- 15/10/2026 (soir) : SORTIE PRÉPARÉE (suite, moteur : build de test 1104+ ; PR #72 à fusionner À LA PUBLICATION). Space 1 RETIRÉ de la sortie (l'utilisateur veut encore améliorer le sol et placer des décors ; zip gardé chez lui, à remettre dans exemples/ + source.json quand il sera fini). Exemple « Hana a une question urgente » AJOUTÉ (hana_question-1.zip, 9 langues, 104 nœuds, moteur_min 1072, généré par outils/modeles/generer_exemple_hana.py du moteur ; pas testé sur tablette par l'utilisateur) : toujours 17 exemples. Accueil (9 langues) : 39 modèles (au lieu de 37), 5 nouvelles cartes (icône du jeu, jeux dans la langue du joueur, éditeur de tuiles, boutons et écrans de dialogue stylables, MP3 converti en OGG) = 47 cartes, FAQ « Comment changer l'icône ? » (25 questions). Aide des nœuds inchangée (158). Remarque de l'utilisateur : l'onglet Exemples est peu regardé par les nouveaux utilisateurs ; il trouve les dialogues (Afficher un dialogue / texte) plus puissants que les visuels pour l'instant.
- 16/10/2026 : accueil (9 langues) : 3 nouvelles cartes « Enregistrement automatique », « Changer de scène sans quitter le Blueprint », « Une zone caméra bien visible » (50 cartes). Aide des nœuds inchangée (158), 39 modèles confirmés (40 dossiers publics moins les guides).
- 16/10/2026 : PACK EN LIGNE « ruines » (packs/ruines, Quaternius « Ultimate Modular Ruins », CC0, 213 images, ~600 Ko ; fabriqué par outils/iso/preparer_pack_ruines.py du moteur à partir des .obj fournis par l'utilisateur) : VUE ISOMÉTRIQUE 2:1, case = losange 128 x 64 px (voisine = +64/+32 ou -64/+32), cadres communs par famille et ancre dans packs/ruines/cadres.json, mode d'emploi dans Licence.txt. Dossiers : Sols, Murs (4 côtés : haut_droite, bas_droite, bas_gauche, haut_gauche), Courbes (4 coins arrondis), Arches (2 cases), Objets, Decors. Le robot packs.yml fabrique le zip après fusion sur main. À faire ensuite : exemple jouable de labyrinthe (lampe torche + compteur) et, peut-être, zone de contact à plusieurs points dans le moteur.
- 16/10/2026 : exemple « Ruins maze » (labyrinthe de ruines iso, lampe torche, moteur_min 1077) ajouté dans exemples/ : 18 exemples (accueil 9 langues : « dix-huit » + phrase, llms.txt) ; validé par l'utilisateur sur tablette (2e version). Pack « ruines » + exemple à publier avec la sortie (PR #72).
- 16/10/2026 : « Ruins maze » v2 (ruins_maze-2.zip, moteur_min 1108) : les ~674 petits murs invisibles sont remplacés par 4 ZONES À PLUSIEURS POINTS (1 enclos « interdit de sortir » de 213 points autour du sol + 3 îlots « interdit d'entrer »), fabriquées par generer_exemple_ruines.py du moteur (contour suivi sur les cases). Les anciens moteurs (< build avec ZonePolygone) verraient un rectangle géant : d'où moteur_min. METTRE le numéro du build de SORTIE dans moteur_min si différent de 1108. À publier avec la sortie (PR #72).
- 16/10/2026 (soir) : exemple « Space 1 » (exemples/space_1-1.zip, vertical 1080 x 1920, moteur_min 1108 : mettre le build de SORTIE si différent) : shoot'em up vertical dessiné en croquis par l'utilisateur (zip validé « impeccable ») + corrections de Claude (chiffres seuls, bonus logo1 qui donne des vies, missiles plus longs, sons et musique Yop2D, écran de départ, meilleur score de la session, mention « Fait avec Yop2D », textes en 9 langues). Vignette composée (exemples/space_1.png). 19 exemples (accueil 9 langues : « dix-neuf » + phrase Space 1, llms.txt). À publier avec la sortie (PR #72).

- 17/10/2026 : SORTIE PRÉPARÉE (build normal à lancer, APK seul sauf demande contraire ; release v0.1.<build> Latest + itch.io ; PR #72 à fusionner À LA PUBLICATION). Contient tout depuis la 1089 : zones à plusieurs points, 7 nouveaux modèles (46 au total), Space 1 + Ruins maze v2 (moteur_min 1108), écran titre qui revient à la fin, mode roman lisible, correctifs Aptabase (guides Android 8/9, mémoire du bouton { }), capteurs gel / alertes / export APK, accueil avec logos et fenêtre Réglages de Yop2D. Site : accueil 46 modèles + carte « Zones libres » (51 cartes, 9 langues), compteur shields.io retiré, confidentialité mise à jour.
- 17/10/2026 : GUIDE « musique » (10e guide, 9 langues, outils/traduire_guides.py) pour l'outil « Créer une musique » du moteur (bouton « Musique » de la fenêtre des Assets, Android 10+, PAS ENCORE PUBLIÉ : le moteur est en test). Accueil (9 langues) : carte « Créer sa propre musique » (52 cartes) + question FAQ « Comment créer ma propre musique ? » (26 questions), llms.txt, sitemap. À FUSIONNER SEULEMENT À LA SORTIE du moteur qui contient l'outil. Les noms de boutons sont écrits en clair dans chaque langue (viennent de TextesMusique.java du moteur).
- 17/10/2026 (suite) : accueil (9 langues) : 47 modèles (nouveau modèle « Créer ta musique » du moteur, catégorie « Images et sons »), llms.txt régénéré. Même règle : à fusionner à la sortie du moteur qui contient l'outil Musique.
- 18/10/2026 (soir) : guide « musique » mis à jour (9 langues : pose au toucher, défilement au glissement, petite fenêtre du bloc avec volume / modifier / enlever, appui long = déplacer, volume de piste, repère de départ) ; accueil (9 langues) : 2 nouvelles cartes « Vérifier mon jeu » et « Options du jeu exporté » (54 cartes) ; pages et llms.txt régénérés. Sur la branche claude/discord-yop2d-config-ox8qgh (PAS de PR : à fusionner À LA SORTIE de la version qui suit la 0.1.1121 ; test fermé Google Play commencé le 16/10/2026, 12 testeurs).
- 18/10/2026 (nuit) : PR #74 fusionnée (guide musique mis à jour, cartes « Vérifier mon jeu » / « Options du jeu exporté », llms.txt avec la liste de ce que l'éditeur contient déjà + résumé honnête de la maturité : les IA conseillaient « petite appli bêta, prends GDevelop » et ignoraient annuler/refaire). FAQ « Qu'est-ce que Yop2D sait faire aujourd'hui ? » (27 questions, 9 langues) : même but. Le mot « bêta » n'est écrit nulle part sur le site : ne pas l'ajouter, dire les limites en faits (Android et 2D seulement, un développeur, pas d'AAB pour les jeux des utilisateurs).
- 18/10/2026 (nuit) : AFFICHER_APK = False dans generer_accueil.py : le bouton « Télécharger l'APK » et la note d'installation (Play Protect) sont CACHÉS de l'accueil (9 langues) ; « Test Google Play » passe en premier, puis itch.io. Remettre True pour les montrer. Le lien APK reste dans llms.txt et le moteur cherche toujours ses mises à jour dans les Releases de zinzin66/yop2d. L'AAB de la 1129 est envoyé sur le test fermé Google Play.
- 18/10/2026 (nuit) : llms.txt n'a plus le lien « Latest APK » tant que AFFICHER_APK = False (les IA envoient vers le test Google Play ou itch.io). À revoir quand le moteur sera public sur Google Play (décision de l'utilisateur).
- 22/10/2026 (nuit) : PRÉPARATION DE LA SORTIE (branche claude/discord-yop2d-config-ox8qgh, PR #82, à fusionner À LA PUBLICATION ; le moteur est GELÉ pour le test fermé Google Play jusqu'au ~30/10) : aide des nœuds 166 (Sauvegarder / Charger les variables décrits en 9 langues, passage_decor : réglages animation + vitesse), accueil 64 cartes (« Garder le score et la partie ») et 50 modèles (modèle « sauve_score » du moteur), 21 exemples (ajout « Hana et le moustique », moteur_min 1148 : METTRE le build de sortie si les nœuds changent), llms.txt. Il reste à la sortie : version 1.0 déjà dans llms.txt ; décider AFFICHER_APK ; l'utilisateur prépare des images moins pixelisées / plus colorées pour retoucher certains exemples (alors augmenter leur `version` dans outils/exemples/source.json).
- 23/10/2026 : GUIDES DE RÉFÉRENCE « INTERFACE » (idée de l'utilisateur après avoir lu le wiki de GDevelop : « la base, expliquer Yop2D, rien sur comment réaliser un jeu » ; PR #83) : 11e guide `interface-editeur` (le 0/0 de la scène, barre du haut, panneau de gauche, Inspecteur) et 12e `interface-blueprint` (barre du haut du Blueprint + écran des nœuds), 9 langues. Images dans `guides/img/` (icônes découpées dans les captures de l'utilisateur `blueprint_<nom>.png` / `editeur_<nom>.png`, captures numérotées `blueprint_ecran.png`, `editeur_ecran.png`, `editeur_inspecteur.png` = 2 captures portrait assemblées). Nouveaux blocs de `generer_guides.py` : `["icones", [[icône, nom, texte]]]`, `["image", fichier, alt, légende]`, `["legende", [[numéro, texte]]]` ; page sans « etapes » = schéma TechArticle. Les noms du moteur sont écrits tels quels dans les textes (clés de lang_*.json / TextesEditeur.java). Les captures restent en français dans toutes les langues (dit dans la légende). À FAIRE avec de nouvelles captures de l'utilisateur : panneau Ressources / fenêtre de réglage d'un nœud / écran de démarrage / Assets. Si l'interface change (bouton ajouté ou déplacé), refaire l'icône et la phrase correspondantes. Décision : tout reste sur le site (pas de wiki GitHub : 9 langues, référencement, lien depuis le moteur).
- 23/10/2026 (suite) : 2 guides de référence de plus, `interface-demarrage` (écran de démarrage) et `interface-assets` (fenêtre Assets), + section « La fenêtre de réglage d'un nœud » à la fin du guide `interface-blueprint` (captures `demarrage_ecran.png`, `assets_fenetre.png`, `reglage_noeud.png` et icônes `demarrage_*.png` / `assets_*.png` dans `guides/img/`). Ordre des guides : ... musique, interface-demarrage, interface-editeur, interface-assets, interface-blueprint (11 à 14). Reste à documenter : panneau Ressources de l'éditeur (déjà en partie dans interface-editeur), fenêtre ⚙ Comportement, Bibliothèque Yop2D, éditeurs Musique / Bruitage / Mouvement / Planche / Démarrage (chacun a son guide ou carte : musique existe), ☰ Réglages du jeu.
- 23/10/2026 (suite 2) : 3 guides de référence de plus : `interface-bibliotheque` (Bibliothèque Yop2D), `interface-comportement` (fenêtre « Comportement de l'objet » : 8 façons de bouger + réglages ; capture assemblée de 3 captures portrait) et `interface-mouvement` (éditeur de mouvement). Ordre : ... interface-demarrage, interface-editeur, interface-assets, interface-bibliotheque, interface-comportement, interface-mouvement, interface-blueprint (11 à 17). Les textes d'interface viennent des fichiers du moteur (clés comp_*, mv_*, bib_*) : attention, une clé peut exister dans 2 fichiers Textes*.java (mv_titre est aussi dans MissionVictoire : lire TextesMouvement.java en priorité). Reste : Réglages du jeu (☰), éditeurs Bruitage / Planche / Démarrage / Titre / Texte, Musique (guide existant).

- 02/11/2026 : YOP2D EST PUBLIC SUR GOOGLE PLAY (fiche https://play.google.com/store/apps/details?id=com.ludexa.moteur). Accueil (9 langues) : bouton « Télécharger sur Google Play » en 1er (clé "play", constante PLAY de generer_accueil.py), fin du « test fermé » (FAQ, note, pied de page), question FAQ « Où télécharger Yop2D ? » (28 questions), llms.txt (« Official app… » en tête) + schéma SoftwareApplication (installUrl / downloadUrl / sameAs = Play) + balise google-play-app ; testeur.html redirige vers le magasin. AFFICHER_APK reste False. Envoyé à part (branche ccr-bef9e144-play, sans les pages en attente de la sortie du build de référence).
- 05/11/2026 : exemples **Bounce, Flock et Crystal breaker** ajoutés (31 exemples, `moteur_min` 1235 provisoire ; zips renommés `<id>-1.zip`). Le **nombre d'exemples de l'accueil est calculé** (`{nb_exemples}` dans `outils/accueil/<langue>.json`, lu dans `exemples/exemples.json`). Nouveau guide **« Pong »** (9 langues, après « casse-briques » ; noms d'objets du futur modèle Pong : Ball, Player, Bot, WallLeft, WallRight, GoalPlayer, GoalBot, ScorePlayer, ScoreBot ; base du modèle dans `tests/pong-modele.zip`). Guide « Tower defense » préparé sur la branche `sortie-guide-tower-defense` (PR #118 en brouillon, à fusionner à la sortie) ; anciennes PR #87, #89 et #93 fermées (contenu déjà dans `main` ou repris). Création de `DEMANDES.md` et `SORTIE.md`.
- 05/11/2026 : **statistiques** : quota gratuit d'Aptabase dépassé dès le 5 du mois. Décision : passer à **PostHog Cloud UE** (compte créé par l'utilisateur, gratuit, adresse IP non conservée, événements anonymes envoyés en HTTP) dans la prochaine version du moteur ; consignes dans `Doc/STATISTIQUES_POSTHOG.md` du dépôt privé. `confidentialite.html` cite encore Aptabase : à changer le jour de la publication. Décision liée : **abandon d'Android 7** (`minSdk` 26) dans le même build ; le site dira « Android 8+ » à la publication (voir `SORTIE.md`). Mise à jour Google Play prévue avec **déploiement progressif**.
- 05/11/2026 (soir) : SORTIE 1.0.1238 PRÉPARÉE (build normal + AAB, envoyé à Google Play en déploiement progressif ; moteur : PostHog + minSdk 26). Branche `sortie-1238` (PR en brouillon à fusionner QUAND GOOGLE A PUBLIÉ) : aide des nœuds 235 (liste des nouveautés vidée), guide Tower defense, 11 exemples en `moteur_min` 1238, accueil (59 modèles via `NB_MODELES` de `generer_accueil.py` et `{nb_modeles}` dans les 9 fichiers, Android 8+, nombre d'exemples automatique), page confidentialité PostHog, llms.txt. `AFFICHER_APK` et le formulaire enseignants inchangés.

- 08/11/2026 : ARABE (BÊTA) SUR LE SITE, ÉTAPE 1 = ACCUEIL SEULEMENT (branche claude/star2d-3d-demand-59glsv, avec la PR #128 en brouillon : à fusionner À LA SORTIE du moteur qui contient l'arabe). `outils/accueil/ar.json` (353 textes, sens droite-à-gauche : `<html dir="rtl">` + règles CSS `html[dir="rtl"]` dans generer_accueil.py ; RTL / PAGES_EN / langue_pages). Guides, aide, pages des nœuds, exemples : restent en ANGLAIS pour l'arabe (les liens de l'accueil arabe pointent vers `en`) ; llms.txt ne liste pas l'arabe. Textes relus par personne : demander une relecture sur Discord (salon arabe). SUITE POSSIBLE : guides (generer_guides.py, traduire_guides.py), aide des nœuds (aide/source/descriptions/ar.json existe côté moteur : descriptions_noeuds/ar.json), page testeur, confidentialité.
- 08/11/2026 (soir) : ARABE, ÉTAPE 2 = 6 GUIDES DÉBUTANTS (plateforme, deplacer-personnage, sauter, comportements, pieces-score, vie-game-over ; `guides/source/<guide>/ar.json`, pages `guides/ar/`, page « Tous les guides » arabe, `aide/guides/ar/`). generer_guides.py : arabe ajouté sans toucher aux autres scripts (`gen.LANGUES.append("ar")`, RTL, UI / TOUS arabes) ; un lien `(guide:xxx)` vers un guide pas traduit en arabe renvoie vers la version ANGLAISE ; navigation précédent / suivant saute les guides non traduits. DÉCISION de l'utilisateur : À PARTIR DE MAINTENANT, TOUT NOUVEAU GUIDE EST ÉCRIT DANS LES 10 LANGUES (fr, en, es, de, it, pt, ru, zh, ja, ar). Les autres guides existants restent à traduire en arabe seulement si des utilisateurs arabophones le demandent.
- 08/11/2026 (nuit) : RÈGLE « VERSION MINIMALE » (idée de l'utilisateur : « à partir de la version 1264 », pas besoin de modifier le site à la sortie). Voir `SORTIE.md` (section dédiée) : `"depuis": N` dans les sources de guide (bandeau `.depuis`), `aide/source/nouveautes.json` en dictionnaire {nom anglais: build} (ne plus le vider), phrase en fin de carte d'accueil. NOTICE de generer_aide_noeuds.py réécrite en 10 langues. Le nombre de nœuds de l'accueil compte maintenant TOUS les nœuds. Guide « capteurs » : arabe ajouté (10 langues), `depuis` 1262.
- 09/11/2026 : GUIDE « deux-joueurs » (10 langues, `depuis` 1266 = build de test qui contient les PLUSIEURS JOYSTICKS ; modèle « Deux joueurs » du moteur, 64 modèles : NB_MODELES = 64), carte d'accueil « Deux joueurs sur une tablette » (10 langues), sitemap. Premier guide écrit directement dans les 10 langues (règle de l'utilisateur) avec la règle « version minimale ».
- 15/11/2026 : JEU WEB (export HTML du moteur, à partir de la version 1300) : guide « jeu-web » (10 langues, `depuis` 1300, après « deux-joueurs »), carte d'accueil « Votre jeu en jeu web (HTML) », comparatif (« Le jeu fonctionne sur »), limites, « autres moteurs », FAQ 11 / 22 / 27 réécrites (10 langues), llms.txt et llms-full.txt (partage d'un jeu), sitemap, DEMANDES.md. Les phrases « vos jeux fonctionnent seulement sur Android » sont FAUSSES depuis la 1300 : ne plus les écrire. Reste vrai : l'ÉDITEUR n'existe que sur Android ; sons sur iPhone pas vérifiés.
- 16/11/2026 : ARABE, ÉTAPE 3 = AIDE DES NŒUDS. `aide/source/descriptions/ar.json` (rôles = `descriptions_noeuds/ar.json` du moteur, sauf 7 réécrits pour coller
  au site : sauvegarder/charger_variables, lumiere_ambiance/source/eteindre, couleur_equipe, tourner_continu ; 238 exemples traduits par Claude ; formules
  isolées par les caractères invisibles U+2066 … U+2069 pour ne pas être mélangées au texte arabe). `aide/noeuds/ar/`, `noeuds/ar.html` (droite à gauche),
  `aide.html` (menu « العربية », textes `TEXTES.ar`, `dir="rtl"` : l'onglet Guides arabe s'affiche enfin), accueil arabe → `noeuds/ar.html`
  (`langue_noeuds()` de generer_accueil.py), llms.txt, sitemap. `lang_ar.json` n'existe que sur les branches récentes du moteur
  (`claude/engine-html-export-compat-wzk0ms`, PAS sur `mise-a-jour-1-0`). ATTENTION : cette branche contient des nœuds PAS ENCORE PUBLIÉS
  (zone_de_coup, poser_corps, forme_grille, changer_police, supprimer_sauvegarde, si_sauvegarde_existe) et le réglage « Aussi les variables des objets »
  de sauvegarder/charger_variables : pour cette mise à jour, ils ont été retirés d'une COPIE du catalogue (dossier temporaire) afin que l'aide reste
  identique dans les 9 autres langues. À la sortie de ces nœuds : décrire les 6 nœuds dans les 10 fichiers de descriptions, les ajouter à
  nouveautes.json avec leur build, puis lancer les générateurs sur le vrai clone du moteur.
  Reste en anglais pour l'arabe : 18 guides, page Exemples, confidentialité.
- 01/12/2026 : PRÉPARATION DE LA SORTIE DE YOP2D NEXT. Lot 1 = AIDE DES NŒUDS, PUBLIÉE TOUT DE SUITE (décision de l'utilisateur, PR #158) avec le bandeau « Seulement dans Yop2D Next (bientôt disponible) » sur 29 nœuds (liste `next_seulement` de `aide/source/nouveautes.json`, NOTICE_NEXT de generer_aide_noeuds.py ; « [Next version only] » dans llms.txt et llms-full.txt, avec une phrase pour les IA ; ces nœuds ne comptent PAS dans {nb_noeuds} de l'accueil) : VIDER `next_seulement` le jour de la sortie de Next et relancer les générateurs. Accueil / FAQ / llms.txt / sitemap : PR séparée en BROUILLON, à fusionner à la sortie. Commandes : `python3 outils/importer_noeuds_next.py <clone yop2d-next>` (ajoute aux descriptions du site celles de Next qui manquent + écrit `aide/source/noeuds_next.json` = nœuds et événements propres à Next lus dans `_noeuds_next()` de noeuds_yop2d.gd, traduits avec `donnees/textes/` de Next), puis `generer_aide_noeuds.py <clone yop2d-next>` (lit `donnees/yop2d/` de Next) et `generer_pages_noeuds.py` : 267 nœuds (238 + 12 repris du moteur + 11 propres à Next : 3D, vidéo, interface + 6 événements). Ne JAMAIS écrire « Godot » dans un texte visible (règle de Next). Liste des nouveautés à documenter : faite le 01/12 (3D, outils, nœuds, exports AAB / HTML, textes devenus faux). Reste : accueil / FAQ / llms.txt / sitemap.
- 01/12/2026 : FICHES « COMMENT FAIRE » POUR YOP2D NEXT (idée de l'utilisateur : une IA disait que rien n'expliquait le curseur). Sources `guides/source/faire-*/<langue>.json` (`"next": true` = bandeau « Pour Yop2D Next »), écrites par `outils/fiches_next/construire.py` (textes 10 langues dans `textes.py`, noms exacts de Next lus par Godot dans des fichiers /tmp : à refaire pour une nouvelle fiche) puis `generer_guides.py <clone du moteur avec lang_ar>`. Page de recherche `guides/comment-faire.html` (+ `<langue>/`) : `python3 outils/generer_comment_faire.py` (thèmes, icônes, résumés, mots proches, fiches « Bientôt » dans FICHES / BIENTOT). Recettes complètes en anglais dans llms-full.txt (section « How-to recipes »). 7 fiches (02/12) : curseur, score, changer de scène, interrupteur, menu pause (HUD obligatoire : la scène ne réagit plus en pause), barre de vie (« Recommencer la scène » NE remet PAS les variables du jeu : Modifier Variable avant), minuteur ; 4 dernières par `outils/fiches_next/construire2.py` (textes2.py). Recettes vérifiées dans Next par un test Godot (/tmp, pas gardé).
- 02/12/2026 : 9 FICHES DE PLUS (16 en tout) par `outils/fiches_next/construire3.py` (textes3.py ; noms lus dans /tmp/claude-0/noms_next7.json et noms_next8.json) : caméra qui suit, animation selon le mouvement, sauter avec un bouton (thème Personnage), allers-retours (Patrouille), poursuite, tirer (thème Ennemis), bruitage au contact, musique en boucle (Sons), garder le score (Sauvegarde : sauvegarder / charger les variables). 4 thèmes ajoutés à generer_comment_faire.py. Fiches sans nœud (comportement seul) : le bloc « Les nœuds » dit « pas besoin de nœud ».
- 02/12/2026 (suite) : 25 FICHES DE PLUS (41 en tout) par `outils/fiches_next/construire4.py` : textes fr/en dans `textes4.py`, autres langues dans `textes4_<langue>.py` (traduits par des assistants, chargés automatiquement) ; noms lus dans /tmp/claude-0/noms_next9.json et noms_next10.json. Gagner, perdre, 3 vies, niveau suivant, apparitions, flèches, rester dans l'écran, vue de dessus, clé et porte, glisser au doigt, plateforme mobile, chute, cacher / montrer, faire parler, question à 2 réponses, langues, écran titre, transition, réglages, explosion, tremblement, nuit et lampe, APK, jeu web, icône. 4 thèmes de plus (Objets, Dialogues, Effets, Partager son jeu). Vérifiées par test Godot : gagner, clé / porte, vies, apparitions (le réglage du tag de « Si objet touche Tag » s'appelle « Tag », sans préfixe). PIÈGE : `git checkout -B … origin/main` sans `git fetch` avant = branche remise sur un vieux main.
- 02/12/2026 (suite 2) : 2 PAGES D'AIDE en 10 langues : `glossaire` (« Les mots de Yop2D » : 23 mots en 4 parties) et `depannage` (« Mon jeu ne marche pas » : 10 problèmes fréquents et leur solution), par `outils/fiches_next/construire5.py` (textes5.py + textes5_<langue>.py). Bandeau Next ; liens en haut de la page « Comment faire ? » (AIDES de generer_comment_faire.py). Nouveau problème fréquent vu sur Discord = une entrée de plus dans « pb ».
- 03/12/2026 : FICHE « faire-hauteur-saut » (« Comment changer la hauteur de saut ? », 10 langues ; demande Discord du 02/12 : réglage introuvable) par `outils/fiches_next/construire6.py` (autonome : noms de Next écrits dedans) : 2D = ⚙ Comportement de l'objet → Hauteur de saut (+ Valeur exacte 5-35), 3D = Inspecteur « Force du saut » (0-40), en jeu = Changer le comportement. EN FIN de GUIDES (sinon tous les aide/guides/*.json sont renumérotés), FICHES de generer_comment_faire.py (thème perso), sitemap, llms-full.txt (recette). generer_guides.py lancé avec un clone du moteur à la branche `claude/engine-html-export-compat-wzk0ms` (lang_ar).
- 04/12/2026 : FICHE « faire-tableau-produits » (« Comment faire une liste de produits (tableau de données) ? », 10 langues ; demande Discord : jeu de
  simulation, « creating arrays and show the values into objects ») par `outils/fiches_next/construire7.py` (autonome, noms de Next écrits dedans) :
  tableau Produits (Objet → Outils → Tableaux de données), modèles Carte (tag produit) + texte Prix hors de l'écran, Au Démarrage → Pour chaque
  ligne du tableau → Créer un objet → Donner les valeurs d'une ligne (Ligne =ligne_tableau) → Créer un objet → Modifier Texte =tableau(...),
  stock : Au Clic sur Objet # produit → Ajouter à Variable (variable du jeu « stock » créée avec Nouvelle variable…, l'objet impliqué). Recette
  jouée dans Next (test Godot temporaire). Nouveau thème « donnees » (📊 Données) dans generer_comment_faire.py ; fin de GUIDES ; sitemap ;
  llms-full.txt. 2 remarques notées dans A_FAIRE.md de Next (noms de copies identiques, colonnes absentes du choix de variable).
- 04/12/2026 : PROPOSITION_FICHES.md (275 fiches proposées, inventaire, défauts vus dans Next ; l'utilisateur : « il faut tout faire, commence par le plus pertinent »).
  LOT 1 FAIT par `outils/fiches_next/construire8.py` (textes8.py fr/en + textes8_<langue>.py ; `{N:texte français}` = nom exact de Next lu
  AUTOMATIQUEMENT dans donnees/textes/<langue>.json de Next et dans aide/noeuds/<langue>/ du site ; un nom inconnu arrête le script ;
  « Blueprint » gardé tel quel) : pages `ou-trouver` (« Où trouver… ? », 13 questions) et `differences` (« Quelle différence entre… ? »,
  4 comparaisons), 5 problèmes de plus dans `depannage` (ajoutés à la fin par construire8, sans toucher textes5), fiches
  faire-plusieurs-objets, faire-variable, faire-sur-quoi, faire-choisir-comportement. generer_comment_faire.py : liens du haut 🔎 / ⚖
  (`plus_aides`). generer_llms_full.py : listes « ul » des fiches recopiées + section « Questions and answers (Yop2D Next) ».
  generer_guides.py se lance avec un clone du moteur à la branche `claude/engine-html-export-compat-wzk0ms` (sparse : app/src/main/assets suffit).
  Suite : lots 2 et 3 de PROPOSITION_FICHES.md (partie « 0. Suivi » tenue à jour).
- 04/12/2026 (suite) : LOTS 2 ET 3 = TOUT LE RESTE de PROPOSITION_FICHES.md (demande de l'utilisateur : « fais toutes les fiches », fusion
  faite par Claude). 16 pages `questions-<thème>` (interface, blueprint, objets, comportement, personnage, ennemis, variables, scenes, sons,
  images, effets, physique, 3d, histoires, puzzles, export : ~230 questions) + 17 problèmes dans `depannage` + 11 comparaisons dans
  `differences`, 10 langues. Textes : `outils/fiches_next/questions/<page>.py` (fr, en) et `<page>_<langue>.py` ; consignes d'écriture et
  de traduction : `questions/CONSIGNES.md` ; vérificateur `verif_questions.py <page> [langue]` ; noms de Next : `noms_next.py`.
  Fabriquer : `construire8.py` PUIS `construire9.py` (il ajoute ses titres à depannage / differences après ceux de construire8), puis
  generer_guides.py, generer_comment_faire.py, generer_llms_full.py, generer_accueil.py. Nouveauté de generer_guides.py : `["h2", titre, identifiant]`
  = ancre `#identifiant`. Page « Comment faire ? » : cartes des pages de questions (PAGES_Q) + CHAQUE question en carte cachée, visible
  dès qu'on cherche un mot ou qu'on touche un thème ; 5 thèmes ajoutés (Nœuds, Images, Physique, 3D, Puzzles). Défauts de Next vus en
  vérifiant : fin de PROPOSITION_FICHES.md.
- 06/12/2026 : FICHE « faire-bord-a-bord » (« Comment coller deux images bord à bord ? », 10 langues ; demande Discord : deux morceaux de route
  posés au doigt se chevauchaient, l'un étiré, l'utilisateur croyait à un bug) par `outils/fiches_next/construire10.py` (autonome, noms par
  `{N:…}` / noms_next.py) : même Taille (ou Choisir → Dupliquer), Position = coin haut gauche donc X2 = X1 + largeur, ou Vue → Grille aimantée
  (largeur multiple de la Taille de la grille), dépannage (image étirée, Devant / derrière (Z), chaîne Garder les proportions). Thème « objets ».
  RÈGLE : une nouvelle fiche se met TOUT À LA FIN de GUIDES, APRÈS `+ PAGES_QUESTIONS` (sinon tous les aide/guides/*.json sont renumérotés).
