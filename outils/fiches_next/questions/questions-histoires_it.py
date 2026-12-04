T = {
 "titre_page": "Domande su storie e dialoghi | Yop2D Next",
 "description": "Personaggi, frasi, scelte, sfondi, più finali, stile dei fumetti, SMS, lingue, amicizia e obiettivi: le storie a scelte in Yop2D Next, spiegate in modo semplice.",
 "h1": "Domande su storie e dialoghi",
 "carte": ["Storie e dialoghi", "Personaggi, scelte, finali, testi, amicizia…"],
 "blocs": [
  ["p", "Vuoi raccontare una storia dove il giocatore fa delle scelte (una \"visual novel\")? Ecco le risposte alle domande più frequenti. I nomi in **grassetto** sono quelli che vedi sullo schermo."],
  ["tip", "Una parola che non capisci? Guarda [Le parole di Yop2D](guide:glossaire)."],
  ["h2", "Come creo i personaggi di una storia?", "creer-personnages"],
  ["bloc", [["ol", [
    "Pulsante **{N:Ajouter}** → **{N:Outils}** → **{N:Personnages d'histoire}**, poi **{N:Nouveau personnage}**.",
    "Prendi **Hana**, già pronta con le sue emozioni, oppure tocca **{N:Créer le mien}**: scrivi il nome, scegli il colore, la voce (piccoli bip) e la grandezza.",
    "Tocca **{N:Ajouter une émotion}**: un'immagine per ogni emozione (felice, triste, arrabbiato…). La prima si usa quando non è scelta nessuna emozione.",
    "Trucco: un'immagine \"happy_cligne\" (occhi chiusi) e un'immagine \"happy_parle\" (bocca aperta) fanno sbattere gli occhi e parlare il personaggio."]]]],
  ["h2", "Come faccio dire una frase a un personaggio?", "dire-phrase"],
  ["bloc", [["ul", [
    "Nodo **{N:Dire une phrase}**: scegli **Chi parla** (un personaggio, oppure **{N:Narrateur (personne ne parle)}**), l'**Emozione**, poi scrivi **La frase**.",
    "La frase si scrive lettera per lettera nel riquadro del dialogo; il giocatore tocca lo schermo per andare avanti (uscita **Poi**). Impostazione **Si continua**: la parte dopo può anche arrivare da sola dopo qualche secondo.",
    "Scrivi `{score}` nella frase per mostrare il valore della variabile \"score\". Passo per passo: [Far parlare un personaggio](guide:faire-parler)."]]]],
  ["h2", "Come do una scelta al giocatore?", "poser-choix"],
  ["bloc", [["ul", [
    "Nodo **{N:Poser un choix}**: una domanda (se vuoi) e da 2 a 4 risposte su grandi pulsanti.",
    "Ogni risposta ha la sua uscita (**Risposta 1**, **Risposta 2**…): collega una parte diversa della storia a ognuna, e la storia si divide come un albero.",
    "Una risposta può chiedere una condizione (altrimenti è grigia o nascosta), e un timer può limitare il tempo per rispondere. Passo per passo: [Una domanda con 2 risposte](guide:faire-question)."]]]],
  ["h2", "Come cambio lo sfondo della storia?", "changer-decor"],
  ["bloc", [["ul", [
    "Nodo **{N:Changer le décor}**: l'immagine scelta riempie tutto lo schermo, dietro i personaggi. Immagine vuota = niente più sfondo.",
    "Impostazione **Transizione**: dissolvenza, subito, cerchio, stella, sipario… Impostazione **Movimento lento dello sfondo**: uno zoom o uno spostamento molto lento, come in un film.",
    "L'immagine deve essere nel tuo progetto: pulsante **{N:Ajouter}** → **{N:Fichiers}** → **{N:Importer des images}** o **{N:Bibliothèque Yop2D Next}**."]]]],
  ["h2", "Come faccio più finali?", "plusieurs-fins"],
  ["bloc", [["ol", [
    "**{N:Au démarrage}** → **{N:Écran titre de l'histoire}** (il titolo e un'immagine). La tua prima frase si collega alla sua uscita **{N:Nouvelle partie}**.",
    "Alla fine di ogni ramo della storia, metti **{N:Terminer l'histoire}** e dai un nome a questo finale (\"Il finale felice\", \"Il finale triste\"…).",
    "Alla fine, il gioco torna da solo alla schermata del titolo. Il pulsante **{N:Fins et galerie}** mostra i finali già trovati (per esempio 1 / 3); gli altri restano nascosti.",
    "In più: la storia si salva da sola; il pulsante **{N:Continuer}** riprende la partita dove il giocatore l'ha lasciata."]]]],
  ["h2", "Come cambio l'aspetto dei fumetti dei dialoghi?", "style-dialogues"],
  ["bloc", [["ul", [
    "Pulsante **{N:Ajouter}** → **{N:Outils}** → **{N:Style des dialogues}**. Puoi aprirlo anche dalla lista **Chi parla** di un nodo: **{N:Style des dialogues…}**.",
    "Scegli uno stile già pronto: **{N:Romance}**, **{N:Moderne}**, **{N:Hologramme}**, **{N:Manga}**, **{N:Horreur}**, **{N:Médiéval}** o **{N:Pixel}**.",
    "Regola anche la **{N:Place de la boîte}** (**{N:En bas}**, **{N:En haut}**, su un lato o **{N:Grand récit}**), la velocità delle lettere, i piccoli bip della voce… poi tocca **{N:Valider}**.",
    "Più in basso nella stessa finestra: **{N:Mode SMS (téléphone)}** (dimensione, colori dei fumetti), **{N:Bandeau « Succès débloqué ! »}** (posto, durata, colore) e **{N:Écran titre de l'histoire}** (dimensione e colore del titolo)."]]]],
  ["h2", "Come faccio una conversazione che sembra fatta di SMS?", "conversation-sms"],
  ["bloc", [["ul", [
    "Nodo **{N:Mode SMS (conversation sur téléphone)}**: scegli \"Attivare gli SMS (conversazione)\" e la persona che ti scrive (il suo nome e la sua foto appaiono in alto sul telefono).",
    "Dopo, ogni **{N:Dire une phrase}** diventa una nuvoletta di SMS, e le risposte di **{N:Poser un choix}** si scelgono in fondo al telefono. Il **{N:Narrateur (personne ne parle)}** scrive una piccola didascalia in mezzo (\"Ieri sera, 22:14\").",
    "Per tornare al solito riquadro del dialogo: lo stesso nodo con \"Tornare alla finestra di dialogo\".",
    "L'aspetto del telefono (dimensione del testo, colori dei fumetti) si regola in **{N:Style des dialogues}**, parte **{N:Mode SMS (téléphone)}**."]]]],
  ["h2", "Come scrivo la mia storia in più lingue?", "histoire-langues"],
  ["bloc", [["ul", [
    "**Il modo più facile**: in **La frase**, aggiungi una riga per ogni lingua, con il suo codice tra parentesi quadre (`[en] Hello!`). Guarda [Un testo in più lingue](guide:faire-langues).",
    "**Per una storia lunga**: pulsante **{N:Ajouter}** → **{N:Outils}** → **{N:Textes et dialogues}**. Tocca **{N:Nouvelle phrase}**, dalle un nome e scrivila in ogni lingua (pulsante **{N:Langues}** per aggiungerne altre).",
    "Poi, in **{N:Dire une phrase}** o **{N:Poser un choix}**, tocca **{N:Prendre dans les textes du jeu}** e scegli la frase: **{N:La phrase suivra la langue du joueur}**."]]]],
  ["h2", "Come conto l'amicizia con un personaggio?", "amitie"],
  ["bloc", [["ul", [
    "Nodo **{N:Amitié (cœurs)}** dopo una risposta gentile: scegli il personaggio e il numero di cuori da aggiungere (−1 per toglierne uno). Un \"+1 ❤\" vola in alto e i cuori si vedono in alto a sinistra.",
    "Più tardi, nodo **{N:Si l'amitié…}**: per esempio \"Hana almeno 4 cuori\". Uscita **Vero** verso il finale felice, uscita **Falso** verso un altro.",
    "I cuori vengono tenuti con la partita salvata. Per nasconderli: togli la spunta a **{N:Cœurs d'amitié en haut à gauche}** in **{N:Style des dialogues}**."]]]],
  ["h2", "Come sblocco un obiettivo?", "succes"],
  ["bloc", [["ul", [
    "Nodo **{N:Débloquer un succès}**: scrivi il nome dell'obiettivo, una descrizione e un indizio (se vuoi), e scegli un'immagine (vuoto = una stella). Una striscia **{N:Succès débloqué !}** scivola dentro in alto sullo schermo.",
    "Nel gioco pubblicato, la striscia appare **una volta sola** per obiettivo. Quando provi con **{N:Jouer}**, appare ogni volta, così la vedi.",
    "La lista di tutti gli obiettivi è in **{N:Fins et galerie}** (schermata del titolo), parte **{N:Succès}** (per esempio 1 / 4): un obiettivo vinto mostra la sua descrizione, uno non ancora vinto mostra « ? ? ? » e il suo indizio."]]]],
  ["tip", "Tutti questi nodi sono nel **Blueprint**, categoria **{N:Histoire et dialogues}**. Per provare una storia già pronta, apri la guida \"La mia prima storia\" in Yop2D Next."]
 ]
}
