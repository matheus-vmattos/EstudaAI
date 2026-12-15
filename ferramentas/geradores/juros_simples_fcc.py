"""Juros simples no nível FCC (15/12): 20 questões de 3 a 5 etapas, calibradas
em 15 questões reais de juros simples da FCC (2013-2018) lidas nas listas
públicas do Estude Grátis: entrada que reduz a base, dois capitais com soma ou
diferença, capital e o seu dobro, montantes em duas datas, frações do capital,
mistura com juros compostos, taxa anual com prazo em meses, a pergunta trocando
juros por montante. Questões novas (nenhuma copiada); contas em Fraction;
alternativas próximas, cada erro com o engano que leva a ele. Rodar desta pasta."""
import json, random, itertools
from fractions import Fraction as F
from collections import Counter
from caminhos import CONTEUDO

rng = random.Random(1515)
HOJE = '2026-12-15'
MF = 'Matemática Financeira'
TEMA = 'Juros simples nível FCC (20 questões)'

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

C_UNI = 'Taxa e prazo na mesma unidade; o "simples" incide só sobre o capital inicial.'

# 1) venda a prazo com entrada
P, E, X, d = F(2400), F(400), F(2120), 45
i = (X / (P - E) - 1) / F(d, 30); assert i == F(4, 100)
Q('Venda a prazo com entrada', f'Uma loja vende um notebook por {brl(P)} à vista ou com entrada de {brl(E)} e mais um pagamento de {brl(X)} 45 dias após a compra. A taxa mensal de juros simples cobrada na venda a prazo é de',
  i, [((X + E - P) / P / F(d, 30), 'Calculou os juros sobre o preço à vista inteiro; a entrada reduz o valor financiado.'), ((X / (P - E) - 1), 'Não converteu: 45 dias = 1,5 mês.'),
      ((X / (P - E) - 1) / 2, 'Usou 2 meses (60 dias).'), ((X - (P - E)) / X / F(d, 30), 'Dividiu os juros pelo valor pago, e não pelo financiado.'), ((X + E - P) / P, 'Calculou sobre o preço à vista e não converteu os 45 dias.')],
  f'Financiado = {brl(P)} − {brl(E)} = {brl(P - E)}. Juros = {brl(X)} − {brl(P - E)} = {brl(X - P + E)}. Prazo = 45/30 = 1,5 mês. i = {brl(X - P + E)} ÷ ({brl(P - E)} × 1,5) = {pct(i)} ao mês.',
  'Venda a prazo: o financiado é o preço à vista MENOS a entrada.', pct)
# 2) dois capitais: soma e diferença dos montantes -> soma dos juros
C1, C2 = F(18000), F(12000); i1, n1 = F(12, 100), 8; i2, n2 = F(15, 100), 10
M1, M2 = C1 * (1 + i1 * F(n1, 12)), C2 * (1 + i2 * F(n2, 12)); dif = M1 - M2; Jt = (M1 - C1) + (M2 - C2)
Q('Dois capitais: soma e diferença', f'Dois capitais somam {brl(C1 + C2)} e são aplicados a juros simples: o primeiro por {n1} meses, à taxa de 12% ao ano, e o segundo por {n2} meses, à taxa de 15% ao ano. O montante da primeira aplicação supera o da segunda em {brl(dif)}. A soma dos juros das duas aplicações é',
  Jt, [((C1 + C2) * i1 * F(n1, 12), 'Aplicou a primeira taxa ao total.'), (C1 * i1 * n1 / 12 + C2 * i2 * n1 / 12, 'Usou 8 meses para as duas.'), ((C1 + C2) * i2 * F(n2, 12), 'Aplicou a segunda taxa ao total.'),
       (C1 * i1 * F(n1, 12), 'Esses são só os juros da primeira.'), (C1 * i1 * F(n2, 12) + C2 * i2 * F(n2, 12), 'Usou 10 meses para as duas.')],
  f'Sejam x e y os capitais: x + y = {brl(C1 + C2)} e x(1 + 0,12 × 8/12) − y(1 + 0,15 × 10/12) = {brl(dif)} → 1,08x − 1,125y = {dec(dif)}. Resolvendo: x = {brl(C1)} e y = {brl(C2)}. Juros: {brl(M1 - C1)} + {brl(M2 - C2)} = {brl(Jt)}.',
  'Dois capitais com soma dada: monte o sistema (soma e diferença dos montantes) e resolva antes de calcular os juros.')
# 3) capital e o seu dobro, mesma taxa
C, i, n1, n2 = F(8000), F(15, 1000), 10, 16
Ma, Mb = C * (1 + i * n1), 2 * C * (1 + i * n2); Jt = (Ma - C) + (Mb - 2 * C)
Q('Capital e o seu dobro', f'Um capital aplicado a juros simples por {n1} meses gerou o montante de {brl(Ma)}. Outro capital, igual ao dobro do primeiro, foi aplicado à mesma taxa por {n2} meses e gerou o montante de {brl(Mb)}. A soma dos juros das duas aplicações é',
  Jt, [(C * i * (n1 + n2), 'Calculou os juros da segunda sobre C, e não sobre 2C.'), (Ma - C, 'Esses são só os juros da primeira.'), (Mb - 2 * C, 'Esses são só os juros da segunda.'),
       (Mb - Ma, 'Subtraiu os montantes.'), (Ma + Mb - 2 * C, 'Subtraiu só 2C da soma dos montantes (os capitais somam 3C).')],
  f'C(1 + 10i) = {brl(Ma)} e 2C(1 + 16i) = {brl(Mb)} → C + 16Ci = {brl(Mb / 2)}. Subtraindo: 6Ci = {brl(Mb / 2 - Ma)} → Ci = {brl(C * i)}; então C = {brl(Ma)} − 10 × {brl(C * i)} = {brl(C)}. Juros: {brl(Ma - C)} + {brl(Mb - 2 * C)} = {brl(Jt)}.',
  'Duas aplicações com a mesma taxa: escreva as duas equações e subtraia para achar C·i (os juros de um mês).')
# 4) mesma data, maior fica k meses a mais -> montante do maior
c1, c2, ia, k = F(15000), F(24000), F(12, 100), 3
t = 5; Jt = c1 * ia * F(t, 12) + c2 * ia * F(t + k, 12); Mmaior = c2 * (1 + ia * F(t + k, 12))
Q('Dois capitais, prazos diferentes', f'Na mesma data, os capitais de {brl(c1)} e {brl(c2)} foram aplicados a juros simples de 12% ao ano. O capital maior ficou aplicado {k} meses a mais que o menor, e a soma dos juros das duas aplicações foi {brl(Jt)}. O montante correspondente ao capital maior foi',
  Mmaior, [(c2 * ia * F(t + k, 12), 'Esses são só os juros do capital maior: a pergunta é o montante.'), (c2 * (1 + ia * F(t, 12)), 'Usou o prazo do capital menor.'), (c2 * (1 + ia * F(t + k + 1, 12)), 'Contou um mês a mais.'),
           (c2 + Jt, 'Somou ao capital maior os juros das DUAS aplicações.'), (c2 * (1 + ia * F(t + k - 1, 12)), 'Contou um mês a menos.'), (c2 * (1 + ia * F(2 * t + k, 12)), 'Somou os prazos das duas aplicações.')],
  f'Mês a 12% ao ano = 1% ao mês. Se o menor fica t meses: {dec(c1 * F(1, 100))}t + {dec(c2 * F(1, 100))}(t + {k}) = {dec(Jt)} → {dec((c1 + c2) / 100)}t = {dec(Jt - c2 * k / 100)} → t = {t}. Maior: {t + k} meses → J = {brl(c2 * ia * F(t + k, 12))}; M = {brl(Mmaior)}.',
  'Prazos ligados ("k meses a mais"): chame o menor de t, escreva os juros em função de t e só no fim responda o que a pergunta pede (montante).')
# 5) dois montantes -> prazo para certos juros
C, i = F(16000), F(125, 10000); n1, n2 = 6, 10; M1, M2 = C * (1 + i * n1), C * (1 + i * n2); Jalvo = F(3000); t = Jalvo / (C * i)
assert t == 15
Q('Montantes em duas datas', f'Um capital aplicado a juros simples, sempre à mesma taxa, gera o montante de {brl(M1)} em {n1} meses e de {brl(M2)} em {n2} meses. O número de meses necessário para que os juros sejam de {brl(Jalvo)} é',
  t, [(Jalvo / ((M2 - M1) / (n2 - n1)) - n1, 'Subtraiu o primeiro prazo.'), (Jalvo / ((M2 - M1) / (n2 - n1)) + n1, 'Somou o primeiro prazo.'), (Jalvo / ((M2 - M1) / (n2 - n1)) + n2, 'Somou o segundo prazo.'), (Jalvo / (M2 - M1), 'Dividiu pela diferença inteira dos montantes, não pelos juros de 1 mês.'),
      (Jalvo / ((M2 - M1) / n1), f'Dividiu a diferença dos montantes por {n1}, e não por {n2 - n1}.'), (Jalvo / ((M2 - M1) / n2), f'Dividiu a diferença dos montantes por {n2}, e não por {n2 - n1}.')],
  f'Juros de 1 mês = ({brl(M2)} − {brl(M1)}) ÷ ({n2} − {n1}) = {brl(C * i)}. Capital = {brl(M1)} − {n1} × {brl(C * i)} = {brl(C)}. Prazo = {brl(Jalvo)} ÷ {brl(C * i)} = {meses(t)}.',
  'Dois montantes: a diferença dividida pela diferença de prazos dá os juros de 1 mês (C·i).', meses)
# 6) frações do capital com períodos diferentes
C = F(9000); a = C * F(2, 5); b = C - a; Jt = a * F(2, 100) * 6 + b * F(3, 100) * 3
Q('Frações do capital', f'Um capital C foi aplicado por um semestre a juros simples: 2/5 de C à taxa de 2% ao mês e o restante à taxa de 3% ao bimestre. Se os juros totais foram de {brl(Jt)}, o valor de C é',
  C, [(Jt / (F(2, 100) * 6), 'Aplicou 2% ao mês ao capital inteiro.'), (Jt / (F(2, 5) * F(2, 100) * 6 + F(3, 5) * F(3, 100) * 6), 'Usou 3% como taxa mensal (são 3 bimestres, não 6).'),
      (Jt / (F(3, 5) * F(2, 100) * 6 + F(2, 5) * F(3, 100) * 3), 'Trocou as frações (3/5 a 2% e 2/5 a 3%).'), (Jt / (F(3, 100) * 3), 'Aplicou 3% ao bimestre ao capital inteiro.')],
  f'Semestre = 6 meses = 3 bimestres. Juros: (2/5)C × 2% × 6 + (3/5)C × 3% × 3 = 0,048C + 0,054C = 0,102C = {brl(Jt)} → C = {brl(C)}.',
  'Capital em frações: cada parte com sua taxa e o prazo convertido na unidade dela (bimestre, trimestre).')
# 7) simples + composto
tot = F(40000); p1 = tot * F(35, 100); p2 = tot - p1; J2 = p2 * (F(105, 100) ** 2 - 1); M1 = p1 * (1 + F(9, 100) * F(5, 12))
Q('Juros simples e compostos juntos', f'Uma pessoa aplicou 35% do seu capital a juros simples de 9% ao ano por 5 meses. O restante foi aplicado a juros compostos de 5% ao semestre, por um ano, rendendo {brl(J2)} de juros. O montante da primeira aplicação foi',
  M1, [(p1 * F(9, 100) * F(5, 12), 'Esses são os juros da primeira, não o montante.'), (p1 * (1 + F(9, 100) * 5), 'Não converteu: usou 9% ao ANO com 5 MESES.'),
       (p1, 'Esse é o capital da primeira.'), (p2 * (1 + F(9, 100) * F(5, 12)), 'Usou os 65% na primeira aplicação.'), (tot * (1 + F(9, 100) * F(5, 12)), 'Aplicou a taxa ao capital total, e não aos 35%.')],
  f'Composta: J = C₂(1,05² − 1) = 0,1025 C₂ = {brl(J2)} → C₂ = {brl(p2)} (65% do total) → total = {brl(tot)}. Primeira: C₁ = 35% = {brl(p1)}; J = {brl(p1)} × 9% × 5/12 = {brl(M1 - p1)}; M = {brl(M1)}.',
  'Questão mista: resolva primeiro a parte que tem o dado (aqui, a composta) para descobrir o capital; depois volte à simples.')
# 8) simples, depois composto: taxa anual da simples
C = F(50000); ia = F(108, 1000); n = 10; M1 = C * (1 + ia * F(n, 12)); Mf = M1 * F(103, 100) ** 2
Q('Simples seguida de composta', f'Um capital de {brl(C)} foi aplicado a juros simples por {n} meses. Todo o montante foi reaplicado a juros compostos de 3% ao trimestre, por um semestre, resultando em {brl(Mf)}. A taxa anual da aplicação a juros simples era de',
  ia, [(ia / 12, 'Essa é a taxa MENSAL.'), (ia * F(10, 12), 'Essa é a taxa do período de 10 meses, não a anual.'), ((Mf / F(103, 100) / C - 1) * F(12, 10), 'Desfez só um trimestre (dividiu por 1,03, não por 1,03²).'),
       ((Mf / C - 1) * F(12, 10), 'Não desfez a aplicação composta.'), ((M1 / C - 1) * F(12, 8), 'Usou 8 meses em vez de 10.')],
  f'Montante antes da composta: {brl(Mf)} ÷ 1,03² = {brl(Mf)} ÷ 1,0609 = {brl(M1)}. Juros simples: {brl(M1 - C)} = {brl(C)} × i × 10 → i = {pct(ia / 12)} ao mês → {pct(ia)} ao ano.',
  'Aplicação em duas etapas: desfaça a última (dividir pelo fator composto) para achar o montante da primeira.', pct)
# 9) mesmo montante: composto com nominal x simples em 10 meses
C = F(20000); Mc = C * F(105, 100) ** 2; i = (Mc / C - 1) / F(10, 12)
Q('Composto × simples: mesmo montante', f'Um capital de {brl(C)} foi aplicado por um ano à taxa nominal de 10% ao ano, com capitalização semestral. Para obter o mesmo montante em 10 meses, a juros simples, a taxa anual deveria ser de',
  i, [(F(10, 100), 'Usou a taxa nominal como se fosse simples em 12 meses.'), ((Mc / C - 1), 'Essa é a taxa efetiva anual da composta (prazo de 1 ano).'), (F(12, 100), 'Usou 10% em 10 meses.'), ((Mc / C - 1) / 10, 'Essa é a taxa MENSAL.'), ((F(11, 10) ** 2 - 1) / F(10, 12), 'Usou 10% ao semestre: a nominal anual precisa ser dividida por 2.')],
  f'Nominal 10% a.a. com capitalização semestral = 5% ao semestre. Montante: {brl(C)} × 1,05² = {brl(Mc)} (juros {brl(Mc - C)}). Simples em 10/12 de ano: {brl(Mc - C)} = {brl(C)} × i × 10/12 → i = {pct(i)} ao ano.',
  'Taxa nominal: divida pelo número de capitalizações (efetiva do período) antes de capitalizar.', pct)
# 10) retirada após simples
C = F(30000); M1 = C * (1 + F(75, 1000) * F(8, 6)); R = F(6000); resto = M1 - R; J2 = resto * F(2, 100) * 6
Q('Retirada entre duas aplicações', f'Um capital foi aplicado por 8 meses a juros simples de 7,5% ao semestre. No resgate, a pessoa retirou {brl(R)} e aplicou o restante do montante a juros simples de 2% ao mês, por 6 meses, obtendo {brl(J2)} de juros. O capital inicial era de',
  C, [(J2 / (F(2, 100) * 6) + R, 'Somou a retirada ao restante, mas esqueceu de tirar os juros da primeira.'), ((J2 / (F(2, 100) * 6) + R) / (1 + F(75, 1000) * 8), 'Não converteu: usou 7,5% ao MÊS.'),
      ((J2 / (F(2, 100) * 6)) / (1 + F(75, 1000) * F(8, 6)), 'Esqueceu de somar a retirada.'), ((J2 / (F(2, 100) * 6) + R) / (1 + F(75, 1000)), 'Usou um semestre só.'), ((J2 / (F(2, 100) * 6) - R) / (1 + F(75, 1000) * F(8, 6)), 'Subtraiu a retirada em vez de somar.')],
  f'Segunda: J = resto × 2% × 6 = 0,12 × resto = {brl(J2)} → resto = {brl(resto)}. Montante da primeira = {brl(resto)} + {brl(R)} = {brl(M1)}. 8 meses = 8/6 de semestre: C × (1 + 0,075 × 8/6) = C × 1,1 = {brl(M1)} → C = {brl(C)}.',
  'Retirada: o que sai vem do MONTANTE. Volte de trás para frente: resto → montante → capital.')
# 11) mesmo montante, taxas diferentes -> capital menor
Mfin, n = F(26400), 10; i1, i2 = F(2, 100), F(3, 100); A, B = Mfin / (1 + i1 * n), Mfin / (1 + i2 * n)
Q('Montantes iguais', f'Dois capitais foram aplicados na mesma data, por {n} meses, a juros simples: um a 2% ao mês e o outro a 3% ao mês. Ao final, os dois montantes eram iguais a {brl(Mfin)}. A diferença entre os capitais aplicados é de',
  A - B, [(Mfin * (i2 - i1) * n, 'Aplicou a diferença das taxas ao montante.'), (Mfin / (1 + (i2 - i1) * n) - Mfin / (1 + i2 * n), 'Usou a diferença das taxas como taxa do primeiro.'), (A * (i2 - i1) * n, 'Calculou juros de 1% sobre o maior.'), (Mfin - B, 'Esses são os juros do capital a 3%.'), (Mfin / (1 + i1) - Mfin / (1 + i2), 'Esqueceu de multiplicar a taxa pelo prazo (dividiu por 1,02 e 1,03).')],
  f'Capital a 2%: {brl(Mfin)} ÷ 1,2 = {brl(A)}. Capital a 3%: {brl(Mfin)} ÷ 1,3 = {brl(B)}. Diferença: {brl(A - B)}.',
  'Montante conhecido: C = M ÷ (1 + i·n). Nunca aplique a taxa ao montante.')
# 12) em quantos dias os montantes se igualam
c1, c2 = F(14000), F(12000); i1, i2 = F(1, 100), F(2, 100)
t = (c2 - c1) / (c1 * i1 - c2 * i2); assert t > 0
dias = t * 30
Q('Quando os montantes se igualam', f'Na mesma data, {brl(c1)} foram aplicados a juros simples de 1% ao mês e {brl(c2)} a juros simples de 2% ao mês. Considerando o mês comercial de 30 dias, os dois montantes serão iguais após',
  dias, [(t, 'Respondeu em meses, e não em dias.'), ((c1 - c2) / (c2 * i2) * 30, 'Dividiu a diferença dos capitais só pelos juros mensais do menor.'), ((c1 - c2) / (c1 * i2 - c2 * i1) * 30, 'Trocou as taxas dos capitais.'),
         ((c1 - c2) / (c2 * (i2 - i1)) * 30, 'Usou o capital menor com a diferença das taxas.'), (t * 31, 'Usou meses de 31 dias.')],
  f'{dec(c1)}(1 + 0,01t) = {dec(c2)}(1 + 0,02t) → {dec(c1)} + {dec(c1 * i1)}t = {dec(c2)} + {dec(c2 * i2)}t → {dec(c2 * i2 - c1 * i1)}t = {dec(c1 - c2)} → t = {dec(t)} meses = {dec(dias)} dias.',
  'Montantes iguais: iguale as duas expressões C(1 + i·t) e resolva para t.', lambda v: dec(v) + ' dias')
# 13) comercial x exato: diferença -> capital
C, ia, d = F(146000), F(18, 100), 72
dif = C * ia * F(d, 360) - C * ia * F(d, 365)
Q('Juro comercial × exato', f'Um capital foi aplicado por {d} dias a juros simples de 18% ao ano. A diferença entre os juros comerciais (ano de 360 dias) e os juros exatos (ano de 365 dias) foi de {brl(dif)}. O capital aplicado foi de',
  C, [(dif / (ia * F(d, 360)), 'Tratou a diferença como se fosse o juro comercial inteiro.'), (dif / (ia * F(d, 365)), 'Tratou a diferença como se fosse o juro exato inteiro.'), (dif / (ia * d * F(10, 360 * 365)), 'Usou 10 dias de diferença entre os anos (são 5).'), (dif / (ia * d * F(5, 360 * 360)), 'Usou 360 × 360 no denominador.'), (dif / (ia * d * F(1, 360 * 365)), 'Esqueceu o 5 do numerador (365 − 360).')],
  f'Diferença = C × 0,18 × 72 × (1/360 − 1/365) = C × 0,18 × 72 × 5/(360 × 365) = C × {dec(ia * d * F(5, 360 * 365))} = {brl(dif)} → C = {brl(C)}.',
  'Comercial − exato = C·i·d·(1/360 − 1/365): a diferença existe porque o ano comercial é menor.')
# 14) taxa média de duas aplicações
a, b = F(12000), F(8000); ia, ib = F(2, 100), F(35, 1000); im = (a * ia + b * ib) / (a + b)
Q('Taxa média', f'Uma empresa aplicou {brl(a)} a juros simples de 2% ao mês e {brl(b)} a 3,5% ao mês, pelo mesmo prazo. A taxa mensal única que, aplicada ao total, renderia os mesmos juros é de',
  im, [((ia + ib) / 2, 'Fez a média simples das taxas, sem considerar os capitais.'), (ia, 'Essa é a menor taxa.'), (ib, 'Essa é a maior taxa.'), ((a * ib + b * ia) / (a + b), 'Trocou as taxas dos capitais.'), (ia + ib, 'Somou as taxas.')],
  f'Juros por mês: {brl(a)} × 2% + {brl(b)} × 3,5% = {brl(a * ia)} + {brl(b * ib)} = {brl(a * ia + b * ib)}. Taxa média = {brl(a * ia + b * ib)} ÷ {brl(a + b)} = {pct(im)} ao mês.',
  'Taxa média = média das taxas PONDERADA pelos capitais.', pct)
# 15) pagamento parcial
D = F(10000); i = F(3, 100); P1 = F(4600)
saldo = D * (1 + i * 2) - P1; final = saldo * (1 + i * 3)
Q('Pagamento parcial', f'Uma dívida de {brl(D)} está sujeita a juros simples de 3% ao mês. Após 2 meses, o devedor pagou {brl(P1)}. O saldo passou a render juros simples à mesma taxa e foi quitado 3 meses depois. O valor pago na quitação foi',
  final, [(D * (1 + i * 5) - P1, 'Calculou os juros de 5 meses sobre a dívida inteira, ignorando o pagamento parcial.'), (saldo, 'Esse é o saldo logo após o pagamento parcial.'), ((D - P1) * (1 + i * 5), 'Tirou o pagamento do capital e aplicou 5 meses.'),
          (saldo * (1 + i * 2), 'Usou 2 meses na segunda etapa.'), (saldo * (1 + i * 4), 'Usou 4 meses na segunda etapa.')],
  f'Após 2 meses: {brl(D)} × 1,06 = {brl(D * (1 + i * 2))}. Menos o pagamento: saldo = {brl(saldo)}. Mais 3 meses: {brl(saldo)} × 1,09 = {brl(final)}.',
  'Pagamento parcial (convenção usual da banca): leve a dívida até a data do pagamento, abata, e só então siga com o saldo.')
# 16) capital triplica com taxa anual -> anos e meses
ia = F(16, 100); n = 2 / ia
assert n == F(25, 2)
Q('Capital que triplica (taxa anual)', 'A juros simples de 16% ao ano, um capital triplica de valor em',
  n, [(1 / ia, 'Esse é o prazo para DOBRAR.'), (3 / ia, 'Tratou 3C como juros; para triplicar, os juros são 2C.'), (F(12), 'Arredondou para baixo: 2 ÷ 0,16 = 12,5 exatos.'), (F(13), 'Arredondou para cima: 2 ÷ 0,16 = 12,5 exatos.')],
  'Triplicar: M = 3C → juros = 2C. 2C = C × 0,16 × n → n = 2 ÷ 0,16 = 12,5 anos = 12 anos e 6 meses.',
  'Multiplicar por k: juros = (k − 1)·C → n = (k − 1) ÷ i.', lambda v: dec(v) + ' anos')
# 17) reaplicação
C = F(25000); M1 = C * (1 + F(18, 100) * F(8, 12)); M2 = M1 * (1 + F(15, 1000) * 6)
Q('Reaplicação do montante', f'Um capital de {brl(C)} foi aplicado a juros simples de 18% ao ano por 8 meses. O montante foi reaplicado, também a juros simples, à taxa de 1,5% ao mês por mais 6 meses. O montante final foi',
  M2, [(C * (1 + F(18, 100) * F(8, 12) + F(15, 1000) * 6), 'Calculou os juros da segunda etapa sobre o capital inicial, e não sobre o montante.'), (C * (1 + F(18, 100) * 8) * (1 + F(15, 1000) * 6), 'Não converteu os 18% ao ano.'),
       (M1, 'Esse é o montante da primeira etapa.'), (C * (1 + F(15, 1000) * 14), 'Usou 1,5% ao mês nos 14 meses.'), (M1 * (1 + F(15, 1000) * 5), 'Usou 5 meses na segunda etapa.'), (M1 * F(1015, 1000) ** 6, 'Capitalizou a segunda etapa (juros compostos).')],
  f'1ª: 18% a.a. = 1,5% a.m. → M₁ = {brl(C)} × (1 + 0,015 × 8) = {brl(M1)}. 2ª (sobre M₁): M₂ = {brl(M1)} × (1 + 0,015 × 6) = {brl(M2)}.',
  'Reaplicar o montante: a segunda etapa usa o MONTANTE como novo capital.')
# 18) simples x composto: diferença de juros -> capital
C, i, n = F(40000), F(5, 100), 3; difj = C * ((1 + i) ** n - 1) - C * i * n
Q('Juros simples × compostos', f'Aplicando um capital por {n} meses à taxa de 5% ao mês, os juros compostos superam os juros simples em {brl(difj)}. O capital aplicado é de',
  C, [(difj / (i * n), 'Dividiu a diferença pela taxa simples do período.'), (difj / i ** 2, 'Usou só i² (vale para 2 meses, não 3).'), (difj / ((1 + i) ** n - 1), 'Dividiu pela taxa composta inteira, sem tirar a simples.'), (difj / (i ** 2 * 3), 'Usou 3·i² sem o i³.')],
  f'Diferença = C[(1,05³ − 1) − 0,15] = C(0,157625 − 0,15) = 0,007625C = {brl(difj)} → C = {brl(C)}.',
  'Composto rende mais que simples a partir do 2º período; a diferença é C[(1 + i)ⁿ − 1 − i·n].')
# 19) juros como fração do montante
i = F(25, 1000); n = F(3, 5) / ((1 - F(3, 8)) * i) * F(5, 8)
J_M = F(3, 8)  # juros = 3/8 do montante -> juros = 3/5 do capital
n = F(3, 5) / i; assert n == 24
Q('Juros como fração do montante', 'Um capital foi aplicado a juros simples de 2,5% ao mês. Ao final, os juros correspondiam a 3/8 do montante. O prazo da aplicação foi de',
  n, [(F(3, 8) / i, 'Tomou os juros como 3/8 do CAPITAL; são 3/8 do montante.'), (F(5, 8) / i, 'Usou 5/8 (a parte do capital no montante).'), (F(3, 5) / F(3, 100), 'Calculou com 3% ao mês.'), (1 / i, 'Considerou que o montante dobrou (juros = capital).')],
  'J = 3/8 de M → C = 5/8 de M → J/C = (3/8)/(5/8) = 3/5 = 60%. Como J/C = i·n: 0,6 = 0,025 × n → n = 24 meses.',
  'Se J é uma fração do MONTANTE, converta para fração do CAPITAL antes de usar J = C·i·n.', meses)
# 20) entrada e duas parcelas? -> mais simples: preço à vista, entrada, 2 pagamentos, taxa dada -> preço à vista
i = F(4, 100); E = F(1000); p30, p60 = F(1560), F(1620)
av = E + p30 / (1 + i) + p60 / (1 + 2 * i)
Q('Valor à vista equivalente', f'Um eletrodoméstico é vendido com entrada de {brl(E)} e mais dois pagamentos: {brl(p30)} após 30 dias e {brl(p60)} após 60 dias. Considerando juros simples de 4% ao mês e desconto racional (por dentro) em cada parcela, o preço à vista equivalente é',
  av, [(E + p30 + p60, 'Somou tudo sem descontar os juros.'), (E + (p30 + p60) / (1 + 2 * i), 'Descontou as duas parcelas por 2 meses.'), (E + (p30 + p60) / (1 + i), 'Descontou as duas parcelas por 1 mês.'),
       (E + p30 * (1 - i) + p60 * (1 - 2 * i), 'Usou desconto comercial (por fora).'), (p30 / (1 + i) + p60 / (1 + 2 * i), 'Esqueceu a entrada.')],
  f'Cada parcela volta para hoje dividindo por (1 + i·n): {brl(p30)} ÷ 1,04 = {brl(p30 / (1 + i))}; {brl(p60)} ÷ 1,08 = {brl(p60 / (1 + 2 * i))}. À vista = {brl(E)} + {brl(p30 / (1 + i))} + {brl(p60 / (1 + 2 * i))} = {brl(av)}.',
  'Preço à vista equivalente: entrada + cada parcela trazida a valor presente (÷ (1 + i·n) no simples).')
assert len(QS) == 20

def escolher(q, L):
    k = 'ABCDE'.index(L)
    ab = sorted([x for x in q['pool'] if x[0] < q['certa']], key=lambda x: -x[0])
    ac = sorted([x for x in q['pool'] if x[0] > q['certa']], key=lambda x: x[0])
    if len(ab) < k or len(ac) < 4 - k: return None
    return sorted(ab[:k] + [(q['certa'], 'Certa.')] + ac[:4 - k], key=lambda x: x[0])
for q in QS: q['_opc'] = [L for L in 'ABCDE' if escolher(q, L)]
for t in range(2000000):
    rng.shuffle(QS)
    letras = [rng.choice(q['_opc']) for q in QS]
    usado = Counter(letras)
    ok = min(usado.get(L, 0) for L in 'ABCDE') >= 3 and max(usado.values()) <= 6 and max(len(list(x)) for _, x in itertools.groupby(letras)) <= 2
    if ok: break
assert ok and min(usado.get(L, 0) for L in 'ABCDE') >= 3, usado
for q, L in zip(QS, letras):
    vals = escolher(q, L)
    q.update({'alternativas': {X: q['fmt'](v) + '.' for X, (v, _) in zip('ABCDE', vals)}, 'gabarito': L,
              'comentarios': {X: (c if c != 'Certa.' else 'Certa: ' + q['resolucao']) for X, (_, c) in zip('ABCDE', vals)},
              'materia': MF, 'habilidade': 'resolver problema',
              'videoaula': {'busca': 'juros simples questões FCC resolvidas dois capitais', 'canais': []}})
    for k in ('certa', 'pool', 'fmt', '_opc'): del q[k]
g = [q['gabarito'] for q in QS]
assert max(len(list(x)) for _, x in itertools.groupby(g)) <= 2
for q in QS: assert len(set(q['alternativas'].values())) == 5, q['enunciado'][:60]
print(len(QS), Counter(g), ''.join(g))

ARQ = 'banestes-juros-simples-fcc.json'
with open(CONTEUDO + ARQ, 'w') as f:
    f.write(json.dumps({'tema': TEMA, 'banca': 'FCC', 'materia': MF, 'questoes': QS,
        'fontes': ['Nível calibrado em 15 questões reais de juros simples da FCC (2013-2018), lidas em listas públicas do Estude Grátis (banca FCC, Matemática Financeira); as 20 questões são novas',
                   'Contas conferidas em Python com frações exatas (fractions.Fraction)']}, ensure_ascii=False, indent=1) + '\n')
cx = json.load(open(CONTEUDO + 'caixa.json'))
iid = 'banestes-juros-simples-fcc-v1'
if iid not in {i['id'] for i in cx['itens']}:
    cx['itens'].append({'id': iid, 'tipo': 'simulado', 'titulo': TEMA,
        'descricao': '20 questões de 3 a 5 etapas, no padrão das provas da FCC: entrada, dois capitais, capital e o dobro, montantes em duas datas, frações do capital, mistura com compostos, taxa nominal, pagamento parcial. Alternativas próximas.',
        'arquivo': ARQ, 'data': HOJE})
with open(CONTEUDO + 'caixa.json', 'w') as f:
    f.write(json.dumps(cx, ensure_ascii=False, indent=2))
