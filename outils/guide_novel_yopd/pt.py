"""Guide « Le mode Novel » (YopD), em português (mesmos blocos de fr.py ; traduzido por Claude, não revisado)."""
TITRE = "O modo Novel: uma história em cartões"
MENU = "O modo Novel"
SOUS_TITRE = "Apresentação · com capturas de tela"
DESCRIPTION = "No YopD, crie uma visual novel como uma história em quadrinhos: cada cartão é uma cena de verdade, você liga os cartões, escolhe quando passar para o próximo e só adiciona nós se quiser."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopD. As capturas vêm da versão de teste 206, em francês. Esta página vai crescer aos poucos."
PIED = "YopD · o modo Novel"
BLOCS = [
 ('h2', "Uma história que se monta como uma história em quadrinhos", 'idee'),
 ('p', "No modo **{N:Novel}**, a sua história é um **mapa**: cada cartão é uma cena e setas os ligam. Você vê a história inteira de uma vez, com seus caminhos e seus finais."),
 ('p', "Cada cartão é uma **cena de verdade** do YopD: cenário, personagens, diálogo… e tudo o que o motor sabe fazer. Uma história completa, com escolhas e vários finais, se faz **sem nenhum nó**. Os nós estão lá a mais, para deixar uma cena ainda mais viva."),

 ('h2', "1. Criar um projeto Novel", 'creer'),
 ('ol', [
  "Na tela inicial do YopD, toque em **{N:+ Créer un projet...}**.",
  "Escreva o **{N:Nom du jeu}**.",
  "Em **{N:Première scène}**, escolha **{N:Novel}**.",
  "Escolha a tela: **{N:Paysage (couché)}** ou **{N:Portrait (debout)}**.",
  "Toque em **{N:Créer}**.",
 ]),
 ('img', 'novel_1.jpg', "A janela {N:Nouveau projet}, com {N:Novel} escolhido"),
 ('tip', "O YopD prepara sozinho uma **{N:Écran titre}** (a cena {N:Départ}) e o **{N:Menu du joueur}** (salvamentos, histórico, leitura automática…). São cenas comuns: mude-as como quiser."),

 ('h2', "2. O mapa da história", 'carte'),
 ('p', "O botão **{N:Histoire}**, no alto, abre o mapa. Cada cartão mostra a foto da sua cena."),
 ('img', 'novel_2.jpg', "O mapa: {N:Écran titre}, depois « La rencontre », depois « Lina et Tom », que leva a duas cenas"),
 ('ul', [
  "**Tocar** um cartão o seleciona; **tocar de novo** o abre.",
  "**Arrastar** um cartão o move; arrastar o fundo permite passear pelo mapa.",
  "O painel **{N:Scènes}**, à esquerda: {N:+ Nouvelle}, {N:Ouvrir}, {N:Dupliquer}, {N:Renommer}, {N:Départ} (a cena onde o jogo começa), {N:Dupliquer sans les textes} (a cópia guarda o cenário, os personagens e as setas, mas não as falas) e {N:Supprimer}.",
  "O **{N:Menu du joueur}** fica à parte (etiqueta « HUD »): ele aparece por cima de toda a história, não é ligado.",
 ]),

 ('h2', "3. Ligar os cartões", 'relier'),
 ('ol', [
  "Puxe a pequena seta **▶** à direita de um cartão até outro cartão: as duas cenas ficam ligadas.",
  "Solte a seta num lugar vazio: o YopD cria uma **nova cena**, já ligada.",
  "Duas setas que saem do mesmo cartão formam uma **escolha**: os fios ficam laranja.",
 ]),

 ('h2', "4. Dentro de um cartão: uma cena de verdade", 'scene'),
 ('p', "Abra um cartão: é uma cena do YopD, com seu cenário e seus personagens. Embaixo, uma barra reúne tudo o que é preciso para contar a história:"),
 ('img', 'novel_4.jpg', "A cena « Dans la maison » (Na casa) e a barra de baixo"),
 ('ul', [
  "**{N:Personnages}**: quem está na cena.",
  "**{N:Dialogue}**: as falas, numa tabela (quem fala, o texto, ao toque ou depois de alguns segundos).",
  "**{N:Suite de la scène|Suite}**: quando e para qual cena a história continua (veja abaixo).",
  "**{N:Ambiance}**, **{N:Style}**: a atmosfera da cena e a aparência dos textos.",
  "**{N:Chrono}**: um tempo limite para responder.",
  "**{N:Champ de texte}**: o jogador escreve (o nome dele, um código…).",
  "**{N:Langues}**: a história em vários idiomas.",
 ]),

 ('h2', "5. A janela « A seguir »: quando passar para a próxima cena", 'suite'),
 ('p', "Cada seta do mapa aparece aqui, com o nome da cena para onde leva. Para cada uma, **{N:quand :}** diz o que a dispara:"),
 ('img', 'novel_5.jpg', "As 5 maneiras de passar para a próxima cena"),
 ('ul', [
  "**{N:fin du dialogue}**: a história continua assim que a última fala é lida.",
  "**{N:une réponse}**: aparece um botão, com o texto que você escreve (aqui « Je vais vous aider ! », Vou ajudar vocês!).",
  "**{N:un chrono}**: a história continua depois de alguns segundos.",
  "**{N:un toucher}**: o jogador toca um objeto da cena (uma porta, uma chave…).",
  "**{N:une variable}**: a história continua se uma variável tiver o valor certo (o código certo, corações suficientes…).",
 ]),
 ('p', "Embaixo de uma resposta, **{N:donne :}** muda uma variável quando o jogador a escolhe: por exemplo « amitie » {N:ajoute} 1. É assim que se contam os corações de amizade."),
 ('img', 'novel_3.jpg', "Duas respostas: a primeira dá +1 a « amitie »"),
 ('ul', [
  "**{N:Choisir sur l'image}**: coloque os botões das respostas onde quiser na imagem.",
  "**{N:Voir la carte}**: volta ao mapa da história.",
  "**{N:+ Lancer mon nœud}**: em vez de ir para uma cena, a seta executa um dos seus nós (por exemplo uma pequena animação antes de continuar).",
 ]),
 ('tip', "Tudo isso funciona **sem nós**: o YopD lê as setas sozinho. Uma história inteira, com suas escolhas, seus cronômetros e vários finais, se monta com o mapa e a janela {N:Suite de la scène|Suite}."),

 ('h2', "6. Os nós, para ir mais longe (se quiser)", 'noeuds'),
 ('p', "Como cada cartão é uma cena de verdade, você pode abrir a página **{N:Nœuds}** dela e adicionar tudo o que o YopD sabe fazer. Algumas ideias:"),
 ('ul', [
  "**Um vídeo**: coloque um objeto {N:Vidéo} na cena e depois o nó {N:Jouer la vidéo} (uma introdução, uma lembrança, uma tela de TV…).",
  "**Animações**: um personagem que dá pulinhos, uma porta que se abre, com {N:Jouer une animation}.",
  "**Um minijogo**: uma cena pode ser um pequeno jogo 2D de verdade. Veja [Um minijogo na sua história](guide:novel#mini-jeu).",
  "**Os nós do Novel**: {N:Quand le dialogue est fini}, {N:Lancer le dialogue}, {N:Aller à la ligne du dialogue}, {N:Poser un choix}…",
 ]),
 ('p', "Tudo o que a sua imaginação quiser: o mapa conta a história, os nós dão vida a ela."),

 ('h2', "7. Um minijogo na sua história", 'mini-jeu'),
 ('p', "Um minijogo é uma cena como as outras: no mapa, toque em **{N:+ Nouvelle}** e construa o seu jogo nela. Depois, escolha como ele entra na história:"),
 ('ul', [
  "**No lugar da imagem** (o mais simples): ligue a cena anterior ao minijogo com uma seta, como qualquer cartão.",
  "**Por cima da imagem**: na cena da história, o nó {N:Quand le dialogue est fini} e depois {N:Ouvrir le HUD} com a cena do minijogo. O cenário continua atrás.",
  "**Dentro da cena**: igual, com {N:Placer une scène} no lugar de {N:Ouvrir le HUD}. Os objetos dele são adicionados à sua cena, como um prefab (o botão {N:→ Prefab} não existe em um projeto Novel).",
 ]),
 ('img', 'novel_6.jpg', "O minijogo aberto por cima da imagem da história"),
 ('img', 'novel/{langue}/lancer.png', "Na cena da história"),
 ('p', "**Para voltar à história**, é o minijogo que decide. Quando o jogador ganhar, use {N:Aller à la scène} e escolha a continuação. As variáveis mantêm o valor: uma pontuação ou uma escolha ainda conta depois."),
 ('img', 'novel/{langue}/gagner.png', "No minijogo: o jogador toca no urso e a história continua"),
 ('att', "Só pode haver um HUD aberto. Se o seu minijogo é um HUD, abra de novo o **{N:Menu du joueur}** logo antes de {N:Aller à la scène}, como na imagem. Senão, o minijogo recomeça na cena seguinte."),
 ('att', "Com {N:Ouvrir le HUD} ou {N:Placer une scène}, o YopD não mostra o joystick dele. Adicione um **{N:Joystick}** e um **{N:Bouton d'action}** na cena do minijogo."),
 ('att', "A seta « {N:une variable} » é verificada uma única vez, no fim do diálogo. Ela não faz sair de um minijogo: use {N:Aller à la scène}."),
 ('p', "**E em 3D?** Os cartões de um projeto Novel são em 2D. Para misturar uma história e um jogo em 3D, crie um projeto 2D ou 3D: ele aceita os dois tipos de cenas. Conte a sua história com os nós {N:Dire} e {N:Poser un choix}, sem o mapa."),

 ('h2', "Para ir mais longe", 'plus'),
 ('p', "Para ver uma história completa, abra a aba **{N:Exemples}** da tela inicial do YopD e baixe « Cadê o Pompon? »: cronômetro, chave escondida, baú com código, nome do jogador e 4 finais."),
 ('p', "Quer um nó só seu? Leia [Criar um nó com um script](guide:noeud-script)."),
]
