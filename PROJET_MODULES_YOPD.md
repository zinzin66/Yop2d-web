# YopD : grand nettoyage, page « Modules » et outil Musique

Mémoire du chantier (commencé le 23/12/2026, chat « Outils modulaires pour yopD »). À lire en premier par tout chat qui reprend.
Le code est dans le dépôt privé `zinzin66/yopd`. Cocher les cases et compléter « Où on en est » à chaque étape.

## Où on en est (23/12/2026)
- Étude du code FAITE, en lecture seule. RIEN n'est encore modifié dans YopD.
- **On attend** que le chat « Outil d'animation par clés yopD » (session_01WZF4Z2CVWpYzUej9QNdEUJ) finisse l'essai 236
  (poissons + Particules + Animation réunis). L'utilisateur a demandé d'attendre, puis de faire « du grand nettoyage ».
- Partir de sa branche `zinzin/gallant-dirac-0xp0vh` (la plus complète ; pas fusionnée dans `yopd` le 23/12).
- Essai du nettoyage = **237** d'après ce chat (revérifier le numéro avant de fabriquer).
- On lui a demandé : le commit de départ, le poids de l'APK 236, et si un fichier de démonstration sert quelque part. Réponse à venir
  pour le poids et les fichiers.

## L'idée de l'utilisateur
Des outils installés comme des modules : celui qui en a besoin l'installe, les autres gardent un moteur léger, et on peut désinstaller.

## Ce qui a été conseillé (l'utilisateur a dit oui au nettoyage ; pas encore de réponse précise sur la suite)
- **L'outil est dans YopD** (comme Pantin, Portrait) ; **ses instruments et sons sont le module** qu'on télécharge ou supprime.
  Sans le module, l'outil affiche « Télécharger les instruments ». Un outil tout nouveau demande donc une mise à jour de YopD.
- PAS d'outil écrit en scripts Lua : ils sont faits pour les jeux (arrêtés avec le jeu, aucun ordre pour dessiner une fenêtre ou
  écrire un fichier, volontairement). Il faudrait construire tout cela d'abord.
- PAS de code C++ téléchargé : interdit par Google Play hors du magasin.
- Un jeu ne dépend JAMAIS d'un module : la musique devient un vrai fichier son du projet.
- Modules rangés sur ce site, comme `yopd/projets.json` ; itch.io et Discord pour les annoncer ; bouton « Installer depuis un fichier »
  en secours. Seulement nos modules au début. Chaque module indique son essai minimum.

## Étape 1 : le grand nettoyage (ACCORD DONNÉ, après l'essai 236)
Premier tri : `python3 -I outils/trier_fichiers_yopd.py <clone de yopd>` (n'efface rien). C'est un MAXIMUM, à vérifier groupe par groupe.

| Groupe | Taille | Gain estimé dans l'APK |
|---|---|---|
| `bin/Autoload` (cité seulement par la scène de démonstration `PBRExample.xml`) | 41 Mo | 32 Mo |
| `bin/Data` : Textures, Models, Urho2D, Scripts, Fonts, 99_Benchmark, Scenes, Sounds… | 21 Mo | 14 Mo |
| Total | 62 Mo | environ 46 Mo |

- [ ] Attendre la fin de l'essai 236, noter le poids de son APK
- [ ] Branche à part ; vérifier les noms de fichiers fabriqués par le programme (que le tri ne voit pas)
- [ ] Vérifier la liste de ce qu'un jeu exporté emporte (`garder` dans `Yop2DMaquette.cpp`) et le lecteur web (`script/lecteur_web.sh`)
- [ ] Vérifier que YopD démarre si le dossier `Autoload` n'existe plus (`assets/Autoload` est un lien vers `bin/Autoload`)
- [ ] Retirer les fichiers ; robot complet ; exporter un jeu 2D et un jeu 3D (APK et web)
- [ ] APK d'essai, poids avant / après, retour de l'utilisateur sur tablette
- Pas de changement prévu dans `Yop2DMaquette.cpp` ni dans les fichiers de langues.

## Étape 2 : la page « Modules » (à décider)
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
