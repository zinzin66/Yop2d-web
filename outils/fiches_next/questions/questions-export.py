# Questions « export, partage et réglages du jeu » pour Yop2D Next (fiches X-1 à X-10 de PROPOSITION_FICHES.md). Voir CONSIGNES.md.
T = {}
T["fr"] = {
 "titre_page": "Questions sur l'export, le partage et les réglages du jeu | Yop2D Next",
 "description": "Publier sur Google Play, jeu en portrait, bandes noires, résolution, partager un projet, numéro de version, vendre son jeu : les réponses pour Yop2D Next.",
 "h1": "Questions sur l'export, le partage et les réglages du jeu",
 "carte": ["Export, partage et réglages du jeu", "Google Play, portrait, bandes noires, version…"],
 "blocs": [
  ["p", "Ton jeu est prêt ? Voici comment le régler, le partager et le publier. Les noms en **gras** sont ceux que tu vois à l'écran."],
  ["tip", "Un mot que tu ne comprends pas ? Voir [Les mots de Yop2D](guide:glossaire)."],
  ["h2", "Comment publier mon jeu sur Google Play ?", "google-play"],
  ["bloc", [["ol", [
   "Dans l'éditeur : **{N:Menu}** → **{N:Créer le jeu}** → **{N:Google Play (AAB)}**.",
   "Écris le nom du jeu, choisis son icône, vérifie le **{N:Numéro de version du jeu}**, puis **{N:Continuer}**. Le fichier AAB arrive dans le dossier **Téléchargements**.",
   "Envoie ce fichier dans la console Google Play (play.google.com/console). Il faut un compte développeur Google : Google demande un petit paiement, une seule fois.",
   "Le fichier est signé avec **ta clé de signature** : c'est ta « clé d'importation » pour Google Play. Chaque mise à jour doit avoir la même : sauvegarde-la (question suivante)."]]]],
  ["tip", "Pour essayer ton jeu sur ton téléphone avant, fabrique plutôt l'APK : [Créer l'APK de son jeu](guide:faire-apk)."],
  ["h2", "Comment garder ma clé de signature ?", "cle-signature"],
  ["p", "Ta clé de signature est la « carte d'identité » de tes jeux : chaque mise à jour d'un jeu (APK ou Google Play) doit avoir la même clé. C'est **ta** clé, créée sur ta tablette à ton premier export : ce n'est pas celle de Yop2D Next."],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Créer le jeu}** → **{N:Ma clé de signature}** → **{N:Sauvegarder ma clé}**. Le fichier **ma-cle-yop2d.p12** arrive dans le dossier **Téléchargements** ; **{N:Envoyer…}** le met à l'abri (Google Drive, clé USB…).",
   "Après une réinstallation de Yop2D Next ou sur une nouvelle tablette : même chemin, **{N:Reprendre ma clé}**, puis choisis ce fichier. Tes jeux se mettent à jour comme avant."]]]],
  ["attention", "Ne donne jamais ce fichier à personne : avec lui, quelqu'un pourrait publier de fausses mises à jour de tes jeux."],
  ["h2", "Comment faire un jeu en mode portrait (vertical) ?", "portrait"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Format du jeu}** : choisis **{N:Portrait}**, puis **{N:Valider}**.",
   "Les objets déjà posés ne bougent pas : replace-les dans la nouvelle zone du jeu.",
   "Le jeu créé (APK, Google Play) s'ouvre alors debout."]]]],
  ["h2", "Pourquoi mon jeu a des bandes noires sur certains téléphones ?", "bandes-noires"],
  ["bloc", [["ul", [
   "Les téléphones n'ont pas tous la même forme d'écran. Par défaut, le jeu garde sa forme : sur un écran plus allongé, des bandes noires apparaissent sur les côtés.",
   "Pour changer : **{N:Menu}** → **{N:Réglages du jeu}** → **{N:Adapter à l'écran du joueur}**. **{N:Étirer}** prend tout l'écran mais élargit un peu les images. **{N:Remplir}** prend tout l'écran sans rien déformer : le décor continue sur les côtés.",
   "Avec **{N:Remplir}**, mets du décor au-delà des pointillés de la scène. Pour qu'un bouton ou un score reste dans un coin de l'écran : touche-le, et dans l'Inspecteur choisis une flèche dans **{N:Coller au bord de l'écran}**."]]]],
  ["h2", "Comment changer la taille (la résolution) du jeu ?", "resolution"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Format du jeu}** → **{N:Avancé : dimensions libres}** : **{N:Résolution du jeu (largeur / hauteur)}**.",
   "De base, le jeu fait 1920 x 1080 en paysage et 1080 x 1920 en portrait : c'est très bien pour presque tous les jeux.",
   "Le jeu s'adapte ensuite à l'écran de chaque joueur (voir la question sur les bandes noires)."]]]],
  ["h2", "Comment partager mon projet avec un ami ?", "partager-projet"],
  ["bloc", [["ol", [
   "**{N:Menu}** → **{N:Partager le projet (.zip)}**. Tout ton projet (scènes, nœuds, images, sons) est rangé dans un seul fichier .zip, dans le dossier **Téléchargements**.",
   "Touche **{N:Envoyer…}** pour l'envoyer (messagerie, mail, Drive…). Tu peux aussi le faire depuis **{N:Mes projets}** : l'icône de partage à côté du projet.",
   "Ton ami ouvre Yop2D Next → **{N:Mes projets}** → **{N:Importer un projet (.zip)}** et choisit le fichier."]]]],
  ["tip", "C'est aussi une bonne façon de garder une copie de ton projet, ou de le passer sur une autre tablette."],
  ["h2", "Comment changer le numéro de version de mon jeu ?", "numero-version"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Créer le jeu}** → choisis APK, Google Play ou jeu web : la case **{N:Numéro de version du jeu}** est dans la fenêtre qui s'ouvre.",
   "La première fois : 1.0. Puis monte-le à chaque nouvelle version : 1.1, 1.2…",
   "APK : Android sait alors que c'est une mise à jour et l'installe par-dessus l'ancienne. Google Play refuse deux envois avec le même numéro."]]]],
  ["h2", "À quoi sert « {N:Garder l'écran allumé pendant le jeu} » ?", "ecran-allume"],
  ["bloc", [["ul", [
   "Ce réglage est dans la fenêtre de **{N:Créer le jeu}** (APK, Google Play, jeu web). Il est coché au départ.",
   "Coché : l'écran du joueur ne s'éteint pas pendant la partie, même s'il ne touche pas l'écran (histoire à lire, minuteur, jeu où l'on regarde).",
   "Décoché : le téléphone s'éteint tout seul comme d'habitude, au bout de quelques instants sans toucher."]]]],
  ["h2", "Puis-je vendre mon jeu ? Y a-t-il un logo Yop2D dedans ?", "vendre-logo"],
  ["bloc", [["ul", [
   "Yop2D est gratuit, sans publicité. Les jeux que tu crées sont **à toi** : tu peux les donner ou les vendre.",
   "Il n'y a **aucun logo ni filigrane** Yop2D dans tes jeux. Seule exception : si tu ne choisis pas d'**{N:Icône du jeu}**, l'application prend l'icône de Yop2D ; choisis la tienne avec **{N:Choisir l'icône du jeu…}**.",
   "Les images, sons et musiques de la **{N:Bibliothèque Yop2D Next}** peuvent être utilisés dans tes jeux. Ceux que tu importes doivent être à toi ou libres de droits."]]]],
  ["h2", "À quoi sert « {N:Cadence du jeu (pas par seconde)} » ?", "cadence"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Cadence du jeu (pas par seconde)}** : combien de fois par seconde le jeu fait avancer les objets.",
   "**60** (le réglage de départ) : le jeu va à la même vitesse sur tous les écrans. **Garde 60.**",
   "**{N:Auto}** suit l'écran : le jeu va plus vite sur un écran rapide (90 ou 120 Hz). 30 le rend plus lent ; 90 et 120, plus rapide."]]]],
  ["h2", "À quoi sert « {N:Prévenir le joueur si son appareil a du mal} » ?", "appareil-lent"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Cadence du jeu (pas par seconde)}** : la case **{N:Prévenir le joueur si son appareil a du mal}** (cochée au départ). Elle sert aussi pour les jeux 2D.",
   "Dans le jeu créé, si le jeu reste vraiment trop lent sur le téléphone du joueur (pendant 8 secondes), un petit message poli lui conseille, **une seule fois**, de fermer les autres applications.",
   "Décoche-la si tu ne veux jamais de ce message. Quand tu essaies ton jeu avec **{N:Jouer}**, Yop2D te prévient aussi, avec des conseils (moins d'objets, images plus petites)."]]]],
  ["tip", "Pour fabriquer ton jeu : [Créer l'APK](guide:faire-apk), [Créer un jeu web](guide:faire-jeu-web), [Changer l'icône et le nom](guide:faire-icone)."]
 ]
}
T["en"] = {
 "titre_page": "Questions about export, sharing and game settings | Yop2D Next",
 "description": "Publishing on Google Play, portrait games, black bars, resolution, sharing a project, version number, selling your game: the answers for Yop2D Next users.",
 "h1": "Questions about export, sharing and game settings",
 "carte": ["Export, sharing and game settings", "Google Play, portrait, black bars, version…"],
 "blocs": [
  ["p", "Is your game ready? Here is how to set it up, share it and publish it. The names in **bold** are the ones you see on the screen."],
  ["tip", "A word you don't understand? See [The words of Yop2D](guide:glossaire)."],
  ["h2", "How do I publish my game on Google Play?", "google-play"],
  ["bloc", [["ol", [
   "In the editor: **{N:Menu}** → **{N:Créer le jeu}** → **{N:Google Play (AAB)}**.",
   "Type the name of the game, choose its icon, check the **{N:Numéro de version du jeu}**, then **{N:Continuer}**. The AAB file goes into the **Downloads** folder.",
   "Upload this file in the Google Play Console (play.google.com/console). You need a Google developer account: Google asks for a small payment, only once.",
   "The file is signed with **your signing key**: it is your “upload key” for Google Play. Every update must have the same one: save it (next question)."]]]],
  ["tip", "To try your game on your phone first, make the APK instead: [Create your game's APK](guide:faire-apk)."],
  ["h2", "How do I keep my signing key?", "cle-signature"],
  ["p", "Your signing key is the “ID card” of your games: every update of a game (APK or Google Play) must have the same key. It is **your** key, created on your tablet at your first export: it is not Yop2D Next's key."],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Créer le jeu}** → **{N:Ma clé de signature}** → **{N:Sauvegarder ma clé}**. The file **ma-cle-yop2d.p12** goes into the **Downloads** folder; **{N:Envoyer…}** puts it somewhere safe (Google Drive, USB stick…).",
   "After reinstalling Yop2D Next or on a new tablet: same path, **{N:Reprendre ma clé}**, then choose that file. Your games update just like before."]]]],
  ["attention", "Never give this file to anyone: with it, someone could publish fake updates of your games."],
  ["h2", "How do I make a game in portrait mode (vertical)?", "portrait"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Format du jeu}**: choose **{N:Portrait}**, then **{N:Valider}**.",
   "Objects you already placed don't move: put them back inside the new game area.",
   "The created game (APK, Google Play) then opens upright."]]]],
  ["h2", "Why does my game have black bars on some phones?", "bandes-noires"],
  ["bloc", [["ul", [
   "Phones don't all have the same screen shape. By default, the game keeps its shape: on a longer screen, black bars appear on the sides.",
   "To change it: **{N:Menu}** → **{N:Réglages du jeu}** → **{N:Adapter à l'écran du joueur}**. **{N:Étirer}** fills the whole screen but widens the images a little. **{N:Remplir}** fills the whole screen without stretching anything: the scenery continues on the sides.",
   "With **{N:Remplir}**, put scenery beyond the dotted lines of the scene. To keep a button or a score in a corner of the screen: tap it, and in the Inspector choose an arrow in **{N:Coller au bord de l'écran}**."]]]],
  ["h2", "How do I change the size (resolution) of the game?", "resolution"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Format du jeu}** → **{N:Avancé : dimensions libres}**: **{N:Résolution du jeu (largeur / hauteur)}**.",
   "By default, the game is 1920 x 1080 in landscape and 1080 x 1920 in portrait: that is fine for almost every game.",
   "The game then adapts to each player's screen (see the question about black bars)."]]]],
  ["h2", "How do I share my project with a friend?", "partager-projet"],
  ["bloc", [["ol", [
   "**{N:Menu}** → **{N:Partager le projet (.zip)}**. Your whole project (scenes, nodes, images, sounds) is put into a single .zip file, in the **Downloads** folder.",
   "Tap **{N:Envoyer…}** to send it (messaging app, email, Drive…). You can also do it from **{N:Mes projets}**: the share icon next to the project.",
   "Your friend opens Yop2D Next → **{N:Mes projets}** → **{N:Importer un projet (.zip)}** and picks the file."]]]],
  ["tip", "It is also a good way to keep a copy of your project, or to move it to another tablet."],
  ["h2", "How do I change my game's version number?", "numero-version"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Créer le jeu}** → choose APK, Google Play or web game: the **{N:Numéro de version du jeu}** box is in the window that opens.",
   "The first time: 1.0. Then raise it with each new version: 1.1, 1.2…",
   "APK: Android then knows it is an update and installs it over the old one. Google Play refuses two uploads with the same number."]]]],
  ["h2", "What is “{N:Garder l'écran allumé pendant le jeu}” for?", "ecran-allume"],
  ["bloc", [["ul", [
   "This setting is in the **{N:Créer le jeu}** window (APK, Google Play, web game). It is ticked at the start.",
   "Ticked: the player's screen doesn't turn off during the game, even if they don't touch it (a story to read, a timer, a game you watch).",
   "Unticked: the phone turns off by itself as usual, after a few moments without a touch."]]]],
  ["h2", "Can I sell my game? Is there a Yop2D logo in it?", "vendre-logo"],
  ["bloc", [["ul", [
   "Yop2D is free, with no ads. The games you make are **yours**: you can give them away or sell them.",
   "There is **no Yop2D logo or watermark** in your games. Only exception: if you don't choose an **{N:Icône du jeu}**, the app uses the Yop2D icon; choose your own with **{N:Choisir l'icône du jeu…}**.",
   "The images, sounds and music of the **{N:Bibliothèque Yop2D Next}** can be used in your games. The ones you import must be yours or free to use."]]]],
  ["h2", "What is “{N:Cadence du jeu (pas par seconde)}” for?", "cadence"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Cadence du jeu (pas par seconde)}**: how many times per second the game moves the objects forward.",
   "**60** (the starting setting): the game runs at the same speed on every screen. **Keep 60.**",
   "**{N:Auto}** follows the screen: the game runs faster on a fast screen (90 or 120 Hz). 30 makes it slower; 90 and 120, faster."]]]],
  ["h2", "What is “{N:Prévenir le joueur si son appareil a du mal}” for?", "appareil-lent"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Cadence du jeu (pas par seconde)}**: the **{N:Prévenir le joueur si son appareil a du mal}** box (ticked at the start). It also works for 2D games.",
   "In the created game, if the game stays really too slow on the player's phone (for 8 seconds), a small polite message advises them, **only once**, to close the other apps.",
   "Untick it if you never want this message. When you try your game with **{N:Jouer}**, Yop2D warns you too, with tips (fewer objects, smaller images)."]]]],
  ["tip", "To make your game: [Create the APK](guide:faire-apk), [Create a web game](guide:faire-jeu-web), [Change the icon and the name](guide:faire-icone)."]
 ]
}
