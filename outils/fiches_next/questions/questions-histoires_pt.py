# Perguntas sobre histórias e diálogos : português do Brasil (mesma forma que T["en"] em questions-histoires.py ; os {N:...} ficam como estão).
T = {
 "titre_page": "Perguntas sobre histórias e diálogos | Yop2D Next",
 "description": "Personagens, falas, escolhas, cenários, vários finais, estilo dos balões, mensagens de celular, idiomas, amizade e conquistas: histórias no Yop2D Next.",
 "h1": "Perguntas sobre histórias e diálogos",
 "carte": ["Histórias e diálogos", "Personagens, escolhas, finais, textos, amizade…"],
 "blocs": [
  ["p", "Você quer contar uma história em que o jogador faz escolhas (um “visual novel”)? Aqui estão as respostas para as perguntas mais comuns. Os nomes em **negrito** são os que você vê na tela."],
  ["tip", "Uma palavra que você não entende? Veja [As palavras do Yop2D](guide:glossaire)."],
  ["h2", "Como crio os personagens de uma história?", "creer-personnages"],
  ["bloc", [["ol", [
    "Botão **{N:Ajouter}** → **{N:Outils}** → **{N:Personnages d'histoire}**, depois **{N:Nouveau personnage}**.",
    "Pegue a **Hana**, pronta para usar com as emoções dela, ou toque em **{N:Créer le mien}**: escreva o nome, escolha a cor, a voz (bipezinhos) e o tamanho.",
    "Toque em **{N:Ajouter une émotion}**: uma imagem para cada emoção (feliz, triste, bravo…). A primeira é usada quando nenhuma emoção é escolhida.",
    "Dica: uma imagem “feliz_cligne” (olhos fechados) e uma imagem “feliz_parle” (boca aberta) fazem o personagem piscar e falar."]]]],
  ["h2", "Como faço um personagem dizer uma fala?", "dire-phrase"],
  ["bloc", [["ul", [
    "Nó **{N:Dire une phrase}**: escolha **Quem fala** (um personagem, ou **{N:Narrateur (personne ne parle)}**), a **Emoção** e depois escreva **A frase**.",
    "A frase é escrita letra por letra na caixa de diálogo; o jogador toca na tela para continuar (saída **Depois**). Ajuste **A continuação vem**: a próxima parte também pode vir sozinha depois de alguns segundos.",
    "Escreva `{score}` na frase para mostrar o valor da variável “score”. Passo a passo: [Fazer um personagem falar](guide:faire-parler)."]]]],
  ["h2", "Como dou uma escolha ao jogador?", "poser-choix"],
  ["bloc", [["ul", [
    "Nó **{N:Poser un choix}**: uma pergunta (opcional) e de 2 a 4 respostas em botões grandes.",
    "Cada resposta tem a sua própria saída (**Resposta 1**, **Resposta 2**…): ligue uma parte diferente da história a cada uma, e a história se divide como os galhos de uma árvore.",
    "Uma resposta pode pedir uma condição (senão ela fica cinza ou escondida), e um cronômetro pode limitar o tempo para responder. Passo a passo: [Fazer uma pergunta com 2 respostas](guide:faire-question)."]]]],
  ["h2", "Como mudo o cenário da história?", "changer-decor"],
  ["bloc", [["ul", [
    "Nó **{N:Changer le décor}**: a imagem escolhida preenche a tela toda, atrás dos personagens. Imagem vazia = sem cenário.",
    "Ajuste **Transição**: esmaecer, de uma vez, círculo, estrela, cortina… Ajuste **Movimento lento do cenário**: um zoom ou um deslizamento bem lento, como em um filme.",
    "A imagem precisa estar no seu projeto: botão **{N:Ajouter}** → **{N:Fichiers}** → **{N:Importer des images}** ou **{N:Bibliothèque Yop2D Next}**."]]]],
  ["h2", "Como faço vários finais?", "plusieurs-fins"],
  ["bloc", [["ol", [
    "**{N:Au démarrage}** → **{N:Écran titre de l'histoire}** (o título e uma imagem). A sua primeira fala se liga à saída **{N:Nouvelle partie}** dele.",
    "No fim de cada galho da história, coloque **{N:Terminer l'histoire}** e dê um nome a esse final (“O final feliz”, “O final triste”…).",
    "No fim, o jogo volta sozinho para a tela de título. O botão **{N:Fins et galerie}** mostra os finais já encontrados (por exemplo 1 / 3); os outros ficam escondidos.",
    "Bônus: a história se salva sozinha; o botão **{N:Continuer}** retoma a partida de onde o jogador parou."]]]],
  ["h2", "Como mudo a aparência dos balões de diálogo?", "style-dialogues"],
  ["bloc", [["ul", [
    "Botão **{N:Ajouter}** → **{N:Outils}** → **{N:Style des dialogues}**. Você também pode abrir pela lista **Quem fala** de um nó: **{N:Style des dialogues…}**.",
    "Escolha um estilo pronto: **{N:Romance}**, **{N:Moderne}**, **{N:Hologramme}**, **{N:Manga}**, **{N:Horreur}**, **{N:Médiéval}** ou **{N:Pixel}**.",
    "Ajuste também a **{N:Place de la boîte}** (**{N:En bas}**, **{N:En haut}**, de um lado ou **{N:Grand récit}**), a velocidade das letras, os bipezinhos da voz… e depois toque em **{N:Valider}**.",
    "Mais abaixo na mesma janela: **{N:Mode SMS (téléphone)}** (tamanho, cores dos balões), **{N:Bandeau « Succès débloqué ! »}** (lugar, duração, cor) e **{N:Écran titre de l'histoire}** (tamanho e cor do título)."]]]],
  ["h2", "Como faço uma conversa que parece mensagens de celular?", "conversation-sms"],
  ["bloc", [["ul", [
    "Nó **{N:Mode SMS (conversation sur téléphone)}**: escolha “Ativar os SMS (conversa)” e a pessoa que escreve para você (o nome e a foto dela aparecem no alto do celular).",
    "Depois disso, cada **{N:Dire une phrase}** vira um balão de mensagem, e as respostas do **{N:Poser un choix}** são escolhidas embaixo do celular. O **{N:Narrateur (personne ne parle)}** escreve uma pequena legenda no meio (“Ontem à noite, 22:14”).",
    "Para voltar à caixa de diálogo de sempre: o mesmo nó com “Voltar à caixa de diálogo”.",
    "A aparência do telefone (tamanho do texto, cores dos balões) se ajusta em **{N:Style des dialogues}**, parte **{N:Mode SMS (téléphone)}**."]]]],
  ["h2", "Como escrevo a minha história em vários idiomas?", "histoire-langues"],
  ["bloc", [["ul", [
    "**O jeito mais fácil**: em **A frase**, coloque uma linha por idioma, com o código dele entre colchetes (`[en] Hello!`). Veja [Um texto em vários idiomas](guide:faire-langues).",
    "**Para uma história longa**: botão **{N:Ajouter}** → **{N:Outils}** → **{N:Textes et dialogues}**. Toque em **{N:Nouvelle phrase}**, dê um nome a ela e escreva a frase em cada idioma (botão **{N:Langues}** para adicionar mais).",
    "Depois, em **{N:Dire une phrase}** ou **{N:Poser un choix}**, toque em **{N:Prendre dans les textes du jeu}** e escolha a frase: **{N:La phrase suivra la langue du joueur}**."]]]],
  ["h2", "Como conto a amizade com um personagem?", "amitie"],
  ["bloc", [["ul", [
    "Nó **{N:Amitié (cœurs)}** depois de uma resposta gentil: escolha o personagem e o número de corações a adicionar (−1 para tirar um). Um “+1 ❤” sobe voando e os corações aparecem no alto à esquerda.",
    "Mais tarde, nó **{N:Si l'amitié…}**: por exemplo “Hana pelo menos 4 corações”. Saída **Verdadeiro** para o final feliz, saída **Falso** para outro.",
    "Os corações são guardados junto com a partida salva. Para escondê-los: desmarque **{N:Cœurs d'amitié en haut à gauche}** em **{N:Style des dialogues}**."]]]],
  ["h2", "Como desbloqueio uma conquista?", "succes"],
  ["bloc", [["ul", [
    "Nó **{N:Débloquer un succès}**: escreva o nome da conquista, uma descrição e uma dica (se quiser), e escolha uma imagem (vazio = uma estrela). Uma faixa **{N:Succès débloqué !}** desliza no alto da tela.",
    "No jogo publicado, a faixa aparece **uma vez só** por conquista. Quando você testa com **{N:Jouer}**, ela aparece toda vez, para você ver.",
    "A lista de todas as conquistas fica em **{N:Fins et galerie}** (tela de título), parte **{N:Succès}** (por exemplo 1 / 4): uma conquista ganha mostra a descrição, uma ainda não ganha mostra “? ? ?” e a dica."]]]],
  ["tip", "Todos esses nós ficam no **Blueprint**, categoria **{N:Histoire et dialogues}**. Para testar uma história pronta, abra o guia “Minha primeira história” no Yop2D Next."]
 ]
}
