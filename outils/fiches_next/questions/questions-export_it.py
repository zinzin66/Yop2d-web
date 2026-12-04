T = {
 "titre_page": "Domande su esportazione, condivisione e impostazioni del gioco | Yop2D Next",
 "description": "Pubblicare su Google Play, giochi in verticale, bande nere, risoluzione, condividere un progetto, numero di versione, vendere il gioco: le risposte per Yop2D Next.",
 "h1": "Domande su esportazione, condivisione e impostazioni del gioco",
 "carte": ["Esportazione, condivisione e impostazioni", "Google Play, verticale, bande nere, versione…"],
 "blocs": [
  ["p", "Il tuo gioco è pronto? Ecco come regolarlo, condividerlo e pubblicarlo. I nomi in **grassetto** sono quelli che vedi sullo schermo."],
  ["tip", "Una parola che non capisci? Guarda [Le parole di Yop2D](guide:glossaire)."],
  ["h2", "Come pubblico il mio gioco su Google Play?", "google-play"],
  ["bloc", [["ol", [
   "Nell'editor: **{N:Menu}** → **{N:Créer le jeu}** → **{N:Google Play (AAB)}**.",
   "Scrivi il nome del gioco, scegli la sua icona, controlla il **{N:Numéro de version du jeu}**, poi **{N:Continuer}**. Il file AAB va nella cartella **Download**.",
   "Carica questo file nella Google Play Console (play.google.com/console). Ti serve un account sviluppatore Google: Google chiede un piccolo pagamento, una volta sola.",
   "Il file è firmato con **la tua chiave di firma**: è la tua «chiave di caricamento» per Google Play. Ogni aggiornamento deve avere la stessa: salvala (domanda seguente)."]]]],
  ["tip", "Per provare prima il gioco sul tuo telefono, crea invece l'APK: [Creare l'APK del tuo gioco](guide:faire-apk)."],
  ["h2", "Come conservo la mia chiave di firma?", "cle-signature"],
  ["p", "La tua chiave di firma è la «carta d'identità» dei tuoi giochi: ogni aggiornamento di un gioco (APK o Google Play) deve avere la stessa chiave. È la **tua** chiave, creata sul tuo tablet alla tua prima esportazione: non è quella di Yop2D Next."],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Créer le jeu}** → **{N:Ma clé de signature}** → **{N:Sauvegarder ma clé}**. Il file **ma-cle-yop2d.p12** arriva nella cartella **Download**; **{N:Envoyer…}** lo mette al sicuro (Google Drive, chiavetta USB…).",
   "Dopo una reinstallazione di Yop2D Next o su un nuovo tablet: stesso percorso, **{N:Reprendre ma clé}**, poi scegli quel file. I tuoi giochi si aggiornano come prima."]]]],
  ["attention", "Non dare mai questo file a nessuno: con lui, qualcuno potrebbe pubblicare falsi aggiornamenti dei tuoi giochi."],
  ["h2", "Come faccio un gioco in verticale?", "portrait"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Format du jeu}**: scegli **{N:Portrait}**, poi **{N:Valider}**.",
   "Gli oggetti che hai già messo non si spostano: rimettili dentro la nuova zona del gioco.",
   "Il gioco creato (APK, Google Play) poi si apre in verticale."]]]],
  ["h2", "Perché il mio gioco ha delle bande nere su alcuni telefoni?", "bandes-noires"],
  ["bloc", [["ul", [
   "I telefoni non hanno tutti la stessa forma di schermo. All'inizio il gioco tiene la sua forma: su uno schermo più lungo, compaiono delle bande nere ai lati.",
   "Per cambiarlo: **{N:Menu}** → **{N:Réglages du jeu}** → **{N:Adapter à l'écran du joueur}**. **{N:Étirer}** riempie tutto lo schermo ma allarga un po' le immagini. **{N:Remplir}** riempie tutto lo schermo senza allungare niente: lo sfondo continua ai lati.",
   "Con **{N:Remplir}**, metti dello sfondo oltre le linee tratteggiate della scena. Per tenere un pulsante o un punteggio in un angolo dello schermo: toccalo, e nell'Ispettore scegli una freccia in **{N:Coller au bord de l'écran}**."]]]],
  ["h2", "Come cambio la dimensione (risoluzione) del gioco?", "resolution"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Format du jeu}** → **{N:Avancé : dimensions libres}**: **{N:Résolution du jeu (largeur / hauteur)}**.",
   "All'inizio il gioco è 1920 x 1080 in orizzontale e 1080 x 1920 in verticale: va bene per quasi tutti i giochi.",
   "Il gioco poi si adatta allo schermo di ogni giocatore (guarda la domanda sulle bande nere)."]]]],
  ["h2", "Come condivido il mio progetto con un amico?", "partager-projet"],
  ["bloc", [["ol", [
   "**{N:Menu}** → **{N:Partager le projet (.zip)}**. Tutto il tuo progetto (scene, nodi, immagini, suoni) viene messo in un solo file .zip, nella cartella **Download**.",
   "Tocca **{N:Envoyer…}** per mandarlo (app di messaggi, email, Drive…). Puoi farlo anche da **{N:Mes projets}**: l'icona di condivisione accanto al progetto.",
   "Il tuo amico apre Yop2D Next → **{N:Mes projets}** → **{N:Importer un projet (.zip)}** e sceglie il file."]]]],
  ["tip", "È anche un buon modo per tenere una copia del tuo progetto, o per spostarlo su un altro tablet."],
  ["h2", "Come cambio il numero di versione del mio gioco?", "numero-version"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Créer le jeu}** → scegli APK, Google Play o gioco web: la casella **{N:Numéro de version du jeu}** è nella finestra che si apre.",
   "La prima volta: 1.0. Poi aumentalo a ogni nuova versione: 1.1, 1.2…",
   "APK: così Android sa che è un aggiornamento e lo installa sopra quello vecchio. Google Play rifiuta due caricamenti con lo stesso numero."]]]],
  ["h2", "A cosa serve « {N:Garder l'écran allumé pendant le jeu} »?", "ecran-allume"],
  ["bloc", [["ul", [
   "Questa impostazione è nella finestra **{N:Créer le jeu}** (APK, Google Play, gioco web). All'inizio è spuntata.",
   "Spuntata: lo schermo del giocatore non si spegne durante il gioco, anche se non lo tocca (una storia da leggere, un timer, un gioco che si guarda).",
   "Non spuntata: il telefono si spegne da solo come al solito, dopo qualche momento senza essere toccato."]]]],
  ["h2", "Posso vendere il mio gioco? C'è un logo Yop2D dentro?", "vendre-logo"],
  ["bloc", [["ul", [
   "Yop2D è gratis, senza pubblicità. I giochi che crei sono **tuoi**: puoi regalarli o venderli.",
   "Nei tuoi giochi **non c'è nessun logo né filigrana Yop2D**. Unica eccezione: se non scegli un'**{N:Icône du jeu}**, l'app usa l'icona di Yop2D; scegli la tua con **{N:Choisir l'icône du jeu…}**.",
   "Le immagini, i suoni e le musiche della **{N:Bibliothèque Yop2D Next}** si possono usare nei tuoi giochi. Quelli che importi devono essere tuoi o liberi da usare."]]]],
  ["h2", "A cosa serve « {N:Cadence du jeu (pas par seconde)} »?", "cadence"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Cadence du jeu (pas par seconde)}**: quante volte al secondo il gioco fa avanzare gli oggetti.",
   "**60** (l'impostazione di partenza): il gioco va alla stessa velocità su tutti gli schermi. **Tieni 60.**",
   "**{N:Auto}** segue lo schermo: il gioco va più veloce su uno schermo rapido (90 o 120 Hz). 30 lo rende più lento; 90 e 120, più veloce."]]]],
  ["h2", "A cosa serve « {N:Prévenir le joueur si son appareil a du mal} »?", "appareil-lent"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Cadence du jeu (pas par seconde)}**: la casella **{N:Prévenir le joueur si son appareil a du mal}** (spuntata all'inizio). Funziona anche per i giochi 2D.",
   "Nel gioco creato, se il gioco resta davvero troppo lento sul telefono del giocatore (per 8 secondi), un piccolo messaggio gentile gli consiglia, **una volta sola**, di chiudere le altre app.",
   "Togli la spunta se non vuoi mai questo messaggio. Quando provi il gioco con **{N:Jouer}**, anche Yop2D ti avvisa, con dei consigli (meno oggetti, immagini più piccole)."]]]],
  ["tip", "Per creare il tuo gioco: [Creare l'APK](guide:faire-apk), [Creare un gioco web](guide:faire-jeu-web), [Cambiare l'icona e il nome](guide:faire-icone)."]
 ]
}
