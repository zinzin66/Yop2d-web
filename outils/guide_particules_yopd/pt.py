"""Guide "Create your own particle effects" for YopNext, in Brazilian Portuguese (same blocks as en.py). Translated by Claude, NOT PROOFREAD."""
TITRE = "Crie seus próprios efeitos de partículas"
MENU = "Efeitos de partículas"
SOUS_TITRE = "Guia · fogo, neve, faíscas, magia… em 2D e em 3D"
DESCRIPTION = "Com a ferramenta Partículas do YopNext, você cria seus próprios efeitos sem escrever nada: comece por um modelo (fogo, fumaça, neve, explosão…), ajuste com controles deslizantes vendo o resultado na hora, depois coloque o efeito na cena ou dispare-o com um nó. Em 2D e em 3D."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopNext, a partir da versão de teste 247 (a ferramenta existe desde a versão de teste 235, o 3D desde a versão de teste 243). As capturas de tela estão em francês."
PIED = "YopNext · crie seus próprios efeitos de partículas"
BLOCS = [
 ('h2', "O que são partículas?", 'quoi'),
 ('p', "Um efeito de partículas é **uma imagem pequena repetida dezenas de vezes**, que se move, cresce, muda de cor e depois some. Com uma imagem de chama que sobe, você tem um fogo. Com um floco que cai, neve. Com uma estrela que voa para todos os lados, um brilho de magia."),
 ('p', "No YopNext, você cria seus efeitos em uma ferramenta à parte, **sem escrever nada**: você mexe nos controles e vê o resultado na hora."),

 ('h2', "1. Abrir a ferramenta", 'ouvrir'),
 ('ol', [
  "Abra um projeto e toque em **{N:Outils}** na barra de cima.",
  "Toque em **{N:Particules...}**: a janela **{N:Particules}** se abre.",
 ]),
 ('img', 'particules_1.jpg', "A janela {N:Particules}: os modelos à esquerda, a prévia no meio, os ajustes à direita"),
 ('ul', [
  "**À esquerda**, os **{N:Modèles}** e, embaixo, **{N:Mes effets}** (os que você já salvou).",
  "**No meio**, a **{N:Aperçu en direct}**: seu efeito ganha vida na sua frente.",
  "**À direita**, os ajustes, em duas páginas: **{N:Mouvement}** e **{N:Apparence}**.",
 ]),
 ('tip', "Em um celular em pé, as mesmas partes ficam uma embaixo da outra: a prévia em cima, os modelos e os ajustes embaixo."),

 ('h2', "2. Começar por um modelo", 'modeles'),
 ('p', "Há **12 modelos**. Cada botão mostra seu efeito **em miniatura, em movimento**: você vê o que está escolhendo antes de tocar."),
 ('ul', [
  "Efeitos **que duram**: {N:Feu}, {N:Fumée}, {N:Étincelles}, {N:Magie}, {N:Neige}, {N:Bulles}, {N:Pluie}, {N:Cœurs}.",
  "Efeitos **de uma vez só**: {N:Explosion}, {N:Confettis}, {N:Poussière}, {N:Étoiles}.",
 ]),
 ('p', "Toque em um modelo: a prévia mostra o efeito na hora. Você pode deixá-lo como está ou mudar tudo."),

 ('h2', "3. Ajustar o movimento", 'mouvement'),
 ('p', "Na página **{N:Mouvement}**, cada linha tem um controle deslizante e dois botões, **–** e **+**, para ajustar com precisão:"),
 ('ul', [
  "**{N:Quantité}**: poucas ou muitas partículas.",
  "**{N:Vitesse}**: elas saem devagar ou bem depressa.",
  "**{N:Direction}**: para cima, para baixo, para a esquerda, para a direita…",
  "**{N:Étalement}**: um jato fino, um leque ou todas as direções (360°).",
  "**{N:Durée de vie}**: quanto tempo uma partícula fica visível.",
  "**{N:Poids}**: as partículas caem (como faíscas) ou sobem (como fumaça).",
  "**{N:Zone de départ}**: todas nascem no mesmo ponto ou em uma área larga (para uma chuva na tela toda, por exemplo).",
 ]),
 ('tip', "Embaixo da prévia: **{N:Sans arrêt}** mostra um efeito que dura, **{N:Une salve}** mostra um disparo só, **{N:Rejouer}** toca de novo e **{N:Fond}** troca o fundo para você ver bem um efeito claro ou escuro."),

 ('h2', "4. Ajustar a aparência", 'apparence'),
 ('img', 'particules_2.jpg', "A página {N:Apparence}: a imagem, os tamanhos, a opacidade, as cores"),
 ('ul', [
  "**{N:Choisir une image...}**: a imagem que é repetida (veja o próximo passo).",
  "**{N:Taille au départ}** e **{N:Taille à la fin}**: uma chama nasce grande e termina pequena; a fumaça faz o contrário.",
  "**{N:Opacité}**: partículas bem visíveis ou quase transparentes.",
  "**{N:Couleur au départ}** e **{N:Couleur à la fin}**: cada partícula passa de uma para a outra durante sua vida (amarelo e depois vermelho para um fogo).",
  "**{N:Lumineux}**: as partículas se somam e brilham, perfeito para fogo e magia. Desligue para fumaça ou poeira.",
  "**{N:Tourne}**: cada partícula gira em torno de si mesma.",
  "**{N:Couleurs au hasard}**: cada partícula pega uma cor diferente, como confetes.",
 ]),

 ('h2', "5. Escolher a imagem da partícula", 'image'),
 ('p', "Toque em **{N:Choisir une image...}**. Um menu bem no alto diz de onde vêm as imagens mostradas:"),
 ('ul', [
  "**{N:Images fournies avec YopNext (libres de droits)}**: algumas formas simples e 34 imagens que já vêm no YopNext.",
  "**Um tema de um módulo instalado**: por exemplo o módulo **Partículas** (50 imagens: folhas, flocos, gotas, estrelas, brilhos de luz, corações, notas…), organizadas em quatro temas.",
  "**{N:Plus d'images (Modules)...}**: leva você à aba **{N:Modules}** da tela inicial para instalar mais. Salve seu efeito antes.",
 ]),
 ('img', 'particules_3.jpg', "Escolha da imagem: aqui, o tema “Luz” do módulo Partículas"),
 ('p', "Bem embaixo, **{N:Mes images}** oferece as imagens do seu projeto, e **{N:Importer...}** busca uma no seu aparelho."),
 ('tip', "As imagens brancas são as mais práticas: elas ficam exatamente com a cor que você escolher. Uma imagem já colorida mantém suas cores, misturadas com as do efeito."),
 ('p', "A imagem escolhida é **copiada para dentro do seu efeito**: depois você pode apagar o módulo ou a imagem do projeto, e o efeito continua funcionando."),

 ('h2', "6. Salvar e colocar na cena", 'enregistrer'),
 ('ol', [
  "Digite um nome na caixa no alto à esquerda (por exemplo “Fogueira”).",
  "Toque em **{N:Enregistrer}**: o efeito aparece em **{N:Mes effets}**.",
  "Toque em **{N:Poser dans la scène}**: um objeto **{N:Particules}** com o seu efeito é adicionado à cena. Leve-o para onde quiser.",
 ]),
 ('p', "**{N:Nouveau}** recomeça com um efeito novinho; **{N:Supprimer}** tira da lista o efeito escolhido (é preciso tocar duas vezes, para evitar acidentes)."),
 ('p', "Mais tarde, para mudar um efeito já colocado: toque no objeto na cena e, no Inspetor, a linha **{N:Effet}** deixa escolher outro, e **{N:Régler cet effet...}** reabre a ferramenta nele. Depois de **{N:Enregistrer}**, o objeto da cena fica com os novos ajustes."),

 ('h2', "7. Disparar um efeito com nós", 'noeuds'),
 ('p', "Um objeto colocado na cena toca seu efeito o tempo todo. Para um efeito que acontece **em um momento exato**, use dois nós. Seus efeitos aparecem na lista deles, ao lado dos efeitos do próprio YopNext."),
 ('ul', [
  "**{N:Particules}**: liga um efeito que dura em um objeto (uma tocha que pega fogo, o motor de um foguete).",
  "**{N:Salve de particules}**: dispara o efeito uma vez só no lugar do objeto (uma explosão, estrelas quando uma moeda é pega).",
 ]),
 ('p', "Exemplo: estrelas quando o herói pega uma moeda."),
 ('ol', [
  "Na ferramenta, escolha o modelo {N:Étoiles}, ajuste, dê um nome e toque em **{N:Enregistrer}**.",
  "Abra os nós da moeda.",
  "Depois do evento que acontece quando o herói toca na moeda, adicione o nó **{N:Salve de particules}**.",
  "Nos ajustes do nó, escolha o seu efeito na lista.",
 ]),
 ('tip', "Um efeito de uma vez só ({N:Explosion}, {N:Confettis}, {N:Poussière}, {N:Étoiles}) combina com **{N:Salve de particules}**. Um efeito que dura ({N:Feu}, {N:Neige}, {N:Pluie}…) combina com o objeto ou com o nó **{N:Particules}**."),

 ('h2', "8. E em 3D?", 'trois-d'),
 ('p', "É **a mesma ferramenta**. Quando a sua cena é em 3D, a prévia é em 3D: arraste o dedo sobre ela para **girar em volta do efeito**."),
 ('img', 'particules_4.jpg', "A mesma ferramenta em uma cena 3D: você gira em volta do efeito com o dedo"),
 ('p', "Dois ajustes a mais aparecem na página **{N:Mouvement}**:"),
 ('ul', [
  "**{N:Avant / arrière}**: as partículas também saem para a frente ou para trás, e não só para os lados e para cima.",
  "A forma da área de partida: **{N:Zone de départ : un disque au sol}** (para chuva ou neve caindo em um terreno) ou **{N:Zone de départ : une boule}** (para uma explosão).",
 ]),
 ('p', "Um efeito salvo funciona **nos dois mundos**: você pode colocá-lo tanto em uma cena 2D quanto em uma cena 3D."),

 ('h2', "Algumas dicas", 'conseils'),
 ('ul', [
  "**Deixe leve.** Em um celular simples, partículas demais ao mesmo tempo deixam o jogo lento. Diminua primeiro a **{N:Quantité}**, depois a **{N:Durée de vie}**: muitas vezes nem dá para ver a diferença.",
  "**Um bom fogo**: {N:Lumineux} ligado, amarelo no começo, vermelho no fim, grande no começo, pequeno no fim.",
  "**Uma boa fumaça**: {N:Lumineux} desligado, cinza, pequena no começo, grande no fim, pouca opacidade.",
  "**Chuva e neve**: uma {N:Zone de départ} grande, direção para baixo, e coloque o efeito acima da tela.",
  "**↶** e **↷** desfazem ou refazem, quantas vezes você precisar (a partir do teste 259).",
 ]),

 ('h2', "Para ir mais longe", 'plus'),
 ('p', "Seus efeitos também podem enfeitar uma história: veja [O modo Novel](guide:novel). E para dar vida a um personagem, [Retrato animado](guide:portrait)."),
]
