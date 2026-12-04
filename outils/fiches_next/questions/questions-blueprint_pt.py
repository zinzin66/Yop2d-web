# Perguntas sobre o Blueprint e os nós : português do Brasil (mesma forma que T["en"] em questions-blueprint.py ; os {N:...} ficam como estão).
T = {
 "titre_page": "Perguntas sobre o Blueprint e os nós | Yop2D Next",
 "description": "Adicionar e ligar nós, organizar, copiar para outra cena, escrever uma fórmula, repetir uma ação, criar o seu próprio nó: o Blueprint do Yop2D Next explicado.",
 "h1": "Perguntas sobre o Blueprint e os nós",
 "carte": ["O Blueprint e os nós", "Adicionar, ligar, organizar, fórmulas, repetir, meus nós…"],
 "blocs": [
  ["p", "O **{N:Blueprint}** é a tela onde você coloca os nós que dão vida ao seu jogo. Aqui estão as respostas para as perguntas mais comuns. Os nomes em **negrito** são os que você vê na tela."],
  ["tip", "Uma palavra que você não entende? Veja [As palavras do Yop2D](guide:glossaire)."],

  ["h2", "Como adiciono um nó?", "ajouter-noeud"],
  ["bloc", [["ul", [
   "No **{N:Blueprint}**, toque na **seta no alto à esquerda**: a lista **{N:NŒUDS}** abre.",
   "Escreva uma palavra simples em **{N:Rechercher un nœud…}** (pular, som, vida…), ou abra uma categoria. Os nós que você usou por último ficam em **{N:RÉCENTS}**.",
   "Toque no nó: ele aparece no meio da tela e a janela de ajustes dele abre (se ele tiver ajustes).",
   "Outro jeito: arraste o dedo a partir do círculo de saída de um nó e solte em um espaço vazio. A lista **{N:Et ensuite ?}** abre: o nó que você escolher é colocado **e já fica ligado**."]]]],

  ["h2", "Como ligo dois nós (e corto um fio)?", "relier-noeuds"],
  ["bloc", [["ul", [
   "Arraste o dedo a partir do **círculo da direita** de um nó (a saída dele) até o círculo **{N:Entrer}**, à esquerda do próximo nó. Aparece um fio: o 2º nó vai rodar depois do 1º.",
   "Uma saída tem **um fio só**: se você ligar ela em outro lugar, o fio antigo some. Para fazer várias coisas, coloque os nós um depois do outro, ou use **{N:Séquence}**.",
   "Para cortar um fio: puxe a ponta dele para fora do círculo **{N:Entrer}** onde está ligado e solte em um espaço vazio. Aparece a mensagem **{N:Fil coupé}**.",
   "Um nó que nenhum fio liga a um evento (como **{N:Au démarrage}**) nunca roda."]]]],

  ["h2", "Por que alguns nós ficam em “{N:Nœuds 3D seulement}”?", "noeuds-3d"],
  ["bloc", [["ul", [
   "Esses nós (**{N:Caméra 3D}**, **{N:Mouvements 3D}**, **{N:Physique 3D}**…) são feitos para **cenas 3D**. Em uma cena 2D, eles não servem para nada.",
   "Em uma cena 2D, essa parte fica **fechada no fim** da lista, para não atrapalhar. Toque nela para abrir.",
   "Em uma cena 3D, ela fica **aberta no topo** da lista. Os outros nós (**{N:NŒUDS 2D ET 3D}**) também funcionam em 3D."]]]],

  ["h2", "Como organizo um Blueprint bagunçado?", "ranger-blueprint"],
  ["bloc", [["ul", [
   "Toque em **{N:Ranger}** na barra do alto: cada evento e o que vem depois dele ficam alinhados, da esquerda para a direita.",
   "Não gostou do resultado? **{N:Annuler|geste}** coloca os nós de volta como estavam.",
   "**{N:Tout voir}** mostra todos os nós de uma vez. Para juntar nós debaixo de um título: **{N:Cadre}** (veja a pergunta sobre o post-it, mais abaixo)."]]]],

  ["h2", "Como copio nós para outra cena?", "copier-autre-scene"],
  ["bloc", [["ol", [
   "Toque em **{N:Choisir}** e depois nos nós que você quer copiar (ou arraste o dedo em um espaço vazio para desenhar uma caixa em volta deles).",
   "Toque em **{N:Copier}** e depois em **{N:Terminé}**.",
   "Mude de cena com o botão que mostra o **nome da cena** (▾), no alto do **{N:Blueprint}**.",
   "Toque em **{N:Coller}**: arraste os nós até o lugar certo e depois toque em **{N:Terminé}**. Também funciona em outro projeto.",
   "Confira o objeto escolhido em **{N:①  Sur quoi ?}**: talvez a nova cena não tenha um objeto com o mesmo nome."]]]],

  ["h2", "Para que serve um post-it no Blueprint?", "post-it"],
  ["bloc", [["ul", [
   "Um **{N:Post-it}** é uma nota para você (“aqui, o jogador perde uma vida”). Ele **não muda nada** no jogo.",
   "Toque em **{N:Post-it}** na barra do alto, escreva um **{N:Titre}** e um **{N:Texte}**, escolha uma **{N:Couleur}**. Toque nele depois para mudá-lo; **{N:Retirer}** apaga o post-it.",
   "O botãozinho **–** dobra o post-it em um pequeno ícone “i”.",
   "**{N:Cadre}** desenha uma caixa em volta de nós, com um título e uma explicação (botão **?**). Mover a moldura move os nós que estão dentro dela."]]]],

  ["h2", "Como escrevo uma fórmula (=score + 1)?", "formule"],
  ["bloc", [["ul", [
   "Em um ajuste, comece com **=**: `=score + 1` dá o valor da variável score, mais 1. Sem o **=**, um ajuste de texto mostra exatamente o que você escreveu, palavra por palavra.",
   "Exemplos que funcionam: `=random(1, 6)` (um número de 1 a 6, com o 6 incluído), `=player.x + 50` (a posição do objeto player, mais 50), `=\"Score : \" + score`, `=distance(player, boss)`.",
   "Em uma tela larga o bastante (tablet), a coluna **{N:VALEURS À INSÉRER}** fica à esquerda da janela de ajustes: toque em um campo e depois em um valor (**{N:Le hasard (1 à 6)}**, uma variável, a posição de um objeto). Ele entra na fórmula, sem precisar digitar.",
   "Em **{N:Condition}**, você não precisa do **=**: escreva `score >= 10`. Para escolher entre os diferentes nós de teste, veja [Qual a diferença entre…?](guide:differences)."]]]],

  ["h2", "O que são os nós verdes e os fios verdes?", "fils-verts"],
  ["bloc", [["ul", [
   "Um nó verde (categoria **{N:Valeurs (fils verts)}**) não faz nada sozinho: ele **calcula um número** durante o jogo (**{N:Nombre au hasard}**, **{N:Valeur d'un objet}**, **{N:Calcul}**, **{N:Distance entre 2 objets}**…).",
   "O fio verde dele substitui um ajuste de outro nó: por exemplo, a velocidade vem do **{N:Nombre au hasard}**.",
   "Para adicionar um: na janela de ajustes, toque em **{N:Brancher une valeur}** ao lado do ajuste e depois escolha o nó verde. Ou arraste o losango ◆ de um nó verde para cima de um nó: **{N:Brancher sur quel réglage ?}**.",
   "Para tirar: **{N:Débrancher}** (✕). Muitas vezes, uma fórmula faz a mesma coisa mais rápido: veja a pergunta sobre as fórmulas."]]]],

  ["h2", "Como faço algo a cada 2 segundos?", "toutes-les-2-secondes"],
  ["bloc", [["ol", [
   "Ligue **{N:Au démarrage}** → **{N:Répéter}**.",
   "Ajuste o **{N:Répéter}**: 2 segundos entre cada vez, e o número de vezes (0 = sem fim). Dê um nome a ele (por exemplo “chuva”) se quiser pará-lo depois.",
   "Ligue a saída do meio dele (“A cada vez”) à sua ação: **{N:Créer un objet}**, **{N:Jouer un son}**…",
   "Para parar: **{N:Arrêter un minuteur}** com o mesmo nome (vazio = todos os temporizadores).",
   "Não coloque ele debaixo de **{N:À chaque image}**. Para fazer algo **uma vez só** depois de um tempo: **{N:Attendre}**. Exemplo completo: [Fazer inimigos aparecerem](guide:faire-apparitions)."]]]],

  ["h2", "Para que serve o nó “{N:Séquence}”?", "sequence"],
  ["bloc", [["ul", [
   "Ele roda as saídas dele, **1, 2, 3, 4**, uma depois da outra, a partir de um único evento.",
   "Exemplo: **{N:Au démarrage}** → **{N:Séquence}**: 1 = posicionar o jogador, 2 = tocar a música, 3 = mostrar a pontuação.",
   "Prático porque uma saída só tem um fio: **{N:Séquence}** dá a você 4 pontos de partida bem organizados. Uma saída sem fio é pulada.",
   "Cuidado: um **{N:Attendre}** no ramo 1 não atrasa o ramo 2. Para esperar, coloque os nós um depois do outro."]]]],

  ["h2", "Para que serve o nó “{N:Selon la valeur}”?", "selon-la-valeur"],
  ["bloc", [["ul", [
   "Ele escolhe **uma saída** conforme um valor, em vez de empilhar vários testes.",
   "Escreva o valor a testar (por exemplo `=bonus`, uma variável) e até 6 casos (1, 2, 3… ou palavras: espada, arco).",
   "O nó segue a saída do primeiro caso que combinar: 1 = espada, 2 = arco, 3 = varinha. Se nenhum caso combinar, ele segue **{N:Aucun}**.",
   "Depois, ele continua pela última saída (“Depois”), seja qual for o caso."]]]],

  ["h2", "Para que serve “{N:Pas plus d'une fois toutes les…}” (impedir que algo se repita rápido demais)?", "cooldown"],
  ["bloc", [["ul", [
   "Ele deixa uma ação passar **no máximo uma vez** a cada intervalo, em segundos. Perfeito para um tiro ou um pulo que não dá para repetir sem parar.",
   "Exemplo: **{N:Au clic sur un objet}** (botão de tiro) → **{N:Pas plus d'une fois toutes les…}** 0.5 → saída **{N:Prêt}** → **{N:Tirer un objet}**.",
   "Cedo demais? O nó segue a outra saída (“Ainda não”): deixe vazia, ou toque um somzinho.",
   "Se você escolher um objeto em **{N:①  Sur quoi ?}**, cada objeto tem o seu próprio intervalo (cada inimigo atira no seu próprio ritmo). Veja também [Atirar](guide:faire-tirer)."]]]],

  ["h2", "Como faço “para cada inimigo…”?", "pour-chaque-ennemi"],
  ["bloc", [["ul", [
   "O jeito mais fácil: muitos nós aceitam **{N:Tags (tous les objets de ce tag)}** em **{N:①  Sur quoi ?}**. O nó então age em **todos** os inimigos de uma vez.",
   "Para cuidar dos inimigos **um por um** (testar, contar): **{N:Pour chaque objet (d'un tag)}**. Escreva a tag (inimigo).",
   "A saída **{N:Pour chacun}** dele roda uma vez por inimigo. A cada vez, esse inimigo vira **{N:L'objet impliqué (l'objet touché)}**: escolha-o em **{N:①  Sur quoi ?}** dos próximos nós. Exemplo de teste: **{N:Condition}** `implique.x > 500`.",
   "Quando todos já passaram, ele segue **{N:Fini}**. Veja também [Vários objetos fazendo a mesma coisa](guide:faire-plusieurs-objets)."]]]],

  ["h2", "Como envio uma “mensagem” para rodar os mesmos nós de vários lugares?", "message-evenement"],
  ["bloc", [["ul", [
   "No Yop2D, os objetos não têm cada um os seus próprios nós: cada cena tem **um Blueprint** para todos os objetos dela.",
   "Coloque um evento **{N:Quand un événement est appelé}** e dê um nome a ele (perdeu). Coloque debaixo dele os nós que devem rodar.",
   "Em qualquer lugar do mesmo **{N:Blueprint}**, **{N:Appeler un événement}** com o mesmo nome roda esses nós. Os prefabs colocados na cena também escutam.",
   "Entre a cena e o HUD (dois Blueprints): mude uma variável do jogo e pegue a mudança com **{N:Quand une variable change}**. Para nós que dá para usar em **todas** as cenas: veja a próxima pergunta."]]]],

  ["h2", "Como crio o meu próprio nó?", "mon-noeud"],
  ["bloc", [["ol", [
   "No **{N:Blueprint}**, toque no botão que mostra o **nome da cena** (▾) e depois em **{N:Créer mon nœud…}**, e dê um nome a ele (PerderVida). Também fica no painel **{N:RESSOURCES}** do editor, parte **{N:MES NŒUDS}**.",
   "Abre um novo Blueprint, com **{N:Au démarrage}**: é ali que o seu nó começa. Coloque debaixo dele os nós que devem rodar.",
   "Se quiser: **{N:Réglages de mon nœud}** → **{N:Ajouter une entrée}** (por exemplo “pontos”). No seu nó, escreva `=points`.",
   "Volte para a sua cena (mesmo botão ▾). Use **{N:Lancer un de mes nœuds}** e escolha o seu nó: ele funciona em todas as cenas do projeto."]]]],

  ["tip", "Todos os nós, um por um: no **{N:Blueprint}**, botão **{N:Aide}** → **{N:Tous les nœuds expliqués}**. Um nó que não faz nada? Veja [Meu jogo não funciona](guide:depannage)."]
 ]
}
