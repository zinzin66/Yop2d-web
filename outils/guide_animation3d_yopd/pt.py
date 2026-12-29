"""Guide « Animer un modèle 3D » (YopNext), langue : pt. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Animar um modelo 3D no YopNext"
MENU = "Animação 3D"
SOUS_TITRE = "Guia · com capturas de tela"
DESCRIPTION = "Abrir um baú, fazer um robô acenar, mexer os braços de um personagem: a ferramenta Animação 3D do YopNext anima um modelo 3D com o dedo, sem instalar mais nada."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopNext, a partir da versão de teste 267. As capturas estão em francês."
PIED = "YopNext · Animação 3D"
BLOCS = [
 ('h2', "Para que serve", 'but'),
 ('p', "Um modelo 3D costuma chegar parado. Com a ferramenta **{N:Animation 3D}**, você dá movimento a ele direto no YopNext. Há 3 maneiras:"),
 ('ul', [
  "**{N:Pièces}**: mover uma parte do modelo, como a tampa de um baú, uma porta ou uma roda.",
  "**{N:Squelette}**: dobrar os braços, as pernas ou a cabeça de um personagem que já tem ossos.",
  "**{N:Prêter une animation}**: copiar o movimento de um personagem para outro.",
 ]),

 ('h2', "Abrir a ferramenta", 'ouvrir'),
 ('ol', [
  "Toque em **{N:Outils}** no alto da tela e depois em **{N:Animation 3D...}**.",
  "Na janela **{N:Choisir un modèle}**, toque na imagem do modelo que quer animar.",
  "Escolha a aba **{N:Pièces}** ou **{N:Squelette}**.",
 ]),
 ('img', 'menus/{langue}/outils.png', "{N:Animation 3D...} fica no menu {N:Outils}"),
 ('img', 'anim3d_2.jpg', "Todos os modelos 3D do projeto, com a imagem de cada um"),
 ('tip', "A lista está vazia? Importe primeiro um modelo nos Assets. Os formatos aceitos estão em [O essencial](guide:essentiel)."),

 ('h2', "A tela da ferramenta", 'ecran'),
 ('img', 'anim3d_3.jpg', "À esquerda as peças, no meio o modelo, à direita os ajustes, embaixo o tempo"),
 ('ul', [
  "**À esquerda**: a lista das peças ou dos ossos. Você também pode tocar na peça no modelo. Uma bola amarela mostra a escolhida.",
  "**No meio**: deslize o dedo para girar em volta do modelo.",
  "**À direita**: os controles da peça. A página **{N:Tourner}** inclina ou gira a peça; a página **{N:Déplacer, taille}** move, aumenta ou diminui.",
  "**Embaixo**: os quadros-chave. Um quadro-chave é uma pose em um momento exato. O YopNext calcula sozinho o movimento entre duas poses.",
 ]),

 ('h2', "Exemplo: um baú que se abre", 'coffre'),
 ('ol', [
  "Abra o modelo do baú e toque em **{N:Nouvelle}**: você tem 3 quadros-chave, em 0, 0,5 e 1 segundo.",
  "Toque no último (1) e depois em **{N:− Image clé}**. Sobram 2: fechado e aberto.",
  "Toque no quadro-chave 0,5 e depois na tampa, na lista da esquerda.",
  "Deslize o controle **{N:Pencher en avant / en arrière}** até a tampa ficar aberta.",
  "Desmarque **{N:En boucle}**: o baú vai abrir uma vez e ficar aberto.",
  "Toque em **{N:Lecture}** para ver e depois em **{N:Enregistrer}**.",
 ]),
 ('img', 'anim3d_5.jpg', "A tampa está inclinada para trás no 2º quadro-chave, e {N:En boucle} está desmarcado"),
 ('tip', "Para ver o resultado na hora, abra o projeto on-line “Teste de animação 3D” (página **{N:Exemples}**): toque no baú e ele se abre. O robô acena para você."),

 ('h2', "Ajustar o tempo", 'temps'),
 ('ul', [
  "Cada quadro-chave mostra o seu momento, em segundos. **Deslize-o** para ir mais rápido ou mais devagar. O primeiro fica em 0.",
  "Deslize o **último** para a direita para alongar a animação.",
  "**{N:+ Image clé}** acrescenta uma pose, **{N:− Image clé}** tira a escolhida.",
  "A linha amarela mostra em que ponto está a reprodução.",
  "Errou? As setas **↶** e **↷** desfazem e refazem.",
 ]),

 ('h2', "Mover um personagem com o esqueleto", 'squelette'),
 ('img', 'anim3d_4.jpg', "Em {N:Squelette}, a lista mostra os ossos do personagem"),
 ('ol', [
  "Na aba **{N:Squelette}**, escolha um quadro-chave e depois um osso, por exemplo a parte de cima do braço.",
  "Ajuste os controles à direita. Tudo o que está preso a esse osso o acompanha: a mão segue o braço.",
  "**{N:Copier la pose de l'autre côté}** faz a mesma coisa com o outro braço ou a outra perna.",
 ]),

 ('h2', "Emprestar uma animação", 'preter'),
 ('p', "Emprestar é **copiar um movimento de um personagem para outro**. Por exemplo, o esqueleto sabe levantar os braços de alegria e o cavaleiro não sabe fazer nada. Você empresta esse movimento ao cavaleiro: agora ele também sabe, e o esqueleto não perde nada. Experimente com o projeto on-line “Teste de animação 3D”:"),
 ('ol', [
  "Em **{N:Animation 3D...}**, toque no **cavaleiro**: é ele quem vai aprender.",
  "Toque na aba **{N:Prêter une animation}**.",
  "Em **{N:Autre modèle}**, escolha o **esqueleto**: é ele quem já sabe.",
  "Em **{N:Ses animations}**, toque em **Cheer** (“comemorar”).",
  "Toque em **{N:Prêter à ce modèle}** e depois em **{N:Lecture}**: o cavaleiro se mexe.",
  "Toque em **{N:Enregistrer}** e inicie o jogo: ele se mexe no jogo também.",
 ]),
 ('img', 'anim3d_6.jpg', "À direita: o esqueleto está escolhido e depois a animação “Cheer”"),
 ('img', 'anim3d_7.jpg', "O cavaleiro agora faz o gesto do esqueleto"),
 ('att', "Os dois personagens precisam ter os **mesmos nomes de ossos**. Isso é comum quando vêm do mesmo pacote. Uma animação emprestada pode ser renomeada, encurtada, alongada ou apagada, mas não retocada pose por pose."),

 ('h2', "No jogo", 'jeu'),
 ('p', "Se a animação se chama “idle”, “walk”, “run” ou “jump”, o jogo a toca sozinho na hora certa. Se for a única animação do modelo, ela toca desde o início."),
 ('p', "**Abrir o baú quando ele é tocado**: **{N:Au démarrage}** → **{N:Vitesse de l'animation}** em 0, e o baú espera. Depois **{N:Au clic sur un objet}** → **{N:Vitesse de l'animation}** em 1, e ele se abre."),
 ('p', "Para iniciar uma animação específica entre várias, use o nó **{N:Jouer l'animation nommée}** e escreva o nome dela."),

 ('h2', "Se não funcionar", 'souci'),
 ('ul', [
  "**A aba {N:Squelette} está vazia**: este modelo não tem ossos. A ferramenta não cria ossos: use **{N:Pièces}**.",
  "**Só há uma peça**: o modelo é um bloco só, e a tampa ou a porta não pode se mover separada.",
  "**O baú fecha de novo o tempo todo**: desmarque **{N:En boucle}**.",
  "**A animação não pode ser emprestada**: os ossos dos dois modelos não têm os mesmos nomes.",
  "**Fica apertado no celular**: vire-o na horizontal.",
 ]),

 ('h2', "Para ir além", 'plus'),
 ('p', "Para animar um personagem em 2D, leia [Animação](guide:animation). Para ajustar um objeto 3D na cena, leia [Ajustes de um objeto](guide:objet)."),
]
