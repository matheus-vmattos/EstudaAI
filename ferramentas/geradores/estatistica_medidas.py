"""Estatística: medidas de posição e dispersão (18/12), 20 questões no estilo FCC:
média (com inclusão e exclusão de valores, de grupos, de tabela de frequência),
média ponderada, mediana (par, tabela, valor desconhecido), moda, variância
(populacional e amostral, pela fórmula da média dos quadrados), desvio padrão
e as propriedades de somar/multiplicar constantes. Edital Banestes 2026, Anexo IV:
"medidas de tendência central (moda, mediana, média aritmética simples e
ponderada) e de dispersão (... variância, desvio padrão)". Contas em Fraction.
Cada alternativa errada vem de um engano real. Rodar desta pasta."""
import json, random, itertools
from fractions import Fraction as F
from collections import Counter
from caminhos import CONTEUDO

rng = random.Random(1812)
HOJE = '2026-12-18'
EST = 'Probabilidade e Estatística'
TEMA = 'Estatística: média, mediana, moda, variância e desvio padrão (20 questões)'

def dec(x):
    x = F(x)
    for casas in range(7):
        if (x * 10 ** casas).denominator == 1:
            return f'{float(x):,.{casas}f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
    raise AssertionError(f'valor não exato: {x}')
def brl(x): return 'R$ ' + f'{float(F(x)):,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
def mean(xs): return F(sum(xs), len(xs))
def varp(xs): m = mean(xs); return sum((F(x) - m) ** 2 for x in xs) / len(xs)
def lst(xs): return ', '.join(dec(x) for x in xs[:-1]) + ' e ' + dec(xs[-1])

QS = []
def Q(topico, enun, certa, erradas, resol, conceito, fmt=dec):
    vis, pool = {F(certa)}, []
    for v, c in erradas:
        v = F(v)
        if v > 0 and v not in vis: pool.append((v, c)); vis.add(v)
    assert len(pool) >= 4, (enun[:60], pool)
    for v, _ in pool: fmt(v)  # todo valor tem de ser exato
    QS.append({'certa': F(certa), 'pool': pool, 'fmt': fmt, 'enunciado': enun, 'resolucao': resol, 'topico': topico, 'conceito': conceito})
def QT(topico, enun, certa, erradas, resol, conceito):
    assert len(erradas) == 4
    QS.append({'texto': (certa, erradas), 'enunciado': enun, 'resolucao': resol, 'topico': topico, 'conceito': conceito})

T_MED, T_POS, T_DISP, T_PROP = 'Média e média ponderada', 'Mediana e moda', 'Variância e desvio padrão', 'Propriedades da média e do desvio'

# 1) média após retirar valores
n, m, k, s = 10, 18, 2, 40; nova = F(n * m - s, n - k); assert nova == F(35, 2)
Q(T_MED, f'A média aritmética de {n} números é {m}. Retirando-se {k} desses números, cuja soma é {s}, a média aritmética dos números restantes passa a ser',
  nova, [(F(n * m - s, n), 'Tirou a soma, mas continuou dividindo por 10.'), (F(n * m - s, n - k - 1), 'Dividiu por 7: restam 8 números.'), (m, 'Achou que a média não muda.'), (m - 2, 'Estimou "a média cai 2"; é preciso refazer soma ÷ quantidade.'), (F(n * m, n - k), 'Diminuiu a quantidade, mas não tirou os 40 da soma.')],
  f'Soma dos {n} = {n} × {m} = {n * m}. Sem os dois: {n * m} − {s} = {n * m - s}. Média dos {n - k} restantes = {n * m - s} ÷ {n - k} = {dec(nova)}.',
  'Média com inclusão ou exclusão: volte à SOMA (média × quantidade), ajuste a soma e divida pela nova quantidade.')
# 2) média ponderada: nota que falta
x = (F(74, 10) * 10 - 2 * 6 - 3 * 7) / 5; assert x == F(41, 5)
Q(T_MED, 'Em um curso, a nota final é a média ponderada de três provas, com pesos 2, 3 e 5, respectivamente. Um aluno tirou 6,0 na primeira e 7,0 na segunda. Para que sua nota final seja 7,4, a nota na terceira prova deve ser',
  x, [(F(74, 10) * 3 - 13, 'Usou média simples (sem os pesos).'), (F(74, 10), 'Repetiu a nota final desejada.'), ((F(74) - 12 - 7) / 5, 'Esqueceu de multiplicar a nota 7,0 pelo peso 3.'), ((F(74) - 30 - 21) / 2, 'Trocou os pesos da primeira e da terceira prova.')],
  'Média ponderada: (2 × 6 + 3 × 7 + 5x) ÷ (2 + 3 + 5) = 7,4 → 12 + 21 + 5x = 74 → 5x = 41 → x = 8,2.',
  'Média ponderada = soma de (valor × peso) ÷ soma dos pesos.')
# 3) mediana em tabela de frequência
xs, fs = [1, 2, 3, 4, 5], [14, 8, 10, 5, 3]; dados = [x for x, f in zip(xs, fs) for _ in range(f)]
med = (F(dados[19]) + dados[20]) / 2; assert med == 2
Q(T_POS, 'Uma agência registrou o número de produtos contratados por cliente: 14 clientes têm 1 produto; 8 têm 2; 10 têm 3; 5 têm 4; e 3 têm 5 produtos. A mediana do número de produtos por cliente é',
  med, [(1, 'Essa é a moda (o valor com mais clientes).'), (3, 'Pegou o valor do meio da tabela (1 a 5), sem olhar as frequências.'), (mean(dados), 'Essa é a média.'), (8, 'Achou a mediana das FREQUÊNCIAS (3, 5, 8, 10, 14).'), (20, 'Respondeu a POSIÇÃO da mediana (20º cliente), e não o valor.')],
  'São 40 clientes: a mediana é a média do 20º e do 21º valores, em ordem. Frequências acumuladas: 1 produto vai até o 14º cliente; 2 produtos, do 15º ao 22º. O 20º e o 21º têm 2 produtos → mediana = 2.',
  'Mediana em tabela: ache a posição (n par: n/2 e n/2 + 1) e use a frequência ACUMULADA para ver que valor ocupa essa posição.')
# 4) média de tabela de frequência
xs, fs = [2, 3, 4, 5], [6, 10, 3, 1]; m = F(sum(x * f for x, f in zip(xs, fs)), sum(fs)); assert m == F(59, 20)
Q(T_MED, 'Em uma pesquisa, 6 famílias declararam ter 2 pessoas; 10 famílias, 3 pessoas; 3 famílias, 4 pessoas; e 1 família, 5 pessoas. O número médio de pessoas por família é',
  m, [(mean(xs), 'Fez a média dos valores 2, 3, 4 e 5, sem as frequências.'), (3, 'Essa é a moda (e a mediana).'), (F(sum(fs), 4), 'Dividiu o total de famílias pelo número de linhas da tabela.'), (F(59, 4), 'Dividiu o total de pessoas pelo número de linhas, e não de famílias.')],
  'Total de pessoas = 2 × 6 + 3 × 10 + 4 × 3 + 5 × 1 = 59. Total de famílias = 20. Média = 59 ÷ 20 = 2,95.',
  'Média de tabela de frequência = Σ(valor × frequência) ÷ Σ(frequências). É uma média ponderada.')
# 5) variância populacional
d = [2, 4, 4, 6, 9]; v = varp(d); assert v == F(28, 5)
Q(T_DISP, f'A variância populacional do conjunto de dados {lst(d)} é',
  v, [(F(28, 4), 'Dividiu por n − 1 = 4 (essa é a variância amostral).'), (28, 'Somou os quadrados dos desvios e não dividiu.'), (F(12, 5), 'Fez a média dos desvios em módulo (desvio médio), sem elevar ao quadrado.'), (mean(d), 'Essa é a média.')],
  'Média = 25 ÷ 5 = 5. Desvios: −3, −1, −1, 1, 4. Quadrados: 9, 1, 1, 1, 16 → soma 28. Variância populacional = 28 ÷ 5 = 5,6.',
  'Variância populacional = média dos quadrados dos desvios em relação à média (divide por n).')
# 6) desvio padrão
d = [2, 4, 4, 4, 5, 5, 7, 9]; v = varp(d); assert v == 4
Q(T_DISP, f'O desvio padrão populacional dos valores {lst(d)} é',
  2, [(4, 'Essa é a variância; o desvio padrão é a raiz dela.'), (F(12, 8), 'Calculou o desvio médio (média dos desvios em módulo).'), (7, 'Essa é a amplitude (9 − 2).'), (32, 'Essa é a soma dos quadrados dos desvios.'), (5, 'Essa é a média.')],
  'Média = 40 ÷ 8 = 5. Quadrados dos desvios: 9, 1, 1, 1, 0, 0, 4, 16 → soma 32. Variância = 32 ÷ 8 = 4. Desvio padrão = √4 = 2.',
  'Desvio padrão = raiz quadrada da variância; fica na mesma unidade dos dados.')
# 7) propriedade: aumento de 10% e mais R$ 200
dp = F(400)
Q(T_PROP, 'Os salários dos funcionários de uma agência têm média de R$ 3.000,00 e desvio padrão de R$ 400,00. Todos os salários serão reajustados em 10% e, depois, acrescidos de R$ 200,00. O novo desvio padrão dos salários será',
  dp * F(11, 10), [(dp * F(11, 10) + 200, 'Somou os R$ 200 ao desvio; somar uma constante não muda a dispersão.'), (dp, 'Achou que nada muda; multiplicar por 1,1 aumenta o desvio.'), (dp + 200, 'Somou R$ 200 e ignorou o reajuste.'), (dp * F(121, 100), 'Multiplicou por 1,1² (isso vale para a variância).'),
                   (dp * F(1, 10), 'Calculou só os 10% do desvio.')],
  'Multiplicar todos por 1,1 multiplica o desvio por 1,1: 400 × 1,1 = 440. Somar R$ 200 a todos desloca os dados, mas não muda a dispersão. Novo desvio = R$ 440,00 (a média vira 3.000 × 1,1 + 200 = R$ 3.500,00).',
  'Somar k: a média soma k e o desvio não muda. Multiplicar por k: média × k, desvio × |k| (desvio nunca é negativo) e variância × k².', brl)
# 8) propriedade: variância após 2x − 5
Q(T_PROP, 'Um conjunto de dados tem variância 9. Cada valor do conjunto é multiplicado por 2 e, em seguida, diminuído de 5. A variância do novo conjunto é',
  36, [(18, 'Multiplicou a variância por 2; ela é multiplicada por 2² = 4.'), (13, 'Multiplicou por 2 e subtraiu 5; subtrair não muda a variância.'), (31, 'Multiplicou por 4 e subtraiu 5; subtrair não muda a variância.'), (9, 'Achou que a variância não muda.'), (36 + 25, 'Somou (−5)² = 25; uma constante somada ou subtraída não entra na variância.')],
  'Subtrair 5 de todos não muda a dispersão. Multiplicar por 2 multiplica o desvio por 2 e a variância por 2² = 4: 9 × 4 = 36 (desvio padrão: 3 → 6).',
  'Variância de (a·X + b) = a² · Var(X). O "+ b" some.')
# 9) média de dois grupos
mg = (30 * F(65, 10) + 20 * 8) / 50; assert mg == F(71, 10)
Q(T_MED, 'A turma A, com 30 alunos, teve média 6,5 em uma prova; a turma B, com 20 alunos, teve média 8,0 na mesma prova. A média das duas turmas juntas é',
  mg, [((F(65, 10) + 8) / 2, 'Fez a média simples das médias, sem pesar o tamanho das turmas.'), ((20 * F(65, 10) + 30 * 8) / 50, 'Trocou os pesos das turmas.'), (F(65, 10), 'Essa é a média da turma maior.'), (8, 'Essa é a maior média.')],
  'Soma das notas: 30 × 6,5 + 20 × 8 = 195 + 160 = 355. Média geral = 355 ÷ 50 = 7,1.',
  'Juntar grupos: média ponderada pelas quantidades (some as somas e divida pelo total).')
# 10) valor incluído que muda a média
x = 9 * 13 - 8 * 12; assert x == 21
Q(T_MED, 'A média aritmética de 8 números é 12. Ao incluir-se mais um número no conjunto, a média passa a ser 13. O número incluído é',
  x, [(13, 'Achou que o número incluído é a nova média.'), (8 * 13 - 8 * 12 + 12, 'Calculou a nova soma com 8 números; agora são 9.'), (8 * 13 - 8 * 12, 'Esse é o aumento da soma com 8 números, não o número incluído.'), (9 * 13, 'Essa é a nova soma, não o número incluído.'), (9 * (13 - 12), 'Multiplicou o aumento da média (1) por 9 e esqueceu a média antiga.')],
  'Soma antiga = 8 × 12 = 96. Soma nova = 9 × 13 = 117. Número incluído = 117 − 96 = 21.',
  'Incluiu um valor: soma nova (nova média × nova quantidade) − soma antiga.')
# 11) mediana com n par e dados fora de ordem
d = [12, 7, 15, 9, 20, 7, 11, 18]; o = sorted(d); med = F(o[3] + o[4], 2); assert med == F(23, 2)
Q(T_POS, f'A mediana do conjunto {lst(d)} é',
  med, [(F(d[3] + d[4], 2), 'Não ordenou: usou o 4º e o 5º valores na ordem dada.'), (mean(d), 'Essa é a média.'), (7, 'Essa é a moda.'), (F(o[0] + o[-1], 2), 'Fez a média entre o menor e o maior valor.'), (o[3], 'Usou só o 4º valor; com n par, é a média dos dois centrais.'), (o[4], 'Usou só o 5º valor; com n par, é a média dos dois centrais.')],
  f'Em ordem: {lst(o)}. São 8 valores: a mediana é a média do 4º e do 5º: ({o[3]} + {o[4]}) ÷ 2 = {dec(med)}.',
  'Mediana: primeiro ORDENE. n ímpar: o valor do meio; n par: a média dos dois centrais.')
# 12) valor desconhecido pela mediana
Q(T_POS, 'Os valores 4, 6, x, 9, 10 e 12 estão em ordem crescente, e a mediana desse conjunto é 8,5. O valor de x é',
  8, [(F(17, 2), 'Pôs x igual à mediana.'), (F(17), 'Fez 2 × 8,5 e esqueceu de subtrair o 9.'), (F(51) - 41, 'Usou a regra da MÉDIA (6 × 8,5 − soma dos outros).'), (7, 'Errou os centrais: usou x e 10.')],
  'São 6 valores: a mediana é a média do 3º e do 4º, x e 9. (x + 9) ÷ 2 = 8,5 → x + 9 = 17 → x = 8.',
  'Mediana com valor desconhecido: veja quais posições são as centrais e monte a equação só com elas.')
# 13) variância pela média dos quadrados
Q(T_DISP, 'Em um conjunto de 10 valores, a soma dos valores é 50 e a soma dos quadrados dos valores é 340. O desvio padrão populacional desse conjunto é',
  3, [(9, 'Essa é a variância; falta a raiz.'), (F(340 - 250, 9), 'Dividiu por n − 1 = 9 (variância amostral) e não tirou a raiz.'), (29, 'Subtraiu a média (5), e não o quadrado da média (25).'), (5, 'Essa é a média.')],
  'Média = 50 ÷ 10 = 5. Média dos quadrados = 340 ÷ 10 = 34. Variância = 34 − 5² = 9. Desvio padrão = √9 = 3.',
  'Variância = (média dos quadrados) − (quadrado da média). Desvio padrão = raiz da variância.')
# 14) preço médio ponderado
q, p = [30, 50, 20], [4, 6, 11]; pm = F(sum(a * b for a, b in zip(q, p)), sum(q)); assert pm == F(32, 5)
Q(T_MED, 'Um comerciante comprou 30 kg de um produto a R$ 4,00 o kg, 50 kg a R$ 6,00 o kg e 20 kg a R$ 11,00 o kg. O preço médio pago por kg foi de',
  pm, [(mean(p), 'Fez a média simples dos preços.'), (6, 'Usou o preço da maior compra.'), (F(20 * 4 + 50 * 6 + 30 * 11, 100), 'Trocou as quantidades de R$ 4 e de R$ 11.'), (F(4 + 11, 2), 'Fez a média entre o menor e o maior preço.')],
  'Gasto total = 30 × 4 + 50 × 6 + 20 × 11 = 120 + 300 + 220 = R$ 640,00. Total de kg = 100. Preço médio = 640 ÷ 100 = R$ 6,40.',
  'Preço médio = gasto total ÷ quantidade total (média ponderada pelas quantidades).', brl)
# 15) dois grupos: afirmação correta
a, b = [10, 10, 10, 10], [7, 9, 11, 13]; assert mean(a) == mean(b) == 10 and varp(a) == 0 and varp(b) == 5
QT(T_DISP, 'Considere os conjuntos A = {10, 10, 10, 10} e B = {7, 9, 11, 13}. É correto afirmar:',
   ('A e B têm a mesma média, e o desvio padrão de A é zero.', 'Certa.'),
   [('A e B têm o mesmo desvio padrão, porque têm a mesma média.', 'Médias iguais não dizem nada da dispersão: em A os valores não variam; em B, sim.'),
    ('O desvio padrão de B é maior que a sua variância.', 'A variância de B é 5 e o desvio padrão é √5 ≈ 2,24, menor que 5.'),
    ('A variância de B é 20.', '20 é a soma dos quadrados dos desvios (9 + 1 + 1 + 9); a variância é 20 ÷ 4 = 5.'),
    ('A mediana de B é 11.', 'A mediana de B é a média dos centrais, (9 + 11) ÷ 2 = 10.')],
   'As duas médias são 10. Em A não há desvio nenhum: variância e desvio padrão = 0. Em B: desvios −3, −1, 1, 3 → quadrados 9, 1, 1, 9 → variância 20 ÷ 4 = 5, desvio √5.',
   'Média igual não quer dizer dispersão igual. Desvio padrão zero = todos os valores iguais.')
# 16) valor extremo: média x mediana
d = [3, 5, 6, 8, 10]; d2 = d + [100]; assert mean(d) == F(32, 5) and mean(d2) == 22 and F(d2[2] + d2[3], 2) == 7
QT(T_POS, 'Ao conjunto {3, 5, 6, 8, 10} acrescenta-se o valor 100. Em relação ao conjunto original,',
   ('a média passa de 6,4 para 22, e a mediana passa de 6 para 7.', 'Certa.'),
   [('a média passa de 6,4 para 22, e a mediana não se altera.', 'Com 6 valores, a mediana passa a ser a média dos dois centrais: (6 + 8) ÷ 2 = 7.'),
    ('a média e a mediana passam a ser 22.', 'A mediana quase não sente o valor extremo: vai para 7.'),
    ('a média passa de 6,4 para 22, e a mediana passa de 6 para 8.', 'Usou só o 4º valor; com n par, é a média do 3º e do 4º.'),
    ('a média passa de 6,4 para 18,6, e a mediana passa de 6 para 7.', 'Dividiu a nova soma por 7; são 6 valores (132 ÷ 6 = 22).')],
   'Original: soma 32 → média 6,4; mediana 6. Com o 100: soma 132 ÷ 6 = 22; em ordem 3, 5, 6, 8, 10, 100 → mediana (6 + 8) ÷ 2 = 7.',
   'Valor extremo puxa muito a média e quase nada a mediana: por isso a mediana descreve melhor dados com valores muito fora da curva.')
# 17) média + mediana + moda
d = [2, 3, 4, 4, 4, 6, 8, 9, 13, 17]; mo = 4; med = F(d[4] + d[5], 2); s = mean(d) + med + mo; assert s == 16
Q(T_POS, f'Para o conjunto {lst(d)}, já em ordem crescente, a soma da média aritmética, da mediana e da moda é',
  s, [(mean(d) + d[4] + mo, 'Usou só o 5º valor como mediana (n é par).'), (mean(d) + d[5] + mo, 'Usou só o 6º valor como mediana (n é par).'), (mean(d) + F(d[0] + d[-1], 2) + mo, 'Usou a média entre o menor e o maior valor como mediana.'), (mean(d) + med, 'Esqueceu de somar a moda.'),
      (mean(d) + med + 3, 'Usou a frequência da moda (3) no lugar do valor (4).'), (med + mo, 'Esqueceu de somar a média.')],
  'Média = 70 ÷ 10 = 7. Mediana = média do 5º e do 6º = (4 + 6) ÷ 2 = 5. Moda = 4 (aparece 3 vezes). Soma = 7 + 5 + 4 = 16.',
  'Moda é o VALOR que mais aparece, não quantas vezes ele aparece.')
# 18) variância amostral
d = [4, 8, 6, 10, 12]; m = mean(d); sq = sum((x - m) ** 2 for x in d); assert sq == 40
Q(T_DISP, f'Os valores {lst(d)} formam uma amostra. A variância amostral desses dados é',
  sq / 4, [(sq / 5, 'Dividiu por n = 5 (essa é a populacional); na amostral divide-se por n − 1.'), (sq, 'Somou os quadrados dos desvios e não dividiu.'), (F(12, 5), 'Calculou o desvio médio.'), (F(12 ** 2, 4), 'Somou os desvios em módulo (12) e elevou a soma ao quadrado.')],
  'Média = 40 ÷ 5 = 8. Desvios: −4, 0, −2, 2, 4 → quadrados 16, 0, 4, 4, 16 → soma 40. Amostral: 40 ÷ (5 − 1) = 10.',
  'Amostra: divida a soma dos quadrados dos desvios por n − 1. População: por n. A banca diz qual quer.')
# 19) média ponderada do próprio edital
G = F(48, 10); E_ = (18 - G) / 2; assert E_ == F(33, 5)
Q(T_MED, 'Em um concurso, a nota final é (G + 2E) ÷ 3, em que G é a nota de Conhecimentos Gerais e E a de Conhecimentos Específicos, ambas de 0 a 10. Para ser aprovado, a nota final deve ser no mínimo 6,0. Um candidato que tirou 4,8 em Gerais precisa tirar, no mínimo, em Específicos,',
  E_, [(12 - G, 'Usou média simples (G + E) ÷ 2.'), (6, 'Achou que bastaria 6,0 em Específicos.'), (18 - G, 'Esqueceu de dividir pelo peso 2.'), ((18 - G) / 3, 'Dividiu por 3 duas vezes.'), ((6 - G) / 2, 'Usou 6 como soma ponderada; é preciso multiplicar a média 6 pela soma dos pesos (3).'), (18 - 2 * G, 'Trocou os pesos: pôs o peso 2 em Gerais.')],
  '(4,8 + 2E) ÷ 3 ≥ 6 → 4,8 + 2E ≥ 18 → 2E ≥ 13,2 → E ≥ 6,6.',
  'Média ponderada com nota mínima: multiplique a média pela soma dos pesos para achar a soma ponderada necessária.')
# 20) variância de tabela de frequência
xs, fs = [1, 3, 5], [2, 6, 2]; d = [x for x, f in zip(xs, fs) for _ in range(f)]; v = varp(d); assert v == F(8, 5)
Q(T_DISP, 'Em uma tabela de frequências, o valor 1 aparece 2 vezes, o valor 3 aparece 6 vezes e o valor 5 aparece 2 vezes. A variância populacional desses dados é',
  v, [(F(106, 10), 'Calculou a média dos quadrados (10,6) e esqueceu de subtrair o quadrado da média (9).'), (16, 'Somou os quadrados dos desvios e não dividiu por 10.'), (mean(d), 'Essa é a média.'), (F(8, 10), 'Calculou o desvio médio (média dos desvios em módulo).')],
  'Média = (1 × 2 + 3 × 6 + 5 × 2) ÷ 10 = 30 ÷ 10 = 3. Quadrados dos desvios × frequência: 4 × 2 + 0 × 6 + 4 × 2 = 16. Variância = 16 ÷ 10 = 1,6.',
  'Variância de tabela: cada desvio ao quadrado conta tantas vezes quanto a sua frequência; divida pelo total de dados.')
assert len(QS) == 20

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
    if len(u) == 5 and min(u.values()) >= 3 and max(u.values()) <= 5 and max(len(list(x)) for _, x in itertools.groupby(letras)) <= 2: break
else: raise AssertionError([q['_opc'] for q in QS])
for q, L in zip(QS, letras):
    vals = escolher(q, L); fmt = q.get('fmt', lambda v: v)
    alts = {X: (fmt(v) + '.' if 'texto' not in q else v) for X, (v, _) in zip('ABCDE', vals)}
    q.update({'alternativas': alts, 'gabarito': L,
              'comentarios': {X: (c if c != 'Certa.' else 'Certa: ' + q['resolucao']) for X, (_, c) in zip('ABCDE', vals)},
              'materia': EST, 'habilidade': 'resolver problema',
              'videoaula': {'busca': 'média mediana moda variância desvio padrão questões FCC', 'canais': []}})
    for k in ('certa', 'pool', 'fmt', '_opc', 'texto'): q.pop(k, None)
for q in QS: assert len(set(q['alternativas'].values())) == 5, q['enunciado'][:60]
print(len(QS), Counter(letras), ''.join(letras))

ARQ = 'banestes-estatistica-medidas.json'
with open(CONTEUDO + ARQ, 'w') as f:
    f.write(json.dumps({'tema': TEMA, 'banca': 'FCC', 'materia': EST, 'questoes': QS,
        'fontes': ['Edital Banestes 2026 (FCC), Anexo IV, Matemática/Raciocínio Lógico: "medidas de tendência central (moda, mediana, média aritmética simples e ponderada) e de dispersão (desvio médio, amplitude, variância, desvio padrão)"; nota final (G + 2E) ÷ 3 e aprovação com 6,00 conforme itens 11.2 e 11.3 do edital',
                   'Contas conferidas em Python com frações exatas (fractions.Fraction)']}, ensure_ascii=False, indent=1) + '\n')
cx = json.load(open(CONTEUDO + 'caixa.json'))
iid = 'banestes-estatistica-medidas-v1'
if iid not in {i['id'] for i in cx['itens']}:
    cx['itens'].append({'id': iid, 'tipo': 'simulado', 'titulo': TEMA,
        'descricao': 'Média (inclusão e exclusão, grupos, tabela), média ponderada, mediana (n par, tabela, valor desconhecido), moda, variância populacional e amostral, desvio padrão e o efeito de somar ou multiplicar todos os dados.',
        'arquivo': ARQ, 'data': HOJE})
with open(CONTEUDO + 'caixa.json', 'w') as f:
    f.write(json.dumps(cx, ensure_ascii=False, indent=2))
