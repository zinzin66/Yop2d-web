TITRE = "Fazer um carro para dirigir no YopNext"
MENU = "Fazer um carro (3D)"
SOUS_TITRE = "Guia · com capturas"
DESCRIPTION = "Um carro 3D que acelera, freia, derrapa e salta no YopNext, sem nenhum nó: os comandos, os 5 modelos, os ajustes, o seu próprio modelo 3D."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopNext, a partir da versão de teste 282. As capturas estão em francês."
PIED = "YopNext · Fazer um carro (3D)"
BLOCS = [

 ('h2', "O carro já pronto", 'prete'),
 ('ol', [
  "Em uma cena 3D, toque em **{N:+ Ajouter...}** e depois em **{N:Voiture}**.",
  "Toque em **{N:▶  Jouer}**. Ele anda **sem nenhum nó**, e a câmera o segue.",
 ]),
 ('img', 'voiture_1.jpg', "O projeto de teste: o caminhãozinho, seus comandos e um velocímetro"),

 ('h2', "Dirigir", 'conduire'),
 ('ul', [
  "**{N:Accélérer}**: ele avança. **{N:Freiner}**: ele freia. Mantenha o dedo: ele dá ré.",
  "**<** e **>**: ele vira.",
  "**{N:Frein à main}** em uma curva: ele derrapa.",
  "No PC: as setas do teclado, e a barra de espaço para o freio de mão.",
 ]),
 ('img', 'voiture_2.jpg', "Uma curva com {N:Frein à main}: ele desliza e deixa marcas"),

 ('h2', "Os ajustes", 'reglages'),
 ('p', "Escolha o carro. Em **{N:Réglages}**, parte **{N:Comportement}**, toque em **{N:Réglages...}**."),
 ('img', 'voiture_3.jpg', "O modo de se mover {N:Voiture} e seus ajustes"),
 ('ul', [
  "**{N:Commandes}**: **{N:Flèches et pédales}**, **{N:Joystick et pédales}**, **{N:Joystick seul}** (cima = acelerar, baixo = frear) ou **{N:Pencher l'appareil}**.",
  "**{N:Modèle}**: **{N:Petite voiture}**, **{N:Voiture de course}**, **{N:Tout-terrain}**, **{N:Camion}** ou **{N:Kart}**. Preenche os seis números de uma vez.",
  "**{N:Adhérence (%)}**: quanto menor o número, mais ele desliza.",
  "**{N:Suspension (%)}**: número pequeno = macia, ele balança. Número grande = dura.",
  "**{N:Braquage (°)}**: quanto maior o número, mais fechada é a curva.",
  "**{N:Se remet sur ses roues}**: se capotar, ele se endireita sozinho depois de 2 segundos.",
 ]),
 ('tip', "Escolha primeiro o modelo e depois mude os números: um novo modelo troca todos eles."),

 ('h2', "Com o seu próprio modelo 3D", 'modele'),
 ('ol', [
  "Importe o seu modelo e coloque-o na cena.",
  "Em **{N:Réglages}**, parte **{N:Comportement}**, escolha **{N:Voiture}**.",
 ]),
 ('p', "As rodas giram se forem peças separadas cujo nome começa com `wheel` ou `roue`. Se não, o carro anda mesmo assim, mas as rodas ficam paradas."),

 ('h2', "Um carro sem jogador", 'seule'),
 ('p', "Coloque **{N:Commandes}** em **{N:Aucune}**: o carro fica estacionado. Para ele andar sozinho, ligue **{N:Au démarrage}** ao nó **{N:Avancer}**: 5 = 5 metros por segundo, ou seja, 18 km/h."),

 ('h2', "Barulho, poeira e velocímetro", 'bruit'),
 ('ul', [
  "**{N:Son du moteur...}**: o barulho do motor, desligado no início. Leia [Motor, poeira e marcas](guide:objet#moteur).",
  "**{N:Poussière et traces...}**: já ligado no carro pronto.",
  "**{N:Compteur de vitesse}**: adicione-o à sua cena HUD. Ele mostra a velocidade do objeto que a câmera segue.",
 ]),
 ('img', 'voiture_4.jpg', "Ele salta da rampa"),

 ('h2', "Se não funcionar", 'souci'),
 ('ul', [
  "**{N:Voiture} não está na lista**: só existe em uma cena 3D.",
  "**Ele vai para trás quando acelero**: a frente do seu modelo está do lado errado. Vire-o em um programa 3D, ou use outro.",
  "**Ele atravessa uma parede**: ajuste a parede para **{N:Solide (ne bouge pas)}**.",
  "**A câmera não o segue**: em **{N:Réglages de la scène...}**, parte **{N:Caméra}**, escolha-o em **{N:Suivre l'objet}**.",
  "**O carro de um projeto antigo não derrapa**: ele ainda é um personagem. Em **{N:Comportement}**, escolha **{N:Voiture}**.",
 ]),

 ('h2', "Para ir mais longe", 'plus'),
 ('p', "Em **{N:Exemples}**, abra o projeto on-line “Teste de carro”: uma rampa, um slalom, caixas e lombadas. Leia também [Câmera de uma cena 3D](guide:camera-3d) e [Comportamento](guide:comportement)."),
]
