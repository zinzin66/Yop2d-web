"""Guide « Zone de contact » (YopNext), langue es. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Ajustar la zona de contacto de un objeto"
MENU = "Zona de contacto"
SOUS_TITRE = "Guía · con capturas"
DESCRIPTION = "En YopNext, la herramienta Zona de contacto indica dónde una imagen toca de verdad a las demás: rectángulo, círculo, contorno automático o puntos a mano. Se acabaron los contactos en el vacío alrededor del dibujo."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión de prueba 286."
PIED = "YopNext · Zona de contacto"
BLOCS = [

 ('h2', "Para qué sirve", 'but'),
 ('p', "Una imagen siempre es un rectángulo, pero tu dibujo no lo llena. La **zona de contacto** es la parte que toca de verdad: una pelota se para en el dibujo y no en el vacío de alrededor. Ya no hace falta esconder un círculo invisible detrás de tu personaje."),

 ('h2', "1. Abrir la herramienta", 'ouvrir'),
 ('p', "Hay tres caminos y llevan a la misma pantalla (solo en 2D):"),
 ('ul', [
  "Desde un objeto: tócalo y luego toca el icono con puntos en las esquinas, arriba en la ventana **{N:Réglages}**. El botón **{N:Zone de contact...}** también está en la parte **{N:Comportement}**.",
  "Desde el menú: **{N:Outils}** y luego **{N:Zone de contact...}**.",
  "Desde tus imágenes: **{N:Outils}**, **{N:Assets...}**, toca una imagen y luego **{N:Zone}**.",
 ]),
 ('img', 'zone_1.jpg', "El icono arriba a la derecha y el botón {N:Zone de contact...} en la parte {N:Comportement}"),

 ('h2', "2. Elegir una forma", 'forme'),
 ('ul', [
  "**{N:Rectangle}**: arrastra los círculos blancos. **{N:Serrer sur le dessin}** le da enseguida el tamaño correcto.",
  "**{N:Rond}**: la mejor opción para una pelota o un personaje redondo.",
  "**{N:Automatique}**: YopNext sigue el contorno del dibujo, sin la parte transparente. **{N:Simple}**, **{N:Moyen}** o **{N:Précis}** ajusta el detalle.",
  "**{N:À la main}**: tú mismo colocas los puntos.",
 ]),
 ('img', 'zone_2.jpg', "{N:Automatique} ha seguido el dibujo en L: el hueco ya no cuenta"),
 ('tip', "No hay nada que guardar: todo se conserva al momento. ¿Un error? Toca **↶**."),

 ('h2', "3. Colocar los puntos a mano", 'points'),
 ('p', "Empieza con **{N:Automatique}** y luego toca **{N:Retoucher les points}**: solo te queda corregir."),
 ('ul', [
  "Arrastra un punto para moverlo.",
  "Toca un pequeño **+** entre dos puntos para añadir uno.",
  "Elige un punto y toca **{N:Enlever le point}**.",
  "Con dos dedos haces zoom para ser más preciso.",
 ]),
 ('img', 'zone_3.jpg', "El punto naranja es el que se está moviendo"),

 ('h2', "4. ¿Todas las imágenes o un solo objeto?", 'qui'),
 ('p', "La zona se guarda con la imagen: todos los objetos que la muestran la usan, eso es **{N:Cette image partout}**. Si abres la herramienta desde un objeto, puedes elegir **{N:Cet objet seulement}**: los demás no cambian."),

 ('h2', "5. Probar sin iniciar el juego", 'essayer'),
 ('p', "Toca **{N:Essayer}** y arrastra la pelota naranja contra tu dibujo: YopNext te dice si toca. **{N:Faire tomber des balles}** muestra cómo ruedan encima."),
 ('img', 'zone_4.jpg', "La pelota naranja está sobre la zona: toca"),

 ('h2', "Conviene saber", 'savoir'),
 ('ul', [
  "**Personaje de plataformas**: mejor un círculo o un rectángulo. Con un contorno preciso puede engancharse en las esquinas pequeñas.",
  "**Personaje animado**: una sola zona sirve para todas sus imágenes.",
  "**Imagen nueva**: la primera vez que la colocas, YopNext pone un rectángulo ajustado al dibujo. Las imágenes que ya usa tu proyecto no cambian.",
  "**El dedo**: **{N:Au clic sur un objet}** reacciona siempre en toda la imagen.",
 ]),

 ('h2', "Si no funciona", 'souci'),
 ('ul', [
  "**Se atraviesa el objeto**: está en **{N:Décor (traversable)}**. Elige **{N:Solide (ne bouge pas)}** en la parte **{N:Comportement}**.",
  "**No pasa nada al tocarse**: la zona solo da la forma. Es el nodo **{N:Quand se touchent}** el que hace que ocurra algo.",
 ]),

 ('h2', "Para ir más lejos", 'plus'),
 ('p', "Elige cómo se mueve tu objeto con [el comportamiento](guide:comportement) o quita el fondo de tu imagen con [Retoque](guide:retouche)."),
]
