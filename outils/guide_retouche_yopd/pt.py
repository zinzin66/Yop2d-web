"""Guide « Retoucher une image » (YopD), en portugais (mêmes blocs que fr.py)."""
TITRE = "Retocar uma imagem no YopD"
MENU = "Retoque"
SOUS_TITRE = "Guia · com capturas de tela"
DESCRIPTION = "No YopD, a ferramenta Retoque corrige os pequenos defeitos de uma imagem sem sair do motor: apagar um traço sobrando, deixar um fundo transparente, repintar um detalhe, recortar, virar, clarear."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopD, a partir da versão de teste 253. As capturas estão em francês."
PIED = "YopD · a ferramenta Retoque"
BLOCS = [
 ('h2', "Para que serve", 'but'),
 ('p', "Uma imagem importada costuma ter um **pequeno defeito**: um traço sobrando, um fundo branco que esconde o cenário, espaço vazio em volta do personagem, cores escuras demais. A ferramenta **{N:Retouche}** corrige isso **dentro do YopD**, com o dedo, sem nenhum programa de desenho."),
 ('img', 'retouche_1.jpg', "A ferramenta {N:Retouche}: a imagem à esquerda, a barra das 7 ferramentas por cima dela, os ajustes à direita"),
 ('tip', "O xadrez cinza atrás da imagem não faz parte da imagem: ele mostra o que é **transparente**. No jogo, o cenário vai aparecer nesse lugar."),

 ('h2', "1. Abrir uma imagem", 'ouvrir'),
 ('p', "Há três caminhos, escolha o que for melhor para você:"),
 ('ul', [
  "**Pela cena**: toque em um objeto que mostra uma das suas imagens e depois toque no **ícone de pincel** embaixo do nome dele, na janela de ajustes do objeto.",
  "**Pelos {N:Assets}**: abra a pasta **{N:Images}**, toque em uma imagem e depois em **{N:Modifier}**.",
  "**Pelo menu {N:Outils}**: toque em **{N:Retouche...}**. Se nenhum objeto de imagem estiver escolhido, aparecem miniaturas: toque na imagem que você quer retocar.",
 ]),
 ('p', "Para passar a outra imagem sem fechar a ferramenta, toque em **{N:Image...}** no canto superior direito."),
 ('att', "Você retoca as imagens **do seu projeto** (as que você importou). Uma imagem muito grande é reduzida para 2048 pixels de lado."),

 ('h2', "2. Mover e dar zoom", 'zoom'),
 ('ul', [
  "**Dois dedos** se afastando ou se juntando: aproximar e afastar, com qualquer ferramenta.",
  "A ferramenta **{N:Main}**: um dedo move a imagem, nada é desenhado. Boa para olhar sem risco.",
  "O botão da moldura (à direita das duas setas): ver de novo **a imagem inteira**.",
 ]),
 ('img', 'retouche_3.jpg', "Bem de perto, dá para ver cada pixel da imagem: ideal para limpar uma borda"),
 ('tip', "A barra de ferramentas está atrapalhando? Pegue-a pela **alça de três traços**, à esquerda, e coloque em outro lugar."),

 ('h2', "3. As sete ferramentas", 'outils'),
 ('ul', [
  "**{N:Main}**: mover a imagem.",
  "**{N:Pinceau}**: pintar com a cor escolhida.",
  "**{N:Gomme}**: apagar. O que você apaga fica transparente.",
  "**{N:Pipette}**: toque na imagem para **pegar a cor dela**; a ferramenta de antes volta sozinha.",
  "**{N:Pot}**: toque em uma área e ela se enche com a cor.",
  "**{N:Fond}**: toque no fundo e ele fica **transparente**. É a ferramenta certa para tirar um fundo branco.",
  "**{N:Sélection}**: arraste o dedo para traçar uma moldura e depois **{N:Rogner}** (ficar só com a moldura), **{N:Effacer}** ou **{N:Remplir}**. **{N:Tout}** pega a imagem inteira.",
 ]),
 ('p', "Embaixo dos botões de cima, à direita, a página **{N:Outil}** mostra só os ajustes úteis para a ferramenta escolhida:"),
 ('ul', [
  "**{N:Couleur}**: 16 cores prontas, ou um código como `#F5D94A`. O mais fácil para um retoque: a **{N:Pipette}**, que pega a cor que está bem ao lado do defeito.",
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

 ('h2', "5. Errar sem risco", 'annuler'),
 ('p', "A **seta para a esquerda** desfaz a última ação, a **seta para a direita** refaz. Dá para voltar até 30 ações."),
 ('tip', "Enquanto você não tocar em **{N:Enregistrer}**, a sua imagem original não mudou."),

 ('h2', "6. Salvar ou fazer uma cópia", 'enregistrer'),
 ('ul', [
  "**{N:Enregistrer}** **substitui** a imagem. Todos os objetos do seu jogo que mostram essa imagem mudam na hora.",
  "**{N:Copie}** grava uma **imagem nova** ao lado (o nome dela termina com “cópia”) e deixa a antiga intacta. Bom para fazer uma variação: o mesmo personagem com outra camiseta.",
 ]),
 ('p', "Uma estrelinha (*) ao lado do nome da imagem avisa que há retoques ainda não salvos. Se você fechar nesse momento, o X pede para ser tocado uma segunda vez."),
 ('att', "**{N:Enregistrer}** não pode ser desfeito depois que a ferramenta é fechada. Na dúvida, faça primeiro uma **{N:Copie}**."),

 ('h2', "Três retoques comuns", 'exemples'),
 ('ol', [
  "**Tirar um fundo branco**: ferramenta **{N:Fond}**, toque no branco. Se sobrar uma borda clara, aumente um pouco a **{N:Tolérance}** e tente de novo, ou termine com a **{N:Gomme}** dando zoom.",
  "**Apagar um traço sobrando**: dê zoom com dois dedos, **{N:Pipette}** na cor ao lado e depois **{N:Pinceau}** em tamanho pequeno. Em uma borda, use a **{N:Gomme}**.",
  "**Um personagem pequeno demais dentro da imagem**: página **{N:Image}**, **{N:Rogner le vide}** e depois **{N:Enregistrer}**.",
 ]),

 ('h2', "Para ir mais longe", 'plus'),
 ('p', "A sua imagem está limpa? Dê vida a ela com [a ferramenta Animação](guide:animation), ou transforme um rosto em um [retrato animado](guide:portrait)."),
]
