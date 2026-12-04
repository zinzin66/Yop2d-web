# Perguntas sobre variáveis, textos e dados : português do Brasil (mesma forma que T["en"] em questions-variables.py ; os {N:...} ficam como estão).
T = {
 "titre_page": "Perguntas sobre variáveis, textos e dados | Yop2D Next",
 "description": "Números aleatórios, inventário, loja, recorde, novo jogo, nome do jogador, fontes, títulos bonitos, diálogos: respostas curtas para o Yop2D Next, uma por uma.",
 "h1": "Perguntas sobre variáveis, textos e dados",
 "carte": ["Variáveis, textos e dados", "Sorteio, inventário, loja, recorde, fontes…"],
 "blocs": [
  ["p", "As perguntas mais comuns sobre variáveis (pontuação, vidas, dinheiro…), textos e salvamentos. Os nomes em **negrito** são os que você vê na tela."],
  ["tip", "Uma palavra que você não entende? Veja [As palavras do Yop2D](guide:glossaire). Para começar: [Criar e usar uma variável](guide:faire-variable)."],

  ["h2", "Como impeço uma variável de passar de um limite?", "variable-limite"],
  ["bloc", [["ul", [
   "Nó **{N:Garder une variable entre deux valeurs}** (categoria **{N:Variables & Inventaire}**): escolha a **{N:Variable}** e depois o **Mínimo** e o **Máximo**. Exemplo: a vida fica entre 0 e 100.",
   "Ele funciona **no momento em que roda**: ligue ele logo depois de cada **{N:Ajouter à une variable}** que muda essa variável.",
   "Para um contador que volta a 0 (um número de cadeado), **{N:Ajouter à une variable}** também tem o ajuste **Voltar a 0 depois de**."]]]],

  ["h2", "Como sorteio um número?", "nombre-hasard"],
  ["bloc", [["ul", [
   "Nó **{N:Nombre aléatoire}**: ele coloca um número sorteado na **{N:Variable}** escolhida. O ajuste **Entre (mín, máx)** contém `random(1, 6)` (um dado): mude os dois números, por exemplo `random(1, 100)`. O primeiro e o último número também podem sair.",
   "Em qualquer fórmula: `=random(1, 6)` (por exemplo em **{N:Modifier une variable}**, ou para uma posição X sorteada).",
   "**{N:Nombre au hasard}** é diferente: é um nó verde (categoria **{N:Valeurs (fils verts)}**) que não guarda nada. Você liga ele ao ajuste de outro nó com o botão 🔗; ele sorteia um número novo a cada vez."]]]],

  ["h2", "Como faço um inventário?", "inventaire"],
  ["bloc", [["ol", [
   "Crie uma variável do jogo (**{N:VARIABLES DU JEU}** → **{N:Nouvelle variable}**), por exemplo **sac**, do tipo **{N:Liste d'inventaire}**.",
   "Quando o herói toca em um objeto: **{N:Quand un objet touche un tag}** → **{N:Ajouter à l'inventaire}** (Objeto **{N:L'objet impliqué (l'objet touché)}**, Variável **sac**). O nome do objeto entra na mochila, uma vez só.",
   "Para verificar: **{N:Si dans l'inventaire}** (saídas **Verdadeiro** / **Falso**). Para tirar: **{N:Retirer de l'inventaire}**.",
   "Para mostrar: **{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Grille d'inventaire}**, depois **{N:Réglages et style…}** → **{N:Ou les choix d'une variable liste (inventaire), lue pendant le jeu}**: escolha **sac**. Cada casa mostra a imagem do projeto que tem o nome do objeto; se não tiver, mostra o nome dele."]]]],
  ["tip", "Esses nós leem o **nome** do objeto escolhido: ele precisa continuar na cena. Depois de pegar o objeto, esconda-o (**{N:Visibilité}**: não) em vez de destruí-lo. Um exemplo completo: [Uma chave que abre uma porta](guide:faire-cle-porte)."],

  ["h2", "Como junto dois objetos (graveto + pano = tocha)?", "combiner-objets"],
  ["bloc", [["ul", [
   "Nó **{N:Combiner deux objets}**: **Objeto A**, **Objeto B** e **Nome do objeto resultante** (por exemplo **torche**). A e B somem; uma cópia da tocha aparece onde A estava.",
   "O objeto resultante precisa existir na cena, senão nada muda: coloque uma tocha e desmarque **{N:Visible en jeu}** no Inspetor. A cópia, essa sim, fica visível.",
   "Para dois objetos **na mochila**: dois **{N:Retirer de l'inventaire}** (graveto, pano) e depois **{N:Ajouter à l'inventaire}** com a tocha escondida."]]]],

  ["h2", "Como faço o jogo reagir quando uma variável muda?", "quand-variable-change"],
  ["bloc", [["ul", [
   "Evento **{N:Quand une variable change}**: escolha a variável. Ele começa a cada mudança, venha de onde vier. Exemplo: quando **vie** muda → **{N:Modifier un texte}** `=vie`, e depois veja se a vida chegou a 0.",
   "Ele não começa quando o jogo inicia, só quando o valor muda.",
   "Ele funciona com as **{N:VARIABLES DU JEU}**, não com as variáveis de um objeto."]]]],

  ["h2", "Como faço uma loja (comprar com moedas)?", "boutique"],
  ["bloc", [["ol", [
   "Uma variável do jogo **pieces** (**{N:Nombre entier}**) e um botão **Comprar** (**{N:Ajouter}** → **{N:Interactifs}** → **{N:Bouton avec texte}**).",
   "**{N:Au clic sur un objet}** (o botão) → **{N:Si une variable…}**: **pieces**, **é pelo menos**, Valor **10** (o preço).",
   "Saída **Verdadeiro** → **{N:Ajouter à une variable}**: **pieces**, **-10** → **{N:Ajouter à l'inventaire}** (a espada, escondida na cena) → **{N:Modifier un texte}** `=pieces`.",
   "Saída **Falso** → **{N:Petit message en bas de l'écran}** para avisar que não tem moedas suficientes."]]]],
  ["tip", "Muitos itens? Coloque os preços em uma tabela: veja [Fazer uma lista de produtos](guide:faire-tableau-produits)."],

  ["h2", "Como uso uma tabela de dados em uma fórmula?", "tableau-formule"],
  ["bloc", [["ul", [
   "Escreva `=tableau(\"Monstres\", \"Orc\", \"Vie\")`: o nome da tabela, depois a linha, depois a coluna, entre aspas. Letras maiúsculas e acentos não importam; se a casa não existir, o resultado é 0.",
   "Funciona em todos os ajustes que aceitam uma fórmula (**{N:Modifier une variable}**, **{N:Modifier un texte}**, **{N:Condition}**…). A linha pode vir de uma variável, sem aspas: `=tableau(\"Monstres\", ligne_tableau, \"Vie\")`.",
   "Para dar todas as colunas a um objeto de uma vez: **{N:Donner les valeurs d'une ligne (tableau)}**. Passo a passo: [Fazer uma lista de produtos](guide:faire-tableau-produits).",
   "Depois, cada coluna é uma variável do objeto: para mudá-la, **{N:Ajouter à une variable}** ou **{N:Modifier une variable}** a oferecem no grupo **{N:Variables des objets (colonnes des tableaux…)}**. Não precisa criar uma variável do jogo com o mesmo nome."]]]],

  ["h2", "Como escrevo os diálogos do meu jogo?", "ecrire-dialogues"],
  ["bloc", [["ol", [
   "**{N:Ajouter}** → **{N:Outils}** → **{N:Textes et dialogues}**, depois **{N:Ouvrir}**.",
   "**{N:Nouvelle phrase}**, depois dê a ela um **{N:Nom de la phrase (pour les nœuds)}**: **intro.bonjour** coloca a frase no grupo **intro**.",
   "Escreva a frase em cada idioma (botão **{N:Langues}** para escolher quais aparecem). **{N:Aperçu dans le jeu}** mostra a caixa de diálogo.",
   "No **{N:Blueprint}**: **{N:Afficher un dialogue}** escreve a frase em um objeto de texto; em **{N:Dire une phrase}**, toque em **{N:Prendre dans les textes du jeu}**."]]]],
  ["tip", "Veja também [Um texto em vários idiomas](guide:faire-langues) e [Fazer um personagem falar](guide:faire-parler)."],

  ["h2", "Como pergunto o nome do jogador?", "demander-prenom"],
  ["bloc", [["ul", [
   "O jeito mais fácil: nó **{N:Demander un texte au joueur (prénom…)}** (Variável **prenom**, do tipo **{N:Texte}**). Abre uma janela com o teclado; os próximos nós começam quando o jogador toca em OK.",
   "Em **{N:Dire une phrase}**, escreva `{prenom}` na frase para mostrar o nome. Em um texto: **{N:Modifier un texte}** `=prenom`.",
   "Ou um campo na sua cena: **{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Champ de texte}**. Em **{N:Réglages et style…}**, escolha a **{N:Variable qui reçoit le texte}** e depois use o evento **{N:Quand le joueur a fini d'écrire}**."]]]],

  ["h2", "Como mudo a fonte de um texto?", "changer-police"],
  ["bloc", [["ul", [
   "Toque no texto e depois, no Inspetor, na linha **{N:Police}**: escolha uma fonte da biblioteca (cada nome é escrito na sua própria fonte). **{N:Police normale}** traz de volta a fonte do começo.",
   "Para um botão ou um elemento de interface: **{N:Réglages et style…}** → **{N:Police}**.",
   "Uma fonte sua (.ttf ou .otf): parte **{N:FICHIERS}** do painel da esquerda → **{N:Importer (tout)}**. Depois ela aparece na lista de fontes.",
   "Durante o jogo: nó **{N:Changer la police du texte}**."]]]],

  ["h2", "Como faço um título bonito?", "joli-titre"],
  ["bloc", [["ul", [
   "**{N:Ajouter}** → **{N:Textes}** → **{N:Titre stylisé}**. No Inspetor, linha **{N:Style}**: escolha um estilo pronto (com a fonte dele) ou **{N:Créer un nouveau style…}**.",
   "O lapisinho ao lado (**{N:Modifier ce style…}**) ajusta o contorno, a sombra, o neon, o relevo, o degradê, a curva…",
   "Todos os estilos do projeto: **{N:Ajouter}** → **{N:Outils}** → **{N:Styles de titres}**."]]]],

  ["h2", "Como mostro uma mensagem curta embaixo da tela?", "petit-message"],
  ["bloc", [["ul", [
   "Nó **{N:Petit message en bas de l'écran}**: escreva a **Mensagem**. Ela fica uns 2 segundos e depois some sozinha.",
   "Comece com **=** para um cálculo: `=\"Score \" + score`.",
   "Para uma mensagem que espera o jogador tocar em OK: **{N:Afficher une fenêtre d'alerte}**. Para um texto que fica na tela: um objeto de texto e **{N:Modifier un texte}**."]]]],

  ["h2", "Como faço um texto que se escreve letra por letra?", "lettre-par-lettre"],
  ["bloc", [["ul", [
   "Nó **{N:Dire une phrase}**: a frase é escrita letra por letra em uma caixa de diálogo. Tocar na tela enquanto ela se escreve mostra a frase inteira; tocar de novo continua.",
   "A velocidade das letras é ajustada em **{N:Ajouter}** → **{N:Outils}** → **{N:Style des dialogues}**.",
   "**{N:Afficher un dialogue}** e **{N:Modifier un texte}** mostram o texto inteiro de uma vez. Veja [Fazer um personagem falar](guide:faire-parler)."]]]],

  ["h2", "Como faço um recorde (melhor pontuação)?", "meilleur-score"],
  ["bloc", [["ol", [
   "Duas variáveis do jogo: **score** e **record** (**{N:Nombre entier}**, 0 no começo).",
   "**{N:Au démarrage}** → **{N:Charger les variables depuis un fichier}**: Nome do salvamento **record**, Variáveis **record**.",
   "No fim da partida → **{N:Si une variable…}**: **score**, **é maior que**, Valor `=record`.",
   "Saída **Verdadeiro** → **{N:Modifier une variable}**: **record**, Valor `=score` → **{N:Sauvegarder les variables dans un fichier}**: Nome do salvamento **record**, Variáveis **record**.",
   "Para mostrar: **{N:Modifier un texte}** `=record`."]]]],
  ["tip", "Não esqueça o **=** em `=score`: sem ele, a variável recebe a palavra “score”. Mais detalhes: [Guardar a pontuação depois de fechar o jogo](guide:faire-sauvegarde)."],

  ["h2", "Como apago o salvamento (Novo jogo)?", "effacer-sauvegarde"],
  ["bloc", [["ul", [
   "Botão **Novo jogo** → **{N:Supprimer une sauvegarde}**: escreva o mesmo **Nome do salvamento** que em **{N:Sauvegarder les variables dans un fichier}** (* apaga todos os salvamentos do jogo, até o recorde).",
   "O arquivo é apagado, mas as variáveis guardam o valor delas durante a partida atual: zere-as com **{N:Modifier une variable}** (pontuação em 0, vidas em 3…).",
   "Botão **Continuar**: **{N:Au démarrage}** → **{N:Si une sauvegarde existe}** → saída **Falso** → **{N:Visibilité}**: não (o botão fica escondido enquanto não houver nada para continuar).",
   "“Salvar estado” ou “em um arquivo”? Veja [Qual a diferença entre…?](guide:differences)."]]]],

  ["tip", "Não achou a sua pergunta? Veja [Onde fica…?](guide:ou-trouver) e [Meu jogo não funciona](guide:depannage)."]
 ]
}
