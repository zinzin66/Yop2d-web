"""Guide « Choisir la langue de YopNext », em português (mesmos blocos que fr.py). Traduit par Claude, PAS RELU."""
TITRE = "Escolher o idioma do YopNext"
MENU = "Escolher o idioma"
SOUS_TITRE = "Guia · 13 idiomas, com capturas de tela"
DESCRIPTION = "O YopNext fala 13 idiomas: francês, inglês, espanhol, alemão, italiano, português, russo, indonésio, turco, árabe, persa, chinês e japonês. Veja como escolher o seu idioma na primeira abertura e como trocá-lo depois."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopNext, a partir da versão de teste 228 (13 idiomas; 9 desde a versão 216)."
PIED = "YopNext · escolher o idioma"
BLOCS = [
 ('h2', "Os 13 idiomas do YopNext", 'langues'),
 ('p', "Todo o YopNext (botões, menus, nós, mensagens) existe em **13 idiomas**:"),
 ('ul', [
  "**Français** (francês)",
  "**English** (inglês)",
  "**Español** (espanhol)",
  "**Deutsch** (alemão)",
  "**Italiano** (italiano)",
  "**Português**",
  "**Русский** (russo)",
  "**Bahasa Indonesia** (indonésio)",
  "**Türkçe** (turco)",
  "**العربية** (árabe)",
  "**فارسی** (persa)",
  "**中文** (chinês)",
  "**日本語** (japonês)",
 ]),
 ('tip', "O árabe e o persa se escrevem da direita para a esquerda: os textos ficam alinhados à direita, os botões continuam no mesmo lugar que nos outros idiomas."),

 ('h2', "1. Na primeira abertura", 'premier'),
 ('p', "Na primeira vez, o YopNext abre a janela **Language / Langue**. Cada idioma está escrito **no próprio idioma**: você o reconhece sem saber ler francês."),
 ('ol', [
  "Toque no seu idioma.",
  "É só isso: a janela se fecha e o YopNext aparece nesse idioma.",
 ]),
 ('img', 'langue_2.jpg', "A janela Language / Langue: o idioma em azul é o que está em uso"),

 ('h2', "2. Trocar de idioma depois", 'changer'),
 ('p', "Você pode trocar de idioma quando quiser, na página inicial do YopNext (a que mostra **{N:Mes projets}**):"),
 ('ol', [
  "Toque na **engrenagem ⚙**, no canto superior direito: a janela **{N:Réglages}** se abre.",
  "Na linha **{N:Langue}**, toque no botão com o nome do idioma atual (por exemplo « Português › »).",
  "Toque no novo idioma: o YopNext muda na hora, sem reiniciar.",
 ]),
 ('img', 'reglages/{langue}.png', "A janela {N:Réglages}: a linha {N:Langue} fica bem no alto"),
 ('p', "Com um projeto aberto, também dá para chegar lá pelo menu **{N:Outils}**: toque na linha que começa com « Idioma do editor »."),
 ('tip', "Escolheu um idioma que você não sabe ler? Procure a engrenagem ⚙ no canto superior direito da página inicial e toque no **primeiro botão** da janelinha: a lista de idiomas volta."),

 ('h2', "O que o idioma muda (e o que não muda)", 'effet'),
 ('ul', [
  "**Muda**: todos os textos do YopNext, inclusive os nomes dos nós.",
  "**Não muda** os seus projetos: os nomes dos seus objetos e cenas e os textos do seu jogo ficam como você escreveu.",
  "Um projeto feito em um idioma abre sem problema em outro: nada se perde.",
 ]),
 ('att', "As traduções são recentes e ainda não foram revisadas por falantes nativos. Uma frase estranha ou uma palavra cortada? Avise no Discord do Yop2D (botão **Discord** de {N:Réglages}): será corrigido."),

 ('h2', "Na mesma janela", 'reglages'),
 ('ul', [
  "**{N:Taille}**: **{N:Petite}**, **{N:Normale}**, **{N:Grande}** ou **{N:Très grande}**, para ajustar o tamanho dos textos e dos botões do YopNext. **{N:Petite}** deixa mais espaço para o seu jogo: foi pensado para o PC.",
  "**{N:Statistiques anonymes}**: desmarque se não quiser enviá-las.",
  "**{N:Guides}**: abre as páginas de ajuda do YopNext (elas existem nos 13 idiomas).",
 ]),

 ('h2', "Para ir mais longe", 'plus'),
 ('p', "Quer contar uma história? Leia [O modo Novel](guide:novel): uma história também pode ser escrita em vários idiomas."),
]
