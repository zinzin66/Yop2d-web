"""Guide « Portrait animé » (YopNext), em português (mesmos blocos de fr.py ; traduzido por Claude, não revisado)."""
TITRE = "O retrato animado: uma imagem que pisca e fala"
MENU = "Retrato animado"
SOUS_TITRE = "Guia · com um vídeo e capturas de tela"
DESCRIPTION = "No YopNext, uma única imagem de um personagem visto de frente vira um retrato vivo: ele pisca, respira, inclina a cabeça e fala. Você contorna a cabeça, os olhos e a boca com o dedo."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopNext, a partir da versão de teste 210. O vídeo e as capturas vêm da versão de teste 211, em francês."
PIED = "YopNext · o retrato animado"
BLOCS = [
 ('h2', "O que vamos fazer", 'but'),
 ('p', "Com **uma única imagem** de um personagem, o YopNext cria um retrato vivo: ele **pisca**, **respira**, **inclina a cabeça** e **fala** (a boca abre e fecha). Basta mostrar ao YopNext onde ficam a cabeça, os olhos, a boca e o pescoço."),
 ('video', 'k1eGkgPxdeE', "O vídeo: fazer um retrato animado do começo ao fim"),
 ('tip', "Escolha uma imagem em que o personagem está **de frente**, com os olhos bem abertos. Com fundo transparente, o resultado fica mais limpo."),

 ('h2', "1. Importar a imagem do personagem", 'image'),
 ('ol', [
  "Abra os **{N:Assets}** e depois a pasta **{N:Images}**.",
  "Toque em **{N:Importer...}** e escolha a imagem no seu tablet.",
 ]),
 ('img', 'portrait_1.jpg', "A imagem « femme1 » na pasta {N:Images}"),

 ('h2', "2. Abrir a ferramenta Retrato animado", 'ouvrir'),
 ('ol', [
  "Ainda nos {N:Assets}, desça até a pasta **{N:Portraits}**.",
  "Toque em **{N:Créer}**.",
 ]),
 ('img', 'portrait_2.jpg', "A pasta {N:Portraits}, ainda vazia, e o botão {N:Créer}"),
 ('p', "Também dá para abrir a ferramenta por **{N:Outils}** → **{N:Portrait animé...}**. Para retocar um retrato já feito: escolha-o em {N:Portraits} e toque em **{N:Modifier}**."),

 ('h2', "3. Escolher a imagem e dar um nome", 'choisir'),
 ('ol', [
  "Toque em **{N:Image...}**: as imagens do projeto aparecem em miniaturas. Toque na sua.",
  "Escreva um **{N:Nom}** (aqui « Portrait »).",
 ]),
 ('img', 'portrait_3.jpg', "A ferramenta {N:Portrait animé}: os botões à esquerda, as 5 partes no alto, a barra de ferramentas embaixo"),
 ('p', "No alto, cinco abas: **{N:Tête}**, **{N:Œil gauche}**, **{N:Œil droit}**, **{N:Bouche}** e **{N:Cou}**. Um ✓ aparece quando uma parte está pronta."),

 ('h2', "4. Contornar a cabeça, os olhos e a boca", 'entourer'),
 ('p', "Comece pela aba **{N:Tête}**. A barra de ferramentas, embaixo, serve para traçar o contorno:"),
 ('ul', [
  "**{N:Points (outil)|Points}**: toque na imagem para pôr um ponto. Arraste um ponto para ajustá-lo. Arraste um **círculo pequeno** (no meio de um lado) para acrescentar um ponto.",
  "**{N:Entourer}**: dê a volta na parte com o dedo, num só traço.",
  "**{N:Main}**: move a imagem sem desenhar nada.",
  "**{N:Bouger}**: desliza uma parte inteira de uma vez (um olho mal colocado, por exemplo).",
  "**{N:Enlever}**: toque num ponto sem mexer, ele fica branco; {N:Enlever} o apaga.",
  "**↶** e **↷** desfazem ou refazem, quantas vezes você precisar (a partir do teste 259). **{N:Tout voir}**: mostra a imagem inteira.",
 ]),
 ('tip', "Para **dar zoom**, afaste dois dedos sobre a imagem, seja qual for a ferramenta. Nada é desenhado durante o zoom."),
 ('img', 'portrait_4.jpg', "O contorno do olho esquerdo, em pontos: o ponto branco está escolhido, {N:Enlever} está pronto"),
 ('p', "Depois de contornar a cabeça, o YopNext coloca **sozinho** os olhos e a boca uma primeira vez (o botão **{N:Trouver pour moi}** faz o mesmo). Confira cada aba e corrija o que estiver fora do lugar. Toque num olho ou na boca na imagem para ir direto para essa parte."),
 ('att', "Contorne a cabeça com **folga**, com o cabelo: uma mecha que fica fora do contorno não se mexe quando a cabeça inclina."),
 ('img', 'portrait_5.jpg', "Todas as partes prontas: cada aba tem o seu ✓"),
 ('p', "Última aba, **{N:Cou}**: um ponto amarelo fica embaixo do queixo. É em volta dele que a cabeça inclina. Arraste-o se precisar."),

 ('h2', "5. Testar, salvar, pôr na cena", 'finir'),
 ('ul', [
  "**{N:Essayer}**: o retrato ganha vida (piscadas, respiração, cabeça que inclina). **{N:Retoucher}** volta ao contorno.",
  "**{N:Parler}**: a boca abre e fecha, para conferir a boca.",
  "**{N:Enregistrer}**: o retrato vai para a pasta {N:Portraits} dos {N:Assets}.",
  "**{N:Poser dans la scène}**: um objeto **{N:Portrait}** aparece na cena, já animado.",
 ]),
 ('tip', "O retrato é um único arquivo, com a sua imagem: ele vai sozinho com o seu jogo exportado."),

 ('h2', "6. Fazer falar com os nós", 'noeuds'),
 ('p', "Sem fazer nada, o retrato pisca, respira e inclina a cabeça de vez em quando. Para ir mais longe, dois nós:"),
 ('ul', [
  "**{N:Faire parler (portrait)}**: a boca se mexe durante os segundos escolhidos (0 = ele se cala).",
  "**{N:Pencher la tête (portrait)}**: {N:À gauche}, {N:À droite}, {N:Tout droit} ou {N:Toute seule}.",
 ]),
 ('p', "Por exemplo: **{N:Au démarrage}** → **{N:Faire parler (portrait)}** durante 3 segundos, enquanto um texto aparece."),

 ('h2', "Para ir mais longe", 'plus'),
 ('p', "Um retrato é perfeito para histórias: leia [O modo Novel](guide:novel) para montar uma história em cartões."),
]
