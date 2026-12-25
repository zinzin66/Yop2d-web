"""Guide « YopD sur PC » (YopD), langue : pt. Mise en forme : voir outils/generer_yopd.py. Traduit par Claude, PAS RELU."""
TITRE = "YopD no PC (Windows): instalar e exportar em .exe"
MENU = "YopD no PC"
SOUS_TITRE = "Guia · versão Windows"
DESCRIPTION = "O YopD também existe para PCs com Windows 10 e 11: instale a versão PC, passe um projeto do tablet para o PC e exporte seu jogo em .exe."
DEPUIS = "ℹ️ Para o YopD no Windows, a partir da versão de teste 6 para Windows."
PIED = "YopD · YopD no PC"
BLOCS = [
 ('h2', "Para que serve", 'but'),
 ('p', "É o mesmo YopD do Android, com mouse e tela grande. Você pode começar um jogo no tablet e continuar no PC. A versão PC também cria jogos para Windows, em um único arquivo **.exe**."),
 ('tip', "A versão PC melhora a cada versão de teste. Lembre-se de guardar uma cópia dos seus projetos."),

 ('h2', "Instalar o YopD", 'installer'),
 ('ol', [
  "Confira seu PC: é preciso ter Windows 10 ou 11, de 64 bits.",
  "Baixe o arquivo zip da versão Windows no [Discord](https://discord.gg/nHqCcqHZNQ).",
  "Clique com o botão direito no zip e escolha “Extrair tudo”. Não abra o YopD de dentro do zip.",
  "Abra a pasta `YopD` e dê dois cliques em `YopD.exe`.",
 ]),
 ('tip', "Deixe `YopD.pak` ao lado de `YopD.exe`: o YopD precisa dele para abrir."),

 ('h2', "O mouse e o teclado", 'souris'),
 ('ul', [
  "**A roda**: zoom, na cena e na página dos nós.",
  "**O botão direito ou o do meio, segurado**: mover a vista da cena.",
  "**A tecla F11**: entrar na tela cheia ou sair dela.",
  "**A tecla Esc**: para o jogo que você está testando. Se nenhum jogo estiver rodando, ela fecha o YopD. Salve seu projeto antes.",
  "**Ctrl + Z e Ctrl + Y**: desfazer e refazer.",
  "**Importar uma imagem ou um som**: a janela normal do Windows se abre para escolher o arquivo.",
 ]),

 ('h2', "Do tablet para o PC", 'passer'),
 ('p', "Um projeto passa de um aparelho para outro em um arquivo zip."),
 ('ol', [
  "No tablet: **{N:Projet}** → **{N:Partager le projet (zip)...}** → **{N:Exporter le projet (zip)}**.",
  "Copie o arquivo zip para o PC (cabo USB, pendrive, e-mail…).",
  "No PC: na tela inicial, escolha **{N:Importer (zip)...}**.",
 ]),
 ('tip', "Do PC para o tablet é igual. O projeto importado é uma cópia: trabalhe em um só aparelho de cada vez."),
 ('tip', "Um projeto salvo com a versão de teste 7 para Windows pode perder no Android (versões 254 e 255) 5 imagens que vêm com o YopD: o duende, a caixa, a bola, a moeda e a estrela. Suas próprias imagens não são afetadas."),

 ('h2', "Publicar o jogo pelo PC", 'publier'),
 ('p', "Abra **{N:Projet}** → **{N:Publier le jeu (APK, page web)...}**."),
 ('ul', [
  "**{N:Exporter le jeu pour Windows (.exe)}**: um jogo para PCs com Windows. Este botão só existe na versão PC.",
  "**{N:Exporter le jeu web (un fichier HTML)}**: uma página que se abre em um navegador.",
  "**{N:Exporter le jeu en APK (Android)}**: ainda não é possível no PC. Passe seu projeto para um aparelho Android e exporte o APK por lá.",
 ]),

 ('h2', "O jogo em .exe", 'exe'),
 ('ul', [
  "**Um único arquivo**, de cerca de 30-40 MB. Entregue-o como está: o jogador não precisa do YopD.",
  "**Tela cheia**: o jogo começa em tela cheia. F11 troca de modo. Esc sai da tela cheia e depois fecha o jogo.",
  "**O ícone**: adicione ao projeto uma imagem chamada `icon`. Senão, o jogo usa o ícone do YopD.",
  "**O aviso do Windows**: o jogador pode ver “O Windows protegeu o computador”, porque o arquivo não é assinado. Avise-o.",
  "**Uma nova versão**: mantenha o mesmo nome do jogo, e o jogador encontra de novo suas partidas salvas.",
 ]),

 ('h2', "Ainda não é possível no PC", 'limites'),
 ('ul', [
  "**Criar um APK**: é preciso um aparelho Android.",
  "**Reproduzir vídeos**: por enquanto eles só funcionam no Android e no jogo web.",
  "**Escrever um script dentro do YopD**: ele se abre no Bloco de Notas do Windows.",
 ]),

 ('h2', "Se não funcionar", 'souci'),
 ('ul', [
  "**“O Windows protegeu o computador”**: a versão de teste não é assinada. Se o arquivo vem mesmo do nosso Discord, escolha “Mais informações” e depois “Executar assim mesmo”.",
  "**O YopD não abre**: confira se o zip foi extraído e se `YopD.pak` está ao lado de `YopD.exe`.",
  "**Está lento ou há um defeito**: envie o arquivo `DIAGNOSTIC.txt`, que fica ao lado de `YopD.exe`, no [Discord](https://discord.gg/nHqCcqHZNQ). Ele não contém nada pessoal.",
 ]),

 ('h2', "Para ir mais longe", 'plus'),
 ('p', "Para a tela do jogo e as outras exportações, leia [Menu Projeto](guide:projet). Para cuidar dos seus projetos, leia [A tela inicial](guide:accueil)."),
]
