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
  ]
}
```

## Préparer un pack (le zip mis sur itch.io)
- Jeu modifiable : le zip d'un projet Yop2D (Partager le projet) ; « Charger mon pack » en fait un projet.
- Ressources : un zip avec des dossiers (Arbres/, Rochers/, Sons/…) et, si possible, une fiche `pack_yop2d.json` :
  `{"nom": "Forêt magique", "sorte": "images", "auteur": "…", "licence": "CC0"}`.
  Chaque dossier devient une famille de la Bibliothèque Yop2D (« Forêt magique · Arbres »).
