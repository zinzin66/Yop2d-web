"""Fiche « L'essentiel à savoir » (YopNext), en portugais. Mise en forme : voir outils/generer_yopd.py. Traduit par Claude, PAS RELU."""
TITRE = "O essencial do YopNext: arquivos, unidades e posições"
MENU = "O essencial"
SOUS_TITRE = "Uma ficha para ter sempre à mão"
DESCRIPTION = "Os arquivos que o YopNext sabe ler (imagens, sons, músicas, 3D, vídeos, fontes), as unidades (metros, segundos, graus), o centro da cena e dos objetos, os limites."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopNext, a partir da versão de teste 264."
PIED = "YopNext · O essencial"
BLOCS = [
 ('h2', "Em 10 linhas", 'resume'),
 ('ul', [
  "**As distâncias são em metros**, não em pixels. 100 pixels de uma imagem = 1 metro.",
  "**O ponto 0 ; 0 fica no meio da tela do jogo**, não em um canto.",
  "**X vai para a direita, Y vai para cima.** Em 3D, Z vai para o fundo.",
  "**A posição de um objeto 2D é o seu centro.** Em 3D, costuma ser a parte de baixo do objeto, apoiada no chão.",
  "**O tempo é em segundos**, as velocidades em metros por segundo, os ângulos em graus.",
  "**Imagens**: PNG, JPG ou WebP.",
  "**Sons e músicas**: OGG, WAV ou MP3.",
  "**Modelos 3D**: GLB, GLTF, FBX, OBJ, VRM ou STL, ou um `.zip` de modelos.",
  "**Vídeos**: MP4 ou WebM. **Fontes**: TTF ou OTF.",
  "**Um cálculo começa com** `=`: `=score + 1`.",
 ]),

 ('h2', "Os arquivos que o YopNext sabe ler", 'fichiers'),
 ('p', "Você os adiciona com **{N:Outils}** → **{N:Assets...}**: escolha a pasta certa à esquerda e toque em **{N:Importer...}**. Dá para pegar vários de uma vez."),
 ('table', ["Para quê", "Arquivos aceitos", "Bom saber"], [
  ["Imagens", "`.png` `.jpg` `.webp` `.bmp`", "Pasta **{N:Images}**. Para um personagem, use um PNG: ele mantém o fundo transparente."],
  ["Animações 2D", "Os mesmos das imagens", "Pasta **{N:Animations}**. Várias imagens numeradas, ou uma folha de sprites que a ferramenta Animação recorta."],
  ["Sons", "`.ogg` `.wav` `.mp3`", "Pasta **{N:Sons}**. Para barulhos curtos: pulo, moeda, explosão."],
  ["Músicas", "`.ogg` `.wav` `.mp3`", "Pasta **{N:Musiques}**. Uma música se repete sozinha."],
  ["Modelos 3D", "`.glb` `.gltf` `.fbx` `.obj` `.vrm` `.stl` `.zip`", "Pasta **{N:Modèles 3D}**. Um modelo com vários arquivos: escolha **todos juntos**, ou o `.zip` dele. O YopNext transforma em GLB sozinho."],
  ["Vídeos", "`.mp4` `.webm`", "Pasta **{N:Vidéos}**. Eles tocam no Android e em um jogo web, ainda não no PC."],
  ["Fontes", "`.ttf` `.otf`", "Pasta **{N:Polices}**. Para mudar as letras de um texto."],
  ["Scripts", "`.lua`", "Pasta **{N:Scripts}**. Opcional: os nós bastam."],
  ["Prefabs", "`.prefab`", "Pasta **{N:Prefabs}**. Objetos prontos, feitos com o YopNext."],
  ["Terrenos 3D", "`.map3d`", "Pasta **{N:Maps 3D}**. Paisagens feitas com o YopNext."],
  ["Um projeto inteiro", "`.zip`", "Um projeto do YopNext compartilhado. Ele é aberto pela tela inicial."],
 ]),
 ('tip', "Um arquivo pode ter no máximo **50 MB**. Uma imagem maior que 2048 pixels é reduzida sozinha para 2048."),

 ('h2', "Meu arquivo não está na lista", 'refuses'),
 ('table', ["Você tem", "Faça assim"], [
  ["Um `.gif` animado", "Só a primeira imagem é lida. Transforme-o em vários PNG numerados."],
  ["`.svg`, `.psd`", "Salve seu desenho em PNG no seu programa de desenho."],
  ["`.blend`, `.dae`, `.3ds`, `.usdz`", "Abra o modelo no Blender (grátis, no computador) e exporte em GLB."],
  ["`.m4a`, `.flac`, `.mid`", "Converta para OGG ou MP3."],
  ["`.mov`, `.avi`", "Converta o vídeo para MP4."],
  ["Um `.zip` cheio de imagens", "Primeiro descompacte, depois importe as imagens."],
 ]),

 ('h2', "As unidades", 'unites'),
 ('table', ["O quê", "Unidade", "Exemplo"], [
  ["Posição, distância, tamanho", "metros", "2.5 = dois metros e meio, ou 250 pixels de imagem"],
  ["Tempo", "segundos", "0.5 = meio segundo"],
  ["Velocidade", "metros por segundo", "4 = a velocidade inicial de um personagem"],
  ["Altura do pulo", "metros", "2.5 = a altura inicial"],
  ["Ângulo", "graus", "90 = um quarto de volta, 360 = uma volta completa"],
  ["Velocidade de rotação", "graus por segundo", "180 = uma volta em 2 segundos"],
  ["Opacidade, volume", "de 0 a 100 %", "0 = invisível ou mudo, 100 = normal"],
  ["Escala", "número de vezes", "1 = normal, 2 = duas vezes maior, 0.5 = metade"],
  ["Zoom da câmera", "número de vezes", "1 = normal, 2 = duas vezes mais perto"],
  ["Gravidade", "m/s²", "9.81 = como na Terra, 0 = tudo flutua"],
  ["Cor", "código `#RRGGBB`", "`#FF0000` = vermelho, `#FFFFFF` = branco"],
  ["Joystick, aparelho inclinado", "de -1 a 1", "-1 = tudo para a esquerda ou para baixo, 0 = em repouso, 1 = tudo para a direita ou para cima"],
 ]),

 ('h2', "O centro da cena em 2D", 'centre'),
 ('img', 'essentiel_scene.png', "O quadro amarelo é o que o jogador vê. Aqui: 1600 × 900, ou seja, 16 metros por 9"),
 ('ul', [
  "**X = 0 e Y = 0** é o meio do quadro amarelo.",
  "**Para a direita, X aumenta**; para a esquerda, fica negativo.",
  "**Para cima, Y aumenta**; para baixo, fica negativo.",
  "Esses números estão no Inspetor, na linha **{N:Position}**.",
 ]),
 ('table', ["{N:Taille de l'écran (toutes les scènes)}", "Em metros", "X vai de", "Y vai de"], [
  ["1280 × 720", "12.8 × 7.2", "-6.4 a 6.4", "-3.6 a 3.6"],
  ["1600 × 900 (no começo)", "16 × 9", "-8 a 8", "-4.5 a 4.5"],
  ["1920 × 1080", "19.2 × 10.8", "-9.6 a 9.6", "-5.4 a 5.4"],
 ]),
 ('p', "Para um jogo em pé (retrato), troque os dois números: 900 × 1600 dá 9 metros por 16. Essa escolha é feita em **{N:Projet}** → **{N:Écran du jeu...}**."),
 ('tip', "Para esconder um objeto fora da tela, coloque X em 20: fica fora com os três tamanhos."),

 ('h2', "O centro de um objeto e os ângulos", 'objet'),
 ('img', 'essentiel_objets.png', "À esquerda, o centro de um objeto 2D. À direita, o sentido dos ângulos"),
 ('ul', [
  "**Em 2D, a posição é a do centro** do objeto, não a do canto. Ele gira e cresce em volta desse ponto.",
  "**0° aponta para a direita, 90° para cima.** Um ângulo positivo gira no sentido anti-horário.",
  "**Para tocar a borda**, pense na metade do objeto: com 2 metros de largura, ele toca a borda direita (X = 8) quando o X dele vale 7.",
  "**Para apoiá-lo em um chão**, some metade da altura dele à altura da parte de cima do chão.",
 ]),

 ('h2', "As posições em 3D", '3d'),
 ('img', 'essentiel_3d.png', "X para a direita, Y para cima, Z para o fundo. O ponto vermelho: a posição do cubo, embaixo"),
 ('ul', [
  "**X**: esquerda e direita. **Y**: a altura. **Z**: para o fundo (mais) ou na nossa direção (menos).",
  "**O chão fica na altura 0.**",
  "**Um cubo, uma bola ou um cilindro do YopNext** tem a posição embaixo: na altura 0, ele está apoiado no chão.",
  "**Um modelo GLB** mantém o ponto de origem escolhido pelo autor, muitas vezes entre os pés. 1 unidade do arquivo = 1 metro.",
  "**No Inspetor**, **{N:Position}** mostra X e Z. A altura muda com a seta verde.",
  "**Nos nós** como **{N:Placer à}** ou **{N:Déplacer de}**, o segundo número é Z em 3D. Para a altura, há **{N:Hauteur (3D)}**.",
  "**Em 3D, um objeto gira sobre si mesmo** como um pião. Visto de cima, um ângulo positivo gira no sentido horário.",
 ]),

 ('h2', "Que tamanho para minhas imagens?", 'taille-images'),
 ('table', ["Para", "Tamanho recomendado", "No jogo"], [
  ["Um fundo de tela cheia", "1600 × 900, ou 1920 × 1080", "16 × 9 m, ou 19.2 × 10.8 m"],
  ["Um personagem", "200 a 400 pixels de altura", "2 a 4 m"],
  ["Uma moeda, um objeto pequeno", "100 pixels", "1 m"],
 ]),
 ('ul', [
  "**Quando você coloca uma imagem**, o YopNext dá a ela primeiro 1.5 metro de comprimento, para caber na tela. Depois mude **{N:Largeur, hauteur}** no Inspetor.",
  "**Uma imagem pequena demais fica borrada** quando você aumenta. É melhor desenhar um pouco maior. Para pixel art, ligue **{N:Pixels nets}**: [ver o guia Retoque](guide:retouche).",
  "**Use imagens de tamanho razoável**: muitas imagens enormes enchem a memória do celular do jogador.",
 ]),

 ('h2', "Quem passa na frente?", 'devant'),
 ('p', "Em 2D, o **Z** do Inspetor não é uma distância: é a ordem de exibição. **O maior Z passa na frente.** Por exemplo, coloque o fundo em 0 e o herói em 10. Em 3D, o que conta é o lugar de verdade dos objetos."),

 ('h2', "Escrever um valor em um nó", 'valeurs'),
 ('ul', [
  "**Um número**: `12`, `2.5` ou `-3`. A vírgula também funciona: `2,5`.",
  "**Um cálculo** começa com `=`: `=score * 2`.",
  "**Um valor dentro de um texto** fica entre chaves: `{score}` mostra a pontuação.",
  "**Sim ou não** em um cálculo se escreve `yes` ou `no`.",
  "**A contagem começa em 1**: o primeiro item de uma lista é o número 1.",
  "**Um número ao acaso**: `=random(1, 6)` dá 1, 2, 3, 4, 5 ou 6.",
  "**As palavras dos cálculos são em inglês** em todos os idiomas. Estão todas em **{N:Outils}** → **{N:Formules (aide)...}**.",
 ]),
 ('tip', "Você não é obrigado a escrever cálculos: toque no pequeno losango verde ◆ de uma caixa para ligar um nó verde nela."),

 ('h2', "Os limites", 'limites'),
 ('table', ["O quê", "No máximo"], [
  ["Peso de um arquivo importado", "50 MB"],
  ["Arquivos importados de uma vez", "200"],
  ["Objetos em uma cena", "3000 (bem menos para o jogo continuar fluido)"],
  ["Nós em uma cena", "3000"],
  ["Triângulos de um modelo 3D", "300.000 (menos de 20.000 recomendados para um personagem)"],
  ["Animações em um modelo 3D", "200"],
  ["Vídeos tocando ao mesmo tempo", "4"],
  ["Músicas tocando ao mesmo tempo", "1 (já os sons podem se misturar)"],
 ]),

 ('h2', "O que o YopNext cria", 'exports'),
 ('table', ["Arquivo", "Para quem"], [
  ["`.apk`", "Um jogo para instalar no Android 8 ou mais recente. É criado com o YopNext no Android."],
  ["`.html`", "Um jogo em um só arquivo, que abre em um navegador."],
  ["`.exe`", "Um jogo para Windows 10 ou 11. É criado com o YopNext no PC."],
  ["`.zip`", "Seu projeto, para guardar em segurança ou dar a alguém que tem o YopNext."],
 ]),
 ('p', "Tudo fica no menu **{N:Projet}**: veja [Menu Projeto](guide:projet)."),

 ('h2', "As teclas do teclado em um jogo", 'clavier'),
 ('p', "Em um PC, estas teclas substituem os botões da tela:"),
 ('ul', [
  "**Setas**: esquerda, direita e joystick.",
  "**Espaço**: o botão Pulo.",
  "**Enter**: o botão Ação.",
 ]),

 ('h2', "Se não funcionar", 'souci'),
 ('ul', [
  "**Meu objeto sumiu**: talvez você tenha escrito pixels. X = 500 são 500 metros para a direita! Coloque **{N:Position}** de volta em 0 e 0.",
  "**Meu objeto desce em vez de subir**: no YopNext, subir é aumentar o Y.",
  "**Meu objeto está rápido demais**: uma velocidade de 200 são 200 metros por segundo. Experimente 4.",
  "**Meu modelo 3D é recusado**: leia a mensagem do YopNext. Muitas vezes falta um arquivo do modelo, ou o modelo é pesado demais ou está comprimido.",
  "**Meu modelo 3D está todo branco ou cinza**: provavelmente faltavam as imagens dele. Importe de novo escolhendo também as imagens, ou o `.zip` dele.",
  "**Minha imagem tem um fundo branco**: um JPG não tem transparência. Use um PNG.",
 ]),

 ('h2', "Para ir mais longe", 'plus'),
 ('p', "Para seus primeiros nós, leia [O básico com os nós](guide:bases). Para cada caixa do Inspetor, leia [Os ajustes de um objeto](guide:objet). Para imagens que se movem, leia [Criar uma animação](guide:animation)."),
]
