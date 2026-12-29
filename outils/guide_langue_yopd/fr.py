"""Guide « Choisir la langue de YopNext », en français.
Mise en forme : **gras**, `code`, [texte](guide:autre_guide), {N:nom français d'un bouton de YopNext} (traduit tout seul)."""
TITRE = "Choisir la langue de YopNext"
MENU = "Choisir la langue"
SOUS_TITRE = "Guide · 13 langues, avec des captures"
DESCRIPTION = "YopNext parle 13 langues : français, anglais, espagnol, allemand, italien, portugais, russe, indonésien, turc, arabe, persan, chinois et japonais. Voici comment choisir sa langue au premier démarrage et comment en changer ensuite."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopNext, à partir de l'essai 228 (13 langues ; 9 depuis l'essai 216)."
PIED = "YopNext · choisir la langue"
BLOCS = [
 ('h2', "Les 13 langues de YopNext", 'langues'),
 ('p', "Tout YopNext (les boutons, les menus, les nœuds, les messages) existe en **13 langues** :"),
 ('ul', [
  "**Français**",
  "**English** (anglais)",
  "**Español** (espagnol)",
  "**Deutsch** (allemand)",
  "**Italiano** (italien)",
  "**Português** (portugais)",
  "**Русский** (russe)",
  "**Bahasa Indonesia** (indonésien)",
  "**Türkçe** (turc)",
  "**العربية** (arabe)",
  "**فارسی** (persan)",
  "**中文** (chinois)",
  "**日本語** (japonais)",
 ]),
 ('tip', "L'arabe et le persan s'écrivent de droite à gauche : les textes sont rangés à droite, les boutons restent à la même place que dans les autres langues."),

 ('h2', "1. Au premier démarrage", 'premier'),
 ('p', "La toute première fois, YopNext ouvre la fenêtre **Language / Langue**. Chaque langue y est écrite **dans sa propre langue** : on la reconnaît sans savoir lire le français."),
 ('ol', [
  "Touche ta langue.",
  "C'est tout : la fenêtre se ferme et YopNext s'affiche dans cette langue.",
 ]),
 ('img', 'langue_2.jpg', "La fenêtre Language / Langue : la langue en bleu est celle qui est utilisée"),

 ('h2', "2. Changer de langue plus tard", 'changer'),
 ('p', "On peut changer de langue quand on veut, depuis la page d'accueil de YopNext (celle qui montre **{N:Mes projets}**) :"),
 ('ol', [
  "Touche la **roue dentée ⚙**, en haut à droite : la fenêtre **{N:Réglages}** s'ouvre.",
  "Sur la ligne **{N:Langue}**, touche le bouton qui porte le nom de la langue actuelle (par exemple « Français › »).",
  "Touche la nouvelle langue : YopNext change tout de suite, sans redémarrer.",
 ]),
 ('img', 'reglages/{langue}.png', "La fenêtre {N:Réglages} : la ligne {N:Langue} est tout en haut"),
 ('p', "Quand un projet est ouvert, on y arrive aussi par le menu **{N:Outils}** : touche la ligne qui commence par « Langue de l'éditeur »."),
 ('tip', "Tu as choisi une langue que tu ne sais pas lire ? Cherche la roue dentée ⚙ en haut à droite de la page d'accueil, puis touche le **premier bouton** de la petite fenêtre : la liste des langues revient."),

 ('h2', "Ce que la langue change (et ne change pas)", 'effet'),
 ('ul', [
  "**Elle change** : tous les textes de YopNext, y compris les noms des nœuds.",
  "**Elle ne change pas** tes projets : les noms de tes objets, de tes scènes et les textes de ton jeu restent comme tu les as écrits.",
  "Un projet fait dans une langue s'ouvre sans souci dans une autre : rien n'est perdu.",
 ]),
 ('att', "Les traductions sont récentes et n'ont pas encore été relues par des personnes dont c'est la langue. Une phrase bizarre ou un mot coupé ? Dis-le sur le Discord de Yop2D (bouton **Discord** des {N:Réglages}) : ce sera corrigé."),

 ('h2', "Dans la même fenêtre", 'reglages'),
 ('ul', [
  "**{N:Taille}** : **{N:Petite}**, **{N:Normale}**, **{N:Grande}** ou **{N:Très grande}**, pour régler la grosseur des textes et des boutons de YopNext. **{N:Petite}** laisse le plus de place à ton jeu : elle est pensée pour le PC.",
  "**{N:Statistiques anonymes}** : à décocher si tu ne veux pas les envoyer.",
  "**{N:Guides}** : ouvre les pages d'aide de YopNext (elles existent dans les 13 langues).",
 ]),

 ('h2', "Pour aller plus loin", 'plus'),
 ('p', "Envie de raconter une histoire ? Lis [Le mode Novel](guide:novel) : une histoire peut elle aussi être écrite en plusieurs langues."),
]
