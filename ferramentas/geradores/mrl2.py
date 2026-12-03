"""Matemática e Raciocínio Lógico, nível 2 (médio: aplicação): uma ou
duas questões diretas para cada item do edital Banestes 2026 (FCC). Contas em
Python (fractions, math, itertools); lógica por tabela-verdade."""
import json, random, sys, math, itertools
from fractions import Fraction as F
from collections import Counter

rng = random.Random(2122)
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

# ===== Nível 2 (médio: aplicação). Mais peso no que ele errou no nível 1 (02/12):
# orientação espacial, "se… então" (equivalência e negação), regra de três composta,
# gráfico de setores, tabela e contagem com/sem ordem.
import datetime

# ================= LÓGICA: estrutura de relações =================
nomes, cidades, prods = ['Ana', 'Bia', 'Caio'], ['Vitória', 'Serra', 'Vila Velha'], ['CDB', 'poupança', 'consórcio']
sols = []
for c in itertools.permutations(cidades):
    for p in itertools.permutations(prods):
        C, P = dict(zip(nomes, c)), dict(zip(nomes, p))
        if C['Ana'] == 'Vitória' or P['Ana'] == 'CDB': continue
        if P['Caio'] != 'consórcio' or C['Bia'] != 'Vitória': continue
        if any(C[n] == 'Serra' and P[n] != 'poupança' for n in nomes): continue
        sols.append((C, P))
assert len(sols) == 1 and sols[0][0]['Caio'] == 'Vila Velha' and sols[0][1]['Bia'] == 'CDB'
QT('Associação lógica',
   'Ana, Bia e Caio abriram contas em agências diferentes (Vitória, Serra e Vila Velha) e cada um contratou um produto diferente (CDB, poupança e consórcio). Sabe-se que: Ana não abriu conta em Vitória nem contratou CDB; quem abriu conta na Serra contratou poupança; Caio contratou consórcio; Bia abriu conta em Vitória. É correto concluir que',
   [('Caio abriu conta em Vila Velha.', 'Certa: Bia = Vitória; Ana não fez CDB nem consórcio (é do Caio) → poupança → Serra; sobra Vila Velha para Caio.'),
    ('Ana contratou CDB.', 'O enunciado diz que Ana NÃO contratou CDB.'),
    ('Bia contratou poupança.', 'Poupança é de quem está na Serra; Bia está em Vitória.'),
    ('Caio abriu conta na Serra.', 'Quem está na Serra contratou poupança; Caio contratou consórcio.'),
    ('Ana abriu conta em Vila Velha.', 'Ana contratou poupança, e poupança é de quem está na Serra.')],
   'Bia = Vitória. Caio = consórcio. Ana não é CDB → Ana = poupança → Ana = Serra. Sobram: Caio = Vila Velha; Bia = CDB.',
   'Com duas características (agência e produto), use uma tabela para cada par e cruze as pistas: uma pista do tipo "quem está em X fez Y" amarra as duas tabelas.')

seq = [2, 4, 3, 6, 5, 10, 9]
assert all(seq[i + 1] == seq[i] * 2 for i in range(0, 6, 2)) and all(seq[i + 1] == seq[i] - 1 for i in range(1, 6, 2))
Q('Sequências', 'Na sequência 2, 4, 3, 6, 5, 10, 9, …, o próximo termo é', 18,
  [(8, 'Subtraiu 1: depois de "−1" vem "×2".'), (11, 'Somou 2.'), (13, 'Somou 4.'), (16, 'Não sai do padrão.'), (20, 'Dobrou o 10, não o 9.')],
  'O padrão alterna ×2 e −1: 2 →×2→ 4 →−1→ 3 →×2→ 6 →−1→ 5 →×2→ 10 →−1→ 9 →×2→ 18.',
  'Quando as diferenças não formam padrão, teste operações alternadas (×2, −1, ×2, −1…).')

QT('Sequências', 'Na sequência AZ, BY, CX, DW, …, o próximo termo é',
   [('EV.', 'Certa: a 1ª letra avança (A, B, C, D, E) e a 2ª volta do fim (Z, Y, X, W, V).'),
    ('EW.', 'Avançou a 1ª letra, mas não voltou a 2ª.'),
    ('FV.', 'Pulou uma letra na 1ª posição.'),
    ('DV.', 'Não avançou a 1ª letra.'),
    ('EU.', 'Voltou duas letras na 2ª posição.')],
   'Primeira letra: A, B, C, D, E (para frente). Segunda: Z, Y, X, W, V (para trás). Próximo: EV.',
   'Em pares de letras, olhe cada posição separadamente: uma pode andar para frente e a outra para trás.')

# ================= ORIENTAÇÃO TEMPORAL E ESPACIAL (reforço) =================
assert datetime.date(2022, 3, 1).weekday() == 1 and datetime.date(2022, 4, 1).weekday() == 4  # terça → sexta
QT('Orientação temporal', 'Em certo ano, 1º de março caiu em uma terça-feira. Nesse ano, 1º de abril caiu em uma',
   [('sexta-feira.', 'Certa: março tem 31 dias; 31 = 4 semanas + 3 dias; terça + 3 = sexta.'),
    ('terça-feira.', 'Só cairia no mesmo dia se o mês tivesse 28 dias.'),
    ('quinta-feira.', 'Contou março com 30 dias (sobra 2).'),
    ('sábado.', 'Contou 4 dias de sobra.'),
    ('quarta-feira.', 'Contou 1 dia de sobra.')],
   'De 1º/3 a 1º/4 são 31 dias; 31 ÷ 7 = 4 semanas e resto 3 → terça + 3 = sexta.',
   'Para saber o dia da semana, conte os dias entre as datas e use só o resto da divisão por 7. Março, maio, julho, agosto, outubro, dezembro e janeiro têm 31 dias.')

QT('Orientação espacial', 'Uma pessoa está de frente para o sul. Ela gira 270° no sentido horário. Agora ela está de frente para o',
   [('leste.', 'Certa: no sentido horário, sul → oeste (90°) → norte (180°) → leste (270°).'),
    ('oeste.', 'Girou só 90°.'),
    ('norte.', 'Girou só 180°.'),
    ('sul.', 'Girou 360°: volta ao início.'),
    ('sudeste.', 'Giros de 90° em 90° não param em direção intermediária.')],
   'Sentido horário: N → L → S → O → N. Partindo do sul, cada 90° avança uma: O (90°), N (180°), L (270°).',
   'Gire de 90 em 90 graus e conte os passos. 270° no horário é o mesmo que 90° no anti-horário.')

pos = (0, 0)
for dx, dy in [(0, 3), (4, 0), (0, -3)]: pos = (pos[0] + dx, pos[1] + dy)
assert pos == (4, 0)
QT('Orientação espacial',
   'Um carro anda 3 km para o norte, vira à direita e anda 4 km, vira à direita outra vez e anda 3 km. Em relação ao ponto de partida, o carro está a',
   [('4 km a leste.', 'Certa: o norte e o sul (3 km cada) se anulam; sobram os 4 km a leste.'),
    ('4 km a oeste.', 'Virar à direita indo para o norte leva para o LESTE.'),
    ('10 km ao norte.', 'Somou todos os trechos: o último trecho volta para o sul.'),
    ('3 km ao sul.', 'Ficou só com o último trecho: o norte e o sul (3 km cada) se anulam.'),
    ('5 km a nordeste.', 'Seria o caso se não houvesse o último trecho de 3 km para o sul.')],
   'Norte 3 → direita = leste 4 → direita = sul 3. Norte e sul se cancelam; posição final: 4 km a leste.',
   'Desenhe o caminho: indo para o norte, "direita" é leste; indo para o leste, "direita" é sul.')

pos = (0, 0)
for dx, dy in [(0, 2), (3, 0), (0, -5), (-3, 0)]: pos = (pos[0] + dx, pos[1] + dy)
assert pos == (0, -3)
QT('Orientação espacial',
   'Saindo da agência, um cliente anda 2 quarteirões para o norte, 3 para o leste, 5 para o sul e 3 para o oeste. Ele está',
   [('3 quarteirões ao sul da agência.', 'Certa: leste e oeste se anulam; norte 2 − sul 5 = 3 ao sul.'),
    ('3 quarteirões ao norte da agência.', 'Inverteu: andou mais para o sul (5) que para o norte (2).'),
    ('na própria agência.', 'Leste e oeste se anulam, mas norte e sul não (2 ≠ 5).'),
    ('6 quarteirões a leste da agência.', 'Somou leste e oeste em vez de anular.'),
    ('13 quarteirões da agência.', 'Somou todos os trechos.')],
   'Leste 3 − oeste 3 = 0; norte 2 − sul 5 = −3 → 3 quarteirões ao sul.',
   'Separe os movimentos em dois eixos (norte–sul e leste–oeste) e faça o saldo de cada um.')

ang = abs(30 * 2 + 0.5 * 30 - 6 * 30)
assert ang == 105
Q('Orientação espacial', 'Às 2h30, o menor ângulo formado pelos ponteiros de um relógio mede', 105,
  [(90, 'Contou 3 "casas" de 30°, esquecendo que às 2h30 o ponteiro das horas está entre o 2 e o 3.'), (120, 'Contou 4 casas: o ponteiro das horas já andou meia casa.'),
   (150, 'Somou 75° + 75°: subtraia as posições (180° − 75°).'), (75, 'Essa é só a posição do ponteiro das horas.'), (135, 'Não sai da conta.')],
  'Minutos no 6: 180°. Horas: 2 × 30° + 30 min × 0,5° = 75°. Diferença: 180° − 75° = 105°.',
  'Relógio: cada número vale 30°. O ponteiro das horas anda 0,5° por minuto; o dos minutos, 6° por minuto.', sufixo='°')

QT('Formação de conceitos', 'No grupo CDB, LCI, LCA, ação e poupança, o produto que NÃO pertence ao mesmo conceito dos demais é',
   [('ação.', 'Certa: é renda variável; os outros são renda fixa.'),
    ('CDB.', 'CDB é renda fixa.'), ('LCI.', 'LCI é renda fixa.'), ('LCA.', 'LCA é renda fixa.'), ('poupança.', 'Poupança é renda fixa.')],
   'CDB, LCI, LCA e poupança têm a remuneração definida na contratação (renda fixa); a ação não tem rendimento combinado (renda variável).',
   'Ache o critério que une quase todos (aqui: renda fixa) e o elemento que o quebra.')

# ================= LÓGICA: "se… então" (reforço) =================
assert tab(lambda p, q: (not p) or q) == tab(lambda p, q: not p or q)
QT('Equivalência do "se… então"', 'Uma frase logicamente equivalente a "Se o cliente tem conta, então recebe o cartão" é',
   [('O cliente não tem conta ou recebe o cartão.', 'Certa: p → q ≡ ~p ∨ q ("nega a primeira, OU, mantém a segunda").'),
    ('O cliente tem conta e recebe o cartão.', 'Afirma as duas; a condicional não afirma nenhuma.'),
    ('Se o cliente recebe o cartão, então tem conta.', 'É a recíproca: não é equivalente.'),
    ('O cliente tem conta ou não recebe o cartão.', 'Negou a parte errada: é ~p ∨ q que vale.'),
    ('O cliente tem conta e não recebe o cartão.', 'Essa é a NEGAÇÃO da frase.')],
   'p → q é falsa só quando p é V e q é F. "Não p ou q" é falsa exatamente no mesmo caso: são equivalentes.',
   'Duas formas equivalentes de p → q: a contrapositiva (~q → ~p) e o "ou" (~p ∨ q). Recíproca e inversa NÃO são.')

QT('Equivalência do "se… então"', 'Uma frase logicamente equivalente a "Se o boleto foi pago, então o nome não está no cadastro de inadimplentes" é',
   [('Se o nome está no cadastro de inadimplentes, então o boleto não foi pago.', 'Certa: contrapositiva (inverte a ordem e nega as duas partes).'),
    ('Se o boleto não foi pago, então o nome está no cadastro de inadimplentes.', 'É a inversa (só negou): não é equivalente.'),
    ('Se o nome não está no cadastro de inadimplentes, então o boleto foi pago.', 'É a recíproca (só inverteu): não é equivalente.'),
    ('O boleto foi pago e o nome está no cadastro de inadimplentes.', 'Essa é a negação.'),
    ('O boleto não foi pago e o nome não está no cadastro de inadimplentes.', 'Afirma duas coisas que a frase não afirma.')],
   'p = "o boleto foi pago"; q = "o nome não está no cadastro". Contrapositiva ~q → ~p: "se o nome ESTÁ no cadastro, o boleto NÃO foi pago".',
   'Contrapositiva: troque de lugar E negue as duas. Cuidado com a parte que já vem negada: negar "não está" dá "está".')

assert tab(lambda p, q: not ((not p) or q)) == tab(lambda p, q: p and (not q))
QT('Negação do "se… então"', 'A negação de "Se o boleto vence hoje, então pago pelo aplicativo" é',
   [('O boleto vence hoje e não pago pelo aplicativo.', 'Certa: ~(p → q) ≡ p ∧ ~q.'),
    ('Se o boleto não vence hoje, então não pago pelo aplicativo.', 'É a inversa, não a negação.'),
    ('Se o boleto vence hoje, então não pago pelo aplicativo.', 'A negação de uma condicional não é outra condicional.'),
    ('O boleto não vence hoje ou pago pelo aplicativo.', 'Isso é EQUIVALENTE à frase (~p ∨ q).'),
    ('O boleto não vence hoje e não pago pelo aplicativo.', 'Negou as duas partes; a primeira se mantém.')],
   'A condicional só falha quando a primeira parte acontece e a segunda não: "vence hoje E não pago pelo aplicativo".',
   'Negar "se p, então q": mantenha p, troque por "e", negue q. O "se… então" some.')

QT('Valor lógico do "se… então"', 'Considere a proposição: "Se 2 + 2 = 5, então Vitória é a capital do Espírito Santo." Ela é',
   [('verdadeira, porque a primeira parte é falsa.', 'Certa: condicional com antecedente falso é sempre verdadeira.'),
    ('falsa, porque 2 + 2 não é 5.', 'A condicional só é falsa com antecedente V e consequente F.'),
    ('falsa, porque as duas partes não têm relação.', 'Em lógica, o valor depende só dos valores das partes, não do assunto.'),
    ('verdadeira, porque a segunda parte é verdadeira e a primeira também.', 'A primeira parte é falsa.'),
    ('sem valor lógico, porque mistura matemática e geografia.', 'É uma proposição: tem valor V ou F.')],
   'p = "2 + 2 = 5" (F); q = "Vitória é a capital do ES" (V). F → V = V. (F → qualquer coisa = V.)',
   'p → q só é falsa em um caso: V → F. Antecedente falso deixa a condicional verdadeira.')

QT('Argumento válido', 'Considere: "Se chove, a rua fica molhada" e "A rua não está molhada". Conclui-se corretamente que',
   [('não choveu.', 'Certa: se tivesse chovido, a rua estaria molhada (modus tollens).'),
    ('choveu.', 'Contradiz as premissas.'),
    ('a rua está seca porque fez sol.', 'O sol não aparece nas premissas.'),
    ('pode ter chovido.', 'Se chovesse, a rua estaria molhada; ela não está.'),
    ('a rua ficará molhada.', 'As premissas dizem que ela não está.')],
   'p → q; ~q; logo ~p (modus tollens). É a contrapositiva em ação: se a rua não está molhada, não choveu.',
   'Válidos: p → q e p ⟹ q (modus ponens); p → q e ~q ⟹ ~p (modus tollens). Inválido: p → q e q ⟹ p.')

assert tab(lambda p, q: not (p or q)) == tab(lambda p, q: (not p) and (not q))
QT('Negação de "ou"', 'A negação de "Ana estuda ou trabalha" é',
   [('Ana não estuda e não trabalha.', 'Certa: ~(p ∨ q) ≡ ~p ∧ ~q.'),
    ('Ana não estuda ou não trabalha.', 'Manteve o "ou": negando "ou" vira "e".'),
    ('Ana estuda e trabalha.', 'Não negou as partes.'),
    ('Se Ana estuda, então não trabalha.', 'Outra estrutura; não é a negação.'),
    ('Ana não estuda e trabalha.', 'Negou só uma parte.')],
   'De Morgan: negar "ou" → negar as duas e trocar por "e".',
   '"e" ↔ "ou" na negação; as partes são sempre negadas.')

QT('Negação de "algum"', 'A negação de "Algum cliente reclamou do atendimento" é',
   [('Nenhum cliente reclamou do atendimento.', 'Certa: "algum" nega com "nenhum".'),
    ('Algum cliente não reclamou do atendimento.', 'Pode ser verdade junto com a original.'),
    ('Todo cliente reclamou do atendimento.', 'É mais forte que a original, não a negação.'),
    ('Todo cliente não reclamou, exceto um.', 'Não é forma de negação.'),
    ('Pelo menos um cliente reclamou do atendimento.', 'É a mesma frase com outras palavras.')],
   '"Algum A é B" é falsa só quando nenhum A é B.',
   '"Todo" ↔ "algum… não"; "algum" ↔ "nenhum".')

# ================= NÚMEROS =================
assert 2 ** 3 - F((3 - 5) ** 2, 2) == 6
Q('Expressões numéricas', 'O valor de 2³ − (3 − 5)² ÷ 2 é', 6,
  [(10, 'Fez (3 − 5)² = −4: quadrado de negativo é positivo.'), (2, 'Fez (8 − 4) ÷ 2: a divisão vem antes da subtração.'), (4, 'Não dividiu 4 por 2.'),
   (7, 'Não sai da conta.'), (12, 'Não sai da conta.')],
  '2³ = 8; (3 − 5)² = (−2)² = 4; 4 ÷ 2 = 2; 8 − 2 = 6.',
  'Ordem: parênteses → potências → × e ÷ → + e −. Quadrado de número negativo é positivo.')

assert math.lcm(4, 6, 8) == 24
QT('MMC', 'Um paciente toma três remédios: um a cada 4 horas, outro a cada 6 horas e outro a cada 8 horas. Se tomou os três juntos às 6h, voltará a tomá-los juntos às',
   [('6h do dia seguinte.', 'Certa: MMC(4, 6, 8) = 24 horas.'),
    ('18h do mesmo dia.', 'Somou 12 horas: 12 é múltiplo de 4 e 6, mas não de 8.'),
    ('8h do dia seguinte.', 'Não sai da conta.'),
    ('14h do mesmo dia.', 'Somou 8 horas: não é múltiplo de 6.'),
    ('0h do dia seguinte.', 'Somou 18 horas: não é múltiplo de 4 nem de 8.')],
   'MMC(4, 6, 8) = 24 → 6h + 24h = 6h do dia seguinte.',
   '"Voltar a coincidir" → MMC dos intervalos.')

assert math.gcd(180, 240) == 60
Q('MDC', 'Uma loja tem 180 balas e 240 pirulitos e quer montar o maior número possível de saquinhos iguais, sem sobrar nada. O número de saquinhos é', 60,
  [(30, 'É divisor comum, mas não o maior.'), (20, 'É divisor comum, mas não o maior.'), (7, 'Essa é a quantidade de doces em cada saquinho (3 + 4).'),
   (420, 'Somou os doces.'), (720, 'Esse é o MMC.')],
  'MDC(180, 240) = 60 saquinhos, cada um com 3 balas e 4 pirulitos.',
  'Repartir em grupos iguais, do maior número possível, sem sobra → MDC.')

assert len([d for d in range(1, 73) if 72 % d == 0]) == 12
Q('Múltiplos e divisores', 'Quantos divisores naturais tem o número 72?', 12,
  [(7, 'Somou (3 + 1) + (2 + 1): é para multiplicar.'), (5, 'Somou os expoentes (3 + 2).'), (10, 'Esqueceu o 1 e o 72.'),
   (6, 'Não sai da conta: multiplique (3 + 1) × (2 + 1).'), (72, 'Contou até o número.')],
  '72 = 2³ × 3² → (3 + 1) × (2 + 1) = 12 divisores.',
  'Nº de divisores: fatore, some 1 a cada expoente e multiplique os resultados.')

assert -350 + 500 - 2 * 120 == -90
Q('Números inteiros', 'Uma conta estava com saldo de −R$ 350,00. O cliente depositou R$ 500,00 e pagou dois boletos de R$ 120,00 cada. O saldo final é', -90,
  [(-590, 'Esqueceu o depósito: −350 − 240.'), (30, 'Pagou só um boleto: −350 + 500 − 120.'), (90, 'Errou o sinal: o saldo continua negativo.'),
   (150, 'Esqueceu os boletos.'), (-350, 'Não mexeu no saldo.')],
  '−350 + 500 = 150; 150 − 2 × 120 = 150 − 240 = −90.',
  'Saldo negativo: depósitos somam, pagamentos subtraem; acompanhe o sinal a cada passo.', fmt=lambda v: ('−' if v < 0 else '') + brl(abs(v)))

assert 1 - F(1, 3) - F(1, 4) == F(5, 12) and F(1500) / F(5, 12) == 3600
Q('Frações', 'Um cliente gasta 1/3 do salário com aluguel e 1/4 com alimentação, e ainda sobram R$ 1.500,00. O salário é', 3600,
  [(F(1500) / F(7, 12), 'Usou 7/12 (o que se gasta) como a parte que sobra.'), (6000, 'Achou que sobra 1/4.'), (4500, 'Achou que sobra 1/3.'),
   (1800, 'Não sai da conta.'), (2400, 'Não sai da conta.')],
  'Gasta 1/3 + 1/4 = 7/12; sobram 5/12 = 1.500 → 1/12 = 300 → salário = 12 × 300 = 3.600.',
  'Some as frações gastas, ache a fração que sobra e iguale ao valor que sobra.', fmt=brl)

# ================= PROPORÇÕES =================
partes = [F(1, 2), F(1, 4)]; k = F(900) / sum(partes); assert k * partes[0] == 600
Q('Divisão proporcional', 'Um prêmio de R$ 900,00 será dividido entre dois funcionários em partes inversamente proporcionais ao número de faltas: 2 e 4. Quem faltou menos recebe', 600,
  [(300, 'Fez como diretamente proporcional: aí quem falta menos receberia menos (essa é a parte de quem faltou MAIS).'), (450, 'Dividiu ao meio.'),
   (225, 'Não sai da conta.'), (675, 'Não sai da conta.'), (750, 'Não sai da conta.')],
  'Inversamente a 2 e 4 = diretamente a 1/2 e 1/4 = 2 : 1. São 3 partes de 300: quem faltou menos fica com 600.',
  'Inversamente proporcional a a e b = diretamente proporcional a 1/a e 1/b: quem tem MENOS falta recebe MAIS.', fmt=brl)

assert F(6 * 8 * 15, 10 * 6) == 12
Q('Regra de três composta', 'Seis operários, trabalhando 8 horas por dia, fazem uma obra em 15 dias. Dez operários, trabalhando 6 horas por dia, farão a mesma obra em', 12,
  [(9, 'Considerou só os operários (15 × 6 ÷ 10): esqueceu que as horas por dia diminuíram.'), (15, 'Não mudou nada.'),
   (20, 'Considerou só as horas por dia (15 × 8 ÷ 6): esqueceu que há mais operários.'), (25, 'Tratou operários como direta (15 × 10 ÷ 6).'), (10, 'Não sai da conta.')],
  'Mesma obra: operários × horas/dia × dias fica fixo. 6 × 8 × 15 = 720 → 720 ÷ (10 × 6) = 12 dias.',
  'Na composta, compare a incógnita com CADA grandeza: mais operários → menos dias (inversa); menos horas por dia → mais dias (inversa).', sufixo=' dias')
assert F(6 * 15, 10) == 9 and F(8 * 15, 6) == 20 and F(15 * 10, 6) == 25

assert F(9000, 3 * 5) * 4 * 3 == 7200
Q('Regra de três composta', 'Três impressoras iguais imprimem 9.000 folhas em 5 dias. Quatro dessas impressoras, em 3 dias, imprimirão', 7200,
  [(5400, 'Considerou só os dias (9.000 × 3/5).'), (12000, 'Considerou só as impressoras (9.000 × 4/3).'), (9000, 'Não mudou nada.'),
   (6000, 'Não sai da conta.'), (15000, 'Não sai da conta.')],
  'Cada impressora faz 9.000 ÷ (3 × 5) = 600 folhas por dia → 4 × 3 × 600 = 7.200.',
  'Composta: ache a "taxa unitária" (por impressora por dia) e multiplique pela nova situação.', sufixo=' folhas')

assert F(2800 - 2500, 2500) == F(12, 100)
Q('Porcentagem', 'Um salário passou de R$ 2.500,00 para R$ 2.800,00. O aumento percentual foi de', 12,
  [(F(1071, 100), 'Dividiu por 2.800 (o valor novo): a base é o valor ANTIGO.'), (3, 'Usou a diferença em centenas.'), (30, 'Copiou os R$ 300 como se fosse %.'),
   (15, 'Não sai da conta.'), (112, 'Esse é o fator (112%), não o aumento.')],
  'Aumento = 300; 300 ÷ 2.500 = 0,12 = 12%.',
  'Variação % = (novo − antigo) ÷ ANTIGO.', sufixo='%')

assert 1 - F(8, 10) * F(9, 10) == F(28, 100)
Q('Acréscimos e descontos', 'Um produto teve dois descontos sucessivos: 20% e depois 10%. O desconto total equivale a', 28,
  [(30, 'Somou as taxas: o 2º desconto é sobre um preço já menor.'), (2, 'Multiplicou as taxas (0,2 × 0,1).'), (72, 'Esse é o que SOBRA (0,8 × 0,9).'),
   (25, 'Não sai da conta.'), (15, 'Fez a média das taxas.')],
  'Fatores: 0,8 × 0,9 = 0,72 → sobra 72% → desconto total de 28%.',
  'Descontos sucessivos: multiplique (1 − d₁)(1 − d₂); o desconto total é 1 menos esse produto.', sufixo='%')

assert F(30, 100) * F(40, 100) == F(12, 100)
Q('Porcentagem', 'Em uma agência, 30% dos clientes têm cartão de crédito e, desses, 40% pagam a fatura pelo Pix. Em relação ao total de clientes, os que pagam a fatura pelo Pix são', 12,
  [(70, 'Somou 30 + 40.'), (10, 'Subtraiu 40 − 30.'), (40, 'Esse é o percentual DENTRO do grupo com cartão.'), (35, 'Fez a média.'), (18, 'Não sai da conta.')],
  '40% de 30% = 0,4 × 0,3 = 0,12 = 12% do total.',
  '"x% de y%": multiplique as porcentagens (como frações).', sufixo='%')

# ================= ESTATÍSTICA =================
notas = {5: 2, 7: 5, 8: 3}; med = F(sum(k * v for k, v in notas.items()), sum(notas.values())); assert med == F(69, 10)
Q('Média ponderada', 'Em uma turma, 2 alunos tiraram 5, 5 alunos tiraram 7 e 3 alunos tiraram 8. A média da turma é', F(69, 10),
  [(F(20, 3), 'Fez a média de 5, 7 e 8 sem os pesos.'), (7, 'Pegou a nota mais frequente (moda).'), (F(69, 3), 'Dividiu por 3 (as notas diferentes) em vez de 10 (os alunos).'),
   (F(15, 2), 'Não sai da conta.'), (F(13, 2), 'Não sai da conta.')],
  '(5 × 2 + 7 × 5 + 8 × 3) ÷ (2 + 5 + 3) = 69 ÷ 10 = 6,9.',
  'Tabela de frequências: cada nota pesa o número de alunos que a tirou.')

d = sorted([3, 8, 5, 10, 2, 7]); assert F(d[2] + d[3], 2) == 6
Q('Mediana', 'A mediana do conjunto 3, 8, 5, 10, 2, 7 é', 6,
  [(5, 'Pegou só um dos dois do meio.'), (7, 'Pegou só um dos dois do meio.'), (F(35, 6), 'Essa é a média (35 ÷ 6).'), (F(15, 2), 'Pegou os dois do meio SEM ordenar (5 e 10).'), (10, 'É o maior valor.')],
  'Ordenando: 2, 3, 5, 7, 8, 10. Quantidade par → média dos dois centrais: (5 + 7) ÷ 2 = 6.',
  'Mediana com quantidade PAR: ordene e faça a média dos dois do meio.')

assert F(4 * 10 + 20, 5) == 12
Q('Média aritmética', 'A média de 4 números é 10. Incluindo o número 20, a nova média passa a ser', 12,
  [(15, 'Fez (10 + 20) ÷ 2: a média antiga vale por 4 números.'), (F(15, 2), 'Dividiu 30 por 4.'), (10, 'Não incluiu o novo número.'),
   (14, 'Não sai da conta.'), (11, 'Não sai da conta.')],
  'Soma antiga = 4 × 10 = 40; nova soma = 60; nova média = 60 ÷ 5 = 12.',
  'Para mexer na média, volte à SOMA (média × quantidade), ajuste e divida pela nova quantidade.')

v = [2, 4, 6, 8]; m = F(sum(v), 4); var = F(sum((x - m) ** 2 for x in v), 4); assert m == 5 and var == 5
Q('Variância', 'A variância (populacional) do conjunto 2, 4, 6, 8 é', 5,
  [(0, 'Somou os desvios com sinal: dão zero. Eleve ao quadrado.'), (2, 'Esse é o desvio médio (8 ÷ 4).'), (20, 'Essa é a soma dos quadrados; falta dividir por 4.'),
   (F(20, 3), 'Dividiu por 3 (amostral); a questão pede populacional.'), (10, 'Não sai da conta.')],
  'Média 5; desvios −3, −1, 1, 3; quadrados 9, 1, 1, 9 → soma 20 → 20 ÷ 4 = 5.',
  'Variância populacional: média dos quadrados dos desvios (÷ n). Amostral: ÷ (n − 1).')
assert F(3 + 1 + 1 + 3, 4) == 2

QT('Desvio padrão', 'As turmas A e B tiveram as notas: A = 6, 6, 6, 6; B = 2, 6, 6, 10. É correto afirmar que',
   [('as médias são iguais, mas o desvio padrão de B é maior.', 'Certa: média 6 nas duas; B espalha mais.'),
    ('a turma A tem desvio padrão maior.', 'Em A todas as notas são iguais: desvio padrão zero.'),
    ('as duas turmas têm o mesmo desvio padrão, porque têm a mesma média.', 'Média igual não quer dizer dispersão igual.'),
    ('a média de B é maior que a de A.', 'As duas têm média 6.'),
    ('a amplitude de A é 6.', 'Em A a amplitude é 0 (6 − 6).')],
   'Médias: A = 24/4 = 6; B = 24/4 = 6. A não varia (DP = 0); B vai de 2 a 10 (DP > 0).',
   'A média mostra o centro; o desvio padrão mostra o quanto os dados se afastam dele.')

assert F(72, 360) * 360 == 72
Q('Gráficos', 'Em uma pesquisa com 360 clientes, o gráfico de setores mostra um setor de 72° para "Pix". O número de clientes que escolheram Pix é', 72,
  [(20, 'Esse é o percentual (72/360 = 20%), não o número de clientes.'), (36, 'Não sai da conta.'), (90, 'Não sai da conta.'), (180, 'Não sai da conta.'), (288, 'Esses são os que NÃO escolheram Pix.')],
  '72° de 360° = 20% do círculo → 20% de 360 clientes = 72.',
  'Setor: fração do círculo = ângulo ÷ 360°; aplique essa fração ao total.', sufixo=' clientes')

assert F(54, F(30, 100)) == 180 and F(30, 100) * 360 == 108
Q('Gráficos', 'Em um gráfico de setores, o setor "cartão" representa 30% do total e corresponde a 54 clientes. O ângulo desse setor e o total de clientes são, respectivamente,', 108,
  [(30, 'Copiou o percentual como ângulo.'), (54, 'Usou o número de clientes como ângulo.'), (90, 'Isso é 25%.'), (120, 'Isso é 1/3.'), (162, 'Não sai da conta.')],
  'Ângulo = 30% de 360° = 108°. Total: 54 ÷ 0,30 = 180 clientes.',
  'Ângulo = % × 360°. Total = parte ÷ percentual.', fmt=lambda v: f'{num(v)}° e 180 clientes')
QS[-1]['fmt'] = lambda v: (f'{num(v)}° e 180 clientes' if v == 108 else f'{num(v)}° e {num(F(54) / (F(v) / 360))} clientes')
assert all(F(54) / (F(a) / 360) == F(54 * 360, a) for a in (30, 54, 90, 120, 162))

vendas = {'jan': 150, 'fev': 120, 'mar': 180, 'abr': 150}
assert sum(vendas.values()) == 600 and F(600, 4) == 150 and F(180 - 120, 120) == F(1, 2)
QT('Tabelas',
   'A tabela mostra os consórcios vendidos por uma agência: janeiro, 150; fevereiro, 120; março, 180; abril, 150. É correto afirmar que',
   [('de fevereiro para março as vendas aumentaram 50%.', 'Certa: (180 − 120) ÷ 120 = 0,5 = 50%.'),
    ('a média mensal foi de 160 consórcios.', 'Média = 600 ÷ 4 = 150.'),
    ('de fevereiro para março as vendas aumentaram 60%.', 'Usou o aumento (60) como %; a base é 120.'),
    ('março vendeu o dobro de fevereiro.', 'O dobro de 120 seria 240.'),
    ('a moda das vendas é 180.', 'A moda é 150 (aparece duas vezes).')],
   'Total 600; média 150; moda 150; fevereiro → março: +60 sobre 120 = +50%.',
   'Em tabela, confira a base de cada conta: aumento percentual divide pelo valor ANTERIOR.')

# ================= CONTAGEM (reforço: com e sem ordem) =================
assert math.perm(6, 2) == 30
Q('Arranjo (a ordem importa)', 'De 6 candidatos, serão escolhidos um presidente e um vice-presidente. O número de escolhas possíveis é', 30,
  [(15, 'Usou combinação: presidente e vice são cargos DIFERENTES, a ordem importa.'), (12, 'Somou 6 + 6.'), (36, 'Permitiu a mesma pessoa nos dois cargos (6 × 6).'),
   (720, 'Fez 6!.'), (11, 'Somou 6 + 5.')],
  'Presidente: 6 opções; vice: 5 (as que sobram) → 6 × 5 = 30.',
  'Cargos diferentes, senhas, pódio: a ordem importa → princípio multiplicativo (arranjo).')

assert math.comb(6, 3) == 20
Q('Combinação (a ordem não importa)', 'De 6 funcionários, serão escolhidos 3 para uma comissão. O número de comissões possíveis é', 20,
  [(120, 'Contou a ordem (6 × 5 × 4): numa comissão, a ordem não importa.'), (18, 'Fez 6 × 3.'), (9, 'Somou 6 + 3.'), (216, 'Fez 6³.'), (40, 'Dividiu 120 por 3 em vez de 3! = 6.')],
  'C(6,3) = (6 × 5 × 4) ÷ (3 × 2 × 1) = 120 ÷ 6 = 20.',
  'Grupo, comissão, equipe sem cargos: a ordem não importa → combinação (divida pelo fatorial do tamanho do grupo).')

assert math.comb(8, 2) == 28
Q('Combinação (a ordem não importa)', 'Em uma reunião com 8 pessoas, cada uma cumprimenta todas as outras uma única vez. O número de cumprimentos é', 28,
  [(56, 'Contou cada aperto de mão duas vezes (8 × 7).'), (64, 'Fez 8 × 8.'), (16, 'Fez 8 × 2.'), (8, 'Contou as pessoas.'), (36, 'Fez C(9,2).')],
  'Cada cumprimento é um par sem ordem: C(8,2) = (8 × 7) ÷ 2 = 28.',
  '"A com B" = "B com A": é combinação de 2.')

assert 10 * 9 * 8 == 720
Q('Princípio multiplicativo', 'Quantas senhas de 3 algarismos DISTINTOS podem ser formadas com os algarismos de 0 a 9?', 720,
  [(1000, 'Permitiu repetir (10 × 10 × 10).'), (120, 'Usou combinação: na senha a ordem importa.'), (30, 'Somou 10 + 10 + 10.'), (27, 'Fez 3³.'), (504, 'Deixou o 0 de fora (9 × 8 × 7).')],
  '1º algarismo: 10; 2º: 9; 3º: 8 → 10 × 9 × 8 = 720.',
  '"Distintos": cada escolha tira uma opção da próxima. "Podem repetir": todas as posições têm as mesmas opções.')

assert math.factorial(4) == 24
Q('Permutação', 'Quantos anagramas da palavra BANCO começam com a letra B?', 24,
  [(120, 'Contou todos os anagramas (5!), sem fixar o B.'), (4, 'Contou só as letras que sobram.'), (20, 'Fez 5 × 4.'), (12, 'Não sai da conta.'), (60, 'Fez 5!/2.')],
  'Fixando o B na 1ª posição, sobram 4 letras distintas para permutar: 4! = 24.',
  'Restrição de posição: fixe o que é obrigatório e permute o resto.')

assert 5 * 5 * 10 == 250
Q('Princípio multiplicativo', 'Um código é formado por 2 vogais (podendo repetir) seguidas de 1 algarismo. O número de códigos possíveis é', 250,
  [(200, 'Não permitiu repetir a vogal (5 × 4 × 10).'), (50, 'Usou só 1 vogal (5 × 10).'), (20, 'Somou 5 + 5 + 10.'), (35, 'Não sai da conta.'), (500, 'Dobrou o resultado.')],
  'Vogal: 5; vogal: 5 (pode repetir); algarismo: 10 → 5 × 5 × 10 = 250.',
  'Princípio multiplicativo: multiplique as opções de cada posição; repetir permitido não reduz as opções.')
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
json.dump({'tema': 'Matemática e Raciocínio Lógico · nível 2 (médio): aplicação, com reforço nos erros do nível 1', 'banca': 'FCC', 'materia': MAT,
           'questoes': QS,
           'fontes': ['Edital Banestes 2026 (FCC), Anexo IV: conteúdo de Matemática/Raciocínio Lógico e Quantitativo; reforço nos erros do nível 1 (02/12): orientação espacial, se… então, regra de três composta, gráficos, tabelas e contagem',
                      'Calendário conferido com datetime (2022: 1º/3 terça, 1º/4 sexta)',
                      'Contas conferidas em Python (fractions, math.lcm/gcd/comb/perm/factorial); lógica conferida por tabela-verdade (itertools)']},
          open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
