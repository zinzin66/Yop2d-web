# Perguntas sobre as cenas, o HUD e os menus : português do Brasil (mesma forma que T["en"] em questions-scenes.py ; os {N:...} ficam como estão).
T = {
 "titre_page": "Perguntas sobre as cenas, o HUD e os menus do jogo | Yop2D Next",
 "description": "HUD, botões Jogar de novo e Sair, botão voltar, menu de níveis, listas, abas, estrelas, medidores, câmera lenta, vibração: as respostas no Yop2D Next.",
 "h1": "Perguntas sobre as cenas, o HUD e os menus do jogo",
 "carte": ["Cenas, HUD e menus", "HUD, Jogar de novo, Sair, listas, abas, estrelas…"],
 "blocs": [
  ["p", "As telas do seu jogo (menus, níveis, o fim) e os elementos de interface: HUD, botões Jogar de novo e Sair, listas, abas, estrelas, medidores… Os nomes em **negrito** são os que você vê no Yop2D Next."],
  ["tip", "Uma palavra que você não entende? Veja [As palavras do Yop2D](guide:glossaire)."],

  ["h2", "O que é um HUD?", "c-est-quoi-hud"],
  ["bloc", [["ul", [
   "Um **HUD** é uma **cena colocada por cima do jogo**, como um vidro: pontuação, vidas, botão de pausa, joystick… Ele tem o seu próprio **{N:Blueprint}**.",
   "Ele não se mexe com a câmera, continua aberto quando você muda de cena e funciona até com o jogo pausado. Ele também funciona por cima de uma cena 3D.",
   "Para fazer um: **{N:Nouvelle scène}** → **{N:Scène 2D}**, chame de **HUD**. No Blueprint da cena do jogo: **{N:Au démarrage}** → **{N:Ouvrir un HUD}** (Cena **HUD**). **{N:Fermer le HUD}** fecha o HUD.",
   "Um HUD por vez: abrir outro fecha o primeiro. Exemplo completo: [Um menu de pausa](guide:faire-pause)."]]]],

  ["h2", "Como faço um botão “Jogar de novo”?", "bouton-rejouer"],
  ["bloc", [["ul", [
   "Coloque um botão (**{N:Ajouter}** → **{N:Interactifs}** → **{N:Bouton avec texte}**) chamado **de_novo**. Blueprint: **{N:Au clic sur un objet}** (Objeto **de_novo**) → **{N:Modifier une variable}** (Variável **score**, Valor **0**) → **{N:Recommencer la scène}**.",
   "**{N:Recommencer la scène}** coloca os objetos de volta no lugar, mas **não as variáveis do jogo** (pontuação, vidas…): zere elas antes, como acima.",
   "Num menu de pausa, não precisa de **{N:Reprendre le jeu}** antes: **{N:Recommencer la scène}** e **{N:Changer de scène}** tiram a pausa sozinhos e voltam a velocidade do jogo ao normal.",
   "Para jogar de novo desde o primeiro nível: **{N:Changer de scène}** (Cena **Nivel1**) no lugar de **{N:Recommencer la scène}**."]]]],

  ["h2", "Como faço um botão “Sair”?", "bouton-quitter"],
  ["bloc", [["ul", [
   "**{N:Au clic sur un objet}** (Objeto **sair**) → **{N:Quitter le jeu}**. O jogo criado (APK, Google Play) fecha.",
   "Quando você testa com **{N:Jouer}**, ele só para o jogo, como o botão **■**: o Yop2D continua aberto.",
   "Em um **jogo web**, uma página não consegue se fechar sozinha: o jogo recomeça do início. Lá não precisa de botão Sair."]]]],

  ["h2", "Como reajo ao botão voltar do celular?", "bouton-retour-telephone"],
  ["bloc", [["ul", [
   "Se você não fizer nada: o botão voltar **para o jogo** (o jogo criado fecha).",
   "Para escolher o que acontece: o evento **{N:Bouton retour pressé}**, no Blueprint da cena ou do HUD. Exemplo: **{N:Bouton retour pressé}** → **{N:Mettre le jeu en pause}**, depois mostre o seu menu de pausa ([Um menu de pausa](guide:faire-pause)).",
   "Assim que esse evento existe, o botão voltar **não fecha mais** o jogo: coloque um botão **{N:Quitter le jeu}** no seu menu.",
   "Se uma janela da história (histórico, salvamentos…) estiver aberta, ela fecha primeiro. Em um jogo web, a tecla **Esc** do teclado faz a mesma coisa."]]]],

  ["h2", "Como faço um menu de níveis (com níveis para desbloquear)?", "menu-niveaux"],
  ["bloc", [["ol", [
   "Uma cena por nível: **Nivel1**, **Nivel2**, **Nivel3**. Crie uma variável do jogo **nivel_max** que vale **1** no começo ([Criar uma variável](guide:faire-variable)).",
   "Na cena do menu: **{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Liste qui défile}**, chamada **menu**. **{N:Réglages et style…}** → **{N:Les choix (un par ligne)}**: Nivel1, Nivel2, Nivel3 (os nomes exatos das cenas).",
   "Blueprint do menu: **{N:Au démarrage}** → **{N:Charger les variables depuis un fichier}**.",
   "**{N:Quand un élément d'interface change}** (Objeto **menu**) → **{N:Si une variable…}** (Variável **nivel_max**, Comparação **é maior que**, Valor `=menu.progression`) → Verdadeiro: **{N:Aller à la scène (par son nom)}** (Nome da cena `=menu.texte`). Falso: **{N:Afficher une fenêtre d'alerte}** (“Ainda não desbloqueado!”).",
   "No fim do nível 1: **{N:Si une variable…}** (**nivel_max** é menor que **2**) → Verdadeiro: **{N:Modifier une variable}** (**nivel_max**, **2**) → **{N:Sauvegarder les variables dans un fichier}**. A mesma coisa com **3** no fim do nível 2."]]]],
  ["tip", "`=menu.progression` é o número da linha tocada (0 para a primeira), `=menu.texte` é o texto dela. Veja também [Guardar a pontuação depois de fechar o jogo](guide:faire-sauvegarde)."],

  ["h2", "Como faço as estrelas de fim de nível (★★★)?", "etoiles-fin-niveau"],
  ["bloc", [["ol", [
   "Na cena do fim: **{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Étoiles}**, chamado **estrelas**.",
   "**{N:Réglages et style…}**: **{N:Nombre d'étoiles}** **3**, **{N:Étoiles allumées au départ}** **0**, e desmarque **{N:Le joueur peut toucher les étoiles (pour noter)}**.",
   "Blueprint: **{N:Au démarrage}** → **{N:Définir la progression}** (Objeto **estrelas**, Novo progresso `=score / 10`).",
   "Aqui, 10 pontos = 1 estrela, 30 pontos = 3 estrelas (nunca mais que o número de estrelas). Mude o 10 para o seu jogo."]]]],

  ["h2", "Como faço uma lista que abre (dificuldade, idioma)?", "liste-deroulante"],
  ["bloc", [["ul", [
   "**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Liste de choix}**. No jogo, o jogador toca nela: a lista abre grande e ele escolhe uma opção.",
   "**{N:Réglages et style…}** → **{N:Les choix (un par ligne)}**: Fácil, Normal, Difícil. **{N:Choix au départ (0 = le 1er, -1 = aucun)}**: a opção mostrada no começo.",
   "O mais simples: **{N:Variable qui reçoit la valeur (facultatif)}** → **{N:Nouvelle variable…}** (por exemplo **mode**). Ela recebe o texto escolhido. Para reagir: **{N:Selon la valeur}** (Valor a testar `=mode`, Caso 1 **Fácil**, Caso 2 **Normal**, Caso 3 **Difícil**).",
   "Para o idioma do jogo: opções **fr**, **en**, **es**… e a variável **langue**: as frases escritas em vários idiomas seguem essa escolha ([Escrever um texto em vários idiomas](guide:faire-langues)).",
   "Para mudar a lista durante o jogo: **{N:Changer les choix d'une liste}** (opções separadas por vírgulas)."]]]],

  ["h2", "Como faço abas (Opções / Som / Controles)?", "onglets"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Onglets}**. **{N:Réglages et style…}** → **{N:Les choix (un par ligne)}**: Opções, Som, Controles.",
   "Coloque um **{N:Panneau}** por aba (mesma categoria), chamados **p_opcoes**, **p_som**, **p_controles**.",
   "Coloque os seus botões e textos no painel deles: na lista de objetos do painel da esquerda, faça um toque longo no objeto e depois arraste-o para cima do painel (ele vira filho do painel).",
   "Nos **{N:Réglages et style…}** das abas → **{N:Le panneau de chaque onglet (un nom d'objet par ligne, dans le même ordre)}**: p_opcoes, p_som, p_controles.",
   "No jogo, tocar em uma aba mostra o painel dela e esconde os outros. Não precisa de nenhum nó."]]]],

  ["h2", "Como faço uma caixa de marcar ou uma escolha única?", "case-a-cocher-choix-unique"],
  ["bloc", [["ul", [
   "**{N:Case à cocher}**: sim / não (por exemplo “Música”). **{N:Choix unique}**: várias opções, só uma acesa (Fácil / Normal / Difícil). Os dois ficam em **{N:Ajouter}** → **{N:Éléments d'interface}**.",
   "Em **{N:Réglages et style…}**: **{N:Variable qui reçoit la valeur (facultatif)}**. A caixa de marcar coloca **1** (marcada) ou **0** nela; a escolha única coloca o texto da opção (escrito em **{N:Les choix (un par ligne)}**).",
   "Para reagir: **{N:Si une variable…}** (caixa de marcar: é igual a **1**), **{N:Selon la valeur}** (escolha única), ou o evento **{N:Quand un élément d'interface change}**.",
   "A variável muda quando o jogador toca no elemento: dê a ela o mesmo valor de começo que o elemento. A mesma coisa com um interruptor: [Um interruptor LIGA / DESLIGA](guide:faire-interrupteur)."]]]],

  ["h2", "Como faço um medidor redondo (recarga)?", "jauge-ronde"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Jauge ronde}**, chamado **recarga**. **{N:Réglages et style…}**: **{N:Valeur mini}** **0**, **{N:Valeur maxi}** **100**.",
   "Blueprint: **{N:À chaque image}** → **{N:Ajouter à une variable}** (Variável **charge**, Valor a adicionar **1**) → **{N:Définir la progression}** (Objeto **recarga**, Novo progresso `=charge`).",
   "Na hora de atirar: **{N:Au clic sur un objet}** (o seu botão) → **{N:Si une variable…}** (**charge** é pelo menos **100**) → Verdadeiro: atire e depois **{N:Modifier une variable}** (**charge**, **0**).",
   "O medidor nunca passa do valor máximo dele. Para recarregar mais rápido, adicione **2** no lugar de **1**."]]]],

  ["h2", "Como deixo um botão cinza (ainda não disponível)?", "griser-bouton"],
  ["bloc", [["ul", [
   "O nó **{N:Activer / désactiver un élément}**: Objeto **comprar**, O elemento fica **{N:Désactiver (grisé)}**. **{N:Activer}** deixa ele usável de novo, **{N:L'inverse de maintenant}** inverte.",
   "Exemplo: **{N:Quand une variable change}** (**moedas**) → **{N:Si une variable…}** (**moedas** é menor que **10**) → Verdadeiro: desativar; Falso: ativar.",
   "Cinza desde o começo: **{N:Réglages et style…}** → **{N:Désactivé (grisé, ne réagit pas)}**. Um **{N:Bouton avec texte}** também pode ter uma **{N:Image quand il est désactivé}**.",
   "Cinza, ele não reage mais a nada: sem som, sem vibração, e **{N:Au clic sur un objet}** (como os outros eventos de toque) não começa."]]]],

  ["h2", "Como mostro uma janela de mensagem (alerta)? E para Sim / Não?", "fenetre-alerte"],
  ["bloc", [["ul", [
   "O nó **{N:Afficher une fenêtre d'alerte}**: um título, uma mensagem e **um botão só** (OK no começo, você pode mudar o texto dele).",
   "O jogo fica pausado enquanto a janela aparece (é um ajuste do nó). O resto da corrente começa quando o jogador toca no botão.",
   "Para **Sim / Não**: **{N:Poser un choix}** (duas respostas, um caminho para cada uma), veja [Fazer uma pergunta com 2 respostas](guide:faire-question). Ou a sua própria janela com dois **{N:Bouton avec texte}** em um HUD, como [o menu de pausa](guide:faire-pause)."]]]],

  ["h2", "Como faço o celular vibrar?", "vibrer"],
  ["bloc", [["ul", [
   "O nó **{N:Vibration}**: a duração em milissegundos (**100** = um tremidinho, **1000** = 1 segundo). Exemplo: **{N:Quand un objet touche un tag}** (**heroi**, **inimigo**) → **{N:Vibration}** (**200**).",
   "Para um elemento de interface: **{N:Réglages et style…}** → **{N:Vibration quand on le touche}**.",
   "Em **{N:Menu}** → **{N:Créer le jeu}**, a caixa **{N:Autoriser les vibrations du jeu}** precisa continuar marcada (ela já vem marcada). Um celular sem vibração não faz nada."]]]],

  ["h2", "Como deixo o tempo mais lento (câmera lenta)?", "ralenti"],
  ["bloc", [["ul", [
   "O nó **{N:Vitesse du jeu (ralenti)}**: **0.5** = duas vezes mais lento, **1** = normal, **2** = duas vezes mais rápido.",
   "Exemplo: **{N:Vitesse du jeu (ralenti)}** (**0.3**) → **{N:Attendre}** (**1**) → **{N:Vitesse du jeu (ralenti)}** (**1**).",
   "Volte para **1** depois: a velocidade fica até você mudá-la. **{N:Changer de scène}** e **{N:Recommencer la scène}** também a voltam para **1**.",
   "Para um impacto bem curtinho (um golpe, uma explosão): **{N:Arrêt sur image (impact)}**, por exemplo **0.06** segundo. O jogo volta à velocidade normal sozinho."]]]],

  ["h2", "Como mudo a tela de abertura do jogo?", "ecran-demarrage"],
  ["bloc", [["ul", [
   "**{N:Ajouter}** → **{N:Outils}** → **{N:Écran de démarrage du jeu}**. Ou **{N:Menu}** → **{N:Créer le jeu}** → a parte **{N:Écran de démarrage du jeu}** → **{N:Créer ou modifier…}**.",
   "Você escolhe: **{N:Image}** (fundo, logo), **{N:Titre et texte}**, **{N:Entrée, sortie et filtre}**, **{N:Son et durée}** (música), **{N:Fait avec Yop2D Next (au choix)}**. Tudo é salvo sozinho.",
   "Ela aparece quando o **jogo criado** começa (APK, Google Play, jogo web), antes da primeira cena, mas não com **{N:Jouer}**: para ver, use o botão **▶ {N:Voir}**. **{N:Ne pas en avoir}** tira ela.",
   "Não é a tela de título com um botão Jogar: para essa, veja [Uma tela de título](guide:faire-ecran-titre)."]]]],

  ["tip", "Para ir de uma tela para outra: [Mudar de cena](guide:faire-changer-scene), [Uma transição entre duas cenas](guide:faire-transition), [Passar para o próximo nível](guide:faire-niveau-suivant), [Uma tela de ajustes](guide:faire-reglages), [Um controle deslizante e o valor dele](guide:faire-curseur)."]
 ]
}
