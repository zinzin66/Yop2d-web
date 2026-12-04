# Perguntas sobre inimigos e lutas : português do Brasil (mesma forma que T["en"] em questions-ennemis.py ; os {N:...} ficam como estão).
T = {
 "titre_page": "Perguntas sobre inimigos e lutas | Yop2D Next",
 "description": "Perder uma vida, pular em um inimigo, inimigos que atiram, fogem ou seguem um caminho, mísseis guiados, um chefão, luta, tower defense: respostas no Yop2D Next.",
 "h1": "Perguntas sobre inimigos e lutas",
 "carte": ["Inimigos e lutas", "Perder uma vida, inimigos que atiram, um chefão, luta, tower defense…"],
 "blocs": [
  ["p", "Respostas curtas para as perguntas sobre **inimigos**, **tiros** e **lutas** no Yop2D Next. Os nomes em **negrito** são os que você vê na tela."],
  ["tip", "Uma palavra que você não entende? Veja [As palavras do Yop2D](guide:glossaire)."],
  ["h2", "Como perco uma vida quando um inimigo toca no herói?", "perdre-vie-ennemi"],
  ["bloc", [["ul", [
   "Crie uma variável do jogo **lives** (botão **{N:Nouvelle variable}**, valor inicial 3) e dê a tag **enemy** aos seus inimigos (linha **{N:Tag (famille d'objets)}** no Inspetor).",
   "Nós: **{N:Quand un objet touche un tag}** (Objeto **hero**, Tag **enemy**) → **{N:Ajouter à une variable}** (**lives**, **-1**) → **{N:Clignoter}** (Objeto **hero**, Duração **1500**).",
   "Esse evento só dispara uma vez por toque: o herói perde uma vida, não todas, mesmo se ele ficar grudado no inimigo.",
   "Em 3D, um inimigo que persegue o herói ataca sozinho quando está perto: use o evento **{N:Quand un ennemi attaque}**.",
   "A receita completa, com o texto das vidas e o fim do jogo: [Como ter 3 vidas?](guide:faire-vies)."]]]],
  ["h2", "Como mato um inimigo pulando em cima dele?", "sauter-sur-ennemi"],
  ["bloc", [["ol", [
   "O herói tem o comportamento **{N:Personnage de plateforme}**. O inimigo tem a tag **enemy** (por exemplo um inimigo **{N:Patrouille (va-et-vient)}**).",
   "**{N:Quand un objet touche un tag}**: Objeto **hero**, Tag **enemy**, **{N:Côté touché}** = “A parte de baixo do objeto (em cima de algo)”. O evento só dispara quando a parte de baixo do herói toca no inimigo.",
   "Depois: **{N:Détruire un objet}** (Objeto = **{N:L'objet impliqué (l'objet touché)}**, o inimigo esmagado) → **{N:Impulsion (saut)}** (Objeto **hero**, Força **-12**): o herói quica.",
   "Para perder uma vida quando o inimigo toca você pelo lado: mais dois **{N:Quand un objet touche un tag}**, um no lado esquerdo, outro no lado direito. Não “Em qualquer lugar”: senão pular na cabeça dele também custaria uma vida."]]]],
  ["h2", "Como faço um inimigo atirar sozinho?", "ennemi-qui-tire"],
  ["bloc", [["ol", [
   "O modelo do tiro: um objeto pequeno chamado **enemy_shot**, com a tag **enemy_shot**. Coloque-o fora da tela e desmarque **{N:Visible en jeu}**: o Yop2D faz uma cópia dele para cada tiro.",
   "**{N:Au démarrage}** → **{N:Répéter}** (a cada **2** segundos, número de vezes **0** = sem fim).",
   "Saída “A cada vez” → **{N:Tirer un objet}**: Objeto A **enemy**, **{N:Objet B}** **hero**, Nome do modelo **enemy_shot**, **{N:Direction}** “Em direção a um objeto (escolhido em Objeto B)”. O tiro voa na direção do herói.",
   "Quando o tiro toca no herói: **{N:Quand un objet touche un tag}** (**hero**, **enemy_shot**) → **{N:Détruire un objet}** (o objeto envolvido: o tiro) → **{N:Ajouter à une variable}** (**lives**, **-1**).",
   "Vários inimigos? Em **{N:Tirer un objet}**, escolha Objeto A “# enemy”: todos os objetos com essa tag atiram. Mais detalhes: [Como atirar um projétil?](guide:faire-tirer)."]]]],
  ["h2", "Como faço um inimigo que foge?", "ennemi-qui-fuit"],
  ["bloc", [["ul", [
   "**{N:Au démarrage}** → **{N:Fuir un objet}**: Objeto A = quem foge (uma galinha), **{N:Objet B}** = o herói, Velocidade **3**.",
   "Ela se afasta do herói sozinha, sem parar, e para contra as paredes.",
   "Para ela não sair da tela: **{N:Garder dans l'écran}**. Para pará-la (ela foi pega): **{N:Arrêter l'objet}**.",
   "O contrário, um inimigo que corre atrás de você: **{N:Poursuivre un objet}** (veja [Um inimigo que persegue o herói](guide:faire-poursuite))."]]]],
  ["h2", "Como faço um inimigo que acha o caminho em um labirinto?", "ennemi-labyrinthe"],
  ["bloc", [["ul", [
   "**{N:Au démarrage}** → **{N:Aller vers un objet (chemin)}**: Objeto A = o fantasma, **{N:Objet B}** = o herói. Uma vez basta: o caminho é calculado de novo quando o herói se mexe.",
   "Ele acha sozinho o caminho mais curto, casa por casa, e contorna as paredes: os objetos **{N:Sol / mur}** e as **{N:Tuiles solides}** de um cenário de ladrilhos.",
   "A saída “Chegou” dispara quando ele toca no herói. Diagonais = sim: ele também anda na diagonal. Para pará-lo: **{N:Arrêter le chemin}**.",
   "Para ir até um lugar exato (não até um objeto): **{N:Aller à un point (chemin)}**."]]]],
  ["h2", "Como faço um inimigo seguir um caminho?", "ennemi-suit-chemin"],
  ["bloc", [["ol", [
   "Toque em **{N:Ajouter}** → **{N:Outils}** → **{N:Créer un parcours}**. Dê um **{N:Nom du parcours}** (por exemplo **road**).",
   "Com **{N:Poser des points}**, toque na cena ponto por ponto, do começo até o fim. ▶ **{N:Voir passer}** mostra o trajeto. Um ponto com várias saídas é um cruzamento.",
   "No Blueprint: **{N:Au démarrage}** → **{N:Suivre le parcours}** (Objeto = o inimigo, percurso **road**, velocidade **150**). Ele é colocado no começo e depois anda de ponto em ponto.",
   "A saída “Chegou ao fim” dispara no fim do caminho. Para pará-lo antes: **{N:Arrêter le parcours}**. Em 3D: **{N:Suivre un parcours (3D)}**.",
   "Um simples vai e vem basta? Veja [Um inimigo que anda para lá e para cá](guide:faire-patrouille)."]]]],
  ["h2", "Como faço um míssil que segue o alvo?", "missile-guide"],
  ["bloc", [["ul", [
   "O modelo: um objeto escondido chamado **missile**, fora da tela, com a imagem virada para a **direita**. Dê a ele a tag **missile**.",
   "**{N:Lancer un missile guidé (courbe)}**: Objeto A = quem atira, **{N:Objet B}** = o alvo, Nome do modelo **missile**. O míssil sai reto e depois vira aos poucos na direção do alvo: uma curva de verdade.",
   "Virada pequena (2) = curva aberta; virada grande (8) = ele vira bem fechado. No fim do tempo de vida, se não acertou nada, ele explode sozinho.",
   "O míssil não faz nada quando toca: coloque **{N:Quand un objet touche un tag}** (o alvo, tag **missile**) → **{N:Détruire un objet}** (o objeto envolvido) → perder uma vida."]]]],
  ["h2", "Como faço um chefão com barra de vida?", "boss-barre-vie"],
  ["bloc", [["ol", [
   "O chefão se chama **boss**. A barra: **{N:Ajouter}** → **{N:Interface (HUD)}** → **{N:Barre de progression}**, chamada **boss_bar**, com **{N:Valeur maxi}** 20 e **{N:Valeur de départ}** 20.",
   "**{N:Au démarrage}** → **{N:Donner de la vie à l'objet}** (Objeto **boss**, Pontos de vida **20**).",
   "**{N:Quand un objet touche un tag}** (Objeto **boss**, Tag **bullet**) → **{N:Détruire un objet}** (o objeto envolvido: a bala) → **{N:Infliger des dégâts}** (Objeto **boss**, Dano **1**).",
   "Saída “Ainda vivo” → **{N:Définir la progression}** (Objeto **boss_bar**, Novo progresso `=boss.vie`). Saída “Sem vida”: o chefão some → **{N:Changer de scène}** para a sua tela de vitória.",
   "Em 3D é mais curto: no Inspetor do chefão, parte **{N:Vie}**, ajuste **{N:Points de vie (0 = aucun)}** e **{N:Au-dessus de lui (pendant le jeu)}** = **{N:Barre de vie}**. Depois **{N:Enlever des points de vie}** e o evento **{N:Quand un objet n'a plus de vie}**."]]]],
  ["h2", "Como atiro na direção do lugar que eu toco na tela?", "tirer-vers-doigt"],
  ["bloc", [["ul", [
   "**{N:Fin de clic}** → **{N:Tirer un objet}**: Objeto A **hero**, Nome do modelo **bullet**, **{N:Direction}** “Em direção ao dedo (onde a tela é tocada)”.",
   "A bala sai do herói na direção do último lugar tocado. Um dedo em um joystick não conta: você pode andar e mirar ao mesmo tempo.",
   "Funciona em 3D também: o tiro voa reto, na direção do lugar tocado no chão.",
   "O modelo da bala, a velocidade, as outras direções: [Como atirar um projétil?](guide:faire-tirer)."]]]],
  ["h2", "Como faço um jogo de luta (socos, zonas de golpe)?", "jeu-de-combat"],
  ["bloc", [["ol", [
   "O adversário tem a tag **enemy**. **{N:Au démarrage}** → **{N:Donner de la vie à l'objet}** (Objeto **opponent**, Pontos de vida **100**).",
   "Um botão **Soco** (**{N:Bouton avec texte}**): **{N:Au clic sur un objet}** (**Soco**) → **{N:Jouer l'animation}** (o herói, a animação de ataque dele) → **{N:Zone de coup (combat)}** (Objeto **hero**).",
   "Ajustes da zona: Quem é atingido **enemy**, Dano **0** (o próximo nó tira a vida). Coloque “Mostrar a zona no jogo” em Sim para ver o tamanho dela e ajustá-la. A zona aparece na frente do herói, só durante o golpe.",
   "Saída “Atingido” → **{N:Infliger des dégâts}** (Objeto = o objeto envolvido, o adversário atingido; Dano **10**). “Ainda vivo” → **{N:Arrêt sur image (impact)}** e **{N:Jouer un son}**. “Sem vida” → o nocaute: **{N:Changer de scène}**, por exemplo.",
   "O adversário bate de volta? O mesmo nele, iniciado por um **{N:Répéter}**, com Quem é atingido = a tag do herói (e vida dada ao herói)."]]]],
  ["h2", "Como faço um jogo de tower defense?", "tower-defense"],
  ["bloc", [["ol", [
   "O trajeto dos inimigos: **{N:Ajouter}** → **{N:Outils}** → **{N:Créer un parcours}**, chamado **road** (veja “seguir um caminho” acima).",
   "Dois modelos fora da tela, **{N:Visible en jeu}** desmarcado: **enemy** (tag **enemy**) e **bullet** (tag **bullet**).",
   "As ondas: **{N:Au démarrage}** → **{N:Répéter}** (a cada 2 s) → **{N:Faire apparaître une copie sur un objet}** (Objeto A e **{N:Objet B}** = **enemy**) → **{N:Suivre le parcours}** (o objeto envolvido = a cópia, **road**). Saída “Chegou ao fim” → **{N:Ajouter à une variable}** (**lives**, **-1**) → **{N:Détruire un objet}** (o objeto envolvido).",
   "Uma torre: **{N:Au démarrage}** → **{N:Répéter}** (a cada 1 s) → **{N:Choisir une cible}** (Objeto **tower**, tag **enemy**, o mais perto, alcance em pixels **300**) → “Alvo encontrado” → **{N:Tirer un objet}** (Objeto A **tower**, **{N:Objet B}** = o objeto envolvido, modelo **bullet**, direção “Em direção a um objeto”). A torre nunca mira um objeto escondido: o modelo **enemy** fora da tela não é alvo.",
   "A bala acerta: **{N:Quand un objet touche un tag}** (Objeto “# enemy”, Tag **bullet**) → **{N:Détruire un objet}** (o objeto envolvido: a bala) → **{N:Détruire un objet}** (**{N:L'objet de l'événement}**: o inimigo)."]]]],
  ["tip", "Para inimigos que aparecem sozinhos, veja [Inimigos que aparecem](guide:faire-apparitions); para a barra de vida do herói, [Uma barra de vida](guide:faire-barre-vie)."]
 ]
}
