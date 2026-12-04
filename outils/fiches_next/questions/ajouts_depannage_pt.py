# Ajouts à la page « Mon jeu ne marche pas » (depannage) : português do Brasil (mesma forma que T["en"] em ajouts_depannage.py ; os {N:...} ficam como estão).
T = {
 "blocs": [
  ["h2", "Minha animação não toca", "animation-ne-se-joue-pas"],
  ["bloc", [["ul", [
    "Em **{N:Jouer l'animation}**, escolha a **{N:Animation}**. Senão, o Yop2D escreve embaixo da tela: **{N:« Jouer l'animation » : aucune animation choisie.}** Uma animação apagada ou com outro nome dá **{N:Animation introuvable :}**",
    "Ela toca **uma vez só** e depois fica parada na última imagem: coloque **Em loop (sim / não)** em **sim** (para andar, uma chama…).",
    "Dois nós que começam cada um **uma animação diferente a cada frame** fazem ela voltar sem parar para a primeira imagem: comece ela uma vez, quando o movimento muda. Confira também **{N:①  Sur quoi ?}**: o nó precisa mirar o objeto certo.",
    "Um personagem com um comportamento (plataforma, patrulha…) muda de animação sozinho, pelo nome delas (**{N:Animations automatiques}**). A sua animação vem primeiro enquanto está tocando. Veja [A animação conforme o movimento](guide:faire-animations).",
    "Para um modelo 3D importado: **{N:Jouer une animation du modèle (3D)}**."]]]],
  ["h2", "Minha música não para, recomeça ou toca duas vezes", "musique-ne-s-arrete-pas"],
  ["bloc", [["ul", [
    "A música **continua tocando quando você muda de cena**: é de propósito. Para parar: **{N:Arrêter la musique}**, logo antes de mudar de cena ou em **{N:Au démarrage}** da próxima cena.",
    "**{N:Jouer la musique}** sempre começa **do início**. Embaixo de **{N:À chaque image}**, ela recomeça o tempo todo: coloque embaixo de **{N:Au démarrage}**.",
    "Se cada cena começa a mesma música (ou depois de **{N:Recommencer la scène}**), ela recomeça: comece ela uma vez só, na primeira cena.",
    "Duas músicas ao mesmo tempo? Uma deve ter sido começada com **{N:Jouer un son}**: os sons tocam uns por cima dos outros. Com **{N:Jouer la musique}**, só toca uma música: a nova substitui a antiga.",
    "Veja [Uma música de fundo em loop](guide:faire-musique)."]]]],
  ["h2", "Não consigo ouvir meu som", "son-ne-s-entend-pas"],
  ["bloc", [["ul", [
    "Aumente o volume do celular com os botões dele, durante o jogo (o volume de mídia, não o do toque).",
    "Confira o **Volume** do nó (**{N:Jouer un son}**, **{N:Jouer la musique}**): 0 = mudo, 100 = no máximo.",
    "Você vê a mensagem **{N:Aucun fichier son choisi.}** ou **{N:Son introuvable ou illisible :}**? Escolha o som de novo. O jogo toca arquivos .ogg, .mp3 e .wav.",
    "Em 3D, o som de um objeto (a parte **{N:SON AUTOUR DE LUI}** do Inspetor) só se ouve perto dele: aumente **{N:S'entend jusqu'à (mètres)}**.",
    "Durante **{N:Mettre le jeu en pause}**, a música espera **{N:Reprendre le jeu}**. Jogo web: veja “Meu jogo web não tem som”, mais abaixo."]]]],
  ["h2", "Minha variável tem um valor estranho", "variable-valeur-bizarre"],
  ["bloc", [["ul", [
    "Você escreveu uma **palavra** como valor (em **{N:Modifier une variable}**)? Se essa palavra também for o nome de uma variável, de um objeto, ou uma palavra que o Yop2D conhece (como `jeu`), o Yop2D **calcula** ela em vez de guardar a palavra. Coloque o texto entre aspas: `\"fini\"`.",
    "Uma variável **{N:Nombre entier}** arredonda: 2.5 vira 3. Para guardar as casas decimais, escolha **{N:Nombre à virgule}** (toque na variável em **{N:VARIABLES DU JEU}**).",
    "Uma palavra não cabe numa variável de número: ela fica em 0, e o Yop2D avisa embaixo da tela. Para um nome ou uma mensagem, escolha **{N:Texte}**.",
    "Uma variável do jogo e uma variável de um objeto têm o mesmo nome? O nó que mira o objeto muda a do objeto. Veja “Variável do jogo ou variável do objeto?” em [Qual a diferença entre…?](guide:differences).",
    "Para ver o valor dela durante o jogo: **{N:Noter dans le journal (pour déboguer)}**, depois **{N:Menu}** → **{N:Journal}**."]]]],
  ["h2", "Meu inimigo cai no vazio", "ennemi-tombe-dans-le-vide"],
  ["bloc", [["ul", [
    "Dê a ele o comportamento **{N:Patrouille (va-et-vient)}** (botão **{N:⚙ Comportement de l'objet}**): ele dá meia-volta sozinho na beira do chão e contra uma parede. Também funciona em cima de uma **{N:Zone à plusieurs points}**.",
    "Ele encontra a beira nos objetos **{N:Sol / mur}**: coloque ele numa plataforma que tenha esse comportamento.",
    "Coloque ele **no chão** desde o início: no ar, ele não anda até pousar.",
    "Um inimigo movido por nós (**{N:Avancer en continu}**, **{N:Pousser un objet}**, **{N:Glisser vers}**…) não olha o vazio: ele cai. Os nós vêm antes do comportamento.",
    "Como fazer: [Um inimigo que vai e volta](guide:faire-patrouille)."]]]],
  ["h2", "Meus objetos não ficam no mesmo lugar em outro celular", "autre-telephone"],
  ["bloc", [["ul", [
    "As telas não têm todas o mesmo formato. Vá em **{N:Menu}** → **{N:Réglages du jeu}** → **{N:Adapter à l'écran du joueur}**.",
    "**{N:Garder la forme}**: tudo fica no lugar, com faixas pretas se a tela for mais comprida. **{N:Étirer}**: a tela toda, mas as imagens podem ficar um pouco esticadas.",
    "**{N:Remplir}**: a tela toda, sem esticar nada; o fundo continua nos lados. Coloque um pouco de fundo além das linhas pontilhadas.",
    "Com **{N:Remplir}**, um botão ou uma pontuação precisa ficar no seu canto: toque nele e depois, no Inspetor, em **{N:Coller au bord de l'écran}** e escolha a seta do canto dele (↖, ↗…)."]]]],
  ["h2", "Meu jogo 3D está lento (trava, engasga)", "jeu-3d-lent"],
  ["bloc", [["ul", [
    "Toque no medidor **{N:Charge}** do editor 3D: ele diz o que pesa mais na cena. **{N:Tester mon appareil}** deixa ele mais preciso.",
    "**{N:Vue}** → **{N:Réglages de la scène 3D…}**: **{N:NIVEAU DE QUALITÉ}** em **{N:Bas}**, **{N:OMBRES}** em **{N:Aucune}**, **{N:DISTANCE D'AFFICHAGE}** em **{N:Proche}**, **{N:LUMIÈRE}** em **{N:Simple (rapide)}**. **{N:Limiter à 30 images par seconde}** deixa o jogo mais suave.",
    "Use menos **personagens animados** (eles são os mais pesados) e menos luzes. Um modelo importado muito detalhado pode pesar tanto quanto dezenas de peças de cenário.",
    "Para os seus jogadores: **{N:Menu}** → **{N:Réglages du jeu}** → **{N:Qualité de l'image 3D}** → **{N:Bouton ⚙ du joueur (scènes 3D)}**, ou o nó **{N:Changer la qualité 3D}** no seu menu de opções."]]]],
  ["h2", "Aparece a mensagem “Nome desconhecido numa fórmula”", "nom-inconnu-formule"],
  ["bloc", [["ul", [
    "A mensagem completa: **{N:Nom inconnu dans une formule (objet ou variable supprimé ou renommé ?) :}** seguida do nome que causa o problema e da fórmula. Ela aparece embaixo da tela e no **{N:Journal}**.",
    "O nome precisa ser escrito **exatamente** como a variável ou o objeto, com as letras maiúsculas (`Score` não é `score`). Confira se ele ainda existe: **{N:VARIABLES DU JEU}**, lista de objetos da cena.",
    "Um **texto** numa fórmula vai **entre aspas**: `=\"Bravo \" + prenom`. Sem aspas, Bravo é tomado pelo nome de uma variável.",
    "Numa fórmula, o nome de um objeto se escreve **sem espaços nem acentos**: mude o nome do objeto “Meu herói” para `heros`.",
    "Só são encontrados os objetos da cena aberta e do HUD: não os de outra cena."]]]],
  ["h2", "Aparece a mensagem “Nós estão girando em círculo sem «Esperar»”", "noeuds-tournent-en-rond"],
  ["bloc", [["ul", [
    "A mensagem completa: **{N:Des nœuds tournent en rond sans « Attendre » : la chaîne a été arrêtée.}** Um fio volta para um nó anterior, sem nenhum **{N:Attendre}** no meio: essa cadeia rodaria para sempre e travaria a tela. O Yop2D para ela, o resto do jogo continua.",
    "Adicione um **{N:Attendre}** na volta, ou melhor: use **{N:Répéter}** (veja [Um cronômetro](guide:faire-minuteur)). Para agir o tempo todo, já existe **{N:À chaque image}**.",
    "Uma mensagem parecida: “Os nós estavam fazendo trabalho demais de uma vez…”. Voltas demais de uma vez (dois **{N:Pour chaque objet (d'un tag)}** um dentro do outro…): faça menos voltas, ou adicione um **{N:Attendre}**.",
    "**{N:Trop d'événements qui s'appellent les uns les autres (boucle arrêtée).}**: dois **{N:Quand un événement est appelé}** chamam um ao outro com **{N:Appeler un événement}**."]]]],
  ["h2", "Meu modelo 3D importado está todo branco ou invisível", "modele-3d-blanc"],
  ["bloc", [["ul", [
    "O mais seguro: um arquivo **.glb**, que guarda o modelo **e** as imagens dele (texturas). **{N:Ajouter}** → **{N:Modèles 3D}** → **{N:Importer un modèle 3D}**.",
    "Um **.obj** ou um **.gltf** precisa dos arquivos guardados ao lado dele (.mtl, imagens): importe um **.zip** que tenha o modelo E as imagens dele.",
    "Mensagem **{N:Fichier 3D illisible}**: o arquivo está estragado ou incompleto. Exporte de novo em .glb (Blender, Sketchfab…). Um modelo com mais de 40 MB não é aberto.",
    "Invisível? Ele pode ser minúsculo ou enorme (veja a próxima pergunta). **{N:Vue}** → **{N:Recentrer sur les objets}** traz a vista de volta para a cena."]]]],
  ["h2", "Meu modelo 3D é enorme ou minúsculo", "modele-3d-taille"],
  ["bloc", [["ul", [
    "Um modelo importado guarda o tamanho escolhido por quem fez ele. Toque nele e depois em **{N:Taille}** na barra de baixo, ou nos números de **{N:Taille}** no Inspetor.",
    "Durante o jogo: o nó **{N:Taille (3D)}**.",
    "O Yop2D avisa quando um modelo é **muito detalhado** (muitos triângulos): ele vai deixar o jogo mais lento. Pegue uma versão mais simples (“low poly”)."]]]],
  ["h2", "Meu personagem 3D anda de costas (ou de lado)", "perso-3d-de-dos"],
  ["bloc", [["ul", [
    "O modelo foi feito olhando para outro lado. Toque nele: no Inspetor, parte **{N:Devant du modèle}**, teste **{N:Derrière}**, **{N:Gauche}** ou **{N:Droite}** até ele andar reto para a frente.",
    "Esse ajuste existe para os modelos 3D importados."]]]],
  ["h2", "Meu objeto com física atravessa a parede", "physique-traverse-le-mur"],
  ["bloc", [["ul", [
    "A parede precisa bloquear: comportamento **{N:Sol / mur}**, uma **{N:Zone à plusieurs points}**, tiles sólidos, ou um objeto **{N:Physique réaliste}** do tipo **{N:Fixe (sol, mur, support)}**. Um cenário simples não bloqueia nada.",
    "Objeto muito rápido (bala, bala de canhão): em **{N:⚙ Comportement de l'objet}**, marque **{N:Objet très rapide (ne traverse jamais un mur fin)}**.",
    "**{N:Fantôme (on passe à travers, mais il sent les contacts)}** precisa estar desmarcado.",
    "**{N:Déplacer un objet}** e **{N:Glisser vers}** colocam o objeto onde querem, até dentro de uma parede. Para movê-lo respeitando as paredes: **{N:Pousser (force physique)}**."]]]],
  ["h2", "Não consigo mirar uma cópia", "copies-meme-nom"],
  ["bloc", [["ul", [
    "Uma cópia pega o nome do seu modelo, seguido de “_clone_” e de um número: cada cópia tem um nome diferente, mas você não sabe qual é antes.",
    "Não mire uma cópia pelo nome. Mire as cópias pela **tag** (as cópias guardam a tag do modelo): **{N:Tags (tous les objets de ce tag)}**.",
    "Logo depois de **{N:Créer un objet}** ou **{N:Faire apparaître une copie sur un objet}**, o próximo nó pode mirar **{N:L'objet impliqué (l'objet touché)}**: é a cópia que acabou de aparecer.",
    "Para agir em cada cópia, uma depois da outra: **{N:Pour chaque objet (d'un tag)}**."]]]],
  ["h2", "Meu jogo (APK) não instala", "apk-ne-s-installe-pas"],
  ["bloc", [["ul", [
    "O Android pede para você **permitir a instalação** pelo aplicativo que abre o arquivo (Arquivos, Chrome…): aceite, é normal para um jogo que não vem do Google Play. O Play Protect também pode avisar: escolha instalar mesmo assim.",
    "A atualização é recusada? O jogo já instalado foi assinado com outra chave (outro tablet, ou antes de reinstalar o Yop2D Next). Recupera a tua chave guardada (**{N:Menu}** → **{N:Créer le jeu}** → **{N:Ma clé de signature}** → **{N:Reprendre ma clé}**) e volta a criar o jogo. Sem cópia da chave, desinstala primeiro o jogo antigo (os seus progressos guardados perdem-se).",
    "Para uma atualização, o **{N:Numéro de version du jeu}** nunca pode ser menor que o do jogo instalado: aumente ele (1.1, 1.2…) a cada nova versão.",
    "Como fazer: [Criar o APK](guide:faire-apk)."]]]],
  ["h2", "Meu jogo web não tem som", "jeu-web-sans-son"],
  ["bloc", [["ul", [
    "Os navegadores **esperam o jogador tocar na tela** antes de tocar qualquer som. Uma música começada logo em **{N:Au démarrage}** pode ficar muda.",
    "Comece com uma tela de título com um botão “Jogar”: uma música começada depois desse toque é ouvida na hora. Veja [Uma tela de título](guide:faire-ecran-titre).",
    "Abra o jogo no **Chrome**, confira o volume do celular e se a aba não está no mudo."]]]],
  ["h2", "Não encontro mais um objeto na cena", "objet-introuvable"],
  ["bloc", [["ul", [
    "Painel **{N:RESSOURCES}**, lista de objetos da cena: toque no nome dele. O objeto fica selecionado e o Inspetor mostra os ajustes dele: mude **X** e **Y** para trazer ele de volta para a tela do jogo.",
    "Muitos objetos? Digite uma parte do nome em **{N:Filtrer les objets}** (a caixa aparece a partir de 6 objetos).",
    "**{N:Vue}** → **{N:Recentrer sur l'écran du jeu}** (em 3D: **{N:Recentrer sur les objets}**) traz a vista de volta.",
    "Um olho riscado à direita do nome dele = **{N:Visible en jeu}** desmarcado: o objeto fica claro no editor e escondido durante o jogo.",
    "Ele não está na lista? Pode estar em outra cena (**{N:SCÈNES}**), ou na cena HUD."]]]]
 ]
}
