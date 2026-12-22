"""Importa as 10 questões autorais de proporcionalidade que o Matheus mandou por
e-mail (22/12/2026, "EstudaAI – JSON de importação – 10 questões de
proporcionalidade"). Enunciados, respostas, tópicos e conceitos são os dele; as
contas foram refeitas aqui em Fraction (todas conferem). O que muda, pelas regras
de conteúdo do CLAUDE.md: as alternativas erradas passam a ser enganos reais
(direta × inversa, pessoa errada, soma em vez de parte), cada comentário diz qual
engano leva a ela, as alternativas ficam em ordem crescente e o gabarito fica
distribuído entre A e E. Rodar desta pasta."""
import json, random, itertools
from fractions import Fraction as F
from collections import Counter
from caminhos import CONTEUDO

rng = random.Random(2212)
HOJE = '2026-12-22'
MRL = 'Matemática e Raciocínio Lógico'
TEMA = 'Proporcionalidade direta e inversa (10 questões autorais)'

def brl(x): return 'R$ ' + f'{float(F(x)):,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')

QS = []
def Q(topico, conceito, enun, certa, erradas, resol):
    vis, pool = {F(certa)}, []
    for v, c in erradas:
        v = F(v)
        assert (v * 100).denominator == 1, (enun[:40], v)  # centavos exatos
        if v > 0 and v not in vis: pool.append((v, c)); vis.add(v)
    assert len(pool) >= 4, (enun[:60], pool)
    QS.append({'certa': F(certa), 'pool': pool, 'enunciado': enun, 'resolucao': resol, 'topico': topico, 'conceito': conceito})

INV, DIR, MIX = 'Proporcionalidade inversa', 'Proporcionalidade direta', 'Proporcionalidade mista'
C_INV, C_DIR, C_MIX = 'O produto das grandezas é constante.', 'O quociente das grandezas é constante.', 'O peso é a grandeza direta dividida pela inversa.'

# 1
k = 120 * 2; c = F(k, 6); assert c == 40
Q(INV, C_INV, 'Três funcionários faltaram 2, 4 e 6 dias. Seus bônus são inversamente proporcionais às faltas. O primeiro recebeu R$ 120. Quanto recebeu o terceiro?',
  c, [(F(120, 2) * 6, 'Fez DIRETAMENTE proporcional, como se quem falta mais recebesse mais; aqui é inversa: quem falta mais recebe menos.'), (F(k, 4), 'Esse é o bônus do segundo (4 faltas).'), (F(120, 6), 'Dividiu 120 por 6 sem antes multiplicar pelas 2 faltas do primeiro.'),
      (120 + F(k, 4) + F(k, 6), 'Somou os três bônus.'), (F(120, 3), 'Achou que, com o triplo de faltas, o bônus é 1/3 de 120; aqui isso coincide com a conta certa.')],
  'Inversamente proporcional: bônus × faltas é constante. 120 × 2 = 240. Terceiro: 240 ÷ 6 = R$ 40,00.')
# 2
k = 600 * 9; m = F(k, 3); assert m == 1800
Q(INV, C_INV, 'Três servidores faltaram 3, 5 e 9 dias. Os prêmios são inversamente proporcionais às faltas. O menor prêmio foi R$ 600. Qual foi o maior?',
  m, [(F(k, 5), 'Esse é o prêmio do meio (5 faltas).'), (F(600 * 5, 3), 'Usou 5 faltas para o menor prêmio; o menor prêmio é de quem faltou MAIS (9).'), (F(k, 3) + F(k, 5) + 600, 'Somou os três prêmios.'),
      (600 * (9 - 3), 'Multiplicou pela diferença de faltas (6).'), (F(600 * 3, 9), 'Inverteu: deu o menor prêmio a quem faltou menos.')],
  'Inversamente proporcional: prêmio × faltas é constante. O menor prêmio é de quem faltou mais: 600 × 9 = 5.400. Maior (3 faltas): 5.400 ÷ 3 = R$ 1.800,00.')
# 3
k = 400 * 3; s = F(k, 2) + F(k, 5); assert s == 840
Q(INV, C_INV, 'Ana, Bruno e Carlos faltaram 2, 3 e 5 dias. Seus bônus são inversamente proporcionais às faltas. Bruno recebeu R$ 400. Qual a soma dos bônus de Ana e Carlos?',
  s, [(F(k, 2), 'Esse é só o bônus de Ana.'), (F(k, 5), 'Esse é só o bônus de Carlos.'), (s + 400, 'Somou também o bônus de Bruno.'), (F(k, 2) + 400, 'Somou Ana e Bruno.')],
  'Bônus × faltas = constante: 400 × 3 = 1.200. Ana: 1.200 ÷ 2 = 600. Carlos: 1.200 ÷ 5 = 240. Soma: R$ 840,00.')
# 4
t = F(900, 6) * 10; assert t == 1500
Q(DIR, C_DIR, 'Prêmios diretamente proporcionais aos anos de serviço são pagos a três empregados com 4, 6 e 10 anos. O segundo recebeu R$ 900. Quanto recebeu o terceiro?',
  t, [(F(900 * 6, 10), 'Fez INVERSAMENTE proporcional.'), (F(900, 6) * 4, 'Esse é o prêmio do primeiro (4 anos).'), (F(900, 4) * 10, 'Usou 4 anos (o primeiro) como base para os R$ 900.'), (F(900, 6) * 20, 'Esse é o total dos três prêmios.'),
      (900 + 4 * 100, 'Somou R$ 100 por ano a mais, sem calcular o valor de cada ano (R$ 150).')],
  'Diretamente proporcional: prêmio ÷ anos é constante. 900 ÷ 6 = 150 por ano. Terceiro: 150 × 10 = R$ 1.500,00.')
# 5
tot = F(800, 20) * 100; assert tot == 4000
Q(DIR, C_DIR, 'Três vendedores recebem bônus diretamente proporcionais às vendas: 20, 30 e 50 unidades. O primeiro recebeu R$ 800. Qual a soma dos bônus?',
  tot, [(F(800, 20) * 50, 'Esse é só o bônus do terceiro.'), (F(800, 20) * 30, 'Esse é só o bônus do segundo.'), (800 * 3, 'Multiplicou por 3 vendedores, como se todos recebessem igual.'), (F(800, 20) * 80, 'Somou só o segundo e o terceiro.'),
        (F(800, 20) * 100 + 800, 'Contou o primeiro duas vezes.')],
  'Bônus ÷ vendas é constante: 800 ÷ 20 = R$ 40 por unidade. Total de unidades: 100. Soma: 40 × 100 = R$ 4.000,00.')
# 6
pa, pb, pc = F(8, 2), F(12, 4), F(10, 5); assert (pa, pb, pc) == (4, 3, 2); ana = 900 / pb * pa; assert ana == 1200
Q(MIX, C_MIX, 'Prêmios são diretamente proporcionais aos anos de serviço e inversamente às faltas. Ana: 8 anos e 2 faltas; Bruno: 12 anos e 4 faltas; Carlos: 10 anos e 5 faltas. Bruno recebeu R$ 900. Quanto recebeu Ana?',
  ana, [(F(900 * 8, 12), 'Usou só os anos (esqueceu as faltas).'), (F(900 * 4, 2), 'Usou só as faltas (esqueceu os anos).'), (F(900 * 8 * 2, 12 * 4), 'Multiplicou anos por faltas; a falta é inversa, então DIVIDE.'), (900 / pb * pc, 'Esse é o prêmio de Carlos.'),
        (900 / pb * (pa + pb + pc), 'Esse é o total dos três.')],
  'Peso = anos ÷ faltas: Ana 8/2 = 4; Bruno 12/4 = 3; Carlos 10/5 = 2. Bruno: 900 ÷ 3 = 300 por peso. Ana: 4 × 300 = R$ 1.200,00.')
# 7
pa, pb, pc = F(60, 3), F(80, 2), F(90, 6); assert (pa, pb, pc) == (20, 40, 15); b = 1000 / pa * pb; assert b == 2000
Q(MIX, C_MIX, 'Bônus são diretamente proporcionais às vendas e inversamente aos atrasos. A: 60 vendas e 3 atrasos; B: 80 vendas e 2 atrasos; C: 90 vendas e 6 atrasos. A recebeu R$ 1.000. Quanto recebeu B?',
  b, [(F(1000 * 3, 2), 'Usou só os atrasos (esqueceu as vendas).'), (1000 / pa * pc, 'Esse é o bônus de C.'), (1000 / pa * (pa + pb + pc), 'Esse é o total dos três.'), (F(1000, 40) * 20, 'Trocou os pesos de A e B.')],
  'Peso = vendas ÷ atrasos: A 60/3 = 20; B 80/2 = 40; C 90/6 = 15. A: 1.000 ÷ 20 = 50 por peso. B: 40 × 50 = R$ 2.000,00.')
# 8
pa, pb, pc = F(12, 3), F(15, 5), F(18, 9); assert (pa, pb, pc) == (4, 3, 2); u = F(700) / pc; d = u * (pa - pb); assert d == 350
Q(MIX, C_MIX, 'Prêmios são diretamente proporcionais aos anos de serviço e inversamente às faltas. A: 12 anos e 3 faltas; B: 15 anos e 5 faltas; C: 18 anos e 9 faltas. C recebeu R$ 700. Qual a diferença entre os prêmios de A e B?',
  d, [(u * pa, 'Esse é o prêmio de A.'), (u * pb, 'Esse é o prêmio de B.'), (u * (pa + pb), 'Somou os prêmios de A e B.'), (F(700) * (pa - pb), 'Multiplicou 700 pela diferença dos pesos sem dividir pelo peso de C (2).')],
  'Peso = anos ÷ faltas: A 4; B 3; C 2. C: 700 ÷ 2 = 350 por peso. A − B = (4 − 3) × 350 = R$ 350,00.')
# 9
pesos = [F(1, 2), F(1, 3), F(1, 6)]; m = 3600 * pesos[0] / sum(pesos); assert m == 1800
Q(INV, C_INV, 'R$ 3.600 são divididos entre três funcionários inversamente ao número de faltas: 2, 3 e 6. Qual o maior prêmio?',
  m, [(3600 * pesos[2] / sum(pesos), 'Esse é o MENOR prêmio (6 faltas).'), (F(3600, 3), 'Dividiu em partes iguais (por coincidência, é o prêmio do meio, de 3 faltas).'), (3600 * pesos[1] / sum(pesos) + 3600 * pesos[2] / sum(pesos), 'Somou os dois menores prêmios.'),
      (m + 3600 * pesos[2] / sum(pesos), 'Somou o maior e o menor prêmio.'), (F(3600), 'Esse é o total a dividir.')],
  'Inversamente a 2, 3 e 6 = diretamente a 1/2, 1/3 e 1/6; multiplicando por 6: pesos 3, 2 e 1 (soma 6). 3.600 ÷ 6 = 600 por peso. Maior: 3 × 600 = R$ 1.800,00.')
# 10
pa, pb, pc = F(8, 2), F(12, 4), F(10, 5); bb = F(9000) / (pa + pb + pc) * pb; assert bb == 3000
Q(MIX, C_MIX, 'R$ 9.000 são distribuídos diretamente aos anos de serviço e inversamente às faltas. A: 8 anos e 2 faltas; B: 12 anos e 4 faltas; C: 10 anos e 5 faltas. Quanto recebe B?',
  bb, [(F(9000) * 12 / 30, 'Usou só os anos (8 + 12 + 10 = 30).'), (F(9000) / 9 * pa, 'Esse é o prêmio de A.'), (F(9000) / 9 * pc, 'Esse é o prêmio de C.'),
       (F(9000) / 9 * (pa + pc), 'Somou os prêmios de A e C.')],
  'Peso = anos ÷ faltas: A 4; B 3; C 2 (soma 9). 9.000 ÷ 9 = 1.000 por peso. B: 3 × 1.000 = R$ 3.000,00.')
assert len(QS) == 10

def escolher(q, L):
    k = 'ABCDE'.index(L)
    ab = sorted([x for x in q['pool'] if x[0] < q['certa']], key=lambda x: -x[0])
    ac = sorted([x for x in q['pool'] if x[0] > q['certa']], key=lambda x: x[0])
    if len(ab) < k or len(ac) < 4 - k: return None
    return sorted(ab[:k] + [(q['certa'], 'Certa.')] + ac[:4 - k], key=lambda x: x[0])
opc = [[L for L in 'ABCDE' if escolher(q, L)] for q in QS]
sols = [ls for ls in itertools.product(*opc) if len(set(ls)) == 5 and max(Counter(ls).values()) <= 3 and max(len(list(x)) for _, x in itertools.groupby(ls)) <= 2]
assert sols, opc
letras = rng.choice(sols)
for q, L in zip(QS, letras):
    vals = escolher(q, L)
    q.update({'alternativas': {X: brl(v) + '.' for X, (v, _) in zip('ABCDE', vals)}, 'gabarito': L,
              'comentarios': {X: (c if c != 'Certa.' else 'Certa: ' + q['resolucao']) for X, (_, c) in zip('ABCDE', vals)},
              'materia': MRL, 'habilidade': 'aplicar regra',
              'videoaula': {'busca': 'divisão proporcional direta e inversa questões FCC', 'canais': []}})
    for k in ('certa', 'pool'): q.pop(k, None)
for q in QS: assert len(set(q['alternativas'].values())) == 5
print(len(QS), Counter(letras), ''.join(letras), opc)

ARQ = 'banestes-proporcionalidade-autorais.json'
with open(CONTEUDO + ARQ, 'w') as f:
    f.write(json.dumps({'tema': TEMA, 'banca': 'FCC', 'materia': MRL, 'questoes': QS,
        'fontes': ['Questões autorais enviadas pelo Matheus por e-mail em 22/12/2026 (enunciados e respostas dele)',
                   'Edital Banestes 2026 (FCC), Anexo IV, Matemática e Raciocínio Lógico: "razões e proporções; divisão em partes proporcionais"',
                   'Contas refeitas em Python com frações exatas (fractions.Fraction); alternativas erradas e comentários refeitos com enganos reais']}, ensure_ascii=False, indent=1) + '\n')
cx = json.load(open(CONTEUDO + 'caixa.json'))
iid = 'banestes-proporcionalidade-autorais-v1'
if iid not in {i['id'] for i in cx['itens']}:
    cx['itens'].append({'id': iid, 'tipo': 'simulado', 'titulo': TEMA,
        'descricao': 'As 10 questões que você mandou por e-mail: divisão inversa, direta e mista (direta a uma grandeza e inversa a outra). Alternativas erradas com os enganos de verdade.',
        'arquivo': ARQ, 'data': HOJE})
with open(CONTEUDO + 'caixa.json', 'w') as f:
    f.write(json.dumps(cx, ensure_ascii=False, indent=2))
