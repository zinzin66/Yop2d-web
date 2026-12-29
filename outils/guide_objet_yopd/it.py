"""Guide « Les réglages d'un objet » (YopNext), en italien. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Le impostazioni di un oggetto in YopNext"
MENU = "Impostazioni di un oggetto"
SOUS_TITRE = "Guida · con schermate"
DESCRIPTION = "La finestra «Impostazioni» di YopNext, in 2D e in 3D: cambiare posizione, dimensioni, immagine, colore e opacità di un oggetto, il suo materiale, e dargli il rumore di un motore."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, a partire dalla versione di prova 254. Le schermate sono in inglese."
PIED = "YopNext · Impostazioni di un oggetto"
BLOCS = [
 ('h2', "A cosa serve", 'but'),
 ('p', "Ogni oggetto della tua scena ha le sue impostazioni: il nome, il posto, le dimensioni, l'aspetto, il modo di muoversi. Tutto è nella finestra **{N:Réglages}**, a destra."),

 ('h2', "Aprire la finestra", 'ouvrir'),
 ('ol', [
  "Tocca un oggetto nella scena, o il suo nome nella lista **{N:Objets de la scène}** a sinistra.",
  "Fai scorrere il dito nella finestra per vedere il resto. Tocca un titolo giallo per chiudere o aprire una parte.",
 ]),
 ('img', 'objet_1.jpg', "In alto, il nome dell'oggetto. Sotto, le parti {N:Place}, {N:Apparence}, {N:Comportement} e {N:Variables}"),
 ('tip', "Non c'è niente da confermare: ogni modifica si vede subito nella scena."),

 ('h2', "Il nome, l'immagine e il tag", 'nom'),
 ('ul', [
  "**La matita**: cambiare il nome. I nodi che usano l'oggetto lo seguono da soli.",
  "**Il quadro**: scegliere un'altra immagine, o un altro modello in 3D. L'oggetto mantiene il posto, le impostazioni e i nodi.",
  "**Il pennello** (in 2D): correggere l'immagine con lo strumento [Ritocco](guide:retouche).",
  "**{N:Tag}**: un'etichetta per mettere degli oggetti in un gruppo, per esempio «nemico». Un solo nodo può allora agire su tutto il gruppo.",
 ]),
 ('img', 'objet_3.jpg', "Il quadro è acceso: tocca un'immagine della striscia, sostituisce quella dell'oggetto"),

 ('h2', "{N:Place}", 'place'),
 ('ul', [
  "**{N:Position}**: il punto dove sta il centro dell'oggetto. X va da sinistra a destra, Y dal basso in alto.",
  "**{N:Largeur, hauteur}**: le dimensioni. Finché la piccola **catena** è accesa, l'immagine non si deforma. Spegnila per cambiare un solo numero.",
  "**{N:Rotation (degrés)}**: scrivi un angolo, o sposta il cursore. 90 = un quarto di giro. In 3D, altre due righe inclinano l'oggetto: leggi [Spostare, ruotare, inclinare](guide:bandeau).",
  "**Z** (in 2D): chi passa davanti. Il numero più grande è disegnato davanti; + e − lo cambiano di un passo.",
 ]),
 ('tip', "Più veloce con il dito: trascina l'oggetto per spostarlo, i quadratini per le dimensioni, il cerchio per girarlo. Le caselle servono per essere precisi."),

 ('h2', "{N:Apparence}", 'apparence'),
 ('img', 'objet_2.jpg', "La parte {N:Apparence} di un'immagine, in 2D"),
 ('ul', [
  "**{N:Visible}**: togli la spunta per nascondere l'oggetto all'inizio del gioco. Il nodo **{N:Montrer}** lo farà apparire.",
  "**{N:Fixé à l'écran}** (in 2D): l'oggetto resta al suo posto anche quando la telecamera si muove. Da spuntare per un punteggio o un pulsante.",
  "**{N:Opacité}**: 100 % = normale, 0 % = non si vede più.",
  "**{N:Miroir}** e **{N:Tête en bas}** (in 2D): capovolgere l'immagine.",
  "**{N:Animation au repos}**: ciò che l'oggetto riproduce quando non fa niente, se ha più animazioni.",
  "**{N:Couleur}**: tinge l'immagine. In bianco, mantiene i suoi veri colori.",
 ]),

 ('h2', "Un oggetto 3D", 'trois-d'),
 ('img', 'objet_4.jpg', "Una forma 3D: ha una larghezza, un'altezza e una profondità"),
 ('ul', [
  "**{N:Position}** ha le caselle X e Z. Per l'altezza, trascina la **freccia verde** nella scena.",
  "Una forma (cubo, palla...) ha tre misure. Un modello ha **{N:Taille (%)}**: 200 = due volte più grande.",
  "**{N:Fait de l'ombre}**: togli la spunta per i piccoli oggetti numerosi, il gioco sarà più fluido.",
 ]),

 ('h2', "{N:Matières} (in 3D)", 'matieres'),
 ('p', "Tocca la **palla lucida**, accanto al quadro. A sinistra vedi l'oggetto: giralo con il dito, e provalo di giorno o di notte."),
 ('img', 'objet_5.jpg', "I materiali di un cubo"),
 ('ul', [
  "**{N:Modèle tout prêt}**: cromo, oro, vetro, gomma... È il modo più rapido per iniziare.",
  "**{N:Brillance}** e **{N:Métal}**: da opaco a specchio.",
  "**{N:Lumière propre}**: l'oggetto brilla anche al buio. **{N:Transparence}**: ci si vede attraverso.",
  "**{N:Forme simple}**, per una forma, o **{N:Comme dans le fichier}**, per un modello: rimettere tutto come prima.",
 ]),
 ('tip', "Per una forma, il materiale cambia solo questo oggetto. Per un modello, cambia tutti gli oggetti fatti con quel modello."),

 ('h2', "Motore, polvere e segni di pneumatici", 'moteur'),
 ('p', "Nella parte **{N:Comportement}**, tocca **{N:Son du moteur...}** poi scegli un motore: auto, camion, moto, kart... Appaiono altre impostazioni. **{N:▶ Écouter}** e **{N:Accélérer}** te lo fanno sentire subito."),
 ('img', 'objet_6.jpg', "La finestra del motore: il suono segue la velocità dell'oggetto durante il gioco"),
 ('p', "In 3D, **{N:Poussière et traces...}** aggiunge terra, fumo o neve sotto le ruote, e segni a terra. **{N:Faire déraper}** mostra il risultato senza avviare il gioco."),
 ('img', 'objet_7.jpg', "La scelta della polvere"),
 ('p', "Le altre impostazioni di questa parte sono nella guida [Comportamento](guide:comportement)."),

 ('h2', "Annullare un errore", 'annuler'),
 ('p', "In alto sullo schermo, accanto alle schede, ci sono due frecce: **↶** annulla ciò che è appena stato fatto, **↷** lo rifà (dalla versione di prova 259). Funzionano nelle pagine **{N:Scène}** e **{N:Nœuds}**, per le variabili e per le storie, fino a 60 volte di seguito."),
 ('p', "Ogni strumento (musica, animazione, particelle…) ha le sue frecce. Un file eliminato (immagine, suono…) non torna."),

 ('h2', "Se non funziona", 'souci'),
 ('ul', [
  "**L'oggetto è invisibile**: guarda se **{N:Visible}** è spuntato, poi se **{N:Opacité}** non è a 0 %.",
  "**L'oggetto è nascosto da un altro**: in 2D, dagli un **Z** più grande.",
  "**L'immagine è deformata**: accendi la catena prima di cambiare le dimensioni.",
  "**Il colore non è quello giusto**: un'immagine viene tinta. Scegli il bianco per ritrovare i suoi colori.",
  "**L'angolo non cambia durante il gioco**: è l'angolo di partenza. Per far girare l'oggetto, usa il nodo **{N:Tourner}**.",
 ]),

 ('h2', "Per andare oltre", 'plus'),
 ('p', "Per dare una vita o dei punti a un oggetto, leggi [Le variabili](guide:variables). Per regolare tutta la scena, leggi [Le impostazioni della scena](guide:scene)."),
]
