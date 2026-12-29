"""Guide « Créer une musique » (YopNext), en français.
Mise en forme : **gras**, `code`, [texte](guide:autre_guide), {N:nom français d'un bouton de YopNext} (traduit tout seul),
{N:clé|texte} quand le français montre un autre texte que la clé."""
TITRE = "Créer une musique pour son jeu"
MENU = "Musique"
SOUS_TITRE = "Guide · avec des captures"
DESCRIPTION = "Dans YopNext, l'outil Musique fabrique la musique de votre jeu sans rien connaître au solfège : on pose des blocs tout prêts, on choisit parmi 34 instruments, ou on laisse YopNext inventer une musique."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopNext, à partir de l'essai 243. Les captures sont en français."
PIED = "YopNext · l'outil Musique"
BLOCS = [
 ('h2', "Ce qu'on va faire", 'but'),
 ('p', "L'outil **Musique** fabrique la musique de ton jeu, **sans rien connaître au solfège**. Une musique est faite de **blocs** tout prêts (une mélodie, des accords, une basse, un rythme) posés les uns à côté des autres, comme des briques. Chaque ligne est jouée par un **instrument**."),
 ('tip', "Pressé ? Touche **{N:Inventer...}**, choisis une ambiance, puis **{N:Créer le son}** : ta musique est prête en trois gestes."),

 ('h2', "1. Ouvrir l'outil", 'ouvrir'),
 ('p', "Dans un projet ouvert, touche **{N:Outils}**, puis **{N:Musique...}**."),
 ('img', 'menus/{langue}/outils.png', "Le menu {N:Outils} : {N:Musique...} est dans le groupe {N:Effets et sons}"),
 ('p', "On peut aussi passer par les **{N:Assets}** : dossier **{N:Musiques}**, bouton **{N:Créer}**. Pour retoucher une musique déjà faite, choisis-la dans ce dossier puis touche **{N:Modifier}**."),

 ('h2', "2. L'écran de l'outil", 'ecran'),
 ('img', 'musique_2.jpg', "Une musique : à gauche les instruments, à droite leurs blocs, mesure après mesure"),
 ('ul', [
  "**À gauche**, les **{N:Instruments}** : une ligne par instrument. **{N:Muet}** le fait taire, **{N:Seul}** fait taire tous les autres, la **glissière verte** règle son volume.",
  "**À droite**, la grille : les colonnes numérotées sont les **mesures** (le temps qui passe). Un rectangle de couleur est un **bloc**.",
  "**En haut** : le **nom** de la musique, **{N:▶ Écouter}**, la **{N:Vitesse}**, le nombre de mesures (boutons **–** et **+**) et **{N:Boucle}** (la musique reprend au début, sans coupure).",
  "**↶** et **↷** reviennent en arrière ou refont, autant de fois qu'il faut (à partir de l'essai 259).",
 ]),
 ('tip', "Avec **deux doigts** sur la grille, on se déplace et on agrandit. Un doigt qui glisse sur la colonne des instruments la fait défiler."),

 ('h2', "3. Laisser YopNext inventer", 'inventer'),
 ('ol', [
  "Touche **{N:Inventer...}**.",
  "Choisis une ambiance : **{N:Joyeux}**, **{N:Calme}**, **{N:Mystère}**, **{N:Donjon}**, **{N:Pirate}**…",
  "La musique se joue tout de suite. Touche **encore la même ambiance** pour une autre idée.",
  "Quand elle te plaît, touche **{N:Garder celle-ci}**.",
 ]),
 ('img', 'musique_3.jpg', "{N:Inventer une musique} : une ambiance, et YopNext choisit les blocs et les instruments"),
 ('p', "Rien n'est perdu : **↶** ramène ta musique d'avant."),

 ('h2', "4. Poser un bloc", 'bloc'),
 ('ol', [
  "Touche une **case vide** de la grille, sur la ligne d'un instrument.",
  "Choisis la famille : **{N:Mélodies}**, **{N:Accords}** ou **{N:Lignes de basse}** (pour une batterie : **{N:Rythmes}**).",
  "Le petit bouton **▶** fait écouter un bloc. Touche son nom pour le poser.",
 ]),
 ('img', 'musique_4.jpg', "{N:Poser un bloc} : ▶ pour écouter, le nom pour poser ; les ambiances filtrent la liste"),
 ('p', "Touche un bloc déjà posé pour le régler : **{N:Modifier les notes}**, **{N:Répéter à la suite}**, ou l'enlever. Pour le **déplacer**, glisse-le."),
 ('img', 'musique_9.jpg', "Un bloc choisi (cadre blanc) : ses réglages apparaissent en bas"),
 ('tip', "Une musique agréable a souvent quatre lignes : une mélodie, des accords, une basse et un rythme, dans la **même ambiance**."),

 ('h2', "5. Changer d'instrument", 'instrument'),
 ('ol', [
  "Touche le **nom d'un instrument**, à gauche.",
  "Touche **▶** pour l'écouter, puis son nom pour le prendre.",
 ]),
 ('img', 'musique_5.jpg', "{N:Changer d'instrument} : 34 instruments rangés par familles"),
 ('p', "Sept instruments sont **toujours là** ({N:Synthé}, {N:Nappe}, {N:Basse synthé}, {N:Boîte à rythmes}…). Les **27 vrais instruments** (piano, guitares, violon, flûtes, batterie…) sont dans un petit module : touche **{N:Télécharger}** une seule fois, avec Internet."),
 ('p', "Pour une ligne de plus : **{N:+ Instrument}**, tout en bas de la colonne. Pour en retirer une : touche son nom, puis **{N:Enlever cette piste}**."),

 ('h2', "6. Dessiner ses propres notes", 'notes'),
 ('p', "Dans la fenêtre {N:Poser un bloc}, touche **{N:Dessiner mes notes}** (ou **{N:Modifier les notes}** sur un bloc posé)."),
 ('img', 'musique_6.jpg', "Les notes d'un bloc : plus un trait est haut, plus la note est aiguë ; plus il est long, plus elle dure"),
 ('ul', [
  "**Touche** une case pour poser une note. **Glisse vers la droite** pour l'allonger. **Touche-la encore** pour l'enlever.",
  "**{N:Faciles}** ne garde que les notes qui sonnent toujours bien ensemble : idéal pour commencer. **{N:Blanches}** montre les touches blanches du piano, **{N:Toutes (musique)|Toutes}** montre tout.",
  "**{N:Une idée ?}** écrit une petite mélodie à ta place.",
  "**{N:Défiler}** : le doigt déplace la grille au lieu de dessiner. Touche-le encore pour redessiner.",
  "**{N:Vider}** efface toutes les notes du bloc.",
 ]),
 ('att', "Un bloc posé plusieurs fois dans la musique change **partout** quand on modifie ses notes. YopNext propose alors **{N:Seulement celui-ci}**."),

 ('h2', "7. Créer le son et l'entendre dans le jeu", 'son'),
 ('ol', [
  "Touche **{N:Créer le son}** : une fenêtre s'ouvre, avec le nom, la durée et la taille de la musique.",
  "Change le **nom** si tu veux, puis touche **{N:Valider}**. YopNext écrit alors le fichier : quelques secondes.",
  "Touche **{N:Musique de cette scène}** : la scène ouverte jouera cette musique.",
 ]),
 ('img', 'musique_10.jpg', "La fenêtre {N:Créer le son} : le nom, puis {N:Valider} ou {N:Annuler}"),
 ('img', 'musique_7.jpg', "La musique est prête : elle est rangée dans les {N:Assets}, dossier {N:Musiques}"),
 ('p', "Avec les nœuds, c'est **{N:Jouer une musique}** : par exemple **{N:Au démarrage}** → **{N:Jouer une musique}**."),
 ('tip', "Le jeu exporté n'emporte que le son : il n'a besoin ni des instruments, ni de l'outil."),

 ('h2', "8. Une nouvelle musique, ou en rouvrir une", 'nouvelle'),
 ('img', 'musique_8.jpg', "Une musique toute neuve, après {N:Nouvelle (musique)|Nouvelle}"),
 ('ul', [
  "**{N:Nouvelle (musique)|Nouvelle}** repart d'une musique vide. Celle d'avant revient avec ↶.",
  "**{N:Ouvrir...}** montre les musiques de ton projet et dix musiques **toutes faites**, à écouter puis à transformer.",
 ]),
 ('p', "Les musiques faites avec Yop2D ou Yop2D Next (fichiers `.musique.json`) s'ouvrent aussi avec **{N:Ouvrir...}**."),
]
