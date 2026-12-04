T = {
 "titre_page": "Domande sul Blueprint e sui nodi | Yop2D Next",
 "description": "Aggiungere e collegare nodi, mettere in ordine, copiare in un'altra scena, scrivere una formula, ripetere, creare un tuo nodo: il Blueprint di Yop2D Next spiegato.",
 "h1": "Domande sul Blueprint e sui nodi",
 "carte": ["Il Blueprint e i nodi", "Aggiungere, collegare, ordinare, formule, ripetere, i miei nodi…"],
 "blocs": [
  ["p", "Il **{N:Blueprint}** è lo schermo dove metti i nodi che danno vita al tuo gioco. Ecco le risposte alle domande più frequenti. I nomi in **grassetto** sono quelli che vedi sullo schermo."],
  ["tip", "Una parola che non capisci? Guarda [Le parole di Yop2D](guide:glossaire)."],

  ["h2", "Come aggiungo un nodo?", "ajouter-noeud"],
  ["bloc", [["ul", [
   "Nel **{N:Blueprint}**, tocca la **freccia in alto a sinistra**: si apre la lista **{N:NŒUDS}**.",
   "Scrivi una parola semplice in **{N:Rechercher un nœud…}** (salto, suono, vita…), oppure apri una categoria. I nodi che hai usato per ultimi sono in **{N:RÉCENTS}**.",
   "Tocca il nodo: appare in mezzo allo schermo e si apre la sua finestra delle impostazioni (se ne ha).",
   "Un altro modo: trascina il dito dal cerchio di uscita di un nodo e lascialo in un posto vuoto. Si apre la lista **{N:Et ensuite ?}**: il nodo che scegli viene messo **e già collegato**."]]]],

  ["h2", "Come collego due nodi (e taglio un filo)?", "relier-noeuds"],
  ["bloc", [["ul", [
   "Trascina il dito dal **cerchio di destra** di un nodo (la sua uscita) fino al cerchio **{N:Entrer}** a sinistra del nodo dopo. Appare un filo: il 2º nodo partirà dopo il 1º.",
   "Un'uscita ha **un solo filo**: se la colleghi da un'altra parte, il vecchio filo sparisce. Per fare più cose, metti i nodi uno dopo l'altro, oppure usa **{N:Séquence}**.",
   "Per tagliare un filo: tira la sua punta fuori dal cerchio **{N:Entrer}** dove è collegato e lasciala in un posto vuoto. Compare il messaggio **{N:Fil coupé}**.",
   "Un nodo che nessun filo collega a un evento (come **{N:Au démarrage}**) non parte mai."]]]],

  ["h2", "Perché alcuni nodi sono in \"{N:Nœuds 3D seulement}\"?", "noeuds-3d"],
  ["bloc", [["ul", [
   "Questi nodi (**{N:Caméra 3D}**, **{N:Mouvements 3D}**, **{N:Physique 3D}**…) sono fatti per le **scene 3D**. In una scena 2D non servono.",
   "In una scena 2D, questa parte è **chiusa in fondo** alla lista, così non ti dà fastidio. Toccala per aprirla.",
   "In una scena 3D, è **aperta in cima** alla lista. Gli altri nodi (**{N:NŒUDS 2D ET 3D}**) funzionano anche in 3D."]]]],

  ["h2", "Come metto in ordine un Blueprint pasticciato?", "ranger-blueprint"],
  ["bloc", [["ul", [
   "Tocca **{N:Ranger}** nella barra in alto: ogni evento e quello che lo segue vengono allineati, da sinistra a destra.",
   "Il risultato non ti piace? **{N:Annuler|geste}** rimette i nodi com'erano.",
   "**{N:Tout voir}** mostra tutti i nodi insieme. Per raggruppare dei nodi sotto un titolo: **{N:Cadre}** (guarda la domanda sul post-it più sotto)."]]]],

  ["h2", "Come copio dei nodi in un'altra scena?", "copier-autre-scene"],
  ["bloc", [["ol", [
   "Tocca **{N:Choisir}**, poi i nodi da copiare (oppure trascina il dito in un posto vuoto per disegnare un riquadro intorno a loro).",
   "Tocca **{N:Copier}**, poi **{N:Terminé}**.",
   "Cambia scena con il pulsante che mostra il **nome della scena** (▾), in alto nel **{N:Blueprint}**.",
   "Tocca **{N:Coller}**: trascina i nodi al loro posto, poi **{N:Terminé}**. Funziona anche in un altro progetto.",
   "Controlla l'oggetto scelto in **{N:①  Sur quoi ?}**: forse la nuova scena non ha un oggetto con lo stesso nome."]]]],

  ["h2", "A cosa serve un post-it nel Blueprint?", "post-it"],
  ["bloc", [["ul", [
   "Un **{N:Post-it}** è una nota per te (\"qui il giocatore perde una vita\"). Non cambia **niente** nel gioco.",
   "Tocca **{N:Post-it}** nella barra in alto, scrivi un **{N:Titre}** e un **{N:Texte}**, scegli un **{N:Couleur}**. Toccalo più tardi per cambiarlo; **{N:Retirer}** lo cancella.",
   "Il piccolo pulsante **–** lo chiude in una piccola icona \"i\".",
   "**{N:Cadre}** disegna un riquadro intorno a dei nodi, con un titolo e una spiegazione (pulsante **?**). Se sposti la cornice, si spostano anche i nodi dentro."]]]],

  ["h2", "Come scrivo una formula (=score + 1)?", "formule"],
  ["bloc", [["ul", [
   "In un'impostazione, comincia con **=**: `=score + 1` dà il valore della variabile score, più 1. Senza **=**, un'impostazione di testo mostra esattamente quello che hai scritto, parola per parola.",
   "Esempi che funzionano: `=random(1, 6)` (un numero da 1 a 6, 6 compreso), `=player.x + 50` (la posizione dell'oggetto player, più 50), `=\"Score : \" + score`, `=distance(player, boss)`.",
   "Su uno schermo abbastanza largo (tablet), la colonna **{N:VALEURS À INSÉRER}** è a sinistra della finestra delle impostazioni: tocca un campo, poi un valore (**{N:Le hasard (1 à 6)}**, una variabile, la posizione di un oggetto). Viene aggiunto alla formula, senza scrivere niente.",
   "In **{N:Condition}** non serve **=**: scrivi `score >= 10`. Per scegliere tra i diversi nodi di verifica, guarda [Che differenza c'è tra…?](guide:differences)."]]]],

  ["h2", "Cosa sono i nodi verdi e i fili verdi?", "fils-verts"],
  ["bloc", [["ul", [
   "Un nodo verde (categoria **{N:Valeurs (fils verts)}**) da solo non fa niente: **calcola un numero** durante il gioco (**{N:Nombre au hasard}**, **{N:Valeur d'un objet}**, **{N:Calcul}**, **{N:Distance entre 2 objets}**…).",
   "Il suo filo verde sostituisce un'impostazione di un altro nodo: per esempio, la velocità viene da **{N:Nombre au hasard}**.",
   "Per aggiungerne uno: nella finestra delle impostazioni, tocca **{N:Brancher une valeur}** vicino all'impostazione, poi scegli il nodo verde. Oppure trascina il rombo ◆ di un nodo verde su un nodo: **{N:Brancher sur quel réglage ?}**.",
   "Per toglierlo: **{N:Débrancher}** (✕). Spesso una formula fa la stessa cosa più in fretta: guarda la domanda sulle formule."]]]],

  ["h2", "Come faccio qualcosa ogni 2 secondi?", "toutes-les-2-secondes"],
  ["bloc", [["ol", [
   "Collega **{N:Au démarrage}** → **{N:Répéter}**.",
   "Regola **{N:Répéter}**: 2 secondi tra una volta e l'altra, e il numero di volte (0 = senza fine). Dagli un nome (per esempio \"pioggia\") se vuoi fermarlo più tardi.",
   "Collega la sua uscita in mezzo (\"Ogni volta\") alla tua azione: **{N:Créer un objet}**, **{N:Jouer un son}**…",
   "Per fermarlo: **{N:Arrêter un minuteur}** con lo stesso nome (vuoto = tutti i timer).",
   "Non metterlo sotto **{N:À chaque image}**. Per fare qualcosa **una volta sola** dopo un po': **{N:Attendre}**. Esempio completo: [Nemici che appaiono](guide:faire-apparitions)."]]]],

  ["h2", "A cosa serve il nodo \"{N:Séquence}\"?", "sequence"],
  ["bloc", [["ul", [
   "Fa partire le sue uscite **1, 2, 3, 4** una dopo l'altra, da un solo evento.",
   "Esempio: **{N:Au démarrage}** → **{N:Séquence}**: 1 = metti il giocatore, 2 = fai partire la musica, 3 = mostra il punteggio.",
   "Comodo perché un'uscita ha un solo filo: **{N:Séquence}** ti dà 4 punti di partenza ordinati. Un'uscita senza filo viene saltata.",
   "Attenzione: un **{N:Attendre}** nel ramo 1 non fa aspettare il ramo 2. Per aspettare, metti i nodi uno dopo l'altro."]]]],

  ["h2", "A cosa serve il nodo \"{N:Selon la valeur}\"?", "selon-la-valeur"],
  ["bloc", [["ul", [
   "Sceglie **un'uscita** in base a un valore, invece di mettere tante verifiche una sopra l'altra.",
   "Scrivi il valore da verificare (per esempio `=bonus`, una variabile) e fino a 6 casi (1, 2, 3… o parole: spada, arco).",
   "Il nodo segue l'uscita del primo caso che va bene: 1 = spada, 2 = arco, 3 = bacchetta. Se nessun caso va bene, segue **{N:Aucun}**.",
   "Dopo, continua dalla sua ultima uscita (\"Poi\"), qualunque sia il caso."]]]],

  ["h2", "A cosa serve \"{N:Pas plus d'une fois toutes les…}\" (impedire che qualcosa si ripeta troppo in fretta)?", "cooldown"],
  ["bloc", [["ul", [
   "Lascia passare un'azione **al massimo una volta** per ogni attesa, in secondi. Perfetto per uno sparo o un salto che non si può ripetere a raffica.",
   "Esempio: **{N:Au clic sur un objet}** (pulsante di fuoco) → **{N:Pas plus d'une fois toutes les…}** 0.5 → uscita **{N:Prêt}** → **{N:Tirer un objet}**.",
   "Troppo presto? Il nodo segue l'altra uscita (\"Non ancora\"): lasciala vuota, oppure fai suonare un piccolo suono.",
   "Se scegli un oggetto in **{N:①  Sur quoi ?}**, ogni oggetto ha la sua attesa (ogni nemico spara al suo ritmo). Guarda anche [Sparare un proiettile](guide:faire-tirer)."]]]],

  ["h2", "Come faccio \"per ogni nemico…\"?", "pour-chaque-ennemi"],
  ["bloc", [["ul", [
   "Il modo più facile: tanti nodi accettano **{N:Tags (tous les objets de ce tag)}** in **{N:①  Sur quoi ?}**. Allora il nodo agisce su **tutti** i nemici insieme.",
   "Per occuparti dei nemici **uno alla volta** (verificarli, contarli): **{N:Pour chaque objet (d'un tag)}**. Scrivi il tag (nemico).",
   "La sua uscita **{N:Pour chacun}** parte una volta per ogni nemico. Ogni volta, quel nemico diventa **{N:L'objet impliqué (l'objet touché)}**: sceglilo in **{N:①  Sur quoi ?}** dei nodi dopo. Esempio di verifica: **{N:Condition}** `implique.x > 500`.",
   "Quando sono passati tutti, segue **{N:Fini}**. Guarda anche [Spostare più oggetti in una volta](guide:faire-plusieurs-objets)."]]]],

  ["h2", "Come mando un \"messaggio\" per far partire gli stessi nodi da più posti?", "message-evenement"],
  ["bloc", [["ul", [
   "In Yop2D, gli oggetti non hanno ognuno i propri nodi: ogni scena ha **un solo Blueprint** per tutti i suoi oggetti.",
   "Metti un evento **{N:Quand un événement est appelé}** e dagli un nome (perso). Metti sotto i nodi da far partire.",
   "In qualsiasi punto dello stesso **{N:Blueprint}**, **{N:Appeler un événement}** con lo stesso nome fa partire questi nodi. Anche i prefab messi nella scena lo sentono.",
   "Tra la scena e l'HUD (due Blueprint): cambia una variabile del gioco, e prendila con **{N:Quand une variable change}**. Per dei nodi da usare in **tutte** le scene: guarda la domanda dopo."]]]],

  ["h2", "Come creo un mio nodo?", "mon-noeud"],
  ["bloc", [["ol", [
   "Nel **{N:Blueprint}**, tocca il pulsante che mostra il **nome della scena** (▾), poi **{N:Créer mon nœud…}** e dagli un nome (PerdiVita). Si trova anche nel pannello **{N:RESSOURCES}** dell'editor, parte **{N:MES NŒUDS}**.",
   "Si apre un nuovo Blueprint, con **{N:Au démarrage}**: è lì che comincia il tuo nodo. Metti sotto i nodi da far partire.",
   "Se vuoi: **{N:Réglages de mon nœud}** → **{N:Ajouter une entrée}** (per esempio \"points\"). Nel tuo nodo, scrivi `=points`.",
   "Torna alla tua scena (stesso pulsante ▾). Usa **{N:Lancer un de mes nœuds}** e scegli il tuo nodo: funziona in tutte le scene del progetto."]]]],

  ["tip", "Tutti i nodi, uno per uno: nel **{N:Blueprint}**, pulsante **{N:Aide}** → **{N:Tous les nœuds expliqués}**. Un nodo che non fa niente? Guarda [Il mio gioco non funziona](guide:depannage)."]
 ]
}
