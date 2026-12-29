"""Guide « Le menu Projet » (YopNext), en portugais. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "O menu Projeto do YopNext: tela, compartilhamento e publicação"
MENU = "Menu Projeto"
SOUS_TITRE = "Guia · com capturas"
DESCRIPTION = "No YopNext, o menu Projeto ajusta a tela do jogo, guarda o projeto em um arquivo zip e cria seu jogo como APK Android ou página web."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopNext, a partir da versão de teste 254. As capturas estão em inglês."
PIED = "YopNext · Menu Projeto"
BLOCS = [
 ('h2', "Para que serve", 'but'),
 ('p', "Tudo o que vale para o jogo inteiro está no menu **{N:Projet}**, no alto à esquerda."),
 ('img', 'menus/{langue}/projet.png', "O menu {N:Projet}, com o nome do projeto no alto"),

 ('h2', "A tela do jogo", 'ecran'),
 ('p', "A janela **{N:Écran du jeu...}** serve para escolher o que o jogador vê."),
 ('img', 'projet_2.jpg', "O quadro amarelo, na cena, mostra o que o jogador vê"),
 ('ul', [
  "**{N:Forme de l'écran}**: deitada ou em pé. É a mesma escolha para todas as cenas.",
  "**{N:Taille de l'écran (toutes les scènes)}**: o tamanho do quadro amarelo, em pixels. Uma imagem desse tamanho o preenche por inteiro.",
  "**{N:Adapter à l'écran du joueur}**: quando a tela do jogador tem outra forma. **{N:Garder la forme}** coloca faixas pretas, **{N:Étirer}** deforma um pouco as imagens, **{N:Remplir}** mostra o cenário em volta do quadro.",
  "**{N:Vitesse de « Déplacer de »}**: escolha **{N:La même partout}** para que os objetos tenham a mesma velocidade em todos os aparelhos.",
 ]),
 ('tip', "Escolha a forma no começo. Se mudar depois, será preciso reposicionar os objetos."),

 ('h2', "Compartilhar o projeto", 'partager'),
 ('p', "A janela **{N:Partager le projet (zip)...}** serve para guardar uma cópia, ou para dar seu projeto a alguém que tem o YopNext."),
 ('img', 'projet_3.jpg', "Exportar ou importar um projeto"),
 ('ul', [
  "**{N:Exporter le projet (zip)}**: o projeto inteiro em um só arquivo, com as imagens e os sons. Escolha onde guardar.",
  "**{N:Importer un projet (zip)...}**: o projeto recebido se junta aos seus. O que está aberto não muda.",
 ]),
 ('tip', "Faça uma cópia de vez em quando e guarde-a fora do seu tablet."),
 ('tip', "**Guardar seus projetos na internet**: ao exportar, escolha **Google Drive** ou **Dropbox** na janela que pergunta onde salvar o arquivo (o aplicativo precisa estar instalado). Se o tablet quebrar, seu projeto continua lá."),

 ('h2', "Publicar o jogo", 'publier'),
 ('p', "A janela **{N:Publier le jeu (APK, page web)...}** cria o jogo pronto: o jogador não precisa do YopNext."),
 ('img', 'projet_4.jpg', "O nome do jogo, depois um botão para cada tipo de jogo"),
 ('ul', [
  "**{N:Nom du jeu}**: o nome escrito embaixo do ícone.",
  "**{N:Identifiant Android (vide = automatique)}**: deixe vazio, o YopNext cuida disso. Se preencher, escreva palavras sem acento nem espaço, separadas por pontos: `meunome.meujogo`.",
  "**{N:Exporter le jeu en APK (Android)}**: um arquivo para instalar em um celular ou tablet Android.",
  "**{N:Exporter le jeu web (un fichier HTML)}**: uma página que abre em um navegador, no computador ou no celular.",
  "**{N:Exporter le jeu pour Windows (.exe)}**: um jogo para Windows, só na versão PC do YopNext. Leia [YopNext no PC](guide:pc).",
 ]),
 ('tip', "Para atualizar um jogo já instalado, mantenha o mesmo nome e o mesmo identificador, e exporte com a mesma instalação do YopNext."),

 ('h2', "Se não funcionar", 'souci'),
 ('ul', [
  "**Faixas pretas em volta do jogo**: a tela não tem a forma do quadro. Experimente **{N:Remplir}**.",
  "**O Android recusa instalar o APK**: permita a instalação de apps desconhecidos quando ele pedir.",
  "**Sem música no jogo web**: toque na tela uma vez, o navegador espera esse gesto.",
  "**O identificador é recusado**: são necessárias pelo menos duas palavras separadas por um ponto.",
 ]),

 ('h2', "Para ir mais longe", 'plus'),
 ('p', "Para trocar de projeto, leia [A tela inicial](guide:accueil). Para ajustar uma só cena, leia [Ajustes da cena](guide:scene)."),
]
