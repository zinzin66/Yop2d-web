# Le jeu vitrine de YopD : plan du chapitre 1

> **GARDÉ POUR PLUS TARD (22/12/2026, décision de l'utilisateur).** L'histoire plaît, mais ce n'est pas le premier jeu à montrer :
> il faut d'abord une **vitrine courte et spectaculaire**, qui étonne dès les premières secondes et donne envie d'installer YopD.
> Piste de départ de l'utilisateur : reprendre Bounce ou Flock (exemples du Yop2D actuel) et y ajouter ce que YopD fait de mieux.

Écrit le 22/12/2026. **PROPOSITION : rien n'est validé, rien n'est construit.** L'utilisateur corrige, puis on fabrique.

**But :** un vrai petit jeu 3D, fini, qui prouve qu'on peut faire un jeu entier avec YopD.
Durée : 10 à 15 minutes. On ne parle des chapitres suivants que si celui-ci plaît.

## Deux règles
1. Tout est fait avec les outils normaux de YopD : pas de changement du moteur réservé au jeu.
2. Le projet est donné : chacun peut l'ouvrir et voir comment il est fait.

## L'histoire
Titre provisoire : **La lanterne de Valbrume**.

Une grande lanterne protège le village de Valbrume. Chaque soir, elle éloigne les squelettes de la vieille crypte.
Ce matin, sa flamme a disparu. Le chevalier arrive au village : il a jusqu'à la nuit pour la retrouver.

**La surprise :** la flamme n'a pas été volée par un méchant. Osric, le gardien squelette de la crypte, l'a prise parce qu'il avait
peur du noir. Le joueur choisit : la lui reprendre, ou la partager avec lui.

## Les personnages
| Qui | Modèle 3D | Son rôle |
|---|---|---|
| Le chevalier | Chevalier KayKit (déjà dans YopD) | Le héros. Il parle peu |
| Maëlle, la magicienne | « Mage » KayKit | Gardienne de la lanterne. Elle explique la quête |
| Bram, le forgeron | « Barbarian » KayKit | Bourru et drôle. Il a la clé de la crypte |
| Lise, l'éclaireuse | « Rogue » KayKit | Elle a vu une lueur dans la forêt |
| Les squelettes | Squelette KayKit (déjà dans YopD) | Ils font leur ronde et poursuivent le héros |
| Osric | Le même squelette, plus grand | Le gardien de la crypte |

## Le déroulement
| Partie | Lieu | Ce qu'on fait | Durée |
|---|---|---|---|
| 1. Le matin | Village | Apprendre à marcher, parler à Maëlle, puis à Bram et Lise | 2 à 3 min |
| 2. Le marteau de Bram | Village | Bram a perdu son marteau. On le retrouve grâce à 2 indices ; il donne la clé | 2 min |
| 3. Les trois pierres | Forêt, coucher de soleil | Énigme : toucher 3 pierres dans le bon ordre pour ouvrir le chemin | 3 min |
| 4. La crypte | Crypte sombre, torches | Éviter 3 squelettes, allumer 4 torches pour ouvrir la grande porte | 3 à 4 min |
| 5. Osric | Fond de la crypte | On lui parle, puis on choisit | 1 min |
| 6. Le retour | Village, nuit | La lanterne se rallume. Fin A ou fin B | 1 min |

**L'énigme des pierres :** Lise donne l'ordre sans le dire : « La lune se lève, l'oiseau s'endort, puis le loup sort. »
Les pierres portent ces trois dessins. Une erreur éteint tout et on recommence, sans punition.

**Les deux fins**
- **A, reprendre la flamme :** le village est sauvé, mais la crypte reste noire. La dernière image montre Osric seul.
- **B, partager la flamme :** Osric reçoit une petite lanterne. Les squelettes ne sont plus des ennemis et viennent à la fête.

## Les règles du jeu
- **Pas de combat.** On évite les squelettes. C'est plus simple à réussir, et cela convient aux enfants.
- 3 cœurs. À zéro, on repart de l'entrée de la crypte : on ne perd jamais plus d'une minute.
- 5 pièces d'or cachées, pour ceux qui aiment fouiller.
- Un seul bouton pour tout : **Action** (parler, prendre, allumer).
- L'objectif du moment est écrit en petit en haut de l'écran. Rien ne s'écrit au milieu, sur le héros (défaut de l'essai).

## Les écrans
Écran titre (Jouer, Continuer), 3 scènes 3D (village, forêt, crypte), écran de fin (fin trouvée, pièces, « Fait avec YopD »).

## Ce que chaque partie montre de YopD
| Outil ou nœud de YopD | Où |
|---|---|
| Terrain 3D, ciel, plantes | Village et forêt |
| Ambiance 3D (jour, coucher de soleil, nuit) | Le temps avance avec l'histoire |
| Dire, Poser un choix | Tous les personnages |
| Patrouille, « Poursuit le héros » | Squelettes |
| Torches et lumières | Crypte |
| Garder la partie, Reprendre la partie | « Continuer » |
| Aller à la scène en fondu | Passage d'un lieu à l'autre |

## Ce qu'on a, ce qui manque
| Besoin | État |
|---|---|
| Maisons, objets, arbres (Quaternius, CC0) | On les a, essayés dans « Essai village 3D » |
| Chevalier et squelette (KayKit, CC0) | Déjà dans YopD |
| Mage, Barbarian, Rogue (KayKit Adventurers, CC0) | Trouvés, téléchargeables, environ 3,6 Mo chacun. Pas encore essayés dans YopD |
| Décors de la crypte (KayKit Dungeon Remastered, CC0) | Trouvés. Pas encore essayés dans YopD en 3D |
| La grande lanterne, le marteau, les dessins des pierres | À trouver ou à fabriquer |
| Musiques (village, forêt, crypte, fin) et sons | À choisir (les musiques du site sont une piste) |

## À vérifier AVANT de construire
1. **Les fps de « Essai village 3D » sur la tablette**, de jour et de nuit. Moins de 25 : on allège avant d'aller plus loin.
2. Les 3 nouveaux personnages s'ouvrent et bougent bien dans YopD.
3. « Garder la partie » retrouve bien le lieu et l'avancement dans un jeu 3D à plusieurs scènes.
4. La taille du jeu : viser moins de 60 Mo (à mesurer).
5. Les portraits animés pendant les dialogues 3D : possible ou non ? Sinon, dialogues simples, sans portrait.

## Les étapes de fabrication
Chaque étape donne un projet à essayer sur la tablette. On ne passe à la suivante qu'après accord.
1. **Le village vivant :** Maëlle, Bram et Lise, dialogues, marteau perdu (parties 1 et 2).
2. **La forêt :** l'énigme des trois pierres (partie 3).
3. **La crypte :** squelettes, torches, Osric, les deux choix (parties 4 et 5).
4. **Le tour complet :** écran titre, sauvegarde, deux fins, musiques (partie 6).
5. **La finition :** quelqu'un qui ne connaît pas le jeu y joue sans aide ; on corrige là où il bloque.
6. **La sortie :** APK, traductions, vidéo, page du site.

Le jeu est écrit en français d'abord. On traduit à l'étape 6, quand les textes ne bougent plus.

## À décider par l'utilisateur
1. Le titre et l'histoire plaisent-ils ?
2. Pas de combat : d'accord ?
3. Deux fins, ou une seule pour aller plus vite ?
