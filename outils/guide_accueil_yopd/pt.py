"""Guide « L'écran d'accueil » (YopNext), en portugais. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "A tela inicial do YopNext"
MENU = "A tela inicial"
SOUS_TITRE = "Guia · com capturas"
DESCRIPTION = "A primeira tela do YopNext: encontrar seus projetos, criar um jogo, abrir um exemplo, instalar um módulo e ajustar o idioma ou o tamanho dos botões."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopNext, a partir da versão de teste 254. As capturas estão em inglês."
PIED = "YopNext · A tela inicial"
BLOCS = [
 ('h2', "Para que serve", 'but'),
 ('p', "É a primeira tela do YopNext. No alto há 3 abas: **{N:Mes projets}**, **{N:Exemples}** e **{N:Modules}**. À esquerda você escolhe; à direita você vê os detalhes e os botões."),
 ('img', 'accueil_1.jpg', "A aba {N:Mes projets}: os projetos à esquerda, o projeto escolhido à direita"),

 ('h2', "{N:Mes projets}", 'projets'),
 ('p', "Toque em um projeto para escolhê-lo. Toque de novo para abri-lo. À direita:"),
 ('ul', [
  "**{N:Ouvrir}**: modificar o projeto. **{N:▶  Jouer}**: iniciar o jogo na hora.",
  "**{N:Renommer...}**: mudar o nome.",
  "**{N:Dupliquer}**: fazer uma cópia, prático antes de uma grande mudança.",
  "**{N:Copies...}**: o YopNext guarda sozinho as 3 últimas versões, uma a cada 10 minutos de trabalho. Toque em **{N:Revenir à cette version}** para recuperar uma versão antiga.",
  "**{N:Supprimer}**: o YopNext pergunta primeiro se você tem certeza.",
  "**{N:Importer (zip)...}**, no alto: adicionar um projeto do YopNext recebido em um arquivo .zip.",
 ]),
 ('att', "Um projeto excluído some **para sempre**, com suas cópias."),

 ('h2', "{N:Nouveau projet}", 'nouveau'),
 ('ol', [
  "Toque em **{N:+ Créer un projet...}**, no alto.",
  "Escreva o nome do seu jogo.",
  "Escolha a primeira cena: **2D**, **3D** ou **{N:Novel}** (uma história com escolhas).",
  "Escolha a tela, **{N:Paysage (couché)}** ou **{N:Portrait (debout)}**, e toque em **{N:Créer}**.",
 ]),
 ('img', 'accueil_2.jpg', "A janela {N:Nouveau projet}"),
 ('tip', "Errou a tela? Dá para mudar depois, no projeto: **{N:Projet}** → **{N:Écran du jeu...}**"),

 ('h2', "{N:Exemples}", 'exemples'),
 ('p', "Jogos e demos já prontos, para abrir e jogar ou para ver como funcionam."),
 ('img', 'accueil_3.jpg', "A aba {N:Exemples}: à direita, o exemplo escolhido"),
 ('ol', [
  "Encontre um exemplo com os filtros ou com **{N:Chercher}**.",
  "Toque nele para ler a descrição e depois toque em **{N:Ouvrir}**. Ele é baixado, se for preciso.",
  "Sua cópia agora está em **{N:Mes projets}**: você pode mudar tudo nela.",
 ]),
 ('tip', "Um ✓ mostra os exemplos que já estão no seu aparelho. **{N:Ouvrir}** reabre a sua cópia; **{N:Nouvelle copie}** recomeça do exemplo original."),

 ('h2', "{N:Modules}", 'modules'),
 ('p', "Mais imagens, sons e instrumentos para os seus jogos. Você instala só o que precisa, e o YopNext continua leve."),
 ('img', 'accueil_4.jpg', "A aba {N:Modules}: o tamanho está escrito embaixo de cada nome"),
 ('ol', [
  "Toque em um módulo e depois em **{N:Installer}**.",
  "No seu projeto, vá em **{N:Outils}** → **{N:Assets...}** → **{N:Bibliothèque YopNext}**. Os instrumentos ficam em **{N:Outils}** → **{N:Musique...}**",
  "Pegue o que você precisa: é copiado para o seu projeto.",
 ]),
 ('tip', "Você pode excluir um módulo para ganhar espaço: seus projetos guardam o que já usam."),

 ('h2', "{N:Réglages} ⚙", 'reglages'),
 ('p', "Toque na engrenagem ⚙, no alto à direita."),
 ('img', 'reglages/{langue}.png', "A janela {N:Réglages}"),
 ('ul', [
  "**{N:Langue}**: 13 idiomas para escolher. Veja [Escolher o idioma](guide:langue).",
  "**{N:Taille}**: **{N:Petite}**, **{N:Normale}**, **{N:Grande}** ou **{N:Très grande}**, para ajustar o tamanho dos textos e dos botões do YopNext. **{N:Petite}** deixa mais espaço para o seu jogo: foi pensado para o PC. Seus jogos não mudam.",
  "**{N:Statistiques anonymes}**: desmarque a caixa se não quiser enviar.",
  "**{N:Guides}** e **Discord**: ler as ajudas ou fazer uma pergunta.",
 ]),

 ('h2', "Se não funcionar", 'souci'),
 ('ul', [
  "**A lista de exemplos está quase vazia**: é preciso ter Internet. Verifique a conexão e toque em ↻.",
  "**“{N:Mettez YopNext à jour}” aparece em vermelho**: esse exemplo pede uma versão do YopNext mais recente que a sua.",
  "**Os textos são pequenos demais**: toque em ⚙ e escolha **{N:Grande}** em **{N:Taille}**.",
  "**O projeto estragou depois de um erro**: escolha-o e toque em **{N:Copies...}**",
 ]),

 ('h2', "Para ir mais longe", 'plus'),
 ('p', "Para ajustar sua primeira cena, leia [Os ajustes da cena](guide:scene). Para mover o seu herói, leia [O comportamento de um objeto](guide:comportement)."),
]
