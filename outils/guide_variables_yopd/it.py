"""Guide « Les variables » (YopNext), en italien. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Le variabili in YopNext"
MENU = "Variabili"
SOUS_TITRE = "Guida · con schermate"
DESCRIPTION = "Creare una variabile in YopNext per contare un punteggio, delle vite o ricordare un nome: variabile del gioco, della scena o di un oggetto, con schermate."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, a partire dalla versione di prova 254. Le schermate sono in inglese."
PIED = "YopNext · Variabili"
BLOCS = [
 ('h2', "A cosa serve", 'but'),
 ('p', "Una variabile è una **scatola con un nome**, che ricorda un valore durante il gioco: il punteggio, le vite, la chiave trovata, il nome del giocatore. I nodi cambiano quello che c'è dentro."),

 ('h2', "Gioco, scena o oggetto?", 'portee'),
 ('ul', [
  "**{N:Jeu}**: il valore resta quando si cambia scena. È la scelta giusta per un punteggio o delle vite.",
  "**{N:Scène}**: serve solo a questa scena, e ricomincia ogni volta. Per esempio, le monete di questo livello.",
  "**{N:Objet}**: ogni oggetto ha la sua. Per esempio, una «vita» per ogni nemico.",
 ]),
 ('tip', "Hai un dubbio? Prendi **{N:Jeu}**: funziona ovunque."),

 ('h2', "Creare una variabile", 'creer'),
 ('ol', [
  "A sinistra, sotto la lista **{N:Objets de la scène}**, tocca **{N:Variables...}**",
  "Tocca **{N:+ Variable}**: si apre una piccola finestra.",
  "Scegli **{N:Jeu}**, **{N:Scène}** o **{N:Objet}**. Il pulsante **{N:Objet}** c'è se un oggetto è selezionato.",
  "Scrivi il suo nome, per esempio punti, e scegli il suo tipo.",
  "**{N:Départ}**: il suo valore quando il gioco comincia. Poi tocca **{N:Valider}**.",
 ]),
 ('img', 'variables_2.jpg', "Una nuova variabile, con i 5 tipi"),

 ('h2', "I 5 tipi", 'sortes'),
 ('ul', [
  "**{N:Nombre entier}**: 0, 3, 100. Per un punteggio, delle vite, delle monete.",
  "**{N:Nombre à virgule}**: 1.5 o 0.25. Per una velocità, una durata.",
  "**{N:Texte}**: una parola o una frase, come un nome.",
  "**{N:Oui / Non}**: la porta è aperta, oppure no.",
  "**{N:Liste}**: più cose di seguito, come un inventario. All'inizio, separale con delle virgole: mela, chiave.",
 ]),

 ('h2', "La finestra {N:Variables}", 'fenetre'),
 ('img', 'variables_1.jpg', "La finestra {N:Variables}: quelle del gioco, poi della scena, poi dell'oggetto scelto"),
 ('ul', [
  "Tocca una variabile per modificarla. Se cambi il suo nome, i nodi la seguono da soli.",
  "**{N:Supprimer}** chiede di toccare due volte. YopNext ti dice prima quanti nodi la usano.",
 ]),

 ('h2', "Per un solo oggetto", 'objet'),
 ('ol', [
  "Tocca l'oggetto nella scena.",
  "In fondo alla finestra **{N:Réglages}**, tocca **{N:+ Variable}**.",
  "Dai un nome e un valore di partenza, poi tocca **{N:Valider}**.",
 ]),
 ('img', 'variables_3.jpg', "Aperta dall'oggetto, la finestra dice per chi è la variabile"),
 ('tip', "Se copi l'oggetto, la copia ha la stessa variabile, con il proprio valore."),

 ('h2', "Usarla", 'servir'),
 ('ul', [
  "**{N:Modifier variable}**: mettere un valore. **{N:Ajouter à variable}**: aggiungere 1 al punteggio, togliere 1 vita con −1.",
  "**{N:Si variable}**: fare qualcosa solo se, per esempio, il punteggio supera 10.",
  "**{N:Variable changée}**: parte appena il valore cambia.",
 ]),
 ('tip', "Per mostrarla al giocatore, scrivi il suo nome tra parentesi graffe in un testo: `{punti}`. Per quella di un oggetto: `{Nemico.vita}`."),
 ('p', "Per una prova veloce, spunta **{N:Visible en jeu}**: il nome e il valore si scrivono in alto sullo schermo. Funziona per le variabili del gioco e della scena, non per quelle di un oggetto."),

 ('h2', "Se non funziona", 'souci'),
 ('ul', [
  "**Il nome è rifiutato**: comincia con una lettera, senza segni speciali. Uno spazio diventa un trattino basso _.",
  "**Il punteggio torna a zero** cambiando scena: è una variabile della scena. Aprila e scegli **{N:Jeu}**.",
  "**Un nodo è rosso**: la sua variabile è stata eliminata. Scegline un'altra nel nodo.",
  "**Tutto ricomincia** quando si chiude il gioco: è normale. Per conservare i valori, usa i nodi **{N:Garder la partie}** e **{N:Reprendre la partie}**.",
 ]),

 ('h2', "Per andare oltre", 'plus'),
 ('p', "Per scrivere un bel punteggio sullo schermo, leggi [Testo](guide:texte). Per le altre impostazioni, leggi [Le impostazioni di un oggetto](guide:objet)."),
]
