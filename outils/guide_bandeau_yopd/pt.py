"""Guide « Bouger, tourner, pencher (3D) » (YopNext), langue : pt. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Mover, girar e inclinar um objeto 3D no YopNext"
MENU = "Mover, girar, inclinar (3D)"
SOUS_TITRE = "Guia · com capturas"
DESCRIPTION = "A pequena barra dos objetos 3D do YopNext: mover, girar, inclinar, aumentar, pôr no chão. Para fazer um escorregador, um telhado ou um barril deitado."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopNext, a partir da versão de teste 280. As capturas estão em francês."
PIED = "YopNext · Mover, girar, inclinar (3D)"
BLOCS = [
 ('h2', "Para que serve", 'but'),
 ('p', "Numa cena 3D, uma pequena barra aparece assim que você toca num objeto. Ela serve para mover, girar, inclinar e mudar o tamanho: um escorregador, um telhado, um barril deitado."),
 ('img', 'bandeau_1.jpg', "A barra, no alto: aqui o escorregador está escolhido"),

 ('h2', "Os botões da barra", 'boutons'),
 ('ul', [
  "**{N:Bouger}**: uma seta move o objeto numa só direção. O anel amarelo o gira.",
  "**{N:Tourner}**: o anel **amarelo** gira o objeto, o **vermelho** o inclina para a frente ou para trás, o **azul** para a esquerda ou para a direita.",
  "**{N:Taille}**: um cubo colorido estica o objeto numa só direção. O cubo branco aumenta tudo.",
  "**{N:Au sol (bandeau)|Au sol}**: põe o objeto no chão, mesmo inclinado.",
  "**{N:Droit (bandeau)|Droit}**: o objeto deixa de estar inclinado.",
  "**X**: fecha a barra, e nenhum objeto fica escolhido. Prático quando não há mais espaço vazio para tocar.",
 ]),
 ('img', 'bandeau_3.jpg', "Com {N:Taille}: três cubos coloridos e o cubo branco no meio"),
 ('tip', "A barra atrapalha? Arraste-a pela alça, os 3 tracinhos à esquerda. O YopNext lembra o lugar dela."),

 ('h2', "Fazer um escorregador", 'pencher'),
 ('ol', [
  "Com **{N:+ Ajouter...}**, adicione um **{N:Cube}**. Com **{N:Taille}**, estique-o para fazer uma tábua.",
  "Toque em **{N:Tourner}** e puxe o anel vermelho. O ângulo aparece e se encaixa a cada 15°.",
  "Toque em **{N:Bouger}** e suba a tábua com a seta verde.",
  "Em **{N:Réglages}**, parte **{N:Comportement}**, escolha **{N:Solide (ne bouge pas)}**.",
  "Adicione uma **{N:Boule}** por cima, em **{N:Tombe (gravité)}**. Inicie o jogo: ela rola até embaixo.",
 ]),
 ('img', 'bandeau_2.jpg', "A tábua está inclinada 30° com o anel vermelho"),

 ('h2', "Um ângulo exato", 'angle'),
 ('p', "Em **{N:Réglages}**, parte **{N:Place}**, há três linhas: **{N:Rotation (degrés)}**, **{N:Pencher en avant / en arrière}** e **{N:Pencher à gauche / à droite}**. Digite um número ou deslize o cursor."),
 ('img', 'bandeau_4.jpg', "Um telhado: um lado inclinado 35, o outro -35"),

 ('h2', "Inclinar durante o jogo", 'jeu'),
 ('p', "O nó **{N:Pencher un objet (3D)}** inclina um objeto enquanto o jogo está rodando: uma ponte levadiça, um alçapão, uma gangorra. É preciso o YopNext a partir do teste 281."),
 ('ul', [
  "**{N:En avant}**, **{N:En arrière}**, **{N:À gauche}**, **{N:À droite}**: o sentido. **{N:Tout droit}** deixa o objeto reto de novo.",
  "**{N:Angle (°)}**: o mesmo número que em **{N:Réglages}**. **{N:Secondes}**: a duração do movimento; 0 = de uma vez.",
  "**{N:Ce qui ne bouge pas}**: **{N:Milieu (bascule)}** para uma tábua, **{N:Bas (pont-levis)}** para uma ponte, **{N:Haut (trappe)}** para um alçapão.",
 ]),
 ('img', 'bandeau_5.jpg', "O cavaleiro pisa na laje amarela: a ponte desce"),
 ('tip', "O que está em cima acompanha o movimento. Para fechar de novo, adicione um segundo nó com {N:Tout droit}."),

 ('h2', "Se não funcionar", 'souci'),
 ('ul', [
  "**Não vejo a barra**: ela só existe numa cena 3D, com um objeto escolhido. Se **{N:Pinceau}** ou outra ferramenta da grade estiver ligada, guarde-a.",
  "**Os botões estão cinza**: o objeto tem um cadeado, ou **{N:Déplacer}** está desligado no alto da tela.",
  "**Sem anel vermelho nem azul**: um objeto **{N:Personnage (joystick, saut)}** ou **{N:Patrouille}** fica sempre em pé.",
  "**A bola atravessa a tábua**: a tábua não está em **{N:Solide (ne bouge pas)}**.",
  "**O nó não inclina o objeto**: {N:Personnage (joystick, saut)} e {N:Patrouille} ficam sempre de pé, no jogo também.",
 ]),

 ('h2', "Para ir mais longe", 'plus'),
 ('p', "Em **{N:Exemples}**, abra o projeto online «Teste de inclinação»: um escorregador, uma tábua para inclinar e um telhado para terminar. E «Teste da ponte levadiça»: uma ponte, um alçapão e uma gangorra que se movem durante o jogo. Leia também [Construir com a grade](guide:grille) e [Comportamento](guide:comportement)."),
]
