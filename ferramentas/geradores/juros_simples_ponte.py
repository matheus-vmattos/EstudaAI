"""Ponte de juros simples (15/12): 10 questões entre o treino de 50 e o nível FCC.
A ordem é a escada: a 1ª tem uma etapa e cada uma soma uma ideia à anterior,
atacando as lacunas do treino (taxa anual × prazo em meses, dobra/triplica,
dois montantes, duas aplicações). A ordem não é embaralhada; só as letras do
gabarito são escolhidas (2 por letra). Contas em Fraction. Rodar desta pasta."""
import json, random, itertools
from fractions import Fraction as F
from collections import Counter
from caminhos import CONTEUDO

rng = random.Random(1516)
HOJE = '2026-12-15'
MF = 'Matemática Financeira'
TEMA = 'Ponte para o nível FCC: juros simples (10 questões)'

def dec(x):
    x = F(x)
    for casas in range(7):
        if (x * 10 ** casas).denominator == 1:
            return f'{float(x):,.{casas}f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
    return f'{x.numerator}/{x.denominator}'
def brl(x): return 'R$ ' + f'{float(F(x)):,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
def pct(x):
    v = F(x) * 100
    return (dec(v) if (v * 100).denominator == 1 else f'{float(v):.2f}'.replace('.', ',')) + '%'
def meses(x): return dec(x) + (' mês' if F(x) == 1 else ' meses')

QS = []
def Q(topico, enun, certa, erradas, resol, conceito, fmt=brl):
    vis, pool = {F(certa)}, []
    for v, c in erradas:
        v = F(v)
        if v > 0 and v not in vis: pool.append((v, c)); vis.add(v)
    assert len(pool) >= 4, (enun[:60], pool)
    QS.append({'certa': F(certa), 'pool': pool, 'fmt': fmt, 'enunciado': enun, 'resolucao': resol, 'topico': topico, 'conceito': conceito})

# 1) uma etapa: taxa anual com prazo em meses
C, ia, n = F(5000), F(18, 100), 4; J = C * ia * F(n, 12); assert J == 300
Q('Taxa anual, prazo em meses', f'Um capital de {brl(C)} foi aplicado a juros simples de 18% ao ano, durante {n} meses. Os juros obtidos foram de',
  J, [(C * ia * n, 'Não converteu: usou 18% ao ANO com 4 MESES.'), (C * ia, 'Calculou os juros de um ano inteiro.'), (C + J, 'Esse é o montante; a pergunta é os juros.'),
      (C * F(18, 1000) * n, 'Converteu errado: 18% ao ano é 1,5% ao mês, não 1,8%.'), (C * ia / n, 'Dividiu a taxa anual pelo prazo, em vez de converter para meses.')],
  f'18% ao ano ÷ 12 = 1,5% ao mês. J = {brl(C)} × 0,015 × {n} = {brl(J)}.',
  'Antes de qualquer conta, ponha taxa e prazo na mesma unidade.')
# 2) duas etapas: do montante para o capital
M, i, n = F(6360), F(2, 100), 3; C = M / (1 + i * n); assert C == 6000
Q('Do montante ao capital', f'Um capital aplicado a juros simples de 2% ao mês, durante {n} meses, gerou o montante de {brl(M)}. O capital aplicado foi de',
  C, [(M - M * i * n, 'Calculou 6% do MONTANTE e subtraiu; os juros são 6% do capital.'), (M / (1 + i), 'Usou só 1 mês.'), (M * i * n, 'Calculou 6% do montante; isso não é nada da questão.'),
      (M * (1 + i * n), 'Aplicou os juros sobre o montante, em vez de voltar.'), (M, 'Esse é o próprio montante.')],
  f'M = C(1 + i·n) → {brl(M)} = C × (1 + 0,02 × 3) = 1,06C → C = {brl(M)} ÷ 1,06 = {brl(C)}.',
  'Voltar do montante: divida por (1 + i·n). Nunca tire a taxa do montante.')
# 3) triplicar com taxa anual, resposta em meses
ia = F(30, 100); n = 2 / ia * 12; assert n == 80
Q('Capital que triplica', 'A juros simples de 30% ao ano, um capital triplica de valor em',
  n, [(1 / ia * 12, 'Esse é o prazo para DOBRAR (juros = C).'), (3 / ia * 12, 'Tratou 3C como juros; para triplicar, os juros são 2C.'), (F(79), 'Leu 6,67 anos como 6 anos e 7 meses; 0,67 ano são 8 meses.'),
      (F(72), 'Ficou só com a parte inteira (6 anos).')],
  'Triplicar: M = 3C → juros = 2C. 30% ao ano = 2,5% ao mês. 2C = C × 0,025 × n → n = 2 ÷ 0,025 = 80 meses (6 anos e 8 meses).',
  'Multiplicar o capital por k: juros = (k − 1)·C → n = (k − 1) ÷ i. Converta a taxa para meses e evite a fração de ano.', meses)
# 4) dois montantes -> capital
M1, M2, n1, n2 = F(11200), F(11800), 4, 6; Jm = (M2 - M1) / (n2 - n1); C = M1 - n1 * Jm; assert C == 10000
Q('Montantes em duas datas', f'Um capital aplicado a juros simples, sempre à mesma taxa, gera o montante de {brl(M1)} em {n1} meses e de {brl(M2)} em {n2} meses. O capital aplicado foi de',
  C, [(M1 - (M2 - M1) * n1, 'Usou a diferença inteira dos montantes como juros de 1 mês; ela vale 2 meses.'), (M1 - Jm * n2, 'Tirou do 1º montante os juros do 2º prazo.'), (M1 - Jm, 'Tirou só 1 mês de juros.'), (M2 - Jm * n1, 'Tirou do 2º montante os juros do 1º prazo.')],
  f'Entre o 4º e o 6º mês o montante cresceu {brl(M2 - M1)}: são 2 meses, então os juros de 1 mês = {brl(Jm)}. Capital = {brl(M1)} − 4 × {brl(Jm)} = {brl(C)} (taxa: {brl(Jm)} ÷ {brl(C)} = {pct(Jm / C)} ao mês).',
  'Dois montantes: a diferença ÷ a diferença de prazos = juros de 1 mês (C·i). Depois, tire os juros do prazo de qualquer um dos montantes.')
# 5) entrada reduz a base
P, E, X, n = F(1500), F(300), F(1272), 2; i = (X / (P - E) - 1) / n; assert i == F(3, 100)
Q('Venda a prazo com entrada', f'Um produto custa {brl(P)} à vista. A prazo, paga-se {brl(E)} de entrada e mais {brl(X)} após {n} meses. A taxa mensal de juros simples cobrada é de',
  i, [((X + E - P) / P / n, 'Calculou os juros sobre o preço à vista inteiro; a entrada reduz o financiado.'), ((X / (P - E) - 1), 'Não dividiu pelos 2 meses.'), ((X + E - P) / P, 'Usou o preço à vista e não dividiu pelos 2 meses.'),
      ((X - (P - E)) / E / n, 'Dividiu os juros pela entrada.')],
  f'Financiado = {brl(P)} − {brl(E)} = {brl(P - E)}. Juros = {brl(X)} − {brl(P - E)} = {brl(X - P + E)}. i = {brl(X - P + E)} ÷ ({brl(P - E)} × 2) = {pct(i)} ao mês.',
  'Venda com entrada: financiado = à vista − entrada; os juros são o que se paga a mais sobre ele.', pct)
# 6) capital dividido em duas taxas
C = F(12000); Jt = C * F(6, 10) * F(2, 100) * 5 + C * F(4, 10) * F(3, 100) * 5; assert Jt == 1440
Q('Capital dividido em duas taxas', f'Um capital foi dividido em duas partes: 60% foram aplicados a juros simples de 2% ao mês e o restante a 3% ao mês, ambos por 5 meses. Se os juros totais foram de {brl(Jt)}, o capital era de',
  C, [(Jt / (F(25, 1000) * 5), 'Fez a média simples das taxas (2,5%), sem pesar as partes.'), (Jt / (F(2, 100) * 5), 'Aplicou 2% ao capital inteiro.'), (Jt / (F(3, 100) * 5), 'Aplicou 3% ao capital inteiro.'),
      (Jt / (F(4, 10) * F(2, 100) * 5 + F(6, 10) * F(3, 100) * 5), 'Trocou as partes (40% a 2% e 60% a 3%).'), (Jt / (F(6, 10) * F(2, 100) + F(4, 10) * F(3, 100)), 'Esqueceu de multiplicar pelos 5 meses.')],
  f'Juros = 0,6C × 0,02 × 5 + 0,4C × 0,03 × 5 = 0,06C + 0,06C = 0,12C = {brl(Jt)} → C = {brl(C)}.',
  'Capital em partes: cada parte rende com a sua taxa; some os juros e resolva para C.')
# 7) capital e o dobro
C, i = F(7500), F(2, 100); Jt = C * i * 6 + 2 * C * i * 4; assert Jt == 2100
Q('Capital e o seu dobro', f'Um capital C foi aplicado a juros simples de 2% ao mês por 6 meses, e outro capital, igual a 2C, à mesma taxa por 4 meses. Se a soma dos juros foi de {brl(Jt)}, o valor de C é',
  C, [(Jt / (i * 10), 'Esqueceu o dobro: usou C nas duas aplicações.'), (2 * C, 'Esse é o 2º capital (2C).'), (Jt / (i * (12 + 4)), 'Dobrou o capital errado (o de 6 meses).'),
      (Jt / (3 * i * 10), 'Somou os capitais (3C) e os prazos (10 meses), como se fosse uma aplicação só.'), (3 * C, 'Essa é a soma dos capitais (3C).')],
  f'Juros = C × 0,02 × 6 + 2C × 0,02 × 4 = 0,12C + 0,16C = 0,28C = {brl(Jt)} → C = {brl(C)}.',
  'Capital e o dobro: escreva os juros de cada um (o 2º com 2C) e some antes de resolver.')
# 8) dois capitais com soma
tot, x = F(20000), F(12000); y = tot - x; Jt = x * F(15, 1000) * 6 + y * F(2, 100) * 6; assert Jt == 2040
Q('Dois capitais com soma dada', f'Dois capitais que somam {brl(tot)} foram aplicados a juros simples por 6 meses: um a 1,5% ao mês e o outro a 2% ao mês. Os juros totais foram de {brl(Jt)}. O capital aplicado a 2% ao mês era de',
  y, [(x, 'Esse é o capital aplicado a 1,5%.'), (tot / 2, 'Dividiu o total ao meio.'), (Jt / (F(2, 100) * 6), 'Aplicou 2% ao total dos juros, como se tudo estivesse a 2%.'), (y * (1 + F(2, 100) * 6), 'Esse é o montante do capital a 2%, não o capital.')],
  f'Seja y o capital a 2%: (20.000 − y) × 0,015 × 6 + y × 0,02 × 6 = {dec(Jt)} → 1.800 − 0,09y + 0,12y = {dec(Jt)} → 0,03y = 240 → y = {brl(y)}.',
  'Dois capitais com soma: chame um de y, o outro de (total − y), e escreva uma equação só com os juros.')
# 9) reaplicação
C = F(10000); M1 = C * (1 + F(18, 100) * F(4, 12)); M2 = M1 * (1 + F(2, 100) * 5); assert M2 == 11660
Q('Reaplicação do montante', f'Um capital de {brl(C)} foi aplicado a juros simples de 18% ao ano por 4 meses. O montante foi reaplicado a juros simples de 2% ao mês por mais 5 meses. O montante final foi de',
  M2, [(C * (1 + F(6, 100) + F(10, 100)), 'Calculou os juros da 2ª etapa sobre o capital inicial, e não sobre o montante.'), (M1, 'Esse é o montante da 1ª etapa.'), (C * (1 + F(15, 1000) * 9), 'Usou 1,5% ao mês nos 9 meses.'),
       (C * (1 + F(18, 100) * 4) * (1 + F(2, 100) * 5), 'Não converteu os 18% ao ano.'), (M1 * F(102, 100) ** 5, 'Capitalizou a 2ª etapa (juros compostos).'), (C * (1 + F(15, 1000) * 5) * (1 + F(2, 100) * 4), 'Trocou os prazos das etapas (5 meses na 1ª, 4 na 2ª).')],
  f'1ª: 18% ao ano = 1,5% ao mês → M₁ = {brl(C)} × (1 + 0,015 × 4) = {brl(M1)}. 2ª, sobre M₁: M₂ = {brl(M1)} × (1 + 0,02 × 5) = {brl(M2)}.',
  'Reaplicar: o montante da 1ª etapa vira o capital da 2ª.')
# 10) montantes que se igualam -> valor
c1, i1, c2, i2 = F(6000), F(4, 100), F(9000), F(1, 100); t = (c2 - c1) / (c1 * i1 - c2 * i2); M = c1 * (1 + i1 * t); assert t == 20 and M == 10800
Q('Quando os montantes se igualam', f'Na mesma data, {brl(c1)} foram aplicados a juros simples de 4% ao mês e {brl(c2)} a juros simples de 1% ao mês. No dia em que os dois montantes ficarem iguais, cada um valerá',
  M, [(c1 * (1 + i1 * (c2 - c1) / (c1 * i1)), 'Dividiu a diferença dos capitais só pelos juros mensais do menor (12,5 meses).'), (c2 - c1, 'Essa é a diferença dos capitais.'), (c1 * i1 * t, 'Esses são os juros do 1º capital.'),
      (c1 + c2, 'Somou os capitais.'), (c2 * i2 * t, 'Esses são os juros do 2º capital.')],
  f'{dec(c1)}(1 + 0,04t) = {dec(c2)}(1 + 0,01t) → {dec(c1)} + 240t = {dec(c2)} + 90t → 150t = 3.000 → t = 20 meses. Montante: {brl(c1)} × (1 + 0,04 × 20) = {brl(M)} (confira: {brl(c2)} × 1,2 = {brl(M)}).',
  'Montantes iguais: iguale C₁(1 + i₁t) = C₂(1 + i₂t), ache t e só então responda o que foi pedido.')
assert len(QS) == 10

def escolher(q, L):
    k = 'ABCDE'.index(L)
    ab = sorted([x for x in q['pool'] if x[0] < q['certa']], key=lambda x: -x[0])
    ac = sorted([x for x in q['pool'] if x[0] > q['certa']], key=lambda x: x[0])
    if len(ab) < k or len(ac) < 4 - k: return None
    return sorted(ab[:k] + [(q['certa'], 'Certa.')] + ac[:4 - k], key=lambda x: x[0])
opc = [[L for L in 'ABCDE' if escolher(q, L)] for q in QS]
sols = [ls for ls in itertools.product(*opc) if all(v == 2 for v in Counter(ls).values()) and len(set(ls)) == 5
        and max(len(list(x)) for _, x in itertools.groupby(ls)) <= 2]
assert sols, opc
letras = rng.choice(sols)
for q, L in zip(QS, letras):
    vals = escolher(q, L)
    q.update({'alternativas': {X: q['fmt'](v) + '.' for X, (v, _) in zip('ABCDE', vals)}, 'gabarito': L,
              'comentarios': {X: (c if c != 'Certa.' else 'Certa: ' + q['resolucao']) for X, (_, c) in zip('ABCDE', vals)},
              'materia': MF, 'habilidade': 'resolver problema',
              'videoaula': {'busca': 'juros simples questões resolvidas concurso FCC', 'canais': []}})
    for k in ('certa', 'pool', 'fmt'): del q[k]
for q in QS: assert len(set(q['alternativas'].values())) == 5, q['enunciado'][:60]
print(len(QS), ''.join(letras))

ARQ = 'banestes-juros-simples-ponte.json'
with open(CONTEUDO + ARQ, 'w') as f:
    f.write(json.dumps({'tema': TEMA, 'banca': 'FCC', 'materia': MF, 'questoes': QS,
        'fontes': ['Escada montada entre o treino de 50 questões e as 20 de nível FCC (mesmos tipos de questão das provas da FCC); questões novas',
                   'Contas conferidas em Python com frações exatas (fractions.Fraction)']}, ensure_ascii=False, indent=1) + '\n')
cx = json.load(open(CONTEUDO + 'caixa.json'))
iid = 'banestes-juros-simples-ponte-v1'
if iid not in {i['id'] for i in cx['itens']}:
    cx['itens'].append({'id': iid, 'tipo': 'simulado', 'titulo': TEMA,
        'descricao': 'Faça antes das 20 de nível FCC. Começa com uma etapa e cada questão soma uma ideia: taxa anual em meses, voltar do montante, triplicar, dois montantes, entrada, duas taxas, capital e o dobro, soma de capitais, reaplicação, montantes iguais.',
        'arquivo': ARQ, 'data': HOJE})
with open(CONTEUDO + 'caixa.json', 'w') as f:
    f.write(json.dumps(cx, ensure_ascii=False, indent=2))
