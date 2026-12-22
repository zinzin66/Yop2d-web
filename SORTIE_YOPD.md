# Sortie de YopD sur Google Play : ce qu'il faudra faire et comment

Discussion du 14/12/2026 avec l'utilisateur.

> **DÉCISION DU 22/12/2026 : PISTE B, YOPD EN APPLI SÉPARÉE.** L'ancien Yop2D reste sur sa fiche et continue de marcher.
> Pourquoi : deux vrais projets importés dans YopD ce jour-là (« Space 1 », 1165 nœuds ; « Nexus UI », 181 nœuds) ont montré
> 9 différences de comportement, aucune visible dans le bilan « 100 % des nœuds repris » ; le petit projet marche après
> corrections, le gros reste lent à ouvrir (30 s sur tablette) et imparfait. Remplacer Yop2D sur la même fiche aurait cassé
> des projets d'utilisateurs sans retour possible. L'import d'un projet Yop2D dans YopD reste un **essai** (« ça peut marcher,
> ton projet d'origine n'est pas touché »), jamais une promesse. Le chantier « import » est arrêté (« plus tard ou jamais ») ;
> détail dans `COMPATIBILITE_YOP2D.md` du dépôt yopd. La piste A ci-dessous est gardée pour mémoire.

Ce fichier garde les pistes étudiées. La liste de sortie de Yop2D Next (prévue sur la même fiche Google Play) est dans `SORTIE.md`.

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

## Vérification du 14/12/2026 : les problèmes du Yop2D actuel sur Google Play, regardés dans le code de YopD

Liste des problèmes = rapports Google (Android vitals) et Aptabase notés dans `CLAUDE.md` du dépôt `yop2d-moteur`
(octobre-novembre 2026). Code de YopD lu sur la branche `yopd` (commit 696768e).

### Déjà protégé dans YopD (rien à faire)
- **Boucle de nœuds sans « Attendre »** (5 plantages « StackOverflowError » du Yop2D actuel) : YopD exécute les nœuds sans s'appeler
  lui-même ; 2000 nœuds par suite et 30 000 par image au plus : le jeu ralentit mais ne plante pas.
- **Scène qui se relance à son démarrage** (gel du Yop2D actuel) : le changement de scène est fait à l'image suivante, pas de gel.
- **Fichiers abîmés ou piégés** (script collé qui n'est pas un script, projet coupé, image géante, faux son) : garde-fous du 09/12
  (`ChargerJson`, images 4096 px au plus, import Android réduit à 2048 px, WAV « 4 Go » refusé, MODE SECOURS si YopD se ferme à
  l'ouverture d'un projet).
- **Vignettes et sons qui bloquaient l'écran** (« L'application ne répond plus ») : vignettes réduites à 96 px et gardées ;
  musiques MP3 lues petit à petit. Et YopD fait son travail en dehors du fil qui reçoit les touchers (architecture SDL) : le message
  « ne répond plus » de Google est beaucoup moins probable.
- **Export APK sur Android 7** (plantage « Base64 ») : YopD signe les jeux avec son propre code, sans cette bibliothèque.
- **Statistiques** : PostHog en place, avec un signal quand YopD s'est fermé tout seul pendant l'ouverture d'un projet.
- **Pages mémoire de 16 Ko** (exigence Google) : réglage présent.

### À corriger dans YopD avant Google Play
1. ✅ **FAIT le 14/12/2026** (`MemoireImagesYop.inl`, commit 061f032 de `yopd`, sans APK : à essayer dans le prochain essai). ★★★ **LA MÉMOIRE DES IMAGES** (le vrai risque sur les appareils d'entrée de gamme) : à l'ouverture d'un projet, YopD charge
   TOUTES les images du projet (jusqu'à 2000), en taille réelle, avec leurs copies réduites (+33 %), et les garde jusqu'à la fermeture.
   Même chose dans un jeu exporté. Exemple : une histoire Novel avec 10 décors 1920 x 1080 et 30 poses de personnages ≈ 350 Mo
   de mémoire graphique, trop pour un téléphone de 2 ou 3 Go. Pistes : (a) pas de copies réduites pour les images 2D (-25 %) ;
   (b) charger seulement les images de la scène ouverte, libérer les autres au changement de scène ; (c) sur un appareil faible,
   réduire les grandes images (côté 2048 ou moins) ; (d) « Vérifier mon jeu » / Journal : « ce jeu utilise environ N Mo d'images ».
   Gros chantier : proposer le modèle Fable (règle de YopD).
   **Ce qui a été fait** : à l'ouverture d'un projet (et d'un jeu exporté), YopD ne lit plus que la TAILLE de chaque image. Une image
   est chargée seulement quand elle sert (un objet de la scène, un décor ou un personnage qui arrive). Quand les images chargées
   dépassent une limite choisie selon la mémoire de l'appareil (96 Mo pour 2 Go, 144 Mo pour 3 Go, 224 Mo pour 4 Go…), YopD rend
   celles que personne ne montre plus, les plus anciennes d'abord ; elles reviennent toutes seules si on en a de nouveau besoin.
   Les grandes images (plus de 1024 px) n'ont plus de copies réduites (-25 %). La bande « Mes images », la carte de l'histoire et les
   listes du mode Novel montrent de petites images au lieu des grandes. Fenêtre « Variables » pendant le jeu : nouvelle ligne
   « Images en mémoire : N Mo » (piste d). Contrôlé par le robot (piège `memoire_images` : 12 images, seules celles de la scène montrée
   restent chargées) et robot complet.
   **À savoir** : une image se charge au moment où elle apparaît (un grand décor peut faire une toute petite pause en arrivant, au
   lieu d'une longue attente à l'ouverture). **Pas fait** : réduire les grandes images sur un appareil faible (piste c, trop risqué
   pour l'instant) ; le paquet d'un jeu exporté est encore préparé en mémoire. **Pas essayé** sur un vrai appareil de 2 ou 3 Go.
2. ✅ **FAIT le 14/12/2026** (`NoeudsInconnusYop.inl` de `yopd`, sans APK : à essayer dans le prochain essai). ★★ **Nœud inconnu oublié en silence** (même défaut que le Yop2D actuel, noté le 24/10/2026) : un projet fait avec un YopD plus
   récent, ouvert dans un plus ancien, perd ses nœuds inconnus, et l'enregistrement les efface pour de bon (les 3 copies de secours
   limitent la casse). Garder le nœud tel quel, en gris « ⚠ inconnu ». Important aussi pour la compatibilité avec le Yop2D actuel.
   **Ce qui a été fait** : le nœud inconnu est gardé tel quel et réécrit à l'enregistrement, les fils vers lui aussi, son numéro est
   réservé ; un bandeau prévient à l'ouverture de la scène et au lancement du jeu : « ⚠ 1 nœud vient d'une version plus récente de
   YopD. Il est gardé, mais ne marche pas ici. Mettez YopD à jour. » (4 langues). Le nœud n'est pas dessiné (pas de carte grise : le
   bandeau suffit pour l'instant) et le jeu s'arrête à lui. Contrôlé par le robot (piège `noeuds_inconnus`).
3. ✅ **FAIT le 14/12/2026** (commit 2974ac2 de `yopd`, sans APK : à essayer dans le prochain essai). ★★ **Côté Android (MainActivity.kt)** : l'export APK, le téléchargement et l'ouverture d'un projet partagé n'attrapent que les
   « Exception » ; un manque de mémoire (OutOfMemoryError) dans ces tâches FERME YopD (c'est exactement le plantage Android 7 du
   Yop2D actuel). Attraper « Throwable ». L'export APK lit en plus tout le jeu en mémoire avant de l'écrire : lire fichier par fichier.
   Résultat : export d'un jeu avec une musique de 60 Mo réussi avec 32 Mo de mémoire (avant : échec avec 128 Mo), APK identique à
   l'ancien octet pour octet. Essai automatique : `outils_essai/export_apk/essai_memoire.sh` de YopD.
4. ✅ **FAIT le 14/12/2026** (commit 482b4cd de `yopd`, sans APK : à essayer dans le prochain essai). ★★ **Version Android visée** : `targetSdk = 35`. Google relève l'exigence chaque année (fin août) : vérifier dans la console
   (Yop2D Next visait Android 16). Version minimale : `minSdk = 24` (Android 7) alors que le Yop2D actuel est passé à Android 8
   (le 05/11/2026) : décider.
   **Ce qui a été fait** : YopD vise Android 16 (exigé par Google Play pour toute appli nouvelle ou mise à jour depuis le 31/08/2026)
   et demande Android 8 minimum (décision de l'utilisateur, comme le Yop2D actuel). Viser Android 16 changeait 2 choses, neutralisées
   (aussi dans les jeux exportés) : le bouton retour du téléphone arrive toujours au jeu, et le sens paysage / portrait est respecté sur
   tablette. Ces 2 réglages sont « temporaires » pour Google : à refaire avant de viser Android 17 (sans doute exigé fin août 2027).
   À essayer sur un appareil Android 16 : bouton retour dans un jeu, jeu en portrait sur tablette.
5. ✅ **FAIT le 14/12/2026** (`PlantagesYop.inl` de `yopd`, sans APK : à essayer dans le prochain essai). ★ **Plantage pendant le jeu ou l'édition** : seul un plantage pendant l'ouverture d'un projet est repéré. Un repère « YopD est
   ouvert » effacé à la fermeture normale dirait aussi les autres plantages ; y joindre la mémoire de l'appareil (2 Go, 3 Go…) pour
   savoir si ce sont les appareils faibles.
   **Ce qui a été fait** : un repère « YopD est ouvert » dit ce qu'on faisait (éditeur ou jeu, 2D ou 3D). Il est effacé quand YopD
   se ferme normalement et quand il passe derrière (Android peut alors le fermer sans que ce soit un plantage). S'il est encore là au
   démarrage suivant, YopD s'est fermé tout seul : un signal anonyme « error_occurred » part dans les statistiques (PostHog), avec la
   mémoire de l'appareil en Go. Le signal « yopd_ouvert » emporte aussi la mémoire : en comparant les deux, on saura si ce sont les
   appareils faibles qui plantent. À LA SORTIE : la page de confidentialité de YopD doit citer la mémoire de l'appareil (un nombre
   en Go, rien de personnel).

### À savoir pour la piste A / B
- Aujourd'hui YopD s'appelle `com.yopd.app` (= appli séparée, piste B). Piste A : il faudrait `com.ludexa.moteur`, la clé de
  Google Play de l'appli actuelle, et un numéro de version au-dessus de 1254 (aujourd'hui : numéro d'essai + 100, environ 260).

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

### Filet de sécurité : l'ancien Yop2D reste téléchargeable (idée de l'utilisateur du 15/12/2026, À FAIRE si on choisit la piste A)
S'il reste un risque qu'un projet passe mal dans YopD, l'aide de YopD propose un lien pour **télécharger l'ancien Yop2D**, en disant
clairement : solution PROVISOIRE, pour ne pas perdre un projet existant ; cet ancien Yop2D n'aura plus de mise à jour.
- [ ] Où mettre le lien : dans l'aide de YopD, dans le bilan affiché à l'ouverture d'un ancien projet (« 3 choses à refaire »), et
      sur le site (FAQ).
- [ ] ATTENTION, à préparer AVANT la sortie : deux applis qui portent le même nom de paquet (`com.ludexa.moteur`) ne peuvent pas être
      installées ensemble, et Android refuse d'installer une version plus ancienne par-dessus une plus récente. Pour revenir à
      l'ancien Yop2D il faudrait désinstaller YopD, ce qui EFFACE les projets. Il faut donc fabriquer une version spéciale de
      l'ancien Yop2D avec un AUTRE nom de paquet (par exemple « Yop2D classique »), qui s'installe À CÔTÉ de YopD.
- [ ] Où la ranger : fichier APK dans les Releases du dépôt public `zinzin66/yop2d` (hors Google Play), ou une deuxième fiche.
- [ ] Comment le projet y arrive : YopD garde les projets d'origine intacts (voir plus bas) ; un bouton « Exporter le projet
      d'origine (zip Yop2D) » dans YopD, puis « Importer » dans Yop2D classique.
- [ ] Texte à écrire (12 langues) : provisoire, plus de mise à jour, et « dites-nous ce qui ne marche pas » (Discord) pour que
      YopD soit corrigé.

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
- [x] Piste A ou piste B : **PISTE B choisie le 22/12/2026** (voir en tête). Texte d'origine : (après l'étape 1 : liste des nœuds et des histoires vérifiée).
      DIT PAR L'UTILISATEUR le 14/12/2026 : si on arrive à rendre les projets compatibles, YopD remplace directement Yop2D sur la
      même fiche (piste A) ; sinon appli séparée (piste B : plus long, classement à zéro). Travail en cours dans le dépôt `yopd` :
      `COMPATIBILITE_YOP2D.md` (nœuds et réglages comparés, sac de réglages des cartes, « repère du Yop2D actuel » = un projet venu
      de Yop2D garde ses pixels et son 0,0 en haut à gauche ; décision du 15/12 : façon B).
- [ ] Histoires : garder les anciens nœuds d'histoire dans YopD (conseillé) ou transformer les projets ?
- [ ] Nom de l'appli (piste B).
- [ ] Langues de YopD (10 ou 12).
