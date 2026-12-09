T = {
 "titre_page": "Domande su effetti, luci e telecamera | Yop2D Next",
 "description": "Fumo, pioggia, flash, filtro retrò, giorno e notte, scie, zoom, una telecamera che resta nel livello o scorre col dito: gli effetti di Yop2D Next spiegati.",
 "h1": "Domande su effetti, luci e telecamera",
 "carte": ["Effetti, luci e telecamera", "Fumo, pioggia, flash, filtri, zoom, telecamera…"],
 "blocs": [
  ["p", "Fumo, pioggia, fulmini, filtri, luce del giorno e telecamera: ecco come fare ogni effetto in Yop2D Next. I nomi in **grassetto** sono quelli che vedi sullo schermo."],
  ["tip", "Una parola che non capisci? Guarda [Le parole di Yop2D](guide:glossaire)."],
  ["h2", "Come aggiungo fumo, scintille o fuoco?", "particules-fumee"],
  ["bloc", [["ul", [
    "**Un effetto che dura** (un camino che fuma, un fuoco da campo): pulsante **{N:Ajouter}** → **{N:Effets}** → **{N:Particules}**. Nell'Ispettore, tocca la riga **{N:Effet}** e scegli **{N:Fumée}**, **{N:Étincelles}**, **{N:Feu}**… L'oggetto continua a mandarle fuori durante il gioco.",
    "Per accenderlo o spegnerlo durante il gioco: nodo **{N:Allumer / éteindre les particules}**. Per mandarne tante in una volta: **{N:Salve de particules}**.",
    "**Un effetto di un momento** su qualsiasi oggetto (un'esplosione, scintille quando tocchi): nodo **{N:Effet de particules}**, con il modello che vuoi. Guarda [Un'esplosione](guide:faire-explosion)."]]]],
  ["h2", "Come faccio piovere o nevicare su tutto lo schermo?", "pluie-neige"],
  ["bloc", [["ul", [
    "Nodo **{N:Ambiance (pluie, neige, nuit…)}**, per esempio dopo **{N:Au démarrage}**. Impostazione **Ciò che cade o vola**: pioggia, temporale (con i fulmini), neve, petali, foglie, lucciole, bolle, nebbia…",
    "Lo stesso nodo può anche cambiare la **Luce** (notte, tramonto, sogno…) e far suonare i suoni giusti (pioggia, vento, tuoni).",
    "L'atmosfera resta fino al prossimo nodo **{N:Ambiance (pluie, neige, nuit…)}**. Per toglierla: scegli \"nessuna (fermare)\"."]]]],
  ["h2", "Come faccio un flash quando l'eroe viene colpito?", "flash-touche"],
  ["bloc", [["ul", [
    "Nodo **{N:Flash de l'écran}**: tutto lo schermo diventa di un colore (bianco, rosso…) e poi sparisce da solo. Regola il colore e la durata in secondi (0.3 = un flash veloce).",
    "Esempio: **{N:Quand un objet touche un tag}** (l'eroe tocca un nemico) → **{N:Flash de l'écran}** in rosso.",
    "Per un effetto ancora più forte: **{N:Clignoter}** sull'eroe, oppure **{N:Tremblement de la caméra}** (guarda [Far tremare lo schermo](guide:faire-trembler))."]]]],
  ["h2", "Come metto un filtro (retrò, bianco e nero…) sul gioco?", "filtre-ecran"],
  ["bloc", [["ul", [
    "Nodo **{N:Filtre d'écran}**: 32 \"stili\" per tutto il gioco, per esempio bianco e nero, seppia, vecchio film, VHS retrò, Game Boy, sott'acqua, incubo, torcia…",
    "**Durata** 0 = il filtro resta finché non lo fermi. Puoi anche tenerlo nella scena dopo.",
    "Per toglierlo piano piano: nodo **{N:Arrêter le filtre}**."]]]],
  ["h2", "Come faccio un ciclo di giorno e notte?", "jour-nuit"],
  ["bloc", [["ul", [
    "Nodo **{N:Cycle jour et nuit}** dopo **{N:Au démarrage}**: il gioco passa da solo dal giorno alla sera, alla notte, all'alba, e poi di nuovo al giorno.",
    "Scegli quanto dura un giorno intero in secondi (da 60 a 120 va bene), il momento di partenza, e se il ciclo si ripete per sempre. Durata 0 = ferma il ciclo.",
    "Aggiungi delle lampade con **{N:Source de lumière (torche, lanterne…)}**; metti **Accensione** su \"Solo quando fa buio\": si accendono da sole di notte. Guarda anche [La notte e una lampada](guide:faire-nuit-lampe)."]]]],
  ["h2", "Come faccio una scia dietro un oggetto?", "trainee"],
  ["bloc", [["ul", [
    "Nodo **{N:Traînée derrière l'objet}** sull'oggetto: lascia delle particelle dietro di sé quando si muove (modello **{N:Traînée}**, **{N:Feu}**, **{N:Étincelles}**…), con il colore e la dimensione che vuoi.",
    "Mettilo sul modello di un proiettile: ogni proiettile avrà la sua scia.",
    "Per toglierla: lo stesso nodo con il modello \"Nessuno\"."]]]],
  ["h2", "Come impedisco alla telecamera di uscire dal livello?", "limites-camera"],
  ["bloc", [["ul", [
    "Nodo **{N:Limites de la caméra}**, subito dopo **{N:Fixer la caméra}**: la telecamera segue l'eroe ma non mostra mai lo spazio vuoto oltre i bordi.",
    "Scrivi i bordi del tuo livello in pixel: **X minimo** 0 (il bordo sinistro), **X massimo** = la larghezza del livello (uno schermo orizzontale è largo 1920 pixel: un livello di 3 schermi = 5760), poi **Y minimo** e **Y massimo** allo stesso modo.",
    "Tutto a 0 = niente più limiti. Guarda [Una telecamera che segue l'eroe](guide:faire-camera)."]]]],
  ["h2", "Come avvicino o allontano la vista durante il gioco?", "zoomer"],
  ["bloc", [["ul", [
    "Nodo **{N:Zoomer l'écran}**: **Zoom** 150 = una volta e mezza più grande, 100 = di nuovo normale. Lo zoom è dolce, nella durata che scegli.",
    "**Vedere più scena (allontanare)**: scrivi uno **Zoom** più piccolo di 100. 50 = si vede il doppio della scena; il minimo è 30. Non scrivere un numero negativo (-50): non fa niente. Funziona anche quando la camera segue l'eroe con **{N:Fixer la caméra}**.",
    "Impostazione **Verso**: il centro, il viso, la sinistra, la destra, l'alto o il basso.",
    "I pulsanti e i testi dell'HUD non diventano più grandi."]]]],
  ["h2", "Come faccio scorrere la telecamera col dito, come su una mappa?", "camera-doigt"],
  ["bloc", [["ul", [
    "Prima **{N:Limites de la caméra}** (la grandezza della tua mappa), poi **{N:Faire défiler la caméra au doigt}**: facendo scorrere un dito sulla scena, il giocatore sposta la telecamera.",
    "Un tocco semplice resta un tocco: puoi ancora toccare una torre o un pulsante. I pulsanti dell'HUD non scorrono mai.",
    "Puoi scegliere di scorrere solo di lato, o solo su e giù. Il dito sostituisce **{N:Fixer la caméra}**."]]]],
  ["h2", "A cosa serve \"{N:Douceur de la caméra}\"?", "elasticite-camera"],
  ["bloc", [["ul", [
    "Il nodo **{N:Douceur de la caméra}** regola quanto in fretta la telecamera raggiunge l'oggetto che segue (con **{N:Fixer la caméra}**).",
    "**Velocità di inseguimento**: 1 = la telecamera è incollata all'eroe; 0.1 = segue dolcemente, un po' indietro (è l'impostazione di partenza); 0.03 = molto morbida.",
    "Usalo per un gioco più tranquillo da guardare, o al contrario per una telecamera che non lascia mai l'eroe."]]]],
  ["h2", "Come do una scossa elettrica a un oggetto?", "decharge-electrique"],
  ["bloc", [["ul", [
    "Nodo **{N:Électrocution}** sull'oggetto: dei fulmini crepitano intorno, lui lampeggia, trema e lancia scintille.",
    "Regola il colore dei fulmini, la durata in secondi (0 = senza fine, per una recinzione elettrica) e l'intensità da 1 a 3. Intensità 0 = ferma.",
    "Esempio: l'eroe tocca una trappola → **{N:Électrocution}** (1 secondo) → **{N:Attendre}** 1 secondo → **{N:Recommencer la scène}**."]]]],
  ["tip", "Tutti questi nodi sono nel **Blueprint**, categorie **{N:Particules et lumières}**, **{N:Caméra}** e **{N:Effets d'écran et transitions}**. Oppure scrivi una parola (pioggia, flash, zoom…) in **{N:Rechercher un nœud…}**. Per passare da una scena all'altra con un effetto: [Una transizione tra due scene](guide:faire-transition)."]
 ]
}
