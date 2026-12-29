"""Guide « YopNext sur PC » (YopNext), langue : fr. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "YopNext sur PC (Windows) : installer, exporter en .exe"
MENU = "YopNext sur PC"
SOUS_TITRE = "Guide · version Windows"
DESCRIPTION = "YopNext existe aussi pour les PC sous Windows 10 et 11 : installer la version PC, passer un projet de la tablette au PC, et exporter son jeu en .exe."
DEPUIS = "ℹ️ Pour YopNext sur Windows, à partir de l'essai Windows 11."
PIED = "YopNext · YopNext sur PC"
BLOCS = [
 ('h2', "À quoi ça sert", 'but'),
 ('p', "C'est le même YopNext que sur Android, avec la souris et un grand écran. Tu peux commencer un jeu sur ta tablette et le continuer sur ton PC. La version PC sait aussi fabriquer un jeu pour Windows, en un seul fichier **.exe**."),
 ('tip', "La version PC s'améliore à chaque essai. Pense à garder une copie de tes projets."),

 ('h2', "Installer YopNext", 'installer'),
 ('ol', [
  "Vérifie ton PC : il faut Windows 10 ou 11, en 64 bits.",
  "Télécharge la version Windows (un fichier zip) sur [la page de YopNext](accueil:essai).",
  "Clic droit sur le zip, puis « Extraire tout ». Ne lance pas YopNext depuis le zip.",
  "Ouvre le dossier `YopNext`, puis double-clique sur `YopNext.exe`.",
 ]),
 ('tip', "Laisse `YopNext.pak` à côté de `YopNext.exe` : YopNext en a besoin pour démarrer."),

 ('h2', "La souris et le clavier", 'souris'),
 ('ul', [
  "**La molette** : zoomer, dans la scène comme sur la page des nœuds.",
  "**Le bouton droit ou celui du milieu, tenu** : déplacer la vue de la scène.",
  "**La touche F11** : passer en plein écran, ou en sortir.",
  "**La touche Échap** : arrête le jeu que tu essaies. Dans l'éditeur, elle ferme ce qui est ouvert, une chose à la fois : un menu, puis une fenêtre.",
  "**Ctrl + Z et Ctrl + Y** : annuler et refaire.",
  "**Importer une image ou un son** : la fenêtre habituelle de Windows s'ouvre pour choisir le fichier.",
 ]),

 ('h2', "De la tablette au PC", 'passer'),
 ('p', "Un projet passe d'un appareil à l'autre dans un fichier zip."),
 ('ol', [
  "Sur la tablette : **{N:Projet}** → **{N:Partager le projet (zip)...}** → **{N:Exporter le projet (zip)}**.",
  "Copie le fichier zip sur le PC (câble USB, clé USB, e-mail…).",
  "Sur le PC : dans l'écran d'accueil, choisis **{N:Importer (zip)...}**.",
 ]),
 ('tip', "Du PC vers la tablette, c'est pareil. Le projet importé est une copie : continue sur un seul appareil à la fois."),
 ('tip', "**Sans câble, par internet** : à l'export, choisis **Google Drive** ou **Dropbox** dans la fenêtre qui demande où ranger le fichier (l'application doit être installée). Sur le PC, télécharge le zip depuis leur site, puis importe-le."),

 ('h2', "Publier le jeu depuis le PC", 'publier'),
 ('p', "Ouvre **{N:Projet}** → **{N:Publier le jeu (.exe, page web)...}**. Sur PC, tu peux créer un jeu pour Windows (.exe) ou un jeu web :"),
 ('ul', [
  "✅ **{N:Exporter le jeu pour Windows (.exe)}** : un jeu pour les PC sous Windows. YopNext sur Android n'a pas ce bouton.",
  "✅ **{N:Exporter le jeu web (un fichier HTML)}** : une page qui s'ouvre dans un navigateur.",
  "❌ **{N:Exporter le jeu en APK (Android)}** : pas encore possible sur PC. Passe ton projet sur un appareil Android, et exporte l'APK là-bas.",
 ]),

 ('h2', "Le jeu en .exe", 'exe'),
 ('ul', [
  "**Un seul fichier**, de 30 à 40 Mo environ. Donne-le tel quel : le joueur n'a pas besoin de YopNext.",
  "**Plein écran** : le jeu démarre en plein écran. F11 change de mode. Échap sort du plein écran, puis ferme le jeu.",
  "**L'icône** : ajoute à ton projet une image nommée `icone`. Sinon, le jeu prend l'icône de YopNext.",
  "**L'avertissement de Windows** : le joueur peut voir « Windows a protégé votre ordinateur », car le fichier n'est pas signé. Préviens-le.",
  "**Une nouvelle version** : garde le même nom de jeu, et le joueur retrouve ses parties.",
 ]),

 ('h2', "Pas encore possible sur PC", 'limites'),
 ('ul', [
  "**Fabriquer un APK** : il faut un appareil Android.",
  "**Lire les vidéos** : elles ne marchent pour l'instant que sur Android et dans le jeu web.",
  "**Écrire un script dans YopNext** : il s'ouvre dans le Bloc-notes de Windows.",
 ]),

 ('h2', "Si ça ne marche pas", 'souci'),
 ('ul', [
  "**« Windows a protégé votre ordinateur »** : la version de test n'est pas signée. Si ton fichier vient bien de notre site ou de notre Discord, choisis « Informations complémentaires », puis « Exécuter quand même ».",
  "**YopNext ne démarre pas** : vérifie que le zip est extrait et que `YopNext.pak` est à côté de `YopNext.exe`.",
  "**C'est lent, ou il y a un défaut** : envoie-nous le fichier `DIAGNOSTIC.txt`, à côté de `YopNext.exe`, sur [le Discord](https://discord.gg/nHqCcqHZNQ). Il ne contient rien de personnel.",
 ]),

 ('h2', "Pour aller plus loin", 'plus'),
 ('p', "Pour l'écran du jeu et les autres exports, lis [Menu Projet](guide:projet). Pour gérer tes projets, lis [L'écran d'accueil](guide:accueil)."),
]
