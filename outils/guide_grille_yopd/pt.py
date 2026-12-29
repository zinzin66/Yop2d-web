"""Guide « Construire avec la grille (3D) » (YopNext), langue : pt. Mise en forme : voir outils/generer_yopd.py. Traduit par Claude, PAS RELU."""
TITRE = "Construir com a grade magnética no YopNext"
MENU = "Construir com a grade (3D)"
SOUS_TITRE = "Guia · com capturas"
DESCRIPTION = "Construa uma casa ou uma estrada em 3D no YopNext: a grade cola as peças borda com borda, com pincel, retângulo e borracha, e as paredes são sólidas."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopNext, a partir da versão de teste 276. As capturas estão em francês."
PIED = "YopNext · Construir com a grade (3D)"
BLOCS = [
 ('h2', "Para que serve", 'but'),
 ('p', "Em uma cena 3D, a grade magnética cola as peças borda com borda: paredes, pisos, estradas. Você constrói uma casa sem ajustar cada posição à mão."),

 ('h2', "Ligar a grade", 'allumer'),
 ('img', 'grille_1.jpg', "A janela {N:Grille aimantée}: no alto, o botão da grade está azul"),
 ('ol', [
  "Abra uma cena 3D e toque no botão da grade, no alto, ao lado de **{N:Déplacer}**. Ele fica azul e a janela se abre.",
  "Toque em uma parede do seu prédio.",
  "Toque em **{N:Comme l'objet}** embaixo de **{N:Taille des cases}**, depois embaixo de **{N:Hauteur d'un étage}**: a grade fica do tamanho dessa parede.",
 ]),
 ('tip', "Ligar a grade não move nada. A cruz fecha a janela, mas a grade continua ligada: toque no botão da grade para ver a janela de novo, e mais uma vez para desligar."),

 ('h2', "Colocar uma peça", 'placer'),
 ('ul', [
  "**Arrastar com o dedo**: a peça se cola às casas da grade.",
  "**{N:Tourner d'un quart}**: a peça gira 90°.",
  "**{N:Dupliquer à côté}**: uma cópia fica bem ao lado, borda com borda.",
  "**{N:Étage}**: escolha o andar com − e +. Os novos objetos chegam ali, e **{N:Y poser l'objet}** coloca ali a peça escolhida.",
 ]),

 ('h2', "Construir mais rápido: pincel, retângulo, borracha", 'pinceau'),
 ('p', "Toque primeiro na peça a copiar, depois escolha uma ferramenta:"),
 ('ul', [
  "**{N:Pinceau}**: arraste o dedo, as peças ficam embaixo dele.",
  "**{N:Rectangle}**: arraste de um canto ao outro. Uma parede dá a volta, um piso preenche tudo.",
  "**{N:Gomme}**: passe sobre as peças a retirar. Só saem as iguais à primeira tocada.",
 ]),
 ('img', 'grille_2.jpg', "Com o pincel, os pisos ficam lado a lado"),
 ('img', 'grille_3.jpg', "Com o retângulo: as paredes dão a volta, depois o piso preenche"),
 ('tip', "**↶** desfaz um gesto inteiro de uma vez. Para mover a vista enquanto pinta, use dois dedos. Para guardar a ferramenta, toque nela de novo."),

 ('h2', "Paredes sólidas de uma vez", 'solide'),
 ('p', "Com a grade ligada, um modelo 3D adicionado já chega como **{N:Solide (ne bouge pas)}**, com a forma **{N:Exacte}**: a parede para o jogador, a porta deixa passar. As cópias também. Com a grade desligada, ele chega como **{N:Décor (traversable)}**."),
 ('p', "Seu prédio já está construído? Ajuste uma só peça:"),
 ('ol', [
  "Toque em uma parede. Em **{N:Réglages}**, parte **{N:Comportement}**, toque em **{N:Réglages...}**.",
  "Escolha **{N:Solide (ne bouge pas)}**.",
  "No alto da janela, toque em **{N:Appliquer aux pareils}**. Todas as paredes feitas com esse modelo recebem os mesmos ajustes.",
 ]),
 ('img', 'grille_4.jpg', "O número diz quantas outras peças serão ajustadas"),
 ('tip', "Repita para cada tipo de peça: piso, porta, janela. Este botão também funciona em 2D. Para uma forma simples (cubo, círculo...), só são ajustadas as peças da mesma cor e do mesmo tamanho."),

 ('h2', "Se não funcionar", 'souci'),
 ('ul', [
  "**Não vejo o botão da grade**: ele só existe em uma cena 3D.",
  "**Fica um buraco entre as peças**: as casas da grade não têm o tamanho da peça. Toque na peça, depois em **{N:Comme l'objet}**.",
  "**A borracha deixa uma peça**: ela tem um cadeado. Retire-o na lista de objetos.",
  "**O pincel recusa um prefab**: use **{N:Dupliquer à côté}**.",
  "**Não dá mais para andar na grama**: ela chegou sólida. Coloque-a de novo em **{N:Décor (traversable)}**.",
 ]),

 ('h2', "Para ir mais longe", 'plus'),
 ('p', "Em **{N:Exemples}**, abra o projeto online «Teste da grade magnética»: uma casa já montada e peças para juntar. Leia também [Comportamento](guide:comportement) e [Prefab](guide:prefab)."),
]
