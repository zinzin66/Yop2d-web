# Perguntas sobre a física : português do Brasil (mesma forma que T["en"] em questions-physique.py ; os {N:...} ficam como estão).
T = {
 "titre_page": "Perguntas sobre a física (objetos que caem, rolam, quebram) | Yop2D Next",
 "description": "Corda, corrente, porta que balança, carro, boneco, lançar em arco, explosão, desenhos que caem, gravidade, material, peso, quique: respostas no Yop2D Next.",
 "h1": "Perguntas sobre a física",
 "carte": ["Física", "Corda, porta, carro, lançar, explosão, gravidade, material…"],
 "blocs": [
  ["p", "Respostas curtas para as perguntas sobre a **física realista** no Yop2D Next: objetos que caem, rolam, quicam e ficam presos uns aos outros. Os nomes em **negrito** são os que você vê na tela."],
  ["tip", "Quase tudo aqui precisa do comportamento **{N:Physique réaliste}** (botão **{N:⚙ Comportement de l'objet}** no Inspetor). Para escolher o comportamento certo: [Qual comportamento escolher?](guide:faire-choisir-comportement)."],
  ["h2", "Como faço uma corda ou uma corrente?", "corde-chaine"],
  ["bloc", [["ol", [
   "O objeto pendurado (uma lanterna, uma caixa): **{N:Physique réaliste}**, tipo **{N:Normal (tombe, est poussé)}**. O gancho: um objeto pequeno lá em cima; ele pode ficar sem física, não vai se mexer.",
   "**{N:Au démarrage}** → **{N:Relier deux objets}**: Objeto A = a lanterna, **{N:Objet B}** = o gancho, **{N:Sorte de liaison}** “Corda”, e “Mostrar a corda” em Sim para vê-la.",
   "“O dedo pode cortar” em Sim: o jogador corta a corda passando o dedo por cima dela, e o evento **{N:Quand une corde est coupée}** dispara. Para cortar com um nó: **{N:Couper une liaison}**.",
   "Uma corrente que dobra: vários elos **{N:Physique réaliste}**, cada um ligado ao anterior por uma ligação “Dobradiça”.",
   "Em 3D: **{N:Attacher deux objets (3D)}**, com **{N:Rotule (pendule, chaîne)}**."]]]],
  ["h2", "Como faço uma porta que balança ou uma ponte levadiça?", "porte-pont-levis"],
  ["bloc", [["ol", [
   "A porta (ou a tábua da ponte): **{N:Physique réaliste}**, tipo **{N:Normal (tombe, est poussé)}**.",
   "**{N:Au démarrage}** → **{N:Relier deux objets}**: Objeto A = a porta, **{N:Objet B}** vazio (ela fica presa no cenário), **{N:Sorte de liaison}** “Dobradiça”, ponto do objeto A **Esquerda** (o lado da dobradiça; **Embaixo** para uma ponte levadiça). Dê um nome à ligação, por exemplo **bridge**.",
   "Limite de baixo e Limite de cima, em graus: até onde ela pode girar (por exemplo 0 e 90, um quarto de volta).",
   "Para levantar a ponte: **{N:Régler une liaison}** (ligação **bridge**, Motor: velocidade **45**; **0** para pará-lo). Uma porta vista de cima não pode cair: **{N:Gravité de cet objet}** = **{N:Aucune (flotte)}**.",
   "Em 3D: **{N:Attacher deux objets (3D)}**, com **{N:Charnière verticale (porte)}** ou **{N:Charnière couchée (pont-levis, balançoire)}**. O objeto precisa do comportamento **{N:Objet physique (tombe, roule, rebondit)}**."]]]],
  ["h2", "Como faço um carro ou um boneco de pano?", "voiture-pantin"],
  ["bloc", [["ol", [
   "Toque em **{N:Ajouter}** → **{N:Outils}** → **{N:Créer un corps}** e dê um nome a ele (por exemplo **car**).",
   "Coloque as peças com o botão **＋** (uma imagem ou uma forma) e arrume-as como em um desenho: a carroceria e duas rodas, ou a cabeça, o peito, os braços e as pernas de um boneco de pano.",
   "Escolha **{N:Relier}**, toque em duas peças e depois ajuste a **{N:Sorte de liaison}** à direita. Carro: **{N:Roue}**, com **{N:Moteur}** e a **{N:Vitesse du moteur}** dele. Boneco de pano: uma **{N:Charnière}** em cada cotovelo e em cada joelho.",
   "Toque em **{N:Essayer}** para vê-lo cair e rolar, depois em **{N:Poser dans la scène}**. Durante o jogo, o nó **{N:Poser un corps (pantin, voiture…)}** coloca outro.",
   "Para ligar ou desligar o motor no jogo: **{N:Régler une liaison}**, com o nome escrito na linha **{N:Nom pour les nœuds :}**. O jogador monta o veículo? Nó **{N:Assembler les pièces}**."]]]],
  ["h2", "Como lanço um objeto em arco (como no Angry Birds)?", "lancer-en-cloche"],
  ["bloc", [["ol", [
   "O pássaro e as caixas: **{N:Physique réaliste}**, tipo **{N:Normal (tombe, est poussé)}**. O chão: **{N:Sol / mur}**.",
   "Um botão **Lançar** (**{N:Bouton avec texte}**): **{N:Au clic sur un objet}** (**Lançar**) → **{N:Lancer (angle et vitesse)}** (Objeto **bird**, Ângulo **-45**, Velocidade inicial **1500**).",
   "A gravidade faz o resto: o pássaro voa em curva e derruba as caixas. Ângulo 0 = para a direita, -90 = para cima. Mais velocidade = mais longe.",
   "Para o jogador poder mexer os objetos com o dedo: **{N:Doigt appuyé}** → **{N:Saisir avec le doigt (physique)}**.",
   "Em 3D: **{N:Lancer en cloche (3D)}** faz o objeto cair bem em cima de um alvo."]]]],
  ["h2", "Como faço uma explosão que empurra as caixas?", "explosion-caisses"],
  ["bloc", [["ul", [
   "As caixas têm o comportamento **{N:Physique réaliste}**: só esses objetos são lançados pelo ar.",
   "**{N:Au clic sur un objet}** (**bomb**) → **{N:Explosion (souffle physique)}** (Objeto **bomb**, raio **400**, força **1500**) → **{N:Effet de particules}** (modelo Explosão) → **{N:Détruire un objet}** (**bomb**).",
   "Quanto mais perto do centro está uma caixa, mais forte ela é lançada, e ela começa a girar. O nó não destrói nada: é o **{N:Détruire un objet}** que faz a bomba sumir.",
   "Em 3D: **{N:Souffle d'explosion (3D)}**. A explosão que dá para ver (partículas, tremor): [Como fazer uma explosão?](guide:faire-explosion)."]]]],
  ["h2", "Como desenho uma linha com o dedo que vira um objeto?", "dessin-objet"],
  ["bloc", [["ul", [
   "**{N:Au démarrage}** → **{N:Dessiner au doigt}** (Tinta **2500**). Quando o dedo sai, a linha vira um objeto de física de verdade, que cai e rola.",
   "O ajuste “O desenho…” em “Fica no lugar (fixo)”: a linha vira uma ponte ou uma parede que não se mexe.",
   "Quando uma linha termina: evento **{N:Quand un dessin est terminé}**, Objeto “# dessin” (a tag dos desenhos). O desenho é o objeto envolvido. Se “# dessin” ainda não estiver na lista, toque em **＋ {N:Écrire un tag…}** (a última linha) e escreva **dessin**.",
   "A tinta que sobra (em %) fica na variável **encre**: **{N:À chaque image}** → **{N:Modifier un texte}** `=encre`. Para guardar o lápis: **{N:Dessiner au doigt}** com “Parar de desenhar”."]]]],
  ["h2", "Como ajusto a gravidade da fase inteira (na Lua)?", "gravite-niveau"],
  ["bloc", [["ul", [
   "**{N:Au démarrage}** → **{N:Régler le monde physique}**: Gravidade para baixo **20** % para a Lua (100 = normal, 0 = espaço, negativo = tudo cai para cima). Uma gravidade para a direita faz um vento que sopra o tempo todo.",
   "Vale para os objetos **{N:Physique réaliste}**, e também para os heróis e os objetos que caem de **{N:⚙ Comportement de l'objet}** (**{N:Tombe et rebondit}**, **{N:Personnage de plateforme}**…), que ainda guardam o seu próprio ajuste **{N:Gravité}** (**{N:Légère}**…). O vento (gravidade para a direita) e a precisão só contam para **{N:Physique réaliste}**.",
   "Só um objeto que flutua (um balão): **{N:Gravité de cet objet}** = **{N:Aucune (flotte)}**, nos ajustes de **{N:Physique réaliste}**.",
   "Em 3D: **{N:Gravité (3D)}** (30 % = na Lua). Para o herói de plataforma pular mais alto: [Como mudo a altura do pulo?](guide:faire-hauteur-saut)."]]]],
  ["h2", "Para que servem Material, Peso, Quique e Aderência?", "matiere-poids-rebond"],
  ["bloc", [["ul", [
   "São os ajustes de **{N:Physique réaliste}**, em **{N:⚙ Comportement de l'objet}** → **{N:② SES RÉGLAGES}**.",
   "**{N:Matière}** ajusta tudo de uma vez: **{N:Bois}**, **{N:Pierre}**, **{N:Métal}** (bem pesado), **{N:Caoutchouc}** (quica muito), **{N:Ballon}** (leve e quica), **{N:Glace}** (escorrega), **{N:Plume}** (bem leve, freada pelo ar).",
   "**{N:Poids}**: um objeto pesado empurra os leves e quase não pode ser empurrado. **{N:Rebond}**: de nada até muito (uma bola).",
   "**{N:Accroche au sol}**: **{N:Glisse}** = como no gelo (um disco de hóquei); **{N:Accroche}** = ele para rápido (um pneu). **{N:Freinage de l'air}** freia o objeto no ar.",
   "Para mudá-los durante o jogo: nó **{N:Régler un objet physique}** (em 3D: **{N:Régler un objet physique (3D)}**)."]]]],
  ["h2", "Para que serve “Objeto muito rápido (nunca atravessa uma parede fina)”?", "objet-tres-rapide"],
  ["bloc", [["ul", [
   "Um objeto muito rápido (uma bala, uma flecha) pode pular uma parede fina entre duas imagens do jogo: ele a atravessa.",
   "Marque **{N:Objet très rapide (ne traverse jamais un mur fin)}** nos ajustes de **{N:Physique réaliste}**: o Yop2D confere o caminho inteiro, e a parede o para.",
   "Só marque isso para objetos rápidos: dá um pouco mais de trabalho para o celular. A caixa só existe para o tipo **{N:Normal (tombe, est poussé)}**.",
   "Para todos os objetos de uma vez: **{N:Régler le monde physique}**, Precisão “Alta”."]]]],
  ["tip", "Nada se mexe? Confira o tipo: **{N:Fixe (sol, mur, support)}** nunca se mexe, **{N:Normal (tombe, est poussé)}** cai e pode ser empurrado. Veja também [O meu jogo não funciona](guide:depannage)."]
 ]
}
