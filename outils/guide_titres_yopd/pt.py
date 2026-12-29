"""Guide « Faire un beau titre » (YopNext), en portugais (mêmes blocs que fr.py)."""
TITRE = "Fazer um título bonito para o seu jogo"
MENU = "Títulos"
SOUS_TITRE = "Guia · com capturas de tela"
DESCRIPTION = "No YopNext, a ferramenta Títulos transforma um texto em logotipo de jogo: 12 modelos, paletas de cores, relevo, imagens dentro das letras e animações, sem nenhum nó."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopNext, a partir da versão de teste 252. As capturas estão em francês."
PIED = "YopNext · a ferramenta Títulos"
BLOCS = [
 ('h2', "O que vamos fazer", 'but'),
 ('p', "A ferramenta **{N:Titres}** transforma algumas palavras em um **verdadeiro título de jogo**: letras de ouro, de gelo ou de chamas, com relevo, uma sombra e até uma animação. Tudo é feito com toques, **sem nenhum programa de desenho**."),
 ('tip', "Com pressa? Abra a ferramenta, escreva o seu título, toque em um modelo e depois em **{N:Poser dans la scène}**. É só isso."),

 ('h2', "1. Abrir a ferramenta", 'ouvrir'),
 ('p', "Em uma cena 2D, toque em **{N:Outils}** e depois em **{N:Titres...}**."),
 ('img', 'menus/{langue}/outils.png', "O menu {N:Outils}: {N:Titres...} fica no grupo {N:Images et décors}"),
 ('p', "Você já tem um texto na sua cena? Abra a [janela Texto](guide:texte), página **{N:Style}**, e toque em **{N:En faire un titre...}**: a ferramenta se abre com as suas palavras."),

 ('h2', "2. Escrever e escolher um modelo", 'modele'),
 ('ol', [
  "Escreva o seu título no campo acima da imagem. **{N:+ Ligne}** adiciona uma linha, até quatro.",
  "Toque em um dos doze **{N:Modèles}**, à esquerda: cada um é escrito no próprio estilo.",
  "Com dois dedos na imagem, amplie ou mova a vista. **{N:Ajuster}** coloca a vista de volta no lugar, **{N:Fond}** muda a cor de trás, para conferir se o título continua legível.",
 ]),
 ('img', 'titres_1.jpg', "O modelo {N:Dessin animé} e a página {N:Couleurs}"),
 ('tip', "Toque em uma parte do título na imagem, por exemplo o contorno: a ferramenta abre sozinha o ajuste certo."),

 ('h2', "3. As cores", 'couleurs'),
 ('ul', [
  "**{N:Un toucher, tout change}**: doze grupos de cores que combinam bem. Comece por aqui.",
  "**{N:Surprends-moi}** muda tudo ao acaso: o modelo, as cores, a fonte, a forma e a animação. Toque de novo para ter outra ideia.",
  "**{N:L'intérieur des lettres}**: **{N:Uni}**, **{N:Dégradé}**, **{N:Métal}** ou **{N:Image}**.",
  "Embaixo, cada botão muda uma única cor: a de cima, a de baixo, o contorno, a sombra…",
 ]),

 ('h2', "4. A forma das letras", 'lettres'),
 ('img', 'titres_2.jpg', "A página {N:Lettres}: a forma, o espaço e a fonte"),
 ('ul', [
  "**{N:Droit}**, **{N:Arc}**, **{N:Vague}**, **{N:Gonflé}** ou **{N:Dansant}**: a forma da linha inteira.",
  "**{N:Entre les lettres}** e **{N:Entre les lignes}** afastam ou aproximam o texto, **{N:Penché}** inclina as letras.",
  "**{N:Police}** muda o desenho das letras. Você também pode usar uma fonte sua.",
 ]),

 ('h2', "5. Os efeitos", 'effets'),
 ('img', 'titres_3.jpg', "A página {N:Effets}: toque em ON ou OFF para ligar ou desligar um efeito, toque no nome dele para ajustar"),
 ('p', "São sete: **{N:Contour}**, **{N:Deuxième contour}**, **{N:Épaisseur 3D}**, **{N:Bord en relief}**, **{N:Brillance}**, **{N:Ombre}** e **{N:Lueur}**."),
 ('tip', "Um contorno escuro e uma sombra costumam bastar para deixar um título legível em qualquer lugar."),

 ('h2', "6. Uma imagem dentro das letras", 'image'),
 ('img', 'titres_4.jpg', "A página {N:Image}: lava, madeira, grama, estrelas, pedra, tigre e bolinhas"),
 ('p', "Toque em uma imagem: ela preenche as letras. **{N:Mes images...}** mostra as do seu projeto."),

 ('h2', "7. Animar o título", 'animer'),
 ('img', 'titres_5.jpg', "A página {N:Animer}: a animação aparece na imagem"),
 ('ul', [
  "**{N:Reflet}**: uma luz atravessa as letras.",
  "**{N:Respire}**: o título cresce e diminui suavemente.",
  "**{N:Flotte}**: ele sobe e desce.",
  "**{N:Arrive}**: ele aparece no começo da cena.",
  "**{N:Néon}**: ele pisca como um letreiro luminoso.",
 ]),
 ('p', "**{N:Vitesse}** ajusta o ritmo. A animação funciona no jogo **sem nenhum nó**."),

 ('h2', "8. Colocar no jogo", 'poser'),
 ('ol', [
  "Dê um nome ao seu estilo, no alto, à esquerda.",
  "Toque em **{N:Poser dans la scène}**: o título aparece na cena, e o estilo dele fica guardado em **{N:Mes titres}**.",
  "Arraste-o para o lugar certo, como qualquer outro objeto.",
 ]),
 ('ul', [
  "Você começou com um texto que **já estava na cena**? Então toque em **{N:Enregistrer}**: esse texto recebe o estilo. {N:Poser dans la scène} adicionaria mais um.",
  "Na **{N:Bibliothèque...}**, a opção **{N:Titres}** mostra os seus títulos e os modelos: um toque coloca o escolhido na cena.",
 ]),
 ('p', "Um título continua sendo um texto de verdade: o nó **{N:Modifier le texte}** funciona, e uma pontuação como `{score}` também. Para devolver as letras simples, escolha **{N:Aucun}** em **{N:Style du titre}**, nos ajustes dele."),
 ('att', "Os títulos são colocados em uma cena 2D ou em um HUD (o que fica fixo por cima do jogo), não entre os objetos de uma cena 3D."),
]
