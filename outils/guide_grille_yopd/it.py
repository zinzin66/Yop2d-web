"""Guide « Construire avec la grille (3D) » (YopNext), langue : it. Mise en forme : voir outils/generer_yopd.py. Traduit par Claude, PAS RELU."""
TITRE = "Costruire con la griglia magnetica in YopNext"
MENU = "Costruire con la griglia (3D)"
SOUS_TITRE = "Guida · con schermate"
DESCRIPTION = "Costruisci una casa o una strada in 3D in YopNext: la griglia attacca i pezzi bordo a bordo, con pennello, rettangolo e gomma, e i muri sono solidi."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, a partire dalla versione di prova 276. Le schermate sono in francese."
PIED = "YopNext · Costruire con la griglia (3D)"
BLOCS = [
 ('h2', "A cosa serve", 'but'),
 ('p', "In una scena 3D, la griglia magnetica attacca i pezzi bordo a bordo: muri, pavimenti, strade. Costruisci una casa senza regolare a mano ogni posizione."),

 ('h2', "Accendere la griglia", 'allumer'),
 ('img', 'grille_1.jpg', "La finestra {N:Grille aimantée}: in alto, il pulsante della griglia è blu"),
 ('ol', [
  "Apri una scena 3D e tocca il pulsante della griglia, in alto, accanto a **{N:Déplacer}**. Diventa blu e si apre la finestra.",
  "Tocca un muro del tuo edificio.",
  "Tocca **{N:Comme l'objet}** sotto **{N:Taille des cases}**, poi sotto **{N:Hauteur d'un étage}**: la griglia prende la misura di quel muro.",
 ]),
 ('tip', "Accendere la griglia non sposta nulla. La croce chiude la finestra, ma la griglia resta accesa: tocca il pulsante della griglia per rivedere la finestra, e ancora una volta per spegnerla."),

 ('h2', "Mettere un pezzo", 'placer'),
 ('ul', [
  "**Trascinare con il dito**: il pezzo si attacca alle caselle.",
  "**{N:Tourner d'un quart}**: il pezzo gira di 90°.",
  "**{N:Dupliquer à côté}**: una copia si mette proprio accanto, bordo a bordo.",
  "**{N:Étage}**: scegli il piano con − e +. I nuovi oggetti arrivano lì, e **{N:Y poser l'objet}** ci mette il pezzo scelto.",
 ]),

 ('h2', "Costruire più in fretta: pennello, rettangolo, gomma", 'pinceau'),
 ('p', "Tocca prima il pezzo da copiare, poi scegli uno strumento:"),
 ('ul', [
  "**{N:Pinceau}**: trascina il dito, i pezzi si mettono sotto.",
  "**{N:Rectangle}**: trascina da un angolo all'altro. Un muro fa il giro, un pavimento riempie tutto.",
  "**{N:Gomme}**: passa sui pezzi da togliere. Se ne vanno solo quelli uguali al primo toccato.",
 ]),
 ('img', 'grille_2.jpg', "Con il pennello, i pavimenti si mettono uno accanto all'altro"),
 ('img', 'grille_3.jpg', "Con il rettangolo: i muri fanno il giro, poi il pavimento riempie"),
 ('tip', "**↶** annulla un intero gesto in una volta. Per muovere la vista mentre dipingi, usa due dita. Per mettere via lo strumento, toccalo di nuovo."),

 ('h2', "Muri solidi in un colpo solo", 'solide'),
 ('p', "Con la griglia accesa, un modello 3D aggiunto arriva già come **{N:Solide (ne bouge pas)}**, con la forma **{N:Exacte}**: il muro ferma il giocatore, la porta lo lascia passare. Anche le sue copie. Con la griglia spenta, arriva come **{N:Décor (traversable)}**."),
 ('p', "Il tuo edificio è già costruito? Regola un solo pezzo:"),
 ('ol', [
  "Tocca un muro. In **{N:Réglages}**, parte **{N:Comportement}**, tocca **{N:Réglages...}**.",
  "Scegli **{N:Solide (ne bouge pas)}**.",
  "In alto nella finestra, tocca **{N:Appliquer aux pareils}**. Tutti i muri fatti con quel modello prendono le stesse impostazioni.",
 ]),
 ('img', 'grille_4.jpg', "Il numero dice quanti altri pezzi saranno regolati"),
 ('tip', "Rifallo per ogni tipo di pezzo: pavimento, porta, finestra. Questo pulsante funziona anche in 2D. Per una forma semplice (cubo, cerchio...), sono regolati solo i pezzi dello stesso colore e della stessa misura."),

 ('h2', "Se non funziona", 'souci'),
 ('ul', [
  "**Non vedo il pulsante della griglia**: esiste solo in una scena 3D.",
  "**Resta un buco tra i pezzi**: le caselle non hanno la misura del pezzo. Tocca il pezzo, poi **{N:Comme l'objet}**.",
  "**La gomma lascia un pezzo**: ha un lucchetto. Toglilo nell'elenco degli oggetti.",
  "**Il pennello rifiuta un prefab**: usa **{N:Dupliquer à côté}**.",
  "**Non si può più camminare nell'erba**: è arrivata solida. Rimettila su **{N:Décor (traversable)}**.",
 ]),

 ('h2', "Per andare oltre", 'plus'),
 ('p', "In **{N:Exemples}**, apri il progetto online «Prova griglia magnetica»: una casa già montata e pezzi da unire. Leggi anche [Comportamento](guide:comportement) e [Prefab](guide:prefab)."),
]
