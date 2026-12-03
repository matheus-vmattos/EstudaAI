"""Treino das lacunas (26/11): desconto racional x comercial, SAC, Price, valor
presente, dispersão, propriedades da média/desvio, lógica e MDC. Contas em
Python (fractions); erradas = os erros dele do treino de MF e de Estatística."""
import json, random, sys, itertools, math
from fractions import Fraction as F
from collections import Counter

rng = random.Random(2611)
MF, EST, MAT = 'Matemática Financeira', 'Probabilidade e Estatística', 'Matemática e Raciocínio Lógico'
QS = []

def brl(x):
    x = F(x)
    s = f'{float(x):,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
    return 'R$ ' + s
def num(x):
    x = F(x)
    if x.denominator == 1: return str(x.numerator)
    s = f'{float(x):.2f}'.replace('.', ',').rstrip('0').rstrip(',')
    return s

def Q(materia, topico, enun, certa, erradas, resol, conceito, explicar, fmt=brl):
    """certa: valor; erradas: [(valor, comentário)] (o "pool"); a posição da certa
    é escolhida depois, para equilibrar as letras, mantendo a ordem crescente"""
    extra = [(certa * F(1, 2), 'É a metade do valor certo: não sai da regra; confira a resolução.'),
             (certa * 2, 'É o dobro do valor certo: não sai da regra; confira a resolução.')]
    pool, vistos = [], {certa}
    for v, c in erradas + extra:
        if v not in vistos and v > 0: pool.append((v, c)); vistos.add(v)
    QS.append({'num': True, 'certa': certa, 'pool': pool, 'fmt': fmt, 'enunciado': enun, 'resolucao': resol,
               'ok': 'Certa: ' + resol.split(' → ')[-1] if ' → ' in resol else 'Certa.', 'topico': topico,
               'conceito': conceito, 'explicar': explicar, 'habilidade': 'aplicar regra', 'materia': materia})

def escolher(q, L):
    """4 erradas do pool, com a certa na posição L (ordem crescente); prefere as do erro dele"""
    k = 'ABCDE'.index(L)
    abaixo = [x for x in q['pool'] if x[0] < q['certa']]; acima = [x for x in q['pool'] if x[0] > q['certa']]
    if len(abaixo) < k or len(acima) < 4 - k: return None
    ab = sorted(abaixo, key=lambda x: q['pool'].index(x))[:k]; ac = sorted(acima, key=lambda x: q['pool'].index(x))[:4 - k]
    vals = sorted(ab + [(q['certa'], q['ok'])] + ac, key=lambda x: x[0])
    return vals

def QT(materia, topico, enun, alts, resol, conceito, explicar):
    """alternativas de texto: [(texto, comentário)], a primeira certa"""
    QS.append({'texto': True, 'enunciado': enun, 'alts': alts, 'resolucao': resol, 'topico': topico,
               'conceito': conceito, 'explicar': explicar, 'materia': materia})

# ---------------- DESCONTO SIMPLES ----------------
C_DESC = 'Comercial (por fora): D = N·i·n, sobre o NOMINAL; A = N − D. Racional (por dentro): A = N ÷ (1 + i·n), o desconto é calculado sobre o VALOR ATUAL; D = N − A. O comercial dá desconto maior.'
E_DESC = 'Explique a diferença entre desconto comercial (por fora) e racional (por dentro): sobre qual valor cada um calcula o desconto?'
T_DESC = 'Desconto simples: comercial x racional'
for N, i, n, pede, tipo in [(6000, F(2, 100), 5, 'atual', 'comercial'), (6600, F(2, 100), 5, 'atual', 'racional'),
                            (4800, F(3, 100), 4, 'desconto', 'racional'), (5000, F(3, 100), 4, 'desconto', 'comercial')]:
    Dc = N * i * n; Ac = N - Dc; Ar = F(N) / (1 + i * n); Dr = N - Ar
    pct = num(i * 100)
    enun = (f'Um título de valor nominal {brl(N)}, com vencimento em {n} meses, é descontado hoje com desconto {tipo} simples '
            f'({"por fora" if tipo == "comercial" else "por dentro"}) à taxa de {pct}% ao mês. O {"valor atual (o que se recebe hoje)" if pede == "atual" else "valor do desconto"} é')
    if tipo == 'comercial' and pede == 'atual':
        Q(MF, T_DESC, enun, Ac, [(Dc, 'Esse é o DESCONTO, não o valor atual.'), (N - N * i, 'Usou só 1 mês; são %d.' % n),
                                 (Ar, 'Esse é o valor atual RACIONAL (por dentro); aqui é comercial.'), (N, 'Esse é o nominal: falta descontar.')],
          f'Comercial: D = {brl(N)} × {pct}% × {n} = {brl(Dc)} → A = {brl(N)} − {brl(Dc)} = {brl(Ac)}.', C_DESC, E_DESC)
    if tipo == 'racional' and pede == 'atual':
        Q(MF, T_DESC, enun, Ar, [(N - Ar, 'Esse é o DESCONTO, não o valor atual.'), (N - N * i * n, 'Esse é o valor atual COMERCIAL (desconto sobre o nominal).'),
                                 (N - N * i, 'Usou só 1 mês; são %d.' % n), (N, 'Esse é o nominal: falta descontar.')],
          f'Racional: A = {brl(N)} ÷ (1 + {pct}% × {n}) = {brl(N)} ÷ {num(1 + i * n)} → {brl(Ar)}.', C_DESC, E_DESC)
    if tipo == 'racional' and pede == 'desconto':
        Q(MF, T_DESC, enun, Dr, [(Dc, 'Esse é o desconto COMERCIAL (sobre o nominal); o racional é menor.'), (Ar, 'Esse é o VALOR ATUAL, não o desconto.'),
                                 (N * i, 'Usou só 1 mês; são %d.' % n), (N * i * n / 2, 'Não sai da regra.')],
          f'Racional: A = {brl(N)} ÷ {num(1 + i * n)} = {brl(Ar)}; D = N − A → {brl(Dr)}.', C_DESC, E_DESC)
    if tipo == 'comercial' and pede == 'desconto':
        Q(MF, T_DESC, enun, Dc, [(Dr, 'Esse é o desconto RACIONAL; aqui é comercial (sobre o nominal).'), (Ac, 'Esse é o VALOR ATUAL, não o desconto.'),
                                 (N * i, 'Usou só 1 mês; são %d.' % n), (N * i * (n + 1), 'Contou um mês a mais.')],
          f'Comercial: D = N·i·n = {brl(N)} × {pct}% × {n} → {brl(Dc)}.', C_DESC, E_DESC)
QT(MF, T_DESC, 'Um mesmo título, no mesmo prazo e à mesma taxa simples, é descontado de duas formas: comercial (por fora) e racional (por dentro). É correto afirmar que',
   [('o desconto comercial é maior, porque incide sobre o valor nominal, que é maior que o valor atual.', 'Certa.'),
    ('o desconto racional é maior, porque incide sobre o valor atual.', 'Inverteu: o racional incide sobre o valor atual, que é MENOR, então dá desconto menor.'),
    ('os dois descontos são sempre iguais.', 'Só seriam iguais com taxa ou prazo zero.'),
    ('o valor atual comercial é maior que o racional.', 'Desconto maior → valor atual MENOR: o comercial dá o menor valor atual.'),
    ('o desconto comercial é calculado sobre o valor atual.', 'O comercial é calculado sobre o NOMINAL (por fora).')],
   'Comercial: D = N·i·n (base = nominal). Racional: D = A·i·n (base = valor atual, menor). Base maior, desconto maior: o comercial desconta mais.', C_DESC, E_DESC)

# ---------------- SAC ----------------
C_SAC = 'SAC: amortização fixa A = P ÷ n. O saldo ANTES da k-ésima parcela é P − (k − 1)·A; os juros da k-ésima são i × esse saldo; a prestação k = A + juros k. As prestações caem.'
E_SAC = 'No SAC, por que os juros de cada parcela são calculados sobre o saldo ANTES dela, e por que as prestações diminuem?'
T_SAC = 'Sistemas de amortização: SAC'
for P, n, i, k, pede in [(30000, 10, F(2, 100), 4, 'juros'), (18000, 6, F(3, 100), 3, 'prestação'), (36000, 12, F(1, 100), 5, 'saldo')]:
    A = F(P, n); antes = P - (k - 1) * A; depois = P - k * A; J = i * antes; PK = A + J; pct = num(i * 100)
    if pede == 'juros':
        Q(MF, T_SAC, f'Um financiamento de {brl(P)} será pago em {n} prestações mensais pelo SAC, à taxa de {pct}% ao mês. Os juros pagos na {k}ª prestação são',
          J, [(i * depois, 'Usou o saldo DEPOIS da parcela; os juros são sobre o saldo antes dela.'), (i * P, 'São os juros da 1ª parcela (saldo cheio).'),
              (A, 'Essa é a amortização, não os juros.'), (i * (P - (k - 2) * A), 'Usou o saldo de uma parcela antes.')],
          f'A = {brl(P)} ÷ {n} = {brl(A)}; saldo antes da {k}ª = {brl(P)} − {k - 1} × {brl(A)} = {brl(antes)} → juros = {pct}% × {brl(antes)} = {brl(J)}.', C_SAC, E_SAC)
    if pede == 'prestação':
        Q(MF, T_SAC, f'Um empréstimo de {brl(P)} será pago em {n} prestações mensais pelo SAC, à taxa de {pct}% ao mês. O valor da {k}ª prestação é',
          PK, [(A + i * depois, 'Juros sobre o saldo DEPOIS da parcela; o certo é antes.'), (A + i * P, 'Essa é a 1ª prestação (juros sobre o saldo cheio).'),
               (A, 'Só a amortização; faltaram os juros.'), (F(P, n) * (1 + i), 'Somou 1 mês de juros à amortização: não é Price nem SAC.')],
          f'A = {brl(A)}; saldo antes da {k}ª = {brl(antes)}; juros = {brl(J)} → prestação = {brl(A)} + {brl(J)} = {brl(PK)}.', C_SAC, E_SAC)
    if pede == 'saldo':
        Q(MF, T_SAC, f'Um financiamento de {brl(P)} será pago em {n} prestações mensais pelo SAC, à taxa de {pct}% ao mês. O saldo devedor logo após o pagamento da {k}ª prestação é',
          depois, [(antes, 'Esse é o saldo ANTES da parcela.'), (P - k * (A + i * P), 'Abateu as prestações inteiras; no SAC só a amortização reduz o saldo.'),
                   (P - (k + 1) * A, 'Abateu uma amortização a mais.'), (P, 'O saldo cai a cada parcela.')],
          f'Cada parcela amortiza {brl(A)}; após {k} parcelas → saldo = {brl(P)} − {k} × {brl(A)} = {brl(depois)}.', C_SAC, E_SAC)

# ---------------- PRICE ----------------
C_PRICE = 'Price: prestação fixa PMT = PV ÷ a, onde a (fator de valor atual) já embute os juros de todo o prazo. Juros da 1ª = i × PV; amortização da 1ª = PMT − juros.'
E_PRICE = 'Na Tabela Price, por que a prestação é PV ÷ a, e não PV ÷ n mais um mês de juros?'
T_PRICE = 'Sistemas de amortização: Price'
for PV, n, i, a, pede in [(12000, 4, F(3, 100), F('3.7171'), 'pmt'), (10000, 5, F(2, 100), F('4.7135'), 'amort')]:
    pmt = (F(PV) / a).limit_denominator(10 ** 6); pmt = F(round(pmt * 100), 100); J1 = i * PV; A1 = pmt - J1; pct = num(i * 100)
    if pede == 'pmt':
        Q(MF, T_PRICE, f'Um empréstimo de {brl(PV)} será pago em {n} prestações mensais iguais (Tabela Price), à taxa de {pct}% ao mês. Dado o fator de valor atual a = {num(a).replace(".", ",")} para {n} pagamentos a {pct}%, a prestação é, aproximadamente,',
          pmt, [(F(PV, n) + J1, 'Dividiu por n e somou 1 mês de juros; na Price o fator já embute os juros de todo o prazo.'), (F(PV, n), 'Dividiu por n e esqueceu os juros.'),
                (F(PV, n) * (1 + i), 'Pôs 1 mês de juros só sobre a parcela: não é assim que a Price calcula.'), (F(round(F(PV) * (1 + i) ** n / n * 100), 100), 'Levou a dívida inteira para o fim e dividiu por n: ignora que cada parcela abate o saldo.')],
          f'PMT = PV ÷ a = {brl(PV)} ÷ {num(a).replace(".", ",")} → {brl(pmt)}.', C_PRICE, E_PRICE)
    else:
        Q(MF, T_PRICE, f'Um empréstimo de {brl(PV)} será pago em {n} prestações iguais pela Tabela Price, à taxa de {pct}% ao mês, com prestação de {brl(pmt)}. A amortização contida na 1ª prestação é',
          A1, [(J1, 'Esses são os JUROS da 1ª parcela (i × PV), não a amortização.'), (F(PV, n), 'Isso seria a amortização do SAC; na Price a amortização começa menor e cresce.'),
               (pmt, 'Essa é a prestação inteira.'), (pmt - i * (PV - F(PV, n)), 'Calculou os juros sobre um saldo já reduzido; na 1ª o saldo é o PV inteiro.')],
          f'Juros da 1ª = {pct}% × {brl(PV)} = {brl(J1)} → amortização = {brl(pmt)} − {brl(J1)} = {brl(A1)}.', C_PRICE, E_PRICE)

# ---------------- VALOR PRESENTE ----------------
C_VP = 'Dinheiro em datas diferentes só se compara levado para a MESMA data. Valor presente: VP = VF ÷ (1 + i)ⁿ. Na data de hoje, escolha o menor custo (ou o maior recebimento).'
E_VP = 'O que significa dizer que R$ 1.000 hoje e R$ 1.100 daqui a um mês são "equivalentes" a 10% ao mês? Como você compara pagamentos em datas diferentes?'
T_VP = 'Valor presente e equivalência'
VF, i, n = 12100, F(10, 100), 2; vp = F(VF) / (1 + i) ** n; assert vp == 10000
Q(MF, T_VP, f'Um cliente receberá {brl(VF)} daqui a {n} meses. A juros compostos de 10% ao mês, o valor presente (hoje) dessa quantia é',
  vp, [(F(VF) * (1 - i * n), 'Descontou juros simples por fora (2 × 10% do valor futuro).'), (F(VF) / (1 + i * n), 'Usou juros simples (1 + 0,10 × 2); o enunciado pede compostos.'),
       (F(VF) / (1 + i), 'Trouxe só 1 mês; são 2.'), (F(VF), 'Esse é o valor futuro.')],
  f'VP = {brl(VF)} ÷ 1,1² = {brl(VF)} ÷ 1,21 → {brl(vp)}.', C_VP, E_VP)
# comparar propostas
a_vista, parcela = 1900, 1050; vp2 = F(parcela) + F(parcela) / F(105, 100)
QT(MF, T_VP, f'Uma loja oferece duas formas de pagamento: {brl(a_vista)} à vista ou duas parcelas de {brl(parcela)} (uma hoje e outra daqui a 1 mês). Se o dinheiro do cliente rende 5% ao mês, é correto afirmar que',
   [(f'as parcelas valem hoje cerca de {brl(vp2)}, mais que o preço à vista; o à vista é melhor.', 'Certa: VP das parcelas = 1.050 + 1.050 ÷ 1,05 = 2.050 > 1.900.'),
    (f'as parcelas são melhores, pois somam {brl(2 * parcela)} e o dinheiro rende 5%.', 'Somou valores de datas diferentes sem trazê-los para hoje; mesmo trazendo, 2.050 > 1.900.'),
    ('as duas opções são equivalentes, porque a diferença é pequena.', 'Equivalentes só se tivessem o mesmo valor na mesma data: 2.050 ≠ 1.900.'),
    ('não é possível comparar, pois os pagamentos ocorrem em datas diferentes.', 'É possível: leva-se tudo para a mesma data (hoje).'),
    ('as parcelas são melhores, pois a segunda parcela vale mais no futuro.', 'Um valor futuro vale MENOS hoje, não mais.')],
   f'Leve tudo para hoje: 1.050 + 1.050 ÷ 1,05 = 1.050 + 1.000 = 2.050. Comparado com 1.900 à vista, o à vista custa menos.', C_VP, E_VP)

# ---------------- DISPERSÃO ----------------
C_DISP = 'Variância populacional = média dos quadrados dos desvios (divide por n); amostral divide por n − 1. Desvio padrão = √variância. CV = desvio ÷ média. Amplitude = maior − menor (outra medida).'
E_DISP = 'O que o desvio padrão mede, e por que ele não é a amplitude nem a média? Quando se divide por n e quando por n − 1?'
T_DISP = 'Dispersão: variância, desvio padrão e CV'
def pop(v): m = F(sum(v), len(v)); return m, F(sum((x - m) ** 2 for x in v), len(v))
v = [12, 18, 12, 18]; m, var = pop(v); dp = F(int(math.isqrt(var.numerator)), int(math.isqrt(var.denominator))); assert dp ** 2 == var and dp == 3
Q(EST, T_DISP, 'O desvio padrão populacional dos valores 12, 18, 12 e 18 é', dp,
  [(6, '6 é a amplitude (18 − 12), outra medida.'), (9, '9 é a variância; falta a raiz.'), (15, '15 é a média.'), (F(3, 2), 'Dividiu o desvio por 2 sem motivo.')],
  'Média 15; cada valor está a 3 da média → variância = (9 + 9 + 9 + 9) ÷ 4 = 9 → desvio = √9 = 3.', C_DISP, E_DISP, fmt=num)
v = [8, 10, 14, 16]; m, var = pop(v); am = var * 4 / 3; assert var == 10
Q(EST, T_DISP, 'A variância populacional dos valores 8, 10, 14 e 16 é', var,
  [(am, 'Dividiu por n − 1 = 3: essa é a variância AMOSTRAL; a pedida é a populacional (divide por 4).'), (12, '12 é a média.'), (8, '8 é a amplitude.'),
   (40, 'É a soma dos quadrados dos desvios (40), sem dividir.')],
  'Média 12; desvios −4, −2, 2, 4; quadrados 16, 4, 4, 16 (soma 40) → variância populacional = 40 ÷ 4 = 10.', C_DISP, E_DISP, fmt=num)
Q(EST, T_DISP, 'Uma amostra de 4 clientes gastou 8, 10, 14 e 16 (em R$ mil). A variância AMOSTRAL desses gastos é', am,
  [(var, 'Dividiu por n = 4: essa é a populacional; na amostral divide por n − 1 = 3.'), (12, '12 é a média.'), (8, '8 é a amplitude.'), (40, 'É a soma dos quadrados, sem dividir.')],
  'Soma dos quadrados dos desvios = 40; amostral divide por n − 1 = 3 → 40/3 ≈ 13,33.', C_DISP, E_DISP, fmt=num)
Q(EST, T_DISP, 'Um conjunto de dados tem média 80 e desvio padrão 12. O coeficiente de variação é', F(12, 80) * 100,
  [(F(80, 12) * 100, 'Inverteu: CV = desvio ÷ média, não média ÷ desvio.'), (12, 'Esse é o próprio desvio, sem dividir pela média.'), (F(12, 80), 'Esqueceu de passar para porcentagem (0,15 = 15%).'), (68, 'Subtraiu desvio da média.')],
  'CV = desvio ÷ média = 12 ÷ 80 = 0,15 → 15%.', C_DISP, E_DISP, fmt=lambda x: num(x) + '%' if x > 1 else num(x))
QT(EST, T_DISP, 'A agência A tem saldo médio de R$ 2.000 com desvio padrão de R$ 400; a agência B, saldo médio de R$ 10.000 com desvio padrão de R$ 1.000. Em termos relativos, é correto afirmar que',
   [('A tem dispersão relativa maior (CV de 20% contra 10%).', 'Certa: CV A = 400 ÷ 2.000 = 20%; CV B = 1.000 ÷ 10.000 = 10%.'),
    ('B tem dispersão relativa maior, porque seu desvio padrão é maior.', 'Desvio maior em valor absoluto não quer dizer dispersão relativa maior; compare o CV.'),
    ('as duas têm a mesma dispersão relativa.', 'Os CVs são diferentes: 20% e 10%.'),
    ('não é possível comparar, pois as médias são diferentes.', 'É exatamente para isso que serve o CV.'),
    ('A tem dispersão relativa menor, porque seu desvio padrão é menor.', 'O desvio de A é menor, mas, relativo à média, é maior.')],
   'Para comparar dispersão de grupos com médias diferentes, use o CV (desvio ÷ média): A = 20%, B = 10%.', C_DISP, E_DISP)

# ---------------- PROPRIEDADES ----------------
C_PROP = 'Somar uma constante a todos os dados: a média soma junto; o desvio NÃO muda (a distância entre eles é a mesma). Multiplicar por k: média × k e desvio × |k|.'
E_PROP = 'O que acontece com a média e o desvio padrão quando somamos uma constante a todos os dados? E quando multiplicamos?'
T_PROP = 'Propriedades da média e do desvio'
def par(m, d): return f'{num(m)} e {num(d)}'
for m, d, op, k in [(25, 6, '*', 3), (40, 5, '+', 7), (12, 3, 'af', 2)]:
    if op == '*':
        alts = [((m * k, d * k), 'Certa.'), ((m, d * k), 'A média também fica × %d.' % k), ((m * k, d), 'O desvio também fica × %d.' % k),
                ((m * k, d * k * k), 'Multiplicou o desvio por k²: isso acontece com a VARIÂNCIA, não com o desvio.'), ((m + k, d), 'Multiplicar não é somar.')]
        enun = f'Um conjunto de dados tem média {m} e desvio padrão {d}. Se multiplicarmos todos os valores por {k}, a nova média e o novo desvio padrão serão, respectivamente,'
        res = f'Multiplicar por {k}: média {m} × {k} = {m * k}; desvio {d} × {k} = {d * k}.'
    elif op == '+':
        alts = [((m + k, d), 'Certa.'), ((m + k, d + k), 'Somar desloca tudo junto: a distância entre os dados (o desvio) não muda.'), ((m, d), 'A média sobe %d.' % k),
                ((m, d + k), 'Inverteu: a média muda, o desvio não.'), ((m * k, d), 'Somar não é multiplicar.')]
        enun = f'Um conjunto de dados tem média {m} e desvio padrão {d}. Se somarmos {k} a todos os valores, a nova média e o novo desvio padrão serão, respectivamente,'
        res = f'Somar {k}: média {m} + {k} = {m + k}; desvio continua {d}.'
    else:
        alts = [((m * k + 5, d * k), 'Certa.'), ((m * k + 5, d * k + 5), 'O +5 não mexe no desvio.'), ((m * k, d * k), 'Esqueceu o +5 na média.'),
                ((m + 5, d), 'Esqueceu o ×2.'), ((m * k + 5, d), 'O ×2 dobra o desvio.')]
        enun = f'Um conjunto de dados tem média {m} e desvio padrão {d}. Cada valor é transformado por y = 2x + 5. A nova média e o novo desvio padrão serão, respectivamente,'
        res = f'y = 2x + 5: média = 2 × {m} + 5 = {2 * m + 5}; desvio = 2 × {d} = {2 * d} (o +5 não altera a dispersão).'
    assert len({a for a, _ in alts}) == 5
    alts_s = sorted(alts, key=lambda x: (x[0][0], x[0][1]))
    gab = 'ABCDE'[[a for a, _ in alts_s].index(alts[0][0])]
    QS.append({'fixa': True, 'enunciado': enun, 'alternativas': {L: par(*a) + '.' for L, (a, _) in zip('ABCDE', alts_s)}, 'gabarito': gab, 'resolucao': res,
               'comentarios': {L: c for L, (_, c) in zip('ABCDE', alts_s)}, 'topico': T_PROP, 'conceito': C_PROP, 'explicar': E_PROP,
               'habilidade': 'aplicar regra', 'materia': EST})

# ---------------- LÓGICA (as 3 regras) ----------------
C_LOG = 'p → q ≡ ~q → ~p ≡ ~p ∨ q (a recíproca q → p e a inversa ~p → ~q NÃO equivalem). ~(p → q) ≡ p ∧ ~q. ~(p ∧ q) ≡ ~p ∨ ~q; ~(p ∨ q) ≡ ~p ∧ ~q.'
E_LOG = 'Por que "se p, então q" equivale a "se não q, então não p", mas NÃO equivale a "se q, então p"? Use um exemplo do dia a dia.'
VALS = list(itertools.product([True, False], repeat=2)); tab = lambda f: [f(p, q) for p, q in VALS]
cond = lambda p, q: (not p) or q
assert tab(lambda p, q: (not q) <= (not p) if False else (q or not p)) == tab(cond)
QT(MAT, 'Equivalências lógicas', 'Considere a regra: "Se o cliente tem conta, então ele recebe o extrato". Uma afirmação logicamente equivalente a essa regra é:',
   [('Se o cliente não recebe o extrato, então ele não tem conta.', 'Certa: contrapositiva (troca de lugar E nega as duas).'),
    ('Se o cliente recebe o extrato, então ele tem conta.', 'Recíproca (só trocou de lugar): não equivale.'),
    ('Se o cliente não tem conta, então ele não recebe o extrato.', 'Inversa (só negou): não equivale.'),
    ('O cliente tem conta e não recebe o extrato.', 'Essa é a NEGAÇÃO da regra.'),
    ('O cliente tem conta e recebe o extrato.', '"e" exige as duas; a regra também vale quando o cliente não tem conta.')],
   'Contrapositiva: troque de lugar E negue as duas partes. Teste: quem NÃO recebe o extrato não pode ter conta (senão receberia).', C_LOG, E_LOG)
assert tab(lambda p, q: p and not q) == [not x for x in tab(cond)]
QT(MAT, 'Negação de proposições', 'A negação de "Se o sistema cai, então a agência fecha" é:',
   [('O sistema cai e a agência não fecha.', 'Certa: ~(p → q) ≡ p ∧ ~q — o único caso que desmente a regra.'),
    ('Se o sistema não cai, então a agência não fecha.', 'Inversa: negar um "se… então" nunca dá outro "se… então".'),
    ('Se a agência fecha, então o sistema cai.', 'Recíproca, não negação.'),
    ('O sistema não cai e a agência fecha.', 'Esse caso não desmente a regra (ela só fala do que acontece quando o sistema cai).'),
    ('O sistema não cai ou a agência fecha.', 'Isso é EQUIVALENTE à regra, não a negação.')],
   'Para desmentir "se p, então q", basta mostrar p acontecendo SEM q: "o sistema cai e a agência não fecha".', C_LOG, E_LOG)
assert tab(lambda p, q: (not p) or (not q)) == [not x for x in tab(lambda p, q: p and q)]
QT(MAT, 'Negação de proposições', 'A negação de "O cliente pagou e recebeu o recibo" é:',
   [('O cliente não pagou ou não recebeu o recibo.', 'Certa: ~(p ∧ q) ≡ ~p ∨ ~q (troca "e" por "ou" e nega as duas).'),
    ('O cliente não pagou e não recebeu o recibo.', 'Negou as duas mas manteve o "e": De Morgan troca o conectivo.'),
    ('O cliente pagou ou recebeu o recibo.', 'Trocou o conectivo, mas não negou.'),
    ('O cliente pagou e não recebeu o recibo.', 'É só um dos casos que desmentem; a negação completa é o "ou".'),
    ('Se o cliente pagou, então recebeu o recibo.', 'Não é negação de um "e".')],
   'Para desmentir "pagou E recebeu", basta UMA parte falhar: "não pagou OU não recebeu".', C_LOG, E_LOG)

# ---------------- MDC ----------------
C_MDC = 'MDC: "dividir em partes iguais, do maior tamanho possível, sem sobra" — fatores COMUNS com o MENOR expoente. MMC: "quando voltam a coincidir" — todos os fatores com o MAIOR expoente.'
E_MDC = 'Como você decide se a questão pede MDC ou MMC? Dê um exemplo de cada.'
assert math.gcd(84, 126) == 42 and math.lcm(84, 126) == 252
Q(MAT, 'MDC', 'Uma agência tem 84 cartilhas de crédito e 126 de investimentos e quer montar o maior número possível de kits idênticos, usando todas as cartilhas, sem sobra. O número de kits será',
  42, [(14, 'É um divisor comum, mas não o MAIOR.'), (21, 'É um divisor comum, mas não o MAIOR.'), (210, 'Somou as cartilhas.'), (252, 'Esse é o MMC; para dividir em partes iguais, é o MDC.')],
  '84 = 2²·3·7; 126 = 2·3²·7 → MDC = 2·3·7 = 42 kits (cada um com 2 de crédito e 3 de investimentos).', C_MDC, E_MDC, fmt=num)
assert math.gcd(240, 180) == 60
Q(MAT, 'MDC', 'Duas peças de tecido de 240 m e 180 m serão cortadas em retalhos de mesmo comprimento, o MAIOR possível, sem sobra. O comprimento de cada retalho será',
  60, [(20, 'Divisor comum, mas não o maior.'), (30, 'Divisor comum, mas não o maior.'), (420, 'Somou as peças.'), (720, 'Esse é o MMC; dividir em partes iguais pede MDC.')],
  '240 = 2⁴·3·5; 180 = 2²·3²·5 → MDC = 2²·3·5 = 60 m.', C_MDC, E_MDC, fmt=lambda x: num(x) + ' m')

# ---------------- monta: equilibra as letras ----------------
alvo = Counter({L: len(QS) // 5 + (1 if i < len(QS) % 5 else 0) for i, L in enumerate('ABCDE')})
usado = Counter(q['gabarito'] for q in QS if q.get('fixa'))
nums = [q for q in QS if q.get('num')]; textos = [q for q in QS if q.get('texto')]
for q in sorted(nums, key=lambda q: sum(1 for L in 'ABCDE' if escolher(q, L))):  # os mais restritos primeiro
    opcoes = [L for L in 'ABCDE' if escolher(q, L)]
    L = max(opcoes, key=lambda L: (alvo[L] - usado[L], rng.random()))
    vals = escolher(q, L); usado[L] += 1
    q.update({'alternativas': {X: q['fmt'](v) + '.' for X, (v, _) in zip('ABCDE', vals)}, 'gabarito': L,
              'comentarios': {X: c for X, (_, c) in zip('ABCDE', vals)}})
    for k in ('num', 'certa', 'pool', 'fmt', 'ok'): del q[k]
for q in textos:
    L = max('ABCDE', key=lambda L: (alvo[L] - usado[L], rng.random())); usado[L] += 1
    certa, erradas = q['alts'][0], q['alts'][1:]; erradas = erradas[:]; rng.shuffle(erradas)
    pos = 'ABCDE'.index(L); seq = erradas[:pos] + [certa] + erradas[pos:]
    q.update({'alternativas': {X: a[0] for X, a in zip('ABCDE', seq)}, 'gabarito': L,
              'comentarios': {X: a[1] for X, a in zip('ABCDE', seq)}, 'habilidade': 'aplicar regra'})
    del q['alts'], q['texto']
for q in QS: q.pop('fixa', None)
# intercala os assuntos (nada de bloco)
por = {}
for q in QS: por.setdefault(q['topico'], []).append(q)
grupos = list(por.values()); [rng.shuffle(g) for g in grupos]
saida = []
while any(grupos):
    rng.shuffle(grupos)
    for g in grupos:
        if g and (not saida or saida[-1]['topico'] != g[0]['topico']): saida.append(g.pop())
    grupos = [g for g in grupos if g]
    if len(grupos) == 1: saida += grupos.pop()
g = [q['gabarito'] for q in saida]
for q in saida: assert q['comentarios'][q['gabarito']].startswith('Certa'), q['enunciado'][:50]
print(len(saida), Counter(g), Counter(q['topico'] for q in saida))
json.dump({'tema': 'Lacunas 1: desconto, SAC/Price, valor presente, dispersão, lógica e MDC', 'banca': 'FCC', 'questoes': saida,
           'fontes': ['Contas conferidas em Python (fractions, math): desconto comercial D = N·i·n e racional A = N/(1 + i·n); SAC e Price pelas fórmulas; variância populacional (÷ n) e amostral (÷ n − 1); lógica por tabela-verdade',
                      'Erradas montadas a partir dos erros do Matheus nos treinos de Matemática Financeira e de Estatística (26/11)']},
          open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
