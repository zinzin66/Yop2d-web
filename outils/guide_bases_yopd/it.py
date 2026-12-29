"""Page « Les bases avec les nœuds » (YopNext), langue : it. Mini fiches de quelques nœuds. Mise en forme : voir outils/generer_yopd.py ; recettes et images : recettes.py."""
TITRE = "Le basi con i nodi"
MENU = "Le basi con i nodi"
SOUS_TITRE = "Mini schede: un'immagine, pochi nodi, le impostazioni. Tutto qui."
DESCRIPTION = "Mini schede per iniziare con YopNext: muovere un oggetto, saltare, punteggio, vite, cambiare scena, riprodurre un suono… Un'immagine dei nodi collegati e le loro impostazioni."
DEPUIS = "I nomi **btn1**, **player**, **coin**… sono esempi: usa i nomi dei tuoi oggetti."
PIED = "YopNext · Le basi con i nodi"
BLOCS = [

 ('h2', "Muovere un oggetto con un pulsante", 'deplacer-bouton'),
 ('p', "A ogni tocco su **btn1**, **player** avanza di un metro verso destra."),
 ('img', 'bases/{langue}/deplacer_bouton.png', "{N:Au clic sur un objet} → {N:Déplacer de}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: scegli **btn1**.",
  "**{N:Déplacer de}**: scegli **player**, **{N:X en plus}** = 1, **{N:Y en plus}** = 0.",
 ]),
 ('tip', "Verso sinistra: X = -1. Verso l'alto: X = 0 e Y = 1. Le distanze sono in metri: con 10 l'oggetto uscirebbe subito dallo schermo."),

 ('h2', "Avanzare finché si preme", 'tenir'),
 ('p', "**player** avanza finché il dito resta su **btn1** e si ferma quando lo si alza."),
 ('img', 'bases/{langue}/tenir.png', "{N:Au clic sur un objet} → {N:Avancer} · {N:Fin de clic sur un objet} → {N:Arrêter}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: scegli **btn1**.",
  "**{N:Avancer}**: scegli **player**, 3 m/s.",
  "**{N:Fin de clic sur un objet}**: scegli **btn1**.",
  "**{N:Arrêter}**: scegli **player**.",
 ]),
 ('tip', "Sono due piccole catene separate. Per andare a sinistra, metti -3."),

 ('h2', "Saltare con un pulsante", 'sauter'),
 ('p', "A ogni tocco su **btn1**, **player** salta."),
 ('img', 'bases/{langue}/sauter.png', "{N:Au clic sur un objet} → {N:Sauter}"),
 ('ul', [
  "**Prima**: il comportamento di **player** è **{N:Tombe (gravité)}**, quello del terreno è **{N:Solide (ne bouge pas)}**.",
  "**{N:Au clic sur un objet}**: scegli **btn1**.",
  "**{N:Sauter}**: scegli **player**, 2 m.",
 ]),
 ('tip', "Con il [comportamento](guide:comportement) **{N:Personnage de plateforme}** il pulsante di salto c'è già: nessun nodo da mettere."),

 ('h2', "Mostrare il punteggio", 'afficher-score'),
 ('p', "Ogni tocco su **btn1** aggiunge 1 punto, e il testo sullo schermo si aggiorna da solo."),
 ('img', 'bases/{langue}/afficher_score.png', "{N:Au clic sur un objet} → {N:Ajouter à variable}"),
 ('ul', [
  "**Prima**: crea una variabile **score**, un numero intero che parte da 0 ([come si fa](guide:variables)).",
  "**{N:Texte}**: metti un oggetto **{N:Texte}** e scrivici `Score: {score}`. Durante il gioco `{score}` diventa il numero. Nessun nodo per questo!",
  "**{N:Au clic sur un objet}**: scegli **btn1**.",
  "**{N:Ajouter à variable}**: scegli **score**, **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "Funziona con tutte le tue variabili, per esempio `Lives: {lives}`."),

 ('h2', "Raccogliere una moneta", 'ramasser'),
 ('p', "Quando **player** tocca una moneta, questa sparisce e il punteggio aumenta di 1. Questi 3 nodi valgono per tutte le monete."),
 ('img', 'bases/{langue}/ramasser.png', "{N:Quand touche un tag} → {N:Détruire} → {N:Ajouter à variable}"),
 ('ul', [
  "**Prima**: nelle impostazioni di ogni moneta, scrivi **coin** nella casella **{N:Tag}**. È un'etichetta comune a più oggetti.",
  "**{N:Quand touche un tag}**: scegli **player**, **{N:Tag}** = **coin**.",
  "**{N:Détruire}**: scegli **{N:L'objet concerné}**. È la moneta appena toccata.",
  "**{N:Ajouter à variable}**: scegli **score**, **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "Per aggiungere un suono, collega **{N:Jouer un son}** alla fine."),

 ('h2', "Perdere una vita", 'perdre-vie'),
 ('p', "Quando **player** tocca un nemico, perde una vita."),
 ('img', 'bases/{langue}/perdre_vie.png', "{N:Quand touche un tag} → {N:Ajouter à variable}"),
 ('ul', [
  "**Prima**: crea una variabile **lives** che parte da 3 e scrivi **enemy** nella casella **{N:Tag}** di ogni nemico.",
  "**{N:Quand touche un tag}**: scegli **player**, **{N:Tag}** = **enemy**.",
  "**{N:Ajouter à variable}**: scegli **lives**, **{N:Combien en plus}** = -1.",
 ]),
 ('tip', "Per guadagnare una vita, fai lo stesso con 1 al posto di -1."),

 ('h2', "Ricominciare quando le vite sono finite", 'recommencer'),
 ('p', "Appena **lives** arriva a 0, il gioco ricomincia dall'inizio, con tutte le vite."),
 ('img', 'bases/{langue}/recommencer.png', "{N:Variable changée} → {N:Si variable} → {N:Recommencer le jeu}"),
 ('ul', [
  "**{N:Variable changée}**: scegli **lives**.",
  "**{N:Si variable}**: scegli **lives**, **{N:est au plus}**, 0.",
 ]),
 ('tip', "Collega l'ultimo nodo all'uscita **{N:oui}**. Questa scheda va con «Perdere una vita»."),

 ('h2', "Fare qualcosa quando il punteggio è 10", 'score-10'),
 ('p', "Appena **score** arriva a 10, appare un messaggio."),
 ('img', 'bases/{langue}/score_10.png', "{N:Variable changée} → {N:Si variable} → {N:Petit message}"),
 ('ul', [
  "**{N:Variable changée}**: scegli **score**.",
  "**{N:Si variable}**: scegli **score**, **{N:est égale à}**, 10.",
  "**{N:Petit message}**: **{N:Le texte}** = **Hai vinto!**",
 ]),
 ('tip', "Se il punteggio può passare da 9 a 12, scegli **{N:est au moins}** al posto di **{N:est égale à}**. Collega l'ultimo nodo all'uscita **{N:oui}**."),

 ('h2', "Cambiare scena", 'changer-scene'),
 ('p', "Un tocco su **btn1** apre un'altra scena."),
 ('img', 'bases/{langue}/changer_scene.png', "{N:Au clic sur un objet} → {N:Aller à la scène}"),
 ('ul', [
  "**Prima**: crea la seconda scena.",
  "**{N:Au clic sur un objet}**: scegli **btn1**.",
  "**{N:Aller à la scène}**: scegli **Level 2**.",
 ]),
 ('tip', "Per un passaggio più dolce, usa il nodo **{N:Aller à la scène en fondu}**."),
 ('tip', "Nell'editor, per passare in fretta da una scena all'altra: tocca il nome della scena, in alto, poi tocca **due volte** la scena che vuoi. Si apre e la finestra si chiude."),

 ('h2', "Nascondere e mostrare un oggetto", 'cacher-montrer'),
 ('p', "**btn1** nasconde **player**, **btn2** lo fa tornare."),
 ('img', 'bases/{langue}/cacher_montrer.png', "{N:Au clic sur un objet} → {N:Cacher} · {N:Au clic sur un objet} → {N:Montrer}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: scegli **btn1**.",
  "**{N:Cacher}**: scegli **player**.",
  "**{N:Au clic sur un objet}**: scegli **btn2**.",
  "**{N:Montrer}**: scegli **player**.",
 ]),
 ('tip', "Con **{N:Détruire}** l'oggetto sparisce per sempre. Con **{N:Cacher}** può tornare."),

 ('h2', "Riprodurre un suono", 'jouer-son'),
 ('p', "A ogni tocco su **btn1** si sente un suono."),
 ('img', 'bases/{langue}/jouer_son.png', "{N:Au clic sur un objet} → {N:Jouer un son}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: scegli **btn1**.",
  "**{N:Jouer un son}**: scegli **{N:Pièce}**.",
 ]),
 ('tip', "I suoni che hai aggiunto al progetto sono nella stessa lista."),

 ('h2', "Aspettare, poi agire", 'attendre'),
 ('p', "2 secondi dopo il tocco su **btn1**, **player** sparisce."),
 ('img', 'bases/{langue}/attendre.png', "{N:Au clic sur un objet} → {N:Attendre} → {N:Cacher}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: scegli **btn1**.",
  "**{N:Attendre}**: 2 s.",
  "**{N:Cacher}**: scegli **player**.",
 ]),
 ('tip', "Durante l'attesa, il resto del gioco continua."),

 ('h2', "Sparare un proiettile", 'tirer'),
 ('p', "A ogni tocco su **btn1**, **player** spara un proiettile davanti a sé."),
 ('img', 'bases/{langue}/tirer.png', "{N:Au clic sur un objet} → {N:Tirer}"),
 ('ul', [
  "**Prima**: metti un oggetto **bullet** fuori dallo schermo. È il modello: ogni sparo ne fa una copia.",
  "**{N:Au clic sur un objet}**: scegli **btn1**.",
  "**{N:Tirer}**: scegli **player**, **bullet**, 8 m/s.",
 ]),
 ('tip', "In **{N:Tirer}** si sceglie prima chi spara, poi il proiettile. Il proiettile sparisce da solo quando esce dallo schermo."),

 ('h2', "Distruggere un nemico con un proiettile", 'toucher-ennemi'),
 ('p', "Quando un proiettile tocca un nemico, il nemico sparisce."),
 ('img', 'bases/{langue}/toucher_ennemi.png', "{N:Quand touche un tag} → {N:Détruire}"),
 ('ul', [
  "**Prima**: scrivi **enemy** nella casella **{N:Tag}** di ogni nemico.",
  "**{N:Quand touche un tag}**: scegli **bullet**, **{N:Tous ses pareils}**, **{N:Tag}** = **enemy**.",
  "**{N:Détruire}**: scegli **{N:L'objet concerné}**. È il nemico appena colpito.",
 ]),
 ('tip', "Questa scheda va con «Sparare un proiettile». Per guadagnare punti, collega **{N:Ajouter à variable}** alla fine."),

 ('h2', "Un nemico che insegue il giocatore", 'poursuivre'),
 ('p', "Dall'inizio del gioco, il nemico va verso **player** e lo segue ovunque."),
 ('img', 'bases/{langue}/poursuivre.png', "{N:Au démarrage} → {N:Poursuivre}"),
 ('ul', [
  "**{N:Poursuivre}**: scegli **enemy**, **player**, 2 m/s.",
 ]),
 ('tip', "Si sceglie prima chi insegue, poi chi viene inseguito. Per dare una possibilità al giocatore, tieni il nemico più lento di lui."),

 ('h2', "Far apparire dei nemici", 'apparaitre'),
 ('p', "Ogni 2 secondi un nuovo nemico cade dall'alto dello schermo, mai nello stesso punto."),
 ('img', 'bases/{langue}/apparaitre.png', "{N:Toutes les} → {N:Créer une copie à} · {N:Nombre au hasard}"),
 ('ul', [
  "**Prima**: metti un oggetto **enemy** fuori dallo schermo, con il [comportamento](guide:comportement) **{N:Tombe (gravité)}**. È il modello.",
  "**{N:Toutes les}**: 2 s.",
  "**{N:Créer une copie à}**: scegli **enemy**, **{N:Y}** = 5.",
  "**{N:Nombre au hasard}**: **{N:De}** = -6, **{N:À}** = 6. Collega il suo rombo verde alla casella **{N:X}**.",
 ]),
 ('tip', "Il nodo verde dà ogni volta un numero diverso. Per far arrivare i nemici sempre nello stesso punto, toglilo e scrivi un numero in **{N:X}**."),

 ('h2', "Toccare un oggetto per farlo sparire", 'toucher-detruire'),
 ('p', "Tocchi il palloncino: sparisce e guadagni 1 punto."),
 ('img', 'bases/{langue}/toucher_detruire.png', "{N:Au clic sur un objet} → {N:Détruire} → {N:Ajouter à variable}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: scegli **balloon**.",
  "**{N:Détruire}**: scegli **balloon**.",
  "**{N:Ajouter à variable}**: scegli **score**, **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "Un oggetto si tocca come un pulsante: non serve metterci sopra un pulsante."),

 ('h2', "Una chiave che apre una porta", 'cle-porte'),
 ('p', "Quando **player** tocca la chiave, la chiave e la porta spariscono. Il passaggio è libero!"),
 ('img', 'bases/{langue}/cle_porte.png', "{N:Quand se touchent} → {N:Détruire} → {N:Détruire}"),
 ('ul', [
  "**Prima**: il comportamento della porta è **{N:Solide (ne bouge pas)}**: blocca il passaggio.",
  "**{N:Quand se touchent}**: scegli **player**, **key**.",
  "**{N:Détruire}**: scegli **key**.",
  "**{N:Détruire}**: scegli **door**.",
 ]),
 ('tip', "Per un rumore di porta, collega **{N:Jouer un son}** alla fine."),

 ('h2', "Sapere quando si entra in una zona", 'zone'),
 ('p', "Una zona è un rettangolo **invisibile durante il gioco**. Serve ad avviare qualcosa quando **player** entra, e qualcos'altro quando esce: un messaggio, una porta, una trappola, il traguardo…"),
 ('img', 'bases/{langue}/zone_scene.png', "Nell'editor la zona si vede: è il rettangolo verde selezionato."),
 ('img', 'bases/{langue}/zone.png', "{N:Quand se touchent} → {N:Petit message} · {N:Ne se touchent plus} → {N:Petit message}"),
 ('ul', [
  "**Prima**: tocca **{N:+ Ajouter...}** → **{N:Zone}**. Mettila dove vuoi, poi tira le sue maniglie per ingrandirla.",
  "**{N:Quand se touchent}**: scegli **player**, **{N:Zone}**.",
  "**{N:Petit message}**: **{N:Le texte}** = **Ciao!**",
  "**{N:Ne se touchent plus}**: scegli **player**, **{N:Zone}**.",
  "**{N:Petit message}**: **{N:Le texte}** = **A presto!**",
 ]),
 ('img', 'bases/{langue}/zone_jeu.png', "Durante il gioco è invisibile, ma **player** è proprio dentro: appare il messaggio. Il tratteggio, aggiunto qui, mostra dov'è."),
 ('tip', "Al posto del messaggio, collega quello che vuoi: **{N:Détruire}**, **{N:Jouer un son}**, **{N:Aller à la scène}**…"),
 ('tip', "La zona non blocca **player**: la attraversa. Per farne un muro invisibile, scegli il [comportamento](guide:comportement) **{N:Solide (ne bouge pas)}**. E lascia la zona dritta: se la ruoti, reagisce ancora come se fosse dritta."),

 ('h2', "Tornare all'inizio quando si cade", 'tomber'),
 ('p', "Se **player** cade in un buco, torna dove si trovava all'inizio."),
 ('img', 'bases/{langue}/tomber.png', "{N:Tombe dans le vide} → {N:Remettre au départ}"),
 ('ul', [
  "**{N:Tombe dans le vide}**: scegli **player**.",
  "**{N:Remettre au départ}**: scegli **player**.",
 ]),
 ('tip', "Per perdere anche una vita, collega **{N:Ajouter à variable}** alla fine, con **lives** e -1."),

 ('h2', "La telecamera segue il giocatore", 'camera-suit'),
 ('p', "La vista si sposta con **player**: il tuo livello può essere molto più grande dello schermo."),
 ('img', 'bases/{langue}/camera_suit.png', "{N:Au démarrage} → {N:La caméra suit}"),
 ('ul', [
  "**{N:La caméra suit}**: scegli **player**.",
 ]),
 ('tip', "Metti uno sfondo nella scena. Su uno sfondo vuoto non si vede che la telecamera si muove."),

 ('h2', "Un conto alla rovescia", 'temps'),
 ('p', "Il tempo scende di 1 ogni secondo e si ferma a 0."),
 ('img', 'bases/{langue}/temps.png', "{N:Toutes les} → {N:Si variable} → {N:Ajouter à variable}"),
 ('ul', [
  "**Prima**: crea una variabile **time** che parte da 30 e metti un oggetto **{N:Texte}** in cui scrivi `Time: {time}`.",
  "**{N:Toutes les}**: 1 s.",
  "**{N:Si variable}**: scegli **time**, **{N:est plus grande que}**, 0.",
  "**{N:Ajouter à variable}**: scegli **time**, **{N:Combien en plus}** = -1.",
 ]),
 ('tip', "Per fare qualcosa quando il tempo è finito, usa la scheda [Fare qualcosa quando il punteggio è 10](#score-10), con **time** e 0. Collega bene l'ultimo nodo all'uscita **{N:oui}**."),

 ('h2', "Un numero a caso", 'hasard'),
 ('p', "Ogni tocco su **btn1** estrae un numero da 1 a 6, come un dado."),
 ('img', 'bases/{langue}/hasard.png', "{N:Au clic sur un objet} → {N:Tirer au hasard}"),
 ('ul', [
  "**Prima**: crea una variabile **number** e metti un oggetto **{N:Texte}** in cui scrivi `{number}`.",
  "**{N:Au clic sur un objet}**: scegli **btn1**.",
  "**{N:Tirer au hasard}**: scegli **number**, **{N:De}** = 1, **{N:À}** = 6.",
 ]),
 ('tip', "Per una possibilità su due, estrai un numero da 1 a 2."),

 ('h2', "Mettere una musica", 'musique'),
 ('p', "La musica inizia con il gioco e si ripete senza fine."),
 ('img', 'bases/{langue}/musique.png', "{N:Au démarrage} → {N:Jouer une musique}"),
 ('ul', [
  "**Prima**: aggiungi una musica negli **{N:Assets}** del tuo progetto, o creala con lo [strumento Musica](guide:musique).",
  "**{N:Jouer une musique}**: scegli **game**.",
 ]),
 ('tip', "La musica continua quando si cambia scena. Per fermarla: **{N:Arrêter la musique}**."),

 ('h2', "Conservare il punteggio quando si chiude il gioco", 'garder-partie'),
 ('p', "Il punteggio viene salvato a ogni cambiamento e torna quando si riapre il gioco."),
 ('img', 'bases/{langue}/garder_partie.png', "{N:Variable changée} → {N:Garder la partie} · {N:Au démarrage} → {N:Reprendre la partie}"),
 ('ul', [
  "**{N:Variable changée}**: scegli **score**.",
 ]),
 ('tip', "Vengono salvate tutte le variabili del gioco, non solo il punteggio. Per ripartire da zero: **{N:Effacer la partie gardée}**."),

 ('h2', "Mettere il gioco in pausa", 'pause'),
 ('p', "**btn1** ferma tutto, **btn2** fa ripartire il gioco."),
 ('img', 'bases/{langue}/pause.png', "{N:Au clic sur un objet} → {N:Pause du jeu} · {N:Au clic sur un objet} → {N:Pause du jeu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: scegli **btn1**.",
  "**{N:Pause du jeu}**: scegli **{N:Mettre en pause}**.",
  "**{N:Au clic sur un objet}**: scegli **btn2**.",
  "**{N:Pause du jeu}**: scegli **{N:Reprendre}**.",
 ]),
 ('tip', "I pulsanti funzionano anche durante la pausa: è così che si riprende."),

 ('h2', "Far parlare un personaggio", 'dialogue'),
 ('p', "Quando **player** tocca **friend**, in basso sullo schermo appare una frase."),
 ('img', 'bases/{langue}/dialogue.png', "{N:Quand se touchent} → {N:Dire}"),
 ('ul', [
  "**{N:Quand se touchent}**: scegli **player**, **friend**.",
  "**{N:Dire}**: **{N:Qui parle}** = **friend**, **{N:Le texte}** = **Ciao!**",
 ]),
 ('tip', "Si tocca la frase per chiuderla. Il gioco continua dietro: per fermarlo, usa anche la scheda [Mettere il gioco in pausa](#pause)."),

 ('h2', "Cambiare l'immagine di un oggetto", 'changer-image'),
 ('p', "Un tocco su **btn1** dà a **player** un'altra immagine."),
 ('img', 'bases/{langue}/changer_image.png', "{N:Au clic sur un objet} → {N:Changer l'image}"),
 ('ul', [
  "**Prima**: **player** è un'immagine, e una seconda immagine, **happy**, si trova negli **{N:Assets}** del tuo progetto.",
  "**{N:Au clic sur un objet}**: scegli **btn1**.",
  "**{N:Changer l'image}**: scegli **player**, **{N:Nom de l'image}** = **happy**.",
 ]),
 ('tip', "Scrivi il nome dell'immagine esattamente come negli **{N:Assets}**."),

 ('h2', "Ingrandire un oggetto", 'grandir'),
 ('p', "Un tocco su **btn1** rende **player** grande il doppio, in mezzo secondo."),
 ('img', 'bases/{langue}/grandir.png', "{N:Au clic sur un objet} → {N:Grandir en douceur}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: scegli **btn1**.",
  "**{N:Grandir en douceur}**: scegli **player**, **{N:Taille}** = 2, **{N:Secondes}** = 0.5.",
 ]),
 ('tip', "Per tornare alla grandezza normale: 1. Per rimpicciolire: 0.5."),

 ('h2', "Un oggetto che segue il dito", 'suivre-doigt'),
 ('p', "Finché il dito è sullo schermo, **player** va verso di lui."),
 ('img', 'bases/{langue}/suivre_doigt.png', "{N:Au démarrage} → {N:Suivre le doigt}"),
 ('ul', [
  "**{N:Suivre le doigt}**: scegli **player**, 10 m/s.",
 ]),
 ('tip', "Quando si alza il dito, si ferma. Perché non lo segua più del tutto, metti 0 m/s."),

 ('h2', "Una piattaforma che va avanti e indietro", 'aller-retour'),
 ('p', "Dall'inizio del gioco, la piattaforma avanza di 3 m, torna indietro e ricomincia."),
 ('img', 'bases/{langue}/aller_retour.png', "{N:Au démarrage} → {N:Aller-retour}"),
 ('ul', [
  "**{N:Aller-retour}**: scegli **platform**, 3 m.",
 ]),
 ('tip', "Va bene anche per un nemico di ronda. Per trasportare il giocatore, usa piuttosto il [comportamento](guide:comportement) **{N:Plateforme mobile}**: nessun nodo da mettere."),

 ('h2', "Conservare il punteggio migliore", 'record'),
 ('p', "Quando il punteggio supera il record, il record prende il suo valore."),
 ('img', 'bases/{langue}/record.png', "{N:Variable changée} → {N:Si variable} → {N:Modifier variable} · {N:Valeur de variable}"),
 ('ul', [
  "**Prima**: crea due variabili, **score** e **record**, che partono da 0.",
  "**{N:Variable changée}**: scegli **score**.",
  "**{N:Si variable}**: scegli **record**, **{N:est plus petite que}**.",
  "**{N:Modifier variable}**: scegli **record**.",
  "**{N:Valeur de variable}**: scegli **score**. Collega il suo rombo verde alle due caselle, come nell'immagine.",
 ]),
 ('tip', "Per ritrovare il record la prossima volta, usa anche la scheda [Conservare il punteggio quando si chiude il gioco](#garder-partie) con due modifiche: scegli **record** invece di **score**, e collega **{N:Modifier variable}** (**score**, 0) dopo **{N:Reprendre la partie}**, così il punteggio riparte da 0."),

 ('h2', "Far girare un oggetto", 'tourner'),
 ('p', "Dall'inizio del gioco, la ruota gira senza fermarsi."),
 ('img', 'bases/{langue}/tourner.png', "{N:Au démarrage} → {N:Tourner}"),
 ('ul', [
  "**{N:Tourner}**: scegli **wheel**, 90 °/s.",
 ]),
 ('tip', "90 °/s è un giro in 4 secondi. Con -90 gira nell'altro senso."),

 ('h2', "Far tremare lo schermo", 'trembler'),
 ('p', "Quando **player** tocca un nemico, lo schermo trema e si sente un colpo."),
 ('img', 'bases/{langue}/trembler.png', "{N:Quand touche un tag} → {N:Tremblement} → {N:Jouer un son}"),
 ('ul', [
  "**Prima**: scrivi **enemy** nella casella **{N:Tag}** di ogni nemico.",
  "**{N:Quand touche un tag}**: scegli **player**, **{N:Tag}** = **enemy**.",
  "**{N:Tremblement}**: 0.4 s.",
  "**{N:Jouer un son}**: scegli **{N:Coup}**.",
 ]),
 ('tip', "Usa un tremolio breve: basta meno di mezzo secondo."),

 ('h2', "Stelle quando si raccoglie", 'etoiles'),
 ('p', "La moneta sparisce in una piccola pioggia di stelle."),
 ('img', 'bases/{langue}/etoiles.png', "{N:Quand touche un tag} → {N:Salve de particules} → {N:Détruire}"),
 ('ul', [
  "**Prima**: scrivi **coin** nella casella **{N:Tag}** di ogni moneta.",
  "**{N:Quand touche un tag}**: scegli **player**, **{N:Tag}** = **coin**.",
  "**{N:Salve de particules}**: scegli **{N:L'objet concerné}**, **{N:Étoiles}**.",
  "**{N:Détruire}**: scegli **{N:L'objet concerné}**. È la moneta appena toccata.",
 ]),
 ('tip', "Metti **{N:Détruire}** per ultimo. Per i punti, collega **{N:Ajouter à variable}** alla fine."),

 ('h2', "Andare in un punto preciso", 'glisser'),
 ('p', "Un tocco su **btn1** fa scivolare **player** fino a un punto, in 1 secondo."),
 ('img', 'bases/{langue}/glisser.png', "{N:Au clic sur un objet} → {N:Glisser vers un point}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: scegli **btn1**.",
  "**{N:Glisser vers un point}**: scegli **player**, 1 s, **{N:X}** = 4, **{N:Y}** = 1.",
 ]),
 ('tip', "Il punto X = 0, Y = 0 è il centro della scena. Per arrivarci di colpo, usa **{N:Placer à}**."),

 ('h2', "Saltare toccando lo schermo", 'toucher-ecran'),
 ('p', "Si tocca lo schermo in qualsiasi punto: **player** salta."),
 ('img', 'bases/{langue}/toucher_ecran.png', "{N:Au toucher de l'écran} → {N:Sauter}"),
 ('ul', [
  "**Prima**: il comportamento di **player** è **{N:Tombe (gravité)}**, quello del suolo è **{N:Solide (ne bouge pas)}**.",
  "**{N:Sauter}**: scegli **player**, 2 m.",
 ]),
 ('tip', "Comodo su un telefono: nessun pulsante necessario."),

 ('h2', "Muoversi con un joystick", 'joystick'),
 ('p', "Il giocatore spinge il joystick e **player** va in quella direzione."),
 ('img', 'bases/{langue}/joystick.png', "{N:Au démarrage} → {N:Bouger au joystick}"),
 ('ul', [
  "**{N:Bouger au joystick}**: scegli **player**, 4 m/s.",
 ]),
 ('tip', "Il joystick appare da solo sullo schermo durante il gioco. Per andare più veloce, aumenta i m/s."),

 ('h2', "Restare nello schermo", 'rester-ecran'),
 ('p', "**player** viene fermato dai bordi dello schermo."),
 ('img', 'bases/{langue}/rester_ecran.png', "{N:Au démarrage} → {N:Garder dans l'écran}"),
 ('ul', [
  "**{N:Garder dans l'écran}**: scegli **player**, **{N:Oui}**.",
 ]),
 ('tip', "Per farlo rientrare dall'altro lato, usa invece **{N:Traverser l'écran}**."),

 ('h2', "Mettere un oggetto al posto giusto", 'poser'),
 ('p', "Si trascina **apple** con il dito. Se lo si lascia su **basket**, hai vinto."),
 ('img', 'bases/{langue}/poser.png', "{N:Quand on lâche un objet} → {N:Si se touchent} → {N:Petit message}"),
 ('ul', [
  "**Prima**: il comportamento di **apple** è **{N:Glissé au doigt}**, con **{N:Gravité (0 = flotte)}** = 0 e **{N:Freinage}** = 10: resta dove lo si lascia.",
  "**{N:Quand on lâche un objet}**: scegli **apple**.",
  "**{N:Si se touchent}**: scegli **apple**, **basket**.",
  "**{N:Petit message}**: **{N:Le texte}** = **Hai vinto!**",
 ]),
 ('tip', "Con l'uscita **{N:non}** puoi rimettere l'oggetto al suo posto: collega **{N:Remettre au départ}**."),

 ('h2', "Cambiare un testo", 'changer-texte'),
 ('p', "Un tocco su **btn1** cambia quello che è scritto sullo schermo."),
 ('img', 'bases/{langue}/changer_texte.png', "{N:Au clic sur un objet} → {N:Modifier le texte}"),
 ('ul', [
  "**Prima**: aggiungi un oggetto **{N:Texte}** e chiamalo **text**.",
  "**{N:Au clic sur un objet}**: scegli **btn1**.",
  "**{N:Modifier le texte}**: scegli **text**, **{N:Le texte}** = **Ciao!**",
 ]),
 ('tip', "Per mostrare una variabile, scrivi il suo nome tra parentesi graffe, per esempio `{score}`."),

 ('h2', "Lampeggiare quando si è colpiti", 'clignoter'),
 ('p', "Quando **player** tocca un nemico, lampeggia per 1 secondo."),
 ('img', 'bases/{langue}/clignoter.png', "{N:Quand touche un tag} → {N:Clignoter}"),
 ('ul', [
  "**Prima**: scrivi **enemy** nella casella **{N:Tag}** di ogni nemico.",
  "**{N:Quand touche un tag}**: scegli **player**, **{N:Tag}** = **enemy**.",
  "**{N:Clignoter}**: scegli **player**, 1 s.",
 ]),
 ('tip', "Per perdere anche una vita, usa la scheda [Perdere una vita](#perdre-vie) e collega **{N:Clignoter}** alla fine."),

 ('h2', "Un nemico che resiste a 3 colpi", 'plusieurs-coups'),
 ('p', "Ogni tocco sul nemico gli toglie una vita. Al terzo, sparisce."),
 ('img', 'bases/{langue}/plusieurs_coups.png', "{N:Au démarrage} → {N:Donner de la vie} · {N:Au clic sur un objet} → {N:Enlever de la vie} · {N:Quand n'a plus de vie} → {N:Détruire}"),
 ('ul', [
  "**{N:Donner de la vie}**: scegli **enemy**, **{N:Points de vie}** = 3.",
  "**{N:Au clic sur un objet}**: scegli **enemy**.",
  "**{N:Enlever de la vie}**: scegli **enemy**, **{N:Combien}** = 1.",
  "**{N:Quand n'a plus de vie}**: scegli **enemy**.",
  "**{N:Détruire}**: scegli **enemy**.",
 ]),
 ('tip', "Con un proiettile: comincia con **{N:Quand touche un tag}**, come nella scheda [Distruggere un nemico con un proiettile](#toucher-ennemi), e scegli **{N:L'objet concerné}** in **{N:Enlever de la vie}**."),

 ('h2', "Una barra della vita", 'barre-vie'),
 ('p', "Una piccola barra sopra **player** mostra le vite rimaste."),
 ('img', 'bases/{langue}/barre_vie.png', "{N:Au démarrage} → {N:Barre au-dessus} · {N:Variable changée} · {N:Valeur de variable}"),
 ('ul', [
  "**Prima**: crea una variabile **lives**, un numero intero che parte da 3.",
  "**{N:Barre au-dessus}**: scegli **player**, **{N:Maximum}** = 3.",
  "**{N:Variable changée}**: scegli **lives**.",
  "**{N:Valeur de variable}**: scegli **lives**. Collega il suo rombo verde alla casella **{N:Valeur}**.",
 ]),
 ('tip', "I due eventi vanno allo stesso nodo: la barra c'è dall'inizio, poi cambia a ogni vita persa. Per perdere una vita: [Perdere una vita](#perdre-vie)."),

 ('h2', "Non sparare troppo in fretta", 'tir-delai'),
 ('p', "Anche se si tocca **btn1** molto in fretta, parte al massimo un proiettile ogni 0,5 secondi."),
 ('img', 'bases/{langue}/tir_delai.png', "{N:Au clic sur un objet} → {N:Pas plus souvent que} → {N:Tirer}"),
 ('ul', [
  "**Prima**: prepara il proiettile come nella scheda [Sparare un proiettile](#tirer).",
  "**{N:Au clic sur un objet}**: scegli **btn1**.",
  "**{N:Pas plus souvent que}**: 0.5 s.",
  "**{N:Tirer}**: scegli **player**, **bullet**, 8 m/s.",
 ]),
 ('tip', "Collega bene **{N:Tirer}** all'uscita **{N:oui}**. Va bene anche per un salto o un colpo di spada."),

 ('h2', "Ricominciare quando il tempo è finito", 'temps-fini'),
 ('p', "Dopo 30 secondi, la scena ricomincia."),
 ('img', 'bases/{langue}/temps_fini.png', "{N:Au démarrage} → {N:Compte à rebours} · {N:Fin du compte à rebours} → {N:Recommencer la scène}"),
 ('ul', [
  "**{N:Compte à rebours}**: **{N:Nom}** = **timer**, **{N:Secondes}** = 30.",
  "**{N:Fin du compte à rebours}**: **{N:Nom}** = **timer**.",
 ]),
 ('tip', "Scrivi lo stesso nome nei due nodi. Per mostrare i secondi sullo schermo, usa piuttosto la scheda [Un conto alla rovescia](#temps)."),

 ('h2', "Cambiare scena dolcemente", 'fondu'),
 ('p', "Un tocco su **btn1**: lo schermo diventa nero, poi appare la nuova scena."),
 ('img', 'bases/{langue}/fondu.png', "{N:Au clic sur un objet} → {N:Aller à la scène en fondu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: scegli **btn1**.",
  "**{N:Aller à la scène en fondu}**: scegli **Level 2**, 0.5 s.",
 ]),
 ('tip', "Per un passaggio più lento, metti 1 s."),

 ('h2', "Togliere e rimettere il suono", 'couper-son'),
 ('p', "**btn1** toglie tutti i suoni, **btn2** li rimette."),
 ('img', 'bases/{langue}/couper_son.png', "{N:Au clic sur un objet} → {N:Volume général} · {N:Au clic sur un objet} → {N:Volume général}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: scegli **btn1**.",
  "**{N:Volume général}**: scegli **{N:Tout}**, 0 %.",
  "**{N:Au clic sur un objet}**: scegli **btn2**.",
  "**{N:Volume général}**: scegli **{N:Tout}**, 100 %.",
 ]),
 ('tip', "Per togliere solo la musica, scegli **{N:Musique}** invece di **{N:Tout}**."),

 ('h2', "Un pulsante per uscire", 'quitter'),
 ('p', "Un tocco su **btn1** chiude il gioco."),
 ('img', 'bases/{langue}/quitter.png', "{N:Au clic sur un objet} → {N:Quitter le jeu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: scegli **btn1**.",
 ]),
 ('tip', "In YopNext il gioco si ferma e torni al tuo progetto."),
]
