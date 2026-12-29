"""Guide « Choisir la langue de YopNext », italiano (mêmes blocs que fr.py). Traduit par Claude, pas relu."""
TITRE = "Scegliere la lingua di YopNext"
MENU = "Scegliere la lingua"
SOUS_TITRE = "Guida · 13 lingue, con schermate"
DESCRIPTION = "YopNext parla 13 lingue: francese, inglese, spagnolo, tedesco, italiano, portoghese, russo, indonesiano, turco, arabo, persiano, cinese e giapponese. Ecco come scegliere la tua lingua al primo avvio e come cambiarla in seguito."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, dalla versione di prova 228 (13 lingue; 9 dalla versione di prova 216)."
PIED = "YopNext · scegliere la lingua"
BLOCS = [
 ('h2', "Le 13 lingue di YopNext", 'langues'),
 ('p', "Tutto YopNext (pulsanti, menu, nodi, messaggi) esiste in **13 lingue**:"),
 ('ul', [
  "**Français** (francese)",
  "**English** (inglese)",
  "**Español** (spagnolo)",
  "**Deutsch** (tedesco)",
  "**Italiano**",
  "**Português** (portoghese)",
  "**Русский** (russo)",
  "**Bahasa Indonesia** (indonesiano)",
  "**Türkçe** (turco)",
  "**العربية** (arabo)",
  "**فارسی** (persiano)",
  "**中文** (cinese)",
  "**日本語** (giapponese)",
 ]),
 ('tip', "L'arabo e il persiano si scrivono da destra a sinistra: i testi sono allineati a destra, i pulsanti restano nello stesso posto delle altre lingue."),

 ('h2', "1. Al primo avvio", 'premier'),
 ('p', "La primissima volta, YopNext apre la finestra **Language / Langue**. Ogni lingua è scritta **nella lingua stessa**: riconosci la tua anche senza sapere il francese."),
 ('ol', [
  "Tocca la tua lingua.",
  "È tutto: la finestra si chiude e YopNext appare in quella lingua.",
 ]),
 ('img', 'langue_2.jpg', "La finestra Language / Langue: la lingua in blu è quella in uso"),

 ('h2', "2. Cambiare lingua più tardi", 'changer'),
 ('p', "Puoi cambiare lingua quando vuoi, dalla pagina iniziale di YopNext (quella che mostra **{N:Mes projets}**):"),
 ('ol', [
  "Tocca l'**ingranaggio ⚙**, in alto a destra: si apre la finestra **{N:Réglages}**.",
  "Alla riga **{N:Langue}**, tocca il pulsante che mostra il nome della lingua attuale (per esempio «Italiano ›»).",
  "Tocca la nuova lingua: YopNext cambia subito, senza riavviarsi.",
 ]),
 ('img', 'reglages/{langue}.png', "La finestra {N:Réglages}: la riga {N:Langue} è la prima in alto"),
 ('p', "Quando un progetto è aperto, puoi arrivarci anche dal menu **{N:Outils}**: tocca la riga che inizia con «Lingua dell'editor»."),
 ('tip', "Hai scelto una lingua che non sai leggere? Cerca l'ingranaggio ⚙ in alto a destra nella pagina iniziale, poi tocca il **primo pulsante** della piccola finestra: ritrovi l'elenco delle lingue."),

 ('h2', "Che cosa cambia (e che cosa no)", 'effet'),
 ('ul', [
  "**Cambiano** tutti i testi di YopNext, compresi i nomi dei nodi.",
  "**Non cambiano** i tuoi progetti: i nomi dei tuoi oggetti e delle tue scene, e i testi del tuo gioco, restano come li hai scritti.",
  "Un progetto creato in una lingua si apre senza problemi in un'altra: non si perde nulla.",
 ]),
 ('att', "Le traduzioni sono recenti e non sono ancora state rilette da persone madrelingua. Una frase strana o una parola tagliata? Segnalacela sul Discord di Yop2D (pulsante **Discord** in {N:Réglages}): la correggeremo."),

 ('h2', "Nella stessa finestra", 'reglages'),
 ('ul', [
  "**{N:Taille}**: **{N:Petite}**, **{N:Normale}**, **{N:Grande}** o **{N:Très grande}**, per regolare la grandezza dei testi e dei pulsanti di YopNext. **{N:Petite}** lascia più spazio al tuo gioco: è pensata per il PC.",
  "**{N:Statistiques anonymes}**: togli la spunta se non vuoi inviarle.",
  "**{N:Guides}**: apre le pagine di aiuto di YopNext (esistono nelle 13 lingue).",
 ]),

 ('h2', "Per andare oltre", 'plus'),
 ('p', "Vuoi raccontare una storia? Leggi [La modalità Novel](guide:novel): anche una storia può essere scritta in più lingue."),
]
