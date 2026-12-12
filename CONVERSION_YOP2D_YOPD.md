# Convertir les projets Yop2D en projets YopD : la mesure (12/12/2026)

Mesure faite sur les **32 exemples Yop2D** du site (`exemples/*.zip`), comparés à la liste des
**284 nœuds de YopD** (lue dans le code de YopD, branche `yopd`) et au catalogue du moteur Yop2D
(branche `mise-a-jour-1-0`). Rien n'a été modifié dans aucun dépôt.

Refaire la mesure : `python3 outils/conversion_yopd/releve.py <clone du moteur Yop2D>` puis
`python3 outils/conversion_yopd/classer.py` (table des correspondances dans `classer.py` → `correspondances.json` ;
liste des nœuds de YopD : `noeuds_yopd.txt`, à recopier depuis le code de YopD s'il change).

## En résumé

| | Sortes de nœuds | Nœuds dans les 32 exemples | Part |
|---|---|---|---|
| ✅ Le même nœud existe dans YopD | 95 | 2 933 | **69 %** |
| 🟠 Un nœud proche existe (moins d'options, ou à réécrire autrement) | 26 | 1 238 | **29 %** |
| ❌ Manque dans YopD | 8 | 56 | **1 %** |
| **Total** | **129** | **4 227** | |

**Conclusion : un convertisseur est réaliste.** Presque tout a un équivalent. Le travail est surtout
dans les nœuds « proches » (🟠) et dans le passage des pixels aux mètres.

## Les 8 nœuds qui manquent dans YopD (❌)

| Nœud Yop2D | Utilisé | Dans quels exemples |
|---|---|---|
| Terminer l'histoire | 18 fois | Firefly Night, Hana (×2), Nuit au village, Story showcase |
| Amitié (cœurs) | 9 | Hana a une question urgente |
| Lancer un missile guidé (courbe) | 9 | Missile tutorial, Space 1 |
| Donner une fiche d'unité | 6 | Tactics demo, Tactics tutorial |
| Modifier une statistique | 6 | Tower defense |
| Écran titre de l'histoire | 3 | Firefly Night, Hana, Nuit au village |
| Si l'amitié… | 3 | Hana a une question urgente |
| Si la statistique… | 2 | Tower defense |

→ Ce sont surtout les **visual novels complets** (écran titre, fins, amitié) et les **fiches d'unités**
des jeux de tactique. 19 exemples sur 32 n'utilisent aucun de ces nœuds.

## Les 3 gros chantiers parmi les nœuds « proches » (🟠)

Ces 3 nœuds représentent à eux seuls près des deux tiers des 1 238 nœuds 🟠 :

1. **Afficher un dialogue** (392 fois, le nœud le plus utilisé de tous). Dans Yop2D, il va chercher son
   texte dans `dialogues.txt` en plusieurs langues (clé `win`, `intro`…). YopD a « Dire » et « Afficher ».
   Il faudra recopier les textes dans le projet YopD, langue par langue.
2. **Effet de particules** (204 fois) : Yop2D a des modèles (Étincelles, Explosion, Poussière, Onde de
   choc, Confettis…) et des images personnelles. YopD a 8 modèles (Feu, Fumée, Étincelles, Magie, Pluie,
   Neige, Bulles, Traînée).
3. **Modifier une propriété** (190 fois) : un nœud « fourre-tout » dans Yop2D (texte, x, y, taille,
   opacité, progression…). Dans YopD, il devient selon le cas « Modifier le texte », « Placer à »,
   « Opacité », « Changer la taille » ou « Modifier la progression ».

Autres différences à savoir :
- **Filtres d'écran** : 32 dans Yop2D, 4 dans YopD (Noir et blanc, Lueur, Flou, Aucun).
  → l'exemple *Filters showcase* ne pourra pas être converti fidèlement (67 % de nœuds 🟠).
- **Transitions** : 19 formes dans Yop2D, 4 dans YopD (rond et rideau). « Changer de scène avec transition »
  deviendrait un simple fondu.
- **Mouvements dessinés** (fichiers `.mouvement.json`, 19 dans les exemples) : à transformer en parcours YopD.

## Ce qui n'est pas dans les nœuds, mais compte aussi

- **Pixels → mètres** : Yop2D compte en pixels (écran 1920 × 1080), YopD en mètres (environ 12 de haut).
  Les positions et tailles se convertissent par un calcul simple. **Le piège, ce sont les formules** :
  sur 7 437 réglages, 281 sont des formules (ex. `=player.x + 100`). Les mots des formules sont presque
  les mêmes dans YopD (`random(1, 6)`, `Lutin.x`, `score + 1`). Mais un nombre en pixels écrit dans une
  formule doit aussi être converti. Le convertisseur devra les signaler.
- **Objets** (1 960 objets, 65 scènes) : formes, images, textes, zones, joysticks et éléments
  d'interface ont tous leur équivalent dans YopD (YopD reprend même les mêmes noms : `ui_bouton`,
  `barre_progression`, `ui_interrupteur`…).
  **À vérifier** : les **cartes de tuiles** (5 calques dans 4 exemples : je n'ai pas trouvé de tuiles
  dans YopD), les **zones à plusieurs points** (Ruins maze) et les **animations automatiques** selon le
  mouvement (239 objets dans 8 exemples).
- **Fichiers du projet** : images (1 059), sons (149), polices (19), textes de dialogues : ils peuvent
  être recopiés tels quels.

## Exemple par exemple

✅ = même nœud, 🟠 = nœud proche, ❌ = nœuds manquants.

| Exemple | Nœuds | ✅ | 🟠 | ❌ manquants |
|---|---|---|---|---|
| Bounce | 139 | 76 % | 24 % | — |
| Candy match | 38 | 68 % | 32 % | — |
| Climb & run | 30 | 73 % | 27 % | — |
| Crypt key | 83 | 65 % | 35 % | — |
| Crystal breaker | 587 | 87 % | 13 % | — |
| Day night | 28 | 79 % | 21 % | — |
| Dungeon escape | 202 | 63 % | 37 % | — |
| Dungeon walk | 49 | 73 % | 27 % | — |
| Effects showcase | 142 | 42 % | 58 % | — |
| Filters showcase | 342 | 33 % | 67 % | — |
| Firefly Night | 68 | 82 % | 10 % | Écran titre, Terminer l'histoire ×4 |
| Flock | 91 | 76 % | 24 % | — |
| Hana et le moustique | 25 | 92 % | 4 % | Terminer l'histoire |
| Hana a une question urgente | 104 | 81 % | 2 % | Amitié ×9, Terminer ×5, Si l'amitié ×3, Écran titre |
| Living landscape | 87 | 46 % | 54 % | — |
| Lost on the moon | 170 | 73 % | 27 % | — |
| Maze chase | 72 | 69 % | 31 % | — |
| Memory cards | 45 | 78 % | 22 % | — |
| Missile tutorial | 24 | 67 % | 25 % | Missile guidé ×2 |
| Neon jump | 163 | 82 % | 18 % | — |
| Neon shooter | 67 | 84 % | 16 % | — |
| Nexus UI | 181 | 55 % | 45 % | — |
| Nuit au village | 166 | 74 % | 25 % | Écran titre, Terminer l'histoire |
| Pirate battle | 109 | 62 % | 38 % | — |
| Platformer | 157 | 75 % | 25 % | — |
| Ruins maze | 37 | 70 % | 30 % | — |
| Space 1 | 359 | 71 % | 27 % | Missile guidé ×7 |
| Story showcase | 121 | 69 % | 25 % | Terminer l'histoire ×7 |
| Tactics demo | 243 | 75 % | 23 % | Fiche d'unité ×4 |
| Tactics tutorial | 94 | 70 % | 28 % | Fiche d'unité ×2 |
| Tower defense | 184 | 78 % | 17 % | Statistique ×6, Si la statistique ×2 |
| UI kit | 20 | 35 % | 65 % | — |

## Limites de cette mesure

- C'est une comparaison **sur le papier** (noms et réglages des nœuds), pas un essai réel : aucun projet
  n'a encore été converti ni joué dans YopD.
- Un nœud « ✅ » peut quand même avoir un réglage un peu différent ; on le verra en construisant le
  convertisseur.
- Les 32 exemples ne sont pas les projets des joueurs : ceux-ci peuvent utiliser d'autres nœuds
  (Yop2D en a environ 240). Il faudra aussi prévoir les nœuds absents des exemples.

## Prochaines étapes proposées

1. Ajouter dans YopD les 8 nœuds manquants (ou décider de s'en passer), et plus de filtres / transitions /
   modèles de particules si on veut une conversion fidèle.
2. Écrire le convertisseur (dans YopD : « Importer un projet Yop2D »), avec un rapport à la fin :
   « ce qui a été converti, ce qui est à refaire à la main ».
3. Le tester sur ces 32 exemples jusqu'à ce qu'ils se jouent tous dans YopD.
