"""Guide « Les réglages d'un objet » (YopNext), en portugais. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Os ajustes de um objeto no YopNext"
MENU = "Ajustes de um objeto"
SOUS_TITRE = "Guia · com capturas"
DESCRIPTION = "A janela “Ajustes” do YopNext, em 2D e em 3D: mudar o lugar, o tamanho, a imagem, a cor e a opacidade de um objeto, seu material, e dar a ele um som de motor."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopNext, a partir da versão de teste 254. As capturas estão em inglês."
PIED = "YopNext · Ajustes de um objeto"
BLOCS = [
 ('h2', "Para que serve", 'but'),
 ('p', "Cada objeto da sua cena tem seus próprios ajustes: o nome, o lugar, o tamanho, a aparência, o jeito de se mover. Tudo está na janela **{N:Réglages}**, à direita."),

 ('h2', "Abrir a janela", 'ouvrir'),
 ('ol', [
  "Toque em um objeto na cena, ou no nome dele na lista **{N:Objets de la scène}** à esquerda.",
  "Deslize o dedo na janela para ver o resto. Toque em um título amarelo para fechar ou abrir uma parte.",
 ]),
 ('img', 'objet_1.jpg', "No alto, o nome do objeto. Embaixo, as partes {N:Place}, {N:Apparence}, {N:Comportement} e {N:Variables}"),
 ('tip', "Não há nada para confirmar: cada mudança aparece na hora na cena."),

 ('h2', "O nome, a imagem e a etiqueta", 'nom'),
 ('ul', [
  "**O lápis**: mudar o nome. Os nós que usam o objeto acompanham sozinhos.",
  "**O quadro**: escolher outra imagem, ou outro modelo em 3D. O objeto mantém o lugar, os ajustes e os nós.",
  "**O pincel** (em 2D): corrigir a imagem com a ferramenta [Retoque](guide:retouche).",
  "**{N:Tag}**: uma etiqueta para colocar objetos em um grupo, por exemplo “inimigo”. Um só nó pode então agir no grupo inteiro.",
 ]),
 ('img', 'objet_3.jpg', "O quadro está aceso: toque em uma imagem da faixa, ela substitui a do objeto"),

 ('h2', "{N:Place}", 'place'),
 ('ul', [
  "**{N:Position}**: onde fica o meio do objeto. X vai da esquerda para a direita, Y de baixo para cima.",
  "**{N:Largeur, hauteur}**: o tamanho. Enquanto a pequena **corrente** está acesa, a imagem não se deforma. Apague-a para mudar um só número.",
  "**{N:Rotation (degrés)}**: digite um ângulo, ou deslize o controle. 90 = um quarto de volta. Em 3D, mais duas linhas inclinam o objeto: leia [Mover, girar, inclinar](guide:bandeau).",
  "**Z** (em 2D): quem passa na frente. O maior número é desenhado na frente; + e − mudam um passo.",
 ]),
 ('tip', "Mais rápido com o dedo: arraste o objeto para movê-lo, os quadrados para o tamanho, o círculo para girá-lo. As caixas servem para ser preciso."),

 ('h2', "{N:Apparence}", 'apparence'),
 ('img', 'objet_2.jpg', "A parte {N:Apparence} de uma imagem, em 2D"),
 ('ul', [
  "**{N:Visible}**: desmarque para esconder o objeto no começo do jogo. O nó **{N:Montrer}** vai fazê-lo aparecer.",
  "**{N:Fixé à l'écran}** (em 2D): o objeto fica no lugar mesmo quando a câmera se move. Marque para uma pontuação ou um botão.",
  "**{N:Opacité}**: 100 % = normal, 0 % = não dá mais para ver.",
  "**{N:Miroir}** e **{N:Tête en bas}** (em 2D): virar a imagem.",
  "**{N:Animation au repos}**: o que o objeto toca quando não faz nada, se ele tiver várias animações.",
  "**{N:Couleur}**: tinge a imagem. Em branco, ela mantém suas cores de verdade.",
 ]),

 ('h2', "Um objeto 3D", 'trois-d'),
 ('img', 'objet_4.jpg', "Uma forma 3D: ela tem largura, altura e profundidade"),
 ('ul', [
  "**{N:Position}** tem as caixas X e Z. Para a altura, arraste a **seta verde** na cena.",
  "Uma forma (cubo, bola...) tem três medidas. Um modelo tem **{N:Taille (%)}**: 200 = duas vezes maior.",
  "**{N:Fait de l'ombre}**: desmarque nos objetos pequenos e numerosos, o jogo ficará mais fluido.",
 ]),

 ('h2', "{N:Matières} (em 3D)", 'matieres'),
 ('p', "Toque na **bola brilhante**, ao lado do quadro. À esquerda você vê o objeto: gire-o com o dedo e experimente de dia ou de noite."),
 ('img', 'objet_5.jpg', "Os materiais de um cubo"),
 ('ul', [
  "**{N:Modèle tout prêt}**: cromo, ouro, vidro, borracha... É o jeito mais rápido de começar.",
  "**{N:Brillance}** e **{N:Métal}**: de fosco a espelho.",
  "**{N:Lumière propre}**: o objeto brilha até no escuro. **{N:Transparence}**: dá para ver através dele.",
  "**{N:Forme simple}**, para uma forma, ou **{N:Comme dans le fichier}**, para um modelo: deixar tudo como antes.",
 ]),
 ('tip', "Em uma forma, o material muda só este objeto. Em um modelo, muda todos os objetos feitos com esse modelo."),

 ('h2', "Motor, poeira e marcas de pneus", 'moteur'),
 ('p', "Na parte **{N:Comportement}**, toque em **{N:Son du moteur...}** e escolha um motor: carro, caminhão, moto, kart... Aparecem outros ajustes. **{N:▶ Écouter}** e **{N:Accélérer}** deixam você ouvir na hora."),
 ('img', 'objet_6.jpg', "A janela do motor: o som segue a velocidade do objeto durante o jogo"),
 ('p', "Em 3D, **{N:Poussière et traces...}** coloca terra, fumaça ou neve sob as rodas, e marcas no chão. **{N:Faire déraper}** mostra o resultado sem iniciar o jogo."),
 ('img', 'objet_7.jpg', "A escolha da poeira"),
 ('p', "Os outros ajustes desta parte estão no guia [Comportamento](guide:comportement)."),

 ('h2', "Desfazer um erro", 'annuler'),
 ('p', "No topo da tela, ao lado das abas, há duas setas: **↶** desfaz o que acabou de ser feito, **↷** refaz (a partir do teste 259). Elas funcionam nas páginas **{N:Scène}** e **{N:Nœuds}**, com as variáveis e com as histórias, até 60 vezes seguidas."),
 ('p', "Cada ferramenta (música, animação, partículas…) tem as suas próprias setas. Um arquivo apagado (imagem, som…) não volta."),

 ('h2', "Se não funcionar", 'souci'),
 ('ul', [
  "**O objeto está invisível**: veja se **{N:Visible}** está marcado, e depois se **{N:Opacité}** não está em 0 %.",
  "**O objeto está escondido por outro**: em 2D, dê a ele um **Z** maior.",
  "**A imagem está deformada**: acenda a corrente antes de mudar o tamanho.",
  "**A cor não é a certa**: uma imagem é tingida. Escolha o branco para recuperar as cores dela.",
  "**O ângulo não muda durante o jogo**: é o ângulo inicial. Para fazer o objeto girar, use o nó **{N:Tourner}**.",
 ]),

 ('h2', "Para ir mais longe", 'plus'),
 ('p', "Para dar uma vida ou pontos a um objeto, leia [As variáveis](guide:variables). Para ajustar a cena inteira, leia [Os ajustes da cena](guide:scene)."),
]
