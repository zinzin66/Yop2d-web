# Ajouts à la page « Quelle différence entre… ? » (differences) : português do Brasil (mesma forma que T["en"] em ajouts_differences.py ; os {N:...} ficam como estão).
T = {
 "blocs": [
  ["h2", "{N:Au démarrage}, {N:À chaque image} ou {N:À chaque nouvelle scène}?", "demarrage-chaque-image"],
  ["bloc", [["ul", [
    "**{N:Au démarrage}**: **uma vez**, quando a cena começa (e de novo depois de **{N:Recommencer la scène}**). Por exemplo: pontuação em 0, música, posicionar os inimigos.",
    "**{N:À chaque image}**: **sem parar**, umas 60 vezes por segundo. Por exemplo: um texto que segue o dedo, verificar se `vies <= 0`. Nunca coloque ali um som, uma música ou a criação de objetos.",
    "**{N:À chaque nouvelle scène}**: cada vez que uma cena abre, também no **HUD**, que fica aberto de uma cena para outra. Por exemplo: no HUD, zerar o cronômetro a cada fase. Numa cena comum, **{N:Au démarrage}** basta.",
    "Para fazer algo de vez em quando (a cada 2 segundos): **{N:Répéter}**."]]]],
  ["h2", "{N:Condition}, {N:Si une variable…} ou {N:Si / Sinon}?", "condition-si-variable-si-sinon"],
  ["bloc", [["ul", [
    "**{N:Si une variable…}**: o mais simples. Você escolhe a variável, a comparação numa lista (é pelo menos, é no máximo, é igual a…) e o número: nada para escrever. Por exemplo: se `vies` for no máximo 0 → **Verdadeiro** → perdeu. Ele só compara números.",
    "**{N:Condition}**: você **escreve** a comparação, com tudo o que uma fórmula permite: `score >= 10`, `player.x > 500`, `prenom = \"Léa\"`. Saídas **Verdadeiro**, **Falso** e **Depois** (em seguida, nos dois casos).",
    "**{N:Si / Sinon}**: **duas** condições seguidas: **Se** a 1ª for verdadeira; senão, **Senão se** a 2ª for verdadeira; senão, **Senão**. Por exemplo: medalha de ouro, prata ou bronze conforme a pontuação.",
    "Uma saída para cada número (1, 2, 3…), até 6 casos: **{N:Selon la valeur}**."]]]],
  ["h2", "{N:Déplacer un objet}, {N:Glisser vers}, {N:Pousser un objet}, {N:Pousser selon un angle} ou {N:Pousser (force physique)}?", "deplacer-glisser-pousser"],
  ["bloc", [["ul", [
    "**{N:Déplacer un objet}**: **teletransporta** o objeto na hora para X, Y. Por exemplo: colocar o jogador de volta no início.",
    "**{N:Glisser vers}**: leva ele **suavemente** até X, Y, durante o tempo escolhido; os próximos nós não esperam. Por exemplo: um menu que entra deslizando na tela. Esses dois atravessam as paredes.",
    "**{N:Pousser un objet}**: move ele **um passinho** (X e Y são somados à posição dele); um personagem para contra as paredes. Repita (**{N:Doigt maintenu sur un objet}**, **{N:À chaque image}**) para avançar. Por exemplo: uma seta na tela que move o herói.",
    "**{N:Pousser selon un angle}**: **manda** o objeto numa direção (0 = direita, 90 = baixo, 180 = esquerda, 270 = cima): ele desliza, vai mais devagar e depois para; uma parede também o para. Um objeto que não caía não começa a cair. Por exemplo: uma mola que joga o jogador na diagonal.",
    "**{N:Pousser (force physique)}**: só para um objeto **{N:Physique réaliste}**: uma força de verdade. “Uma pancada” = um empurrão na hora (um chute); “Empurrão contínuo” = para repetir a cada frame (foguete, vento)."]]]],
  ["h2", "{N:Arrêter l'objet}, {N:Stopper les mouvements} ou {N:Arrêter le mouvement}?", "arreter-stopper"],
  ["bloc", [["ul", [
    "**{N:Arrêter l'objet}**: corta na hora a velocidade e os empurrões dele, e também **{N:Avancer en continu}**, **{N:Poursuivre un objet}** e **{N:Fuir un objet}**. Por exemplo: um inimigo congelado por um feitiço de gelo.",
    "**{N:Stopper les mouvements}**: tudo isso, **mais** **{N:Aller vers un objet (chemin)}**, **{N:Faire tourner l'objet en continu}** e **{N:Jouer le mouvement (étapes)}**. O mais completo. Por exemplo: congelar tudo quando o jogo é perdido.",
    "**{N:Arrêter le mouvement}**: para **só** **{N:Jouer le mouvement (étapes)}** (um movimento feito com **{N:Créer un mouvement}**). Por exemplo: parar uma ponte que se move quando um botão é tocado.",
    "Nenhum dos três para **{N:Suivre le parcours}** (use **{N:Arrêter le parcours}**) nem **{N:Glisser vers}**. O comportamento (joystick, **{N:Patrouille (va-et-vient)}**…) continua: para mudar, **{N:Changer le comportement}**."]]]],
  ["h2", "{N:Nombre aléatoire} (nó), {N:Nombre au hasard} (fio verde) ou random()?", "nombre-aleatoire-hasard"],
  ["bloc", [["ul", [
    "**{N:Nombre aléatoire}** (categoria **{N:Variables & Inventaire}**): um nó que coloca um número sorteado **numa variável**. Por exemplo: jogar um dado, `random(1, 6)` na variável `de`.",
    "`random(1, 6)`: para escrever **em qualquer fórmula**, com o sinal =: `=random(1, 6)`. Por exemplo: o X de uma moeda, `=random(0, 800)`.",
    "**{N:Nombre au hasard}** (categoria **{N:Valeurs (fils verts)}**): um nó verde (um valor) que você liga a um ajuste com **{N:Brancher une valeur}**, sem escrever nada. Ele sorteia de novo a cada vez.",
    "Os três dão **números inteiros**, com os dois limites incluídos: `random(1, 6)` dá 1, 2, 3, 4, 5 ou 6."]]]],
  ["h2", "{N:Transparence}, {N:Fondu} ou {N:Fondu de l'écran}?", "transparence-fondu"],
  ["bloc", [["ul", [
    "**{N:Transparence}**: muda a transparência de um objeto **na hora** (0 = invisível, 1 = normal). Por exemplo: um fantasma em 0.5.",
    "**{N:Fondu}**: a mesma coisa **suavemente**, durante o tempo escolhido; os próximos nós não esperam. Por exemplo: um título que some em 1 segundo.",
    "**{N:Fondu de l'écran}**: **a tela toda** escurece para uma cor, ou volta; continua de uma cena para outra. Por exemplo: um escurecimento para o preto entre duas fases.",
    "Um objeto deixado invisível com **{N:Transparence}** ou **{N:Fondu}** **continua recebendo os toques**: para esconder de verdade, **{N:Visibilité}**.",
    "Com uma forma (círculo, estrela…): **{N:Transition de l'écran (rond, étoile…)}** ou **{N:Changer de scène avec transition}**."]]]],
  ["h2", "{N:Objet Parent}, {N:Lier deux objets}, {N:Relier deux objets} (física) ou {N:Attacher deux objets (3D)}?", "parent-lier-relier-attacher"],
  ["bloc", [["ul", [
    "**{N:Objet Parent}** (Inspetor, parte **{N:Pour les nœuds (tag, parent)}**): o objeto vira **filho** de outro e segue ele para todo lado, no editor e no jogo; ele é escondido junto. Também dá: segure o nome dele na lista de objetos e arraste até o pai. Por exemplo: um chapéu num personagem.",
    "**{N:Lier deux objets}** (categoria **{N:Objets (créer, détruire, tirer)}**): a mesma coisa, **durante o jogo**: o objeto A vira filho de B (segue B e gira com ele). Por exemplo: o herói pega uma espada, que depois segue ele. Ajuste **Ação** “Soltar: A não segue mais ninguém” para soltar.",
    "**{N:Relier deux objets}** (categoria **{N:Physique}**): uma ligação **física** de verdade, em 2D (dobradiça, haste, mola, corda, roda…), entre objetos **{N:Physique réaliste}**: eles balançam, puxam, quicam. Por exemplo: um pêndulo, uma ponte de tábuas. **{N:Couper une liaison}** desfaz a ligação.",
    "**{N:Attacher deux objets (3D)}**: a mesma coisa em **3D** (dobradiça, rótula, mola, soldado), com objetos físicos 3D; **{N:Détacher (3D)}** separa eles. Por exemplo: uma porta que balança. Para segurar um objeto na mão: **{N:Accrocher à une main (3D)}**."]]]],
  ["h2", "{N:Mettre le jeu en pause}, {N:Vitesse du jeu (ralenti)} ou {N:Arrêt sur image (impact)}?", "pause-ralenti-arret"],
  ["bloc", [["ul", [
    "**{N:Mettre le jeu en pause}**: a cena para (movimentos, cronômetros, música) até **{N:Reprendre le jeu}** (ou uma mudança de cena). Os botões de pausa ficam num HUD. Por exemplo: um menu de pausa, veja [Um menu de pausa](guide:faire-pause).",
    "**{N:Vitesse du jeu (ralenti)}**: o jogo todo fica mais lento ou mais rápido (1 = normal, 0.5 = câmera lenta, 2 = duas vezes mais rápido) e **fica assim** até você colocar 1 de novo, ou até mudar de cena. Por exemplo: câmera lenta quando o herói pula por cima do chefão.",
    "**{N:Arrêt sur image (impact)}**: congela (quase) o jogo todo por um **momento bem curto**, e depois o jogo continua **sozinho**. Por exemplo: 0.06 segundo quando um inimigo explode, para dar mais força ao golpe."]]]],
  ["h2", "Variável do jogo, da cena ou do objeto?", "variable-jeu-objet"],
  ["bloc", [["ul", [
    "**Variável do jogo** (**{N:VARIABLES DU JEU}**, ou **{N:Nouvelle variable…}** nos ajustes de um nó): **um só valor** para o jogo todo, guardado de uma cena para outra. Por exemplo: `score`, `vies`.",
    "**Variável da cena** (**{N:Nouvelle variable}** → **{N:De cette scène}**): só existe nesta cena e **volta ao seu valor inicial sempre que a cena abre**. Por exemplo: o número de inimigos a vencer neste nível.",
    "**Variável do objeto**: **cada objeto tem a sua**, e cada cópia também. Por exemplo: a `vie` (vida) de cada inimigo. Ela é criada com um nó: **{N:Donner de la vie à l'objet}** (`vie`), **{N:Modifier une statistique}** (o nome que você quiser) ou **{N:Donner les valeurs d'une ligne (tableau)}**.",
    "Para criá-la sem nó: toque no objeto e, no Inspetor, **{N:Pour les nœuds (tag, parent)}** → **{N:VARIABLES DE L'OBJET}** → **{N:Ajouter une variable}** (nome, tipo, valor inicial).",
    "Para ler numa fórmula: o nome do objeto, um ponto e depois a variável: `=ennemi.vie`, ou `=implique.vie` para o objeto envolvido (o objeto tocado).",
    "Para mudar: **{N:Modifier une statistique}**; para testar: **{N:Si la statistique…}**. Veja também [Criar e usar uma variável](guide:faire-variable).",
    "**{N:Ajouter à une variable}** e **{N:Modifier une variable}** também a mudam: na lista **{N:Variable}**, escolha-a no grupo **{N:Variables des objets (colonnes des tableaux…)}** e mire o objeto em **{N:①  Sur quoi ?}**."]]]],
  ["h2", "{N:Sauvegarder l'état} ou {N:Sauvegarder les variables dans un fichier}?", "sauvegarder-etat-fichier"],
  ["bloc", [["ul", [
    "**{N:Sauvegarder l'état}**: um **ponto de controle** durante o jogo. Ele guarda na memória os objetos da cena e as variáveis do jogo; **{N:Restaurer l'état}** deixa tudo como estava naquele momento. Só um ponto de controle por vez, e tudo se perde quando o jogo é fechado. Por exemplo: uma bandeira no meio da fase.",
    "**{N:Sauvegarder les variables dans un fichier}**: escreve as variáveis **no celular**: elas continuam lá quando o jogador abre o jogo de novo. **{N:Charger les variables depuis un fichier}** recupera elas. A posição dos objetos não é guardada. Por exemplo: o recorde, a fase alcançada.",
    "Como fazer: [Guardar a pontuação (salvar)](guide:faire-sauvegarde)."]]]],
  ["h2", "{N:Tombe et rebondit} ou {N:Physique réaliste}?", "tombe-physique-realiste"],
  ["bloc", [["ul", [
    "**{N:Tombe et rebondit}** (em **{N:⚙ Comportement de l'objet}**): simples e leve. O objeto cai reto para baixo, quica mais ou menos (**{N:Rebond}**, **{N:Gravité}**) e para nos objetos **{N:Sol / mur}**. Ele não gira nem rola. Por exemplo: uma fruta que cai, uma moeda que quica.",
    "**{N:Physique réaliste}**: como na vida real. O objeto rola, gira, se empilha, empurra os outros. Ajustes: **{N:Type d'objet}**, **{N:Matière}** (madeira, gelo, borracha…), **{N:Poids}**, **{N:Rebond}**… Por exemplo: uma pilha de caixas que desaba.",
    "Só os objetos **{N:Physique réaliste}** funcionam com **{N:Relier deux objets}**, **{N:Pousser (force physique)}**, **{N:Explosion (souffle physique)}** e **{N:Au choc (physique)}**."]]]]
 ]
}
