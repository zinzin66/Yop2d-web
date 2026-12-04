# Perguntas sobre os objetos e o Inspetor : português do Brasil (mesma forma que T["en"] em questions-objets.py ; os {N:...} ficam como estão).
T = {
 "titre_page": "Perguntas sobre os objetos e o Inspetor | Yop2D Next",
 "description": "Visível no jogo, travado, tag, objeto pai, frente / trás, tamanho, aparecer, cópias, prefabs, zonas, destruir: os ajustes dos objetos no Yop2D Next.",
 "h1": "Perguntas sobre os objetos e o Inspetor",
 "carte": ["Perguntas sobre os objetos", "Tag, pai, cópias, prefabs, zonas, cor…"],
 "blocs": [
  ["p", "Você colocou um objeto e quer saber para que servem os ajustes dele? Aqui estão as perguntas mais feitas, com uma resposta curta. Os ajustes de um objeto ficam no **Inspetor**: toque no objeto e depois abra o painel **{N:INSPECTEUR}** (seta no alto à direita). Os nomes em **negrito** são os que você vê na tela."],
  ["tip", "Uma palavra que você não entende? Veja [As palavras do Yop2D](guide:glossaire). Procurando um botão? Veja [Onde fica…?](guide:ou-trouver)."],

  ["h2", "Para que serve “{N:Déplaçable avec le doigt (en jeu)}”?", "deplacable-doigt"],
  ["bloc", [["ul", [
    "Quando está ligado, o **jogador** pode pegar o objeto e arrastar com o dedo **durante o jogo** (uma peça de quebra-cabeça, uma carta, um ímã…).",
    "É a mesma coisa que o comportamento **{N:Glissé avec le doigt}** em **{N:⚙ Comportement de l'objet}**. O objeto para quando bate nas paredes.",
    "Para reagir quando o jogador pega ou solta o objeto: eventos **{N:Début du glissement}** e **{N:Fin du glissement}**. Veja [Mover um objeto com o dedo](guide:faire-glisser)."]]]],

  ["h2", "Para que serve “{N:Verrouillé (ne bouge pas au doigt)}”?", "verrouille"],
  ["bloc", [["ul", [
    "É o **cadeado**, à direita do objeto na lista de objetos do painel **{N:RESSOURCES}**, e no alto do Inspetor.",
    "Fechado, o objeto não se mexe mais **no editor**: você não consegue mover nem mudar o tamanho dele com o dedo sem querer. Bom para um fundo ou um cenário grande.",
    "Ele ganha uma moldura laranja quando você escolhe ele. Ele **não muda nada no jogo**. Toque no cadeado de novo para destravar."]]]],

  ["h2", "Para que serve “{N:Visible en jeu}”?", "visible-en-jeu"],
  ["bloc", [["ul", [
    "Desligado, o objeto está ali, mas **escondido** quando o jogo começa. No editor, ele só fica mais claro. É também o **olho** à direita do objeto na lista de objetos.",
    "Para mostrar durante o jogo: nó **{N:Visibilité}** (Visível = sim). Para animar ao mesmo tempo, veja “fazer um objeto aparecer suavemente” mais abaixo.",
    "Um modelo escondido é muito usado para fazer **cópias**: as cópias ficam visíveis. Veja [Esconder e mostrar um objeto](guide:faire-cacher-montrer)."]]]],

  ["h2", "O que é um tag (família de objetos)?", "tag"],
  ["bloc", [["ul", [
    "Uma **palavra** que você dá a vários objetos para mirar **todos de uma vez**: “inimigo”, “moeda”, “parede”. Coloque no Inspetor, parte **{N:Pour les nœuds (tag, parent)}**, linha **{N:Tag (famille d'objets)}**.",
    "Nos nós, escolha “# inimigo” no lugar de um objeto: **{N:Quand un objet touche un tag}**, **{N:Détruire par tag}**, **{N:Pour chaque objet (d'un tag)}**…",
    "Um objeto pode ter vários tags, separados por vírgulas: “inimigo, voador”. As **cópias** ficam com o tag do modelo delas.",
    "Durante o jogo, **{N:Donner un tag (famille d'objets)}** dá um tag novo. Veja [Entender “Em quê?”](guide:faire-sur-quoi)."]]]],

  ["h2", "Para que serve “{N:Objet Parent}”?", "objet-parent"],
  ["bloc", [["ul", [
    "O objeto vira **filho** de outro: quando o pai se mexe, o filho **vai junto**, no editor e no jogo. Exemplos: um nome ou uma barra de vida em cima de um personagem, uma espada na mão dele.",
    "Inspetor, parte **{N:Pour les nœuds (tag, parent)}**, linha **{N:Objet Parent}**: escolha o pai (**{N:Aucun}** para soltar).",
    "Mais rápido: na lista de objetos, faça um **toque longo** no objeto e depois arraste ele para cima do pai.",
    "Quando o pai é destruído, os filhos somem com ele. O filho segue a **posição** do pai (não o giro dele)."]]]],

  ["h2", "Como coloco um objeto na frente de outro?", "devant-derriere"],
  ["bloc", [["ul", [
    "Inspetor, parte **{N:Position et taille}**, linha **{N:Devant / derrière (Z)}**: **{N:Devant}** coloca o objeto na frente de todos os outros, **{N:Derrière}** atrás de todos os outros.",
    "O número no meio é o lugar dele: **quanto maior, mais na frente o objeto fica**.",
    "Durante o jogo: nó **{N:Mettre devant / derrière}** (maior = na frente).",
    "Os objetos da **{N:Interface (HUD)}** (botões, pontuação) ficam sempre na frente da cena."]]]],

  ["h2", "Como grudo um botão na borda da tela?", "coller-bord"],
  ["bloc", [["ol", [
    "Vá em **{N:Menu}** → **{N:Réglages du jeu}** → **{N:Adapter à l'écran du joueur}** e escolha **{N:Remplir}** (o jogo usa a tela toda, sem faixas pretas).",
    "Toque no botão e depois, no Inspetor, abra **{N:Avancé (contour, écran)}** → **{N:Coller au bord de l'écran}**.",
    "Toque na seta da borda ou do canto que você quer (↖ ↑ ↗ ← → ↙ ↓ ↘). “·” = ele não se mexe.",
    "Em um celular mais comprido que o seu jogo, o botão continua grudado nessa borda. Os filhos dele vão junto."]]]],

  ["h2", "Como mudo a imagem de um objeto?", "changer-image"],
  ["bloc", [["ul", [
    "No editor: toque no objeto imagem e depois, no Inspetor, parte **{N:Réglages de l'objet}**: **{N:Changer l'image…}**. **{N:Retoucher l'image…}** abre a ferramenta de retoque (borracha, fundo transparente…).",
    "Durante o jogo: nó **{N:Changer l'image}** (por exemplo uma porta fechada que fica aberta).",
    "Para uma imagem que se mexe (andar, pular): animações. Veja [Animar conforme o movimento](guide:faire-animations)."]]]],

  ["h2", "Como mudo o tamanho sem esticar?", "taille-proportions"],
  ["bloc", [["ul", [
    "Inspetor, parte **{N:Position et taille}**: toque na pequena **corrente** no fim da linha **{N:Taille}** (**{N:Garder les proportions}**). A mensagem **{N:Proportions gardées}** aparece.",
    "Mude a largura: a altura acompanha sozinha, a imagem não fica achatada.",
    "Vários objetos escolhidos com **{N:Choisir}**: a linha **{N:Taille %}** aumenta todos juntos (200 = duas vezes maior).",
    "Durante o jogo: nó **{N:Agrandir / rétrécir}**, com o **mesmo** número para o tamanho na horizontal e o tamanho na vertical."]]]],

  ["h2", "Como faço um objeto aparecer suavemente?", "apparition-douce"],
  ["bloc", [["ul", [
    "Inspetor → **{N:Avancé (contour, écran)}** → **{N:Apparition / disparition animée}**: **{N:Fondu}**, **{N:Glisse depuis le haut}** (ou de baixo, da esquerda, da direita), **{N:Grandit}**, **{N:Grandit avec un rebond}**. Ajuste também a **{N:Durée (secondes)}**.",
    "A animação toca quando um nó **mostra ou esconde** o objeto (**{N:Visibilité}**, por exemplo). Com **{N:Aussi au début de la scène}**, ela também toca no começo.",
    "Outro jeito: o nó **{N:Fondu}** muda a transparência suavemente (0 = invisível, 1 = normal).",
    "Esse ajuste existe para os objetos **2D**."]]]],

  ["h2", "Como dou pontos de vida a um objeto?", "points-de-vie"],
  ["bloc", [["ul", [
    "**Em 3D**: Inspetor, parte **{N:Vie}** → **{N:Points de vie (0 = aucun)}**. **{N:Au-dessus de lui (pendant le jeu)}** pode mostrar a **{N:Barre de vie}**, **{N:Son nom}** ou **{N:Son nom et sa barre de vie}**. O nó **{N:Enlever des points de vie}** tira pontos; no zero, **{N:Quand un objet n'a plus de vie}** começa e o objeto some.",
    "**Em 2D**: essa linha não está no Inspetor. No começo, use **{N:Donner de la vie à l'objet}**, depois **{N:Infliger des dégâts}** a cada golpe (saídas “Ainda vivo” e “Sem vida”) e **{N:Soigner}** para uma poção. **{N:Enlever des points de vie}** também funciona com essa vida. Só existe uma vida: quando ela chega a zero, **{N:Quand un objet n'a plus de vie}** também começa (também com **{N:Infliger des dégâts}** ou **{N:Zone de coup (combat)}**).",
    "Para a vida do **herói** com uma barra na tela: [Fazer uma barra de vida](guide:faire-barre-vie) ou [3 vidas](guide:faire-vies)."]]]],

  ["h2", "Como dou um som a um objeto (cachoeira, fogo)?", "son-objet"],
  ["bloc", [["ul", [
    "**Em 3D**: Inspetor, parte **{N:SON AUTOUR DE LUI}** → **{N:Son en boucle}**: escolha um som do projeto. Ajuste **{N:S'entend jusqu'à (mètres)}** e **{N:Volume (%)}**.",
    "Durante o jogo, o som toca em loop onde o objeto está: mais alto quando você chega perto. Para um som tocado uma vez só no mesmo lugar: **{N:Jouer un son à cet endroit (3D)}**.",
    "**Em 2D**, esse ajuste não existe: use os nós **{N:Jouer un son}** e **{N:Jouer la musique}**. Veja [Música em loop](guide:faire-musique)."]]]],

  ["h2", "Como faço um objeto brilhar?", "briller"],
  ["bloc", [["ul", [
    "**Em 2D**: nó **{N:Halo lumineux}** (cor e tamanho do brilho), por exemplo em um bônus. Para uma luz de verdade que ilumina em volta (tocha, lanterna): **{N:Source de lumière (torche, lanterne…)}**.",
    "**Em 3D**, para uma forma (cubo, bola…): Inspetor, parte **{N:Matière}** → **{N:Brille (éclaire autour de lui)}**: ela brilha com a cor dela (cristal, bola mágica).",
    "O nó **{N:Mélange des couleurs (effet lumineux)}** em “Aditivo” também dá um efeito de luz a uma chama. Veja [A noite e uma lanterna](guide:faire-nuit-lampe)."]]]],

  ["h2", "Para que serve uma “{N:Zone}”?", "zone"],
  ["bloc", [["ul", [
    "Um retângulo **invisível no jogo** que serve para **perceber um contato**: uma linha de chegada, uma armadilha, uma porta de saída. Botão **{N:Ajouter}** → **{N:Formes de base}** → **{N:Zone}**.",
    "Quando um objeto entra nela: evento **{N:Quand un objet en touche un autre}** (A = o herói, B = a zona). Quando ele sai: **{N:Sortie de zone}**.",
    "Dê um tag a várias zonas (“armadilha”) para vigiar todas com **{N:Quand un objet touche un tag}**.",
    "Ela não bloqueia ninguém. Para uma parede com a forma que você quiser, veja a próxima pergunta."]]]],

  ["h2", "Para que serve “{N:Zone à plusieurs points}”?", "zone-plusieurs-points"],
  ["bloc", [["ul", [
    "Uma **parede** ou um **cercado** com a forma que você quiser (um morro, uma caverna, a beira de um lago). **{N:Ajouter}** → **{N:Formes de base}** → **{N:Zone à plusieurs points}**.",
    "Arraste os círculos para mudar a forma; toque no círculo pequeno entre dois pontos para colocar mais um. Desligue **{N:Déplacer}** na barra de cima para ver os círculos.",
    "O botão de modo troca entre **{N:Mode : interdit d'entrer (mur)}** e **{N:Mode : interdit de sortir (enclos)}**. O herói e os inimigos respeitam o limite. Também dá para pousar e andar em cima, como num chão (um morro); a **{N:Patrouille (va-et-vient)}** dá meia-volta na beirada em vez de cair.",
    "Ela é invisível no jogo. Para virar um chão que dá para ver: **{N:Terrain : invisible en jeu  (touche pour le remplir)}**."]]]],

  ["h2", "O que é um prefab?", "prefab"],
  ["bloc", [["ul", [
    "Uma **cena colocada como um único objeto** em outra cena: um inimigo, um botão, uma casa… feito **uma vez**, colocado **em todo lugar**.",
    "**{N:Ajouter}** → **{N:Prefabs}** → **{N:Prefab (une scène posée ici)}**: escolha a cena para colocar, ou **{N:Nouvelle scène vide pour ce prefab}**.",
    "**{N:Modifier sa scène}** (Inspetor) abre a cena dele: **{N:Ce que tu changes dans sa scène change tous ses exemplaires.}** Os nós dele funcionam em cada cópia.",
    "Durante o jogo: **{N:Placer une copie d'une scène}** coloca mais um, **{N:Détruire les copies d'une scène}** tira as cópias."]]]],

  ["h2", "Como dou valores diferentes a cada cópia de um prefab?", "prefab-valeurs"],
  ["bloc", [["ul", [
    "No Inspetor de um prefab, a parte **{N:VALEURS DE CET EXEMPLAIRE}** deixa você mudar o valor de começo das variáveis **da própria cena dele**.",
    "Mas o Yop2D Next ainda não consegue **criar** essas variáveis de cena: essa parte só aparece para um projeto importado do antigo Yop2D que tinha algumas.",
    "Enquanto isso: para uma cópia bem diferente (mais rápida, outra cor), copie a cena dele com **{N:Dupliquer la scène}**, mude a cópia e coloque esse novo prefab."]]]],

  ["h2", "Como crio cópias de um objeto durante o jogo?", "creer-copies"],
  ["bloc", [["ul", [
    "Coloque um objeto **modelo** (muitas vezes escondido: **{N:Visible en jeu}** desligado) e depois escolha um destes 4 nós:",
    "**{N:Créer un objet}**: copia o objeto da linha **{N:Objet}** e coloca na posição X, Y. Bom para copiar **{N:L'objet impliqué (l'objet touché)}**.",
    "**{N:Créer une copie de l'objet}**: a mesma coisa, mas o modelo é escolhido em **{N:Objet B}**. Exemplo: uma pedra que cai em um lugar ao acaso, X = `random(0, 800)`.",
    "**{N:Faire apparaître une copie sur un objet}**: sem X, Y. A cópia do **{N:Objet B}** (o modelo) aparece no **meio** do objeto A (um canhão, uma porta), virada igual a ele.",
    "**{N:Placer une copie d'une scène}**: copia uma **cena** inteira (um prefab) com os objetos e os nós dela, em X, Y. Tire as cópias com **{N:Détruire les copies d'une scène}**."]],
   ["ul", [
    "Com os 3 primeiros, a cópia vira **{N:L'objet impliqué (l'objet touché)}**: o próximo nó pode ajustar ela (velocidade, animação…). Ela fica visível e na frente das outras.",
    "A cópia tem **outro nome** que o modelo, mas fica com o **tag** dele: para fazer ela reagir (contato, toque), mire o tag (“# inimigo”), não o nome.",
    "Para lançar um projétil, também tem **{N:Tirer un objet}**: veja [Atirar](guide:faire-tirer). Para inimigos que não param de chegar: [Fazer inimigos aparecerem](guide:faire-apparitions)."]]]],

  ["h2", "Como destruo um objeto (ou todos os inimigos)?", "detruire"],
  ["bloc", [["ul", [
    "Um objeto: **{N:Détruire un objet}**. Depois de um contato, escolha **{N:L'objet impliqué (l'objet touché)}** para destruir a moeda ou o inimigo que foi tocado.",
    "Todos os objetos de uma família: **{N:Détruire par tag}** (por exemplo o tag “inimigo” para uma bomba).",
    "Mais tarde: **{N:Détruire l'objet après un délai (secondes)}** (uma explosão que some depois de 0,5 segundo).",
    "Os filhos dele (**{N:Objet Parent}**) somem com ele. As cópias de um prefab: **{N:Détruire les copies d'une scène}**."]]]],

  ["h2", "Como arredondo os cantos?", "arrondir-angles"],
  ["bloc", [["ul", [
    "Um **elemento de interface** (botão, painel, lista…): Inspetor → **{N:Réglages et style…}** → **{N:Forme}**: **{N:Coins arrondis}** e depois **{N:Arrondi des coins}**. Também tem **{N:Pilule}** e **{N:Rond}**.",
    "Uma **{N:Zone à plusieurs points}** (morro, rampa): Inspetor → **{N:Arrondir les angles…}**: **{N:Un peu (petite courbe)}**, **{N:Moyen}** ou **{N:Beaucoup (grande courbe, rampe)}**.",
    "Uma **imagem** simples não pode ser arredondada no Yop2D Next: prepare ela já arredondada (com cantos transparentes) antes de importar."]]]],

  ["h2", "Como mudo a cor de um objeto no jogo?", "changer-couleur"],
  ["bloc", [["ul", [
    "Uma **forma** (quadrado, círculo), um **texto** ou um botão: nó **{N:Modifier la couleur}**. Escreva um nome (vermelho, verde, azul, amarelo, preto, branco…) ou um código como `#FF8800`.",
    "Uma **imagem**: **{N:Modifier la couleur}** tinge a imagem com a cor escolhida (branco = as cores de verdade dela). Use **{N:Filtre de couleur}** (preto e branco, sépia, inversão; “Nenhum” para voltar), ou **{N:Couleur d'équipe (remplace le rose du dessin)}** para colorir uma parte do desenho.",
    "Para deixar transparente: **{N:Fondu}** ou **{N:Transparence}**."]]]],

  ["h2", "Como faço um objeto piscar (quando ele leva um golpe)?", "clignoter"],
  ["bloc", [["ul", [
    "Nó **{N:Clignoter}**: escolha o objeto, a velocidade e a duração **em milissegundos** (1000 = 1 segundo; 0 = sem fim). Outro **{N:Clignoter}** ajustado para parar faz ele parar.",
    "Piscar **não** deixa o objeto invencível sozinho. Para isso: uma variável “invencivel” que vale 1 quando ele leva um golpe, **{N:Attendre}** 1 segundo e depois volta para 0.",
    "Antes de tirar uma vida, **{N:Si une variable…}** confere se “invencivel” vale 0. Veja [3 vidas](guide:faire-vies)."]]]],

  ["h2", "Como viro uma imagem (olhar para a esquerda)?", "retourner-image"],
  ["bloc", [["ul", [
    "Um **personagem** que se move com **{N:⚙ Comportement de l'objet}** (**{N:Personnage de plateforme}**, **{N:Patrouille (va-et-vient)}**, **{N:Personnage vu de dessus}**) se vira **sozinho**. É só dizer para que lado o seu desenho olha: **{N:Son image regarde}** **{N:à gauche}** ou **{N:à droite}**.",
    "Senão: nó **{N:Effet miroir (retourner)}** (Horizontal = esquerda / direita, Vertical = cima / baixo). Ajuste **{N:Sens}**: “Inverter (muda a cada vez)” vira a imagem cada vez que roda (duas vezes = volta ao começo); “Virado” deixa sempre ao contrário; “Do lado certo (normal)” volta ao jeito do começo.",
    "Para escolher um lado certinho, **{N:Modifier une propriété}**: o tamanho na horizontal em -1 (virado) ou em 1 (normal)."]]]],

  ["h2", "Como faço um objeto girar sem parar?", "tourner-continu"],
  ["bloc", [["ul", [
    "Nó **{N:Faire tourner l'objet en continu}**, por exemplo em **{N:Au démarrage}**: velocidade em graus por segundo (360 = uma volta por segundo, negativo = para o outro lado, 0 = parar). Uma serra, uma roda, uma hélice.",
    "**Em 3D**, para uma moeda ou um bônus: Inspetor → **{N:Tourne sur lui-même (degrés par seconde)}** (cenário ou objeto atravessável). Para girar um ângulo exato: **{N:Tourner (3D)}**.",
    "O giro para quando o jogo está pausado."]]]],

  ["h2", "Como prendo um objeto em outro no jogo?", "accrocher"],
  ["bloc", [["ul", [
    "Para um objeto **seguir** outro: **{N:Lier deux objets}** (A = o que segue, B = o que é seguido). É o **{N:Objet Parent}** do Inspetor, mas durante o jogo. A segue B quando ele se move **e quando gira**. Para soltar: o mesmo nó, ajuste **Ação** = “Soltar: A não segue mais ninguém”.",
    "Com **física** (pêndulo, ponte, corda, carro): **{N:Relier deux objets}** em 2D (os dois objetos têm o comportamento de física), **{N:Attacher deux objets (3D)}** em 3D; **{N:Couper une liaison}** ou **{N:Détacher (3D)}** para soltar.",
    "**Em 3D**, uma espada ou uma tocha na mão de um personagem animado: **{N:Accrocher à une main (3D)}**."]]]],

  ["tip", "Não achou? Veja as [fichas “Como fazer?”](comment-faire.html) e [Meu jogo não funciona](guide:depannage)."]]}
