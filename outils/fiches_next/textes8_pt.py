# Textos do lote 8 do Yop2D Next : português do Brasil (mesma forma que T8["en"] em textes8.py ; os {N:...} ficam como estão).
T8 = {
 "ou-trouver": {
  "titre_page": "Onde fica…? Os botões e menus do Yop2D Next | Yop2D Next",
  "description": "Onde fica o botão Jogar, o Blueprint, o idioma, as ferramentas, os ajustes do jogo, os nós para salvar… Os botões e menus do Yop2D Next, um por um.",
  "h1": "Onde fica…? Os botões do Yop2D",
  "carte": ["Onde fica…?", "O botão Jogar, o idioma, as ferramentas, os ajustes…"],
  "blocs": [
   ["p", "Procurando um botão ou um menu? Aqui está onde fica cada coisa no Yop2D Next. Os nomes em **negrito** são os que você vê na tela."],
   ["tip", "Uma palavra que você não entende? Veja [As palavras do Yop2D](guide:glossaire)."],
   ["h2", "Onde fica o botão para jogar o meu jogo?"],
   ["bloc", [["ul", [
    "No alto do editor da cena, no fim da barra: **{N:Jouer}**, ao lado de **{N:Blueprint}** e **{N:Menu}**. O **{N:Blueprint}** também tem o seu botão **{N:Jouer}**.",
    "Para parar a partida: o botão redondo **■**, no alto à direita da tela.",
    "**{N:Jouer}** inicia a cena **aberta** no editor, para testar. O jogo pronto (APK, jogo web) começa pela **{N:Scène de départ du jeu}**."]]]],
   ["h2", "Onde mudo o idioma do Yop2D?"],
   ["bloc", [["ul", [
    "Na tela inicial, no alto: o botão em forma de **globo** 🌐. O Yop2D existe em 12 idiomas.",
    "Na primeira vez que você abre, o Yop2D sugere o idioma do seu celular.",
    "O idioma do **seu jogo**, para os seus jogadores, é outra coisa: veja [Um texto em vários idiomas](guide:faire-langues)."]]]],
   ["h2", "Onde fica o Blueprint (os nós)?"],
   ["bloc", [["ul", [
    "O botão **{N:Blueprint}** no alto do editor da cena. Cada cena tem o seu próprio Blueprint.",
    "No Blueprint, a lista de nós abre com a **seta no alto à esquerda**. Toque em um nó da lista: ele aparece no meio.",
    "Para voltar à cena: o botão **{N:Scène}**."]]]],
   ["h2", "Como adiciono um objeto na cena?"],
   ["bloc", [["ul", [
    "O botão **{N:Ajouter}** (ícone **+**) no alto do editor.",
    "Escolha uma categoria: **{N:Formes de base}**, **{N:Textes}**, **{N:Interactifs}**, **{N:Interface (HUD)}**, **{N:Éléments d'interface}**, **{N:Effets}**, **{N:Décors}**, **{N:Prefabs}**, **{N:Fichiers}**, **{N:Outils}**. Em uma cena 3D, também tem **{N:Formes 3D}**, **{N:Modèles 3D}** e **{N:Lumières}** (terreno, água, carro, lâmpadas…).",
    "Você também pode escrever uma palavra na busca (botão, joystick, texto…). Toque no objeto e depois em **{N:Ajouter}**.",
    "Os últimos objetos que você adicionou ficam em **{N:Récents}**. Toque em ☆ para colocar um objeto em **{N:Favoris}**."]]]],
   ["h2", "Onde ficam as ferramentas (música, efeitos sonoros, tabelas, animações…)?"],
   ["bloc", [["ul", [
    "O botão **{N:Ajouter}** → categoria **{N:Outils}**: **{N:Animations}**, **{N:Créer une musique}**, **{N:Créer un bruitage}**, **{N:Tableaux de données}**, **{N:Retoucher une image}**, **{N:Découper une planche}**, **{N:Créer un mouvement}**, **{N:Créer un parcours}**, **{N:Créer un corps}**, **{N:Textes et dialogues}**, **{N:Journal}**…",
    "Para importar as suas próprias imagens e sons: a categoria **{N:Fichiers}** (**{N:Importer des images}**, **{N:Sons et musiques}**, **{N:Bibliothèque Yop2D Next}**)."]]]],
   ["h2", "Onde ficam os ajustes do jogo, “Criar o jogo” e “Compartilhar”?"],
   ["bloc", [["ul", [
    "O botão **{N:Menu}** no alto do editor: **{N:Réglages du jeu}** (retrato ou paisagem, ícone, qualidade da imagem…), **{N:Vérifier mon jeu}**, **{N:Journal}**, **{N:Demander à une IA}**, **{N:Créer le jeu}** (APK, Google Play, jogo web), **{N:Partager le projet (.zip)}**, **{N:Mes projets}**."]]]],
   ["h2", "Onde ajusto a velocidade e o pulo do meu personagem?"],
   ["bloc", [["ul", [
    "**Em 2D**: toque no personagem e depois, no Inspetor, no botão **{N:⚙ Comportement de l'objet}**: linhas **{N:Vitesse}** e **{N:Hauteur de saut}**.",
    "**Em 3D**: toque no personagem. No Inspetor, parte **{N:Comportement}**: **{N:Vitesse (mètres par seconde)}** e **{N:Hauteur de saut}**.",
    "Durante o jogo: o nó **{N:Changer le comportement}**. Veja também [Mudar a altura do pulo](guide:faire-hauteur-saut)."]]]],
   ["h2", "Onde ficam os nós para salvar a partida?"],
   ["bloc", [["ul", [
    "Na lista de nós do **{N:Blueprint}**, categoria **{N:Variables & Inventaire}**: **{N:Sauvegarder les variables dans un fichier}**, **{N:Charger les variables depuis un fichier}**, **{N:Si une sauvegarde existe}**, **{N:Supprimer une sauvegarde}**.",
    "Ou escreva “salvar” em **{N:Rechercher un nœud…}**.",
    "Como fazer: [Guardar a pontuação depois de fechar o jogo](guide:faire-sauvegarde)."]]]],
   ["h2", "Onde ficam as variáveis do jogo?"],
   ["bloc", [["ul", [
    "No painel **{N:RESSOURCES}** do editor, parte **{N:VARIABLES DU JEU}**. **{N:Nouvelle variable}** cria uma.",
    "Você também pode criar uma pelos ajustes de um nó (**{N:Ajouter à une variable}**, **{N:Modifier une variable}**…): **{N:Nouvelle variable…}**.",
    "Como fazer: [Criar e usar uma variável](guide:faire-variable)."]]]],
   ["h2", "Onde encontro os meus projetos?"],
   ["bloc", [["ul", [
    "Tela inicial → **{N:Mes projets}**. No editor: **{N:Menu}** → **{N:Mes projets}**.",
    "O seu projeto é salvo **sozinho** a cada mudança. O botão **{N:Enregistrer}** também salva quando você quiser."]]]],
   ["h2", "Onde encontro imagens, sons e músicas prontos?"],
   ["bloc", [["ul", [
    "Tela inicial → **{N:Bibliothèque}**, ou no editor: **{N:Ajouter}** → **{N:Fichiers}** → **{N:Bibliothèque Yop2D Next}**. Você pode usá-los à vontade nos seus jogos."]]]],
   ["h2", "Onde encontro a explicação de um nó?"],
   ["bloc", [["ul", [
    "No **{N:Blueprint}**: botão **{N:Aide}** → **{N:Tous les nœuds expliqués}**.",
    "Na lista de nós, **{N:Rechercher un nœud…}** também procura nas descrições: escreva o que você quer fazer (pular, som, vida…)."]]]],
   ["h2", "Onde ficam os exemplos, os guias e os modelos?"],
   ["bloc", [["ul", [
    "Tela inicial → **{N:Exemples de jeux}**: {N:Des jeux complets à ouvrir et à modifier}.",
    "Tela inicial → **{N:Apprendre}**: {N:Guides pas à pas, aide des nœuds, vidéos}.",
    "Tela inicial → **{N:Comment faire ?}**: {N:Sauter, tirer, ramasser, un menu pause : un petit projet par idée}."]]]],
   ["tip", "Não achou? Veja também as [receitas “Como fazer…?”](comment-faire.html) e [Meu jogo não funciona](guide:depannage)."]]},

 "differences": {
  "titre_page": "Qual a diferença entre…? Os nós que se parecem | Yop2D Next",
  "description": "Ir para a cena ou Cena seguinte? Colisão A/B ou Se o objeto tocar no Tag? Ao Clicar no Objeto ou Objeto Mantido Pressionado? Os nós do Yop2D Next que se parecem, comparados de forma simples.",
  "h1": "Qual a diferença entre…?",
  "carte": ["Qual a diferença entre…?", "Os nós que se parecem, comparados."],
  "blocs": [
   ["p", "Alguns nós se parecem. Aqui está para que serve cada um, para você escolher o certo logo de primeira."],
   ["h2", "Ir para a cena, Ir para a cena (pelo nome) ou Cena seguinte?"],
   ["bloc", [["ul", [
    "**{N:Changer de scène}**: você escolhe a cena em uma lista. O mais simples, para um botão “Jogar” ou “Menu”.",
    "**{N:Aller à la scène (par son nom)}**: você **escreve** o nome da cena, ou uma fórmula que dá esse nome (por exemplo, um nome guardado em uma variável).",
    "**{N:Scène suivante}** e **{N:Scène précédente}**: a cena logo depois (ou logo antes) na lista de cenas. Prático para encadear fases: coloque-as em ordem.",
    "**{N:Changer de scène avec transition}**: como **{N:Changer de scène}**, com um efeito (círculo, estrela, cortina…).",
    "Esses nós terminam a corrente: o que deve acontecer depois se ajusta em **{N:Au démarrage}** da nova cena."]]]],
   ["h2", "Colisão A/B, Se o objeto tocar no Tag ou Saída de zona?"],
   ["bloc", [["ul", [
    "**{N:Quand un objet en touche un autre}**: dois objetos específicos. Dispara uma vez, quando A começa a tocar em B. Também é o evento para “entrar em uma zona”.",
    "**{N:Quand un objet touche un tag}**: um objeto contra **uma família inteira** de objetos (todas as moedas, todos os inimigos). O objeto tocado vira **{N:L'objet impliqué (l'objet touché)}**: o nó seguinte pode agir só nele (destruí-lo, por exemplo). Um ajuste limita o contato a um lado (cima, baixo, esquerda, direita).",
    "**{N:Sortie de zone}**: o contrário: dispara quando A **para** de tocar em B.",
    "O mais usado: **{N:Quand un objet touche un tag}**, para as moedas, os inimigos, os espinhos."]]]],
   ["h2", "Ao Clicar no Objeto, Fim do Clique no Objeto, Objeto Mantido Pressionado ou Dedo pressionado?"],
   ["bloc", [["ul", [
    "**{N:Au clic sur un objet}**: assim que o dedo toca no objeto. Para um botão.",
    "**{N:Fin de clic sur un objet}**: quando o dedo é **levantado** em cima do objeto.",
    "**{N:Doigt maintenu sur un objet}**: se repete a cada imagem **enquanto** o dedo continua no objeto. Para um botão que fica pressionado (acelerar, correr).",
    "**{N:Doigt appuyé}** e **{N:Fin de clic}**: a mesma coisa, mas em **qualquer lugar** da tela.",
    "Só o objeto **mais na frente** debaixo do dedo recebe o toque: veja [Meu jogo não funciona](guide:depannage)."]]]],
   ["h2", "Mensagem curta, janela de alerta, Mostrar diálogo ou Dizer uma frase?"],
   ["bloc", [["ul", [
    "**{N:Petit message en bas de l'écran}**: alguns segundos embaixo da tela (“+1 vida”). Nada para tocar.",
    "**{N:Afficher une fenêtre d'alerte}**: uma janela com um título, uma mensagem e um botão. O jogo pode pausar; o que vem depois começa quando o jogador toca no botão.",
    "**{N:Afficher un dialogue}**: escreve em um objeto Texto uma frase dos textos do jogo, no idioma do jogador.",
    "**{N:Dire une phrase}**: para as histórias. O personagem fala em uma caixa de diálogo, letra por letra, com a sua emoção; o jogador toca na tela para continuar."]]]],
   ["tip", "Para os detalhes de cada nó: botão **{N:Aide}** do **{N:Blueprint}** → **{N:Tous les nœuds expliqués}**."]]},

 "faire-plusieurs-objets": {
  "titre_page": "Como mover vários objetos de uma vez? | Yop2D Next",
  "description": "No Yop2D Next: escolher vários objetos (um quadro desenhado com o dedo), movê-los juntos, copiá-los, duplicá-los ou ajustar todos de uma vez, em 2D e em 3D.",
  "h1": "Como mover vários objetos de uma vez?",
  "carte": ["Mover vários objetos de uma vez", "Escolher, mover, copiar um grupo de objetos."],
  "etapes": [["Escolher", "Toque em {N:Choisir} no alto do editor."], ["Os objetos", "Desenhe um quadro com o dedo, ou toque nos objetos um por um."], ["Juntos", "Arraste um deles: o grupo todo vai junto. Depois, {N:Terminé}."]],
  "blocs": [
   ["p", "Um muro de 20 blocos, uma floresta, um cenário 3D: em vez de mover um por um, **escolha todos** e mova-os com um só gesto."],
   ["besoin", ["uma cena 2D ou 3D com vários objetos."]],
   ["h2", "Escolher os objetos"],
   ["bloc", [["ol", [
    "Toque em **{N:Choisir}** no alto do editor (ao lado de **{N:Vue}**).",
    "Desenhe um **quadro** com o dedo: todos os objetos dentro dele são escolhidos.",
    "Toque em um objeto para **adicioná-lo** à seleção; toque de novo para **tirá-lo**.",
    "**{N:Tout}**, na barra de baixo, escolhe todos os objetos da cena."]]]],
   ["h2", "Mover e mudar os objetos"],
   ["bloc", [["ul", [
    "Arraste **um** dos objetos escolhidos: **o grupo todo** se move.",
    "Barra de baixo: **{N:Copier}**, **{N:Coller}**, **{N:Dupliquer}**, **{N:Supprimer}**. Em 3D, também tem **{N:Glisser}**, **{N:Hauteur}**, **{N:Tourner}**, **{N:Taille}** e **{N:Au sol}**.",
    "No Inspetor, a parte **{N:Ensemble}** ajusta todos os objetos de uma vez: deslocar, girar, mudar o tamanho, dar a mesma tag ou a mesma cor, esconder ou travar.",
    "Quando terminar: **{N:Terminé}**."]]]],
   ["h2", "Os nós"],
   ["p", "Não precisa de nó: tudo se faz no editor."],
   ["tip", "Para agir em todos esses objetos durante o jogo, dê a eles a **mesma tag** (linha **{N:Tag (famille d'objets)}**) e depois mire essa tag nos nós: veja [Para que serve “Em quê?”](guide:faire-sur-quoi)."]]},

 "faire-variable": {
  "titre_page": "Como criar e usar uma variável? | Yop2D Next",
  "description": "No Yop2D Next, sem código: criar uma variável (pontuação, vidas, dinheiro, nome), mudá-la com os nós, mostrá-la na tela e testá-la.",
  "h1": "Como criar e usar uma variável?",
  "carte": ["Criar e usar uma variável", "Pontuação, vidas, dinheiro: criar, mudar, mostrar."],
  "etapes": [["Criar", "{N:VARIABLES DU JEU} → {N:Nouvelle variable}."], ["Mudar", "{N:Ajouter à une variable} ou {N:Modifier une variable}."], ["Mostrar", "{N:Modifier un texte} com =score."], ["Testar", "{N:Si une variable…}."]],
  "blocs": [
   ["p", "Uma **variável** é uma caixa com um nome que guarda um número ou um texto durante a partida: a pontuação, as vidas, o dinheiro, o nome do jogador."],
   ["besoin", ["um projeto aberto no Yop2D Next."]],
   ["h2", "Passo 1: criar a variável"],
   ["bloc", [["ol", [
    "No painel **{N:RESSOURCES}**, parte **{N:VARIABLES DU JEU}**, toque em **{N:Nouvelle variable}**.",
    "**{N:Nom (sans espace)}**: por exemplo **score**. O nome começa com uma letra, sem espaço nem sinal.",
    "**{N:Type}**: **{N:Nombre entier}** (pontuação, vidas), **{N:Nombre à virgule}** (velocidade, tempo), **{N:Texte}** (um nome), **{N:Oui / Non}** (uma porta aberta ou fechada), **{N:Liste d'inventaire}** (os objetos pegos).",
    "**{N:Valeur de départ}**: por exemplo **0** para a pontuação, **3** para as vidas. Depois, **{N:Valider}**."]]]],
   ["tip", "Você também pode criar a variável na hora de ajustar um nó: **{N:Nouvelle variable…}**, no fim da lista de variáveis."],
   ["h2", "Passo 2: mudar a variável"],
   ["bloc", [["ul", [
    "**{N:Ajouter à une variable}**: soma um número (1 na pontuação) ou tira um (−1 nas vidas).",
    "**{N:Modifier une variable}**: coloca um valor exato (vidas = 3 no começo de uma fase)."]]]],
   ["h2", "Passo 3: mostrar a variável"],
   ["p", "Coloque um objeto de texto e use **{N:Modifier un texte}** com `=score`. O sinal **=** é obrigatório: sem ele, o texto mostra a palavra “score”."],
   ["h2", "Passo 4: testar a variável"],
   ["bloc", [["ul", [
    "**{N:Si une variable…}**: por exemplo, se **vies** (vidas) for menor ou igual a 0 → você perdeu.",
    "**{N:Quand une variable change}**: um evento que dispara assim que a variável muda."]]]],
   ["h2", "Os nós"],
   ["p", "Exemplo: o herói pega uma moeda, a pontuação sobe 1 e aparece na tela."],
   ["chaine", [["ev", "{N:Quand un objet touche un tag}", "Herói · piece"], ["→"], ["n", "{N:Ajouter à une variable}", "score · 1"], ["→"], ["n", "{N:Modifier un texte}", "TextoPontos · =score"]]],
   ["h2", "Experimente"],
   ["p", "Toque em **{N:Jouer}** e pegue moedas: o número sobe."],
   ["tip", "“{N:Recommencer la scène}” **não** volta as variáveis ao valor inicial: coloque “{N:Modifier une variable}” logo antes (veja [Meu jogo não funciona](guide:depannage))."]]},

 "faire-sur-quoi": {
  "titre_page": "Para que serve “Em quê?” nos ajustes de um nó? | Yop2D Next",
  "description": "No Yop2D Next: escolher o objeto em que um nó age. Um objeto pelo nome, o objeto envolvido (o objeto tocado), o objeto do evento ou todos os objetos de uma tag.",
  "h1": "Para que serve “Em quê?” nos ajustes de um nó?",
  "carte": ["Para que serve “Em quê?”", "Escolher o objeto: o nome, o objeto tocado, uma tag."],
  "etapes": [["Abrir", "Toque no quadro do nó no Blueprint."], ["Em quê?", "Linha {N:Objet}: escolha o objeto."], ["Ajustes", "Ajuste o que o nó faz."]],
  "blocs": [
   ["p", "Quando você toca no quadro de um nó no **{N:Blueprint}**, abre uma janela em duas partes: **{N:①  Sur quoi ?}** (o objeto em que o nó age) e **{N:②  Réglages}** (o que o nó faz: velocidade, duração, texto…). Se o nó não age em nenhum objeto (por exemplo **{N:Attendre}**), só tem os ajustes."],
   ["h2", "As opções da linha “Objeto”"],
   ["bloc", [["ul", [
    "**Um objeto pelo nome**: o nó age nesse objeto, e só nele.",
    "**{N:L'objet impliqué (l'objet touché)}**: o objeto que o evento acabou de tocar, ou que o jogador acabou de tocar com o dedo. Exemplo: a moeda que o herói pega, o inimigo atingido por um tiro.",
    "**{N:L'objet de l'événement}**: o objeto escolhido no próprio evento. Em **{N:Quand un objet touche un tag}**, é o que toca (muitas vezes o herói).",
    "**{N:L'objet sélectionné (unité choisie)}**: em um jogo por turnos, a unidade que o jogador escolheu.",
    "**{N:Tags (tous les objets de ce tag)}**: “# ennemi” = o nó age em **todos** os objetos que têm essa tag.",
    "Os objetos de **outras cenas** (o HUD, por exemplo) ficam mais abaixo, por cena."]]]],
   ["p", "Em um **evento**, a lista só mostra nomes e tags: o objeto envolvido ainda não existe."],
   ["h2", "Os nós"],
   ["p", "Exemplo: um só nó para **todas** as moedas. Graças ao objeto envolvido, só a moeda tocada desaparece."],
   ["chaine", [["ev", "{N:Quand un objet touche un tag}", "Herói · piece"], ["→"], ["n", "{N:Détruire un objet}", "{N:L'objet impliqué (l'objet touché)}"], ["→"], ["n", "{N:Ajouter à une variable}", "score · 1"]]],
   ["p", "Alguns nós têm uma segunda linha, **{N:Objet B}**: por exemplo, o modelo a copiar ou o alvo a mirar."],
   ["h2", "Experimente"],
   ["p", "Coloque várias moedas com a tag **piece**, toque em **{N:Jouer}** e pegue as moedas: cada uma desaparece na sua vez."],
   ["tip", "Uma tag precisa estar escrita exatamente igual em todo lugar (maiúsculas, acentos, espaços): veja [Meu jogo não funciona](guide:depannage)."]]},

 "faire-choisir-comportement": {
  "titre_page": "Qual comportamento escolher para o meu objeto? | Yop2D Next",
  "description": "No Yop2D Next: Cenário, Chão / parede, Cai e quica, Personagem de plataforma, Patrulha, Personagem visto de cima… os comportamentos do objeto explicados, em 2D e em 3D.",
  "h1": "Qual comportamento escolher para o meu objeto?",
  "carte": ["Qual comportamento escolher?", "Cenário, chão, herói, inimigo, elevador: a escolha certa."],
  "etapes": [["Abrir", "Toque no objeto e depois em {N:⚙ Comportement de l'objet}."], ["Escolher", "Uma só opção em {N:① COMMENT IL BOUGE ? (un seul choix)}."], ["Ajustar", "Velocidade, pulo, controles em {N:② SES RÉGLAGES}."]],
  "blocs": [
   ["p", "O **comportamento** diz como um objeto se move sozinho: uma parede que não se mexe, um herói que anda e pula, um inimigo que vai e volta… Não precisa de nó para isso."],
   ["besoin", ["uma cena 2D com um objeto (o 3D é explicado mais abaixo)."]],
   ["h2", "Abrir a janela"],
   ["p", "Toque no objeto e depois, no Inspetor, no botão **{N:⚙ Comportement de l'objet}**. Parte **{N:① COMMENT IL BOUGE ? (un seul choix)}**:"],
   ["bloc", [["ul", [
    "**{N:Décor}**: {N:Ne bouge pas, ne gêne personne}. Uma nuvem, uma árvore no fundo.",
    "**{N:Sol / mur}**: {N:Ne bouge pas, on marche dessus, on s'y cogne}. O chão, as plataformas, as paredes.",
    "**{N:Tombe et rebondit}**: {N:Caisse, ballon, rocher…}",
    "**{N:Personnage de plateforme}**: {N:Marche, saute, grimpe aux échelles (vu de côté)}. O seu herói, em um jogo de plataforma.",
    "**{N:Patrouille (va-et-vient)}**: {N:Marche tout seul d'un côté puis de l'autre : idéal pour un ennemi}",
    "**{N:Personnage vu de dessus}**: {N:Va dans toutes les directions (aussi en vue iso)}. O herói de um jogo visto de cima.",
    "**{N:Glissé avec le doigt}**: {N:Le joueur le déplace en le touchant}",
    "**{N:Ascenseur (va et vient)}**: {N:Une plateforme qui bouge toute seule et emporte ce qui est posé dessus}",
    "**{N:Physique réaliste}**: {N:Chute, rebonds, poids, empilements : comme dans la vraie vie}"]]]],
   ["h2", "Os ajustes e as caixas extras"],
   ["bloc", [["ul", [
    "**{N:② SES RÉGLAGES}**: dependendo da escolha, **{N:Commandes}** (joystick ou botões), **{N:Vitesse}**, **{N:Hauteur de saut}**…",
    "**{N:③ IL EST AUSSI… (plusieurs choix)}**: **{N:Une échelle}**; para um chão, também **{N:Traversable par dessous}** e **{N:Emporte ce qui est posé dessus}**.",
    "**{N:④ ZONE DE CONTACT}**: a parte do objeto que bate nas coisas (útil se o seu herói fica preso)."]]]],
   ["h2", "Em 3D"],
   ["p", "Toque no objeto. No Inspetor, parte **{N:Comportement}**, linha **{N:Comment il bouge}**: **{N:Décor (solide)}**, **{N:Traversable (pièce à ramasser, zone…)}**, **{N:Personnage à la 3e personne}**, **{N:Ennemi qui patrouille (va-et-vient)}**, **{N:Ennemi qui poursuit le héros}**, **{N:Véhicule (voiture, kart… conduit au joystick)}**, **{N:Objet physique (tombe, roule, rebondit)}**, **{N:Plateforme qui bouge (va-et-vient, ascenseur)}**."],
   ["h2", "Os nós"],
   ["p", "Para mudar o comportamento **durante o jogo** (velocidade, pulo…): o nó **{N:Changer le comportement}**."],
   ["tip", "{N:Les nœuds sont prioritaires : si un nœud déplace l'objet (Déplacer, Pousser, Glisser vers, Impulsion, Modifier x / y), il fait ce que le nœud dit, même si le comportement ou l'ascenseur dit autre chose.}"]]},

 "_dep": [
  ["Meu objeto não reage quando eu toco nele", [
   "Só o objeto **mais na frente** debaixo do dedo recebe o toque. Um texto, uma imagem, uma zona ou um painel colocado por cima fica com o toque: coloque o seu objeto na frente (**{N:Mettre devant}**) ou mova o outro.",
   "Um objeto do **HUD** sempre vem antes dos objetos da cena.",
   "Um objeto escondido (**{N:Visible en jeu}** desmarcado, ou escondido por **{N:Visibilité}**) não recebe o toque.",
   "Em **{N:Au clic sur un objet}**, confira o objeto escolhido: o nome certo, ou a **# tag** certa.",
   "Um dedo em um joystick não conta como um toque."]],
  ["Meu personagem não pula", [
   "Ele precisa ter o comportamento **{N:Personnage de plateforme}** (botão **{N:⚙ Comportement de l'objet}**).",
   "Ele só pula quando está **em cima de um chão**: um objeto **{N:Sol / mur}**, blocos sólidos…",
   "Se **{N:Bouton pour sauter}** estiver escolhido, só esse botão faz ele pular. Se não, ele pula quando você empurra o joystick **para cima**.",
   "Se **{N:Commandes}** estiver em **{N:Aucune}**, são os seus nós que controlam: faça ele pular com **{N:Impulsion (saut)}**.",
   "Em 3D: parte **{N:Comportement}** em **{N:Personnage à la 3e personne}**, e **{N:Hauteur de saut}** maior que 0.",
   "Pulo pequeno demais? Veja [Mudar a altura do pulo](guide:faire-hauteur-saut)."]],
  ["Meu personagem fica preso nas paredes ou nos cantos", [
   "A zona de contato dele deve estar grande demais (cabelo, espada, espaço vazio em volta do desenho).",
   "**{N:⚙ Comportement de l'objet}** → **{N:④ ZONE DE CONTACT}** → **{N:Où il se cogne}**: **{N:Sur mesure}**. Diminua **{N:Largeur de la zone}** e **{N:Hauteur de la zone}** para ficarem do tamanho do corpo.",
   "**{N:Décalage X de la zone}** e **{N:Décalage Y de la zone}** movem a zona (para os pés, por exemplo)."]],
  ["Os ajustes da câmera 3D não mudam nada", [
   "A parte **{N:CAMÉRA DU HÉROS}** (**{N:Derrière le héros}**, **{N:Par ses yeux}**, **{N:Vue de dessus}**) só funciona se a cena tiver um **herói**.",
   "Toque no seu personagem. No Inspetor, parte **{N:Comportement}**: **{N:Personnage à la 3e personne}** (ou **{N:Véhicule (voiture, kart… conduit au joystick)}**).",
   "Sem herói, o jogo usa a vista do editor: arrume a vista e depois **{N:Vue}** → **{N:Utiliser cette vue pour le jeu}**."]],
  ["Um nó não faz nada", [
   "Abra o **{N:Journal}** (**{N:Menu}** → **{N:Journal}**, ou o botão **{N:Journal}** durante a partida): os problemas dos nós ficam escritos lá, com a hora.",
   "No **{N:Blueprint}**, o botão **{N:Vérifier}** procura os erros mais comuns.",
   "Olhe **{N:①  Sur quoi ?}**: o objeto ainda existe? Um objeto renomeado ou apagado não é mais encontrado.",
   "O nó precisa estar ligado, com fios, a um evento (veja “Nada acontece quando eu jogo”, mais acima)."]],
 ],
 "_dep_scene": "**{N:Jouer}**, no editor, inicia a cena **aberta** para testar. O jogo pronto (APK, jogo web) começa pela cena marcada com ★.",
}
