"""Lógica: treino dos 5 macetes: uma ou
duas questões diretas para cada item do edital Banestes 2026 (FCC). Contas em
Python (fractions, math, itertools); lógica por tabela-verdade."""
import json, random, sys, math, itertools
from fractions import Fraction as F
from collections import Counter

rng = random.Random(312)
MAT = 'Matemática e Raciocínio Lógico'
QS = []

def num(x):
    x = F(x)
    if x.denominator == 1: return f'{x.numerator:,}'.replace(',', '.')
    return f'{float(x):.2f}'.replace('.', ',').rstrip('0').rstrip(',')
def frac(x):
    x = F(x)
    return str(x.numerator) if x.denominator == 1 else f'{x.numerator}/{x.denominator}'
def brl(x):
    s = f'{float(F(x)):,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
    return 'R$ ' + s

def Q(topico, enun, certa, erradas, resol, conceito, fmt=num, sufixo=''):
    """numérica: a certa e as erradas (valor, por que está errada); ordem crescente"""
    vistos, pool = {F(certa)}, []
    for v, c in erradas:
        if F(v) not in vistos: pool.append((F(v), c)); vistos.add(F(v))
    assert len(pool) >= 4, enun
    QS.append({'num': True, 'certa': F(certa), 'pool': pool, 'fmt': lambda v: fmt(v) + sufixo, 'enunciado': enun,
               'resolucao': resol, 'topico': topico, 'conceito': conceito})

def QT(topico, enun, alts, resol, conceito):
    """texto: [(alternativa, comentário)], a primeira é a certa"""
    assert len(alts) == 5 and len({a for a, _ in alts}) == 5, enun
    QS.append({'texto': True, 'enunciado': enun, 'alts': alts, 'resolucao': resol, 'topico': topico, 'conceito': conceito})

def escolher(q, L):
    k = 'ABCDE'.index(L)
    abaixo = [x for x in q['pool'] if x[0] < q['certa']]; acima = [x for x in q['pool'] if x[0] > q['certa']]
    if len(abaixo) < k or len(acima) < 4 - k: return None
    ab = abaixo[:k]; ac = acima[:4 - k]
    return sorted(ab + [(q['certa'], 'Certa.')] + ac, key=lambda x: x[0])

def tab(f):
    return [f(p, q) for p, q in itertools.product([True, False], repeat=2)]

# ===== Treino dos 5 macetes de lógica (vídeo "Macetes de Lógica", Wagner Aguiar, que o dono mandou em 03/12).
# Questões novas, no estilo FCC/FGV; cada resolução mostra o passo do macete.
import datetime

M1, M2, M3, M4, M5 = ('Macete 1: ciclos (resto da divisão)', 'Macete 2: pior caso', 'Macete 3: calendários',
                      'Macete 4: só um diz a verdade (ou só um mente)', 'Macete 5: soma de termos')
C1 = 'Sequência que se repete (ciclo): ache o tamanho do ciclo, divida a posição pedida por ele e olhe o RESTO. Resto r = r-ésimo elemento; resto 0 = ÚLTIMO elemento do ciclo.'
C2 = '"Mínimo para ter CERTEZA": imagine o pior azar possível (tirar tudo o que não serve, ou o máximo sem completar o pedido) e some 1.'
C3 = 'Dia da semana: conte os dias entre as datas e use só o resto da divisão por 7. Ano comum (365 = 52 semanas + 1) avança 1 dia da semana; bissexto (366) avança 2.'
C4 = 'Só um fala a verdade (ou só um mente): procure duas falas que se contradizem — uma delas é a verdadeira (ou a falsa). Se não houver, teste cada suspeito e conte quantas falas ficam verdadeiras.'
C5 = 'Soma 1 + 2 + … + n = n(n + 1)/2. Soma dos n primeiros ímpares = n². Figura "em triângulo" com n na base tem n(n + 1)/2 bolinhas.'

def pos(palavra, n): return palavra[(n - 1) % len(palavra)]

# ================= MACETE 1: CICLOS =================
assert pos('BANESTES', 100) == 'E' and 100 % 8 == 4
QT(M1, 'Uma faixa repete sem parar a palavra BANESTES: BANESTESBANESTESBANESTES… A 100ª letra da faixa é',
   [('E.', 'Certa: 100 ÷ 8 = 12, resto 4 → 4ª letra de BANESTES: B-A-N-E.'),
    ('S.', 'Pegou a última letra: isso seria resto 0.'),
    ('N.', 'Contou só até a 3ª letra (resto 3).'),
    ('B.', 'Achou que 100 recomeça o ciclo; o resto é 4, não 1.'),
    ('T.', 'Seria resto 7 (7ª letra).')],
   'Ciclo de 8 letras. 100 = 8 × 12 + 4 → resto 4 → 4ª letra: E.', C1)

cores = ['vermelha', 'amarela', 'verde', 'azul']; assert cores[(2026 - 1) % 4] == 'amarela'
QT(M1, 'Um painel acende lâmpadas sempre na ordem vermelha, amarela, verde, azul, vermelha, amarela… A 2.026ª lâmpada acesa é',
   [('amarela.', 'Certa: 2.026 ÷ 4 = 506, resto 2 → 2ª cor do ciclo.'),
    ('vermelha.', 'Seria resto 1.'),
    ('verde.', 'Seria resto 3.'),
    ('azul.', 'Seria resto 0 (última do ciclo).'),
    ('não é possível saber.', 'O ciclo é fixo: o resto da divisão decide.')],
   '2.026 = 4 × 506 + 2 → resto 2 → amarela.', C1)

dizima = '142857'; assert str(F(1, 7))[:0] == '' and dizima[(2025 - 1) % 6] == '2'
assert f'{1/7:.12f}'[2:14] == '142857142857'
Q(M1, 'Na forma decimal, 1/7 = 0,142857142857… (o bloco 142857 se repete). O algarismo na 2.025ª casa depois da vírgula é', 2,
  [(1, 'Seria resto 1.'), (4, 'Seria resto 2.'), (5, 'Seria resto 5.'), (7, 'Pegou o último do bloco: seria resto 0.'), (8, 'Seria resto 4.')],
  'Bloco de 6 algarismos. 2.025 = 6 × 337 + 3 → resto 3 → 3º algarismo de 142857: 2.', C1)

ult = [pow(7, k, 10) for k in range(1, 9)]; assert ult[:4] == [7, 9, 3, 1] and pow(7, 2026, 10) == 9
Q(M1, 'O algarismo das unidades de 7²⁰²⁶ é', 9,
  [(1, 'Seria resto 0 (7⁴, 7⁸…).'), (3, 'Seria resto 3.'), (7, 'Seria resto 1.'), (2, 'Não aparece no ciclo 7, 9, 3, 1.'), (6, 'Não aparece no ciclo 7, 9, 3, 1.')],
  'Últimos algarismos das potências de 7: 7, 9, 3, 1, 7, 9… (ciclo de 4). 2.026 = 4 × 506 + 2 → resto 2 → 9.', C1)

assert (8 + 1000) % 24 == 0 and 1000 % 24 == 16
QT(M1, 'Agora são 8h em um relógio de 24 horas. Daqui a 1.000 horas, o relógio marcará',
   [('0h (meia-noite).', 'Certa: 1.000 ÷ 24 = 41, resto 16; 8h + 16h = 24h = 0h.'),
    ('16h.', 'Esse é o resto; falta somar às 8h.'),
    ('8h.', 'Só seria 8h se 1.000 fosse múltiplo de 24.'),
    ('12h.', 'Não sai da conta.'),
    ('20h.', 'Somou 12 horas: o resto de 1.000 ÷ 24 é 16.')],
   'Dias inteiros não mudam a hora. 1.000 = 24 × 41 + 16 → anda 16 horas: 8h + 16h = 24h = meia-noite.', C1)

# ================= MACETE 2: PIOR CASO =================
Q(M2, 'Uma caixa tem 5 canetas azuis, 7 pretas e 9 vermelhas. Sem olhar, o número mínimo de canetas a retirar para ter certeza de pegar 2 da mesma cor é', 4,
  [(2, 'Duas canetas podem ser de cores diferentes.'), (3, 'Pior caso: 3 canetas de 3 cores diferentes; ainda falta uma.'), (8, 'Somou 7 + 1: o pedido é qualquer cor repetida.'),
   (10, 'Não sai da conta.'), (6, 'Não sai da conta.')],
  'Pior caso: uma de cada cor (3 canetas, nenhuma repetida). A próxima repete com certeza: 3 + 1 = 4.', C2)

Q(M2, 'Uma caixa tem 5 canetas azuis, 7 pretas e 9 vermelhas. Sem olhar, o número mínimo de canetas a retirar para ter certeza de pegar 3 pretas é', 17,
  [(3, 'Três canetas podem nem ser pretas.'), (10, 'Esqueceu as azuis no pior caso.'), (8, 'Esqueceu as vermelhas no pior caso.'), (21, 'Pegou todas as canetas: não precisa.'), (15, 'Somou só as outras + 1.')],
  'Pior caso: todas as que NÃO são pretas (5 + 9 = 14) e depois 3 pretas: 14 + 3 = 17.', C2)
assert 5 + 9 + 3 == 17 and 5 + 9 + 1 == 15

Q(M2, 'Uma caixa tem 5 canetas azuis, 7 pretas e 9 vermelhas. Sem olhar, o número mínimo de canetas a retirar para ter certeza de ter pelo menos uma de cada cor é', 17,
  [(3, 'Três canetas podem ser todas da mesma cor.'), (10, 'Não sai da conta: o pior caso esgota as duas cores com mais canetas.'), (13, 'Usou 5 + 7 + 1: o pior caso esgota as duas cores com MAIS canetas.'),
   (16, 'Esse é o pior caso sem o "+1".'), (21, 'Pegou todas: não precisa.')],
  'Pior caso: esgotar as duas cores mais numerosas (9 vermelhas + 7 pretas = 16) sem pegar azul. A próxima é azul: 16 + 1 = 17.', C2)
assert 9 + 7 + 1 == 17

Q(M2, 'Quantas pessoas, no mínimo, precisam estar em uma sala para que se tenha certeza de que pelo menos duas fazem aniversário no mesmo mês?', 13,
  [(2, 'Duas pessoas podem fazer aniversário em meses diferentes.'), (12, 'Pior caso: 12 pessoas, uma em cada mês; falta mais uma.'), (24, 'Não sai da conta.'), (25, 'Seria para 3 no mesmo mês (2 × 12 + 1).'), (7, 'Não sai da conta.')],
  'Pior caso: 12 pessoas, cada uma num mês diferente. A 13ª repete um mês: 12 + 1 = 13.', C2)

Q(M2, 'De um baralho comum (4 naipes, 13 cartas cada), o número mínimo de cartas a retirar, sem olhar, para ter certeza de 3 cartas do mesmo naipe é', 9,
  [(3, 'Três cartas podem ser de naipes diferentes.'), (8, 'Pior caso: 2 de cada naipe = 8, ainda sem 3 iguais; falta mais uma.'), (12, 'Fez 3 × 4.'), (13, 'Usou o número de cartas por naipe.'), (5, 'Não sai da conta.')],
  'Pior caso: 2 cartas de cada um dos 4 naipes = 8 (nenhum com 3). A próxima completa 3 de algum: 8 + 1 = 9.', C2)
assert 2 * 4 + 1 == 9

# ================= MACETE 3: CALENDÁRIOS =================
assert datetime.date(2022, 8, 1).weekday() == 0 and datetime.date(2022, 9, 7).weekday() == 2
QT(M3, 'Em certo ano, o dia 1º de agosto caiu em uma segunda-feira. Nesse ano, o dia 7 de setembro caiu em uma',
   [('quarta-feira.', 'Certa: de 1º/8 a 7/9 são 37 dias; 37 = 5 semanas + 2 → segunda + 2.'),
    ('terça-feira.', 'Contou agosto com 30 dias (sobra 1).'),
    ('segunda-feira.', 'Só cairia no mesmo dia com múltiplo de 7.'),
    ('quinta-feira.', 'Sobra 3: contou um dia a mais.'),
    ('domingo.', 'Voltou em vez de avançar.')],
   'Agosto tem 31 dias: de 1º/8 a 1º/9 são 31; até 7/9, mais 6 → 37 dias. 37 ÷ 7 = 5, resto 2 → segunda + 2 = quarta.', C3)

assert (5 + 100) % 7 == 0  # sábado(5) + 100 → segunda(0)
QT(M3, 'Se hoje é sábado, daqui a 100 dias será',
   [('segunda-feira.', 'Certa: 100 = 14 semanas + 2 dias → sábado + 2.'),
    ('sábado.', 'Só seria sábado com múltiplo de 7.'),
    ('domingo.', 'Sobra 1: 7 × 14 = 98, então sobram 2.'),
    ('terça-feira.', 'Sobra 3: contou um dia a mais.'),
    ('quinta-feira.', 'Voltou 2 dias em vez de avançar.')],
   '100 ÷ 7 = 14, resto 2 → sábado + 2 dias = segunda-feira.', C3)

assert datetime.date(2015, 1, 1).weekday() == 3 and datetime.date(2015, 12, 31).weekday() == 3 and datetime.date(2016, 1, 1).weekday() == 4
QT(M3, 'Um ano NÃO bissexto começou em uma quinta-feira. Então, o dia 1º de janeiro do ano seguinte caiu em uma',
   [('sexta-feira.', 'Certa: 365 = 52 semanas + 1 dia → o ano seguinte começa 1 dia depois.'),
    ('quinta-feira.', 'Esse é o dia 31 de dezembro, o último do ano.'),
    ('sábado.', 'Avançou 2: isso vale para ano bissexto.'),
    ('quarta-feira.', 'Voltou em vez de avançar.'),
    ('domingo.', 'Avançou 3.')],
   'Ano comum = 52 semanas + 1 dia: 31/12 cai no mesmo dia de 1º/1 (quinta) e o ano seguinte começa na sexta.', C3)

assert datetime.date(2008, 1, 1).weekday() == 1 and datetime.date(2009, 1, 1).weekday() == 3
QT(M3, 'Um ano bissexto começou em uma terça-feira. Então, o ano seguinte começou em uma',
   [('quinta-feira.', 'Certa: 366 = 52 semanas + 2 dias → avança 2.'),
    ('quarta-feira.', 'Avançou 1: isso vale para ano comum.'),
    ('terça-feira.', 'Não avançou.'),
    ('sexta-feira.', 'Avançou 3.'),
    ('segunda-feira.', 'Voltou em vez de avançar.')],
   'Bissexto: 366 = 52 × 7 + 2 → o dia da semana avança 2: terça → quinta.', C3)

assert sum(1 for d in range(1, 32) if (4 + d - 1) % 7 == 5) == 5  # dia 1 sexta(4); sábados(5)
Q(M3, 'Em um mês de 31 dias, o dia 1º caiu em uma sexta-feira. O número de sábados desse mês é', 5,
  [(4, 'Um mês tem 4 semanas e 3 dias: os 3 dias extras (sexta, sábado, domingo) ganham uma 5ª vez.'), (3, 'Não sai da conta.'), (6, 'Não cabem 6 sábados em 31 dias.'),
   (7, 'Não sai da conta.'), (2, 'Não sai da conta.')],
  '31 = 4 semanas + 3 dias. Os 3 dias que "sobram" são os primeiros: sexta, sábado e domingo aparecem 5 vezes (sábados: 2, 9, 16, 23, 30).', C3)

# ================= MACETE 4: SÓ UM DIZ A VERDADE / SÓ UM MENTE =================
sus = ['Ana', 'Beto', 'Caio', 'Davi']
def falas(c):  # culpado c
    return {'Ana': c == 'Beto', 'Beto': c == 'Davi', 'Caio': c != 'Caio', 'Davi': not (c == 'Davi')}
sol = [c for c in sus if sum(falas(c).values()) == 1]
assert sol == ['Caio'], sol
QT(M4,
   'Um de quatro funcionários, e só um, apagou um arquivo. Ana disse: "Foi o Beto." Beto disse: "Foi o Davi." Caio disse: "Não fui eu." Davi disse: "Não fui eu." Se apenas um deles diz a verdade, quem apagou o arquivo foi',
   [('Caio.', 'Certa: se foi Caio, só Davi diz a verdade ("não fui eu"); as outras três falas ficam falsas.'),
    ('Ana.', 'Se fosse Ana, Caio e Davi diriam a verdade (dois).'),
    ('Beto.', 'Se fosse Beto, Ana, Caio e Davi diriam a verdade (três).'),
    ('Davi.', 'Se fosse Davi, Beto e Caio diriam a verdade (dois).'),
    ('não é possível saber.', 'Testando cada suspeito, só um caso deixa exatamente uma verdade.')],
   'Teste cada um: Ana → Caio e Davi falam verdade (2). Beto → Ana, Caio, Davi (3). Caio → só Davi (1). Davi → Beto e Caio (2). Só "Caio" deixa uma verdade.', C4)

def falas2(c):
    return {'Lia': c == 'Rui', 'Rui': c != 'Rui', 'Sol': c == 'Lia', 'Teo': c != 'Teo'}
sol2 = [c for c in ['Lia', 'Rui', 'Sol', 'Teo'] if sum(not v for v in falas2(c).values()) == 1]
assert sol2 == ['Lia'], sol2
mentem = {c: [n for n, v in falas2(c).items() if not v] for c in ['Lia', 'Rui', 'Sol', 'Teo']}
assert mentem == {'Lia': ['Lia'], 'Rui': ['Rui', 'Sol'], 'Sol': ['Lia', 'Sol'], 'Teo': ['Lia', 'Sol', 'Teo']}, mentem
QT(M4,
   'Um, e só um, entre Lia, Rui, Sol e Teo quebrou a impressora. Lia: "Foi o Rui." Rui: "Não fui eu." Sol: "Foi a Lia." Teo: "Não fui eu." Se apenas um deles mente, quem quebrou a impressora foi',
   [('Lia.', 'Certa: Lia e Rui se contradizem, então o mentiroso é um deles; Sol e Teo dizem a verdade, e Sol aponta a Lia.'),
    ('Rui.', 'Se fosse Rui, mentiriam Rui e Sol (dois).'),
    ('Sol.', 'Se fosse Sol, mentiriam Lia e Sol (dois).'),
    ('Teo.', 'Se fosse Teo, mentiriam Lia, Sol e Teo (três).'),
    ('não é possível saber.', 'O par que se contradiz (Lia × Rui) resolve.')],
   'Macete: Lia ("foi o Rui") e Rui ("não fui eu") se contradizem; um dos dois é o único mentiroso. Então Sol e Teo falam a verdade: Sol diz "foi a Lia". Conferência: culpada Lia → só Lia mente.', C4)

P5 = ['Rita', 'Sid', 'Tânia', 'Ugo', 'Vera']
def falas3(c):
    return {'Rita': c == 'Sid', 'Sid': c != 'Tânia', 'Tânia': c == 'Ugo', 'Ugo': c != 'Ugo', 'Vera': c == 'Rita'}
verd = {c: [n for n, v in falas3(c).items() if v] for c in P5}
assert [c for c in P5 if len(verd[c]) == 1] == ['Tânia'], verd
assert verd == {'Rita': ['Sid', 'Ugo', 'Vera'], 'Sid': ['Rita', 'Sid', 'Ugo'], 'Tânia': ['Ugo'], 'Ugo': ['Sid', 'Tânia'], 'Vera': ['Sid', 'Ugo']}, verd
QT(M4,
   'Exatamente uma entre cinco pessoas fraudou um cadastro. Ouvidas, disseram: Rita — "Foi o Sid." Sid — "A Tânia não foi." Tânia — "Foi o Ugo." Ugo — "Eu não fui." Vera — "Foi a Rita." Se apenas uma dessas pessoas diz a verdade, quem fraudou o cadastro foi',
   [('Tânia.', 'Certa: se foi Tânia, só Ugo ("eu não fui") diz a verdade.'),
    ('Rita.', 'Se fosse Rita, Sid, Ugo e Vera diriam a verdade (três).'),
    ('Sid.', 'Se fosse Sid, Rita, Sid e Ugo diriam a verdade (três).'),
    ('Ugo.', 'Se fosse Ugo, Sid e Tânia diriam a verdade (duas).'),
    ('Vera.', 'Se fosse Vera, Sid e Ugo diriam a verdade (duas).')],
   'Macete: Tânia ("foi o Ugo") e Ugo ("eu não fui") se contradizem; a única verdade é uma dessas duas. Então Sid mente: "a Tânia não foi" é falso, logo foi a Tânia. Conferência: culpada Tânia → só Ugo diz a verdade.', C4)

# ================= MACETE 5: SOMA DE TERMOS =================
assert 50 * 51 // 2 == 1275
Q(M5, 'Figuras são formadas por bolinhas em forma de triângulo: a 1ª tem 1 bolinha, a 2ª tem 3 (1 + 2), a 3ª tem 6 (1 + 2 + 3), e assim por diante. A 50ª figura tem', 1275,
  [(50, 'Contou só a base.'), (100, 'Fez 2 × 50.'), (1225, 'Fez 49 × 50 ÷ 2: a 50ª soma até 50.'), (2500, 'Fez 50²: isso é a soma de ímpares.'), (2550, 'Esqueceu de dividir por 2.')],
  '1 + 2 + … + 50 = 50 × 51 ÷ 2 = 1.275.', C5, sufixo=' bolinhas')

assert sum(range(1, 201)) == 20100
Q(M5, 'O valor de 1 + 2 + 3 + … + 200 é', 20100,
  [(20000, 'Fez 200 × 200 ÷ 2.'), (40200, 'Esqueceu de dividir por 2.'), (19900, 'Fez 199 × 200 ÷ 2.'), (201, 'Somou só o primeiro e o último.'), (40000, 'Fez 200².')],
  '200 × 201 ÷ 2 = 20.100 (o 1º + o último = 201, e há 100 pares assim).', C5)

assert [n for n in range(2, 30) if n * (n - 1) // 2 == 45] == [10]
Q(M5, 'Em uma reunião, cada pessoa cumprimentou todas as outras uma única vez, num total de 45 cumprimentos. O número de pessoas na reunião era', 10,
  [(9, 'Usou n(n + 1)/2 = 45 (dá 9): com n pessoas, cada uma cumprimenta n − 1, então é n(n − 1)/2.'), (45, 'Copiou o total.'), (15, 'Não sai da conta.'), (90, 'Dobrou o total.'), (12, 'Não sai da conta.')],
  'Com n pessoas: 1 + 2 + … + (n − 1) = n(n − 1)/2 = 45 → n(n − 1) = 90 → n = 10 (10 × 9 = 90).', C5, sufixo=' pessoas')

assert sum(range(1, 60, 2)) == 900
Q(M5, 'A soma dos 30 primeiros números ímpares (1 + 3 + 5 + …) é', 900,
  [(465, 'Usou a soma de 1 a 30 (30 × 31 ÷ 2).'), (59, 'Esse é o 30º ímpar.'), (930, 'Fez 30 × 31.'), (1800, 'Dobrou.'), (870, 'Fez 29 × 30.')],
  'Soma dos n primeiros ímpares = n² → 30² = 900.', C5)

assert sum(range(1, 21)) == 210
Q(M5, 'Latas são empilhadas com 20 na fileira de baixo, 19 na de cima dela, 18 na seguinte, e assim até 1 lata no topo. O total de latas é', 210,
  [(200, 'Fez 20 × 20 ÷ 2.'), (420, 'Esqueceu de dividir por 2.'), (190, 'Fez 19 × 20 ÷ 2.'), (400, 'Fez 20².'), (20, 'Contou só a base.')],
  '1 + 2 + … + 20 = 20 × 21 ÷ 2 = 210.', C5, sufixo=' latas')
# ================= monta: equilibra as letras =================
alvo = Counter({L: len(QS) // 5 + (1 if i < len(QS) % 5 else 0) for i, L in enumerate('ABCDE')})
usado = Counter(); ultimos = []
for q in QS:  # na ordem do edital: equilibra as letras e evita 3 iguais seguidas
    opcoes = [L for L in 'ABCDE' if q.get('texto') or escolher(q, L)]
    assert opcoes, q['enunciado']
    evitar = ultimos[-1] if len(ultimos) >= 2 and ultimos[-1] == ultimos[-2] else None
    L = max(opcoes, key=lambda L: (L != evitar, L != (ultimos[-1] if ultimos else None), alvo[L] - usado[L], rng.random()))
    usado[L] += 1; ultimos.append(L)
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
for q in QS:
    q['materia'] = MAT; q['habilidade'] = 'aplicar regra'
# na ordem do edital (é um diagnóstico: ver item por item)
g = [q['gabarito'] for q in QS]
corridas = max(len(list(x)) for _, x in itertools.groupby(g))
assert corridas <= 2, g
for q in QS:
    assert q['comentarios'][q['gabarito']].startswith('Certa'), q['enunciado'][:50]
    assert len(set(q['alternativas'].values())) == 5, q['enunciado'][:50]
print(len(QS), Counter(g), 'maior sequência igual:', corridas)
json.dump({'tema': 'Lógica: os 5 macetes (ciclos, pior caso, calendários, verdade/mentira, soma de termos)', 'banca': 'FCC', 'materia': MAT,
           'questoes': QS,
           'fontes': ['Macetes do vídeo "Macetes de Lógica" (Wagner Aguiar, YouTube), enviados pelo dono em 03/12; as questões são novas, não as do vídeo',
                      'Contas e restos conferidos em Python; calendários com datetime (2008, 2015, 2022); verdade/mentira por força bruta (só uma solução); pior caso pela contagem do pior azar']},
          open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
