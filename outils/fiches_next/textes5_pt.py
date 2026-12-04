# Glossário e solução de problemas do Yop2D Next : português do Brasil (mesmas chaves que F5["en"] em textes5.py).
F5 = dict(
 glo_t="As palavras do Yop2D (glossário) | Yop2D",
 glo_d="Tag, variável, cena, HUD, nó, evento… Todas as palavras do Yop2D explicadas de forma simples, com um exemplo.",
 glo_h1="As palavras do Yop2D",
 glo_c=["As palavras do Yop2D", "Tag, variável, cena, HUD… explicados de forma simples."],
 glo_i="Uma palavra está te travando? Aqui estão as palavras que você encontra no Yop2D, explicadas em duas linhas, com um exemplo.",
 glo_h_jeu="Seu jogo", glo_h_obj="Os objetos", glo_h_noe="Os nós", glo_h_fin="Compartilhar seu jogo",
 jeu=[
  "**Projeto**: seu jogo inteiro (as cenas, as imagens, os sons, os nós). Você o encontra em “Meus projetos”.",
  "**{N:Scène}**: uma tela do seu jogo. Exemplo: um menu, a fase 1, a fase 2, uma tela “Você perdeu”.",
  "**{N:Scène de départ du jeu}**: a cena que abre quando o jogo começa. Ela tem uma ★ na lista de cenas.",
  "**HUD**: uma cena colocada **por cima** do jogo, para o que fica sempre na tela: pontuação, vidas, botões. Ela abre com **{N:ouvrir_hud}**.",
  "**Coordenadas x e y**: o lugar de um objeto. **x** vai da esquerda para a direita, **y** de cima para baixo (y maior = mais embaixo).",
 ],
 obj=[
  "**{N:Objet}**: tudo o que você coloca em uma cena: uma imagem, um texto, um botão, um joystick, uma forma…",
  "**{N:Inspecteur}**: o painel que mostra os ajustes do objeto selecionado: nome, tamanho, cor, imagem, tag…",
  "**Comportamento**: o jeito como um objeto se move sozinho, escolhido em **{N:comp_bouton}**. Exemplo: **{N:comp_plateforme}**, **{N:comp_sol}**, **{N:comp_patrouille}**.",
  "**Tag**: uma família de objetos. Todas as moedas têm a tag **piece**: um só nó funciona para todas. Linha **{N:Tag (famille d'objets)}** do Inspetor.",
  "**Animação**: uma sequência de imagens que dá vida a um objeto (andar, pular…). Os personagens da **{N:Bibliothèque}** vêm com suas animações.",
  "**{N:Bibliothèque}**: as imagens, sons e músicas prontos do Yop2D, livres para usar nos seus jogos.",
  "**Modelo e cópia**: um objeto escondido que serve de modelo; o jogo faz **cópias** dele durante a partida (tiros, inimigos que aparecem…).",
  "**Prefab**: um objeto pronto (com suas imagens e seus nós) que você adiciona ao seu projeto, como um botão animado ou uma barra de vida.",
 ],
 noe=[
  "**{N:Blueprint}**: a tela onde você liga os nós. É o “cérebro” da cena.",
  "**Nó**: um bloco que faz uma única coisa: “{N:jouer_son}”, “{N:detruire_objet}”, “{N:ajouter_variable}”…",
  "**Evento**: o nó que **dá início** a uma corrente: “{N:NoeudEventStart}”, “{N:NoeudEventClicObjet}”, “{N:tag}”, “{N:img}”…",
  "**Fio (ligar)**: a linha entre dois nós. A saída de um nó vai para a entrada do seguinte: eles rodam nessa ordem.",
  "**Saída**: um nó pode ter várias saídas. Exemplo: “{N:si_variable}” tem **{N:si_variable>port_vrai}** e **{N:si_variable>port_faux}**.",
  "**{N:Variable}**: uma caixa que guarda um número ou um texto: a pontuação, as vidas, o dinheiro. Ela muda com “{N:ajouter_variable}” ou “{N:modifier_variable}”.",
  "**Fórmula**: um valor calculado, que começa com **=**. Exemplo: `=score` escreve o valor da variável score, `=score + 1` soma 1.",
  "**{N:L'objet impliqué (l'objet touché)}**: o objeto que acabou de disparar o evento. Exemplo: a moeda que o herói acabou de tocar.",
 ],
 fin=[
  "**APK**: o arquivo de um app Android. Seu jogo vira um app de verdade para instalar (veja [Criar o APK](guide:faire-apk)).",
  "**Jogo web (HTML)**: seu jogo em um único arquivo que roda no navegador (veja [Um jogo web para compartilhar](guide:faire-jeu-web)).",
 ],
 glo_tip="Procurando como fazer alguma coisa? As [receitas “Como fazer…?”](comment-faire.html) mostram os passos, um por um.",
 dep_t="Meu jogo não funciona: as soluções | Yop2D",
 dep_d="Nada acontece, o contato não funciona, a variável não volta a zero… Os problemas mais comuns no Yop2D e como resolvê-los.",
 dep_h1="Meu jogo não funciona: as soluções",
 dep_c=["Meu jogo não funciona", "Os problemas mais comuns e como resolvê-los."],
 dep_i="Os problemas que os iniciantes mais encontram, e como resolvê-los. Procure o que parece com o seu.",
 pb=[
  ["Nada acontece quando eu jogo", [
   "Cada corrente de nós precisa **começar com um evento** (“{N:NoeudEventStart}”, “{N:NoeudEventClicObjet}”…). Um nó sozinho, ligado a nada, não faz nada.",
   "Confira se você está no **{N:Blueprint} da cena certa**: cada cena tem o seu.",
   "Confira os **fios**: a saída do nó anterior precisa ir para a entrada do seguinte.",
  ]],
  ["O contato entre dois objetos não funciona", [
   "A tag precisa estar escrita **exatamente igual** no Inspetor e em “{N:tag}”: nenhuma maiúscula a mais, nenhum espaço, nenhum acento diferente.",
   "Várias tags para um objeto? Separe-as com uma **vírgula**: `ennemi, danger`.",
   "O contato só dispara **no início** do contato: se os dois objetos já se tocam no começo, nada acontece.",
  ]],
  ["O texto mostra “score” em vez do número", [
   "Escreva **`=score`** com o sinal **=** na frente: sem ele, o Yop2D escreve a palavra do jeito que está.",
  ]],
  ["A variável não volta a zero quando eu recomeço", [
   "“{N:recommencer_scene}” coloca os objetos de volta no lugar, mas **não as variáveis do jogo**.",
   "Logo antes, adicione “{N:modifier_variable}” para voltar a variável ao seu valor inicial (veja [Uma barra de vida](guide:faire-barre-vie)).",
  ]],
  ["Os botões param de responder durante a pausa", [
   "Durante a pausa, a cena do jogo não reage mais. Os botões precisam estar em um **HUD**, uma cena colocada por cima do jogo (veja [Um menu de pausa](guide:faire-pause)).",
  ]],
  ["Meu personagem atravessa o chão", [
   "O chão precisa ter o comportamento **{N:comp_sol}** (em **{N:comp_bouton}**).",
   "O personagem precisa ter um comportamento que conheça o chão: **{N:comp_plateforme}**.",
  ]],
  ["Meu personagem não se move com o joystick", [
   "Precisa haver um objeto **{N:fa_joystick}** na cena (**{N:Ajouter}** → **{N:Interactifs}** → **{N:fa_joystick}**).",
   "O personagem precisa ter o comportamento **{N:comp_plateforme}** ou **{N:comp_dessus}**, com a linha **{N:comp_commandes}** em **{N:comp_joystick}**.",
  ]],
  ["Minhas cópias não aparecem", [
   "Em “{N:generer_clone}”, o **{N:Objet}** é onde a cópia aparece, e o **{N:Objet B}** é o modelo a copiar.",
   "O modelo pode estar escondido (**{N:Visible en jeu}** desmarcado): as cópias ficam visíveis.",
  ]],
  ["Meu jogo começa na cena errada", [
   "Toque de novo na cena certa na lista e depois em **{N:Scène de départ du jeu}**: uma ★ aparece ao lado dela.",
  ]],
  ["O jogo fica lento ou uma ação se repete sem parar", [
   "“{N:img}” roda cerca de 60 vezes por segundo: não coloque ali um nó que cria objetos ou toca um som.",
   "Para fazer algo de vez em quando, use “{N:repeter}” (veja [Um cronômetro](guide:faire-minuteur)).",
  ]],
 ],
 dep_ia="Não achou? Descreva seu problema para uma IA com o guia [Pedir ajuda a uma IA](guide:aide-ia), ou faça sua pergunta no Discord.",
 dep_glo="Uma palavra que você não entende? Veja [As palavras do Yop2D](guide:glossaire).",
)
