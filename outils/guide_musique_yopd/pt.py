"""Guide « Créer une musique » (YopNext), en portugais (mêmes blocs que fr.py)."""
TITRE = "Criar uma música para o seu jogo"
MENU = "Música"
SOUS_TITRE = "Guia · com capturas de tela"
DESCRIPTION = "No YopNext, a ferramenta Música cria a música do seu jogo sem precisar saber nada de teoria musical: você coloca blocos prontos, escolhe entre 34 instrumentos ou deixa o YopNext inventar uma música."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopNext, a partir da versão de teste 243. As capturas estão em francês."
PIED = "YopNext · a ferramenta Música"
BLOCS = [
 ('h2', "O que vamos fazer", 'but'),
 ('p', "A ferramenta **Música** cria a música do seu jogo, **sem precisar saber nada de teoria musical**. Uma música é feita de **blocos** prontos (uma melodia, acordes, um baixo, um ritmo) colocados um ao lado do outro, como tijolos. Cada linha é tocada por um **instrumento**."),
 ('tip', "Com pressa? Toque em **{N:Inventer...}**, escolha um clima e depois **{N:Créer le son}**: sua música fica pronta em três toques."),

 ('h2', "1. Abrir a ferramenta", 'ouvrir'),
 ('p', "Em um projeto aberto, toque em **{N:Outils}** e depois em **{N:Musique...}**."),
 ('img', 'menus/{langue}/outils.png', "O menu {N:Outils}: {N:Musique...} fica no grupo {N:Effets et sons}"),
 ('p', "Você também pode ir pelos **{N:Assets}**: pasta **{N:Musiques}**, botão **{N:Créer}**. Para mexer em uma música que já existe, escolha-a nessa pasta e toque em **{N:Modifier}**."),

 ('h2', "2. A tela da ferramenta", 'ecran'),
 ('img', 'musique_2.jpg', "Uma música: à esquerda os instrumentos, à direita os blocos deles, compasso após compasso"),
 ('ul', [
  "**À esquerda**, os **{N:Instruments}**: uma linha por instrumento. **{N:Muet}** faz ele ficar em silêncio, **{N:Seul}** silencia todos os outros, o **controle verde** ajusta o volume dele.",
  "**À direita**, a grade: as colunas numeradas são os **compassos** (o tempo que passa). Um retângulo colorido é um **bloco**.",
  "**No alto**: o **nome** da música, **{N:▶ Écouter}**, a **{N:Vitesse}**, o número de compassos (botões **–** e **+**) e **{N:Boucle}** (a música recomeça do início, sem pausa).",
  "**↶** e **↷** desfazem ou refazem, quantas vezes você precisar (a partir do teste 259).",
 ]),
 ('tip', "Com **dois dedos** na grade, você se desloca e dá zoom. Um dedo deslizando na coluna dos instrumentos faz ela rolar."),

 ('h2', "3. Deixar o YopNext inventar", 'inventer'),
 ('ol', [
  "Toque em **{N:Inventer...}**.",
  "Escolha um clima: **{N:Joyeux}**, **{N:Calme}**, **{N:Mystère}**, **{N:Donjon}**, **{N:Pirate}**…",
  "A música toca na hora. Toque **de novo no mesmo clima** para ter outra ideia.",
  "Quando você gostar, toque em **{N:Garder celle-ci}**.",
 ]),
 ('img', 'musique_3.jpg', "{N:Inventer une musique}: um clima, e o YopNext escolhe os blocos e os instrumentos"),
 ('p', "Nada se perde: **↶** traz de volta a sua música de antes."),

 ('h2', "4. Colocar um bloco", 'bloc'),
 ('ol', [
  "Toque em uma **casa vazia** da grade, na linha de um instrumento.",
  "Escolha a família: **{N:Mélodies}**, **{N:Accords}** ou **{N:Lignes de basse}** (para uma bateria: **{N:Rythmes}**).",
  "O botãozinho **▶** toca um bloco para você ouvir. Toque no nome dele para colocá-lo.",
 ]),
 ('img', 'musique_4.jpg', "{N:Poser un bloc}: ▶ para ouvir, o nome para colocar; os climas filtram a lista"),
 ('p', "Toque em um bloco já colocado para ajustá-lo: **{N:Modifier les notes}**, **{N:Répéter à la suite}**, ou retirá-lo. Para **mover** o bloco, arraste-o."),
 ('img', 'musique_9.jpg', "Um bloco escolhido (moldura branca): os ajustes dele aparecem embaixo"),
 ('tip', "Uma música gostosa de ouvir costuma ter quatro linhas: uma melodia, acordes, um baixo e um ritmo, no **mesmo clima**."),

 ('h2', "5. Trocar de instrumento", 'instrument'),
 ('ol', [
  "Toque no **nome de um instrumento**, à esquerda.",
  "Toque em **▶** para ouvi-lo e depois no nome dele para escolhê-lo.",
 ]),
 ('img', 'musique_5.jpg', "{N:Changer d'instrument}: 34 instrumentos organizados por família"),
 ('p', "Sete instrumentos estão **sempre lá** ({N:Synthé}, {N:Nappe}, {N:Basse synthé}, {N:Boîte à rythmes}…). Os **27 instrumentos de verdade** (piano, violões e guitarras, violino, flautas, bateria…) ficam em um pequeno módulo: toque em **{N:Télécharger}** uma única vez, com Internet."),
 ('p', "Para ter mais uma linha: **{N:+ Instrument}**, bem no fim da coluna. Para tirar uma: toque no nome dela e depois em **{N:Enlever cette piste}**."),

 ('h2', "6. Desenhar as suas próprias notas", 'notes'),
 ('p', "Na janela {N:Poser un bloc}, toque em **{N:Dessiner mes notes}** (ou em **{N:Modifier les notes}** em um bloco já colocado)."),
 ('img', 'musique_6.jpg', "As notas de um bloco: quanto mais alto o traço, mais aguda a nota; quanto mais comprido, mais ela dura"),
 ('ul', [
  "**Toque** em uma casa para colocar uma nota. **Deslize para a direita** para deixá-la mais longa. **Toque nela de novo** para tirá-la.",
  "**{N:Faciles}** deixa só as notas que sempre soam bem juntas: ideal para começar. **{N:Blanches}** mostra as teclas brancas do piano, **{N:Toutes (musique)|Toutes}** mostra tudo.",
  "**{N:Une idée ?}** escreve uma pequena melodia para você.",
  "**{N:Défiler}**: o dedo move a grade em vez de desenhar. Toque de novo para voltar a desenhar.",
  "**{N:Vider}** apaga todas as notas do bloco.",
 ]),
 ('att', "Um bloco colocado várias vezes na música muda **em todos os lugares** quando você altera as notas dele. O YopNext oferece então **{N:Seulement celui-ci}**."),

 ('h2', "7. Criar o som e ouvi-lo no jogo", 'son'),
 ('ol', [
  "Toque em **{N:Créer le son}**: abre-se uma janela com o nome, a duração e o tamanho da música.",
  "Mude o **nome** se quiser e toque em **{N:Valider}**. O YopNext grava então o arquivo: alguns segundos.",
  "Toque em **{N:Musique de cette scène}**: a cena aberta vai tocar essa música.",
 ]),
 ('img', 'musique_10.jpg', "A janela {N:Créer le son}: o nome, depois {N:Valider} ou {N:Annuler}"),
 ('img', 'musique_7.jpg', "A música está pronta: ela fica guardada nos {N:Assets}, pasta {N:Musiques}"),
 ('p', "Com os nós, é **{N:Jouer une musique}**: por exemplo **{N:Au démarrage}** → **{N:Jouer une musique}**."),
 ('tip', "O jogo exportado leva só o som: ele não precisa nem dos instrumentos, nem da ferramenta."),

 ('h2', "8. Uma música nova, ou reabrir uma", 'nouvelle'),
 ('img', 'musique_8.jpg', "Uma música novinha, depois de {N:Nouvelle (musique)|Nouvelle}"),
 ('ul', [
  "**{N:Nouvelle (musique)|Nouvelle}** recomeça com uma música vazia. A anterior volta com ↶.",
  "**{N:Ouvrir...}** mostra as músicas do seu projeto e dez músicas **prontas**, para ouvir e depois transformar.",
 ]),
 ('p', "As músicas feitas com Yop2D ou Yop2D Next (arquivos `.musique.json`) também abrem com **{N:Ouvrir...}**."),
]
