# Perguntas sobre exportar, compartilhar e os ajustes do jogo : português do Brasil (mesma forma que T["en"] em questions-export.py ; os {N:...} ficam como estão).
T = {
 "titre_page": "Perguntas sobre exportar, compartilhar e os ajustes do jogo | Yop2D Next",
 "description": "Publicar no Google Play, jogos em retrato, faixas pretas, resolução, compartilhar um projeto, número de versão, vender seu jogo: as respostas no Yop2D Next.",
 "h1": "Perguntas sobre exportar, compartilhar e os ajustes do jogo",
 "carte": ["Exportar, compartilhar e ajustes do jogo", "Google Play, retrato, faixas pretas, versão…"],
 "blocs": [
  ["p", "O seu jogo está pronto? Veja como ajustar, compartilhar e publicar. Os nomes em **negrito** são os que você vê na tela."],
  ["tip", "Uma palavra que você não entende? Veja [As palavras do Yop2D](guide:glossaire)."],
  ["h2", "Como publico o meu jogo no Google Play?", "google-play"],
  ["bloc", [["ol", [
   "No editor: **{N:Menu}** → **{N:Créer le jeu}** → **{N:Google Play (AAB)}**.",
   "Escreva o nome do jogo, escolha o ícone dele, confira o **{N:Numéro de version du jeu}** e depois **{N:Continuer}**. O arquivo AAB vai para a pasta **Downloads**.",
   "Envie esse arquivo no Google Play Console (play.google.com/console). Você precisa de uma conta de desenvolvedor do Google: o Google pede um pequeno pagamento, uma vez só.",
   "O ficheiro está assinado com **a tua chave de assinatura**: é a tua «chave de carregamento» para o Google Play. Cada atualização tem de ter a mesma: guarda-a (pergunta seguinte)."]]]],
  ["tip", "Para testar o jogo no seu celular primeiro, faça o APK: [Criar o APK do seu jogo](guide:faire-apk)."],
  ["h2", "Como guardo a minha chave de assinatura?", "cle-signature"],
  ["p", "A tua chave de assinatura é o «cartão de identidade» dos teus jogos: cada atualização de um jogo (APK ou Google Play) tem de ter a mesma chave. É a **tua** chave, criada no teu tablet na tua primeira exportação: não é a do Yop2D Next."],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Créer le jeu}** → **{N:Ma clé de signature}** → **{N:Sauvegarder ma clé}**. O ficheiro **ma-cle-yop2d.p12** vai para a pasta **Transferências**; **{N:Envoyer…}** põe-no em segurança (Google Drive, pen USB…).",
   "Depois de reinstalar o Yop2D Next ou num tablet novo: o mesmo caminho, **{N:Reprendre ma clé}**, e escolhe esse ficheiro. Os teus jogos atualizam-se como antes."]]]],
  ["attention", "Nunca dês este ficheiro a ninguém: com ele, alguém poderia publicar atualizações falsas dos teus jogos."],
  ["h2", "Como faço um jogo em modo retrato (em pé)?", "portrait"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Format du jeu}**: escolha **{N:Portrait}** e depois **{N:Valider}**.",
   "Os objetos que você já colocou não se mexem: coloque eles de volta dentro da nova área do jogo.",
   "O jogo criado (APK, Google Play) então abre em pé."]]]],
  ["h2", "Por que o meu jogo tem faixas pretas em alguns celulares?", "bandes-noires"],
  ["bloc", [["ul", [
   "Os celulares não têm todos o mesmo formato de tela. No começo, o jogo mantém o formato dele: em uma tela mais comprida, aparecem faixas pretas nos lados.",
   "Para mudar: **{N:Menu}** → **{N:Réglages du jeu}** → **{N:Adapter à l'écran du joueur}**. **{N:Étirer}** enche a tela toda, mas alarga um pouco as imagens. **{N:Remplir}** enche a tela toda sem esticar nada: o cenário continua nos lados.",
   "Com **{N:Remplir}**, coloque cenário além das linhas pontilhadas da cena. Para deixar um botão ou uma pontuação em um canto da tela: toque nele e, no Inspetor, escolha uma seta em **{N:Coller au bord de l'écran}**."]]]],
  ["h2", "Como mudo o tamanho (resolução) do jogo?", "resolution"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Format du jeu}** → **{N:Avancé : dimensions libres}**: **{N:Résolution du jeu (largeur / hauteur)}**.",
   "No começo, o jogo tem 1920 x 1080 em paisagem e 1080 x 1920 em retrato: isso serve para quase todos os jogos.",
   "Depois, o jogo se adapta à tela de cada jogador (veja a pergunta sobre as faixas pretas)."]]]],
  ["h2", "Como compartilho o meu projeto com um amigo?", "partager-projet"],
  ["bloc", [["ol", [
   "**{N:Menu}** → **{N:Partager le projet (.zip)}**. O seu projeto inteiro (cenas, nós, imagens, sons) é colocado em um único arquivo .zip, na pasta **Downloads**.",
   "Toque em **{N:Envoyer…}** para enviar (aplicativo de mensagens, e-mail, Drive…). Você também pode fazer isso em **{N:Mes projets}**: o ícone de compartilhar ao lado do projeto.",
   "O seu amigo abre o Yop2D Next → **{N:Mes projets}** → **{N:Importer un projet (.zip)}** e escolhe o arquivo."]]]],
  ["tip", "Também é um bom jeito de guardar uma cópia do seu projeto, ou de passar ele para outro tablet."],
  ["h2", "Como mudo o número de versão do meu jogo?", "numero-version"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Créer le jeu}** → escolha APK, Google Play ou jogo web: a caixa **{N:Numéro de version du jeu}** fica na janela que abre.",
   "Na primeira vez: 1.0. Depois, aumente a cada nova versão: 1.1, 1.2…",
   "APK: o Android sabe então que é uma atualização e instala por cima da antiga. O Google Play recusa dois envios com o mesmo número."]]]],
  ["h2", "Para que serve “{N:Garder l'écran allumé pendant le jeu}”?", "ecran-allume"],
  ["bloc", [["ul", [
   "Esse ajuste fica na janela **{N:Créer le jeu}** (APK, Google Play, jogo web). Ele já vem marcado.",
   "Marcado: a tela do jogador não apaga durante o jogo, mesmo que ele não toque nela (uma história para ler, um cronômetro, um jogo que a gente assiste).",
   "Desmarcado: o celular apaga sozinho como sempre, depois de um tempinho sem toque."]]]],
  ["h2", "Posso vender o meu jogo? Tem um logo do Yop2D nele?", "vendre-logo"],
  ["bloc", [["ul", [
   "O Yop2D é grátis, sem propaganda. Os jogos que você faz são **seus**: você pode dar ou vender.",
   "**Não tem logo nem marca d'água do Yop2D** nos seus jogos. Única exceção: se você não escolher um **{N:Icône du jeu}**, o aplicativo usa o ícone do Yop2D; escolha o seu com **{N:Choisir l'icône du jeu…}**.",
   "As imagens, os sons e as músicas da **{N:Bibliothèque Yop2D Next}** podem ser usados nos seus jogos. Os que você importa precisam ser seus ou livres para usar."]]]],
  ["h2", "Para que serve “{N:Cadence du jeu (pas par seconde)}”?", "cadence"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Cadence du jeu (pas par seconde)}**: quantas vezes por segundo o jogo faz os objetos andarem.",
   "**60** (o ajuste do começo): o jogo roda na mesma velocidade em todas as telas. **Deixe 60.**",
   "**{N:Auto}** segue a tela: o jogo roda mais rápido em uma tela rápida (90 ou 120 Hz). 30 deixa ele mais lento; 90 e 120, mais rápido."]]]],
  ["h2", "Para que serve “{N:Prévenir le joueur si son appareil a du mal}”?", "appareil-lent"],
  ["bloc", [["ul", [
   "**{N:Menu}** → **{N:Réglages du jeu}** → **{N:Cadence du jeu (pas par seconde)}**: a caixa **{N:Prévenir le joueur si son appareil a du mal}** (já vem marcada). Ela também funciona para jogos 2D.",
   "No jogo criado, se o jogo continuar lento demais no celular do jogador (por 8 segundos), uma mensagem curta e educada aconselha, **uma vez só**, a fechar os outros aplicativos.",
   "Desmarque se você nunca quiser essa mensagem. Quando você testa o jogo com **{N:Jouer}**, o Yop2D também avisa você, com dicas (menos objetos, imagens menores)."]]]],
  ["tip", "Para criar o seu jogo: [Criar o APK](guide:faire-apk), [Criar um jogo web](guide:faire-jeu-web), [Mudar o ícone e o nome](guide:faire-icone)."]
 ]
}
