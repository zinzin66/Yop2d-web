# Annexe : les 237 nœuds de Yop2D et leur équivalent dans YopD

✅ même nœud · ✅⚠ même nœud mais moins de réglages · 🟠 nœud proche (à faire autrement) · ❌ manque.

« Utilisé » = nombre de fois dans les 32 exemples. « Réglages » = nombre de réglages dans Yop2D → nombre de cases dans YopD (compté automatiquement, à vérifier au cas par cas).

Fabriquée par outils/conversion_yopd/liste_complete.py (texte du rapport : CONVERSION_YOP2D_YOPD.md).

| Nœud Yop2D | Utilisé | | Équivalent YopD | Réglages | Réglages dans Yop2D | Réglages dans YopD |
|---|---|---|---|---|---|---|
| Afficher un dialogue | 392 | 🟠 | Dire / Afficher (+ textes de dialogues.txt à recopier) | 1 → 2 | Nom de la phrase (dans les textes du jeu) | **Dire** : cases : Qui parle, Le texte — **Afficher** : aucun réglage |
| Modifier Variable | 371 | ✅ | Modifier variable | 1 → 2 | Valeur | **Modifier variable** : une variable; 1 case(s) à écrire |
| Condition | 310 | ✅ | Condition | 1 → 1 | Condition | **Condition** : 1 case(s) à écrire |
| Jouer un son | 213 | ✅⚠ | Jouer un son (sons du projet) | 2 → 1 | Fichier son; Volume (%, 100 = plein) | **Jouer un son** : choix : Pièce, Saut, Explosion, Coup |
| Effet de particules | 204 | 🟠 | Particules / Salve de particules (8 modèles dans YopD) | 5 → 1 | Modèle (Explosion, Étincelles, Poussière, Fumée, Feu, Pluie, Neige, Confettis, Traînée, Sillage, Hyperespace, Lignes de vitesse, Onde de choc); Nombre (0 = celui du modèle); Couleur (vide = celle du modèle); Taille (1 = normale); Image (vide = formes du modèle) | **Particules** : objet; choix : Feu, Fumée, Étincelles, Magie, Pluie, Neige, Bulles, Traînée, Arrêter — **Salve de particules** : objet; choix : Explosion, Confettis, Étincelles, Poussière, Étoiles |
| Modifier une propriété | 190 | 🟠 | à découper : Modifier le texte, Placer à, Opacité, Changer la taille, Modifier la progression |  | Propriété (@proprietes); Valeur |  |
| Au Clic sur Objet | 172 | ✅ | Au clic sur un objet | 0 → 1 | — | **Au clic sur un objet** : objet; choix : Cet objet seulement, Tous ses pareils |
| Attendre | 170 | ✅ | Attendre | 1 → 1 | Durée (secondes) | **Attendre** : une valeur (s) |
| Visibilité | 158 | ✅ | Cacher / Montrer | 1 → 0 | Visible (oui / non) | **Cacher** : objet — **Montrer** : objet |
| Dire une phrase | 150 | ✅⚠ | Dire | 8 → 2 | Qui parle; Émotion; La phrase; Place à l'écran ((ne pas changer), à gauche, au centre, à droite); Entrée du personnage (apparaît en fondu, glisse depuis la gauche, glisse depuis la droite, arrive en sautant, apparaît d'un coup); Effet (aucun, l'écran tremble, flash blanc, zoom sur lui, il clignote, il sursaute, l'écran tremble pendant la phrase, flash rouge); Son ou voix; La suite vient (quand le joueur touche l'écran, tout seul après 1 s, tout seul après 2 s, tout seul après 3 s, tout seul après 5 s, tout seul après 8 s, tout seul après 10 s, tout seul après 15 s) | **Dire** : cases : Qui parle, Le texte |
| Si objet touche Tag | 116 | ✅ | Quand touche un tag | 0 → 2 | — | **Quand touche un tag** : objet; choix : Cet objet seulement, Tous ses pareils; cases : Tag |
| Ajouter à Variable | 103 | ✅ | Ajouter à variable | 2 → 2 | Valeur à ajouter; Revenir à 0 après (facultatif) | **Ajouter à variable** : une variable; 1 case(s) à écrire |
| Appeler un événement | 94 | ✅ | Appeler un événement | 1 → 1 | Nom de l'événement | **Appeler un événement** : cases : Nom de l'événement |
| Jouer l'animation | 82 | 🟠 | Jouer l'animation nommée | 3 → 2 | Animation; Vitesse (images/seconde); En boucle (oui / non) | **Jouer l'animation nommée** : objet; choix : Une fois, En boucle, Revenir à l'automatique; cases : Nom |
| Sautiller | 82 | 🟠 | Flotter / Grandir en douceur | 3 → 2 | Intensité (0 = arrêter); Durée (millisecondes, 1000 = 1 s); Continue tant que ça bouge (oui / non) | **Flotter** : objet; cases : Hauteur, Secondes — **Grandir en douceur** : objet; cases : Taille, Secondes |
| Changer Image | 65 | 🟠 | Prendre l'image de (il faut un objet modèle) | 1 → 0 | Image | **Prendre l'image de** : 2 objets |
| Glisser vers | 65 | ✅ | Glisser vers un point / un objet | 3 → 3 | Position X; Position Y; Durée (secondes) | **Glisser vers un point** : objet; choix : 0.25 s, 0.5 s, 1 s, 2 s, 4 s; cases : X, Y |
| Détruire Objet | 62 | ✅ | Détruire | 0 → 0 | — | **Détruire** : objet |
| Modifier Texte | 59 | ✅ | Modifier le texte | 1 → 1 | Nouveau texte | **Modifier le texte** : objet; 1 case(s) à écrire |
| Au Démarrage | 58 | ✅ | Au démarrage | 0 → 0 | — | **Au démarrage** : aucun réglage |
| Tremblement de la caméra | 56 | ✅⚠ | Tremblement | 2 → 1 | Intensité; Durée (millisecondes, 1000 = 1 s) | **Tremblement** : une valeur (s) |
| Transition de l'écran (rond, étoile…) | 51 | 🟠 | Transition de l'écran (4 formes dans YopD, 19 dans Yop2D) | 5 → 2 | Forme (rond, étoile, losange, cœur, rond sur le héros, volet, rideau, store (bandes), diagonale, horloge, damier, pixels, bulles, éclats de verre, télé qui s'éteint, vague, taches d'encre, glissement, zoom tourbillon); Sens (l'écran se ferme (et reste fermé), l'écran s'ouvre); Couleur; Durée (secondes); Centre : objet (nom ; rond, étoile, losange, cœur, héros) | **Transition de l'écran** : choix : Rond qui se ferme, Rond qui s'ouvre, Rideau qui se ferme, Rideau qui s'ouvre; une valeur (s) |
| Événement Local | 48 | ✅ | Quand on appelle | 0 → 1 | — | **Quand on appelle** : cases : Nom de l'événement |
| Flash de l'écran | 45 | ✅⚠ | Flash | 3 → 1 | Couleur; Intensité (%, 0 = aucune); Durée (secondes) | **Flash** : une valeur (s) |
| Jouer la musique | 40 | ✅⚠ | Jouer une musique | 3 → 1 | Fichier musique; En boucle (oui / non); Volume (%, 100 = plein) | **Jouer une musique** : choix : musiques |
| Filtre d'écran | 35 | 🟠 | Filtre d'écran (4 filtres dans YopD, 32 dans Yop2D) | 8 → 1 | Filtre (Aucun (arrêter), Noir et blanc, Sépia, Vieux film, Écran CRT, Couleurs vives, Rêve doré, Cauchemar, Blessé (bords rouges), Gelé (givre), Poison, Fin du monde, Lampe torche, Vision de nuit, Négatif, Hologramme, Télé brouillée, VHS rétro, Game Boy, Arcade 8 bits, Croquis au crayon, Aquarelle, Bande dessinée, Néon (lueur), Pixelisé, Rêve (flou), Sous l'eau, Chaleur (mirage), Vertige, Vision thermique, Bug (glitch), Œil de poisson, Miroir); Force (%); Apparition (secondes); Durée (secondes, 0 = sans fin); Garder dans la scène suivante (Oui, Non); Filtrer aussi les boutons et textes (HUD) (Oui, Non); Lampe torche : objet éclairé (nom ; vide = celui que suit la caméra); Lampe torche : taille de la lumière (%) | **Filtre d'écran** : choix : Noir et blanc, Lueur, Flou, Aucun |
| Générer un clone (Spawner) | 35 | ✅ | Créer une copie à / Faire apparaître | 0 → 2 | — | **Créer une copie à** : objet; cases : X, Y — **Faire apparaître** : 2 objets |
| Recommencer la scène | 33 | ✅ | Recommencer la scène | 0 → 0 | — | **Recommencer la scène** : aucun réglage |
| Changer de scène avec transition | 30 | 🟠 | Aller à la scène en fondu (fondu seulement) | 7 → 2 | Forme (rond, étoile, losange, cœur, rond sur le héros, volet, rideau, store (bandes), diagonale, horloge, damier, pixels, bulles, éclats de verre, télé qui s'éteint, vague, taches d'encre, glissement, zoom tourbillon); Couleur; Fermeture (secondes); Pause écran fermé (secondes); Ouverture (secondes); Forme pour rouvrir (la même forme, rond, étoile, losange, cœur, rond sur le héros, volet, rideau, store (bandes), diagonale, horloge, damier, pixels, bulles, éclats de verre, télé qui s'éteint, vague, taches d'encre, glissement, zoom tourbillon); Centre : objet (nom ; rond, étoile, losange, cœur, héros) | **Aller à la scène en fondu** : liste : scenes; une valeur (s) |
| Donner un tag (famille d'objets) | 29 | ✅ | Donner un tag | 1 → 1 | Tag | **Donner un tag** : objet; cases : Tag |
| Ambiance (pluie, neige, nuit…) | 27 | ✅⚠ | Ambiance | 5 → 1 | Ce qui tombe ou vole ((ne pas changer), aucune (arrêter), pluie, orage (pluie et éclairs), neige, pétales de fleurs, feuilles d'automne, lucioles, cœurs, bulles (sous l'eau), brume); Lumière ((ne pas changer), normale (enlever), nuit, coucher de soleil, souvenir (vieux film), rêve, peur (rouge qui bat), sombre); Force (faible, normale, forte); Sons d'ambiance (pluie, vent, tonnerre…) (Oui, Non); Arrive en (secondes) | **Ambiance** : choix : Pluie, Neige, Nuit, Brouillard, Coucher de soleil, Aucune |
| Répéter | 27 | ✅⚠ | Répéter | 3 → 1 | Toutes les (secondes); Nombre de fois (0 = sans fin); Nom du minuteur (facultatif) | **Répéter** : cases : Combien de fois |
| À chaque image | 26 | ✅ | À chaque image | 0 → 0 | — | **À chaque image** : aucun réglage |
| Détruire l'objet après un délai (secondes) | 21 | ✅ | Détruire après | 1 → 1 | Délai (secondes) | **Détruire après** : objet; une valeur (s) |
| Jouer le mouvement (étapes) | 20 | 🟠 | Suivre le parcours (fichiers .mouvement à transformer) | 1 → 3 | Nom du mouvement | **Suivre le parcours** : objet; choix : Une fois, En boucle, Aller-retour; cases : Tag des étapes, Vitesse |
| Changer le décor | 19 | ✅⚠ | Changer le décor | 7 → 0 | Image du décor (vide = aucun); Passage (en fondu, d'un coup, en rond qui se ferme, en étoile, en volet, en rideau, avec un flash); Mouvement lent du décor (aucun, zoom lent vers l'avant, zoom lent vers l'arrière, glisse lentement vers la gauche, glisse lentement vers la droite, glisse lentement vers le haut, glisse lentement vers le bas); Durée du mouvement (secondes); Couche du milieu, transparente (vide = aucune); Premier plan devant les personnages, transparent (vide = aucun); Distance du mouvement (un peu, moyen, beaucoup) | **Changer le décor** : objet |
| Pousser objet | 19 | ✅ | Pousser (angle, force) |  | Ajout X; Ajout Y |  |
| Terminer l'histoire | 18 | ❌ | — |  | Nom de la fin (facultatif : elle compte dans « Fins et galerie ») | — |
| Arrêter la musique | 16 | ✅ | Arrêter la musique | 0 → 0 | — | **Arrêter la musique** : aucun réglage |
| Cacher les cases | 16 | ✅ | Cacher les cases | 1 → 0 | Nom de la zone (facultatif) | **Cacher les cases** : aucun réglage |
| Fondu de l'écran | 16 | ✅⚠ | Fondu de l'écran | 3 → 2 | Sens (Disparaître (vers la couleur), Apparaître (depuis la couleur)); Couleur; Durée (secondes) | **Fondu de l'écran** : choix : Vers le noir, Depuis le noir; une valeur (s) |
| Ouvrir un HUD | 16 | ✅ | Ouvrir le HUD | 0 → 1 | — | **Ouvrir le HUD** : liste : scenes |
| Clignoter | 15 | ✅⚠ | Clignoter | 3 → 1 | État (Activer, Désactiver); Vitesse (millisecondes, 1000 = 1 s); Durée (millisecondes, 0 = sans fin) | **Clignoter** : objet; une valeur (s) |
| Montrer / cacher un personnage | 14 | ✅⚠ | Montrer un personnage | 5 → 1 | Personnage; Il… (entre (ou change d'émotion), sort); Émotion; Place à l'écran ((ne pas changer), à gauche, au centre, à droite); Entrée du personnage (apparaît en fondu, glisse depuis la gauche, glisse depuis la droite, arrive en sautant, apparaît d'un coup) | **Montrer un personnage** : objet; choix : À gauche, Au centre, À droite, Le cacher |
| Vibration | 14 | ✅ | Vibration | 1 → 1 | Durée (millisecondes, 1000 = 1 s) | **Vibration** : une valeur (ms) |
| Agrandir / rétrécir | 13 | ✅ | Changer la taille / Grandir en douceur | 2 → 2 | Taille horizontale (1 = normale); Taille verticale (1 = normale) | **Changer la taille** : objet; une valeur (x) — **Grandir en douceur** : objet; cases : Taille, Secondes |
| Source de lumière (torche, lanterne…) | 13 | ✅⚠ | Lumière | 8 → 1 | Couleur de la lumière; Rayon (pixels : distance de la lumière au centre); Éclairage (%, 100 = normal, 200 = très fort); Lueur colorée (%, 0 = aucune, 200 = très forte); Vacillement (Aucun (lumière fixe), Bougie (léger), Torche (marqué), Clignote (lampe qui grésille)); Allumage (Toujours allumée, Seulement quand il fait sombre); Décalage horizontal (pixels); Décalage vertical (pixels, négatif = vers le haut) | **Lumière** : objet; une valeur (m) |
| Doigt appuyé | 12 | ✅ | Au toucher de l'écran | 0 → 0 | — | **Au toucher de l'écran** : aucun réglage |
| Bords assombris | 11 | ✅⚠ | Bords assombris | 3 → 1 | Couleur; Intensité (%, 0 = aucune); Transition (secondes) | **Bords assombris** : une valeur (%) |
| Colonne touchée | 11 | 🟠 | Case touchée | 0 → 1 | — | **Case touchée** : choix : Colonne, Ligne |
| Ligne touchée | 11 | 🟠 | Case touchée | 0 → 1 | — | **Case touchée** : choix : Colonne, Ligne |
| Régler la vitesse (physique) | 11 | ✅⚠ | Régler la vitesse | 5 → 2 | Vitesse vers la droite (pixels par seconde, vide = inchangée); Vitesse vers le bas (négatif = vers le haut, vide = inchangée); Vitesse de rotation (degrés par seconde, vide = inchangée); Comment (Remplacer la vitesse, Ajouter à la vitesse); Tout arrêter d'un coup ? (Non, Oui : tout arrêter) | **Régler la vitesse** : objet; cases : Vitesse X, Vitesse Y |
| Tirer un objet | 11 | ✅⚠ | Tirer | 5 → 2 | Nom du modèle; Direction (0, 90, 180, 270, Vers la cible, Angle de départ); Vitesse; Détruire hors de l'écran (oui / non); Durée de vie du tir (secondes, 0 = sans limite) | **Tirer** : 2 objets; choix : Détruire hors écran, Garder; une valeur (m/s) |
| Arrêter le chemin | 10 | 🟠 | Arrêter | 0 → 0 | — | **Arrêter** : objet |
| Attaquer | 10 | ✅⚠ | Attaquer | 13 → 1 | Puissance de l'attaque (%); Compter la défense du terrain de la cible (Oui, Non); Toujours au moins 1 dégât (Oui, Non); Détruire la cible quand elle n'a plus de vie (Oui, Non); Calcul des dégâts libre (ex. attaquant.attaque * 2 - cible.armure) ; vide = calcul normal; Bonus selon les tags de la cible (ex. cavalerie = 150, leger = 120 : en % des dégâts); Bonus selon les tags de l'attaquant (ex. lance = 130); Statistique consommée à chaque attaque (ex. munitions : l'attaque ne part plus à 0); Perforation : % de la défense ignoré (0 = aucun); Riposte : % de l'attaque de la cible rendu si elle survit et que l'attaquant est à sa portée (0 = aucune); Bonus de hauteur : % de dégâts par niveau de différence (ex. 15 ; en haut = plus, en bas = moins); Garde : tag des alliés voisins qui renforcent la défense de la cible (ex. lance); Garde : défense gagnée par allié voisin | **Attaquer** : 2 objets; cases : Dégâts |
| Poser un choix | 10 | ✅⚠ | Poser un choix | 17 → 2 | Qui pose la question; Émotion; Question (facultative); Réponse 1; Réponse 2; Réponse 3; Réponse 4; Condition de la réponse 1; Condition de la réponse 2; Condition de la réponse 3; Condition de la réponse 4; Réponse non permise (grisée (on la voit), cachée); Image de la réponse 1 (facultatif); Image de la réponse 2 (facultatif); Image de la réponse 3 (facultatif); Image de la réponse 4 (facultatif); Minuteur (secondes, 0 = aucun) | **Poser un choix** : cases : Choix 1, Choix 2 |
| Traînée derrière l'objet | 10 | 🟠 | Particules « Traînée » | 3 → 1 | Modèle (Aucun, Explosion, Étincelles, Poussière, Fumée, Feu, Pluie, Neige, Confettis, Traînée, Sillage, Hyperespace, Lignes de vitesse, Onde de choc); Couleur (vide = celle du modèle); Taille (1 = normale) | **Particules** : objet; choix : Feu, Fumée, Étincelles, Magie, Pluie, Neige, Bulles, Traînée, Arrêter |
| Amitié (cœurs) | 9 | ❌ | — |  | Qui ?; Cœurs en plus (−1 pour en enlever); Nombre de cœurs au maximum | — |
| Halo lumineux | 9 | ✅⚠ | Halo lumineux | 3 → 1 | État (Activer, Désactiver); Couleur; Taille du halo | **Halo lumineux** : objet; choix : Blanc, Jaune, Orange, Rouge, Vert, Bleu, Violet, Enlever |
| Lancer un missile guidé (courbe) | 9 | ❌ | — |  | Nom du modèle (image tournée vers la droite); Direction de départ (0 = droite, 90 = bas, 180 = gauche, 270 = haut); Vitesse; Virage : degrés par pas (petit = grande courbe); Attente avant de viser (secondes); Durée de vie (secondes, 0 = sans fin) | — |
| Limites de la caméra | 9 | ✅⚠ | Limites de la caméra | 4 → 0 | X minimum (bord gauche du niveau); X maximum (bord droit); Y minimum (haut); Y maximum (bas ; tout à 0 = sans limites) | **Limites de la caméra** : objet |
| Pas plus d'une fois toutes les… | 9 | ✅ | Pas plus souvent que | 1 → 1 | Délai (secondes) | **Pas plus souvent que** : une valeur (s) |
| Teinte de l'écran | 9 | ✅⚠ | Teinte de l'écran | 3 → 2 | Couleur; Intensité (%, 0 = aucune); Transition (secondes) | **Teinte de l'écran** : choix : Légère, Moyenne, Forte, Enlever; cases : Couleur (#rrggbb) |
| Zoomer l'écran | 9 | ✅⚠ | Zoom | 3 → 1 | Zoom (%, 100 = normal); Vers (le centre, le visage (haut du centre), la gauche, la droite, le haut, le bas); Durée (secondes) | **Zoom** : une valeur (x) |
| Allumer / éteindre les particules | 8 | 🟠 | Particules (choix « Arrêter ») | 1 → 1 | État (Activer, Désactiver) | **Particules** : objet; choix : Feu, Fumée, Étincelles, Magie, Pluie, Neige, Bulles, Traînée, Arrêter |
| Arrêt sur image (impact) | 8 | ✅⚠ | Arrêt sur image | 2 → 1 | Durée (secondes); Vitesse pendant l'arrêt (0 = figé) | **Arrêt sur image** : une valeur (s) |
| Douceur de la caméra | 8 | ✅ | Douceur de la caméra | 1 → 1 | Vitesse de suivi (0.01 à 1) | **Douceur de la caméra** : une valeur (%) |
| Faire tourner l'objet en continu | 8 | ✅ | Tourner | 1 → 1 | Vitesse de rotation (degrés par seconde, négatif = sens inverse, 0 = arrêter) | **Tourner** : objet; une valeur (°/s) |
| Fixer la caméra | 8 | ✅⚠ | La caméra suit | 5 → 0 | Suivre en X (oui / non); Suivre en Y (oui / non); Parallaxe en X seulement (oui / non); Objet plus bas à l'écran (pixels, 0 = au centre, 300 = vers le bas); Objet plus à droite à l'écran (pixels, 0 = au centre, négatif = à gauche) | **La caméra suit** : objet |
| Si la case est accessible | 8 | ✅⚠ | Si la case touchée est accessible | 3 → 0 | Colonne; Ligne; Nom de la zone (facultatif) | **Si la case touchée est accessible** : aucun réglage |
| Aller vers un objet (chemin) | 7 | 🟠 | Poursuivre / S'approcher par les cases | 6 → 2 | Vitesse; Diagonales (oui / non); S'arrêter (Au contact (comme avant), Sur une case voisine, bien centré); Ces tags bloquent le chemin (autres unités, séparés par une virgule); Rester dans la zone montrée (le trajet ne sort jamais de la portée) (Non, Oui); Nom de la zone à respecter (vide = la zone sans nom) | **Poursuivre** : 2 objets; une valeur (m/s) — **S'approcher par les cases** : objet; cases : Tag, Cases |
| Bouton retour pressé | 7 | ✅ | Bouton retour | 0 → 0 | — | **Bouton retour** : aucun réglage |
| Impulsion (saut) | 7 | 🟠 | Sauter / Pousser | 1 → 1 | Force verticale (négatif = monte) | **Sauter** : objet; une valeur (m) |
| Maintenu sur Objet | 7 | 🟠 | Appui long sur un objet | 0 → 1 | — | **Appui long sur un objet** : objet; choix : Cet objet seulement, Tous ses pareils |
| Passer au tour suivant | 7 | ✅ | Passer au tour suivant | 1 → 1 | Équipes, dans l'ordre (tags séparés par une virgule) | **Passer au tour suivant** : cases : Nombre de joueurs |
| Si au sol | 7 | ✅ | Si au sol | 0 → 0 | — | **Si au sol** : objet |
| Changer le comportement | 6 | ✅⚠ | Changer le comportement | 5 → 1 | Comment il bouge ((ne pas changer), Décor, Sol / mur, Tombe et rebondit, Personnage de plateforme, Patrouille (va-et-vient), Personnage vu de dessus, Glissé avec le doigt); Vitesse ((ne pas changer), Lente, Normale, Rapide); Hauteur de saut ((ne pas changer), Petit, Moyen, Grand); Est une échelle ((ne pas changer), Oui, Non); Ramassable ((ne pas changer), Oui, Non) | **Changer le comportement** : objet; choix : Décor (traversable), Solide (ne bouge pas), Tombe (gravité), Personnage de plateforme, Personnage vu de dessus, Patrouille, Plateforme mobile, Glissé au doigt |
| Cycle jour et nuit | 6 | ✅⚠ | Cycle jour et nuit | 3 → 1 | Durée d'une journée complète (secondes, 0 = arrêter); On commence au moment… (Plein jour, Soir (crépuscule), Pleine nuit, Aube); Recommencer sans fin (oui) ou une seule journée (non) (Oui, Non) | **Cycle jour et nuit** : une valeur (s) |
| Donner une fiche d'unité | 6 | ❌ | — |  | Points de vie; Attaque; Défense; Mouvement (pas); Portée d'attaque (cases); Autres statistiques (ex. munitions = 3, armure = 2) | — |
| Modifier une statistique | 6 | ❌ | — |  | Nom de la statistique (ex. munitions); Quoi faire (Ajouter, Retirer, Mettre à); De combien | — |
| Montrer les cases accessibles | 6 | ✅⚠ | Montrer les cases accessibles | 14 → 1 | Type de zone (Déplacement (les murs comptent), Attaque / portée (passe au-dessus des murs), Saut (cavalier, positions libres… : seule la case d'arrivée compte)); Nombre de pas (ou portée); Couleur des cases; Visibilité des cases (0 = invisible, 100 = pleine); Cadre autour de chaque case (Oui, Non); Écrire le nombre de pas sur chaque case (Oui, Non); Les murs bloquent (déplacement) (Oui, Non); Ces tags bloquent le passage (séparés par une virgule); Coûts propres à cette unité (nom d'un tag ou d'un terrain = coût, x = interdit ; ex. foret=2, Montagne=3, Eau=x); Nom de la zone (facultatif : pour en montrer plusieurs); Forme de la portée (attaque et saut) (Losange (comme avant), Carré (diagonales comprises), Croix (4 lignes droites), Diagonales (en X), 8 directions (croix + diagonales), Cavalier des échecs (en L), Mes positions (liste libre)); Portée minimale (0 = aucune ; 2 = pas les 1res cases); Mes positions (colonne,ligne ; ex. 2,1 ; -2,1 ; 0,3); Retirer la case où se tient l'objet (Oui, Non) | **Montrer les cases accessibles** : objet; une valeur (cases) |
| Déplacer Objet | 5 | ✅ | Déplacer de / Placer à | 2 → 2 | X; Y | **Déplacer de** : objet; cases : X en plus, Y en plus — **Placer à** : objet; cases : X, Y |
| Garder dans l'écran | 5 | ✅ | Garder dans l'écran | 1 → 1 | Marge | **Garder dans l'écran** : objet; choix : Oui, Non |
| Séquence | 5 | ✅ | Séquence | 0 → 0 | — | **Séquence** : aucun réglage |
| Électrocution | 5 | ✅⚠ | Électrocution | 3 → 1 | Couleur des éclairs; Durée (secondes, 0 = sans fin); Intensité (0 = arrêter, 1 à 3) | **Électrocution** : objet; une valeur (s) |
| Arrêter l'animation | 4 | 🟠 | Vitesse de l'animation / Jouer l'animation nommée | 0 → 2 | — | **Vitesse de l'animation** : objet; une valeur (x) — **Jouer l'animation nommée** : objet; choix : Une fois, En boucle, Revenir à l'automatique; cases : Nom |
| Infliger des dégâts | 4 | ✅⚠ | Enlever de la vie | 3 → 1 | Dégâts; Détruire l'objet quand il n'a plus de vie (Oui, Non); Retirer la défense du terrain où il se trouve (Oui, Non) | **Enlever de la vie** : objet; cases : Combien |
| Relier deux objets | 4 | ✅⚠ | Relier | 15 → 1 | Sorte de liaison (Charnière (pivote autour d'un point), Tige rigide (distance fixe), Ressort (élastique), Corde (longueur maximale), Glissière (coulisse sur un rail), Soudure (collés ensemble), Roue avec suspension, Frein (vue de dessus)); Nom de la liaison (pour la régler ou la couper plus tard); Point de l'objet A où se fait la liaison (Centre, Haut, Bas, Gauche, Droite, Coin haut gauche, Coin haut droit, Coin bas gauche, Coin bas droit); Point de l'objet B (tige, ressort, corde) (Centre, Haut, Bas, Gauche, Droite, Coin haut gauche, Coin haut droit, Coin bas gauche, Coin bas droit); Décaler le point vers la droite (pixels); Décaler le point vers le bas (pixels); Les deux objets se heurtent-ils ? (Oui, Non); Longueur (pixels, 0 = la distance de départ); Raideur du ressort ou de la suspension (1 = mou, 10 = ferme); Amortissement (0 à 100 : plus c'est haut, moins ça rebondit); Limite basse (degrés pour une charnière, pixels pour une glissière ; vide = aucune); Limite haute (degrés ou pixels ; vide = aucune); Direction du rail ou de la suspension (degrés : 0 = horizontal, 90 = vertical ; vide = automatique); Moteur : vitesse (degrés par seconde pour une charnière ou une roue, pixels par seconde pour une glissière ; 0 = pas de moteur); Force du moteur ou du frein (1 = faible, 10 = normale, 100 = très forte) | **Relier** : 2 objets; choix : Corde, Barre, Ressort, Charnière, Soudure, Roue |
| Régler un objet physique | 4 | 🟠 | Rebond et frottement / Figer / libérer | 13 → 2 | Type d'objet ((ne pas changer), Normal (tombe, est poussé), Fixe (sol, mur, support), Guidé (plateforme qui pousse les autres), Plus de physique); Matière (poids, rebond et accroche d'un coup) ((ne pas changer), Bois, Pierre, Métal, Caoutchouc, Ballon, Glace, Plume); Forme de contact ((ne pas changer), Boîte, Cercle, Capsule); Poids (%, 100 = normal, vide = inchangé); Rebond (0 à 100, vide = inchangé); Accroche (0 = glace, 100 = colle, vide = inchangé); Gravité de l'objet (%, 0 = flotte, vide = inchangée); Freinage de l'air (0 à 20, vide = inchangé); Vitesse maximale (pixels par seconde, 0 = sans limite, vide = inchangée); Ne tourne jamais ((ne pas changer), Oui, Non); Fantôme (on passe à travers) ((ne pas changer), Oui, Non); Objet très rapide (ne traverse pas un mur fin) ((ne pas changer), Oui, Non); Couche de l'objet (1 à 8, vide = inchangée) | **Rebond et frottement** : objet; cases : Rebond (%), Frottement (%) |
| Si c'est le tour de… | 4 | ✅ | Si c'est le tour de | 1 → 1 | Équipe (tag) | **Si c'est le tour de** : cases : Joueur |
| Aller à la case (chemin) | 3 | ✅⚠ | Aller à la case | 7 → 2 | Colonne; Ligne; Vitesse; Diagonales (oui / non); Ces tags bloquent le chemin (autres unités, séparés par une virgule); Rester dans la zone montrée (le trajet ne sort jamais de la portée) (Non, Oui); Nom de la zone à respecter (vide = la zone sans nom) | **Aller à la case** : objet; cases : Colonne, Ligne |
| Détruire par Tag | 3 | ✅ | Détruire par tag | 1 → 1 | Tag à détruire | **Détruire par tag** : cases : Tag |
| Garder une variable entre deux valeurs | 3 | ✅ | Limiter variable | 2 → 3 | Minimum; Maximum | **Limiter variable** : une variable; 2 case(s) à écrire |
| Marquer comme ayant joué | 3 | ✅ | Marquer comme ayant joué | 0 → 1 | — | **Marquer comme ayant joué** : objet; choix : A joué, Peut rejouer |
| Mode roman (texte plein écran) | 3 | ✅ | Mode roman | 1 → 1 | Que faire ? (Activer le mode roman, Revenir à la boîte de dialogue, Nouvelle page (efface le texte)) | **Mode roman** : choix : Texte plein écran, Nouvelle page, Boîte de dialogue |
| Placer une copie d'une scène | 3 | ✅ | Placer une scène | 2 → 3 | Position X; Position Y | **Placer une scène** : liste : scenes; cases : X, Y |
| Régler le monde physique | 3 | ✅⚠ | Gravité du monde | 4 → 2 | Gravité vers le bas (%, 100 = normale, 0 = espace, négatif = vers le haut); Gravité vers la droite (%, négatif = gauche : un vent constant); Précision (Normale, Haute (plus lent, objets rapides plus sûrs)); Les objets immobiles s'endorment (plus léger pour le téléphone) (Oui, Non) | **Gravité du monde** : cases : X, Y |
| Si l'amitié… | 3 | ❌ | — |  | Qui ?; est de (au moins, moins de, exactement); cœurs | — |
| Écran titre de l'histoire | 3 | ❌ | — |  | Titre de l'histoire; Image de fond (vide = le décor en cours) | — |
| Au Choc (Physique) | 2 | 🟠 | Quand se touchent | 0 → 1 | — | **Quand se touchent** : 2 objets; choix : Cet objet seulement, Tous ses pareils |
| Donner de la vie à l'objet | 2 | ✅ | Donner de la vie | 1 → 1 | Points de vie | **Donner de la vie** : objet; cases : Points de vie |
| Fin de Clic sur Objet | 2 | ✅ | Fin de clic sur un objet | 0 → 1 | — | **Fin de clic sur un objet** : objet; choix : Cet objet seulement, Tous ses pareils |
| Mode SMS (conversation sur téléphone) | 2 | ✅⚠ | Mode SMS | 4 → 2 | Que faire ? (Activer les SMS (conversation), Revenir à la boîte de dialogue, Effacer la conversation); Qui t'écrit (nom et photo en haut); Qui est « moi » (ses phrases à droite); Texte sous le nom (vide = « en ligne ») | **Mode SMS** : choix : Conversation de téléphone, Effacer la conversation, Boîte de dialogue; cases : Mon nom |
| Modifier Couleur | 2 | ✅ | Changer la couleur | 1 → 1 | Couleur | **Changer la couleur** : objet; cases : Couleur (#rrggbb) |
| Noter dans le journal (pour déboguer) | 2 | ✅ | Noter dans le journal | 1 → 1 | Message | **Noter dans le journal** : cases : Le texte |
| Passage dans le décor | 2 | ✅⚠ | Passage dans le décor | 6 → 2 | Image qui passe; Mouvement (étapes); Où passe-t-elle ? (derrière les personnages, devant les personnages); Hauteur de l'image (pixels); Animation de l'image (nom, facultatif); Vitesse de l'animation (images par seconde) | **Passage dans le décor** : objet; cases : Secondes, Vitesse |
| Quand Variable Change | 2 | ✅ | Variable changée | 0 → 1 | — | **Variable changée** : une variable |
| Si l'objet physique… | 2 | 🟠 | Si en mouvement / Si au sol | 3 → 0 | Question (Est posé sur quelque chose, A touché le sol à l'instant (marge de grâce), Touche quelque chose, Touche quelque chose au-dessus, Est au repos (endormi), Bouge vite, Tombe, Monte); Vitesse à partir de laquelle ça compte (pixels par seconde); Marge de grâce (secondes, pour « a touché le sol à l'instant ») | **Si en mouvement** : objet — **Si au sol** : objet |
| Si l'unité a déjà joué | 2 | ✅ | Si a déjà joué | 0 → 0 | — | **Si a déjà joué** : objet |
| Si la statistique… | 2 | ❌ | — |  | Nom de la statistique (ex. munitions); Comparaison (est au moins, est au plus, est plus grand que, est plus petit que, est égal à); Valeur | — |
| Suivre le parcours | 2 | ✅⚠ | Suivre le parcours | 7 → 3 | Nom du parcours; Vitesse (pixels par seconde); Tourner dans le sens de la marche (oui / non); Écart de côté au hasard (pixels, ± : chacun marche sur sa voie); Éviter les autres : se décaler pour ne pas se superposer et dépasser les plus lents (oui / non); Largeur utilisable pour s'écarter (pixels de chaque côté du centre de la route); Angle de l'image (0 = elle regarde vers la droite, 90 = vers le bas) | **Suivre le parcours** : objet; choix : Une fois, En boucle, Aller-retour; cases : Tag des étapes, Vitesse |
| Aller à un point (chemin) | 1 | 🟠 | Glisser vers un point (sans chemin) | 7 → 3 | Position X; Position Y; Vitesse; Diagonales (oui / non); Ces tags bloquent le chemin (autres unités, séparés par une virgule); Rester dans la zone montrée (le trajet ne sort jamais de la portée) (Non, Oui); Nom de la zone à respecter (vide = la zone sans nom) | **Glisser vers un point** : objet; choix : 0.25 s, 0.5 s, 1 s, 2 s, 4 s; cases : X, Y |
| Arrêter le filtre | 1 | 🟠 | Filtre d'écran « Aucun » | 1 → 1 | Disparition (secondes) | **Filtre d'écran** : choix : Noir et blanc, Lueur, Flou, Aucun |
| Arrêter les passages dans le décor | 1 | ✅ | Arrêter les passages | 0 → 0 | — | **Arrêter les passages** : aucun réglage |
| Arrêter un minuteur | 1 | 🟠 | Arrêter le compte à rebours | 1 → 1 | Nom du minuteur (vide = tous) | **Arrêter le compte à rebours** : cases : Nom |
| Choisir une cible | 1 | 🟠 | Trouver le plus proche | 8 → 2 | Tags des cibles possibles (séparés par une virgule); Quelle cible choisir ? (La plus proche, Celle qui a le moins de vie, Celle qui a le plus de vie, La statistique la plus basse (voir « statistique »), La statistique la plus haute (voir « statistique »)); Portée en cases (0 = sans limite ; ex. =monstre.portee); Portée minimale (0 = aucune); Forme de la portée (Losange (comme avant), Carré (diagonales comprises), Croix (4 lignes droites), Diagonales (en X), 8 directions (croix + diagonales), Cavalier des échecs (en L), Mes positions (liste libre)); Mes positions (colonne,ligne ; ex. 2,1 ; -2,1); Statistique (pour les règles « statistique », ex. defense); Portée en pixels, en cercle (0 = utiliser la portée en cases) | **Trouver le plus proche** : objet; cases : Tag, Mètres |
| Compte à rebours | 1 | ✅ | Compte à rebours | 2 → 2 | Départ (facultatif); Nom du minuteur (facultatif) | **Compte à rebours** : cases : Nom, Secondes |
| Demander un texte au joueur (prénom…) | 1 | ✅ | Demander un texte | 2 → 2 | Question; Réponse proposée | **Demander un texte** : une variable; 1 case(s) à écrire |
| Débloquer un succès | 1 | ✅⚠ | Débloquer un succès | 4 → 1 | Nom du succès; Description (montrée dans la liste); Image du succès (vide = une étoile); Indice tant qu'il est caché (vide = aucun) | **Débloquer un succès** : cases : Nom |
| Faire défiler la caméra au doigt | 1 | ✅⚠ | Caméra au doigt | 3 → 1 | Activé (oui / non); Glisser de gauche à droite (oui / non); Glisser de haut en bas (oui / non) | **Caméra au doigt** : choix : Oui, Non |
| Fondu | 1 | ✅ | Fondu | 2 → 2 | Opacité cible (0 à 1); Durée (secondes) | **Fondu** : objet; choix : Apparaître, Disparaître; une valeur (s) |
| Jouer sur la grille (aligner 3) | 1 | ✅ | Grille à aligner 3 | 2 → 2 | Position X du doigt; Position Y du doigt | **Grille à aligner 3** : objet; cases : Colonnes, Lignes |
| Mélanger les places | 1 | ✅ | Mélanger les places | 0 → 1 | — | **Mélanger les places** : cases : Tag |
| Obscurité et ambiance de lumière | 1 | ✅⚠ | Obscurité | 3 → 1 | Couleur de la nuit; Obscurité (%, 0 = plein jour, 100 = noir presque total); Change en (secondes : 30 = un vrai coucher de soleil) | **Obscurité** : une valeur (%) |
| Orienter vers | 1 | ✅⚠ | Orienter vers | 1 → 0 | Décalage d'angle (degrés) | **Orienter vers** : 2 objets |
| Remplir la grille | 1 | ✅⚠ | Remplir la grille | 3 → 2 | Colonnes; Lignes; Objets modèles (noms séparés par des virgules) | **Remplir la grille** : objet; cases : Colonnes, Lignes |
| Rotation | 1 | ✅ | Régler l'angle | 1 → 1 | Angle (degrés) | **Régler l'angle** : objet; une valeur (°) |
| Selon la valeur | 1 | ✅⚠ | Selon la valeur | 7 → 3 | Valeur à tester; Cas 1; Cas 2; Cas 3; Cas 4; Cas 5; Cas 6 | **Selon la valeur** : une variable; cases : Cas 1, Cas 2 |
| Si l'objet sort de l'écran | 1 | ✅⚠ | Si hors de l'écran | 1 → 0 | Marge (pixels) | **Si hors de l'écran** : objet |
| Ajouter au texte |  | ✅ | Ajouter au texte | 1 → 1 | Texte à ajouter | **Ajouter au texte** : objet; cases : Le texte |
| Ajouter à l'inventaire |  | 🟠 | Ajouter à la liste | 0 → 2 | — | **Ajouter à la liste** : une variable; 1 case(s) à écrire |
| Aller à la scène (par son nom) |  | 🟠 | Aller à la scène (choisie dans la liste, pas par son nom) | 1 → 1 | Nom de la scène | **Aller à la scène** : liste : scenes |
| Animer un personnage |  | ❌ | — |  | Personnage; Aller à… ((ne pas changer), à gauche, au centre, à droite); Taille (100 = normale, 120 = plus grande); Nombre de petits sauts; Durée (secondes); Allure du mouvement (régulier, doux, vif puis doux, dépasse un peu, rebond); Secousse (il tremble) (Non, Oui); Attendre la fin avant la suite (Non, Oui) | — |
| Annuler le déplacement |  | ✅ | Revenir à sa place | 0 → 0 | — | **Revenir à sa place** : objet |
| Appliquer des données (unité, arme) |  | 🟠 | Remplir depuis le tableau | 1 → 2 | Nom dans donnees.txt (ex. Chevalier) | **Remplir depuis le tableau** : objet; liste : tableaux; cases : Ligne |
| Arrêter l'objet |  | ✅ | Arrêter | 0 → 0 | — | **Arrêter** : objet |
| Arrêter le mouvement |  | 🟠 | Arrêter | 0 → 0 | — | **Arrêter** : objet |
| Arrêter le parcours |  | 🟠 | Arrêter | 0 → 0 | — | **Arrêter** : objet |
| Au Survol |  | 🟠 | Tant qu'on touche l'écran + Si se touchent | 0 → 0 | — | **Tant qu'on touche l'écran** : aucun réglage — **Si se touchent** : 2 objets |
| Avancer en continu |  | ✅ | Avancer | 1 → 1 | Vitesse | **Avancer** : objet; une valeur (m/s) |
| Bloquer / débloquer l'objet |  | ❌ | — |  | Verrouillé (oui / non) | — |
| Calcul |  | ✅ | Calcul | 3 → 3 | A; Opération (+, -, ×, ÷); B | **Calcul** : choix : A + B, A − B, A × B, A ÷ B, Coller A et B, Le plus petit, Le plus grand; 2 case(s) à écrire |
| Centrer sur sa case |  | ✅ | Centrer sur sa case | 0 → 0 | — | **Centrer sur sa case** : objet |
| Changer de scène |  | ✅ | Aller à la scène | 0 → 1 | — | **Aller à la scène** : liste : scenes |
| Changer le modèle de particules |  | 🟠 | Particules | 1 → 1 | Modèle (Explosion, Étincelles, Poussière, Fumée, Feu, Pluie, Neige, Confettis, Traînée, Sillage, Hyperespace, Lignes de vitesse, Onde de choc) | **Particules** : objet; choix : Feu, Fumée, Étincelles, Magie, Pluie, Neige, Bulles, Traînée, Arrêter |
| Charger les variables depuis un fichier |  | 🟠 | Reprendre la partie | 2 → 0 | Nom de la sauvegarde; Variables (vide = toutes) | **Reprendre la partie** : aucun réglage |
| Collision A/B |  | ✅ | Quand se touchent | 0 → 1 | — | **Quand se touchent** : 2 objets; choix : Cet objet seulement, Tous ses pareils |
| Colonne d'un objet |  | ✅ | Case d'un objet | 0 → 1 | — | **Case d'un objet** : objet; choix : Colonne, Ligne |
| Combiner deux objets |  | ❌ | — |  | Nom de l'objet résultat | — |
| Couleur d'équipe (remplace le rose du dessin) |  | ❌ | — |  | Couleur de l'équipe; Couleur à remplacer dans le dessin (rose par défaut); Tolérance (1 à 100) : plus haut = remplace aussi les couleurs proches; Nuances gardées (1 à 100) : 100 = tous les ombrages de cette teinte, petit = seulement la couleur exacte du repère | — |
| Couper une liaison |  | ✅⚠ | Couper les liaisons | 2 → 0 | Nom de la liaison à couper; Ou : nom d'un objet dont on coupe toutes les liaisons | **Couper les liaisons** : objet |
| Coût du terrain de la case touchée |  | ❌ | — |  | — | — |
| Créer un objet |  | ✅⚠ | Faire apparaître | 2 → 0 | Position X; Position Y | **Faire apparaître** : 2 objets |
| Créer une copie de l'objet |  | ✅ | Créer une copie à | 2 → 2 | Position X; Position Y | **Créer une copie à** : objet; cases : X, Y |
| Distance entre 2 objets |  | ✅ | Distance entre | 0 → 0 | — | **Distance entre** : 2 objets |
| Donner un état (poison, lent…) |  | ❌ | — |  | Nom de l'état (ex. Poison ; réglé dans donnees.txt); Durée en tours (vide = celle de donnees.txt); Dégâts à chaque tour (vide = donnees.txt); Statistique modifiée (ex. mouvement ; vide = donnees.txt); Changement de cette statistique (ex. -2) | — |
| Début de Glisser |  | ✅ | Quand on prend un objet | 0 → 1 | — | **Quand on prend un objet** : objet; choix : Cet objet seulement, Tous ses pareils |
| Défense du terrain sous un objet |  | ❌ | — |  | — | — |
| Défilement du décor (profondeur) |  | ✅ | Défilement du décor | 1 → 1 | Vitesse du décor (1 = normale, 0.5 = plus lent, effet lointain) | **Défilement du décor** : objet; une valeur (%) |
| Définir la Progression |  | ✅ | Modifier la progression | 1 → 2 | Nouvelle progression | **Modifier la progression** : objet; choix : Régler à, Ajouter; cases : Valeur |
| Définir la hauteur de cases |  | ❌ | — |  | Colonne de départ; Ligne de départ; Nombre de colonnes; Nombre de lignes; Hauteur (0 = plat) | — |
| Déplacer le pion d'une case |  | ✅⚠ | Avancer d'une case | 3 → 1 | Direction (Haut, Bas, Gauche, Droite); Vitesse; Ces tags bloquent le chemin (autres unités, séparés par une virgule) | **Avancer d'une case** : objet; choix : À droite, À gauche, En haut, En bas |
| Désélectionner |  | ✅ | Désélectionner | 0 → 0 | — | **Désélectionner** : aucun réglage |
| Détruire les copies d'une scène |  | 🟠 | Retirer la scène placée | 0 → 1 | — | **Retirer la scène placée** : liste : scenes |
| Effet Miroir / Inverser |  | ✅ | Miroir | 1 → 1 | Axe (Horizontal, Vertical) | **Miroir** : objet; choix : Gauche / droite, Haut / bas, À l'endroit |
| Effet de zone autour d'un objet |  | 🟠 | Dégâts autour (dégâts seulement) | 8 → 2 | Effet (Dégâts, Soin, Donner un état); Force (dégâts ou soin); Rayon en cases; Tags touchés (vide = tout le monde); Nom de l'état (si l'effet donne un état); Baisse par case de distance (% de la force); Forme (En losange (pas), En carré (avec les diagonales)); Touche aussi l'objet au centre (Oui, Non) | **Dégâts autour** : objet; cases : Mètres, Dégâts |
| Enlever le brouillard de guerre |  | ❌ | — |  | — | — |
| Explosion (souffle physique) |  | ✅⚠ | Explosion | 5 → 1 | Centre : position X (vide = au centre de l'objet); Centre : position Y (vide = au centre de l'objet); Rayon du souffle (pixels); Force au centre (vitesse donnée, pixels par seconde); Seulement les objets de ce tag (vide = tous) | **Explosion** : objet; une valeur (force) |
| Fermer le HUD |  | ✅ | Fermer le HUD | 0 → 0 | — | **Fermer le HUD** : aucun réglage |
| Filtre Couleur |  | 🟠 | Changer la couleur (teinte) | 1 → 1 | Filtre (Aucun, Noir et Blanc, Sepia, Inversion) | **Changer la couleur** : objet; cases : Couleur (#rrggbb) |
| Fin de Clic |  | ✅ | Fin du toucher | 0 → 0 | — | **Fin du toucher** : aucun réglage |
| Fin de Glisser |  | ✅ | Quand on lâche un objet | 0 → 1 | — | **Quand on lâche un objet** : objet; choix : Cet objet seulement, Tous ses pareils |
| Fin de Survol |  | ❌ | — |  | — | — |
| Flou de l'objet |  | ❌ | — |  | Force du flou (en pixels, 0 = net) | — |
| Fuir un objet |  | ✅ | Fuir | 1 → 1 | Vitesse | **Fuir** : 2 objets; une valeur (m/s) |
| Gagner de l'expérience |  | ❌ | — |  | Expérience gagnée; Expérience pour passer au niveau 2 (x niveau ensuite); Gains à chaque niveau (ex. vie=2, attaque=1) | — |
| Hauteur de la case sous un objet |  | ❌ | — |  | — | — |
| Hauteur de la case touchée |  | ❌ | — |  | — | — |
| Jouer comme un ordinateur (IA) |  | ❌ | — |  | Tags des ennemis (ex. joueur); Style de jeu (Agressif (le plus de dégâts), Prudent (évite la riposte), Défensif (aime le bon terrain)); Vitesse du déplacement; Autres tags qui bloquent le chemin (ex. ennemi : ses propres alliés) | — |
| Lancer (angle et vitesse) |  | ✅ | Pousser (angle, force) |  | Angle (degrés : 0 = droite, -90 = haut, 90 = bas, 180 = gauche); Vitesse de départ (pixels par seconde); Comment (Remplacer la vitesse, Ajouter à la vitesse) |  |
| Lancer un de mes nœuds |  | ✅ | Lancer mon nœud | 1 → 1 | Fonction | **Lancer mon nœud** : choix : fonctions |
| Lier deux objets |  | ✅ | Accrocher à | 0 → 1 | — | **Accrocher à** : 2 objets; choix : Accrocher, Décrocher |
| Ligne d'un objet |  | ✅ | Case d'un objet | 0 → 1 | — | **Case d'un objet** : objet; choix : Colonne, Ligne |
| Mettre devant / derrière |  | ✅ | Devant / derrière |  | Profondeur (plus grand = devant) |  |
| Mettre le jeu en pause |  | ✅ | Pause du jeu | 0 → 1 | — | **Pause du jeu** : choix : Mettre en pause, Reprendre |
| Mettre à jour le brouillard de guerre |  | ❌ | — |  | Tags de l'équipe qui voit (ex. joueur); Tags des ennemis à cacher hors de vue (ex. ennemi); Vision par défaut en cases (sinon la statistique « vision » de l'unité); Obscurité des cases inconnues (0 à 100); Garder en mémoire les cases déjà vues (Oui, Non) | — |
| Mélange des couleurs (effet lumineux) |  | 🟠 | Effet lumineux (oui / non) | 1 → 1 | Filtre (Aucun, Éclaircir, Assombrir, Lumière douce, Inversion) | **Effet lumineux** : objet; choix : Oui, Non |
| Mélanger la grille |  | ❌ | — |  | — | — |
| Mémoriser la position |  | ✅ | Mémoriser sa place | 0 → 0 | — | **Mémoriser sa place** : objet |
| NoeudEventBoutonAction |  | ✅ | Bouton appuyé (« Action ») | 0 → 1 | — | **Bouton appuyé** : choix : Gauche, Droite, Saut, Action |
| NoeudEventSecousse |  | ✅ | Appareil secoué | 0 → 0 | — | **Appareil secoué** : aucun réglage |
| Nombre aléatoire |  | ✅ | Tirer au hasard | 1 → 3 | Entre (min, max) | **Tirer au hasard** : une variable; cases : De, À |
| Nombre au hasard |  | ✅ | Nombre au hasard | 2 → 2 | De; À | **Nombre au hasard** : 2 case(s) à écrire |
| Numéro du tour |  | ✅ | Tour de jeu | 0 → 1 | — | **Tour de jeu** : choix : Joueur en cours, Numéro du tour |
| Ombre sous l'objet |  | ✅⚠ | Ombre au sol | 4 → 1 | Ombre (Oui, Non); Force de l'ombre (%); Largeur de l'ombre (% de l'objet); Décalage vertical (pixels, négatif = vers le haut) | **Ombre au sol** : objet; choix : Mettre, Enlever |
| Pas pour aller sur la case touchée |  | 🟠 | Distance en cases | 0 → 0 | — | **Distance en cases** : 2 objets |
| Pause de l'animation |  | 🟠 | Vitesse de l'animation (0) | 0 → 1 | — | **Vitesse de l'animation** : objet; une valeur (x) |
| Petit message en bas de l'écran |  | ✅ | Petit message | 1 → 1 | Message | **Petit message** : cases : Le texte |
| Placer sur une case (colonne, ligne) |  | ✅ | Placer sur la case | 2 → 2 | Colonne (0 = la première); Ligne (0 = la première) | **Placer sur la case** : objet; cases : Colonne, Ligne |
| Poursuivre un objet |  | ✅ | Poursuivre | 1 → 1 | Vitesse | **Poursuivre** : 2 objets; une valeur (m/s) |
| Pousser (force physique) |  | 🟠 | Pousser (angle, force) (toujours au centre) |  | Poussée vers la droite (négatif = vers la gauche); Poussée vers le bas (négatif = vers le haut); Comment (Poussée continue (à répéter à chaque image), Un coup (ajoute de la vitesse tout de suite)); Où pousser (hors du centre, l'objet se met à tourner) (Centre, Haut, Bas, Gauche, Droite, Coin haut gauche, Coin haut droit, Coin bas gauche, Coin bas droit); Le poids compte-t-il ? (Non : même effet sur un objet léger ou lourd, Oui : un objet lourd bouge moins) |  |
| Pousser selon un angle |  | ✅ | Pousser (angle, force) |  | Angle (0 = droite, 90 = bas); Force |  |
| Quitter le jeu |  | ✅ | Quitter le jeu | 0 → 0 | — | **Quitter le jeu** : aucun réglage |
| Reprendre l'animation |  | 🟠 | Vitesse de l'animation | 0 → 1 | — | **Vitesse de l'animation** : objet; une valeur (x) |
| Reprendre le jeu |  | ✅ | Pause du jeu (choix « Reprendre ») | 0 → 1 | — | **Pause du jeu** : choix : Mettre en pause, Reprendre |
| Restaurer l'état |  | 🟠 | Reprendre la partie | 0 → 0 | — | **Reprendre la partie** : aucun réglage |
| Retirer de l'inventaire |  | 🟠 | Retirer de la liste | 0 → 2 | — | **Retirer de la liste** : une variable; 1 case(s) à écrire |
| Retirer un état |  | ❌ | — |  | Nom de l'état (vide = tous) | — |
| Régler une liaison |  | ❌ | — |  | Nom de la liaison; Moteur : vitesse (0 = arrêter le moteur, vide = inchangée); Force du moteur (vide = inchangée); Raideur du ressort ou de la suspension (vide = inchangée); Nouvelle longueur (pixels, vide = inchangée); Nouvelle limite basse (vide = inchangée); Nouvelle limite haute (vide = inchangée); Limites ((ne pas changer), Enlever les limites) | — |
| Saisir avec le doigt (physique) |  | 🟠 | Suivre le doigt | 3 → 1 | Action (Saisir et tirer avec le doigt, Lâcher); Seulement les objets de ce tag (vide = tous); Souplesse de la prise (Souple (élastique), Normale, Ferme (colle au doigt)) | **Suivre le doigt** : objet; une valeur (m/s) |
| Salve de particules |  | ✅ | Salve de particules | 1 → 1 | Nombre de particules | **Salve de particules** : objet; choix : Explosion, Confettis, Étincelles, Poussière, Étoiles |
| Sauvegarder l'état |  | 🟠 | Garder la partie | 0 → 0 | — | **Garder la partie** : aucun réglage |
| Sauvegarder les variables dans un fichier |  | 🟠 | Garder la partie | 2 → 0 | Nom de la sauvegarde; Variables (vide = toutes) | **Garder la partie** : aucun réglage |
| Scène précédente |  | ✅ | Scène précédente | 0 → 0 | — | **Scène précédente** : aucun réglage |
| Scène suivante |  | ✅ | Scène suivante | 0 → 0 | — | **Scène suivante** : aucun réglage |
| Scène à rejouer (galerie) |  | ❌ | — |  | Début ou fin de la scène (Début de la scène (elle se débloque), Fin de la scène (retour à la galerie)); Nom de la scène (galerie) | — |
| Si / Sinon |  | ✅⚠ | Condition (sortie « sinon ») | 2 → 1 | Si (condition); Sinon si (condition) | **Condition** : 1 case(s) à écrire |
| Si cet objet est le sélectionné |  | ✅ | Si est sélectionné | 0 → 0 | — | **Si est sélectionné** : objet |
| Si dans l'inventaire |  | 🟠 | Si liste contient | 0 → 2 | — | **Si liste contient** : une variable; 1 case(s) à écrire |
| Si en mouvement |  | ✅ | Si en mouvement | 0 → 0 | — | **Si en mouvement** : objet |
| Si joystick |  | ✅ | Si joystick | 0 → 1 | — | **Si joystick** : choix : Gauche, Droite, Haut, Bas, Bougé |
| Si l'unité a l'état… |  | ❌ | — |  | Nom de l'état (vide = tous) | — |
| Si un objet est sélectionné |  | ✅ | Si un objet est sélectionné | 0 → 0 | — | **Si un objet est sélectionné** : aucun réglage |
| Soigner |  | ✅ | Soigner | 1 → 2 | Vie rendue | **Soigner** : objet; cases : Points, Maximum |
| Sortie de zone |  | ✅ | Ne se touchent plus | 0 → 1 | — | **Ne se touchent plus** : 2 objets; choix : Cet objet seulement, Tous ses pareils |
| Stopper les mouvements |  | 🟠 | Arrêter | 0 → 0 | — | **Arrêter** : objet |
| Sélectionner l'objet |  | ✅ | Sélectionner | 0 → 0 | — | **Sélectionner** : objet |
| Terrain de la case touchée |  | ❌ | — |  | — | — |
| Terrain sous un objet |  | ❌ | — |  | — | — |
| Transparence |  | ✅ | Opacité | 1 → 1 | Opacité (0 à 1) | **Opacité** : objet; une valeur (%) |
| Traverser l'écran |  | ✅ | Traverser l'écran | 0 → 1 | — | **Traverser l'écran** : objet; choix : Oui, Non |
| Valeur d'un objet |  | ✅ | Valeur d'un objet | 1 → 1 | Quoi (@proprietes) | **Valeur d'un objet** : objet; choix : Position X, Position Y, Taille, Angle, Vitesse X, Vitesse Y, Vie, Opacité, Position Z (3D), Largeur, Hauteur, Visible, Progression |
| Valeur d'une variable |  | ✅ | Valeur de variable | 0 → 1 | — | **Valeur de variable** : une variable |
| Vitesse de l'animation |  | ✅ | Vitesse de l'animation | 1 → 1 | Vitesse (images/seconde) | **Vitesse de l'animation** : objet; une valeur (x) |
| Vitesse du jeu (ralenti) |  | ✅ | Vitesse du jeu | 1 → 1 | Vitesse (1 = normal, 0.5 = ralenti) | **Vitesse du jeu** : une valeur (x) |
| À chaque nouvelle scène |  | 🟠 | Au démarrage (de chaque scène) | 0 → 0 | — | **Au démarrage** : aucun réglage |
| Éteindre la lumière de l'objet |  | ✅ | Lumière (rayon 0) | 0 → 1 | — | **Lumière** : objet; une valeur (m) |
