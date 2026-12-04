T = {
 "titre_page": "Domande sull'editor di Yop2D Next | Yop2D Next",
 "description": "Creare un gioco 2D o 3D, l'Ispettore, le scene, i file, la vista, la griglia, annullare, il Registro, Controlla il mio gioco: l'editor di Yop2D Next spiegato.",
 "h1": "Domande sull'editor di Yop2D Next",
 "carte": ["Domande sull'editor", "Scene, Ispettore, vista, annullare, Registro…"],
 "blocs": [
  ["p", "Come funziona lo schermo dove costruisci il tuo gioco? Ecco le domande più frequenti, ognuna con una risposta breve. I nomi in **grassetto** sono quelli che vedi sullo schermo."],
  ["tip", "Una parola che non capisci? Guarda [Le parole di Yop2D](guide:glossaire). Cerchi un pulsante? Guarda [Dove trovo…?](guide:ou-trouver)."],

  ["h2", "Come creo un nuovo gioco (2D o 3D)?", "nouveau-jeu"],
  ["bloc", [["ol", [
    "Nella schermata iniziale, tocca **{N:Nouveau jeu}** (oppure **{N:Mes projets}** → **{N:Nouveau jeu}**).",
    "Scrivi il nome del tuo gioco, poi **{N:Créer}**. L'editor si apre su una prima scena **2D** vuota.",
    "Per un gioco **3D**: nel pannello **{N:RESSOURCES}** (a sinistra), parte **{N:SCÈNES}**, tocca **+** → **{N:Scène 3D}**, dagli un nome, poi **{N:Créer}**.",
    "Tocca questa scena 3D (già aperta) → **{N:Scène de départ du jeu}**. Poi puoi cancellare la prima scena 2D.",
    "Uno stesso gioco può mescolare scene 2D e scene 3D."]]]],

  ["h2", "A cosa serve l'Ispettore?", "inspecteur"],
  ["bloc", [["ul", [
    "È il pannello **{N:INSPECTEUR}**, a destra. Tocca un oggetto nella scena: l'Ispettore mostra **le sue impostazioni**.",
    "In alto c'è il suo nome (toccalo per rinominare l'oggetto). Poi **{N:⚙ Comportement de l'objet}** (come si muove), **{N:Position et taille}**, **{N:Devant / derrière (Z)}**, **{N:Pour les nœuds (tag, parent)}**, **{N:Réglages de l'objet}** (immagine, colore, testo…).",
    "In una scena 3D, il pulsante ⚙ **{N:Scène}** in alto nell'Ispettore apre le **{N:Réglages de la scène 3D…}**.",
    "Pannello chiuso? Tocca la freccia in alto a destra dello schermo. Su un telefono piccolo si apre un solo pannello alla volta."]]]],

  ["h2", "A cosa serve la lista degli oggetti della scena?", "liste-objets"],
  ["bloc", [["ul", [
    "Nel pannello **{N:RESSOURCES}** (a sinistra), la parte « OGGETTI DI » con il nome della tua scena mostra **tutti gli oggetti** della scena, anche quelli nascosti dietro altri. Quello più davanti è in alto.",
    "Tocca un nome per **scegliere** l'oggetto: le sue impostazioni si aprono nell'Ispettore. Da 6 oggetti in su, **{N:Filtrer les objets}** trova un oggetto dal suo nome.",
    "A destra di ogni oggetto: l'**occhio** (**{N:Visible en jeu}**) e il **lucchetto** (**{N:Verrouillé (ne bouge pas au doigt)}**).",
    "**Tieni premuto** un oggetto, poi trascinalo su un altro: diventa suo **figlio** (lo segue dappertutto). Lasciato nel vuoto: non ha più un genitore.",
    "Il **+** della barra del titolo apre la finestra **{N:Ajouter}** per aggiungerne uno."]]]],

  ["h2", "Come aggiungo, rinomino, copio o cancello una scena?", "scenes"],
  ["bloc", [["ul", [
    "Pannello **{N:RESSOURCES}** (a sinistra), parte **{N:SCÈNES}**.",
    "**Aggiungere**: il **+** della barra del titolo → **{N:Scène 2D}** o **{N:Scène 3D}** → un nome → **{N:Créer}**.",
    "**Aprire** un'altra scena: tocca il suo nome.",
    "Tocca la scena **già aperta** per il suo menu: **{N:Renommer la scène}**, **{N:Dupliquer la scène}**, **{N:Scène de départ du jeu}**, **{N:Supprimer la scène}**. I nodi che nominano la scena seguono il suo nuovo nome.",
    "Attenzione: cancellare una scena cancella anche i suoi oggetti, e **{N:Annuler|geste}** non la fa tornare. Per passare da una scena all'altra durante il gioco: [Cambiare scena](guide:faire-changer-scene)."]]]],

  ["h2", "Come scelgo la scena dove comincia il gioco?", "scene-depart"],
  ["bloc", [["ul", [
    "Apri la scena che vuoi, poi toccala di nuovo nella parte **{N:SCÈNES}** → **{N:Scène de départ du jeu}**. Passa in cima alla lista, con una ★.",
    "Il gioco finito (APK, gioco web) comincia con questa scena.",
    "**{N:Jouer}**, nell'editor, avvia la scena **aperta**, così puoi provarla subito."]]]],

  ["h2", "A cosa serve la parte « FILE »?", "fichiers"],
  ["bloc", [["ul", [
    "Proprio in fondo al pannello **{N:RESSOURCES}**: **tutto quello che contiene il tuo progetto** (immagini, suoni, font, animazioni, video, movimenti, titoli, testi…), ordinato per tipo, con **{N:Chercher un fichier…}**.",
    "**{N:Importer (tout)}** aggiunge i tuoi file e li mette in ordine da solo. **+ {N:Dossier}** crea una cartella per le immagini o i suoni.",
    "Tocca un'immagine: **{N:Poser dans la scène}**, **{N:Retoucher}**, **{N:Renommer}**, **{N:Remplacer}**, **{N:Découper en animations}**, **{N:Supprimer}**. Tocca un suono per ascoltarlo.",
    "**Tieni premuto** un file: **{N:Renommer}**, **{N:Supprimer}**, e per un'immagine, un suono o un font **{N:Déplacer vers…}** (in una cartella). Gli oggetti e i nodi che lo usano lo seguono."]]]],

  ["h2", "Come faccio lo zoom e mi sposto nella scena?", "zoom-deplacer"],
  ["bloc", [["ul", [
    "**In 2D**: trascina un dito nel vuoto per spostare la vista; allarga o avvicina **due dita** per fare lo zoom.",
    "**In 3D**: un dito nel vuoto **gira intorno** alla scena; **due dita** fanno lo zoom e spostano la vista.",
    "Ti sei perso? **{N:Vue}** → **{N:Recentrer sur l'écran du jeu}** (in 3D: **{N:Recentrer sur les objets}**). **{N:Vue}** ha anche **{N:Zoom +}** e **{N:Zoom −}**.",
    "Nel **{N:Blueprint}**: anche lì due dita, e il pulsante **{N:Tout voir}** mostra tutti i nodi."]]]],

  ["h2", "A cosa serve il pulsante « Vista »?", "bouton-vue"],
  ["bloc", [["ul", [
    "Regola quello che vedi **tu** nell'editor (non il gioco): **{N:Grille aimantée}**, **{N:Recentrer sur l'écran du jeu}**, **{N:Zoom +}**, **{N:Zoom −}**.",
    "In 3D: **{N:Recentrer sur les objets}**, **{N:Utiliser cette vue pour le jeu}** (il gioco comincia con questa vista, se non c'è un eroe che la telecamera segue) e **{N:Réglages de la scène 3D…}** (sole, cielo, nebbia, qualità…).",
    "In 2D, le linee tratteggiate mostrano lo schermo del gioco: quello che vedrà il giocatore."]]]],

  ["h2", "A cosa serve « Griglia magnetica »?", "grille-aimantee"],
  ["bloc", [["ul", [
    "**{N:Vue}** → **{N:Grille aimantée}**: appare una griglia e, quando trascini un oggetto, **si aggancia** alle sue linee. Comodo per allineare piattaforme o muri.",
    "Lo spazio tra le linee si regola in **{N:Menu}** → **{N:Réglages du jeu}** → **{N:Taille de la grille}** (da 10 a 200).",
    "Tocca **{N:Grille aimantée}** un'altra volta per toglierla."]]]],

  ["h2", "Come annullo un errore?", "annuler"],
  ["bloc", [["ul", [
    "Il pulsante **{N:Annuler|geste}** in alto nell'editor; **{N:Refaire}** rimette quello che hai appena annullato. Anche il **{N:Blueprint}** ha i suoi pulsanti **{N:Annuler|geste}** e **{N:Refaire}**.",
    "Yop2D si ricorda gli **ultimi 60 cambiamenti**, finché resti nella stessa scena. Se cambi scena o vai nel **{N:Blueprint}**, la lista riparte da zero.",
    "**{N:Annuler|geste}** non fa tornare una scena cancellata."]]]],

  ["h2", "Come metto un post-it nella mia scena?", "post-it"],
  ["bloc", [["ul", [
    "In una scena 2D: **{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Note}**. Scrivi il tuo testo nell'Ispettore (**{N:Texte}**).",
    "La nota è **visibile solo nell'editor**: il giocatore non la vede mai. Perfetta per lasciarti un promemoria (« qui metti una porta »).",
    "Nel **{N:Blueprint}**, il pulsante **{N:Post-it}** mette una nota in mezzo ai nodi, e **{N:Cadre}** disegna una cornice intorno a un gruppo di nodi."]]]],

  ["h2", "A cosa serve « Controlla il mio gioco »?", "verifier-mon-jeu"],
  ["bloc", [["ul", [
    "**{N:Menu}** → **{N:Vérifier mon jeu}** (oppure il pulsante **{N:Vérifier}** del **{N:Blueprint}**): Yop2D legge tutto il tuo gioco, senza cambiare niente, e cerca gli errori più comuni.",
    "**{N:À CORRIGER}**: quello che impedisce a un nodo di funzionare (nessun oggetto scelto, una variabile che non esiste, un nodo collegato a niente, un file che manca…).",
    "**{N:CONSEILS}**: quello che manca spesso (una zona che non serve mai, niente musica…).",
    "**{N:Voir le nœud}** o **{N:Voir l'objet}** ti porta dritto al problema. Guarda anche [Il mio gioco non funziona](guide:depannage)."]]]],

  ["h2", "A cosa serve il « Registro »?", "journal"],
  ["bloc", [["ul", [
    "Scrive, con l'ora, i **messaggi del tuo gioco** e i **problemi dei nodi** durante **{N:Jouer}**: per capire cosa non funziona.",
    "Per aprirlo: il pulsante **{N:Journal}** in alto a destra durante la partita, oppure **{N:Menu}** → **{N:Journal}**.",
    "Il nodo **{N:Noter dans le journal (pour déboguer)}** ci scrive quello che vuoi (per esempio il valore del punteggio): così vedi se una parte dei tuoi nodi è partita davvero.",
    "**{N:Copier}** copia tutto (per mostrarlo su Discord o a un'IA); **{N:Effacer}** svuota il registro. Il giocatore del tuo gioco non lo vede mai."]]]],

  ["h2", "A cosa serve « Chiedi a un'IA »?", "demander-ia"],
  ["bloc", [["ol", [
    "**{N:Menu}** → **{N:Demander à une IA}** (oppure, nel **{N:Blueprint}**, **{N:Aide}** → **{N:Demander à une IA}**).",
    "Scegli la tua IA (ChatGPT, Gemini, Claude…).",
    "Tocca **{N:Message pour l'IA}**: Yop2D copia un messaggio che spiega Yop2D all'IA. Dal Blueprint, **{N:Mes nœuds}** copia anche i tuoi nodi.",
    "Incolla il messaggio nell'IA, poi scrivi cosa vuoi fare e cosa succede invece.",
    "Yop2D non invia niente da solo: sei tu che incolli il testo."]]]],

  ["tip", "Non trovi la tua domanda? Guarda [Dove trovo…?](guide:ou-trouver), [Che differenza c'è tra…?](guide:differences) e [Il mio gioco non funziona](guide:depannage)."]
 ]
}
