# Sortie de YopD sur Google Play : ce qu'il faudra faire et comment

Discussion du 14/12/2026 avec l'utilisateur. **Rien n'est décidé** : ce fichier sert à se souvenir des pistes, pour choisir
le moment venu. La liste de sortie de Yop2D Next (prévue sur la même fiche Google Play) est dans `SORTIE.md`.

## Pourquoi on y pense

- Le Yop2D actuel (sur Google Play) a surtout des problèmes de **mémoire**, en général sur des **appareils d'entrée de gamme**
  (message de Google « trop de plantages » en novembre 2026). Même Next a planté sur un Galaxy A25 (Grand Prix en 3D).
- YopD (moteur sur Urho3D, dépôt privé `zinzin66/yopd`) est **plus léger** : il devrait mieux marcher sur ces appareils.
- Le public de Yop2D (enfants, écoles, tablettes pas chères) a souvent ce genre d'appareil. Une appli stable est aussi mieux
  placée dans les recherches de Google Play.

## Les deux façons de sortir YopD

| | **Piste A : même fiche** (YopD remplace Yop2D) | **Piste B : appli séparée** (on repart de zéro) |
|---|---|---|
| Avis, téléchargements, place dans les recherches | gardés | tout recommence à zéro |
| Utilisateurs actuels | reçoivent YopD tout seuls, avec la mise à jour | choisissent de l'installer quand ils veulent |
| Projets des utilisateurs | DOIVENT s'ouvrir dans YopD | restent dans l'ancien Yop2D, qui marche toujours |
| Retour en arrière | impossible sur Google Play | pas besoin : l'ancien Yop2D est toujours là |
| Risque | élevé : un projet cassé = avis à une étoile | faible |
| Travail | compatibilité complète, bilan, sauvegarde | deux applis à garder un temps (l'ancienne gelée) |

**Règle de choix (décision de l'utilisateur, 14/12/2026)** : si rendre les projets compatibles est vraiment trop compliqué
(surtout les histoires, voir plus bas), on publie **2 versions** (piste B), même en repartant de zéro : il y a moins de risques.

**Attention** : Next devait prendre la place de Yop2D sur la même fiche. Une seule appli peut le faire : si YopD prend la fiche
(piste A), Next ne peut plus la prendre. Il faut choisir LE successeur avant de commencer.

## Étape 1 : vérifier où en est YopD (à faire en premier, pour les deux pistes)

### Les nœuds
- [ ] Tous les nœuds du Yop2D actuel existent-ils dans YopD ? **L'utilisateur pense que oui : à vérifier.**
  Comment : comparer la liste du Yop2D actuel avec celle de YopD. Liste du Yop2D actuel = `aide/noeuds/fr/` du site
  (tous les nœuds SAUF ceux de `next_seulement` dans `aide/source/nouveautes.json`, qui sont propres à Next), ou
  `catalogue_noeuds.json` du dépôt `yop2d-moteur` (branche `mise-a-jour-1-0`). Les 18+ événements sont dans
  `EVENEMENTS` de `outils/generer_aide_noeuds.py`.
- [ ] Pour chaque nœud : mêmes réglages (un réglage manquant = un projet qui ne marche plus pareil).
- [ ] Les formules (`random(a, b)`, `fps`, `delta`, variables…) donnent le même résultat.
- [ ] Les variables : Locales (une par objet), Globales, sauvegarde / chargement.

### Le reste du moteur
- [ ] Les effets (particules, filtres d'écran, transitions, électrocution, tremblement…) : l'utilisateur dit « plusieurs » sont faits : faire la liste de ceux qui manquent.
- [ ] Les comportements (⚙ Comportement de l'objet : plateforme, vue de dessus, Patrouille…).
- [ ] Les zones de contact, y compris les zones à plusieurs points.
- [ ] Les tuiles, la vue isométrique, la caméra (suivre, limites), les écrans en portrait.
- [ ] Les outils : Musique, Bruitage, Mouvement, Planche, Atelier personnage, Démarrage, Titre, Texte, icône du jeu.
- [ ] **L'export des jeux des utilisateurs** (APK, et jeu web depuis la 1300) : sans lui, pas de sortie.
- [ ] Les 10 langues du Yop2D actuel (+ fa et id si on suit la règle des 12 langues de Next).
- [ ] Ce que le moteur télécharge sur le site : exemples (`exemples/exemples.json`), packs, prefabs. YopD lit pour l'instant
      `yopd/projets.json` : décider si YopD lit aussi les exemples / packs / prefabs du Yop2D actuel (formats différents).

### Le point qui inquiète : les histoires (Novel)
Dans le Yop2D actuel, une histoire à choix est faite avec des **nœuds** : Dire une phrase, Poser un choix, Changer le décor,
Montrer / cacher un personnage, Terminer l'histoire, Amitié (cœurs), Si l'amitié…, Animer un personnage, Mode roman,
Scène à rejouer, + écran titre, galerie, sauvegardes, fiches Personnage, Style des dialogues.
Dans YopD, le mode Novel marche **autrement** (carte de l'histoire, suite d'images, image en grand : voir `PROJET_NOVEL_YOPD.md`).

Deux solutions, de la plus simple à la plus compliquée :
1. **Garder les anciens nœuds d'histoire dans YopD** (pour les projets 2D). Un ancien projet d'histoire s'ouvre comme un
   projet 2D normal et marche comme avant ; le mode Novel sert aux NOUVELLES histoires. Pas de traduction d'un format à l'autre.
   C'est la solution conseillée si ces nœuds existent déjà dans YopD (à vérifier avec la liste des nœuds).
2. **Transformer** un ancien projet d'histoire en histoire Novel (chaque suite de « Dire une phrase » devient un moment de la
   carte, chaque « Poser un choix » devient des fils). Beaucoup plus difficile, et les projets faits à la main ne suivent pas
   toujours un ordre propre. À ne faire que si la solution 1 est impossible.

Projets d'essai pour les histoires : exemples Firefly Night, « Hana a une question urgente », « Hana et le moustique »,
modèle « Histoire à choix », projet du guide « Ma première histoire », et de vrais projets d'utilisateurs (demander sur Discord).

### YopD est-il vraiment plus léger ? (mesurer, ne pas supposer)
- [ ] Essayer YopD et le Yop2D actuel sur le même appareil d'entrée de gamme, avec le même projet : mémoire, plantages, lenteurs.
- [ ] Rappel : une partie des anciens plantages venait de défauts (boucle de nœuds sans « Attendre », sons préparés trop
      lentement = ANR), pas seulement de la mémoire. Vérifier que YopD a aussi ces protections.
- [ ] Le canal « Tests fermés » de la console Google Play fournit un **rapport de pré-lancement** (essais sur de vrais appareils).

## Piste A : YopD remplace Yop2D sur la même fiche

### Avant
- [ ] Dans l'ancien Yop2D, publier d'abord une petite mise à jour avec un bouton **« Sauvegarder tous mes projets »**
      (un zip dans les Téléchargements). Raison : si un utilisateur désinstalle pour revenir à l'ancienne version, les projets
      rangés dans la partie privée de l'appli sont EFFACÉS.
- [ ] Identité de l'appli (sinon Google refuse) : même nom de paquet `com.ludexa.moteur`, même clé de signature,
      numéro de version (« version code ») plus grand que la dernière version de Yop2D sur Google Play (1254 ou plus), paquet AAB.

### Ouvrir un ancien projet dans YopD
- [ ] YopD retrouve tout seul les projets de l'ancien Yop2D, sans que l'utilisateur les cherche.
- [ ] **Le projet d'origine n'est jamais modifié ni effacé** : YopD travaille sur une copie.
- [ ] Un **bilan clair** à l'ouverture : « Tout est repris » ou « 95 % repris, 3 choses à refaire : … ».
- [ ] Un nœud inconnu ne disparaît pas : il devient un nœud visible « ⚠ À refaire » qui garde son ancien nom et ses réglages.
- [ ] Tester avec beaucoup de vrais projets (pas seulement les exemples), dont des histoires.

### Sortie
- [ ] Test fermé (1 à 2 semaines), puis production avec **déploiement progressif** : 5 %, 20 %, 50 %, 100 %, 2 ou 3 jours à
      chaque palier, en regardant Android vitals, les avis et Discord. Problème grave : « Arrêter le déploiement ».
- [ ] Notes de version simples : « Yop2D devient YopD : plus léger, vos projets sont gardés ».

## Piste B : YopD en appli séparée

- [ ] Nom de l'appli et nouveau nom de paquet (différent de `com.ludexa.moteur`) : à décider.
- [ ] Nouvelle fiche Google Play : description, captures, « Sécurité des données », classification du contenu.
- [ ] Test fermé : Google demande sans doute de refaire un test avec des testeurs avant la production (comme la première fois
      avec 12 testeurs) : vérifier dans la console.
- [ ] L'ancien Yop2D est **gelé** : seulement les corrections de gros plantages, plus de nouveautés.
- [ ] Une mise à jour de l'ancien Yop2D avec un bandeau « Essayez YopD, plus léger » (lien vers la nouvelle fiche).
- [ ] Facultatif mais utile : dans YopD, « Importer un projet Yop2D » avec le même bilan que la piste A (copie, « ⚠ À refaire »).
- [ ] Plus tard, quand la plupart des utilisateurs sont passés à YopD : arrêter l'ancien Yop2D (le retirer de la vente ;
      ceux qui l'ont gardent l'appli).

## Le site (pour les deux pistes)

- [ ] Beaucoup de travail du site a été fait pour Next : aide des nœuds (`next_seulement`), fiches « Comment faire », pages de
      questions, `aide_next/`, `modeles/`, `exemples_next/`, `guides_next/`, `musiques/`, `packs_itch/`. Si YopD est le
      successeur : vérifier ce qui reste vrai pour YopD (noms des boutons et des nœuds), adapter le reste.
- [ ] Accueil (12 langues), comparatif, FAQ, `llms.txt`, `llms-full.txt`, page confidentialité, sitemap.
- [ ] Piste B : pendant un temps, le site parle des deux applis (laquelle choisir, comment passer de l'une à l'autre).
- [ ] Mettre à jour `CLAUDE.md` du site avec la décision prise.

## Décisions à prendre

- [ ] Qui remplace Yop2D : Next ou YopD ?
- [ ] Piste A ou piste B (après l'étape 1 : liste des nœuds et des histoires vérifiée).
- [ ] Histoires : garder les anciens nœuds d'histoire dans YopD (conseillé) ou transformer les projets ?
- [ ] Nom de l'appli (piste B).
- [ ] Langues de YopD (10 ou 12).
