"""Guide « Créer un bruitage » (YopNext), en portugais (mêmes blocs que fr.py)."""
TITRE = "Criar um efeito sonoro para o seu jogo"
MENU = "Efeitos sonoros"
SOUS_TITRE = "Guia · com capturas de tela"
DESCRIPTION = "No YopNext, a ferramenta Efeitos sonoros cria os sons do seu jogo: laser, pulo, moeda, explosão… Você toca em um som, ouve, muda e coloca no jogo. 29 sons prontos e 435 sons reais gravados."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopNext, a partir da versão de teste 284."
PIED = "YopNext · a ferramenta Efeitos sonoros"
BLOCS = [
 ('h2', "Um som em três passos", 'rapide'),
 ('ol', [
  "Toque em **{N:Outils}** e depois em **{N:Bruitages...}**.",
  "Na lista da esquerda, toque em um som, por exemplo **{N:Laser}**: você o ouve na hora.",
  "Gostou? Toque em **{N:Créer le son}** e depois em **{N:Valider}**. Ele já está no seu projeto.",
 ]),
 ('img', 'menus/{langue}/outils.png', "O menu {N:Outils}: {N:Bruitages...} fica no grupo {N:Effets et sons}"),

 ('h2', "Escolher um som", 'choisir'),
 ('img', 'bruitages/{langue}/1.png', "À esquerda, a lista de sons. À direita, o desenho do som e os ajustes dele"),
 ('ul', [
  "Toque no nome de um grupo para abrir ou fechar: **{N:Tirs et coups}**, **{N:Personnage}**, **{N:Gagner et perdre}**, **{N:Boutons et menus}**, **{N:Décor (bruitage)|Décor}**.",
  "**{N:Au hasard}** inventa um som. Toque de novo no mesmo botão: vem outro.",
  "**{N:Varier un peu}** mantém o seu som, mas muda um pouquinho.",
  "**{N:▶ Écouter}** toca o som de novo. Você também pode tocar no desenho dele.",
  "**↶** e **↷** desfazem ou refazem: você não perde nada ao experimentar.",
 ]),
 ('tip', "Em um celular em pé, a lista e os ajustes não aparecem juntos: passe de uma para os outros com **{N:Choisir}** e **{N:Régler}**."),

 ('h2', "Mudar o som", 'regler'),
 ('p', "Deslize um controle e solte: você ouve o resultado."),
 ('ul', [
  "**{N:Quel son ?}**: do que o som é feito. Por exemplo, **{N:Console (son)|Console}** para um videogame antigo, **{N:Souffle}** para vento ou uma explosão, **{N:Métal (son)|Métal}** para um sino.",
  "**{N:Hauteur (bruitage)|Hauteur}**: grave ou agudo.",
  "**{N:Glissement (bruitage)|Glissement}**: o som sobe (um pulo) ou desce (um laser).",
  "**{N:Durée (bruitage)|Durée}**: curto ou longo.",
  "**{N:Souffle mélangé}**: acrescenta ruído, para um som mais sujo.",
  "**{N:Vibrato (la note tremble)}**: a nota treme.",
 ]),

 ('h2', "Onde se ouve?", 'lieu'),
 ('p', "Abaixo dos controles, **{N:Où l'entend-on ?}** coloca o som em algum lugar, com um só toque: **{N:Petite pièce}**, **{N:Grotte}**, **{N:Au loin}**, **{N:Radio}**, **{N:Sous l'eau}**, **{N:Derrière un mur}**, **{N:Console rétro}** ou **{N:Robot}**. **{N:Sans effet}** tira tudo."),

 ('h2', "Os sons reais gravados", 'vrais'),
 ('p', "Bem no fim da lista, toque em **{N:Télécharger}**: chegam 435 sons reais (impactos, passos, vozes…). Você só precisa de Internet uma vez."),
 ('img', 'bruitages/{langue}/3.png', "Os {N:Vrais sons enregistrés} e os botões de {N:Où l'entend-on ?}"),
 ('ul', [
  "**{N:Hauteur (demi-tons)}**: mais grave ou mais agudo.",
  "**{N:Vitesse (bruitage)|Vitesse}**: mais lento ou mais rápido.",
  "**{N:Couper le début}** e **{N:Couper la fin}**: fique só com a parte boa.",
 ]),
 ('tip', "O campo **{N:Chercher}** encontra um som pelo nome. Os sons reais têm nomes em inglês: experimente `wood` (madeira), `metal` ou `glass` (vidro)."),

 ('h2', "Todos os ajustes", 'tout'),
 ('p', "Você não precisa deles para fazer bons sons. Se quiser ir mais longe, toque em **{N:Tous les réglages}** e depois no nome de uma parte para abri-la."),
 ('img', 'bruitages/{langue}/2.png', "{N:Tous les réglages}: a palavra {N:réglé} mostra as partes que você mudou"),
 ('ul', [
  "**{N:Le son de départ}**: por exemplo, **{N:Saut de note (demi-tons)}**, o pequeno “plim” mais agudo de uma moeda.",
  "**{N:Le volume au fil du son}**: ele começa de repente ou aos poucos, some rápido ou devagar.",
  "**{N:Un 2e son mélangé}**: dois sons ao mesmo tempo, para um barulho mais rico.",
  "**{N:Filtre (son)|Filtre}**: mais abafado, mais fino ou como no telefone.",
  "**{N:Effets (son)|Effets}**: a sala, o eco, a distorção, o som retrô.",
  "**{N:Répéter (son)|Répéter}**: o som toca várias vezes, como passos.",
  "**{N:Pour finir}**: o volume e **{N:Jouer à l'envers}**.",
 ]),

 ('h2', "Ouvir no jogo", 'jeu'),
 ('p', "O seu som está nos **{N:Assets}**, pasta **{N:Sons}**. Para tocá-lo, use o nó **{N:Jouer un son}** e escolha o seu som na lista dele."),
 ('img', 'bases/{langue}/jouer_son.png', "A cada toque no botão, ouve-se o som"),
 ('p', "Está começando com os nós? Leia [Tocar um som](guide:bases#jouer-son)."),

 ('h2', "Mexer em um som já feito", 'modifier'),
 ('ol', [
  "Toque em **{N:Outils}**, depois em **{N:Assets...}**, e abra a pasta **{N:Sons}**.",
  "Escolha o seu som e toque em **{N:Modifier}**. Todos os ajustes dele voltam.",
  "Mude o som e depois toque em **{N:Créer le son}** e **{N:Valider}**.",
 ]),
 ('p', "Mesmo nome: o som novo substitui o antigo, em todo o seu jogo. Outro nome: você fica com os dois."),
 ('tip', "Os seus sons também estão na ferramenta, no grupo **{N:Mes bruitages}**."),

 ('h2', "Se não funcionar", 'souci'),
 ('ul', [
  "**{N:Modifier} recusa o meu som**: ele não foi feito com esta ferramenta. Só dá para mudar os sons criados aqui.",
  "**A ferramenta diz que falta o módulo**: o seu som parte de um som real gravado. Toque em **{N:Télécharger}** na lista. No jogo, o som funciona mesmo sem o módulo.",
  "**Quero um som mais longo**: um efeito sonoro dura no máximo 12 segundos. Para uma música, leia [Música](guide:musique).",
 ]),
]
