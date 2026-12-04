T = {
 "titre_page": "Domande su variabili, testi e dati | Yop2D Next",
 "description": "Numeri a caso, inventario, negozio, record, nuova partita, nome del giocatore, font, titoli belli, dialoghi: risposte brevi per Yop2D Next, una domanda alla volta.",
 "h1": "Domande su variabili, testi e dati",
 "carte": ["Variabili, testi e dati", "A caso, inventario, negozio, record, font…"],
 "blocs": [
  ["p", "Le domande più frequenti sulle variabili (punteggio, vite, soldi…), sui testi e sui salvataggi. I nomi in **grassetto** sono quelli che vedi sullo schermo."],
  ["tip", "Una parola che non capisci? Guarda [Le parole di Yop2D](guide:glossaire). Per cominciare: [Creare e usare una variabile](guide:faire-variable)."],

  ["h2", "Come impedisco a una variabile di superare un limite?", "variable-limite"],
  ["bloc", [["ul", [
   "Nodo **{N:Garder une variable entre deux valeurs}** (categoria **{N:Variables & Inventaire}**): scegli la **{N:Variable}**, poi il **Minimo** e il **Massimo**. Esempio: la vita resta tra 0 e 100.",
   "Funziona **nel momento in cui parte**: collegalo subito dopo ogni **{N:Ajouter à une variable}** che cambia questa variabile.",
   "Per un contatore che torna a 0 (una cifra di un lucchetto), **{N:Ajouter à une variable}** ha anche l'impostazione **Torna a 0 dopo**."]]]],

  ["h2", "Come scelgo un numero a caso?", "nombre-hasard"],
  ["bloc", [["ul", [
   "Nodo **{N:Nombre aléatoire}**: mette un numero a caso nella **{N:Variable}** scelta. L'impostazione **Tra (min, max)** contiene `random(1, 6)` (un dado): cambia i due numeri, per esempio `random(1, 100)`. Possono uscire anche il primo e l'ultimo numero.",
   "In qualsiasi formula: `=random(1, 6)` (per esempio in **{N:Modifier une variable}**, o per una posizione X a caso).",
   "**{N:Nombre au hasard}** è diverso: è un nodo verde (categoria **{N:Valeurs (fils verts)}**) che non tiene niente in memoria. Lo colleghi all'impostazione di un altro nodo con il pulsante 🔗; sceglie un numero nuovo ogni volta."]]]],

  ["h2", "Come faccio un inventario?", "inventaire"],
  ["bloc", [["ol", [
   "Crea una variabile del gioco (**{N:VARIABLES DU JEU}** → **{N:Nouvelle variable}**), per esempio **sac**, di tipo **{N:Liste d'inventaire}**.",
   "Quando l'eroe tocca un oggetto: **{N:Quand un objet touche un tag}** → **{N:Ajouter à l'inventaire}** (Oggetto **{N:L'objet impliqué (l'objet touché)}**, Variabile **sac**). Il nome dell'oggetto va nella borsa, una volta sola.",
   "Per verificare: **{N:Si dans l'inventaire}** (uscite **Vero** / **Falso**). Per togliere: **{N:Retirer de l'inventaire}**.",
   "Per mostrarlo: **{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Grille d'inventaire}**, poi **{N:Réglages et style…}** → **{N:Ou les choix d'une variable liste (inventaire), lue pendant le jeu}**: scegli **sac**. Ogni casella mostra l'immagine del progetto che ha il nome dell'oggetto, altrimenti il suo nome."]]]],
  ["tip", "Questi nodi leggono il **nome** dell'oggetto scelto: deve essere ancora nella scena. Dopo averlo raccolto, nascondilo (**{N:Visibilité}**: no) invece di distruggerlo. Un esempio completo: [Una chiave che apre una porta](guide:faire-cle-porte)."],

  ["h2", "Come combino due oggetti (bastone + stoffa = torcia)?", "combiner-objets"],
  ["bloc", [["ul", [
   "Nodo **{N:Combiner deux objets}**: **Oggetto A**, **Oggetto B** e **Nome dell'oggetto risultato** (per esempio **torche**). A e B spariscono; una copia della torcia appare dove c'era A.",
   "L'oggetto risultato deve esistere nella scena, altrimenti non cambia niente: metti una torcia e togli la spunta a **{N:Visible en jeu}** nell'Ispettore. La copia invece è visibile.",
   "Per due oggetti **nella borsa**: due **{N:Retirer de l'inventaire}** (bastone, stoffa), poi **{N:Ajouter à l'inventaire}** con la torcia nascosta."]]]],

  ["h2", "Come faccio reagire il gioco quando una variabile cambia?", "quand-variable-change"],
  ["bloc", [["ul", [
   "Evento **{N:Quand une variable change}**: scegli la variabile. Parte a ogni cambiamento, da qualunque parte venga. Esempio: quando **vie** cambia → **{N:Modifier un texte}** `=vie`, poi verifica se la vita è a 0.",
   "Non parte quando il gioco comincia, solo quando il valore cambia.",
   "Funziona con le **{N:VARIABLES DU JEU}**, non con le variabili di un oggetto."]]]],

  ["h2", "Come faccio un negozio (comprare con le monete)?", "boutique"],
  ["bloc", [["ol", [
   "Una variabile del gioco **pieces** (**{N:Nombre entier}**) e un pulsante **Compra** (**{N:Ajouter}** → **{N:Interactifs}** → **{N:Bouton avec texte}**).",
   "**{N:Au clic sur un objet}** (il pulsante) → **{N:Si une variable…}**: **pieces**, **è almeno**, Valore **10** (il prezzo).",
   "Uscita **Vero** → **{N:Ajouter à une variable}**: **pieces**, **-10** → **{N:Ajouter à l'inventaire}** (la spada, nascosta nella scena) → **{N:Modifier un texte}** `=pieces`.",
   "Uscita **Falso** → **{N:Petit message en bas de l'écran}** per dire che le monete non bastano."]]]],
  ["tip", "Tanti oggetti da vendere? Metti i prezzi in una tabella: guarda [Fare una lista di prodotti](guide:faire-tableau-produits)."],

  ["h2", "Come uso una tabella di dati in una formula?", "tableau-formule"],
  ["bloc", [["ul", [
   "Scrivi `=tableau(\"Monstres\", \"Orc\", \"Vie\")`: il nome della tabella, poi la riga, poi la colonna, tra virgolette. Maiuscole e accenti non contano; se la casella non esiste, il risultato è 0.",
   "Funziona in ogni impostazione che accetta una formula (**{N:Modifier une variable}**, **{N:Modifier un texte}**, **{N:Condition}**…). La riga può venire da una variabile, senza virgolette: `=tableau(\"Monstres\", ligne_tableau, \"Vie\")`.",
   "Per dare tutte le colonne a un oggetto in una volta: **{N:Donner les valeurs d'une ligne (tableau)}**. Come fare: [Fare una lista di prodotti](guide:faire-tableau-produits).",
   "Dopo, ogni colonna è una variabile dell'oggetto: per cambiarla, **{N:Ajouter à une variable}** o **{N:Modifier une variable}** la propongono nel gruppo **{N:Variables des objets (colonnes des tableaux…)}**. Non serve creare una variabile del gioco con lo stesso nome."]]]],

  ["h2", "Come scrivo i dialoghi del mio gioco?", "ecrire-dialogues"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** → **{N:Outils}** → **{N:Textes et dialogues}**, poi **{N:Ouvrir}**.",
   "**{N:Nouvelle phrase}**, poi dalle un **{N:Nom de la phrase (pour les nœuds)}**: **intro.bonjour** mette la frase nel gruppo **intro**.",
   "Scrivi la frase in ogni lingua (pulsante **{N:Langues}** per scegliere quali si vedono). **{N:Aperçu dans le jeu}** mostra il riquadro del dialogo.",
   "Nel **{N:Blueprint}**: **{N:Afficher un dialogue}** scrive la frase in un oggetto di testo; in **{N:Dire une phrase}**, tocca **{N:Prendre dans les textes du jeu}**."]]]],
  ["tip", "Guarda anche [Scrivere un testo in più lingue](guide:faire-langues) e [Far parlare un personaggio](guide:faire-parler)."],

  ["h2", "Come chiedo al giocatore il suo nome?", "demander-prenom"],
  ["bloc", [["ul", [
   "Il modo più facile: nodo **{N:Demander un texte au joueur (prénom…)}** (Variabile **prenom**, di tipo **{N:Texte}**). Si apre una finestra con la tastiera; i nodi dopo partono quando il giocatore tocca OK.",
   "In **{N:Dire une phrase}**, scrivi `{prenom}` nella frase per mostrare il nome. In un testo: **{N:Modifier un texte}** `=prenom`.",
   "Oppure un campo nella tua scena: **{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Champ de texte}**. In **{N:Réglages et style…}**, scegli la **{N:Variable qui reçoit le texte}**, poi usa l'evento **{N:Quand le joueur a fini d'écrire}**."]]]],

  ["h2", "Come cambio il font di un testo?", "changer-police"],
  ["bloc", [["ul", [
   "Tocca il testo, poi nell'Ispettore la riga **{N:Police}**: scegli un font della biblioteca (ogni nome è scritto nel suo font). **{N:Police normale}** rimette quello di partenza.",
   "Per un pulsante o un elemento dell'interfaccia: **{N:Réglages et style…}** → **{N:Police}**.",
   "Un tuo font (.ttf o .otf): parte **{N:FICHIERS}** del pannello di sinistra → **{N:Importer (tout)}**. Poi appare nella lista dei font.",
   "Durante il gioco: nodo **{N:Changer la police du texte}**."]]]],

  ["h2", "Come faccio un bel titolo?", "joli-titre"],
  ["bloc", [["ul", [
   "**{N:Ajouter}** → **{N:Textes}** → **{N:Titre stylisé}**. Nell'Ispettore, riga **{N:Style}**: scegli uno stile già pronto (con il suo font) oppure **{N:Créer un nouveau style…}**.",
   "La piccola matita accanto (**{N:Modifier ce style…}**) regola il contorno, l'ombra, il neon, il rilievo, la sfumatura, la curva…",
   "Tutti gli stili del progetto: **{N:Ajouter}** → **{N:Outils}** → **{N:Styles de titres}**."]]]],

  ["h2", "Come mostro un piccolo messaggio in fondo allo schermo?", "petit-message"],
  ["bloc", [["ul", [
   "Nodo **{N:Petit message en bas de l'écran}**: scrivi il **Messaggio**. Resta circa 2 secondi, poi sparisce da solo.",
   "Comincia con **=** per un calcolo: `=\"Score \" + score`.",
   "Per un messaggio che aspetta che il giocatore tocchi OK: **{N:Afficher une fenêtre d'alerte}**. Per un testo che resta: un oggetto di testo e **{N:Modifier un texte}**."]]]],

  ["h2", "Come faccio un testo che si scrive da solo, lettera per lettera?", "lettre-par-lettre"],
  ["bloc", [["ul", [
   "Nodo **{N:Dire une phrase}**: la frase si scrive lettera per lettera in un riquadro di dialogo. Se tocchi lo schermo mentre scrive, appare tutta la frase; se tocchi di nuovo, si va avanti.",
   "La velocità delle lettere si regola in **{N:Ajouter}** → **{N:Outils}** → **{N:Style des dialogues}**.",
   "**{N:Afficher un dialogue}** e **{N:Modifier un texte}** mostrano tutto il testo subito. Guarda [Far parlare un personaggio](guide:faire-parler)."]]]],

  ["h2", "Come faccio un record (miglior punteggio)?", "meilleur-score"],
  ["bloc", [["ol", [
   "Due variabili del gioco: **score** e **record** (**{N:Nombre entier}**, 0 all'inizio).",
   "**{N:Au démarrage}** → **{N:Charger les variables depuis un fichier}**: Nome del salvataggio **record**, Variabili **record**.",
   "Alla fine della partita → **{N:Si une variable…}**: **score**, **è maggiore di**, Valore `=record`.",
   "Uscita **Vero** → **{N:Modifier une variable}**: **record**, Valore `=score` → **{N:Sauvegarder les variables dans un fichier}**: Nome del salvataggio **record**, Variabili **record**.",
   "Per mostrarlo: **{N:Modifier un texte}** `=record`."]]]],
  ["tip", "Non dimenticare il **=** in `=score`: senza, la variabile riceve la parola \"score\". Più dettagli: [Tenere il punteggio dopo aver chiuso il gioco](guide:faire-sauvegarde)."],

  ["h2", "Come cancello il salvataggio (Nuova partita)?", "effacer-sauvegarde"],
  ["bloc", [["ul", [
   "Pulsante **Nuova partita** → **{N:Supprimer une sauvegarde}**: scrivi lo stesso **Nome del salvataggio** che in **{N:Sauvegarder les variables dans un fichier}** (* cancella tutti i salvataggi del gioco, anche il record).",
   "Il file viene cancellato, ma le variabili tengono il loro valore durante la partita in corso: rimettile a posto con **{N:Modifier une variable}** (score a 0, vite a 3…).",
   "Pulsante **Continua**: **{N:Au démarrage}** → **{N:Si une sauvegarde existe}** → uscita **Falso** → **{N:Visibilité}**: no (il pulsante resta nascosto finché non c'è niente da continuare).",
   "\"Salva stato\" o \"in un file\"? Guarda [Che differenza c'è tra…?](guide:differences)."]]]],

  ["tip", "Non trovi la tua domanda? Guarda [Dove trovo…?](guide:ou-trouver) e [Il mio gioco non funziona](guide:depannage)."]
 ]
}
