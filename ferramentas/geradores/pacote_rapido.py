"""Pacote rápido (08/12): as 5 regras que mais derrubaram o Matheus nas provas
reais e que estão no edital Banestes 2026: Copom e mercado aberto (+ regra da
poupança), fintechs de crédito (SCD x SEP), conectivos, desconto comercial x
racional e SAC. Gera, a partir desta pasta:
  anotações (3 matérias), cartões (3 matérias), um simulado de 16 questões
  misturadas e a missão da semana, e põe os itens na caixa.
Contas em Python (Fraction); fatos de norma conferidos no texto da norma."""
import json, random, itertools
from fractions import Fraction as F
from collections import Counter
from caminhos import CONTEUDO

rng = random.Random(812)
BANC, MF, PORT = 'Conhecimentos Bancários', 'Matemática Financeira', 'Português'
HOJE = '2026-12-08'

def brl(x):
    s = f'{float(F(x)):,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
    return 'R$ ' + s

# ============================ fontes ============================
F_5050 = ('Resolução CMN 5.050/2022 (SCD e SEP), arts. 3º, 5º, 7º, 10, 11, 13, 15, 16, 22 e 24, com a redação da '
          'Resolução CMN 5.159/2024 — bcb.gov.br, texto vigente lido em 08/12/2026')
F_8177 = ('Lei 8.177/1991, art. 12, II, "a" e "b", e §§ 1º a 4º (redação da Lei 12.703/2012) — planalto.gov.br, '
          'lido em 08/12/2026')
F_BCB = ('Banco Central do Brasil, páginas "Taxa Selic" e "Copom" (bcb.gov.br, lidas em 08/12/2026): o Copom define a '
         'meta; o BC compra e vende títulos públicos federais no mercado aberto para a Selic efetiva ficar na meta; a '
         'Selic é a taxa média das compromissadas de um dia com títulos públicos federais')
F_GAB = ('Direção das operações (comprar títulos = mais dinheiro e Selic para baixo; vender = menos dinheiro e Selic '
         'para cima) conferida nos gabaritos oficiais da prova Banestes 2018 (FGV), questões 54 e 55')
F_PORT = ('Classificação tradicional das conjunções (coordenativas e subordinativas); os usos cobrados conferidos nos '
          'gabaritos oficiais das provas Banese 2012 (FCC) e Banestes 2018 e 2023 (FGV) que você fez')
F_CONTA = 'Todas as contas conferidas em Python com frações exatas (fractions.Fraction)'

# ============================ anotações ============================
NOTAS_BANC = [
 (['Mercado financeiro e de capitais', 'Política monetária e Copom', 'Mercado aberto: como o BC leva a Selic à meta'], r"""
## Mercado aberto: quem decide e quem executa

**Duas etapas, dois atores (é a pegadinha nº 1):**
1. O **Copom** (Presidente e Diretores do BC) **decide a META** da Selic.
2. O **Banco Central**, pela mesa de operações do mercado aberto, **compra e vende títulos públicos federais todos os dias** para a Selic EFETIVA (a do dia) ficar **perto da meta**.

**O que é a Selic efetiva:** a taxa média das operações compromissadas de **um dia útil** com títulos públicos federais (quem emite esses títulos é o **Tesouro Nacional**).

### A gangorra: dinheiro sobrando, juro cai

Pense no juro como o **preço do dinheiro**. Muito dinheiro circulando entre os bancos → dinheiro "barato" → juro **cai**. Pouco dinheiro → dinheiro "caro" → juro **sobe**.

| O BC... | O dinheiro (liquidez)... | A Selic do dia... |
|---|---|---|
| **COMPRA** títulos (paga os bancos) | **entra** na economia (expansão) | **cai** |
| **VENDE** títulos (recebe dos bancos) | **sai** da economia (contração) | **sobe** |

**Macete:** "BC **C**ompra → **C**ai". Quem vende título **recolhe** dinheiro.

### Como responder em 3 passos
1. A Selic do dia está **acima** ou **abaixo** da meta?
2. Acima → precisa **baixar** → pôr dinheiro → **COMPRAR** títulos. Abaixo → precisa **subir** → tirar dinheiro → **VENDER** títulos.
3. Confira o efeito: comprar = **expansão** da liquidez; vender = **contração**.

**Exemplo (como na sua prova de 2018):** meta 6,75%, Selic do dia em 7% → está acima → o BC **compra** títulos até a taxa cair para a meta.

> **PEGADINHA** "Emitir títulos" é coisa do **Tesouro**, não é como o BC segue a meta. "Imprimir dinheiro" e "mudar o superávit" não são operação de mercado aberto.

> **PEGADINHA** O Copom define a meta da **Selic**; a meta de **inflação** é do **CMN**.

> **PEGADINHA** "Vendeu títulos → contração da moeda → Selic **diminui**" está ERRADO: menos dinheiro, juro **sobe**.
"""),
 (['Produtos e serviços bancários', 'Contas', 'Poupança: quanto rende (regra da lei)'], r"""
## Poupança: a regra de remuneração (Lei 8.177/1991, art. 12)

A poupança rende **duas partes** somadas:
1. **Remuneração básica:** a **TR** (a lei fala em "TRD").
2. **Remuneração adicional**, que depende da **META da taxa Selic** definida pelo BC:

| Meta da Selic (ao ano) | Adicional |
|---|---|
| **maior que 8,5%** | **0,5% ao mês** |
| **8,5% ou menos** | **70% da meta da Selic**, mensalizada |

- A meta que vale é a **vigente na data de início do período de rendimento** (o "aniversário").
- **Exatamente 8,5%** já cai na regra dos 70% (a lei diz "enquanto for **superior** a 8,5%" para os 0,5%).

**Outras regras do mesmo artigo:**
- Rende sobre o **menor saldo** do período (§ 1º).
- Pessoa física e entidade sem fins lucrativos: período **mensal**, crédito no aniversário; demais depositantes: **trimestral** (§§ 2º e 4º).
- Conta aberta nos dias **29, 30 ou 31**: o aniversário passa a ser o **dia 1º** do mês seguinte (§ 3º).

> **PEGADINHA** O parâmetro é a **META** da Selic. Não é a Selic **diária**, nem o **CDI**, nem a meta de **inflação** (você marcou "rentabilidade das NTN-B" em 2018: a resposta era a meta da Selic).
"""),
 (['Instituições financeiras e de pagamento', 'Tipos e funções', 'Fintechs de crédito: SCD × SEP'], r"""
## Fintechs de crédito: SCD × SEP (Resolução CMN 5.050/2022)

**O que as duas têm em comum:** são **instituições financeiras**, constituídas como **sociedade anônima**, só funcionam com **autorização do Banco Central** e operam **exclusivamente por plataforma eletrônica** (site ou aplicativo).

| | **SCD** (Sociedade de Crédito Direto) | **SEP** (Sociedade de Empréstimo entre Pessoas) |
|---|---|---|
| **Ideia** | empresta o **próprio** dinheiro | **aproxima** quem tem dinheiro de quem precisa |
| **De onde vem o dinheiro** | **capital próprio** (e, desde 2024, repasses do **BNDES**) | dos **credores**: o dinheiro coletado deles vai para os devedores (art. 16) |
| **Recursos próprios para emprestar** | sim, é o modelo | **vedado** (art. 22, I) |
| **Captar do público** | **vedado**, exceto emitindo **ações** (art. 10, I) | só o que está **vinculado** à operação entre credor e devedor |
| **Garantir o pagamento ao credor** | — | **vedado** coobrigar-se ou dar garantia (art. 22, III) |

**Serviços que as duas podem prestar:** análise de crédito para terceiros, cobrança de crédito de terceiros, representação de seguros ligados às operações, emissão de moeda eletrônica e iniciação de pagamento. A SCD pode ainda emitir instrumento de pagamento **pós-pago**.

**Limite da SEP (art. 24):** um mesmo credor não pode ter, com um mesmo devedor, na mesma SEP, mais de **R$ 15.000** em saldo devedor (não vale para investidor qualificado).

**Macete:** SC**D** = **D**inheiro **D**ela. S**EP** = **E**ntre **P**essoas (ela só faz a ponte).

> **PEGADINHA** "Fintech de crédito não precisa de autorização do BC": ERRADO, as duas precisam.

> **PEGADINHA** Instituição de **pagamento** (IP) **não** concede empréstimo: isso é privativo de instituição financeira. Fintech de crédito (SCD/SEP) é instituição **financeira**.
"""),
]

NOTAS_PORT = [
 (['Sintaxe', 'Conectivos'], r"""
## Conectivos: o sentido vem antes do nome

A banca quase nunca pede o nome da conjunção. Ela pede: **"que relação de sentido o conectivo exprime?"** ou **"por qual conectivo dá para trocar sem mudar o sentido?"**

### O teste da troca
Troque o conectivo por um **conectivo-modelo**. Se a frase continua com o mesmo sentido, você achou a relação.

| Relação | Conectivo-modelo | Outros do mesmo grupo |
|---|---|---|
| **Oposição** (adversativa) | **mas** | porém, contudo, todavia, entretanto, no entanto |
| **Conclusão** | **portanto** | logo, por isso, por conseguinte, então, assim |
| **Explicação / causa** | **porque** | pois (antes do verbo), já que, visto que, porquanto, como (no início) |
| **Concessão** | **embora** | ainda que, mesmo que, conquanto, apesar de que |
| **Condição** | **se** | caso, desde que, contanto que |
| **Finalidade** | **para que** | a fim de que |
| **Proporção** | **à medida que** | à proporção que, quanto mais… mais |
| **Tempo** | **quando** | assim que, logo que, enquanto |
| **Reformulação** | **isto é** | ou seja, ou melhor, quer dizer |

### Os 4 erros mais comuns (os seus)
1. **Causa × consequência.** "Choveu, **por isso** as ruas alagaram": o que vem DEPOIS de "por isso" é a **consequência**; a chuva é a **causa**.
2. **Oposição × concessão.** "Mas/contudo" ligam frases completas: "A taxa era alta, **mas** ele aceitou". "Embora/conquanto" pedem o verbo no **subjuntivo**: "**Embora** a taxa **fosse** alta, ele aceitou". Por isso "no entanto" se troca por **contudo**, e **não** por "embora", "ainda que" ou "conquanto": mudaria a estrutura.
3. **"Ou melhor" não é erro corrigido.** Ele **reformula e precisa** o que foi dito: "O poder não satisfaz, ou melhor, sempre exige mais" (foi o gabarito da sua prova de 2018: "explicar melhor algo escrito antes").
4. **Sinal de pontuação no lugar do conectivo.** Ponto, dois-pontos ou ponto e vírgula também carregam uma relação. Pergunte: a 2ª parte **explica** a 1ª (→ porque/pois), **conclui** (→ portanto) ou **opõe** (→ mas)?

> **PEGADINHA** "Pois" **depois** do verbo, entre vírgulas, é **conclusivo** ("Estudou; passará, pois, na prova" = portanto). "Pois" **antes** do verbo é explicativo ("Passou, pois estudou" = porque).

> **PEGADINHA** "Visto que", "porquanto" e "já que" são de **causa**; "conquanto" é de **concessão**. Parecem iguais e caem juntos nas alternativas.
"""),
]

NOTAS_MF = [
 (['Descontos', 'Comercial × racional: o roteiro'], r"""
## Comercial × racional: o roteiro para não errar

**Vocabulário que a banca usa (e troca de propósito):**
- **N** = valor **nominal** (de face, o que está escrito no título, na data do vencimento).
- **A** = valor **atual** = valor **líquido** = valor **descontado** = o que você **recebe hoje**.
- **D** = o **desconto** = N − A.

> **PEGADINHA** "Valor descontado" é o **valor atual (A)**, não o desconto (D). Em 2018 você marcou o desconto (R$ 1.080) quando a pergunta era o valor líquido (R$ 10.920).

### Passo 1: qual desconto?
- **Comercial = "por fora" = bancário:** a taxa incide sobre o **NOMINAL**.
- **Racional = "por dentro":** é juro ao contrário: a taxa incide sobre o **ATUAL**.

### Passo 2: simples ou composto?

| | **Simples** | **Composto** |
|---|---|---|
| **Comercial** | $A = N \cdot (1 - d \cdot n)$ | $A = N \cdot (1 - d)^n$ |
| **Racional** | $A = \dfrac{N}{1 + i \cdot n}$ | $A = \dfrac{N}{(1 + i)^n}$ |

### Passo 3: taxa e prazo na mesma unidade
54% ao **ano** com 2 **meses** → no simples, use 54% ÷ 12 = **4,5% ao mês**.

### Exemplo completo (N = R$ 4.000, 2 meses, 10% ao mês)
- Comercial simples: $A = 4.000 \cdot (1 - 0{,}2) = 3.200$
- Comercial composto: $A = 4.000 \cdot 0{,}9^2 = 3.240$
- Racional composto: $A = 4.000 \div 1{,}21 \approx 3.305{,}79$
- Racional simples: $A = 4.000 \div 1{,}2 \approx 3.333{,}33$

O **comercial dá desconto maior** (valor atual menor), porque calcula sobre o valor maior (o nominal).

### "Era comercial; e se fosse racional?"
1. Volte ao **nominal** com a fórmula do comercial: $N = A_{com} \div (1 - d)^n$.
2. Aplique o **racional** sobre esse N: $A_{rac} = N \div (1 + i)^n$.

Ex.: comercial composto deu R$ 1.843,20 (2 meses, 20%): $N = 1.843{,}20 \div 0{,}64 = 2.880$; racional: $2.880 \div 1{,}44 = 2.000$.
"""),
 (['Amortização', 'SAC', 'Achar qualquer prestação (até a última)'], r"""
## SAC: qualquer prestação em 3 linhas

1. **Amortização** = dívida ÷ n (igual em todas as prestações).
2. **Saldo ANTES da prestação k** = dívida − (k − 1) × amortização.
3. **Prestação k** = amortização + taxa × saldo antes.

**Exemplo (como na sua prova de 2018):** R$ 8.000 em 5 prestações, 4,5% ao mês.
- Amortização = 8.000 ÷ 5 = **R$ 1.600**.
- 2ª prestação: saldo antes = 8.000 − 1 × 1.600 = 6.400 → juros = 4,5% × 6.400 = 288 → prestação = **R$ 1.888**.

**A última prestação (como na Banese 2012):** o saldo antes dela é **uma amortização só**. R$ 80.000 em 100 prestações a 2,5%: amortização 800; última = 800 + 2,5% × 800 = **R$ 820**.

**Atalho:** as prestações caem sempre o mesmo valor (amortização × taxa): formam uma **PA decrescente**.

> **PEGADINHA** Juros sobre a dívida **inteira** (só vale para a 1ª) ou sobre o saldo **depois** da prestação. É sempre o saldo **antes**.
"""),
]

# ============================ cartões ============================
CART_BANC = [
 (['Mercado financeiro e de capitais', 'Política monetária e Copom'], 'Quem define a META da Selic? E quem age para a Selic do dia ficar perto dela?',
  'A **meta**: o **Copom**. A execução: o **Banco Central**, comprando e vendendo **títulos públicos federais** no mercado aberto, todos os dias.'),
 (['Mercado financeiro e de capitais', 'Política monetária e Copom'], 'O BC **compra** títulos públicos no mercado aberto. O que acontece com o dinheiro e com a Selic do dia?',
  'Entra dinheiro (**expansão** da liquidez) → a Selic **cai**. Macete: "BC **C**ompra → **C**ai".'),
 (['Mercado financeiro e de capitais', 'Política monetária e Copom'], 'O BC **vende** títulos públicos no mercado aberto. O que acontece?',
  'Sai dinheiro (**contração** da liquidez) → a Selic **sobe**.'),
 (['Mercado financeiro e de capitais', 'Política monetária e Copom'], 'A Selic do dia está ACIMA da meta. O que o BC faz?',
  '**Compra** títulos: põe dinheiro no mercado até a taxa cair para a meta.'),
 (['Produtos e serviços bancários', 'Contas'], 'Poupança: qual é o adicional quando a meta da Selic é MAIOR que 8,5% ao ano? E quando é 8,5% ou menos?',
  'Maior que 8,5%: **0,5% ao mês**. Até 8,5%: **70% da meta da Selic**, mensalizada. Sempre **+ TR** (Lei 8.177, art. 12).'),
 (['Instituições financeiras e de pagamento', 'Tipos e funções'], 'SCD × SEP: qual empresta o próprio dinheiro?',
  'A **SCD** (capital próprio). A **SEP** só faz a ponte entre credores e devedores e é **proibida** de emprestar recursos próprios.'),
 (['Instituições financeiras e de pagamento', 'Tipos e funções'], 'A SCD pode captar recursos do público?',
  '**Não**, exceto emitindo **ações** (Res. CMN 5.050, art. 10, I).'),
]
CART_PORT = [
 (['Sintaxe', 'Conectivos'], '"No entanto" pode ser trocado por qual conectivo sem mudar a estrutura?',
  '**Contudo** (ou mas, porém, todavia, entretanto): **oposição**. "Embora", "ainda que" e "conquanto" são de **concessão** e pedem subjuntivo.'),
 (['Sintaxe', 'Conectivos'], '"Choveu, **por isso** as ruas alagaram." O que vem depois de "por isso" é causa ou consequência?',
  '**Consequência** (as ruas alagaram). A causa é a chuva.'),
 (['Sintaxe', 'Conectivos'], '"Ou melhor", "isto é", "ou seja": que relação?',
  '**Reformulação**: explicam ou precisam melhor o que foi dito antes.'),
 (['Sintaxe', 'Conectivos'], '"Visto que", "porquanto", "já que" × "conquanto": qual é de concessão?',
  '**Conquanto** (= embora). Os outros três são de **causa**.'),
 (['Sintaxe', 'Conectivos'], '"Pois" antes do verbo × "pois" depois do verbo (entre vírgulas):',
  'Antes do verbo: **explicativo** (= porque). Depois do verbo, entre vírgulas: **conclusivo** (= portanto).'),
 (['Sintaxe', 'Conectivos'], 'Embora + qual modo verbal?',
  '**Subjuntivo**: "Embora a taxa **fosse** alta…" ("embora a taxa **era**" está errado).'),
]
CART_MF = [
 (['Descontos', 'Comercial × racional: o roteiro'], 'Valor atual, valor líquido e valor descontado: são a mesma coisa?',
  '**Sim**: é o que se recebe hoje (A). O **desconto** é outra coisa: D = N − A.'),
 (['Descontos', 'Comercial × racional: o roteiro'], 'Desconto comercial ("por fora"): a taxa incide sobre qual valor?',
  'Sobre o **nominal** (N). Simples: A = N · (1 − d·n). Composto: A = N · (1 − d)ⁿ.'),
 (['Descontos', 'Comercial × racional: o roteiro'], 'Desconto racional ("por dentro"): como calcular?',
  'É juro ao contrário. Simples: A = N ÷ (1 + i·n). Composto: A = N ÷ (1 + i)ⁿ.'),
 (['Descontos', 'Comercial × racional: o roteiro'], 'Mesma taxa e prazo: qual desconto é maior, o comercial ou o racional?',
  'O **comercial** (calcula sobre o nominal, que é o valor maior).'),
 (['Amortização', 'SAC'], 'SAC: como achar a prestação k?',
  'Amortização = dívida ÷ n. Saldo ANTES de k = dívida − (k − 1) × amortização. Prestação = amortização + taxa × saldo antes.'),
 (['Amortização', 'SAC'], 'SAC: a última prestação é…',
  'Amortização + taxa × **uma** amortização (o saldo antes da última é uma amortização só).'),
]

# ============================ questões ============================
QS = []
def Q(materia, topico, video, enun, certa, erradas, resol, conceito):
    vistos, pool = {F(certa)}, []
    for v, c in erradas:
        if F(v) not in vistos: pool.append((F(v), c)); vistos.add(F(v))
    assert len(pool) == 4, enun
    QS.append({'num': True, 'certa': F(certa), 'pool': pool, 'enunciado': enun, 'resolucao': resol,
               'topico': topico, 'conceito': conceito, 'materia': materia, 'videoaula': video})
def QT(materia, topico, video, enun, alts, resol, conceito):
    assert len(alts) == 5 and len({a for a, _ in alts}) == 5, enun
    QS.append({'texto': True, 'enunciado': enun, 'alts': alts, 'resolucao': resol, 'topico': topico,
               'conceito': conceito, 'materia': materia, 'videoaula': video})

V_MA = {'busca': 'operações de mercado aberto compra e venda de títulos Selic Copom concurso bancário', 'canais': []}
V_POUP = {'busca': 'regra da poupança 0,5% ao mês 70% da Selic concurso bancário', 'canais': []}
V_FIN = {'busca': 'fintechs de crédito SCD SEP conhecimentos bancários', 'canais': []}
V_CON = {'busca': 'conjunções coordenativas e subordinativas relação de sentido concurso', 'canais': ['Prof. Rosenthal']}
V_DESC = {'busca': 'desconto comercial e racional simples e composto concurso', 'canais': []}
V_SAC = {'busca': 'SAC sistema de amortização constante questões concurso banco', 'canais': []}
C_MA = 'O Copom define a META da Selic; o BC compra e vende títulos públicos para a Selic do dia ficar nela. Comprar = entra dinheiro = Selic cai. Vender = sai dinheiro = Selic sobe.'
C_DESC = 'Comercial (por fora): taxa sobre o NOMINAL. Racional (por dentro): juro ao contrário, taxa sobre o ATUAL. Valor atual = líquido = descontado = o que se recebe; desconto = nominal − atual.'
C_SAC = 'SAC: amortização = dívida ÷ n; juros da prestação k = taxa × saldo ANTES dela; prestação = amortização + juros.'
C_CON = 'Ache a relação de sentido trocando pelo conectivo-modelo: mas (oposição), portanto (conclusão), porque (causa), embora (concessão, com subjuntivo), se (condição), para que (finalidade).'
C_FIN = 'SCD empresta o próprio dinheiro (capital próprio) e não capta do público, salvo por ações. SEP só aproxima credores e devedores, sem recursos próprios e sem garantir o pagamento.'

# ---- Bancários: mercado aberto
QT(BANC, 'Mercado aberto: como o BC leva a Selic à meta', V_MA,
   'Após a última reunião do Comitê de Política Monetária (Copom), a taxa Selic efetiva passou a ser negociada ACIMA da meta fixada. Para trazê-la de volta à meta, o Banco Central do Brasil deve',
   [('comprar títulos públicos federais no mercado, aumentando a quantidade de recursos disponíveis para os bancos.', 'Certa: a taxa está acima da meta e precisa cair. Comprando títulos, o BC paga os bancos e põe dinheiro no mercado: com mais dinheiro sobrando, o juro do dia cai até a meta.'),
    ('vender títulos públicos federais de sua carteira, retirando recursos do mercado.', 'Vender tira dinheiro do mercado e faz a taxa SUBIR: o contrário do que se precisa.'),
    ('emitir novos títulos da dívida pública para financiar o Tesouro Nacional.', 'Quem emite título público federal é o Tesouro Nacional, e emitir não é a forma de seguir a meta.'),
    ('solicitar ao Conselho Monetário Nacional a fixação de uma nova meta para a taxa Selic.', 'A meta da Selic é do Copom, não do CMN (o CMN fixa a meta de INFLAÇÃO).'),
    ('elevar a meta da taxa Selic na reunião seguinte do Copom.', 'Subir a meta empurraria a taxa ainda mais para cima; o ajuste diário é feito no mercado aberto.')],
   'Passo 1: a Selic do dia está ACIMA da meta, então precisa CAIR. Passo 2: para o juro cair, o BC põe dinheiro no mercado. Passo 3: o BC põe dinheiro COMPRANDO títulos públicos (ele paga os bancos por eles). Macete: "BC Compra → Cai".', C_MA)
QT(BANC, 'Mercado aberto: como o BC leva a Selic à meta', V_MA,
   'Em determinado dia, a mesa de operações do mercado aberto do Banco Central vendeu títulos públicos federais que estavam em sua carteira. O efeito esperado dessa operação é',
   [('a redução da liquidez do mercado e a pressão para a ALTA da taxa Selic efetiva.', 'Certa: ao vender, o BC recebe dinheiro dos bancos; sobra menos dinheiro e o juro do dia sobe.'),
    ('a redução da liquidez do mercado e a pressão para a QUEDA da taxa Selic efetiva.', 'A primeira parte está certa, a segunda não: com menos dinheiro, o juro sobe.'),
    ('o aumento da liquidez do mercado e a pressão para a ALTA da taxa Selic efetiva.', 'Vender títulos RETIRA dinheiro; não aumenta a liquidez.'),
    ('o aumento da liquidez do mercado e a pressão para a QUEDA da taxa Selic efetiva.', 'Esse é o efeito da COMPRA de títulos, não da venda.'),
    ('a alteração automática da meta da taxa Selic definida pelo Copom.', 'A meta só muda em reunião do Copom; a operação mexe na taxa do dia.')],
   'Quem VENDE título RECEBE dinheiro: o BC recolhe reservas dos bancos (contração da liquidez). Dinheiro mais escasso = dinheiro mais caro = Selic do dia SOBE. Use a tabela: compra → expande → cai; vende → contrai → sobe.', C_MA)
QT(BANC, 'Mercado aberto: como o BC leva a Selic à meta', V_MA,
   'Sobre a taxa Selic e a atuação do Banco Central do Brasil, é correto afirmar:',
   [('O Copom define a meta para a taxa Selic, e o Banco Central atua diariamente, comprando e vendendo títulos públicos federais, para que a taxa efetiva fique próxima dessa meta.', 'Certa: divisão de papéis descrita pelo próprio BC (bcb.gov.br, página do Copom).'),
    ('O Conselho Monetário Nacional define a meta para a taxa Selic, e o Copom executa as operações de mercado aberto.', 'Inverteu: a meta da Selic é do Copom; o CMN fixa a meta de inflação.'),
    ('A taxa Selic é a taxa média dos Certificados de Depósito Bancário (CDB) emitidos pelos bancos comerciais.', 'A Selic é a taxa média das compromissadas de um dia com títulos públicos federais, não dos CDBs.'),
    ('A mesa de operações do mercado aberto define a meta para a taxa Selic, e o Copom zela para que a taxa diária fique próxima dela.', 'Inverteu os papéis: o Copom decide a meta; a mesa do BC executa.'),
    ('O Copom define a meta para a inflação, e o Tesouro Nacional compra e vende títulos para manter a taxa Selic próxima dela.', 'A meta de inflação é do CMN, e quem opera para a Selic é o Banco Central.')],
   'Separe quem DECIDE de quem EXECUTA: o Copom (Presidente e Diretores do BC) decide a meta da Selic; o Banco Central, no mercado aberto, executa todos os dias, comprando e vendendo títulos públicos federais (emitidos pelo Tesouro). A meta de inflação é do CMN.', C_MA)
# ---- Bancários: poupança
QT(BANC, 'Poupança: quanto rende (regra da lei)', V_POUP,
   'De acordo com a Lei nº 8.177/1991, além da remuneração básica, os depósitos de poupança recebem uma remuneração adicional que, enquanto a meta da taxa Selic ao ano for SUPERIOR a 8,5%, corresponde a',
   [('juros de 0,5% ao mês.', 'Certa: art. 12, II, "a".'),
    ('70% da meta da taxa Selic ao ano, mensalizada.', 'Essa é a regra quando a meta é de 8,5% ou MENOS (art. 12, II, "b").'),
    ('70% da taxa Selic diária, apurada no dia do aniversário da conta.', 'O parâmetro é a META da Selic, não a taxa diária.'),
    ('100% da variação do Certificado de Depósito Interbancário (CDI).', 'O CDI não entra na conta da poupança.'),
    ('juros de 0,5% ao ano.', 'É 0,5% ao MÊS, não ao ano.')],
   'A poupança rende TR + um adicional que depende da META da Selic: meta acima de 8,5% ao ano → 0,5% ao mês; meta de 8,5% ou menos → 70% da meta, mensalizada. Vale a meta vigente no início do período de rendimento.',
   'Poupança = TR + adicional. Meta da Selic acima de 8,5% a.a.: 0,5% ao mês. Até 8,5%: 70% da meta da Selic, mensalizada (Lei 8.177/1991, art. 12).')
# ---- Bancários: fintechs
QT(BANC, 'Fintechs de crédito: SCD × SEP', V_FIN,
   'Nos termos da Resolução CMN nº 5.050/2022, a sociedade de crédito direto (SCD)',
   [('realiza empréstimos e financiamentos exclusivamente por meio de plataforma eletrônica, sendo-lhe vedado captar recursos do público, exceto mediante emissão de ações.', 'Certa: arts. 7º e 10, I.'),
    ('não é instituição financeira e, por isso, dispensa autorização do Banco Central para funcionar.', 'A SCD É instituição financeira (art. 3º) e depende de autorização do BC (art. 5º).'),
    ('pode captar depósitos à vista do público para financiar suas operações de crédito.', 'Captar do público é vedado, salvo por emissão de ações (art. 10, I).'),
    ('apenas aproxima credores e devedores, sendo proibida de emprestar com recursos próprios.', 'Essa é a SEP. A SCD empresta justamente com capital próprio.'),
    ('pode participar livremente do capital de outras instituições financeiras.', 'É vedado à SCD participar do capital de instituições financeiras (art. 10, II).')],
   'SCD = "Dinheiro Dela": empresta capital próprio (e, desde 2024, repasses do BNDES), só por plataforma eletrônica, e não pode captar do público, exceto emitindo ações. É instituição financeira, S.A., e precisa de autorização do BC.', C_FIN)
QT(BANC, 'Fintechs de crédito: SCD × SEP', V_FIN,
   'Na sociedade de empréstimo entre pessoas (SEP), conforme a Resolução CMN nº 5.050/2022,',
   [('os recursos coletados dos credores são direcionados aos devedores após negociação em plataforma eletrônica, sendo vedado à SEP realizar empréstimos com recursos próprios.', 'Certa: arts. 16 e 22, I.'),
    ('a própria SEP se coobriga perante os credores, garantindo o pagamento das operações que intermedeia.', 'É vedado à SEP coobrigar-se ou prestar garantia (art. 22, III).'),
    ('os recursos podem ser transferidos aos devedores antes de os credores os disponibilizarem.', 'É vedado transferir aos devedores antes da disponibilização pelos credores (art. 22, V).'),
    ('o credor pessoa natural pode contratar com um mesmo devedor, na mesma SEP, operações sem qualquer limite de valor.', 'Há limite de R$ 15.000 em saldo devedor por credor e devedor na mesma SEP, salvo investidor qualificado (art. 24).'),
    ('a sociedade é instituição de pagamento e, por isso, não depende de autorização do Banco Central.', 'A SEP é instituição FINANCEIRA (art. 11) e depende de autorização do BC (art. 13).')],
   'SEP = "Entre Pessoas": ela só faz a ponte. O dinheiro sai dos credores e vai para os devedores pela plataforma; a SEP não empresta o que é dela, não garante o pagamento e não adianta dinheiro de ninguém.', C_FIN)

# ---- Português: conectivos
QT(PORT, 'Conectivos', V_CON,
   'Os juros subiram no último trimestre; o volume de empréstimos, no entanto, continuou crescendo.\nSem prejuízo da correção e do sentido, o elemento "no entanto" pode ser substituído por',
   [('contudo', 'Certa: "no entanto" e "contudo" são de oposição (adversativas) e ligam duas orações completas.'),
    ('portanto', '"Portanto" é de conclusão: diria que o crescimento é consequência da alta dos juros.'),
    ('porquanto', '"Porquanto" é de causa (= porque): mudaria o sentido.'),
    ('conquanto', '"Conquanto" é de concessão (= embora) e exigiria o verbo no subjuntivo: mudaria a estrutura.'),
    ('à medida que', '"À medida que" é de proporção.')],
   'Teste da troca: os juros subiram, MAS os empréstimos cresceram. Há quebra de expectativa entre duas orações completas → oposição → mas, porém, contudo, todavia, entretanto. "Conquanto/embora" também indicam contraste, mas são concessivos e pedem subjuntivo ("conquanto os juros tivessem subido…"), por isso não entram no mesmo lugar sem reescrever.', C_CON)
QT(PORT, 'Conectivos', V_CON,
   'O cliente não leu as cláusulas do contrato, por isso pagou uma tarifa que desconhecia.\nO segmento introduzido por "por isso" exprime, em relação ao que vem antes,',
   [('consequência.', 'Certa: pagar a tarifa é o resultado de não ter lido o contrato.'),
    ('causa.', 'A causa é a primeira parte (não leu); o que vem depois de "por isso" é o efeito.'),
    ('concessão.', 'Concessão é um obstáculo que não impede o fato (embora…).'),
    ('finalidade.', 'Finalidade é o objetivo (para que…); ninguém pagou a tarifa com esse objetivo.'),
    ('condição.', 'Condição seria "se não ler…"; aqui o fato já aconteceu.')],
   'Leia como uma seta: [não leu o contrato] → POR ISSO → [pagou a tarifa]. O que está antes da seta é a causa; o que vem depois é a consequência (ou conclusão). Troque por "portanto": o sentido se mantém.', C_CON)
QT(PORT, 'Conectivos', V_CON,
   'O atendimento daquela agência foi rápido, ou melhor, foi imediato: o cliente nem precisou esperar.\nA expressão "ou melhor" foi empregada para',
   [('reformular e precisar o que foi dito antes.', 'Certa: "imediato" diz com mais exatidão o que "rápido" já começava a dizer.'),
    ('introduzir uma ideia oposta à anterior.', 'Não há oposição: imediato reforça rápido.'),
    ('indicar a conclusão de um raciocínio.', 'Conclusão seria "portanto"; aqui só se ajusta a palavra.'),
    ('apresentar a causa do atendimento rápido.', 'A causa viria com "porque"; "ou melhor" não explica o motivo.'),
    ('estabelecer uma condição para o atendimento.', 'Condição seria "se…".')],
   '"Ou melhor", "isto é", "ou seja" introduzem uma reformulação: a pessoa diz de novo, com mais precisão. Na sua prova de 2018, o gabarito para "ou melhor" foi justamente "explicar melhor algo escrito antes", e não "corrigir um erro".', C_CON)
QT(PORT, 'Conectivos', V_CON,
   'Embora a taxa fosse alta, o cliente aceitou o empréstimo.\nMantendo-se o sentido e a correção, a frase pode ser reescrita assim:',
   [('A taxa era alta, mas o cliente aceitou o empréstimo.', 'Certa: a concessão (embora + subjuntivo) vira oposição (mas + indicativo), e o sentido de contraste se mantém.'),
    ('Como a taxa era alta, o cliente aceitou o empréstimo.', '"Como" no início é de causa: diria que ele aceitou POR CAUSA da taxa alta.'),
    ('A taxa era alta, portanto o cliente aceitou o empréstimo.', '"Portanto" é de conclusão: mesmo erro de sentido da causa.'),
    ('Se a taxa fosse alta, o cliente aceitaria o empréstimo.', '"Se" cria uma hipótese; no original o fato aconteceu.'),
    ('Embora a taxa era alta, o cliente aceitou o empréstimo.', '"Embora" exige subjuntivo ("fosse"), não indicativo ("era").')],
   'Concessão (embora, ainda que, conquanto + subjuntivo) e oposição (mas, porém, contudo + indicativo) dizem a mesma coisa: houve um obstáculo e, mesmo assim, o fato aconteceu. Para reescrever, troque o conectivo E ajuste o verbo: "embora fosse" → "era…, mas".', C_CON)

# ---- MF: descontos (contas exatas)
N = F(15000); d = F(36, 100) / 12; n = 3
A = N * (1 - d * n); assert A == 13650
Q(MF, 'Comercial × racional: o roteiro', V_DESC,
  'Um título de valor nominal R$ 15.000,00 foi descontado 3 meses antes do vencimento, pelo desconto comercial simples, à taxa de 36% ao ano. O valor líquido recebido foi',
  A, [(N * d * n, 'Esse é o DESCONTO (R$ 1.350), não o valor líquido.'),
      (N * (1 - F(36, 100)), 'Usou a taxa anual inteira para 3 meses; converta: 36% ao ano = 3% ao mês.'),
      (N / (1 + d * n), 'Esse é o racional simples (por dentro); o enunciado pede o comercial.'),
      (N * (1 - d), 'Contou só 1 mês.')],
  'Passo 1, unidade: 36% ao ano ÷ 12 = 3% ao mês. Passo 2, comercial = taxa sobre o NOMINAL: D = 15.000 × 0,03 × 3 = 1.350. Passo 3, valor líquido = N − D = 15.000 − 1.350 = R$ 13.650,00.', C_DESC)
N = F(5000); i = F(1, 10)
A = N * (1 - i) ** 2; assert A == 4050
Q(MF, 'Comercial × racional: o roteiro', V_DESC,
  'Uma duplicata de valor nominal R$ 5.000,00, com vencimento em 2 meses, foi descontada hoje pelo desconto comercial composto, à taxa de 10% ao mês. O valor descontado (valor atual) foi',
  A, [(N - A, 'Esse é o desconto (R$ 950), não o valor descontado.'),
      (N * (1 - 2 * i), 'Esse é o comercial SIMPLES (10% × 2 de uma vez).'),
      (N / (1 + i) ** 2, 'Esse é o racional composto (dividiu por 1,1²).'),
      (N / (1 + 2 * i), 'Esse é o racional simples.')],
  'Comercial composto: A = N · (1 − d)ⁿ = 5.000 × 0,9 × 0,9 = 5.000 × 0,81 = R$ 4.050,00. Lembre: "valor descontado" = valor atual (o que se recebe), não o desconto.', C_DESC)
N = F(5000); i = F(1, 4)
Acom = N * (1 - i) ** 2; Arac = N / (1 + i) ** 2; assert Acom == F(5625, 2) and Arac == 3200
Q(MF, 'Comercial × racional: o roteiro', V_DESC,
  'Um título foi descontado 2 meses antes do vencimento pelo desconto comercial composto, à taxa de 25% ao mês, e o valor atual foi R$ 2.812,50. Se, com a mesma taxa e o mesmo prazo, o desconto fosse racional composto, o valor atual seria',
  Arac, [(Acom / (1 + i) ** 2, 'Aplicou o racional sobre o valor ATUAL; volte primeiro ao nominal.'),
         (N / (1 + 2 * i), 'Usou o racional SIMPLES.'),
         (Acom * (1 + i) ** 2, 'Capitalizou o valor atual em vez de achar o nominal pelo comercial.'),
         (N, 'Esse é o valor nominal; falta aplicar o desconto racional.')],
  'Passo 1, volte ao nominal pelo comercial composto: N = 2.812,50 ÷ 0,75² = 2.812,50 ÷ 0,5625 = 5.000. Passo 2, aplique o racional composto: A = 5.000 ÷ 1,25² = 5.000 ÷ 1,5625 = R$ 3.200,00.', C_DESC)
N = F(6600); i = F(25, 1000); n = 4
A = N / (1 + i * n); D = N - A; assert A == 6000 and D == 600
Q(MF, 'Comercial × racional: o roteiro', V_DESC,
  'Um título de R$ 6.600,00 foi resgatado 4 meses antes do vencimento, com desconto racional simples à taxa de 2,5% ao mês. O valor do desconto foi',
  D, [(N * i, 'Fez o desconto comercial de um mês só.'),
      (N * i * n, 'Esse é o desconto COMERCIAL simples (sobre o nominal).'),
      (N - N * i * n, 'Esse é o valor atual pelo comercial, não o desconto.'),
      (A, 'Esse é o valor atual (R$ 6.000), não o desconto.')],
  'Racional = juro ao contrário: A = 6.600 ÷ (1 + 0,025 × 4) = 6.600 ÷ 1,1 = 6.000. Desconto = N − A = 6.600 − 6.000 = R$ 600,00. (O comercial daria R$ 660: é sempre maior.)', C_DESC)
# ---- MF: SAC
P, n, i = F(60000), 120, F(15, 1000)
am = P / n; ult = am + i * am; assert am == 500 and ult == F(1015, 2)
Q(MF, 'Achar qualquer prestação (até a última)', V_SAC,
  'Uma dívida de R$ 60.000,00 será paga em 120 prestações mensais pelo Sistema de Amortização Constante (SAC), à taxa de 1,5% ao mês, vencendo a primeira um mês após a contratação. O valor da última prestação é',
  ult, [(am, 'Esse é só a amortização; falta o juro sobre o saldo antes da última.'),
        (i * P, 'Esse é o juro da PRIMEIRA prestação.'),
        (am + i * (P - am), 'Essa é a SEGUNDA prestação.'),
        (am + i * P, 'Essa é a PRIMEIRA prestação.')],
  'Amortização = 60.000 ÷ 120 = 500. Antes da última, sobra uma amortização só: saldo = 500. Juros = 1,5% × 500 = 7,50. Última prestação = 500 + 7,50 = R$ 507,50.', C_SAC)
P, n, i, k = F(24000), 8, F(3, 100), 4
am = P / n; saldo = P - (k - 1) * am; pk = am + i * saldo; assert pk == 3450
Q(MF, 'Achar qualquer prestação (até a última)', V_SAC,
  'Um empréstimo de R$ 24.000,00 será pago em 8 prestações mensais pelo SAC, à taxa de 3% ao mês. O valor da 4ª prestação é',
  pk, [(am, 'Esse é só a amortização.'),
       (am + i * (P - k * am), 'Usou o saldo DEPOIS da 4ª prestação.'),
       (am + i * (P - (k - 2) * am), 'Usou o saldo antes da 3ª (é a 3ª prestação).'),
       (am + i * P, 'Juros sobre a dívida inteira: isso só vale para a 1ª.')],
  'Amortização = 24.000 ÷ 8 = 3.000. Saldo ANTES da 4ª = 24.000 − 3 × 3.000 = 15.000. Juros = 3% × 15.000 = 450. 4ª prestação = 3.000 + 450 = R$ 3.450,00.', C_SAC)

# ============================ monta (letras equilibradas) ============================
def escolher(q, L):
    k = 'ABCDE'.index(L)
    ab = [x for x in q['pool'] if x[0] < q['certa']]; ac = [x for x in q['pool'] if x[0] > q['certa']]
    if len(ab) != k: return None  # o pool tem exatamente 4 erradas: a posição da certa é fixa
    return sorted(ab + [(q['certa'], 'Certa.')] + ac, key=lambda x: x[0])

alvo = Counter({L: len(QS) // 5 + (1 if i < len(QS) % 5 else 0) for i, L in enumerate('ABCDE')})
usado = Counter(); ultimos = []
rng.shuffle(QS)  # misturado: na prova as matérias não vêm em bloco
for q in sorted(QS, key=lambda q: 0 if q.get('num') else 1):  # numéricas primeiro (letra fixa)
    opcoes = [L for L in 'ABCDE' if q.get('texto') or escolher(q, L)]
    L = max(opcoes, key=lambda L: (alvo[L] - usado[L], rng.random()))
    usado[L] += 1; q['_L'] = L
# evita 3 letras iguais seguidas trocando a ordem
for _ in range(1000):
    g = [q['_L'] for q in QS]
    if max(len(list(x)) for _, x in itertools.groupby(g)) <= 2: break
    rng.shuffle(QS)
for q in QS:
    L = q.pop('_L')
    if q.get('num'):
        vals = escolher(q, L)
        q.update({'alternativas': {X: brl(v) + '.' for X, (v, _) in zip('ABCDE', vals)}, 'gabarito': L,
                  'comentarios': {X: (c if c != 'Certa.' else 'Certa: ' + q['resolucao']) for X, (_, c) in zip('ABCDE', vals)}})
        for k in ('num', 'certa', 'pool'): del q[k]
    else:
        certa, erradas = q['alts'][0], q['alts'][1:]; rng.shuffle(erradas)
        pos = 'ABCDE'.index(L); seq = erradas[:pos] + [certa] + erradas[pos:]
        q.update({'alternativas': {X: a[0] for X, a in zip('ABCDE', seq)}, 'gabarito': L,
                  'comentarios': {X: a[1] for X, a in zip('ABCDE', seq)}})
        del q['alts'], q['texto']
    q['habilidade'] = 'aplicar regra'
g = [q['gabarito'] for q in QS]
assert max(len(list(x)) for _, x in itertools.groupby(g)) <= 2, g
for q in QS:
    assert q['comentarios'][q['gabarito']].startswith('Certa'), q['enunciado'][:50]
    assert len(set(q['alternativas'].values())) == 5, q['enunciado'][:50]
print(len(QS), Counter(g), ''.join(g))

# ============================ grava ============================
def grava(arq, obj):
    with open(CONTEUDO + arq, 'w') as f: f.write(json.dumps(obj, ensure_ascii=False, indent=1) + '\n')

TEMA = 'Pacote rápido: Copom, fintechs, conectivos, descontos e SAC'
grava('banestes-pacote1-simulado.json', {'tema': TEMA, 'banca': 'FCC', 'questoes': QS,
      'fontes': [F_BCB, F_GAB, F_8177, F_5050, F_PORT, F_CONTA]})
def notas(materia, lst, fontes):
    return {'materia': materia, 'notas': [{'lugar': l, 'texto': t.strip()} for l, t in lst], 'fontes': fontes}
grava('banestes-pacote1-bancarios-anotacoes.json', notas(BANC, NOTAS_BANC, [F_BCB, F_GAB, F_8177, F_5050]))
grava('banestes-pacote1-portugues-anotacoes.json', notas(PORT, NOTAS_PORT, [F_PORT]))
grava('banestes-pacote1-mf-anotacoes.json', notas(MF, NOTAS_MF, [F_CONTA, 'Exemplos dos gabaritos oficiais Banestes 2018 (FGV) e Banese 2012 (FCC), refeitos em Python']))
def cartoes(materia, lst, fontes):
    return {'materia': materia, 'cartoes': [{'lugar': l, 'frente': f, 'verso': v} for l, f, v in lst], 'fontes': fontes}
grava('banestes-pacote1-bancarios-cartoes.json', cartoes(BANC, CART_BANC, [F_BCB, F_GAB, F_8177, F_5050]))
grava('banestes-pacote1-portugues-cartoes.json', cartoes(PORT, CART_PORT, [F_PORT]))
grava('banestes-pacote1-mf-cartoes.json', cartoes(MF, CART_MF, [F_CONTA]))

ITENS = [
 ('banestes-pacote1-bancarios-anotacoes-v1', 'anotacoes', 'Anotações: mercado aberto e Copom, regra da poupança, fintechs SCD × SEP',
  'Explicação passo a passo do que você errou nas provas reais: quem decide e quem executa a Selic, a gangorra compra/venda, a regra 0,5% × 70% e a diferença SCD × SEP.', 'banestes-pacote1-bancarios-anotacoes.json'),
 ('banestes-pacote1-portugues-anotacoes-v1', 'anotacoes', 'Anotações: conectivos (o teste da troca)',
  'Tabela de relações de sentido com o conectivo-modelo de cada uma e os 4 erros que você cometeu nas provas.', 'banestes-pacote1-portugues-anotacoes.json'),
 ('banestes-pacote1-mf-anotacoes-v1', 'anotacoes', 'Anotações: comercial × racional (roteiro) e SAC (qualquer prestação)',
  'Roteiro de 3 passos para descontos, o "era comercial, e se fosse racional?" e a prestação k do SAC, com as questões das suas provas refeitas.', 'banestes-pacote1-mf-anotacoes.json'),
 ('banestes-pacote1-bancarios-cartoes-v1', 'cartoes', 'Flashcards: mercado aberto, poupança e fintechs',
  f'{len(CART_BANC)} cartões. Entram no mapa do edital; o que já existir não duplica.', 'banestes-pacote1-bancarios-cartoes.json'),
 ('banestes-pacote1-portugues-cartoes-v1', 'cartoes', 'Flashcards: conectivos',
  f'{len(CART_PORT)} cartões. Entram no mapa do edital; o que já existir não duplica.', 'banestes-pacote1-portugues-cartoes.json'),
 ('banestes-pacote1-mf-cartoes-v1', 'cartoes', 'Flashcards: descontos e SAC',
  f'{len(CART_MF)} cartões. Entram no mapa do edital; o que já existir não duplica.', 'banestes-pacote1-mf-cartoes.json'),
 ('banestes-pacote1-simulado-v1', 'simulado', TEMA,
  f'{len(QS)} questões FCC misturadas, cada uma com a resolução passo a passo, o porquê de cada alternativa errada e a busca da vídeo-aula.', 'banestes-pacote1-simulado.json'),
 ('banestes-missao6-v1', 'missao', 'Missão: pacote rápido (08/12 a 14/12)',
  'Ler, fixar e testar as 5 regras que mais te derrubaram nas provas reais e que estão no edital.', 'banestes-missao6.json'),
]
missao = {
 'de': '2026-12-08', 'ate': '2026-12-14',
 'frase': 'Cinco regras curtas que somaram 18 erros nas suas provas reais e estão no edital: quatro nas matérias de peso 2 (Bancários e Matemática Financeira) e uma em Português, o desempate. Ordem de cada dia: ler a anotação, fazer os cartões, e só no fim o simulado.',
 'tarefas': [
  {'id': 'p1-notas-banc', 'tipo': 'anotacoes', 'titulo': 'Ler: mercado aberto, poupança e fintechs', 'detalhe': 'Bancários (25% da nota) · a tabela compra/venda e a SCD × SEP', 'pontos': 40, 'item': 'banestes-pacote1-bancarios-anotacoes-v1'},
  {'id': 'p1-notas-mf', 'tipo': 'anotacoes', 'titulo': 'Ler: comercial × racional e SAC', 'detalhe': 'Matemática Financeira (peso 2) · roteiro de 3 passos', 'pontos': 40, 'item': 'banestes-pacote1-mf-anotacoes-v1'},
  {'id': 'p1-notas-port', 'tipo': 'anotacoes', 'titulo': 'Ler: conectivos (o teste da troca)', 'detalhe': 'Português é o 2º critério de desempate', 'pontos': 40, 'item': 'banestes-pacote1-portugues-anotacoes-v1'},
  {'id': 'p1-cart-banc', 'tipo': 'cartoes', 'titulo': 'Cartões: mercado aberto, poupança e fintechs', 'detalhe': f'{len(CART_BANC)} cartões', 'pontos': 40, 'item': 'banestes-pacote1-bancarios-cartoes-v1'},
  {'id': 'p1-cart-mf', 'tipo': 'cartoes', 'titulo': 'Cartões: descontos e SAC', 'detalhe': f'{len(CART_MF)} cartões', 'pontos': 40, 'item': 'banestes-pacote1-mf-cartoes-v1'},
  {'id': 'p1-cart-port', 'tipo': 'cartoes', 'titulo': 'Cartões: conectivos', 'detalhe': f'{len(CART_PORT)} cartões', 'pontos': 40, 'item': 'banestes-pacote1-portugues-cartoes-v1'},
  {'id': 'p1-explicar-ma', 'tipo': 'explicar', 'titulo': 'Explique com suas palavras: compra e venda de títulos', 'detalhe': 'Sem olhar a anotação', 'pontos': 40,
   'topico': 'Mercado aberto: como o BC leva a Selic à meta', 'pergunta': 'Por que, quando o Banco Central COMPRA títulos públicos, a Selic do dia cai? E o que ele faz se a taxa estiver abaixo da meta?'},
  {'id': 'p1-explicar-desc', 'tipo': 'explicar', 'titulo': 'Explique com suas palavras: comercial × racional', 'detalhe': 'Sem olhar a anotação', 'pontos': 40,
   'topico': 'Comercial × racional: o roteiro', 'pergunta': 'Qual é a diferença entre o desconto comercial e o racional? Sobre qual valor a taxa incide em cada um, e qual deles dá o desconto maior?'},
  {'id': 'p1-simulado', 'tipo': 'simulado', 'titulo': 'Simulado: o pacote inteiro (16 questões)', 'detalhe': 'Depois de ler e fazer os cartões · sem pressa: na prova você tem 3 min por questão', 'pontos': 120,
   'item': 'banestes-pacote1-simulado-v1', 'tema': TEMA},
 ]}
grava('banestes-missao6.json', missao)

cx = json.load(open(CONTEUDO + 'caixa.json'))
ids = {i['id'] for i in cx['itens']}
for iid, tipo, titulo, desc, arq in ITENS:
    if iid not in ids:
        it = {'id': iid, 'tipo': tipo, 'titulo': titulo, 'descricao': desc, 'arquivo': arq, 'data': HOJE}
        if tipo in ('anotacoes',): it['versaoMinima'] = '0.1.19'
        if tipo == 'missao': it['versaoMinima'] = '0.1.27'
        cx['itens'].append(it)
with open(CONTEUDO + 'caixa.json', 'w') as f:
    f.write(json.dumps(cx, ensure_ascii=False, indent=2))
