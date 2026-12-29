"""Guide « Créer une musique » (YopNext), in English (same blocks as fr.py)."""
TITRE = "Make music for your game"
MENU = "Music"
SOUS_TITRE = "Guide · with screenshots"
DESCRIPTION = "In YopNext, the Music tool makes the music of your game with no music theory at all: you place ready-made blocks, choose among 34 instruments, or let YopNext invent a tune."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from test build 243. The screenshots are in French."
PIED = "YopNext · the Music tool"
BLOCS = [
 ('h2', "What we are going to do", 'but'),
 ('p', "The **Music** tool makes the music of your game, **with no music theory at all**. A tune is made of ready-made **blocks** (a melody, chords, a bass line, a rhythm) placed side by side, like bricks. Each row is played by an **instrument**."),
 ('tip', "In a hurry? Tap **{N:Inventer...}**, pick a mood, then **{N:Créer le son}**: your music is ready in three taps."),

 ('h2', "1. Open the tool", 'ouvrir'),
 ('p', "In an open project, tap **{N:Outils}**, then **{N:Musique...}**."),
 ('img', 'menus/{langue}/outils.png', "The {N:Outils} menu: {N:Musique...} is in the {N:Effets et sons} group"),
 ('p', "You can also go through the **{N:Assets}**: **{N:Musiques}** folder, **{N:Créer}** button. To change a tune you already made, pick it in that folder and tap **{N:Modifier}**."),

 ('h2', "2. The tool's screen", 'ecran'),
 ('img', 'musique_2.jpg', "A tune: the instruments on the left, their blocks on the right, bar after bar"),
 ('ul', [
  "**On the left**, the **{N:Instruments}**: one row per instrument. **{N:Muet}** silences it, **{N:Seul}** silences all the others, the **green slider** sets its volume.",
  "**On the right**, the grid: the numbered columns are the **bars** (time passing). A coloured rectangle is a **block**.",
  "**At the top**: the **name** of the tune, **{N:▶ Écouter}**, the **{N:Vitesse}**, the number of bars (**–** and **+** buttons) and **{N:Boucle}** (the music starts again with no gap).",
  "**↶** and **↷** undo or redo, as many times as you need (from test build 259).",
 ]),
 ('tip', "With **two fingers** on the grid, you move around and zoom. One finger sliding on the instrument column scrolls it."),

 ('h2', "3. Let YopNext invent", 'inventer'),
 ('ol', [
  "Tap **{N:Inventer...}**.",
  "Pick a mood: **{N:Joyeux}**, **{N:Calme}**, **{N:Mystère}**, **{N:Donjon}**, **{N:Pirate}**…",
  "The music plays right away. Tap **the same mood again** for another idea.",
  "When you like it, tap **{N:Garder celle-ci}**.",
 ]),
 ('img', 'musique_3.jpg', "{N:Inventer une musique}: one mood, and YopNext picks the blocks and the instruments"),
 ('p', "Nothing is lost: **↶** brings your previous tune back."),

 ('h2', "4. Place a block", 'bloc'),
 ('ol', [
  "Tap an **empty cell** of the grid, on an instrument's row.",
  "Choose the family: **{N:Mélodies}**, **{N:Accords}** or **{N:Lignes de basse}** (for a drum kit: **{N:Rythmes}**).",
  "The small **▶** button plays a block. Tap its name to place it.",
 ]),
 ('img', 'musique_4.jpg', "{N:Poser un bloc}: ▶ to listen, the name to place it; the moods filter the list"),
 ('p', "Tap a block already placed to set it up: **{N:Modifier les notes}**, **{N:Répéter à la suite}**, or remove it. To **move** it, drag it."),
 ('img', 'musique_9.jpg', "A selected block (white frame): its settings appear at the bottom"),
 ('tip', "A pleasant tune often has four rows: a melody, chords, a bass line and a rhythm, in the **same mood**."),

 ('h2', "5. Change the instrument", 'instrument'),
 ('ol', [
  "Tap the **name of an instrument**, on the left.",
  "Tap **▶** to hear it, then its name to take it.",
 ]),
 ('img', 'musique_5.jpg', "{N:Changer d'instrument}: 34 instruments sorted by family"),
 ('p', "Seven instruments are **always there** ({N:Synthé}, {N:Nappe}, {N:Basse synthé}, {N:Boîte à rythmes}…). The **27 real instruments** (piano, guitars, violin, flutes, drums…) are in a small module: tap **{N:Télécharger}** just once, with Internet."),
 ('p', "For one more row: **{N:+ Instrument}**, at the very bottom of the column. To remove one: tap its name, then **{N:Enlever cette piste}**."),

 ('h2', "6. Draw your own notes", 'notes'),
 ('p', "In the {N:Poser un bloc} window, tap **{N:Dessiner mes notes}** (or **{N:Modifier les notes}** on a placed block)."),
 ('img', 'musique_6.jpg', "The notes of a block: the higher a bar is, the higher the note; the longer it is, the longer it lasts"),
 ('ul', [
  "**Tap** a cell to place a note. **Drag to the right** to make it longer. **Tap it again** to remove it.",
  "**{N:Faciles}** keeps only the notes that always sound good together: ideal to begin. **{N:Blanches}** shows the white keys of the piano, **{N:Toutes (musique)|Toutes}** shows everything.",
  "**{N:Une idée ?}** writes a short melody for you.",
  "**{N:Défiler}**: your finger moves the grid instead of drawing. Tap it again to draw.",
  "**{N:Vider}** erases all the notes of the block.",
 ]),
 ('att', "A block placed several times in the tune changes **everywhere** when you edit its notes. YopNext then offers **{N:Seulement celui-ci}**."),

 ('h2', "7. Create the sound and hear it in the game", 'son'),
 ('ol', [
  "Tap **{N:Créer le son}**: a window opens, with the name, the length and the size of the tune.",
  "Change the **name** if you want, then tap **{N:Valider}**. YopNext then writes the file: a few seconds.",
  "Tap **{N:Musique de cette scène}**: the open scene will play this music.",
 ]),
 ('img', 'musique_10.jpg', "The {N:Créer le son} window: the name, then {N:Valider} or {N:Annuler}"),
 ('img', 'musique_7.jpg', "The music is ready: it is stored in the {N:Assets}, {N:Musiques} folder"),
 ('p', "With nodes, it is **{N:Jouer une musique}**: for example **{N:Au démarrage}** → **{N:Jouer une musique}**."),
 ('tip', "The exported game only carries the sound: it needs neither the instruments nor the tool."),

 ('h2', "8. A new tune, or reopen one", 'nouvelle'),
 ('img', 'musique_8.jpg', "A brand-new tune, after {N:Nouvelle (musique)|Nouvelle}"),
 ('ul', [
  "**{N:Nouvelle (musique)|Nouvelle}** starts again from an empty tune. The previous one comes back with ↶.",
  "**{N:Ouvrir...}** shows the tunes of your project and ten **ready-made** tunes, to listen to and then transform.",
 ]),
 ('p', "Tunes made with Yop2D or Yop2D Next (`.musique.json` files) also open with **{N:Ouvrir...}**."),
]
