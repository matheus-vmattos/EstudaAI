"""Simulado completo de Matemática e Raciocínio Lógico (20/12), 30 questões no
nível FCC, só com o que o edital Banestes 2026 (Anexo IV) descreve, item por item:
relações arbitrárias (associação), raciocínio sequencial, orientação espacial e
temporal, raciocínio verbal/formação de conceitos, processo lógico (negação,
equivalência, verdade/mentira), inteiros e racionais (expressões, potenciação),
múltiplos e divisores, frações, razões/proporções/divisão proporcional, regra de
três, porcentagem/acréscimos/descontos, estatística (desvio médio, gráfico de
setores) e contagem (multiplicativo, aditivo, permutação, combinação).
Lógica conferida por força bruta, datas por datetime, contas em Fraction.
Rodar desta pasta."""
import json, random, itertools, datetime
from fractions import Fraction as F
from math import comb, factorial, gcd
from collections import Counter
from caminhos import CONTEUDO

rng = random.Random(2012)
HOJE = '2026-12-20'
MRL = 'Matemática e Raciocínio Lógico'
TEMA = 'Matemática e Raciocínio Lógico: simulado completo do edital (30 questões)'

def dec(x):
    x = F(x)
    for casas in range(7):
        if (x * 10 ** casas).denominator == 1:
            s = f'{float(abs(x)):,.{casas}f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
            return ('−' if x < 0 else '') + s
    raise AssertionError(f'valor não exato: {x}')
def brl(x): return 'R$ ' + f'{float(F(x)):,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
def minutos(v):
    v = F(v); m = int(v); s = (v - m) * 60; assert s.denominator == 1
    return f'{m} min' + (f' {int(s)} s' if s else '')
def horas(v):
    v = F(v); h = int(v); m = (v - h) * 60; assert m.denominator == 1
    return f'{h} h' + (f' {int(m)} min' if m else '')
def relogio(mins_depois_das_8):
    t = 8 * 60 + int(mins_depois_das_8); h, m = divmod(t, 60)
    return f'{h}h' + (f'{m:02d}' if m else '')

QS = []
def Q(topico, enun, certa, erradas, resol, conceito, fmt=dec):
    vis, pool = {F(certa)}, []
    for v, c in erradas:
        v = F(v)
        if v not in vis: pool.append((v, c)); vis.add(v)
    assert len(pool) >= 4, (enun[:60], pool)
    for v, _ in pool: fmt(v)
    QS.append({'certa': F(certa), 'pool': pool, 'fmt': fmt, 'enunciado': enun, 'resolucao': resol, 'topico': topico, 'conceito': conceito})
def QT(topico, enun, certa, erradas, resol, conceito):
    assert len(erradas) == 4 and certa not in [e for e, _ in erradas]
    QS.append({'texto': ((certa, 'Certa.'), erradas), 'enunciado': enun, 'resolucao': resol, 'topico': topico, 'conceito': conceito})

T_ASS, T_SEQ, T_ESP, T_VERB, T_ARG = 'Associação lógica', 'Raciocínio sequencial', 'Orientação espacial e temporal', 'Raciocínio verbal', 'Negação, equivalência e dedução'
T_OPS, T_MD, T_FR, T_PROP, T_R3, T_PCT, T_EST, T_CONT = 'Inteiros, racionais e potenciação', 'Múltiplos e divisores', 'Frações', 'Razões e divisão proporcional', 'Regra de três', 'Porcentagem, acréscimos e descontos', 'Estatística e gráficos', 'Contagem'

# ---------- Associação lógica (força bruta) ----------
# A1
nomes, cargos, cidades = ['Davi', 'Elisa', 'Gustavo'], ['caixa', 'gerente', 'analista'], ['Serra', 'Vila Velha', 'Cariacica']
sols = []
for cg in itertools.permutations(cargos):
    for cd in itertools.permutations(cidades):
        P = {n: (c, d) for n, c, d in zip(nomes, cg, cd)}
        ok = (P['Davi'][0] != 'gerente' and P['Davi'][1] != 'Serra'
              and all(c == 'analista' for c, d in P.values() if d == 'Vila Velha')
              and P['Elisa'][1] == 'Cariacica'
              and P['Gustavo'][0] != 'analista'
              and all(d != 'Serra' for c, d in P.values() if c == 'gerente'))
        if ok: sols.append(P)
assert len(sols) == 1 and sols[0] == {'Davi': ('analista', 'Vila Velha'), 'Elisa': ('gerente', 'Cariacica'), 'Gustavo': ('caixa', 'Serra')}
QT(T_ASS, 'Davi, Elisa e Gustavo trabalham em uma agência: um é caixa, outro é gerente e outro é analista, e cada um mora em uma cidade diferente: Serra, Vila Velha ou Cariacica. Sabe-se que: Davi não é gerente e não mora na Serra; quem mora em Vila Velha é o analista; Elisa mora em Cariacica; Gustavo não é analista; o gerente não mora na Serra. É correto afirmar que',
   'Gustavo é caixa e mora na Serra.',
   [('Davi é caixa e mora em Vila Velha.', 'Quem mora em Vila Velha é o analista, então Davi (de Vila Velha) é analista.'),
    ('Elisa é analista e mora em Cariacica.', 'O analista mora em Vila Velha, não em Cariacica.'),
    ('Gustavo é gerente e mora na Serra.', 'O gerente não mora na Serra.'),
    ('Davi é analista e mora na Serra.', 'Davi não mora na Serra.')],
   'Elisa mora em Cariacica. Davi não mora na Serra, então mora em Vila Velha e, por isso, é o analista. Sobra a Serra para Gustavo. O gerente não mora na Serra, então o gerente é Elisa e Gustavo é o caixa.',
   'Associação: comece pela pista que fixa alguém de vez (Elisa em Cariacica) e use as negações para eliminar casas numa tabela pessoa × cargo × cidade.')
# A2
pess = ['Paulo', 'Quésia', 'Rita', 'Sílvio', 'Tânia']
sols = []
for o in itertools.permutations(pess):
    p = {n: i for i, n in enumerate(o)}
    if p['Rita'] == p['Paulo'] + 1 and p['Tânia'] == 0 and p['Quésia'] != 4 and p['Sílvio'] < p['Quésia']: sols.append(o)
assert len(sols) == 1 and sols[0] == ('Tânia', 'Sílvio', 'Quésia', 'Paulo', 'Rita')
QT(T_ASS, 'Cinco clientes, Paulo, Quésia, Rita, Sílvio e Tânia, estão em uma fila. Sabe-se que: Rita está imediatamente atrás de Paulo; Tânia é a primeira da fila; Quésia não é a última; Sílvio está à frente de Quésia. O terceiro da fila é',
   'Quésia.',
   [('Paulo.', 'Se Paulo fosse o 3º, Rita seria a 4ª e Quésia e Sílvio ficariam com 2º e 5º: Quésia seria a última, o que é proibido.'),
    ('Rita.', 'Rita só pode ficar logo atrás de Paulo; testando as posições, a dupla Paulo-Rita só cabe em 4º-5º.'),
    ('Sílvio.', 'Sílvio é o 2º: ele precisa estar à frente de Quésia, que ocupa o 3º.'),
    ('Tânia.', 'Tânia é a primeira.')],
   'Tânia é a 1ª. A dupla Paulo-Rita (nessa ordem) pode ficar em 2º-3º, 3º-4º ou 4º-5º. Nas duas primeiras, Quésia e Sílvio ficam com uma posição que inclui a 5ª, e como Sílvio vem antes, Quésia seria a última: proibido. Logo Paulo-Rita = 4º-5º, Sílvio = 2º e Quésia = 3º.',
   'Fila com blocos ("imediatamente atrás"): trate a dupla como um bloco e teste as poucas posições possíveis dele.')
# A3
cli, prod = ['Lucas', 'Marina', 'Nara', 'Otávio'], ['consórcio', 'seguro', 'CDB', 'previdência']
sols = []
for pr in itertools.permutations(prod):
    P = dict(zip(cli, pr))
    if (P['Marina'] not in ('seguro', 'CDB') and [n for n in cli if P[n] == 'previdência'][0] in ('Lucas', 'Otávio')
            and P['Nara'] in ('CDB', 'consórcio') and P['Lucas'] not in ('previdência', 'CDB')): sols.append(P)
assert len(sols) == 1 and sols[0]['Lucas'] == 'seguro'
QT(T_ASS, 'Lucas, Marina, Nara e Otávio contrataram, cada um, um produto diferente: consórcio, seguro, CDB ou previdência. Sabe-se que: Marina não contratou seguro nem CDB; quem contratou previdência foi um dos homens (Lucas ou Otávio); Nara contratou CDB ou consórcio; Lucas não contratou previdência nem CDB. Quem contratou o seguro foi',
   'Lucas.',
   [('Marina.', 'Marina não contratou seguro (pista 1).'), ('Nara.', 'Nara contratou CDB ou consórcio.'), ('Otávio.', 'Otávio contratou a previdência: Lucas não pode.'),
    ('Não é possível determinar.', 'As pistas fecham uma única distribuição.')],
   'Previdência é de Lucas ou Otávio, e Lucas não pode: Otávio. Marina não tem seguro, CDB nem previdência: consórcio. Então Nara (CDB ou consórcio) fica com CDB, e sobra o seguro para Lucas.',
   'Associação: uma pista do tipo "um dos dois" mais uma negação fecha o caso; depois, a eliminação em cadeia resolve o resto.')

# ---------- Raciocínio sequencial ----------
s = [4]
for _ in range(5): s.append(2 * s[-1] - 1)
assert s == [4, 7, 13, 25, 49, 97]
Q(T_SEQ, 'Na sequência 4, 7, 13, 25, 49, …, o próximo termo é',
  97, [(49 + 24, 'Repetiu a última diferença (24); as diferenças dobram.'), (98, 'Só dobrou o termo; a regra é dobrar e tirar 1.'), (99, 'Dobrou e somou 1; a regra é dobrar e tirar 1.'), (95, 'Dobrou e tirou 3.')],
  'Cada termo é o anterior × 2 − 1: 4 → 7 → 13 → 25 → 49 → 97 (as diferenças 3, 6, 12, 24 dobram, e a próxima é 48).',
  'Sequência numérica: olhe as diferenças; se elas não forem constantes, veja se elas mesmas formam um padrão (aqui, dobram).')
pal = 'ESTUDO'; assert pal[(200 - 1) % 6] == 'S'
QT(T_SEQ, 'A palavra ESTUDO é escrita repetidamente, sem espaços: ESTUDOESTUDOESTUDO… A 200ª letra escrita é',
   'S', [('E', 'Contou o resto 2 como se a letra fosse a 1ª do ciclo.'), ('T', 'Contou uma posição a mais.'), ('O', 'Achou que 200 fecha um ciclo; 200 = 6 × 33 + 2.'), ('U', 'Dividiu 200 por 5 em vez de 6.')],
   'O ciclo tem 6 letras. 200 = 6 × 33 + 2: depois de 33 palavras completas (198 letras), a 200ª é a 2ª letra do ciclo: S.',
   'Termo distante num ciclo: divida a posição pelo tamanho do ciclo; o RESTO diz a posição dentro do ciclo (resto 0 = última).')
alf = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'; seq = [0, 3, 7, 12]; assert alf[12 + 6] == 'S' and [alf[i] for i in seq] == list('ADHM')
QT(T_SEQ, 'Considerando o alfabeto oficial de 26 letras, a letra que continua a sequência A, D, H, M, … é',
   'S', [('Q', 'Somou 4 de novo; os saltos aumentam (3, 4, 5, 6).'), ('R', 'Somou 5 de novo; o próximo salto é 6.'), ('T', 'Somou 7.'), ('P', 'Somou 3.')],
   'De A para D pula 3; de D para H, 4; de H para M, 5. O próximo salto é 6: M (13ª) + 6 = S (19ª).',
   'Sequência de letras: numere as letras (A = 1…) e procure o padrão nos saltos, como numa sequência numérica.')

# ---------- Orientação espacial e temporal ----------
dias = ['segunda-feira', 'terça-feira', 'quarta-feira', 'quinta-feira', 'sexta-feira', 'sábado', 'domingo']
ano = next(a for a in range(2020, 2100) if datetime.date(a, 3, 1).weekday() == 3)
d1, d2 = datetime.date(ano, 3, 1), datetime.date(ano, 5, 15); delta = (d2 - d1).days
assert delta == 75 and dias[d2.weekday()] == 'terça-feira'
QT(T_ESP, 'Em certo ano, o dia 1º de março caiu em uma quinta-feira. Nesse mesmo ano, o dia 15 de maio caiu em',
   'uma terça-feira.', [('uma quinta-feira.', 'Achou que as datas se repetem a cada mês; isso não acontece.'), ('uma segunda-feira.', 'Contou 74 dias (esqueceu um dia na passagem de mês).'),
                        ('uma quarta-feira.', 'Contou março com 30 dias; março tem 31.'), ('um domingo.', 'Errou o resto: 75 = 7 × 10 + 5.')],
   'De 1º/3 a 1º/4: 31 dias; de 1º/4 a 1º/5: 30; de 1º/5 a 15/5: 14. Total: 75 dias = 10 semanas + 5 dias. Quinta + 5 dias = terça-feira.',
   'Dia da semana: conte os dias corridos, divida por 7 e avance só o RESTO. Lembre: 30 dias têm abril, junho, setembro e novembro.')
rumos = ['norte', 'leste', 'sul', 'oeste']; r = 0
r = (r + 1) % 4; r = (r + 2) % 4; r = (r - 1) % 4; assert rumos[r] == 'sul'
QT(T_ESP, 'Uma pessoa está de frente para o norte. Ela gira 90° para a direita, depois 180° e, por fim, 90° para a esquerda. Ao final, ela está de frente para o',
   'sul.', [('norte.', 'Os giros não se anulam: 90° à direita, 180° e 90° à esquerda dão, no total, 180°.'), ('leste.', 'Esqueceu o giro de 180°.'),
            ('oeste.', 'Parou antes do último giro.'), ('nordeste.', 'Nenhum giro foi de 45°.')],
   'Norte → (90° à direita) leste → (180°) oeste → (90° à esquerda) sul.',
   'Giros: faça passo a passo, desenhando a rosa dos ventos. Direita = sentido horário (N → L → S → O).')

# ---------- Raciocínio verbal / formação de conceitos ----------
assert 'CAIXA'[::-1] == 'AXIAC' and 'BANCO'[::-1] == 'OCNAB'
QT(T_VERB, 'A palavra CAIXA foi transformada em AXIAC. Seguindo a mesma regra, a palavra BANCO se transforma em',
   'OCNAB.', [('OCBAN.', 'Inverteu só parte da palavra.'), ('ONCAB.', 'Trocou a ordem do N e do C.'), ('BOCNA.', 'Moveu a última letra para o início.'), ('OBNAC.', 'Trocou a ordem do B e do C no meio.')],
   'A regra é escrever a palavra de trás para a frente: C-A-I-X-A → A-X-I-A-C. Assim, B-A-N-C-O → O-C-N-A-B.',
   'Formação de conceitos: descubra a regra no exemplo e confira-a letra por letra antes de aplicar.')

# ---------- Negação, equivalência e dedução (tabela-verdade em Python) ----------
QT(T_ARG, 'A negação da afirmação "Todo cliente é atendido no mesmo dia" é',
   'Algum cliente não é atendido no mesmo dia.',
   [('Nenhum cliente é atendido no mesmo dia.', 'Esse é o contrário extremo, não a negação: basta UM não ser atendido para a frase original ser falsa.'),
    ('Todo cliente não é atendido no mesmo dia.', 'Equivale a "nenhum"; não é a negação de "todo".'),
    ('Algum cliente é atendido no mesmo dia.', 'Isso pode ser verdade junto com a original; não a nega.'),
    ('Nenhum cliente deixa de ser atendido no mesmo dia.', 'Isso diz o mesmo que a original.')],
   'Negar "todo A é B" é mostrar um contraexemplo: "algum A não é B".',
   'Negação de quantificador: todo ↔ algum… não; nenhum ↔ algum.')
imp = lambda p, q: (not p) or q
casos = list(itertools.product([True, False], repeat=2))
neg_ok = lambda f: all(f(p, q) == (not imp(p, q)) for p, q in casos)
assert neg_ok(lambda p, q: p and not q)
for f in [lambda p, q: imp(not p, not q), lambda p, q: (not p) and q, lambda p, q: imp(not q, not p), lambda p, q: (not p) or (not q)]: assert not neg_ok(f)
QT(T_ARG, 'A negação da afirmação "Se a taxa sobe, então o crédito fica mais caro" é',
   'A taxa sobe e o crédito não fica mais caro.',
   [('Se a taxa não sobe, então o crédito não fica mais caro.', 'Negou as duas partes e manteve o "se… então"; a negação do condicional não é outro condicional.'),
    ('A taxa não sobe e o crédito fica mais caro.', 'Negou a parte errada: mantém-se a primeira e nega-se a segunda.'),
    ('Se o crédito não fica mais caro, então a taxa não sobe.', 'Essa é uma EQUIVALENTE da original (contrapositiva), não a negação.'),
    ('A taxa não sobe ou o crédito não fica mais caro.', 'Negou as duas partes e usou "ou"; a negação é "A e não B".')],
   'O condicional "se A, então B" só é falso quando A acontece e B não. Por isso, a negação é "A e não B": a taxa sobe e o crédito não fica mais caro.',
   'Negação do "se A, então B": "A e não B" (mantém a primeira, nega a segunda, troca por "e").')
eq_ok = lambda f: all(f(p, q) == imp(p, q) for p, q in casos)
assert eq_ok(lambda p, q: (not p) or q)
for f in [lambda p, q: imp(q, p), lambda p, q: imp(not p, not q), lambda p, q: p and q, lambda p, q: p or (not q)]: assert not eq_ok(f)
QT(T_ARG, 'Uma afirmação equivalente a "Se Paulo estuda, então é aprovado" é',
   'Paulo não estuda ou é aprovado.',
   [('Se Paulo é aprovado, então estuda.', 'Essa é a recíproca: inverter a ordem muda o sentido.'), ('Se Paulo não estuda, então não é aprovado.', 'Essa é a inversa: negar as duas partes sem inverter muda o sentido.'),
    ('Paulo estuda e é aprovado.', 'O condicional não afirma que Paulo estuda.'), ('Paulo estuda ou não é aprovado.', 'Negou a parte errada.')],
   'Duas equivalentes do "se A, então B": a contrapositiva "se não B, então não A" e "não A ou B". Aqui: "Paulo não estuda ou é aprovado".',
   'Equivalências do "se A, então B": (1) se não B, então não A; (2) não A ou B. A recíproca (se B, então A) NÃO é equivalente.')
quem = ['Rui', 'Sara', 'Tito']; certos = []
for c in quem:
    falas = [c == 'Sara', c != 'Sara', c != 'Tito']
    if sum(falas) == 1: certos.append(c)
assert certos == ['Tito']
QT(T_ARG, 'Um entre Rui, Sara e Tito quebrou a impressora. Perguntados, Rui disse: "Foi a Sara"; Sara disse: "Não fui eu"; Tito disse: "Não fui eu". Sabendo-se que apenas um deles disse a verdade, quem quebrou a impressora foi',
   'Tito.', [('Rui.', 'Se fosse Rui, Sara e Tito diriam a verdade (dois verdadeiros).'), ('Sara.', 'Se fosse Sara, Rui e Tito diriam a verdade (dois verdadeiros).'),
             ('Sara ou Tito, não é possível saber qual.', 'Só uma hipótese deixa exatamente um verdadeiro.'), ('Ninguém, pois as falas se contradizem.', 'A hipótese "foi Tito" é coerente com as pistas.')],
   'Teste cada culpado. Rui: falas F, V, V (2 verdades). Sara: V, F, V (2 verdades). Tito: F, V, F (1 verdade). Só Tito deixa exatamente um verdadeiro.',
   'Verdade/mentira: teste cada hipótese e conte quantas falas ficam verdadeiras; fica a que bate com o enunciado.')

# ---------- Inteiros, racionais e potenciação ----------
v = F((-2) ** 4) - 2 ** 4 + 3 * 2 ** 2 - F(18, 3 ** 2); assert v == 10
Q(T_OPS, 'O valor da expressão (−2)⁴ − 2⁴ + 3 × 2² − 18 ÷ 3² é',
  v, [(F(-16) - 16 + 12 - 2, 'Tratou (−2)⁴ como −16; expoente par com o sinal dentro dos parênteses dá positivo.'), (16 - 16 + 12 - F(18, 3) ** 2, 'Fez (18 ÷ 3)²; a potência vem antes da divisão: 3² = 9.'),
      (16 - 16 + (3 * 2) ** 2 - 2, 'Fez (3 × 2)²; a potência vale só para o 2.'), (16 + 16 + 12 - 2, 'Tratou −2⁴ como +16; sem parênteses, o sinal fica fora: −2⁴ = −16.')],
  '(−2)⁴ = 16; 2⁴ = 16; 3 × 2² = 3 × 4 = 12; 18 ÷ 3² = 18 ÷ 9 = 2. Total: 16 − 16 + 12 − 2 = 10.',
  'Ordem: potência → multiplicação e divisão → soma e subtração. (−2)⁴ = +16, mas −2⁴ = −16.')
v = F(25, 100) * F(12, 10) + F(3, 5) / F(3, 10); assert v == F(23, 10)
Q(T_OPS, 'O valor de 0,25 × 1,2 + 3/5 ÷ 0,3 é',
  v, [(F(3, 10) + F(3, 5) * F(3, 10), 'Multiplicou 3/5 por 0,3 em vez de dividir.'), ((F(3, 10) + F(3, 5)) / F(3, 10), 'Somou antes de dividir (ignorou a ordem das operações).'),
      (F(25, 100) * (F(12, 10) + F(3, 5)) / F(3, 10), 'Multiplicou 0,25 pela soma (ignorou a ordem).'), (3 + 2, 'Errou a vírgula: 0,25 × 1,2 = 0,3, não 3.')],
  '0,25 × 1,2 = 0,3. 3/5 ÷ 0,3 = 0,6 ÷ 0,3 = 2. Soma: 0,3 + 2 = 2,3.',
  'Com decimais e frações, troque tudo para o mesmo formato (3/5 = 0,6) e respeite a ordem: × e ÷ antes de + e −.')

# ---------- Múltiplos e divisores ----------
def mmc(a, b): return a * b // gcd(a, b)
m = mmc(mmc(12, 18), 30); assert m == 180
Q(T_MD, 'Três alarmes tocam, respectivamente, de 12 em 12, de 18 em 18 e de 30 em 30 minutos. Se tocaram juntos às 8h, voltarão a tocar juntos, pela primeira vez, às',
  m, [(6, 'Usou o MDC (6); o reencontro pede o MMC.'), (mmc(12, 18), 'Calculou o MMC só de 12 e 18.'), (mmc(18, 30), 'Calculou o MMC só de 18 e 30.'), (12 * 30, 'Multiplicou 12 por 30; o MMC é menor.')],
  'MMC(12, 18, 30): 12 = 2²·3, 18 = 2·3², 30 = 2·3·5 → 2²·3²·5 = 180 minutos = 3 horas. 8h + 3h = 11h.',
  'Coisas que se repetem e se encontram de novo: MMC. Dividir em partes iguais do maior tamanho: MDC.', relogio)
g = gcd(84, 120); assert g == 12 and 84 // g + 120 // g == 17
Q(T_MD, 'Dois rolos de fita, com 84 m e 120 m, serão cortados em pedaços de mesmo comprimento, o maior possível, sem sobras. O número total de pedaços será',
  17, [(12, 'Esse é o comprimento de cada pedaço, não o número de pedaços.'), (7, 'Contou só os pedaços do rolo de 84 m.'), (10, 'Contou só os pedaços do rolo de 120 m.'), (84 // 6 + 120 // 6, 'Usou um divisor comum (6) que não é o maior.')],
  'MDC(84, 120) = 12 m por pedaço. 84 ÷ 12 = 7 e 120 ÷ 12 = 10: total de 17 pedaços.',
  'MDC: o maior tamanho que divide tudo sem sobra. Depois, divida cada total por ele e some.')

# ---------- Frações ----------
S = F(3000); sobra = S * (1 - F(1, 3)) * (1 - F(1, 4)); assert sobra == 1500
Q(T_FR, 'Uma pessoa gastou 1/3 do salário com aluguel e 1/4 do que restou com alimentação, sobrando R$ 1.500,00. O salário dessa pessoa é de',
  S, [(sobra * F(12, 5), 'Calculou 1/4 do salário inteiro; é 1/4 do que RESTOU.'), (sobra * F(4, 3), 'Desfez só a alimentação.'), (sobra * 3, 'Tratou a sobra como 1/3 do salário.'), (sobra * 4, 'Tratou a sobra como 1/4 do salário.')],
  'Após o aluguel restam 2/3 do salário. A alimentação leva 1/4 disso: sobram 3/4 de 2/3 = 1/2 do salário. 1/2 × S = 1.500 → S = R$ 3.000,00.',
  'Fração "do que restou": multiplique as frações que sobram em cada etapa (2/3 × 3/4).', brl)
t = 1 / (F(1, 6) + F(1, 3)); assert t == 2
Q(T_FR, 'Uma torneira enche um tanque em 6 horas, e outra, em 3 horas. Abertas juntas, as duas enchem o tanque em',
  t, [(F(9, 2), 'Fez a média dos tempos.'), (9, 'Somou os tempos.'), (3, 'Esse é o tempo da torneira mais rápida sozinha; juntas, enchem mais rápido.'), (F(3, 2), 'Dividiu o tempo da mais rápida por 2.')],
  'Em 1 hora, a 1ª enche 1/6 e a 2ª, 1/3 = 2/6. Juntas: 3/6 = 1/2 do tanque por hora → o tanque todo em 2 horas.',
  'Trabalho conjunto: some as frações feitas por hora (1/6 + 1/3) e inverta o resultado.', horas)

# ---------- Razões e divisão proporcional ----------
tot, ks = F(45000), [8, 10, 18]; parte = tot / sum(ks) * 10; assert parte == 12500
Q(T_PROP, 'Uma participação nos lucros de R$ 45.000,00 será dividida entre três agências em partes diretamente proporcionais ao número de funcionários de cada uma: 8, 10 e 18. A agência com 10 funcionários receberá',
  parte, [(tot / 3, 'Dividiu em partes iguais.'), (tot / sum(ks) * 8, 'Essa é a parte da agência com 8 funcionários.'), (tot / sum(ks) * 18, 'Essa é a parte da agência com 18 funcionários.'), (tot / 10, 'Dividiu o total por 10.')],
  'Total de funcionários: 8 + 10 + 18 = 36. Cada funcionário vale 45.000 ÷ 36 = R$ 1.250,00. A agência com 10: 10 × 1.250 = R$ 12.500,00.',
  'Divisão diretamente proporcional: some os pesos, ache o valor de 1 parte e multiplique.', brl)
tot = F(6600); a = tot * F(8, 11); assert a == 4800
Q(T_PROP, 'Um prêmio de R$ 6.600,00 será dividido entre dois funcionários em partes inversamente proporcionais ao número de faltas de cada um no ano: 3 e 8. O funcionário com 3 faltas receberá',
  a, [(tot * F(3, 11), 'Fez a divisão DIRETAMENTE proporcional às faltas.'), (tot / 2, 'Dividiu em partes iguais.'), (tot * F(3, 8), 'Multiplicou o total pela razão 3/8.'), (tot / 5 * 3, 'Dividiu pela diferença das faltas (5).')],
  'Inversamente a 3 e 8 = diretamente a 1/3 e 1/8, ou seja, a 8 e 3. Partes: 8 + 3 = 11 → 6.600 ÷ 11 = 600. Quem tem 3 faltas recebe 8 × 600 = R$ 4.800,00.',
  'Inversamente proporcional: inverta os números (1/3 e 1/8) ou troque-os de lugar, e divida como diretamente proporcional.', brl)

# ---------- Regra de três ----------
t = F(45) * 8 / 6; assert t == 60
Q(T_R3, 'Oito caixas, trabalhando no mesmo ritmo, atendem uma fila em 45 minutos. Com 6 caixas, nesse mesmo ritmo, a mesma fila seria atendida em',
  t, [(F(45) * 6 / 8, 'Fez regra de três direta; menos caixas levam MAIS tempo (inversa).'), (45, 'Achou que o tempo não muda.'), (F(45) * F(5, 4), 'Somou 25% ao tempo porque tirou 25% dos caixas; o certo é multiplicar por 8/6.'), (90, 'Dobrou o tempo.')],
  'Grandezas inversas: 8 × 45 = 6 × t → t = 360 ÷ 6 = 60 minutos.',
  'Regra de três inversa: quando uma grandeza cresce e a outra diminui, multiplique em linha (8 × 45 = 6 × t).', minutos)
n = F(180, 4) * 70; assert n == 3150
Q(T_R3, 'Uma impressora imprime 180 páginas em 4 minutos. Mantido esse ritmo, em 1 hora e 10 minutos ela imprimirá',
  n, [(F(180, 4) * 66, 'Leu 1 h 10 min como 1,1 h = 66 min; são 70 minutos.'), (F(180, 4) * 60, 'Usou só 1 hora.'), (F(180, 4) * 110, 'Leu 1 h 10 min como 110 minutos.'), (180 * 70, 'Esqueceu de dividir por 4 (180 são em 4 minutos).')],
  '180 ÷ 4 = 45 páginas por minuto. 1 h 10 min = 70 minutos. 45 × 70 = 3.150 páginas.',
  'Regra de três direta: converta o tempo para a mesma unidade antes (1 h 10 min = 70 min, não 1,1 h).', lambda v: dec(v) + ' páginas')

# ---------- Porcentagem, acréscimos e descontos ----------
assert F(12, 10) * F(8, 10) == F(96, 100)
QT(T_PCT, 'O preço de um produto aumentou 20% e, em seguida, o novo preço sofreu um desconto de 20%. Em relação ao preço inicial, o preço final',
   'diminuiu 4%.', [('não se alterou.', 'Os 20% do desconto incidem sobre um valor MAIOR, então tiram mais do que o aumento pôs.'), ('aumentou 4%.', 'Errou o sinal: 1,2 × 0,8 = 0,96.'),
                    ('diminuiu 2%.', 'Errou a conta: 1,2 × 0,8 = 0,96, queda de 4%.'), ('diminuiu 20%.', 'Considerou só o desconto.')],
   'Fatores: 1,20 × 0,80 = 0,96 → o preço final é 96% do inicial: diminuiu 4%.',
   'Acréscimos e descontos sucessivos: multiplique os fatores (1 + i) e (1 − d); nunca some ou subtraia as taxas.')
p = F(340) / F(85, 100); assert p == 400
Q(T_PCT, 'Após um desconto de 15%, um produto passou a custar R$ 340,00. O preço antes do desconto era de',
  p, [(F(340) * F(115, 100), 'Somou 15% ao preço com desconto; os 15% foram sobre o preço ANTIGO.'), (340 + 15, 'Somou 15 reais.'), (F(340) * F(85, 100), 'Aplicou outro desconto de 15%.'), (F(340) / F(80, 100), 'Usou 20% em vez de 15%.')],
  'Com 15% de desconto, paga-se 85% do preço: 0,85 × P = 340 → P = 340 ÷ 0,85 = R$ 400,00.',
  'Voltar ao preço original: divida pelo fator (0,85), nunca some a porcentagem ao preço novo.', brl)

# ---------- Estatística e gráficos ----------
d = [2, 4, 6, 8, 10]; mm = F(sum(d), 5); dm = sum(abs(x - mm) for x in d) / 5; assert dm == F(12, 5)
Q(T_EST, 'O desvio médio do conjunto de dados 2, 4, 6, 8 e 10 é',
  dm, [(0, 'Somou os desvios com sinal; eles sempre se anulam. O desvio médio usa os valores em módulo.'), (mm, 'Essa é a média.'), (8, 'Essa é a amplitude (e também a variância populacional).'), (12, 'Somou os desvios em módulo e não dividiu por 5.')],
  'Média = 30 ÷ 5 = 6. Desvios em módulo: 4, 2, 0, 2, 4 → soma 12. Desvio médio = 12 ÷ 5 = 2,4.',
  'Desvio médio = média dos desvios em MÓDULO em relação à média (sem elevar ao quadrado).')
c = F(144, 360) * 600; assert c == 240
Q(T_EST, 'Em um gráfico de setores que representa a preferência de 600 clientes, o setor "Pix" corresponde a um ângulo central de 144°. O número de clientes que preferem o Pix é',
  c, [(144, 'Respondeu o ângulo, não o número de clientes.'), (40, 'Respondeu a porcentagem (40%), não o número de clientes.'), (F(144, 1000) * 600, 'Tratou 144° como 14,4%.'), (600 - c, 'Esses são os clientes que NÃO preferem o Pix.')],
  'O círculo todo (360°) são os 600 clientes. 144 ÷ 360 = 0,4 = 40%. 40% de 600 = 240 clientes.',
  'Gráfico de setores: ângulo ÷ 360° = fração do total.')

# ---------- Contagem ----------
n = 26 * 25 * 24 * 10 * 10; assert n == 1560000
Q(T_CONT, 'Um código de acesso é formado por 3 letras distintas (do alfabeto de 26 letras) seguidas de 2 algarismos, que podem se repetir. O número de códigos possíveis é',
  n, [(26 ** 3 * 100, 'Permitiu repetir as letras; elas são distintas.'), (26 * 25 * 24 * 10 * 9, 'Não deixou repetir os algarismos; eles podem se repetir.'), (comb(26, 3) * 100, 'Usou combinação; num código a ordem importa.'), (26 * 25 * 24 + 100, 'Somou as etapas; etapas sucessivas se multiplicam.')],
  'Letras: 26 × 25 × 24 = 15.600. Algarismos: 10 × 10 = 100. Total: 15.600 × 100 = 1.560.000.',
  'Princípio multiplicativo: etapas sucessivas (E) se multiplicam. Sem repetição, cada escolha tem uma opção a menos.')
n = factorial(4) * 2; assert n == 48
Q(T_CONT, 'De quantas maneiras 5 pessoas podem se sentar em 5 cadeiras enfileiradas, se duas delas, Ana e Beto, devem ficar juntas?',
  n, [(factorial(5), 'Ignorou a restrição.'), (factorial(4), 'Esqueceu que Ana e Beto podem trocar de lugar entre si (× 2).'), (factorial(5) - n, 'Essas são as maneiras em que eles ficam SEPARADOS.'), (comb(5, 2), 'Usou combinação de 5 tomados 2 a 2.')],
  'Trate Ana e Beto como um bloco: são 4 "elementos" → 4! = 24 filas. Dentro do bloco, eles podem trocar: × 2. Total: 48.',
  'Elementos juntos: amarre-os num bloco, permute os blocos e multiplique pelas permutações dentro do bloco.')
n = comb(5, 2) * comb(4, 1) + comb(5, 3); assert n == 50
Q(T_CONT, 'Uma comissão de 3 pessoas será escolhida entre 5 gerentes e 4 analistas. O número de comissões com pelo menos 2 gerentes é',
  n, [(comb(5, 2) * comb(4, 1), 'Contou só as comissões com exatamente 2 gerentes; "pelo menos 2" inclui as de 3.'), (comb(9, 3), 'Contou todas as comissões, sem a restrição.'), (comb(5, 3), 'Contou só as comissões com 3 gerentes.'),
      (comb(5, 2) * comb(4, 1) * comb(5, 3), 'Multiplicou os dois casos; casos alternativos (OU) se somam.')],
  'Exatamente 2 gerentes: C(5,2) × C(4,1) = 10 × 4 = 40. Três gerentes: C(5,3) = 10. Pelo menos 2: 40 + 10 = 50.',
  'Combinação (a ordem não importa: comissão). "Pelo menos": separe em casos e SOME (princípio aditivo).')
assert len(QS) == 30

def escolher(q, L):
    k = 'ABCDE'.index(L)
    if 'texto' in q:
        certa, err = q['texto']; e = list(err); return e[:k] + [certa] + e[k:]
    ab = sorted([x for x in q['pool'] if x[0] < q['certa']], key=lambda x: -x[0])
    ac = sorted([x for x in q['pool'] if x[0] > q['certa']], key=lambda x: x[0])
    if len(ab) < k or len(ac) < 4 - k: return None
    return sorted(ab[:k] + [(q['certa'], 'Certa.')] + ac[:4 - k], key=lambda x: x[0])
for q in QS: q['_opc'] = [L for L in 'ABCDE' if escolher(q, L)]
for t in range(2000000):
    rng.shuffle(QS)
    letras = [rng.choice(q['_opc']) for q in QS]
    u = Counter(letras)
    if len(u) == 5 and min(u.values()) >= 5 and max(u.values()) <= 7 and max(len(list(x)) for _, x in itertools.groupby(letras)) <= 2: break
else: raise AssertionError([q['_opc'] for q in QS])
for q, L in zip(QS, letras):
    vals = escolher(q, L); fmt = q.get('fmt')
    alts = {X: (fmt(v) + '.' if fmt else v) for X, (v, _) in zip('ABCDE', vals)}
    q.update({'alternativas': alts, 'gabarito': L,
              'comentarios': {X: (c if c != 'Certa.' else 'Certa: ' + q['resolucao']) for X, (_, c) in zip('ABCDE', vals)},
              'materia': MRL, 'habilidade': 'resolver problema',
              'videoaula': {'busca': q['topico'] + ' questões FCC resolvidas', 'canais': []}})
    for k in ('certa', 'pool', 'fmt', '_opc', 'texto'): q.pop(k, None)
for q in QS: assert len(set(q['alternativas'].values())) == 5, q['enunciado'][:60]
print(len(QS), Counter(letras), ''.join(letras))

ARQ = 'banestes-mrl-completo.json'
with open(CONTEUDO + ARQ, 'w') as f:
    f.write(json.dumps({'tema': TEMA, 'banca': 'FCC', 'materia': MRL, 'questoes': QS,
        'fontes': ['Edital Banestes 2026 (FCC), Anexo IV, Matemática e Raciocínio Lógico: relações arbitrárias; raciocínio verbal, matemático e sequencial; orientação espacial e temporal; formação de conceitos; processo lógico de hipóteses a conclusões; inteiros e racionais; múltiplos e divisores; frações; razões, proporções, divisão proporcional, regra de três e porcentagem; noções de estatística (inclusive desvio médio e gráficos de setores); contagem',
                   'Lógica conferida por força bruta (itertools) e tabelas-verdade, datas por datetime e contas com frações exatas, em Python']}, ensure_ascii=False, indent=1) + '\n')
cx = json.load(open(CONTEUDO + 'caixa.json'))
iid = 'banestes-mrl-completo-v1'
if iid not in {i['id'] for i in cx['itens']}:
    cx['itens'].append({'id': iid, 'tipo': 'simulado', 'titulo': TEMA,
        'descricao': 'Cobre cada item do edital de Matemática/RL: associação lógica, sequências, orientação espacial e temporal, raciocínio verbal, negação e equivalência, verdade/mentira, expressões e potências, MMC/MDC, frações, divisão proporcional, regra de três, porcentagem, desvio médio, gráfico de setores e contagem.',
        'arquivo': ARQ, 'data': HOJE})
with open(CONTEUDO + 'caixa.json', 'w') as f:
    f.write(json.dumps(cx, ensure_ascii=False, indent=2))
