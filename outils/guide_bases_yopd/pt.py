"""Page « Les bases avec les nœuds » (YopNext), langue : pt. Mini fiches de quelques nœuds. Mise en forme : voir outils/generer_yopd.py ; recettes et images : recettes.py."""
TITRE = "O básico com os nós"
MENU = "O básico com os nós"
SOUS_TITRE = "Mini fichas: uma imagem, alguns nós, os ajustes. Só isso."
DESCRIPTION = "Mini fichas para começar no YopNext: mover um objeto, pular, pontuação, vidas, trocar de cena, tocar um som… Uma imagem dos nós ligados e os seus ajustes."
DEPUIS = "Os nomes **btn1**, **player**, **coin**… são exemplos: use os nomes dos seus objetos."
PIED = "YopNext · O básico com os nós"
BLOCS = [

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
 ('tip', "No editor, para passar rápido de uma cena para outra: toque no nome da cena, no alto, e depois toque **duas vezes** na cena desejada. Ela abre e a janela se fecha."),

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

 ('h2', "Atirar uma bala", 'tirer'),
 ('p', "A cada toque em **btn1**, **player** atira uma bala para a frente."),
 ('img', 'bases/{langue}/tirer.png', "{N:Au clic sur un objet} → {N:Tirer}"),
 ('ul', [
  "**Antes**: coloque um objeto **bullet** fora da tela. É o modelo: cada tiro faz uma cópia dele.",
  "**{N:Au clic sur un objet}**: escolha **btn1**.",
  "**{N:Tirer}**: escolha **player**, **bullet**, 8 m/s.",
 ]),
 ('tip', "Em **{N:Tirer}**, escolhe-se primeiro quem atira, depois a bala. A bala desaparece sozinha quando sai da tela."),

 ('h2', "Destruir um inimigo com uma bala", 'toucher-ennemi'),
 ('p', "Quando uma bala toca um inimigo, o inimigo desaparece."),
 ('img', 'bases/{langue}/toucher_ennemi.png', "{N:Quand touche un tag} → {N:Détruire}"),
 ('ul', [
  "**Antes**: escreva **enemy** na caixa **{N:Tag}** de cada inimigo.",
  "**{N:Quand touche un tag}**: escolha **bullet**, **{N:Tous ses pareils}**, **{N:Tag}** = **enemy**.",
  "**{N:Détruire}**: escolha **{N:L'objet concerné}**. É o inimigo que acabou de ser atingido.",
 ]),
 ('tip', "Esta ficha combina com “Atirar uma bala”. Para ganhar pontos, ligue **{N:Ajouter à variable}** no fim."),

 ('h2', "Um inimigo que persegue o jogador", 'poursuivre'),
 ('p', "Desde o início do jogo, o inimigo vai até **player** e o segue por toda parte."),
 ('img', 'bases/{langue}/poursuivre.png', "{N:Au démarrage} → {N:Poursuivre}"),
 ('ul', [
  "**{N:Poursuivre}**: escolha **enemy**, **player**, 2 m/s.",
 ]),
 ('tip', "Escolhe-se primeiro quem persegue, depois quem é perseguido. Para dar uma chance ao jogador, deixe o inimigo mais lento que ele."),

 ('h2', "Fazer aparecer inimigos", 'apparaitre'),
 ('p', "A cada 2 segundos, um novo inimigo cai do alto da tela, nunca no mesmo lugar."),
 ('img', 'bases/{langue}/apparaitre.png', "{N:Toutes les} → {N:Créer une copie à} · {N:Nombre au hasard}"),
 ('ul', [
  "**Antes**: coloque um objeto **enemy** fora da tela, com o [comportamento](guide:comportement) **{N:Tombe (gravité)}**. É o modelo.",
  "**{N:Toutes les}**: 2 s.",
  "**{N:Créer une copie à}**: escolha **enemy**, **{N:Y}** = 5.",
  "**{N:Nombre au hasard}**: **{N:De}** = -6, **{N:À}** = 6. Ligue o losango verde dele à caixa **{N:X}**.",
 ]),
 ('tip', "O nó verde dá um número diferente a cada vez. Para os inimigos chegarem sempre no mesmo lugar, retire-o e escreva um número em **{N:X}**."),

 ('h2', "Tocar um objeto para fazê-lo desaparecer", 'toucher-detruire'),
 ('p', "Você toca o balão: ele desaparece e você ganha 1 ponto."),
 ('img', 'bases/{langue}/toucher_detruire.png', "{N:Au clic sur un objet} → {N:Détruire} → {N:Ajouter à variable}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: escolha **balloon**.",
  "**{N:Détruire}**: escolha **balloon**.",
  "**{N:Ajouter à variable}**: escolha **score**, **{N:Combien en plus}** = 1.",
 ]),
 ('tip', "Um objeto pode ser tocado como um botão: não é preciso colocar um botão em cima."),

 ('h2', "Uma chave que abre uma porta", 'cle-porte'),
 ('p', "Quando **player** toca a chave, a chave e a porta desaparecem. A passagem está livre!"),
 ('img', 'bases/{langue}/cle_porte.png', "{N:Quand se touchent} → {N:Détruire} → {N:Détruire}"),
 ('ul', [
  "**Antes**: o comportamento da porta é **{N:Solide (ne bouge pas)}**: ela bloqueia a passagem.",
  "**{N:Quand se touchent}**: escolha **player**, **key**.",
  "**{N:Détruire}**: escolha **key**.",
  "**{N:Détruire}**: escolha **door**.",
 ]),
 ('tip', "Para um som de porta, ligue **{N:Jouer un son}** no fim."),

 ('h2', "Saber quando se entra em uma zona", 'zone'),
 ('p', "Uma zona é um retângulo **invisível durante o jogo**. Ela serve para iniciar algo quando **player** entra, e outra coisa quando ele sai: uma mensagem, uma porta, uma armadilha, a chegada…"),
 ('img', 'bases/{langue}/zone_scene.png', "No editor a zona aparece: é o retângulo verde selecionado."),
 ('img', 'bases/{langue}/zone.png', "{N:Quand se touchent} → {N:Petit message} · {N:Ne se touchent plus} → {N:Petit message}"),
 ('ul', [
  "**Antes**: toque em **{N:+ Ajouter...}** → **{N:Zone}**. Coloque-a onde quiser e puxe as alças para aumentá-la.",
  "**{N:Quand se touchent}**: escolha **player**, **{N:Zone}**.",
  "**{N:Petit message}**: **{N:Le texte}** = **Olá!**",
  "**{N:Ne se touchent plus}**: escolha **player**, **{N:Zone}**.",
  "**{N:Petit message}**: **{N:Le texte}** = **Até logo!**",
 ]),
 ('img', 'bases/{langue}/zone_jeu.png', "Durante o jogo ela é invisível, mas **player** está mesmo dentro: a mensagem aparece. O tracejado, adicionado aqui, mostra onde ela está."),
 ('tip', "No lugar da mensagem, ligue o que quiser: **{N:Détruire}**, **{N:Jouer un son}**, **{N:Aller à la scène}**…"),
 ('tip', "A zona não bloqueia **player**: ele a atravessa. Para fazer uma parede invisível, escolha o [comportamento](guide:comportement) **{N:Solide (ne bouge pas)}**. E deixe a zona reta: se você a girar, ela ainda reage como se estivesse reta."),

 ('h2', "Voltar ao início ao cair", 'tomber'),
 ('p', "Se **player** cair em um buraco, ele volta para onde estava no começo."),
 ('img', 'bases/{langue}/tomber.png', "{N:Tombe dans le vide} → {N:Remettre au départ}"),
 ('ul', [
  "**{N:Tombe dans le vide}**: escolha **player**.",
  "**{N:Remettre au départ}**: escolha **player**.",
 ]),
 ('tip', "Para perder também uma vida, ligue **{N:Ajouter à variable}** no fim, com **lives** e -1."),

 ('h2', "A câmera segue o jogador", 'camera-suit'),
 ('p', "A visão se move com **player**: sua fase pode ser bem maior que a tela."),
 ('img', 'bases/{langue}/camera_suit.png', "{N:Au démarrage} → {N:La caméra suit}"),
 ('ul', [
  "**{N:La caméra suit}**: escolha **player**.",
 ]),
 ('tip', "Coloque um cenário na cena. Sobre um fundo vazio, não dá para ver que a câmera se move."),

 ('h2', "Uma contagem regressiva", 'temps'),
 ('p', "O tempo diminui 1 a cada segundo e para em 0."),
 ('img', 'bases/{langue}/temps.png', "{N:Toutes les} → {N:Si variable} → {N:Ajouter à variable}"),
 ('ul', [
  "**Antes**: crie uma variável **time** que começa em 30 e coloque um objeto **{N:Texte}** em que você escreve `Time: {time}`.",
  "**{N:Toutes les}**: 1 s.",
  "**{N:Si variable}**: escolha **time**, **{N:est plus grande que}**, 0.",
  "**{N:Ajouter à variable}**: escolha **time**, **{N:Combien en plus}** = -1.",
 ]),
 ('tip', "Para fazer algo quando o tempo acabar, use a ficha [Fazer algo quando a pontuação é 10](#score-10), com **time** e 0. Ligue bem o último nó à saída **{N:oui}**."),

 ('h2', "Um número ao acaso", 'hasard'),
 ('p', "Cada toque em **btn1** sorteia um número de 1 a 6, como um dado."),
 ('img', 'bases/{langue}/hasard.png', "{N:Au clic sur un objet} → {N:Tirer au hasard}"),
 ('ul', [
  "**Antes**: crie uma variável **number** e coloque um objeto **{N:Texte}** em que você escreve `{number}`.",
  "**{N:Au clic sur un objet}**: escolha **btn1**.",
  "**{N:Tirer au hasard}**: escolha **number**, **{N:De}** = 1, **{N:À}** = 6.",
 ]),
 ('tip', "Para uma chance em duas, sorteie um número de 1 a 2."),

 ('h2', "Colocar uma música", 'musique'),
 ('p', "A música começa com o jogo e se repete sem parar."),
 ('img', 'bases/{langue}/musique.png', "{N:Au démarrage} → {N:Jouer une musique}"),
 ('ul', [
  "**Antes**: adicione uma música aos **{N:Assets}** do seu projeto, ou crie uma com a [ferramenta Música](guide:musique).",
  "**{N:Jouer une musique}**: escolha **game**.",
 ]),
 ('tip', "A música continua quando se muda de cena. Para parar: **{N:Arrêter la musique}**."),

 ('h2', "Guardar a pontuação ao fechar o jogo", 'garder-partie'),
 ('p', "A pontuação é guardada a cada mudança e volta quando o jogo é aberto de novo."),
 ('img', 'bases/{langue}/garder_partie.png', "{N:Variable changée} → {N:Garder la partie} · {N:Au démarrage} → {N:Reprendre la partie}"),
 ('ul', [
  "**{N:Variable changée}**: escolha **score**.",
 ]),
 ('tip', "Todas as variáveis do jogo são guardadas, não só a pontuação. Para recomeçar do zero: **{N:Effacer la partie gardée}**."),

 ('h2', "Pausar o jogo", 'pause'),
 ('p', "**btn1** para tudo, **btn2** faz o jogo continuar."),
 ('img', 'bases/{langue}/pause.png', "{N:Au clic sur un objet} → {N:Pause du jeu} · {N:Au clic sur un objet} → {N:Pause du jeu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: escolha **btn1**.",
  "**{N:Pause du jeu}**: escolha **{N:Mettre en pause}**.",
  "**{N:Au clic sur un objet}**: escolha **btn2**.",
  "**{N:Pause du jeu}**: escolha **{N:Reprendre}**.",
 ]),
 ('tip', "Os botões ainda funcionam durante a pausa: é assim que se continua."),

 ('h2', "Fazer um personagem falar", 'dialogue'),
 ('p', "Quando **player** toca **friend**, uma frase aparece embaixo na tela."),
 ('img', 'bases/{langue}/dialogue.png', "{N:Quand se touchent} → {N:Dire}"),
 ('ul', [
  "**{N:Quand se touchent}**: escolha **player**, **friend**.",
  "**{N:Dire}**: **{N:Qui parle}** = **friend**, **{N:Le texte}** = **Olá!**",
 ]),
 ('tip', "Toque a frase para fechá-la. O jogo continua por trás: para pará-lo, use também a ficha [Pausar o jogo](#pause)."),

 ('h2', "Trocar a imagem de um objeto", 'changer-image'),
 ('p', "Um toque em **btn1** dá outra imagem a **player**."),
 ('img', 'bases/{langue}/changer_image.png', "{N:Au clic sur un objet} → {N:Changer l'image}"),
 ('ul', [
  "**Antes**: **player** é uma imagem, e uma segunda imagem, **happy**, está nos **{N:Assets}** do seu projeto.",
  "**{N:Au clic sur un objet}**: escolha **btn1**.",
  "**{N:Changer l'image}**: escolha **player**, **{N:Nom de l'image}** = **happy**.",
 ]),
 ('tip', "Escreva o nome da imagem exatamente como nos **{N:Assets}**."),

 ('h2', "Aumentar um objeto", 'grandir'),
 ('p', "Um toque em **btn1** deixa **player** duas vezes maior, em meio segundo."),
 ('img', 'bases/{langue}/grandir.png', "{N:Au clic sur un objet} → {N:Grandir en douceur}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: escolha **btn1**.",
  "**{N:Grandir en douceur}**: escolha **player**, **{N:Taille}** = 2, **{N:Secondes}** = 0.5.",
 ]),
 ('tip', "Para voltar ao tamanho normal: 1. Para diminuir: 0.5."),

 ('h2', "Um objeto que segue o dedo", 'suivre-doigt'),
 ('p', "Enquanto o dedo está na tela, **player** vai até ele."),
 ('img', 'bases/{langue}/suivre_doigt.png', "{N:Au démarrage} → {N:Suivre le doigt}"),
 ('ul', [
  "**{N:Suivre le doigt}**: escolha **player**, 10 m/s.",
 ]),
 ('tip', "Ao levantar o dedo, ele para. Para que não siga mais nada, coloque 0 m/s."),

 ('h2', "Uma plataforma que vai e volta", 'aller-retour'),
 ('p', "Desde o início do jogo, a plataforma avança 3 m, volta e recomeça."),
 ('img', 'bases/{langue}/aller_retour.png', "{N:Au démarrage} → {N:Aller-retour}"),
 ('ul', [
  "**{N:Aller-retour}**: escolha **platform**, 3 m.",
 ]),
 ('tip', "Também funciona para um inimigo que faz a ronda. Para carregar o jogador, use de preferência o [comportamento](guide:comportement) **{N:Plateforme mobile}**: nenhum nó necessário."),

 ('h2', "Guardar a melhor pontuação", 'record'),
 ('p', "Quando a pontuação passa o recorde, o recorde recebe o valor dela."),
 ('img', 'bases/{langue}/record.png', "{N:Variable changée} → {N:Si variable} → {N:Modifier variable} · {N:Valeur de variable}"),
 ('ul', [
  "**Antes**: crie duas variáveis, **score** e **record**, que começam em 0.",
  "**{N:Variable changée}**: escolha **score**.",
  "**{N:Si variable}**: escolha **record**, **{N:est plus petite que}**.",
  "**{N:Modifier variable}**: escolha **record**.",
  "**{N:Valeur de variable}**: escolha **score**. Ligue o losango verde dele às duas caixas, como na imagem.",
 ]),
 ('tip', "Para reencontrar o recorde da próxima vez, use também a ficha [Guardar a pontuação ao fechar o jogo](#garder-partie) com duas mudanças: escolha **record** em vez de **score**, e ligue **{N:Modifier variable}** (**score**, 0) depois de **{N:Reprendre la partie}**, para a pontuação recomeçar em 0."),

 ('h2', "Fazer um objeto girar", 'tourner'),
 ('p', "Desde o início do jogo, a roda gira sem parar."),
 ('img', 'bases/{langue}/tourner.png', "{N:Au démarrage} → {N:Tourner}"),
 ('ul', [
  "**{N:Tourner}**: escolha **wheel**, 90 °/s.",
 ]),
 ('tip', "90 °/s é uma volta em 4 segundos. Com -90, ela gira no outro sentido."),

 ('h2', "Fazer a tela tremer", 'trembler'),
 ('p', "Quando **player** toca um inimigo, a tela treme e ouve-se uma pancada."),
 ('img', 'bases/{langue}/trembler.png', "{N:Quand touche un tag} → {N:Tremblement} → {N:Jouer un son}"),
 ('ul', [
  "**Antes**: escreva **enemy** na caixa **{N:Tag}** de cada inimigo.",
  "**{N:Quand touche un tag}**: escolha **player**, **{N:Tag}** = **enemy**.",
  "**{N:Tremblement}**: 0.4 s.",
  "**{N:Jouer un son}**: escolha **{N:Coup}**.",
 ]),
 ('tip', "Use um tremor curto: menos de meio segundo basta."),

 ('h2', "Estrelas ao pegar algo", 'etoiles'),
 ('p', "A moeda desaparece em uma pequena chuva de estrelas."),
 ('img', 'bases/{langue}/etoiles.png', "{N:Quand touche un tag} → {N:Salve de particules} → {N:Détruire}"),
 ('ul', [
  "**Antes**: escreva **coin** na caixa **{N:Tag}** de cada moeda.",
  "**{N:Quand touche un tag}**: escolha **player**, **{N:Tag}** = **coin**.",
  "**{N:Salve de particules}**: escolha **{N:L'objet concerné}**, **{N:Étoiles}**.",
  "**{N:Détruire}**: escolha **{N:L'objet concerné}**. É a moeda que acabou de ser tocada.",
 ]),
 ('tip', "Coloque **{N:Détruire}** por último. Para os pontos, ligue **{N:Ajouter à variable}** no fim."),

 ('h2', "Ir a um lugar preciso", 'glisser'),
 ('p', "Um toque em **btn1** faz **player** deslizar até um ponto, em 1 segundo."),
 ('img', 'bases/{langue}/glisser.png', "{N:Au clic sur un objet} → {N:Glisser vers un point}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: escolha **btn1**.",
  "**{N:Glisser vers un point}**: escolha **player**, 1 s, **{N:X}** = 4, **{N:Y}** = 1.",
 ]),
 ('tip', "O ponto X = 0, Y = 0 é o meio da cena. Para chegar de uma vez, use **{N:Placer à}**."),

 ('h2', "Pular tocando a tela", 'toucher-ecran'),
 ('p', "Toque em qualquer lugar da tela: **player** pula."),
 ('img', 'bases/{langue}/toucher_ecran.png', "{N:Au toucher de l'écran} → {N:Sauter}"),
 ('ul', [
  "**Antes**: o comportamento de **player** é **{N:Tombe (gravité)}**, o do chão é **{N:Solide (ne bouge pas)}**.",
  "**{N:Sauter}**: escolha **player**, 2 m.",
 ]),
 ('tip', "Prático no celular: não precisa de botão."),

 ('h2', "Mover com um joystick", 'joystick'),
 ('p', "O jogador empurra o joystick e **player** vai nessa direção."),
 ('img', 'bases/{langue}/joystick.png', "{N:Au démarrage} → {N:Bouger au joystick}"),
 ('ul', [
  "**{N:Bouger au joystick}**: escolha **player**, 4 m/s.",
 ]),
 ('tip', "O joystick aparece sozinho na tela durante o jogo. Para ir mais rápido, aumente os m/s."),

 ('h2', "Ficar dentro da tela", 'rester-ecran'),
 ('p', "**player** é parado pelas bordas da tela."),
 ('img', 'bases/{langue}/rester_ecran.png', "{N:Au démarrage} → {N:Garder dans l'écran}"),
 ('ul', [
  "**{N:Garder dans l'écran}**: escolha **player**, **{N:Oui}**.",
 ]),
 ('tip', "Para que ele volte pelo outro lado, use **{N:Traverser l'écran}** no lugar."),

 ('h2', "Colocar um objeto no lugar certo", 'poser'),
 ('p', "Arraste **apple** com o dedo. Se soltar em cima de **basket**, você ganhou."),
 ('img', 'bases/{langue}/poser.png', "{N:Quand on lâche un objet} → {N:Si se touchent} → {N:Petit message}"),
 ('ul', [
  "**Antes**: o comportamento de **apple** é **{N:Glissé au doigt}**, com **{N:Gravité (0 = flotte)}** = 0 e **{N:Freinage}** = 10: ele fica onde é solto.",
  "**{N:Quand on lâche un objet}**: escolha **apple**.",
  "**{N:Si se touchent}**: escolha **apple**, **basket**.",
  "**{N:Petit message}**: **{N:Le texte}** = **Você venceu!**",
 ]),
 ('tip', "Com a saída **{N:non}**, você pode devolver o objeto ao lugar: ligue **{N:Remettre au départ}**."),

 ('h2', "Mudar um texto", 'changer-texte'),
 ('p', "Um toque em **btn1** muda o que está escrito na tela."),
 ('img', 'bases/{langue}/changer_texte.png', "{N:Au clic sur un objet} → {N:Modifier le texte}"),
 ('ul', [
  "**Antes**: adicione um objeto **{N:Texte}** e dê a ele o nome **text**.",
  "**{N:Au clic sur un objet}**: escolha **btn1**.",
  "**{N:Modifier le texte}**: escolha **text**, **{N:Le texte}** = **Olá!**",
 ]),
 ('tip', "Para mostrar uma variável, escreva o nome dela entre chaves, por exemplo `{score}`."),

 ('h2', "Piscar ao ser atingido", 'clignoter'),
 ('p', "Quando **player** toca um inimigo, ele pisca durante 1 segundo."),
 ('img', 'bases/{langue}/clignoter.png', "{N:Quand touche un tag} → {N:Clignoter}"),
 ('ul', [
  "**Antes**: escreva **enemy** na caixa **{N:Tag}** de cada inimigo.",
  "**{N:Quand touche un tag}**: escolha **player**, **{N:Tag}** = **enemy**.",
  "**{N:Clignoter}**: escolha **player**, 1 s.",
 ]),
 ('tip', "Para perder também uma vida, use a ficha [Perder uma vida](#perdre-vie) e ligue **{N:Clignoter}** no fim."),

 ('h2', "Um inimigo que aguenta 3 golpes", 'plusieurs-coups'),
 ('p', "Cada toque no inimigo tira uma vida dele. No terceiro, ele desaparece."),
 ('img', 'bases/{langue}/plusieurs_coups.png', "{N:Au démarrage} → {N:Donner de la vie} · {N:Au clic sur un objet} → {N:Enlever de la vie} · {N:Quand n'a plus de vie} → {N:Détruire}"),
 ('ul', [
  "**{N:Donner de la vie}**: escolha **enemy**, **{N:Points de vie}** = 3.",
  "**{N:Au clic sur un objet}**: escolha **enemy**.",
  "**{N:Enlever de la vie}**: escolha **enemy**, **{N:Combien}** = 1.",
  "**{N:Quand n'a plus de vie}**: escolha **enemy**.",
  "**{N:Détruire}**: escolha **enemy**.",
 ]),
 ('tip', "Com uma bala: comece com **{N:Quand touche un tag}**, como na ficha [Destruir um inimigo com uma bala](#toucher-ennemi), e escolha **{N:L'objet concerné}** em **{N:Enlever de la vie}**."),

 ('h2', "Uma barra de vida", 'barre-vie'),
 ('p', "Uma pequena barra acima de **player** mostra as vidas que restam."),
 ('img', 'bases/{langue}/barre_vie.png', "{N:Au démarrage} → {N:Barre au-dessus} · {N:Variable changée} · {N:Valeur de variable}"),
 ('ul', [
  "**Antes**: crie uma variável **lives**, um número inteiro que começa em 3.",
  "**{N:Barre au-dessus}**: escolha **player**, **{N:Maximum}** = 3.",
  "**{N:Variable changée}**: escolha **lives**.",
  "**{N:Valeur de variable}**: escolha **lives**. Ligue o losango verde dele à caixa **{N:Valeur}**.",
 ]),
 ('tip', "Os dois eventos vão para o mesmo nó: a barra está lá desde o início e muda a cada vida perdida. Para perder uma vida: [Perder uma vida](#perdre-vie)."),

 ('h2', "Não atirar rápido demais", 'tir-delai'),
 ('p', "Mesmo tocando **btn1** muito rápido, sai no máximo uma bala a cada 0,5 segundo."),
 ('img', 'bases/{langue}/tir_delai.png', "{N:Au clic sur un objet} → {N:Pas plus souvent que} → {N:Tirer}"),
 ('ul', [
  "**Antes**: prepare a bala como na ficha [Atirar uma bala](#tirer).",
  "**{N:Au clic sur un objet}**: escolha **btn1**.",
  "**{N:Pas plus souvent que}**: 0.5 s.",
  "**{N:Tirer}**: escolha **player**, **bullet**, 8 m/s.",
 ]),
 ('tip', "Ligue bem **{N:Tirer}** à saída **{N:oui}**. Também funciona para um pulo ou um golpe de espada."),

 ('h2', "Recomeçar quando o tempo acaba", 'temps-fini'),
 ('p', "Depois de 30 segundos, a cena recomeça."),
 ('img', 'bases/{langue}/temps_fini.png', "{N:Au démarrage} → {N:Compte à rebours} · {N:Fin du compte à rebours} → {N:Recommencer la scène}"),
 ('ul', [
  "**{N:Compte à rebours}**: **{N:Nom}** = **timer**, **{N:Secondes}** = 30.",
  "**{N:Fin du compte à rebours}**: **{N:Nom}** = **timer**.",
 ]),
 ('tip', "Escreva o mesmo nome nos dois nós. Para mostrar os segundos na tela, use de preferência a ficha [Uma contagem regressiva](#temps)."),

 ('h2', "Mudar de cena suavemente", 'fondu'),
 ('p', "Um toque em **btn1**: a tela fica preta, depois a nova cena aparece."),
 ('img', 'bases/{langue}/fondu.png', "{N:Au clic sur un objet} → {N:Aller à la scène en fondu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: escolha **btn1**.",
  "**{N:Aller à la scène en fondu}**: escolha **Level 2**, 0.5 s.",
 ]),
 ('tip', "Para uma passagem mais lenta, coloque 1 s."),

 ('h2', "Desligar e ligar o som", 'couper-son'),
 ('p', "**btn1** desliga todos os sons, **btn2** liga de novo."),
 ('img', 'bases/{langue}/couper_son.png', "{N:Au clic sur un objet} → {N:Volume général} · {N:Au clic sur un objet} → {N:Volume général}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: escolha **btn1**.",
  "**{N:Volume général}**: escolha **{N:Tout}**, 0 %.",
  "**{N:Au clic sur un objet}**: escolha **btn2**.",
  "**{N:Volume général}**: escolha **{N:Tout}**, 100 %.",
 ]),
 ('tip', "Para desligar só a música, escolha **{N:Musique}** em vez de **{N:Tout}**."),

 ('h2', "Um botão para sair", 'quitter'),
 ('p', "Um toque em **btn1** fecha o jogo."),
 ('img', 'bases/{langue}/quitter.png', "{N:Au clic sur un objet} → {N:Quitter le jeu}"),
 ('ul', [
  "**{N:Au clic sur un objet}**: escolha **btn1**.",
 ]),
 ('tip', "No YopNext, o jogo para e você volta ao seu projeto."),
]
