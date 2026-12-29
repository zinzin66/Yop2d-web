TITRE = "Hacer un coche para conducir en YopNext"
MENU = "Hacer un coche (3D)"
SOUS_TITRE = "Guía · con capturas"
DESCRIPTION = "Un coche 3D que acelera, frena, derrapa y salta en YopNext, sin ningún nodo: los controles, los 5 modelos, los ajustes, tu propio modelo 3D."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión de prueba 282. Las capturas están en francés."
PIED = "YopNext · Hacer un coche (3D)"
BLOCS = [

 ('h2', "El coche ya preparado", 'prete'),
 ('ol', [
  "En una escena 3D, toca **{N:+ Ajouter...}** y luego **{N:Voiture}**.",
  "Toca **{N:▶  Jouer}**. Circula **sin ningún nodo**, y la cámara lo sigue.",
 ]),
 ('img', 'voiture_1.jpg', "El proyecto de prueba: el camioncito, sus controles y un velocímetro"),

 ('h2', "Conducir", 'conduire'),
 ('ul', [
  "**{N:Accélérer}**: avanza. **{N:Freiner}**: frena. Mantén el dedo encima: da marcha atrás.",
  "**<** y **>**: gira.",
  "**{N:Frein à main}** en una curva: derrapa.",
  "En PC: las flechas del teclado, y la barra espaciadora para el freno de mano.",
 ]),
 ('img', 'voiture_2.jpg', "Una curva con {N:Frein à main}: se desliza y deja marcas"),

 ('h2', "Los ajustes", 'reglages'),
 ('p', "Elige el coche. En **{N:Réglages}**, parte **{N:Comportement}**, toca **{N:Réglages...}**."),
 ('img', 'voiture_3.jpg', "La forma de moverse {N:Voiture} y sus ajustes"),
 ('ul', [
  "**{N:Commandes}**: **{N:Flèches et pédales}**, **{N:Joystick et pédales}**, **{N:Joystick seul}** (arriba = acelerar, abajo = frenar) o **{N:Pencher l'appareil}**.",
  "**{N:Modèle}**: **{N:Petite voiture}**, **{N:Voiture de course}**, **{N:Tout-terrain}**, **{N:Camion}** o **{N:Kart}**. Rellena los seis números de golpe.",
  "**{N:Adhérence (%)}**: cuanto menor es el número, más resbala.",
  "**{N:Suspension (%)}**: número pequeño = blanda, se balancea. Número grande = dura.",
  "**{N:Braquage (°)}**: cuanto mayor es el número, más cerrado gira.",
  "**{N:Se remet sur ses roues}**: si vuelca, se endereza solo después de 2 segundos.",
 ]),
 ('tip', "Elige primero el modelo y cambia después los números: un modelo nuevo los reemplaza todos."),

 ('h2', "Con tu propio modelo 3D", 'modele'),
 ('ol', [
  "Importa tu modelo y colócalo en la escena.",
  "En **{N:Réglages}**, parte **{N:Comportement}**, elige **{N:Voiture}**.",
 ]),
 ('p', "Las ruedas giran si son piezas separadas cuyo nombre empieza por `wheel` o `roue`. Si no, el coche circula igual, pero sus ruedas no se mueven."),

 ('h2', "Un coche sin jugador", 'seule'),
 ('p', "Pon **{N:Commandes}** en **{N:Aucune}**: el coche se queda aparcado. Para que circule solo, une **{N:Au démarrage}** con el nodo **{N:Avancer}**: 5 = 5 metros por segundo, es decir, 18 km/h."),

 ('h2', "Ruido, polvo y velocímetro", 'bruit'),
 ('ul', [
  "**{N:Son du moteur...}**: el ruido del motor, apagado al principio. Lee [Motor, polvo y marcas](guide:objet#moteur).",
  "**{N:Poussière et traces...}**: ya encendido en el coche preparado.",
  "**{N:Compteur de vitesse}**: añádelo a tu escena HUD. Muestra la velocidad del objeto que sigue la cámara.",
 ]),
 ('img', 'voiture_4.jpg', "Salta desde la rampa"),

 ('h2', "Si no funciona", 'souci'),
 ('ul', [
  "**{N:Voiture} no está en la lista**: solo existe en una escena 3D.",
  "**Va hacia atrás cuando acelero**: la parte delantera de tu modelo está en el lado contrario. Dale la vuelta en un programa 3D o usa otro.",
  "**Atraviesa un muro**: pon el muro en **{N:Solide (ne bouge pas)}**.",
  "**La cámara no lo sigue**: en **{N:Réglages de la scène...}**, parte **{N:Caméra}**, elígelo en **{N:Suivre l'objet}**.",
  "**El coche de un proyecto antiguo no derrapa**: todavía es un personaje. En **{N:Comportement}**, elige **{N:Voiture}**.",
 ]),

 ('h2', "Para ir más lejos", 'plus'),
 ('p', "En **{N:Exemples}**, abre el proyecto en línea «Prueba de coche»: una rampa, un eslalon, cajas y baches. Lee también [Cámara de una escena 3D](guide:camera-3d) y [Comportamiento](guide:comportement)."),
]
