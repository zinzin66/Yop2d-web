# Perguntas sobre sons, música e vídeo : português do Brasil (mesma forma que T["en"] em questions-sons.py ; os {N:...} ficam como estão).
T = {
 "titre_page": "Perguntas sobre sons, música e vídeo | Yop2D Next",
 "description": "Criar sua própria música e efeitos sonoros, parar ou trocar a música, um botão sem som, som mais alto de perto, um vídeo no jogo: as respostas no Yop2D Next.",
 "h1": "Perguntas sobre sons, música e vídeo",
 "carte": ["Sons, música e vídeo", "Criar música e efeitos sonoros, tirar o som, colocar um vídeo…"],
 "blocs": [
  ["p", "Respostas curtas para as perguntas sobre **sons**, **música** e **vídeo** no Yop2D Next. Os nomes em **negrito** são os que você vê na tela."],
  ["tip", "Uma palavra que você não entende? Veja [As palavras do Yop2D](guide:glossaire)."],
  ["h2", "Como crio a minha própria música?", "creer-musique"],
  ["bloc", [["ol", [
   "Toque em **{N:Ajouter}** → **{N:Outils}** → **{N:Créer une musique}**.",
   "Toque em **{N:Bloc}** (ícone **+**): blocos prontos (calmo, ação, mistério…) para a **{N:Mélodie}**, os **{N:Accords}**, a **{N:Ligne de basse}** e a **{N:Batterie}**. Toque em ▶ para ouvir e depois toque no nome de um bloco para pegá-lo: ele vai para **{N:Mes blocs}**, já escolhido.",
   "Toque em um quadradinho da faixa dele: o bloco é colocado ali. Para colocar outro, toque nele em **{N:Mes blocs}**. Toque em **{N:Écouter}** para ouvir o resultado.",
   "Quer escrever as suas próprias notas? **{N:Créer mon propre bloc…}**, ou **{N:Modifier le bloc}** para mudar um bloco (o botão **{N:Propose-moi une idée}** ajuda).",
   "Toque em **{N:Créer le son}**: dê um nome, e a música vai para os sons do projeto. Toque-a com o nó **{N:Jouer la musique}** (veja [Uma música de fundo em loop](guide:faire-musique))."]]]],
  ["h2", "Como uso as músicas prontas?", "musiques-toutes-faites"],
  ["bloc", [["ul", [
   "Em **{N:Créer une musique}**: botão **{N:Ouvrir}** → **{N:Musiques toutes faites (à modifier)…}**. Na primeira vez, você precisa de internet.",
   "Toque em ▶ para ouvir, ou toque em uma música para abri-la. Mude o que quiser e depois toque em **{N:Créer le son}**.",
   "Sem internet: **{N:Ajouter}** → **{N:Fichiers}** → **{N:Sons et musiques}** → **{N:Bibliothèque Yop2D Next}**, família **{N:Musiques}**.",
   "As suas próprias músicas (.ogg, .mp3, .wav): **{N:Sons et musiques}** → **{N:Importer des sons}**."]]]],
  ["h2", "Como paro ou troco a música?", "arreter-changer-musique"],
  ["bloc", [["ul", [
   "Para parar: nó **{N:Arrêter la musique}** (por exemplo na tela de fim de jogo).",
   "Para trocar: outro **{N:Jouer la musique}** com outra música. Só toca uma música por vez: a nova substitui a antiga.",
   "A música continua tocando quando você muda de cena. Se a próxima cena tiver a mesma música, não coloque **{N:Jouer la musique}** de novo: ela começaria do início.",
   "**{N:Mettre le jeu en pause}** também pausa a música; **{N:Reprendre le jeu}** faz ela voltar do mesmo ponto."]]]],
  ["h2", "Como faço um botão \"Sem som\"?", "bouton-son-coupe"],
  ["bloc", [["ul", [
   "Nó **{N:Volume général}** (categoria **{N:Audio}**): **0** = todos os sons do jogo ficam mudos, **100** = volume normal. Coloque um **{N:Interrupteur}** (**{N:Ajouter}** → **{N:Éléments d'interface}**) e guarde o valor dele em uma variável, por exemplo **som**.",
   "Nós: **{N:Quand un élément d'interface change}** → **{N:Si une variable…}** (som é pelo menos 1) → **{N:Volume général}** **100**; senão → **{N:Volume général}** **0**.",
   "**{N:Volume général}** silencia tudo de uma vez: música, efeitos sonoros, vozes e vídeos. Sem interruptor: dois botões 🔇 / 🔊 com **{N:Au clic sur un objet}** → **{N:Volume général}** **0** (ou **100**).",
   "Receita passo a passo: [Um interruptor LIGA / DESLIGA](guide:faire-interrupteur). Para uma tela de opções: [Uma tela de ajustes](guide:faire-reglages)."]]]],
  ["h2", "Como faço um efeito sonoro (laser, pulo, explosão)?", "creer-bruitage"],
  ["bloc", [["ol", [
   "Toque em **{N:Ajouter}** → **{N:Outils}** → **{N:Créer un bruitage}**.",
   "À esquerda, **{N:Tout prêts (réglables à fond)}**: **{N:Laser}**, **{N:Saut}**, **{N:Pièce}**, **{N:Explosion}**… Toque em um som: você ouve na hora. **{N:Au hasard}** inventa um.",
   "À direita, mude os ajustes (altura, duração, eco…): o som toca de novo depois de cada mudança.",
   "Toque em **{N:Enregistrer}** e dê um nome: o efeito sonoro vai para os sons do projeto. Toque-o com **{N:Jouer un son}** (veja [Um efeito sonoro ao encostar](guide:faire-bruitage))."]]]],
  ["h2", "Como faço um som que fica mais alto de perto?", "son-plus-fort-de-pres"],
  ["bloc", [["ul", [
   "**Em 3D**, um som em loop (cachoeira, fogueira): toque no objeto e depois, no Inspetor, parte **{N:SON AUTOUR DE LUI}**, escolha um **{N:Son en boucle}** e ajuste **{N:S'entend jusqu'à (mètres)}**.",
   "**Em 3D**, um som tocado uma vez (uma explosão longe, uma porta rangendo): nó **{N:Jouer un son à cet endroit (3D)}**. Ele fica mais alto quando a câmera está perto.",
   "**Em 2D** também: toque no objeto e, no Inspetor, parte **{N:Avancé (contour, écran)}** → **{N:Son en boucle}**, e ajuste **{N:S'entend jusqu'à (pixels)}**. O som fica mais forte quando o objeto está perto do meio da tela."]]]],
  ["h2", "Como coloco um vídeo no meu jogo?", "mettre-video"],
  ["bloc", [["ol", [
   "Em uma cena 2D, toque em **{N:Ajouter}** → **{N:Décors}** → **{N:Vidéo}**. Em uma cena 3D: **{N:Ajouter}** → **{N:Effets}** → **{N:Écran vidéo}** (uma tela em pé na cena).",
   "No Inspetor, toque na linha **{N:Vidéo}** → **{N:Importer une vidéo de la tablette…}** (.mp4 é o melhor). O Yop2D prepara o vídeo: pode demorar um pouquinho.",
   "A caixa **{N:Commence toute seule au début de la scène}** já está marcada. Você também pode marcar **{N:En boucle}** ou **{N:Sans le son}**. Para uma cena de história, estique o objeto por toda a tela do jogo.",
   "Nós: **{N:Jouer la vidéo}**, **{N:Mettre la vidéo en pause}**, **{N:Arrêter la vidéo}**. Depois da introdução: **{N:Quand la vidéo est finie}** → **{N:Changer de scène}**."]]]],
  ["tip", "Para começar uma música quando o jogo começa: [Uma música de fundo em loop](guide:faire-musique). Para um som quando você toca em um objeto: [Um efeito sonoro ao encostar](guide:faire-bruitage)."]
 ]
}
