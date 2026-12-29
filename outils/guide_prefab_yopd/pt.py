"""Guide « Prefab » (YopNext), en portugais. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Criar um prefab no YopNext"
MENU = "Prefab"
SOUS_TITRE = "Guia · com capturas"
DESCRIPTION = "No YopNext, um prefab é uma cena transformada em um único objeto: um personagem com seu nome, um inimigo, um botão... Você cria uma vez e coloca onde quiser, com seus nós."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopNext, a partir da versão de teste 254. As capturas estão em francês."
PIED = "YopNext · os prefabs"
BLOCS = [
 ('h2', "Para que serve", 'but'),
 ('p', "Um **prefab** é uma pequena cena que você coloca dentro de outra **como um único objeto**. Você cria seu inimigo, seu botão ou seu personagem **uma só vez** e coloca quantas vezes quiser. As imagens, os textos, os nós e as variáveis vêm junto."),
 ('p', "O exemplo deste guia: um personagem com o nome acima da cabeça. Quando o personagem se move, o nome acompanha."),

 ('h2', "1. Preparar a cena do prefab", 'preparer'),
 ('ol', [
  "Toque no nome da cena, no alto da tela: a janela **{N:Scènes}** se abre. Toque em **{N:+ Scène 2D}**.",
  "Toque em **{N:Renommer...}** e dê um nome claro, por exemplo “player”: será o nome do prefab.",
  "Nessa cena, coloque primeiro o **personagem**, depois o **texto** acima da cabeça dele. Acrescente nós se precisar.",
  "Abra de novo a janela **{N:Scènes}**, escolha sua cena e toque em **{N:→ Prefab}**. Pronto.",
 ]),
 ('img', 'prefab_1.jpg', "A cena “player” e a janela {N:Scènes}: o botão {N:→ Prefab} fica à direita"),
 ('att', "Coloque o personagem **primeiro**. É o primeiro objeto da cena que conduz: durante o jogo, todos os outros o seguem."),

 ('h2', "2. Colocar o prefab no seu jogo", 'poser'),
 ('ol', [
  "Abra a cena do seu jogo e toque em **{N:+ Ajouter...}**.",
  "Na família **{N:Prefabs}**, escolha **{N:Prefab (une scène posée ici)}** e toque em **{N:Ajouter}**.",
  "Uma faixa se abre embaixo com todos os seus prefabs. Toque no seu: ele chega no meio da vista, na frente do que já está lá.",
 ]),
 ('img', 'prefab_2.jpg', "A família {N:Prefabs} da janela de adicionar"),
 ('img', 'prefab_3.jpg', "A faixa dos prefabs, embaixo. Na lista, “player” ocupa uma única linha"),

 ('h2', "3. Um único bloco", 'bloc'),
 ('p', "O prefab colocado se comporta como **um único objeto**. Uma moldura laranja o envolve. Se você o arrasta, gira ou aumenta, tudo o que ele contém acompanha."),
 ('img', 'prefab_4.jpg', "O bloco “player” aberto: a imagem e o texto aparecem abaixo dele"),
 ('ul', [
  "**O pequeno “+”** no fim da linha mostra os objetos que ele contém, “−” os guarda. Toque em um deles para ajustá-lo ou movê-lo **sozinho**.",
  "**{N:Dupliquer}** coloca o prefab uma segunda vez, bem ao lado, com seus nós.",
  "**{N:Supprimer}** remove o bloco inteiro.",
  "**{N:Défaire}** desfaz o bloco: seus objetos voltam a ser objetos comuns.",
 ]),

 ('h2', "4. Durante o jogo", 'jeu'),
 ('p', "O botão **{N:En jeu : ensemble}** já vem ligado: quando o personagem anda, o nome anda com ele, **sem nenhum nó**."),
 ('img', 'prefab_5.jpg', "O jogo rodando: o nome fica acima do personagem"),
 ('p', "Quer que cada objeto se mova por conta própria? Toque nesse botão: ele vira **{N:En jeu : libres}**."),
 ('att', "Os objetos seguem os **deslocamentos** do primeiro. Se ele girar ou mudar de tamanho durante o jogo, os outros não fazem o mesmo."),

 ('h2', "5. Modificar um prefab", 'modifier'),
 ('p', "Abra a cena dele, mude o que quiser e pronto: na próxima vez que você colocar o prefab, ele estará atualizado."),
 ('att', "As cópias **já colocadas** não mudam. Apague-as e coloque o prefab de novo para ter a nova versão."),

 ('h2', "Algumas ideias", 'idees'),
 ('ul', [
  "**Um personagem e sua vida**: no texto, escreva `{life}` para mostrar a variável “life”. O número fica acima da cabeça dele.",
  "**Um inimigo**: a imagem e os nós que o fazem andar. Coloque-o dez vezes na sua fase.",
  "**Um botão de menu**: o fundo, o texto e o nó que troca de cena, prontos para todas as suas telas.",
 ]),

 ('h2', "Se não funcionar", 'souci'),
 ('ul', [
  "**Os objetos se movem separadamente**: esse prefab foi colocado antes da versão de teste 254. Apague os objetos dele e coloque-o de novo.",
  "**O prefab está cinza na faixa**: um prefab 2D vai em uma cena 2D, um prefab 3D em uma cena 3D.",
 ]),

 ('h2', "Para ir mais longe", 'plus'),
 ('p', "Dê vida ao seu personagem com [a ferramenta Animação](guide:animation), ou capriche no nome dele com [a janela Texto](guide:texte)."),
]
