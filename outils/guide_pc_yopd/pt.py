"""Guide « YopNext sur PC » (YopNext), langue : pt. Mise en forme : voir outils/generer_yopd.py. Traduit par Claude, PAS RELU."""
TITRE = "YopNext no PC (Windows): instalar e exportar em .exe"
MENU = "YopNext no PC"
SOUS_TITRE = "Guia · versão Windows"
DESCRIPTION = "O YopNext também existe para PCs com Windows 10 e 11: instale a versão PC, passe um projeto do tablet para o PC e exporte seu jogo em .exe."
DEPUIS = "ℹ️ Para o YopNext no Windows, a partir da versão de teste 11 para Windows."
PIED = "YopNext · YopNext no PC"
BLOCS = [
 ('h2', "Para que serve", 'but'),
 ('p', "É o mesmo YopNext do Android, com mouse e tela grande. Você pode começar um jogo no tablet e continuar no PC. A versão PC também cria jogos para Windows, em um único arquivo **.exe**."),
 ('tip', "A versão PC melhora a cada versão de teste. Lembre-se de guardar uma cópia dos seus projetos."),

 ('h2', "Instalar o YopNext", 'installer'),
 ('ol', [
  "Confira seu PC: é preciso ter Windows 10 ou 11, de 64 bits.",
  "Baixe a versão Windows (um arquivo zip) na [página do YopNext](accueil:essai).",
  "Clique com o botão direito no zip e escolha “Extrair tudo”. Não abra o YopNext de dentro do zip.",
  "Abra a pasta `YopNext` e dê dois cliques em `YopNext.exe`.",
 ]),
 ('tip', "Deixe `YopNext.pak` ao lado de `YopNext.exe`: o YopNext precisa dele para abrir."),

 ('h2', "O mouse e o teclado", 'souris'),
 ('ul', [
  "**A roda**: zoom, na cena e na página dos nós.",
  "**O botão direito ou o do meio, segurado**: mover a vista da cena.",
  "**A tecla F11**: entrar na tela cheia ou sair dela.",
  "**A tecla Esc**: para o jogo que você está testando. No editor, ela fecha o que está aberto, uma coisa de cada vez: um menu, depois uma janela.",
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
 ('tip', "**Sem cabo, pela internet**: ao exportar, escolha **Google Drive** ou **Dropbox** na janela que pergunta onde salvar o arquivo (o aplicativo precisa estar instalado). No PC, baixe o zip pelo site deles e depois importe-o."),

 ('h2', "Publicar o jogo pelo PC", 'publier'),
 ('p', "Abra **{N:Projet}** → **{N:Publier le jeu (.exe, page web)...}**. No PC, você pode criar um jogo para Windows (.exe) ou um jogo web:"),
 ('ul', [
  "✅ **{N:Exporter le jeu pour Windows (.exe)}**: um jogo para PCs com Windows. O YopNext no Android não tem este botão.",
  "✅ **{N:Exporter le jeu web (un fichier HTML)}**: uma página que se abre em um navegador.",
  "❌ **{N:Exporter le jeu en APK (Android)}**: ainda não é possível no PC. Passe seu projeto para um aparelho Android e exporte o APK por lá.",
 ]),

 ('h2', "O jogo em .exe", 'exe'),
 ('ul', [
  "**Um único arquivo**, de cerca de 30-40 MB. Entregue-o como está: o jogador não precisa do YopNext.",
  "**Tela cheia**: o jogo começa em tela cheia. F11 troca de modo. Esc sai da tela cheia e depois fecha o jogo.",
  "**O ícone**: adicione ao projeto uma imagem chamada `icon`. Senão, o jogo usa o ícone do YopNext.",
  "**O aviso do Windows**: o jogador pode ver “O Windows protegeu o computador”, porque o arquivo não é assinado. Avise-o.",
  "**Uma nova versão**: mantenha o mesmo nome do jogo, e o jogador encontra de novo suas partidas salvas.",
 ]),

 ('h2', "Ainda não é possível no PC", 'limites'),
 ('ul', [
  "**Criar um APK**: é preciso um aparelho Android.",
  "**Reproduzir vídeos**: por enquanto eles só funcionam no Android e no jogo web.",
  "**Escrever um script dentro do YopNext**: ele se abre no Bloco de Notas do Windows.",
 ]),

 ('h2', "Se não funcionar", 'souci'),
 ('ul', [
  "**“O Windows protegeu o computador”**: a versão de teste não é assinada. Se o arquivo vem mesmo do nosso site ou do nosso Discord, escolha “Mais informações” e depois “Executar assim mesmo”.",
  "**O YopNext não abre**: confira se o zip foi extraído e se `YopNext.pak` está ao lado de `YopNext.exe`.",
  "**Está lento ou há um defeito**: envie o arquivo `DIAGNOSTIC.txt`, que fica ao lado de `YopNext.exe`, no [Discord](https://discord.gg/nHqCcqHZNQ). Ele não contém nada pessoal.",
 ]),

 ('h2', "Para ir mais longe", 'plus'),
 ('p', "Para a tela do jogo e as outras exportações, leia [Menu Projeto](guide:projet). Para cuidar dos seus projetos, leia [A tela inicial](guide:accueil)."),
]
