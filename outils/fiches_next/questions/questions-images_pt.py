# Perguntas sobre imagens, animações e ferramentas de desenho : português do Brasil (mesma forma que T["en"] em questions-images.py ; os {N:...} ficam como estão).
T = {
 "titre_page": "Perguntas sobre imagens, animações e ferramentas de desenho | Yop2D Next",
 "description": "Criar uma animação, cortar uma folha de sprites, tirar o fundo da imagem, pixel art nítido, tiles, parallax, sombra, desfoque: as respostas no Yop2D Next.",
 "h1": "Perguntas sobre imagens, animações e ferramentas de desenho",
 "carte": ["Imagens e animações", "Animações, folhas de sprites, fundos, tiles, pixel art…"],
 "blocs": [
  ["p", "Respostas curtas para as perguntas sobre **imagens**, **animações** e as **ferramentas de desenho** do Yop2D Next. Os nomes em **negrito** são os que você vê na tela."],
  ["tip", "Uma palavra que você não entende? Veja [As palavras do Yop2D](guide:glossaire)."],
  ["h2", "Como faço uma animação (andar, pular)?", "creer-animation"],
  ["bloc", [["ol", [
   "Toque em **{N:Ajouter}** → **{N:Outils}** → **{N:Animations}**.",
   "Toque em **+** e dê um nome à animação (por exemplo **hero_walk**).",
   "Toque em **{N:+ Ajouter des images (plusieurs d'un coup)}**: escolha as imagens na ordem (em **{N:Projet}**, na Biblioteca ou em **{N:Importer depuis la tablette}**) e depois **{N:Valider}**.",
   "Mais rápido: um personagem da **{N:Bibliothèque Yop2D Next}** colocado \"com as suas animações\", uma folha de sprites cortada (próxima pergunta) ou a **{N:Atelier personnage}**.",
   "Para ela tocar: um comportamento (pergunta \"dar nome às animações\") ou o nó **{N:Jouer l'animation}**."]]]],
  ["h2", "Como transformo uma folha de sprites em animação?", "planche-animation"],
  ["bloc", [["ol", [
   "Toque em **{N:Ajouter}** → **{N:Outils}** → **{N:Découper une planche}** e depois escolha a imagem grande (ou importe ela).",
   "Ajuste **{N:Colonnes}** e **{N:Lignes}**: o Yop2D já sugere um número. Os quadrados vazios são pulados.",
   "Escolha **{N:Une animation par ligne}** (o Yop2D sugere nomes como walk_down, walk_left; toque em ✎ para mudar) ou **{N:Choisir les images à la main}** (toque nos quadrados na ordem).",
   "Toque no botão **Criar…** (o número de animações está escrito nele): as animações aparecem em **{N:Animations}** e no nó **{N:Jouer l'animation}**.",
   "Também: painel **{N:RESSOURCES}**, aba **{N:Fichiers}**, toque na imagem → **{N:Découper en animations}**."]]]],
  ["h2", "Como dou nome às animações para elas tocarem sozinhas?", "noms-animations"],
  ["bloc", [["ul", [
   "Com **{N:Personnage de plateforme}**: coloque **idle**, **walk**, **jump**, **climb** ou **crouch** no nome (as palavras em francês repos, marche, saut, grimpe, accroupi também funcionam).",
   "Com **{N:Personnage vu de dessus}**: coloque também a direção, por exemplo **walk_up**, **walk_down**, **walk_left**, **walk_right**.",
   "Vários personagens? Comece com o nome do objeto: **hero_walk**, **villain_walk**.",
   "Para conferir: **{N:⚙ Comportement de l'objet}**, parte **{N:ANIMATIONS JOUÉES TOUTES SEULES}**. Toque em uma linha para escolher você mesmo uma animação; **{N:(automatique, par le nom)}** volta a escolher pelo nome.",
   "Receita completa: [Animação que segue o movimento](guide:faire-animations)."]]]],
  ["h2", "Como toco uma animação com um nó?", "jouer-animation-noeud"],
  ["bloc", [["ul", [
   "Nó **{N:Jouer l'animation}**: escolha o objeto, a animação, a velocidade dela (imagens por segundo) e se ela fica em loop. Exemplo: **{N:Au démarrage}** → **{N:Jouer l'animation}**.",
   "**{N:Arrêter l'animation}** volta para a primeira imagem; **{N:Pause de l'animation}** e **{N:Reprendre l'animation}** congelam e fazem ela voltar; **{N:Vitesse de l'animation}** deixa ela mais lenta ou mais rápida.",
   "Uma animação começada por um nó passa na frente das animações automáticas do comportamento enquanto toca (bom para um ataque)."]]]],
  ["h2", "Como tiro o fundo de uma imagem?", "effacer-fond"],
  ["bloc", [["ol", [
   "Toque em **{N:Ajouter}** → **{N:Outils}** → **{N:Retoucher une image}** e escolha a imagem. Ou toque no objeto e depois em **{N:Retoucher l'image…}** no Inspetor.",
   "Ferramenta **{N:Effacer le fond}**: toque no fundo, ele fica transparente. Ajuste a **{N:Tolérance}** se sobrarem bordas.",
   "Termine com a **{N:Gomme}** e depois **{N:Rogner les bords vides}** para tirar o espaço vazio em volta.",
   "**{N:Enregistrer}** substitui a imagem (os objetos que usam ela mudam também); **{N:Enregistrer une copie}** guarda a original."]]]],
  ["h2", "Por que o meu pixel art está borrado?", "pixel-art-flou"],
  ["bloc", [["ul", [
   "Uma imagem pequena que é aumentada fica suavizada: os pixels ficam borrados.",
   "Botão **{N:Menu}** → **{N:Réglages du jeu}** → marque **{N:Pixel art : pixels nets}** e depois **{N:Valider}**. Os pixels continuam quadradinhos nítidos.",
   "Esse ajuste vale para o projeto inteiro: deixe desmarcado se as suas imagens forem desenhadas em alta definição."]]]],
  ["h2", "Como pinto grama e flores com o dedo?", "peindre-herbe"],
  ["bloc", [["ol", [
   "Em uma cena 2D, toque em **{N:Ajouter}** → **{N:Outils}** → **{N:Pinceau de décor}**.",
   "**{N:Ajouter des images…}**: grama, flores, pedrinhas. Toque em uma ou em várias (elas se misturam).",
   "Um dedo = pintar, dois dedos = mover e dar zoom. **{N:Gomme}** para apagar. Escolha **{N:Devant}** ou **{N:Derrière}** os personagens.",
   "Toque em **{N:Terminé}**: tudo o que você pintou vira um único objeto **{N:Décor peint}**. Ele não bloqueia nada, a não ser que você marque **{N:Bloque les personnages}**."]]]],
  ["h2", "Como faço uma árvore balançar com o vento?", "arbre-vent"],
  ["bloc", [["ol", [
   "Toque em **{N:Ajouter}** → **{N:Outils}** → **{N:Animer un décor}** e depois escolha a imagem da árvore (ou de uma bandeira, uma chama…).",
   "Etapa **{N:1 Squelette}**: **{N:Poser pour moi}** coloca correntes de ossos. O 1º ponto fica preso, a ponta é o que mais se mexe.",
   "Etapa **{N:3 Animer}**: escolha o movimento (**{N:Balancer au vent}**, **{N:Drapeau, tissu}**, **{N:Flamme, bougie}**…).",
   "Etapa **{N:4 Dans le jeu}**: marque **{N:Bouge dès le départ du jeu}** (senão ela fica parada) e depois **{N:Poser dans la scène}**."]]]],
  ["h2", "Como faço um mapa de tiles?", "decor-tuiles"],
  ["bloc", [["ol", [
   "Em uma cena 2D, toque em **{N:Ajouter}** → **{N:Décors}** → **{N:Décor en tuiles}**: a janela **{N:Configurer les tuiles}** abre.",
   "**{N:Changer d'image}**: escolha a imagem cheia de tiles. Confira **{N:Taille d'une case}** (o Yop2D muitas vezes adivinha) e o **{N:Taille de la carte (en cases)}**.",
   "**{N:Marquer les tuiles solides}**: toque nos tiles que bloqueiam o jogador (chão, paredes), eles ficam laranja. Depois **{N:Valider}**.",
   "No Inspetor, toque em **{N:Peindre}**: coloque os tiles com o dedo (**{N:Gomme}**, **{N:Rectangle}**, **{N:Remplir}**, **{N:Pipette}**)."]]]],
  ["h2", "Como importo um nível feito com o Tiled?", "niveau-tiled"],
  ["bloc", [["ul", [
   "Coloque o nível (.tmx ou .tmj) e as imagens dos tiles dele em um **.zip**.",
   "Em uma cena 2D: **{N:Ajouter}** → **{N:Fichiers}** → **{N:Niveau Tiled}** e depois escolha o zip.",
   "Cada camada de tiles vira um **{N:Décor en tuiles}**. Os tiles com uma propriedade \"solid\" ou \"collision\" ficam sólidos. As camadas de objetos viram zonas, com o tipo delas como tag."]]]],
  ["h2", "Como faço um objeto se mexer em etapas (movimento)?", "mouvement-etapes"],
  ["bloc", [["ol", [
   "Toque em **{N:Ajouter}** → **{N:Outils}** → **{N:Créer un mouvement}** e depois escolha o **{N:Objet de la scène}** que vai se mexer.",
   "Toque em **{N:+ Étape}** e depois arraste o objeto para onde ele deve estar nessa etapa. Ajuste **{N:Durée jusqu'à l'étape suivante}** e o **{N:Allure}** (giro, tamanho, transparência também).",
   "**{N:Voir}** mostra o resultado; **{N:Boucle}** faz recomeçar. Toque em **{N:Enregistrer}** e dê um nome.",
   "No **{N:Blueprint}**: **{N:Jouer le mouvement (étapes)}** (objeto + nome do movimento). **{N:Arrêter le mouvement}** para o objeto onde ele está.",
   "Para uma plataforma simples que vai e volta: [Uma plataforma que se move](guide:faire-plateforme-mobile)."]]]],
  ["h2", "Como faço um fundo que passa mais devagar (parallax)?", "fond-parallaxe"],
  ["bloc", [["ul", [
   "Você precisa de uma câmera que se mexe: [Uma câmera que segue o herói](guide:faire-camera).",
   "Depois **{N:Au démarrage}** → **{N:Défilement du décor (profondeur)}**: escolha o objeto do fundo (montanhas, céu) e escreva **0.5**. Ele passa na metade da velocidade: parece longe.",
   "**1** = normal; menor = mais longe (**0** = grudado na tela); maior que 1 = na frente, em primeiro plano.",
   "Coloque um nó para cada camada do fundo (por exemplo 0.2 para o céu, 0.5 para as montanhas)."]]]],
  ["h2", "Como coloco uma sombra embaixo de um objeto?", "ombre-objet"],
  ["bloc", [["ul", [
   "Nó **{N:Ombre sous l'objet}**: uma sombra suave embaixo do objeto, que segue ele quando ele se mexe. Exemplo: **{N:Au démarrage}** → **{N:Ombre sous l'objet}** no herói.",
   "Você ajusta a força, a largura e a altura dela. Para tirar: o mesmo nó com **não**.",
   "Com um tag, todos os objetos do tag ganham a sombra de uma vez."]]]],
  ["h2", "Como deixo uma imagem desfocada (fundo)?", "image-floue"],
  ["bloc", [["ul", [
   "Nó **{N:Flou de l'objet}**: um desfoque leve (3 a 6) no cenário que está longe dá profundidade. **0** = nítido de novo. Com um tag, o grupo inteiro fica desfocado.",
   "Para um desfoque que fica sempre, dentro da própria imagem: **{N:Retoucher une image}** → **{N:Contour, ombre, flou…}** → **{N:Flou}**."]]]],
  ["tip", "Para um herói que anda, pula e para com a animação certa: [Animação que segue o movimento](guide:faire-animations)."]
 ]
}
