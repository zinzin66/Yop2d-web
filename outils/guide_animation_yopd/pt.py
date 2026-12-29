"""Guide "Create an animation" for YopNext, in Brazilian Portuguese (same blocks as en.py). Translated by Claude, NOT PROOFREAD."""
TITRE = "Criar uma animação"
MENU = "Animação"
SOUS_TITRE = "Guia · desenho animado, folhas de sprites, objetos que se movem"
DESCRIPTION = "Com a ferramenta Animação do YopNext, você faz um personagem andar a partir de várias imagens ou de uma folha de sprites, e move qualquer objeto da cena arrastando-o com o dedo. Sem escrever nada, com uma prévia na cena de verdade."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopNext, a partir da versão de teste 248. A ferramenta Animação funciona nas cenas 2D. As capturas de tela estão em francês."
PIED = "YopNext · criar uma animação"
BLOCS = [
 ('h2', "Dois tipos de animação", 'deux'),
 ('p', "Para dar vida a um jogo, você precisa de duas coisas diferentes. O YopNext reúne as duas em **uma só ferramenta**:"),
 ('ul', [
  "**{N:Avec plusieurs images}**: como um desenho animado. Desenhos quase iguais passam bem depressa, um depois do outro, e o personagem parece andar. Ele anda **sem sair do lugar**.",
  "**{N:Faire bouger un objet}**: o objeto avança, gira, cresce ou some. Você mostra onde ele deve estar em certos momentos, e o YopNext faz o resto do caminho.",
 ]),
 ('p', "E dá para **misturar os dois**: um pinguim que mexe as patas enquanto atravessa a tela (veja o passo 5)."),

 ('h2', "1. Abrir a ferramenta", 'ouvrir'),
 ('ol', [
  "Abra um projeto 2D e toque em **{N:Outils}** na barra de cima.",
  "Toque em **{N:Animation...}**: a janela se abre e mostra dois cartões.",
 ]),
 ('img', 'animation_1.jpg', "Os dois cartões da ferramenta Animação"),
 ('p', "O botão **{N:Modifier une animation...}**, embaixo dos cartões, abre de novo uma animação que você já fez."),
 ('tip', "Quer dobrar os braços e as pernas de um personagem desenhado em pedaços? Essa é outra ferramenta: **{N:Outils}**, depois **{N:Pantin...}**. E para um rosto que fala, leia [Retrato animado](guide:portrait)."),

 ('h2', "2. Uma animação com várias imagens", 'images'),
 ('p', "Toque no cartão **{N:Avec plusieurs images}** e siga estes passos:"),
 ('ol', [
  "Dê um nome à animação (“walk”, “idle”, “jump”…) e um nome ao personagem.",
  "Toque em **{N:+ Images...}** e escolha seus desenhos. Se os nomes estiverem em sequência (walk_1, walk_2…), **{N:Toute la série}** pega todos de uma vez. **{N:Importer...}** busca imagens no seu aparelho.",
  "As imagens ficam em fila embaixo. Toque em uma para escolhê-la, depois em **{N:◀ Plus tôt}** ou **{N:Plus tard ▶}** para movê-la, **{N:Dupliquer}** ou **{N:Enlever}**.",
  "Ajuste **{N:Images par seconde}**: um número pequeno é lento, um número grande é rápido. Entre 8 e 12, uma caminhada já fica bonita.",
  "Escolha o que acontece **{N:À la fin}** (veja logo abaixo).",
  "Toque em **{N:Enregistrer}**, depois em **{N:Poser dans la scène}** se quiser um objeto novo que toca essa animação.",
 ]),
 ('img', 'animation_2.jpg', "A caminhada do pinguim: a prévia no meio, as imagens em ordem embaixo"),
 ('tip', "Alguns nomes são mágicos: uma animação chamada “walk” ou “jump” toca **sozinha** quando o personagem anda ou pula, sem nenhum nó."),
 ('p', "**{N:À la fin}** oferece três opções:"),
 ('ul', [
  "**{N:En boucle}**: a animação recomeça sem parar (andar, respirar).",
  "**{N:S'arrêter}**: ela fica na última imagem (cair, abrir um baú).",
  "**{N:Aller-retour}**: ela volta de trás para a frente, depois avança de novo (a grama ao vento).",
 ]),

 ('h2', "3. Recortar uma folha de sprites", 'planche'),
 ('p', "Na internet, todos os desenhos de um personagem costumam ficar guardados **em uma única imagem grande**: é uma folha de sprites. O YopNext recorta a folha para você."),
 ('ol', [
  "Na tela do passo 2, toque em **{N:Découper une planche...}** e escolha a imagem.",
  "O YopNext descobre sozinho o número de **{N:Colonnes}** e de **{N:Lignes}**. Se a grade ficar errada, corrija com **–** e **+**. **{N:Trouver pour moi}** procura de novo.",
  "No começo, só a primeira linha é mantida, porque muitas vezes há uma animação por linha. Toque em outra linha, ou em **{N:Toutes}** para manter a folha inteira.",
  "Toque em uma casa para mantê-la ou tirá-la. As casas vazias já foram tiradas.",
  "Olhe a prévia e toque em **{N:Créer l'animation}**.",
 ]),
 ('img', 'animation_3.jpg', "Uma folha de 6 colunas e 2 linhas, recortada automaticamente. A primeira linha é mantida"),
 ('att', "Uma folha precisa ter o fundo **transparente**. Se o fundo for branco ou colorido, o YopNext encontra as casas mesmo assim, mas o fundo vai continuar visível em volta do personagem."),

 ('h2', "4. Mover um objeto", 'bouger'),
 ('p', "Na cena, toque no objeto que você quer mover, depois em **{N:Outils}**, em **{N:Animation...}** e no cartão **{N:Faire bouger un objet}**. Você também pode escolhê-lo depois, na lista: à direita, **{N:Objets de la scène}** mostra tudo o que você já colocou (imagens, textos, botões, partículas…) e **{N:Images du projet}** mostra suas imagens."),
 ('img', 'animation_4.jpg', "A lista para escolher o que se move: cada objeto da cena tem sua foto"),
 ('p', "Tudo se baseia nas **chaves**. Uma chave é uma foto do objeto em um momento: onde ele está, seu tamanho, sua inclinação. Entre duas chaves, o YopNext move o objeto sozinho."),
 ('ol', [
  "Embaixo fica a linha do tempo. A primeira chave, em 0 segundo, é a partida. A **linha vermelha** mostra o momento em que você está.",
  "Arraste a linha vermelha até o momento que você quer, por exemplo 1 segundo.",
  "**Arraste o objeto** na prévia: uma chave aparece sozinha na linha vermelha.",
  "Avance mais a linha vermelha e mova o objeto de novo: pronto, outra chave. O caminho é desenhado na prévia.",
  "Toque em **{N:▶ Lire}** para assistir.",
  "Escreva um nome, toque em **{N:Enregistrer}**, depois em **{N:Poser dans la scène}**: o objeto fará esse movimento quando o jogo começar.",
 ]),
 ('img', 'animation_5.jpg', "O caminho do pinguim, na cena de verdade. Os círculos da linha do tempo são as chaves"),
 ('p', "Para mudar uma chave, toque no círculo dela. Você pode arrastar esse círculo para adiantar ou atrasar a chave, ou usar os ajustes à direita:"),
 ('ul', [
  "**{N:Rotation}**: o objeto se inclina ou dá uma volta completa.",
  "**{N:Taille}**: ele cresce ou diminui. No começo, ele sempre tem o mesmo tamanho que na cena.",
  "**{N:Transparence}**: ele some ou aparece aos poucos.",
  "**{N:Départ en douceur}**: ele começa devagar em vez de sair de uma vez.",
  "**{N:Retourner l'image}**: ele olha para o outro lado a partir dessa chave. Prático para dar meia-volta.",
  "**{N:Enlever la clé}**: a chave some. Já a primeira fica sempre.",
 ]),
 ('tip', "Se a tela for pequena, **deslize o menu da direita para cima**: o botão **{N:Changer l'objet...}** fica lá no fim. E **{N:Voir la scène} : {N:non}** esconde o cenário quando ele atrapalha."),
 ('p', "À esquerda, **{N:En boucle}** repete o movimento sem parar, **{N:Durée}** ajusta quanto tempo ele dura e **↶** volta atrás se você errou. **↷** refaz o que foi desfeito (a partir do teste 259)."),

 ('h2', "5. Andar enquanto avança: os blocos de imagens", 'blocs'),
 ('p', "Um personagem que desliza sem mexer as patas fica estranho. Por isso, você coloca a animação dele **dentro** do movimento:"),
 ('ol', [
  "Coloque a linha vermelha onde ele começa a andar.",
  "Toque em **{N:+ Images}** e escolha uma animação, por exemplo “walk”. Um bloco aparece embaixo da linha do tempo.",
  "Arraste o bloco para movê-lo. Puxe as bordas para alongá-lo: a animação se repete enquanto o bloco durar.",
  "Adicione outros blocos em seguida: andar, pular, andar…",
 ]),
 ('p', "Toque em um bloco para ajustar sua **{N:Vitesse}**, sua **{N:Durée}**, ou para usar **{N:Changer l'animation...}**. Entre dois blocos, o personagem volta à sua animação normal."),
 ('tip', "O projeto **Teste de animação**, na página inicial do YopNext, aba **{N:Exemples}**, mostra tudo isso: um pinguim anda, pula, se vira e volta. Abra o movimento “promenade” dele com **{N:Modifier une animation...}** para ver como foi feito."),

 ('h2', "6. Iniciar uma animação com um nó", 'noeuds'),
 ('p', "Um movimento colocado na cena começa sozinho no início do jogo. Para iniciá-lo **em um momento preciso**, use nós:"),
 ('ul', [
  "**{N:Jouer l'animation nommée}**: escreva o nome da sua animação ou do seu movimento. Você pode escolher tocar **{N:Une fois}** ou **{N:En boucle}**.",
  "**{N:Jouer le mouvement}** e **{N:Arrêter le mouvement}**: para os movimentos do passo 4.",
 ]),
 ('p', "Exemplo: uma estrela gira quando você toca nela."),
 ('ol', [
  "Com a ferramenta, faça um movimento chamado “spin”: a estrela sobe um pouco, cresce e dá uma volta. Coloque **{N:En boucle}** em “{N:non}” e toque em **{N:Enregistrer}**, sem colocá-lo na cena.",
  "Abra os nós e adicione o evento **{N:Au clic sur un objet}**, ajustado para a estrela.",
  "Ligue-o ao nó **{N:Jouer l'animation nommée}**, ajustado para a estrela, com o nome “spin”.",
  "Inicie o jogo e toque na estrela.",
 ]),
 ('att', "Se o objeto tiver uma animação **e** um movimento com o mesmo nome, o nó toca a animação. Dê nomes diferentes a eles."),

 ('h2', "Onde estão minhas animações?", 'ou'),
 ('p', "Na janela **{N:Assets}**, pasta **{N:Animations}**. Lá, cada animação é **uma única linha**, mesmo que tenha vinte imagens. Toque nela, depois em **{N:Modifier}**: a ferramenta se abre direto nela."),

 ('h2', "Algumas dicas", 'conseils'),
 ('ul', [
  "**Com poucas chaves, fica mais bonito.** Duas ou três chaves costumam dar um movimento mais suave do que dez.",
  "**Para uma repetição sem saltos**, a última chave deve ser parecida com a primeira.",
  "**Suas imagens devem ter todas o mesmo tamanho**, senão o personagem treme. Uma folha recortada pelo YopNext nunca tem esse problema.",
  "**Para um inimigo que anda de um lado para o outro**, você não precisa de chaves: a forma de se mover **{N:Patrouille}** já basta.",
 ]),
]
