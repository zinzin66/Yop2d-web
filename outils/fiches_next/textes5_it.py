# Glossario e soluzione dei problemi di Yop2D Next : italiano (stesse chiavi di F5["en"] in textes5.py).
F5 = dict(
 glo_t="Le parole di Yop2D (glossario) | Yop2D",
 glo_d="Tag, variabile, scena, HUD, nodo, evento… Tutte le parole di Yop2D spiegate in modo semplice, con un esempio.",
 glo_h1="Le parole di Yop2D",
 glo_c=["Le parole di Yop2D", "Tag, variabile, scena, HUD… spiegati in modo semplice."],
 glo_i="Una parola ti blocca? Ecco le parole che incontri in Yop2D, spiegate in due righe, con un esempio.",
 glo_h_jeu="Il tuo gioco", glo_h_obj="Gli oggetti", glo_h_noe="I nodi", glo_h_fin="Condividere il tuo gioco",
 jeu=[
  "**Progetto**: il tuo gioco intero (le sue scene, immagini, suoni e nodi). Lo ritrovi in «I miei progetti».",
  "**{N:Scène}**: una schermata del tuo gioco. Esempio: un menu, il livello 1, il livello 2, una schermata «Hai perso».",
  "**{N:Scène de départ du jeu}**: la scena che si apre all'avvio del gioco. Ha una ★ nella lista delle scene.",
  "**HUD**: una scena posata **sopra** il gioco, per ciò che resta sempre sullo schermo: punteggio, vite, pulsanti. Si apre con **{N:ouvrir_hud}**.",
  "**Coordinate x e y**: il posto di un oggetto. **x** va da sinistra a destra, **y** dall'alto in basso (y più grande = più in basso).",
 ],
 obj=[
  "**{N:Objet}**: tutto ciò che metti in una scena: un'immagine, un testo, un pulsante, un joystick, una forma…",
  "**{N:Inspecteur}**: il pannello che mostra le impostazioni dell'oggetto selezionato: nome, dimensione, colore, immagine, tag…",
  "**Comportamento**: il modo in cui un oggetto si muove da solo, scelto in **{N:comp_bouton}**. Esempio: **{N:comp_plateforme}**, **{N:comp_sol}**, **{N:comp_patrouille}**.",
  "**Tag**: una famiglia di oggetti. Tutte le monete hanno il tag **piece**: un solo nodo funziona per tutte. Riga **{N:Tag (famille d'objets)}** dell'Ispettore.",
  "**Animazione**: una serie di immagini che dà vita a un oggetto (camminata, salto…). I personaggi della **{N:Bibliothèque}** arrivano con le loro animazioni.",
  "**{N:Bibliothèque}**: le immagini, i suoni e le musiche già pronti di Yop2D, liberi da usare nei tuoi giochi.",
  "**Modello e copia**: un oggetto nascosto che fa da modello; il gioco ne crea delle **copie** durante la partita (colpi, nemici che appaiono…).",
  "**Prefab**: un oggetto già pronto (con le sue immagini e i suoi nodi) che aggiungi al tuo progetto, come un pulsante animato o una barra della vita.",
 ],
 noe=[
  "**{N:Blueprint}**: la schermata dove colleghi i nodi. È il «cervello» della scena.",
  "**Nodo**: un blocco che fa una sola cosa: «{N:jouer_son}», «{N:detruire_objet}», «{N:ajouter_variable}»…",
  "**Evento**: il nodo che **avvia** una catena: «{N:NoeudEventStart}», «{N:NoeudEventClicObjet}», «{N:tag}», «{N:img}»…",
  "**Filo (collegare)**: la linea tra due nodi. L'uscita di un nodo va all'entrata del successivo: vengono eseguiti in quest'ordine.",
  "**Uscita**: un nodo può avere più uscite. Esempio: «{N:si_variable}» ha **{N:si_variable>port_vrai}** e **{N:si_variable>port_faux}**.",
  "**{N:Variable}**: una scatola che conserva un numero o un testo: il punteggio, le vite, i soldi. Cambia con «{N:ajouter_variable}» o «{N:modifier_variable}».",
  "**Formula**: un valore calcolato, che inizia con **=**. Esempio: `=score` scrive il valore della variabile score, `=score + 1` aggiunge 1.",
  "**{N:L'objet impliqué (l'objet touché)}**: l'oggetto che ha appena fatto partire l'evento. Esempio: la moneta che l'eroe ha appena toccato.",
 ],
 fin=[
  "**APK**: il file di un'app Android. Il tuo gioco diventa una vera app da installare (vedi [Creare l'APK](guide:faire-apk)).",
  "**Gioco web (HTML)**: il tuo gioco in un solo file che si gioca nel browser (vedi [Un gioco web da condividere](guide:faire-jeu-web)).",
 ],
 glo_tip="Cerchi come fare qualcosa? Le [ricette «Come faccio a…?»](comment-faire.html) danno i passaggi, uno alla volta.",
 dep_t="Il mio gioco non funziona: le soluzioni | Yop2D",
 dep_d="Non succede niente, il contatto non funziona, la variabile non torna a zero… I problemi più frequenti in Yop2D e come risolverli.",
 dep_h1="Il mio gioco non funziona: le soluzioni",
 dep_c=["Il mio gioco non funziona", "I problemi più frequenti e come risolverli."],
 dep_i="I problemi che i principianti incontrano più spesso, e come risolverli. Cerca quello che somiglia al tuo.",
 pb=[
  ["Non succede niente quando gioco", [
   "Ogni catena di nodi deve **iniziare con un evento** («{N:NoeudEventStart}», «{N:NoeudEventClicObjet}»…). Un nodo da solo, collegato a niente, non fa niente.",
   "Controlla di essere nel **{N:Blueprint} della scena giusta**: ogni scena ha il suo.",
   "Controlla i **fili**: l'uscita del nodo precedente deve andare all'entrata del successivo.",
  ]],
  ["Il contatto tra due oggetti non funziona", [
   "Il tag deve essere scritto **esattamente uguale** nell'Ispettore e in «{N:tag}»: nessuna maiuscola in più, nessuno spazio, nessun accento diverso.",
   "Più tag per un oggetto? Separali con una **virgola**: `ennemi, danger`.",
   "Il contatto scatta solo **all'inizio** del contatto: se i due oggetti si toccano già all'avvio, non succede niente.",
  ]],
  ["Il testo mostra «score» invece del numero", [
   "Scrivi **`=score`** con il segno **=** davanti: senza, Yop2D scrive la parola così com'è.",
  ]],
  ["La variabile non torna a zero quando ricomincio", [
   "«{N:recommencer_scene}» rimette a posto gli oggetti, ma **non le variabili del gioco**.",
   "Subito prima, aggiungi «{N:modifier_variable}» per riportare la variabile al suo valore di partenza (vedi [Una barra della vita](guide:faire-barre-vie)).",
  ]],
  ["I pulsanti non rispondono più durante la pausa", [
   "Durante la pausa, la scena del gioco non reagisce più. I pulsanti devono essere in un **HUD**, una scena posata sopra il gioco (vedi [Un menu di pausa](guide:faire-pause)).",
  ]],
  ["Il mio personaggio cade attraverso il suolo", [
   "Il suolo deve avere il comportamento **{N:comp_sol}** (in **{N:comp_bouton}**).",
   "Il personaggio deve avere un comportamento che conosce il suolo: **{N:comp_plateforme}**.",
  ]],
  ["Il mio personaggio non si muove con il joystick", [
   "Nella scena deve esserci un oggetto **{N:fa_joystick}** (**{N:Ajouter}** → **{N:Interactifs}** → **{N:fa_joystick}**).",
   "Il personaggio deve avere il comportamento **{N:comp_plateforme}** o **{N:comp_dessus}**, con la riga **{N:comp_commandes}** su **{N:comp_joystick}**.",
  ]],
  ["Le mie copie non appaiono", [
   "In «{N:generer_clone}», l'**{N:Objet}** è dove appare la copia, e l'**{N:Objet B}** è il modello da copiare.",
   "Il modello può essere nascosto (**{N:Visible en jeu}** non spuntato): le copie sono visibili.",
  ]],
  ["Il mio gioco parte dalla scena sbagliata", [
   "Tocca di nuovo la scena giusta nella lista, poi **{N:Scène de départ du jeu}**: accanto appare una ★.",
  ]],
  ["Il gioco rallenta o un'azione si ripete senza fine", [
   "«{N:img}» viene eseguito circa 60 volte al secondo: non metterci un nodo che crea oggetti o che riproduce un suono.",
   "Per fare qualcosa ogni tanto, usa piuttosto «{N:repeter}» (vedi [Un timer](guide:faire-minuteur)).",
  ]],
 ],
 dep_ia="Non lo trovi? Descrivi il tuo problema a un'IA con la guida [Farsi aiutare da un'IA](guide:aide-ia), oppure fai la tua domanda su Discord.",
 dep_glo="Una parola che non capisci? Guarda [Le parole di Yop2D](guide:glossaire).",
)
