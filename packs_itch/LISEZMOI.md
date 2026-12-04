# Packs itch.io : galerie de la Bibliothèque de Yop2D Next

Yop2D Next lit `packs_itch/catalogue.json` (au démarrage de la page Bibliothèque et avec « Mettre à jour la liste »).
Il montre SEULEMENT les packs gratuits (règles de Google Play : pas de vente dans l'application) ; le lien `plus`
mène à une page itch.io avec tous les packs (gratuits et payants).

```json
{
  "plus": "https://VOTRE-NOM.itch.io/",
  "packs": [
    {
      "id": "foret",                       // court, sans espace
      "sorte": "images",                   // jeu, images, sons, musiques, prefabs, 3d, polices, mixte
      "gratuit": true,                     // false = jamais montré dans Yop2D
      "nom": {"fr": "Forêt magique", "en": "Magic forest"},
      "description": {"fr": "Décors, arbres, champignons", "en": "Trees and mushrooms"},
      "vignette": "foret.png",             // image 16:9 (ex. 480 x 270) posée dans ce dossier packs_itch/
      "lien": "https://VOTRE-NOM.itch.io/foret"
    }
    // PACK DU SITE (04/12/2026) : ajouter "zip": "<id>-<empreinte>.zip" (posé dans ce dossier), "taille" (octets), "id_pack"
    // (dossier de Mes packs = nom du pack sans accents, ex. "village_medieval") et "version" : Yop2D Next montre alors
    // « Télécharger » et installe le pack tout seul (« Ouvrir » s'il est déjà là, « Mettre à jour » si la version augmente).
    // "lien" = l'adresse du zip : les anciens essais de Next l'ouvrent dans le navigateur, puis « Charger mon pack ».
  ]
}
```

## Préparer un pack (le zip mis sur itch.io)
- Jeu modifiable : le zip d'un projet Yop2D (Partager le projet) ; « Charger mon pack » en fait un projet.
- Ressources : un zip avec des dossiers (Arbres/, Rochers/, Sons/…) et, si possible, une fiche `pack_yop2d.json` :
  `{"nom": "Forêt magique", "sorte": "images", "auteur": "…", "licence": "CC0"}`.
  Chaque dossier devient une famille de la Bibliothèque Yop2D (« Forêt magique · Arbres »).

## Ce que Yop2D sait montrer dans un pack (vitrine « Tout le stock », 01/12/2026)
Dans le zip, Yop2D range tout seul selon le type de fichier et quelques noms de dossiers :

| Dans le zip | Montré comme | Ajouté au projet |
|---|---|---|
| `.png`, `.jpg`, `.webp` (n'importe quel dossier) | Image | dans « Image » des objets |
| `Animations/<nom>/01.png, 02.png…` (images dans l'ordre des noms) | Animation qui bouge | animation `<nom>` prête pour « Jouer l'animation » |
| `.ogg`, `.wav`, `.mp3` (un dossier dont le nom contient « musique » / « music » = musique) | Son ou musique | « Jouer un son » / « Jouer la musique » |
| `.ttf`, `.otf` | Police | Inspecteur d'un texte |
| `Titres/<nom>.json` (style de titre exporté par Yop2D ; `police` peut citer une police du pack) | Style de titre | « Styles de titres » du projet, avec sa police |
| `.glb`, `.gltf` | Modèle 3D | modèles 3D du projet |

Conseils : noms de fichiers sans espaces ni accents ; une animation = un dossier ; mettre la licence dans `Licence.txt`.

## Packs 3D du site (04/12/2026)
`python3 outils/creer_packs_quaternius.py <dossier des kits dézippés> <sortie> --site` : Village médiéval, Nature stylisée,
Objets médiévaux (Quaternius, CC0). Modèles `.glb` autonomes (couleurs seules, 512 px) rangés par dossier (Murs, Toits…) :
dans Yop2D Next, chaque pack 3D installé est un onglet de la fenêtre « Modèles 3D » d'une scène 3D.
