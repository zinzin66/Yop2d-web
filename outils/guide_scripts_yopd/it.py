"""Guide des scripts de YopD, italiano (mêmes blocs que fr.py). Traduit par Claude, pas relu."""
TITRE = "Gli script in YopD"
SOUS_TITRE = "Guida · per andare oltre i nodi"
DESCRIPTION = "Scrivere piccoli script in YopD: creare uno script, avviarlo con un nodo, variabili, oggetti, joystick, telecamera, e trasformare uno script in un nodo."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopD, dalla versione di prova 202. Gli script sono facoltativi: tutto YopD si usa senza scrivere una sola riga."
TABLE = ("Che cosa scrivi", "Che cosa fa")
PIED = "YopD · guida agli script"
BLOCS = [
 ('h2', "Che cos'è uno script?", 'quoi'),
 ('p', "Uno script è un breve testo che dà ordini a YopD, riga dopo riga. Fa lo stesso lavoro dei nodi, ma in poche righe invece che con tante schede. I comandi si scrivono **in inglese**, così come sono, in tutte le lingue."),
 ('p', "Script e nodi lavorano **insieme**: un nodo avvia uno script, lo script legge e cambia le stesse variabili dei nodi, e uno script può perfino diventare un nodo che chiunque può usare senza vedere il testo."),
 ('tip', "Non serve imparare tutto: in YopD, {N:Outils} → {N:Aide} → {N:Scripts (aide)...} mostra l'elenco di tutti i comandi, con una breve spiegazione per ognuno."),

 ('h2', "1. Creare il tuo primo script", 'creer'),
 ('ol', [
  "Tocca {N:Outils} → {N:Scripts...}: la finestra {N:Assets} si apre sulla cartella **{N:Scripts}**.",
  "Tocca **{N:Créer}**: nell'elenco appare uno script di esempio.",
  "Tocca **{N:Modifier}**: si apre la finestra di scrittura, con la tastiera. Sopra la tastiera, una fila offre i segni utili ( ) \" = + − …",
  "Cancella l'esempio e scrivi la riga qui sotto, poi tocca **{N:Enregistrer}**.",
 ]),
 ('code', 'premier'),
 ('p', "Quando tocchi uno script nell'elenco, YopD lo rilegge: ti dice che lo script è scritto bene, oppure mostra l'errore e il numero della riga."),
 ('h2', "Scrivere in verticale, su un telefono", 'debout'),
 ('p', "La finestra di scrittura ha 3 tasti in alto: **↶** annulla ciò che hai appena scritto, **↷** lo ripristina, e **↻** ruota lo schermo per scrivere **in verticale** (dalla versione di prova 219). In verticale lo schermo è più alto: vedi più righe e la tastiera dà meno fastidio, ed è molto più comodo su un telefono. Quando chiudi la finestra, lo schermo torna da solo in orizzontale."),
 ('video', 'uVZj8gs9XNE', "Il video: il tasto ↻ per scrivere uno script in verticale"),
 ('img', 'scripts_ecrire_couche.jpg', "La finestra di scrittura in orizzontale, con ↶ ↷ ↻ in alto (schermata in francese)"),
 ('img', 'scripts_ecrire_debout.jpg', "Lo stesso script dopo ↻: lo schermo è in verticale"),
 ('tip', "**{N:Fermer}** non fa mai perdere il tuo lavoro per sbaglio: se il testo è cambiato, YopD chiede «{N:Fermer sans enregistrer ?}» prima di chiudere."),

 ('h2', "2. Avviarlo con un nodo", 'lancer'),
 ('ol', [
  "Apri la pagina **{N:Nœuds}**.",
  "Metti il nodo **{N:Au démarrage}**, poi il nodo **{N:Lancer un script}** (famiglia {N:Jeu et scènes}), e collegali.",
  "Sulla scheda, il **primo menu** sceglie un oggetto e il **secondo** sceglie lo script.",
  "Avvia il gioco: appare l'avviso «Hello!» (Ciao!).",
 ]),
 ('tip', "L'oggetto scelto nel primo menu si chiama **`self`** nello script. È «l'oggetto su cui lavora lo script»."),

 ('h2', "3. Le variabili", 'variables'),
 ('p', "Una variabile del gioco o della scena si scrive **con il suo nome**, come nei nodi. Se lo script la cambia, i testi come «Punteggio: {score}» e i nodi lo vedono subito. La parola `local` crea una variabile che esiste solo nello script."),
 ('code', 'variables'),
 ('p', "Se il nome contiene uno spazio o un accento, usa `get(\"my name\")` e `set(\"my name\", 5)`."),

 ('h2', "4. Gli oggetti", 'objets'),
 ('p', "`self` è l'oggetto del nodo. `object(\"Door\")` trova un oggetto dal suo nome, e `objects(\"enemy\")` dà tutti gli oggetti che hanno quel tag. Dopo un punto, leggi o cambi quello che vuoi: posizione, angolo, dimensione, visibile, testo…"),
 ('code', 'objets'),
 ('p', "Le posizioni e le dimensioni sono in **metri**, come nei nodi (100 pixel dell'immagine = 1 metro)."),

 ('h2', "5. Uno script breve, o uno script che dura", 'dure'),
 ('p', "Uno script normale fa il suo lavoro **in un colpo solo**, poi è finito. Per fare qualcosa **a ogni fotogramma** (girare, avanzare, sorvegliare), scrivi una funzione chiamata `update`. YopD la richiama di continuo; `dt` è il tempo passato dal fotogramma precedente."),
 ('code', 'update'),
 ('p', "Uno script che dura si ferma con il nodo **{N:Arrêter un script}**, con il comando `stop()` scritto nello script, quando il suo oggetto viene distrutto o quando cambia la scena."),

 ('h2', "6. Aspettare", 'attendre'),
 ('p', "`wait(1)` addormenta lo script per 1 secondo. Il gioco, intanto, continua. Poi lo script riprende dalla riga seguente: comodo per un conto alla rovescia o una piccola scenetta."),
 ('code', 'wait'),
 ('att', "`wait` non funziona dentro `update`, né in un nodo verde: YopD te lo dice con un avviso."),

 ('h2', "7. Joystick, dito e pulsanti", 'manette'),
 ('p', "Uno script legge il joystick con `joystick_x` e `joystick_y` (da −1 a 1), il dito con `touch_x`, `touch_y` e `touching`, il dispositivo inclinato con `tilt_x` e `tilt_y`. `button(\"jump\")` dice se un pulsante del gioco è premuto: `\"left\"`, `\"right\"`, `\"jump\"` o `\"action\"`."),
 ('code', 'manette'),
 ('tip', "Il joystick e i pulsanti appaiono da soli sullo schermo appena uno script li usa."),

 ('p', "Dalla versione di prova 219, uno script sa anche **quale oggetto è sotto il dito**: `self.touched` dice se il dito è sull'oggetto, `touched_object` dà l'oggetto toccato (o `nil` se non ce n'è nessuno) e `object_at(x, y)` dà l'oggetto che si trova in un certo punto. Le stesse parole funzionano nelle formule, e ci sono i nodi **{N:Si le doigt est sur l'objet}** e **{N:Objet sous le doigt}**. Dalla versione di prova 220, uno script avviato su un oggetto può avere anche una funzione `on_tap()`: viene eseguita una sola volta, nel momento in cui il dito si posa su quell'oggetto."),
 ('code', 'doigt'),

 ('h2', "8. Telecamera, salto, spinta", 'camera'),
 ('p', "Con `camera(self)` la telecamera segue l'oggetto, `camera(0, 0)` la mette in un punto, `camera()` la lascia ferma. `zoom` e `shake` regolano lo zoom e fanno tremare lo schermo. `self:jump(2)` fa saltare l'oggetto e `self:push(90, 5)` lo spinge (angolo, forza): fanno esattamente quello che fanno i nodi con lo stesso nome."),
 ('code', 'camera'),

 ('h2', "9. Uno script diventa un nodo", 'noeud'),
 ('p', "Se uno script inizia con un'**intestazione**, appare da solo nel menu «+» dei nodi, in turchese. Un principiante può allora usarlo come qualsiasi altro nodo, senza mai vedere il testo."),
 ('code', 'noeud'),
 ('ul', [
  "`-- node: Heal hero`: il nome del nodo.",
  "`-- input: amount = 10`: un **campo** sulla scheda, con il suo valore iniziale. Nello script è una variabile con quel nome. Quattro campi al massimo (due prima della versione di prova 220).",
  "`-- outputs: healed, already_full`: due **uscite** con un nome. Lo script sceglie con `return \"healed\"`. Due uscite al massimo, oltre a «{N:ensuite}».",
 ]),
 ('tip', "I nomi li scegli tu, in qualsiasi lingua: solo i comandi (`return`, `wait`, `show`…) restano come sono. Usa lo stesso nome dappertutto; il più semplice è senza spazi né accenti."),
 ('p', "Uno script può anche **dare un valore** a un nodo verde. Metti il nodo verde **{N:Valeur d'un script}** e scegli lo script: il suo valore è quello che lo script restituisce con `return`."),
 ('code', 'vert'),
 ('att', "Il nodo verde **rilegge lo script dall'inizio** ogni volta che gli si chiede il valore, tutto in una volta: lì `update` non viene chiamata e le variabili `local` ripartono da zero. Non vede nemmeno le variabili di uno script avviato con {N:Lancer un script}: ogni avvio ha le sue. Per dare ai nodi un valore calcolato in `update`, mettilo in una variabile del gioco o della scena (creata nella finestra {N:Variables}): i nodi la leggono direttamente."),
 ('code', 'partager'),

 ('h2', "10. Quando non funziona", 'erreurs'),
 ('ul', [
  "Un errore di scrittura non rompe mai il gioco: un avviso dice **quale script**, **quale riga** e perché, poi il gioco continua.",
  "Uno script che gira all'infinito viene fermato da YopD stesso.",
  "`print(n)` scrive un valore nel registro della finestra {N:Variables}, durante il gioco: comodo per capire che cosa succede.",
  "Uno script non può toccare né i file né il telefono: comanda solo il gioco.",
 ]),

 ('h2', "11. Un esempio completo", 'exemple'),
 ('p', "Nella pagina iniziale di YopD, scheda **{N:Exemples}**, apri **Pioggia di fiori (script)**: un piccolo gioco completo fatto con 3 nodi e 2 script spiegati riga per riga. Apri la cartella {N:Scripts} degli {N:Assets} per leggerli, poi cambia un numero per vedere che effetto fa."),

 ('h2', "Tutti i comandi", 'ordres'),
 ('ordres',),
]
ORDRES = {
 'bases': "Le basi", 'jeu': "Il gioco", 'objets': "Gli oggetti", 'camera': "La telecamera",
 'o_note': "Una nota per te: YopD non la legge", 'o_local': "Una variabile solo dello script", 'o_var': "Una variabile del gioco o della scena",
 'o_get': "Lo stesso, con il suo nome (spazi, accenti)", 'o_if': "Se… altrimenti", 'o_for': "Ripeti 10 volte", 'o_tap': "Quando si tocca l'oggetto (versione di prova 220)", 'o_update': "A ogni fotogramma",
 'o_wait': "Aspetta 1,5 secondi, poi continua", 'o_stop': "Ferma questo script", 'o_random': "Un numero a caso da 1 a 6",
 'o_time': "Secondi di gioco", 'o_calc': "Una formula di YopD", 'o_joy': "Il joystick, da −1 a 1", 'o_touch': "Dov'è il dito; è appoggiato?", 'o_touched_object': "L'oggetto sotto il dito; l'oggetto in questo punto (versione di prova 219)",
 'o_tilt': "Il dispositivo inclinato", 'o_button': "Questo pulsante del gioco è premuto?",
 'o_message': "Un avviso per 2 secondi", 'o_show': "Un testo grande; cancellarlo", 'o_print': "Scrivi nel registro",
 'o_sound': "Riproduci un suono (il suo nome, o da 1 a 4)", 'o_music': "Riproduci una musica; fermala", 'o_scene': "Vai a una scena",
 'o_call': "Fa partire l'evento «{N:Quand on appelle}»", 'o_run': "Avvia uno dei «miei nodi»",
 'o_self': "L'oggetto scelto nel nodo", 'o_other': "L'altro oggetto, dopo un contatto", 'o_object': "Un oggetto dal suo nome",
 'o_objects': "Tutti gli oggetti di un tag; tutti gli oggetti", 'o_create': "Una copia dell'oggetto", 'o_pos': "La sua posizione",
 'o_taille': "La sua larghezza, la sua altezza", 'o_size': "La sua scala (1 = normale), il suo angolo", 'o_opacity': "La sua opacità (da 0 a 100); visibile o no",
 'o_text': "Il suo testo, il suo tag, il suo nome", 'o_life': "La sua vita; una variabile dell'oggetto", 'o_speed': "La sua velocità",
 'o_touches': "Questi due oggetti si toccano?", 'o_touched': "Il dito è sopra? (versione di prova 219)", 'o_push': "Spingi (angolo, forza); salta", 'o_destroy': "Distruggilo; esiste ancora?",
 'o_camera': "La telecamera segue l'oggetto; si mette in un punto; resta ferma", 'o_camxy': "Dov'è la telecamera", 'o_zoom': "Zoom; tremolio (secondi)",
}
