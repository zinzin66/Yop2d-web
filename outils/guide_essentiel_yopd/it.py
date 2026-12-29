"""Fiche « L'essentiel à savoir » (YopNext), en italien. Mise en forme : voir outils/generer_yopd.py. Traduit par Claude, PAS RELU."""
TITRE = "L'essenziale di YopNext: file, unità, posizioni"
MENU = "L'essenziale"
SOUS_TITRE = "Una scheda da tenere a portata di mano"
DESCRIPTION = "I file che YopNext sa leggere (immagini, suoni, musiche, 3D, video, font), le unità (metri, secondi, gradi), il centro della scena e degli oggetti, i limiti."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, a partire dalla versione di prova 264."
PIED = "YopNext · L'essenziale"
BLOCS = [
 ('h2', "In 10 righe", 'resume'),
 ('ul', [
  "**Le distanze sono in metri**, non in pixel. 100 pixel di un'immagine = 1 metro.",
  "**Il punto 0 ; 0 è al centro dello schermo del gioco**, non in un angolo.",
  "**X va verso destra, Y va verso l'alto.** In 3D, Z va verso il fondo.",
  "**La posizione di un oggetto 2D è il suo centro.** In 3D è di solito la parte bassa dell'oggetto, appoggiata a terra.",
  "**Il tempo è in secondi**, le velocità in metri al secondo, gli angoli in gradi.",
  "**Immagini**: PNG, JPG o WebP.",
  "**Suoni e musiche**: OGG, WAV o MP3.",
  "**Modelli 3D**: GLB, GLTF, FBX, OBJ, VRM o STL, oppure uno `.zip` di modelli.",
  "**Video**: MP4 o WebM. **Font**: TTF o OTF.",
  "**Un calcolo comincia con** `=`: `=score + 1`.",
 ]),

 ('h2', "I file che YopNext sa leggere", 'fichiers'),
 ('p', "Si aggiungono con **{N:Outils}** → **{N:Assets...}**: scegli la cartella giusta a sinistra, poi tocca **{N:Importer...}**. Puoi prenderne più di uno alla volta."),
 ('table', ["Per cosa", "File accettati", "Buono a sapersi"], [
  ["Immagini", "`.png` `.jpg` `.webp` `.bmp`", "Cartella **{N:Images}**. Per un personaggio, usa un PNG: mantiene lo sfondo trasparente."],
  ["Animazioni 2D", "Gli stessi delle immagini", "Cartella **{N:Animations}**. Più immagini numerate, o un foglio di sprite che lo strumento Animazione ritaglia."],
  ["Suoni", "`.ogg` `.wav` `.mp3`", "Cartella **{N:Sons}**. Per i rumori brevi: salto, moneta, esplosione."],
  ["Musiche", "`.ogg` `.wav` `.mp3`", "Cartella **{N:Musiques}**. Una musica si ripete da sola."],
  ["Modelli 3D", "`.glb` `.gltf` `.fbx` `.obj` `.vrm` `.stl` `.zip`", "Cartella **{N:Modèles 3D}**. Un modello fatto di più file: sceglili **tutti insieme**, o il suo `.zip`. YopNext lo trasforma da solo in GLB."],
  ["Video", "`.mp4` `.webm`", "Cartella **{N:Vidéos}**. Funzionano su Android e in un gioco web, non ancora su PC."],
  ["Font", "`.ttf` `.otf`", "Cartella **{N:Polices}**. Per cambiare le lettere di un testo."],
  ["Script", "`.lua`", "Cartella **{N:Scripts}**. Facoltativi: i nodi bastano."],
  ["Prefab", "`.prefab`", "Cartella **{N:Prefabs}**. Oggetti già pronti, fatti con YopNext."],
  ["Terreni 3D", "`.map3d`", "Cartella **{N:Maps 3D}**. Paesaggi fatti con YopNext."],
  ["Un progetto intero", "`.zip`", "Un progetto YopNext condiviso. Si apre dalla schermata iniziale."],
 ]),
 ('tip', "Un file può pesare al massimo **50 MB**. Un'immagine più grande di 2048 pixel viene ridotta da sola a 2048."),

 ('h2', "Il mio file non è nella lista", 'refuses'),
 ('table', ["Hai", "Fai così"], [
  ["Una `.gif` animata", "Viene letta solo la prima immagine. Trasformala in più PNG numerati."],
  ["`.svg`, `.psd`", "Salva il disegno in PNG dal tuo programma di disegno."],
  ["`.blend`, `.dae`, `.3ds`, `.usdz`", "Apri il modello in Blender (gratuito, su computer) ed esportalo in GLB."],
  ["`.m4a`, `.flac`, `.mid`", "Convertilo in OGG o in MP3."],
  ["`.mov`, `.avi`", "Converti il video in MP4."],
  ["Uno `.zip` pieno di immagini", "Prima estrai i file, poi importa le immagini."],
 ]),

 ('h2', "Le unità", 'unites'),
 ('table', ["Cosa", "Unità", "Esempio"], [
  ["Posizione, distanza, dimensioni", "metri", "2.5 = due metri e mezzo, o 250 pixel di immagine"],
  ["Tempo", "secondi", "0.5 = mezzo secondo"],
  ["Velocità", "metri al secondo", "4 = la velocità di partenza di un personaggio"],
  ["Altezza del salto", "metri", "2.5 = l'altezza di partenza"],
  ["Angolo", "gradi", "90 = un quarto di giro, 360 = un giro completo"],
  ["Velocità di rotazione", "gradi al secondo", "180 = un giro in 2 secondi"],
  ["Opacità, volume", "da 0 a 100 %", "0 = invisibile o muto, 100 = normale"],
  ["Scala", "numero di volte", "1 = normale, 2 = due volte più grande, 0.5 = la metà"],
  ["Zoom della telecamera", "numero di volte", "1 = normale, 2 = due volte più vicino"],
  ["Gravità", "m/s²", "9.81 = come sulla Terra, 0 = tutto galleggia"],
  ["Colore", "codice `#RRGGBB`", "`#FF0000` = rosso, `#FFFFFF` = bianco"],
  ["Joystick, dispositivo inclinato", "da -1 a 1", "-1 = tutto a sinistra o in basso, 0 = a riposo, 1 = tutto a destra o in alto"],
 ]),

 ('h2', "Il centro della scena in 2D", 'centre'),
 ('img', 'essentiel_scene.png', "La cornice gialla è ciò che vede il giocatore. Qui: 1600 × 900, cioè 16 metri per 9"),
 ('ul', [
  "**X = 0 e Y = 0** è il centro della cornice gialla.",
  "**Verso destra, X aumenta**; verso sinistra, diventa negativo.",
  "**Verso l'alto, Y aumenta**; verso il basso, diventa negativo.",
  "Questi numeri sono nell'Ispettore, nella riga **{N:Position}**.",
 ]),
 ('table', ["{N:Taille de l'écran (toutes les scènes)}", "In metri", "X va da", "Y va da"], [
  ["1280 × 720", "12.8 × 7.2", "-6.4 a 6.4", "-3.6 a 3.6"],
  ["1600 × 900 (all'inizio)", "16 × 9", "-8 a 8", "-4.5 a 4.5"],
  ["1920 × 1080", "19.2 × 10.8", "-9.6 a 9.6", "-5.4 a 5.4"],
 ]),
 ('p', "Per un gioco in verticale, scambia i due numeri: 900 × 1600 dà 9 metri per 16. Questa scelta si fa in **{N:Projet}** → **{N:Écran du jeu...}**."),
 ('tip', "Per nascondere un oggetto fuori dallo schermo, metti X a 20: è fuori con tutte e tre le dimensioni."),

 ('h2', "Il centro di un oggetto e gli angoli", 'objet'),
 ('img', 'essentiel_objets.png', "A sinistra, il centro di un oggetto 2D. A destra, il verso degli angoli"),
 ('ul', [
  "**In 2D, la posizione è quella del centro** dell'oggetto, non del suo angolo. L'oggetto gira e cresce attorno a questo punto.",
  "**0° guarda a destra, 90° verso l'alto.** Un angolo positivo gira in senso antiorario.",
  "**Per toccare il bordo**, pensa a metà dell'oggetto: largo 2 metri, tocca il bordo destro (X = 8) quando la sua X vale 7.",
  "**Per appoggiarlo su un pavimento**, aggiungi metà della sua altezza a quella della parte alta del pavimento.",
 ]),

 ('h2', "Le posizioni in 3D", '3d'),
 ('img', 'essentiel_3d.png', "X verso destra, Y verso l'alto, Z verso il fondo. Il punto rosso: la posizione del cubo, in basso"),
 ('ul', [
  "**X**: sinistra e destra. **Y**: l'altezza. **Z**: verso il fondo (più) o verso di noi (meno).",
  "**Il suolo è ad altezza 0.**",
  "**Un cubo, una sfera o un cilindro di YopNext** ha la posizione in basso: ad altezza 0, è appoggiato a terra.",
  "**Un modello GLB** mantiene il punto di origine scelto dal suo autore, spesso tra i piedi. 1 unità del file = 1 metro.",
  "**Nell'Ispettore**, **{N:Position}** mostra X e Z. L'altezza si cambia con la freccia verde.",
  "**Nei nodi** come **{N:Placer à}** o **{N:Déplacer de}**, il secondo numero è Z in 3D. Per l'altezza c'è **{N:Hauteur (3D)}**.",
  "**In 3D, un oggetto gira su se stesso** come una trottola. Visto dall'alto, un angolo positivo gira in senso orario.",
 ]),

 ('h2', "Che dimensioni per le mie immagini?", 'taille-images'),
 ('table', ["Per", "Dimensioni consigliate", "Nel gioco"], [
  ["Uno sfondo a schermo intero", "1600 × 900, o 1920 × 1080", "16 × 9 m, o 19.2 × 10.8 m"],
  ["Un personaggio", "da 200 a 400 pixel di altezza", "da 2 a 4 m"],
  ["Una moneta, un piccolo oggetto", "100 pixel", "1 m"],
 ]),
 ('ul', [
  "**Quando metti un'immagine**, YopNext le dà prima 1.5 metri di lunghezza, così sta nello schermo. Poi cambia **{N:Largeur, hauteur}** nell'Ispettore.",
  "**Un'immagine troppo piccola diventa sfocata** quando la ingrandisci. Meglio disegnare un po' più in grande. Per la pixel art, accendi **{N:Pixels nets}**: [vedi la guida Ritocco](guide:retouche).",
  "**Usa immagini di dimensioni ragionevoli**: tante immagini molto grandi riempiono la memoria del telefono del giocatore.",
 ]),

 ('h2', "Chi passa davanti?", 'devant'),
 ('p', "In 2D, la **Z** dell'Ispettore non è una distanza: è l'ordine di visualizzazione. **La Z più grande passa davanti.** Per esempio, metti lo sfondo a 0 e l'eroe a 10. In 3D conta il vero posto degli oggetti."),

 ('h2', "Scrivere un valore in un nodo", 'valeurs'),
 ('ul', [
  "**Un numero**: `12`, `2.5` o `-3`. Funziona anche la virgola: `2,5`.",
  "**Un calcolo** comincia con `=`: `=score * 2`.",
  "**Un valore dentro un testo** si mette tra parentesi graffe: `{score}` mostra il punteggio.",
  "**Sì o no** in un calcolo si scrive `yes` o `no`.",
  "**Si conta a partire da 1**: il primo elemento di una lista è il numero 1.",
  "**Un numero a caso**: `=random(1, 6)` dà 1, 2, 3, 4, 5 o 6.",
  "**Le parole dei calcoli sono in inglese** in tutte le lingue. Sono tutte in **{N:Outils}** → **{N:Formules (aide)...}**.",
 ]),
 ('tip', "Non sei obbligato a scrivere calcoli: tocca il piccolo rombo verde ◆ di una casella per collegarci un nodo verde."),

 ('h2', "I limiti", 'limites'),
 ('table', ["Cosa", "Al massimo"], [
  ["Peso di un file importato", "50 MB"],
  ["File importati in una volta", "200"],
  ["Oggetti in una scena", "3000 (molti meno perché il gioco resti fluido)"],
  ["Nodi in una scena", "3000"],
  ["Triangoli di un modello 3D", "300.000 (meno di 20.000 consigliati per un personaggio)"],
  ["Animazioni in un modello 3D", "200"],
  ["Video riprodotti insieme", "4"],
  ["Musiche riprodotte insieme", "1 (i suoni invece si possono mescolare)"],
 ]),

 ('h2', "Che cosa crea YopNext", 'exports'),
 ('table', ["File", "Per chi"], [
  ["`.apk`", "Un gioco da installare su Android 8 o più recente. Si crea con YopNext su Android."],
  ["`.html`", "Un gioco in un solo file, che si apre in un browser."],
  ["`.exe`", "Un gioco per Windows 10 o 11. Si crea con YopNext su PC."],
  ["`.zip`", "Il tuo progetto, per tenerlo al sicuro o darlo a qualcuno che ha YopNext."],
 ]),
 ('p', "Tutto si trova nel menu **{N:Projet}**: leggi [Menu Progetto](guide:projet)."),

 ('h2', "I tasti della tastiera in un gioco", 'clavier'),
 ('p', "Su un PC, questi tasti sostituiscono i pulsanti dello schermo:"),
 ('ul', [
  "**Frecce**: sinistra, destra e joystick.",
  "**Spazio**: il pulsante Salto.",
  "**Invio**: il pulsante Azione.",
 ]),

 ('h2', "Se non funziona", 'souci'),
 ('ul', [
  "**Il mio oggetto è sparito**: forse hai scritto dei pixel. X = 500 vuol dire 500 metri a destra! Rimetti **{N:Position}** a 0 e 0.",
  "**Il mio oggetto scende invece di salire**: in YopNext, salire vuol dire che Y aumenta.",
  "**Il mio oggetto va troppo veloce**: una velocità di 200 vuol dire 200 metri al secondo. Prova con 4.",
  "**Il mio modello 3D viene rifiutato**: leggi il messaggio di YopNext. Spesso manca un file del modello, oppure il modello è troppo pesante o compresso.",
  "**Il mio modello 3D è tutto bianco o grigio**: probabilmente mancavano le sue immagini. Importalo di nuovo scegliendo anche le immagini, o il suo `.zip`.",
  "**La mia immagine ha uno sfondo bianco**: un JPG non ha trasparenza. Usa un PNG.",
 ]),

 ('h2', "Per andare oltre", 'plus'),
 ('p', "Per i tuoi primi nodi, leggi [Le basi con i nodi](guide:bases). Per ogni casella dell'Ispettore, leggi [Le impostazioni di un oggetto](guide:objet). Per le immagini che si muovono, leggi [Creare un'animazione](guide:animation)."),
]
