"""Guide « Réglages de la scène » (YopNext), en portugais. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Os ajustes da cena no YopNext"
MENU = "Ajustes da cena"
SOUS_TITRE = "Guia · com capturas"
DESCRIPTION = "A janela de ajustes da cena do YopNext: imagens por segundo, câmera que segue o herói, fundo, céu, gravidade, música e estilo da imagem, sem nenhum nó."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopNext, a partir da versão de teste 254. As capturas estão em inglês."
PIED = "YopNext · Ajustes da cena"
BLOCS = [
 ('h2', "Para que serve", 'but'),
 ('p', "Esta janela ajusta o que diz respeito a **toda a cena** e não a um só objeto: a câmera, o fundo, a gravidade, a música, as cores da imagem."),

 ('h2', "Abrir a janela", 'ouvrir'),
 ('ol', [
  "Na janela **{N:Réglages}**, à direita, toque em **{N:Réglages de la scène...}**, no alto. O botão está lá mesmo sem nenhum objeto escolhido.",
  "Toque em uma das 5 abas: **{N:Affichage}**, **{N:Caméra}**, **{N:Ambiance}**, **{N:Physique, son}** ou **{N:Image}**.",
 ]),
 ('img', 'scene_1.jpg', "O botão {N:Réglages de la scène...} fica logo abaixo do nome e da tag do objeto"),
 ('tip', "É o estado **no começo** da cena. Um nó pode mudá-lo depois, durante o jogo, e quem manda é o nó."),

 ('h2', "{N:Affichage}", 'affichage'),
 ('p', "Atenção: esta aba vale para **todo o jogo**; as outras, só para a cena aberta."),
 ('img', 'scene_2.jpg', "A aba {N:Affichage}"),
 ('ul', [
  "**{N:Images par seconde}**: **{N:Maximum}** para ficar o mais fluido, 60 ou 30 para gastar menos bateria.",
  "**{N:Montrer les images par seconde}**: um pequeno contador durante o jogo, prático para ver se está lento.",
  "**{N:Le joueur peut changer la qualité}**: uma engrenagem aparece durante o jogo, e o próprio jogador escolhe.",
  "**{N:Qualité 3D}** (em 3D): com **{N:Automatique}**, a qualidade baixa sozinha se o aparelho tiver dificuldade.",
 ]),

 ('h2', "{N:Caméra}", 'camera'),
 ('p', "Para a câmera seguir seu herói, escolha-o em **{N:Suivre l'objet}**. É só isso."),
 ('img', 'scene_3.jpg', "A aba {N:Caméra} de uma cena 2D"),
 ('img', 'scene_6.jpg', "A aba {N:Caméra} de uma cena 3D"),
 ('ul', [
  "**{N:Vue}** (em 3D): **{N:Comme dans l'éditeur}**, **{N:Derrière lui}**, **{N:Dans ses yeux}** ou **{N:De dessus}**. Primeiro é preciso escolher um objeto para seguir.",
  "**{N:Champ de vision}** (em 3D): um número grande mostra mais cenário, um pequeno aproxima.",
  "**{N:Distance de vue}** (em 3D): além dela, o cenário não é mais desenhado.",
  "**{N:Garder la vue actuelle}** (em 3D): o jogo sempre começará pela vista que você tem agora no editor.",
 ]),
 ('p', "Para saber tudo sobre as 4 vistas, leia [Câmera de uma cena 3D](guide:camera-3d)."),

 ('h2', "{N:Ambiance}", 'ambiance'),
 ('p', "**Em 2D**, há um só ajuste: **{N:Fond pendant le jeu}**. Toque em **{N:Changer}** para pegar uma cor diferente do preto. Você vai vê-la ao iniciar o jogo."),
 ('p', "**Em 3D**, escolha primeiro um céu nas miniaturas: a luz e a névoa se ajustam sozinhas com ele. Depois você pode retocar:"),
 ('img', 'scene_7.jpg', "A aba {N:Ambiance} de uma cena 3D"),
 ('ul', [
  "**{N:Ciel}**: a cor do céu, se você escolheu **{N:Couleur unie}**.",
  "**{N:Lumière générale}**: a luz nas áreas de sombra.",
  "**{N:Brouillard}**: de **{N:Aucun}** até densa.",
  "**{N:Soleil}**: a altura, a direção e a força. Baixo no horizonte, faz sombras longas.",
 ]),

 ('h2', "{N:Physique, son}", 'physique'),
 ('p', "Aqui você ajusta como os objetos caem e o que se ouve."),
 ('img', 'scene_4.jpg', "A aba {N:Physique, son}"),
 ('ul', [
  "**{N:Gravité}**: quanto maior o número, mais rápido tudo cai. 0 = tudo flutua.",
  "**{N:Musique}**: uma música dos seus Assets, **{N:Silence}**, ou **{N:Rien ne change}** para manter a da cena anterior.",
  "**{N:Volume}**: o volume da música.",
 ]),

 ('h2', "{N:Image}", 'image'),
 ('p', "Esta aba muda as cores da imagem inteira, como no cinema. Comece por **{N:Style tout prêt}**, por exemplo **{N:Cinéma}** ou **{N:Rêve}**, e depois retoque os controles se quiser."),
 ('img', 'scene_5.jpg', "A aba {N:Image} e sua primeira página, {N:Couleurs et netteté}"),
 ('ul', [
  "**{N:Bords lissés}**: as bordas dos objetos ficam menos serrilhadas.",
  "**{N:Exposition}**: a imagem fica mais clara ou mais escura.",
  "**{N:Saturation}**: 100 = normal, 0 = preto e branco.",
  "**{N:Température}**: à esquerda, cores frias; à direita, cores quentes.",
  "**{N:Lumières et objectif}**: a segunda página, com o brilho das luzes, os cantos escuros, o grão e o desfoque de velocidade (visível só durante o jogo).",
 ]),
 ('tip', "Para tirar tudo de uma vez, escolha o estilo **{N:Aucun effet}**."),

 ('h2', "Se não funcionar", 'souci'),
 ('ul', [
  "**A câmera não segue o herói**: **{N:Suivre l'objet}** ficou em **{N:Aucun}**, ou um nó muda a câmera.",
  "**O fundo continua preto durante o jogo**: em 2D, mude **{N:Fond pendant le jeu}** na aba **{N:Ambiance}**.",
  "**Não se ouve a música**: veja **{N:Musique}** e **{N:Volume}**, depois o som do aparelho.",
  "**O jogo está lento**: escolha o estilo **{N:Aucun effet}** e, em 3D, coloque **{N:Qualité 3D}** em **{N:Basse}**.",
 ]),

 ('h2', "Para ir mais longe", 'plus'),
 ('p', "Para ajustar um só objeto, leia [O comportamento de um objeto](guide:comportement). Para compor sua música, leia [Criar uma música](guide:musique)."),
]
