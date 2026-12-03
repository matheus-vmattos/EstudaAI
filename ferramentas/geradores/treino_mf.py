"""Treino de Matemática Financeira: 40 questões misturadas (juros simples e
compostos, taxas, desconto, amortização), cada resposta calculada com Fraction,
cada alternativa errada vinda de um engano típico, explicado. Quando a FCC
daria uma potência pronta, o enunciado dá o fator."""
from caminhos import CONTEUDO
import sys, json, random
from fractions import Fraction as F
from collections import Counter
import treino2 as t2
from treino_base import dec, mil, reais
t2.CAP = 4
_pv = t2.passo_vizinho
def _passo(c):  # taxas (< 1): o vizinho é 1 ponto percentual, não 50
    c = F(c)
    return F(1, 100) if c < 1 else _pv(c)
t2.passo_vizinho = _passo

def R(x): return reais(F(x).limit_denominator(10**6)) if (F(x) * 100).denominator == 1 else None
def rs(x):  # reais com arredondamento ao centavo (para o texto)
    x = F(x); c = F(round(x * 100), 100); return reais(c)
def pct(x):
    x = F(x) * 100
    return (dec(x) if (x * 100).denominator == 1 else f'{float(x):.2f}'.replace('.', ',')) + '%'
def fr(p): return f'{p}%'
def cent(x): return F(round(F(x) * 100), 100)

T_JS, T_JC, T_TX, T_DESC, T_AMORT, T_EQ = 'Juros simples', 'Juros compostos', 'Taxas: proporcional, equivalente, nominal e real', 'Desconto simples', 'Sistemas de amortização', 'Valor presente e equivalência'
E = {
 T_JS: 'Explique a diferença entre juros simples e compostos com um exemplo seu de 3 meses: em qual deles o juro de cada mês é sempre o mesmo, e por quê?',
 T_JC: 'Por que, nos juros compostos, o juro de cada mês é maior que o do mês anterior? Explique com o fator (1 + i) e um exemplo seu.',
 T_TX: 'Qual a diferença entre taxa proporcional e taxa equivalente? Por que 1% ao mês composto não dá 12% ao ano?',
 T_DESC: 'Explique a diferença entre desconto comercial (por fora) e racional (por dentro): sobre qual valor cada um calcula o desconto?',
 T_AMORT: 'No SAC, por que a prestação cai a cada mês, e na Tabela Price ela fica igual? Explique pelo que acontece com os juros e a amortização.',
 T_EQ: 'O que significa dizer que R$ 1.000 hoje e R$ 1.100 daqui a um mês são "equivalentes" a 10% ao mês? Como você compara pagamentos em datas diferentes?',
}
C = {
 T_JS: 'Juros simples: o juro de cada período é sempre sobre o capital inicial. J = C · i · n e M = C · (1 + i · n). Taxa e prazo na mesma unidade.',
 T_JC: 'Juros compostos: juro sobre juro. M = C · (1 + i)^n. Cada período multiplica pelo mesmo fator (1 + i).',
 T_TX: 'Proporcional (simples): divide ou multiplica a taxa pelo tempo (12% a.a. → 1% a.m.). Equivalente (composta): (1 + i_mês)^12 = 1 + i_ano. Nominal capitalizada: a taxa dita "ao ano, capitalizada mensalmente" vira taxa efetiva mensal pela divisão; a efetiva anual sai do fator. Real: (1 + aparente) = (1 + real) · (1 + inflação).',
 T_DESC: 'Desconto comercial (por fora): D = N · d · n, sobre o valor NOMINAL. Racional (por dentro): A = N ÷ (1 + i · n), o desconto é sobre o valor ATUAL. Para a mesma taxa, o comercial é maior.',
 T_AMORT: 'SAC: amortização constante (dívida ÷ n); juros sobre o saldo, que cai; prestação decrescente. Price: prestação constante; no começo quase tudo é juro.',
 T_EQ: 'Dinheiro em datas diferentes só se compara levado à mesma data: VF = VP · (1 + i)^n e VP = VF ÷ (1 + i)^n.',
}

def js_juros(p):
    c = p.rng.choice([1000, 1200, 1500, 2000, 2400, 2500, 3000, 4000, 5000, 6000, 8000, 10000, 12000, 15000, 20000]); i = p.rng.choice([1, 2, 3, 4, 5, 6]); n = p.rng.randint(2, 12)
    j = F(c * i * n, 100)
    comp = F(c) * (1 + F(i, 100)) ** n - c
    p.num('js_juros', (c, i, n), T_JS, f'Um capital de {reais(c)} foi aplicado a juros simples de {i}% ao mês durante {n} meses. Os juros obtidos foram de',
          j, [(j + c, f'{rs(j + c)} é o MONTANTE (capital + juros); a pergunta é só os juros.'),
              (F(c * i, 100), f'{rs(F(c * i, 100))} é o juro de 1 mês; faltou multiplicar por {n}.'),
              (cent(comp), f'{rs(comp)} seria a juros COMPOSTOS; aqui é simples.'),
              (F(c * i * n, 1000), 'Errou a vírgula: i = ' + f'{i}% = {i}/100, não {i}/1.000.')], reais,
          [f'Juros simples: J = C · i · n.', f'J = {mil(c)} × {i}/100 × {n} = {rs(j)}.', f'(Por mês: {rs(F(c * i, 100))}; em {n} meses, sempre o mesmo valor.)'],
          C[T_JS], E[T_JS], 'calcular')

def js_taxa(p):
    c = p.rng.choice([2000, 2500, 4000, 5000, 8000, 10000]); i = p.rng.choice([1, 2, 3, 4, 5]); n = p.rng.choice([4, 5, 6, 8, 10, 12])
    m = F(c) * (1 + F(i * n, 100))
    fmt = lambda v: pct(v) + ' ao mês'
    p.num('js_taxa', (c, i, n), T_JS, f'Um capital de {reais(c)}, aplicado a juros simples, gerou o montante de {rs(m)} em {n} meses. A taxa mensal foi de',
          F(i, 100), [(F(i * n, 100), f'{pct(F(i * n, 100))} é a taxa do PERÍODO todo ({n} meses); divida por {n}.'),
                      (F(i, 100) * 2, 'Confira: J = M − C, e i = J ÷ (C · n).'),
                      (F(i * n, 100) / 2, 'Dividiu pelo número errado: são ' + f'{n} meses.'),
                      ((m / c) - 1 if (m / c) - 1 != F(i * n, 100) else F(i, 200), 'Confundiu montante com juros.')], fmt,
          [f'J = M − C = {rs(m)} − {reais(c)} = {rs(m - c)}.', f'i = J ÷ (C · n) = {mil(m - c)} ÷ ({mil(c)} × {n}) = {pct(F(i, 100))} ao mês.'],
          C[T_JS], E[T_JS], 'calcular')

def jc_montante(p):
    c = p.rng.choice([1000, 2000, 5000, 10000, 20000]); i = p.rng.choice([2, 5, 10, 20]); n = p.rng.choice([2, 3])
    fator = (1 + F(i, 100)) ** n; m = F(c) * fator
    simples = F(c) * (1 + F(i * n, 100))
    p.num('jc_montante', (c, i, n), T_JC, f'Um capital de {reais(c)} é aplicado a juros compostos de {i}% ao mês. Após {n} meses, o montante será de',
          m, [(simples, f'{rs(simples)} é o montante a juros SIMPLES: faltou o juro sobre juro.'),
              (m - c, f'{rs(m - c)} são só os juros; o montante soma o capital.'),
              (F(c) * (1 + F(i, 100)), f'{rs(F(c) * (1 + F(i, 100)))} é o montante de 1 mês só.'),
              (F(c) * (1 + F(i, 100)) ** (n + 1), f'Elevou a {n + 1}; o prazo é {n} meses.')], reais,
          [f'M = C · (1 + i)^n = {mil(c)} × (1 + {dec(F(i, 100))})^{n}.', f'(1,{i:02d})^{n} = {dec(fator)}' if i < 100 else '', f'M = {mil(c)} × {dec(fator)} = {rs(m)}.',
           f'Compare: a juros simples daria {rs(simples)}; a diferença ({rs(m - simples)}) é o juro sobre juro.'],
          C[T_JC], E[T_JC], 'calcular')

def jc_capital(p):
    i, n, fat = p.rng.choice([(10, 2, F(121, 100)), (20, 2, F(144, 100)), (10, 3, F(1331, 1000)), (5, 2, F(11025, 10000))])
    c = p.rng.choice([1000, 2000, 4000, 5000, 8000, 10000]); m = c * fat
    p.num('jc_capital', (i, n, c), T_JC, f'Qual capital, aplicado a juros compostos de {i}% ao mês, gera o montante de {rs(m)} em {n} meses? (Use (1 + {dec(F(i, 100))})^{n} = {dec(fat)}.)',
          c, [(m / (1 + F(i * n, 100)), f'Dividiu por (1 + {i}% × {n}): isso é juros simples.'),
              (m - m * F(i * n, 100), 'Tirou o juro como se fosse desconto sobre o montante; o certo é dividir pelo fator.'),
              (m, f'{rs(m)} é o montante; o capital é menor.'),
              (m / (1 + F(i, 100)), 'Dividiu pelo fator de 1 mês só.')], reais,
          [f'C = M ÷ (1 + i)^n = {mil(m)} ÷ {dec(fat)} = {reais(c)}.', f'Confere: {mil(c)} × {dec(fat)} = {rs(m)}. ✔'],
          C[T_JC], E[T_JC], 'calcular')

def tx_proporcional(p):
    a = p.rng.choice([12, 18, 24, 30, 36, 48, 60])
    m = F(a, 12)
    fmt = lambda v: pct(v) + ' ao mês'
    p.num('tx_prop', (a,), T_TX, f'Em juros simples, a taxa mensal proporcional a {a}% ao ano é',
          F(m, 100), [(F(a, 100), f'{a}% é a taxa ANUAL; divida por 12.'),
                      (F(a, 600), 'Dividiu por 6 (semestre); o pedido é mensal: divida por 12.'),
                      (F(a, 400), 'Dividiu por 4 (trimestre); o pedido é mensal.'),
                      (F(a, 2400), 'Dividiu por 24; o ano tem 12 meses.')], fmt,
          [f'Taxa proporcional (juros simples): divide pelo número de meses do ano.', f'{a}% ÷ 12 = {pct(F(m, 100))} ao mês.'],
          C[T_TX], E[T_TX], 'calcular')

def tx_equivalente(p):
    i, n, nome = p.rng.choice([(10, 2, 'semestral'), (20, 2, 'semestral'), (10, 3, 'quadrimestral'), (5, 2, 'semestral')])
    anual = (1 + F(i, 100)) ** n - 1
    per = {2: 'ao semestre', 3: 'ao quadrimestre'}[n]
    fmt = lambda v: pct(v) + ' ao ano'
    p.num('tx_equiv', (i, n), T_TX, f'A taxa anual equivalente, em juros compostos, a {i}% {per} é',
          anual, [(F(i * n, 100), f'{pct(F(i * n, 100))} é a taxa PROPORCIONAL ({i}% × {n}), de juros simples.'),
                  (F(i, 100), f'{i}% é a do {per[3:]}, não a anual.'),
                  (anual + F(1, 100), 'Conta quase certa: refaça o fator.'),
                  ((1 + F(i, 100)) ** (n + 1) - 1, f'Elevou a {n + 1}; o ano tem {n} {"semestres" if n == 2 else "quadrimestres"}.')], fmt,
          [f'Equivalente (composta): 1 + i_ano = (1 + i_período)^{n}.', f'(1 + {dec(F(i, 100))})^{n} = {dec(anual + 1)} → i_ano = {pct(anual)}.',
           f'Note: é mais que {i}% × {n} = {i * n}%, por causa do juro sobre juro.'],
          C[T_TX], E[T_TX], 'calcular')

def tx_nominal(p):
    a, cap = p.rng.choice([(24, 'mensalmente'), (36, 'mensalmente'), (12, 'mensalmente'), (20, 'semestralmente'), (40, 'semestralmente'), (16, 'trimestralmente')])
    k = {'mensalmente': 12, 'semestralmente': 2, 'trimestralmente': 4}[cap]
    per = {'mensalmente': 'ao mês', 'semestralmente': 'ao semestre', 'trimestralmente': 'ao trimestre'}[cap]
    ef = F(a, k)
    fmt = lambda v: pct(v) + ' ' + per
    p.num('tx_nominal', (a, cap), T_TX, f'Uma taxa nominal de {a}% ao ano, capitalizada {cap}, corresponde a uma taxa efetiva de',
          F(ef, 100), [(F(a, 100), f'{a}% é a taxa nominal anual, não a efetiva do período de capitalização.'),
                       (F(a, 100) / k * 2, f'Dividiu por {k // 2}; o ano tem {k} períodos de capitalização.'),
                       (F(a, 100) / (k * 2), f'Dividiu por {k * 2}; são {k} períodos no ano.'),
                       (F(ef, 100) + F(1, 100), 'Somou 1 ponto sem motivo: a efetiva do período é a nominal ÷ número de períodos.')], fmt,
          [f'Taxa nominal capitalizada: a efetiva do período é a nominal dividida pelo número de períodos do ano.', f'{a}% ÷ {k} = {pct(F(ef, 100))} {per}.',
           'A efetiva ANUAL seria maior, pelo fator composto.'],
          C[T_TX], E[T_TX], 'calcular')

def tx_real(p):
    real, inf = p.rng.choice([(10, 5), (5, 10), (10, 10), (20, 5), (4, 5), (5, 4), (2, 5), (6, 5), (8, 5), (10, 4)])
    apar = (1 + F(real, 100)) * (1 + F(inf, 100)) - 1
    fmt = lambda v: pct(v)
    p.num('tx_real', (real, inf), T_TX, f'Uma aplicação rendeu {pct(apar)} em um ano em que a inflação foi de {inf}%. A taxa real de rendimento foi de',
          F(real, 100), [(apar - F(inf, 100), f'{pct(apar)} − {inf}% = {pct(apar - F(inf, 100))}: subtrair é a aproximação; o certo é dividir os fatores.'),
                         (apar, f'{pct(apar)} é a taxa aparente (nominal).'),
                         (apar + F(inf, 100), 'Somou a inflação; ela tem de ser descontada.'),
                         (F(inf, 100), f'{inf}% é a inflação, não o ganho real.')], fmt,
          [f'(1 + aparente) = (1 + real) · (1 + inflação).', f'1 + real = {dec(1 + apar)} ÷ {dec(1 + F(inf, 100))} = {dec(1 + F(real, 100))}.', f'Real = {pct(F(real, 100))}.'],
          C[T_TX], E[T_TX], 'calcular')

def desc_comercial(p):
    N = p.rng.choice([1000, 2000, 2400, 3000, 5000, 6000, 8000, 10000, 12000]); d = p.rng.choice([1, 2, 3, 4, 5]); n = p.rng.randint(2, 6)
    D = F(N * d * n, 100); A = N - D
    racional_D = N - F(N) / (1 + F(d * n, 100))
    alvo = p.rng.choice(['desconto', 'valor'])
    certa = D if alvo == 'desconto' else A
    arm = [(N - certa if alvo == 'valor' else A, f'{rs(N - certa if alvo == "valor" else A)} é o ' + ('desconto' if alvo == 'valor' else 'valor recebido (nominal − desconto)') + '; leia o que se pede.'),
           (cent(racional_D) if alvo == 'desconto' else cent(N - racional_D), 'É o desconto RACIONAL (por dentro); o pedido é o comercial (por fora).'),
           (F(N * d, 100) if alvo == 'desconto' else N - F(N * d, 100), f'Usou só 1 mês; são {n}.'),
           (N, f'{reais(N)} é o valor nominal (de face).')]
    p.num('desc_com', (N, d, n, alvo), T_DESC,
          f'Um título de valor nominal {reais(N)} foi descontado {n} meses antes do vencimento, à taxa de desconto comercial simples de {d}% ao mês. ' +
          ('O valor do desconto foi de' if alvo == 'desconto' else 'O valor recebido (valor atual) foi de'), certa, arm, reais,
          [f'Comercial (por fora): o desconto é sobre o NOMINAL. D = N · d · n = {mil(N)} × {d}/100 × {n} = {rs(D)}.', f'Valor atual = N − D = {reais(N)} − {rs(D)} = {rs(A)}.'],
          C[T_DESC], E[T_DESC], 'calcular')

def desc_racional(p):
    i, n = p.rng.choice([(2, 5), (5, 2), (5, 4), (4, 5), (2, 10), (10, 2), (5, 6), (3, 10)])
    A = p.rng.choice([1000, 2000, 2500, 4000, 5000, 8000]); N = A * (1 + F(i * n, 100))
    if N.denominator != 1: return
    D = N - A; com = F(N * i * n, 100)
    p.num('desc_rac', (i, n, A), T_DESC,
          f'Um título de {rs(N)}, com vencimento em {n} meses, é resgatado hoje com desconto racional (por dentro) simples de {i}% ao mês. O valor atual do título é',
          A, [(N - com, f'{rs(N - com)} usa o desconto COMERCIAL (sobre o nominal); o racional é sobre o valor atual.'),
              (D, f'{rs(D)} é o desconto, não o valor atual.'),
              (N, f'{rs(N)} é o nominal.'),
              (N - F(N * i, 100), f'Usou só 1 mês; são {n}.')], reais,
          [f'Racional (por dentro): A = N ÷ (1 + i · n).', f'A = {mil(N)} ÷ (1 + {dec(F(i, 100))} × {n}) = {mil(N)} ÷ {dec(1 + F(i * n, 100))} = {reais(A)}.',
           f'Desconto = {rs(D)}; o comercial seria maior: {rs(com)}.'],
          C[T_DESC], E[T_DESC], 'calcular')

def sac(p):
    P = p.rng.choice([12000, 24000, 36000, 48000, 60000, 120000]); n = p.rng.choice([4, 6, 10, 12, 24]); i = p.rng.choice([1, 2])
    k = p.rng.randint(2, min(n, 6))
    A = F(P, n); saldo = P - A * (k - 1); juros = saldo * F(i, 100); prest = A + juros
    alvo = p.rng.choice(['prestacao', 'juros'])
    certa = prest if alvo == 'prestacao' else juros
    arm = [(A + F(P * i, 100) if alvo == 'prestacao' else F(P * i, 100), f'Calculou os juros sobre a dívida INTEIRA ({reais(P)}); no SAC, os juros da {k}ª são sobre o saldo depois de {k - 1} amortizações.'),
           (A if alvo == 'prestacao' else juros + A, 'É a amortização; a prestação soma os juros.' if alvo == 'prestacao' else 'Somou a amortização; a pergunta é só os juros.'),
           ((A + (P - A * k) * F(i, 100)) if alvo == 'prestacao' else (P - A * k) * F(i, 100), f'Usou o saldo depois da {k}ª parcela; os juros da {k}ª são sobre o saldo ANTES dela.'),
           (F(P, n) * (1 + F(i, 100)) if alvo == 'prestacao' else A * F(i, 100), 'Aplicou a taxa sobre a amortização; os juros são sobre o saldo devedor.')]
    p.num('sac', (P, n, i, k, alvo), T_AMORT,
          f'Um financiamento de {reais(P)} será pago em {n} prestações mensais pelo Sistema de Amortização Constante (SAC), à taxa de {i}% ao mês. ' +
          (f'O valor da {k}ª prestação é' if alvo == 'prestacao' else f'Os juros pagos na {k}ª prestação são'), certa, arm, reais,
          [f'Amortização (constante) = {mil(P)} ÷ {n} = {rs(A)}.', f'Saldo antes da {k}ª = {mil(P)} − {k - 1} × {mil(A)} = {rs(saldo)}.',
           f'Juros da {k}ª = {mil(saldo)} × {i}% = {rs(juros)}.', f'Prestação = amortização + juros = {rs(A)} + {rs(juros)} = {rs(prest)}.'],
          C[T_AMORT], E[T_AMORT], 'calcular')

def price(p):
    i, n, a = p.rng.choice([(2, 3, F('2.8839')), (2, 4, F('3.8077')), (1, 3, F('2.9410')), (1, 4, F('3.9020')), (5, 3, F('2.7232')), (5, 4, F('3.5460'))])
    PV = p.rng.choice([5000, 10000, 20000, 30000])
    pmt = cent(PV / a)
    p.num('price', (i, n, PV), T_AMORT,
          f'Um empréstimo de {reais(PV)} será pago em {n} prestações mensais iguais (Tabela Price), à taxa de {i}% ao mês. Dado o fator de valor atual para {n} pagamentos a {i}%, a = {dec(a)}, o valor de cada prestação é, aproximadamente,',
          pmt, [(cent(F(PV, n)), f'{rs(F(PV, n))} é a dívida ÷ {n}, sem juros nenhum.'),
                (cent(F(PV, n) * (1 + F(i, 100))), 'Dividiu e somou 1 mês de juros; na Price o fator já embute os juros de todo o prazo.'),
                (cent(PV * a / n / n), 'Usou o fator ao contrário; prestação = valor ÷ fator.'),
                (cent(F(PV, n) + F(PV * i, 100)), f'Somou {i}% da dívida inteira à 1/{n} da dívida: é o 1º pagamento do SAC, não a parcela fixa da Price.')], reais,
          [f'Na Price: PV = PMT × a (o fator de valor atual).', f'PMT = {mil(PV)} ÷ {dec(a)} ≈ {rs(pmt)}.', f'Confere: {n} × {rs(pmt)} = {rs(pmt * n)}, um pouco mais que {reais(PV)}: a diferença são os juros.'],
          C[T_AMORT], E[T_AMORT], 'calcular')

def equivalencia(p):
    i = p.rng.choice([2, 5, 10]); v = p.rng.choice([1000, 2000, 5000, 10000]); n = p.rng.choice([1, 2])
    vf = v * (1 + F(i, 100)) ** n
    p.num('equiv', (i, v, n), T_EQ,
          f'Uma loja oferece um produto por {reais(v)} à vista ou em um pagamento único daqui a {n} {"mês" if n == 1 else "meses"}. Para as duas formas serem equivalentes a juros compostos de {i}% ao mês, o pagamento a prazo deve ser de',
          vf, [(v * (1 + F(i * n, 100)) if n > 1 else v * (1 + F(i, 100)) + F(v * i, 100), 'Juros simples nos dois meses: faltou o juro sobre juro.' if n > 1 else 'Somou o juro duas vezes.'),
               (v, 'Sem juros, a prazo e à vista não seriam equivalentes.'),
               (cent(v / (1 + F(i, 100)) ** n), 'Trouxe para o presente; o pedido é levar para o futuro (multiplicar pelo fator).'),
               (v * (1 + F(i, 100)) ** (n + 1), f'Elevou a {n + 1}; são {n} {"mês" if n == 1 else "meses"}.')], reais,
          [f'Levar para o futuro: VF = VP · (1 + i)^n.', f'VF = {mil(v)} × (1 + {dec(F(i, 100))})^{n} = {rs(vf)}.', 'À vista ou esse valor na data combinada: dá no mesmo, a essa taxa.'],
          C[T_EQ], E[T_EQ], 'calcular')

MODELOS = [js_juros, js_taxa, jc_montante, jc_capital, tx_proporcional, tx_equivalente, tx_nominal, tx_real, desc_comercial, desc_racional, sac, price, equivalencia]

if __name__ == '__main__':
    for seed in range(2626, 2700):
        p = t2.Treino(seed, 'Matemática Financeira: treino 1')
        try:
            qs = p.encher(MODELOS); break
        except AssertionError:
            continue
    for q in qs: q['resolucao'] = '\n'.join(l for l in q['resolucao'].split('\n') if l.strip())
    t2.checar(qs)
    rng = random.Random(9)
    while True:  # sem blocos: nunca o mesmo tópico 3 vezes seguidas
        rng.shuffle(qs)
        if not any(qs[i]['topico'] == qs[i + 1]['topico'] == qs[i + 2]['topico'] for i in range(len(qs) - 2)): break
    for q in qs: del q['_m']
    print(Counter(q['topico'] for q in qs), Counter(q['gabarito'] for q in qs), dict(p.uso))
    json.dump({'tema': 'Matemática Financeira: treino 1', 'materia': 'Matemática Financeira', 'banca': 'FCC', 'questoes': qs,
               'fontes': ['Questões geradas e conferidas em Python (fractions): cada resposta e cada armadilha são calculadas a partir das fórmulas de juros, taxas, desconto e amortização; os fatores da Tabela Price (a = Σ 1/(1+i)^k) foram calculados e arredondados a 4 casas, como a banca dá']},
              open(CONTEUDO + 'banestes-mf-treino1.json', 'w'), ensure_ascii=False, indent=1)
