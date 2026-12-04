# Perguntas sobre o Comportamento do objeto (⚙) : português do Brasil (mesma forma que T["en"] em questions-comportement.py ; os {N:...} ficam como estão).
T = {
 "titre_page": "Perguntas sobre o Comportamento do objeto (⚙) | Yop2D Next",
 "description": "Escada, plataforma atravessável, elevador, objetos para pegar, botões, área de contato, animações, inclinar o celular: a janela ⚙ do Yop2D Next explicada.",
 "h1": "Perguntas sobre o Comportamento do objeto (⚙)",
 "carte": ["Perguntas sobre o Comportamento (⚙)", "Escada, elevador, botões, área de contato…"],
 "blocs": [
  ["p", "A janela **{N:⚙ Comportement de l'objet}** abre pelo Inspetor: toque em um objeto e depois neste botão. Aqui estão as perguntas mais feitas sobre os ajustes dela. Para escolher o comportamento certo, veja [Qual comportamento escolher?](guide:faire-choisir-comportement)."],
  ["tip", "Uma palavra que você não entende? Veja [As palavras do Yop2D](guide:glossaire)."],
  ["h2", "Como faço uma escada?", "echelle"],
  ["bloc", [["ol", [
    "Coloque a escada (uma imagem ou um **{N:Carré}**). Toque nela e depois em **{N:⚙ Comportement de l'objet}**: deixe **{N:Décor}** e marque **{N:Une échelle}**, na parte **{N:③ IL EST AUSSI… (plusieurs choix)}**.",
    "O seu herói precisa ser um **{N:Personnage de plateforme}**, com **{N:Peut grimper aux échelles}** em **{N:oui}** (já vem assim no começo).",
    "No jogo: coloque o herói na frente da escada e empurre o joystick para cima ou para baixo. Com botões: **{N:Bouton haut}** e **{N:Bouton bas}**.",
    "Para soltar a escada: pule, ou empurre o joystick para o lado. A animação **{N:Sur l'échelle}** toca sozinha se o seu personagem tiver uma (um nome com “climb” ou “grimpe”)."]]]],
  ["tip", "Um herói movido por nós (**{N:Commandes}** em **{N:Aucune}**): coloque **{N:Peut grimper aux échelles}** em **{N:oui}**. Quando seus nós o fazem subir a escada, ele se segura e não cai."],
  ["h2", "Como faço uma plataforma que dá para atravessar por baixo?", "traversable-par-dessous"],
  ["bloc", [["ul", [
    "Toque na plataforma → **{N:⚙ Comportement de l'objet}** → **{N:Sol / mur}** e marque **{N:Traversable par dessous}**.",
    "O herói pula através dela por baixo e cai em cima, como em muitos jogos de plataforma.",
    "Esta caixa existe para **{N:Sol / mur}** e para **{N:Ascenseur (va et vient)}**."]]]],
  ["h2", "Como faço um elevador?", "ascenseur"],
  ["bloc", [["ul", [
    "Escolha **{N:Ascenseur (va et vient)}**: a plataforma se mexe sozinha e leva o que está em cima dela. Ela começa do lugar dela na cena.",
    "**{N:Il part vers}**: **{N:Le haut}**, **{N:Le bas}**, **{N:La droite}** ou **{N:La gauche}**. **{N:Distance}**: de **{N:Courte}** até **{N:Très longue}**. Ajuste também **{N:Vitesse}** e **{N:Pause à chaque bout}**.",
    "**{N:Il part}**: **{N:Tout de suite}**, ou **{N:Quand on monte dessus}**.",
    "**{N:Si quelqu'un est écrasé}**: **{N:Le repousse}**, **{N:Recommence la scène}** ou **{N:Retire une vie}** (você precisa de uma variável “vies”).",
    "Passo a passo: [Uma plataforma que se mexe](guide:faire-plateforme-mobile)."]]]],
  ["h2", "Como faço um objeto que dá para pegar?", "ramassable"],
  ["bloc", [["ul", [
    "Dê uma tag ao objeto (por exemplo **piece**) e depois: **{N:Quand un objet touche un tag}** (o seu herói, tag **piece**) → **{N:Détruire un objet}** (**{N:L'objet impliqué (l'objet touché)}**) → **{N:Ajouter à une variable}** (a pontuação, +1).",
    "Para um inventário: **{N:Ajouter à l'inventaire}** (uma variável do tipo **{N:Liste d'inventaire}**), depois destrua o objeto ou esconda-o com **{N:Visibilité}**: o **{N:Si dans l'inventaire}** o encontra nos dois casos.",
    "Exemplos completos: [Mostrar uma pontuação](guide:faire-score), [Uma porta e uma chave](guide:faire-cle-porte)."]]]],
  ["h2", "Como jogo inclinando o celular?", "pencher-telephone"],
  ["bloc", [["ul", [
    "Uma bolinha que rola: **{N:⚙ Comportement de l'objet}** → **{N:Physique réaliste}**, **{N:Type d'objet}** em **{N:Normal (tombe, est poussé)}**, depois marque **{N:Bille : roule quand on penche le téléphone}**. Ela rola sem cair (vista de cima) e quica nos objetos **{N:Sol / mur}**.",
    "Um personagem: **{N:⚙ Comportement de l'objet}** → **{N:Personnage vu de dessus}** ou **{N:Personnage de plateforme}**, depois **{N:Commandes}** em **{N:Incliner}**. Para um personagem de plataforma pular, escolha um **{N:Bouton pour sauter}**.",
    "Para os seus próprios nós: `inclinaison.x` e `inclinaison.y` vão de -1 a 1 (por exemplo **{N:À chaque image}** → **{N:Pousser un objet}** com Adicionar X `=inclinaison.x * 6`). O «zero» é o jeito como o jogador segura o celular quando o jogo começa. **{N:Remettre l'inclinaison à zéro}** refaz isso (por exemplo com um botão «Recentralizar»).",
    "Você precisa de um celular ou tablet de verdade: teste com **{N:Jouer}**."]]]],
  ["h2", "Como movo o herói com botões em vez do joystick?", "commandes-boutons"],
  ["bloc", [["ol", [
    "Coloque os seus botões: **{N:Ajouter}** → **{N:Interactifs}** → **{N:Bouton d'action}** (ou qualquer imagem). Dê nomes claros: esquerda, direita, pular…",
    "Toque no herói → **{N:⚙ Comportement de l'objet}** → **{N:Commandes}**: **{N:Boutons}**.",
    "Escolha o objeto de cada linha: **{N:Bouton gauche}**, **{N:Bouton droite}**; para um herói visto de cima ou que sobe escadas, também **{N:Bouton haut}** e **{N:Bouton bas}**; para um herói de plataforma, **{N:Bouton pour sauter}**.",
    "No jogo, o herói anda enquanto o dedo fica no botão. Vários dedos ao mesmo tempo funcionam."]]]],
  ["h2", "Para que serve a área de contato (“{N:Où il se cogne}”)?", "zone-contact"],
  ["bloc", [["ul", [
    "É a parte do objeto que bate nas paredes e toca os outros objetos (também para **{N:Quand un objet touche un tag}**).",
    "**{N:Tout l'objet}**: a imagem inteira. **{N:Sur mesure}**: um retângulo que você ajusta, menor que a imagem.",
    "Onde: parte **{N:④ ZONE DE CONTACT}**, linha **{N:Où il se cogne}** → **{N:Sur mesure}**, depois **{N:Largeur de la zone}**, **{N:Hauteur de la zone}**, **{N:Décalage X de la zone}**, **{N:Décalage Y de la zone}**. Você também pode arrastar as alças no objeto.",
    "Útil quando a imagem tem espaço vazio em volta, cabelo ou uma espada: o herói fica preso, ou é atingido de muito longe."]]]],
  ["h2", "Como escolho as animações que tocam sozinhas?", "animations-auto"],
  ["bloc", [["ul", [
    "Para um **{N:Personnage de plateforme}** ou um **{N:Personnage vu de dessus}**: parte **{N:ANIMATIONS JOUÉES TOUTES SEULES}**, linha **{N:Animations automatiques}** em **{N:oui}**.",
    "O Yop2D encontra cada animação pelo nome: “walk” (ou marche), “idle” (repos), “jump” (saut), “climb” (grimpe), “crouch” (accroupi). Vários personagens? Comece com o nome do objeto: “hero_walk”.",
    "Para escolher outra, toque na linha (**{N:Immobile}**, **{N:Marche}**, **{N:En l'air}**, **{N:Sur l'échelle}**, **{N:Bas au sol}**) e depois na animação. **{N:Vitesse des animations}** ajusta a velocidade delas.",
    "Em **{N:non}**, é você quem escolhe com o nó **{N:Jouer l'animation}**. Passo a passo: [Uma animação que segue o movimento](guide:faire-animations)."]]]],
  ["h2", "Para que serve “{N:La vitesse suit une variable (en %)}”?", "vitesse-variable"],
  ["bloc", [["ul", [
    "A velocidade do objeto segue uma variável, em porcentagem: 100 = a velocidade que você ajustou, 50 = metade, 0 = ele para de se mexer, 200 = duas vezes mais rápido.",
    "Onde: embaixo de **{N:Vitesse}**, linha **{N:La vitesse suit une variable (en %)}** → escolha a sua variável. Crie-a antes (por exemplo **energy**, valor inicial 100).",
    "Depois os seus nós mudam a variável: na lama, **{N:Modifier une variable}** energy = 50; com um bônus, 150. Veja [Criar e usar uma variável](guide:faire-variable)."]]]],
  ["h2", "Para que serve “{N:Emporte ce qui est posé dessus}”?", "emporte"],
  ["bloc", [["ul", [
    "Para um **{N:Sol / mur}** que você mesmo move: o herói que está em cima vai junto, em vez de ficar parado e cair.",
    "Onde: **{N:Sol / mur}** e depois marque **{N:Emporte ce qui est posé dessus}**.",
    "Mova esse chão com **{N:Jouer le mouvement (étapes)}** (ferramenta **{N:Créer un mouvement}**) ou **{N:Suivre le parcours}** (ferramenta **{N:Créer un parcours}**).",
    "Mais simples: o **{N:Ascenseur (va et vient)}** se mexe sozinho e já leva o que está em cima dele."]]]],
  ["h2", "Como mudo o comportamento durante o jogo?", "changer-en-jeu"],
  ["bloc", [["ul", [
    "O nó **{N:Changer le comportement}** (categoria **{N:Mouvements & IA}**).",
    "Ele muda **{N:Comment il bouge}** (de **{N:Décor}** até **{N:Glissé avec le doigt}**, e também **{N:Ascenseur (va et vient)}** e **{N:Physique réaliste}**), a **{N:Vitesse}**, a **{N:Hauteur de saut}** e a escada. **{N:(ne pas changer)}** mantém o valor.",
    "Exemplo: o jogador puxa uma alavanca → a caixa passa para **{N:Tombe et rebondit}** e cai.",
    "Ele também muda os **{N:Commandes}** do herói: **{N:Joystick}**, **{N:Boutons}** ou **{N:Aucune}** (aí são os nós que o controlam). Para uma velocidade que muda aos poucos: **{N:La vitesse suit une variable (en %)}** (acima)."]]]],
  ["h2", "Para que servem as direções (4, vista iso, esquerda / direita)?", "directions"],
  ["bloc", [["ul", [
    "É um ajuste do **{N:Personnage vu de dessus}**, linha **{N:Directions}**. O herói sempre anda para todos os lados: essa escolha diz quais **animações** ele usa.",
    "**{N:4 (haut bas gauche droite)}**: uma animação por direção, por exemplo “walk_up”, “walk_down”, “walk_left”, “walk_right” (e “idle_up”…).",
    "**{N:Vue iso}**: para um mapa de ladrilhos em losango. 4 direções na diagonal (“walk_ne”, “walk_nw”, “walk_se”, “walk_sw”) e ele sobe ou desce mais devagar, como em um losango.",
    "**{N:Gauche / droite}**: uma única animação, virada quando ele vai para a esquerda. Passo a passo: [Um jogo visto de cima](guide:faire-vue-dessus)."]]]],
  ["h2", "Como faço um jogo de 2 jogadores com 2 joysticks?", "deux-joysticks"],
  ["bloc", [["ul", [
    "Coloque **2 {N:Joystick}** (um à esquerda, um à direita) e **2 heróis**, por exemplo 2 **{N:Personnage vu de dessus}**.",
    "Toque no 1º joystick → Inspetor → **{N:Objet piloté}**: escolha o 1º herói. Faça o mesmo com o 2º joystick e o 2º herói.",
    "No jogo, cada jogador move o seu herói com o seu joystick. Um herói que nenhum joystick escolheu segue o primeiro joystick livre."]]]],
  ["tip", "Para a velocidade e a altura do pulo, veja [Mudar a altura do pulo](guide:faire-hauteur-saut) e [Onde encontrar…?](guide:ou-trouver). O personagem e os comandos dele: [Perguntas sobre o personagem](guide:questions-personnage)."]
 ]
}
