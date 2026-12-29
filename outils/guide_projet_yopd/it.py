"""Guide « Le menu Projet » (YopNext), en italien. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Il menu Progetto di YopNext: schermo, condivisione e pubblicazione"
MENU = "Menu Progetto"
SOUS_TITRE = "Guida · con schermate"
DESCRIPTION = "In YopNext, il menu Progetto regola lo schermo del gioco, salva il progetto in un file zip e crea il tuo gioco come APK Android o pagina web."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, a partire dalla versione di prova 254. Le schermate sono in inglese."
PIED = "YopNext · Menu Progetto"
BLOCS = [
 ('h2', "A cosa serve", 'but'),
 ('p', "Tutto ciò che riguarda l'intero gioco è nel menu **{N:Projet}**, in alto a sinistra."),
 ('img', 'menus/{langue}/projet.png', "Il menu {N:Projet}, con il nome del progetto in alto"),

 ('h2', "Lo schermo del gioco", 'ecran'),
 ('p', "La finestra **{N:Écran du jeu...}** serve a scegliere cosa vede il giocatore."),
 ('img', 'projet_2.jpg', "La cornice gialla, nella scena, mostra ciò che vede il giocatore"),
 ('ul', [
  "**{N:Forme de l'écran}**: orizzontale o verticale. È la stessa scelta per tutte le scene.",
  "**{N:Taille de l'écran (toutes les scènes)}**: la dimensione della cornice gialla, in pixel. Un'immagine di questa dimensione la riempie tutta.",
  "**{N:Adapter à l'écran du joueur}**: quando lo schermo del giocatore ha un'altra forma. **{N:Garder la forme}** mette delle bande nere, **{N:Étirer}** deforma un po' le immagini, **{N:Remplir}** mostra lo scenario intorno alla cornice.",
  "**{N:Vitesse de « Déplacer de »}**: scegli **{N:La même partout}** perché gli oggetti vadano alla stessa velocità su tutti i dispositivi.",
 ]),
 ('tip', "Scegli la forma all'inizio. Se la cambi più tardi, dovrai riposizionare gli oggetti."),

 ('h2', "Condividere il progetto", 'partager'),
 ('p', "La finestra **{N:Partager le projet (zip)...}** serve a conservare una copia, o a dare il tuo progetto a qualcuno che ha YopNext."),
 ('img', 'projet_3.jpg', "Esportare o importare un progetto"),
 ('ul', [
  "**{N:Exporter le projet (zip)}**: tutto il progetto in un solo file, con le immagini e i suoni. Scegli dove salvarlo.",
  "**{N:Importer un projet (zip)...}**: il progetto ricevuto si aggiunge ai tuoi. Quello aperto non cambia.",
 ]),
 ('tip', "Fai una copia ogni tanto e conservala fuori dal tuo tablet."),
 ('tip', "**Conservare i progetti su internet**: quando esporti, scegli **Google Drive** o **Dropbox** nella finestra che chiede dove salvare il file (l'app deve essere installata). Se il tablet si rompe, il tuo progetto è ancora lì."),

 ('h2', "Pubblicare il gioco", 'publier'),
 ('p', "La finestra **{N:Publier le jeu (APK, page web)...}** crea il gioco finito: il giocatore non ha bisogno di YopNext."),
 ('img', 'projet_4.jpg', "Il nome del gioco, poi un pulsante per ogni tipo di gioco"),
 ('ul', [
  "**{N:Nom du jeu}**: il nome scritto sotto l'icona.",
  "**{N:Identifiant Android (vide = automatique)}**: lascialo vuoto, ci pensa YopNext. Se lo compili, scrivi parole senza accenti né spazi, separate da punti: `mionome.miogioco`.",
  "**{N:Exporter le jeu en APK (Android)}**: un file da installare su un telefono o un tablet Android.",
  "**{N:Exporter le jeu web (un fichier HTML)}**: una pagina che si apre in un browser, su un computer o un telefono.",
  "**{N:Exporter le jeu pour Windows (.exe)}**: un gioco per Windows, solo nella versione PC di YopNext. Leggi [YopNext su PC](guide:pc).",
 ]),
 ('tip', "Per aggiornare un gioco già installato, conserva lo stesso nome e lo stesso identificativo, ed esportalo con la stessa installazione di YopNext."),

 ('h2', "Se non funziona", 'souci'),
 ('ul', [
  "**Bande nere intorno al gioco**: lo schermo non ha la forma della cornice. Prova **{N:Remplir}**.",
  "**Android rifiuta di installare l'APK**: consenti l'installazione di app sconosciute quando lo chiede.",
  "**Niente musica nel gioco web**: tocca lo schermo una volta, il browser aspetta questo gesto.",
  "**L'identificativo è rifiutato**: servono almeno due parole separate da un punto.",
 ]),

 ('h2', "Per andare oltre", 'plus'),
 ('p', "Per cambiare progetto, leggi [La schermata iniziale](guide:accueil). Per regolare una sola scena, leggi [Impostazioni della scena](guide:scene)."),
]
