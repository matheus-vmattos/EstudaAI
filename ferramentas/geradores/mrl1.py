"""Matemática e Raciocínio Lógico, nível 1 (simples: "eu sei isso?"): uma ou
duas questões diretas para cada item do edital Banestes 2026 (FCC). Contas em
Python (fractions, math, itertools); lógica por tabela-verdade."""
import json, random, sys, math, itertools
from fractions import Fraction as F
from collections import Counter

rng = random.Random(212)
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

# ================= LÓGICA: estrutura de relações =================
# associação: 3 pessoas, 3 cargos
pessoas, cargos = ['Ana', 'Beto', 'Caio'], ['caixa', 'gerente', 'analista']
sol = [p for p in itertools.permutations(cargos)
       if p[0] != 'gerente' and p[1] == 'analista']  # Ana não é gerente; Beto é analista
assert len(sol) == 1 and sol[0] == ('caixa', 'analista', 'gerente')
QT('Associação lógica',
   'Ana, Beto e Caio trabalham em uma agência; cada um tem um cargo diferente: caixa, gerente ou analista. Sabe-se que Ana não é gerente e que Beto é analista. Então, é correto concluir que',
   [('Caio é gerente.', 'Certa: Beto é analista; Ana não é gerente, então Ana é caixa e sobra gerente para Caio.'),
    ('Ana é analista.', 'Analista é o Beto; cada um tem cargo diferente.'),
    ('Caio é caixa.', 'Se Caio fosse caixa, Ana seria gerente, o que é proibido.'),
    ('Ana é gerente.', 'O enunciado diz que Ana NÃO é gerente.'),
    ('Beto é caixa.', 'O enunciado diz que Beto é analista.')],
   'Beto = analista. Sobram caixa e gerente para Ana e Caio; Ana não é gerente → Ana = caixa → Caio = gerente.',
   'Associação lógica: monte uma tabela pessoa × característica, marque o que é dado, elimine o impossível e preencha o que sobrar.')

# sequência numérica
seq = [2, 5, 10, 17, 26]; dif = [b - a for a, b in zip(seq, seq[1:])]; assert dif == [3, 5, 7, 9]
Q('Sequências', 'Na sequência 2, 5, 10, 17, 26, …, o próximo termo é', 37,
  [(35, 'Somou 9 de novo: as diferenças crescem (3, 5, 7, 9, 11).'), (36, 'Não sai do padrão: a próxima diferença é 11.'),
   (38, 'Somou 12: a próxima diferença é 11.'), (39, 'Não sai do padrão.'), (34, 'Somou 8.')],
  'As diferenças são 3, 5, 7, 9 (ímpares seguidos); a próxima é 11 → 26 + 11 = 37.',
  'Sequência: olhe a diferença entre termos seguidos (ou a razão). Se a diferença muda, veja se ELA forma um padrão.')

# sequência de letras
alf = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
pos = [0, 2, 5, 9]; prox = pos[-1] + 5; assert alf[prox] == 'O'
QT('Sequências',
   'Considere a sequência de letras A, C, F, J, … (alfabeto de 26 letras). A próxima letra é',
   [('O.', 'Certa: os saltos são +2, +3, +4; o próximo é +5: J → O.'),
    ('N.', 'Saltou só 4 (J → N); o salto cresce: agora é 5.'),
    ('M.', 'Repetiu o salto de +3.'), ('P.', 'Saltou 6.'), ('L.', 'Saltou 2.')],
   'A→C (+2), C→F (+3), F→J (+4), então J→O (+5).',
   'Em sequência de letras, troque cada letra pela posição no alfabeto e procure o padrão nos números.')

# orientação temporal
dias = ['segunda', 'terça', 'quarta', 'quinta', 'sexta', 'sábado', 'domingo']
assert dias[(2 + 45) % 7] == 'sábado'
QT('Orientação temporal', 'Se hoje é quarta-feira, daqui a 45 dias será',
   [('sábado.', 'Certa: 45 = 6 semanas + 3 dias; quarta + 3 = sábado.'),
    ('quarta-feira.', 'Só seria quarta se 45 fosse múltiplo de 7.'),
    ('sexta-feira.', 'Contou 2 dias de sobra; 45 − 42 = 3.'),
    ('domingo.', 'Contou 4 dias de sobra; são 3.'),
    ('quinta-feira.', 'Contou 1 dia de sobra; são 3.')],
   '45 ÷ 7 = 6 semanas e resto 3. Semanas inteiras voltam ao mesmo dia; quarta + 3 dias = sábado.',
   'Dias da semana repetem a cada 7: só importa o RESTO da divisão por 7.')

# orientação espacial
QT('Orientação espacial',
   'Uma pessoa está de frente para o norte. Ela gira 90° para a direita e, em seguida, 180°. Agora ela está de frente para o',
   [('oeste.', 'Certa: norte → (90° à direita) leste → (180°) oeste.'),
    ('leste.', 'Parou depois do primeiro giro; faltou o de 180°.'),
    ('sul.', 'Fez só o giro de 180° a partir do norte.'),
    ('norte.', 'Os giros somam 270°, não 360°.'),
    ('nordeste.', 'Giros de 90° e 180° não param em direção intermediária.')],
   'Norte, girando 90° à direita, vira leste; 180° depois, o lado oposto do leste: oeste.',
   'Bússola no sentido horário: norte → leste → sul → oeste. 90° = um passo; 180° = o oposto.')

# formação de conceitos / discriminação
assert [n for n in [2, 3, 5, 9, 11] if any(n % d == 0 for d in range(2, n))] == [9]
Q('Formação de conceitos', 'No grupo 2, 3, 5, 9, 11, o número que NÃO pertence ao mesmo conceito dos demais é', 9,
  [(2, '2 é primo (o único primo par).'), (3, '3 é primo.'), (5, '5 é primo.'), (11, '11 é primo.')],
  '2, 3, 5 e 11 só se dividem por 1 e por eles mesmos (primos); 9 é divisível por 3 (9 = 3 × 3).',
  'Discriminação de elementos: ache a regra que vale para quase todos; o diferente é o que a quebra.')

# ================= LÓGICA: hipóteses → conclusões =================
QT('Negação de "todo"', 'A negação de "Todo bancário é organizado" é',
   [('Algum bancário não é organizado.', 'Certa: basta UM que não seja para "todo" ser falso.'),
    ('Nenhum bancário é organizado.', 'É o contrário extremo, não a negação: exige que TODOS não sejam.'),
    ('Todo bancário é desorganizado.', 'Também exige demais; a negação só precisa de um.'),
    ('Algum bancário é organizado.', 'Isso pode ser verdade junto com a frase original.'),
    ('Todo organizado é bancário.', 'É a recíproca, outra frase.')],
   'Negação de "todo A é B": "algum A não é B".',
   '"Todo" nega com "algum… não"; "algum" nega com "nenhum".')

assert tab(lambda p, q: not (p and q)) == tab(lambda p, q: (not p) or (not q))
QT('Negação de "e" (De Morgan)', 'A negação de "Chove e faz frio" é',
   [('Não chove ou não faz frio.', 'Certa: nega as duas partes e troca "e" por "ou".'),
    ('Não chove e não faz frio.', 'Manteve o "e": esse é o erro mais cobrado.'),
    ('Chove ou faz frio.', 'Não negou as partes.'),
    ('Não chove e faz frio.', 'Negou só uma parte e manteve o "e".'),
    ('Se chove, então não faz frio.', 'Isso é outra estrutura (equivale a "não chove ou não faz frio"? não: confira a resolução).')],
   'De Morgan: ~(p ∧ q) ≡ ~p ∨ ~q. "Chove e faz frio" é falsa quando pelo menos uma parte falha: "não chove OU não faz frio".',
   'Negar "e" → "ou" com as duas partes negadas. Negar "ou" → "e" com as duas partes negadas.')
# o comentário da última alternativa precisa ser exato: "se chove, não faz frio" ≡ ~p ∨ ~q (é equivalente!) → trocar a alternativa
QS[-1]['alts'][4] = ('Se não chove, então faz frio.', 'Equivale a "chove ou faz frio", que não é a negação.')
assert tab(lambda p, q: (not (not p)) or q) == tab(lambda p, q: p or q)

assert tab(lambda p, q: (not p) or q) == tab(lambda p, q: q or (not p))  # contrapositiva
QT('Equivalência do "se… então"', 'Uma frase equivalente a "Se estudo, então passo" é',
   [('Se não passo, então não estudo.', 'Certa: é a contrapositiva (troca de lugar e nega as duas).'),
    ('Se passo, então estudo.', 'É a recíproca: NÃO é equivalente.'),
    ('Se não estudo, então não passo.', 'É a inversa (contrária): NÃO é equivalente.'),
    ('Estudo e passo.', 'Afirma as duas coisas; a condicional não afirma nenhuma.'),
    ('Estudo e não passo.', 'É a NEGAÇÃO da frase, não um equivalente.')],
   'p → q ≡ ~q → ~p (contrapositiva) ≡ ~p ∨ q. Recíproca (q → p) e inversa (~p → ~q) não são equivalentes.',
   'Contrapositiva: inverte a ordem E nega as duas. Só mudar a ordem (recíproca) ou só negar (inversa) não vale.')

assert tab(lambda p, q: not ((not p) or q)) == tab(lambda p, q: p and not q)
QT('Negação do "se… então"', 'A negação de "Se chove, então levo guarda-chuva" é',
   [('Chove e não levo guarda-chuva.', 'Certa: a condicional só é falsa quando a 1ª parte acontece e a 2ª não.'),
    ('Se não chove, então não levo guarda-chuva.', 'É a inversa, não a negação.'),
    ('Não chove e levo guarda-chuva.', 'Nesse caso a condicional é VERDADEIRA.'),
    ('Se chove, então não levo guarda-chuva.', 'Negação de condicional não é outra condicional.'),
    ('Não chove ou levo guarda-chuva.', 'Isso é EQUIVALENTE à frase, não a negação.')],
   '~(p → q) ≡ p ∧ ~q: "mantém a primeira, E, nega a segunda".',
   'Negar "se p, então q": "p e não q". Não sobra "se… então" na negação.')

# silogismo
QT('Argumento válido (silogismo)',
   'Considere as premissas: "Todo gerente é bancário" e "Todo bancário é concursado". Conclui-se corretamente que',
   [('todo gerente é concursado.', 'Certa: gerentes estão dentro de bancários, que estão dentro de concursados.'),
    ('todo concursado é gerente.', 'Inverteu: há concursados que não são gerentes.'),
    ('todo bancário é gerente.', 'Inverteu a 1ª premissa.'),
    ('algum concursado não é bancário.', 'As premissas não dizem nada sobre isso.'),
    ('nenhum gerente é concursado.', 'Contradiz as premissas.')],
   'Diagrama: o círculo "gerente" está dentro de "bancário", que está dentro de "concursado"; logo gerente está dentro de concursado.',
   'Silogismo com "todo": desenhe círculos um dentro do outro. A conclusão vale do menor para o maior, nunca ao contrário.')

# ================= NÚMEROS =================
assert 2 + 3 * 4 - 6 // 2 == 11
Q('Expressões numéricas', 'O valor da expressão 2 + 3 × 4 − 6 ÷ 2 é', 11,
  [(7, 'Fez da esquerda para a direita, sem prioridade: ((2 + 3) × 4 − 6) ÷ 2.'), (17, 'Fez (2 + 3) × 4 − 3: somou antes de multiplicar.'),
   (8, 'Esqueceu de dividir o 6 por 2: 2 + 12 − 6.'), (9, 'Não sai da ordem das operações.'), (14, 'Não sai da ordem das operações.')],
  '× e ÷ primeiro: 3 × 4 = 12 e 6 ÷ 2 = 3; depois 2 + 12 − 3 = 11.',
  'Ordem: parênteses → potências → × e ÷ (da esquerda para a direita) → + e −.')

assert (-2) ** 3 + 2 ** 2 == -4
Q('Potenciação', 'O valor de (−2)³ + 2² é', -4,
  [(-12, 'Calculou (−2)³ como −8 e 2² como −4.'), (-2, 'Não sai da regra.'), (4, 'Trocou o sinal do resultado: −8 + 4 = −4.'),
   (12, 'Fez (−2)³ = +8: base negativa com expoente ímpar dá negativo.'), (0, 'Não sai da regra.')],
  '(−2)³ = (−2)(−2)(−2) = −8; 2² = 4; −8 + 4 = −4.',
  'Base negativa: expoente par dá positivo, ímpar dá negativo. Atenção: −2² = −4, mas (−2)² = 4.')

Q('Números inteiros', 'Em uma cidade, a temperatura mínima foi −3 °C e a máxima, 5 °C. A variação entre a mínima e a máxima foi de', 8,
  [(2, 'Fez 5 − 3: esqueceu que −3 está abaixo de zero.'), (-8, 'Variação de subida é positiva.'), (3, 'É só a mínima, sem sinal.'),
   (15, 'Multiplicou 5 × 3.'), (5, 'É só a máxima.')],
  'Variação = máxima − mínima = 5 − (−3) = 5 + 3 = 8 °C.',
  'Subtrair um negativo é somar: a − (−b) = a + b.', sufixo=' °C')

assert len([d for d in range(1, 13) if 12 % d == 0]) == 6
Q('Múltiplos e divisores', 'A quantidade de divisores naturais de 12 é', 6,
  [(4, 'Esqueceu o 1 e o 12, que também dividem 12.'), (5, 'Esqueceu um deles: 1, 2, 3, 4, 6, 12.'), (2, 'Contou só os divisores primos (2 e 3).'),
   (12, 'Contou até 12.'), (8, 'Não sai da lista.')],
  'Divisores de 12: 1, 2, 3, 4, 6, 12 → 6. (Pela fatoração: 12 = 2²·3 → (2+1)(1+1) = 6.)',
  'Nº de divisores: fatore, some 1 a cada expoente e multiplique.')

assert math.lcm(12, 18) == 36
Q('MMC', 'Dois ônibus saem juntos às 8h do mesmo ponto. Um sai a cada 12 minutos e o outro a cada 18 minutos. Eles voltarão a sair juntos depois de', 36,
  [(6, 'Esse é o MDC; "voltar a se encontrar" pede o MMC.'), (30, 'Somou 12 + 18.'), (216, 'Multiplicou 12 × 18; o MMC é menor.'),
   (24, 'É múltiplo de 12, mas não de 18.'), (54, 'É múltiplo de 18, mas não de 12.'), (72, 'É múltiplo comum, mas não o MENOR.')],
  'Múltiplos de 12: 12, 24, 36…; de 18: 18, 36… → MMC = 36 minutos (8h36).',
  '"Juntos de novo", "ao mesmo tempo": MMC. "Maior pedaço igual", "maior grupo": MDC.', sufixo=' minutos')

assert math.gcd(24, 36) == 12
Q('MDC', 'Duas fitas de 24 cm e 36 cm serão cortadas em pedaços iguais, do maior tamanho possível, sem sobra. Cada pedaço medirá', 12,
  [(6, 'É divisor comum, mas não o MAIOR.'), (4, 'É divisor comum, mas não o maior.'), (72, 'Esse é o MMC; pedaço maior que a fita não dá.'),
   (60, 'Somou as fitas.'), (3, 'Divisor comum pequeno.'), (18, 'Não divide 24.')],
  'Divisores comuns de 24 e 36: 1, 2, 3, 4, 6, 12 → o maior é 12 cm.',
  'MDC = maior divisor comum: "maior pedaço", "maior grupo", sem sobra.', sufixo=' cm')

# ================= FRAÇÕES =================
assert F(1, 2) + F(1, 3) == F(5, 6)
Q('Frações', 'O resultado de 1/2 + 1/3 é', F(5, 6),
  [(F(2, 5), 'Somou numeradores e denominadores: não pode.'), (F(1, 6), 'Multiplicou as frações.'), (F(2, 3), 'Não sai da conta.'),
   (F(7, 6), 'Errou o numerador: 3 + 2 = 5.'), (F(1, 5), 'Não sai da conta.')],
  'Denominador comum 6: 1/2 = 3/6 e 1/3 = 2/6 → 3/6 + 2/6 = 5/6.',
  'Somar frações: iguale os denominadores (MMC) e some só os numeradores.', fmt=frac)

assert F(3, 5) * 40 == 24
Q('Frações', 'Uma agência tem 40 funcionários, dos quais 3/5 são mulheres. O número de mulheres é', 24,
  [(16, 'Esses são os homens (2/5).'), (15, 'Fez 3 × 5.'), (8, 'Calculou só 1/5.'), (30, 'Não sai da conta.'), (35, 'Não sai da conta.')],
  '3/5 de 40 = 40 ÷ 5 × 3 = 8 × 3 = 24.',
  '"a/b de N": divida N por b e multiplique por a.')

# ================= PROPORÇÕES, REGRA DE TRÊS, PORCENTAGEM =================
assert F(12, 30) == F(2, 5)
Q('Razão e proporção', 'Em uma turma há 12 rapazes e 18 moças. A razão entre o número de rapazes e o total de alunos é', F(2, 5),
  [(F(2, 3), 'Essa é rapazes/moças; a pergunta é rapazes/TOTAL.'), (F(3, 5), 'Essa é moças/total.'), (F(3, 2), 'Essa é moças/rapazes.'),
   (F(1, 2), 'Não sai da conta.'), (F(1, 3), 'Não sai da conta.')],
  'Total = 12 + 18 = 30; rapazes/total = 12/30 = 2/5.',
  'Razão "a para b" = a/b; leia com cuidado QUEM fica embaixo.', fmt=frac)

Q('Divisão proporcional', 'R$ 600,00 serão divididos entre duas pessoas em partes diretamente proporcionais a 1 e 2. A parte maior é', 400,
  [(200, 'Essa é a parte menor.'), (300, 'Dividiu ao meio.'), (450, 'Não sai da conta.'), (500, 'Não sai da conta.'), (350, 'Não sai da conta.')],
  'São 1 + 2 = 3 partes de 600 ÷ 3 = 200: menor 200, maior 2 × 200 = 400.',
  'Divisão proporcional: some os pesos, divida o total pela soma e multiplique cada peso.', fmt=brl)

assert F(12, 3) * 5 == 20
Q('Regra de três simples (direta)', 'Se 3 kg de arroz custam R$ 12,00, então 5 kg custam', 20,
  [(F(36, 5), 'Fez como inversa (3 × 12 ÷ 5): mais quilos, mais dinheiro.'), (15, 'Somou 3.'), (18, 'Não sai da conta.'), (60, 'Multiplicou 12 × 5.'), (24, 'Não sai da conta.')],
  'Direta: 12 ÷ 3 = R$ 4,00 o kg → 5 × 4 = R$ 20,00.',
  'Direta: as duas grandezas sobem juntas. Inversa: uma sobe e a outra desce.', fmt=brl)

assert F(4 * 12, 6) == 8
Q('Regra de três simples (inversa)', 'Quatro pedreiros fazem um muro em 12 dias. Trabalhando no mesmo ritmo, 6 pedreiros fariam o mesmo muro em', 8,
  [(18, 'Fez como direta (12 × 6 ÷ 4): mais pedreiros, MENOS dias.'), (10, 'Tirou 2 dias.'), (6, 'Não sai da conta.'), (14, 'Somou 2.'), (9, 'Não sai da conta.')],
  'Inversa (o muro é o mesmo): 4 × 12 = 48 dias-pedreiro → 48 ÷ 6 = 8 dias.',
  'Mesmo trabalho → trabalhadores e tempo são inversos: o produto (trabalhadores × dias) fica fixo.', sufixo=' dias')

assert F(60) * F(4, 2) * F(6, 3) == 240
Q('Regra de três composta', 'Duas máquinas produzem 60 peças em 3 horas. Quatro máquinas iguais, em 6 horas, produzem', 240,
  [(120, 'Considerou só o dobro de máquinas (ou só o dobro de horas).'), (60, 'Não mudou nada.'), (30, 'Dividiu em vez de multiplicar.'),
   (180, 'Não sai da conta.'), (480, 'Dobrou três vezes.'), (360, 'Não sai da conta.')],
  'Peças × máquinas: direta (× 4/2). Peças × horas: direta (× 6/3). 60 × 2 × 2 = 240.',
  'Composta: compare a incógnita com CADA grandeza separadamente (direta ou inversa) e multiplique as razões.')

assert F(15, 100) * 80 == 12
Q('Porcentagem', '15% de 80 é igual a', 12,
  [(F(15, 8), 'Dividiu 15 por 8.'), (8, 'Isso é 10%.'), (15, 'Copiou a taxa.'), (68, 'Esse é 80 menos 15%.'), (65, 'Fez 80 − 15.')],
  '15% de 80 = 0,15 × 80 = 12 (10% = 8; 5% = 4; 8 + 4 = 12).',
  'p% de N = p/100 × N. Atalho: 10% é dividir por 10.')

assert 200 * F(11, 10) * F(9, 10) == 198
Q('Acréscimos e descontos', 'Um produto de R$ 200,00 teve aumento de 10% e, depois, desconto de 10% sobre o novo preço. O preço final é', 198,
  [(200, 'Achou que +10% e −10% se anulam: o desconto é sobre um valor maior.'), (180, 'Aplicou só o desconto.'), (220, 'Aplicou só o aumento.'),
   (202, 'Não sai da conta.'), (196, 'Não sai da conta.')],
  'Fatores: 200 × 1,10 × 0,90 = 200 × 0,99 = R$ 198,00.',
  'Variações sucessivas: multiplique os fatores (1 + taxa ou 1 − taxa); não some as taxas.', fmt=brl)

# ================= ESTATÍSTICA =================
assert F(4 + 6 + 8 + 10, 4) == 7
Q('Média aritmética', 'A média aritmética de 4, 6, 8 e 10 é', 7,
  [(6, 'Não sai da conta.'), (8, 'Não sai da conta.'), (28, 'Essa é a soma; falta dividir por 4.'), (5, 'Não sai da conta.'), (9, 'Não sai da conta.')],
  'Soma = 28; 28 ÷ 4 = 7.',
  'Média = soma dos valores ÷ quantidade de valores.')

assert F(6 * 1 + 8 * 3, 4) == F(15, 2)
Q('Média ponderada', 'Um candidato tirou 6 na prova de peso 1 e 8 na prova de peso 3. A média ponderada é', F(15, 2),
  [(7, 'Essa é a média simples; os pesos contam.'), (F(15, 4), 'Dividiu por 8 (soma das notas) em vez de 4 (soma dos pesos).'),
   (8, 'Ficou só com a nota de maior peso.'), (F(13, 2), 'Inverteu os pesos.'), (30, 'Essa é a soma ponderada; falta dividir por 4.')],
  '(6 × 1 + 8 × 3) ÷ (1 + 3) = 30 ÷ 4 = 7,5.',
  'Média ponderada = soma de (valor × peso) ÷ soma dos pesos.')

dados = sorted([3, 7, 1, 9, 5]); assert dados[2] == 5
Q('Mediana', 'A mediana do conjunto 3, 7, 1, 9, 5 é', 5,
  [(1, 'Pegou o valor do meio SEM ordenar (3, 7, 1, 9, 5 → o 3º é 1).'), (9, 'É o maior valor.'), (3, 'Não sai da regra: ordene e pegue o do meio.'),
   (7, 'Não sai da regra: ordene e pegue o do meio.'), (25, 'Essa é a soma.')],
  'Ordenando: 1, 3, 5, 7, 9 → o valor do meio é 5.',
  'Mediana: ORDENE e pegue o do meio; com quantidade par, a média dos dois do meio.')

assert Counter([2, 3, 3, 5, 3, 7]).most_common(1)[0][0] == 3
Q('Moda', 'A moda do conjunto 2, 3, 3, 5, 3, 7 é', 3,
  [(2, 'Aparece uma vez só.'), (F(23, 6), 'Essa é a média (23 ÷ 6).'), (4, 'Essa é a mediana (média de 3 e 5).'), (7, 'É o maior valor.')],
  'Frequências: 2 (1 vez), 3 (3 vezes), 5 (1), 7 (1) → moda = 3.',
  'Moda = valor que mais se repete; pode haver mais de uma ou nenhuma.')
assert round(23 / 6, 2) == 3.83 and (3 + 5) / 2 == 4

assert max([12, 5, 20, 8]) - min([12, 5, 20, 8]) == 15
Q('Amplitude', 'A amplitude do conjunto 12, 5, 20, 8 é', 15,
  [(8, 'Fez 20 − 12: o menor valor é 5.'), (12, 'Não sai da conta.'), (20, 'Esse é o maior valor.'), (45, 'Essa é a soma.'), (7, 'Fez 12 − 5.')],
  'Amplitude = maior − menor = 20 − 5 = 15.',
  'Amplitude: maior valor menos menor valor. É a medida de dispersão mais simples.')

v = [1, 3, 5, 7]; m = F(sum(v), 4); dm = F(sum(abs(x - m) for x in v), 4); assert m == 4 and dm == 2
Q('Desvio médio', 'O desvio médio do conjunto 1, 3, 5, 7 é', 2,
  [(0, 'Somou os desvios com sinal: eles sempre dão zero. Use o módulo.'), (4, 'Essa é a média.'), (8, 'Essa é a soma dos módulos; falta dividir por 4.'),
   (5, 'Essa é a variância.'), (1, 'Não sai da conta.')],
  'Média = 4. Desvios em módulo: 3, 1, 1, 3 → soma 8 → 8 ÷ 4 = 2.',
  'Desvio médio: média dos |valor − média|. Sem o módulo, a soma dá sempre zero.')

v = [2, 4, 4, 4, 5, 5, 7, 9]; m = F(sum(v), 8); var = F(sum((x - m) ** 2 for x in v), 8); assert m == 5 and var == 4
Q('Variância e desvio padrão', 'No conjunto 2, 4, 4, 4, 5, 5, 7, 9 (população), a média é 5 e a variância é 4. O desvio padrão é', 2,
  [(4, 'Essa é a variância; o desvio padrão é a raiz dela.'), (16, 'Elevou ao quadrado em vez de tirar a raiz.'), (5, 'Essa é a média.'),
   (8, 'Não sai da conta.'), (1, 'Não sai da conta.')],
  'Desvio padrão = √variância = √4 = 2.',
  'Variância = média dos quadrados dos desvios; desvio padrão = raiz da variância (mesma unidade dos dados).')

assert F(25, 100) * 360 == 90
Q('Gráficos', 'Em um gráfico de setores, um item que representa 25% do total ocupa um ângulo central de', 90,
  [(25, 'Copiou a porcentagem: o círculo tem 360°.'), (45, 'Isso é 12,5%.'), (180, 'Isso é 50%.'), (120, 'Isso é um terço.'), (60, 'Não sai da conta.')],
  'O círculo todo (100%) tem 360°; 25% de 360° = 90°.',
  'Gráfico de setores (pizza): ângulo = porcentagem × 360°.', sufixo='°')

vendas = {'janeiro': 120, 'fevereiro': 95, 'março': 140, 'abril': 110}
assert max(vendas, key=vendas.get) == 'março' and sum(vendas.values()) == 465
QT('Tabelas',
   'A tabela mostra os seguros vendidos por uma agência: janeiro, 120; fevereiro, 95; março, 140; abril, 110. É correto afirmar que',
   [('o total vendido nos quatro meses foi 465.', 'Certa: 120 + 95 + 140 + 110 = 465.'),
    ('fevereiro foi o mês de maior venda.', 'Fevereiro foi o de MENOR venda (95).'),
    ('abril vendeu mais que janeiro.', '110 < 120.'),
    ('a média mensal foi superior a 120.', '465 ÷ 4 = 116,25.'),
    ('março vendeu o dobro de fevereiro.', 'O dobro de 95 seria 190.')],
   'Some a coluna e compare: total 465; maior março (140); menor fevereiro (95); média 116,25.',
   'Leia tabela linha por linha; para "média", some e divida; para "dobro", multiplique antes de comparar.')
assert 465 / 4 == 116.25

# ================= CONTAGEM =================
Q('Princípio multiplicativo', 'Uma pessoa tem 3 camisas e 4 calças. O número de combinações diferentes de uma camisa e uma calça é', 12,
  [(7, 'Somou: escolher camisa E calça é multiplicar.'), (6, 'Não sai da conta.'), (24, 'Não sai da conta.'), (81, 'Fez 3⁴.'), (64, 'Fez 4³.')],
  '3 opções de camisa × 4 de calça = 12.',
  'Princípio multiplicativo: etapas em sequência (isto E aquilo) → multiplique as opções.')

Q('Princípio aditivo', 'Uma sorveteria tem 5 sabores de sorvete de massa e 3 sabores de picolé. Quem vai escolher um único sorvete (de massa ou picolé) tem quantas opções?', 8,
  [(15, 'Multiplicou: escolher UM, de massa OU picolé, é somar.'), (2, 'Contou só os tipos.'), (5, 'Só os de massa.'), (3, 'Só os picolés.'), (10, 'Não sai da conta.')],
  'Ou um de massa (5) ou um picolé (3): 5 + 3 = 8.',
  'Princípio aditivo: casos que se excluem (isto OU aquilo) → some.')

assert math.factorial(4) == 24
Q('Permutação', 'O número de anagramas da palavra AMOR (todas as letras diferentes) é', 24,
  [(4, 'Contou só as letras.'), (16, 'Fez 4 × 4.'), (12, 'Não sai da conta.'), (256, 'Fez 4⁴: as letras não se repetem.'), (6, 'Fez 3!.')],
  'Permutação de 4 letras distintas: 4! = 4 × 3 × 2 × 1 = 24.',
  'Permutação: ordenar TODOS os elementos; n elementos distintos → n!.')

assert math.comb(5, 2) == 10 and math.perm(5, 2) == 20
Q('Combinação', 'De um grupo de 5 funcionários, quantas comissões diferentes de 2 pessoas podem ser formadas?', 10,
  [(20, 'Contou a ordem (5 × 4): em comissão, {Ana, Beto} = {Beto, Ana}.'), (25, 'Fez 5 × 5.'), (7, 'Somou 5 + 2.'), (5, 'Não sai da conta.'), (120, 'Fez 5!.')],
  'Combinação (a ordem não importa): C(5,2) = (5 × 4) ÷ (2 × 1) = 10.',
  'Ordem importa (cargos diferentes, senha) → arranjo/princípio multiplicativo. Não importa (comissão, grupo) → combinação.')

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
json.dump({'tema': 'Matemática e Raciocínio Lógico · nível 1 (simples): cada item do edital', 'banca': 'FCC', 'materia': MAT,
           'questoes': QS,
           'fontes': ['Edital Banestes 2026 (FCC), Anexo IV: conteúdo de Matemática/Raciocínio Lógico e Quantitativo, item por item',
                      'Contas conferidas em Python (fractions, math.lcm/gcd/comb/perm/factorial); lógica conferida por tabela-verdade (itertools)']},
          open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
