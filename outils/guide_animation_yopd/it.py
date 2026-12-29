"""Guide "Create an animation" for YopNext, in Italian (same blocks as en.py). Translated by Claude, NOT PROOFREAD."""
TITRE = "Creare un'animazione"
MENU = "Animazione"
SOUS_TITRE = "Guida · cartoni animati, fogli di sprite, oggetti che si muovono"
DESCRIPTION = "Con lo strumento Animazione di YopNext fai camminare un personaggio partendo da più immagini o da un foglio di sprite, e muovi qualsiasi oggetto della scena trascinandolo con il dito. Senza scrivere niente, con un'anteprima nella vera scena."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, dalla versione di prova 248. Lo strumento Animazione funziona nelle scene 2D. Le schermate sono in francese."
PIED = "YopNext · creare un'animazione"
BLOCS = [
 ('h2', "Due tipi di animazione", 'deux'),
 ('p', "Per dare vita a un gioco servono due cose diverse. YopNext le mette in **un solo strumento**:"),
 ('ul', [
  "**{N:Avec plusieurs images}**: come in un cartone animato. Dei disegni quasi uguali si susseguono molto in fretta e il personaggio sembra camminare. Cammina **sul posto**.",
  "**{N:Faire bouger un objet}**: l'oggetto avanza, gira, cresce o sparisce. Tu mostri dove deve essere in certi momenti e YopNext fa il resto del percorso.",
 ]),
 ('p', "E puoi **mescolare le due cose**: un pinguino che muove le zampe mentre attraversa lo schermo (vedi il passo 5)."),

 ('h2', "1. Aprire lo strumento", 'ouvrir'),
 ('ol', [
  "Apri un progetto 2D, poi tocca **{N:Outils}** nella barra in alto.",
  "Tocca **{N:Animation...}**: la finestra si apre e mostra due schede.",
 ]),
 ('img', 'animation_1.jpg', "Le due schede dello strumento Animazione"),
 ('p', "Il pulsante **{N:Modifier une animation...}**, sotto le schede, riapre un'animazione che hai già fatto."),
 ('tip', "Vuoi piegare le braccia e le gambe di un personaggio disegnato a pezzi? È un altro strumento: **{N:Outils}**, poi **{N:Pantin...}**. E per un viso che parla, leggi [Ritratto animato](guide:portrait)."),

 ('h2', "2. Un'animazione con più immagini", 'images'),
 ('p', "Tocca la scheda **{N:Avec plusieurs images}**, poi segui questi passi:"),
 ('ol', [
  "Dai un nome all'animazione (“walk”, “idle”, “jump”…) e un nome al personaggio.",
  "Tocca **{N:+ Images...}** e scegli i tuoi disegni. Se i loro nomi sono in ordine (walk_1, walk_2…), **{N:Toute la série}** li prende tutti in una volta. **{N:Importer...}** li cerca sul tuo dispositivo.",
  "Le immagini si mettono in fila in basso. Toccane una per sceglierla, poi **{N:◀ Plus tôt}** o **{N:Plus tard ▶}** per spostarla, **{N:Dupliquer}** o **{N:Enlever}**.",
  "Regola **{N:Images par seconde}**: un numero piccolo è lento, un numero grande è veloce. Tra 8 e 12, una camminata è già bella.",
  "Scegli che cosa succede **{N:À la fin}** (lo vedi qui sotto).",
  "Tocca **{N:Enregistrer}**, poi **{N:Poser dans la scène}** se vuoi un nuovo oggetto che riproduce questa animazione.",
 ]),
 ('img', 'animation_2.jpg', "La camminata del pinguino: l'anteprima al centro, le immagini in ordine in basso"),
 ('tip', "Alcuni nomi sono magici: un'animazione chiamata “walk” o “jump” parte **da sola** quando il personaggio cammina o salta, senza nessun nodo."),
 ('p', "**{N:À la fin}** offre tre scelte:"),
 ('ul', [
  "**{N:En boucle}**: l'animazione ricomincia senza fine (camminare, respirare).",
  "**{N:S'arrêter}**: resta sull'ultima immagine (cadere, aprire un forziere).",
  "**{N:Aller-retour}**: torna indietro, poi va di nuovo avanti (l'erba nel vento).",
 ]),

 ('h2', "3. Ritagliare un foglio di sprite", 'planche'),
 ('p', "Su Internet, tutti i disegni di un personaggio sono spesso raccolti **in una sola grande immagine**: è un foglio di sprite. YopNext lo ritaglia per te."),
 ('ol', [
  "Nella schermata del passo 2, tocca **{N:Découper une planche...}**, poi scegli l'immagine.",
  "YopNext trova da solo il numero di **{N:Colonnes}** e di **{N:Lignes}**. Se la griglia è sbagliata, correggila con **–** e **+**. **{N:Trouver pour moi}** ripete la ricerca.",
  "All'inizio viene tenuta solo la prima riga, perché spesso c'è un'animazione per riga. Tocca un'altra riga, oppure **{N:Toutes}** per tenere tutto il foglio.",
  "Tocca una casella per tenerla o toglierla. Le caselle vuote sono già tolte.",
  "Guarda l'anteprima, poi tocca **{N:Créer l'animation}**.",
 ]),
 ('img', 'animation_3.jpg', "Un foglio di 6 colonne e 2 righe, ritagliato automaticamente. La prima riga viene tenuta"),
 ('att', "Un foglio deve avere lo sfondo **trasparente**. Se lo sfondo è bianco o colorato, YopNext trova lo stesso le caselle, ma lo sfondo resterà visibile intorno al personaggio."),

 ('h2', "4. Muovere un oggetto", 'bouger'),
 ('p', "Nella scena, tocca l'oggetto da muovere, poi **{N:Outils}**, **{N:Animation...}** e la scheda **{N:Faire bouger un objet}**. Puoi anche sceglierlo dopo, nell'elenco: a destra, **{N:Objets de la scène}** mostra tutto quello che hai già messo (immagini, testi, pulsanti, particelle…) e **{N:Images du projet}** mostra le tue immagini."),
 ('img', 'animation_4.jpg', "L'elenco per scegliere che cosa si muove: ogni oggetto della scena ha la sua foto"),
 ('p', "Tutto si basa sulle **chiavi**. Una chiave è una foto dell'oggetto in un certo momento: dove si trova, la sua dimensione, la sua inclinazione. Tra due chiavi, YopNext muove l'oggetto da solo."),
 ('ol', [
  "In basso c'è la linea del tempo. La prima chiave, a 0 secondi, è la partenza. La **linea rossa** mostra il momento in cui ti trovi.",
  "Trascina la linea rossa fino al momento che vuoi, per esempio 1 secondo.",
  "**Trascina l'oggetto** nell'anteprima: una chiave si mette da sola sulla linea rossa.",
  "Porta la linea rossa più avanti e sposta ancora l'oggetto: ecco un'altra chiave. Il percorso si disegna nell'anteprima.",
  "Tocca **{N:▶ Lire}** per guardare.",
  "Scrivi un nome, tocca **{N:Enregistrer}**, poi **{N:Poser dans la scène}**: l'oggetto farà questo movimento all'avvio del gioco.",
 ]),
 ('img', 'animation_5.jpg', "Il percorso del pinguino, nella vera scena. I cerchi della linea del tempo sono le chiavi"),
 ('p', "Per cambiare una chiave, tocca il suo cerchio. Puoi trascinarlo per anticiparla o ritardarla, oppure usare le regolazioni a destra:"),
 ('ul', [
  "**{N:Rotation}**: l'oggetto si inclina o fa un giro completo.",
  "**{N:Taille}**: cresce o rimpicciolisce. All'inizio ha sempre la stessa dimensione che ha nella scena.",
  "**{N:Transparence}**: svanisce o appare a poco a poco.",
  "**{N:Départ en douceur}**: parte lentamente invece che di colpo.",
  "**{N:Retourner l'image}**: guarda dall'altra parte a partire da questa chiave. Comodo per fare dietrofront.",
  "**{N:Enlever la clé}**: la chiave sparisce. La prima, invece, resta sempre.",
 ]),
 ('tip', "Se lo schermo è piccolo, **fai scorrere il menu di destra verso l'alto**: il pulsante **{N:Changer l'objet...}** è in fondo. E **{N:Voir la scène} : {N:non}** nasconde lo scenario quando ti dà fastidio."),
 ('p', "A sinistra, **{N:En boucle}** ripete il movimento senza fine, **{N:Durée}** ne regola la lunghezza e **↶** torna indietro se hai sbagliato. **↷** rifà ciò che è stato annullato (dalla versione di prova 259)."),

 ('h2', "5. Camminare avanzando: i blocchi di immagini", 'blocs'),
 ('p', "Un personaggio che scivola senza muovere le zampe è strano. Perciò aggiungi la sua animazione **dentro** il movimento:"),
 ('ol', [
  "Metti la linea rossa dove comincia a camminare.",
  "Tocca **{N:+ Images}** e scegli un'animazione, per esempio “walk”. Un blocco si mette sotto la linea del tempo.",
  "Trascina il blocco per spostarlo. Tira i suoi bordi per allungarlo: l'animazione si ripete finché dura il blocco.",
  "Aggiungi altri blocchi di seguito: camminata, salto, camminata…",
 ]),
 ('p', "Tocca un blocco per regolarne la **{N:Vitesse}**, la **{N:Durée}**, o per usare **{N:Changer l'animation...}**. Tra due blocchi, il personaggio riprende la sua animazione normale."),
 ('tip', "Il progetto **Prova animazione**, nella pagina iniziale di YopNext, scheda **{N:Exemples}**, mostra tutto questo: un pinguino cammina, salta, si gira e torna indietro. Apri il suo movimento “promenade” con **{N:Modifier une animation...}** per vedere com'è fatto."),

 ('h2', "6. Avviare un'animazione con un nodo", 'noeuds'),
 ('p', "Un movimento messo nella scena parte da solo all'inizio del gioco. Per avviarlo **in un momento preciso**, usa i nodi:"),
 ('ul', [
  "**{N:Jouer l'animation nommée}**: scrivi il nome della tua animazione o del tuo movimento. Puoi scegliere se riprodurla **{N:Une fois}** o **{N:En boucle}**.",
  "**{N:Jouer le mouvement}** e **{N:Arrêter le mouvement}**: per i movimenti del passo 4.",
 ]),
 ('p', "Esempio: una stella gira quando la tocchi."),
 ('ol', [
  "Con lo strumento, fai un movimento chiamato “spin”: la stella sale un po', cresce e fa un giro. Metti **{N:En boucle}** su “{N:non}”, poi tocca **{N:Enregistrer}**, senza metterlo nella scena.",
  "Apri i nodi e aggiungi l'evento **{N:Au clic sur un objet}**, impostato sulla stella.",
  "Collegalo al nodo **{N:Jouer l'animation nommée}**, impostato sulla stella, con il nome “spin”.",
  "Avvia il gioco e tocca la stella.",
 ]),
 ('att', "Se l'oggetto ha un'animazione **e** un movimento con lo stesso nome, il nodo riproduce l'animazione. Dai loro nomi diversi."),

 ('h2', "Dove sono le mie animazioni?", 'ou'),
 ('p', "Nella finestra **{N:Assets}**, cartella **{N:Animations}**. Lì ogni animazione è **una sola riga**, anche se ha venti immagini. Toccala, poi tocca **{N:Modifier}**: lo strumento si apre direttamente su di lei."),

 ('h2', "Qualche consiglio", 'conseils'),
 ('ul', [
  "**Poche chiavi, risultato più bello.** Due o tre chiavi danno spesso un movimento più fluido di dieci.",
  "**Per un ciclo senza scatti**, l'ultima chiave deve somigliare alla prima.",
  "**Le tue immagini devono avere tutte la stessa dimensione**, altrimenti il personaggio trema. Un foglio ritagliato da YopNext non ha mai questo problema.",
  "**Per un nemico che va avanti e indietro**, non ti servono le chiavi: basta il modo di muoversi **{N:Patrouille}**.",
 ]),
]
