"""Guia “Criar um nó com um script” (YopD), em português (traduzido por Claude, NÃO REVISADO). Mesmos blocos que fr.py."""
TITRE = "Criar um nó com um script"
MENU = "Criar um nó com um script"
SOUS_TITRE = "Guia · passo a passo, com capturas de tela"
DESCRIPTION = "No YopD, transformar um pequeno script Lua em nó: escrevê-lo, verificá-lo, encontrá-lo no menu “+” e ligá-lo aos outros nós."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopD, a partir da versão de teste 199. As capturas de tela estão em francês. Nelas, o nó se chama “Soigner” (Heal hero)."
PIED = "YopD · criar um nó com um script"
BLOCS = [
 ('h2', "O que vamos fazer", 'but'),
 ('p', "Vamos escrever um pequeno script que cura o herói e depois usá-lo como qualquer outro nó: o nó **Heal hero** (curar), com uma caixa e duas saídas. Depois de escrito, qualquer pessoa pode colocá-lo sem nunca ver o script."),
 ('tip', "Antes de começar: crie uma variável do jogo chamada `health` (saúde), que vale 50 no início (página {N:Nœuds}, botão {N:Variables}, depois {N:+ Variable}). O script a usa."),

 ('h2', "1. Abrir a pasta dos scripts", 'ouvrir'),
 ('ol', [
  "Toque em {N:Outils} e depois em {N:Scripts...}.",
 ]),
 ('img', 'menus/{langue}/outils.png', "O menu {N:Outils} aberto em {N:Scripts...}"),
 ('p', "A janela {N:Assets} abre na pasta {N:Scripts}. Ela fica vazia enquanto nenhum script for escrito."),
 ('img', 'noeud_script_2.jpg', "A pasta {N:Scripts}, com a fileira de botões no alto"),

 ('h2', "2. Escrever o script", 'ecrire'),
 ('ol', [
  "Toque em **{N:Créer}**, escreva o nome do script e confirme: ele aparece na lista. (Antes do teste 219, ele se chama simplesmente “Script”.)",
  "Toque em **{N:Modifier}**: a janela de escrita abre, com o teclado.",
  "Apague tudo e escreva (ou cole) o script abaixo.",
  "Toque em **{N:Enregistrer}**.",
 ]),
 ('tip', 'Na janela de escrita, as teclas ↶ e ↷ desfazem e refazem a última digitação, e ↻ gira a tela para escrever em pé (a partir do teste 219).'),
 ('code', 'soigner'),
 ('p', "As três primeiras linhas formam o **cabeçalho**. É ele que transforma o script em nó:"),
 ('ul', [
  "`-- node: Heal hero`: o nome do nó no menu “+”.",
  "`-- input: amount = 10`: uma **caixa** no cartão, que vale 10 no início. No script, é a variável `amount` (quantidade).",
  "`-- outputs: healed, already_full`: duas **saídas** com nome (curado, já cheio). O script escolhe qual parte com `return \"healed\"` ou `return \"already_full\"`.",
 ]),
 ('tip', "Os nomes são livres, em qualquer idioma: só os comandos (`return`, `wait`, `show`…) ficam como estão. Use o mesmo nome em todo lugar; o mais fácil é sem espaços nem acentos."),

 ('h2', "3. Verificar", 'verifier'),
 ('p', "Toque no script na lista. A linha de baixo diz o que o YopD entendeu: “Nó “Heal hero” · 1 caixa(s) · 2 saída(s) · menu “+” dos nós”. Se houver um erro, ela diz qual e em que linha."),
 ('img', 'noeud_script_3.jpg', "O script é reconhecido como um nó: 1 caixa, 2 saídas"),
 ('tip', "O nome do nó vem da linha `-- node:`, não do nome do arquivo. Mesmo assim, você pode dar um nome claro ao arquivo com {N:Renommer}."),

 ('h2', "4. Encontrar o nó", 'trouver'),
 ('ol', [
  "Abra a página **{N:Nœuds}** e toque no botão **+**.",
  "Em {N:Chercher :}, escreva “heal”. Seu nó também fica na família {N:Jeu et scènes}.",
 ]),
 ('img', 'noeud_script_4.jpg', "A busca no YopD em francês (“soi”): o seu nó é o verde"),
 ('att', "Na lista, o nó **verde** é o seu script. Na captura em francês, o **azul** tem o mesmo nome: é um nó que já existe no YopD. Para evitar confusão, dê aos seus nós um nome que ainda não exista no YopD."),
 ('p', "No cartão colocado: o primeiro menu escolhe o objeto (no script ele se chama `self`), depois vem a caixa **amount**. À direita, três saídas: **healed**, **already_full** e **{N:ensuite}**."),

 ('img', 'noeud_script/{langue}/carte.png', "Seu cartão “Heal hero”: a caixa amount e as saídas healed, already_full, {N:ensuite}"),

 ('h2', "5. Ligar aos outros nós", 'relier'),
 ('ol', [
  "Coloque o nó **{N:Au démarrage}** e ligue-o a **Heal hero**.",
  "Ligue a saída **healed** a um nó **{N:Afficher}** que escreve: “Curado! Saúde: {health}”.",
  "Ligue a saída **already_full** a outro **{N:Afficher}** que escreve: “Já está em plena forma”.",
  "Toque em **{N:▶  Jouer}**: a saúde passa de 50 para 60, e a mensagem diz isso.",
 ]),
 ('tip', "Mude a caixa **amount** do cartão (por exemplo 60): a saúde sobe até 100 no máximo, e da próxima vez é a saída **already_full** que parte."),

 ('h2', '6. Caixas com menu', 'cases'),
 ('tip', 'A partir do teste 219.'),
 ('p', 'Uma caixa não precisa ser um número para escrever. O que você põe depois do `=` decide o que o cartão mostra:'),
 ('ul', [
  '`-- input: target = object`: um **menu dos objetos** da cena. O script recebe o próprio objeto: `target.x`, `target.visible = false`… (ou `nil` se nada for escolhido).',
  '`-- input: active = yes` (ou `no`): um menu **Sim / Não**. O script recebe `true` ou `false`.',
  '`-- input: mode = slow | fast`: uma **lista de opções**. O script recebe o texto escolhido.',
  '`-- input: counter = variable`: o **menu das variáveis**. O script recebe o nome da variável: `get(counter)`, `set(counter, 5)`.',
 ]),
 ('code', 'viser'),
 ('tip', 'Um nó verde ligado à caixa sempre passa na frente do menu.'),

 ('h2', "Regras para lembrar", 'regles'),
 ('ul', [
  "**4 caixas no máximo** (quatro linhas `-- input:`; 2 antes do teste 220). Uma caixa aceita um número ou uma fórmula; as duas primeiras também aceitam um nó verde.",
  "**2 saídas no máximo**, além de “{N:ensuite}”.",
  "Sem a linha `-- outputs:`, o nó tem uma só saída, como uma ação comum.",
  "Se o script não devolver nada (sem `return`), só “{N:ensuite}” parte.",
  "Se você mudar o cabeçalho depois, os cartões já colocados se atualizam sozinhos (a partir do teste 219; antes, apague o cartão e coloque-o de novo).",
  "Se o script usar uma variável que não existe (aqui `health`), uma faixa diz qual linha tem o problema, e o jogo continua.",
 ]),

 ('h2', "Para ir mais longe", 'plus'),
 ('p', "Um script também pode **dar um valor** sem cabeçalho de nó: coloque o nó verde **{N:Valeur d'un script}** e escolha o script; o valor dele é o que o script devolve com `return`."),
 ('code', 'vert'),
 ('p', "Todas as ordens que um script entende estão no guia [Os scripts no YopD](guide:scripts)."),
]
