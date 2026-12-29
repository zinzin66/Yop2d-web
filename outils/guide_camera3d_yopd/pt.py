"""Guide « Caméra d'une scène 3D » (YopNext), langue : pt. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Ajustar a câmera de uma cena 3D no YopNext"
MENU = "Câmera de uma cena 3D"
SOUS_TITRE = "Guia · com capturas"
DESCRIPTION = "Escolher a vista de um jogo 3D no YopNext: atrás do herói, pelos olhos dele, de cima ou como no editor, sem nenhum nó."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopNext, a partir da versão de teste 254. As capturas estão em francês."
PIED = "YopNext · Câmera de uma cena 3D"
BLOCS = [
 ('h2', "Para que serve", 'but'),
 ('p', "Você escolhe como o jogador vê seu jogo 3D: atrás do herói, pelos olhos dele, de cima... **Nenhum nó** é necessário."),

 ('h2', "Abrir a janela", 'ouvrir'),
 ('img', 'camera3d_1.jpg', "O botão {N:Réglages de la scène...} fica à direita, embaixo do tag do objeto"),
 ('ol', [
  "Na janela **{N:Réglages}**, à direita, toque em **{N:Réglages de la scène...}** e depois na aba **{N:Caméra}**.",
  "Em **{N:Suivre l'objet}**, escolha seu herói ou seu carro.",
  "Em **{N:Vue}**, escolha uma das 4 vistas e inicie o jogo para ver.",
 ]),

 ('h2', "As 4 vistas", 'vues'),
 ('ul', [
  "**{N:Comme dans l'éditeur}**: a câmera mantém o ângulo que você tem no editor e segue o objeto.",
  "**{N:Derrière lui}**: a câmera fica nas costas dele e gira com ele. Prática para uma corrida ou uma aventura.",
  "**{N:Dans ses yeux}**: vemos o que ele vê. Prática para explorar ou para um jogo de tiro.",
  "**{N:De dessus}**: a câmera olha para o chão, bem acima dele. Prática para um labirinto.",
 ]),
 ('img', 'camera3d_3.jpg', "O menu {N:Vue} e suas 4 opções"),
 ('tip', "Experimente uma por uma e fique com a que você gostar. A distância se adapta sozinha ao tamanho do objeto."),

 ('h2', "Ver mais largo ou mais longe", 'champ'),
 ('img', 'camera3d_2.jpg', "A aba {N:Caméra} de uma cena 3D"),
 ('ul', [
  "**{N:Champ de vision}**: um número grande mostra mais cenário, um pequeno dá um zoom. No início: 50°.",
  "**{N:Distance de vue}**: além dela, o cenário não é mais desenhado. Um número pequeno pode deixar o jogo mais fluido. No início: 300 m.",
 ]),

 ('h2', "Escolher a vista inicial", 'depart'),
 ('p', "Estes botões servem quando **{N:Suivre l'objet}** está em **{N:Aucun}**, ou com a vista **{N:Comme dans l'éditeur}**. Sem eles, o jogo começa na vista que você tem no editor ao tocar em Jogar."),
 ('ul', [
  "**{N:Garder la vue actuelle}**: primeiro coloque a vista como quiser na cena. O jogo sempre vai começar dali.",
  "**{N:Revoir la vue gardée}**: o editor volta para essa vista.",
  "**{N:Oublier la vue gardée}**: o jogo volta a começar na vista do editor.",
 ]),

 ('h2', "Mudar de vista durante o jogo", 'jeu'),
 ('p', "O nó **{N:Vue de la caméra (3D)}** muda a vista quando você quiser, por exemplo ao tocar em um botão. Ele tem as mesmas opções; **{N:Vue normale}** deixa a câmera de novo como no editor."),

 ('h2', "Girar a câmera com o dedo", 'doigt'),
 ('p', "A partir do teste 278: um polegar faz o herói andar, o outro gira a câmera em volta dele."),
 ('ol', [
  "Na aba **{N:Caméra}**, marque **{N:Tourner la caméra au doigt}**.",
  "Inicie o jogo: um polegar no joystick, o outro desliza em qualquer outro lugar da tela.",
 ]),
 ('img', 'camera3d_4.jpg', "Um polegar no joystick, o outro deslizando: a câmera gira em volta do cavaleiro"),
 ('ul', [
  "**A câmera sempre segue o herói**, e o joystick o leva para onde ela olha.",
  "**Vistas possíveis**: **{N:Comme dans l'éditeur}**, **{N:Derrière lui}** e **{N:Dans ses yeux}**. Com **{N:De dessus}**, o dedo não gira nada.",
  "**Perto de uma parede sólida**, a câmera se aproxima ou sobe acima do herói. Um objeto que não é sólido não a detém.",
  "**Durante o jogo**: o nó **{N:Caméra au doigt}**, com a opção **{N:Autour du héros (3D)}**, liga isso quando você quiser; **{N:Non}** desliga.",
 ]),

 ('h2', "Uma câmera que respira", 'respiration'),
 ('p', "Em um jogo de terror, a vista pode subir e descer devagar, como uma respiração. Com a vista **{N:Dans ses yeux}**, a câmera fica na altura dos olhos do herói: se ele crescer um pouquinho, a vista sobe."),
 ('img', 'camera3d/{langue}/respiration.png', "O herói cresce por 2 segundos e depois volta ao seu tamanho"),
 ('ul', [
  "**{N:Répéter toutes les}**: `4` segundos, e `0` vezes para nunca parar. Ligue a saída **{N:chaque}**. A primeira respiração começa depois de 4 segundos.",
  "**{N:Grandir en douceur}**: escolha seu herói. Tamanho `1.05` para subir, depois `1` para descer. Mais discreto: `1.02`. Mais forte: `1.08`.",
  "Para um herói sem fôlego, coloque `2` segundos em **{N:Répéter toutes les}** e `1` segundo nos outros três nós. Guarde esta regra: **{N:Répéter toutes les}** dura o dobro dos outros.",
 ]),
 ('tip', "Para um momento de medo, acrescente o nó **{N:Tremblement}**: é um solavanco, não um movimento suave. Nenhum nó inclina a câmera por enquanto."),

 ('h2', "Se não funcionar", 'souci'),
 ('ul', [
  "**A vista escolhida não muda nada**: **{N:Suivre l'objet}** ficou em **{N:Aucun}**.",
  "**Nada se move no editor**: é normal, a vista escolhida só aparece com o jogo iniciado.",
  "**A vista muda sozinha no jogo**: um nó de câmera age depois deste ajuste, e o nó ganha.",
  "**O cenário some ao longe**: aumente **{N:Distance de vue}** e veja também a névoa na aba **{N:Ambiance}**.",
 ]),

 ('h2', "Para ir mais longe", 'plus'),
 ('p', "Para o céu, o sol e a névoa, leia [Os ajustes da cena](guide:scene). Para mover seu herói, leia [O comportamento de um objeto](guide:comportement)."),
]
