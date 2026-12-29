"""Guide « Faire un beau titre » (YopNext), en italien (mêmes blocs que fr.py)."""
TITRE = "Fare un bel titolo per il tuo gioco"
MENU = "Titoli"
SOUS_TITRE = "Guida · con schermate"
DESCRIPTION = "In YopNext, lo strumento Titoli trasforma un testo nel logo di un gioco: 12 modelli, tavolozze di colori, rilievo, immagini dentro le lettere e animazioni, senza nessun nodo."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, dalla versione di prova 252. Le schermate sono in francese."
PIED = "YopNext · lo strumento Titoli"
BLOCS = [
 ('h2', "Che cosa faremo", 'but'),
 ('p', "Lo strumento **{N:Titres}** trasforma poche parole in un **vero titolo di gioco**: lettere d'oro, di ghiaccio o di fiamme, con rilievo, un'ombra e perfino un'animazione. Si fa tutto toccando, **senza nessun programma di disegno**."),
 ('tip', "Hai fretta? Apri lo strumento, scrivi il tuo titolo, tocca un modello, poi **{N:Poser dans la scène}**. Tutto qui."),

 ('h2', "1. Aprire lo strumento", 'ouvrir'),
 ('p', "In una scena 2D, tocca **{N:Outils}**, poi **{N:Titres...}**."),
 ('img', 'menus/{langue}/outils.png', "Il menu {N:Outils}: {N:Titres...} è nel gruppo {N:Images et décors}"),
 ('p', "Hai già un testo nella tua scena? Apri la [finestra Testo](guide:texte), pagina **{N:Style}**, e tocca **{N:En faire un titre...}**: lo strumento si apre con le tue parole."),

 ('h2', "2. Scrivere e scegliere un modello", 'modele'),
 ('ol', [
  "Scrivi il tuo titolo nella casella sopra l'immagine. **{N:+ Ligne}** aggiunge una riga, fino a quattro.",
  "Tocca uno dei dodici **{N:Modèles}**, a sinistra: ognuno è scritto nel proprio stile.",
  "Con due dita sull'immagine, ingrandisci o sposta la vista. **{N:Ajuster}** la rimette a posto, **{N:Fond}** cambia il colore dietro, per controllare che il titolo resti leggibile.",
 ]),
 ('img', 'titres_1.jpg', "Il modello {N:Dessin animé} e la pagina {N:Couleurs}"),
 ('tip', "Tocca una parte del titolo nell'immagine, per esempio il suo contorno: lo strumento apre da solo la regolazione giusta."),

 ('h2', "3. I colori", 'couleurs'),
 ('ul', [
  "**{N:Un toucher, tout change}**: dodici gruppi di colori che stanno bene insieme. Comincia da qui.",
  "**{N:Surprends-moi}** cambia tutto a caso: il modello, i colori, il font, la forma e l'animazione. Tocca di nuovo per un'altra idea.",
  "**{N:L'intérieur des lettres}**: **{N:Uni}**, **{N:Dégradé}**, **{N:Métal}** o **{N:Image}**.",
  "Sotto, ogni pulsante cambia un solo colore: quello in alto, quello in basso, il contorno, l'ombra…",
 ]),

 ('h2', "4. La forma delle lettere", 'lettres'),
 ('img', 'titres_2.jpg', "La pagina {N:Lettres}: la forma, lo spazio e il font"),
 ('ul', [
  "**{N:Droit}**, **{N:Arc}**, **{N:Vague}**, **{N:Gonflé}** o **{N:Dansant}**: la forma di tutta la riga.",
  "**{N:Entre les lettres}** e **{N:Entre les lignes}** allargano o stringono il testo, **{N:Penché}** inclina le lettere.",
  "**{N:Police}** cambia il disegno delle lettere. Puoi anche usare un font tuo.",
 ]),

 ('h2', "5. Gli effetti", 'effets'),
 ('img', 'titres_3.jpg', "La pagina {N:Effets}: tocca ON o OFF per accendere o spegnere un effetto, tocca il suo nome per regolarlo"),
 ('p', "Sono sette: **{N:Contour}**, **{N:Deuxième contour}**, **{N:Épaisseur 3D}**, **{N:Bord en relief}**, **{N:Brillance}**, **{N:Ombre}** e **{N:Lueur}**."),
 ('tip', "Un contorno scuro e un'ombra bastano spesso a rendere un titolo leggibile dappertutto."),

 ('h2', "6. Un'immagine dentro le lettere", 'image'),
 ('img', 'titres_4.jpg', "La pagina {N:Image}: lava, legno, erba, stelle, pietra, tigre e pois"),
 ('p', "Tocca un'immagine: riempie le lettere. **{N:Mes images...}** mostra quelle del tuo progetto."),

 ('h2', "7. Animare il titolo", 'animer'),
 ('img', 'titres_5.jpg', "La pagina {N:Animer}: l'animazione si vede nell'immagine"),
 ('ul', [
  "**{N:Reflet}**: una luce attraversa le lettere.",
  "**{N:Respire}**: il titolo si ingrandisce e si rimpicciolisce dolcemente.",
  "**{N:Flotte}**: sale e scende.",
  "**{N:Arrive}**: appare all'inizio della scena.",
  "**{N:Néon}**: lampeggia come un'insegna luminosa.",
 ]),
 ('p', "**{N:Vitesse}** regola il ritmo. L'animazione funziona nel gioco **senza nessun nodo**."),

 ('h2', "8. Metterlo nel gioco", 'poser'),
 ('ol', [
  "Dai un nome al tuo stile, in alto a sinistra.",
  "Tocca **{N:Poser dans la scène}**: il titolo appare nella scena, e il suo stile si conserva in **{N:Mes titres}**.",
  "Trascinalo al suo posto, come qualsiasi altro oggetto.",
 ]),
 ('ul', [
  "Sei partito da un testo **già nella scena**? Tocca invece **{N:Enregistrer}**: quel testo prende lo stile. {N:Poser dans la scène} ne aggiungerebbe un secondo.",
  "Nella **{N:Bibliothèque...}**, la scelta **{N:Titres}** mostra i tuoi titoli e i modelli: un tocco li mette nella scena.",
 ]),
 ('p', "Un titolo resta un vero testo: il nodo **{N:Modifier le texte}** funziona, e anche un punteggio come `{score}`. Per ridargli le sue lettere semplici, scegli **{N:Aucun}** in **{N:Style du titre}**, nelle sue regolazioni."),
 ('att', "I titoli si mettono in una scena 2D o in un HUD (ciò che resta fisso sopra il gioco), non tra gli oggetti di una scena 3D."),
]
