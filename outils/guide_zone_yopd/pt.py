"""Guide « Zone de contact » (YopNext), langue pt. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Ajustar a área de contato de um objeto"
MENU = "Área de contato"
SOUS_TITRE = "Guia · com capturas de tela"
DESCRIPTION = "No YopNext, a ferramenta Área de contato diz onde uma imagem toca de verdade nas outras: retângulo, círculo, contorno automático ou pontos à mão. Chega de contatos no vazio em volta do desenho."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopNext, a partir da versão de teste 286."
PIED = "YopNext · Área de contato"
BLOCS = [

 ('h2', "Para que serve", 'but'),
 ('p', "Uma imagem é sempre um retângulo, mas o seu desenho não o preenche. A **área de contato** é a parte que toca de verdade: uma bola para no desenho, não no vazio em volta. Você não precisa mais esconder um círculo invisível atrás do personagem."),

 ('h2', "1. Abrir a ferramenta", 'ouvrir'),
 ('p', "Há três caminhos, e todos levam à mesma tela (só em 2D):"),
 ('ul', [
  "A partir de um objeto: toque nele e depois no ícone com pontos nos cantos, no alto da janela **{N:Réglages}**. O botão **{N:Zone de contact...}** também está na parte **{N:Comportement}**.",
  "Pelo menu: **{N:Outils}**, depois **{N:Zone de contact...}**.",
  "Pelas suas imagens: **{N:Outils}**, **{N:Assets...}**, toque em uma imagem e depois em **{N:Zone}**.",
 ]),
 ('img', 'zone_1.jpg', "O ícone no alto à direita e o botão {N:Zone de contact...} na parte {N:Comportement}"),

 ('h2', "2. Escolher uma forma", 'forme'),
 ('ul', [
  "**{N:Rectangle}**: arraste os círculos brancos. **{N:Serrer sur le dessin}** deixa no tamanho certo na hora.",
  "**{N:Rond}**: a melhor escolha para uma bola ou um personagem redondo.",
  "**{N:Automatique}**: o YopNext segue o contorno do desenho, sem a parte transparente. **{N:Simple}**, **{N:Moyen}** ou **{N:Précis}** ajusta o detalhe.",
  "**{N:À la main}**: você mesmo coloca os pontos.",
 ]),
 ('img', 'zone_2.jpg', "{N:Automatique} seguiu o desenho em L: o vão não conta mais"),
 ('tip', "Nada para salvar: tudo é guardado na hora. Um erro? Toque em **↶**."),

 ('h2', "3. Colocar os pontos à mão", 'points'),
 ('p', "Comece com **{N:Automatique}** e depois toque em **{N:Retoucher les points}**: só falta corrigir."),
 ('ul', [
  "Arraste um ponto para movê-lo.",
  "Toque em um pequeno **+** entre dois pontos para adicionar um.",
  "Escolha um ponto e toque em **{N:Enlever le point}**.",
  "Com dois dedos você amplia e fica mais preciso.",
 ]),
 ('img', 'zone_3.jpg', "O ponto laranja é o que está sendo movido"),

 ('h2', "4. Todas as imagens ou um só objeto?", 'qui'),
 ('p', "A área fica guardada com a imagem: todos os objetos que a mostram usam essa área, é **{N:Cette image partout}**. Se você abrir a ferramenta a partir de um objeto, pode escolher **{N:Cet objet seulement}**: os outros não mudam."),

 ('h2', "5. Testar sem iniciar o jogo", 'essayer'),
 ('p', "Toque em **{N:Essayer}** e arraste a bola laranja até o desenho: o YopNext diz se ela toca. **{N:Faire tomber des balles}** mostra como as bolas rolam em cima."),
 ('img', 'zone_4.jpg', "A bola laranja está sobre a área: ela toca"),

 ('h2', "Bom saber", 'savoir'),
 ('ul', [
  "**Personagem de plataforma**: prefira um círculo ou um retângulo. Com um contorno preciso, ele pode prender nos cantos pequenos.",
  "**Personagem animado**: uma só área serve para todas as imagens dele.",
  "**Imagem nova**: na primeira vez que você a coloca, o YopNext põe um retângulo justo em volta do desenho. As imagens já usadas no projeto não mudam.",
  "**O dedo**: **{N:Au clic sur un objet}** sempre reage na imagem inteira.",
 ]),

 ('h2', "Se não funcionar", 'souci'),
 ('ul', [
  "**Dá para atravessar**: o objeto está em **{N:Décor (traversable)}**. Escolha **{N:Solide (ne bouge pas)}** na parte **{N:Comportement}**.",
  "**Nada acontece no contato**: a área só dá a forma. É o nó **{N:Quand se touchent}** que faz alguma coisa acontecer.",
 ]),

 ('h2', "Para ir mais longe", 'plus'),
 ('p', "Escolha como o objeto se move com [o comportamento](guide:comportement) ou tire o fundo da imagem com [Retoque](guide:retouche)."),
]
