"""Pacote 2 (12/12): as lacunas da Prova modelo 2 (17 erradas + 12 certas com
dúvida, pela regra do dono: marcada = não sabe) e os itens que nenhuma prova
mediu (desconto simples, média ponderada). Para cada raiz: anotação no assunto
"Lacunas da prova modelo 2" da matéria, cartões e questões novas; mais a missão
da semana. Bancassurance ficou de fora: sem fonte oficial que desse para ler.
Fatos de norma: os mesmos já conferidos nas anotações publicadas; ZOPA e BATNA
no Program on Negotiation (Harvard). Contas em Python. Rodar desta pasta."""
import json, random, itertools, math, datetime as dt
from fractions import Fraction as F
from collections import Counter
from caminhos import CONTEUDO

rng = random.Random(1214)
HOJE = '2026-12-12'
TEMA = 'Pacote 2: as lacunas da prova modelo 2'
LAC = 'Lacunas da prova modelo 2'
PORT, MRL, ETI = 'Português', 'Matemática e Raciocínio Lógico', 'Ética, Compliance e ESG'
BANC, MF, EST, INF, VEN = ('Conhecimentos Bancários', 'Matemática Financeira', 'Probabilidade e Estatística',
                           'Informática e Comportamentos Digitais', 'Vendas, Negociação e Atendimento')

def num(x):
    x = F(x)
    if x.denominator == 1: return f'{x.numerator:,}'.replace(',', '.')
    return f'{float(x):,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.').rstrip('0').rstrip(',')
def brl(x):
    return 'R$ ' + f'{float(F(x)):,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
def pct(x):
    return num(F(x) * 100) + '%'

QS = []
def Q(materia, topico, enun, certa, erradas, resol, conceito, fmt=num):
    vistos, pool = {F(certa)}, []
    for v, c in erradas:
        if F(v) not in vistos: pool.append((F(v), c)); vistos.add(F(v))
    assert len(pool) >= 4, enun
    QS.append({'num': True, 'certa': F(certa), 'pool': pool, 'fmt': fmt, 'enunciado': enun, 'resolucao': resol,
               'topico': topico, 'conceito': conceito, 'materia': materia})
def QT(materia, topico, enun, alts, resol, conceito):
    assert len(alts) == 5 and len({a for a, _ in alts}) == 5, enun
    QS.append({'texto': True, 'enunciado': enun, 'alts': alts, 'resolucao': resol, 'topico': topico,
               'conceito': conceito, 'materia': materia})

# =====================================================================
# ANOTAÇÕES (assunto "Lacunas da prova modelo 2" em cada matéria)
# =====================================================================
NOTAS = {
MF: [([LAC, 'Qual fórmula usar (as 6 da prova)'], r"""
## Matemática Financeira: qual fórmula usar

Na modelo 2 você acertou 4 de 5, mas **marcou todas** como dúvida e errou a Price em 6 segundos. O problema não é conta: é **reconhecer qual situação** a questão descreve. Leia o enunciado procurando a palavra-chave.

| A questão fala em... | É | Fórmula |
|---|---|---|
| "juros simples", "taxa proporcional" | **juros simples** | $M = C \cdot (1 + i \cdot n)$ |
| "juros compostos", "montante" | **juros compostos** | $M = C \cdot (1 + i)^n$ |
| "taxa equivalente" (composta) | **equivalência** | $(1 + i_1)^{n_1} = (1 + i_2)^{n_2}$ |
| "nominal ... capitalizada mensalmente" | **nominal → efetiva** | divide a nominal pelos períodos e capitaliza |
| "inflação", "taxa real" | **Fisher** | $1 + i_{real} = \dfrac{1 + i_{aparente}}{1 + i_{infl}}$ |
| "prestações iguais", "Price" | **série uniforme** | $PMT = PV \cdot \dfrac{i}{1 - (1 + i)^{-n}}$ |
| "amortização constante", "SAC" | **SAC** | amortização = dívida ÷ n; juros = taxa × saldo antes |
| "pagar tudo hoje", "trocar parcelas" | **equivalência de capitais** | leve tudo para a MESMA data |

### Price em 3 passos (o seu erro)
1. Calcule $(1 + i)^n$ (a prova costuma dar o valor).
2. Calcule o fator: $\dfrac{i \cdot (1+i)^n}{(1+i)^n - 1}$.
3. Prestação = dívida × fator.

**Exemplo:** R$ 10.000 em 3 parcelas a 10% (1,1³ = 1,331): fator = 0,1 × 1,331 ÷ 0,331 ≈ 0,40211 → **R$ 4.021,15**.

> **PEGADINHA** "Dividir a dívida pelo número de parcelas e somar os juros" NÃO é Price. Na Price a parcela é sempre a mesma e os juros caem a cada mês.

### Desconto simples (não caiu nas provas modelo)
- **Comercial (por fora):** $D = N \cdot d \cdot n$; $A = N - D$.
- **Racional (por dentro):** $A = \dfrac{N}{1 + i \cdot n}$.
- Prazo em dias: converta (45 dias = 1,5 mês).
""")],
VEN: [([LAC, 'As trocas que a banca faz'], r"""
## Vendas: as três trocas que derrubaram você

### 1. As 4 características do serviço
| Característica | Quer dizer | Palavra-chave no enunciado |
|---|---|---|
| **Intangibilidade** | não se vê nem se toca | "não pode ser experimentado antes" |
| **Inseparabilidade** | produzido e consumido **ao mesmo tempo**; quem presta faz parte | "ao mesmo tempo", "o atendente faz parte" |
| **Variabilidade** | depende de **quem, onde e quando** | "cada atendimento é diferente" |
| **Perecibilidade** | **não se estoca** | "não pode ser guardado" |

Você marcou a definição de variabilidade numa pergunta de inseparabilidade. Ache a palavra-chave antes de ler as alternativas.

### 2. SAC × ouvidoria
| | **SAC** (Decreto 13.135/2026) | **Ouvidoria** (Res. CMN 4.860/2020) |
|---|---|---|
| Quando | primeiro atendimento | **última instância**, depois do SAC e da agência |
| Prazo de resposta | **7 dias corridos** | **10 dias úteis**, prorrogáveis uma vez |
| Cancelamento | **efeito imediato** | — |

### 3. BATNA × ZOPA (Program on Negotiation, Harvard)
- **BATNA** (*best alternative to a negotiated agreement*): **o que você fará se não houver acordo**. É o seu plano B, a medida para julgar qualquer proposta.
- **Ponto de reserva** (*walk-away point*): o limite a partir do qual você prefere sair da mesa. Ele vem da sua BATNA.
- **ZOPA** (*zone of possible agreement*): a **faixa em que os pontos de reserva das partes se sobrepõem**. Sem sobreposição, não há ZOPA, e cada um fica com sua BATNA.

**Exemplo:** o candidato aceita entre 70 e 80 mil; a empresa paga entre 65 e 75 mil → ZOPA de 70 a 75 mil.
""")],
PORT: [([LAC, 'As 5 regras de gramática da prova'], r"""
## Gramática: as 5 regras que você errou (todas na modelo 2)

Sua **interpretação foi 5/5**; a gramática foi 0/5. São regras fixas: dá para fechar rápido.

1. **Crase:** preposição "a" + artigo "a". Teste: troque por uma palavra masculina. Se virar "ao", há crase ("fui à agência" → "fui ao banco").
   - Nunca antes de verbo, de pronome pessoal (ele, ela) nem de palavra masculina.
   - **"De... a" sem artigo, sem crase:** "de segunda **a** sexta". Com artigo: "**da** segunda **à** sexta".
2. **Verbos impessoais ficam no singular:** "**houve** problemas", "**havia** reclamações" (haver = existir); "**faz** três meses" (fazer = tempo). Já "existir" concorda: "**existem** problemas".
3. **Regência:**
   - preferir A **a** B (sem "mais", sem "do que");
   - assistir **a** (ver), aspirar **a** (desejar), visar **a** (pretender);
   - informar algo **a** alguém OU alguém **de** algo, nunca as duas preposições juntas.
4. **Vírgula:** nunca entre o **sujeito** e o **verbo**, nem entre o verbo e o complemento na ordem direta. Sujeito longo continua sem vírgula: "Os clientes que pagam em dia **recebem** desconto".
5. **Voz passiva:**
   - **analítica** = ser + particípio, no mesmo tempo do verbo: "O banco **renovou** os contratos" → "Os contratos **foram renovados** pelo banco";
   - **sintética** = verbo + **se**: "Renovaram-se os contratos".
""")],
MRL: [([LAC, 'Método rápido e leitura do comando'], r"""
## Matemática/RL: método rápido e leitura

Na modelo 2 você **acertou** proporção, regra de três composta e combinação, mas gastou **4 a 6 minutos em cada**. Na prova real, isso falta no fim.

### Divisão proporcional em 2 linhas
1. Constante = total ÷ soma das partes.
2. Cada um = sua parte × constante.

### Regra de três composta
1. Ponha a incógnita numa coluna e compare **cada** grandeza com ela: aumenta junto? **direta**; aumenta e a outra diminui? **inversa** (inverta a fração).
2. Multiplique tudo de uma vez.

### "Pelo menos um" = total − nenhum
Comissões com pelo menos 1 mulher = todas − só homens.

### Fração do restante
"1/3 do **que sobrou**" aplica sobre o que sobrou, não sobre o total. Escreva cada passo como fração do total.

### Leia o que a questão pede
- **MDC** responde "o maior tamanho que divide sem sobra"; a pergunta pode ser o **número de pedaços** (soma das divisões).
- **MMC** responde "quando voltam a coincidir".

### Calendário
Conte os dias **mês a mês** (março tem 31, abril 30), divida por 7 e ande o **resto** a partir do dia conhecido.
""")],
EST: [([LAC, 'CV, condicional, normal e média ponderada'], r"""
## Estatística: os 4 pontos do diagnóstico

1. **Coeficiente de variação (CV)** = desvio padrão ÷ média. Serve para comparar grupos de **médias diferentes**: o **menor CV** é o grupo mais homogêneo, mesmo que o desvio seja maior.
2. **Probabilidade condicional:** "dado que B" → **B vira o novo total**. $P(A \mid B) = \dfrac{\text{casos de A e B}}{\text{casos de B}}$. Você inverteu a condição na modelo 2.
3. **Normal:** simétrica; média = mediana = moda. Cerca de **68%** a até 1 desvio padrão, **95%** a até 2 e **99,7%** a até 3.
4. **Média ponderada** (não caiu nas provas modelo): $\bar{x} = \dfrac{\sum x_i \cdot p_i}{\sum p_i}$. Multiplique cada valor pelo peso e divida pela **soma dos pesos**, e não pela quantidade de valores.
""")],
BANC: [([LAC, 'Seguros, portabilidade, 4.966 e consórcio'], r"""
## Bancários: os pontos marcados ou errados

- **Seguro de vida (Lei 15.040/2024):** suicídio nos **2 primeiros anos** → sem capital, mas com a **reserva matemática** (art. 120). O capital por morte **não é herança** (art. 116) e é **impenhorável** (art. 122).
- **Portabilidade (Res. CMN 5.057/2022):** a pedido do **devedor**; a credora original **deve** garantir. Valor ≤ saldo devedor; **prazo ≤ remanescente, salvo se for para outra modalidade de crédito** (art. 6º, § 3º).
- **Res. CMN 4.966/2021:**
  - ativo problemático = atraso **superior a 90 dias** (art. 3º);
  - perda **esperada** em 3 estágios (art. 37);
  - categorias: custo amortizado, VJORA, VJR (art. 4º).
- **Consórcio (Lei 11.795/2008):** quem fiscaliza é o **Banco Central** (art. 6º), não a Susep. Contemplação por **sorteio ou lance**; custo = **taxa de administração**.

> Bancassurance (venda de seguros pela rede bancária) está no edital, mas ainda não achei uma norma ou um glossário oficial que desse para ler. Fica de fora até ter fonte.
""")],
ETI: [([LAC, 'Controles internos e leitura do comando'], r"""
## Ética: dois pontos

**Controles internos (Res. CMN 4.968/2021):**
- **Objetivos (art. 3º):** desempenho, informação e conformidade.
- **Características (art. 4º):** contínuos e efetivos, cobrindo **todos os níveis de negócio e todos os riscos**, integrados à rotina e **revisados periodicamente**.

**Leitura do comando:** na modelo 2, a pergunta era qual situação o profissional deve **recusar** por ser conflito de interesses, e você marcou uma atitude **correta** ("recusar brinde"). Antes de ler as alternativas, sublinhe o que o comando pede: "deve recusar", "NÃO", "EXCETO", "é vedado".
""")],
INF: [([LAC, 'LGPD: quem é quem'], r"""
## LGPD: quem é quem (art. 5º)

| Papel | Quem é | No banco |
|---|---|---|
| **Titular** | a pessoa natural a quem os dados se referem | o cliente |
| **Controlador** | quem **toma as decisões** sobre o tratamento | o banco |
| **Operador** | quem **trata em nome** do controlador | a empresa contratada que processa os dados |
| **Encarregado** | o **canal de comunicação** entre controlador, titulares e a autoridade | o "DPO" do banco |
| **Autoridade** | Agência Nacional de Proteção de Dados (ANPD, nome dado pela Lei 15.352/2026) | |
""")],
}

# =====================================================================
# CARTÕES
# =====================================================================
CARTOES = {
MF: [('Price: como achar a prestação?', 'PMT = PV × i(1+i)ⁿ ÷ [(1+i)ⁿ − 1]. Parcela sempre igual; juros caem e amortização sobe.'),
     ('Taxa real (Fisher)', '(1 + aparente) = (1 + real) × (1 + inflação). Não é a diferença das taxas.'),
     ('Nominal → efetiva', 'Divida a nominal pelo número de capitalizações e capitalize de volta: 12% a.a. cap. mensal → 1% a.m. → 1,01¹² − 1 ≈ 12,68% a.a.'),
     ('Equivalência de capitais', 'Leve todos os valores para a MESMA data: ÷ (1+i)ⁿ para trás, × (1+i)ⁿ para frente.'),
     ('Desconto simples comercial × racional', 'Comercial: A = N(1 − d·n). Racional: A = N ÷ (1 + i·n). O comercial desconta mais.')],
VEN: [('Inseparabilidade × variabilidade', 'Inseparável: produzido e consumido ao mesmo tempo, com o prestador. Variável: depende de quem, onde e quando.'),
      ('SAC × ouvidoria: prazos', 'SAC: resposta em 7 dias corridos, cancelamento imediato. Ouvidoria: última instância, 10 dias úteis (prorrogável uma vez).'),
      ('BATNA × ZOPA', 'BATNA: o que você fará se não houver acordo (plano B). ZOPA: faixa onde os pontos de reserva das partes se sobrepõem.')],
PORT: [('"De segunda ___ sexta"', '"a" sem crase (sem artigo). Com artigo: "da segunda à sexta".'),
       ('Haver (= existir) e fazer (tempo)', 'Impessoais: singular. "Houve problemas", "Faz três meses". "Existir" concorda: "Existem problemas".'),
       ('Preferir', 'Preferir X A Y, sem "mais" e sem "do que".'),
       ('Vírgula e sujeito', 'Nunca entre sujeito e verbo, mesmo com sujeito longo.'),
       ('Passiva analítica × sintética', 'Analítica: ser + particípio ("foram renovados"). Sintética: verbo + se ("renovaram-se").')],
MRL: [('"Pelo menos um"', 'Total − casos com nenhum.'),
      ('Fração "do restante"', 'Aplique sobre o que sobrou, não sobre o total; escreva tudo como fração do total.'),
      ('MDC × MMC', 'MDC: maior tamanho que divide sem sobra. MMC: quando voltam a coincidir.'),
      ('Regra de três composta', 'Compare cada grandeza com a incógnita (direta ou inversa) e multiplique as razões.')],
EST: [('Coeficiente de variação', 'CV = desvio ÷ média. Menor CV = grupo mais homogêneo.'),
      ('P(A | B)', '"Dado que B": B vira o novo total → casos de A e B ÷ casos de B.'),
      ('Média ponderada', 'Soma de (valor × peso) ÷ soma dos pesos.')],
BANC: [('Seguro de vida: capital por morte', 'Não é herança (art. 116) e é impenhorável (art. 122). Suicídio nos 2 primeiros anos: só a reserva matemática.'),
       ('Portabilidade: prazo', 'Não pode passar do remanescente, salvo se a portabilidade for para outra modalidade de crédito.'),
       ('Consórcio: quem fiscaliza?', 'Banco Central (Lei 11.795, art. 6º).'),
       ('Res. 4.966: ativo problemático', 'Atraso superior a 90 dias (ou indício de que não será pago sem executar garantia).')],
ETI: [('Controles internos: objetivos e características', 'Desempenho, informação e conformidade; contínuos, todos os riscos, revisados periodicamente.')],
INF: [('Controlador × operador × encarregado', 'Controlador decide; operador trata em nome dele; encarregado é o canal com titulares e ANPD.')],
}

# =====================================================================
# QUESTÕES
# =====================================================================
C_MF = 'Ache a palavra-chave (prestações iguais, taxa real, capitalizada, mesma data, desconto) antes de escolher a fórmula.'
pmt = F(6000) * F(2, 100) / (1 - F(100, 102) ** 3); assert abs(float(pmt) - 2080.528) < 0.01
Q(MF, 'Séries de pagamentos (Price)', 'Um empréstimo de R$ 6.000,00 será pago em 3 prestações mensais iguais (Tabela Price), à taxa de 2% ao mês, a primeira um mês após a contratação. Considerando 1,02³ = 1,061208, o valor de cada prestação é, aproximadamente,',
  pmt, [(F(2000), 'Dividiu a dívida por 3, sem juros.'), (F(2040), 'Somou 2% a um terço da dívida.'), (F(2120), 'Usou juros simples de 6% e dividiu por 3.'),
        (F(6000) * F(1061208, 1000000) / 3, 'Capitalizou a dívida por 3 meses e dividiu por 3.')],
  'Price: PMT = PV × i(1+i)ⁿ ÷ [(1+i)ⁿ − 1] = 6.000 × 0,02 × 1,061208 ÷ 0,061208 = 127,345 ÷ 0,061208 ≈ R$ 2.080,53. A parcela é a mesma nos 3 meses.', C_MF, fmt=brl)
real = F(1155, 1000) / F(105, 100) - 1; assert real == F(1, 10)
Q(MF, 'Taxa real', 'Um investimento rendeu 15,5% em um ano em que a inflação foi de 5%. A taxa real de rendimento foi de',
  real, [(F(105, 1000), 'Subtraiu as taxas (15,5 − 5).'), (F(155, 1000), 'Essa é a taxa aparente.'), (F(212750, 1000000), 'Multiplicou os fatores em vez de dividir.'), (F(5, 100), 'Usou a inflação.')],
  'Fisher: 1 + real = 1,155 ÷ 1,05 = 1,10 → taxa real de 10%.', C_MF, fmt=lambda v: num(v * 100) + '%')
ef = F(101, 100) ** 12 - 1; assert abs(float(ef) - 0.126825) < 1e-6
Q(MF, 'Taxas nominal e efetiva', 'A taxa nominal de 12% ao ano, capitalizada mensalmente, corresponde a uma taxa efetiva anual de, aproximadamente,',
  F(12683, 100000), [(F(12, 100), 'Essa é a nominal; com capitalização, a efetiva é maior.'), (F(1, 100), 'Essa é a efetiva MENSAL.'),
                     (F(1236, 10000), 'Capitalizou semestralmente (6% duas vezes).'), (F(13, 100), 'Arredondou sem fazer a conta.')],
  '12% ao ano com capitalização mensal = 12 ÷ 12 = 1% ao mês (efetiva mensal). Efetiva anual: 1,01¹² − 1 ≈ 12,68%.', C_MF, fmt=lambda v: num(v * 100) + '%')
A = F(13310) / F(1331, 1000); assert A == 10000
Q(MF, 'Desconto composto', 'Um título de R$ 13.310,00, que vence em 3 meses, foi descontado hoje pelo desconto racional composto a 10% ao mês. O valor atual é',
  A, [(F(13310) * F(729, 1000), 'Esse é o comercial composto (× 0,9³).'), (F(13310) / F(13, 10), 'Esse é o racional SIMPLES (÷ 1,3).'), (F(13310) * F(7, 10), 'Esse é o comercial simples.'), (F(3310), 'Esse é o desconto, não o valor atual.')],
  'Racional composto: A = N ÷ (1 + i)ⁿ = 13.310 ÷ 1,1³ = 13.310 ÷ 1,331 = R$ 10.000,00.', C_MF, fmt=brl)
v2 = F(5500) * F(11, 10) + F(6050); assert v2 == 12100
Q(MF, 'Equivalência de capitais', 'Duas parcelas, de R$ 5.500,00 em 1 mês e de R$ 6.050,00 em 2 meses, serão trocadas por um pagamento único na data 2 (daqui a 2 meses), à taxa composta de 10% ao mês. O valor desse pagamento é',
  v2, [(F(11550), 'Somou as parcelas sem levar a primeira para a data 2.'), (F(11000), 'Trouxe tudo para HOJE; a data pedida é a 2.'), (F(13310), 'Capitalizou as duas por 2 meses.'), (F(12705), 'Capitalizou a segunda também.')],
  'Leve tudo para a data 2: a parcela da data 1 anda 1 mês (× 1,1): 5.500 × 1,1 = 6.050; a da data 2 já está lá: 6.050. Total: R$ 12.100,00.', C_MF, fmt=brl)
D = F(4800) * F(3, 100) * F(3, 2); assert D == 216
Q(MF, 'Desconto simples', 'Uma duplicata de R$ 4.800,00 foi descontada 45 dias antes do vencimento, pelo desconto comercial simples, à taxa de 3% ao mês. O valor líquido recebido foi',
  F(4800) - D, [(D, 'Esse é o desconto, não o valor líquido.'), (F(4800) / F(1045, 1000), 'Esse é o racional simples.'), (F(4800) * F(97, 100), 'Contou 1 mês em vez de 1,5.'), (F(4800) * F(91, 100), 'Contou 3 meses.')],
  '45 dias = 1,5 mês. Comercial simples: D = 4.800 × 0,03 × 1,5 = 216. Valor líquido: 4.800 − 216 = R$ 4.584,00.', C_MF, fmt=brl)

QT(VEN, 'Características dos serviços', 'Um cliente reclama que o atendimento na agência muda muito conforme o funcionário e o horário em que é atendido. Essa reclamação está ligada à característica dos serviços chamada',
   [('variabilidade.', 'Certa: o serviço depende de quem presta, de onde e de quando.'),
    ('inseparabilidade.', 'Inseparabilidade é ser produzido e consumido ao mesmo tempo, com o prestador presente.'),
    ('intangibilidade.', 'Intangibilidade é não poder ser visto nem tocado.'),
    ('perecibilidade.', 'Perecibilidade é não poder ser estocado.'),
    ('padronização.', 'Padronização é o oposto da variabilidade e não é característica do serviço.')],
   'Palavra-chave: "muda conforme o funcionário e o horário" = depende de quem, onde e quando → variabilidade.', 'Serviço: intangível (não se toca), inseparável (ao mesmo tempo), variável (quem/onde/quando), perecível (não estoca).')
QT(VEN, 'SAC × ouvidoria', 'Um cliente registrou no SAC uma reclamação que não foi resolvida e quer recorrer. Segundo as normas, ele deve procurar',
   [('a ouvidoria, que atua em última instância e responde em até 10 dias úteis, prorrogáveis uma vez.', 'Certa: Res. CMN 4.860/2020, arts. 3º e 6º, § 2º.'),
    ('novamente o SAC, que é a última instância, com prazo de 30 dias.', 'A última instância é a ouvidoria.'),
    ('a ouvidoria, que responde em até 7 dias corridos.', 'São 7 dias corridos no SAC; na ouvidoria, 10 dias úteis.'),
    ('o Banco Central, antes de qualquer canal da instituição.', 'Primeiro os canais da instituição: atendimento, SAC e ouvidoria.'),
    ('a agência, que é obrigada a cancelar todos os contratos dele.', 'Não é a solução prevista.')],
   'Caminho: atendimento primário (agência, correspondente, SAC: resposta em 7 dias corridos, cancelamento imediato) → ouvidoria (última instância, 10 dias úteis, prorrogável uma vez).', 'SAC = primeiro canal (7 dias corridos); ouvidoria = última instância (10 dias úteis).')
QT(VEN, 'Negociação: BATNA e ZOPA', 'Um vendedor aceita fechar um contrato por qualquer valor entre R$ 70 mil e R$ 80 mil; o comprador aceita pagar entre R$ 65 mil e R$ 75 mil. A zona de possível acordo (ZOPA) é',
   [('de R$ 70 mil a R$ 75 mil.', 'Certa: é onde as faixas aceitáveis das duas partes se sobrepõem.'),
    ('de R$ 65 mil a R$ 80 mil.', 'Essa é a união das faixas, não a sobreposição.'),
    ('de R$ 75 mil a R$ 80 mil.', 'O comprador não paga acima de R$ 75 mil.'),
    ('de R$ 65 mil a R$ 70 mil.', 'O vendedor não aceita abaixo de R$ 70 mil.'),
    ('inexistente, pois as faixas são diferentes.', 'Faixas diferentes podem se sobrepor; aqui se sobrepõem de 70 a 75.')],
   'Program on Negotiation (Harvard): a BATNA de cada parte define o seu ponto de reserva (de saída); se há acordos que as duas preferem ao impasse, existe ZOPA: a faixa em que os pontos de reserva se sobrepõem. Sem sobreposição, não há ZOPA. Aqui: vendedor ≥ 70, comprador ≤ 75 → ZOPA = 70 a 75 mil.', 'ZOPA = sobreposição das faixas aceitáveis; BATNA = o que você faz se não houver acordo.')

QT(PORT, 'Crase', 'O sinal indicativo de crase está empregado corretamente em:',
   [('O atendimento funciona das 8h às 18h, de segunda a sexta.', 'Certa: "das... às" (com artigo) tem crase; "de... a" (sem artigo) não.'),
    ('O atendimento funciona de 8h às 18h.', 'Com "de" sem artigo, o par é "a": "de 8h a 18h".'),
    ('O atendimento funciona de segunda à sexta.', '"De segunda a sexta", sem crase.'),
    ('O cliente começou à reclamar da tarifa.', 'Não há crase antes de verbo.'),
    ('O gerente entregou o cartão à ele.', 'Não há crase antes de pronome pessoal.')],
   'Crase = "a" + "a". O paralelismo resolve os intervalos: "das 8h às 18h" (com artigo nos dois) ou "de 8h a 18h" (sem artigo nos dois). Nunca antes de verbo ou de pronome pessoal.', 'Intervalos: "das... às" ou "de... a"; nunca "de... à".')
QT(PORT, 'Concordância: verbos impessoais', 'A frase de acordo com a norma-padrão é:',
   [('Houve muitas reclamações sobre o novo aplicativo.', 'Certa: "haver" = existir é impessoal (singular).'),
    ('Houveram muitas reclamações sobre o novo aplicativo.', '"Haver" (existir) não vai para o plural.'),
    ('Devem haver muitas reclamações sobre o aplicativo.', 'O auxiliar de "haver" impessoal também fica no singular: "deve haver".'),
    ('Fazem dois anos que o aplicativo foi lançado.', '"Fazer" (tempo) é impessoal: "faz dois anos".'),
    ('Existe muitas reclamações sobre o aplicativo.', '"Existir" concorda: "existem".')],
   'Haver (= existir) e fazer (tempo) são impessoais: singular, inclusive no auxiliar ("deve haver", "vai fazer"). Existir, ocorrer e acontecer concordam com o sujeito.', 'Haver (existir) e fazer (tempo): sempre singular, inclusive com auxiliar.')
QT(PORT, 'Regência', 'A regência está de acordo com a norma-padrão em:',
   [('O banco visa ao crescimento da carteira de clientes.', 'Certa: "visar" no sentido de pretender pede "a".'),
    ('O cliente prefere mais o Pix do que o boleto.', '"Prefere o Pix ao boleto".'),
    ('Os funcionários assistiram o treinamento.', '"Assistir" (ver) pede "a": "assistiram ao treinamento".'),
    ('O gerente informou ao cliente de que a tarifa mudou.', 'Informar algo a alguém ou alguém de algo; não os dois.'),
    ('O estagiário aspira o cargo de gerente.', '"Aspirar" (desejar) pede "a": "aspira ao cargo".')],
   'Visar (pretender), assistir (ver), aspirar (desejar) pedem a preposição "a". Preferir: X a Y. Informar: algo a alguém OU alguém de algo.', 'Regência: visar a, assistir a, aspirar a, preferir X a Y.')
QT(PORT, 'Pontuação', 'Está corretamente pontuada a frase:',
   [('Os clientes que atualizaram o cadastro no aplicativo receberam um aviso.', 'Certa: sujeito longo sem vírgula antes do verbo.'),
    ('Os clientes que atualizaram o cadastro no aplicativo, receberam um aviso.', 'A vírgula separa o sujeito do verbo.'),
    ('Os clientes, que atualizaram o cadastro no aplicativo receberam um aviso.', 'A vírgula aberta não foi fechada.'),
    ('O gerente enviou, aos clientes um aviso.', 'Vírgula entre o verbo e o complemento.'),
    ('O banco, enviou um aviso aos clientes.', 'Vírgula entre sujeito e verbo.')],
   'Sujeito longo ("Os clientes que atualizaram o cadastro no aplicativo") continua sendo sujeito: sem vírgula antes do verbo. Vírgulas para intercalar vêm sempre em par.', 'Sem vírgula entre sujeito e verbo, por maior que seja o sujeito.')
QT(PORT, 'Vozes do verbo', 'Transpondo-se para a voz passiva analítica a frase "A gerente aprovou o limite do cliente", a forma verbal obtida é:',
   [('foi aprovado', 'Certa: "O limite do cliente foi aprovado pela gerente".'),
    ('aprovou-se', 'Essa é a passiva sintética.'),
    ('era aprovado', 'Mudou o tempo (imperfeito).'),
    ('foram aprovados', 'O novo sujeito ("o limite") é singular.'),
    ('tinha aprovado', 'Isso é tempo composto da voz ativa.')],
   'Passiva analítica: objeto vira sujeito ("o limite do cliente"); ser no mesmo tempo do verbo original ("aprovou" → "foi") + particípio concordando ("aprovado"); agente "pela gerente".', 'Passiva analítica: ser (mesmo tempo) + particípio; sintética: verbo + se.')

partes = [F(4000) * k / 10 for k in (2, 3, 5)]; assert partes == [800, 1200, 2000]
Q(MRL, 'Divisão em partes proporcionais', 'Um prêmio de R$ 4.000,00 será dividido entre três funcionários em partes diretamente proporcionais a 2, 3 e 5. O funcionário que recebe a maior parte ganhará',
  partes[2], [(F(4000, 3), 'Dividiu igualmente.'), (F(1200), 'Essa é a parte de quem tem peso 3.'), (F(2500), 'Usou 5/8.'), (F(800), 'Essa é a menor parte.')],
  'Constante = 4.000 ÷ (2 + 3 + 5) = 400. Partes: 800, 1.200 e 2.000. Maior: R$ 2.000,00.', 'Proporcional: total ÷ soma dos pesos = constante; parte = peso × constante.', fmt=brl)
h = F(3) * F(1800, 1200) * F(4, 6); assert h == 3
Q(MRL, 'Regra de três composta', 'Quatro impressoras imprimem 1.200 extratos em 3 horas. Mantido o ritmo de cada uma, seis impressoras imprimirão 1.800 extratos em',
  h, [(F(2), 'Considerou só o aumento de impressoras.'), (F(9, 2), 'Considerou só o aumento de extratos.'), (F(27, 4), 'Tratou impressoras como diretamente proporcionais ao tempo.'), (F(3, 2), 'Inverteu também a razão dos extratos.')],
  'Mais extratos → mais tempo (direta): × 1.800/1.200. Mais impressoras → menos tempo (inversa): × 4/6. Tempo = 3 × 1,5 × 2/3 = 3 horas.', 'Composta: compare cada grandeza com a incógnita; inversa inverte a razão.', fmt=lambda v: num(v).replace(',', ',') + ' horas')
pm = math.comb(6, 3) - math.comb(4, 3); assert pm == 16
Q(MRL, 'Contagem: "pelo menos um"', 'De 6 propostas (4 de crédito e 2 de investimento), serão escolhidas 3 para análise. O número de escolhas com pelo menos uma proposta de investimento é',
  pm, [(20, 'Esse é o total, sem tirar as escolhas só de crédito.'), (4, 'Esse é o número de escolhas só de crédito.'), (12, 'Contou só "exatamente 1 de investimento".'), (120, 'Contou a ordem (arranjo).')],
  'Total: C(6, 3) = 20. Sem nenhuma de investimento (só crédito): C(4, 3) = 4. Pelo menos uma: 20 − 4 = 16.', '"Pelo menos um" = total − nenhum.', fmt=lambda v: num(v))
S = F(500) / (1 - F(1, 4) - F(2, 3) * F(3, 4)); assert S == 2000
Q(MRL, 'Frações: "do restante"', 'Uma pessoa gastou 1/4 do salário com aluguel e 2/3 do restante com contas, sobrando R$ 500,00. O salário é',
  S, [(F(500) / (1 - F(1, 4) - F(2, 3)), 'Tirou 2/3 do salário inteiro.'), (F(1500), 'Considerou R$ 500 como 1/3 do salário.'), (F(1000), 'Considerou R$ 500 como metade.'), (F(3000), 'Considerou R$ 500 como 1/6.')],
  'Aluguel 1/4 → restam 3/4. Contas: 2/3 de 3/4 = 1/2 do salário. Sobra: 3/4 − 1/2 = 1/4 = R$ 500 → salário = R$ 2.000,00.', 'Fração do restante: multiplique pela fração que sobrou.', fmt=brl)
mmc = math.lcm(12, 18); assert mmc == 36
HORA = {6: '7h06', 12: '7h12', 18: '7h18', 36: '7h36', 72: '8h12', 216: '10h36'}
Q(MRL, 'Múltiplos e divisores: leitura do comando', 'Dois ônibus passam pelo mesmo ponto: um a cada 12 minutos e outro a cada 18 minutos. Às 7h, passaram juntos. Eles voltarão a passar juntos, pela primeira vez, às',
  mmc, [(6, 'Usou o MDC (6); a pergunta é quando voltam a coincidir: MMC.'), (12, 'Só o primeiro ônibus.'), (18, 'Só o segundo ônibus.'), (72, 'Pegou o segundo encontro.'), (216, 'Multiplicou 12 × 18.')],
  '"Voltar a coincidir" = MMC(12, 18) = 36 minutos → 7h36. (O MDC, 6, responderia outra pergunta.)', 'Coincidir de novo = MMC; maior divisor comum = MDC.', fmt=lambda v: HORA[int(v)])
assert dt.date(2027, 3, 1).weekday() == 0 and dt.date(2027, 5, 15).weekday() == 5
QT(MRL, 'Orientação temporal', 'Em certo ano, o dia 1º de março caiu numa segunda-feira. Nesse ano, o dia 15 de maio caiu num(a)',
   [('sábado.', 'Certa: são 75 dias; 75 = 10 semanas + 5 dias; segunda + 5 = sábado.'),
    ('domingo.', 'Andou 6 dias: conferir a contagem (março 31, abril 30).'),
    ('sexta-feira.', 'Contou 74 dias.'),
    ('segunda-feira.', 'Só se a distância fosse múltipla de 7.'),
    ('quarta-feira.', 'Andou 2 dias.')],
   'De 1º/3 a 1º/4: 31 dias; de 1º/4 a 1º/5: 30; de 1º/5 a 15/5: 14. Total: 75 dias = 10 semanas + 5. Segunda + 5 = sábado. (Conferido no calendário de 2027.)', 'Conte mês a mês, divida por 7 e ande o resto.')

mp = F(7 * 2 + 5 * 3 + 9 * 5, 10); assert mp == F(37, 5)
Q(EST, 'Média ponderada', 'Em uma avaliação, um funcionário tirou 7 na prova escrita (peso 2), 5 na prática (peso 3) e 9 na entrevista (peso 5). Sua média ponderada é',
  mp, [(F(7), 'Fez a média simples (21 ÷ 3).'), (F(37, 2), 'Dividiu por 4.'), (F(74, 3), 'Dividiu pela quantidade de notas (3), e não pela soma dos pesos.'), (F(68, 10), 'Trocou os pesos de lugar.')],
  'Média ponderada = (7 × 2 + 5 × 3 + 9 × 5) ÷ (2 + 3 + 5) = (14 + 15 + 45) ÷ 10 = 74 ÷ 10 = 7,4.', 'Média ponderada: soma de (valor × peso) ÷ soma dos pesos.', fmt=lambda v: num(v))
assert F(12, 80) < F(4, 20)
QT(EST, 'Coeficiente de variação', 'Dois fundos têm: fundo X, retorno médio de 80 e desvio padrão de 12; fundo Y, retorno médio de 20 e desvio padrão de 4. É correto afirmar que',
   [('o fundo X é relativamente mais homogêneo, com CV de 15%, contra 20% do fundo Y.', 'Certa: 12/80 = 15%; 4/20 = 20%.'),
    ('o fundo Y é mais homogêneo, por ter menor desvio padrão.', 'Com médias diferentes, compara-se o CV, não o desvio.'),
    ('os dois têm a mesma dispersão relativa.', '15% ≠ 20%.'),
    ('o fundo X tem CV de 12%.', 'CV = 12 ÷ 80 = 15%.'),
    ('o fundo Y tem CV de 5%.', 'Inverteu a divisão (20 ÷ 4).')],
   'CV = desvio ÷ média. X: 12 ÷ 80 = 0,15. Y: 4 ÷ 20 = 0,20. X tem desvio maior, mas dispersão RELATIVA menor: é o mais homogêneo.', 'Menor CV = mais homogêneo, mesmo com desvio maior.')
pc = F(90, 150); assert pc == F(3, 5)
Q(EST, 'Probabilidade condicional', 'De 300 clientes, 150 usam Pix diariamente. Entre os que usam Pix diariamente, 90 têm até 30 anos. Sorteado um cliente que usa Pix diariamente, a probabilidade de ele ter até 30 anos é',
  pc, [(F(90, 300), 'Dividiu pelo total de clientes; a condição é usar Pix.'), (F(150, 300), 'Essa é a proporção de quem usa Pix.'), (F(40, 100), 'Calculou o complementar.'), (F(150, 90) - 1, 'Inverteu a divisão.')],
  'Condição: usa Pix diariamente → novo total = 150. Desses, 90 têm até 30 anos. P = 90/150 = 3/5 = 60%.', '"Dado que" = o grupo da condição vira o total.', fmt=lambda v: num(v * 100) + '%')
QT(EST, 'Distribuição normal', 'Os saldos de uma carteira seguem distribuição aproximadamente normal, com média de R$ 50 mil e desvio padrão de R$ 5 mil. A proporção aproximada de saldos entre R$ 40 mil e R$ 60 mil é de',
   [('95%.', 'Certa: 40 a 60 mil = média ± 2 desvios padrão ≈ 95%.'),
    ('68%.', '68% é o intervalo de ±1 desvio (45 a 55 mil).'),
    ('50%.', '50% é a metade da curva, de um lado da média.'),
    ('99,7%.', '99,7% é o intervalo de ±3 desvios (35 a 65 mil).'),
    ('100%.', 'A curva normal não tem limite fixo.')],
   'Média 50, desvio 5: 40 = 50 − 2×5 e 60 = 50 + 2×5. Regra empírica: ≈ 68% a 1σ, ≈ 95% a 2σ, ≈ 99,7% a 3σ (conferido pela função de erro: 95,45%).', 'Normal: ±1σ ≈ 68%, ±2σ ≈ 95%, ±3σ ≈ 99,7%.')

QT(BANC, 'Seguro de vida', 'Pela Lei nº 15.040/2024 (Marco Legal dos Seguros), o capital pago pela morte do segurado no seguro de vida',
   [('não é considerado herança e é impenhorável.', 'Certa: arts. 116 e 122.'),
    ('integra a herança e responde pelas dívidas do falecido.', 'Não é herança (art. 116) e é impenhorável (art. 122).'),
    ('só pode ser pago aos herdeiros legais, nunca a outro beneficiário.', 'É pago ao beneficiário indicado.'),
    ('é limitado ao valor dos bens do segurado.', 'No seguro de vida, o capital é livremente estipulado (art. 112).'),
    ('é sempre pago, inclusive no suicídio no primeiro ano de vigência.', 'Suicídio nos 2 primeiros anos: só a reserva matemática (art. 120).')],
   'Lei 15.040/2024: capital do seguro de vida livremente estipulado (art. 112); o capital por morte não é herança (art. 116) e é impenhorável (art. 122); suicídio nos 2 primeiros anos → só a reserva matemática (art. 120).', 'Seguro de vida: capital livre, não é herança, impenhorável; suicídio nos 2 primeiros anos → só reserva.')
QT(BANC, 'Portabilidade de crédito', 'Um cliente quer transferir um empréstimo pessoal para outra instituição, convertendo-o em outra modalidade de crédito. Pela Resolução CMN nº 5.057/2022,',
   [('o valor não pode superar o saldo devedor, mas o prazo pode ser maior que o remanescente, por se tratar de modalidade diferente.', 'Certa: art. 6º, caput e § 3º.'),
    ('o prazo e o valor podem ser livremente aumentados, por se tratar de crédito novo.', 'O valor continua limitado ao saldo devedor.'),
    ('a portabilidade é proibida quando muda a modalidade.', 'É admitida (art. 6º, § 3º).'),
    ('a instituição original pode recusar o pedido.', 'Ela deve garantir a portabilidade a pedido do devedor (art. 3º).'),
    ('o valor pode ser o dobro do saldo devedor.', 'O valor é limitado ao saldo devedor.')],
   'Res. 5.057: valor e prazo ≤ saldo devedor e prazo remanescente (art. 6º); exceção: portabilidade para modalidade diferente pode ter prazo maior (§ 3º), mantido o limite do valor. Prestação maior exige concordância formal do devedor (§ 1º).', 'Portabilidade: valor ≤ saldo; prazo ≤ remanescente, salvo mudança de modalidade.')
QT(BANC, 'Resolução CMN 4.966/2021', 'Sobre a Resolução CMN nº 4.966/2021, é correto afirmar:',
   [('A provisão é feita pela perda esperada, em três estágios, e o ativo com atraso superior a 90 dias é considerado problemático.', 'Certa: arts. 3º e 37.'),
    ('A provisão só é feita depois que a perda efetivamente ocorre.', 'A norma usa a perda ESPERADA.'),
    ('O ativo é problemático com atraso superior a 15 dias.', 'O marco é mais de 90 dias.'),
    ('A norma manteve em vigor a Resolução nº 2.682/1999.', 'Ela revogou a 2.682 (art. 80).'),
    ('Os ativos têm uma única categoria contábil.', 'São três: custo amortizado, VJORA e VJR (art. 4º).')],
   'Res. 4.966/2021: perda esperada em 3 estágios (art. 37); ativo problemático = atraso > 90 dias (art. 3º); três categorias (art. 4º); revogou a Res. 2.682 (art. 80, I).', 'Res. 4.966: perda esperada, 3 estágios, > 90 dias = problemático.')
QT(BANC, 'Consórcio', 'As administradoras de consórcio são fiscalizadas, nos termos da Lei nº 11.795/2008,',
   [('pelo Banco Central do Brasil.', 'Certa: art. 6º.'),
    ('pela Superintendência de Seguros Privados (Susep).', 'A Susep cuida de seguros, previdência aberta e capitalização.'),
    ('pela Comissão de Valores Mobiliários (CVM).', 'A CVM cuida do mercado de valores mobiliários.'),
    ('pela Previc.', 'A Previc cuida da previdência fechada.'),
    ('pelo Conselho Nacional de Seguros Privados (CNSP).', 'O CNSP é normativo de seguros.')],
   'Lei 11.795/2008: consórcio = autofinanciamento em grupo (art. 2º); contemplação por sorteio ou lance (art. 22); administradora fiscalizada pelo Banco Central (art. 6º), remunerada pela taxa de administração.', 'Consórcio: Banco Central fiscaliza; sem juros, com taxa de administração.')

QT(ETI, 'Controles internos', 'Segundo a Resolução CMN nº 4.968/2021, os controles internos das instituições financeiras devem ser',
   [('contínuos e efetivos, cobrindo todos os níveis de negócio e todos os riscos, e revisados periodicamente.', 'Certa: art. 4º.'),
    ('aplicados apenas às áreas comerciais, uma vez por ano.', 'Cobrem todos os níveis e todos os riscos, de forma contínua.'),
    ('definidos apenas pela auditoria externa.', 'São da própria instituição, integrados à rotina.'),
    ('voltados exclusivamente ao aumento do lucro.', 'Os objetivos são desempenho, informação e conformidade (art. 3º).'),
    ('revistos somente quando houver fraude comprovada.', 'A revisão é periódica.')],
   'Res. 4.968/2021: objetivos (art. 3º) = desempenho, informação e conformidade; características (art. 4º) = contínuos e efetivos, todos os níveis e riscos, integrados à rotina, revisados periodicamente.', 'Controles internos: desempenho, informação, conformidade; contínuos, todos os riscos, revisados.')
QT(ETI, 'Leitura do comando (conflito de interesses)', 'De acordo com o Guia de Conduta Ética do Banestes, são condutas que o profissional deve RECUSAR por conflito de interesses, EXCETO:',
   [('comunicar ao superior imediato a dúvida sobre uma possível situação de conflito.', 'Certa: essa é a conduta que o Guia MANDA ter (8.9.1); não é para recusar.'),
    ('usar a condição de empregado para obter empréstimo de um cliente.', 'Deve recusar (5.2.2).'),
    ('dar tratamento preferencial a um fornecedor sem oferecê-lo a todos em situação similar.', 'Deve recusar (5.2.2).'),
    ('prestar serviço a empresa que negocia com o Banestes.', 'Deve recusar (5.2.2).'),
    ('manter sob sua subordinação direta um parente de 2º grau.', 'Nepotismo, a recusar (5.4).')],
   'Comando com EXCETO: procure a alternativa que NÃO é conduta a recusar. Comunicar a dúvida ao superior é o que o Guia determina (8.9.1); as demais são condutas a recusar (5.2.2 e 5.4).', 'Sublinhe o comando (EXCETO, NÃO, deve recusar) antes de ler as alternativas.')

QT(INF, 'LGPD: agentes de tratamento', 'Pela LGPD (art. 5º), o encarregado é',
   [('a pessoa indicada pelo controlador e operador para atuar como canal de comunicação entre o controlador, os titulares dos dados e a autoridade nacional.', 'Certa.'),
    ('a empresa que realiza o tratamento em nome do controlador.', 'Esse é o operador.'),
    ('a pessoa natural a quem se referem os dados.', 'Esse é o titular.'),
    ('a pessoa a quem competem as decisões sobre o tratamento.', 'Esse é o controlador.'),
    ('o órgão federal que fiscaliza a lei.', 'Essa é a Agência Nacional de Proteção de Dados.')],
   'LGPD, art. 5º: titular (a quem os dados se referem), controlador (decide), operador (trata em nome do controlador), encarregado (canal de comunicação com titulares e a autoridade).', 'Titular, controlador (decide), operador (executa), encarregado (canal).')

# =====================================================================
# monta: letras equilibradas, sem 3 iguais seguidas
# =====================================================================
def escolher(q, L):
    k = 'ABCDE'.index(L)
    ab = sorted([x for x in q['pool'] if x[0] < q['certa']], key=lambda x: -x[0])
    ac = sorted([x for x in q['pool'] if x[0] > q['certa']], key=lambda x: x[0])
    if len(ab) < k or len(ac) < 4 - k: return None
    return sorted(ab[:k] + [(q['certa'], 'Certa.')] + ac[:4 - k], key=lambda x: x[0])
N = len(QS)
teto = {L: N // 5 for L in 'ABCDE'}
teto['C'] += N % 5  # a sobra vai para a letra que mais questões numéricas já fixam (C)
for tentativa in range(20000):
    rng.shuffle(QS)
    usado = Counter(); letras = []; ok = True
    for q in QS:
        opc = [L for L in 'ABCDE' if (q.get('texto') or escolher(q, L)) and usado[L] < teto[L]
               and not (len(letras) >= 2 and letras[-1] == letras[-2] == L)]
        if not opc: ok = False; break
        L = max(opc, key=lambda L: (teto[L] - usado[L]) + rng.random() * 2)
        usado[L] += 1; letras.append(L)
    if ok: break
assert ok
for q, L in zip(QS, letras):
    if q.get('num'):
        vals = escolher(q, L)
        q.update({'alternativas': {X: q['fmt'](v) + '.' for X, (v, _) in zip('ABCDE', vals)}, 'gabarito': L,
                  'comentarios': {X: (c if c != 'Certa.' else 'Certa: ' + q['resolucao']) for X, (_, c) in zip('ABCDE', vals)}})
        for k in ('num', 'certa', 'pool', 'fmt'): del q[k]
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
    assert q['comentarios'][q['gabarito']].startswith('Certa'), q['enunciado'][:60]
    assert len(set(q['alternativas'].values())) == 5, q['enunciado'][:60]
print(len(QS), Counter(g), ''.join(g))

# =====================================================================
# grava
# =====================================================================
FONTES = [
 'Lacunas da Prova modelo 2 do dono (17 erradas + 12 certas marcadas p/ revisar), lidas da nuvem em 12/12/2026, e itens do edital que nenhuma prova modelo mediu (desconto simples, média ponderada)',
 'Contas conferidas em Python (Fraction, math.comb/lcm, datetime para o calendário de 2027)',
 'Lei 15.040/2024, arts. 112, 116, 120 e 122; Lei 11.795/2008, arts. 2º, 6º e 22; Decreto 13.135/2026 (SAC), arts. 20 e 21; Lei 13.709/2018 (LGPD), art. 5º e art. 55-A (redação da Lei 15.352/2026) — planalto.gov.br',
 'Res. CMN 4.860/2020, arts. 3º e 6º; 4.966/2021, arts. 3º, 4º, 37 e 80; 4.968/2021, arts. 3º e 4º; 5.057/2022, arts. 3º e 6º — bcb.gov.br',
 'Guia de Conduta Ética do Sistema Financeiro Banestes: itens 5.2.2, 5.4 e 8.9.1',
 'Program on Negotiation, Harvard Law School: "How to Find the ZOPA in Business Negotiations" e "Translate Your BATNA to the Current Deal" (pon.harvard.edu), lidos em 12/12/2026',
 'Português: regras da norma-padrão (crase, verbos impessoais, regência, pontuação, vozes verbais)',
 'Ficou de fora: bancassurance (sem norma ou glossário oficial que desse para ler; as páginas da Susep carregam por script)',
]
def grava(arq, obj):
    with open(CONTEUDO + arq, 'w') as f: f.write(json.dumps(obj, ensure_ascii=False, indent=1) + '\n')
SLUG = {MF: 'mf', VEN: 'vendas', PORT: 'portugues', MRL: 'mrl', EST: 'estatistica', BANC: 'bancarios', ETI: 'etica', INF: 'informatica'}
NOME = {MF: 'Matemática Financeira', VEN: 'Vendas', PORT: 'Português', MRL: 'Matemática/RL', EST: 'Estatística', BANC: 'Bancários', ETI: 'Ética', INF: 'Informática'}
ITENS, tarefas = [], []
for m, notas in NOTAS.items():
    s = SLUG[m]
    grava(f'banestes-pacote2-{s}-anotacoes.json', {'materia': m, 'notas': [{'lugar': l, 'texto': t.strip()} for l, t in notas], 'fontes': FONTES})
    grava(f'banestes-pacote2-{s}-cartoes.json', {'materia': m, 'cartoes': [{'lugar': notas[0][0], 'frente': f, 'verso': v} for f, v in CARTOES[m]], 'fontes': FONTES})
    ITENS.append((f'banestes-pacote2-{s}-anotacoes-v1', 'anotacoes', f'Anotações: {NOME[m]} · lacunas da prova modelo 2', notas[0][0][1], f'banestes-pacote2-{s}-anotacoes.json'))
    ITENS.append((f'banestes-pacote2-{s}-cartoes-v1', 'cartoes', f'Flashcards: {NOME[m]} · lacunas da prova modelo 2', f'{len(CARTOES[m])} cartões. Entram no mapa do edital; o que já existir não duplica.', f'banestes-pacote2-{s}-cartoes.json'))
    tarefas.append({'id': f'p2-notas-{s}', 'tipo': 'anotacoes', 'titulo': f'Ler: {NOME[m]} ({notas[0][0][1]})', 'detalhe': 'Lacunas da modelo 2', 'pontos': 20, 'item': f'banestes-pacote2-{s}-anotacoes-v1'})
    tarefas.append({'id': f'p2-cart-{s}', 'tipo': 'cartoes', 'titulo': f'Cartões: {NOME[m]}', 'detalhe': f'{len(CARTOES[m])} cartões', 'pontos': 20, 'item': f'banestes-pacote2-{s}-cartoes-v1'})
grava('banestes-pacote2-simulado.json', {'tema': TEMA, 'banca': 'FCC', 'questoes': QS, 'fontes': FONTES})
ITENS.append(('banestes-pacote2-simulado-v1', 'simulado', TEMA, f'{len(QS)} questões FCC novas, uma para cada lacuna (erradas e marcadas) da prova modelo 2, com resolução e o porquê de cada alternativa.', 'banestes-pacote2-simulado.json'))
tarefas.append({'id': 'p2-simulado', 'tipo': 'simulado', 'titulo': f'Simulado: o pacote 2 inteiro ({len(QS)} questões)', 'detalhe': 'No fim da semana, depois das anotações e dos cartões · marque "p/ revisar" o que ainda tiver dúvida', 'pontos': 120, 'item': 'banestes-pacote2-simulado-v1', 'tema': TEMA})
tarefas.insert(0, {'id': 'p2-explicar-price', 'tipo': 'explicar', 'titulo': 'Explique com suas palavras: a Price', 'detalhe': 'Sem olhar a anotação', 'pontos': 30,
                   'topico': 'Séries de pagamentos (Price)', 'pergunta': 'Como você calcula a prestação da Tabela Price? Por que ela não é "dívida ÷ parcelas + juros"?'})
grava('banestes-missao7.json', {'de': '2026-12-13', 'ate': '2026-12-20',
      'frase': 'As 29 lacunas da prova modelo 2 (erradas e marcadas) e o que nenhuma prova mediu. Prioridade pelo peso: Matemática Financeira e Vendas primeiro (peso 2), depois Português (desempate). Uma matéria por dia; o simulado só no fim.',
      'tarefas': tarefas})
ITENS.append(('banestes-missao7-v1', 'missao', 'Missão: pacote 2 · lacunas da prova modelo 2 (13/12 a 20/12)', 'Ler, fixar e testar cada lacuna da prova modelo 2, da matéria de maior peso para a de menor.', 'banestes-missao7.json'))
cx = json.load(open(CONTEUDO + 'caixa.json'))
ids = {i['id'] for i in cx['itens']}
for iid, tipo, titulo, desc, arq in ITENS:
    if iid not in ids:
        it = {'id': iid, 'tipo': tipo, 'titulo': titulo, 'descricao': desc, 'arquivo': arq, 'data': HOJE}
        if tipo == 'anotacoes': it['versaoMinima'] = '0.1.19'
        if tipo == 'missao': it['versaoMinima'] = '0.1.27'
        cx['itens'].append(it)
with open(CONTEUDO + 'caixa.json', 'w') as f:
    f.write(json.dumps(cx, ensure_ascii=False, indent=2))
