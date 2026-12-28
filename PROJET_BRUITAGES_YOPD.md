# YopD : l'outil « Bruitages » (plan de construction)

Demande des testeurs (28/12/2026) : « faire le même outil pour créer des bruits que dans Yop2D Next ».
**Maquette VALIDÉE par l'utilisateur le 28/12/2026 (« C'est parfait »)** : `outils/maquette_bruitages_yopd/index.html` (jouable, vrais sons ;
aussi en ligne : https://claude.ai/artifact/NGev5wvVFxtKRFnasTi215, privée). La suivre : mêmes pages, mêmes mots, mêmes modèles.
À lire en premier par le chat qui construit. Le code est dans le dépôt privé `zinzin66/yopd` : suivre les CINQ RÈGLES en tête de son CLAUDE.md
(partir de `yopd` à jour, un seul Claude sur le code, rien dans `yopd` sans l'accord de l'utilisateur).

## Où on en est
- [x] Maquette validée (28/12/2026)
- [x] Morceau 1 : le calcul du son
- [x] Morceau 2 : la fenêtre
- [x] Morceau 3 : « Créer le son », Assets, « Modifier »
- [x] Morceau 4 : le module (435 sons enregistrés)
- [x] Textes en 13 langues, robot, Android et Windows
- [x] Essai validé sur tablette, puis aide du site
CONSTRUIT le 28/12/2026 (essai 284 / Windows 32, branche `zinzin/bruitages-a51` du dépôt yopd ; tout est dans `BRUITAGES.md` de ce dépôt). VALIDÉ par
l'utilisateur sur tablette le 28/12 et réuni dans `yopd`. Aide du site faite le 28/12 (`yopd/guides/bruitages.html`, 13 langues).

## Ce que voit l'utilisateur
- **Entrées** : Outils → « Bruitages... », « + Ajouter » → Outils, Assets → Sons → « Créer » (et « Modifier » sur un son fait ici).
- **Barre** : nom, ▶ Écouter, Varier un peu, ↶ ↷ (60 fois), Créer le son, X. Le travail en cours est gardé quand on ferme.
- **À gauche (« Choisir »)** : recherche, puis des groupes qui se plient. Un toucher = choisir ET écouter.
  - Au hasard : Surprise, Un tir, Un saut, Une récompense, Une explosion, Un coup (chaque toucher invente un autre son).
  - Mes bruitages (ceux du projet), puis 29 modèles : Tirs et coups, Personnage, Gagner et perdre, Boutons et menus, Décor.
  - Module Bruitages : les 435 sons ; module absent = une ligne pour l'installer.
- **À droite (« Régler »)** : le dessin du son (toucher = écouter, la lecture avance en ambre) et la durée, puis 2 pages :
  - **Simple** : « Quel son ? » (Doux, Flûte, Console, Grinçant, Bruit 8 bits, Souffle, Métal), 6 curseurs (Hauteur, Glissement, Durée,
    Souffle mélangé, Vibrato, Volume), « Où l'entend-on ? » (9 ambiances). Son enregistré : Hauteur, Vitesse, Couper le début / la fin, Volume.
  - **Tous les réglages** : des volets, avec « réglé » en ambre sur ceux qui ne sont pas au départ.
- Un curseur LÂCHÉ (pas pendant le mouvement) = le son est recalculé et rejoué.
- Téléphone debout : deux pages, « Choisir » et « Régler ».
- **Créer le son** : UNE fenêtre comme l'outil Musique (Nom, durée et taille, « sera remplacé », Valider / Annuler), puis un message :
  rangé dans Assets → Sons, prêt pour le nœud « Jouer un son ».

## Comment le construire
Fichiers proposés : `SynthBruitageYop.h` (calcul, C++ pur sans Urho3D, comme `SynthMusiqueYop.h`) et `BruitageOutilYop.inl` (la fenêtre).
Choisir un suffixe et un numéro de menu LIBRES (vérifier dans le code : Musique = 31, Pixel art = 38).

1. **Le calcul.** Origine : `scripts/logique/bruitage.gd` du dépôt `yop2d-next` ; la même chose en JavaScript dans la maquette (`rendre`, `couche`,
   `hauteur`, `etirer`, `varie`, `hasard`). Tout en 44 100 Hz mono. ORDRE À GARDER : son (ou 2 couches) → filtre → distorsion → rétro → trémolo →
   répétitions → écho → salle → à l'envers → fin (silence enlevé, petit fondu, volume). Le souffle part toujours du même hasard (graine 7) :
   mêmes réglages = même son. Garder les MÊMES NOMS de réglages que Next (`hauteur`, `glissando`, `coucheB`...) : un `.bruitage.json` de Yop2D ou de
   Next pourra être relu. PIÈGE : les vieux fichiers ont `enveloppe` à la place de `courbe` (`normaliser` de bruitage.gd).
   Le plus long (2 s, 8 répétitions, grande salle) est à MESURER sur un appareil faible ; si l'écran se fige, calculer par morceaux comme `AvancerCreationMu`.
2. **La fenêtre.** Reprendre ce que l'outil Musique a déjà : pages, boutons qui passent à la ligne (`RangeeMu`), listes qui défilent au doigt, toiles.
   Couleurs : SEULEMENT celles de la palette (C_BLEU, C_AMBRE, C_TEXTE_DOUX...), pas de Hex(...) écrit à la main : des thèmes sont prévus.
   Pas de vert (HABILLAGE.md), listes déroulantes et pas de bouton qui fait défiler des choix.
3. **Créer le son.** `OggYopOuvrir` / `OggYopAjouter` / `OggYopFermer` (vorbis/) écrivent le `.ogg` dans `Sons/<nom>.ogg` ; les RÉGLAGES sont rangés
   DEDANS, comme pour la musique, mais avec une AUTRE étiquette (`YOPD_BRUITAGE=`) : l'étiquette `YOPD_MUSIQUE` est lue par « Modifier » de l'outil
   Musique, les deux outils ne doivent pas se confondre.
   PIÈGE : le nom `YOPD_MUSIQUE` est écrit en dur dans `vorbis/VorbisYop.c` (ligne 91) : ajouter le nom de l'étiquette aux choix de `OggYopOuvrir`.
   L'écriture se fait seulement en 44,1 kHz STÉRÉO : donner le même son à gauche et à droite. Un son renommé ou copié reste modifiable. Oublier l'ancien son du même nom
   (`sonsProjet_.Erase`) et refaire les menus des nœuds (`RemplirMenusCartes`). Le jeu exporté n'a besoin de rien d'autre.
4. **Le module.** `bruitages` existe déjà (`yopd/modules.json`, 435 sons Kenney CC0 en .ogg). Il faut décoder le .ogg en nombres pour le retoucher (le moteur
   a déjà stb_vorbis : `Urho3D/Audio/Sound.cpp`).
   Un son enregistré puis retouché devient un vrai fichier du projet : supprimer le module ne casse rien. Dans l'étiquette, garder le nom du son
   d'origine ; module absent au moment de « Modifier » = le dire clairement et proposer de l'installer.
5. **Textes** : 13 langues (traduits par Claude, à marquer PAS RELUS).

## À vérifier avant l'essai
- Robot : chaque modèle donne un son non vide et sans coupure ; un son créé, relu, modifié ; ↶ ↷ ; module absent ; téléphone debout et couché.
- Les autres outils ne changent pas : « Modifier » une musique marche toujours.
- Android ET Windows compilent.
- À l'oreille, par l'utilisateur, sur tablette : les sons doivent ressembler à ceux de la maquette.

## Après l'essai validé (site)
Aide « Créer un bruitage » (13 langues, captures), idée dans « Je veux faire... », thème dans `outils/themes_yopd.py`, sitemap, llms.txt.

## Les autres demandes des mêmes testeurs (ordre validé le 28/12/2026)
1. Bruitages (ce fichier).
2. Fenêtre du jeu sur PC (un testeur fait de la 3D sur PC) : plein écran ou fenêtre au démarrage, 800x600, 1024x768, 1280x720, 1600x900,
   1920x1080 ou dimensions au choix, fenêtre étirable ou non. Aujourd'hui `JeuExeYop.inl` ouvre toujours sur tout l'écran (F11 = fenêtre) et la
   taille de `TailleEcranYop.inl` est cachée en 3D. À vérifier : HUD et textes en 4/3.
3. Thèmes : d'abord UNE palette partagée par le code et par `outils_essai/habillage/creer_habillage.py` (environ 200 couleurs d'interface sont
   écrites à la main), puis noir, bleu nuit, contraste fort, puis le thème blanc (demandé en exemple ; toutes les fenêtres à revoir).
4. Seulement si on le demande : autres formes du cadre 2D (`FormeCadre()` est fixée à 16/9 ou 9/16).
