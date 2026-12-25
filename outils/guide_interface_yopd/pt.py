"""Guide « Boutons et interface » (YopD), en portugais. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Botões, controles e barras: a interface no YopD"
MENU = "Botões e interface"
SOUS_TITRE = "Guia · com capturas"
DESCRIPTION = "Colocar e ajustar os elementos de interface do YopD: botão com texto, controle deslizante, interruptor, barra de progresso, a cor e o estilo deles, com capturas."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopD, a partir da versão de teste 254."
PIED = "YopD · Botões e interface"
BLOCS = [
 ('h2', "Para que serve", 'but'),
 ('p', "Os elementos de interface são o que o jogador toca ou lê na tela: um botão, um controle deslizante, uma barra de vida, um contador."),

 ('h2', "Colocar um elemento", 'poser'),
 ('ol', [
  "Em uma cena 2D, toque em **{N:+ Ajouter}**.",
  "Escolha um elemento, por exemplo **{N:Bouton avec texte}**, **{N:Curseur}**, **{N:Interrupteur}**, **{N:Case à cocher}** ou **{N:Barre de progression}**.",
  "Arraste-o até o lugar, depois ajuste-o na janela **{N:Réglages}**, à direita.",
 ]),
 ('tip', "Se a câmera se move no seu jogo, marque **{N:Fixé à l'écran}**: o elemento fica no lugar na tela."),

 ('h2', "Ajustar um botão", 'bouton'),
 ('img', 'interface_1.jpg', "Os ajustes de um botão, na parte {N:Apparence}"),
 ('ul', [
  "**{N:Le texte}**: o que está escrito nele. O botão **{N:Modifier le texte...}** abre a janela grande, explicada em [Texto](guide:texte).",
  "**{N:Bouton ON / OFF}**: em Sim, o botão fica apertado, como um interruptor.",
  "**{N:Couleur}**: a cor do botão.",
 ]),

 ('h2', "Mudar o estilo", 'style'),
 ('p', "Embaixo da cor, o botão **{N:Style...}** abre uma pequena janela."),
 ('img', 'interface_2.jpg', "A janela de estilo de um botão"),
 ('ul', [
  "**{N:Couleur du texte}**: **{N:Auto}** escolhe sozinho letras claras ou escuras.",
  "**{N:Police}**: a letra do texto.",
  "**{N:Couleur du cadre}**: uma linha em volta do botão. Com espessura 0, não há linha.",
  "**Os cantos arredondados**: de quadrados a totalmente redondos.",
  "**{N:Image}**: uma imagem no botão, ao lado do texto, acima ou sozinha.",
 ]),
 ('p', "**{N:Style de départ}** deixa tudo como no começo."),
 ('p', "A partir da versão de teste 260, os outros elementos também têm o seu botão **{N:Style...}**, com ajustes próprios:"),
 ('ul', [
  "**{N:Barre de progression}**: moldura, cantos arredondados e **{N:Image}**: a barra vira a sua imagem, que aparece pouco a pouco.",
  "**{N:Interrupteur}** e **{N:Curseur}**: moldura, cantos arredondados, **{N:Couleur de la piste}** e **{N:Couleur du rond}**.",
  "**{N:Case à cocher}**: moldura, cantos arredondados e **{N:Couleur du signe}**.",
  "**{N:Étoiles}**: **{N:Étoiles vides}** e **{N:Image}**, para pôr o seu desenho no lugar da estrela.",
  "**{N:Joystick}**: **{N:Couleur de la boule}**, **{N:Image du socle}** e **{N:Image de la boule}**.",
  "**{N:Bouton d'action}**: cor do texto, fonte, moldura, **{N:Texte (vide = auto)}** e imagem.",
 ]),

 ('h2', "Um controle deslizante ou uma barra", 'curseur'),
 ('p', "**{N:Départ, min, max}**: o valor no começo do jogo, o menor e o maior."),
 ('img', 'interface_3.jpg', "Um controle que começa em 25, entre 0 e 100"),

 ('h2', "Escolher uma cor", 'couleur'),
 ('p', "Pegue uma cor pronta, deslize o dedo no quadrado grande ou escreva o código dela. O conta-gotas pega uma cor da cena."),
 ('img', 'interface_4.jpg', "A escolha da cor, aberta a partir de {N:Couleur}"),

 ('h2', "Ligá-los com nós", 'noeuds'),
 ('ul', [
  "**{N:Au clic sur un objet}**: o jogador toca em um botão.",
  "**{N:Quand un élément d'interface change}**: o jogador mudou um interruptor, uma caixa ou um controle deslizante.",
  "**{N:Valeur d'un objet}**, ajustado em **{N:Progression}**: ler o valor de um controle deslizante ou de uma barra.",
  "**{N:Modifier la progression}**: encher ou esvaziar uma barra.",
 ]),

 ('h2', "Se não funcionar", 'souci'),
 ('ul', [
  "**O botão não faz nada**: ele precisa de um nó **{N:Au clic sur un objet}**.",
  "**O botão está escondido**: dê a ele um **Z** maior.",
  "**Nenhum botão para o estilo**: atualize o YopD (versão de teste 260 ou mais recente). Ele não existe em uma cena 3D.",
 ]),

 ('h2', "Para ir mais longe", 'plus'),
 ('p', "Para o lugar, o tamanho e a opacidade, leia [Ajustes de um objeto](guide:objet). Para guardar uma pontuação ou uma escolha, leia [Variáveis](guide:variables)."),
]
