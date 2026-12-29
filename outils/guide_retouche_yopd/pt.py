"""Guide « Retoucher une image » (YopNext), en portugais (mêmes blocs que fr.py)."""
TITRE = "Retocar uma imagem no YopNext"
MENU = "Retoque"
SOUS_TITRE = "Guia · com capturas de tela"
DESCRIPTION = "No YopNext, a ferramenta Retoque corrige os pequenos defeitos de uma imagem sem sair do motor: apagar um traço sobrando, deixar um fundo transparente, repintar um detalhe, recortar, virar, clarear. Também dá para desenhar em pixel art, imagem por imagem."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopNext, a partir da versão de teste 279. As capturas estão em francês."
PIED = "YopNext · a ferramenta Retoque"
BLOCS = [
 ('h2', "Para que serve", 'but'),
 ('p', "Uma imagem importada costuma ter um **pequeno defeito**: um traço sobrando, um fundo branco que esconde o cenário, espaço vazio em volta do personagem, cores escuras demais. A ferramenta **{N:Retouche}** corrige isso **dentro do YopNext**, com o dedo, sem nenhum programa de desenho."),
 ('img', 'retouche_1.jpg', "A ferramenta {N:Retouche}: a imagem à esquerda, a barra das 8 ferramentas por cima dela, os ajustes à direita"),
 ('tip', "O xadrez cinza atrás da imagem não faz parte da imagem: ele mostra o que é **transparente**. No jogo, o cenário vai aparecer nesse lugar."),

 ('h2', "1. Abrir uma imagem", 'ouvrir'),
 ('p', "Há três caminhos, escolha o que for melhor para você:"),
 ('ul', [
  "**Pela cena**: toque em um objeto que mostra uma das suas imagens e depois toque no **ícone de pincel** embaixo do nome dele, na janela de ajustes do objeto.",
  "**Pelos {N:Assets}**: abra a pasta **{N:Images}**, toque em uma imagem e depois em **{N:Modifier}**.",
  "**Pelo menu {N:Outils}**: toque em **{N:Retouche...}**. Se nenhum objeto de imagem estiver escolhido, aparecem miniaturas: toque na imagem que você quer retocar.",
 ]),
 ('p', "Para passar a outra imagem sem fechar a ferramenta, toque no **ícone de pasta** no canto superior direito. A **folha com um +**, logo ao lado, começa um desenho novo."),
 ('att', "Você retoca as imagens **do seu projeto** (as que você importou). Uma imagem muito grande é reduzida para 2048 pixels de lado."),

 ('h2', "2. Mover e dar zoom", 'zoom'),
 ('ul', [
  "**Dois dedos** se afastando ou se juntando: aproximar e afastar, com qualquer ferramenta.",
  "A ferramenta **{N:Main}**: um dedo move a imagem, nada é desenhado. Boa para olhar sem risco.",
  "O botão da moldura (à direita das duas setas): ver de novo **a imagem inteira**.",
 ]),
 ('img', 'retouche_3.jpg', "Bem de perto, dá para ver cada pixel da imagem: ideal para limpar uma borda"),
 ('tip', "A barra de ferramentas está atrapalhando? Pegue-a pela **alça de três traços**, à esquerda, e coloque em outro lugar."),

 ('h2', "3. As oito ferramentas", 'outils'),
 ('ul', [
  "**{N:Main}**: mover a imagem.",
  "**{N:Pinceau}**: pintar com a cor escolhida.",
  "**{N:Gomme}**: apagar. O que você apaga fica transparente.",
  "**{N:Formes}**: desenhar uma **linha**, um **retângulo** ou um **círculo**. Escolha a forma no alto da janela, arraste o dedo e solte. **{N:Contour}**: só a borda. **{N:Plein}**: tudo preenchido.",
  "**{N:Pipette}**: toque na imagem para **pegar a cor dela**; a ferramenta de antes volta sozinha.",
  "**{N:Pot}**: toque em uma área e ela se enche com a cor.",
  "**{N:Fond}**: toque no fundo e ele fica **transparente**. É a ferramenta certa para tirar um fundo branco.",
  "**{N:Sélection}**: arraste o dedo para traçar uma moldura e depois **{N:Rogner}** (ficar só com a moldura), **{N:Effacer}** ou **{N:Remplir}**. **{N:Tout}** pega a imagem inteira. **{N:Copier}** ou **{N:Couper}**, depois **{N:Coller}**: arraste o pedaço para onde quiser, até para outra imagem, e toque ao lado para soltá-lo.",
 ]),
 ('img', 'retouche_7.jpg', "A ferramenta {N:Formes}: a forma aparece enquanto você arrasta, e o tamanho dela fica escrito à direita (aqui 12 × 12)"),
 ('p', "Embaixo dos botões de cima, à direita, a página **{N:Outil}** mostra só os ajustes úteis para a ferramenta escolhida:"),
 ('ul', [
  "**{N:Couleur}**: toque no botão para abrir a janela de cores, toque em uma cor pronta, ou escreva um código como `#F5D94A`. O mais fácil para um retoque: a **{N:Pipette}**, que pega a cor que está bem ao lado do defeito.",
  "**{N:Taille}**: de 1 pixel (um detalhe) a 200 pixels (uma área grande). Os botões **−** e **+** mudam o tamanho passo a passo.",
  "**{N:Opacité}**: em 100, o traço cobre tudo; mais baixo, ele deixa ver o que está por baixo.",
  "**{N:Bord net}** / **{N:Bord doux}**: toque no botão para trocar. Nítida para pixel art, suave para um desenho liso.",
  "**{N:Tolérance}** (para {N:Pot} e {N:Fond}): em 0, só a cor exata é pega; mais alto, as cores parecidas também. Aumente se o fundo não for de uma cor só.",
  "**{N:Zone touchée}** / **{N:Toute l'image}**: preencher só a área que você toca, ou todos os lugares dessa cor de uma vez.",
 ]),

 ('h2', "4. Mudar a imagem inteira", 'image'),
 ('p', "Toque em **{N:Image}** (ao lado de **{N:Outil}**) para ver os ajustes que mexem na imagem inteira:"),
 ('img', 'retouche_2.jpg', "A página {N:Image}"),
 ('ul', [
  "**{N:Miroir}**: virar a imagem da esquerda para a direita. **{N:Tête en bas}**: de cima para baixo.",
  "**{N:Tourner}**: um quarto de volta.",
  "**{N:Rogner le vide}**: tirar o vazio transparente em volta. Assim o objeto fica com o tamanho real do desenho, e os contatos dele ficam mais precisos.",
  "**{N:Clarté}**, **{N:Contraste}**, **{N:Saturation}**: arraste um controle e o resultado aparece na hora. **{N:Valider}** mantém, **{N:Remettre}** volta ao que era antes.",
 ]),

 ('p', "Para **trocar uma cor em todo lugar** sem pintar de novo, toque em **{N:Remplacer une couleur...}**:"),
 ('img', 'retouche_8.jpg', "O vermelho do coração vai virar branco, em uma imagem ou na animação inteira"),
 ('ol', [
  "**{N:Cette couleur}**: toque no desenho na cor que você quer trocar.",
  "**{N:devient}**: toque em uma amostra de cor, ou em outra cor do desenho. Toque de novo no quadro para abrir a janela de cores.",
  "**{N:Cette image}** muda o desenho aberto. Em uma animação, o botão ao lado muda **todas as imagens** de uma vez e já salva.",
 ]),
 ('tip', "Não gostou do resultado? Toque uma só vez na seta para a esquerda e tudo volta, mesmo em uma animação inteira."),

 ('h2', "5. Errar sem risco", 'annuler'),
 ('p', "A **seta para a esquerda** desfaz a última ação, a **seta para a direita** refaz. Dá para voltar até 30 ações."),
 ('tip', "Enquanto você não tocar em **{N:Enregistrer}**, a sua imagem original não mudou."),

 ('h2', "6. Salvar ou fazer uma cópia", 'enregistrer'),
 ('ul', [
  "**{N:Enregistrer}** **substitui** a imagem. Todos os objetos do seu jogo que mostram essa imagem mudam na hora.",
  "**{N:Dupliquer}** grava uma **imagem nova** ao lado (o nome dela termina com “cópia”) e deixa a antiga intacta. Bom para fazer uma variação: o mesmo personagem com outra camiseta.",
 ]),
 ('p', "Uma estrelinha (*) ao lado do nome da imagem avisa que há retoques ainda não salvos. Se você fechar nesse momento, o X pede para ser tocado uma segunda vez."),
 ('att', "**{N:Enregistrer}** não pode ser desfeito depois que a ferramenta é fechada. Na dúvida, toque primeiro em **{N:Dupliquer}**."),

 ('h2', "7. Desenhar em pixel art", 'pixel'),
 ('p', "Toque em **{N:Outils}** e depois em **{N:Pixel art...}**. É a mesma ferramenta, já preparada para desenhar **ponto por ponto**. Escolha **{N:Nouveau dessin}** ou **{N:Nouvelle animation}**, com 16, 32 ou 64 pontos de lado."),
 ('img', 'retouche_4.jpg', "{N:Pixel art...}: escolher o tamanho do desenho ou abrir uma imagem do projeto"),
 ('ul', [
  "**{N:Pixel art}**: um pincel quadrado, sem desfoque. Ele liga sozinho em uma imagem pequena (no máximo 64 pontos de lado).",
  "**{N:Grille}**: ver cada quadradinho do desenho.",
  "**{N:Miroir}**: o que você desenha aparece também do outro lado. **↔**: à esquerda e à direita. **↕**: em cima e embaixo. **+**: os dois.",
  "**{N:Pixels nets}**: no jogo, a imagem aumentada mantém seus quadrados nítidos em vez de ficar borrada. Já vem ligado em um desenho novo.",
 ]),
 ('tip', "Comece pequeno: 16 × 16 para uma moeda ou um coração, 32 × 32 para um personagem."),
 ('att', "Um desenho novo só existe no seu projeto depois de **{N:Enregistrer}**. Você o encontra em **{N:Assets}**, pasta **{N:Images}**."),

 ('h2', "8. Fazer uma animação", 'animer'),
 ('p', "À esquerda, o painel **{N:Images}** mostra as imagens da animação, de cima para baixo. Com um desenho só, toque na aba para abri-lo, depois em **+**, e dê dois nomes: o do personagem e o da animação. Uma animação chamada “walk” ou “jump” toca sozinha na hora certa."),
 ('img', 'retouche_5.jpg', "O painel {N:Images} à esquerda. A imagem anterior aparece em transparência atrás do desenho"),
 ('ul', [
  "Toque em uma miniatura para desenhar essa imagem. A que você deixa é **salva sozinha**.",
  "**+**: acrescentar uma cópia da imagem, logo depois. Mude um pouco o desenho e repita.",
  "**Segure o dedo** sobre uma miniatura para movê-la.",
  "**▶**: ver a animação. Os **dois quadrados**: ver a imagem anterior em transparência, para posicionar bem a próxima.",
  "**•••**: **{N:Copier}**, **{N:Coller}**, **{N:Image vide}**, **{N:Supprimer}**, a **{N:Vitesse}** e **{N:Poser dans la scène}**.",
 ]),

 ('h2', "9. Usar uma paleta de cores", 'palette'),
 ('p', "Um bom pixel art costuma usar **poucas cores**. Toque no **ícone de paleta**, ao lado do código da cor."),
 ('img', 'retouche_6.jpg', "A pequena janela das paletas"),
 ('ul', [
  "**{N:Fichier...}**: importar uma paleta `.hex`, `.gpl`, `.pal` ou `.txt`. O site [Lospec](https://lospec.com/palette-list) oferece muitas.",
  "**{N:Depuis l'image}**: fazer uma paleta com as cores do desenho.",
  "**{N:+ Ma couleur}** e **{N:Enlever}**: acrescentar a cor escolhida, ou retirar uma.",
  "**{N:Mettre l'image dans ces couleurs}**: cada ponto recebe a cor mais próxima da paleta. A seta para a esquerda desfaz.",
 ]),

 ('h2', "10. Desenhar em camadas", 'calques'),
 ('p', "Uma **camada** é uma folha transparente colocada sobre o seu desenho. Ponha o corpo em uma folha e os olhos em outra: você pode refazer os olhos sem estragar o corpo. Toque no **ícone das folhas empilhadas**, ao lado de **{N:Image}**."),
 ('img', 'retouche_9.jpg', "Três camadas: o corpo, os olhos e a coroa. Desenha-se na que está em azul"),
 ('ul', [
  "**+**: adicionar uma folha vazia por cima. Você desenha nela na hora. Uma imagem tem no máximo 16 camadas, menos se for muito grande.",
  "**Toque em uma camada** para desenhar nela. Toque mais uma vez para mudar o nome.",
  "**O olho**: esconder ou mostrar a camada. Não dá para desenhar em uma camada escondida.",
  "**Os botões de baixo**, da esquerda para a direita: adicionar, duplicar, subir, descer, **juntar** com a camada de baixo, apagar.",
  "**{N:Opacité}**: deixar a camada inteira mais ou menos transparente.",
 ]),
 ('p', "Na página **{N:Image}**, **{N:Miroir}**, **{N:Tourner}**, **{N:Rogner le vide}** e **{N:Remplacer une couleur...}** mudam **todas as camadas**. **{N:Clarté}**, **{N:Contraste}** e **{N:Saturation}** mudam só a camada escolhida."),
 ('tip', "Em uma animação, cada imagem tem as suas próprias camadas. O **+** do painel **{N:Images}** copia a imagem com as dela: só falta mover o que muda."),
 ('p', "No jogo, vemos **uma única imagem**: as camadas juntas, sem as que você escondeu. Toque em **{N:Enregistrer}**: as suas camadas ficam guardadas à parte e você as encontra ao reabrir a imagem."),

 ('h2', "Três retoques comuns", 'exemples'),
 ('ol', [
  "**Tirar um fundo branco**: ferramenta **{N:Fond}**, toque no branco. Se sobrar uma borda clara, aumente um pouco a **{N:Tolérance}** e tente de novo, ou termine com a **{N:Gomme}** dando zoom.",
  "**Apagar um traço sobrando**: dê zoom com dois dedos, **{N:Pipette}** na cor ao lado e depois **{N:Pinceau}** em tamanho pequeno. Em uma borda, use a **{N:Gomme}**.",
  "**Um personagem pequeno demais dentro da imagem**: página **{N:Image}**, **{N:Rogner le vide}** e depois **{N:Enregistrer}**.",
 ]),

 ('h2', "Para ir mais longe", 'plus'),
 ('p', "A sua imagem está limpa? Dê vida a ela com [a ferramenta Animação](guide:animation), ou transforme um rosto em um [retrato animado](guide:portrait)."),
]
