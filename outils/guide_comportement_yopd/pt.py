"""Guide « Comportement » (YopNext), en portugais. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "O comportamento de um objeto no YopNext"
MENU = "Comportamento"
SOUS_TITRE = "Guia · com capturas"
DESCRIPTION = "No YopNext, o comportamento de um objeto faz ele andar, pular, cair ou patrulhar sem nenhum nó. As 8 formas de se mover e todos os seus ajustes, com capturas."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopNext, a partir da versão de teste 254. As capturas estão em inglês."
PIED = "YopNext · Comportamento"
BLOCS = [
 ('h2', "Para que serve", 'but'),
 ('p', "O **comportamento** diz como um objeto se move durante o jogo: ele bloqueia, cai, corre e pula, faz sua ronda... Você escolhe em uma lista, ajusta alguns números e funciona **sem nenhum nó**."),
 ('p', "Os nós servem depois para o resto: contar moedas, perder uma vida, abrir uma porta."),

 ('h2', "1. Abrir a janela", 'ouvrir'),
 ('ol', [
  "Toque no seu objeto na cena. A janela **{N:Réglages}** se abre à direita.",
  "Desça até a parte **{N:Comportement}**. O menu mostra como o objeto se move: você já pode mudar aqui.",
  "Toque em **{N:Réglages...}** logo abaixo: a janela grande **{N:Comportement}** se abre.",
 ]),
 ('img', 'comportement_1.jpg', "O objeto “pantin 1” está escolhido. À direita, a parte {N:Comportement} e seu botão {N:Réglages...}"),

 ('h2', "2. Ler a janela", 'fenetre'),
 ('ul', [
  "**{N:Façon de bouger}**: as 8 opções. Uma frase curta embaixo explica a escolhida.",
  "**{N:Mouvement}**: a velocidade, o pulo, a distância...",
  "**{N:Physique}**: o peso, o quique, a gravidade...",
  "**{N:Il est aussi...}**: caixas extras para marcar, por exemplo **{N:Une échelle}**.",
 ]),
 ('tip', "A janela só mostra os ajustes úteis para a opção atual. Não há nada para confirmar: feche com o X e toque em **{N:▶  Jouer}** para testar."),

 ('h2', "Cenário e sólido", 'decor'),
 ('p', "**{N:Décor (traversable)}**: o objeto não bloqueia nada, passamos na frente ou atrás. É a escolha certa para um fundo, uma nuvem, uma flor."),
 ('p', "**{N:Solide (ne bouge pas)}**: o objeto bloqueia os outros e não se move. É a escolha certa para um chão, uma parede, uma caixa fixa."),
 ('img', 'comportement_2.jpg', "A forma {N:Solide (ne bouge pas)} e suas três caixas"),
 ('ul', [
  "**{N:Capteur (détecte, sans choc)}**: dá para atravessar, mas nós como **{N:Quand se touchent}** funcionam mesmo assim. Prático para uma moeda ou uma linha de chegada.",
  "**{N:Traversable par dessous}**: o personagem pula através da plataforma e pousa em cima.",
  "**{N:Une échelle}**: um personagem que tem **{N:Grimpe aux échelles}** pode subir nele. Para uma escada, prefira **{N:Décor (traversable)}**: um objeto sólido fecha a passagem.",
 ]),
 ('tip', "O objeto toca no vazio em volta do desenho? Ajuste a [área de contato](guide:zone) dele."),

 ('h2', "Cai", 'tombe'),
 ('p', "Com **{N:Tombe (gravité)}**, o objeto cai, rola, quica e pode ser empurrado: uma bola, uma caixa, uma pedra."),
 ('img', 'comportement_3.jpg', "A forma {N:Tombe (gravité)}: tudo se ajusta na coluna {N:Physique}"),
 ('ul', [
  "**{N:Poids (densité)}**: quanto maior o número, mais difícil é empurrar o objeto. Ele não cai mais rápido.",
  "**{N:Rebond (0 à 1)}**: 0 = não quica. Para uma bola, tente `0.8`.",
  "**{N:Frottement (0 = glace)}**: 0 = desliza como no gelo.",
  "**{N:Gravité (0 = flotte)}**: 1 = normal, 2 = mais forte, 0 = flutua, um número negativo = sobe.",
  "**{N:Freinage}** e **{N:Freinage de rotation}**: quanto maior o número, mais cedo o objeto desacelera ou para de girar.",
  "**{N:Ne tourne pas}**: o objeto fica em pé, não tomba.",
  "**{N:Objet très rapide (balle)}**: marque se um objeto lançado com muita força atravessa as paredes.",
 ]),

 ('h2', "Personagem de plataforma", 'plateforme'),
 ('p', "Com **{N:Personnage de plateforme}**, seu herói anda, pula e escala. Os botões do jogador aparecem sozinhos na tela durante o jogo."),
 ('img', 'comportement_4.jpg', "A forma {N:Personnage de plateforme} e seus ajustes de pulo"),
 ('ul', [
  "**{N:Commandes}**: **{N:Boutons}** (as teclas < e >), **{N:Joystick}**, **{N:Pencher}** (inclinando o aparelho) ou **{N:Aucune}** (seus nós cuidam disso).",
  "**{N:Vitesse (m/s)}**: 4 = ele avança 4 metros por segundo.",
  "**{N:Hauteur de saut (m)}**: quanto maior o número, mais alto ele pula.",
  "**{N:Sauts à la suite}**: 2 = pulo duplo.",
  "**{N:Grimpe aux échelles}**: ele sobe nos objetos em que você marcou **{N:Une échelle}**, com o joystick para cima ou segurando o botão de pulo.",
  "**{N:L'image se retourne}**: a imagem olha para o lado em que ele vai. Desenhe-a virada para a direita.",
 ]),
 ('tip', "Um toque curto dá um pulo pequeno, um toque longo dá um pulo grande."),
 ('att', "O chão precisa estar em **{N:Solide (ne bouge pas)}**. Senão, o personagem atravessa e cai."),

 ('h2', "Personagem visto de cima", 'dessus'),
 ('p', "Com **{N:Personnage vu de dessus}**, o personagem vai em todas as direções e não cai: um jogo de aventura, um labirinto, uma nave."),
 ('img', 'comportement_5.jpg', "A forma {N:Personnage vu de dessus}: o joystick já está escolhido"),
 ('ul', [
  "**{N:Commandes}**: **{N:Joystick}**, **{N:Pencher}** ou **{N:Aucune}**.",
  "**{N:Directions}**: você pode proibir as diagonais com **{N:4 directions}**, ou deixar só esquerda e direita, ou cima e baixo.",
 ]),

 ('h2', "Patrulha", 'patrouille'),
 ('p', "Com **{N:Patrouille}**, o objeto vai e volta sozinho e dá meia-volta em uma parede: um inimigo, um guarda."),
 ('img', 'comportement_6.jpg', "A forma {N:Patrouille} e seu ajuste {N:Poursuit le héros (m)}"),
 ('ul', [
  "**{N:Départ vers}**: o lado para onde ele sai primeiro. Para cima ou para baixo, ele voa.",
  "**{N:Distance (m)}**: até onde ele vai, a partir do lugar onde você o colocou.",
  "**{N:Pause au bout (s)}**: quanto tempo ele espera antes de voltar.",
  "**{N:Demi-tour au bord du vide}**: ele não cai da plataforma.",
  "**{N:Poursuit le héros (m)}**: se o herói estiver mais perto que essa distância, o inimigo corre atrás dele. 0 = nunca.",
 ]),
 ('att', "O inimigo só persegue objetos que estão em **{N:Personnage de plateforme}**, e só se os **{N:Commandes}** deles não estiverem em **{N:Aucune}**."),

 ('h2', "Plataforma móvel", 'mobile'),
 ('p', "Com **{N:Plateforme mobile}**, o objeto vai e volta e leva o personagem que está em cima. Para um elevador, coloque **{N:Départ vers}** em **{N:Haut}**."),
 ('img', 'comportement_7.jpg', "A forma {N:Plateforme mobile}: velocidade, direção, distância e pausa"),
 ('p', "Ela não para em uma parede: sempre percorre toda a distância. Marque **{N:Traversable par dessous}** se o herói precisar subir nela por baixo."),

 ('h2', "Arrastado com o dedo", 'glisse'),
 ('p', "Com **{N:Glissé au doigt}**, o jogador pega o objeto e o move com o dedo. Quando solta, ele cai. Para um quebra-cabeça, coloque **{N:Gravité (0 = flotte)}** em 0: ele fica onde foi solto."),

 ('h2', "Em 3D", '3d'),
 ('p', "A janela é a mesma, com menos ajustes. **{N:Personnage de plateforme}** se chama **{N:Personnage (joystick, saut)}**, e **{N:Personnage vu de dessus}** não existe. A partir do teste 282, há também **{N:Voiture}**: leia [Fazer um carro](guide:voiture)."),

 ('h2', "Entrar em uma casa em 3D: a forma sólida", 'forme'),
 ('p', "A partir do teste 271, o ajuste **{N:Forme solide}** (coluna **{N:Physique}**) diz qual forma bloqueia os outros objetos. Um modelo 3D que você muda de **{N:Décor (traversable)}** para **{N:Solide (ne bouge pas)}** recebe **{N:Exacte}** sozinho. Em um projeto antigo, escolha você mesmo."),
 ('ul', [
  "**{N:Boîte}**: uma caixa invisível em volta do modelo. Simples e rápida, mas não dá para entrar.",
  "**{N:Exacte}**: a forma real do modelo, com seus vãos: dá para entrar pela porta e passar sob o arco.",
  "**{N:Simplifiée}**: um invólucro sem vãos, mais leve: bom para uma rocha.",
 ]),
 ('img', 'comportement_8.jpg', "A porta está aberta: o cavaleiro passa entre as duas casas"),
 ('tip', "Com **{N:Exacte}**, uma peça animada bloqueia onde ela aparece: porta fechada, você para; porta aberta, você passa. Se a porta empurrar seu personagem ao abrir, gire o objeto 180°."),
 ('att', "Um objeto em **{N:Tombe (gravité)}** nunca tem vãos, mesmo com **{N:Exacte}**: uma bolinha não fica dentro de uma tigela que cai."),
 ('tip', "Dica: para dar os mesmos ajustes a todos os objetos iguais, toque em **{N:Appliquer aux pareils}** no alto da janela (versão de teste 276). Veja [Construir com a grade (3D)](guide:grille)."),

 ('h2', "Mudar durante o jogo", 'jeu'),
 ('p', "O nó **{N:Changer le comportement}** dá a um objeto outra forma de se mover durante a partida: uma caixa sólida que começa a cair, um guarda que para. Tudo volta a ser como antes quando você para o jogo."),

 ('h2', "Se não funcionar", 'souci'),
 ('ul', [
  "**O objeto cai para fora da tela**: não há nada sólido embaixo. Coloque o chão em **{N:Solide (ne bouge pas)}**.",
  "**O objeto atravessa o chão**: veja se **{N:Capteur (détecte, sans choc)}** está marcado, nele ou no chão, e desmarque.",
  "**O personagem não se move**: veja **{N:Commandes}**, talvez esteja em **{N:Aucune}**, e confira se a velocidade não é 0.",
  "**O inimigo não persegue ninguém**: **{N:Poursuit le héros (m)}** está em 0, ou o herói não está em **{N:Personnage de plateforme}**.",
  "**O personagem não sobe na escada**: são necessárias duas caixas, **{N:Grimpe aux échelles}** nele e **{N:Une échelle}** na escada.",
 ]),

 ('h2', "Para ir mais longe", 'plus'),
 ('p', "Faça as pernas do seu herói andarem com [a ferramenta Animação](guide:animation), ou guarde seu inimigo já pronto em [um prefab](guide:prefab) para colocá-lo dez vezes."),
]
