"""2ª rodada: as 4 lições em que o teste mostrou que não fechou (25/11).
Outro ângulo + teste novo. Contas conferidas aqui; poupança: Lei 8.177, art. 12."""
import json, sys
from fractions import Fraction as F
from collections import Counter

def q(enunciado, alts, gab, resolucao, coment):
    assert len(alts) == 5 and gab in 'ABCDE' and set(coment) == set('ABCDE')
    return {"enunciado": enunciado, "alternativas": dict(zip('ABCDE', alts)), "gabarito": gab,
            "resolucao": resolucao, "comentarios": coment}

L = {}

# ---------- Direta ou inversa: decidir o SENTIDO antes da conta ----------
assert F(90, 3) * 5 == 150          # direta: clientes por hora
assert F(3 * 50, 5) == 30            # inversa: mesma fila
assert F(50 * 5, 3) == F(250, 3)     # a conta errada (direta numa inversa) ≈ 83
L['60041d88'] = dict(veredito='quase', licao=dict(
    acertou='A definição você já sabe. No teste, o que falhou foi o sentido: na 2ª você marcou 45, que é a conta da DIRETA numa situação inversa (mais impressoras levando mais tempo).',
    pontos=[
        dict(titulo='Primeiro o sentido, depois a conta (5 segundos)',
             texto='Antes de qualquer número, responda só: a resposta vai ser MAIOR ou MENOR que o valor dado? "Mais impressoras, o mesmo lote" → menos tempo → MENOR que 30. Isso já elimina 30 e 45 sem fazer conta. Escreva uma seta (↑ ou ↓) ao lado da pergunta antes de calcular.'),
        dict(titulo='Passe por "1 unidade": funciona para os dois tipos',
             texto='Direta (por hora): 4 impressoras fazem 600 por minuto → 1 faz 150 → 6 fazem 900. Inversa (mesmo lote): 4 impressoras em 30 min → 1 sozinha levaria 120 min → 6 levam 120 ÷ 6 = 20. Ir até "1" mostra se você multiplica ou divide, sem decorar regra.'),
        dict(titulo='Proporção multiplica; não soma',
             texto='Na 1ª você marcou 800: é como somar um valor fixo por impressora a mais. De 4 para 6 é ×1,5, então 600 vira 600 × 1,5 = 900. Se a conta que você fez foi "somar um pouco", desconfie.'),
    ],
    teste=[
        q('Três caixas de uma agência, no mesmo ritmo, atendem juntos 90 clientes por hora. Cinco desses caixas atendem, por hora,',
          ['54 clientes.', '90 clientes.', '120 clientes.', '150 clientes.', '180 clientes.'], 'D',
          '"Por hora": o tempo está fixo, mais caixas atendem MAIS (↑, direta). 1 caixa atende 90 ÷ 3 = 30 por hora; 5 atendem 5 × 30 = 150.',
          {'A': 'É a conta inversa (90 × 3 ÷ 5): diminuiu quando devia aumentar.',
           'B': 'Manteve o total, como se os caixas a mais não atendessem ninguém.',
           'C': 'Somou 15 por caixa a mais; proporção multiplica (×5/3).',
           'D': 'Certa: 30 por caixa × 5.',
           'E': 'Dobrou; de 3 para 5 caixas não é o dobro.'}),
        q('Três caixas de uma agência, no mesmo ritmo, zeram a fila da manhã em 50 minutos. Cinco desses caixas zeram a mesma fila em',
          ['25 minutos.', '30 minutos.', '40 minutos.', '50 minutos.', '83 minutos (aproximadamente).'], 'B',
          '"A mesma fila": o trabalho está fixo, mais caixas levam MENOS (↓, inversa). 1 caixa sozinho levaria 3 × 50 = 150 min; 5 levam 150 ÷ 5 = 30.',
          {'A': 'Seria com 6 caixas (o dobro de 3).',
           'B': 'Certa: 150 ÷ 5 = 30.',
           'C': 'Tirou 10 minutos por caixa a mais; proporção não soma nem subtrai.',
           'D': 'Manteve o tempo, como se os caixas a mais não ajudassem.',
           'E': 'É a conta direta (50 × 5 ÷ 3): mais caixas levando mais tempo é absurdo; a seta ↓ já eliminava.'}),
    ],
    fontes=['Contas conferidas em Python', 'Seu teste rápido de 25/11 (marcou 800 e 45)']))

# ---------- Regra de três inversa (verba): cortar pelo sentido ----------
assert F(24 * 15, 18) == 20 and F(24 * 18, 15) == F(144, 5)   # 28,8 é a conta direta
assert F(30 * 12, 9) == 40 and F(30 * 9, 12) == F(45, 2)       # 22,5 é a conta direta
L['e12b5a7e'] = dict(veredito='quase', licao=dict(
    acertou='Você reconhece que é inversa. No teste, porém, marcou 20 kits quando o preço SUBIU: a quantidade foi para o lado errado.',
    pontos=[
        dict(titulo='A frase que decide: "a mesma verba"',
             texto='Dinheiro fixo. Se cada item fica mais caro, o mesmo dinheiro compra MENOS itens; se fica mais barato, compra MAIS. Leia o preço novo e escreva a seta antes da conta: preço ↑ → quantidade ↓.'),
        dict(titulo='Corte as alternativas pelo sentido',
             texto='No teste dos kits (18 a R$ 40, preço foi a R$ 45), a resposta tinha de ser MENOR que 18. Isso eliminava 18 e 20 na hora; sobravam 14, 15 e 16. Aí a conta decide: verba = 18 × 40 = 720; 720 ÷ 45 = 16.'),
        dict(titulo='A pegadinha da banca',
             texto='A FCC costuma pôr entre as alternativas o resultado da conta DIRETA (quantidade × preço novo ÷ preço antigo). Se o seu número é o que apareceria numa regra de três direta, e o preço subiu, é a armadilha.'),
    ],
    teste=[
        q('Com a verba do mês, um setor compra 24 cadernos a R$ 15,00 cada. Se o caderno passar a custar R$ 18,00, a mesma verba compra',
          ['18 cadernos.', '20 cadernos.', '22 cadernos.', '24 cadernos.', '28,8 cadernos.'], 'B',
          'Preço ↑ → quantidade ↓ (menos de 24). Verba = 24 × 15 = R$ 360; 360 ÷ 18 = 20.',
          {'A': 'Caiu demais: 18 × 18 = 324, sobrariam R$ 36 (dá para mais 2).',
           'B': 'Certa: 360 ÷ 18 = 20.',
           'C': 'Não fecha: 22 × 18 = 396, passa da verba de R$ 360.',
           'D': 'Manteve a quantidade, como se o preço não tivesse subido.',
           'E': 'É a conta direta (24 × 18 ÷ 15): aumentou com o preço maior; e nem é número inteiro de cadernos.'}),
        q('Com a verba do mês, um setor compra 30 pastas a R$ 12,00 cada. Se a pasta passar a custar R$ 9,00, a mesma verba compra',
          ['22,5 pastas.', '27 pastas.', '30 pastas.', '36 pastas.', '40 pastas.'], 'E',
          'Preço ↓ → quantidade ↑ (mais de 30). Verba = 30 × 12 = R$ 360; 360 ÷ 9 = 40.',
          {'A': 'É a conta direta (30 × 9 ÷ 12): diminuiu com o preço menor.',
           'B': 'Diminuiu: com o preço menor, a verba compra MAIS.',
           'C': 'Manteve a quantidade, como se o preço não tivesse caído.',
           'D': 'Subiu pouco: 36 × 9 = 324, sobrariam R$ 36 (dá para mais 4).',
           'E': 'Certa: 360 ÷ 9 = 40.'}),
    ],
    fontes=['Contas conferidas em Python', 'Seu teste rápido de 25/11 (marcou 20 kits)']))

# ---------- Mediana: riscar das pontas ----------
a = [7, 1, 12, 4, 9, 3, 15, 6, 10]; sa = sorted(a)
assert sa == [1, 3, 4, 6, 7, 9, 10, 12, 15] and sa[4] == 7 and F(sum(a), 9) == F(67, 9)
b = [8, 2, 14, 5, 11, 3]; sb = sorted(b)
assert sb == [2, 3, 5, 8, 11, 14] and F(sb[2] + sb[3], 2) == F(13, 2) and F(sum(b), 6) == F(43, 6)
L['2f5543e9'] = dict(veredito='quase', licao=dict(
    acertou='A ideia de "valor do meio" você tem. No teste, o erro foi de posição: com 7 valores marcou o 5º (5), e com 8 valores marcou 5,5 em vez da média dos dois do meio.',
    pontos=[
        dict(titulo='Método sem fórmula: riscar das pontas',
             texto='1) Ordene. 2) Risque o menor e o maior. 3) Repita até sobrar 1 ou 2 números. Sobrou 1: é a mediana. Sobraram 2: a mediana é a média deles. Ex.: 2, 3, 4, 4, 5, 9, 30 → risca 2 e 30 → 3 e 9 → 4 e 5 → sobra 4.'),
        dict(titulo='Ordene SEMPRE primeiro',
             texto='A questão costuma dar a lista fora de ordem de propósito. O "do meio" da lista bagunçada não significa nada. Reescreva em ordem e conte quantos são: o número de itens tem de bater com o enunciado.'),
        dict(titulo='Com quantidade par, a mediana pode não estar na lista',
             texto='Com 8 valores (2, 3, 3, 5, 7, 8, 10, 12), riscando sobram 5 e 7: a mediana é 6, que nem aparece nos dados. A FCC põe o 5 ou o 7 sozinho nas alternativas para pegar quem para no primeiro.'),
    ],
    teste=[
        q('Os prazos, em dias, de nove pedidos foram: 7, 1, 12, 4, 9, 3, 15, 6 e 10. A mediana desses prazos é',
          ['4.', '6.', '7.', '7,44 (aproximadamente).', '9.'], 'C',
          'Ordenando: 1, 3, 4, 6, 7, 9, 10, 12, 15. Riscando das pontas, sobra o 5º valor: 7. A média seria 67 ÷ 9 ≈ 7,44.',
          {'A': 'É o 3º valor ordenado: parou cedo.',
           'B': 'É o 4º valor ordenado: parou um antes do meio.',
           'C': 'Certa: sobra o 7 ao riscar das pontas.',
           'D': 'É a média (67 ÷ 9), não a mediana.',
           'E': 'É o 5º valor da lista SEM ordenar: ordene antes.'}),
        q('Os valores, em milhares de reais, de seis contratos foram: 8, 2, 14, 5, 11 e 3. A mediana desses valores é',
          ['5.', '6,5.', '7,17 (aproximadamente).', '8.', '9,5.'], 'B',
          'Ordenando: 2, 3, 5, 8, 11, 14. Riscando das pontas, sobram 5 e 8: mediana = (5 + 8) ÷ 2 = 6,5. A média seria 43 ÷ 6 ≈ 7,17.',
          {'A': 'Ficou só com o primeiro dos dois do meio.',
           'B': 'Certa: (5 + 8) ÷ 2 = 6,5.',
           'C': 'É a média (43 ÷ 6), não a mediana.',
           'D': 'Ficou só com o segundo dos dois do meio.',
           'E': 'É a média dos dois do meio da lista SEM ordenar (14 e 5): ordene antes.'}),
    ],
    fontes=['Contas conferidas em Python', 'Seu teste rápido de 25/11 (marcou 5 e 5,5)']))

# ---------- Poupança: ao mês x ao ano, e a fronteira ----------
assert round((1.005 ** 12 - 1) * 100, 2) == 6.17          # 0,5% a.m. ≈ 6,17% a.a.
assert round((1.005 ** (1 / 12) - 1) * 100, 3) == 0.042   # 0,5% a.a. ≈ 0,04% a.m.
assert round(0.7 * 8.5, 2) == 5.95 and round(0.7 * 7, 2) == 4.9
L['5d0ab9ae'] = dict(veredito='quase', licao=dict(
    acertou='O cálculo sobre o menor saldo e o crédito no aniversário você acertou no teste. O que voltou a falhar foi a faixa: marcou "0,5% ao ano" para Selic de exatamente 8,5%.',
    pontos=[
        dict(titulo='Ao ano não faz sentido: confira pelo tamanho',
             texto='0,5% ao ANO daria uns 0,04% ao mês: a poupança quase não renderia. 0,5% ao MÊS dá cerca de 6,17% ao ano (1,005¹² − 1), um número de poupança. É a terceira vez que o "ao ano" te pega; quando vir 0,5%, pense "mês".'),
        dict(titulo='A fronteira está no "superior"',
             texto='Lei 8.177, art. 12, II: a) 0,5% ao mês "enquanto a meta da taxa Selic ao ano for superior a 8,5%"; b) 70% da meta Selic, mensalizada, nos demais casos. Exatamente 8,5% não é superior: cai nos 70%. Leia "superior a" como "maior que, sem o igual".'),
        dict(titulo='Um jeito de lembrar',
             texto='Selic ALTA (acima de 8,5%): a poupança trava num teto fixo de 0,5% ao mês. Selic até 8,5%: ela acompanha a Selic, com 70%. Nas duas faixas soma-se a TR (a remuneração básica do inciso I).'),
    ],
    teste=[
        q('Pela Lei nº 8.177/1991, com a meta da taxa Selic em 10% ao ano, a remuneração adicional dos depósitos de poupança corresponde a',
          ['juros de 0,5% ao mês.', 'juros de 0,5% ao ano.', 'apenas a Taxa Referencial (TR).',
           '70% da meta da taxa Selic, mensalizada.', '100% da meta da taxa Selic, mensalizada.'], 'A',
          '10% é superior a 8,5%: vale a alínea a do art. 12, II, juros de 0,5% ao mês (mais a TR, que é a remuneração básica).',
          {'A': 'Certa: meta superior a 8,5% → 0,5% ao mês.',
           'B': 'É ao MÊS; 0,5% ao ano daria quase nada.',
           'C': 'A TR é a remuneração básica; há também o adicional.',
           'D': 'Os 70% valem só com a meta igual ou abaixo de 8,5%.',
           'E': 'A lei não prevê 100% da Selic.'}),
        q('Pela Lei nº 8.177/1991, com a meta da taxa Selic em 7% ao ano, a remuneração adicional dos depósitos de poupança corresponde a',
          ['juros de 0,5% ao mês.', 'juros de 0,5% ao ano.', '70% da meta da taxa Selic, mensalizada.',
           '7% ao ano, mensalizados.', 'zero, pois a Selic está abaixo de 8,5%.'], 'C',
          '7% não é superior a 8,5%: vale a alínea b do art. 12, II, 70% da meta Selic, mensalizada (70% de 7% = 4,9% ao ano).',
          {'A': 'Os 0,5% ao mês valem só com a meta superior a 8,5%.',
           'B': 'Nem a faixa nem a unidade: abaixo de 8,5% vale 70% da Selic.',
           'C': 'Certa: alínea b, 70% da meta Selic.',
           'D': 'É 70% da Selic, não a Selic inteira.',
           'E': 'Abaixo de 8,5% o adicional continua, em 70% da Selic.'}),
    ],
    fontes=['Lei 8.177/1991, art. 12 (redação da Lei 12.703/2012) — planalto.gov.br, texto compilado, lido em 25/11/2026',
            'Contas conferidas em Python', 'Seu teste rápido de 25/11 (marcou 0,5% ao ano)']))

gabs = Counter(qq['gabarito'] for x in L.values() for qq in x['licao']['teste'])
print('questões:', sum(gabs.values()), dict(sorted(gabs.items())))
for k, x in L.items():
    for qq in x['licao']['teste']:
        nums = []
        for v in qq['alternativas'].values():
            s = v.split(' ')[0].replace('.', '').replace(',', '.')
            try: nums.append(float(s))
            except ValueError: break
        else:
            assert nums == sorted(nums), (k, nums)
json.dump(L, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
