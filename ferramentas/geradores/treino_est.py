"""Treino de Probabilidade e Estatística (40, misturado): medidas de posição e
de dispersão, propriedades, probabilidade (simples, complementar, união,
independência, condicional). Tudo calculado com Fraction."""
from caminhos import CONTEUDO
import sys, json, random
from fractions import Fraction as F
from collections import Counter
import treino2 as t2
from treino_base import dec, mil
t2.CAP = 4
_pv = t2.passo_vizinho
def _passo(c):
    c = F(c); return F(1, 20) if c < 1 else _pv(c)
t2.passo_vizinho = _passo

def fr(x):
    x = F(x); return str(x.numerator) if x.denominator == 1 else f'{x.numerator}/{x.denominator}'
def num(x):
    x = F(x)
    try: return dec(x)
    except AssertionError: return fr(x)

T_POS, T_DISP, T_PROP, T_PROB, T_COND = 'Média, mediana e moda', 'Dispersão: amplitude, variância e desvio padrão', 'Propriedades da média e do desvio', 'Probabilidade', 'Probabilidade condicional e independência'
E = {
 T_POS: 'Quando a média engana e a mediana descreve melhor um conjunto de dados? Explique com um exemplo seu, com números.',
 T_DISP: 'O que o desvio padrão mede, com suas palavras? Dois grupos com a mesma média podem ter desvios bem diferentes? Dê um exemplo.',
 T_PROP: 'O que acontece com a média e com o desvio padrão quando você soma uma constante a todos os dados? E quando multiplica? Explique por quê.',
 T_PROB: 'Por que P(pelo menos um) costuma ser calculada como 1 − P(nenhum)? Explique com um exemplo seu.',
 T_COND: 'O que muda quando a pergunta é "dado que já aconteceu B, qual a probabilidade de A"? Explique o que vira o novo "total".',
}
C = {
 T_POS: 'Média: soma ÷ quantidade (na ponderada, cada valor × peso, ÷ soma dos pesos). Mediana: o do meio depois de ORDENAR (par: média dos dois centrais). Moda: o que mais se repete.',
 T_DISP: 'Amplitude = maior − menor. Variância (populacional) = média dos quadrados dos desvios em relação à média. Desvio padrão = raiz da variância, na mesma unidade dos dados.',
 T_PROP: 'Somar k a todos: a média soma k, o desvio padrão não muda. Multiplicar por k: a média e o desvio ficam × |k| (o desvio), e a variância × k².',
 T_PROB: 'P = casos favoráveis ÷ casos possíveis (equiprováveis). Complementar: P(não A) = 1 − P(A). União: P(A ou B) = P(A) + P(B) − P(A e B).',
 T_COND: 'Condicional: P(A | B) = P(A e B) ÷ P(B): o total passa a ser só B. Independentes: P(A e B) = P(A) · P(B).',
}

def m_media(p):
    n = p.rng.randint(5, 7); xs = [p.rng.randint(2, 20) for _ in range(n)]; m = F(sum(xs), n)
    if m.denominator != 1: return
    srt = sorted(xs); med = F(srt[n // 2]) if n % 2 else F(srt[n // 2 - 1] + srt[n // 2], 2)
    if med == m: return
    p.num('media', tuple(xs), T_POS, f'A média aritmética dos valores {", ".join(map(str, xs))} é',
          m, [(F(sum(xs)), f'{sum(xs)} é a soma; falta dividir por {n}.'), (med, f'{num(med)} é a mediana (o do meio, ordenado), não a média.'),
              (F(sum(xs), n - 1), f'Dividiu por {n - 1}; são {n} valores.'), (F(max(xs) + min(xs), 2), 'É o ponto médio entre o maior e o menor, não a média.')], num,
          [f'Soma = {" + ".join(map(str, xs))} = {sum(xs)}.', f'Média = {sum(xs)} ÷ {n} = {num(m)}.'], C[T_POS], E[T_POS], 'calcular')

def m_ponderada(p):
    k = p.rng.choice([2, 3]); notas = [p.rng.randint(3, 10) for _ in range(k)]; pesos = p.rng.sample([1, 2, 3, 4], k)
    m = F(sum(a * b for a, b in zip(notas, pesos)), sum(pesos))
    if (m * 10).denominator != 1 or m == F(sum(notas), k): return
    desc = ', '.join(f'{a} (peso {b})' for a, b in zip(notas, pesos))
    p.num('ponderada', (tuple(notas), tuple(pesos)), T_POS, f'Um candidato tirou as notas {desc}. A média ponderada dele é',
          m, [(F(sum(notas), k), f'{num(F(sum(notas), k))} é a média SIMPLES; a ponderada multiplica cada nota pelo peso.'),
              (F(sum(a * b for a, b in zip(notas, pesos)), k), f'Dividiu pelo número de notas ({k}); divide-se pela SOMA dos pesos ({sum(pesos)}).'),
              (F(sum(a * b for a, b in zip(notas, pesos))), 'Faltou dividir pela soma dos pesos.'),
              (m + 1, 'Conta quase certa: refaça os produtos.')], num,
          [f'Soma ponderada = {" + ".join(f"{a}×{b}" for a, b in zip(notas, pesos))} = {sum(a * b for a, b in zip(notas, pesos))}.', f'Soma dos pesos = {sum(pesos)}.', f'Média = {sum(a * b for a, b in zip(notas, pesos))} ÷ {sum(pesos)} = {num(m)}.'],
          C[T_POS], E[T_POS] + ' (E a ponderada: por que divide pela soma dos pesos?)', 'calcular')

def m_mediana(p):
    n = p.rng.choice([5, 7, 6, 8]); xs = p.rng.sample(range(1, 40), n); srt = sorted(xs)
    med = F(srt[n // 2]) if n % 2 else F(srt[n // 2 - 1] + srt[n // 2], 2)
    meio_sem_ordenar = F(xs[n // 2]) if n % 2 else F(xs[n // 2 - 1] + xs[n // 2], 2)
    m = F(sum(xs), n)
    if meio_sem_ordenar == med: return
    arm = [(meio_sem_ordenar, 'Pegou o do meio SEM ordenar; ordene antes.'), (m, f'{num(m)} é a média, não a mediana.')]
    if n % 2 == 0: arm += [(F(srt[n // 2 - 1]), 'Pegou só um dos dois centrais; com quantidade par, é a média dos dois.'), (F(srt[n // 2]), 'Pegou só um dos dois centrais; com quantidade par, é a média dos dois.')]
    else: arm += [(F(srt[n // 2 - 1]), 'Contou uma posição a menos.'), (F(srt[n // 2 + 1]), 'Contou uma posição a mais.')]
    p.num('mediana', tuple(xs), T_POS, f'A mediana dos valores {", ".join(map(str, xs))} é', med, arm, num,
          [f'Ordene: {", ".join(map(str, srt))}.', (f'São {n} valores (ímpar): o do meio é o {n // 2 + 1}º = {srt[n // 2]}.' if n % 2 else f'São {n} valores (par): média do {n // 2}º e do {n // 2 + 1}º = ({srt[n // 2 - 1]} + {srt[n // 2]}) ÷ 2 = {num(med)}.')],
          C[T_POS], E[T_POS], 'calcular')

def m_moda(p):
    base = p.rng.sample(range(1, 15), 4); moda = base[0]; xs = base + [moda, moda]
    if p.rng.random() < .5: xs.append(base[1])
    p.rng.shuffle(xs); m = F(sum(xs), len(xs)); srt = sorted(xs); n = len(xs)
    med = F(srt[n // 2]) if n % 2 else F(srt[n // 2 - 1] + srt[n // 2], 2)
    p.num('moda', tuple(xs), T_POS, f'A moda dos valores {", ".join(map(str, xs))} é', moda,
          [(F(xs.count(moda)), f'{xs.count(moda)} é QUANTAS vezes a moda aparece, não a moda.'), (m, f'{num(m)} é a média.'), (med, f'{num(med)} é a mediana.'),
           (F(max(xs)), f'{max(xs)} é o maior valor, não o mais frequente.')], num,
          [f'Moda é o valor que mais se repete: {moda} aparece {xs.count(moda)} vezes.'], C[T_POS], E[T_POS], 'reconhecer')

def m_amplitude(p):
    xs = p.rng.sample(range(2, 60), 6); a = max(xs) - min(xs)
    p.num('amplitude', tuple(xs), T_DISP, f'A amplitude total dos valores {", ".join(map(str, xs))} é', a,
          [(max(xs), f'{max(xs)} é o maior valor; falta subtrair o menor.'), (max(xs) + min(xs), 'Somou maior e menor; amplitude é a diferença.'),
           (F(sum(xs), 6), 'É a média.'), (abs(xs[-1] - xs[0]), 'Subtraiu o último do primeiro da lista; use o maior e o menor.')], num,
          [f'Amplitude = maior − menor = {max(xs)} − {min(xs)} = {a}.'], C[T_DISP], E[T_DISP], 'calcular')

def m_variancia(p):
    m = p.rng.randint(5, 30); d = p.rng.randint(1, 6); e = p.rng.randint(1, 6)
    xs = [m - d, m + d, m - e, m + e]
    if len(set(xs)) < 4: return
    p.rng.shuffle(xs)
    var = F(2 * d * d + 2 * e * e, 4); amostral = F(2 * d * d + 2 * e * e, 3)
    if var.denominator not in (1, 2): return
    p.num('variancia', tuple(xs), T_DISP, f'A variância populacional dos valores {", ".join(map(str, xs))} é', var,
          [(amostral, 'Dividiu por n − 1 = 3: essa é a variância AMOSTRAL; a pedida é a populacional (divide por n = 4).'),
           (F(2 * d * d + 2 * e * e), 'É a soma dos quadrados dos desvios; falta dividir por 4.'),
           (F(2 * d + 2 * e, 4), 'Fez a média dos desvios sem elevar ao quadrado (esse é o desvio médio).'),
           (F(m), f'{m} é a média dos dados, não a variância.')], num,
          [f'Média = {sum(xs)} ÷ 4 = {m}.', f'Desvios: {", ".join(f"{x - m:+d}" for x in xs)}; ao quadrado: {", ".join(str((x - m) ** 2) for x in xs)}.',
           f'Variância = ({" + ".join(str((x - m) ** 2) for x in xs)}) ÷ 4 = {num(var)}.'], C[T_DISP], E[T_DISP], 'calcular')

def m_desvio(p):
    m = p.rng.randint(10, 40); d = p.rng.randint(2, 9); xs = [m - d, m - d, m + d, m + d]; p.rng.shuffle(xs)
    p.num('desvio', tuple(xs), T_DISP, f'O desvio padrão populacional dos valores {", ".join(map(str, xs))} é', d,
          [(d * d, f'{d * d} é a VARIÂNCIA; o desvio padrão é a raiz dela.'), (2 * d, f'{2 * d} é a amplitude.'), (m, f'{m} é a média.'), (F(d * d * 4, 3), 'Variância amostral (÷ 3), e ainda sem tirar a raiz.')], num,
          [f'Média = {m}. Todos os desvios valem ±{d}; ao quadrado, {d * d}.', f'Variância = {d * d}; desvio padrão = √{d * d} = {d}.'], C[T_DISP], E[T_DISP], 'calcular')

def m_cv(p):
    m = p.rng.choice([20, 25, 40, 50, 80, 100, 200]); s = p.rng.choice([2, 4, 5, 8, 10, 20])
    if s >= m: return
    cv = F(s, m)
    fmt = lambda v: num(F(v) * 100) + '%'
    p.num('cv', (m, s), T_DISP, f'Um conjunto de dados tem média {m} e desvio padrão {s}. O coeficiente de variação é',
          cv, [(F(m, s) / 100 if F(m, s) / 100 != cv else F(m, s), 'Inverteu: CV = desvio ÷ média.'), (F(s * s, m), 'Usou a variância no lugar do desvio padrão.'),
               (F(s, 100), f'Escreveu o desvio como porcentagem; falta dividir pela média.'), (F(m - s, m), 'Subtraiu; o CV é uma divisão.')], fmt,
          [f'CV = desvio padrão ÷ média = {s} ÷ {m} = {num(cv)} = {fmt(cv)}.', 'Serve para comparar a dispersão de conjuntos com médias diferentes.'],
          C[T_DISP], E[T_DISP], 'calcular')

def m_prop(p):
    m = p.rng.randint(10, 50); s = p.rng.randint(2, 9); k = p.rng.randint(2, 15); op = p.rng.choice(['soma', 'mult', 'mult'])
    if op == 'soma':
        en = f'Um conjunto de dados tem média {m} e desvio padrão {s}. Se somarmos {k} a todos os valores, a nova média e o novo desvio padrão serão, respectivamente,'
        certa = f'{m + k} e {s}.'
        er = [(f'{m + k} e {s + k}.', f'Somar {k} desloca tudo junto: a média sobe {k}, mas a distância entre os dados (o desvio) não muda.'),
              (f'{m} e {s}.', f'A média muda: todos os dados subiram {k}.'), (f'{m * k} e {s * k}.', 'Isso seria multiplicar, não somar.'),
              (f'{m + k} e {s * s + k}.', 'Confundiu desvio com variância; e somar não altera a dispersão.')]
    else:
        en = f'Um conjunto de dados tem média {m} e desvio padrão {s}. Se multiplicarmos todos os valores por {k}, a nova média e o novo desvio padrão serão, respectivamente,'
        certa = f'{m * k} e {s * k}.'
        er = [(f'{m * k} e {s}.', f'Multiplicar estica as distâncias: o desvio também fica × {k}.'), (f'{m * k} e {s * k * k}.', f'× {k}² = {k * k} é o que acontece com a VARIÂNCIA; o desvio fica × {k}.'),
              (f'{m + k} e {s + k}.', 'Isso seria somar, e somar nem altera o desvio.'), (f'{m} e {s * k}.', f'A média também fica × {k}.')]
    p.txt('prop', (m, s, k, op), T_PROP, en, certa, er,
          ['Somar k: média + k; desvio igual (a "régua" só se desloca).' if op == 'soma' else f'Multiplicar por k: média × k; desvio × |k|; variância × k².', f'Resultado: {certa}'],
          C[T_PROP], E[T_PROP], 'aplicar regra')

def m_prob_simples(p):
    a, b, c = p.rng.randint(2, 8), p.rng.randint(2, 8), p.rng.randint(1, 6); tot = a + b + c
    cor = p.rng.choice(['azuis', 'vermelhas'])
    fav = a if cor == 'azuis' else b
    pr = F(fav, tot)
    p.num('prob_simples', (a, b, c, cor), T_PROB, f'Uma urna tem {a} bolas azuis, {b} vermelhas e {c} brancas. Retirando-se uma bola ao acaso, a probabilidade de ela ser {cor[:-1]} é',
          pr, [(F(fav, tot - fav), f'Dividiu pelas NÃO {cor}; o total é todas as {tot} bolas.'), (1 - pr, 'É a probabilidade de NÃO ser ' + cor[:-1] + '.'),
               (F(1, 3), 'Três cores não quer dizer 1/3: as cores têm quantidades diferentes.'), (F(fav, tot + 1), 'Contou uma bola a mais no total.')], fr,
          [f'Favoráveis: {fav}. Possíveis: {a} + {b} + {c} = {tot}.', f'P = {fav}/{tot}' + (f' = {fr(pr)}.' if pr.denominator != tot else '.')], C[T_PROB], E[T_PROB], 'calcular')

def m_complementar(p):
    n = p.rng.choice([2, 3]); obj = p.rng.choice([('moeda', 'cara', F(1, 2)), ('dado', 'o número 6', F(1, 6))])
    nome, ev, q = obj
    pr = 1 - (1 - q) ** n
    p.num('complementar', (n, nome), T_PROB, f'Lançando-se um {nome} honesto {n} vezes, a probabilidade de sair {ev} pelo menos uma vez é',
          pr, [(q * n, f'Somou {fr(q)} {n} vezes: os casos se sobrepõem (sair nas duas vezes conta duas vezes).'), (q ** n, f'{fr(q ** n)} é sair {ev} em TODAS as vezes.'),
               ((1 - q) ** n, f'{fr((1 - q) ** n)} é não sair nenhuma vez; falta o complemento.'), (q, f'{fr(q)} é a chance em um lançamento só.')], fr,
          [f'Pelo menos uma vez = 1 − nenhuma vez.', f'P(nenhuma) = ({fr(1 - q)})^{n} = {fr((1 - q) ** n)}.', f'P = 1 − {fr((1 - q) ** n)} = {fr(pr)}.'], C[T_PROB], E[T_PROB], 'calcular')

def m_uniao(p):
    k1, k2 = p.rng.choice([(2, 3), (3, 2), (2, 4), (4, 2), (3, 4), (4, 3)])  # com interseção, que é a pegadinha
    A = {x for x in range(1, 7) if x % k1 == 0}; B = {x for x in range(1, 7) if x % k2 == 0}
    pr = F(len(A | B), 6)
    p.num('uniao', (k1, k2), T_PROB, f'No lançamento de um dado honesto, a probabilidade de sair um número múltiplo de {k1} ou múltiplo de {k2} é',
          pr, [(F(len(A) + len(B), 6), f'Somou {len(A)}/6 + {len(B)}/6 sem tirar a interseção ({", ".join(map(str, sorted(A & B)))}), que foi contada duas vezes.') if A & B else (F(len(A & B) + 1, 6), 'Conte de novo os casos.'),
               (F(len(A & B), 6) if A & B else F(1, 6) * 5, 'É a interseção ("e"); o pedido é "ou".'),
               (F(len(A), 6), f'Só os múltiplos de {k1}.'), (F(len(A) * len(B), 36), 'Multiplicou como se fossem dois dados independentes.')], fr,
          [f'Múltiplos de {k1}: {", ".join(map(str, sorted(A)))}; de {k2}: {", ".join(map(str, sorted(B)))}.', f'Juntando sem repetir: {", ".join(map(str, sorted(A | B)))} → {len(A | B)} casos.', f'P = {len(A | B)}/6' + (f' = {fr(pr)}.' if pr.denominator != 6 else '.')],
          C[T_PROB], E[T_PROB], 'calcular')

def m_independentes(p):
    pa, pb = p.rng.choice([F(1, 2), F(1, 3), F(2, 5), F(3, 4), F(1, 4), F(2, 3)]), p.rng.choice([F(1, 2), F(1, 5), F(3, 5), F(1, 4), F(2, 3)])
    pr = pa * pb
    p.num('indep', (pa, pb), T_COND, f'Dois clientes decidem, de forma independente, se contratam um seguro: o primeiro com probabilidade {fr(pa)} e o segundo com probabilidade {fr(pb)}. A probabilidade de os dois contratarem é',
          pr, [(pa + pb if pa + pb < 1 else (pa + pb) / 2, 'Somou: somar é para "ou" de eventos excludentes; "os dois" de independentes é o produto.'),
               ((1 - pa) * (1 - pb), 'É a probabilidade de NENHUM contratar.'), (pa + pb - pr if pa + pb - pr != pr else pa, 'É a probabilidade de PELO MENOS UM contratar.'), (max(pa, pb), 'Pegou só o maior; os dois precisam acontecer.')], fr,
          [f'Independentes: P(A e B) = P(A) · P(B).', f'P = {fr(pa)} × {fr(pb)} = {fr(pr)}.'], C[T_COND], E[T_COND], 'calcular')

def m_condicional(p):
    hc, hn, mc, mn = [p.rng.randint(5, 40) for _ in range(4)]
    tot = hc + hn + mc + mn; alvo = p.rng.choice(['homem', 'mulher'])
    num_, den = (hc, hc + hn) if alvo == 'homem' else (mc, mc + mn)
    pr = F(num_, den)
    if pr == F(num_, tot) or pr == F(hc + mc, tot): return
    p.num('cond', (hc, hn, mc, mn, alvo), T_COND,
          f'Em uma agência, {hc} homens e {mc} mulheres têm cartão de crédito; {hn} homens e {mn} mulheres não têm. Sorteando-se um cliente e sabendo que é {"homem" if alvo == "homem" else "mulher"}, a probabilidade de ter cartão é',
          pr, [(F(num_, tot), f'Dividiu pelo total de clientes ({tot}); "sabendo que é {alvo}" troca o total por {den}.'), (F(hc + mc, tot), 'É a chance de ter cartão no geral, sem a condição.'),
               (F(num_, hc + mc), f'Dividiu pelos que têm cartão ({hc + mc}); a condição é ser {alvo}.'), (1 - pr, f'É a chance de {"ele" if alvo == "homem" else "ela"} NÃO ter cartão.')], fr,
          [f'Condição: {"homem" if alvo == "homem" else "mulher"} → o novo total é {den}.', f'Desses, têm cartão: {num_}.', f'P = {num_}/{den}' + (f' = {fr(pr)}.' if pr.denominator != den else '.')],
          C[T_COND], E[T_COND], 'interpretar')

MODELOS = [m_media, m_ponderada, m_mediana, m_moda, m_amplitude, m_variancia, m_desvio, m_cv, m_prop, m_prob_simples, m_complementar, m_uniao, m_independentes, m_condicional]

if __name__ == '__main__':
    for seed in range(3030, 3200):
        p = t2.Treino(seed, 'Estatística e Probabilidade: treino 1')
        try: qs = p.encher(MODELOS); break
        except AssertionError: continue
    for q in qs: q['resolucao'] = '\n'.join(l for l in q['resolucao'].split('\n') if l.strip())
    t2.checar(qs)
    rng = random.Random(5)
    while True:
        rng.shuffle(qs)
        if not any(qs[i]['topico'] == qs[i + 1]['topico'] == qs[i + 2]['topico'] for i in range(len(qs) - 2)): break
    for q in qs: del q['_m']
    print(Counter(q['topico'] for q in qs), Counter(q['gabarito'] for q in qs), dict(p.uso))
    json.dump({'tema': 'Estatística e Probabilidade: treino 1', 'materia': 'Probabilidade e Estatística', 'banca': 'FCC', 'questoes': qs,
               'fontes': ['Questões geradas e conferidas em Python (fractions): médias, mediana, moda, variância e desvio padrão populacionais, CV e probabilidades calculados exatamente; cada alternativa errada vem de um engano típico, explicado no comentário']},
              open(CONTEUDO + 'banestes-est-treino1.json', 'w'), ensure_ascii=False, indent=1)
