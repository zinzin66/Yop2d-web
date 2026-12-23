# YopD : grand nettoyage, page « Modules » et outil Musique

Mémoire du chantier (commencé le 23/12/2026, chat « Outils modulaires pour yopD »). À lire en premier par tout chat qui reprend.
Le code est dans le dépôt privé `zinzin66/yopd`. Cocher les cases et compléter « Où on en est » à chaque étape.

## Où on en est (23/12/2026)
- **Étape 1 (grand nettoyage) FAITE : essai 237 envoyé, 30,5 Mo au lieu de 82,5 Mo.** Validé et
  FUSIONNÉ dans `yopd` le 23/12/2026. Détails et règles : `NETTOYAGE.md` du dépôt yopd.
- `yopd` contient donc aussi tout l'essai 236 (poissons, Particules, Animation). Prochain essai = 238.
- Étapes 2 (page « Modules ») et 3 (outil Musique) : à décider par l'utilisateur.

## L'idée de l'utilisateur
Des outils installés comme des modules : celui qui en a besoin l'installe, les autres gardent un moteur léger, et on peut désinstaller.

## Ce qui a été conseillé (pas encore de réponse précise de l'utilisateur sur la page « Modules » et la Musique)
- **L'outil est dans YopD** (comme Pantin, Portrait) ; **ses instruments et sons sont le module** qu'on télécharge ou supprime.
  Sans le module, l'outil affiche « Télécharger les instruments ». Un outil tout nouveau demande donc une mise à jour de YopD.
- PAS d'outil écrit en scripts Lua : ils sont faits pour les jeux (arrêtés avec le jeu, aucun ordre pour dessiner une fenêtre ou
  écrire un fichier, volontairement). Il faudrait construire tout cela d'abord.
- PAS de code C++ téléchargé : interdit par Google Play hors du magasin.
- Un jeu ne dépend JAMAIS d'un module : la musique devient un vrai fichier son du projet.
- Modules rangés sur ce site, comme `yopd/projets.json` ; itch.io et Discord pour les annoncer ; bouton « Installer depuis un fichier »
  en secours. Seulement nos modules au début. Chaque module indique son essai minimum.

## Étape 1 : le grand nettoyage (FAIT le 23/12/2026)
- [x] Fichiers de démonstration retirés (`bin` : 87 -> 25 Mo) ; les ~60 programmes de démonstration et AngelScript ne sont plus dans l'APK
- [x] Robot : 490 cas (3 à refaire car leur police d'essai était partie ; remise à côté du robot, ils passent)
- [x] Un jeu 2D et deux jeux 3D exportés en APK, puis lancés sur l'ordinateur ; jeux web essayés (son, image, vidéo, script, 3D)
- [x] Essai 237 envoyé : 30,5 Mo (l'essai 236 : 82,5 Mo)
- [x] Validé par l'utilisateur sur son appareil (23/12/2026)
- [x] Fusionné dans `yopd` (23/12/2026)
- Le tri se fait maintenant avec `outils_essai/trier_fichiers.py` du dépôt yopd (celui de ce site, plus ancien, a été retiré).
- DÉCISION du 23/12/2026 : les polices chinoise et japonaise RESTENT dans YopD (on doit pouvoir démarrer tout de suite). Le lecteur de jeux web reste aussi.

## Étape 2 : la page « Modules » (maquette VALIDÉE, construite le 23/12/2026 pour l'essai 240, à essayer sur tablette)
- FAIT : 3 premiers modules (Bruitages, Effets spéciaux, Emojis). Code et détails : `MODULES.md` du dépôt yopd (`ModulesYop.inl`).
- La liste lue par YopD : `yopd/modules.json` + `yopd/module_<id>.png`, fabriqués par `python3 outils/generer_modules_yopd.py` à partir des packs
  (`packs/*.zip`, pas recopiés ; textes en 13 langues, id / tr / ar / fa traduits par Claude, PAS RELUS). Le robot des packs le relance tout seul.
  Nouveau module = une entrée dans MODULES de ce script.
- 23/12/2026 (soir) : l'utilisateur a vu l'onglet (« L'onglet est bien »). + Personnages pour histoires, Héros et monstres animés, Donjon à construire
  (`outils/creer_modules_packs_yopd.py`), sans nouvel APK (essai 240 et suivants).
- REMARQUE de l'utilisateur : une fois le module installé, on ne voit pas comment accéder à son contenu. PROPOSÉ (pas encore décidé) : une phrase
  dans l'onglet après l'installation, et un bouton « Bibliothèque YopD » dans la fenêtre Assets.
- 23/12/2026 : MAQUETTE montrée à l'utilisateur, validée (`maquettes/page_modules.html`, branche `zinzin/page-modules` de yopd) : 3e onglet
  « Modules » de l'accueil, même dessin que « Exemples » ; filtres dont « Installés », panneau Installer / Mettre à jour / Supprimer,
  progression, « Installer un fichier (zip)... », écran « Il manque les instruments » de l'outil Musique, page sans Internet.
- Installer, supprimer, mettre à jour, voir la place prise.
- Déjà là : `Telecharger(...)`, la lecture de `projets.json`, l'ouverture des zips. Attention : un seul téléchargement à la fois,
  et l'attente s'arrête au bout de 60 secondes (trop court pour un gros module).
- Numéros du menu Outils : 26 = Particules, 30 = Animation ; prendre 31 ou plus.

## Étape 3 : l'outil Musique (à décider ; gros chantier, PROPOSER FABLE)
- Fichier de code neuf à part (`.inl`), petits crochets dans `Yop2DMaquette.cpp` (règle des chats en parallèle).
- Jouer les notes : TinySoundFont (MIT) + une banque d'instruments libre = le module (voir `OUTILS_LIBRES.md` de yopd ; licences à revérifier).
- MANQUE : YopD lit OGG, WAV et MP3 mais ne sait PAS fabriquer un OGG. En WAV, une minute de musique stéréo = environ 10 Mo, contre
  environ 1 Mo en OGG. Piste : ajouter libvorbis (licence BSD, à revérifier).
- Modèles de départ : les 10 musiques de `musiques/*.musique.json` de ce site (pistes mélodie, accords, basse, batterie).
- L'outil Musique du Yop2D actuel et le guide `guides/musique.html` servent d'exemple pour l'écran.
- Interface dans les 13 langues de YopD ; textes ajoutés à la FIN des fichiers de langues.

## Autres modules possibles plus tard
Bruitages (sfxr), gros packs d'images ou de modèles 3D, personnages animés.
