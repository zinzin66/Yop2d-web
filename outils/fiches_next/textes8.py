# Textes du lot 1 (04/12/2026), voir construire8.py. {N:texte français} = nom exact de Next (remplacé par le script).
# Autres langues : textes8_<langue>.py (T8 = {...} même forme ; garder les {N:...} tels quels, traduire le reste).
import importlib, os
T8 = {}
T8["fr"] = {
 "ou-trouver": {
  "titre_page": "Où trouver… ? Les boutons et menus de Yop2D Next | Yop2D Next",
  "description": "Où est le bouton Jouer, le Blueprint, la langue, les outils, les réglages du jeu, les nœuds de sauvegarde… Les boutons et menus de Yop2D Next, un par un.",
  "h1": "Où trouver… ? Les boutons de Yop2D",
  "carte": ["Où trouver… ?", "Le bouton Jouer, la langue, les outils, les réglages…"],
  "blocs": [
   ["p", "Tu cherches un bouton ou un menu ? Voici où se trouve chaque chose dans Yop2D Next. Les noms en **gras** sont ceux que tu vois à l'écran."],
   ["tip", "Un mot que tu ne comprends pas ? Voir [Les mots de Yop2D](guide:glossaire)."],
   ["h2", "Où est le bouton pour jouer à mon jeu ?"],
   ["bloc", [["ul", [
    "En haut de l'éditeur de la scène, au bout de la barre : **{N:Jouer}**, à côté de **{N:Blueprint}** et **{N:Menu}**. Le **{N:Blueprint}** a aussi son bouton **{N:Jouer}**.",
    "Pour arrêter la partie : le bouton rond **■**, en haut à droite de l'écran.",
    "**{N:Jouer}** lance la scène **ouverte** dans l'éditeur, pour l'essayer. Le jeu créé (APK, jeu web) commence, lui, par la **{N:Scène de départ du jeu}**."]]]],
   ["h2", "Où changer la langue de Yop2D ?"],
   ["bloc", [["ul", [
    "Sur l'accueil, en haut : le bouton en forme de **globe** 🌐. Yop2D existe en 12 langues.",
    "Au tout premier lancement, Yop2D propose la langue de ton téléphone.",
    "La langue de **ton jeu**, pour tes joueurs, c'est autre chose : voir [Écrire un texte en plusieurs langues](guide:faire-langues)."]]]],
   ["h2", "Où est le Blueprint (les nœuds) ?"],
   ["bloc", [["ul", [
    "Bouton **{N:Blueprint}** en haut de l'éditeur de la scène. Chaque scène a son propre Blueprint.",
    "Dans le Blueprint, la liste des nœuds s'ouvre avec la **flèche en haut à gauche**. Touche un nœud de la liste : il se pose au milieu.",
    "Pour revenir à la scène : bouton **{N:Scène}**."]]]],
   ["h2", "Comment ajouter un objet dans la scène ?"],
   ["bloc", [["ul", [
    "Bouton **{N:Ajouter}** (icône **+**) en haut de l'éditeur.",
    "Choisis une catégorie : **{N:Formes de base}**, **{N:Textes}**, **{N:Interactifs}**, **{N:Interface (HUD)}**, **{N:Éléments d'interface}**, **{N:Effets}**, **{N:Décors}**, **{N:Prefabs}**, **{N:Fichiers}**, **{N:Outils}**. Dans une scène 3D, il y a aussi **{N:Formes 3D}**, **{N:Modèles 3D}** et **{N:Lumières}** (terrain, eau, voiture, lampes…).",
    "Tu peux aussi écrire un mot dans la recherche (bouton, joystick, texte…). Touche l'objet, puis **{N:Ajouter}**.",
    "Les derniers objets ajoutés sont dans **{N:Récents}**. Touche ☆ pour mettre un objet dans **{N:Favoris}**."]]]],
   ["h2", "Où sont les outils (musique, bruitages, tableaux, animations…) ?"],
   ["bloc", [["ul", [
    "Bouton **{N:Ajouter}** → catégorie **{N:Outils}** : **{N:Animations}**, **{N:Créer une musique}**, **{N:Créer un bruitage}**, **{N:Tableaux de données}**, **{N:Retoucher une image}**, **{N:Découper une planche}**, **{N:Créer un mouvement}**, **{N:Créer un parcours}**, **{N:Créer un corps}**, **{N:Textes et dialogues}**, **{N:Journal}**…",
    "Pour importer tes images et tes sons : catégorie **{N:Fichiers}** (**{N:Importer des images}**, **{N:Sons et musiques}**, **{N:Bibliothèque Yop2D Next}**)."]]]],
   ["h2", "Où sont les réglages du jeu, « Créer le jeu » et « Partager » ?"],
   ["bloc", [["ul", [
    "Bouton **{N:Menu}** en haut de l'éditeur : **{N:Réglages du jeu}** (portrait ou paysage, icône, qualité de l'image…), **{N:Vérifier mon jeu}**, **{N:Journal}**, **{N:Demander à une IA}**, **{N:Créer le jeu}** (APK, Google Play, jeu web), **{N:Partager le projet (.zip)}**, **{N:Mes projets}**."]]]],
   ["h2", "Où régler la vitesse et le saut de mon personnage ?"],
   ["bloc", [["ul", [
    "**En 2D** : touche le personnage, puis dans l'Inspecteur le bouton **{N:⚙ Comportement de l'objet}** : lignes **{N:Vitesse}** et **{N:Hauteur de saut}**.",
    "**En 3D** : touche le personnage. Dans l'Inspecteur, partie **{N:Comportement}** : **{N:Vitesse (mètres par seconde)}** et **{N:Hauteur de saut}**.",
    "Pendant le jeu : nœud **{N:Changer le comportement}**. Voir aussi [Changer la hauteur de saut](guide:faire-hauteur-saut)."]]]],
   ["h2", "Où sont les nœuds pour sauvegarder la partie ?"],
   ["bloc", [["ul", [
    "Dans la liste des nœuds du **{N:Blueprint}**, catégorie **{N:Variables & Inventaire}** : **{N:Sauvegarder les variables dans un fichier}**, **{N:Charger les variables depuis un fichier}**, **{N:Si une sauvegarde existe}**, **{N:Supprimer une sauvegarde}**.",
    "Ou écris « sauvegarde » dans **{N:Rechercher un nœud…}**.",
    "Mode d'emploi : [Garder le score après avoir fermé le jeu](guide:faire-sauvegarde)."]]]],
   ["h2", "Où sont les variables du jeu ?"],
   ["bloc", [["ul", [
    "Dans le panneau **{N:RESSOURCES}** de l'éditeur, partie **{N:VARIABLES DU JEU}**. **{N:Nouvelle variable}** en crée une.",
    "Tu peux aussi en créer une depuis le réglage d'un nœud (**{N:Ajouter à une variable}**, **{N:Modifier une variable}**…) : **{N:Nouvelle variable…}**.",
    "Mode d'emploi : [Créer et utiliser une variable](guide:faire-variable)."]]]],
   ["h2", "Où retrouver mes projets ?"],
   ["bloc", [["ul", [
    "Accueil → **{N:Mes projets}**. Depuis l'éditeur : **{N:Menu}** → **{N:Mes projets}**.",
    "Ton projet s'enregistre **tout seul** à chaque changement. Le bouton **{N:Enregistrer}** le fait aussi quand tu veux."]]]],
   ["h2", "Où trouver des images, des sons et des musiques tout prêts ?"],
   ["bloc", [["ul", [
    "Accueil → **{N:Bibliothèque}**, ou dans l'éditeur : **{N:Ajouter}** → **{N:Fichiers}** → **{N:Bibliothèque Yop2D Next}**. Tu peux les utiliser librement dans tes jeux."]]]],
   ["h2", "Où trouver l'explication d'un nœud ?"],
   ["bloc", [["ul", [
    "Dans le **{N:Blueprint}** : bouton **{N:Aide}** → **{N:Tous les nœuds expliqués}**.",
    "Dans la liste des nœuds, **{N:Rechercher un nœud…}** cherche aussi dans la description : écris ce que tu veux faire (sauter, son, vie…)."]]]],
   ["h2", "Où sont les exemples, les guides et les modèles ?"],
   ["bloc", [["ul", [
    "Accueil → **{N:Exemples de jeux}** : {N:Des jeux complets à ouvrir et à modifier}.",
    "Accueil → **{N:Apprendre}** : {N:Guides pas à pas, aide des nœuds, vidéos}.",
    "Accueil → **{N:Comment faire ?}** : {N:Sauter, tirer, ramasser, un menu pause : un petit projet par idée}."]]]],
   ["tip", "Tu ne trouves pas ? Regarde aussi les [fiches « Comment faire ? »](comment-faire.html) et [Mon jeu ne marche pas](guide:depannage)."]]},

 "differences": {
  "titre_page": "Quelle différence entre… ? Les nœuds qui se ressemblent | Yop2D Next",
  "description": "Changer de scène ou Scène suivante ? Quand un objet en touche un autre ou Quand un objet touche un tag ? Au clic sur un objet ou Doigt maintenu sur un objet ? Les nœuds de Yop2D Next qui se ressemblent, comparés simplement.",
  "h1": "Quelle différence entre… ?",
  "carte": ["Quelle différence entre… ?", "Les nœuds qui se ressemblent, comparés."],
  "blocs": [
   ["p", "Certains nœuds se ressemblent. Voici à quoi sert chacun, pour choisir le bon du premier coup."],
   ["h2", "Changer de scène, Aller à la scène (par son nom) ou Scène suivante ?"],
   ["bloc", [["ul", [
    "**{N:Changer de scène}** : tu choisis la scène dans une liste. Le plus simple, pour un bouton « Jouer » ou « Menu ».",
    "**{N:Aller à la scène (par son nom)}** : tu **écris** le nom de la scène, ou une formule qui donne ce nom (par exemple un nom gardé dans une variable).",
    "**{N:Scène suivante}** et **{N:Scène précédente}** : la scène juste après (ou juste avant) dans la liste des scènes. Pratique pour enchaîner des niveaux : range-les dans l'ordre.",
    "**{N:Changer de scène avec transition}** : comme **{N:Changer de scène}**, avec un effet (rond, étoile, rideau…).",
    "Ces nœuds terminent la chaîne : ce qui doit se passer ensuite se règle dans **{N:Au démarrage}** de la nouvelle scène."]]]],
   ["h2", "Quand un objet en touche un autre, Quand un objet touche un tag ou Sortie de zone ?"],
   ["bloc", [["ul", [
    "**{N:Quand un objet en touche un autre}** : deux objets précis. Se lance une fois, quand A commence à toucher B. C'est aussi l'événement pour « entrer dans une zone ».",
    "**{N:Quand un objet touche un tag}** : un objet contre **toute une famille** d'objets (toutes les pièces, tous les ennemis). L'objet touché devient **{N:L'objet impliqué (l'objet touché)}** : le nœud suivant peut agir sur lui seul (le détruire, par exemple). Un réglage limite le contact à un côté (haut, bas, gauche, droite).",
    "**{N:Sortie de zone}** : l'inverse : se lance quand A **cesse** de toucher B.",
    "Le plus utilisé : **{N:Quand un objet touche un tag}**, pour les pièces, les ennemis, les pics."]]]],
   ["h2", "Au clic sur un objet, Fin de clic sur un objet, Doigt maintenu sur un objet ou Doigt appuyé ?"],
   ["bloc", [["ul", [
    "**{N:Au clic sur un objet}** : dès que le doigt touche l'objet. Pour un bouton.",
    "**{N:Fin de clic sur un objet}** : quand le doigt se **lève** au-dessus de l'objet.",
    "**{N:Doigt maintenu sur un objet}** : se répète à chaque image **tant que** le doigt reste posé sur l'objet. Pour un bouton qu'on garde appuyé (accélérer, courir).",
    "**{N:Doigt appuyé}** et **{N:Fin de clic}** : pareil, mais **n'importe où** sur l'écran.",
    "Seul l'objet **le plus devant** sous le doigt reçoit le toucher : voir [Mon jeu ne marche pas](guide:depannage)."]]]],
   ["h2", "Petit message, fenêtre d'alerte, Afficher un dialogue ou Dire une phrase ?"],
   ["bloc", [["ul", [
    "**{N:Petit message en bas de l'écran}** : quelques secondes en bas de l'écran (« +1 vie »). Rien à toucher.",
    "**{N:Afficher une fenêtre d'alerte}** : une fenêtre avec un titre, un message et un bouton. Le jeu peut se mettre en pause ; la suite part quand le joueur touche le bouton.",
    "**{N:Afficher un dialogue}** : écrit dans un objet Texte une phrase des textes du jeu, dans la langue du joueur.",
    "**{N:Dire une phrase}** : pour les histoires. Le personnage parle dans une boîte de dialogue, lettre par lettre, avec son émotion ; le joueur touche l'écran pour continuer."]]]],
   ["tip", "Pour le détail de chaque nœud : bouton **{N:Aide}** du **{N:Blueprint}** → **{N:Tous les nœuds expliqués}**."]]},

 "faire-plusieurs-objets": {
  "titre_page": "Comment déplacer plusieurs objets d'un coup ? | Yop2D Next",
  "description": "Dans Yop2D Next : choisir plusieurs objets (cadre au doigt), les déplacer ensemble, les copier, les dupliquer ou les régler tous d'un coup, en 2D et en 3D.",
  "h1": "Comment déplacer plusieurs objets d'un coup ?",
  "carte": ["Déplacer plusieurs objets d'un coup", "Choisir, déplacer, copier un groupe d'objets."],
  "etapes": [["Choisir", "Touche {N:Choisir} en haut de l'éditeur."], ["Les objets", "Trace un cadre au doigt, ou touche les objets un par un."], ["Ensemble", "Glisse l'un d'eux : tout le groupe suit. Puis {N:Terminé}."]],
  "blocs": [
   ["p", "Un mur fait de 20 blocs, une forêt, un décor 3D : au lieu de les déplacer un par un, **choisis-les tous** et déplace-les d'un seul geste."],
   ["besoin", ["une scène 2D ou 3D avec plusieurs objets."]],
   ["h2", "Choisir les objets"],
   ["bloc", [["ol", [
    "Touche **{N:Choisir}** en haut de l'éditeur (à côté de **{N:Vue}**).",
    "Trace un **cadre** avec le doigt : tous les objets dedans sont choisis.",
    "Touche un objet pour l'**ajouter** au choix ; touche-le encore pour le **retirer**.",
    "**{N:Tout}**, dans la barre du bas, choisit tous les objets de la scène."]]]],
   ["h2", "Les déplacer et les modifier"],
   ["bloc", [["ul", [
    "Glisse **un** des objets choisis : **tout le groupe** bouge.",
    "Barre du bas : **{N:Copier}**, **{N:Coller}**, **{N:Dupliquer}**, **{N:Supprimer}**. En 3D, il y a aussi **{N:Glisser}**, **{N:Hauteur}**, **{N:Tourner}**, **{N:Taille}** et **{N:Au sol}**.",
    "Dans l'Inspecteur, la partie **{N:Ensemble}** règle tous les objets d'un coup : les décaler, les tourner, changer leur taille, leur donner le même tag ou la même couleur, les cacher ou les verrouiller.",
    "Quand tu as fini : **{N:Terminé}**."]]]],
   ["h2", "Les nœuds"],
   ["p", "Pas besoin de nœud : tout se fait dans l'éditeur."],
   ["tip", "Pour agir sur tous ces objets pendant le jeu, donne-leur le **même tag** (ligne **{N:Tag (famille d'objets)}**), puis vise ce tag dans les nœuds : voir [À quoi sert « Sur quoi ? »](guide:faire-sur-quoi)."]]},

 "faire-variable": {
  "titre_page": "Comment créer et utiliser une variable ? | Yop2D Next",
  "description": "Dans Yop2D Next, sans code : créer une variable (score, vies, argent, prénom), la changer avec les nœuds, l'afficher à l'écran et la tester.",
  "h1": "Comment créer et utiliser une variable ?",
  "carte": ["Créer et utiliser une variable", "Score, vies, argent : créer, changer, afficher."],
  "etapes": [["Créer", "{N:VARIABLES DU JEU} → {N:Nouvelle variable}."], ["Changer", "{N:Ajouter à une variable} ou {N:Modifier une variable}."], ["Afficher", "{N:Modifier un texte} avec =score."], ["Tester", "{N:Si une variable…}."]],
  "blocs": [
   ["p", "Une **variable**, c'est une boîte avec un nom, qui garde un nombre ou un texte pendant la partie : le score, les vies, l'argent, le prénom du joueur."],
   ["besoin", ["un projet ouvert dans Yop2D Next."]],
   ["h2", "Étape 1 : créer la variable"],
   ["bloc", [["ol", [
    "Dans le panneau **{N:RESSOURCES}**, partie **{N:VARIABLES DU JEU}**, touche **{N:Nouvelle variable}**.",
    "**{N:Nom (sans espace)}** : par exemple **score**. Le nom commence par une lettre, sans espace ni signe.",
    "**{N:Type}** : **{N:Nombre entier}** (score, vies), **{N:Nombre à virgule}** (vitesse, temps), **{N:Texte}** (un prénom), **{N:Oui / Non}** (une porte ouverte ou fermée), **{N:Liste d'inventaire}** (les objets ramassés).",
    "**{N:Valeur de départ}** : par exemple **0** pour le score, **3** pour les vies. Puis **{N:Valider}**."]]]],
   ["tip", "Tu peux aussi créer la variable au moment où tu règles un nœud : **{N:Nouvelle variable…}**, en bas de la liste des variables."],
   ["h2", "Étape 2 : la changer"],
   ["bloc", [["ul", [
    "**{N:Ajouter à une variable}** : ajoute un nombre (1 au score) ou en enlève un (−1 aux vies).",
    "**{N:Modifier une variable}** : met une valeur exacte (vies = 3 au début d'un niveau)."]]]],
   ["h2", "Étape 3 : l'afficher"],
   ["p", "Pose un objet texte, puis utilise **{N:Modifier un texte}** avec `=score`. Le signe **=** est obligatoire : sans lui, le texte affiche le mot « score »."],
   ["h2", "Étape 4 : la tester"],
   ["bloc", [["ul", [
    "**{N:Si une variable…}** : par exemple, si **vies** est plus petit ou égal à 0 → perdu.",
    "**{N:Quand une variable change}** : un événement qui se lance dès que la variable change."]]]],
   ["h2", "Les nœuds"],
   ["p", "Exemple : le héros ramasse une pièce, le score monte de 1 et s'affiche."],
   ["chaine", [["ev", "{N:Quand un objet touche un tag}", "Héros · piece"], ["→"], ["n", "{N:Ajouter à une variable}", "score · 1"], ["→"], ["n", "{N:Modifier un texte}", "TexteScore · =score"]]],
   ["h2", "Essaie"],
   ["p", "Touche **{N:Jouer}** et ramasse des pièces : le nombre monte."],
   ["tip", "« {N:Recommencer la scène} » ne remet **pas** les variables à leur valeur de départ : mets « {N:Modifier une variable} » juste avant (voir [Mon jeu ne marche pas](guide:depannage))."]]},

 "faire-sur-quoi": {
  "titre_page": "À quoi sert « Sur quoi ? » dans le réglage d'un nœud ? | Yop2D Next",
  "description": "Dans Yop2D Next : choisir l'objet sur lequel agit un nœud. Un objet par son nom, l'objet impliqué (l'objet touché), l'objet de l'événement ou tous les objets d'un tag.",
  "h1": "À quoi sert « Sur quoi ? » dans le réglage d'un nœud ?",
  "carte": ["À quoi sert « Sur quoi ? »", "Choisir l'objet visé : son nom, l'objet touché, un tag."],
  "etapes": [["Ouvrir", "Touche le cadre du nœud dans le Blueprint."], ["Sur quoi ?", "Ligne {N:Objet} : choisis l'objet visé."], ["Réglages", "Règle ce que fait le nœud."]],
  "blocs": [
   ["p", "Quand tu touches le cadre d'un nœud dans le **{N:Blueprint}**, une fenêtre s'ouvre en deux parties : **{N:①  Sur quoi ?}** (l'objet sur lequel le nœud agit) et **{N:②  Réglages}** (ce que fait le nœud : vitesse, durée, texte…). Si le nœud n'agit sur aucun objet (par exemple **{N:Attendre}**), il n'y a que les réglages."],
   ["h2", "Les choix de la ligne « Objet »"],
   ["bloc", [["ul", [
    "**Un objet par son nom** : le nœud agit sur cet objet-là, et lui seul.",
    "**{N:L'objet impliqué (l'objet touché)}** : l'objet que l'événement vient de toucher, ou que le joueur vient de toucher du doigt. Exemple : la pièce que le héros ramasse, l'ennemi touché par un tir.",
    "**{N:L'objet de l'événement}** : l'objet choisi dans l'événement lui-même. Dans **{N:Quand un objet touche un tag}**, c'est celui qui touche (souvent le héros).",
    "**{N:L'objet sélectionné (unité choisie)}** : dans un jeu au tour par tour, l'unité que le joueur a choisie.",
    "**{N:Tags (tous les objets de ce tag)}** : « # ennemi » = le nœud agit sur **tous** les objets qui portent ce tag.",
    "Les objets des **autres scènes** (le HUD, par exemple) sont rangés plus bas, par scène."]]]],
   ["p", "Dans un **événement**, la liste ne propose que les noms et les tags : l'objet impliqué n'existe pas encore."],
   ["h2", "Les nœuds"],
   ["p", "Exemple : un seul nœud pour **toutes** les pièces. Grâce à l'objet impliqué, seule la pièce touchée disparaît."],
   ["chaine", [["ev", "{N:Quand un objet touche un tag}", "Héros · piece"], ["→"], ["n", "{N:Détruire un objet}", "{N:L'objet impliqué (l'objet touché)}"], ["→"], ["n", "{N:Ajouter à une variable}", "score · 1"]]],
   ["p", "Certains nœuds ont une deuxième ligne, **{N:Objet B}** : par exemple le modèle à copier, ou la cible à viser."],
   ["h2", "Essaie"],
   ["p", "Pose plusieurs pièces avec le tag **piece**, touche **{N:Jouer}** et ramasse-les : chacune disparaît à son tour."],
   ["tip", "Un tag doit être écrit exactement pareil partout (majuscules, accents, espaces) : voir [Mon jeu ne marche pas](guide:depannage)."]]},

 "faire-choisir-comportement": {
  "titre_page": "Quel comportement choisir pour mon objet ? | Yop2D Next",
  "description": "Dans Yop2D Next : Décor, Sol / mur, Tombe et rebondit, Personnage de plateforme, Patrouille, Personnage vu de dessus… les comportements de l'objet expliqués, en 2D et en 3D.",
  "h1": "Quel comportement choisir pour mon objet ?",
  "carte": ["Quel comportement choisir ?", "Décor, sol, héros, ennemi, ascenseur : le bon choix."],
  "etapes": [["Ouvrir", "Touche l'objet, puis {N:⚙ Comportement de l'objet}."], ["Choisir", "Un seul choix dans {N:① COMMENT IL BOUGE ? (un seul choix)}."], ["Régler", "Vitesse, saut, commandes dans {N:② SES RÉGLAGES}."]],
  "blocs": [
   ["p", "Le **comportement** dit comment un objet bouge tout seul : un mur qui ne bouge pas, un héros qui marche et saute, un ennemi qui fait des allers-retours… Pas besoin de nœud pour ça."],
   ["besoin", ["une scène 2D avec un objet (la 3D est expliquée plus bas)."]],
   ["h2", "Ouvrir la fenêtre"],
   ["p", "Touche l'objet, puis dans l'Inspecteur le bouton **{N:⚙ Comportement de l'objet}**. Partie **{N:① COMMENT IL BOUGE ? (un seul choix)}** :"],
   ["bloc", [["ul", [
    "**{N:Décor}** : {N:Ne bouge pas, ne gêne personne}. Un nuage, un arbre au fond.",
    "**{N:Sol / mur}** : {N:Ne bouge pas, on marche dessus, on s'y cogne}. Le sol, les plateformes, les murs.",
    "**{N:Tombe et rebondit}** : {N:Caisse, ballon, rocher…}",
    "**{N:Personnage de plateforme}** : {N:Marche, saute, grimpe aux échelles (vu de côté)}. Ton héros, dans un jeu de plateforme.",
    "**{N:Patrouille (va-et-vient)}** : {N:Marche tout seul d'un côté puis de l'autre : idéal pour un ennemi}",
    "**{N:Personnage vu de dessus}** : {N:Va dans toutes les directions (aussi en vue iso)}. Le héros d'un jeu vu d'en haut.",
    "**{N:Glissé avec le doigt}** : {N:Le joueur le déplace en le touchant}",
    "**{N:Ascenseur (va et vient)}** : {N:Une plateforme qui bouge toute seule et emporte ce qui est posé dessus}",
    "**{N:Physique réaliste}** : {N:Chute, rebonds, poids, empilements : comme dans la vraie vie}"]]]],
   ["h2", "Les réglages et les cases en plus"],
   ["bloc", [["ul", [
    "**{N:② SES RÉGLAGES}** : selon le choix, **{N:Commandes}** (joystick ou boutons), **{N:Vitesse}**, **{N:Hauteur de saut}**…",
    "**{N:③ IL EST AUSSI… (plusieurs choix)}** : **{N:Une échelle}** ; pour un sol, aussi **{N:Traversable par dessous}** et **{N:Emporte ce qui est posé dessus}**.",
    "**{N:④ ZONE DE CONTACT}** : la partie de l'objet qui se cogne (utile si ton héros reste coincé)."]]]],
   ["h2", "En 3D"],
   ["p", "Touche l'objet. Dans l'Inspecteur, partie **{N:Comportement}**, ligne **{N:Comment il bouge}** : **{N:Décor (solide)}**, **{N:Traversable (pièce à ramasser, zone…)}**, **{N:Personnage à la 3e personne}**, **{N:Ennemi qui patrouille (va-et-vient)}**, **{N:Ennemi qui poursuit le héros}**, **{N:Véhicule (voiture, kart… conduit au joystick)}**, **{N:Objet physique (tombe, roule, rebondit)}**, **{N:Plateforme qui bouge (va-et-vient, ascenseur)}**."],
   ["h2", "Les nœuds"],
   ["p", "Pour changer le comportement **pendant le jeu** (vitesse, saut…) : nœud **{N:Changer le comportement}**."],
   ["tip", "{N:Les nœuds sont prioritaires : si un nœud déplace l'objet (Déplacer, Pousser, Glisser vers, Impulsion, Modifier x / y), il fait ce que le nœud dit, même si le comportement ou l'ascenseur dit autre chose.}"]]},

 "_dep": [
  ["Mon objet ne réagit pas au clic", [
   "Seul l'objet **le plus devant** sous le doigt reçoit le toucher. Un texte, une image, une zone ou un panneau posé par-dessus le prend à sa place : mets ton objet devant (**{N:Mettre devant}**) ou déplace l'autre.",
   "Un objet du **HUD** passe toujours avant ceux de la scène.",
   "Un objet caché (**{N:Visible en jeu}** décoché, ou caché par **{N:Visibilité}**) ne reçoit pas le toucher.",
   "Dans **{N:Au clic sur un objet}**, vérifie l'objet choisi : le bon nom, ou le bon **# tag**.",
   "Un doigt posé sur un joystick ne compte pas comme un clic."]],
  ["Mon personnage ne saute pas", [
   "Il doit avoir le comportement **{N:Personnage de plateforme}** (bouton **{N:⚙ Comportement de l'objet}**).",
   "Il ne saute que **posé sur un sol** : un objet **{N:Sol / mur}**, des tuiles solides…",
   "Si **{N:Bouton pour sauter}** est choisi, seul ce bouton fait sauter. Sinon, on saute en poussant le joystick **vers le haut**.",
   "Si **{N:Commandes}** est sur **{N:Aucune}**, ce sont tes nœuds qui le pilotent : fais-le sauter avec **{N:Impulsion (saut)}**.",
   "En 3D : partie **{N:Comportement}** sur **{N:Personnage à la 3e personne}**, et **{N:Hauteur de saut}** plus grande que 0.",
   "Saut trop petit ? Voir [Changer la hauteur de saut](guide:faire-hauteur-saut)."]],
  ["Mon personnage reste coincé dans les murs ou les coins", [
   "Sa zone de contact est sans doute trop grande (cheveux, épée, vide autour du dessin).",
   "**{N:⚙ Comportement de l'objet}** → **{N:④ ZONE DE CONTACT}** → **{N:Où il se cogne}** : **{N:Sur mesure}**. Réduis **{N:Largeur de la zone}** et **{N:Hauteur de la zone}** pour qu'elles collent au corps.",
   "**{N:Décalage X de la zone}** et **{N:Décalage Y de la zone}** déplacent la zone (par exemple vers les pieds)."]],
  ["Les réglages de la caméra 3D ne changent rien", [
   "La partie **{N:CAMÉRA DU HÉROS}** (**{N:Derrière le héros}**, **{N:Par ses yeux}**, **{N:Vue de dessus}**) ne marche que si la scène a un **héros**.",
   "Touche ton personnage. Dans l'Inspecteur, partie **{N:Comportement}** : **{N:Personnage à la 3e personne}** (ou **{N:Véhicule (voiture, kart… conduit au joystick)}**).",
   "Sans héros, le jeu garde la vue de l'éditeur : place-la, puis **{N:Vue}** → **{N:Utiliser cette vue pour le jeu}**."]],
  ["Un nœud ne fait rien", [
   "Ouvre le **{N:Journal}** (**{N:Menu}** → **{N:Journal}**, ou le bouton **{N:Journal}** pendant la partie) : les problèmes des nœuds y sont écrits, avec l'heure.",
   "Dans le **{N:Blueprint}**, le bouton **{N:Vérifier}** cherche les erreurs fréquentes.",
   "Regarde **{N:①  Sur quoi ?}** : l'objet visé existe-t-il encore ? Un objet renommé ou supprimé n'est plus trouvé.",
   "Le nœud doit être relié, par des fils, à un événement (voir « Il ne se passe rien quand je joue », plus haut)."]],
 ],
 "_dep_scene": "**{N:Jouer}**, dans l'éditeur, lance la scène **ouverte** pour l'essayer. Le jeu créé (APK, jeu web) commence par la scène marquée ★.",
}

T8["en"] = {
 "ou-trouver": {
  "titre_page": "Where is…? Yop2D Next's buttons and menus | Yop2D Next",
  "description": "Where is the Play button, the Blueprint, the language, the tools, the game settings, the save nodes… Yop2D Next's buttons and menus, one by one.",
  "h1": "Where is…? Yop2D's buttons",
  "carte": ["Where is…?", "The Play button, the language, the tools, the settings…"],
  "blocs": [
   ["p", "Looking for a button or a menu? Here is where everything is in Yop2D Next. The names in **bold** are the ones you see on screen."],
   ["tip", "A word you don't understand? See [Yop2D words](guide:glossaire)."],
   ["h2", "Where is the button to play my game?"],
   ["bloc", [["ul", [
    "At the top of the scene editor, at the end of the bar: **{N:Jouer}**, next to **{N:Blueprint}** and **{N:Menu}**. The **{N:Blueprint}** has its own **{N:Jouer}** button too.",
    "To stop playing: the round **■** button, at the top right of the screen.",
    "**{N:Jouer}** starts the scene that is **open** in the editor, to try it. The finished game (APK, web game) starts with the **{N:Scène de départ du jeu}**."]]]],
   ["h2", "Where do I change Yop2D's language?"],
   ["bloc", [["ul", [
    "On the home screen, at the top: the **globe** button 🌐. Yop2D comes in 12 languages.",
    "The very first time you open it, Yop2D offers your phone's language.",
    "The language of **your game**, for your players, is something else: see [Writing a text in several languages](guide:faire-langues)."]]]],
   ["h2", "Where is the Blueprint (the nodes)?"],
   ["bloc", [["ul", [
    "The **{N:Blueprint}** button at the top of the scene editor. Each scene has its own Blueprint.",
    "In the Blueprint, the list of nodes opens with the **arrow at the top left**. Tap a node in the list: it is placed in the middle.",
    "To go back to the scene: the **{N:Scène}** button."]]]],
   ["h2", "How do I add an object to the scene?"],
   ["bloc", [["ul", [
    "The **{N:Ajouter}** button (**+** icon) at the top of the editor.",
    "Pick a category: **{N:Formes de base}**, **{N:Textes}**, **{N:Interactifs}**, **{N:Interface (HUD)}**, **{N:Éléments d'interface}**, **{N:Effets}**, **{N:Décors}**, **{N:Prefabs}**, **{N:Fichiers}**, **{N:Outils}**. In a 3D scene there are also **{N:Formes 3D}**, **{N:Modèles 3D}** and **{N:Lumières}** (terrain, water, car, lamps…).",
    "You can also type a word in the search (button, joystick, text…). Tap the object, then **{N:Ajouter}**.",
    "The last objects you added are in **{N:Récents}**. Tap ☆ to put an object in **{N:Favoris}**."]]]],
   ["h2", "Where are the tools (music, sound effects, tables, animations…)?"],
   ["bloc", [["ul", [
    "The **{N:Ajouter}** button → **{N:Outils}** category: **{N:Animations}**, **{N:Créer une musique}**, **{N:Créer un bruitage}**, **{N:Tableaux de données}**, **{N:Retoucher une image}**, **{N:Découper une planche}**, **{N:Créer un mouvement}**, **{N:Créer un parcours}**, **{N:Créer un corps}**, **{N:Textes et dialogues}**, **{N:Journal}**…",
    "To import your own images and sounds: the **{N:Fichiers}** category (**{N:Importer des images}**, **{N:Sons et musiques}**, **{N:Bibliothèque Yop2D Next}**)."]]]],
   ["h2", "Where are the game settings, “Create the game” and “Share”?"],
   ["bloc", [["ul", [
    "The **{N:Menu}** button at the top of the editor: **{N:Réglages du jeu}** (portrait or landscape, icon, image quality…), **{N:Vérifier mon jeu}**, **{N:Journal}**, **{N:Demander à une IA}**, **{N:Créer le jeu}** (APK, Google Play, web game), **{N:Partager le projet (.zip)}**, **{N:Mes projets}**."]]]],
   ["h2", "Where do I set my character's speed and jump?"],
   ["bloc", [["ul", [
    "**In 2D**: tap the character, then in the Inspector the **{N:⚙ Comportement de l'objet}** button: **{N:Vitesse}** and **{N:Hauteur de saut}** lines.",
    "**In 3D**: tap the character. In the Inspector, **{N:Comportement}** part: **{N:Vitesse (mètres par seconde)}** and **{N:Hauteur de saut}**.",
    "During the game: the **{N:Changer le comportement}** node. See also [Changing the jump height](guide:faire-hauteur-saut)."]]]],
   ["h2", "Where are the nodes to save the game?"],
   ["bloc", [["ul", [
    "In the **{N:Blueprint}**'s list of nodes, **{N:Variables & Inventaire}** category: **{N:Sauvegarder les variables dans un fichier}**, **{N:Charger les variables depuis un fichier}**, **{N:Si une sauvegarde existe}**, **{N:Supprimer une sauvegarde}**.",
    "Or type “save” in **{N:Rechercher un nœud…}**.",
    "How to: [Keeping the score after closing the game](guide:faire-sauvegarde)."]]]],
   ["h2", "Where are the game's variables?"],
   ["bloc", [["ul", [
    "In the editor's **{N:RESSOURCES}** panel, **{N:VARIABLES DU JEU}** part. **{N:Nouvelle variable}** creates one.",
    "You can also create one from a node's settings (**{N:Ajouter à une variable}**, **{N:Modifier une variable}**…): **{N:Nouvelle variable…}**.",
    "How to: [Creating and using a variable](guide:faire-variable)."]]]],
   ["h2", "Where do I find my projects?"],
   ["bloc", [["ul", [
    "Home → **{N:Mes projets}**. From the editor: **{N:Menu}** → **{N:Mes projets}**.",
    "Your project saves **by itself** after every change. The **{N:Enregistrer}** button also saves whenever you want."]]]],
   ["h2", "Where do I find ready-made images, sounds and music?"],
   ["bloc", [["ul", [
    "Home → **{N:Bibliothèque}**, or in the editor: **{N:Ajouter}** → **{N:Fichiers}** → **{N:Bibliothèque Yop2D Next}**. You can use them freely in your games."]]]],
   ["h2", "Where do I find a node's explanation?"],
   ["bloc", [["ul", [
    "In the **{N:Blueprint}**: **{N:Aide}** button → **{N:Tous les nœuds expliqués}**.",
    "In the list of nodes, **{N:Rechercher un nœud…}** also searches the descriptions: type what you want to do (jump, sound, life…)."]]]],
   ["h2", "Where are the examples, the guides and the templates?"],
   ["bloc", [["ul", [
    "Home → **{N:Exemples de jeux}**: {N:Des jeux complets à ouvrir et à modifier}.",
    "Home → **{N:Apprendre}**: {N:Guides pas à pas, aide des nœuds, vidéos}.",
    "Home → **{N:Comment faire ?}**: {N:Sauter, tirer, ramasser, un menu pause : un petit projet par idée}."]]]],
   ["tip", "Can't find it? Also look at the [“How do I…?” recipes](comment-faire.html) and [My game doesn't work](guide:depannage)."]]},

 "differences": {
  "titre_page": "What's the difference between…? Nodes that look alike | Yop2D Next",
  "description": "Change scene or Next scene? When one object touches another or If object touches Tag? On Object Click or Held on Object? Yop2D Next's look-alike nodes, compared simply.",
  "h1": "What's the difference between…?",
  "carte": ["What's the difference between…?", "Nodes that look alike, compared."],
  "blocs": [
   ["p", "Some nodes look alike. Here is what each one is for, so you pick the right one the first time."],
   ["h2", "Change scene, Go to scene (by name) or Next scene?"],
   ["bloc", [["ul", [
    "**{N:Changer de scène}**: you pick the scene in a list. The simplest, for a “Play” or “Menu” button.",
    "**{N:Aller à la scène (par son nom)}**: you **type** the scene's name, or a formula that gives that name (for example a name kept in a variable).",
    "**{N:Scène suivante}** and **{N:Scène précédente}**: the scene just after (or just before) in the list of scenes. Handy to chain levels: put them in order.",
    "**{N:Changer de scène avec transition}**: like **{N:Changer de scène}**, with an effect (circle, star, curtain…).",
    "These nodes end the chain: what must happen next is set in **{N:Au démarrage}** of the new scene."]]]],
   ["h2", "When one object touches another, If object touches Tag or Zone exit?"],
   ["bloc", [["ul", [
    "**{N:Quand un objet en touche un autre}**: two specific objects. Fires once, when A starts touching B. It is also the event for “entering a zone”.",
    "**{N:Quand un objet touche un tag}**: one object against **a whole family** of objects (all the coins, all the enemies). The touched object becomes **{N:L'objet impliqué (l'objet touché)}**: the next node can act on it alone (destroy it, for example). A setting limits the contact to one side (top, bottom, left, right).",
    "**{N:Sortie de zone}**: the opposite: fires when A **stops** touching B.",
    "The most used: **{N:Quand un objet touche un tag}**, for coins, enemies, spikes."]]]],
   ["h2", "On Object Click, Object Click End, Held on Object or Finger down?"],
   ["bloc", [["ul", [
    "**{N:Au clic sur un objet}**: as soon as the finger touches the object. For a button.",
    "**{N:Fin de clic sur un objet}**: when the finger is **lifted** over the object.",
    "**{N:Doigt maintenu sur un objet}**: repeats every frame **as long as** the finger stays on the object. For a button you hold down (speed up, run).",
    "**{N:Doigt appuyé}** and **{N:Fin de clic}**: the same, but **anywhere** on the screen.",
    "Only the **frontmost** object under the finger gets the touch: see [My game doesn't work](guide:depannage)."]]]],
   ["h2", "Small message, alert window, Show a dialogue or Say a line?"],
   ["bloc", [["ul", [
    "**{N:Petit message en bas de l'écran}**: a few seconds at the bottom of the screen (“+1 life”). Nothing to tap.",
    "**{N:Afficher une fenêtre d'alerte}**: a window with a title, a message and a button. The game can pause; what follows starts when the player taps the button.",
    "**{N:Afficher un dialogue}**: writes a line from the game's texts into a Text object, in the player's language.",
    "**{N:Dire une phrase}**: for stories. The character speaks in a dialogue box, letter by letter, with their emotion; the player taps the screen to go on."]]]],
   ["tip", "For the details of each node: the **{N:Blueprint}**'s **{N:Aide}** button → **{N:Tous les nœuds expliqués}**."]]},

 "faire-plusieurs-objets": {
  "titre_page": "How do I move several objects at once? | Yop2D Next",
  "description": "In Yop2D Next: select several objects (frame drawn with the finger), move them together, copy them, duplicate them or set them all at once, in 2D and 3D.",
  "h1": "How do I move several objects at once?",
  "carte": ["Moving several objects at once", "Select, move, copy a group of objects."],
  "etapes": [["Select", "Tap {N:Choisir} at the top of the editor."], ["The objects", "Draw a frame with your finger, or tap the objects one by one."], ["Together", "Drag one of them: the whole group follows. Then {N:Terminé}."]],
  "blocs": [
   ["p", "A wall made of 20 blocks, a forest, a 3D set: instead of moving them one by one, **select them all** and move them in a single gesture."],
   ["besoin", ["a 2D or 3D scene with several objects."]],
   ["h2", "Selecting the objects"],
   ["bloc", [["ol", [
    "Tap **{N:Choisir}** at the top of the editor (next to **{N:Vue}**).",
    "Draw a **frame** with your finger: every object inside is selected.",
    "Tap an object to **add** it to the selection; tap it again to **remove** it.",
    "**{N:Tout}**, in the bottom bar, selects every object in the scene."]]]],
   ["h2", "Moving and changing them"],
   ["bloc", [["ul", [
    "Drag **one** of the selected objects: **the whole group** moves.",
    "Bottom bar: **{N:Copier}**, **{N:Coller}**, **{N:Dupliquer}**, **{N:Supprimer}**. In 3D there are also **{N:Glisser}**, **{N:Hauteur}**, **{N:Tourner}**, **{N:Taille}** and **{N:Au sol}**.",
    "In the Inspector, the **{N:Ensemble}** part sets all the objects at once: shift them, turn them, change their size, give them the same tag or colour, hide or lock them.",
    "When you're done: **{N:Terminé}**."]]]],
   ["h2", "The nodes"],
   ["p", "No node needed: everything is done in the editor."],
   ["tip", "To act on all these objects during the game, give them the **same tag** (**{N:Tag (famille d'objets)}** line), then target that tag in the nodes: see [What is “On what?” for](guide:faire-sur-quoi)."]]},

 "faire-variable": {
  "titre_page": "How do I create and use a variable? | Yop2D Next",
  "description": "In Yop2D Next, without code: create a variable (score, lives, money, name), change it with nodes, show it on screen and test it.",
  "h1": "How do I create and use a variable?",
  "carte": ["Creating and using a variable", "Score, lives, money: create, change, show."],
  "etapes": [["Create", "{N:VARIABLES DU JEU} → {N:Nouvelle variable}."], ["Change", "{N:Ajouter à une variable} or {N:Modifier une variable}."], ["Show", "{N:Modifier un texte} with =score."], ["Test", "{N:Si une variable…}."]],
  "blocs": [
   ["p", "A **variable** is a box with a name that keeps a number or a text during the game: the score, the lives, the money, the player's name."],
   ["besoin", ["a project open in Yop2D Next."]],
   ["h2", "Step 1: create the variable"],
   ["bloc", [["ol", [
    "In the **{N:RESSOURCES}** panel, **{N:VARIABLES DU JEU}** part, tap **{N:Nouvelle variable}**.",
    "**{N:Nom (sans espace)}**: for example **score**. The name starts with a letter, with no space or sign.",
    "**{N:Type}**: **{N:Nombre entier}** (score, lives), **{N:Nombre à virgule}** (speed, time), **{N:Texte}** (a name), **{N:Oui / Non}** (a door open or closed), **{N:Liste d'inventaire}** (the objects picked up).",
    "**{N:Valeur de départ}**: for example **0** for the score, **3** for the lives. Then **{N:Valider}**."]]]],
   ["tip", "You can also create the variable while setting a node: **{N:Nouvelle variable…}**, at the bottom of the list of variables."],
   ["h2", "Step 2: change it"],
   ["bloc", [["ul", [
    "**{N:Ajouter à une variable}**: adds a number (1 to the score) or takes one away (−1 to the lives).",
    "**{N:Modifier une variable}**: sets an exact value (lives = 3 at the start of a level)."]]]],
   ["h2", "Step 3: show it"],
   ["p", "Place a text object, then use **{N:Modifier un texte}** with `=score`. The **=** sign is required: without it, the text shows the word “score”."],
   ["h2", "Step 4: test it"],
   ["bloc", [["ul", [
    "**{N:Si une variable…}**: for example, if **vies** (lives) is lower than or equal to 0 → game over.",
    "**{N:Quand une variable change}**: an event that fires as soon as the variable changes."]]]],
   ["h2", "The nodes"],
   ["p", "Example: the hero picks up a coin, the score goes up by 1 and is shown."],
   ["chaine", [["ev", "{N:Quand un objet touche un tag}", "Hero · piece"], ["→"], ["n", "{N:Ajouter à une variable}", "score · 1"], ["→"], ["n", "{N:Modifier un texte}", "ScoreText · =score"]]],
   ["h2", "Try it"],
   ["p", "Tap **{N:Jouer}** and pick up coins: the number goes up."],
   ["tip", "“{N:Recommencer la scène}” does **not** set the variables back to their starting value: add “{N:Modifier une variable}” just before it (see [My game doesn't work](guide:depannage))."]]},

 "faire-sur-quoi": {
  "titre_page": "What is “On what?” for in a node's settings? | Yop2D Next",
  "description": "In Yop2D Next: choose the object a node acts on. An object by its name, the involved object (the touched object), the event's object or all the objects with a tag.",
  "h1": "What is “On what?” for in a node's settings?",
  "carte": ["What is “On what?” for", "Choose the target: its name, the touched object, a tag."],
  "etapes": [["Open", "Tap the node's frame in the Blueprint."], ["On what?", "{N:Objet} line: choose the target object."], ["Settings", "Set what the node does."]],
  "blocs": [
   ["p", "When you tap a node's frame in the **{N:Blueprint}**, a window opens in two parts: **{N:①  Sur quoi ?}** (the object the node acts on) and **{N:②  Réglages}** (what the node does: speed, duration, text…). If the node acts on no object (for example **{N:Attendre}**), there are only the settings."],
   ["h2", "The choices of the “Object” line"],
   ["bloc", [["ul", [
    "**An object by its name**: the node acts on that object, and that object only.",
    "**{N:L'objet impliqué (l'objet touché)}**: the object the event has just touched, or that the player has just touched with a finger. Example: the coin the hero picks up, the enemy hit by a shot.",
    "**{N:L'objet de l'événement}**: the object chosen in the event itself. In **{N:Quand un objet touche un tag}**, it is the one doing the touching (often the hero).",
    "**{N:L'objet sélectionné (unité choisie)}**: in a turn-based game, the unit the player has chosen.",
    "**{N:Tags (tous les objets de ce tag)}**: “# ennemi” = the node acts on **all** the objects with that tag.",
    "Objects from **other scenes** (the HUD, for example) are listed further down, by scene."]]]],
   ["p", "In an **event**, the list only offers names and tags: the involved object doesn't exist yet."],
   ["h2", "The nodes"],
   ["p", "Example: a single node for **all** the coins. Thanks to the involved object, only the touched coin disappears."],
   ["chaine", [["ev", "{N:Quand un objet touche un tag}", "Hero · piece"], ["→"], ["n", "{N:Détruire un objet}", "{N:L'objet impliqué (l'objet touché)}"], ["→"], ["n", "{N:Ajouter à une variable}", "score · 1"]]],
   ["p", "Some nodes have a second line, **{N:Objet B}**: for example the model to copy, or the target to aim at."],
   ["h2", "Try it"],
   ["p", "Place several coins with the **piece** tag, tap **{N:Jouer}** and pick them up: each one disappears in turn."],
   ["tip", "A tag must be written exactly the same everywhere (capitals, accents, spaces): see [My game doesn't work](guide:depannage)."]]},

 "faire-choisir-comportement": {
  "titre_page": "Which behaviour should I choose for my object? | Yop2D Next",
  "description": "In Yop2D Next: Decor, Ground / wall, Falls and bounces, Platform character, Patrol, Top-down character… the object behaviours explained, in 2D and 3D.",
  "h1": "Which behaviour should I choose for my object?",
  "carte": ["Which behaviour to choose?", "Decor, ground, hero, enemy, lift: the right choice."],
  "etapes": [["Open", "Tap the object, then {N:⚙ Comportement de l'objet}."], ["Choose", "One choice in {N:① COMMENT IL BOUGE ? (un seul choix)}."], ["Set", "Speed, jump, controls in {N:② SES RÉGLAGES}."]],
  "blocs": [
   ["p", "The **behaviour** says how an object moves on its own: a wall that doesn't move, a hero who walks and jumps, an enemy going back and forth… No node needed for that."],
   ["besoin", ["a 2D scene with an object (3D is explained further down)."]],
   ["h2", "Opening the window"],
   ["p", "Tap the object, then in the Inspector the **{N:⚙ Comportement de l'objet}** button. **{N:① COMMENT IL BOUGE ? (un seul choix)}** part:"],
   ["bloc", [["ul", [
    "**{N:Décor}**: {N:Ne bouge pas, ne gêne personne}. A cloud, a tree in the background.",
    "**{N:Sol / mur}**: {N:Ne bouge pas, on marche dessus, on s'y cogne}. The ground, the platforms, the walls.",
    "**{N:Tombe et rebondit}**: {N:Caisse, ballon, rocher…}",
    "**{N:Personnage de plateforme}**: {N:Marche, saute, grimpe aux échelles (vu de côté)}. Your hero, in a platform game.",
    "**{N:Patrouille (va-et-vient)}**: {N:Marche tout seul d'un côté puis de l'autre : idéal pour un ennemi}",
    "**{N:Personnage vu de dessus}**: {N:Va dans toutes les directions (aussi en vue iso)}. The hero of a game seen from above.",
    "**{N:Glissé avec le doigt}**: {N:Le joueur le déplace en le touchant}",
    "**{N:Ascenseur (va et vient)}**: {N:Une plateforme qui bouge toute seule et emporte ce qui est posé dessus}",
    "**{N:Physique réaliste}**: {N:Chute, rebonds, poids, empilements : comme dans la vraie vie}"]]]],
   ["h2", "The settings and the extra boxes"],
   ["bloc", [["ul", [
    "**{N:② SES RÉGLAGES}**: depending on the choice, **{N:Commandes}** (joystick or buttons), **{N:Vitesse}**, **{N:Hauteur de saut}**…",
    "**{N:③ IL EST AUSSI… (plusieurs choix)}**: **{N:Une échelle}**; for a ground, also **{N:Traversable par dessous}** and **{N:Emporte ce qui est posé dessus}**.",
    "**{N:④ ZONE DE CONTACT}**: the part of the object that bumps into things (useful if your hero gets stuck)."]]]],
   ["h2", "In 3D"],
   ["p", "Tap the object. In the Inspector, **{N:Comportement}** part, **{N:Comment il bouge}** line: **{N:Décor (solide)}**, **{N:Traversable (pièce à ramasser, zone…)}**, **{N:Personnage à la 3e personne}**, **{N:Ennemi qui patrouille (va-et-vient)}**, **{N:Ennemi qui poursuit le héros}**, **{N:Véhicule (voiture, kart… conduit au joystick)}**, **{N:Objet physique (tombe, roule, rebondit)}**, **{N:Plateforme qui bouge (va-et-vient, ascenseur)}**."],
   ["h2", "The nodes"],
   ["p", "To change the behaviour **during the game** (speed, jump…): the **{N:Changer le comportement}** node."],
   ["tip", "{N:Les nœuds sont prioritaires : si un nœud déplace l'objet (Déplacer, Pousser, Glisser vers, Impulsion, Modifier x / y), il fait ce que le nœud dit, même si le comportement ou l'ascenseur dit autre chose.}"]]},

 "_dep": [
  ["My object doesn't react when I tap it", [
   "Only the **frontmost** object under the finger gets the touch. A text, an image, a zone or a panel placed over it takes it instead: put your object in front (**{N:Mettre devant}**) or move the other one.",
   "An object in the **HUD** always comes before the scene's objects.",
   "A hidden object (**{N:Visible en jeu}** unticked, or hidden by **{N:Visibilité}**) doesn't get the touch.",
   "In **{N:Au clic sur un objet}**, check the chosen object: the right name, or the right **# tag**.",
   "A finger on a joystick doesn't count as a tap."]],
  ["My character doesn't jump", [
   "It must have the **{N:Personnage de plateforme}** behaviour (**{N:⚙ Comportement de l'objet}** button).",
   "It only jumps when **standing on a ground**: a **{N:Sol / mur}** object, solid tiles…",
   "If **{N:Bouton pour sauter}** is chosen, only that button makes it jump. Otherwise, you jump by pushing the joystick **up**.",
   "If **{N:Commandes}** is set to **{N:Aucune}**, your nodes drive it: make it jump with **{N:Impulsion (saut)}**.",
   "In 3D: **{N:Comportement}** part set to **{N:Personnage à la 3e personne}**, and **{N:Hauteur de saut}** greater than 0.",
   "Jump too small? See [Changing the jump height](guide:faire-hauteur-saut)."]],
  ["My character gets stuck in walls or corners", [
   "Its contact zone is probably too big (hair, sword, empty space around the drawing).",
   "**{N:⚙ Comportement de l'objet}** → **{N:④ ZONE DE CONTACT}** → **{N:Où il se cogne}**: **{N:Sur mesure}**. Make **{N:Largeur de la zone}** and **{N:Hauteur de la zone}** smaller so they fit the body.",
   "**{N:Décalage X de la zone}** and **{N:Décalage Y de la zone}** move the zone (towards the feet, for example)."]],
  ["The 3D camera settings change nothing", [
   "The **{N:CAMÉRA DU HÉROS}** part (**{N:Derrière le héros}**, **{N:Par ses yeux}**, **{N:Vue de dessus}**) only works if the scene has a **hero**.",
   "Tap your character. In the Inspector, **{N:Comportement}** part: **{N:Personnage à la 3e personne}** (or **{N:Véhicule (voiture, kart… conduit au joystick)}**).",
   "Without a hero, the game keeps the editor's view: set it up, then **{N:Vue}** → **{N:Utiliser cette vue pour le jeu}**."]],
  ["A node does nothing", [
   "Open the **{N:Journal}** (**{N:Menu}** → **{N:Journal}**, or the **{N:Journal}** button while playing): the nodes' problems are written there, with the time.",
   "In the **{N:Blueprint}**, the **{N:Vérifier}** button looks for common mistakes.",
   "Look at **{N:①  Sur quoi ?}**: does the target object still exist? A renamed or deleted object can no longer be found.",
   "The node must be connected, by wires, to an event (see “Nothing happens when I play”, above)."]],
 ],
 "_dep_scene": "**{N:Jouer}**, in the editor, starts the **open** scene to try it. The finished game (APK, web game) starts with the scene marked ★.",
}

_ici = os.path.dirname(os.path.abspath(__file__))
for _l in ["es", "de", "it", "pt", "ru", "zh", "ja", "ar"]:
    if os.path.exists(os.path.join(_ici, f"textes8_{_l}.py")):
        T8[_l] = importlib.import_module(f"textes8_{_l}").T8
