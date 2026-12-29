"""Guide « Les variables » (YopNext), en portugais. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "As variáveis no YopNext"
MENU = "Variáveis"
SOUS_TITRE = "Guia · com capturas"
DESCRIPTION = "Criar uma variável no YopNext para contar pontos, vidas ou lembrar um nome: variável do jogo, da cena ou de um objeto, com capturas."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopNext, a partir da versão de teste 254. As capturas estão em inglês."
PIED = "YopNext · Variáveis"
BLOCS = [
 ('h2', "Para que serve", 'but'),
 ('p', "Uma variável é uma **caixa com um nome**, que guarda um valor durante o jogo: a pontuação, as vidas, a chave encontrada, o nome do jogador. Os nós mudam o que está dentro."),

 ('h2', "Jogo, cena ou objeto?", 'portee'),
 ('ul', [
  "**{N:Jeu}**: o valor continua quando se muda de cena. É a boa escolha para pontos ou vidas.",
  "**{N:Scène}**: serve só para esta cena, e recomeça a cada vez. Por exemplo, as moedas desta fase.",
  "**{N:Objet}**: cada objeto tem a sua. Por exemplo, uma “vida” para cada inimigo.",
 ]),
 ('tip', "Na dúvida? Use **{N:Jeu}**: funciona em todo lugar."),

 ('h2', "Criar uma variável", 'creer'),
 ('ol', [
  "À esquerda, embaixo da lista **{N:Objets de la scène}**, toque em **{N:Variables...}**",
  "Toque em **{N:+ Variable}**: uma pequena janela se abre.",
  "Escolha **{N:Jeu}**, **{N:Scène}** ou **{N:Objet}**. O botão **{N:Objet}** aparece se um objeto estiver escolhido.",
  "Escreva o nome dela, por exemplo pontos, e escolha o tipo.",
  "**{N:Départ}**: o valor dela quando o jogo começa. Depois toque em **{N:Valider}**.",
 ]),
 ('img', 'variables_2.jpg', "Uma nova variável, com os 5 tipos"),

 ('h2', "Os 5 tipos", 'sortes'),
 ('ul', [
  "**{N:Nombre entier}**: 0, 3, 100. Para pontos, vidas, moedas.",
  "**{N:Nombre à virgule}**: 1.5 ou 0.25. Para uma velocidade, uma duração.",
  "**{N:Texte}**: uma palavra ou uma frase, como um nome.",
  "**{N:Oui / Non}**: a porta está aberta, ou não.",
  "**{N:Liste}**: várias coisas em sequência, como um inventário. No início, separe com vírgulas: maçã, chave.",
 ]),

 ('h2', "A janela {N:Variables}", 'fenetre'),
 ('img', 'variables_1.jpg', "A janela {N:Variables}: as do jogo, depois as da cena, depois as do objeto escolhido"),
 ('ul', [
  "Toque em uma variável para mudá-la. Se você mudar o nome, os nós acompanham sozinhos.",
  "**{N:Supprimer}** pede dois toques. O YopNext diz antes quantos nós usam a variável.",
 ]),

 ('h2', "Para um só objeto", 'objet'),
 ('ol', [
  "Toque no objeto na cena.",
  "Bem embaixo, na janela **{N:Réglages}**, toque em **{N:+ Variable}**.",
  "Dê um nome e um valor inicial, depois toque em **{N:Valider}**.",
 ]),
 ('img', 'variables_3.jpg', "Aberta a partir do objeto, a janela diz para quem é a variável"),
 ('tip', "Se você copiar o objeto, a cópia tem a mesma variável, com o próprio valor."),

 ('h2', "Usar a variável", 'servir'),
 ('ul', [
  "**{N:Modifier variable}**: colocar um valor. **{N:Ajouter à variable}**: somar 1 aos pontos, tirar 1 vida com −1.",
  "**{N:Si variable}**: fazer algo só se, por exemplo, os pontos passarem de 10.",
  "**{N:Variable changée}**: começa assim que o valor muda.",
 ]),
 ('tip', "Para mostrá-la ao jogador, escreva o nome entre chaves em um texto: `{pontos}`. Para a de um objeto: `{Inimigo.vida}`."),
 ('p', "Para um teste rápido, marque **{N:Visible en jeu}**: o nome e o valor aparecem no alto da tela. Funciona para as variáveis do jogo e da cena, não para as de um objeto."),

 ('h2', "Se não funcionar", 'souci'),
 ('ul', [
  "**O nome é recusado**: ele começa com uma letra, sem sinal especial. Um espaço vira um sublinhado _.",
  "**Os pontos voltam a zero** ao mudar de cena: é uma variável da cena. Abra-a e escolha **{N:Jeu}**.",
  "**Um nó está vermelho**: a variável dele foi excluída. Escolha outra no nó.",
  "**Tudo recomeça** quando se fecha o jogo: é normal. Para guardar os valores, use os nós **{N:Garder la partie}** e **{N:Reprendre la partie}**.",
 ]),

 ('h2', "Para ir mais longe", 'plus'),
 ('p', "Para escrever uma bela pontuação na tela, leia [Texto](guide:texte). Para os outros ajustes, leia [Os ajustes de um objeto](guide:objet)."),
]
