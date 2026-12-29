"""Guide « Le menu Projet » (YopNext), en français. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Le menu Projet de YopNext : écran, partage et publication"
MENU = "Menu Projet"
SOUS_TITRE = "Guide · avec des captures"
DESCRIPTION = "Dans YopNext, le menu Projet règle l'écran du jeu, enregistre le projet dans un fichier zip, et fabrique ton jeu en APK Android ou en page web."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopNext, à partir de l'essai 254. Les captures sont en anglais."
PIED = "YopNext · Menu Projet"
BLOCS = [
 ('h2', "À quoi ça sert", 'but'),
 ('p', "Tout ce qui concerne le jeu entier est dans le menu **{N:Projet}**, en haut à gauche."),
 ('img', 'menus/{langue}/projet.png', "Le menu {N:Projet}, avec le nom du projet en haut"),

 ('h2', "L'écran du jeu", 'ecran'),
 ('p', "La fenêtre **{N:Écran du jeu...}** sert à choisir ce que voit le joueur."),
 ('img', 'projet_2.jpg', "Le cadre jaune, dans la scène, montre ce que voit le joueur"),
 ('ul', [
  "**{N:Forme de l'écran}** : couché ou debout. C'est le même choix pour toutes les scènes.",
  "**{N:Taille de l'écran (toutes les scènes)}** : la taille du cadre jaune, en pixels. Une image de cette taille le remplit en entier.",
  "**{N:Adapter à l'écran du joueur}** : quand l'écran du joueur a une autre forme. **{N:Garder la forme}** met des bandes noires, **{N:Étirer}** déforme un peu les images, **{N:Remplir}** montre le décor autour du cadre.",
  "**{N:Vitesse de « Déplacer de »}** : choisis **{N:La même partout}** pour que les objets aillent à la même vitesse sur tous les appareils.",
 ]),
 ('tip', "Choisis la forme au début. Si tu la changes plus tard, il faudra replacer les objets."),

 ('h2', "Partager le projet", 'partager'),
 ('p', "La fenêtre **{N:Partager le projet (zip)...}** sert à garder une copie, ou à donner ton projet à quelqu'un qui a YopNext."),
 ('img', 'projet_3.jpg', "Exporter ou importer un projet"),
 ('ul', [
  "**{N:Exporter le projet (zip)}** : tout le projet dans un seul fichier, avec ses images et ses sons. Choisis où le ranger.",
  "**{N:Importer un projet (zip)...}** : le projet reçu s'ajoute à tes projets. Celui qui est ouvert ne change pas.",
 ]),
 ('tip', "Fais une copie de temps en temps, et range-la ailleurs que sur ta tablette."),
 ('tip', "**Garder ses projets sur internet** : à l'export, choisis **Google Drive** ou **Dropbox** dans la fenêtre qui demande où ranger le fichier (l'application doit être installée). Si ta tablette tombe en panne, ton projet est toujours là."),

 ('h2', "Publier le jeu", 'publier'),
 ('p', "La fenêtre **{N:Publier le jeu (APK, page web)...}** fabrique le jeu fini : le joueur n'a pas besoin de YopNext."),
 ('img', 'projet_4.jpg', "Le nom du jeu, puis un bouton par sorte de jeu"),
 ('ul', [
  "**{N:Nom du jeu}** : le nom écrit sous l'icône.",
  "**{N:Identifiant Android (vide = automatique)}** : laisse la case vide, YopNext s'en occupe. Si tu la remplis, écris des mots sans accent ni espace, séparés par des points : `monnom.monjeu`.",
  "**{N:Exporter le jeu en APK (Android)}** : un fichier à installer sur un téléphone ou une tablette Android.",
  "**{N:Exporter le jeu web (un fichier HTML)}** : une page qui s'ouvre dans un navigateur, sur un ordinateur ou un téléphone.",
  "**{N:Exporter le jeu pour Windows (.exe)}** : un jeu pour Windows, seulement dans la version PC de YopNext. Lis [YopNext sur PC](guide:pc).",
 ]),
 ('tip', "Pour mettre à jour un jeu déjà installé, garde le même nom et le même identifiant, et exporte-le avec la même installation de YopNext."),

 ('h2', "Si ça ne marche pas", 'souci'),
 ('ul', [
  "**Des bandes noires autour du jeu** : l'écran n'a pas la forme du cadre. Essaie **{N:Remplir}**.",
  "**Android refuse d'installer l'APK** : autorise l'installation d'applications inconnues quand il le demande.",
  "**Pas de musique dans le jeu web** : touche l'écran une fois, le navigateur attend ce geste.",
  "**L'identifiant est refusé** : il faut au moins deux mots séparés par un point.",
 ]),

 ('h2', "Pour aller plus loin", 'plus'),
 ('p', "Pour changer de projet, lis [L'écran d'accueil](guide:accueil). Pour régler une seule scène, lis [Réglages de la scène](guide:scene)."),
]
