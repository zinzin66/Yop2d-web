# Listes de sortie (Google Play et site)

À relire le jour de la publication, dans l'ordre. Les demandes des utilisateurs sont dans `DEMANDES.md`.
Piste YopD (moteur plus léger) au lieu de Next, ou en appli séparée : `SORTIE_YOPD.md` (14/12/2026, rien de décidé).

# SORTIE DE YOP2D NEXT SUR GOOGLE PLAY (liste préparée le 03/12/2026)

Next REMPLACE l'appli actuelle sur sa fiche Google Play (même fiche, mêmes avis, mêmes utilisateurs). Une erreur toucherait donc
tout le monde : on avance par étapes, et on ne passe à l'étape suivante que si la précédente est propre.
Estimation (pas une promesse, notée le 28/11/2026) : version stable vers mi-février / mars 2027.

## Étape 1 : Next prêt pour les testeurs (dépôt privé `zinzin66/yop2d-next`)
- [ ] Statistiques PostHog en place ; dans PostHog, les événements arrivent sans personne identifiée.
- [ ] Garde-fous « appareil pas assez puissant » (`GARDE_FOUS.md` de Next) : sur un téléphone faible, message clair, pas de plantage.
- [ ] Tests de qualité (robot testeur de Next) sans problème grave connu.
- [ ] **Projets des utilisateurs** : un projet fait avec l'ancien Yop2D s'ouvre dans Next SANS RIEN PERDRE (images, sons, nœuds,
      scènes, variables). Tester avec plusieurs vrais projets, pas seulement les exemples. C'est le point le plus important.
- [ ] **Les projets déjà enregistrés sur la tablette** : après la mise à jour, Next retrouve tout seul les projets de l'ancienne appli
      (même endroit de rangement), sans que l'utilisateur ait à les chercher.
- [ ] Le mot « Godot » n'apparaît dans aucun texte visible (règle de Next).
- [ ] Les 12 langues sont complètes dans l'appli (fr, en, es, de, it, pt, ru, zh, ja, ar, fa, id).
- [ ] Les téléchargements depuis le site marchent : modèles (`modeles/`), exemples (`exemples_next/`), musiques (`musiques/`),
      guides pas à pas (`guides_next/`), packs, prefabs. Essayer aussi sans connexion : message gentil, pas de plantage.

## Étape 2 : l'identité de l'appli (sinon Google refuse la mise à jour)
- [ ] Même nom de paquet que l'appli actuelle : `com.ludexa.moteur`.
- [ ] Même **clé de signature** (clé d'envoi) que l'appli actuelle.
- [ ] Numéro de version (« version code ») PLUS GRAND que celui de la dernière version de l'ancien Yop2D sur Google Play (1254 ou plus).
- [ ] Paquet **AAB** (obligatoire sur Google Play).
- [ ] Version d'Android visée assez récente : Google relève ce niveau chaque année (la console Google Play le signale en rouge sinon).
- [ ] Version minimale d'Android et besoins de la 3D décidés et écrits : ils servent pour la fiche, le site et la FAQ.

## Étape 3 : test fermé (sur la même fiche Google Play)
- [ ] Envoyer l'AAB de Next dans le canal « Tests fermés » : seuls les testeurs reçoivent Next.
- [ ] Lire le **rapport de pré-lancement** de la console (plantages sur de vrais appareils, captures).
- [ ] Prévenir les testeurs (Discord) : quoi tester en priorité (ouvrir un ancien projet, la 3D, exporter un APK / un jeu web).
- [ ] Laisser au moins 1 à 2 semaines ; corriger, renvoyer un nouveau build si besoin.
- [ ] Facultatif : passer en « Test ouvert » (n'importe qui peut rejoindre depuis la fiche) pour essayer plus de téléphones différents.

## Étape 4 : fiche Google Play (console, par l'utilisateur)
- [ ] Description « 2D et 3D », sans le mot « Godot ».
- [ ] Nouvelles captures (dont la 3D) et, si possible, nouvelle vidéo de présentation.
- [ ] Formulaire **« Sécurité des données »** mis à jour (statistiques PostHog, nouveaux signaux de Next).
- [ ] Questionnaire de classification du contenu : à revérifier si des choses ont changé.
- [ ] Notes de version courtes et en clair : « Yop2D devient Yop2D Next : 2D et 3D, vos projets sont gardés ».

## Étape 5 : sortie pour tous, avec un déploiement progressif
- [ ] Publier en **production avec déploiement progressif** : 5 %, puis 20 %, puis 50 %, puis 100 %, en attendant 2 ou 3 jours
      à chaque palier.
- [ ] À chaque palier : regarder les plantages (*Android vitals*), les avis et Discord. En cas de problème grave :
      « Arrêter le déploiement » dans la console, corriger, renvoyer.
- [ ] Release GitHub dans `zinzin66/yop2d` (fichier nommé exactement `Yop2D.apk`) et itch.io : DÉCIDER avant si l'APK de Next y va
      (l'ancien Yop2D installé hors Google Play cherche ses mises à jour dans ces Releases : il proposerait alors Next).

## Étape 6 : le site, le jour où Next arrive à 100 % (ou dès le début du déploiement, à décider)
1. **Fusionner la PR #162** (brouillon « Yop2D Next : accueil, FAQ et textes pour les IA »), après l'avoir remise à jour avec `main`.
2. **Vider `next_seulement`** dans `aide/source/nouveautes.json`, puis relancer
   `python3 outils/generer_aide_noeuds.py <clone de yop2d-next>` → `python3 outils/generer_pages_noeuds.py`
   (les nœuds perdent le bandeau « Seulement dans Yop2D Next » et comptent dans le nombre de nœuds de l'accueil).
3. **Accueil « moteur 2D » → « 2D et 3D »** (les 12 pages d’accueil), comparatif, FAQ, `llms.txt`, `llms-full.txt` ;
   configuration conseillée pour la 3D écrite clairement ; phrase « bientôt dans Yop2D Next » retirée des accueils fa et id.
4. **Exemples de Next** (`exemples_next/`) : créer leur page HTML et les ajouter à `llms.txt` (pas faits tant que Next n'est pas sorti).
5. **Fiches « Comment faire », glossaire, dépannage** : décider si le bandeau « Pour Yop2D Next » reste ou disparaît
   (Next devient LE Yop2D).
6. **Page confidentialité** (`confidentialite.html`) : les nouveaux signaux de Next.
7. **Captures de l'accueil** (liste `IMAGES` de `generer_accueil.py`) : les remplacer par des captures de Next.
8. Relancer `python3 outils/generer_accueil.py` et `python3 outils/generer_llms_full.py`, vérifier une page de chaque sorte
   (accueil, un guide, aide des nœuds, page Exemples, `llms.txt`), puis fusionner. Le site est à jour 1 à 2 minutes après.

## Décisions à prendre avant ou ce jour-là
- [ ] Site mis à jour dès le début du déploiement progressif, ou seulement à 100 % ?
- [ ] `AFFICHER_APK` (aujourd'hui `False`).
- [ ] APK de Next dans les Releases de `zinzin66/yop2d` et sur itch.io : oui / non (voir Étape 5).
- [ ] **Kits payants** : 1 ou 2 kits mis en vente sur itch.io LE JOUR de la sortie (jamais avant), rien de payant dans l'appli
      (voir `DEMANDES.md`).
- [ ] Vidéo YouTube de la sortie : l'ajouter en tête de `VIDEOS` (`generer_accueil.py`) et dans les fichiers `outils/accueil/<langue>.json`.

## Après la sortie (par l'utilisateur)
- [ ] Annonces : Discord, Mastodon, devlog itch.io.
- [ ] Tableau de bord PostHog avec les vrais événements de Next.
- [ ] Une semaine après : plantages, avis, questions fréquentes sur Discord (→ nouvelles entrées de la page « dépannage »).

---

# ANCIEN MOTEUR (Java) : liste de la sortie 1.0.1238 / 1.0.1254 (FAITE, gardée pour mémoire)

Depuis le 02/12/2026, l'ancien Yop2D ne reçoit plus que des corrections de bugs. Mise à jour de cette partie : 05/11/2026.

## Avant la publication (côté moteur, par l'utilisateur et l'autre session)
- [ ] Le changement des statistiques (PostHog) et `minSdk 26` (abandon d'Android 7) sont faits dans le même build : voir `Doc/STATISTIQUES_POSTHOG.md` du dépôt privé du moteur.
- [ ] Build de test donné aux testeurs ; dans PostHog, l'événement `yop2d_ouvert` arrive sans personne identifiée.
- [ ] Build normal avec la case `aab` cochée ; récupérer `Yop2D.aab` dans les Releases du dépôt privé.
- [ ] Console Google Play : envoyer l'AAB, lire le **rapport de pré-lancement** (plantages sur de vrais appareils), regarder combien d'appareils ne recevront plus la mise à jour (Android 7).
- [ ] Publier avec un **déploiement progressif** : 20 à 50 % des joueurs, puis 100 % après 2 ou 3 jours sans hausse de plantages (*Android vitals*). En cas de bug grave : « Arrêter le déploiement ».
- [ ] Release GitHub « Latest » dans `zinzin66/yop2d` (fichier nommé exactement `Yop2D.apk`, tag `v1.0.<build>`) et itch.io : les installations hors Google Play y cherchent leurs mises à jour.

## Sur le site, le jour de la publication
1. **Fusionner la demande « brouillon »** du guide Tower defense (PR #118) : elle décrit l'outil Parcours, absent de la version Google Play actuelle. Y mettre la date du jour dans le sitemap si on veut.
2. **Vider la liste des nouveautés** : `aide/source/nouveautes.json` (`noms_en` vide, `depuis` vide). Les 64 nœuds cachés deviennent publics.
3. **Relancer les générateurs**, dans cet ordre (clone du moteur = `<moteur>`) :
   `python3 outils/generer_aide_noeuds.py <moteur>` → `python3 outils/generer_pages_noeuds.py` → `python3 outils/generer_guides.py <moteur>` → `python3 outils/generer_exemples.py` → `python3 outils/generer_accueil.py` → `python3 outils/generer_llms_full.py`.
4. **Exemples** : dans `outils/exemples/source.json`, mettre `moteur_min` = numéro du build de sortie pour les exemples récents (`hana_moustique`, `tower_defense`, `tactics_*`, `day_night`, `nuit_village`, `ui_kit`, `missile_tutorial`, `bounce`, `flock`, `crystal_breaker`). Puis `generer_exemples.py`. Le build de sortie doit être supérieur ou égal à 1235.
5. **Compteurs** à changer à la main (nombre de modèles du moteur : compter ceux qui ne sont pas des guides, 59 au 05/11/2026) :
   - `outils/accueil/<langue>.json` : « 50 modèles » (plusieurs endroits par langue, 9 langues) ;
   - `outils/generer_accueil.py` : lignes « 50 templates, 21 example games » (deux endroits) et « version 1.0, October 2026 ».
   - Le nombre de nœuds et d'exemples se met à jour tout seul. Vérifier le nombre de cartes de l'accueil.
6. **Android 8+** (abandon d'Android 7) : remplacer « Android 7+ » dans `outils/accueil/<langue>.json`, `generer_accueil.py`, les FAQ, `llms.txt` (par le générateur), la page testeurs (`generer_testeur.py`) et dans la section « Faits à respecter » de `CLAUDE.md`.
7. **Page confidentialité** (`confidentialite.html`, français et anglais, lignes qui citent Aptabase) : « Les statistiques sont reçues par PostHog, hébergé en Europe (Francfort). Le pays est estimé à partir de la connexion, sans conserver d'adresse IP. »
8. Régénérer, vérifier une page de chaque sorte (accueil, un guide, aide des nœuds, `llms.txt`), puis fusionner. Le site est à jour 1 à 2 minutes après.

## Décisions à prendre ce jour-là
- [ ] `AFFICHER_APK` (aujourd'hui `False` : le bouton « Télécharger l'APK » est caché de l'accueil).
- [ ] `FORMULAIRE_ENSEIGNANTS` (aujourd'hui vide : le bouton enseignants est caché ; il faut créer le formulaire).
- [ ] Wording des exemples : « 31 jeux d'exemple » ou « 20 jeux d'exemple, 11 de plus avec la mise à jour » (11 exemples demandent la nouvelle version tant qu'elle n'est pas publiée).
- [ ] Vidéo YouTube de la sortie : l'ajouter en tête de `VIDEOS` (`generer_accueil.py`) et dans les 9 fichiers `outils/accueil/<langue>.json`.

## À faire par l'utilisateur (hors dépôt)
- [ ] Fiche Google Play : « Android 8 ou plus », notes de version, captures si l'interface a changé.
- [ ] Page itch.io et devlog ; annonce Discord (anglais) et Mastodon.
- [ ] Console Google Play, 2 à 3 jours après : plantages, puis relever le déploiement à 100 %.
- [ ] Tableau de bord PostHog : le construire quand les vrais événements arrivent (demander la recette).

## Règle « version minimale » (08/11/2026, idée de l'utilisateur) : plus d'attente de la sortie pour publier une documentation
- On PUBLIE tout de suite le guide, la carte de l'accueil et la description du nœud d'une fonction qui existe déjà dans un build de test, avec le **numéro du PREMIER build qui la contient** (dernier nombre de la version : build 1262 = version 1.0.1262).
- Guide : `"depuis": 1262` dans `guides/source/<guide>/<langue>.json` (les 10 langues) → bandeau « Demande la version 1262 de Yop2D ou plus récente » (`gen.NOTICE`, `bandeau_version` de generer_guides.py).
- Nœud : `aide/source/nouveautes.json`, `"noms_en": {"nom anglais du nœud": build}` → même phrase au début de sa description (aide, pages `noeuds/`, llms.txt « [from version N] »).
- Accueil : une phrase « À partir de la version N » en fin de carte.
- **Rien à modifier le jour de la sortie** : un utilisateur dont la version est plus récente voit que la sienne est supérieure. Ne PAS vider `nouveautes.json`.
- Le numéro de build d'un test = `run_number` de l'action « Build Yop2D » (page Actions du dépôt privé), ou `versionName` dans l'APK de test.
- Premiers cas : capteurs (inclinaison 1255, secousse 1261, « Remettre l'inclinaison à zéro » 1262 → guide et carte « à partir de 1262 »).
