TITRE = "Creare un'auto da guidare in YopNext"
MENU = "Creare un'auto (3D)"
SOUS_TITRE = "Guida · con schermate"
DESCRIPTION = "Un'auto 3D che accelera, frena, sbanda e salta in YopNext, senza nessun nodo: i comandi, i 5 modelli, le impostazioni, il tuo modello 3D."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, a partire dalla versione di prova 282. Le schermate sono in francese."
PIED = "YopNext · Creare un'auto (3D)"
BLOCS = [

 ('h2', "L'auto già pronta", 'prete'),
 ('ol', [
  "In una scena 3D, tocca **{N:+ Ajouter...}**, poi **{N:Voiture}**.",
  "Tocca **{N:▶  Jouer}**. Va **senza nessun nodo**, e la telecamera la segue.",
 ]),
 ('img', 'voiture_1.jpg', "Il progetto di prova: il camioncino, i suoi comandi e un tachimetro"),

 ('h2', "Guidare", 'conduire'),
 ('ul', [
  "**{N:Accélérer}**: va avanti. **{N:Freiner}**: frena. Tieni il dito premuto: va in retromarcia.",
  "**<** e **>**: gira.",
  "**{N:Frein à main}** in curva: sbanda.",
  "Su PC: le frecce della tastiera, e la barra spaziatrice per il freno a mano.",
 ]),
 ('img', 'voiture_2.jpg', "Una curva con {N:Frein à main}: scivola e lascia le tracce"),

 ('h2', "Le impostazioni", 'reglages'),
 ('p', "Scegli l'auto. In **{N:Réglages}**, parte **{N:Comportement}**, tocca **{N:Réglages...}**."),
 ('img', 'voiture_3.jpg', "Il modo di muoversi {N:Voiture} e le sue impostazioni"),
 ('ul', [
  "**{N:Commandes}**: **{N:Flèches et pédales}**, **{N:Joystick et pédales}**, **{N:Joystick seul}** (su = accelera, giù = frena) o **{N:Pencher l'appareil}**.",
  "**{N:Modèle}**: **{N:Petite voiture}**, **{N:Voiture de course}**, **{N:Tout-terrain}**, **{N:Camion}** o **{N:Kart}**. Riempie i sei numeri in un colpo.",
  "**{N:Adhérence (%)}**: più il numero è piccolo, più scivola.",
  "**{N:Suspension (%)}**: numero piccolo = morbida, dondola. Numero grande = rigida.",
  "**{N:Braquage (°)}**: più il numero è grande, più gira stretto.",
  "**{N:Se remet sur ses roues}**: se si ribalta, si raddrizza da sola dopo 2 secondi.",
 ]),
 ('tip', "Scegli prima il modello, poi cambia i numeri: un nuovo modello li sostituisce tutti."),

 ('h2', "Con il tuo modello 3D", 'modele'),
 ('ol', [
  "Importa il tuo modello e mettilo nella scena.",
  "In **{N:Réglages}**, parte **{N:Comportement}**, scegli **{N:Voiture}**.",
 ]),
 ('p', "Le ruote girano se sono pezzi separati il cui nome inizia con `wheel` o `roue`. Altrimenti l'auto va lo stesso, ma le ruote restano ferme."),

 ('h2', "Un'auto senza giocatore", 'seule'),
 ('p', "Metti **{N:Commandes}** su **{N:Aucune}**: l'auto resta parcheggiata. Perché vada da sola, collega **{N:Au démarrage}** al nodo **{N:Avancer}**: 5 = 5 metri al secondo, cioè 18 km/h."),

 ('h2', "Rumore, polvere e tachimetro", 'bruit'),
 ('ul', [
  "**{N:Son du moteur...}**: il rumore del motore, spento all'inizio. Leggi [Motore, polvere e tracce](guide:objet#moteur).",
  "**{N:Poussière et traces...}**: già acceso sull'auto pronta.",
  "**{N:Compteur de vitesse}**: aggiungilo alla tua scena HUD. Mostra la velocità dell'oggetto seguito dalla telecamera.",
 ]),
 ('img', 'voiture_4.jpg', "Salta dalla rampa"),

 ('h2', "Se non funziona", 'souci'),
 ('ul', [
  "**{N:Voiture} non è nella lista**: esiste solo in una scena 3D.",
  "**Va indietro quando accelero**: il davanti del tuo modello è dalla parte sbagliata. Giralo in un programma 3D, o usane un altro.",
  "**Attraversa un muro**: imposta il muro su **{N:Solide (ne bouge pas)}**.",
  "**La telecamera non la segue**: in **{N:Réglages de la scène...}**, parte **{N:Caméra}**, sceglila in **{N:Suivre l'objet}**.",
  "**L'auto di un vecchio progetto non sbanda**: è ancora un personaggio. In **{N:Comportement}**, scegli **{N:Voiture}**.",
 ]),

 ('h2', "Per andare oltre", 'plus'),
 ('p', "In **{N:Exemples}**, apri il progetto online «Prova auto»: una rampa, uno slalom, casse e dossi. Leggi anche [Telecamera di una scena 3D](guide:camera-3d) e [Comportamento](guide:comportement)."),
]
