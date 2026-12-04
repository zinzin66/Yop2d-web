# Perguntas sobre quebra-cabeças, cartas e jogos por turnos : português do Brasil (mesma forma que T["en"] em questions-puzzles.py ; os {N:...} ficam como estão).
T = {
 "titre_page": "Perguntas sobre quebra-cabeças, cartas e jogos por turnos | Yop2D Next",
 "description": "Combinar 3, memória, cartas, ligar pontos, jogar um dado, jogos por turnos, o computador que joga, névoa de guerra, hexágonos: os nós prontos do Yop2D Next.",
 "h1": "Perguntas sobre quebra-cabeças, cartas e jogos por turnos",
 "carte": ["Quebra-cabeças, cartas e jogos por turnos", "Combinar 3, memória, cartas, dados, estratégia…"],
 "blocs": [
  ["p", "O Yop2D Next tem nós prontos para jogos de quebra-cabeça, jogos de cartas e jogos de estratégia. Os nomes em **negrito** são os que você vê na tela."],
  ["tip", "Uma palavra que você não entende? Veja [As palavras do Yop2D](guide:glossaire)."],
  ["h2", "Como faço um jogo de combinar 3 (tipo Candy Crush)?", "aligner-3"],
  ["bloc", [["ol", [
   "Coloque um objeto para ser o tabuleiro (um **{N:Carré}** por exemplo) e alguns objetos modelo: as peças (pelo menos 3, uma por cor), fora da tela.",
   "**{N:Au démarrage}** → **{N:Remplir la grille}**: Objeto = o tabuleiro, o número de colunas e de linhas, e os nomes das peças separados por vírgulas. Nunca tem uma combinação no começo.",
   "**{N:Doigt appuyé}** → **{N:Jouer sur la grille (aligner 3)}** (Objeto = o tabuleiro). O jogador troca duas peças vizinhas; as peças combinadas somem, as outras caem.",
   "Uma saída dispara para cada peça combinada (para ganhar pontos), outra quando a jogada termina (para contar as jogadas). Um botão “Misturar”: **{N:Mélanger la grille}**."]]]],
  ["tip", "Para ver um jogo completo: **{N:Accueil}** → **{N:Exemples de jeux}** → “Candy match”."],
  ["h2", "Como faço um jogo da memória (achar os pares)?", "memory"],
  ["bloc", [["ul", [
   "Cada carta = uma imagem (a frente dela) com o tag “carte”. Coloque por cima uma imagem do verso dela, com o tag “dos”, e escolha a carta como o **{N:Objet Parent}** dela (Inspetor, parte **{N:Pour les nœuds (tag, parent)}**).",
   "**{N:Au démarrage}** → **{N:Mélanger les places}** em “# carte”: as cartas trocam de lugar, e os versos vão junto.",
   "**{N:Au clic sur un objet}** em “# dos” → **{N:Visibilité}** (o objeto envolvido, não): a carta vira. Depois, variáveis lembram a primeira carta para comparar com a segunda.",
   "O jeito mais fácil: abra o exemplo pronto **{N:Accueil}** → **{N:Exemples de jeux}** → “Memory cards” e olhe o **{N:Blueprint}** dele."]]]],
  ["h2", "Como faço um jogo de cartas (pôquer, comprar cartas, escolher cartas)?", "jeu-cartes"],
  ["bloc", [["ul", [
   "Cada carta = uma imagem com o tag do baralho (“paquet”). Dê a ela o seu **valor** (2 a 14, o Ás vale 14) e o seu **naipe** (um número por naipe) com **{N:Modifier une statistique}**.",
   "**{N:Piocher des cartes}** completa a mão do jogador até o número que você quiser e coloca as cartas em fila.",
   "**{N:Ranger les cartes}** arruma a mão de novo; as cartas escolhidas (tag “choisie”) ficam um pouco mais altas.",
   "**{N:Combinaison de cartes (poker)}** olha as cartas escolhidas e sai pela saída certa: par, trinca, sequência, flush, full house…",
   "Exemplo completo: **{N:Exemples de jeux}** → “Ases e curingas”."]]]],
  ["h2", "Como faço um jogo de “ligar os pontos”?", "relier-points"],
  ["bloc", [["ol", [
   "Coloque um objeto para ser a grade (um **{N:Carré}**) e pontos em cima dele: formas **{N:Rond}** com o tag “point”. Dois pontos da **mesma cor** formam um par.",
   "**{N:Doigt appuyé}** → **{N:Relier les points}**: Objeto = a grade, o número de colunas e de linhas.",
   "O jogador puxa um fio de um ponto até o gêmeo dele, quadrado por quadrado. Uma saída dispara para cada par ligado, outra quando tudo está ligado (próximo nível!)."]]]],
  ["tip", "Exemplo completo: **{N:Exemples de jeux}** → “Ligue os pontos”."],
  ["h2", "Como jogo um dado?", "lancer-de"],
  ["bloc", [["ol", [
   "Crie uma variável “dice” (o dado) com **{N:Nouvelle variable}**.",
   "Um botão “Jogar”: **{N:Au clic sur un objet}** → **{N:Modifier une variable}** “dice” = `=random(1, 6)`: um número de 1 a 6, com o 6 incluído.",
   "**{N:Modifier un texte}** = `=dice` para mostrar o resultado.",
   "Para andar com um peão esse número de casas: **{N:Répéter}** (número de vezes `=dice`) → a cada vez → **{N:Déplacer le pion d'une case}**."]]]],
  ["tip", "Um modelo pronto: **{N:Accueil}** → **{N:Comment faire ?}** → “Se / Senão: jogar um dado”."],
  ["h2", "Como faço um jogo por turnos (estratégia)?", "tour-par-tour"],
  ["bloc", [["ol", [
   "Coloque um **{N:Décor en tuiles}** (o mapa) e as suas unidades: tag “joueur” para as suas, “ennemi” para as outras.",
   "**{N:Au démarrage}** → **{N:Donner une fiche d'unité}** para cada unidade (vida, ataque, movimento…), depois **{N:Passer au tour suivant}** (equipes “joueur,ennemi”).",
   "Tocar em uma unidade: **{N:Si c'est le tour de…}** “joueur” → **{N:Sélectionner l'objet}** → **{N:Montrer les cases accessibles}**.",
   "Tocar no mapa: **{N:Si la case est accessible}** → **{N:Aller à la case (chemin)}**. Depois **{N:Attaquer}**, **{N:Marquer comme ayant joué}** e **{N:Passer au tour suivant}**.",
   "No começo de cada turno, o **{N:Quand un événement est appelé}** “tour_joueur” ou “tour_ennemi” dispara sozinho: é ali que você faz cada equipe jogar."]]]],
  ["tip", "Todos esses nós estão na categoria **{N:Tour par tour (stratégie)}**. Exemplo passo a passo: **{N:Exemples de jeux}** → “Tactics tutorial”."],
  ["h2", "Como faço o computador jogar em um jogo por turnos?", "ordinateur-joue"],
  ["bloc", [["ul", [
   "No **{N:Quand un événement est appelé}** “tour_ennemi”: **{N:Jouer comme un ordinateur (IA)}** na unidade inimiga, com os tags dos inimigos que ela vai mirar (“joueur”).",
   "A unidade escolhe sozinha a melhor casa e vai até lá. Escolha o estilo dela: agressivo, cuidadoso ou defensivo.",
   "Quando ela chega, o alvo escolhido vira o objeto envolvido: ligue **{N:Attaquer}** (a unidade ataca o objeto envolvido) e depois **{N:Passer au tour suivant}**.",
   "A unidade precisa de uma ficha (**{N:Donner une fiche d'unité}**): o computador usa o movimento e o alcance dela."]]]],
  ["h2", "Como faço uma névoa de guerra?", "brouillard"],
  ["bloc", [["ul", [
   "**{N:Mettre à jour le brouillard de guerre}**: as casas que a sua equipe não vê ficam escuras, e os inimigos escondidos somem.",
   "Escreva o tag da sua equipe (“joueur”) e o tag dos inimigos que ficam escondidos (“ennemi”). Cada unidade vê 3 casas em volta dela (você pode mudar).",
   "Rode esse nó de novo no começo de cada turno e depois de cada movimento.",
   "**{N:Enlever le brouillard de guerre}** mostra o mapa inteiro (no fim do jogo, por exemplo)."]]]],
  ["h2", "Como dou estatísticas às unidades (ataque, defesa, munição)?", "statistiques"],
  ["bloc", [["ul", [
   "**{N:Donner une fiche d'unité}** (embaixo de **{N:Au démarrage}**): vida, ataque, defesa, movimento e alcance. Você pode ler esses valores em qualquer lugar, por exemplo `=archer.attaque`.",
   "Uma estatística sua (munição, mana, armadura…): **{N:Modifier une statistique}** soma, tira ou define o valor. Ela é criada sozinha.",
   "Para testar: **{N:Si la statistique…}** (por exemplo “munição maior que 0” antes de atirar).",
   "**{N:Attaquer}** usa essas fichas sozinho: dano = o ataque de quem ataca menos a defesa do alvo."]]]],
  ["h2", "Como faço casas em hexágono ou isométricas (losango)?", "hexagones"],
  ["bloc", [["ul", [
   "Com um **{N:Décor en tuiles}**: toque nele e depois, no Inspetor, **{N:Configurer les tuiles}** → **{N:Forme des cases}**: **{N:Carrées}**, **{N:Hexagones (plat en haut)}**, **{N:Hexagones (pointe en haut)}** ou **{N:Losanges (vue iso)}**.",
   "Sem cenário de tiles: **{N:Au démarrage}** → **{N:Forme de la grille (hexagones, isométrique)}**, e coloque você mesmo as imagens das suas casas.",
   "Depois, todos os nós de grade seguem a forma escolhida: **{N:Montrer les cases accessibles}**, **{N:Aller à la case (chemin)}**, **{N:Déplacer le pion d'une case}**, **{N:Placer sur une case (colonne, ligne)}**…"]]]],
  ["tip", "Não acha um nó? No **{N:Blueprint}**, olhe as categorias **{N:Puzzles et cartes}** e **{N:Tour par tour (stratégie)}**, ou leia [Meu jogo não funciona](guide:depannage)."]
 ]
}
