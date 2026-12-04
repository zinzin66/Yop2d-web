# Perguntas sobre o 3D : português do Brasil (mesma forma que T["en"] em questions-3d.py ; os {N:...} ficam como estão).
T = {
 "titre_page": "Perguntas sobre o 3D | Yop2D Next",
 "description": "Faça um jogo 3D com o Yop2D Next: primeiro jogo, câmera, céu, cenário em blocos, modelos importados e animados, inimigos, luzes, carros e jogo leve no celular.",
 "h1": "Perguntas sobre o 3D",
 "carte": ["Perguntas sobre o 3D", "Câmera, céu, modelos, inimigos, carros…"],
 "blocs": [
  ["p", "O 3D é a grande novidade do Yop2D Next. Você cria uma cena 3D com **{N:Nouvelle scène}** → **{N:Scène 3D}**. Os ajustes da cena inteira (câmera, céu, comandos, minimapa, qualidade…) ficam atrás do botão ⚙ **{N:Scène}**, no alto do **{N:INSPECTEUR}**: a janela **{N:Réglages de la scène 3D}**."],
  ["tip", "O **herói** é o objeto que o jogador controla: um objeto com o comportamento **{N:Personnage à la 3e personne}** ou **{N:Véhicule (voiture, kart… conduit au joystick)}**. Uma palavra que você não entende? Veja [As palavras do Yop2D](guide:glossaire)."],

  ["h2", "Como faço o meu primeiro jogo 3D?", "premier-jeu-3d"],
  ["bloc", [["ol", [
    "Painel **{N:RESSOURCES}**, parte **{N:SCÈNES}**: **{N:Nouvelle scène}** → **{N:Scène 3D}**, dê um nome a ela e depois **{N:Créer}**.",
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Sol (plaque)}** → **{N:Ajouter}**: o chão.",
    "**{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Chevalier animé}**: o primeiro personagem que você coloca vira o **herói** (joystick, pulo, câmera que segue ele).",
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Pièce à ramasser}**, várias vezes. No **{N:Blueprint}**: **{N:Quand un objet touche un tag}** (Objeto **{N:Chevalier}**, Tag **piece**) → **{N:Détruire un objet}** (Objeto **{N:L'objet impliqué (l'objet touché)}**).",
    "**{N:Jouer}**: joystick à esquerda, botão de pulo à direita, um dedo em qualquer outro lugar gira a câmera."]],
   ["tip", "Para o jogo pronto começar com essa cena: toque nela de novo na lista de cenas → **{N:Scène de départ du jeu}**."]]],

  ["h2", "Como movo, giro ou mudo o tamanho de um objeto 3D no editor?", "deplacer-objet-3d"],
  ["bloc", [["ul", [
    "Toque no objeto: uma barra aparece embaixo da vista: **{N:Glisser}** (pelo chão), **{N:Hauteur}** (para cima, para baixo), **{N:Tourner}**, **{N:Taille}**, **{N:Au sol}** (colocar de volta no chão), **{N:Copier}**.",
    "Ligue uma ferramenta e deslize um dedo em qualquer lugar da vista: o objeto acompanha. Com **{N:Tourner}**, o botão **{N:Crans 15°}** gira em passos pequenos.",
    "Os números exatos ficam no Inspetor: **{N:Position (cm)}**, **{N:Rotation (degrés)}**, **{N:Taille}**. 100 cm = 1 metro; Y = altura.",
    "Sem ferramenta: um dedo num lugar vazio gira em volta da cena, dois dedos dão zoom e movem a vista. Vários objetos de uma vez: botão **{N:Choisir}**."]]]],

  ["h2", "Como construo um cenário bloco por bloco?", "decor-en-blocs"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Décor en blocs}**: um chão de grama de 16 × 16 já está lá.",
    "No Inspetor, toque em **{N:Construire…}**: a janela **{N:Construire le décor en blocs}** mostra o chão visto de cima e uma prévia em 3D.",
    "Escolha um bloco em **{N:Blocs}** (grama, terra, pedra, madeira, rampa, escada) e uma ferramenta: **{N:Poser}**, **{N:Rectangle}**, **{N:Remplir}**, **{N:Gomme}**, **{N:Pipette}**. Toque nos quadradinhos.",
    "**−** e **+** mudam o andar: suba um andar para construir uma parede, uma torre, uma ponte.",
    "**{N:Nouveau bloc…}**: a sua própria forma (**{N:Cube}**, **{N:Demi-bloc}**, **{N:Rampe}**, **{N:Marches}**) e a **{N:Matière}** dela, ou **{N:Ou un modèle de la bibliothèque 3D}**. **{N:Taille du décor}**: colunas, linhas, andares."]],
   ["tip", "Tudo é sólido: o herói anda em cima e sobe as rampas e as escadas."]]],

  ["h2", "Como faço um terreno com morros?", "terrain-collines"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Terrain}**: um terreno de grama de 40 m com morros. (Também em **{N:RESSOURCES}**, aba **{N:Objets}**.)",
    "Inspetor, parte **{N:RELIEF}**: **{N:Hauteur des collines (mètres)}** (0 = todo plano), **{N:Taille des collines}** (**{N:Petites}**, **{N:Moyennes}**, **{N:Grandes}**), **{N:Taille du terrain (mètres)}**. **{N:Nouvelle forme au hasard}** desenha outros morros.",
    "Parte **{N:MATIÈRE}**: **{N:Herbe}**, **{N:Sable}**, **{N:Neige}**, **{N:Terre}**… O herói, os inimigos e os carros sobem e descem os morros.",
    "Na mesma família: **{N:Rampe}**, **{N:Escalier}**, **{N:Eau}**."]]]],

  ["h2", "Como importo um modelo 3D (.glb, .fbx, .obj)?", "importer-modele-3d"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Importer un modèle 3D}** → **{N:Ajouter}**: a janela **{N:Modèles 3D}** abre em **{N:Mes modèles}**. Toque em **{N:Importer}** e escolha o arquivo no seu tablet.",
    "O **.glb** é o melhor (um único arquivo com as texturas dele). Estes também funcionam: .gltf, .fbx, .obj, ou um **.zip** com o modelo e as texturas dele.",
    "O modelo vai para **{N:Mes modèles}**: toque nele para colocá-lo na cena. Você também o encontra em **{N:RESSOURCES}** → **{N:Objets}** → **{N:Mes modèles}**.",
    "No máximo 40 MB. O Yop2D avisa se o modelo for muito detalhado: para um personagem, tente ficar entre 5.000 e 30.000 triângulos.",
    "O seu personagem anda de lado ou de costas? Inspetor, linha **{N:Devant du modèle}**: tente **{N:Gauche}**, **{N:Droite}** ou **{N:Derrière}**."]]]],

  ["h2", "Como animo um personagem 3D que eu importei?", "animer-modele-importe"],
  ["bloc", [["ol", [
    "Importe o seu modelo e coloque-o na cena (pergunta acima). Toque nele: no Inspetor, a linha **{N:Animations}** diz quantas ele tem. Um modelo sem animação fica parado.",
    "Toque em **{N:Animations}**: a janela **{N:Animations du modèle}** abre. Para cada momento (**{N:Repos (immobile)}**, **{N:Marche}**, **{N:Course}**, **{N:Saut (départ)}**, **{N:En l'air}**, **{N:Atterrissage}**, **{N:Attaque}**), escolha uma das animações do modelo, **{N:Aucune}** ou **{N:Automatique}** (o Yop2D adivinha pelo nome em inglês: idle, walk, run, jump…).",
    "Dê a ele um comportamento (parte **{N:Comportement}**, linha **{N:Comment il bouge}**): **{N:Personnage à la 3e personne}**, **{N:Ennemi qui poursuit le héros}**… Aí ele toca sozinho a animação certa quando anda, corre ou pula.",
    "Uma animação num momento exato (acenar, dançar, bater): nó **{N:Jouer une animation du modèle (3D)}**. Primeiro escolha o **{N:Objet}**, depois a **{N:Animation}** na lista; **{N:En boucle}** se ela tiver que se repetir. Sem repetição, ele depois volta para as animações de sempre."]]]],

  ["h2", "Como escolho a câmera: atrás do herói, pelos olhos dele ou vista de cima?", "choisir-camera"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** (no alto do Inspetor) → parte **{N:CAMÉRA DU HÉROS}**: **{N:Derrière le héros}** (terceira pessoa), **{N:Par ses yeux}** (primeira pessoa) ou **{N:Vue de dessus}**. **{N:Distance}**: 0 = conforme o tamanho do herói.",
    "Essas escolhas só funcionam se a cena tiver um **herói** (**{N:Personnage à la 3e personne}** ou **{N:Véhicule (voiture, kart… conduit au joystick)}**). Sem herói, o jogo usa a vista do editor: **{N:Vue}** → **{N:Utiliser cette vue pour le jeu}**.",
    "Durante o jogo: nó **{N:Caméra 3D du héros}** (por exemplo: pelos olhos dele quando ele entra numa casa). Outras câmeras: **{N:Caméra qui suit un objet (3D)}**, **{N:Caméra libre (3D)}**."]]]],

  ["h2", "Como coloco os botões Pular, Correr e Ação em 3D?", "boutons-sauter-courir-action"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → parte **{N:COMMANDES DU HÉROS}**, escolha **{N:Toutes prêtes}**: o Yop2D coloca o joystick e os botões durante o jogo.",
    "Marque **{N:Bouton Sauter}** (já vem marcado), **{N:Bouton Action (attaque, parler, ouvrir…)}**, **{N:Bouton Courir (tenir appuyé)}**. Ajuste também **{N:Taille du joystick}**, **{N:Taille des boutons}**, **{N:Joystick à droite (gaucher)}**, **{N:Transparence}**.",
    "O botão Ação inicia o evento **{N:Au bouton Action}** no Blueprint, com a animação que você quiser: **{N:Coup (épée, poing)}**, **{N:Lancer un sort}** ou **{N:Aucune animation}**.",
    "Os seus próprios botões: escolha **{N:Celles de mon HUD}**. Coloque um **{N:Joystick}** e botões na sua cena de HUD e chame os botões de Jump, Run, Action."]]]],

  ["h2", "Como mudo o céu, a hora do dia e a neblina?", "ciel-heure-brouillard"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → **{N:Réglages de la scène 3D}**: a cena muda ao vivo do lado.",
    "**{N:MOMENT DE LA JOURNÉE}**: **{N:Matin}**, **{N:Midi}**, **{N:Soir}**, **{N:Nuit}** ajustam o sol, a luz e o céu de uma vez. Depois mexa em **{N:SOLEIL}** e **{N:LUMIÈRE D'AMBIANCE}** se quiser.",
    "**{N:CIEL}**: **{N:Ciel dégradé}**, **{N:Couleur unie}** ou **{N:Image}** (uma imagem duas vezes mais larga que alta, como uma foto panorâmica).",
    "**{N:BROUILLARD}**: **{N:Épaisseur}** (0 % = nenhuma) e **{N:Couleur du brouillard}**.",
    "Durante o jogo: nó **{N:Ambiance 3D}** (a noite cai quando o herói entra na floresta)."]]]],

  ["h2", "Como coloco um minimapa?", "mini-carte"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → parte **{N:MINI-CARTE}**: **{N:En haut à gauche}** ou **{N:En haut à droite}** (**{N:Aucune}** para tirar).",
    "Durante o jogo, um pequeno mapa redondo visto de cima mostra 25 m em volta do herói: cenário em cinza, inimigos em vermelho, moedas em amarelo, pontos de passagem em azul.",
    "Ele só aparece durante o jogo, não no editor."]]]],

  ["h2", "Como pego moedas em 3D?", "ramasser-3d"],
  ["bloc", [["ol", [
    "**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Pièce à ramasser}**: uma moeda de ouro que gira, dá para passar através dela, com a tag **piece**. Coloque várias (**{N:Copier}** na barra de baixo).",
    "Blueprint: **{N:Quand un objet touche un tag}**: Objeto = o seu herói (por exemplo **{N:Chevalier}**), **{N:Tag (famille d'objets touchée)}** **piece**.",
    "→ **{N:Détruire un objet}**: Objeto **{N:L'objet impliqué (l'objet touché)}** → **{N:Ajouter à une variable}**: variável **score**, 1."]],
   ["tip", "Você cria a variável **score** em **{N:VARIABLES DU JEU}**: veja [Criar e usar uma variável](guide:faire-variable). Para mostrá-la, veja a pergunta sobre o HUD mais abaixo."]]],

  ["h2", "Como faço um inimigo 3D que faz a ronda e ataca?", "ennemi-3d"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Squelette ennemi}**: ele faz a ronda dele, corre até o herói quando o vê e ataca de perto. Ele já tem a tag **ennemi**.",
    "Inspetor, parte **{N:Comportement}**: **{N:Vitesse (mètres par seconde)}**, **{N:Il voit le héros à (mètres, 0 = toujours)}**, **{N:Il attaque à (mètres, 0 = jamais)}**, **{N:Une attaque toutes les (secondes)}**, **{N:Longueur de sa ronde (mètres, 0 = reste à sa place)}**. Ele anda na direção para onde está virado: mude o 2º número (Y) de **{N:Rotation (degrés)}**.",
    "Quando ele ataca, o evento **{N:Quand un ennemi attaque}** começa: ligue-o a **{N:Ajouter à une variable}** (vidas, -1).",
    "Qualquer modelo pode virar inimigo: **{N:Comment il bouge}** → **{N:Ennemi qui poursuit le héros}**, ou **{N:Ennemi qui patrouille (va-et-vient)}** (vai e volta em linha reta, sem perseguir)."]]]],

  ["h2", "Como impeço o herói de cair no vazio (ou deixo ele cair)?", "tomber-dans-le-vide"],
  ["bloc", [["ul", [
    "No começo, uma cena 3D tem um chão invisível em todo lugar: você nunca cai, mesmo sem chão.",
    "Para um jogo com buracos: ⚙ **{N:Scène}** → parte **{N:SOL}** → **{N:Vide autour des sols}**. Um herói que sai do chão cai. **{N:Sol invisible partout}** coloca o chão invisível de volta.",
    "Ele volta para o último **{N:Point de passage}** que tocou (**{N:Ajouter}** → **{N:Formes 3D}** → **{N:Point de passage}**), senão para o lugar onde começou.",
    "A cada queda, o evento **{N:Quand le héros tombe}** começa: ligue-o a **{N:Ajouter à une variable}** (vidas, -1)."]]]],

  ["h2", "Como mostro uma pontuação ou vidas (um HUD) num jogo 3D?", "hud-3d"],
  ["bloc", [["ol", [
    "Painel **{N:RESSOURCES}**, parte **{N:SCÈNES}**: **{N:Nouvelle scène}** → **{N:Scène 2D}**, chame-a de **HUD**. Coloque um texto (**{N:Ajouter}** → **{N:Textes}** → **{N:Texte}**) chamado **score_label**.",
    "Blueprint do HUD: **{N:Quand une variable change}** (variável **score**) → **{N:Modifier un texte}**: Objeto **score_label**, `=score`.",
    "Blueprint da cena 3D: **{N:Au démarrage}** → **{N:Ouvrir un HUD}**: Cena **HUD**.",
    "**{N:Jouer}**: o HUD aparece por cima do 3D, e o texto muda a cada ponto ganho."]],
   ["tip", "Uma barra de vida em cima de um personagem 3D, sem HUD: Inspetor, parte **{N:Vie}**, **{N:Au-dessus de lui (pendant le jeu)}** → **{N:Barre de vie}**."]]],

  ["h2", "Como coloco uma lâmpada, uma tocha ou um holofote?", "lumieres-3d"],
  ["bloc", [["ul", [
    "**{N:Ajouter}** → **{N:Lumières}**: **{N:Lampe}** (luz redonda), **{N:Torche}** (chama), **{N:Projecteur}** (cone de luz). Também em **{N:RESSOURCES}**, aba **{N:Objets}**.",
    "Inspetor, parte **{N:LUMIÈRE}**: **{N:Sorte}**, **{N:Force (%)}**, **{N:Portée (m)}**, **{N:Vacille comme une flamme}**; mais acima, a **{N:Couleur}** dela.",
    "Uma luz aparece melhor à noite: ⚙ **{N:Scène}** → **{N:MOMENT DE LA JOURNÉE}** → **{N:Nuit}**. Um holofote ilumina para baixo: gire-o (**{N:Rotation (degrés)}**, X ou Z). No máximo 8 luzes perto umas das outras.",
    "Durante o jogo: nó **{N:Régler une lumière (3D)}**: **{N:Allumer}**, **{N:Éteindre}**, cor, força, alcance, aos poucos com uma duração."]]]],

  ["h2", "Como mudo o material de um objeto (grama, madeira, metal, água)?", "matiere-3d"],
  ["bloc", [["ul", [
    "Toque numa forma (cubo, bola, chão, rampa, terreno…): Inspetor, parte **{N:MATIÈRE}**: **{N:Couleur unie}**, **{N:Herbe}**, **{N:Pierre}**, **{N:Sable}**, **{N:Bois}**, **{N:Briques}**, **{N:Terre}**, **{N:Neige}**, **{N:Métal}**. **{N:Taille du motif (mètres)}** deixa o desenho maior ou mais apertado.",
    "**{N:Brille (éclaire autour de lui)}**: para uma bola mágica, um cristal, uma lâmpada.",
    "A água é um objeto à parte: **{N:Ajouter}** → **{N:Formes 3D}** → **{N:Eau}** (uma superfície transparente com ondinhas; o herói anda mais devagar dentro dela).",
    "Durante o jogo, ou num modelo importado: nó **{N:Matière d'un objet (3D)}** (brilhante ou fosco, metal, luz própria)."]]]],

  ["h2", "Como coloco uma espada na mão do personagem?", "epee-dans-la-main"],
  ["bloc", [["ol", [
    "Coloque a espada na cena: **{N:Ajouter}** → **{N:Bibliothèque 3D}** → aba **{N:Armes}** (espada, espada grande, escudos), ou um modelo importado. Gire-a no editor do jeito que ela deve ser segurada.",
    "Blueprint: **{N:Au démarrage}** → **{N:Accrocher à une main (3D)}**: Objeto = a espada, **{N:Objet B}** = o personagem (um modelo 3D animado), **{N:Comment}**: **{N:Accrocher}**, **{N:Où}**: **{N:Main droite}**.",
    "A espada acompanha todos os movimentos do personagem. Outros lugares: **{N:Main gauche}**, **{N:Tête}** (um chapéu), **{N:Dos}** (uma mochila), **{N:Pied droit}**, **{N:Pied gauche}**.",
    "Para soltar: o mesmo nó com **{N:Comment}**: **{N:Décrocher}**. Se a mão não for encontrada: escreva o nome do osso em **{N:Nom exact de l'os (facultatif)}**."]]]],

  ["h2", "Como faço uma câmera de cinema (uma cena curta)?", "camera-cinema"],
  ["bloc", [["ul", [
    "Nó **{N:Caméra cinéma (3D)}**: **{N:Objet}** = o que você quer mostrar (uma porta abrindo, um chefão chegando), **{N:Durée (secondes)}**, **{N:Distance (mètres)}**, **{N:Hauteur (mètres)}**. Depois a câmera volta sozinha para o herói.",
    "**{N:Le héros attend}** = sim: o jogador não pode se mexer durante esse tempo. Os nós seguintes começam depois.",
    "Exemplo: o herói toca numa alavanca → **{N:Bouger en douceur (3D)}** (a porta sobe) → **{N:Caméra cinéma (3D)}** na porta.",
    "Vários planos: **{N:Caméra à la place d'un objet (3D)}** (objetos pequenos escondidos servem de câmeras) ou **{N:Caméra libre (3D)}**. **{N:Caméra 3D du héros}** depois devolve a câmera para o herói."]]]],

  ["h2", "Como sei o que tem na frente de um objeto (ou se ele vê o herói)?", "devant-un-objet"],
  ["bloc", [["ul", [
    "**{N:Rayon : qu'y a-t-il devant ? (3D)}**: um raio invisível sai do objeto (**{N:Direction}**: **{N:Devant}**, **{N:Derrière}**, **{N:À gauche}**, **{N:À droite}**, **{N:En haut}**, **{N:En bas}**) até o **{N:Portée (mètres)}**. Saída **{N:Touche quelque chose}**: o objeto atingido vira o objeto envolvido; senão **{N:Rien}**.",
    "**{N:Seulement les objets du tag (vide = tout)}**: os outros objetos são ignorados (uma parede na frente? um tiro de laser?).",
    "**{N:Si l'objet en voit un autre (3D)}**: o objeto vê o **{N:Objet B}**? Perto o bastante, no **{N:Champ de vision (degrés, 360 = tout autour)}** dele, não escondido atrás de uma parede (**{N:Les murs cachent la vue}**). Saídas **{N:Le voit}** / **{N:Ne le voit pas}**.",
    "Coloque-os depois de **{N:À chaque image}** para conferir o tempo todo (um guarda que dá o alarme). Todos os objetos em volta: **{N:Pour chaque objet proche (3D)}**."]]]],

  ["h2", "Como faço um jogo de carro em 3D?", "jeu-de-voiture"],
  ["bloc", [["ul", [
    "O jeito mais fácil: **{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Voiture}**. Ele vira o herói se ainda não tiver um: joystick para cima = acelerar, para baixo = frear e depois dar ré, esquerda / direita = virar. A câmera vai para trás dele.",
    "Inspetor: **{N:Vitesse maxi (mètres par seconde)}** e **{N:Maniabilité (%)}**. O seu próprio modelo de carro: **{N:Comment il bouge}** → **{N:Véhicule (voiture, kart… conduit au joystick)}**.",
    "Coloque um **{N:Terrain}** com morros, algumas **{N:Caisse qui tombe}** e **{N:Ballon qui rebondit}**: o carro empurra eles.",
    "Exemplos para abrir: tela inicial → **{N:Exemples de jeux}** → **{N:Slalom en voiture}**, **{N:Course dans les collines}**.",
    "Para dirigir outra coisa (uma bolinha, uma nave): **{N:Déplacer au joystick (3D)}** e **{N:Caméra qui suit un objet (3D)}**, com um **{N:Joystick}** no HUD."]]]],

  ["h2", "Como deixo o meu jogo 3D mais leve num celular pequeno?", "jeu-3d-fluide"],
  ["bloc", [["ul", [
    "⚙ **{N:Scène}** → **{N:NIVEAU DE QUALITÉ}**: **{N:Bas}** (o padrão de toda cena 3D nova). E também: **{N:OMBRES}** **{N:Aucune}**, **{N:DISTANCE D'AFFICHAGE}** **{N:Proche}**, **{N:LUMIÈRE}** **{N:Simple (rapide)}**.",
    "Parte **{N:QUALITÉ}**: marque **{N:Limiter à 30 images par seconde}** (mais estável, o celular esquenta menos) e diminua **{N:Finesse de l'image}**.",
    "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Qualité de l'image 3D}**: **{N:Automatique}** baixa a nitidez só se o aparelho do jogador não der conta. **{N:Bouton ⚙ du joueur (scènes 3D)}**: o próprio jogador escolhe **{N:Bas}**, **{N:Moyen}** ou **{N:Haut}**.",
    "Menos objetos e personagens animados, modelos menos detalhados. O medidor **{N:Charge}** do editor 3D diz se a sua cena está pesada demais para o seu aparelho (verde, laranja, vermelho): toque nele para ver conselhos."]]]],

  ["tip", "Não funciona como você esperava? Veja [O meu jogo não funciona](guide:depannage) e [Onde encontrar…?](guide:ou-trouver)."]
 ]
}
