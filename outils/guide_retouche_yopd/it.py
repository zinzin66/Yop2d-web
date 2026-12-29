"""Guide « Retoucher une image » (YopNext), en italien (mêmes blocs que fr.py)."""
TITRE = "Ritoccare un'immagine in YopNext"
MENU = "Ritocco"
SOUS_TITRE = "Guida · con schermate"
DESCRIPTION = "In YopNext, lo strumento Ritocco corregge i piccoli difetti di un'immagine senza uscire dal motore: cancellare un tratto di troppo, rendere trasparente uno sfondo, ridipingere un dettaglio, ritagliare, capovolgere, schiarire. Ci si disegna anche in pixel art, immagine per immagine."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, dalla versione di prova 279. Le schermate sono in francese."
PIED = "YopNext · lo strumento Ritocco"
BLOCS = [
 ('h2', "A cosa serve", 'but'),
 ('p', "Un'immagine importata ha spesso un **piccolo difetto**: un tratto di troppo, uno sfondo bianco che nasconde lo scenario, del vuoto intorno al personaggio, colori troppo scuri. Lo strumento **{N:Retouche}** lo corregge **dentro YopNext**, con il dito, senza nessun programma di disegno."),
 ('img', 'retouche_1.jpg', "Lo strumento {N:Retouche}: l'immagine a sinistra, la barra dei 8 strumenti appoggiata sopra, le regolazioni a destra"),
 ('tip', "La scacchiera grigia dietro l'immagine non fa parte dell'immagine: mostra ciò che è **trasparente**. Nel gioco, in quel punto si vedrà lo scenario."),

 ('h2', "1. Aprire un'immagine", 'ouvrir'),
 ('p', "Ci sono tre strade, prendi quella che ti è più comoda:"),
 ('ul', [
  "**Dalla scena**: tocca un oggetto che mostra una delle tue immagini, poi tocca l'**icona del pennello** sotto il suo nome, nella finestra delle regolazioni dell'oggetto.",
  "**Dagli {N:Assets}**: apri la cartella **{N:Images}**, tocca un'immagine, poi **{N:Modifier}**.",
  "**Dal menu {N:Outils}**: tocca **{N:Retouche...}**. Se nessun oggetto immagine è scelto, compaiono delle miniature: tocca l'immagine da ritoccare.",
 ]),
 ('p', "Per passare a un'altra immagine senza chiudere lo strumento, tocca l'**icona della cartella** in alto a destra. Il **foglio con un +**, lì accanto, comincia un disegno nuovo."),
 ('att', "Si ritoccano le immagini **del tuo progetto** (quelle che hai importato). Un'immagine molto grande viene ridotta a 2048 pixel di lato."),

 ('h2', "2. Spostarsi e zoomare", 'zoom'),
 ('ul', [
  "**Due dita** che si allargano o si stringono: ingrandire e rimpicciolire, con qualsiasi strumento.",
  "Lo strumento **{N:Main}**: un dito sposta l'immagine, non si disegna niente. Comodo per guardare senza rischi.",
  "Il pulsante con la cornice (a destra delle due frecce): rivedere **tutta l'immagine**.",
 ]),
 ('img', 'retouche_3.jpg', "Da molto vicino si vede ogni pixel dell'immagine: ideale per pulire un bordo"),
 ('tip', "La barra degli strumenti ti dà fastidio? Prendila dalla sua **maniglia a tre trattini**, a sinistra, e mettila da un'altra parte."),

 ('h2', "3. Gli otto strumenti", 'outils'),
 ('ul', [
  "**{N:Main}**: spostare l'immagine.",
  "**{N:Pinceau}**: dipingere con il colore scelto.",
  "**{N:Gomme}**: cancellare. Quello che cancelli diventa trasparente.",
  "**{N:Formes}**: disegnare una **linea**, un **rettangolo** o un **cerchio**. Scegli la forma in alto nella finestra, trascina il dito e poi lascia. **{N:Contour}**: solo il bordo. **{N:Plein}**: tutto riempito.",
  "**{N:Pipette}**: tocca l'immagine per **prendere il suo colore**; lo strumento di prima torna da solo.",
  "**{N:Pot}**: tocca una zona, si riempie del colore.",
  "**{N:Fond}**: tocca lo sfondo, diventa **trasparente**. È lo strumento giusto per togliere uno sfondo bianco.",
  "**{N:Sélection}**: trascina il dito per tracciare un riquadro, poi **{N:Rogner}** (tenere solo il riquadro), **{N:Effacer}** o **{N:Remplir}**. **{N:Tout}** prende tutta l'immagine. **{N:Copier}** o **{N:Couper}**, poi **{N:Coller}**: trascina il pezzo dove vuoi, anche in un'altra immagine, e tocca accanto per posarlo.",
 ]),
 ('img', 'retouche_7.jpg', "Lo strumento {N:Formes}: la forma si vede mentre trascini, e la sua dimensione è scritta a destra (qui 12 × 12)"),
 ('p', "Sotto i pulsanti in alto, a destra, la pagina **{N:Outil}** mostra solo le regolazioni utili per lo strumento scelto:"),
 ('ul', [
  "**{N:Couleur}**: tocca il pulsante per aprire la finestra dei colori, tocca un colore già pronto, oppure scrivi un codice come `#F5D94A`. La cosa più semplice per un ritocco: la **{N:Pipette}**, che prende il colore proprio accanto al difetto.",
  "**{N:Taille}**: da 1 pixel (un dettaglio) a 200 pixel (una zona grande). I pulsanti **−** e **+** cambiano la dimensione un passo alla volta.",
  "**{N:Opacité}**: a 100 il tratto copre tutto; più in basso lascia vedere quello che c'è sotto.",
  "**{N:Bord net}** / **{N:Bord doux}**: tocca il pulsante per cambiare. Netto per la pixel art, morbido per un disegno liscio.",
  "**{N:Tolérance}** (per {N:Pot} e {N:Fond}): a 0 viene preso solo il colore esatto; più in alto, anche i colori vicini. Alzala se lo sfondo non è di un solo colore.",
  "**{N:Zone touchée}** / **{N:Toute l'image}**: riempire solo la zona che tocchi, oppure tutti i punti di quel colore in una volta sola.",
 ]),

 ('h2', "4. Cambiare tutta l'immagine", 'image'),
 ('p', "Tocca **{N:Image}** (accanto a **{N:Outil}**) per le regolazioni che riguardano l'immagine intera:"),
 ('img', 'retouche_2.jpg', "La pagina {N:Image}"),
 ('ul', [
  "**{N:Miroir}**: capovolgere l'immagine da sinistra a destra. **{N:Tête en bas}**: dall'alto in basso.",
  "**{N:Tourner}**: un quarto di giro.",
  "**{N:Rogner le vide}**: togliere il vuoto trasparente tutto intorno. Così l'oggetto ha la vera dimensione del disegno e i suoi contatti sono più precisi.",
  "**{N:Clarté}**, **{N:Contraste}**, **{N:Saturation}**: trascina un cursore, il risultato si vede subito. **{N:Valider}** lo tiene, **{N:Remettre}** torna come prima.",
 ]),

 ('p', "Per **cambiare un colore dappertutto** senza ridipingere, tocca **{N:Remplacer une couleur...}**:"),
 ('img', 'retouche_8.jpg', "Il rosso del cuore sta per diventare bianco, in un'immagine o in tutta l'animazione"),
 ('ol', [
  "**{N:Cette couleur}**: tocca nel disegno il colore da cambiare.",
  "**{N:devient}**: tocca un campione di colore, o un altro colore del disegno. Tocca ancora la casella per aprire la finestra dei colori.",
  "**{N:Cette image}** cambia il disegno aperto. In un'animazione, il pulsante accanto cambia **tutte le immagini** in una volta e le salva subito.",
 ]),
 ('tip', "Il risultato non ti piace? Tocca una sola volta la freccia a sinistra e tutto torna come prima, anche per un'animazione intera."),

 ('h2', "5. Sbagliare senza rischi", 'annuler'),
 ('p', "La **freccia verso sinistra** annulla l'ultima azione, la **freccia verso destra** la rifà. Puoi tornare indietro fino a 30 azioni."),
 ('tip', "Finché non hai toccato **{N:Enregistrer}**, la tua immagine originale non è cambiata."),

 ('h2', "6. Salvare o fare una copia", 'enregistrer'),
 ('ul', [
  "**{N:Enregistrer}** **sostituisce** l'immagine. Tutti gli oggetti del tuo gioco che la mostrano cambiano subito.",
  "**{N:Dupliquer}** scrive una **nuova immagine** accanto (il suo nome finisce con «copia») e lascia intatta quella vecchia. Comodo per fare una variante: lo stesso personaggio con un'altra maglietta.",
 ]),
 ('p', "Una piccola stella (*) accanto al nome dell'immagine segnala dei ritocchi non ancora salvati. Se chiudi in quel momento, la croce chiede di essere toccata una seconda volta."),
 ('att', "**{N:Enregistrer}** non si può annullare una volta chiuso lo strumento. Nel dubbio, tocca prima **{N:Dupliquer}**."),

 ('h2', "7. Disegnare in pixel art", 'pixel'),
 ('p', "Tocca **{N:Outils}**, poi **{N:Pixel art...}**. È lo stesso strumento, già pronto per disegnare **punto per punto**. Scegli **{N:Nouveau dessin}** o **{N:Nouvelle animation}**, di 16, 32 o 64 punti per lato."),
 ('img', 'retouche_4.jpg', "{N:Pixel art...}: scegliere la dimensione del disegno o aprire un'immagine del progetto"),
 ('ul', [
  "**{N:Pixel art}**: un pennello quadrato, senza sfocatura. Si accende da solo con un'immagine piccola (al massimo 64 punti per lato).",
  "**{N:Grille}**: vedere ogni casella del disegno.",
  "**{N:Miroir}**: quello che disegni si fa anche dall'altra parte. **↔**: a sinistra e a destra. **↕**: in alto e in basso. **+**: tutti e due.",
  "**{N:Pixels nets}**: nel gioco, l'immagine ingrandita mantiene i suoi quadrati nitidi invece di diventare sfocata. È già acceso per un disegno nuovo.",
 ]),
 ('tip', "Comincia in piccolo: 16 × 16 per una moneta o un cuore, 32 × 32 per un personaggio."),
 ('att', "Un disegno nuovo esiste nel tuo progetto solo dopo **{N:Enregistrer}**. Lo ritrovi in **{N:Assets}**, cartella **{N:Images}**."),

 ('h2', "8. Fare un'animazione", 'animer'),
 ('p', "A sinistra, il pannello **{N:Images}** mostra le immagini dell'animazione, dall'alto in basso. Con un solo disegno, tocca la linguetta per aprirlo, poi **+**, e scrivi due nomi: il personaggio e l'animazione. Un'animazione chiamata «walk» o «jump» parte da sola al momento giusto."),
 ('img', 'retouche_5.jpg', "Il pannello {N:Images} a sinistra. L'immagine precedente si vede in trasparenza dietro il disegno"),
 ('ul', [
  "Tocca una miniatura per disegnare quell'immagine. Quella che lasci viene **salvata da sola**.",
  "**+**: aggiungere una copia dell'immagine, subito dopo. Cambia un po' il disegno e ricomincia.",
  "**Tieni il dito** su una miniatura per spostarla.",
  "**▶**: vedere l'animazione. I **due quadrati**: vedere l'immagine precedente in trasparenza, per posizionare bene la successiva.",
  "**•••**: **{N:Copier}**, **{N:Coller}**, **{N:Image vide}**, **{N:Supprimer}**, la **{N:Vitesse}** e **{N:Poser dans la scène}**.",
 ]),

 ('h2', "9. Usare una tavolozza di colori", 'palette'),
 ('p', "Una bella pixel art usa spesso **pochi colori**. Tocca l'**icona della tavolozza**, accanto al codice del colore."),
 ('img', 'retouche_6.jpg', "La piccola finestra delle tavolozze"),
 ('ul', [
  "**{N:Fichier...}**: importare una tavolozza `.hex`, `.gpl`, `.pal` o `.txt`. Il sito [Lospec](https://lospec.com/palette-list) ne propone molte.",
  "**{N:Depuis l'image}**: fare una tavolozza con i colori del disegno.",
  "**{N:+ Ma couleur}** e **{N:Enlever}**: aggiungere il colore scelto, o toglierne uno.",
  "**{N:Mettre l'image dans ces couleurs}**: ogni punto prende il colore più vicino della tavolozza. La freccia verso sinistra annulla.",
 ]),

 ('h2', "10. Disegnare sui livelli", 'calques'),
 ('p', "Un **livello** è un foglio trasparente posato sul tuo disegno. Metti il corpo su un foglio e gli occhi su un altro: puoi rifare gli occhi senza rovinare il corpo. Tocca l'**icona con i fogli impilati**, accanto a **{N:Image}**."),
 ('img', 'retouche_9.jpg', "Tre livelli: il corpo, gli occhi e la corona. Si disegna su quello in blu"),
 ('ul', [
  "**+**: aggiungere un foglio vuoto sopra. Ci disegni subito. Un'immagine ha al massimo 16 livelli, meno se è molto grande.",
  "**Tocca un livello** per disegnarci sopra. Toccalo ancora una volta per cambiare il suo nome.",
  "**L'occhio**: nascondere o mostrare il livello. Non si può disegnare su un livello nascosto.",
  "**I pulsanti in basso**, da sinistra a destra: aggiungere, duplicare, spostare in su, spostare in giù, **unire** al livello sotto, eliminare.",
  "**{N:Opacité}**: rendere tutto il livello più o meno trasparente.",
 ]),
 ('p', "Nella pagina **{N:Image}**, **{N:Miroir}**, **{N:Tourner}**, **{N:Rogner le vide}** e **{N:Remplacer une couleur...}** cambiano **tutti i livelli**. **{N:Clarté}**, **{N:Contraste}** e **{N:Saturation}** cambiano solo il livello scelto."),
 ('tip', "In un'animazione, ogni immagine ha i suoi livelli. Il **+** del pannello **{N:Images}** copia l'immagine con i suoi: resta solo da muovere ciò che cambia."),
 ('p', "Nel gioco si vede **una sola immagine**: i livelli uniti, senza quelli che hai nascosto. Tocca **{N:Enregistrer}**: i tuoi livelli sono conservati a parte e li ritrovi riaprendo l'immagine."),

 ('h2', "Tre ritocchi frequenti", 'exemples'),
 ('ol', [
  "**Togliere uno sfondo bianco**: strumento **{N:Fond}**, tocca il bianco. Se resta un bordino chiaro, alza un po' la **{N:Tolérance}** e riprova, oppure finisci con la **{N:Gomme}** zoomando.",
  "**Cancellare un tratto di troppo**: zooma con due dita, **{N:Pipette}** sul colore accanto, poi **{N:Pinceau}** in dimensione piccola. Su un bordo usa piuttosto la **{N:Gomme}**.",
  "**Un personaggio troppo piccolo nella sua immagine**: pagina **{N:Image}**, **{N:Rogner le vide}**, poi **{N:Enregistrer}**.",
 ]),

 ('h2', "Per andare oltre", 'plus'),
 ('p', "La tua immagine è pulita? Dalle vita con [lo strumento Animazione](guide:animation), oppure trasforma un viso in un [ritratto animato](guide:portrait)."),
]
