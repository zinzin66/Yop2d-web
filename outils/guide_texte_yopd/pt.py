"""Guide « Écrire et placer un texte » (YopNext), en portugais (mêmes blocs que fr.py)."""
TITRE = "Escrever e posicionar um texto no seu jogo"
MENU = "Texto"
SOUS_TITRE = "Guia · com capturas de tela"
DESCRIPTION = "No YopNext, a janela Texto serve para escrever uma pontuação, uma instrução ou uma mensagem, colocá-la com o dedo na cena de verdade e escolher a fonte, a cor e o contorno."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopNext, a partir da versão de teste 252. As capturas estão em francês."
PIED = "YopNext · a janela Texto"
BLOCS = [
 ('h2', "O que vamos fazer", 'but'),
 ('p', "Uma pontuação, uma instrução, o nome de um botão: a janela **Texto** permite **escrever**, **posicionar** e **decorar** um texto em um só lugar, vendo a sua cena de verdade enquanto você ajusta."),
 ('tip', "Para um título grande com relevo, ouro ou chamas, veja [Fazer um título bonito](guide:titres)."),

 ('h2', "1. Abrir a janela", 'ouvrir'),
 ('ol', [
  "Em uma cena 2D, toque em **{N:+ Ajouter}** e coloque um objeto **{N:Texte}**.",
  "**Toque nele duas vezes**: a janela se abre.",
 ]),
 ('p', "Outro caminho: escolha o texto e depois toque em **{N:Modifier le texte...}** nos ajustes dele, à direita."),
 ('img', 'texte_1.jpg', "À direita, embaixo do campo do texto: o botão {N:Modifier le texte...}"),
 ('p', "Também funciona com os botões, os painéis, as notas e os balões. Em uma cena 3D, o texto é escrito diretamente nos ajustes dele."),

 ('h2', "2. Escrever", 'ecrire'),
 ('ol', [
  "Fique na página **{N:Écrire}** e toque em **{N:Écrire...}**: o teclado se abre.",
  "Digite o seu texto. A tecla Enter passa para a linha de baixo. A cena muda enquanto você escreve.",
  "Toque em **{N:Valider}** quando terminar.",
 ]),
 ('p', "Para mostrar um número que muda, como uma pontuação, toque em **{N:+ Variable}** e escolha a sua variável. Ela é escrita entre chaves, por exemplo `{score}`, e o jogo a troca pelo valor dela."),
 ('tip', "Uma pontuação pode ficar muito comprida. Toque em **{N:Essai : grands nombres}** para ver na hora se há espaço suficiente."),

 ('h2', "3. Posicionar", 'placer'),
 ('img', 'texte_2.jpg', "A página {N:Placer}: a moldura amarela é a tela do jogo, a moldura azul é a caixa do texto"),
 ('ul', [
  "**Com o dedo**: arraste o texto. Guias cor-de-rosa aparecem quando ele está bem no meio ou alinhado perto de uma borda.",
  "**{N:Dans l'écran}**: nove quadradinhos para mandá-lo com um toque para um canto, uma borda ou o centro.",
  "**Os quadrados azuis** mudam o tamanho da caixa, não o das letras. Se a caixa for estreita, o texto passa sozinho para a linha de baixo.",
  "**O círculo** acima gira o texto.",
  "**{N:Toute la largeur}** estica a caixa de uma borda à outra da tela. **{N:Ajuster au texte}** deixa a caixa justa em volta das palavras.",
  "**{N:Dans la boîte}**: o texto fica à esquerda, no centro ou à direita, e no alto, no meio ou embaixo.",
  "**{N:Entre les lignes}** afasta as linhas, **{N:Marge}** deixa um espaço vazio em volta do texto.",
 ]),
 ('p', "**{N:Voir de près}** amplia a vista em volta do texto. Toque de novo para ver a tela inteira."),
 ('att', "Uma faixa vermelha avisa quando o texto passa da caixa ou sai da tela. Os botões dela corrigem com um toque: **{N:Agrandir la boîte}**, **{N:Rapetisser}** ou **{N:Ramener dans l'écran}**."),
 ('tip', "**{N:Rapetisser pour tenir}** é útil para uma pontuação ou um jogo em vários idiomas: as letras só ficam menores quando falta espaço."),

 ('h2', "4. Dar estilo", 'style'),
 ('img', 'texte_3.jpg', "A página {N:Style}: fonte, tamanho, cores e contorno"),
 ('ul', [
  "**{N:Départ rapide}**: quatro estilos prontos, **{N:Score}**, **{N:Dialogue}**, **{N:Comique}** e **{N:Pixel}**. O jeito mais fácil de começar.",
  "**{N:Taille}** muda o tamanho das letras.",
  "**{N:Couleur du texte}**: doze cores, e o botão **...** para escolher qualquer outra.",
  "**{N:Contour}**, **{N:Ombre}** ou **{N:Sans contour}**: um contorno escuro deixa o texto legível em qualquer fundo.",
 ]),
 ('p', "Para um botão ou um painel, esta página só ajusta a fonte e a cor do texto."),

 ('h2', "5. Escolher a fonte", 'police'),
 ('p', "Toque em **{N:Police}** no alto da página **{N:Style}**. Cada nome é escrito com a própria fonte."),
 ('img', 'texte_4.jpg', "As 14 fontes incluídas, e {N:Importer...} para as suas"),
 ('p', "As fontes incluídas são livres: você pode usá-las em um jogo gratuito ou vendido. **{N:Importer...}** pega um arquivo `.ttf` ou `.otf` do seu tablet."),
 ('p', "Você também pode mudar a fonte sem abrir a janela, nos ajustes do texto, à direita."),
 ('att', "Antes de importar uma fonte encontrada na Internet, confira se a licença dela permite usá-la em um jogo."),

 ('h2', "6. Guardar ou cancelar", 'garder'),
 ('ul', [
  "**↶** e **↷** desfazem ou refazem, quantas vezes você precisar.",
  "**{N:Valider}** guarda tudo e fecha a janela.",
  "**{N:Annuler}** fecha a janela e deixa o texto como estava antes.",
 ]),
 ('p', "No jogo, o nó **{N:Modifier le texte}** muda as palavras. A caixa, a fonte e as cores continuam iguais."),
]
