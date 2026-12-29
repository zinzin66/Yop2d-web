"""Guide « Créer un bruitage » (YopNext), en italien (mêmes blocs que fr.py)."""
TITRE = "Creare un effetto sonoro per il tuo gioco"
MENU = "Effetti sonori"
SOUS_TITRE = "Guida · con schermate"
DESCRIPTION = "In YopNext, lo strumento Effetti sonori crea i suoni del tuo gioco: laser, salto, moneta, esplosione… Tocchi un suono, lo senti, lo cambi e lo metti nel gioco. 29 suoni già pronti e 435 veri suoni registrati."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, a partire dalla versione di prova 284."
PIED = "YopNext · lo strumento Effetti sonori"
BLOCS = [
 ('h2', "Un suono in tre passi", 'rapide'),
 ('ol', [
  "Tocca **{N:Outils}**, poi **{N:Bruitages...}**.",
  "Nella lista a sinistra, tocca un suono, per esempio **{N:Laser}**: lo senti subito.",
  "Ti piace? Tocca **{N:Créer le son}**, poi **{N:Valider}**. È nel tuo progetto.",
 ]),
 ('img', 'menus/{langue}/outils.png', "Il menu {N:Outils}: {N:Bruitages...} è nel gruppo {N:Effets et sons}"),

 ('h2', "Scegliere un suono", 'choisir'),
 ('img', 'bruitages/{langue}/1.png', "A sinistra, la lista dei suoni. A destra, il disegno del suono e le sue impostazioni"),
 ('ul', [
  "Tocca il nome di un gruppo per aprirlo o chiuderlo: **{N:Tirs et coups}**, **{N:Personnage}**, **{N:Gagner et perdre}**, **{N:Boutons et menus}**, **{N:Décor (bruitage)|Décor}**.",
  "**{N:Au hasard}** inventa un suono. Tocca di nuovo lo stesso pulsante: ne arriva un altro.",
  "**{N:Varier un peu}** tiene il tuo suono, ma lo cambia leggermente.",
  "**{N:▶ Écouter}** lo fa risentire. Puoi anche toccare il suo disegno.",
  "**↶** e **↷** tornano indietro o rifanno: provando non perdi nulla.",
 ]),
 ('tip', "Su un telefono tenuto in verticale, la lista e le impostazioni non si vedono insieme: passa dall'una alle altre con **{N:Choisir}** e **{N:Régler}**."),

 ('h2', "Cambiare il suono", 'regler'),
 ('p', "Trascina un cursore, poi lascialo: senti il risultato."),
 ('ul', [
  "**{N:Quel son ?}**: di che cosa è fatto il suono. Per esempio **{N:Console (son)|Console}** per un vecchio videogioco, **{N:Souffle}** per il vento o un'esplosione, **{N:Métal (son)|Métal}** per una campana.",
  "**{N:Hauteur (bruitage)|Hauteur}**: grave o acuto.",
  "**{N:Glissement (bruitage)|Glissement}**: il suono sale (un salto) o scende (un laser).",
  "**{N:Durée (bruitage)|Durée}**: corto o lungo.",
  "**{N:Souffle mélangé}**: aggiunge rumore, per un suono più sporco.",
  "**{N:Vibrato (la note tremble)}**: la nota trema.",
 ]),

 ('h2', "Dove si sente?", 'lieu'),
 ('p', "Sotto i cursori, **{N:Où l'entend-on ?}** mette il suono in un luogo, con un solo tocco: **{N:Petite pièce}**, **{N:Grotte}**, **{N:Au loin}**, **{N:Radio}**, **{N:Sous l'eau}**, **{N:Derrière un mur}**, **{N:Console rétro}** o **{N:Robot}**. **{N:Sans effet}** toglie tutto."),

 ('h2', "I veri suoni registrati", 'vrais'),
 ('p', "In fondo alla lista, tocca **{N:Télécharger}**: arrivano 435 suoni veri (impatti, passi, voci…). Internet serve una volta sola."),
 ('img', 'bruitages/{langue}/3.png', "I {N:Vrais sons enregistrés} e i pulsanti di {N:Où l'entend-on ?}"),
 ('ul', [
  "**{N:Hauteur (demi-tons)}**: più grave o più acuto.",
  "**{N:Vitesse (bruitage)|Vitesse}**: più lento o più veloce.",
  "**{N:Couper le début}** e **{N:Couper la fin}**: tieni solo il pezzo buono.",
 ]),
 ('tip', "La casella **{N:Chercher}** trova un suono dal suo nome. I suoni veri hanno nomi inglesi: prova `wood` (legno), `metal` (metallo) o `glass` (vetro)."),

 ('h2', "Tutte le impostazioni", 'tout'),
 ('p', "Non ti servono per fare dei bei suoni. Se vuoi andare oltre, tocca **{N:Tous les réglages}**, poi il nome di una parte per aprirla."),
 ('img', 'bruitages/{langue}/2.png', "{N:Tous les réglages}: la parola {N:réglé} indica le parti che hai cambiato"),
 ('ul', [
  "**{N:Le son de départ}**: per esempio **{N:Saut de note (demi-tons)}**, il piccolo «din» più acuto di una moneta.",
  "**{N:Le volume au fil du son}**: arriva di colpo o piano piano, si spegne in fretta o lentamente.",
  "**{N:Un 2e son mélangé}**: due suoni insieme, per un rumore più ricco.",
  "**{N:Filtre (son)|Filtre}**: più ovattato, più sottile, o come al telefono.",
  "**{N:Effets (son)|Effets}**: la stanza, l'eco, la distorsione, il suono retrò.",
  "**{N:Répéter (son)|Répéter}**: il suono si sente più volte, come dei passi.",
  "**{N:Pour finir}**: il volume, e **{N:Jouer à l'envers}**.",
 ]),

 ('h2', "Sentirlo nel gioco", 'jeu'),
 ('p', "Il tuo suono è negli **{N:Assets}**, cartella **{N:Sons}**. Per farlo sentire, usa il nodo **{N:Jouer un son}** e scegli il tuo suono nella sua lista."),
 ('img', 'bases/{langue}/jouer_son.png', "A ogni tocco sul pulsante si sente il suono"),
 ('p', "Sei alle prime armi con i nodi? Leggi [Riprodurre un suono](guide:bases#jouer-son)."),

 ('h2', "Ritoccare un suono già fatto", 'modifier'),
 ('ol', [
  "Tocca **{N:Outils}**, poi **{N:Assets...}**, e apri la cartella **{N:Sons}**.",
  "Scegli il tuo suono, poi tocca **{N:Modifier}**. Ritrovi tutte le sue impostazioni.",
  "Cambialo, poi tocca **{N:Créer le son}** e **{N:Valider}**.",
 ]),
 ('p', "Stesso nome: il suono nuovo sostituisce quello vecchio, dappertutto nel tuo gioco. Un altro nome: li tieni tutti e due."),
 ('tip', "I tuoi suoni sono anche nello strumento, nel gruppo **{N:Mes bruitages}**."),

 ('h2', "Se non funziona", 'souci'),
 ('ul', [
  "**{N:Modifier} rifiuta il mio suono**: non è stato fatto con questo strumento. Si possono ritoccare solo i suoni creati qui.",
  "**Lo strumento dice che manca il modulo**: il tuo suono parte da un vero suono registrato. Tocca **{N:Télécharger}** nella lista. Nel gioco, il suono funziona anche senza il modulo.",
  "**Voglio un suono più lungo**: un effetto sonoro dura al massimo 12 secondi. Per una musica, leggi [Musica](guide:musique).",
 ]),
]
