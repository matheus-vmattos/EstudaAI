"""Treino de juros simples (15/12): 50 questões no estilo FCC, pedido do dono
("50 questões de juros simples para treinamento, sem tempo para conclusão").
Questões novas, no formato que a FCC usa (ano comercial de 360 dias, prazo em
dias, capital a partir do montante, taxa anual com prazo em meses, capital que
dobra, duas aplicações). Toda conta em Fraction; cada alternativa errada é um
engano real (montante × juros, unidade não convertida, 365 × 360, composto).
Rodar desta pasta."""
import json, random, itertools
from fractions import Fraction as F
from collections import Counter
from caminhos import CONTEUDO

rng = random.Random(1512)
HOJE = '2026-12-15'
MF = 'Matemática Financeira'
TEMA = 'Treino: juros simples (50 questões)'

def num(x):
    x = F(x)
    if x.denominator == 1: return f'{x.numerator:,}'.replace(',', '.')
    return f'{float(x):,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.').rstrip('0').rstrip(',')
def dec(x):
    """valor exato para os passos da resolução: decimal se terminar em até 6 casas, senão fração"""
    x = F(x)
    for casas in range(7):
        if (x * 10 ** casas).denominator == 1:
            t = f'{float(x):,.{casas}f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
            return t
    return f'{x.numerator}/{x.denominator}'
def brl(x): return 'R$ ' + f'{float(F(x)):,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
def pct(x): return num(F(x) * 100) + '%'
def meses(x): return num(x) + (' mês' if F(x) == 1 else ' meses')
def dias(x): return num(x) + ' dias'

QS, vistos = [], set()
def Q(topico, enun, certa, erradas, resol, conceito, fmt):
    assert enun not in vistos, enun; vistos.add(enun)
    vis, pool = {F(certa)}, []
    for v, c in erradas:
        v = F(v)
        if v > 0 and v not in vis: pool.append((v, c)); vis.add(v)
    assert len(pool) >= 4, (enun, pool)
    QS.append({'certa': F(certa), 'pool': pool, 'fmt': fmt, 'enunciado': enun, 'resolucao': resol, 'topico': topico, 'conceito': conceito})

C_J = 'Juros simples: J = C · i · n (taxa e prazo na MESMA unidade); montante M = C + J = C · (1 + i · n).'
QUEM = ['Um cliente', 'Uma empresa', 'Um investidor', 'Uma cooperativa', 'Um comerciante', 'Uma pessoa']
def quem(): return rng.choice(QUEM)

# ---------- A) juros (5)
for C, i, n in [(8000, 2, 5), (12500, 1.5, 8), (6400, 2.5, 6), (15000, 1.2, 10), (9600, 3, 4)]:
    C, i = F(C), F(i).limit_denominator(1000) / 100; J = C * i * n
    Q('Juros simples: calcular os juros', f'{quem()} aplicou {brl(C)} a juros simples de {pct(i)} ao mês, durante {meses(n)}. Os juros obtidos foram de',
      J, [(C * i, 'Calculou os juros de um mês só.'), (C * i * (n - 1), f'Contou {n - 1} meses.'), (C * i * n / 2, 'Usou metade do prazo.'),
          (C + J, 'Esse é o MONTANTE (capital + juros), não os juros.'), (C * ((1 + i) ** n - 1), 'Usou juros compostos.'), (C * i * (n + 1), f'Contou {n + 1} meses.'), (C * i * (n - 2), f'Contou {n - 2} meses.'), (C * i * (n + 2), f'Contou {n + 2} meses.')],
      f'J = C · i · n = {brl(C)} × {pct(i)} × {n} = {brl(J)}.', C_J, brl)
# ---------- B) montante (5)
for C, i, n in [(5000, 2, 7), (20000, 0.8, 15), (7200, 2.5, 4), (3600, 4, 5), (11000, 1.5, 12)]:
    C, i = F(C), F(i).limit_denominator(1000) / 100; J = C * i * n; M = C + J
    Q('Juros simples: montante', f'Um capital de {brl(C)} foi aplicado a juros simples de {pct(i)} ao mês. Após {meses(n)}, o montante será de',
      M, [(J, 'Esse é só o valor dos juros.'), (C + C * i, 'Somou os juros de um mês só.'), (C + C * i * (n - 1), f'Contou {n - 1} meses.'),
          (C * (1 + i) ** n, 'Usou juros compostos.'), (C + 2 * J, 'Dobrou os juros.'), (C + C * i * (n + 1), f'Contou {n + 1} meses.'), (C + C * i * (n - 2), f'Contou {n - 2} meses.'), (C + C * i * (n + 2), f'Contou {n + 2} meses.')],
      f'J = {brl(C)} × {pct(i)} × {n} = {brl(J)}; M = C + J = {brl(M)}.', C_J, brl)
# ---------- C) taxa (5)
for C, J, n in [(4000, 480, 6), (10000, 1800, 9), (2500, 300, 8), (16000, 2880, 12), (7500, 1350, 6)]:
    C, J = F(C), F(J); i = J / (C * n)
    Q('Juros simples: achar a taxa', f'Um capital de {brl(C)}, aplicado a juros simples durante {meses(n)}, rendeu {brl(J)} de juros. A taxa mensal da aplicação foi de',
      i, [(J / C, 'Essa é a taxa do período inteiro, não a mensal.'), (J / (C * n) * 12, 'Converteu para ao ano.'), (J / (C * (n + 1)), f'Dividiu por {n + 1} meses.'),
          (J / ((C + J) * n), 'Dividiu pelo montante em vez do capital.'), (J / (C * (n - 1)), f'Dividiu por {n - 1} meses.'), (J / (C * (n + 2)), f'Dividiu por {n + 2} meses.'), (J / (C * (n - 2)), f'Dividiu por {n - 2} meses.'), (J / (C * n * 2), 'Dividiu o resultado por 2.')],
      f'i = J ÷ (C · n) = {brl(J)} ÷ ({brl(C)} × {n}) = {pct(i)} ao mês.', C_J, pct)
# ---------- D) prazo (5)
for C, i, J in [(6000, 2, 1080), (12000, 1.5, 1440), (5000, 2.5, 1000), (8000, 0.5, 480), (9000, 4, 2160)]:
    C, J = F(C), F(J); i = F(i).limit_denominator(1000) / 100; n = J / (C * i)
    Q('Juros simples: achar o prazo', f'Em quanto tempo um capital de {brl(C)}, aplicado a juros simples de {pct(i)} ao mês, rende {brl(J)} de juros?',
      n, [(n - 1, 'Contou um mês a menos.'), (n + 1, 'Contou um mês a mais.'), (n * 2, 'Usou metade da taxa.'), (n / 2, 'Usou o dobro da taxa.'),
          (n - 2, 'Contou dois meses a menos.'), (n + 2, 'Contou dois meses a mais.'), (n - 3, 'Contou três meses a menos.'), (n + 3, 'Contou três meses a mais.')],
      f'n = J ÷ (C · i) = {brl(J)} ÷ ({brl(C)} × {pct(i)}) = {brl(J)} ÷ {brl(C * i)} = {meses(n)}.', C_J, meses)
# ---------- E) capital a partir do montante (5)
for M, i, n in [(13200, 2, 5), (8960, 1.5, 8), (23400, 3, 10), (5750, 2.5, 6), (17700, 1.2, 15)]:
    M = F(M); i = F(i).limit_denominator(1000) / 100; C = M / (1 + i * n)
    assert C.denominator == 1, (M, i, n, C)
    Q('Juros simples: capital a partir do montante', f'{quem()} resgatou {brl(M)} de uma aplicação a juros simples de {pct(i)} ao mês, feita {meses(n)} antes. O capital aplicado foi de',
      C, [(M - M * i * n, 'Calculou os juros sobre o MONTANTE e subtraiu (só se faz isso com desconto comercial).'), (M / (1 + i) ** n, 'Usou juros compostos.'),
          (M * i * n, 'Esse é um valor de juros calculado sobre o montante.'), (M - C * i, 'Tirou os juros de um mês só.'), (M / (1 + i * (n - 1)), f'Usou {n - 1} meses.'),
          (M, 'Esse é o montante.'), (M / (1 + i * (n + 1)), f'Usou {n + 1} meses.'), (M / (1 + i * (n - 2)), f'Usou {n - 2} meses.')],
      f'M = C · (1 + i · n) → C = M ÷ (1 + i · n) = {brl(M)} ÷ (1 + {pct(i)} × {n}) = {brl(M)} ÷ {dec(1 + i * n)} = {brl(C)}.',
      'Capital a partir do montante: C = M ÷ (1 + i · n). Não calcule juros sobre o montante.', brl)
# ---------- F) taxa anual, prazo em meses (4)
for C, ia, n in [(18000, 24, 5), (7500, 18, 8), (24000, 15, 4), (10000, 36, 7)]:
    C = F(C); ia = F(ia, 100); J = C * ia * F(n, 12)
    Q('Juros simples: taxa anual e prazo em meses', f'Um capital de {brl(C)} foi aplicado a juros simples de {pct(ia)} ao ano, durante {meses(n)}. Os juros obtidos foram de',
      J, [(C * ia * n, 'Não converteu: usou taxa ANUAL com prazo em MESES.'), (C * ia, 'Calculou os juros de um ano inteiro.'), (C * ia / 12, 'Calculou os juros de um mês só.'),
          (C * ia * F(n, 12) + C, 'Esse é o montante.'), (C * ia * F(n - 1, 12), f'Contou {n - 1} meses.'), (C * ia * F(n + 1, 12), f'Contou {n + 1} meses.'), (C * ia * F(n - 2, 12), f'Contou {n - 2} meses.'), (C * ia * F(n, 24), 'Dividiu a taxa anual por 24.')],
      f'Converta: {pct(ia)} ao ano ÷ 12 = {pct(ia / 12)} ao mês. J = {brl(C)} × {pct(ia / 12)} × {n} = {brl(J)}.', 'Taxa e prazo na mesma unidade: taxa anual ÷ 12 = taxa mensal (juros simples).', brl)
# ---------- G) prazo em dias, ano comercial (4)
for C, im, d in [(9000, 3, 40), (12000, 2.4, 75), (4500, 1.8, 50), (30000, 1.5, 96)]:
    C = F(C); im = F(im).limit_denominator(100) / 100; J = C * im * F(d, 30)
    Q('Juros simples: prazo em dias (ano comercial)', f'Um título de {brl(C)} rendeu juros simples à taxa de {pct(im)} ao mês, por {dias(d)}. Considerando o mês comercial de 30 dias, os juros foram de',
      J, [(C * im * d, 'Usou a taxa MENSAL com o prazo em DIAS, sem converter.'), (C * im, 'Calculou um mês só.'), (C * im * F(d, 365) * 12, 'Usou ano civil de 365 dias.'),
          (C * im * F(d, 31), 'Usou mês de 31 dias.'), (C + C * im * F(d, 30), 'Esse é o montante.'), (C * im * F(d, 30) * 2, 'Dobrou o prazo.'), (C * im * F(d - 10, 30), 'Contou 10 dias a menos.'), (C * im * F(d + 10, 30), 'Contou 10 dias a mais.'), (C * im * F(d, 60), 'Dividiu os dias por 60.')],
      f'Prazo em meses comerciais: {d}/30 de mês. J = {brl(C)} × {pct(im)} × {d}/30 = {brl(C * im)} × {d} ÷ 30 = {brl(J)}.', 'Ano comercial = 360 dias; mês comercial = 30 dias. Converta o prazo para a unidade da taxa.', brl)
# ---------- H) juro comercial × exato (3)
for C, ia, d in [(36500, 12, 60), (73000, 18, 90), (18250, 24, 30)]:
    C = F(C); ia = F(ia, 100); Jc = C * ia * F(d, 360); Je = C * ia * F(d, 365)
    Q('Juros simples: comercial × exato', f'Um capital de {brl(C)} foi aplicado a juros simples de {pct(ia)} ao ano, por {dias(d)}. Os juros COMERCIAIS (ano de 360 dias) foram de',
      Jc, [(Je, 'Esses são os juros EXATOS (ano de 365 dias).'), (C * ia, 'Juros de um ano inteiro.'), (C * ia * F(d, 30), 'Dividiu os dias por 30 e usou a taxa anual.'),
           (Jc / 2, 'Usou metade do prazo.'), (C + Jc, 'Esse é o montante.'), (C * ia * F(d - 30, 360), 'Contou 30 dias a menos.'), (C * ia * F(d + 30, 360), 'Contou 30 dias a mais.'), (Je / 2, 'Juros exatos de metade do prazo.')],
      f'Comercial: J = {brl(C)} × {pct(ia)} × {d}/360 = {brl(Jc)}. (Exato, com 365 dias, daria {brl(Je)}: o comercial é sempre maior.)', 'Juro comercial: ano de 360 dias; juro exato: ano civil de 365. O comercial dá juros maiores.', brl)
# ---------- I) capital que dobra/triplica (4)
for i, vezes in [(F(25, 1000), 2), (F(4, 100), 3), (F(5, 100), 2), (F(2, 100), 3)]:
    n = (vezes - 1) / i
    pal = {2: 'dobre', 3: 'triplique'}[vezes]
    inf = {2: 'dobrar', 3: 'triplicar'}[vezes]
    jur = {2: 'C', 3: '2C'}[vezes]
    Q('Juros simples: capital que dobra ou triplica', f'A juros simples de {pct(i)} ao mês, o tempo necessário para que um capital {pal} de valor é de',
      n, [(vezes / i, f'Tratou {vezes}C como juros; para {inf}, os juros são {jur}.'), (n / 2, 'Usou o dobro da taxa.'), (n / 12, 'Dividiu por 12, como se a taxa fosse anual.'),
          ((vezes + 1) / i, f'Esse é o prazo para multiplicar o capital por {vezes + 2}.'), (n * 2, 'Usou metade da taxa.'), (n / 3, 'Usou o triplo da taxa.'), (n * 3, 'Usou um terço da taxa.')],
      f'Para {inf}, o montante é {vezes}C, então os juros são {jur}: {jur} = C · {pct(i)} · n → n = {vezes - 1} ÷ {dec(i)} = {meses(n)}.',
      'Dobrar: juros = C (i · n = 1). Triplicar: juros = 2C (i · n = 2).', meses)
# ---------- J) duas aplicações (3)
for tot, i1, i2, n, Jtot in [(20000, F(2, 100), F(3, 100), 5, 2400), (50000, F(1, 100), F(15, 1000), 6, 3600), (30000, F(2, 100), F(4, 100), 4, 4000)]:
    tot = F(tot); Jtot = F(Jtot)
    x = (Jtot - tot * i2 * n) / ((i1 - i2) * n)
    assert x.denominator == 1 and 0 < x < tot, x
    Q('Juros simples: duas aplicações', f'Um capital de {brl(tot)} foi dividido em duas partes: uma aplicada a juros simples de {pct(i1)} ao mês e a outra a {pct(i2)} ao mês, ambas por {meses(n)}. Os juros totais foram de {brl(Jtot)}. A parte aplicada a {pct(i1)} ao mês foi de',
      x, [(tot - x, f'Essa é a parte aplicada a {pct(i2)}.'), (tot / 2, 'Supôs partes iguais.'), (x - (tot - x) / 10, 'Errou a conta ao isolar x.'), (Jtot / (i1 * n), 'Atribuiu todos os juros à primeira taxa.'), (Jtot / (i2 * n), 'Atribuiu todos os juros à segunda taxa.'), (Jtot / ((i1 + i2) / 2 * n), 'Usou a média das duas taxas para o capital inteiro.')],
      f'Seja x a parte a {pct(i1)}: x · {pct(i1)} · {n} + ({brl(tot)} − x) · {pct(i2)} · {n} = {brl(Jtot)}. Resolvendo: x = {brl(x)} (a outra parte é {brl(tot - x)}).',
      'Duas aplicações: chame uma parte de x, a outra de (total − x), e some os juros das duas.', brl)
# ---------- K) taxas proporcionais (3)
for im, per, k in [(F(15, 1000), 'ao ano', 12), (F(25, 1000), 'ao trimestre', 3), (F(18, 1000), 'ao semestre', 6)]:
    t = im * k
    Q('Juros simples: taxas proporcionais', f'No regime de juros simples, a taxa {per} proporcional a {pct(im)} ao mês é',
      t, [(im, 'Essa é a própria taxa mensal.'), ((1 + im) ** k - 1, 'Calculou a taxa equivalente composta.'), (t / 2, 'Multiplicou pela metade dos meses.'), (t * 2, 'Multiplicou pelo dobro dos meses.'), (im * (k - 1), f'Multiplicou por {k - 1}.'), (im * (k + 1), f'Multiplicou por {k + 1}.'), (t / 3, 'Dividiu por 3 o resultado.')],
      f'Taxas proporcionais (juros simples): multiplique pela quantidade de meses do período. {pct(im)} × {k} = {pct(t)} {per}.', 'Juros simples: taxa proporcional = taxa × número de períodos (sem potência).', pct)
# ---------- L) prazo em meses e dias (2)
for C, im, m, d in [(15000, F(2, 100), 2, 12), (8000, F(3, 100), 1, 20)]:
    C = F(C); n = m + F(d, 30); J = C * im * n
    Q('Juros simples: prazo em meses e dias', f'Um capital de {brl(C)} foi aplicado a juros simples de {pct(im)} ao mês, durante {m} {"mês" if m == 1 else "meses"} e {d} dias (mês comercial). Os juros obtidos foram de',
      J, [(C * im * m, 'Ignorou os dias.'), (C * im * (m + 1), 'Arredondou para meses inteiros.'), (C * im * (m + F(d, 100)), f'Tratou {d} dias como 0,{d} mês.'), (C + J, 'Esse é o montante.'), (C * im * (m + F(d, 365)), 'Converteu os dias com 365.'), (C * im * (m + F(d, 30) + 1), 'Somou um mês a mais.'), (C * im * (m + F(d, 60)), 'Dividiu os dias por 60.')],
      f'Prazo: {m} + {d}/30 = {n.numerator}/{n.denominator} de mês. J = {brl(C)} × {pct(im)} × {n.numerator}/{n.denominator} = {brl(C * im)} × {n.numerator} ÷ {n.denominator} = {brl(J)}.', 'Meses e dias: converta os dias em fração de mês (÷ 30) antes de multiplicar.', brl)
# ---------- M) dois montantes (2)
for C, i, n1, n2 in [(F(5000), F(2, 100), 3, 8), (F(12000), F(15, 1000), 4, 10)]:
    M1, M2 = C * (1 + i * n1), C * (1 + i * n2)
    assert (M1 * n2 - M2 * n1) / (n2 - n1) == C
    Q('Juros simples: dois montantes', f'Um capital, aplicado a juros simples, gerou o montante de {brl(M1)} em {n1} meses e de {brl(M2)} em {n2} meses. O capital aplicado foi de',
      C, [(M1, f'Esse é o montante de {n1} meses.'), (M2 - M1, f'Essa é a diferença de juros entre os meses {n1} e {n2}.'), (M1 - (M2 - M1) / (n2 - n1), 'Tirou os juros de um mês só do primeiro montante.'),
          (M1 - (M2 - M1), 'Tirou do primeiro montante os juros de todo o intervalo.'), ((M1 + M2) / 2, 'Fez a média dos montantes.'), (C - (M2 - M1) / (n2 - n1), 'Tirou mais um mês de juros do capital.'), (C - 2 * (M2 - M1) / (n2 - n1), 'Tirou dois meses de juros a mais.')],
      f'Juros por mês = ({brl(M2)} − {brl(M1)}) ÷ ({n2} − {n1}) = {brl((M2 - M1) / (n2 - n1))}. Em {n1} meses: {brl((M2 - M1) / (n2 - n1) * n1)}. Capital = {brl(M1)} − {brl((M2 - M1) / (n2 - n1) * n1)} = {brl(C)}.',
      'Juros simples crescem em linha reta: a diferença entre dois montantes ÷ a diferença de prazo = juros de um mês.', brl)

assert len(QS) == 50, len(QS)

# ---------- monta: letras perto de 10 cada, sem 3 iguais seguidas
def escolher(q, L):
    k = 'ABCDE'.index(L)
    ab = sorted([x for x in q['pool'] if x[0] < q['certa']], key=lambda x: -x[0])
    ac = sorted([x for x in q['pool'] if x[0] > q['certa']], key=lambda x: x[0])
    if len(ab) < k or len(ac) < 4 - k: return None
    return sorted(ab[:k] + [(q['certa'], 'Certa.')] + ac[:4 - k], key=lambda x: x[0])
for t in range(20000):
    rng.shuffle(QS)
    usado = Counter(); letras = []; ok = True
    for q in QS:
        opc = [L for L in 'ABCDE' if escolher(q, L) and usado[L] < 12 and not (len(letras) >= 2 and letras[-1] == letras[-2] == L)]
        if not opc: ok = False; break
        L = max(opc, key=lambda L: (12 - usado[L]) + rng.random() * 2)
        usado[L] += 1; letras.append(L)
    if ok and min(usado.values()) >= 8: break
assert ok and min(usado.values()) >= 8, usado
for q, L in zip(QS, letras):
    vals = escolher(q, L)
    q.update({'alternativas': {X: q['fmt'](v) + '.' for X, (v, _) in zip('ABCDE', vals)}, 'gabarito': L,
              'comentarios': {X: (c if c != 'Certa.' else 'Certa: ' + q['resolucao']) for X, (_, c) in zip('ABCDE', vals)},
              'materia': MF, 'habilidade': 'calcular',
              'videoaula': {'busca': 'juros simples questões FCC concurso', 'canais': []}})
    for k in ('certa', 'pool', 'fmt'): del q[k]
g = [q['gabarito'] for q in QS]
assert max(len(list(x)) for _, x in itertools.groupby(g)) <= 2
for q in QS: assert len(set(q['alternativas'].values())) == 5, q['enunciado']
print(len(QS), Counter(g), ''.join(g))

ARQ = 'banestes-juros-simples-50.json'
with open(CONTEUDO + ARQ, 'w') as f:
    f.write(json.dumps({'tema': TEMA, 'banca': 'FCC', 'materia': MF, 'questoes': QS,
        'fontes': ['Estilo das questões de juros simples da FCC (ano comercial de 360 dias, prazo em dias, capital a partir do montante) observado em listas públicas de questões (estudegratis.com.br, banca FCC); as 50 questões são novas',
                   'Contas conferidas em Python com frações exatas (fractions.Fraction); cada alternativa errada corresponde a um engano de cálculo descrito no comentário']},
        ensure_ascii=False, indent=1) + '\n')
cx = json.load(open(CONTEUDO + 'caixa.json'))
iid = 'banestes-juros-simples-50-v1'
if iid not in {i['id'] for i in cx['itens']}:
    cx['itens'].append({'id': iid, 'tipo': 'simulado', 'titulo': TEMA,
        'descricao': '50 questões novas no estilo FCC: juros, montante, taxa, prazo, capital, ano comercial (360) × exato (365), prazo em dias, capital que dobra, duas aplicações. Cada alternativa errada mostra o engano que leva a ela.',
        'arquivo': ARQ, 'data': HOJE})
with open(CONTEUDO + 'caixa.json', 'w') as f:
    f.write(json.dumps(cx, ensure_ascii=False, indent=2))
