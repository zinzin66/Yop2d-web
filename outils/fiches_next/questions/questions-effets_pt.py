# Perguntas sobre efeitos, luzes e câmera : português do Brasil (mesma forma que T["en"] em questions-effets.py ; os {N:...} ficam como estão).
T = {
 "titre_page": "Perguntas sobre efeitos, luzes e câmera | Yop2D Next",
 "description": "Fumaça, chuva, flash, filtro retrô, dia e noite, rastros, zoom, uma câmera que fica dentro da fase ou que rola com o dedo: os efeitos no Yop2D Next.",
 "h1": "Perguntas sobre efeitos, luzes e câmera",
 "carte": ["Efeitos, luzes e câmera", "Fumaça, chuva, flash, filtros, zoom, câmera…"],
 "blocs": [
  ["p", "Fumaça, chuva, raios, filtros, luz do dia e câmera: veja como fazer cada efeito no Yop2D Next. Os nomes em **negrito** são os que você vê na tela."],
  ["tip", "Uma palavra que você não entende? Veja [As palavras do Yop2D](guide:glossaire)."],
  ["h2", "Como coloco fumaça, faíscas ou fogo?", "particules-fumee"],
  ["bloc", [["ul", [
    "**Um efeito que dura** (uma chaminé soltando fumaça, uma fogueira): botão **{N:Ajouter}** → **{N:Effets}** → **{N:Particules}**. No Inspetor, toque na linha **{N:Effet}** e escolha **{N:Fumée}**, **{N:Étincelles}**, **{N:Feu}**… O objeto fica soltando partículas durante o jogo.",
    "Para ligar ou desligar durante o jogo: nó **{N:Allumer / éteindre les particules}**. Para soltar muitas de uma vez: **{N:Salve de particules}**.",
    "**Um efeito de uma vez só** em qualquer objeto (uma explosão, faíscas quando você toca): nó **{N:Effet de particules}**, com o modelo que você quiser. Veja [Fazer uma explosão](guide:faire-explosion)."]]]],
  ["h2", "Como faço chover ou nevar na tela toda?", "pluie-neige"],
  ["bloc", [["ul", [
    "Nó **{N:Ambiance (pluie, neige, nuit…)}**, por exemplo depois de **{N:Au démarrage}**. Ajuste **O que cai ou voa**: chuva, tempestade (com raios), neve, pétalas, folhas, vaga-lumes, bolhas, névoa…",
    "O mesmo nó também pode mudar a **Luz** (noite, pôr do sol, sonho…) e tocar os sons que combinam (chuva, vento, trovão).",
    "O ambiente fica até o próximo nó **{N:Ambiance (pluie, neige, nuit…)}**. Para tirar: escolha “nenhuma (parar)”."]]]],
  ["h2", "Como faço um flash quando o herói é atingido?", "flash-touche"],
  ["bloc", [["ul", [
    "Nó **{N:Flash de l'écran}**: a tela toda fica de uma cor (branco, vermelho…) e depois some sozinha. Ajuste a cor e a duração em segundos (0.3 = um flash rapidinho).",
    "Exemplo: **{N:Quand un objet touche un tag}** (o herói toca em um inimigo) → **{N:Flash de l'écran}** em vermelho.",
    "Para ainda mais efeito: **{N:Clignoter}** no herói, ou **{N:Tremblement de la caméra}** (veja [Fazer a tela tremer](guide:faire-trembler))."]]]],
  ["h2", "Como coloco um filtro (retrô, preto e branco…) no jogo?", "filtre-ecran"],
  ["bloc", [["ul", [
    "Nó **{N:Filtre d'écran}**: 32 “visuais” para o jogo todo, por exemplo preto e branco, sépia, filme antigo, VHS retrô, Game Boy, debaixo d'água, pesadelo, lanterna…",
    "**Duração** 0 = o filtro fica até você pará-lo. Você também pode mantê-lo na próxima cena.",
    "Para tirar devagarinho: nó **{N:Arrêter le filtre}**."]]]],
  ["h2", "Como faço um ciclo de dia e noite?", "jour-nuit"],
  ["bloc", [["ul", [
    "Nó **{N:Cycle jour et nuit}** depois de **{N:Au démarrage}**: o jogo passa sozinho do dia para a tarde, para a noite, para o amanhecer e depois volta para o dia.",
    "Você escolhe a duração de um dia completo em segundos (60 a 120 funciona bem), o momento em que começa e se o ciclo se repete para sempre. Duração 0 = parar o ciclo.",
    "Coloque lâmpadas com **{N:Source de lumière (torche, lanterne…)}**; ajuste **Acendimento** para “Só quando escurece”: elas acendem sozinhas à noite. Veja também [Fazer a noite com uma lâmpada](guide:faire-nuit-lampe)."]]]],
  ["h2", "Como faço um rastro atrás de um objeto?", "trainee"],
  ["bloc", [["ul", [
    "Nó **{N:Traînée derrière l'objet}** no objeto: ele deixa partículas para trás quando se move (modelo **{N:Traînée}**, **{N:Feu}**, **{N:Étincelles}**…), com a cor e o tamanho que você quiser.",
    "Coloque no modelo de um tiro: todos os tiros vão ter o seu rastro.",
    "Para tirar: o mesmo nó com o modelo “Nenhum”."]]]],
  ["h2", "Como impeço a câmera de sair da fase?", "limites-camera"],
  ["bloc", [["ul", [
    "Nó **{N:Limites de la caméra}**, logo depois de **{N:Fixer la caméra}**: a câmera segue o herói, mas nunca mostra o vazio que fica depois das bordas.",
    "Escreva as bordas da sua fase em pixels: **X mínimo** 0 (a borda esquerda), **X máximo** = a largura da fase (uma tela deitada tem 1920 pixels de largura: uma fase de 3 telas = 5760), depois **Y mínimo** e **Y máximo** do mesmo jeito.",
    "Tudo em 0 = sem limites. Veja [Uma câmera que segue o herói](guide:faire-camera)."]]]],
  ["h2", "Como aproximo ou afasto a vista durante o jogo?", "zoomer"],
  ["bloc", [["ul", [
    "Nó **{N:Zoomer l'écran}**: **Zoom** 150 = uma vez e meia maior, 100 = volta ao normal. O zoom é suave, na duração que você escolher.",
    "**Ver mais da cena (afastar)**: escreva um **Zoom** menor que 100. 50 = aparece o dobro da cena; o mínimo é 30. Não escreva um número negativo (-50): ele não faz nada. Também funciona quando a câmera segue o herói com **{N:Fixer la caméra}**.",
    "Ajuste **Para**: o centro, o rosto, a esquerda, a direita, o alto ou embaixo.",
    "Os botões e os textos do HUD não ficam maiores."]]]],
  ["h2", "Como faço a câmera rolar com o dedo, como em um mapa?", "camera-doigt"],
  ["bloc", [["ul", [
    "Primeiro **{N:Limites de la caméra}** (o tamanho do seu mapa) e depois **{N:Faire défiler la caméra au doigt}**: deslizando o dedo na cena, o jogador move a câmera.",
    "Um toque simples continua sendo um toque: dá para tocar em uma torre ou em um botão. Os botões do HUD nunca rolam.",
    "Você pode escolher rolar só para os lados, ou só para cima e para baixo. O dedo substitui o **{N:Fixer la caméra}**."]]]],
  ["h2", "Para que serve “{N:Douceur de la caméra}”?", "elasticite-camera"],
  ["bloc", [["ul", [
    "O nó **{N:Douceur de la caméra}** ajusta a rapidez com que a câmera alcança o objeto que ela segue (com **{N:Fixer la caméra}**).",
    "**Velocidade de seguimento**: 1 = a câmera fica grudada no herói; 0.1 = ela segue suave, um pouquinho atrás (é o ajuste do começo); 0.03 = bem macia.",
    "Use para um jogo mais tranquilo de olhar, ou, ao contrário, para uma câmera que nunca larga o herói."]]]],
  ["h2", "Como dou um choque elétrico em um objeto?", "decharge-electrique"],
  ["bloc", [["ul", [
    "Nó **{N:Électrocution}** no objeto: raios estalam em volta dele, ele pisca, treme e solta faíscas.",
    "Ajuste a cor dos raios, a duração em segundos (0 = sem fim, para uma cerca elétrica) e a intensidade de 1 a 3. Intensidade 0 = parar.",
    "Exemplo: o herói toca em uma armadilha → **{N:Électrocution}** (1 segundo) → **{N:Attendre}** 1 segundo → **{N:Recommencer la scène}**."]]]],
  ["tip", "Todos esses nós ficam no **Blueprint**, categorias **{N:Particules et lumières}**, **{N:Caméra}** e **{N:Effets d'écran et transitions}**. Ou escreva uma palavra (chuva, flash, zoom…) em **{N:Rechercher un nœud…}**. Para passar de uma cena para outra com um efeito: [Uma transição entre duas cenas](guide:faire-transition)."]
 ]
}
