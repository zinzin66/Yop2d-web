# Perguntas sobre o editor do Yop2D Next : português do Brasil (mesma forma que T["en"] em questions-interface.py ; os {N:...} ficam como estão).
T = {
 "titre_page": "Perguntas sobre o editor do Yop2D Next | Yop2D Next",
 "description": "Criar um jogo 2D ou 3D, o Inspetor, as cenas, os arquivos, a vista, a grade, desfazer, o Registro, Verificar meu jogo: o editor do Yop2D Next explicado.",
 "h1": "Perguntas sobre o editor do Yop2D Next",
 "carte": ["Perguntas sobre o editor", "Cenas, Inspetor, vista, desfazer, Registro…"],
 "blocs": [
  ["p", "Como funciona a tela onde você monta o seu jogo? Aqui estão as perguntas mais feitas, cada uma com uma resposta curta. Os nomes em **negrito** são os que você vê na tela."],
  ["tip", "Uma palavra que você não entende? Veja [As palavras do Yop2D](guide:glossaire). Procurando um botão? Veja [Onde fica…?](guide:ou-trouver)."],

  ["h2", "Como crio um jogo novo (2D ou 3D)?", "nouveau-jeu"],
  ["bloc", [["ol", [
    "Na tela inicial, toque em **{N:Nouveau jeu}** (ou **{N:Mes projets}** → **{N:Nouveau jeu}**).",
    "Escreva o nome do seu jogo e depois toque em **{N:Créer}**. O editor abre em uma primeira cena **2D**, vazia.",
    "Para um jogo **3D**: no painel **{N:RESSOURCES}** (à esquerda), parte **{N:SCÈNES}**, toque em **+** → **{N:Scène 3D}**, dê um nome a ela e depois toque em **{N:Créer}**.",
    "Toque nessa cena 3D (que já está aberta) → **{N:Scène de départ du jeu}**. Depois você pode apagar a primeira cena 2D.",
    "Um mesmo jogo pode misturar cenas 2D e cenas 3D."]]]],

  ["h2", "Para que serve o Inspetor?", "inspecteur"],
  ["bloc", [["ul", [
    "É o painel **{N:INSPECTEUR}**, à direita. Toque em um objeto na cena: o Inspetor mostra **os ajustes dele**.",
    "No alto, o nome dele (toque nele para renomear o objeto). Depois **{N:⚙ Comportement de l'objet}** (como ele se move), **{N:Position et taille}**, **{N:Devant / derrière (Z)}**, **{N:Pour les nœuds (tag, parent)}**, **{N:Réglages de l'objet}** (imagem, cor, texto…).",
    "Em uma cena 3D, o botão ⚙ **{N:Scène}** no alto do Inspetor abre os **{N:Réglages de la scène 3D…}**.",
    "Painel fechado? Toque na seta no alto à direita da tela. Em um celular pequeno, só um painel abre de cada vez."]]]],

  ["h2", "Para que serve a lista dos objetos da cena?", "liste-objets"],
  ["bloc", [["ul", [
    "No painel **{N:RESSOURCES}** (à esquerda), a parte “OBJETOS DE” com o nome da sua cena mostra **todos os objetos** da cena, até os que estão escondidos atrás de outros. O que está mais na frente fica no alto.",
    "Toque em um nome para **escolher** o objeto: os ajustes dele abrem no Inspetor. A partir de 6 objetos, **{N:Filtrer les objets}** encontra um objeto pelo nome.",
    "À direita de cada objeto: o **olho** (**{N:Visible en jeu}**) e o **cadeado** (**{N:Verrouillé (ne bouge pas au doigt)}**).",
    "Faça um **toque longo** em um objeto e depois arraste-o para cima de outro: ele vira **filho** desse outro (ele o segue para todo lado). Solto em um espaço vazio: ele não tem mais pai.",
    "O **+** da barra de título abre a janela **{N:Ajouter}** para adicionar um objeto."]]]],

  ["h2", "Como adiciono, renomeio, copio ou apago uma cena?", "scenes"],
  ["bloc", [["ul", [
    "Painel **{N:RESSOURCES}** (à esquerda), parte **{N:SCÈNES}**.",
    "**Adicionar**: o **+** da barra de título → **{N:Scène 2D}** ou **{N:Scène 3D}** → um nome → **{N:Créer}**.",
    "**Abrir** outra cena: toque no nome dela.",
    "Toque na cena que **já está aberta** para ver o menu dela: **{N:Renommer la scène}**, **{N:Dupliquer la scène}**, **{N:Scène de départ du jeu}**, **{N:Supprimer la scène}**. Os nós que citam a cena seguem o novo nome dela.",
    "Cuidado: apagar uma cena também apaga os objetos dela, e **{N:Annuler|geste}** não a traz de volta. Para passar de uma cena para outra durante o jogo: [Um botão que muda de cena](guide:faire-changer-scene)."]]]],

  ["h2", "Como escolho a cena onde o jogo começa?", "scene-depart"],
  ["bloc", [["ul", [
    "Abra a cena que você quer e toque nela de novo na parte **{N:SCÈNES}** → **{N:Scène de départ du jeu}**. Ela vai para o topo da lista, com uma ★.",
    "O jogo pronto (APK, jogo web) começa por essa cena.",
    "**{N:Jouer}**, no editor, inicia a cena **aberta**, para você testar na hora."]]]],

  ["h2", "Para que serve a parte “ARQUIVOS”?", "fichiers"],
  ["bloc", [["ul", [
    "Bem embaixo do painel **{N:RESSOURCES}**: **tudo o que o seu projeto contém** (imagens, sons, fontes, animações, vídeos, movimentos, títulos, textos…), separado por tipo, com **{N:Chercher un fichier…}**.",
    "**{N:Importer (tout)}** adiciona os seus próprios arquivos e organiza tudo sozinho. **+ {N:Dossier}** cria uma pasta para as imagens ou os sons.",
    "Toque em uma imagem: **{N:Poser dans la scène}**, **{N:Retoucher}**, **{N:Renommer}**, **{N:Remplacer}**, **{N:Découper en animations}**, **{N:Supprimer}**. Toque em um som para ouvi-lo.",
    "**Toque longo** em um arquivo: **{N:Renommer}**, **{N:Supprimer}** e, para uma imagem, um som ou uma fonte, **{N:Déplacer vers…}** (para dentro de uma pasta). Os objetos e os nós que usam o arquivo acompanham a mudança."]]]],

  ["h2", "Como dou zoom e me movo pela cena?", "zoom-deplacer"],
  ["bloc", [["ul", [
    "**Em 2D**: arraste um dedo em um espaço vazio para mover a vista; afaste ou aproxime **dois dedos** para dar zoom.",
    "**Em 3D**: um dedo em um espaço vazio **gira em volta** da cena; **dois dedos** dão zoom e movem a vista.",
    "Perdido? **{N:Vue}** → **{N:Recentrer sur l'écran du jeu}** (em 3D: **{N:Recentrer sur les objets}**). **{N:Vue}** também tem **{N:Zoom +}** e **{N:Zoom −}**.",
    "No **{N:Blueprint}**: também com dois dedos, e o botão **{N:Tout voir}** mostra todos os nós."]]]],

  ["h2", "Para que serve o botão “Vista”?", "bouton-vue"],
  ["bloc", [["ul", [
    "Ele ajusta o que **você** vê no editor (não o jogo): **{N:Grille aimantée}**, **{N:Recentrer sur l'écran du jeu}**, **{N:Zoom +}**, **{N:Zoom −}**.",
    "Em 3D: **{N:Recentrer sur les objets}**, **{N:Utiliser cette vue pour le jeu}** (o jogo começa com essa vista, se não houver um herói para a câmera seguir) e **{N:Réglages de la scène 3D…}** (sol, céu, neblina, qualidade…).",
    "Em 2D, as linhas pontilhadas mostram a tela do jogo: o que o jogador vai ver."]]]],

  ["h2", "Para que serve “Grade magnética”?", "grille-aimantee"],
  ["bloc", [["ul", [
    "**{N:Vue}** → **{N:Grille aimantée}**: aparece uma grade e, quando você arrasta um objeto, ele **gruda** nas linhas dela. Prático para alinhar plataformas ou paredes.",
    "O espaço entre as linhas é ajustado em **{N:Menu}** → **{N:Réglages du jeu}** → **{N:Taille de la grille}** (de 10 a 200).",
    "Toque em **{N:Grille aimantée}** mais uma vez para tirar a grade."]]]],

  ["h2", "Como desfaço um erro?", "annuler"],
  ["bloc", [["ul", [
    "O botão **{N:Annuler|geste}** no alto do editor; **{N:Refaire}** traz de volta o que você acabou de desfazer. O **{N:Blueprint}** também tem os seus próprios botões **{N:Annuler|geste}** e **{N:Refaire}**.",
    "O Yop2D lembra das **60 últimas mudanças**, enquanto você ficar na mesma cena. Se você mudar de cena ou for para o **{N:Blueprint}**, a lista recomeça do zero.",
    "**{N:Annuler|geste}** não traz de volta uma cena apagada."]]]],

  ["h2", "Como coloco um post-it na minha cena?", "post-it"],
  ["bloc", [["ul", [
    "Em uma cena 2D: **{N:Ajouter}** → **{N:Éléments d'interface}** → **{N:Note}**. Escreva o seu texto no Inspetor (**{N:Texte}**).",
    "A nota fica **visível só no editor**: o jogador nunca a vê. Ótimo para deixar um lembrete para você mesmo (“colocar uma porta aqui”).",
    "No **{N:Blueprint}**, o botão **{N:Post-it}** coloca uma nota no meio dos nós, e **{N:Cadre}** desenha uma moldura em volta de um grupo de nós."]]]],

  ["h2", "Para que serve “Verificar meu jogo”?", "verifier-mon-jeu"],
  ["bloc", [["ul", [
    "**{N:Menu}** → **{N:Vérifier mon jeu}** (ou o botão **{N:Vérifier}** do **{N:Blueprint}**): o Yop2D lê o seu jogo inteiro, sem mudar nada, e procura os erros mais comuns.",
    "**{N:À CORRIGER}**: o que impede um nó de funcionar (nenhum objeto escolhido, uma variável que não existe, um nó ligado a nada, um arquivo que sumiu…).",
    "**{N:CONSEILS}**: o que muitas vezes está faltando (uma zona que nunca é usada, nenhuma música…).",
    "**{N:Voir le nœud}** ou **{N:Voir l'objet}** leva você direto ao problema. Veja também [Meu jogo não funciona](guide:depannage)."]]]],

  ["h2", "Para que serve o “Registro”?", "journal"],
  ["bloc", [["ul", [
    "Ele anota, com a hora, as **mensagens do seu jogo** e os **problemas dos nós** durante o **{N:Jouer}**: para entender o que não funciona.",
    "Para abrir: o botão **{N:Journal}** no alto à direita durante a partida, ou **{N:Menu}** → **{N:Journal}**.",
    "O nó **{N:Noter dans le journal (pour déboguer)}** escreve nele o que você quiser (por exemplo, o valor da pontuação): assim você vê se uma parte dos seus nós rodou mesmo.",
    "**{N:Copier}** copia tudo (para mostrar no Discord ou para uma IA); **{N:Effacer}** esvazia o registro. O jogador do seu jogo nunca o vê."]]]],

  ["h2", "Para que serve “Perguntar a uma IA”?", "demander-ia"],
  ["bloc", [["ol", [
    "**{N:Menu}** → **{N:Demander à une IA}** (ou, no **{N:Blueprint}**, **{N:Aide}** → **{N:Demander à une IA}**).",
    "Escolha a sua IA (ChatGPT, Gemini, Claude…).",
    "Toque em **{N:Message pour l'IA}**: o Yop2D copia uma mensagem que explica o Yop2D para a IA. No Blueprint, **{N:Mes nœuds}** também copia os seus nós.",
    "Cole a mensagem na IA e depois escreva o que você quer fazer e o que acontece no lugar.",
    "O Yop2D não envia nada sozinho: é você quem cola o texto."]]]],

  ["tip", "Não achou a sua pergunta? Veja [Onde fica…?](guide:ou-trouver), [Qual a diferença entre…?](guide:differences) e [Meu jogo não funciona](guide:depannage)."]
 ]
}
