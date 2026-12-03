"""Respostas às 3 explicações de 26/11 (MF). Contas conferidas aqui."""
import json, sys
from fractions import Fraction as F

def q(enunciado, alts, gab, resolucao, coment):
    assert len(alts) == 5 and gab in 'ABCDE' and set(coment) == set('ABCDE')
    return {"enunciado": enunciado, "alternativas": dict(zip('ABCDE', alts)), "gabarito": gab, "resolucao": resolucao, "comentarios": coment}

L = {}
# Juros compostos: 2.000 a 10% a.m., 3 meses
assert 2000 * F(11, 10) ** 3 == 2662 and 2000 * (1 + F(3, 10)) == 2600
L['b0bb0d9e'] = dict(veredito='certo', licao=dict(
    acertou='Certo: no segundo mês, os 10% incidem sobre R$ 110, não sobre R$ 100. É isso que faz o juro de cada mês crescer, e o fator (1 + i)ᵗ está certo.',
    pontos=[
        dict(titulo='Não é "juro vezes juro": é juro sobre o montante',
             texto='O juro de um mês entra no saldo, e o juro do mês seguinte é calculado sobre esse saldo maior. Por isso o nome "juros sobre juros". Com R$ 100 a 10%: 1º mês, 10 de juros (110); 2º mês, 11 (121); 3º mês, 12,10 (133,10). Cada mês é multiplicar por 1,10, não somar 10.'),
        dict(titulo='A mesma ideia resolve taxas equivalentes',
             texto='Se cada mês multiplica por (1 + i), um ano multiplica por (1 + i)¹². Por isso 1% ao mês não dá 12% ao ano, e sim 1,01¹² − 1 ≈ 12,68%. Foi o tipo de questão que você errou na prova modelo.'),
    ],
    teste=[q('Um capital de R$ 2.000,00 é aplicado a juros compostos de 10% ao mês. Ao final de 3 meses, o montante será de',
             ['R$ 2.200,00.', 'R$ 2.600,00.', 'R$ 2.620,00.', 'R$ 2.662,00.', 'R$ 2.700,00.'], 'D',
             'M = 2.000 × 1,1³ = 2.000 × 1,331 = 2.662.',
             {'A': 'É só o 1º mês.', 'B': 'É a juros SIMPLES (3 × 10% sobre os mesmos 2.000).', 'C': 'Não sai da conta: 2.000 × 1,1³ = 2.662.',
              'D': 'Certa: 2.000 → 2.200 → 2.420 → 2.662.', 'E': 'Não sai da conta.'})],
    fontes=['Contas conferidas em Python', 'Sua explicação de 26/11']))

# Desconto: comercial x racional
assert 2000 * F(3, 100) * 4 == 240 and F(2240) / (1 + F(3, 100) * 4) == 2000
L['f3523c9a'] = dict(veredito='revisar', licao=dict(
    acertou='Você disse com honestidade que não sabe a diferença. É por ela que vale começar, e é uma regra só.',
    pontos=[
        dict(titulo='A única pergunta: sobre qual valor se calcula o desconto?',
             texto='COMERCIAL (por fora): sobre o valor NOMINAL, o do vencimento. D = N × i × n; o valor recebido hoje é A = N − D. RACIONAL (por dentro): sobre o VALOR ATUAL, o de hoje. É o juro simples ao contrário: N = A × (1 + i × n), logo A = N ÷ (1 + i × n).'),
        dict(titulo='Exemplo lado a lado',
             texto='Título de R$ 2.240 a 4 meses, taxa de 3% ao mês. Comercial: D = 2.240 × 0,03 × 4 = 268,80, e você recebe 1.971,20. Racional: A = 2.240 ÷ 1,12 = 2.000, então o desconto é 240. Mesma taxa, mesmo prazo: o comercial desconta mais, porque a base dele (o nominal) é maior.'),
        dict(titulo='Os 3 erros que você cometeu no treino',
             texto='(1) Marcou o desconto quando pediam o valor atual: leia o que a pergunta pede. (2) Usou 1 mês quando eram 5 ou 6: o n multiplica. (3) Usou o comercial numa questão racional: procure "por dentro" ou "por fora" no enunciado.'),
    ],
    teste=[
        q('Um título de R$ 2.240,00, com vencimento em 4 meses, é descontado hoje com desconto racional (por dentro) simples de 3% ao mês. O valor recebido hoje é',
          ['R$ 240,00.', 'R$ 1.971,20.', 'R$ 2.000,00.', 'R$ 2.172,80.', 'R$ 2.240,00.'], 'C',
          'Racional: A = 2.240 ÷ (1 + 0,03 × 4) = 2.240 ÷ 1,12 = 2.000.',
          {'A': 'É o desconto, não o valor recebido.', 'B': 'É o valor atual COMERCIAL (desconto sobre o nominal).', 'C': 'Certa: 2.240 ÷ 1,12.',
           'D': 'Descontou só 1 mês (3% de 2.240).', 'E': 'É o nominal: falta descontar.'}),
        q('Sobre o mesmo título, no mesmo prazo e à mesma taxa simples, é correto afirmar que o desconto',
          ['racional é maior, porque é calculado sobre o valor atual.', 'comercial é maior, porque é calculado sobre o valor nominal.',
           'comercial e o racional são sempre iguais.', 'racional é calculado sobre o valor nominal.', 'comercial é calculado sobre o valor atual.'], 'B',
          'Comercial: base = nominal (maior); racional: base = valor atual (menor). Base maior, desconto maior.',
          {'A': 'O racional usa a base menor (valor atual), então desconta MENOS.', 'B': 'Certa.', 'C': 'Só seriam iguais com taxa ou prazo zero.',
           'D': 'O racional é sobre o valor atual (por dentro).', 'E': 'O comercial é sobre o nominal (por fora).'}),
    ],
    fontes=['Contas conferidas em Python', 'Seu treino de Matemática Financeira (26/11)']))

# Valor presente: levar para a mesma data
vp = F(1100) + F(1100) / F(11, 10); assert vp == 2100
L['52f434e8'] = dict(veredito='quase', licao=dict(
    acertou='Certo: a 10% ao mês, R$ 1.000 hoje viram R$ 1.100 daqui a 1 mês. Por isso os dois "valem o mesmo".',
    pontos=[
        dict(titulo='Comparar = levar tudo para a MESMA data',
             texto='Não se compara dinheiro de datas diferentes direto, como não se somam reais com dólares. Escolha uma data (quase sempre hoje) e leve todos os valores para ela. Equivalentes são os que dão o mesmo valor nessa data.'),
        dict(titulo='Para frente multiplica, para trás divide',
             texto='Levar para o futuro: × (1 + i)ⁿ. Trazer para hoje: ÷ (1 + i)ⁿ. R$ 1.100 daqui a 1 mês, trazidos a 10%, valem 1.100 ÷ 1,1 = 1.000 hoje.'),
        dict(titulo='Na prática: à vista ou parcelado?',
             texto='R$ 2.000 à vista ou duas parcelas de R$ 1.100 (hoje e daqui a 1 mês), com dinheiro rendendo 10% ao mês. Trazendo as parcelas para hoje: 1.100 + 1.100 ÷ 1,1 = 1.100 + 1.000 = 2.100. Hoje, o parcelado custa mais: fique com o à vista. Somar 1.100 + 1.100 = 2.200 sem trazer para hoje é o erro clássico.'),
    ],
    teste=[q('Uma compra pode ser paga com R$ 2.000,00 à vista ou em duas parcelas de R$ 1.100,00, uma hoje e outra daqui a 1 mês. Se o dinheiro do comprador rende 10% ao mês, o valor de hoje das duas parcelas é',
             ['R$ 1.980,00.', 'R$ 2.000,00.', 'R$ 2.090,00.', 'R$ 2.100,00.', 'R$ 2.200,00.'], 'D',
             'Traga a 2ª parcela para hoje: 1.100 ÷ 1,1 = 1.000. Total hoje = 1.100 + 1.000 = 2.100, mais que os 2.000 à vista.',
             {'A': 'Descontou 10% do total de 2.200: não é trazer cada parcela para hoje.', 'B': 'É o preço à vista, não o valor das parcelas.',
              'C': 'Não sai da regra: a 2ª parcela trazida para hoje vale 1.000.', 'D': 'Certa: 1.100 + 1.000.', 'E': 'Somou valores de datas diferentes sem trazer para hoje.'})],
    fontes=['Contas conferidas em Python', 'Sua explicação de 26/11']))
json.dump(L, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
print('ok', {k: [t['gabarito'] for t in x['licao']['teste']] for k, x in L.items()})
