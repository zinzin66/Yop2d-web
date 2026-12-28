"""Guia dos scripts do YopD, em português. Mesmos blocos, mesma ordem que fr.py. Tradução de Claude, NÃO REVISTA."""
TITRE = "Os scripts no YopD"
SOUS_TITRE = "Guia · para ir além dos nós"
DESCRIPTION = "Escrever pequenos scripts no YopD: criar um script, rodá-lo com um nó, variáveis, objetos, joystick, câmera, e transformar um script em nó."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopD, a partir da versão de teste 202. Os scripts são opcionais: todo o YopD pode ser usado sem escrever uma única linha."
TABLE = ("O que se escreve", "O que faz")
PIED = "YopD · guia dos scripts"
BLOCS = [
 ('h2', "O que é um script?", 'quoi'),
 ('p', "Um script é um pequeno texto que dá ordens ao YopD, linha após linha. Ele faz o mesmo trabalho que os nós, mas em poucas linhas em vez de muitos cartões. As ordens são escritas **em inglês**, tal e qual, em todos os idiomas."),
 ('p', "Os scripts e os nós trabalham **juntos**: um nó roda um script, o script lê e muda as mesmas variáveis que os nós, e um script pode até virar um nó que qualquer pessoa coloca sem ver o texto."),
 ('tip', "Não é preciso aprender tudo: no YopD, {N:Outils} → {N:Aide} → {N:Scripts (aide)...} mostra a lista de todas as ordens, com uma explicação curta para cada uma."),

 ('h2', "1. Criar o primeiro script", 'creer'),
 ('ol', [
  "Toque em {N:Outils} → {N:Scripts...}: a janela {N:Assets} abre na pasta **{N:Scripts}**.",
  "Toque em **{N:Créer}**: um script de exemplo aparece na lista.",
  "Toque em **{N:Modifier}**: a janela de escrita abre, com o teclado. Acima do teclado, uma fileira traz os sinais úteis ( ) \" = + − …",
  "Apague o exemplo e escreva a linha abaixo, depois toque em **{N:Enregistrer}**.",
 ]),
 ('code', 'premier'),
 ('p', "Quando você toca em um script da lista, o YopD o relê: ele responde que o script está bem escrito, ou mostra o erro e o número da linha."),
 ('h2', "Escrever na vertical, num telemóvel", 'debout'),
 ('p', "A janela de escrita tem 3 teclas em cima: **↶** desfaz a última digitação, **↷** refaz-a e **↻** roda o ecrã para escrever **na vertical** (a partir do teste 219). Na vertical, o ecrã é mais alto: vês mais linhas e o teclado incomoda menos, o que é muito mais confortável num telemóvel. Ao fechar a janela, o ecrã volta sozinho à horizontal."),
 ('video', 'uVZj8gs9XNE', "O vídeo: a tecla ↻ para escrever um script na vertical"),
 ('img', 'scripts_ecrire_couche.jpg', "A janela de escrita na horizontal, com ↶ ↷ ↻ em cima (captura em francês)"),
 ('img', 'scripts_ecrire_debout.jpg', "O mesmo script depois de ↻: o ecrã está na vertical"),
 ('tip', "**{N:Fermer}** não perde nada por engano: se o texto mudou, o YopD pergunta «{N:Fermer sans enregistrer ?}» antes de fechar."),

 ('h2', "2. Rodá-lo com um nó", 'lancer'),
 ('ol', [
  "Abra a página **{N:Nœuds}**.",
  "Coloque o nó **{N:Au démarrage}**, depois o nó **{N:Lancer un script}** (família {N:Jeu et scènes}), e ligue os dois.",
  "No cartão, o **primeiro menu** escolhe um objeto e o **segundo** escolhe o script.",
  "Inicie o jogo: a faixa “Hello!” aparece.",
 ]),
 ('tip', "O objeto escolhido no primeiro menu se chama **`self`** no script. É “o objeto com que o script trabalha”."),

 ('h2', "3. As variáveis", 'variables'),
 ('p', "Uma variável do jogo ou da cena se escreve **pelo nome**, como nos nós. Se o script a muda, os textos “Score: {score}” e os nós veem na hora. A palavra `local` cria uma variável que só existe no script."),
 ('code', 'variables'),
 ('p', "Se o nome tem espaço ou acento, use `get(\"meu nome\")` e `set(\"meu nome\", 5)`."),

 ('h2', "4. Os objetos", 'objets'),
 ('p', "`self` é o objeto do nó. `object(\"Door\")` encontra um objeto pelo nome, e `objects(\"enemy\")` dá todos os objetos com essa tag. Depois de um ponto, lê-se ou muda-se o que quiser: posição, ângulo, tamanho, visível, texto…"),
 ('code', 'objets'),
 ('p', "As posições e os tamanhos são em **metros**, como nos nós (100 pixels de imagem = 1 metro)."),

 ('h2', "5. Um script curto, ou um script que dura", 'dure'),
 ('p', "Um script comum faz o seu trabalho **de uma vez**, e acabou. Para fazer algo **a cada quadro** (girar, avançar, vigiar), escreve-se uma função chamada `update`. O YopD a chama sem parar; `dt` é o tempo passado desde o quadro anterior."),
 ('code', 'update'),
 ('p', "Um script que dura para com o nó **{N:Arrêter un script}**, com a ordem `stop()` escrita no script, quando o seu objeto é destruído, ou quando se muda de cena."),

 ('h2', "6. Esperar", 'attendre'),
 ('p', "`wait(1)` adormece o script por 1 segundo. O jogo continua. Depois o script retoma na linha seguinte: prático para uma contagem regressiva ou uma pequena encenação."),
 ('code', 'wait'),
 ('att', "`wait` não funciona dentro de `update`, nem em um nó verde: o YopD avisa em uma faixa."),

 ('h2', "7. O joystick, o dedo e os botões", 'manette'),
 ('p', "Um script lê o joystick com `joystick_x` e `joystick_y` (de −1 a 1), o dedo com `touch_x`, `touch_y` e `touching`, o aparelho inclinado com `tilt_x` e `tilt_y`. `button(\"jump\")` diz se um botão do jogo está pressionado: `\"left\"`, `\"right\"`, `\"jump\"` ou `\"action\"`."),
 ('code', 'manette'),
 ('tip', "O joystick e os botões aparecem sozinhos na tela assim que um script os usa."),

 ('p', "A partir do teste 219, um script também sabe **qual objeto está sob o dedo**: `self.touched` diz se o dedo está no objeto, `touched_object` dá o objeto tocado (ou `nil` se não houver) e `object_at(x, y)` dá o objeto que está num lugar. As mesmas palavras funcionam nas fórmulas, e existem os nós **{N:Si le doigt est sur l'objet}** e **{N:Objet sous le doigt}**. A partir do teste 220, um script colocado num objeto também pode ter uma função `on_tap()`: ela corre uma vez, no momento em que o dedo pousa nesse objeto."),
 ('code', 'doigt'),

 ('h2', "8. A câmera, pular, empurrar", 'camera'),
 ('p', "`camera(self)` faz a câmera seguir o objeto, `camera(0, 0)` a coloca em um lugar, `camera()` a deixa fixa. `zoom` e `shake` ajustam o zoom e fazem a tela tremer. `self:jump(2)` faz o objeto pular e `self:push(90, 5)` o empurra (ângulo, força): fazem exatamente como os nós de mesmo nome."),
 ('code', 'camera'),

 ('h2', "9. Um script vira um nó", 'noeud'),
 ('p', "Se um script começa com um **cabeçalho**, ele aparece sozinho no menu “+” dos nós, em turquesa. Um iniciante pode então colocá-lo como qualquer outro nó, sem nunca ver o texto."),
 ('code', 'noeud'),
 ('ul', [
  "`-- node: Heal hero`: o nome do nó.",
  "`-- input: amount = 10`: um **campo** no cartão, com o seu valor inicial. No script, é uma variável com esse nome. Quatro campos no máximo (dois antes do teste 220).",
  "`-- outputs: healed, already_full`: duas **saídas** com nome. O script escolhe com `return \"healed\"`. Duas saídas no máximo, além de “{N:ensuite}”.",
 ]),
 ('tip', "Os nomes são livres, em qualquer idioma: só os comandos (`return`, `wait`, `show`…) ficam como estão. Use o mesmo nome em todo lugar; o mais fácil é sem espaços nem acentos."),
 ('p', "Um script também pode **devolver um valor** a um nó verde. Coloque o nó verde **{N:Valeur d'un script}**, escolha o script: o seu valor é o que o script devolve com `return`."),
 ('code', 'vert'),
 ('att', "O nó verde **volta a ler o script desde o início** cada vez que lhe pedem o valor, de uma só vez: aí `update` não é chamada e as variáveis `local` recomeçam do zero. Também não vê as variáveis de um script lançado por {N:Lancer un script}: cada lançamento tem as suas. Para dar aos nós um valor calculado em `update`, guarde-o numa variável do jogo ou da cena (criada na janela {N:Variables}): os nós leem-na diretamente."),
 ('code', 'partager'),

 ('h2', "10. Quando não funciona", 'erreurs'),
 ('ul', [
  "Um erro de escrita nunca quebra o jogo: uma faixa diz **qual script**, **qual linha** e por quê, e o jogo continua.",
  "Um script que roda sem fim é parado pelo próprio YopD.",
  "`print(n)` escreve um valor no registro da janela {N:Variables}, durante o jogo: prático para entender o que acontece.",
  "Um script não pode mexer nos arquivos nem no telefone: ele só comanda o jogo.",
 ]),

 ('h2', "11. Um exemplo completo", 'exemple'),
 ('p', "Na página inicial do YopD, aba **{N:Exemples}**, abra **Chuva de flores (scripts)**: um joguinho inteiro feito de 3 nós e 2 scripts explicados linha a linha. Abra a pasta {N:Scripts} dos {N:Assets} para lê-los, depois mude um número para ver o que acontece."),

 ('h2', "Todas as ordens", 'ordres'),
 ('ordres',),
]
ORDRES = {
 'bases': "O básico", 'jeu': "O jogo", 'objets': "Os objetos", 'camera': "A câmera",
 'o_note': "Uma nota para si: o YopD não a lê", 'o_local': "Uma variável só do script", 'o_var': "Uma variável do jogo ou da cena",
 'o_get': "O mesmo, pelo nome (espaços, acentos)", 'o_if': "Se… senão", 'o_for': "Repetir 10 vezes", 'o_tap': 'Quando tocam no objeto (teste 220)', 'o_update': "A cada quadro",
 'o_wait': "Esperar 1,5 segundo, depois continuar", 'o_stop': "Parar este script", 'o_random': "Um número ao acaso de 1 a 6",
 'o_time': "Os segundos de jogo", 'o_calc': "Uma fórmula do YopD", 'o_joy': "O joystick, de −1 a 1", 'o_touch': "Onde está o dedo; está na tela?", 'o_touched_object': "O objeto sob o dedo; o objeto neste lugar (teste 219)",
 'o_tilt': "O aparelho inclinado", 'o_button': "Este botão do jogo está pressionado?",
 'o_message': "Uma faixa por 2 segundos", 'o_show': "Um texto grande; apagá-lo", 'o_print': "Escrever no registro",
 'o_sound': "Tocar um som (o nome, ou 1 a 4)", 'o_music': "Tocar uma música; pará-la", 'o_scene': "Ir para uma cena",
 'o_call': "Disparar o evento “{N:Quand on appelle}”", 'o_run': "Rodar um de “Meus nós”",
 'o_self': "O objeto escolhido no nó", 'o_other': "O outro objeto, depois de um contato", 'o_object': "Um objeto pelo nome",
 'o_objects': "Todos os objetos de uma tag; todos os objetos", 'o_create': "Uma cópia do objeto", 'o_pos': "A posição",
 'o_taille': "A largura, a altura", 'o_size': "A ampliação (1 = normal), o ângulo", 'o_opacity': "A opacidade (0 a 100); visível ou não",
 'o_text': "O texto, a tag, o nome", 'o_life': "A vida; uma variável do objeto", 'o_speed': "A velocidade",
 'o_touches': "Estes dois objetos se tocam?", 'o_touched': "O dedo está nele? (teste 219)", 'o_push': "Empurrar (ângulo, força); pular", 'o_destroy': "Destruí-lo; ainda existe?",
 'o_camera': "A câmera segue o objeto; é colocada; fica fixa", 'o_camxy': "Onde está a câmera", 'o_zoom': "Zoom; tremor (segundos)",
}
