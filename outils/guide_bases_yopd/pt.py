"""Page « Les bases avec les nœuds » (YopD), langue : pt. Mini fiches de quelques nœuds. Mise en forme : voir outils/generer_yopd.py ; recettes et images : recettes.py."""
TITRE = "O básico com os nós"
MENU = "O básico com os nós"
SOUS_TITRE = "Mini fichas: uma imagem, alguns nós, os ajustes. Só isso."
DESCRIPTION = "Mini fichas para começar no YopD: mover um objeto, pular, pontuação, vidas, trocar de cena, tocar um som… Uma imagem dos nós ligados e os seus ajustes."
DEPUIS = "Os nomes **btn1**, **player**, **coin**… são exemplos: use os nomes dos seus objetos."
PIED = "YopD · O básico com os nós"
BLOCS = [
 ('ul', [
  "[Mover um objeto com um botão](#deplacer-bouton)",
  "[Avançar enquanto se pressiona](#tenir)",
  "[Pular com um botão](#sauter)",
  "[Mostrar a pontuação](#afficher-score)",
  "[Pegar uma moeda](#ramasser)",
  "[Perder uma vida](#perdre-vie)",
  "[Recomeçar quando acabam as vidas](#recommencer)",
  "[Fazer algo quando a pontuação é 10](#score-10)",
  "[Trocar de cena](#changer-scene)",
  "[Esconder e mostrar um objeto](#cacher-montrer)",
  "[Tocar um som](#jouer-son)",
  "[Esperar e depois agir](#attendre)",
 ]),

 ('h2', "Mover um objeto com um botão", 'deplacer-bouton'),
 ('p', "A cada toque em **btn1**, **player** avança um metro para a direita."),
 ('img', 'bases/{langue}/deplacer_bouton.png', "{N:Au clic sur un objet} → {N:Déplacer de}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: escolha **btn1**.",
  "**{N:Déplacer de}**: escolha **player**, **{N:X en plus}** = 1, **{N:Y en plus}** = 0.",
 ]),
 ('tip', "Para a esquerda: X = -1. Para cima: X = 0 e Y = 1. As distâncias são em metros: com 10, o objeto logo sairia da tela."),

 ('h2', "Avançar enquanto se pressiona", 'tenir'),
 ('p', "**player** avança enquanto o dedo fica em **btn1** e para quando ele é levantado."),
 ('img', 'bases/{langue}/tenir.png', "{N:Au clic sur un objet} → {N:Avancer} · {N:Fin de clic sur un objet} → {N:Arrêter}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: escolha **btn1**.",
  "**{N:Avancer}**: escolha **player**, 3 m/s.",
  "**{N:Fin de clic sur un objet}**: escolha **btn1**.",
  "**{N:Arrêter}**: escolha **player**.",
 ]),
 ('tip', "São duas pequenas sequências separadas. Para ir para a esquerda, use -3."),

 ('h2', "Pular com um botão", 'sauter'),
 ('p', "A cada toque em **btn1**, **player** pula."),
 ('img', 'bases/{langue}/sauter.png', "{N:Au clic sur un objet} → {N:Sauter}"),
 ('ul', [
  "**Antes**: o comportamento de **player** é **{N:Tombe (gravité)}**, e o do chão é **{N:Solide (ne bouge pas)}**.",
  "**{N:Au clic sur un objet}**: escolha **btn1**.",
  "**{N:Sauter}**: escolha **player**, 2 m.",
 ]),
 ('tip', "Com o [comportamento](guide:comportement) **{N:Personnage de plateforme}**, o botão de pulo já existe: nenhum nó é necessário."),

 ('h2', "Mostrar a pontuação", 'afficher-score'),
 ('p', "Cada toque em **btn1** soma 1 ponto, e o texto na tela se atualiza sozinho."),
 ('img', 'bases/{langue}/afficher_score.png', "{N:Au clic sur un objet} → {N:Ajouter à variable}"),
 ('ul', [
  "**Antes**: crie uma variável **score**, um número inteiro que começa em 0 ([como fazer](guide:variables)).",
  "**{N:Texte}**: coloque um objeto **{N:Texte}** e escreva nele `Score: {score}`. Durante o jogo, `{score}` vira o número. Nenhum nó para isso!",
  "**{N:Au clic sur un objet}**: escolha **btn1**.",
  "**{N:Ajouter à variable}**: escolha **score**, **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "Funciona com todas as suas variáveis, por exemplo `Lives: {lives}`."),

 ('h2', "Pegar uma moeda", 'ramasser'),
 ('p', "Quando **player** toca uma moeda, ela desaparece e a pontuação aumenta 1. Estes 3 nós servem para todas as moedas."),
 ('img', 'bases/{langue}/ramasser.png', "{N:Quand touche un tag} → {N:Détruire} → {N:Ajouter à variable}"),
 ('ul', [
  "**Antes**: nos ajustes de cada moeda, escreva **coin** na caixa **{N:Tag}**. É uma etiqueta comum a vários objetos.",
  "**{N:Quand touche un tag}**: escolha **player**, **{N:Tag}** = **coin**.",
  "**{N:Détruire}**: escolha **{N:L'objet concerné}**. É a moeda que acabou de ser tocada.",
  "**{N:Ajouter à variable}**: escolha **score**, **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "Para adicionar um som, ligue **{N:Jouer un son}** no fim."),

 ('h2', "Perder uma vida", 'perdre-vie'),
 ('p', "Quando **player** toca um inimigo, perde uma vida."),
 ('img', 'bases/{langue}/perdre_vie.png', "{N:Quand touche un tag} → {N:Ajouter à variable}"),
 ('ul', [
  "**Antes**: crie uma variável **lives** que começa em 3 e escreva **enemy** na caixa **{N:Tag}** de cada inimigo.",
  "**{N:Quand touche un tag}**: escolha **player**, **{N:Tag}** = **enemy**.",
  "**{N:Ajouter à variable}**: escolha **lives**, **{N:Combien en plus}** = -1.",
 ]),
 ('tip', "Para ganhar uma vida, faça o mesmo com 1 em vez de -1."),

 ('h2', "Recomeçar quando acabam as vidas", 'recommencer'),
 ('p', "Assim que **lives** chega a 0, o jogo recomeça do início, com todas as vidas."),
 ('img', 'bases/{langue}/recommencer.png', "{N:Variable changée} → {N:Si variable} → {N:Recommencer le jeu}"),
 ('ul', [
  "**{N:Variable changée}**: escolha **lives**.",
  "**{N:Si variable}**: escolha **lives**, **{N:est au plus}**, 0.",
 ]),
 ('tip', "Ligue o último nó à saída **{N:oui}**. Esta ficha combina com “Perder uma vida”."),

 ('h2', "Fazer algo quando a pontuação é 10", 'score-10'),
 ('p', "Assim que **score** chega a 10, aparece uma mensagem."),
 ('img', 'bases/{langue}/score_10.png', "{N:Variable changée} → {N:Si variable} → {N:Petit message}"),
 ('ul', [
  "**{N:Variable changée}**: escolha **score**.",
  "**{N:Si variable}**: escolha **score**, **{N:est égale à}**, 10.",
  "**{N:Petit message}**: **{N:Le texte}** = **Você venceu!**",
 ]),
 ('tip', "Se a pontuação puder passar de 9 para 12, escolha **{N:est au moins}** em vez de **{N:est égale à}**. Ligue o último nó à saída **{N:oui}**."),

 ('h2', "Trocar de cena", 'changer-scene'),
 ('p', "Um toque em **btn1** abre outra cena."),
 ('img', 'bases/{langue}/changer_scene.png', "{N:Au clic sur un objet} → {N:Aller à la scène}"),
 ('ul', [
  "**Antes**: crie a segunda cena.",
  "**{N:Au clic sur un objet}**: escolha **btn1**.",
  "**{N:Aller à la scène}**: escolha **Level 2**.",
 ]),
 ('tip', "Para uma troca mais suave, use o nó **{N:Aller à la scène en fondu}**."),

 ('h2', "Esconder e mostrar um objeto", 'cacher-montrer'),
 ('p', "**btn1** esconde **player**, **btn2** o traz de volta."),
 ('img', 'bases/{langue}/cacher_montrer.png', "{N:Au clic sur un objet} → {N:Cacher} · {N:Au clic sur un objet} → {N:Montrer}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: escolha **btn1**.",
  "**{N:Cacher}**: escolha **player**.",
  "**{N:Au clic sur un objet}**: escolha **btn2**.",
  "**{N:Montrer}**: escolha **player**.",
 ]),
 ('tip', "Com **{N:Détruire}**, o objeto some de vez. Com **{N:Cacher}**, ele pode voltar."),

 ('h2', "Tocar um som", 'jouer-son'),
 ('p', "A cada toque em **btn1**, ouve-se um som."),
 ('img', 'bases/{langue}/jouer_son.png', "{N:Au clic sur un objet} → {N:Jouer un son}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: escolha **btn1**.",
  "**{N:Jouer un son}**: escolha **{N:Pièce}**.",
 ]),
 ('tip', "Os sons que você adicionou ao projeto estão na mesma lista."),

 ('h2', "Esperar e depois agir", 'attendre'),
 ('p', "2 segundos depois do toque em **btn1**, **player** desaparece."),
 ('img', 'bases/{langue}/attendre.png', "{N:Au clic sur un objet} → {N:Attendre} → {N:Cacher}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: escolha **btn1**.",
  "**{N:Attendre}**: 2 s.",
  "**{N:Cacher}**: escolha **player**.",
 ]),
 ('tip', "Durante a espera, o resto do jogo continua."),
]
