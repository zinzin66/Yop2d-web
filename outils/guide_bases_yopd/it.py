"""Page « Les bases avec les nœuds » (YopD), langue : it. Mini fiches de quelques nœuds. Mise en forme : voir outils/generer_yopd.py ; recettes et images : recettes.py."""
TITRE = "Le basi con i nodi"
MENU = "Le basi con i nodi"
SOUS_TITRE = "Mini schede: un'immagine, pochi nodi, le impostazioni. Tutto qui."
DESCRIPTION = "Mini schede per iniziare con YopD: muovere un oggetto, saltare, punteggio, vite, cambiare scena, riprodurre un suono… Un'immagine dei nodi collegati e le loro impostazioni."
DEPUIS = "I nomi **btn1**, **player**, **coin**… sono esempi: usa i nomi dei tuoi oggetti."
PIED = "YopD · Le basi con i nodi"
BLOCS = [
 ('ul', [
  "[Muovere un oggetto con un pulsante](#deplacer-bouton)",
  "[Avanzare finché si preme](#tenir)",
  "[Saltare con un pulsante](#sauter)",
  "[Mostrare il punteggio](#afficher-score)",
  "[Raccogliere una moneta](#ramasser)",
  "[Perdere una vita](#perdre-vie)",
  "[Ricominciare quando le vite sono finite](#recommencer)",
  "[Fare qualcosa quando il punteggio è 10](#score-10)",
  "[Cambiare scena](#changer-scene)",
  "[Nascondere e mostrare un oggetto](#cacher-montrer)",
  "[Riprodurre un suono](#jouer-son)",
  "[Aspettare, poi agire](#attendre)",
 ]),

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
]
