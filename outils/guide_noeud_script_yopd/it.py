"""Guide « Créer un nœud avec un script » (YopD), italiano (mêmes blocs que fr.py). Traduit par Claude, pas relu."""
TITRE = "Creare un nodo con uno script"
MENU = "Creare un nodo con uno script"
SOUS_TITRE = "Guida · passo dopo passo, con schermate"
DESCRIPTION = "In YopD, trasforma un piccolo script Lua in un nodo: scrivilo, controllalo, ritrovalo nel menu «+» e collegalo ad altri nodi."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopD, dalla versione di prova 199. Le schermate sono in francese. Lì il nodo si chiama «Soigner» (Heal hero)."
PIED = "YopD · creare un nodo con uno script"
BLOCS = [
 ('h2', "Che cosa faremo", 'but'),
 ('p', "Scriviamo un piccolo script che cura l'eroe, poi lo usiamo come qualsiasi altro nodo: il nodo **Heal hero** (curare), con un campo e due uscite. Una volta scritto, chiunque può metterlo nel gioco senza mai vedere lo script."),
 ('tip', "Prima di iniziare: crea una variabile del gioco chiamata `health` (salute), che all'inizio vale 50 (pagina {N:Nœuds}, pulsante {N:Variables}, poi {N:+ Variable}). Lo script la usa."),

 ('h2', "1. Aprire la cartella degli script", 'ouvrir'),
 ('ol', [
  "Tocca {N:Outils}, poi {N:Scripts...}.",
 ]),
 ('img', 'menus/{langue}/outils.png', "Il menu {N:Outils} aperto su {N:Scripts...}"),
 ('p', "La finestra {N:Assets} si apre sulla cartella {N:Scripts}. Resta vuota finché non hai scritto uno script."),
 ('img', 'noeud_script_2.jpg', "La cartella {N:Scripts}, con la fila di pulsanti in alto"),

 ('h2', "2. Scrivere lo script", 'ecrire'),
 ('ol', [
  "Tocca **{N:Créer}**, scrivi il nome dello script e conferma: appare nell'elenco. (Prima della versione di prova 219 si chiama semplicemente «Script».)",
  "Tocca **{N:Modifier}**: si apre la finestra di scrittura, con la tastiera.",
  "Cancella tutto, poi scrivi (o incolla) lo script qui sotto.",
  "Tocca **{N:Enregistrer}**.",
 ]),
 ('tip', "Nella finestra di scrittura, i tasti ↶ e ↷ annullano e ripristinano ciò che hai appena scritto, e ↻ ruota lo schermo per scrivere in verticale (dalla versione di prova 219)."),
 ('code', 'soigner'),
 ('p', "Le prime tre righe sono l'**intestazione**. È lei che trasforma lo script in un nodo:"),
 ('ul', [
  "`-- node: Heal hero`: il nome del nodo nel menu «+».",
  "`-- input: amount = 10`: un **campo** sulla scheda, che all'inizio vale 10. Nello script è la variabile `amount` (quantità).",
  "`-- outputs: healed, already_full`: due **uscite** con un nome (curato, già al massimo). Lo script sceglie quale parte con `return \"healed\"` o `return \"already_full\"`.",
 ]),
 ('tip', "I nomi li scegli tu, in qualsiasi lingua: solo i comandi (`return`, `wait`, `show`…) restano come sono. Usa lo stesso nome dappertutto; il più semplice è senza spazi né accenti."),

 ('h2', "3. Controllare", 'verifier'),
 ('p', "Tocca lo script nell'elenco. La riga in basso dice che cosa ha capito YopD: «Nodo «Heal hero» · 1 campo/i · 2 uscita/e · menu «+» dei nodi». Se c'è un errore, dice quale e in quale riga."),
 ('img', 'noeud_script_3.jpg', "Lo script è riconosciuto come nodo: 1 campo, 2 uscite"),
 ('tip', "Il nome del nodo viene dalla riga `-- node:`, non dal nome del file. Puoi comunque dare al file un nome chiaro con {N:Renommer}."),

 ('h2', "4. Trovare il nodo", 'trouver'),
 ('ol', [
  "Apri la pagina **{N:Nœuds}** e tocca il pulsante **+**.",
  "In {N:Chercher :}, scrivi «heal». Il tuo nodo si trova anche nella famiglia {N:Jeu et scènes}.",
 ]),
 ('img', 'noeud_script_4.jpg', "La ricerca in YopD in francese («soi»): il tuo nodo è quello verde"),
 ('att', "Nell'elenco, il nodo **verde** è il tuo script. Nella schermata in francese, quello **blu** ha lo stesso nome: è un nodo già presente in YopD. Per evitare confusione, dai ai tuoi nodi un nome che non esiste già in YopD."),
 ('p', "Sulla scheda del nodo: il primo menu sceglie l'oggetto (nello script si chiama `self`), poi c'è il campo **amount**. A destra, tre uscite: **healed**, **already_full** e **{N:ensuite}**."),

 ('img', 'noeud_script/{langue}/carte.png', "La tua scheda «Heal hero»: il campo amount e le uscite healed, already_full, {N:ensuite}"),

 ('h2', "5. Collegarlo ad altri nodi", 'relier'),
 ('ol', [
  "Metti il nodo **{N:Au démarrage}** e collegalo a **Heal hero**.",
  "Collega l'uscita **healed** a un nodo **{N:Afficher}** che scrive: «Curato! Salute: {health}».",
  "Collega l'uscita **already_full** a un altro **{N:Afficher}** che scrive: «Già in piena forma».",
  "Tocca **{N:▶  Jouer}**: la salute passa da 50 a 60, e il messaggio lo dice.",
 ]),
 ('tip', "Cambia il campo **amount** sulla scheda (per esempio 60): la salute sale al massimo a 100, e la volta dopo parte l'uscita **already_full**."),

 ('h2', "6. Campi con un menu", 'cases'),
 ('tip', "Dalla versione di prova 219."),
 ('p', "Un campo non è per forza un numero da scrivere. Quello che metti dopo il segno `=` decide che cosa mostra la scheda:"),
 ('ul', [
  "`-- input: target = object`: un **menu degli oggetti** della scena. Lo script riceve l'oggetto stesso: `target.x`, `target.visible = false`… (o `nil` se non è stato scelto nulla).",
  "`-- input: active = yes` (o `no`): un menu **Sì / No**. Lo script riceve `true` o `false`.",
  "`-- input: mode = slow | fast`: un **elenco di scelte**. Lo script riceve il testo scelto.",
  "`-- input: counter = variable`: il **menu delle variabili**. Lo script riceve il nome della variabile: `get(counter)`, `set(counter, 5)`.",
 ]),
 ('code', 'viser'),
 ('tip', "Un nodo verde collegato al campo ha sempre la precedenza sul menu."),

 ('h2', "Regole da ricordare", 'regles'),
 ('ul', [
  "**4 campi al massimo** (quattro righe `-- input:`; 2 prima della versione di prova 220). Un campo accetta un numero o una formula; i primi due accettano anche un nodo verde.",
  "**2 uscite al massimo**, più «{N:ensuite}».",
  "Senza la riga `-- outputs:`, il nodo ha una sola uscita, come un'azione normale.",
  "Se lo script non restituisce nulla (nessun `return`), parte solo «{N:ensuite}».",
  "Se in seguito cambi l'intestazione, le schede già messe si aggiornano da sole (dalla versione di prova 219; prima bisogna eliminare la scheda e rimetterla).",
  "Se lo script usa una variabile che non esiste (qui `health`), un avviso sullo schermo dice quale riga dà problemi, e il gioco continua.",
 ]),

 ('h2', "Per andare oltre", 'plus'),
 ('p', "Uno script può anche **dare un valore**, senza l'intestazione di un nodo: metti il nodo verde **{N:Valeur d'un script}** e scegli lo script; il suo valore è quello che lo script restituisce con `return`."),
 ('code', 'vert'),
 ('p', "Tutti i comandi che uno script capisce sono nella guida [Gli script in YopD](guide:scripts)."),
]
