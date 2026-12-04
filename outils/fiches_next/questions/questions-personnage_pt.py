# Perguntas sobre o personagem e os comandos : português do Brasil (mesma forma que T["en"] em questions-personnage.py ; os {N:...} ficam como estão).
T = {
 "titre_page": "Perguntas sobre o personagem e os comandos | Yop2D Next",
 "description": "Joystick, botão de ação, correr, pulo duplo, dois jogadores, controle, personagem em pedaços, retrato que fala, checkpoint, trampolim: respostas no Yop2D Next.",
 "h1": "Perguntas sobre o personagem e os comandos",
 "carte": ["Perguntas sobre o personagem", "Joystick, botões, pulo duplo, controle, checkpoint…"],
 "blocs": [
  ["p", "O seu herói, os comandos dele na tela e os movimentos dele: aqui estão as perguntas mais feitas. Os ajustes do herói ficam em **{N:⚙ Comportement de l'objet}** (veja [Perguntas sobre o Comportamento](guide:questions-comportement))."],
  ["tip", "Uma palavra que você não entende? Veja [As palavras do Yop2D](guide:glossaire)."],
  ["h2", "Como coloco um joystick?", "ajouter-joystick"],
  ["bloc", [["ul", [
    "Botão **{N:Ajouter}** (+) → **{N:Interactifs}** → **{N:Joystick}**, depois **{N:Ajouter}**. Coloque-o embaixo, à esquerda da tela.",
    "O seu herói precisa ser um **{N:Personnage de plateforme}** ou um **{N:Personnage vu de dessus}**, com **{N:Commandes}** em **{N:Joystick}**: ele segue o joystick sozinho, sem nenhum nó.",
    "Em 3D, o **{N:Personnage à la 3e personne}** já tem o joystick dele na tela. Para outro objeto 3D: o nó **{N:Déplacer au joystick (3D)}**.",
    "Para os seus próprios nós: **{N:Si joystick}**, ou as fórmulas `=joystick.x` e `=joystick.y` (de -1 a 1)."]]]],
  ["h2", "Como coloco um botão de ação (atirar, pular)?", "bouton-action"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Interactifs}** → **{N:Bouton d'action}**: um botão redondo, como em um controle de videogame. Dê um nome a ele, por exemplo **shoot**.",
    "No **{N:Blueprint}**: **{N:Au clic sur un objet}** (Objeto **shoot**) → o que você quiser: **{N:Tirer un objet}**, **{N:Jouer un son}**…",
    "Para continuar atirando enquanto o dedo fica no botão: **{N:Doigt maintenu sur un objet}** → **{N:Pas plus d'une fois toutes les…}** (0,3 segundo) → **{N:Tirer un objet}**.",
    "Para pular, nenhum nó é preciso: [Pular com um botão](guide:faire-sauter-bouton). Para atirar: [Atirar um projétil](guide:faire-tirer)."]]]],
  ["h2", "Como faço o herói correr enquanto um botão está apertado?", "courir"],
  ["bloc", [["ol", [
    "Coloque um **{N:Bouton d'action}** e chame-o de **run**.",
    "**{N:Doigt maintenu sur un objet}** (run) → **{N:Changer le comportement}** (o seu herói, **{N:Vitesse}**: **{N:Rapide}**).",
    "**{N:Fin de clic}** → **{N:Changer le comportement}** (o seu herói, **{N:Vitesse}**: **{N:Normale}**): quando o dedo sai, ele volta a andar.",
    "Para velocidades mais finas (lama, bônus): **{N:La vitesse suit une variable (en %)}**, em **{N:⚙ Comportement de l'objet}**."]]]],
  ["h2", "Como faço um pulo duplo?", "double-saut"],
  ["bloc", [["ol", [
    "O herói (**hero**): **{N:Personnage de plateforme}**, com um botão **jump** em **{N:Bouton pour sauter}** (veja [Pular com um botão](guide:faire-sauter-bouton)). Esse ajuste faz o primeiro pulo.",
    "Crie uma variável **jumps**: **{N:Nombre entier}**, valor inicial 0.",
    "**{N:Au clic sur un objet}** (jump) → **{N:Si au sol}** (hero) → saída Falso → **{N:Si une variable…}** (jumps igual a 0) → saída Verdadeiro → **{N:Impulsion (saut)}** (hero, -15) → **{N:Modifier une variable}** (jumps = 1).",
    "**{N:À chaque image}** → **{N:Si au sol}** (hero) → saída Verdadeiro → **{N:Modifier une variable}** (jumps = 0): de volta ao chão, ele pode pular duas vezes de novo."]]]],
  ["h2", "Como dois jogadores jogam no mesmo tablet?", "deux-joueurs"],
  ["bloc", [["ul", [
    "Herói 1: **{N:Commandes}** em **{N:Joystick}**, com um **{N:Joystick}** à esquerda da tela.",
    "Herói 2: **{N:Commandes}** em **{N:Boutons}**, com os botões dele à direita: **{N:Bouton gauche}**, **{N:Bouton droite}**, **{N:Bouton pour sauter}**…",
    "Cada jogador põe os dedos do seu lado: vários dedos ao mesmo tempo funcionam.",
    "O Yop2D Next ainda não consegue ligar um segundo joystick a um segundo herói: os heróis em **{N:Joystick}** seguem todos o primeiro."]]]],
  ["h2", "Como jogo com um controle?", "manette"],
  ["bloc", [["ul", [
    "Conecte o controle (cabo USB ou Bluetooth): não tem nada para ajustar, funciona na hora, em 2D e em 3D.",
    "O analógico esquerdo ou o direcional fazem o mesmo que o joystick da tela: o herói em **{N:Joystick}** segue eles.",
    "Botão A = pular, B = ação, X = correr: eles fazem o mesmo que um dedo nos botões do seu jogo cujo nome começa com **jump** (ou saut), **action**, **run** (ou courir). O B também inicia o evento **{N:Au bouton Action}**.",
    "Em 3D, o analógico direito gira a câmera."]]]],
  ["h2", "Como faço um personagem em pedaços que anda?", "personnage-morceaux"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Outils}** → **{N:Atelier personnage}**.",
    "**{N:Nouveau : découper mon image (une seule image)}** (um personagem visto de lado), ou **{N:Nouveau : j'ai déjà les morceaux (une image par morceau)}**.",
    "Recorte os pedaços com o dedo (cabeça, corpo, braços, pernas) e depois coloque os círculos nas juntas: **{N:Poser pour moi}** faz isso por você.",
    "**{N:3 Animer}**: marque os **{N:Mouvements prêts}** que você quer (andar, pular, atacar…).",
    "**{N:4 Dans le jeu}**: **{N:Poser dans la scène}** (ele fica animado ao vivo), ou **{N:Créer les animations}**: animações que o **{N:Personnage de plateforme}** reconhece sozinho."]]]],
  ["h2", "Como faço um retrato que fala e pisca?", "portrait"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Outils}** → **{N:Portrait animé}** → **{N:Nouveau portrait (une image d'un personnage vu de face)}**.",
    "**{N:1 Visage}**: desenhe em volta da cabeça, dos olhos e da boca (ou **{N:Trouver pour moi}**). **{N:2 Expressions}**: coloque feliz, triste… com **{N:Nouvelle expression}**.",
    "**{N:4 Dans le jeu}** → **{N:Poser dans la scène}**: ele pisca, inclina a cabeça e respira sozinho.",
    "Nós: **{N:Faire parler (portrait)}** (a boca mexe pelo tempo escolhido), **{N:Changer l'expression (portrait)}**, **{N:Pencher la tête (portrait)}**. Com **{N:Dire une phrase}**, a boca já mexe sozinha."]]]],
  ["h2", "Como faço um personagem olhar ou mirar em alguma coisa?", "regarder-viser"],
  ["bloc", [["ul", [
    "Para um personagem do **{N:Atelier personnage}** colocado na cena (não uma imagem simples).",
    "**{N:Regarder vers (personnage)}**: ele vira a cabeça para o dedo ou para um objeto (**{N:Objet B}**), sem parar de andar.",
    "**{N:Viser avec le bras (personnage)}**: ele aponta o braço da frente para o dedo ou para o objeto, para atirar ou para mostrar. Coloque “Ligado” em não para parar.",
    "Para uma imagem simples, o objeto inteiro gira: **{N:Orienter vers}** (uma torre que mira no jogador)."]]]],
  ["h2", "Como sei se o herói está no chão ou se mexendo?", "au-sol-en-mouvement"],
  ["bloc", [["ul", [
    "**{N:Si au sol}**: saída Verdadeiro se o objeto está em cima de um chão (**{N:Sol / mur}**, plataforma), Falso se está no ar. Funciona também em 3D.",
    "**{N:Si en mouvement}**: Verdadeiro se o objeto se mexeu desde a imagem anterior.",
    "Coloque-os depois de **{N:À chaque image}** ou depois de um toque: pular só no chão, som de passos só quando ele anda…"]]]],
  ["h2", "Como faço o herói voltar para a última bandeira (checkpoint)?", "checkpoint"],
  ["bloc", [["ol", [
    "O seu herói se chama **heros**. Crie 2 variáveis **posx** e **posy** (**{N:Nombre à virgule}**).",
    "**{N:Au démarrage}** → **{N:Modifier une variable}** (posx, `=heros.x`) → **{N:Modifier une variable}** (posy, `=heros.y`).",
    "Uma bandeira com a tag **flag**: **{N:Quand un objet touche un tag}** (heros, flag) → os mesmos dois **{N:Modifier une variable}**.",
    "Uma **{N:Zone}** bem embaixo da fase, com a tag **void**: **{N:Quand un objet touche un tag}** (heros, void) → **{N:Déplacer un objet}** (heros, X `=posx`, Y `=posy`).",
    "Em 3D, já vem pronto: coloque um **{N:Point de passage}** (**{N:Ajouter}** → **{N:Formes 3D}**) e escolha **{N:Vide autour des sols}** em **{N:Réglages de la scène 3D}**. Um herói que cai volta para lá sozinho, e **{N:Quand le héros tombe}** começa."]]]],
  ["h2", "Como faço um trampolim que manda o herói bem alto?", "trampoline"],
  ["bloc", [["ul", [
    "Coloque o trampolim, dê a ele a tag **trampoline** e o comportamento **{N:Sol / mur}**: o herói cai em cima dele.",
    "**{N:Quand un objet touche un tag}** (hero, trampoline) → **{N:Impulsion (saut)}** (hero, -28).",
    "Um número negativo sobe: quanto maior ele for, mais alto o pulo (um pulo **{N:Moyen}** é mais ou menos -18).",
    "Para quicar só quando ele cai em cima: o ajuste **{N:Côté touché}** do mesmo nó, no lado de baixo."]]]],
  ["tip", "Já explicado passo a passo: [Pular com um botão](guide:faire-sauter-bouton), [Mudar a altura do pulo](guide:faire-hauteur-saut), [Uma animação que segue o movimento](guide:faire-animations), [Uma câmera que segue o herói](guide:faire-camera), [Um jogo visto de cima](guide:faire-vue-dessus), [Um objeto que cai](guide:faire-chute)."]
 ]
}
