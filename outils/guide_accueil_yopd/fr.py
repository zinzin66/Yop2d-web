"""Guide « L'écran d'accueil » (YopNext), en français. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "L'écran d'accueil de YopNext"
MENU = "L'écran d'accueil"
SOUS_TITRE = "Guide · avec des captures"
DESCRIPTION = "Le premier écran de YopNext : retrouver ses projets, créer un jeu, ouvrir un exemple, installer un module et régler la langue ou la taille des boutons."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopNext, à partir de l'essai 254. Les captures sont en anglais."
PIED = "YopNext · L'écran d'accueil"
BLOCS = [
 ('h2', "À quoi ça sert", 'but'),
 ('p', "C'est le premier écran de YopNext. En haut, 3 onglets : **{N:Mes projets}**, **{N:Exemples}** et **{N:Modules}**. À gauche, tu choisis ; à droite, tu vois les détails et les boutons."),
 ('img', 'accueil_1.jpg', "L'onglet {N:Mes projets} : les projets à gauche, le projet choisi à droite"),

 ('h2', "{N:Mes projets}", 'projets'),
 ('p', "Touche un projet pour le choisir. Touche-le encore une fois pour l'ouvrir. À droite :"),
 ('ul', [
  "**{N:Ouvrir}** : modifier le projet. **{N:▶  Jouer}** : lancer le jeu tout de suite.",
  "**{N:Renommer...}** : changer son nom.",
  "**{N:Dupliquer}** : faire une copie, pratique avant un gros changement.",
  "**{N:Copies...}** : YopNext garde tout seul les 3 dernières versions, une toutes les 10 minutes de travail. Touche **{N:Revenir à cette version}** pour retrouver une ancienne version.",
  "**{N:Supprimer}** : YopNext demande d'abord si tu es sûr.",
  "**{N:Importer (zip)...}**, en haut : ajouter un projet YopNext reçu dans un fichier .zip.",
 ]),
 ('att', "Un projet supprimé l'est **pour toujours**, avec ses copies."),

 ('h2', "{N:Nouveau projet}", 'nouveau'),
 ('ol', [
  "Touche **{N:+ Créer un projet...}**, en haut.",
  "Écris le nom de ton jeu.",
  "Choisis la première scène : **2D**, **3D** ou **{N:Novel}** (une histoire à choix).",
  "Choisis l'écran, **{N:Paysage (couché)}** ou **{N:Portrait (debout)}**, puis touche **{N:Créer}**.",
 ]),
 ('img', 'accueil_2.jpg', "La fenêtre {N:Nouveau projet}"),
 ('tip', "Tu t'es trompé d'écran ? Ça se change plus tard, dans le projet : **{N:Projet}** → **{N:Écran du jeu...}**"),

 ('h2', "{N:Exemples}", 'exemples'),
 ('p', "Des jeux et des démos déjà faits, à ouvrir pour jouer ou pour voir comment ils marchent."),
 ('img', 'accueil_3.jpg', "L'onglet {N:Exemples} : à droite, l'exemple choisi"),
 ('ol', [
  "Trouve un exemple avec les filtres ou avec **{N:Chercher}**.",
  "Touche-le pour lire sa description, puis touche **{N:Ouvrir}**. Il se télécharge s'il le faut.",
  "Ta copie est maintenant dans **{N:Mes projets}** : tu peux tout y changer.",
 ]),
 ('tip', "Un ✓ montre les exemples déjà sur ton appareil. **{N:Ouvrir}** rouvre ta copie ; **{N:Nouvelle copie}** repart de l'exemple d'origine."),

 ('h2', "{N:Modules}", 'modules'),
 ('p', "Des images, des sons et des instruments en plus pour tes jeux. Tu installes seulement ce qui te sert, et YopNext reste léger."),
 ('img', 'accueil_4.jpg', "L'onglet {N:Modules} : la taille est écrite sous chaque nom"),
 ('ol', [
  "Touche un module, puis **{N:Installer}**.",
  "Dans ton projet, va dans **{N:Outils}** → **{N:Assets...}** → **{N:Bibliothèque YopNext}**. Les instruments, eux, sont dans **{N:Outils}** → **{N:Musique...}**",
  "Prends ce qu'il te faut : c'est copié dans ton projet.",
 ]),
 ('tip', "Tu peux supprimer un module pour gagner de la place : tes projets gardent ce qu'ils utilisent déjà."),

 ('h2', "{N:Réglages} ⚙", 'reglages'),
 ('p', "Touche la roue dentée ⚙, en haut à droite."),
 ('img', 'reglages/{langue}.png', "La fenêtre {N:Réglages}"),
 ('ul', [
  "**{N:Langue}** : 13 langues au choix. Voir [Choisir la langue](guide:langue).",
  "**{N:Taille}** : **{N:Petite}**, **{N:Normale}**, **{N:Grande}** ou **{N:Très grande}**, pour régler la grosseur des textes et des boutons de YopNext. **{N:Petite}** laisse le plus de place à ton jeu : elle est pensée pour le PC. Tes jeux ne changent pas.",
  "**{N:Statistiques anonymes}** : décoche la case si tu ne veux pas en envoyer.",
  "**{N:Guides}** et **Discord** : lire les aides, ou poser une question.",
 ]),

 ('h2', "Si ça ne marche pas", 'souci'),
 ('ul', [
  "**La liste des exemples est presque vide** : il faut Internet. Vérifie la connexion, puis touche ↻.",
  "**« {N:Mettez YopNext à jour} » est écrit en rouge** : cet exemple demande une version de YopNext plus récente que la tienne.",
  "**Les textes sont trop petits** : touche ⚙, puis choisis **{N:Grande}** dans **{N:Taille}**.",
  "**Le projet est abîmé après une erreur** : choisis-le, puis touche **{N:Copies...}**",
 ]),

 ('h2', "Pour aller plus loin", 'plus'),
 ('p', "Pour régler ta première scène, lis [Les réglages de la scène](guide:scene). Pour faire bouger ton héros, lis [Le comportement d'un objet](guide:comportement)."),
]
