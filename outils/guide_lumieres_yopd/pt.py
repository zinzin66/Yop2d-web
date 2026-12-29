"""Guide « Régler les lumières » (YopNext), langue : pt. Mise en forme : voir outils/generer_yopd.py."""
TITRE = "Ajustar as luzes em 2D e em 3D no YopNext"
MENU = "Ajustar as luzes"
SOUS_TITRE = "Guia · com capturas"
DESCRIPTION = "Fazer a noite, colocar uma lâmpada e mudar a força dela no YopNext, em 2D e em 3D, no editor ou com nós, com imagens."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopNext, a partir da versão de teste 276."
PIED = "YopNext · Ajustar as luzes"
BLOCS = [
 ('h2', "Em 2D: a noite e os objetos que iluminam", '2d'),
 ('p', "Em 2D, tudo está iluminado no início. Primeiro faça a noite, depois escolha os objetos que iluminam."),
 ('img', 'lumieres_1.jpg', "O herói ilumina a 4 metros, o fogo a 2,5 metros"),
 ('img', 'lumieres/{langue}/nuit_2d.png', "A noite cai, depois o herói ilumina ao redor dele"),
 ('ul', [
  "**{N:Obscurité}**: `0` = dia claro, `100` = tudo preto. Experimente `85`.",
  "**{N:Lumière}**: escolha o objeto que ilumina e depois a distância em metros. `2` = luz pequena, `8` = luz grande, `0` = apagada.",
 ]),
 ('tip', "A luz segue o objeto. Para várias lâmpadas, coloque um nó **{N:Lumière}** por objeto. Para mudá-la durante o jogo, use este nó de novo com outro número."),
 ('h2', "Em 3D: colocar uma lâmpada", 'lampe'),
 ('p', "Toque em **{N:+ Ajouter...}** e abra a família **{N:Lumières}**:"),
 ('ul', [
  "**{N:Lampe}**: ilumina tudo ao redor dela.",
  "**{N:Torche}**: igual, com uma chama, e a luz treme um pouco.",
  "**{N:Projecteur}**: ilumina em uma direção. Gire o objeto para apontar. O menu **{N:Effet}** oferece **{N:Vers l'avant}**, **{N:Vers le bas}** ou **{N:Spectacle (tache nette, ombres)}**.",
 ]),
 ('p', "Depois toque na sua lâmpada. Na janela **{N:Réglages}**:"),
 ('ul', [
  "**{N:Couleur}**: dá a cor **e a força** da luz. Uma cor clara ilumina muito, uma cor escura ilumina pouco.",
  "**{N:Largeur, hauteur, profondeur}**: quanto maior o objeto, mais longe ele ilumina. Toque em **{N:▶  Jouer}** para ver bem o resultado.",
 ]),
 ('img', 'lumieres_2.jpg', "A mesma lâmpada com três cores: `#ffffff`, `#808080` e `#303030`"),
 ('h2', "Em 3D: fazer a noite", 'nuit-3d'),
 ('p', "Em pleno dia, quase não se vê uma lâmpada. Abra **{N:Réglages de la scène}**, aba **{N:Ambiance}**:"),
 ('ul', [
  "**{N:Force}** (parte **{N:Soleil}**): diminua. `0` = sem sol.",
  "**{N:Lumière générale}**: escolha uma cor muito escura, por exemplo um azul-noite.",
 ]),
 ('h2', "Em 3D: mudar a lâmpada durante o jogo", 'jeu'),
 ('p', "O nó **{N:Changer la couleur}** também muda a luz da lâmpada. Aqui, você toca na lâmpada e ela ilumina menos:"),
 ('img', 'lumieres/{langue}/lampe_couleur.png', "Um toque diminui a lâmpada"),
 ('ul', [
  "`#ffffff`: a força máxima, em branco.",
  "`#808080`: mais fraca.",
  "`#303030`: muito fraca.",
  "`#000000`: apagada.",
 ]),
 ('tip', "Para uma luz quente, experimente `#ffb060`, depois `#805830` para a mesma, mais fraca."),
 ('p', "Para diminuir a luz em várias etapas, coloque um nó **{N:Attendre}** entre duas cores:"),
 ('img', 'lumieres/{langue}/lampe_douce.png', "A lâmpada diminui em duas etapas"),
 ('p', "Os nós **{N:Cacher}** e **{N:Montrer}** também apagam e acendem a lâmpada, mas o objeto desaparece junto com a luz."),
 ('h2', "Uma lâmpada que pisca com defeito", 'gresille'),
 ('p', "A lâmpada ilumina ora muito, ora pouco, ao acaso, como uma lâmpada velha:"),
 ('img', 'lumieres/{langue}/gresille.png', "Dez vezes por segundo, o YopNext sorteia: forte ou fraca"),
 ('ul', [
  "**{N:Répéter toutes les}**: `0.1` segundo, e `0` vezes para nunca parar. Ligue a saída **{N:chaque}**.",
  "**{N:Une chance sur 100}**: em `70` % das vezes, a lâmpada ilumina muito (saída **{N:oui}**). Senão, ilumina pouco (saída **{N:non}**).",
  "Para uma lâmpada quase quebrada, coloque `40` %. Para apagões completos, coloque `#000000` no lugar de `#303030`.",
 ]),
 ('tip', "Para uma chama que treme, use o objeto **{N:Torche}**: ele faz isso sozinho, sem nós."),
 ('h2', "Se não funcionar", 'souci'),
 ('ul', [
  "**A lâmpada 3D não ilumina nada**: a cena está clara demais ou o cenário está longe demais. Faça a noite ou aumente a lâmpada.",
  "**Em 2D, o nó {N:Lumière} não faz nada**: falta o nó **{N:Obscurité}**, ou ele está em `0`.",
  "**A lâmpada não é forte o bastante**: o branco `#ffffff` é o máximo. Coloque uma segunda lâmpada ao lado.",
  "**{N:Halo lumineux} não ilumina o cenário**: é só um brilho desenhado ao redor do objeto.",
 ]),
 ('h2', "Para ir mais longe", 'plus'),
 ('p', "Leia também [Ajustes da cena](guide:scene) · [O básico com os nós](guide:bases)"),
]
