# Consignes pour écrire les pages de questions de Yop2D Next (lot « tout le reste », 04/12/2026)

But : répondre à TOUTES les questions de `PROPOSITION_FICHES.md` (racine du dépôt du site). Les questions d'un même thème
sont rangées sur UNE page « questions-<thème> » : chaque question = un titre (h2) suivi d'une courte réponse. Les IA et les
moteurs de recherche retrouvent chaque titre ; la page « Comment faire ? » du site les cherche aussi une par une.

Lecteur : un débutant (souvent un enfant ou un adulte qui ne sait pas programmer), sur tablette ou téléphone Android.
Tutoiement, phrases courtes, aucun jargon (pas de « script », « booléen », « instance », « callback »…).
**Ne JAMAIS écrire « Godot »** (ni aucun nom de technique interne) dans un texte.

## Vérifier AVANT d'écrire (le plus important)
Chaque réponse doit être VRAIE dans Yop2D Next. Le code de Next est dans `/home/user/yop2d-next` (projet Godot : `scripts/`,
`donnees/yop2d/` = catalogue des nœuds, `donnees/textes/<langue>.json` = textes de l'interface, clés en français).
- Cherche le bouton, le réglage, le nœud dans le code (grep sur le texte français) et lis assez de code pour savoir ce qu'il fait.
- La réponse proposée dans `PROPOSITION_FICHES.md` est une PISTE, pas une vérité : si le code dit autre chose, écris ce que dit le code.
- Si une chose n'existe pas dans Next : dis-le simplement (« Yop2D Next ne sait pas encore… ») et propose ce qui marche,
  ou laisse la question de côté et signale-la dans ton compte rendu (avec la raison).
- Ne lis pas les fichiers en entier s'ils sont énormes : grep d'abord. Ne modifie RIEN dans `/home/user/yop2d-next`.

Faits déjà vérifiés (pas besoin de les revérifier) :
- Barre du haut de la scène : Objet (+) / Enregistrer / Annuler / Refaire / Copier / Supprimer / Déplacer / Choisir / Vue / Blueprint / Menu / Jouer.
- « Jouer » lance la scène OUVERTE ; bouton rond ■ en haut à droite pour arrêter. Langue de Yop2D : globe en haut de l'accueil.
- Menu : Réglages du jeu, Vérifier mon jeu, Journal, Demander à une IA, Créer le jeu, Partager le projet (.zip), Mes projets.
- Seul l'objet visible le plus en avant sous le doigt reçoit le toucher ; le HUD passe avant la scène.
- Le personnage de plateforme ne saute qu'au sol ; avec « Bouton pour sauter » réglé, seul ce bouton fait sauter, sinon joystick vers le haut ;
  Commandes « Aucune » = ce sont les nœuds qui le pilotent. Choix de ⚙ « Comment il bouge » : décor, sol, tombe, plateforme, patrouille,
  dessus, glisse, ascenseur, physique (pas d'« Incliner », pas de « Bille »).
- La caméra 3D du héros n'agit que s'il y a un héros (« Personnage à la 3e personne », véhicule…).
- On ne peut PAS désactiver un nœud ; « Désactiver (grisé) » sert aux éléments d'interface.
- Dans le Blueprint : bouton Aide → « Tous les nœuds expliqués » ; bouton Vérifier.

## Noms de Next : `{N:texte français}`
Tout nom affiché par Next (bouton, menu, réglage, nœud, catégorie) s'écrit `**{N:Texte français exact}**`. Le fabricant le
remplace par le nom exact dans chaque langue. Le texte entre `{N:` et `}` doit être EXACTEMENT :
- une clé de `/home/user/yop2d-next/donnees/textes/en.json` (les clés sont le texte français de l'interface ; vérifie avec
  `python3 -c "import json;print('X' in json.load(open('/home/user/yop2d-next/donnees/textes/en.json')))"`), ou
- un nom de nœud ou de catégorie de `/home/user/Yop2d-web/aide/noeuds/fr/*.json` (champ "nom" ou "categorie").
Majuscules, accents, espaces, points de suspension compris. « Blueprint » est permis tel quel. Si le nom n'existe pas sous
cette forme, ne l'écris pas en `{N:}` : décris la chose avec des mots simples (ex. « le bouton en forme de globe »).
Le vérificateur refuse tout nom inconnu.

## Forme du fichier
`/home/user/Yop2d-web/outils/fiches_next/questions/<page>.py` :

```python
# Questions « <thème> » pour Yop2D Next (fiches XX-1, XX-2… de PROPOSITION_FICHES.md). Voir CONSIGNES.md.
T = {}
T["fr"] = {
 "titre_page": "Questions sur … | Yop2D Next",          # titre de l'onglet du navigateur
 "description": "Une phrase de 140 à 160 caractères pour Google.",
 "h1": "Questions sur …",
 "carte": ["Titre court de la page", "Résumé en quelques mots"],
 "blocs": [
  ["p", "Une phrase d'introduction."],
  ["tip", "Un mot que tu ne comprends pas ? Voir [Les mots de Yop2D](guide:glossaire)."],
  ["h2", "La question, telle qu'un débutant la pose ?", "identifiant-court"],
  ["bloc", [["ul", [
    "Première ligne de réponse, avec **{N:Nom exact}** en gras.",
    "Deuxième ligne…"]]]],
  ["h2", "Question suivante ?", "autre-identifiant"],
  ["bloc", [["ol", ["Étape 1…", "Étape 2…"]]]],      # "ol" = étapes numérotées, "ul" = puces
  ...
  ["tip", "Une dernière astuce ou un renvoi."]
 ]
}
T["en"] = { … exactement la même forme, traduit en anglais simple … }
```
- Chaque h2 a un 3e élément : un identifiant court, en minuscules sans accents, mots séparés par des tirets
  (« ajouter-joystick »), unique dans la page, IDENTIQUE en anglais.
- Réponse : 2 à 5 lignes (puces) ou des étapes (« ol »). Commence par la réponse directe, puis le détail utile, puis un renvoi.
  Pas de roman : un débutant doit trouver en 10 secondes.
- Mise en forme permise : `**gras**`, `[texte](guide:id)` vers une autre page, `` `=score + 1` `` pour une formule.
- Liens permis : `(guide:faire-…)` (fiches Next existantes, voir `ls /home/user/Yop2d-web/guides/source/`), `(guide:glossaire)`,
  `(guide:depannage)`, `(guide:ou-trouver)`, `(guide:differences)`, `(guide:questions-<autre thème>)`.
  PAS les vieux guides (plateforme, sauter, pieces-score…) : ils parlent de l'ancien Yop2D.
- L'anglais : même sens, même ordre, mêmes `{N:…}` (on n'en traduit JAMAIS l'intérieur), mêmes liens, mêmes formules.
- Les formules (`=score + 1`, `random(1, 6)`) : seulement si elles marchent vraiment dans Next (vérifie le nom des fonctions).

## Vérifier le fichier
`python3 /home/user/Yop2d-web/outils/fiches_next/verif_questions.py <page>` doit répondre `OK <page>`.

## Compte rendu (court)
Nombre de questions écrites, la liste des numéros traités, les questions laissées de côté (et pourquoi), et les défauts de
Next remarqués en lisant le code (noms bizarres, réglage introuvable…), sans les corriger.

## Traductions (pour les agents de traduction seulement)
Fichier `questions/<page>_<langue>.py` contenant `T = { … }` : UNE seule langue, même forme que `T["en"]`. Traduire depuis
l'anglais (le français aide pour le sens). Garder tels quels : les `{N:…}` (l'intérieur reste en FRANÇAIS), les identifiants
des h2, les liens `(guide:…)`, les formules entre accents graves. Le vérificateur :
`python3 /home/user/Yop2d-web/outils/fiches_next/verif_questions.py <page> <langue>` doit répondre OK.
Arabe : texte de droite à gauche, écrire « ← » à la place de « → » dans les phrases.
