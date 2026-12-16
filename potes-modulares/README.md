# Linha Potes Retangulares Modulares em PP

**Status:** estudo de viabilidade técnica · **Revisão 15** · 15/12/2026
**Origem:** evolução do Projeto 115 do ERP ("Conjunto Potes Modular") · **Planta:** Nitron – Fábrica (CODPLP 1)

Linha retangular em PP transparente, **parede reta com cantos arredondados**, quatro litragens
(**600 ml · 1,2 L · 1,8 L · 2,4 L**), três tampas e modularidade de empilhamento — qualquer
combinação empilhada chega à altura do maior.

Todos os números de máquina, matéria-prima, custo e ferramental saíram do Sankhya, não de
estimativa de catálogo. Fontes citadas em cada seção.

> **Revisão 15 — a caixa master da Natura/Avon passou a definir o produto.**
>
> Até aqui o solver ia num sentido só: escolhia-se **aspecto** (1,75) e **módulo**
> (60), e o footprint saía resolvido para o maior pote fechar 2400 ml com o fundo
> no nível. A caixa do maior cliente inverteu a seta. Ela força **três** coisas de
> uma vez:
>
> - o **passo** vem da altura útil dividida pelos módulos da coluna;
> - a **borda** e o **aspecto** vêm do piso, dividido pela grade.
>
> Sobra **um** grau de liberdade: o `elev`, o piso interno elevado. Ele já existia
> em `linha()` desde a revisão 5 — o que mudou é que deixou de ser zero no maior
> pote. É ele que fecha a capacidade em 600 redondo.
>
> **O resultado.** Passo **54,0**, borda **148,07 × 92,80**, e a caixa fecha com
> **sobra zero nos três eixos**. O que resta entre produto e papelão são os
> 2,0 mm/eixo de folga de manuseio, de propósito: produto que entra sem folga
> também não sai, e essa folga ainda absorve a incerteza da espessura da chapa.
>
> | | revisão 14 | revisão 15 |
> |---|---:|---:|
> | passo | 60,0 | **54,0** |
> | borda | 147,46 × 84,27 | **148,07 × 92,80** |
> | aspecto | 1,75 | 1,596 |
> | alturas | 62 / 122 / 182 / 242 | **56 / 110 / 164 / 218** |
> | escada de capacidades | 600/1200/1800/2400 | **igual** |
> | módulos por caixa | 24 (14,4 L) | **30 (18,0 L)** |
> | sobra na caixa | 15,8 / 31,1 / 44,0 mm | **0,00 / 0,00 / 0,00** |
> | área projetada | 123 cm² | 137 cm² |
> | fechamento | 114–136 t | 126–150 t |
> | curso / molde do maior | 532 / 432 mm | **480 / 408 mm** |
>
> **Por que a altura fecha agora.** A álgebra modular diz que pilha de *S* módulos
> tem altura `S × passo + 2,00`, seja ela um pote de 4 módulos, dois de 2 ou
> quatro de 1. Basta a altura útil da caixa ser um número inteiro de módulos mais
> 2,00 e **qualquer mix fecha exato** — seis potes de 2,4 L, trinta de 600 ml, ou
> 2,4 L + 600 ml em cada coluna. Com passo 60 não era: a altura útil dá 270 mm e
> 270 não é múltiplo de 60, então sobravam 44 mm. Uma camada e meia de pote
> pequeno, jogada fora por aritmética.
>
> **O que custa, e está registrado para não se perder.** O aspecto cai de 1,75
> para **1,60** — menos "frente estreita", que era pedido da revisão 5 — e o vão
> curto da boca sobe de 84,3 para 92,8 mm, deixando o painel **1,34× mais
> flexível**. O risco aberto do projeto é justamente a boca ovalizar e soltar o aro
> em U: o protótipo responde isso, e agora pesa mais. Em material o preço é
> pequeno: `footprint_livre()` diz que o maior pote pediria 147,28 mm sem fundo
> elevado, então obedecer à caixa custou **0,78 mm** de borda. E o curso de
> abertura do maior **caiu** de 532 para 480 mm — o 2,4 L ficou *mais fácil* de
> moldar, não menos.
>
> **A cota a confirmar.** A caixa foi tomada como 460 × 210 × 286 **externas**,
> menos 6,0 mm/lado de ondulado (onda dupla). A linha de 600 aguenta de 5,5 a
> 6,5 mm/lado e só quebra em 7,0 — mas o número certo vem do desenho do
> fornecedor, não de estimativa.
>
> ---
>
> **Revisão 14 — o bico saiu, o bocal subiu, e o fecho ficou alto pela saia.**
>
> *"Tire esse bico, e deixe mais alto o buraco e a tampinha do buraco deixe alto
> tmb."*
>
> **1. O bico saiu — e isso soma em três frentes.** A calha era a feição mais
> trabalhada da peça (seção em U varrida, abrindo 12%, baixando 70%, caindo em
> t^1,8) e saiu inteira. Vale registrar por que isso não é perda:
>
> - ela era um **balanço de 16,7 mm fora da silhueta** da tampa. Com ela a peça
>   media 166,1 mm; sem ela volta a **148,1** — a *mesma* das outras duas tampas.
>   Embalagem, palete e gôndola voltam a ser comuns à linha inteira.
> - ela **amarrava a altura do colar**: o piso dela tinha de passar acima da aba,
>   mínimo 7,30 mm. Sem calha a amarra sumiu — e é exatamente a cota que o
>   Ricardo pediu na frase seguinte.
> - quem verte agora é o **próprio bocal**, e bocal alto verte melhor que bocal
>   raso pela mesma razão que garrafa verte melhor que lata: o jato se forma longe
>   da parede da peça e não tem por onde voltar.
>
> O que **fica** da calha é o código: `varrido()` continua no gerador, porque as
> 9 lombadas sob o deck usam o mesmo mecanismo.
>
> **2. O bocal dobrou de altura — e a troca é o cone.** O colar vai de 7,50 para
> **14,00 mm** acima do deck (aro em +12,00). Aí aparece uma amarra nova: 5°/face
> de cone em 14 mm de colar estrangularia o furo em **2,7 mm de lado a lado**, e o
> raio de canto de 11 não caberia mais num lado menor de 21,3. O cone caiu para
> **3°** — o mínimo que a máquina pede em feição — e a passagem no pé ficou em
> **904 mm²**, 90% da do aro. E o que se perdeu de aperto por grau voltou como
> **curso**: o plug desce 9 mm em vez de 5, e a banda de vedação foi de 2,86 para
> **4,71 mm**. *Colar alto paga curso, e curso é o que faz vedação com cone
> pequeno.* A face externa do colar também ganhou os **3° de saída** que não tinha
> — 14 mm de arrasto reto no aço não se justifica.
>
> **3. A altura do fecho vem da SAIA, e isso não é escolha de estilo.** A tentação
> é crescer para cima, e não se molda: botão oco em cima de um tampo maciço é um
> **vazio fechado**, que nenhum macho forma; botão maciço são 4 mm de PP sólido,
> que chupa justo na face que se vê. Casca de tampa tem de **abrir para baixo em
> todo ponto** — e é isso que a saia faz. Ela desce **9 mm por fora do colar** com
> 0,35 de folga: a altura aparece por fora, o vazio sai pelo lado aberto, a seção
> fica em 1,30–1,60 em qualquer corte, e de quebra a saia é uma **pega de 13 cm²**
> contra a crista de 4 × 1,5 mm da revisão 13. Entre a saia e o plug fica o **aro
> plano**, que é o batente: o fecho para no aro do colar, não no fundo do furo.
> Sobram **5 mm de pescoço à vista** sob a saia.
>
> | | revisão 13 (bico) | revisão 14 (bocal) |
> |---|---:|---:|
> | medida máxima da tampa | 166,1 mm | **148,1 mm** |
> | colar acima do deck | 7,50 mm | **14,00 mm** |
> | cone do furo | 5°/face | 3°/face |
> | curso do plug | 5,00 mm | **9,00 mm** |
> | banda de vedação | 2,86 mm | **4,71 mm** |
> | altura do fecho | 8,6 mm | **13,1 mm** |
> | pega do fecho | crista 4 × 1,5 mm | **13 cm² de saia** |
> | peso (tampa + fecho) | 23,3 + 2,8 g | 24,0 + 4,9 g |
>
> **Correção de número publicado.** A medida máxima da tampa era publicada como
> 149,7 × 89,5 mm, de uma conta que supunha trava nos quatro lados (`colar_l +
> 2·(folga + espessura da trava)`). As travas são **duas, nos lados compridos**:
> elas engrossam a *largura*, não o comprimento. A malha mede **148,06 × 89,47**,
> e é esse o número. 1,6 mm de erro não muda nada no produto e muda caixa master —
> ver `calculo-cubagem.py`.
>
> **Por que a peça mudou de nome.** Ela deixou de ter bico, então deixou de se
> chamar `tampa-bico`: virou `tampa-bocal`, e `calculo-bico.py` virou
> `calculo-bocal.py`. Nome de peça que descreve uma feição que já saiu mente na
> primeira vez que alguém procura a calha no arquivo — é o mesmo motivo pelo qual
> os desenhos da ficha saem do cálculo e não da mão.
>
> **O que a geometria ensinou nesta revisão.** Deslocar um retângulo arredondado
> para dentro em *d* tira *d* de cada lado **e tira *d* do raio**. Quem mantém o
> raio fixo não está fazendo um cone, está fazendo um estádio escalado — com colar
> de 7,50 isso passava, mas com 14,00 o raio de 11 não cabe num lado menor de 21,3
> e o contorno se cruza. Agora furo, colar, saia, plug e domo saem todos de uma
> função `desloca(d)` só, em `calculo-bocal.py`, e há uma conferência que olha o
> **menor raio de qualquer anel da peça**.
>
> ---
>
> **Revisão 13 — tirar metade das nervuras deixou a tampa mais rígida, e o bico
> deixou de ser três chapas.**
>
> Dois pedidos do Ricardo, os dois de **forma**, não de cota: *"essa parte aqui, em vez
> de tiras, quero colocar lombadas, precisamos pensar em deixar o projeto fácil de
> lavar... Quanto ao bico, ficou bom, mas quero algo mais orgânico, essa parte do bico
> ser mais clean, mais curvado, mais harmônico, integrado na tampa."*
>
> **1. As tiras viraram lombadas — e o projeto ficou lavável.** A grade 7 × 4 da
> revisão 12 fazia **18 células fechadas** sob o deck: 18 caixinhas onde a água da pia
> entra e não sai. Tirando as tiras do sentido **longo** sobraram **9 lombadas
> transversais** de 69 mm, passo 16,5 mm, com **15,6 mm de pista aberta de ponta a
> ponta** — a esponja atravessa. E a rigidez **subiu**: I de 2,13× para **2,49×** o
> deck liso, com **0,64 g menos** de PP. Não é sorte: num painel de 128 × 79 mm a
> curvatura que manda é a do **vão curto**, e as tiras longitudinais estavam pagando
> material para resistir à curvatura que não governa. Cada lombada agora *nasce do nada
> e morre no deck* por uma rampa, sem face vertical em ponta — que é o outro lugar onde
> a sujeira para e a esponja não chega.
>
> |                       | grade 7 × 4 (rev. 12) | 9 transversais (rev. 13) |
> |-----------------------|----------------------:|-------------------------:|
> | rigidez (I/I₀)        |                 2,13× |                **2,49×** |
> | peso em PP            |                1,65 g |              **1,01 g** |
> | células fechadas      |                    18 |                 **zero** |
> | pista livre p/ esponja|                     — |            **15,6 mm** |
>
> **2. O bico é uma seção varrida, não três chapas.** Na revisão 12 a calha eram **três
> sólidos**: piso em rampa reta e duas paredes retas que desciam até o deck para
> segurá-lo. Funcionava e parecia cortado. Arredondar cantos não resolveria isso — o que
> resolve é **deixar de ter três peças**. Agora é um **único U varrido** do colar ao
> lábio, e três coisas acontecem juntas ao longo do curso: a seção **abre 12%** (na raiz
> é canal, na ponta é concha), a parede **baixa 70%** em t^1,3 e o piso **cai em t^1,8**
> — manso na raiz, firme na ponta, que é o que solta a gota em vez de deixá-la voltar
> por baixo. O **lábio de 0,48 mm não é cota digitada**: a mesma escala que baixa a
> parede afina o piso de 1,60, e as duas concordam por construção em vez de por
> conferência. O furo virou **estádio** (raio 11 num lado menor de 24), e a calha ficou
> em **balanço** — perdeu os dois pés e ficou mais rígida do que precisa (0,059 mm de
> flecha com 2 kgf na ponta), porque seção em U já é viga. Por baixo dela não há mais
> nenhum canto fechado entre parede e aba.
>
> **3. O fecho trocou a crista por um domo oco.** A crista colada no tampo era o único
> lugar da peça com ponta — duas formas brigando. Em vez dela, um **domo de 2,00 mm**
> que é a própria superfície do tampo, encolhendo 9 mm até um *planalto* (pico em molde
> é ponto que não enche). Por dentro o teto acompanha a curva: no meio há 2,00 mm de PP
> e não 3,60 maciços. O tampo passa **1,5 mm** do colar em −X e nos lados e para 0,30 mm
> antes da raiz da calha — **a unha saiu de graça do deslocamento**.
>
> **O que o autoteste pegou nesta revisão.** A conferência "o tampo cobre o furo" tem de
> comparar dois retângulos arredondados de **centros diferentes**, e a primeira versão
> cancelava o deslocamento na própria conta (`abs(x - cx)` depois de `x = cx + r·dx`):
> ela mediria OK para qualquer tampo. Quem acusou foi a regra de que **toda conferência
> tem de reprovar a cota que vigia**. Conferência que nunca disparou não prova nada.
>
> ---
>
> **Revisão 12 — mini lombadas, e a tampa de correr dá lugar à tampa de bico.**
>
> **1. Os reforços viraram lombadas.** Pedido do Ricardo, pensando em extração, e
> ele tem razão: ponta chata segura vácuo e arrasta aresta viva no aço; meia-cana sai
> por rolamento. A crista virou **meia-cana de R0,34**, a lombada ficou 0,90 na raiz e
> 2,40 de altura (era 0,80 × 3,00). **Custou rigidez** — a crista redonda tira área
> justamente no alto, onde o braço é maior —, e o que recuperou foi o **passo**: grade
> **7 × 4** em vez de 5 × 3. Resultado: I **2,13×** por 1,65 g, contra 2,2× por 1,29 g
> da ponta chata. Praticamente a mesma rigidez, 0,36 g a mais, e uma peça que sai
> limpa do molde.
>
> **2. A tampa de correr saiu.** *"Não ficou legal... preciso de algo mais robusto...
> algo que não vaze tmb e seja hermético com o bico... essa versão não precisa
> empilhar."* É justo: ela tinha uma gaveta de 1,80 mm correndo em trilhos com
> **0,25 mm de folga por lado** e um 2º aro vedando por **compressão axial** — que é
> exatamente o que este projeto descartou na revisão 4.
>
> **Entra a tampa de bico.** A ideia que a de correr não tinha: **separar quem veda de
> quem escorre**. Lá, a janela por onde o produto saía era também o que tinha de
> vedar, e por isso precisava de gaveta, trilho e um segundo aro.
>
> | | o que é | por quê |
> |---|---|---|
> | **Gargalo** | colar de parede fechada, 24 × 46 mm, subindo 7,5 mm do deck | o topo dele é um **anel plano**: a linha de vedação é plana, não uma curva 3D |
> | **Calha** | canal aberto em U saindo do gargalo, por cima da aba, até um lábio 9 mm além da tampa | aberto é o que o Ricardo pede desde a revisão 9 — para escorrer e para lavar |
> | **Fecho** | plug cônico de 1° entrando num gargalo de 5°, dobradiça viva atrás | cones **diferentes**: entra folgado 0,15 na boca e aperta até 0,18 mm/lado no pé |
>
> **Por que os cones são diferentes.** Se fossem iguais, as faces ficariam paralelas e
> o aperto dependeria de tolerância de interferência reta — que é o que não se controla
> em injeção. Com cones diferentes, o ponto de contato é onde as duas retas se cruzam,
> e ele **anda sozinho** conforme a peça desgasta ou flui. Fica na parte baixa do colar,
> que é onde o deck o apoia; vedar junto da boca seria vedar na aresta livre, que é a
> que mais abre.
>
> **Esta versão não empilha** — foi o Ricardo que liberou, e isso paga: o gargalo pode
> subir acima do plano modular, a calha pode passar por cima da aba sem cortar nada, e
> o fecho pode ter crista de pega.
>
> **A altura do colar não é estilo.** A primeira tentativa (4,40 mm) punha o piso da
> calha em +0,80 e o lábio em +0,20, **ambos abaixo da aba de +1,20**: a calha cortaria
> o apoio da tampa na borda e pingaria no pote. Foi a verificação que pegou, não o
> desenho. O mínimo é 7,30; ficou 7,50.
>
> **Hermeticidade — o que prometo e o que não prometo.** Prometo que não vaza deitado
> nem virado, que é o caso de uso: plug cônico em PP contra PP sela líquido à pressão
> atmosférica, e é assim que funciona qualquer tampa de detergente ou de azeite. **Não
> prometo** vedação da classe da tampa principal — aquela é radial com silicone. Se o
> ensaio de água colorida acusar, a resposta é um filete de silicone no plug: seria o
> *quarto* perfil extrudado da linha, e por isso não entrou de saída.
>
> **Revisão 11 — tampa encorpada, farpa no aro, e a conta dos 3° de saída.** Três
> pedidos do Ricardo, e o terceiro conflita com um requisito antigo dele.
>
> **1. Nervuras sob o deck.** Um deck de 1,50 mm vencendo 79 mm de vão é um painel mole.
> Entrou uma grade **5 × 3** (célula de 33 × 34 mm, nervura de 0,80 na raiz, 0,49 na ponta,
> 3,00 de altura, **saída de 3° por face**). O momento de inércia da seção T sobe **2,2×** —
> a flecha cai para 0,46 do que era — e custa **1,29 g** de PP, 6% do peso da tampa. A
> altura não foi escolhida por moldagem: a nervura para em −6,50 porque o **degrau interno
> do pote** está em −7,00. Para nervura mais alta teria de subir a borda.
>
> **2. A farpa que segura o aro.** Antes o U era segurado só pelos **0,10 mm** de aperto do
> vão, e aperto de borracha cede com o tempo e com a lavagem. A ponta da lingueta ganhou uma
> **farpa de 0,25 mm por face**: entra por uma rampa de 36° e sai por um **degrau de 90°**.
> Para o aro cair, o vão de 0,70 teria de abrir até 1,30. E o U ganhou uma **bolsa** de
> 1,40 × 0,95 mm na base do vão, que recebe a farpa — montado, o silicone **relaxa**. Sem a
> bolsa ele ficaria esticado 0,50 mm para sempre, e deformação permanente é exatamente o que
> mata vedante de borracha em dois anos de armário. Custo: é a **segunda contra-saída** da
> tampa (a outra é o gancho da trava), com 5,2% de deformação de fibra na extração por
> arraste, contra os ~8% em que o PP randômico escoa.
>
> **3. Os 3° de saída.** Aplicados em **tudo o que é feição** — nervura, bolso, calha,
> trilho, rabo da trava, farpa —, onde 3° custa 0,31 mm na ponta de uma nervura de 3 mm e
> mais nada. **Na parede do pote, não**, e a conta está na seção 3.5. Resumo: a 3° o fundo do
> 2,4 L fica 24 mm mais estreito que a boca em 242 mm de altura (16,1% de conicidade). Isso
> não é "parede reta com cantos arredondados", é um balde, e o IML pede seção constante.
> **A saída não precisa ser a mesma nos quatro** — cada tamanho tem molde próprio, só a borda
> é comum —, e a 2° o 600 ml ainda está dentro dos 3%. Mas o 2,4 L, que é o mais fundo e
> portanto o mais difícil de extrair, é justamente o que menos tolera. **Recomendação:
> manter 0,5° na parede e levar a tabela para a ferramentaria antes de fechar o molde.**
>
> **Revisão 10 — a borda oca saiu; entrou uma borda de 8 mm com DENTE.** O Ricardo trouxe
> uma referência física (um pote cinza com tampa canelada e um perfil de silicone em U) e
> pediu três coisas: borda superior de ~8 mm com um **dente em toda a volta na base dela**,
> onde a trava engata; a borda **expandindo ~3 mm para fora**, e nessa expansão encaixa a
> parte interna da tampa; e a tampa entrando no corpo com um **vão na lateral** onde vai um
> silicone **extrudado em formato de U**.
>
> **A seção, de baixo para cima.** A parede reta sobe até −8,00 (cotado do topo). Ali um
> **web** horizontal de 1,00 mm atravessa para fora, e a parede da borda sobe dele até o topo,
> que é uma **meia-cana** de R0,60. A face de **baixo** do web é o **dente** (3,18 mm/lado); a
> de **cima** é um **degrau interno**; entre o web e o topo sobram 7,00 mm de **boca**, e é
> nela que a saia da tampa entra.
>
> **O que isso devolveu, sem ninguém pedir:**
>
> | | revisão 8 | revisão 10 |
> |---|---|---|
> | footprint | 153,7 × 87,8 | **147,5 × 84,3 mm** |
> | peso do 600 ml | 52,9 g | **47,1 g** (−11%) |
> | área projetada do corpo | 134 cm² | **123 cm²** |
> | aresta de engate | 1,20 mm (gancho usa 67%) | **3,18 mm** (gancho usa 25%) |
> | feição nova no molde | nervura de 1,20 × 8,6 mm (7,2:1) | **nenhuma** — a nervura sumiu |
> | placa de teca | 8,0 mm, vence o vão em flexão | **5,0 mm**, pousa no degrau em compressão |
>
> **A vedação virou um U.** A tampa de PP tem **uma saia só** (foi a escolha do Ricardo contra
> uma de saia dupla), com uma **lingueta** de 0,80 × 2,40 mm recuada 0,20 em cada face. O aro
> de silicone extrudado **calça** nela — não é colado, ele abraça com 0,10 mm de aperto — e a
> perna de fora comprime **0,35 mm/lado** contra a parede da boca. Uma perna de 1,00 mm
> comprimida 0,35 é muito mais mole que um cordão maciço de 1,40 comprimido 0,20: fecha mais
> leve com a mesma vedação.
>
> **O que custou.** A borda deixou de ser um caixão fechado de 3,80 × 12,0 mm e virou um **L**
> (web + parede): menos rígida na boca. E ela encurtou de 16 para 10 mm, então o painel reto da
> parede ficou 6 mm mais alto — no 600 ml, onde a altura é o vão menor, o painel ficou
> **1,61× mais flexível** que na revisão 8 (ainda assim mais rígido que na 7). Do 1,8 L para
> cima melhorou. **A pergunta do protótipo continua a mesma: a boca ovaliza o bastante para
> soltar o aro?**
>
> **A teca perdeu o vedante comum.** O U calça numa lingueta de 0,80 mm, e em madeira essa
> lingueta quebra. A placa fica com **corda redonda em friso usinado** — 10,2 kgf de atrito,
> que é o que a segura, já que ela não tem trava. Quem quiser um vedante só na linha inteira
> precisa de um aro de PP carregando o U, com a placa encaixada nele. Fica como decisão aberta.
>
> **Revisão 9 — a terceira tampa: de correr, com bico aberto em U.** Ela parte da tampa de PP
> (mesmo plug, mesmo filete, as mesmas duas travas) e acrescenta quatro coisas: um **bolso** no piso
> da bandeja, uma **janela** de 22 × 46 mm no lado curto, uma **gaveta** de 30 × 60 × 1,8 mm que
> corre 24 mm em trilhos, e um **2º aro de TPE** (Ø1,20) no friso da face de baixo da gaveta.
>
> - **O bico é aberto, em U, não em O** — é o que o Ricardo pediu: canal com piso em +1,20 e paredes
>   até +4,00, 2,80 mm de profundidade útil, aberto em cima para escorrer e para lavar.
> - **O bico ocupa a mesma largura da janela, 46 mm.** Eu tinha desenhado um bico mais estreito e
>   chamado isso de virtude; o Ricardo corrigiu, e está certo: produto que sai de uma janela de
>   46 mm não entra num canal de 28. Hoje `bico >= janela` é verificação automática.
> - **A gaveta é o plano modular.** O topo dela fica em −2,00, onde já estava o piso da bandeja, e o
>   pote de cima continua pousando onde sempre pousou.
> - **O vertedouro é íngreme de propósito.** O caminho do líquido tem dois trechos: rampa de **18°**
>   do fundo do bolso ao piso da bandeja, e vertedouro de **49°** e 3,20 mm até o piso do canal. É
>   assim porque o canal não pode descer abaixo de z = 0 em cima da borda (ali a tampa *pousa* no
>   pote) nem cortar o friso do filete, que começa em −3,00. **A primeira versão cortava o friso**: a
>   tampa pareceria certa e não vedaria, mesmo de gaveta fechada. Virou teste automático.
> - **A posição foi medida, não escolhida no olho.** Três posições foram cotadas (lado curto, canto,
>   lado comprido) com teste de caber de verdade; eu preferia o canto, e a conta derrubou — travessia
>   de 17,8 mm e metade da área de passagem. Ficou o **lado curto**, 1004 mm² de vazão.
> - O gerador passou a saber fazer **furo e entalhe** (anéis de pontos livres e banda que pula
>   quadrilátero de largura zero), que é o que a tampa de correr exigia e o sistema de anéis não dava.
>   São **dez** peças agora, todas batendo com o STL a 0,00% (seção 12).
>
> **Revisão 8 — a borda, a partir do STL de referência.** O Ricardo mandou `REF_231.stl`
> (66 591 triângulos: um pote e uma tampa, em escala 1:10 — a parede medida, 0,113 mm, é o que
> fixa a escala). As cotas da linha ficam como estavam; o que muda é a **borda superior do corpo**
> e a **tampa de PP**.
>
> **O que foi medido na referência:**
>
> | | referência (×10) | o que virou aqui |
> |---|---|---|
> | corpo | 129,1 × 197,6 × 56,3 mm | fica o da linha: 142,5 × 76,6, alturas 62/122/182/242 |
> | borda | 17,3 mm de altura (31% do pote), sobressai 9,6 mm/lado | 12,0 mm + flare de 4,0, sobressai 5,60 mm/lado |
> | topo da borda | faixa chata de 4,3 mm, raio 2,5 fora e 1,9 dentro | faixa chata de 2,0 mm, raio 1,2 fora e chanfro 0,6 dentro |
> | travas | **2**, uma por lado comprido, 115,9 mm = **58%** do comprimento | 2, uma por lado comprido, 89 mm = 58% |
> | gancho | pega 19,5 mm abaixo do topo da tampa; rabo desce até 39 | pega a 10 mm; rabo até 16 |
>
> - **Borda alta e OCA.** A parede sobe reta, abre num **flare** de 4 mm, sobe pela **perna de
>   dentro** (1,40 mm, é ela que faz a boca), vira a **faixa chata do topo** e desce por fora numa
>   **saia livre** (1,20 mm) até 10 mm abaixo do topo. Entre a saia e a perna fica um **canal** de
>   1,20 mm, aberto para baixo. A face de baixo da saia — um anel horizontal de 1,20 mm — é a
>   **aresta de engate**.
> - **Duas travas de clipe**, uma por lado comprido, 89 mm cada, com gancho e rabo para o dedo.
>   Cada uma pede 2,0 kgf para fechar e 1,2 kgf no dedo para abrir.
> - **Tampa em PP** (era PEAD na revisão 6-7). Volta a ser monomaterial com o corpo.
>
> **O erro da revisão 7 que a referência revelou.** Na revisão 7 a boca media 144,95 mm e a face
> externa do corpo, 141,55. O colar era então um anel de material entre 144,95 e 148,55
> **pairando sobre um corpo que ia só até 141,55** — as duas seções não se encostavam em lugar
> nenhum. A malha fechava porque as duas superfícies horizontais em `z_col` se cancelavam: volume
> assinado plausível, normais consistentes, e **a peça em dois pedaços**. Impresso, o colar sairia
> solto. Foi ter de construir a borda como casca de verdade que trouxe isso à tona; agora
> `gera-3d.py` tem `secao_conexa()`, e um autoteste que a roda contra a geometria da revisão 7 a
> cada execução — ela **tem** de reprovar (seção 12).
>
> **O que a revisão custou:** a borda oca precisa de 3,80 mm de largura (saia 1,20 + canal 1,20 +
> perna 1,40) contra 1,80 de uma parede só. Pelo orçamento de largura (seção 3.2) isso empurra o
> rebaixo de 3,50 para **5,60 mm**, e como o módulo fixa a seção interna, a diferença sai do
> footprint: a medida máxima do corpo vai de **148,6 × 84,9 para 153,7 × 87,8 mm**, o peso do
> 600 ml de 47,0 para **52,9 g**, e a área projetada de 125 para **134 cm²**.
>
> **Terceira correção de número publicado:** a revisão 7 publicava **146 cm²** de área projetada
> para os quatro corpos — mas 146 é a silhueta do **deck da tampa**, um retângulo cheio maior que
> a peça. O corpo tem 134 cm². Cada peça agora usa a sua.

---

## 1. Veredito

| Requisito | Situação |
|---|---|
| Modularidade de empilhamento | **Viável** — passo único de 60 mm |
| Litragens 600 / 1200 / 1800 / 2400 ml | **Viável e exatas** — a parede reta elimina o conflito com o passo |
| Parede reta com cantos arredondados | **Viável** com 0,5°/lado e R10 na borda — nem a borda alta nem o degrau interno estragaram o aninhamento a vazio: 1049 mm para seis 2,4 L (seção 3.4) |
| Rodapé reto para IML | **Viável** — seção constante do dente ao fundo, 54 mm no 600 ml |
| Trava na borda, nas duas tampas | **Só na de PP.** Teca é placa maciça com friso: segura por atrito |
| Capacidade útil com a tampa fechada | **Decisão aberta**: 519 ml no pote de 600 de borda (seção 5.6) — melhorou com a placa de 5 mm |
| Tampa única para os 4 tamanhos | **Viável** — já é prática da casa (ref. 321-T serve três alturas) |
| Vedação | **Aro em U de silicone** calçado na lingueta das tampas de PP, radial, 0,35 mm de compressão. A teca fica com **corda redonda** em friso: a lingueta de 0,80 mm quebraria em madeira (seção 5) |
| Tampa de teca empilhar | **Resolvido na revisão 7**: o topo da placa É o plano modular, sem poço a usinar |
| Tampa com trava | **Viável** — 2 travas de clipe em PP RP 141, 21,0 g, R$ 0,20 + aro. O dente dá **3,18 mm** de aresta e o gancho usa 0,80 |
| Injeção dos 4 corpos no parque atual | **Cabe no que já temos**, sem máquina nova — e com o footprint menor caiu para 114–136 t |
| Confirmação documental de curso/extração | **Bloqueio de dado**: ficha das injetoras vazia (seção 4.4) |
| Rigidez da face comprida | **600 ml 1,61× mais flexível que na revisão 8**, 2,4 L 14% mais rígido — a borda encurtou de 16 para 10 mm e o painel ficou mais alto (seção 3.3) |

---

## 2. O que já existe na casa

| Achado | Fonte |
|---|---|
| **Projeto 115 – "Conjunto Potes Modular"**, status Aprovado, produto já modelado | `AD_PROJETOS` |
| Molde 115/1 "potes modulares" — orçamento **aprovado de USD 47.100**, 2 cavidades, 75 dias, MR Plastic Mould | `AD_MOLDE`, `AD_ORCAMENTO` |
| Linha modular quadrada em catálogo: 319-C a 323-C (250 ml a 2,4 L) | `TGFPRO` |
| **Tampa única já validada**: ref. 321-T serve 800 ml, 1,2 L e 2,4 L | `TGFPRO` |
| O 2,4 L é o tamanho que gira: 35 mil un/ano só no cliente Natura (ref. 323) | `TGFITE`/`TGFCAB` |
| Kit modular vende: 19.078 kits / R$ 449 mil em 12 meses (ref. 353) | `TGFITE`/`TGFCAB` |
| Tampa de madeira já é produto corrente com **FSC 100%** (NEO-COC-191022) | `TGFPRO` |

**Recomendação:** reabrir o Projeto 115 — o orçamento aprovado é a base de renegociação do ferramental.

---

## 3. Geometria

**Medida máxima do corpo 153,7 × 87,8 mm** (face externa da saia da borda) · **corpo reto
142,5 × 76,6 mm** · canto **R10** na borda · saída **0,5°/lado** · módulo **60 mm**
**Borda 12,0 mm de altura + flare de 4,0 mm**, sobressaindo **5,60 mm/lado** · boca **146,1 mm** ·
fundo **2,0 mm igual nos quatro** · **rodapé reto, para IML**

A borda, camada por camada (seção no meio de um lado, por lado):

| | cota | o que é |
|---|---|---|
| face externa | 153,7 mm, reta, 0,5°/lado, do topo até −10,0 | o que a mão pega e a tampa cobre |
| faixa chata do topo | 2,00 mm de largura útil | raio 1,20 por fora, chanfro 0,60 na boca |
| saia externa | parede 1,20 mm, desce 10,0 mm | **ponta livre** — é o que torna a aresta material |
| canal | 1,20 mm de largura, 8,6 mm de profundidade | nervura de aço de 7,2:1 no molde |
| perna de dentro | parede 1,40 mm | faz a boca de 146,1 mm |
| **aresta de engate** | face de baixo da saia, **1,20 mm/lado**, a 10,0 mm do topo | o gancho avança 0,80 mm nela |
| flare | abre 3,20 mm/lado em 4,0 mm = 39° da vertical | liga a parede reta à perna |

| Tamanho | Altura total | Passo | Corpo reto | Fundo externo | Elev. fundo | Parede | Volume | Peso |
|---|---|---|---|---|---|---|---|---|
| 600 ml | 62,0 mm | 60 mm | 142,5 × 76,6 | 141,67 | 3,74 mm | 1,15 mm | 600 ml | 52,9 g |
| 1,2 L | 122,0 mm | 120 mm | 142,5 × 76,6 | 140,62 | 4,42 mm | 1,20 mm | 1200 ml | 80,8 g |
| 1,8 L | 182,0 mm | 180 mm | 142,5 × 76,6 | 139,58 | 3,19 mm | 1,30 mm | 1800 ml | 113,8 g |
| 2,4 L | 242,0 mm | 240 mm | 142,5 × 76,6 | 138,53 | 0,00 mm | 1,40 mm | 2400 ml | 150,9 g |

**O molde continua sem gaveta.** Descendo, por fora a peça **só estreita**: 153,7 (saia) → 148,9
(perna) → 142,5 (corpo) → 138,5 (fundo do 2,4 L). Por dentro também: 146,1 (boca) → 140,2 (corpo).
Nenhuma contra-saída.

**O que o molde ganha de novo:** a **nervura do canal** — 1,20 mm de espessura por 8,6 mm de
altura (7,2:1), contínua nos 466 mm de perímetro, na cavidade. Pede raio no pé, saída própria e
escape de ar na ponta. É o preço de ter uma aresta de engate que é material de verdade, e não um
anel flutuando como na revisão 7.

Empilhamento conferido — todas as combinações dão 240 mm:
`600×4` · `1,2 L×2` · `600+600+1,2 L` · `600+1,8 L` · `2,4 L`.

### 3.1 Por que a parede reta ajuda

Na revisão 1 (pote conado, 1,2° a 2,1°) havia um conflito estrutural: com bocal comum e passo
constante, a parede inclinada faz o volume crescer mais rápido que a altura, e as capacidades
redondas só fechavam variando muito a saída entre os tamanhos.

**Com parede reta o volume fica praticamente proporcional à altura** e o conflito some. Sobra um
resíduo pequeno (a seção ainda cresce 0,5° por lado, e a faixa do colar tem parede diferente do
corpo), absorvido por uma **elevação de fundo de 0 a 3,9 mm** — invisível por fora, sem efeito no
empilhamento e sem custo de ferramenta.

**A álgebra por trás disso não deixa escolha.** Com `A` = seção interna, `H` = altura externa,
`e` = altura do piso interno acima do fundo externo e `t` = quanto o apoio da tampa fica *acima*
da borda: capacidade exige `H = e + n·k`, passo exige `H + t = n·(H₁ + t)`, e juntando,
`eₙ = n·e₁ + (n−1)·t`. Com `e₁` = 2,0 mm, **o único `t` que mantém o fundo rente nos quatro é
−2,0** — isto é, o apoio tem de ficar 2,0 mm *dentro* da boca. Apoio acima da borda levanta o
fundo, e no 2,4 L isso vira 6 a 12 mm de espaço morto.

### 3.2 O encaixe: três regras que fazem o passo fechar exato

Esta é a parte que não pode ser negociada no design, porque é ela que sustenta a modularidade:

1. **Fundo de 2,0 mm, igual nos quatro potes.**
2. **O topo do deck da tampa fica 2,0 mm abaixo do topo da borda** — recuado para dentro da boca,
   não apoiado em cima dela. Esse topo é o plano modular: é nele que o pote de cima se apoia.
3. **O fundo reto do pote de cima desce dentro da boca.** Com o rodapé reto exigido pelo IML não
   há pé embutido: **o próprio fundo faz o serviço**. Quem *localiza* o pote de cima é a boca do
   pote de baixo, não a tampa.

**E é a regra 3 que dimensiona o dente.** O fundo reto tem de caber dentro da boca, e a boca fica
atrás da parede da borda, da folga da saia e da própria saia da tampa:

```
parede da borda 1,20 + folga da saia 0,45 + parede da saia 1,20 + folga do fundo 0,50 = 3,35 mm/lado
a saída já estreita, no corpo do 600 ml                                               = 0,47 mm
logo dente = 3,35 - 0,47 + margem 0,30                                                = 3,18 mm
confere: a boca de 145,06 recebe o fundo de 140,16 com +2,45 mm/lado
```

**E é aqui que a revisão 10 devolve o que a 8 tinha cobrado.** Para a borda oca ter uma aresta de
engate que fosse material, a saia precisava de **ponta livre**, e ponta livre exigia canal, e canal
exigia largura: 3,80 mm de borda contra 1,80 de uma parede só, o que levou o rebaixo de 3,50 para
5,60. O dente faz o mesmo trabalho com **uma parede e um web**, e custa 3,18. Como o módulo fixa a
seção interna (600 ml por 60 mm de altura), a diferença volta toda para o footprint:

| | revisão 7 | revisão 8 | **revisão 10** |
|---|---|---|---|
| medida máxima do corpo | 148,6 × 84,9 | 153,7 × 87,8 | **147,5 × 84,3** |
| corpo reto | 141,6 × 77,9 | 142,5 × 76,6 | **141,1 × 77,9** |
| boca | 145,0 | 146,1 | **145,1** |
| peso do 600 ml | 47,0 g | 52,9 g | **47,1 g** |
| área projetada do corpo | 125 cm² | 134 cm² | **123 cm²** |
| aresta de engate | 1,80 mm — **sobre material que não existia** | 1,20 mm, material de verdade | **3,18 mm**, material de verdade |

O footprint da revisão 10 ficou **abaixo** do da 7, com uma aresta de engate quase o dobro da dela
— e aquela nem existia como material.

**Caminho de carga:** fundo do pote de cima → topo do deck → saia da tampa → aba → meia-cana da
borda → parede da borda → web → parede do pote. O aro em U fica na lingueta, abaixo do deck,
vedando radialmente contra a boca — **fora do caminho de carga**, para não ser comprimido pelo peso
da pilha. Na tampa de teca o caminho é mais curto ainda: placa → **degrau interno** → parede do
pote, e a madeira só trabalha em compressão.

### 3.5 Saída de extração — os 3° pedidos contra a parede reta

O Ricardo pediu **pelo menos 3°** para a peça sair legal da máquina dele. Em tudo o que é
**feição** isso já está aplicado e não custa nada. Na **parede do pote** custa o produto:

| Saída/lado | Footprint | Fundo do 2,4 L | Conicidade | Pilha de 6 | IML |
|---|---|---|---|---|---|
| **0,5°** | 147,5 × 84,3 | 137,0 mm | 2,9% | 1049 mm | ok — é o de hoje |
| 1,0° | 148,9 × 85,1 | 135,3 mm | 5,7% | 648 mm | não |
| 1,5° | 150,3 × 85,9 | 133,5 mm | 8,4% | 514 mm | não |
| 2,0° | 151,6 × 86,6 | 131,8 mm | 11,0% | 447 mm | não |
| 3,0° | 154,4 × 88,2 | 128,2 mm | 16,1% | 381 mm | não |

Conicidade por tamanho (o `*` marca o que fica dentro de 3%):

| Saída | 600 ml | 1,2 L | 1,8 L | 2,4 L |
|---|---|---|---|---|
| 0,5° | 0,7%* | 1,4%* | 2,2%* | 2,9%* |
| 1,0° | 1,3%* | 2,8%* | 4,2% | 5,7% |
| 1,5° | 1,9%* | 4,1% | 6,3% | 8,4% |
| 2,0° | 2,5%* | 5,4% | 8,2% | 11,0% |
| 3,0° | 3,7% | 7,8% | 11,9% | 16,1% |

**A saída não precisa ser a mesma nos quatro** — cada tamanho tem molde próprio e só a borda
é comum. Mas o 2,4 L, o mais fundo e portanto o mais difícil de extrair, é justamente o que
menos tolera: nele não há saída possível sem virar balde.

**O que resolve extração sem saída**, e já está no projeto desde a revisão 5: cavidade e
macho **polidos A2 ou melhor** (é a textura que gera a maioria das regras de 3° — 1° a cada
0,025 mm de profundidade); extração por **placa impulsora**, não por pinos; e **válvula de ar**
no topo do macho para quebrar o vácuo. A força estimada é de ~5 kN no 2,4 L contra ~62 kN
disponíveis numa 380 t: **o gargalo não é força, é vácuo e risco de arranhar a parede polida.**

**Recomendação:** manter 0,5° na parede dos quatro e levar esta tabela para a ferramentaria
*antes* de fechar o molde. Se eles disserem que 0,5° não sai, isso muda o produto, não só o
molde — e a decisão é do Produto.

### 3.3 O que a borda alta fez com a rigidez

Dois efeitos opostos. A borda de 16 mm (12 + flare) **come altura de parede reta**, o que encurta o
painel; o rebaixo maior derruba o canto do corpo de R6,5 para **R4,4**, o que **alarga** o painel.
O painel plano é o trecho de parede entre dois cantos.

Flecha de placa engastada nas quatro bordas, `flecha ~ α·b⁴/t³`, `b` = menor vão; 1,00 = o mesmo
tamanho na revisão 7:

| Tamanho | Painel rev. 7 | Painel rev. 8 | Flecha |
|---|---|---|---|
| **600 ml** | 128,6 × 55 | 133,7 × 44 | **0,42×** |
| 1,2 L | 128,6 × 115 | 133,7 × 104 | 0,82× |
| 1,8 L | 128,6 × 175 | 133,7 × 164 | 1,03× |
| **2,4 L** | 128,6 × 235 | 133,7 × 224 | **1,12×** |

No 600 ml o vão menor é a altura, e ela encurtou 11 mm: o painel ficou **2,4× mais rígido**. Do
1,8 L para cima o vão menor passa a ser a largura, e aí o painel mais largo pesa mais que a altura
menor — o 2,4 L fica **12% mais flexível**.

Em compensação a boca ganhou muito. A borda oca é um **caixão fechado de 3,80 × 12,0 mm**, contra o
colar de 1,80 × 5,0 da revisão 7. Quem prende o filete é a boca, e é ela que enrijeceu.

O que o protótipo tem de responder continua sendo o mesmo desde a revisão 5: **se a face comprida do
2,4 L cede o bastante para ovalizar a boca e soltar o filete**. Com a borda virando caixão fechado,
essa é a pergunta que mais mudou de resposta — e continua sem medida. Se o protótipo acusar, a
saída é o **bombê de 1,0 a 1,5 mm** na face comprida: lê como reta a olho nu, e não é parede conada
(a saída continua 0,5°, o molde continua de extração simples).

O número honesto: a **razão** é confiável, porque só a geometria mudou entre as colunas. A **flecha
absoluta** não é — depende de carga e engastamento real, e pedia elemento finito ou protótipo.
Nenhuma revisão foi prototipada.

### 3.4 Quanto de saída é "reto"

Saída zero não extrai: a peça agarra o macho. O que se faz é a saída mínima de extração.

| Saída/lado | Base mais estreita que o topo | Aninhamento de 6 potes de 2,4 L |
|---|---|---|
| 0,25° | 2,1 mm (1,5%) | 1.452 mm — **não aninha** |
| **0,50°** | **4,2 mm (3,0%)** | **1.044 mm (−28%)** |
| 0,75° | 6,3 mm (4,5%) | 777 mm (−47%) |
| 1,00° | 8,4 mm (6,0%) | 643 mm (−56%) |

**Recomendação: 0,5°/lado.** No maior pote a base fica 4,0 mm mais estreita que o topo em 142,5 mm
de largura — 2,8%, imperceptível com parede polida. Abaixo disso a peça deixa de aninhar a vazio e o
frete do pote vazio sobe ~28%.

**Eu esperava que a borda alta estragasse o aninhamento — não estraga.** A 0,5° a pilha de seis
2,4 L continua dando os mesmos 1.044 mm da revisão 7. Quem manda ali é a saída, não a borda: o
flare só vira batente abaixo de 0,3°, onde já não aninhava mesmo. O cálculo agora confere isso
varrendo o perfil externo de um pote contra o interno do outro, em vez de aplicar uma fórmula
fechada (`aninha()` em `calculo-modular.py`).

Condições para a parede reta funcionar na extração:
- **acabamento polido** (SPI A2 ou melhor) nas laterais — textura exige saída extra (~1° a cada
  0,025 mm de profundidade de textura) e mataria o "reto";
- **extração por placa impulsora** (não por pinos), com **válvula de ar no topo do macho** para
  quebrar o vácuo;
- força de extração estimada em ~5 kN no 2,4 L (932 cm² de contato) contra ~62 kN disponíveis numa
  injetora de 380 t — **força não é o problema; curso de extração e vácuo são**;
- o canto R10 da borda ainda é aliado; no corpo ele agora é R4,4, mais agressivo no arrasto — item para a ferramentaria olhar junto com a nervura do canal.

## 4. Validação nas injetoras

### 4.1 O que cada tamanho exige

| Tamanho | Área proj. | Fecham. 2 cav | Curso abert. mín. | Altura de molde | Injeção 2 cav | L/t |
|---|---|---|---|---|---|---|
| 600 ml | 123 cm² | 114 t | 136 mm | ~252 mm | 120 cm³ | 115 |
| 1,2 L | 123 cm² | 122 t | 268 mm | ~312 mm | 191 cm³ | 160 |
| 1,8 L | 123 cm² | 130 t | 400 mm | ~372 mm | 275 cm³ | 194 |
| 2,4 L | 123 cm² | 136 t | 532 mm | ~432 mm | 370 cm³ | 223 |

**Correção de número publicado.** A revisão 7 trazia 146 cm² para os quatro corpos — mas 146 é a
silhueta do **deck da tampa**, calculada como retângulo cheio, maior que a peça. A área projetada
do corpo é a da borda, com os cantos R10 descontados: **123 cm²** na revisão 10 (eram 134 na 8, antes de o footprint encolher). A tampa tem 133 cm².
Cada peça agora usa a sua.

Mesmo corrigido, o 600 ml **não volta para a classe de 160 t** que a revisão 6 tinha conquistado: a
114 t ele usaria **71,3%** de uma 160 t — faltaram 2 t para o limite de 70% da casa. Fica na de 200 t,
junto com o 1,2 L.

Os quatro têm a **mesma área projetada**: quem decide a máquina não é tonelagem, é profundidade.

### 4.2 Alocação — e a evidência de que o parque aguenta

| Tamanho | Máquina | Peça equivalente rodando hoje |
|---|---|---|
| 600 ml | 200 t — INJ 1–6, 19–22, 35, 37 | pote hermético peq. 176-C (ciclo medido 16,7 s) |
| 1,2 L | 200 t — INJ 1–6, 19–22, 35, 37 | modular 450 ml (320-C) na INJ 37; 2 L rosca (238-C) na INJ 1/22 |
| 1,8 L | 250 t — INJ 23–28, 38, 39 | modular 1,2 L (322-C) na INJ 25; pote 3 L (239-C) na INJ 24/27 |
| 2,4 L | 380 t — INJ 31, 32, 33 | modular 2,4 L (323-C) na INJ 33; pote alto 5,8 L (237-C) na INJ 31/33 |

Parque (`TPRWCP` + `TPRCAP`): 46 injetoras — 80 t ×1, 120 t ×7, 150 t ×2, 160 t ×9, 200 t ×12,
250 t ×9, 280 t ×1, 300 t ×1, 380 t ×3, 600 t ×1.

**Sem ciclo recente em 16/09/2026 12:11** (`TPRWCP.AD_DHCICLO`): INJ 30 (300 t), INJ 41 (160 t) e
**INJ 32 (380 t, parada desde 15/09)** — candidata natural ao try-out do 2,4 L.

### 4.3 Aproveitamento de máquina

O 2,4 L com 2 cavidades usa 147 t numa máquina de 380 t (39% do fechamento). Com **4 cavidades**
(~294 t, molde ~640 × 510 mm, cabe entre as colunas de uma 380 t) dobra a produção na mesma hora
de máquina. Mesma avaliação para o 1,8 L numa 250 t.

### 4.4 Bloqueio de dado

`AD_INJETORAFICHA` tem **1 registro com os 29 campos de especificação nulos**. Com parede reta o
dado que faltava ficou mais crítico, porque a extração passa a ser o ponto de projeto — e agora há
a nervura do canal no meio dela. Preencher
para as 46 injetoras antes de liberar o molde: `CURSOABERT`, `CURSOEXTR`, `FORCAEXTR`,
`ALTMINMOLDE`, `ALTMAXMOLDE`, `COLUNASH`, `COLUNASV`, `CAPINJECAO`, `FORCAFECH`.

---

## 5. A vedação — um aro de silicone em U nas tampas de PP

Duas revisões erradas antes de chegar aqui, e vale registrar as duas.

**Revisão 2** especificava um aro de TPE comprimido contra a boca, sem dizer como ele ficaria preso
nem de onde viria a força. **Revisão 3** trocou por um lábio de PP moldado na tampa. Ambas partiam
do mesmo engano: tratar a vedação como **axial** — aro ou lábio esmagado entre a tampa e a borda.
Vedação axial num retângulo sem trava não funciona, e o número é implacável: 32 kgf de força
permanente ao longo dos 435 mm de perímetro.

**A vedação certa é radial.** Uma saia da tampa desce dentro do pote e leva o vedante na sua face
externa. **O aro trabalha contra a parede do pote, não contra a borda.** Não existe força permanente
de fechamento: quem segura é a interferência lateral.

**Na revisão 10 o perfil mudou, a física não.** Em vez de um cordão maciço alojado num friso, o
vedante é um **U extrudado que calça numa lingueta** da saia — com 0,10 mm de aperto, segurando
sozinho, sem cola. Quem veda é a **perna de fora**, comprimida 0,35 mm contra a boca. Uma perna de
1,00 mm comprimida 0,35 é bem mais mole que um cordão de 1,40 comprimido 0,20: fecha mais leve com
a mesma vedação, e não há como montar errado — o U só entra de um jeito.

### 5.1 Por que a objeção da revisão 3 não se aplica

| | O que segura | Força |
|---|---|---|
| Aro **axial**, esmagado entre tampa e borda | força permanente de fechamento | **32 kgf o tempo todo** — precisa de trava |
| Aro **radial**, na parede | interferência lateral | **zero** em repouso; só atrito ao enfiar e tirar |

Com o aro comprimindo 0,20 mm contra a parede:

| Compressão | Arrancar reto | Descascando um canto |
|---|---|---|
| 0,15 mm | 3,8 kgf | 0,6 kgf |
| **0,20 mm** | **7,3 kgf** | **1,2 kgf** |
| 0,30 mm | 10,6 kgf | 1,8 kgf |
| 0,40 mm | 16,4 kgf | 2,7 kgf |

Ninguém puxa a tampa reta: levanta um canto e ela descasca, com ~1/6 do perímetro trabalhando por
vez. **1,0 kgf para abrir** é tampa de pote, não alicate.

Há um ganho de tabela que eu não tinha visto: **vedação radial tolera a borda flexionar.** Se o lado
reto abre um pouco, o aro acompanha o movimento da parede em vez de perder contato — que é
exatamente o que mata um aro axial. A **borda oca** cumpre esse papel desde a revisão 8: um caixão
de 3,80 × 12,0 mm que limita a flexão da boca a menos que a compressão de 0,20 mm — não para
segurar a tampa, para manter a boca redonda.

### 5.2 Cotas

```
boca do pote ......... 145,1 mm (parede da borda 1,20 mm nos quatro tamanhos)
face da saia ......... 144,2 mm — folga de 0,45 mm por lado
parede da saia ....... 1,20 mm
lingueta ............. 0,80 x 2,40 mm, recuada 0,20 em CADA face da saia
aro em U ............. 2,80 x 3,10 mm, perna 1,00, fundo 0,70, vão 0,70
                       calça na lingueta com 0,10 mm de aperto
                       -> 0,35 mm de compressão contra a parede da boca
saia + aro descem .... 6,60 mm dentro do pote (a boca tem 7,00 mm)
vão do deck .......... 141,8 mm, recebe o FUNDO RETO de 140,16 mm (+0,80/lado)
aro em U ............. 3,3 g, perímetro 435 mm
teca ................. corda redonda Ø1,40 em friso de 0,60, comprime 0,20 mm
                       -> 10,2 kgf de atrito, que é o que segura a placa
```

O plug faz três coisas de uma vez: **veda**, **forma a parede da bandeja** onde o pote de cima
apoia, e **centra a tampa**. O mesmo filete serve a tampa de teca, num friso 2,0 mm mais fundo.

### 5.3 O que ainda precisa de atenção

**Retenção do filete.** O friso tem 0,60 mm de profundidade. Um plug de parede fina sai disso por
**arranque** (stripping), com rampas nos dois ombros, sem gaveta no molde. O filete é montado
depois, esticado sobre o plug; a própria tensão mais os dois ombros o seguram contra o atrito da
parede. **Confirmar no primeiro tryout** — é o ponto que mais merece teste de vida (abrir e fechar
500 vezes e ver se o filete migra).

**Ar preso.** O filete só encosta nos últimos 2 mm do curso, mas isso ainda comprime o ar de dentro:
3,5 kPa (3,8 kgf) no 600 ml, 0,9 kPa (0,9 kgf) no 2,4 L. No 600 ml dá para sentir. Reduz-se com o
**chanfro de entrada da boca** (0,60 mm, já no modelo) ou aumentando-o para 1,5 mm. É o mesmo "pop"
que a OXO transformou em argumento de venda.

**Montagem.** O filete é peça montada — não existe bi-injeção no parque. 0,9 g de TPE mais alguns
segundos por tampa. O lado bom: o **mesmo filete serve as duas tampas**, então o molde dele
amortiza na linha inteira.

**Na revisão 8 o filete não mudou.** Mesma corda, mesma compressão, mesmo friso — só mudou o
diâmetro de trabalho, porque a boca passou de 145,0 para 146,1 mm.

### 5.4 O que entrega

**Entrega:** vedação contra umidade, poeira e cheiro, e resistência a tombo com o pote deitado.
Vedação radial com aro é o mesmo princípio de um O-ring — segura pressão, não só poeira.

**Não entrega sem teste:** estanqueidade garantida de cabeça para baixo com líquido. Com 0,20 mm de
compressão e a borda enrijecida é **plausível**, mas isso se mede no protótipo, não se promete na
planilha. Primeiro tryout com água colorida, pote deitado e de cabeça para baixo, 24 h.

### 5.5 Orçamento de altura

```
topo da borda ................... 62,0 mm   (600 ml)
piso da bandeja da tampa ........ 60,0 mm   = PLANO MODULAR, 2,0 mm abaixo do topo
vão livre da bandeja ............ 143,3 × 77,4 mm  (recebe o fundo reto de 141,67)
plug ............................ desce até 8,0 mm abaixo do topo, dentro da boca
```

O fundo do pote de cima tem que pousar no piso **junto à parede da bandeja** — que é a parede do
plug. A carga desce plug → topo da borda → perna de dentro → flare → parede do pote.

### 5.6 Capacidade de borda × capacidade útil

Número que nenhuma revisão anterior tinha olhado, e que a placa de teca tornou grande demais para
ignorar: **o plug come volume**. A capacidade nominal é de **borda** — convenção do setor e de todas
as revisões anteriores —, mas a tampa desce 2,0 mm (plano modular) mais a espessura dela:

| Tampa | Desce | Desloca | 600 ml | 1,2 L | 1,8 L | 2,4 L |
|---|---|---|---|---|---|---|
| Teca (placa 8 mm) | 10,0 mm | 114 ml | **486 ml** | 1.086 ml | 1.686 ml | 2.286 ml |
| PP (plug 8 mm) | 10,0 mm | 114 ml | **486 ml** | 1.086 ml | 1.686 ml | 2.286 ml |

No 600 ml a teca leva **19% do volume**. Na revisão 8 as duas tampas descem igual (10,0 mm), então
o número é o mesmo para as duas. Nos tamanhos maiores o peso relativo cai (5% no 2,4 L),
porque o deslocamento é constante e a capacidade cresce.

**Decisão em aberto:** rotular por borda (como está) ou re-resolver a linha para que a capacidade
*útil* seja 600n. A segunda opção sobe as alturas e quebra o passo de 60 mm — teria de vir com um
módulo novo.

---

## 6. As três tampas

Três tampas e um só bocal. **O vedante deixou de ser um só:** as duas de PP levam o aro em U calçado na lingueta; a teca ficou com corda redonda em friso, porque uma lingueta de 0,80 mm em madeira quebra. A de PP passa a fechar com **duas travas de clipe**, uma por
lado comprido, cobrindo 58% do comprimento — é o layout do STL de referência, e é o oposto das
6 abas de 18 mm da revisão 7.

| | **Teca** | **PP com 2 travas** | **PP de correr** |
|---|---|---|---|
| O que é | placa maciça 144,2 × 81,0 × **5,0** mm | saia + deck + aba + 2 travas de 86 mm | a de PP + bolso, janela e canal em U |
| Vedação | corda de silicone Ø1,40 em friso usinado | **aro em U** (2,80 × 3,10) calçado na lingueta | o mesmo aro em U **+ 2º aro** Ø1,20 na gaveta |
| Retenção | **só atrito**: 10,2 kgf reto, 1,7 descascando | **trava geométrica**: sair exige abrir 0,80 mm | as mesmas duas travas |
| Plano modular | o **topo da placa**, que *pousa no degrau* | o topo do deck | o topo do deck *e* o da gaveta |
| Medida máxima | 144,2 × 81,0 mm | 148,1 × 89,5 mm | 150,1 × 89,5 mm (o lábio do bico) |
| Peso / custo | 37 g em teca · CNC, sem molde | 23,2 g em RP 141 · R$ 0,22 | 24,2 g + fecho de 2,7 g |

**A tampa volta a ser PP.** Nas revisões 6 e 7 ela era PEAD HA 7260, escolhido por ser a resina mais
barata da casa. Em PP RP 141 (R$ 9,55/kg contra 9,34) a tampa custa R$ 0,23 em vez de R$ 0,21 — dois
centavos —, e em troca a linha volta a ser **monomaterial**, que era o único argumento contra o PE
que continuava valendo (o de reciclagem) e o mais sério (compra de PE é residual: 1,1 t em 12 meses
contra as 5,5 t/ano que 200 mil tampas pediriam).

### 6.1 Tampa de PP com trava de clipe

**A aresta de engate agora é material de verdade.** A saia externa da borda termina no ar, 10 mm
abaixo do topo: a face de baixo dela é um anel horizontal de **1,20 mm**, e o gancho avança
**0,80 mm** nele — 67% de engate. Não é canaleta, então o molde continua abrindo sem gaveta.

```
deck ............ passa 1,80 mm/lado da borda -> 157,3 mm de comprimento
travas .......... 2 × 89 mm × 1,00 mm; uma por lado COMPRIDO
                  face interna a 0,30 mm da face externa da borda
gancho .......... avança 0,80 mm sob a aresta; braço de 10,0 mm até ela
rabo ............ 6,0 mm abaixo do gancho, abrindo 1,50 mm para o dedo
medida máxima ... 157,3 × 93,4 mm (a trava só cresce a LARGURA)
plug ............ desce 8,0 mm na boca, com o friso do filete
bandeja ......... piso 2,0 mm abaixo do topo da borda = plano modular
```

**Cada trava fecha com 2,0 kgf, uma de cada vez.** Abrindo pelo rabo, a alavanca de 1,6× deixa
**1,2 kgf** no dedo. A deformação de fibra no fechamento é de **1,20%**, contra os ~8% em que o PP
randômico escoa — folga de 6,7×.

**É essa a diferença entre as duas tampas.** Na teca o filete faz as duas coisas: veda e segura.
Na de PP ele **só veda** — quem segura é a trava, e a trava é um **bloqueio geométrico**: para a
tampa sair, ela tem de abrir 0,80 mm. Por isso a de PP pode prometer hermeticidade sob transporte e
a de teca não.

**Por que duas grandes e não seis pequenas.** As travas ficam só nos lados compridos, que são os
flexíveis; os curtos são rígidos e não precisam. É o que a referência faz, e reduz de 6 para 2 as
feições que a ferramentaria tem de resolver.

### 6.1.1 O que não está resolvido na trava

**A extração ficou mais fácil, mas continua sendo arraste.** A contra-saída do gancho caiu de
**1,85 para 0,80 mm**, e a trava é uma aba livre nos três lados (fenda de ~1 mm) com 10 mm de
braço — dentro do que se faz todo dia em tampa de clipe. Ainda assim é item de ferramentaria, a
fechar antes de orçar o molde. **A fenda não está na malha**: é desenho de CAD.

**A dobradiça viva.** O braço de 10,0 mm com 1,00 mm de espessura funciona como viga engastada no
cálculo, mas uma trava de pote real é **sobre-centro**: ela passa de um ponto morto e trava lá.
Essa geometria não está modelada — o que existe é o gancho e o encosto. Detalhar a dobradiça é o
próximo passo do desenho da tampa.

**Os lados curtos não têm trava.** Como a vedação é radial, a boca tolera um pouco de levantamento
sem perder contato. Mas se o protótipo mostrar a tampa abrindo nos cantos, a resposta é uma
terceira trava (no meio de um lado curto) ou o bombê da seção 3.3.

### 6.2 Tampa de teca

Cadeia própria: teca em tora e ripa serrada (CODPROD 6759), planta **WOOD** (CNC RXK2513,
moldureira, lixadeiras, prensa de alta frequência) e a **Teak Brazil**. Tampa de madeira já é
produto corrente com FSC 100%. Sem molde — programa de CNC e gabarito.

**Placa maciça de 144,9 × 79,0 × 8,0 mm**, ~59 g em teca seca, com **friso usinado na face lateral**
alojando o filete de TPE. Sem trava: segura pelo atrito do filete, 7,4 kgf reto.

**O ponto que estava em aberto na revisão 6 fechou sozinho.** Lá a teca precisaria de um poço da
bandeja usinado, senão não empilharia. Agora **o topo da placa É o plano modular**: ele fica 2,0 mm
abaixo do topo da borda e o fundo reto do pote de cima pousa direto nele. Nada a usinar.

**Com a borda alta, a teca ganhou moldura.** A placa fica embutida 2,0 mm dentro de uma borda de
12 mm: a madeira aparece emoldurada pelo aro de PP, em vez de rente a ele. É ganho de desenho que
veio de graça com a referência.

**Dois cuidados que continuam sendo de madeira, não de plástico:**

1. **Movimentação com a umidade.** Teca maciça de 143 mm trabalha no sentido transversal. A
   profundidade do friso (0,60 mm) tem de ser especificada com essa movimentação, ou a compressão
   de 0,20 mm do filete some no inverno seco. É o item a medir no primeiro protótipo.
2. **Contato com alimento.** A face de baixo e o friso ficam voltados para dentro do pote. Selante
   ou óleo de grau alimentício, e a definição entra na ficha do produto, não no desenho.

### 6.3 Qual PP na tampa — as três famílias — PARADO

> Não há mais tampa em PP na linha. Fica registrado porque a correção sobre as famílias de PP > (heterofásico é opaco e não aceita dobradiça viva) vale para qualquer peça futura.

"Copolímero" não é uma coisa só, e a diferença muda a tampa. As três famílias que a casa já compra:

| Família | O que é | Comporta-se | Grades em casa | Preço (compra 12 m) |
|---|---|---|---|---|
| **Homopolímero** | só propeno | o mais rígido e o mais transparente com clarificante, mas **quebradiço no frio** | H 105 (925,9 t), H 103 (473,4 t) | R$ 11,06 / R$ 9,90 |
| **Copolímero randômico** | 2–6% de eteno espalhado na cadeia, atrapalhando a cristalização | **transparente e brilhante**, menos rígido, bem menos quebradiço | **RP 141 (299,1 t)**, RP 340 S (49,5 t) | **R$ 9,54** / R$ 17,00 |
| **Copolímero heterofásico (de impacto)** | tem uma fase de borracha dispersa dentro | **impacto altíssimo, inclusive a frio**, mas **opaco/leitoso** | CP 141 (108,9 t) | R$ 10,52 |

**Correção da revisão anterior:** a recomendação genérica de "CP 141 copolímero" para a tampa estava
imprecisa. O certo é **PP RP 141 randômico**, por três motivos:

1. **Transparência.** O CP 141 é heterofásico — sai leitoso. Se a tampa for transparente como o corpo,
   heterofásico não serve.
2. **Dobradiça viva.** A aba do bico dosador precisa de dobradiça viva, e dobradiça viva **não funciona
   em copolímero heterofásico**: a fase de borracha impede a orientação molecular que dá vida à
   dobradiça. Homopolímero e randômico funcionam; randômico é o mais tolerante.
3. **Preço e escala.** R$ 9,54/kg com 299 t/ano já comprados — é o mais barato dos três e o de maior
   volume depois do H 105.

O heterofásico continua fazendo sentido **se a tampa for colorida e sem dobradiça** (a versão de teca,
por exemplo, não tem aba nenhuma). Para a linha toda, RP 141.

Tampa em RP 141: 24,5 g → **R$ 0,23**.

### 6.4 A tampa de correr, com bico em U — ENTREGUE na revisão 9

> Esta seção ficou **PARADA** desde a revisão 6, com a nota "se voltar uma terceira tampa, é daqui
> que parte". Voltou. O que segue é o que a revisão 9 entregou, e no fim o que do estudo antigo
> sobreviveu e o que não sobreviveu — porque metade dele estava errada.

Requisito: prático, que não suje, sem copinho dosador e sem peça cara. E ainda tem que respeitar o
plano modular — nada pode passar acima dele, senão o pote de cima não assenta. O Ricardo acrescentou
o que define a peça: **bico aberto em "U", não fechado em "O"**, para escorrer líquido.

**O mecanismo: gaveta na tampa.** Um painel que corre em trilhos dentro de um bolso no piso da
bandeja, e que fecha a janela por baixo. Foi escolhido contra tampa de rosca e contra aba com
dobradiça viva porque é o único que não passa acima do plano modular em nenhuma posição — nem
aberto. As cotas saem de `calculo-correr.py`, que importa `calculo-modular.py`:

| | cota | de onde vem |
|---|---|---|
| Janela | 22 × 46 mm, cantos R3 · **1004 mm²** de passagem | a maior que cabe no lado curto com o bolso inteiro dentro da bandeja |
| Bico | **46 mm — a mesma largura da janela** | correção do Ricardo; hoje é verificação automática |
| Gaveta | 30 × 60 × **1,80 mm**, curso **24 mm** | a espessura vem do friso do 2º aro, não da carga: com o 2,4 L cheio em cima ela flecha 0,04 mm |
| 2º aro | Ø1,20 de TPE, sobra 0,35 mm do friso | **2,7 kgf** para correr, que é o atrito dele comprimido |
| Canal | piso em +1,20, paredes até +4,00, lábio de 0,40 na ponta | 2,80 mm de profundidade útil, aberto em cima |
| Caminho | rampa **18°** (6,0 mm de corrida) + vertedouro **49°** (3,20 mm) | o vertedouro é curto porque não pode cortar o friso do filete |

**Por que o vertedouro é íngreme.** O canal não pode descer abaixo de z = 0 em cima da borda — ali a
tampa *pousa* no pote — nem cortar o friso do filete, que começa em −3,00 na face do plug. A primeira
versão que desenhei cortava o friso: a tampa pareceria certa e **não vedaria**, mesmo de gaveta
fechada. Hoje `verifica-montagem.py` mede na malha que a parede do plug some acima do friso.

**A posição foi medida.** Três posições cotadas com teste de caber de verdade — o bolso inteiro tem
de ficar dentro da bandeja, com a gaveta aberta e fechada:

| | lado curto (A) | canto (B) | lado comprido (C) |
|---|---|---|---|
| Janela | 22 × 46 mm | 19 × 34 mm | 24 × 70 mm |
| Passagem | **1004 mm²** | 626 mm² | 1671 mm² |
| Travessia do líquido | **0 mm** | 17,8 mm | 0 mm |

Eu preferia o canto — parecia o lugar natural, e o R10 já fazia a curva do vertedor. A conta derrubou:
metade da área e 17,8 mm de travessia. Ficou a **A**, escolha do Ricardo.

**O que do estudo antigo sobreviveu:**

- a bandeja como bacia anti-gota — o bolso faz esse papel;
- o **lábio de corte de 0,40 mm** na ponta, que quebra o filme e solta a gota;
- zero peça comprada, tudo no sentido de abertura do molde.

**O que não sobreviveu, e por quê:**

- **o furo no canto** — medido, perde para o lado curto (acima);
- **a aba com dobradiça viva** — não fecha por baixo e não leva aro; a gaveta fecha e veda;
- **"bico moldado dentro do poço: descartado"** — o estudo antigo dizia que não resolvia melhor que o
  lábio. Estava errado: sem canal com paredes, o líquido que sai de uma janela de 46 mm espalha pela
  face da tampa. É exatamente o ponto que o Ricardo levantou.

**O que ainda falta (é CAD, não malha):** os **batentes de fim de curso** da gaveta e o puxador.

**O estudo original, para registro:**

*Conceito da revisão 6 — a bandeja é o vertedor.* A modularidade já obriga a tampa a ter uma bandeja
rebaixada de 2,0 mm. Ela é reaproveitada como bacia anti-gota, sem peça nova:

1. **Um furo de vazão no canto** da bandeja (≈ 25 × 15 mm), encostado na parede.
2. **Um entalhe de 12 a 15 mm na parede da bandeja**, no mesmo canto, por onde o líquido sai quando o
   pote inclina. O canto R10 já faz a curva do vertedor — não precisa moldar bico nenhum.
3. **Lábio de corte de 0,4 mm** na aresta externa do entalhe: quebra o filme de líquido e faz a gota
   se soltar em vez de escorrer pela face do pote. É o detalhe que resolve o "não vai sujar".
4. **Piso da bandeja com caimento de 2 a 3° para o furo.** O que respinga ou volta cai na bandeja e
   escorre de volta para dentro do pote pelo mesmo furo. Nada fica na parte de fora.
5. **Aba com dobradiça viva** fechando o furo, rente ao piso. Ela não veda — quem veda é o aro do
   plug. A aba só barra poeira e cheiro, e abre com o polegar.

Por que é barato: **zero peça adicional**, zero componente comprado, tudo na mesma ferramenta da tampa,
e sem gaveta no molde — o furo, o entalhe e a aba saem todos no sentido de abertura.

Por que empilha: a aba fecha rente ao piso da bandeja, que é o plano modular. O entalhe tira um pedaço
da parede da bandeja num canto, onde o pote de cima tem raio e quase não apoia.

**Alternativas consideradas:**

- **Bico moldado dentro do poço** — mais "desenhado", mas precisa de poço mais fundo, encarece a
  ferramenta e não resolve melhor a gota que o lábio de corte.
- **Pump comprada** — a casa já compra a válvula pump (CODPROD 10085) para o porta-detergente 545/553.
  Faz sentido para a versão de pia, de uso com uma mão só, mas a pump passa muito do plano modular:
  vira SKU "topo da pilha", não versão modular. E é peça comprada, contra zero peça da bandeja-vertedor.
- **Copinho dosador** (o do porta-sabão em pó ref. 008) — descartado a pedido.

### 6.5 Vedação tipo Tupperware — estudo, não implementado

Pedido de referência: "a vedação do pote da Tupperware é incrível, queria algo similar".
O mecanismo foi levantado e orçado na **seção 13**. Decisão de 21/09/2026: **fica como estudo**,
a linha segue com a tampa PE da revisão 6 como está.

### 6.6 Processo do aro de TPE
**Não há bi-injeção no parque**: o aro é peça injetada à parte e montada, ou comprada pronta. Peso
2,6 g, seção 2,8 × 2,2 mm, perímetro 383 mm. Recotar o Karinprene 45 (dureza 45 shore), sem compra
desde 2022.

---

## 7. Matéria-prima e custo de material

Preços reais de compra dos últimos 12 meses (`TGFITE`/`TGFCAB`):

| Material | Preço médio | Volume 12 m | Uso |
|---|---|---|---|
| PP H 105 homopolímero com clarificante | **R$ 11,06/kg** | 925,9 t | corpo transparente |
| PP RP 340 S randômico fluidez 45 | R$ 17,00/kg | 49,5 t | alternativa de fluidez para o 2,4 L |
| PP RP 141 randômico fluidez 40 | **R$ 9,54/kg** | 299,1 t | **tampas** |
| PP CP 141 copolímero heterofásico | R$ 10,52/kg | 108,9 t | tampa colorida sem dobradiça |
| PEAD HA 7260 IF 20 | R$ 9,34/kg | 1,1 t | (descartado na revisão 8 — ver seção 6) |
| TPE Karinprene 45 | sem compra | — | aro de vedação, a recotar |

| Item | Peso | Resina |
|---|---|---|
| Corpo 600 ml | 47,1 g | R$ 0,52 |
| Corpo 1,2 L | 80,8 g | R$ 0,90 |
| Corpo 1,8 L | 113,8 g | R$ 1,27 |
| Corpo 2,4 L | 150,9 g | R$ 1,69 |
| **Tampa de PP com 2 travas** | **24,5 g** | R$ 0,23 |
| Tampa de teca (placa maciça 8 mm) | 59 g em teca | CNC, sem resina |
| **Filete de TPE (nas duas tampas)** | **0,9 g** | a cotar |

Só matéria-prima. Transformação entra pelo custo do PCP; a tampa de teca, pelo custo da WOOD.

**O que a revisão 8 custou em resina.** Os quatro corpos somam **398,4 g** contra 373,1 g na
revisão 7 — **+25,3 g, +6,8%**, ou R$ 0,28 por jogo de quatro. Vem todo do footprint maior, que
vem da borda oca (seção 3.2). A tampa, indo de PEAD para PP, sobe de R$ 0,21 para R$ 0,23.

---

## 8. Ferramental

Escopo na revisão 8: **4 moldes de corpo + 1 molde de tampa de PP + 1 molde de filete de TPE
= 6 ferramentas.** A tampa de teca não usa molde (CNC); o filete serve **as duas**.

**Os moldes de corpo continuam de duas placas, sem gaveta.** Descendo, a peça só estreita por fora
(153,7 → 148,9 → 142,5 → 138,5) e por dentro (146,1 → 140,2). O que entra de novo é a **nervura do
canal**: 1,20 mm de espessura por 8,6 mm de altura (7,2:1), contínua nos 466 mm de perímetro, na
cavidade. Pede raio no pé, saída própria e escape de ar na ponta — e é o item novo a orçar.

**A tampa ficou mais fácil que na revisão 7.** Saem as 6 abas com farpa de 1,85 mm; entram 2 travas
com gancho de 0,80 mm, livres nos três lados. Continua sendo extração por arraste com a aba
flexionando, mas com metade da contra-saída e um terço das feições.

Referências dos próprios orçamentos com a MR Plastic Mould (`AD_ORCAMENTO`, USD): corpo lixeira
12 L / 380 t = 36.900 · 284-U / 280 t = 20.100 · 214-U / 250 t = 18.900 · corpo 026 / 120 t = 6.300 ·
tampa 026-T / 90 t = 5.500 · **115/1 "potes modulares" 2 cav = 47.100 (aprovado)**.

Faixa a cotar: corpos 2 cav entre USD 25–45 mil cada (o 2,4 L no topo, por profundidade, polimento,
placa impulsora e agora a nervura do canal), tampa USD 15–20 mil, filete de TPE ~USD 8 mil.
**Ordem de grandeza USD 140–190 mil.**

---

## 9. Capacidade e ciclo

2 cavidades, 20 h úteis/dia, 22 dias. Ciclos um pouco maiores que na revisão 1 por causa da
extração da peça reta (mais tempo de resfriamento antes de arrancar do macho).

| Tamanho | Ciclo est. | pç/h | pç/mês | Resina |
|---|---|---|---|---|
| 600 ml | 17 s | 424 | 186 mil | 20,7 kg/h |
| 1,2 L | 21 s | 343 | 151 mil | 25,7 kg/h |
| 1,8 L | 25 s | 288 | 127 mil | 30,6 kg/h |
| 2,4 L | 29 s | 248 | 109 mil | 34,9 kg/h |

**Risco de preenchimento no 2,4 L:** L/t de 224 com parede de 1,40 mm. Viável com o PP de alta
fluidez que já se compra, mas no limite. Mitigar com câmara quente de **2 pontos de injeção** no
fundo, ou parede de 1,5 mm, ou RP 340 S. Definir no Moldflow antes de fechar o molde.

---

## 10. Mantimento — o que cabe

| Pote | Arroz | Feijão | Açúcar | Macarrão |
|---|---|---|---|---|
| 600 ml | 0,51 kg | 0,48 kg | 0,54 kg | 0,21 kg |
| 1,2 L | 1,02 kg | **0,96 kg (pacote de 1 kg)** | 1,08 kg | 0,42 kg |
| 1,8 L | 1,53 kg | 1,44 kg | 1,62 kg | 0,63 kg |
| 2,4 L | **2,04 kg (pacote de 2 kg)** | 1,92 kg | 2,16 kg | 0,84 kg |

A escala fecha com embalagem de mercado: o 2,4 L recebe o pacote de 2 kg de arroz e o 1,2 L recebe
o de 1 kg de feijão — que era justamente o que a escala anterior (500/1000/1500/2000) não fazia.

---

## 11. Próximos passos

1. **Aprovar o footprint de 147,5 × 84,3 mm** (era 153,7 × 87,8 na revisão 8). Ele *encolheu*: o
   dente custa 3,18 mm/lado onde a borda oca custava 5,60.
2. **Cotar o perfil em U de silicone** (2,80 × 3,10 mm, perímetro 435 mm) com o extrusor, e pedir
   amostra antes do try-out — é ele que decide a vedação, e não existe maneira de imprimi-lo.
3. **Confirmar a saída de 0,5°** com o design — é o que separa "reto" de "aninha no frete".
4. **Preencher `AD_INJETORAFICHA`** (curso de abertura, curso e força de extração) para as 46 injetoras.
5. **Reabrir o Projeto 115** e renegociar com a MR Plastic Mould a partir da cotação aprovada.
6. **Recotar o TPE Karinprene 45** — agora com volume das duas tampas.
7. **Design da tampa**: a fenda que recorta as duas travas, a dobradiça sobre-centro (6.1.1), a
   saia decorativa da referência, e os batentes de fim de curso e o puxador da gaveta (6.4).
8. **Moldflow do 2,4 L** (L/t 224) e estudo de extração da peça reta com a nervura do canal.
9. **Try-out**: reservar INJ 32 (380 t) para o 2,4 L e INJ 25/24 (250 t) para o 1,8 L.
10. **Decidir o rótulo**: capacidade de borda (como está) ou re-resolver para capacidade útil (5.6).
11. **Decidir se a tampa de correr vira ferramenta agora** ou depois do try-out das outras duas: é
    molde novo, mais a gaveta e o 2º aro, contra uma linha que hoje tem 6 ferramentas orçadas.

---

### Consultas usadas

`TPRWCP` + `TPRCAP` (parque e tonelagem) · `TPRWCP.AD_CICLOATUAL/AD_DHCICLO` (ciclo e estado ao
vivo) · `TPRAPA`→`TPRAPO`→`TPRIATV` (que peça roda em qual máquina, 24 meses) ·
`AD_FICHATECNICA` (ciclos de referência) · `AD_PROJETOS`/`AD_MOLDE`/`AD_ORCAMENTO` (projeto 115 e
benchmark de ferramental) · `TGFITE`/`TGFCAB` (preço real de resina e venda dos kits) ·
`TGFPRO` (linha modular atual, tampas, teca, TPE).

Memória de cálculo: `calculo-modular.py`.

---

## 12. Modelo 3D

`gera-3d.py` constrói o sólido a partir das mesmas cotas — **importadas de `calculo-modular.py`, não
copiadas** — e escreve **onze** STL em `stl/`: os quatro corpos, a placa de teca, a tampa de PP com
as duas travas, a tampa de correr, a gaveta, o 2º aro, o aro em U e a corda da teca. O visualizador interativo
remonta a malha a partir da mesma receita de anéis, bandas e tampos (`perfis.json`), então desenho e
STL não divergem.

**Como o sólido é construído:** cada peça é uma casca fechada feita de seções de retângulo com
cantos arredondados empilhadas em alturas diferentes; bandas de quadriláteros ligam um anel ao
seguinte e tampos em leque fecham as pontas.

**O que a revisão 9 acrescentou ao gerador: furo e entalhe.** A regra "(altura, comprimento)" não
expressa uma janela nem uma rampa, e a tampa de correr precisa das duas. Um anel passou a poder vir
como **lista de pontos livres** `(x, y, z)`, e `banda()` passou a **pular o quadrilátero de largura
zero** — onde o entalhe come a faixa inteira, dois anéis coincidem naquele trecho, e emitir o
quadrilátero ali criaria triângulo de área zero e reprovaria na checagem de normais. Pulado, a casca
continua fechada: a aresta passa a ser compartilhada pelas bandas de cima e de baixo, uma em cada
sentido. A tampa de correr é uma casca de **gênero 1** — uma rosca, que é o que um furo faz — feita
de 20 anéis, mais os prismas do canal, dos trilhos e das duas travas.

**Conferências que a malha faz sozinha** (saem no terminal a cada geração):

| Verificação | Resultado |
|---|---|
| Volume assinado positivo **e normais consistentes** nas onze peças | casca fechada e orientada para fora |
| **Seção conexa em toda a altura** nos quatro corpos | o material de cada nível encosta no do nível seguinte |
| Autoteste: o mesmo critério roda contra a geometria da **revisão 7** | tem de **reprovar** — e reprova |
| Cavidade × capacidade nominal | 599,6 / 1199,3 / 1799,1 / 2398,9 ml contra 600 / 1200 / 1800 / 2400 — dentro de **0,07%** |
| Peso da malha × `calculo-modular.py` | 52,9 / 80,8 / 113,8 / 150,9 g nos corpos, 59 g na teca, 24,5 g na tampa de PP, 23,2 na de correr |
| Malha do visualizador × STL do Python | `verifica-malha.js`: 0,00% nas **onze** peças |
| Montagem: pote × tampa × vedante, medido por raio na malha | `verifica-montagem.py`, **16 conferências** — o U invade a boca 0,39 mm, o dente mede 3,10 na altura em que o gancho pega, o gancho avança 0,76, a placa de teca para no degrau, a janela é furo mesmo, a gaveta a cobre, o canal é aberto em cima e o vertedouro não corta a lingueta |
| A página inteira do visualizador, não só a malha | `verifica-pagina.js` monta as 16 combinações de vista × tampa com um three.js de mentira |

**A verificação nova da revisão 8, e por que ela existe.** Na revisão 7 a boca media 144,95 mm e a
face externa do corpo, 141,55: o colar era um anel de material entre 144,95 e 148,55 **pairando
sobre um corpo que ia só até 141,55**. As duas superfícies horizontais em `z_col` se cancelavam, a
malha fechava, o volume assinado dava um número plausível e as normais estavam certas — e a peça
estava **em dois pedaços**. Impresso, o colar sairia solto.

Nem volume assinado nem normais pegam isso. `secao_conexa()` percorre a altura, monta a coroa (ou
as duas coroas, na faixa do canal) de cada nível e exige interseção radial com a do nível seguinte.
E, porque **verificação que nunca disparou não prova nada**, `autoteste_conexao()` reconstrói a
geometria da revisão 7 e exige que o mesmo critério a reprove; se não reprovar, o gerador sai com
erro.

**As três da revisão 7, que valem manter registradas:**

1. **O filete estava 0,40 mm aquém da boca.** A fórmula usava `FILETE_SOB − FRISO_PROF` em vez de
   `FILETE_D − FRISO_PROF`. Não vedaria nada, e nenhuma checagem de malha acusa.
2. **Metade das abas entrava espelhada no visualizador.** Espelhar inverte a mão: três abas com
   volume negativo cancelavam as outras três, e o total batia com o de uma tampa **sem aba nenhuma**.
3. **O STL saiu com Y para cima em vez de Z.** Volume assinado e normais são agnósticos a eixo e
   passaram os dois. Apareceu quando a área de contato com a mesa deu **zero**.

E a da revisão 6: a tampa saiu com o piso da bandeja invertido, malha **estanque**, volume assinado
plausível (17,5 g contra 27,6 reais). Foi ela que trouxe `normais_consistentes()`.

**O que o modelo não é.** É malha, não sólido CAD: serve para conferir encaixe, empilhamento e
volume, e para imprimir protótipo. **O molde precisa do CAD paramétrico do projetista.** Faltam no
modelo: a **fenda de ~1 mm** que recorta as duas travas nos três lados livres, a saia decorativa da
tampa que a referência mostra, e os batentes de fim de curso e o puxador da gaveta (6.4). O filete está
desenhado na medida livre, e por isso invade 0,2 mm a boca no modelo — é justamente a interferência.

O corte do visualizador é onde se vê a borda nova: a parede reta, o web, o dente com o gancho por
baixo dele, o degrau interno e o aro em U calçado na lingueta.

---

## 13. Estudo de referência — a vedação da Tupperware

> **Status: não implementado.** Levantado em 21/09/2026 a pedido, orçado, e deixado registrado.
> A linha continua com a tampa PE da revisão 6. Números reproduzíveis em
> `estudos/vedacao-tupperware.py`.

### 13.1 O que a patente diz

A patente original é a **US2487400A**, de Earl Tupper, depositada em 1947 e concedida em
08/11/1949 — **expirada há mais de 60 anos, princípio em domínio público**. O título já entrega
metade: *"Open mouth container and **nonsnap** type of closure therefor"*.

Três coisas fazem a vedação, e só uma é a que todo mundo comenta:

1. **Canal em U que engole a borda.** A tampa tem *"an upwardly directed and inverted U-shaped
   annular groove extending from the periphery"*; o pote tem a borda em **cordão** (*"double
   annular beads, outer annular beads, and inner annular beads"*). O cordão entra no canal e as
   duas paredes o apertam de faces opostas — *"a seal is effected between the engaging walls of
   the closure imposing **opposite pressures**"*. **Dois contatos radiais em faces opostas da
   mesma parede**, não junta achatada.
2. **É nonsnap.** Sem trava; segura por atrito no canal. É o mesmo requisito que o Ricardo deu na
   primeira mensagem — "sem trava, liso".
3. **O burp.** Expulsar o ar deixa o interior abaixo da atmosfera e a tampa flexível é sugada.

**Ressalva de método:** não consegui abrir o texto integral da patente — o proxy de saída desta
sessão bloqueia `patents.google.com`, `justia`, `freepatentsonline` e a Wikipédia. As citações
acima vieram de resumos de busca, **não do documento original**. Conferir antes de virar
especificação.

### 13.2 O que não dá para copiar, e por quê

**O burp está fora, e o motivo é estrutural.** A tampa da Tupperware é uma membrana de PEBD mole.
A nossa **carrega o pote de cima**: o piso da bandeja é o plano modular e tem de ser um datum
rígido. Membrana e datum são requisitos opostos. Dá para copiar a geometria da vedação; o sistema
inteiro, não.

### 13.3 Por que não sai de graça como saiu a garra

Na revisão 6 a sobretampa não custou nada ao pote porque o lábio da aba já era o ressalto de que a
garra precisava. Aqui não:

- o **topo da borda é plano** (4,40 mm/lado de mesa lisa): não há cordão em pé para o canal agarrar;
- a **canaleta em U que o pote já tem** (1,84 mm/lado, entre o corpo em 139,6 e o lábio em 143,3)
  **abre para baixo** — uma tampa que desce de cima não alcança.

### 13.4 Os dois caminhos, com número

| | **A — só na tampa** | **B — canal de faces opostas** |
|---|---|---|
| Muda o pote? | **Não** | **Sim**: cordão de 1,0 × 2,2 mm em pé no topo da borda, nos 4 moldes de corpo |
| Vedação | 2 selos **em série**: lábio no furo + cordão/garra por fora | 2 selos em **faces opostas** do mesmo cordão |
| Arranque reto (PEAD) | 4,3 kgf com 0,30 mm de interferência | 5,1 kgf com 0,20 mm |
| Descascando um canto | 0,7 kgf | 0,8 kgf |
| Depende do deck ficar plano? | Não — a reação fecha no aro do piso da bandeja | Não — as forças se fecham dentro do canal |

**Caminho A** resolveria de quebra o beco da revisão 6. Lá o lábio de vedação no furo não coube
porque a fenda de 0,95 mm ao lado da parede do poço era fina demais para o macho. **Pendurando o
lábio na aresta do piso da bandeja** (z = −3,50) em vez de ao lado da parede, a fenda some: sobra
um lábio de **3,6 × 0,60 mm com 0,30 mm de interferência** contra o furo, e a reação fecha no
próprio anel do piso — um aro em compressão, que é rígido no plano dele.

**Caminho B** é o mecanismo da patente do jeito dela, e é o único que dá o *"opposite pressures"*.
Preço: a borda muda nos quatro moldes de corpo, e o 2,4 L já é o mais caro do escopo.

**Em PEBD os dois caminhos dão 0,6–0,9 kgf** — mole demais para segurar. Mais um voto no PEAD
(seção 6.1.6).

### 13.5 Liberdade de operação

A US2487400 está expirada, mas o campo é povoado de patentes posteriores sobre geometrias
específicas de cordão e nervura — US5356026 (*Double seal container*), EP0283630 (*rim bead with
an engaging region formed inwardly and below it*), WO2008048406 (*double bead sealing system*).
**Antes de abrir molde com qualquer um dos dois caminhos, busca de liberdade de operação é etapa
real, não formalidade.**

---

## 14. O STL de referência — o que foi medido e como

Arquivo: `REF_231.stl`, binário, **66 591 triângulos**, cabeçalho `STL generated by
ImageToStl.com`. Duas cascas separadas (busca em profundidade sobre as arestas): um **corpo** e uma
**tampa**, deslocados do zero — é um recorte de uma cena maior, não uma peça posicionada.

**A escala.** O arquivo não traz unidade útil: a caixa envolvente do corpo dá 12,9 × 19,8 × 5,6.
Medindo a **parede** em cortes horizontais, ela dá **0,113** constante. Parede de pote injetado em
PP é 1,0–1,4 mm, então a escala é **1:10** — e com ela todo o resto fecha: corpo de
129,1 × 197,6 × 56,3 mm, que é um pote de mantimento plausível.

**O que foi medido, e como:**

| Medida | Método | Resultado (×10) |
|---|---|---|
| parede | corte horizontal a meia altura, distância entre as duas coroas | 1,13 mm |
| altura da borda | varredura da meia-largura externa por altura; ela salta de 5,489 para 6,286 em y = 3,90 | 17,3 mm, 31% do pote |
| saliência da borda | mesma varredura, diferença entre o máximo da borda e o da parede | 9,6 mm/lado |
| perfil da borda | corte vertical no meio do lado comprido, contorno encadeado e simplificado (Douglas-Peucker) | topo chato 4,3 mm, raio 2,5 fora, 1,9 dentro |
| travas | vértices nos 0,25 mm mais externos em X, extensão em Z | 2 travas, 115,9 mm cada = 58% do comprimento |
| gancho | corte vertical passando pela trava | pega 19,5 mm abaixo do topo; rabo até 39 mm |

**O que a referência não é.** É modelo de aparência, não de fabricação: no corte, a borda aparece
como um **bloco maciço de 8,5 × 17,5 mm**. Nenhuma peça injetada tem seção assim — o que existe na
peça real é uma casca de parede constante. Por isso a revisão 8 tomou da referência a **forma e o
layout** (borda alta com face externa reta, topo chato com raios generosos, aresta de engate na
base, duas travas largas nos lados compridos) e construiu a **seção** do jeito que se injeta: casca
oca, parede constante, saia de ponta livre.

E foi justamente ter de construir a seção de verdade que revelou o erro da revisão 7 (seção 12).

Os scripts da medição ficam no diretório de trabalho da sessão, não no repositório — o que vale
aqui é a tabela acima e o `calculo-modular.py`, que é a fonte das cotas.

---

## 15. Terceira tampa — de correr, com gaveta e bico em U

**Estado: posição A fechada, cotas conferidas no cálculo, ainda sem 3D** (o porquê está em 15.6).
Memória: `calculo-correr.py` · desenhos: `desenhos/gera-svg-correr.py`.

O pedido: uma tampa de correr, com **outro aro de TPE**, e um bico na própria tampa **aberto em U,
não fechado em O**, para o líquido escorrer e a peça poder ser lavada. (A referência enviada,
`claude.ai/artifact/DwtbeRFf4zc1VgXNDiFngC`, não abriu — voltou "not found".)

### 15.1 O mecanismo

Tudo o que toca o pote vem da tampa de PP da revisão 8 e **não muda**: deck, plug, filete radial na
boca, duas travas de clipe e o piso da bandeja em z = −2,00. **O corpo não muda nos quatro moldes.**

```
bolso ....... rebaixo no piso da bandeja, fundo em z = -3,95
gaveta ...... painel de 1,80 mm; o TOPO dela e o plano modular
trilhos ..... 2, avancam 3,00 mm sobre a gaveta, folga de 0,25/lado
janela ...... furo no fundo do bolso; a gaveta corre por cima
2o aro ...... TPE de 1,60 mm, friso de 0,70 na face de BAIXO da gaveta
cunha ....... nos ultimos 2,50 mm de curso a gaveta desce 0,40 e so ai o aro encosta
bico ........ calha ABERTA em U, piso em z +1,20, paredes ate +4,00, labio de 0,40
```

Em repouso o bolso **drena pela janela de volta para dentro do pote** — o fundo do bolso é o ponto
mais baixo de todo o caminho. É por isso que o bico é em U e não em O: tubo fechado retém líquido e
não se lava.

### 15.2 O vertedouro — o que o corte revelou

O caminho do líquido tem dois trechos:

| | sobe | em | ângulo |
|---|---|---|---|
| fundo do bolso → piso da bandeja | 1,95 mm | 6,0 mm | 18° |
| **piso da bandeja → piso da calha** | **3,20 mm** | **2,8 mm** | **49°** |

O segundo **não tem como ser manso**. A calha não pode descer abaixo de z = 0 em cima da borda (ali
a tampa *pousa* no pote) nem cortar o friso do filete, que começa em −3,00 na face do plug. Se
cortasse, **a tampa deixaria de vedar mesmo com a gaveta fechada** — o furo estaria sempre aberto.
No primeiro traçado ela cortava; foi desenhar o corte que mostrou. Hoje é uma das conferências que
`calculo-correr.py` roda sozinho, com autoteste que quebra cada cota e exige que a conferência
reprove.

Consequência prática: verter pede inclinar o pote uns **50–60°**, e o último dedo de líquido não sai
pelo bico. Primeiro item do protótipo.

### 15.3 As três posições

| | **A · lado curto** | B · canto | C · lado comprido |
|---|---|---|---|
| Janela | **46 × 22** | 34 × 19 | 70 × 24 |
| **Vazão** | **1.004 mm²** | 638 mm² | 1.672 mm² |
| Maior possível ali | 1.751 mm² | 828 mm² | 2.655 mm² |
| **Travessia de piso molhado** | **0 mm** | **17,8 mm** | 0 mm |
| Bico | **46 mm = a janela** | 34 mm | 70 mm |
| Gaveta | 60 × 30 · 2,9 g | 48 × 27 · 2,1 g | 84 × 32 · 4,4 g |
| 2º aro | 147 mm · 0,32 g | 117 mm · 0,26 g | 199 mm · 0,44 g |
| Fechar | 2,3 kgf | 1,8 kgf | 3,1 kgf |
| Bate na trava de clipe? | não | não | **sim** |

**Escolhida: A**, com a janela menor que a primeira proposta (era 55 × 25) e o bico com a largura
exata da janela.

**Eu apostava no canto e a conta derrubou.** A 45° o bolso transborda pela face comprida e tem de
recuar quase 18 mm — o líquido atravessa piso de bandeja antes de chegar ao bico, e o que atravessa
fica lá depois que se para de verter. Pelo mesmo motivo a janela cai para metade da de A.

**C tem a maior vazão e custa uma trava:** as duas travas de clipe são centradas nos lados
compridos, 89 mm cada, e o bico cai em cima de uma. Ela sai inteira ou vira duas menores, e a força
de fechamento daquele lado se reparte.

**A recomendação é A**: vazão suficiente, travessia zero, bico que converge, e fica na face que vai
de frente na prateleira.

### 15.4 O que a gaveta cobra

Ela está **no** plano modular, então o pote de cima pousa em parte sobre ela. Eu esperava que a
flecha decidisse a espessura — não decide: o vão curto da gaveta é curto (33 mm) e com o 2,4 L cheio
em cima a flecha dá **0,04 mm**. Quem pede os 1,80 mm é o friso do 2º aro, que come 0,70 mm da face
de baixo e deixa 1,10 de parede.

O que ela cobra de verdade é outra coisa: **não se corre a gaveta com pote carregado em cima** — o
atrito da carga trava o painel. Na prática o pote de vertedor é o do topo da pilha.

### 15.5 Ferramental

A linha vai de 5 para **6 peças injetadas**: 4 corpos + tampa de PP + tampa de correr, mais o filete
e o 2º aro. A gaveta é peça separada — molde próprio ou cavidade no mesmo bloco. O 2º aro é ⌀1,60
contra ⌀1,40 do filete: **perguntar ao fornecedor se sai do mesmo composto com outra matriz de
extrusão**, para não abrir contrato novo num TPE que já está parado há 4 anos no cadastro.

### 15.6 A correção do bico, e por que o 3D ainda não saiu

**O bico tinha de ter a largura da janela.** Na primeira volta eu desenhei a calha com 28 mm sob uma
janela de 55 e chamei isso de virtude — "o jato concentra em vez de espalhar". Está errado, e quem
apontou foi o Ricardo: quem sai por uma janela de 55 mm não entra sozinho numa calha de 28; o que
passa de 28 cai em cima do deck e escorre pela lateral do pote. **A calha começa com a largura da
janela**, e as paredes dela são a continuação das paredes da janela. Virou conferência automática
(`bico >= janela`), com autoteste.

Se mais tarde a ideia for concentrar o jato, o jeito certo é a calha **convergir** ao longo dos
17 mm de percurso — começando nos 46 e fechando na ponta —, não começar estreita.

**Por que o 3D não saiu junto.** O gerador da linha monta cada peça **empilhando anéis** de retângulo
arredondado e ligando um ao outro com bandas de quadriláteros. Isso resolve tudo que é de revolução:
corpo, borda, plug, bandeja, plug da tampa. **Não resolve furo nem entalhe** — e esta tampa tem os
dois: a janela é um furo no piso do bolso, e a calha é um entalhe que atravessa a parede da bandeja
e o deck.

O que falta no gerador, concretamente:

1. **Laço com ponto livre** — hoje um anel é (z, L) e o raio sai da regra de curva paralela. Para a
   rampa do vertedouro é preciso que `x`, `y` e `z` variem ponto a ponto ao longo do laço.
2. **Banda entre um anel e um retângulo deslocado** — é o que faz o piso com furo: a face de cima do
   piso vira uma coroa entre a parede da bandeja e a janela, que não é concêntrica com ela.
3. **Paredes da calha como prismas fundidos** — isso já existe (é como as travas de clipe entram),
   então esse terceiro é de graça.

Feito isso, sai STL e gcode como nas outras peças, e as conferências que já existem
(normais consistentes, seção conexa, montagem) passam a valer para esta tampa também.

---

## 16. O arquivo que vai para o projetista

Os dois artifacts — visualizador e ficha — são **privados**: quem não é o dono da
conta não abre o link. E o visualizador busca o three.js num CDN, que trava atrás do
firewall de muita empresa e não abre offline. Para quem está fora, o que serve é um
arquivo.

```
python3 gera-html-projetista.py      # -> projeto-potes-modulares.html (~830 kB)
```

Ele monta esse arquivo **a partir do visualizador**, não como uma segunda cópia
mantida à mão:

1. troca o `<script src>` do CDN pelo three.js **inline** (`vendor/three.min.js`,
   r128, MIT) — o arquivo deixa de depender de rede;
2. acrescenta a **folha de cotas**, com tudo o que é preciso para modelar, tirado
   dos módulos de cálculo e não digitado no HTML;
3. escreve, em primeira linha, **o que não está na malha de propósito** — a fenda
   das travas, a dobradiça viva do fecho, o ponto de injeção e a linha de
   fechamento — para ninguém perder tempo procurando.

A folha abre com o aviso que mais pega quem modela esta peça: **o raio de canto não
é constante.** Deslocar a seção para dentro em *d* tira *d* de cada lado **e tira *d*
do raio**. A borda tem R10, o corpo reto R6,8, o fundo do 2,4 L R4,9. Quem modelar
R10 em tudo erra o corpo, o fundo e a lâmina do rótulo.

O que ainda vem da rede são as **fontes**, do Google. Sem internet o arquivo abre
igual — a CSS tem fallback e o navegador usa a do sistema. Só a tipografia muda, e
não vale 400 kB de woff2 embutido: o que o projetista precisa ler são os números.

O HTML gerado está no `.gitignore` (artefato de build, 1 s para refazer); a lib fica
versionada em `vendor/` para o build não depender de rede.

### 16.1 O pacote, para mandar de uma vez

```
python3 gera-pacote-projetista.py    # -> projeto-115-potes-modulares.zip (~437 kB)
```

Um `.zip` só, com o HTML, as dez malhas em `stl/` e um `LEIA-ME.txt`. Ele refaz o
HTML sozinho se estiver faltando ou mais velho que o visualizador, confere que as
dez malhas existem e aborta se alguma tiver volume não positivo.

O LEIA-ME **não é escrito à mão**. Os pesos e as medidas máximas saem do **volume
assinado e da caixa envolvente de cada STL que entra no pacote** — lidos ali na
hora, com `struct`, sem trimesh. É a mesma regra do resto do projeto (número
digitado em documento diverge na revisão seguinte), com um ganho a mais: o peso
que o projetista lê é o peso do arquivo que ele abriu, não o de uma conta
paralela. A diferença entre o peso medido e o analítico do `calculo-modular.py`
fica em 0,6 % no 2,4 L (139,6 g contra 140,4) — é a discretização dos arcos de
canto da malha, e vale como aferição dos dois.

O resto do texto vem dos módulos: a escada de `linha()`, as cotas que mandam de
`calculo-modular` e `calculo-bocal`, a caixa de `CX_EXT`/`CHAPA`, a lâmina de
`calculo-rotulo.lamina(4)`. Fecha com o que **não** está na malha e o que ainda
está em aberto, para o projetista não descobrir isso na terceira conversa.

O zip também está no `.gitignore`: tudo o que vai dentro dele já é versionado ou
refeito por script.

---

## 17. A tampa de bocal, como ficou

A terceira tampa da linha. Entrou na revisão 12 no lugar da de correr, ganhou forma
na 13 como **tampa de bico**, e na 14 perdeu o bico. A seção 15 acima é o registro da
de correr; esta é a que está no 3D.

### 17.1 A ideia: separar quem veda de quem escorre

Na de correr, a janela por onde o produto saía **era também** o que tinha de vedar — e
é por isso que ela não vedava. Aqui são duas peças de geometria com um trabalho cada:

| | O que é | O que faz |
|---|---|---|
| **Gargalo** | colar de parede fechada subindo **14,00 mm** do deck; furo em **estádio** de 24 × 46 mm, raio de canto 11; furo cônico de 3°/face e face externa com 3° de saída | é quem **veda** e, desde a revisão 14, é quem **verte** |
| **Fecho** | **saia** de 1,30 descendo 9 mm por fora do colar, **plug cônico** de 1° descendo 9 mm por dentro dele, e um **aro plano** entre os dois | é quem **fecha**, quem dá **pega** e quem **para** no aro. Dobradiça viva atrás (não está na malha) |

### 17.2 Por que o bico saiu, e o que ele devolveu

A calha da revisão 13 era a feição mais trabalhada da peça: uma seção em U varrida do
colar ao lábio, abrindo 12%, baixando 70% e caindo em t^1,8, com lábio de 0,48 mm que
saía da própria conta. Saiu inteira na 14, e isso **soma**:

- era um **balanço de 16,7 mm fora da silhueta** da tampa. A peça media 166,1 mm e
  agora volta a **148,1** — a mesma das outras duas tampas. Embalagem, palete e gôndola
  voltam a ser comuns à linha.
- **amarrava a altura do colar**: o piso dela tinha de passar acima da aba (mínimo
  7,30 mm). Sem calha, a altura ficou livre — e é exatamente o que se pediu em seguida.
- quem verte agora é o **próprio bocal**. Bocal alto verte melhor que bocal raso pela
  mesma razão que garrafa verte melhor que lata: o jato se forma longe da parede da
  peça e não tem por onde voltar.

E a **aresta externa do aro fica viva**, de propósito. Raio na saída de um bocal é o
que faz o líquido envolver e escorrer pela parede; gota só se solta de aresta. É a
única feição do projeto que *não* leva raio, e o motivo está escrito no código.

O que **fica** da calha é o mecanismo: `varrido()` continua em `gera-3d.py`, porque as
9 lombadas sob o deck o usam.

### 17.3 A troca que a altura trouxe: o cone

Com 7,50 mm de colar, 5°/face de cone no furo era de graça. Com 14,00 não é: 5° em
14 mm estrangularia o furo em **2,7 mm de lado a lado**, e o raio de canto de 11 não
caberia mais num lado menor de 21,3 — o contorno se cruzaria. O cone caiu para **3°**,
o mínimo que a máquina pede em feição, e a passagem no pé ficou em **904 mm²**, 90% da
do aro.

O que se perdeu de aperto por grau voltou como **curso**. A vedação não depende do
cone sozinho, depende da *diferença* entre os dois cones multiplicada pelo curso:

| | revisão 13 | revisão 14 |
|---|---:|---:|
| cone do furo | 5°/face | 3°/face |
| cone do plug | 1°/face | 1°/face |
| curso do plug | 5,00 mm | **9,00 mm** |
| folga no aro | 0,15 mm/lado | 0,15 mm/lado |
| aperto no fim | 0,18 mm/lado | 0,17 mm/lado |
| **banda de vedação** | 2,86 mm | **4,71 mm** |

Colar alto **paga** curso, e curso é o que faz vedação com cone pequeno.

### 17.4 A altura do fecho vem da saia, e isso não é estilo

O pedido foi "a tampinha do buraco deixe alto também". A tentação é crescer para
cima, e **não se molda**:

- **botão oco** em cima de um tampo maciço é um **vazio fechado**. Nenhum macho forma
  um vazio que não abre para fora da peça.
- **botão maciço** são ~4 mm de PP sólido no meio da face que se vê: marca de
  chupagem garantida.

Casca de tampa tem de **abrir para baixo em todo ponto**. É isso que a saia faz: a
altura aparece por fora, o vazio sai pelo lado aberto, e a seção fica em **1,30–1,60
em qualquer corte**. O fecho passou de 8,6 para **13,1 mm**, e a pega passou de uma
crista de 4 × 1,5 mm para **13 cm² de parede de saia** — que é o que o dedo aperta de
verdade.

Entre a saia e o plug fica o **aro plano**: é o batente. O fecho para no aro do colar,
não no fundo do furo, e por isso a cota que posiciona a vedação é uma face plana, não
uma profundidade.

O **domo** subiu para 2,50 mm e continua *oco*: a face de dentro é a mesma curva
1,60 abaixo, e ela nasce na **aresta interna do plug** justamente para que a mola caia
no aro plano. Casca constante sai de onde a curva nasce, não de cuidado depois.

Sobram **5 mm de pescoço à vista** sob a saia — o pescoço continua lendo como pescoço,
e a conferência vigia isso: saia comprida demais encosta no deck antes de assentar no
aro.

### 17.5 Uma função só para os anéis

Furo, colar, saia, plug e domo são todos o **mesmo estádio deslocado** para dentro ou
para fora. Deslocar um retângulo arredondado para dentro em *d* tira *d* de cada lado
**e tira *d* do raio** — quem mantém o raio fixo não está fazendo um cone, está fazendo
um estádio escalado. Com colar de 7,50 isso passava; com 14,00 estoura. Hoje tudo sai
de `desloca(d)` em `calculo-bocal.py`, e uma conferência olha o **menor raio de
qualquer anel da peça** (2,65 mm, no planalto do domo).

É a mesma lição de `secao_calha()` na revisão 13: quem precisa medir a peça pergunta à
fonte, não recalcula por fora. As conferências de montagem de número 11 a 14 pedem
todas as posições a `calculo-bocal.py` antes de medir na malha.

### 17.6 Hermeticidade — o que prometo e o que não

**Prometo:** não vaza deitado nem virado, que é o caso de uso. Plug cônico em PP contra
PP sela líquido à pressão atmosférica — é assim que funciona qualquer tampa de
detergente ou de azeite. O cone do furo (3°) é **mais aberto** que o do plug (1°) de
propósito: se fossem iguais, as faces ficariam paralelas e o aperto dependeria de
tolerância de interferência reta, que é o que não se controla em injeção. Com cones
diferentes o plug entra folgado 0,15 mm no aro, as duas retas se cruzam a 4,3 mm e dali
ele aperta até 0,17 mm/lado no fim. O ponto de contato **anda** conforme a peça desgasta
ou flui.

**Não prometo** a classe da tampa principal: aquela é radial com silicone, esta é PP
contra PP. Se o ensaio de água colorida acusar, a resposta é um filete de silicone no
plug — seria o **quarto** perfil extrudado da linha, e por isso não entrou de saída.

**Esta versão não empilha** — foi o Ricardo que liberou, e é isso que deixa o colar
subir 14 mm acima do plano modular e o fecho ter saia.
