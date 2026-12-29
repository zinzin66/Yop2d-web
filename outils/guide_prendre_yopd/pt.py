"""Guide « Prendre, tenir et lancer un objet » (YopNext), langue : pt. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Pegar, segurar e lançar um objeto no YopNext"
MENU = "Pegar e lançar um objeto"
SOUS_TITRE = "Guia · com capturas"
DESCRIPTION = "Pegar um objeto, segurá-lo na mão e lançá-lo em arco no YopNext, em 2D, em 3D e em primeira pessoa, com os nós em imagens."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopNext, a partir da versão de teste 280."
PIED = "YopNext · Pegar e lançar um objeto"
BLOCS = [
 ('p', "O herói toca numa bola: ele a pega. O jogador toca num botão: a bola sai voando. O método é o mesmo em 2D e em 3D."),
 ('img', 'prendre_1.jpg', "Em 2D: a bola na mão, depois lançada"),

 ('h2', "Preparar os objetos", 'objets'),
 ('p', "O truque: usamos **três bolas**, e o jogador acha que só existe uma."),
 ('ul', [
  "**ball**: a que se pega. Escreva `ball` na caixa **{N:Tag}** dela.",
  "**held ball**: coloque-a onde o herói deve segurá-la, bem ao lado dele.",
  "**ball to throw**: ponha-a no chão, longe do jogo. Em **{N:Comportement}**, escolha **{N:Tombe (gravité)}**. Não dê etiqueta a ela.",
 ]),
 ('p', "Crie também uma [variável](guide:variables) `holding`, que começa em `0`. `0` = a mão está vazia, `1` = o herói segura a bola."),
 ('p', "No início do jogo, a bola da mão se prende ao herói e se esconde:"),
 ('img', 'prendre/{langue}/debut.png', "A bola vai seguir o herói por toda parte"),

 ('h2', "Pegar", 'ramasser'),
 ('p', "O herói toca na bola: ela some, e aparece a da mão dele."),
 ('img', 'prendre/{langue}/ramasser.png', "**{N:Si variable}**: ele não pega nada se a mão já estiver cheia"),
 ('p', "Em **{N:Détruire}**, escolha **{N:L'objet concerné}**: é a bola tocada. Assim você pode colocar várias bolas com a mesma etiqueta."),

 ('h2', "Lançar em 2D", 'lancer-2d'),
 ('img', 'prendre/{langue}/lancer_2d.png', "Uma cópia da bola sai na frente do herói e sobe um pouco"),
 ('ul', [
  "**{N:Bouton appuyé}**: o YopNext coloca sozinho o botão **{N:Action}** na tela. Para mudá-lo, leia [Botões e interface](guide:interface#hud).",
  "**{N:Tirer}**: quanto maior a velocidade, mais longe vai a bola.",
  "**{N:Pousser (angle, force)}**: `90` = para cima. Quanto maior a força, mais a bola sobe. Para um lançamento reto, tire este nó.",
  "**{N:Attendre}** e depois **{N:Donner un tag}**: após meio segundo, dá para pegar a bola de novo.",
 ]),

 ('h2', "Lançar em 3D", 'lancer-3d'),
 ('p', "É a mesma sequência, com dois nós diferentes:"),
 ('img', 'prendre/{langue}/lancer_3d.png', "A cópia aparece na mão, depois é lançada"),
 ('ul', [
  "**{N:Faire apparaître}**: a cópia sai da bola da mão.",
  "**{N:Régler la vitesse (3D)}**: **{N:Devant}** = a distância, **{N:Vers le haut}** = o arco. Para um lançamento reto, ponha `0` ou `1` para cima.",
 ]),
 ('att', "Em 3D, dê à bola da mão a mesma **{N:Rotation (degrés)}** do herói. Senão, a bola sai para o lado ou para trás."),

 ('h2', "Ver o objeto em primeira pessoa", 'yeux'),
 ('p', "Em [Ajustes da cena, aba Câmera](guide:camera-3d#vues), siga o seu herói e escolha a vista **{N:Dans ses yeux}**."),
 ('img', 'prendre_2.jpg', "Em 3D, pelos olhos do herói: a bola na mão, depois lançada"),
 ('p', "Depois ajuste a bola da mão. Ela terá essa aparência durante todo o jogo:"),
 ('ul', [
  "**{N:Position}**: coloque-a na frente do herói, um pouco de lado. Para a altura, arraste a seta verde.",
  "**{N:Rotation (degrés)}**: gire-a. Para inclinar, leia [Mover, girar, inclinar](guide:bandeau).",
  "**{N:Taille (%)}** para um modelo, ou os três tamanhos para uma forma.",
 ]),
 ('tip', "Rode o jogo para ver e depois corrija. Com um personagem, muitas vezes é preciso pôr o objeto bem na frente dele, a uns 3 metros: mais perto, a câmera não o vê."),
 ('p', "O seu objeto precisa ficar virado de outro jeito que o herói, como uma espada? Adicione um cubo pequeno, virado como o herói. Prenda-o e esconda-o também no início do jogo. Depois escolha esse cubo em **{N:Faire apparaître}**, no lugar da bola da mão."),

 ('h2', "Esconder o corpo do herói", 'corps'),
 ('p', "Com a vista **{N:Dans ses yeux}**, normalmente não se vê o corpo. Se ele atrapalhar mesmo assim, deixe-o transparente:"),
 ('img', 'prendre/{langue}/corps.png', "O herói está invisível, mas ainda pode pegar coisas"),
 ('p', "Para tirar também a sombra, desmarque **{N:Fait de l'ombre}** nos ajustes dele."),
 ('att', "Não use **{N:Cacher}** no herói: um objeto escondido não toca em mais nada, então ele não poderia pegar nada."),

 ('h2', "Se não funcionar", 'souci'),
 ('ul', [
  "**Ele não pega nada**: veja se a etiqueta está escrita igual na bola e no nó.",
  "**Ele pega a bola de novo assim que a lança**: a bola para lançar não deve ter etiqueta, e é preciso o nó **{N:Attendre}**.",
  "**A bola fica no ar**: dê à bola para lançar o comportamento **{N:Tombe (gravité)}**.",
  "**Não se vê a bola da mão**: afaste-a um pouco na frente do herói.",
 ]),
]
