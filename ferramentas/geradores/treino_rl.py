"""Treino de Raciocínio Lógico e Contagem (40, misturado). Lógica: cada
alternativa é uma fórmula conferida por tabela-verdade (só uma equivale ou só
uma decorre das premissas). Contagem: calculada com math.comb/perm."""
from caminhos import CONTEUDO
import sys, json, random, itertools
from math import comb, perm, factorial
from collections import Counter
import treino2 as t2
from treino_base import mil
t2.CAP = 4

T_NEG, T_EQV, T_ARG, T_QUANT, T_CONT, T_SEQ, T_ASSOC = 'Negação de proposições', 'Equivalências lógicas', 'Argumentos válidos', 'Quantificadores', 'Contagem', 'Sequências', 'Associação lógica'
E = {
 T_NEG: 'Como se nega "p e q", "p ou q" e "se p, então q"? Explique por que a negação de "se p, então q" não é outro "se… então".',
 T_EQV: 'Por que "se p, então q" equivale a "se não q, então não p", mas NÃO equivale a "se q, então p"? Use um exemplo do dia a dia.',
 T_ARG: 'Quando uma conclusão "decorre necessariamente" das premissas? Explique por que, de "se chove, a rua molha" e "a rua está molhada", não dá para concluir que choveu.',
 T_QUANT: 'Qual é a negação de "todo A é B" e de "nenhum A é B"? Por que "todo A não é B" não serve?',
 T_CONT: 'Como você decide se a ordem importa (arranjo/permutação) ou não importa (combinação)? Dê um exemplo de cada.',
 T_SEQ: 'Como você procura a regra de uma sequência? Que perguntas faz aos números (diferença, razão, alternância)?',
 T_ASSOC: 'Como você organiza uma questão de associação (quem faz o quê)? Explique o método da tabela com um exemplo seu.',
}
C = {
 T_NEG: 'Negações: ~(p ∧ q) ≡ ~p ∨ ~q; ~(p ∨ q) ≡ ~p ∧ ~q; ~(p → q) ≡ p ∧ ~q.',
 T_EQV: 'p → q ≡ ~q → ~p (contrapositiva) ≡ ~p ∨ q. A recíproca (q → p) e a inversa (~p → ~q) NÃO são equivalentes.',
 T_ARG: 'Válidos: modus ponens (p → q, p ⊢ q) e modus tollens (p → q, ~q ⊢ ~p). Falácias: afirmar o consequente (q ⊢ p) e negar o antecedente (~p ⊢ ~q).',
 T_QUANT: '~(todo A é B) = algum A não é B. ~(algum A é B) = nenhum A é B. ~(nenhum A é B) = algum A é B.',
 T_CONT: 'Princípio multiplicativo: etapas independentes, multiplique. Ordem importa: arranjo A(n,k) = n!/(n−k)!; todos em fila: n!. Ordem não importa: combinação C(n,k) = n!/(k!(n−k)!).',
 T_SEQ: 'Teste a diferença entre termos (PA), a razão (PG) e padrões alternados (duas sequências intercaladas).',
 T_ASSOC: 'Monte a tabela pessoas × atributos, marque o que as pistas eliminam e confirme: cada linha e cada coluna com um único "sim".',
}

# ---------- lógica proposicional ----------
FRASES = [('Ana estuda', 'Ana não estuda'), ('Bruno trabalha', 'Bruno não trabalha'), ('o cliente paga em dia', 'o cliente não paga em dia'),
          ('a taxa sobe', 'a taxa não sobe'), ('chove', 'não chove'), ('a agência abre', 'a agência não abre'), ('o gerente aprova', 'o gerente não aprova'),
          ('Carla viaja', 'Carla não viaja'), ('o sistema cai', 'o sistema não cai'), ('a meta é batida', 'a meta não é batida')]
# fórmula: tupla ('e'|'ou'|'se', a, b) com a, b = (índice, negado?)
def lit(f, x): return FRASES[f[0]][1 if f[1] else 0] if True else ''
def ev(form, v):
    op, a, b = form
    va = v[a[0]] ^ a[1]; vb = v[b[0]] ^ b[1]
    return {'e': va and vb, 'ou': va or vb, 'se': (not va) or vb}[op]
def txt(form):
    op, a, b = form
    A, B = lit(a, 0), lit(b, 0)
    return {'e': f'{A} e {B}', 'ou': f'{A} ou {B}', 'se': f'se {A}, então {B}'}[op]
def neg(form, v): return not ev(form, v)
def tabela(f, i, j): return [f({i: x, j: y}) for x in (False, True) for y in (False, True)]
def cap(s): return s[0].upper() + s[1:] + '.'

def m_neg(p):
    i, j = p.rng.sample(range(len(FRASES)), 2); op = p.rng.choice(['e', 'ou', 'se'])
    base = (op, (i, False), (j, False))
    alvo = tabela(lambda v: neg(base, v), i, j)
    cands = [(o, (i, na), (j, nb)) for o in ('e', 'ou', 'se') for na in (False, True) for nb in (False, True)]
    certas = [c for c in cands if tabela(lambda v, c=c: ev(c, v), i, j) == alvo]
    if not certas: return
    certa = certas[0]
    # erradas típicas
    tip = {'e': [('e', (i, True), (j, True)), ('ou', (i, False), (j, True)), ('se', (i, False), (j, True)), ('ou', (i, True), (j, False))],
           'ou': [('ou', (i, True), (j, True)), ('e', (i, False), (j, True)), ('se', (i, True), (j, False)), ('e', (i, True), (j, False))],
           'se': [('se', (i, True), (j, True)), ('se', (i, False), (j, True)), ('ou', (i, True), (j, False)), ('se', (j, False), (i, False))]}[op]
    motivo = {'e': 'Trocou "e" mas manteve o conectivo: a negação de "e" vira "ou" (De Morgan).',
              'ou': 'A negação de "ou" vira "e", com as duas partes negadas.',
              'se': 'A negação de "se p, então q" não é outro "se… então": é "p e não q".'}[op]
    erradas = []
    for w in tip:
        if tabela(lambda v, w=w: ev(w, v), i, j) == alvo: continue
        t = cap(txt(w))
        if w[0] == op and op != 'se': m = motivo
        elif op == 'se' and w == ('se', (j, False), (i, False)): m = motivo + ' Essa é a RECÍPROCA, outra afirmação.'
        elif op == 'se' and w == ('se', (i, True), (j, True)): m = motivo + ' Essa é a INVERSA, outra afirmação.'
        elif op == 'se' and w[0] == 'se': m = motivo
        elif op == 'se' and w == ('ou', (i, True), (j, False)): m = '"Não p ou q" é EQUIVALENTE à original, não a negação dela.'
        elif op == 'se': m = 'Teste: a negação tem de ser verdadeira exatamente quando p é verdadeira e q é falsa; esta não é.'
        else: m = 'Teste na tabela-verdade: essa frase não é verdadeira exatamente quando a original é falsa.'
        erradas.append((t, m))
    erradas = erradas[:4]
    if len(erradas) < 4: erradas.append((cap(txt(base)), 'É a própria frase original, não a negação.'))
    p.txt('neg', (i, j, op), T_NEG, f'A negação lógica da proposição "{cap(txt(base))[:-1]}" é:', cap(txt(certa)), erradas,
          [f'Forma: {"p ∧ q" if op == "e" else "p ∨ q" if op == "ou" else "p → q"}. Negação: {"~p ∨ ~q" if op == "e" else "~p ∧ ~q" if op == "ou" else "p ∧ ~q"}.',
           f'Aqui: {cap(txt(certa))}', 'Conferido na tabela-verdade: é verdadeira exatamente quando a original é falsa.'],
          C[T_NEG], E[T_NEG], 'aplicar regra')

def m_eqv(p):
    i, j = p.rng.sample(range(len(FRASES)), 2)
    base = ('se', (i, False), (j, False))
    alvo = tabela(lambda v: ev(base, v), i, j)
    forma = p.rng.choice(['contra', 'ou'])
    certa = ('se', (j, True), (i, True)) if forma == 'contra' else ('ou', (i, True), (j, False))
    erradas = [(cap(txt(('se', (j, False), (i, False)))), 'É a RECÍPROCA ("se q, então p"): não equivale.'),
               (cap(txt(('se', (i, True), (j, True)))), 'É a INVERSA ("se não p, então não q"): não equivale.'),
               (cap(txt(('e', (i, False), (j, False)))), '"p e q" exige as duas; "se p, então q" é verdadeira também quando p é falsa.'),
               (cap(txt(('e', (i, False), (j, True)))), 'Isso é a NEGAÇÃO da condicional, não uma equivalente.')]
    assert tabela(lambda v: ev(certa, v), i, j) == alvo
    for t, _ in erradas: pass
    p.txt('eqv', (i, j, forma), T_EQV, f'Uma proposição logicamente equivalente a "{cap(txt(base))[:-1]}" é:', cap(txt(certa)), erradas,
          [f'p → q ≡ ~q → ~p (contrapositiva) ≡ ~p ∨ q.', f'Aqui: {cap(txt(certa))}', 'Recíproca e inversa NÃO são equivalentes.'],
          C[T_EQV], E[T_EQV], 'aplicar regra')

def m_arg(p):
    i, j = p.rng.sample(range(len(FRASES)), 2)
    tipo = p.rng.choice(['ponens', 'tollens', 'falacia_c', 'falacia_a'])
    P, Q = FRASES[i], FRASES[j]
    prem1 = f'Se {P[0]}, então {Q[0]}'
    prem2 = {'ponens': P[0], 'tollens': Q[1], 'falacia_c': Q[0], 'falacia_a': P[1]}[tipo]
    # alternativas: conclusões possíveis; a certa é a única que decorre (conferida por força bruta)
    opcoes = [P[0], P[1], Q[0], Q[1]]
    def segue(concl):
        for vp in (False, True):
            for vq in (False, True):
                v = {P[0]: vp, P[1]: not vp, Q[0]: vq, Q[1]: not vq}
                if ((not vp) or vq) and v[prem2] and not v[concl]: return False
        return True
    validas = [c for c in opcoes if c != prem2 and segue(c)]  # repetir a premissa não é concluir
    NAO = 'Não decorre: há um caso com as premissas verdadeiras e esta conclusão falsa.'
    CONTRA = 'Contradiz as premissas: não pode ser verdade junto com elas.'
    if tipo == 'ponens':
        assert validas == [Q[0]], validas
        certa = cap(Q[0]); expl = 'modus ponens (afirma o antecedente, conclui o consequente)'
        erradas = [(cap(Q[1]), CONTRA), (cap(P[1]), CONTRA), (cap(f'{P[0]} e {Q[1]}'), CONTRA), ('Nada se pode concluir sobre as duas proposições.', 'Pode-se: é ' + expl + '.')]
    elif tipo == 'tollens':
        assert validas == [P[1]], validas
        certa = cap(P[1]); expl = 'modus tollens (nega o consequente, nega o antecedente)'
        erradas = [(cap(P[0]), CONTRA), (cap(Q[0]), CONTRA), (cap(f'{P[0]} e {Q[1]}'), CONTRA), ('Nada se pode concluir sobre as duas proposições.', 'Pode-se: é ' + expl + '.')]
    elif tipo == 'falacia_c':
        assert validas == [], validas
        certa = f'Não é possível concluir se {P[0]} ou não.'; expl = 'a falácia da afirmação do consequente'
        erradas = [(cap(P[0]), 'Afirmar o consequente é falácia: q verdadeiro não garante p.'), (cap(P[1]), NAO), (cap(Q[1]), CONTRA), (cap(f'{P[0]} e {Q[0]}'), NAO)]
    else:
        assert validas == [], validas
        certa = f'Não é possível concluir se {Q[0]} ou não.'; expl = 'a falácia da negação do antecedente'
        erradas = [(cap(Q[1]), 'Negar o antecedente é falácia: sem p, q pode ser verdadeiro ou falso.'), (cap(Q[0]), NAO), (cap(P[0]), CONTRA), (cap(f'{P[1]} e {Q[1]}'), NAO)]
    if len({t for t, _ in erradas} | {certa}) < 5: return
    p.txt('arg', (i, j, tipo), T_ARG, f'Considere as premissas: "{prem1}" e "{cap(prem2)[:-1]}". A partir delas, pode-se concluir corretamente que', certa if certa.endswith('.') else certa, erradas,
          [f'Premissa 1: p → q. Premissa 2: {"p" if tipo == "ponens" else "~q" if tipo == "tollens" else "q" if tipo == "falacia_c" else "~p"}.', f'É {expl}.' if tipo in ('ponens', 'tollens') else f'Cuidado com {expl}.',
           'Teste de validade: procure um caso com as premissas verdadeiras e a conclusão falsa; se existir, a conclusão não decorre.'],
          C[T_ARG], E[T_ARG], 'interpretar')

QUANT = [('Todo bancário é organizado', 'Algum bancário não é organizado', ['Nenhum bancário é organizado', 'Todo bancário não é organizado', 'Algum bancário é organizado', 'Algum organizado não é bancário']),
         ('Algum cliente é investidor', 'Nenhum cliente é investidor', ['Algum cliente não é investidor', 'Todo cliente é investidor', 'Algum investidor é cliente', 'Algum investidor não é cliente']),
         ('Nenhum gerente é impaciente', 'Algum gerente é impaciente', ['Todo gerente é impaciente', 'Algum gerente não é impaciente', 'Nenhum impaciente é gerente', 'Todo gerente é paciente']),
         ('Todo contrato tem cláusula de multa', 'Algum contrato não tem cláusula de multa', ['Nenhum contrato tem cláusula de multa', 'Todo contrato não tem cláusula de multa', 'Algum contrato tem cláusula de multa', 'Só os contratos novos têm cláusula de multa'])]
def m_quant(p):
    k = p.rng.randrange(len(QUANT)); frase, certa, err = QUANT[k]
    mot = {0: 'Para negar "todo", basta UM que não seja: "algum… não".', 1: 'Para negar "algum é", nenhum pode ser: "nenhum… é".', 2: 'Para negar "nenhum", basta UM que seja: "algum… é".', 3: 'Para negar "todo", basta UM que não seja: "algum… não".'}[k]
    p.txt('quant', (k,), T_QUANT, f'A negação de "{frase}" é:', certa + '.', [(e + '.', mot) for e in err],
          [C[T_QUANT], f'Aqui: {certa}.'], C[T_QUANT], E[T_QUANT], 'aplicar regra')

# ---------- contagem ----------
def m_mult(p):
    a, b, c = p.rng.randint(2, 6), p.rng.randint(2, 6), p.rng.randint(2, 5)
    r = a * b * c
    p.num('mult', (a, b, c), T_CONT, f'Um cliente pode montar um pacote escolhendo 1 entre {a} cartões, 1 entre {b} seguros e 1 entre {c} planos de capitalização. O número de pacotes diferentes é',
          r, [(a + b + c, 'Somou; escolhas em etapas independentes se MULTIPLICAM.'), (a * b, 'Esqueceu uma das etapas.'), (comb(a + b + c, 3), 'Usou combinação de todos os itens juntos; aqui há um de cada grupo.'), (r * 2, 'O dobro do certo.')], mil,
          [f'Princípio multiplicativo: {a} × {b} × {c} = {r}.'], C[T_CONT], E[T_CONT], 'calcular')

def m_perm(p):
    n = p.rng.choice([4, 5, 6]); pal = p.rng.choice({4: ['PIXE', 'CDBS', 'NOTA', 'META'], 5: ['RENDA', 'CAIXA', 'SALDO', 'TAXAS'], 6: ['BANCOS', 'CREDOR', 'SAQUES']}[n])
    if len(set(pal)) != n: return
    r = factorial(n)
    p.num('perm', (pal,), T_CONT, f'O número de anagramas da palavra {pal} (todas as letras são diferentes) é',
          r, [(n * n, f'{n} × {n}: as escolhas diminuem a cada posição ({n}, {n - 1}, …).'), (comb(n, 2), 'Combinação não serve: em anagrama a ordem importa.'), (factorial(n - 1), f'({n}−1)! é para arranjo em círculo, não em fila.'), (r // 2, 'Dividiu por 2 sem letra repetida.')], mil,
          [f'Todas as letras em fila, ordem importa: {n}! = {" × ".join(str(k) for k in range(n, 0, -1))} = {r}.'], C[T_CONT], E[T_CONT], 'calcular')

def m_comb(p):
    n = p.rng.randint(6, 12); k = p.rng.choice([2, 3])
    r = comb(n, k)
    p.num('comb', (n, k), T_CONT, f'De um grupo de {n} funcionários, quer-se formar uma comissão de {k} pessoas, sem cargos. O número de comissões diferentes é',
          r, [(perm(n, k), f'É o arranjo A({n},{k}): contou a mesma comissão em ordens diferentes; divida por {k}! = {factorial(k)}.'), (n * k, 'Multiplicou n por k; não é a fórmula.'), (factorial(n) // factorial(n - k + 1) if factorial(n) // factorial(n - k + 1) != r else r + n, 'Fórmula montada errado.'), (comb(n, k - 1), f'Usou {k - 1} em vez de {k}.')], mil,
          [f'Sem cargos, a ordem não importa: combinação.', f'C({n},{k}) = {n}! ÷ ({k}! · {n - k}!) = {r}.'], C[T_CONT], E[T_CONT], 'calcular')

def m_arranjo(p):
    n = p.rng.randint(5, 12)
    r = perm(n, 2)
    p.num('arranjo', (n,), T_CONT, f'Entre {n} candidatos, serão escolhidos um presidente e um vice-presidente (pessoas diferentes). O número de escolhas possíveis é',
          r, [(comb(n, 2), 'Com cargos diferentes, a ordem importa: presidente A e vice B é diferente de presidente B e vice A. Não divida por 2.'), (n * n, 'A mesma pessoa não pode ocupar os dois cargos.'), (2 * n, 'Somou; são etapas: multiplique.'), (factorial(n) // 2 if factorial(n) // 2 < 10**6 else n * (n - 1) * 2, 'Usou permutação de todos.')], mil,
          [f'Cargos diferentes: a ordem importa.', f'{n} opções para presidente × {n - 1} para vice = {r}.'], C[T_CONT], E[T_CONT], 'calcular')

# ---------- sequências ----------
def m_seq(p):
    t = p.rng.choice(['pa', 'pg', 'alt', 'dif'])
    if t == 'pa':
        a, r = p.rng.randint(2, 30), p.rng.randint(3, 12); s = [a + r * k for k in range(5)]; prox = a + r * 5; regra = f'soma {r} a cada termo'
        arm = [(prox + r, 'Pulou um termo.'), (prox - 1, 'Errou a conta da diferença.'), (s[-1] * 2, 'Achou que dobrava; a diferença é constante.'), (s[-1] + r - 2 if s[-1] + r - 2 != prox else prox + 2, 'Diferença calculada errado.')]
    elif t == 'pg':
        a, r = p.rng.randint(1, 5), p.rng.choice([2, 3]); s = [a * r ** k for k in range(5)]; prox = a * r ** 5; regra = f'multiplica por {r} a cada termo'
        arm = [(s[-1] + (s[-1] - s[-2]), 'Somou a última diferença; aqui a RAZÃO é constante, não a diferença.'), (s[-1] * (r + 1), f'Multiplicou por {r + 1}.'), (prox + a, 'Errou a conta.'), (s[-1] + r, f'Somou {r}; a regra é multiplicar.')]
    elif t == 'alt':
        a, b, r1, r2 = p.rng.randint(1, 9), p.rng.randint(20, 40), p.rng.randint(2, 5), p.rng.randint(2, 6)
        s = [a, b, a + r1, b - r2, a + 2 * r1, b - 2 * r2]; prox = a + 3 * r1; regra = f'são duas sequências intercaladas: nas posições ímpares soma {r1}; nas pares subtrai {r2}'
        arm = [(b - 3 * r2, 'Continuou a sequência das posições pares; o próximo é uma posição ímpar.'), (s[-1] + r1, 'Aplicou a regra das ímpares ao último termo (que é par).'), (prox + r1, 'Pulou um passo.'), (s[-1] - r2, 'Continuou a dos pares.')]
    else:
        a, d, k = p.rng.randint(1, 10), p.rng.randint(1, 4), p.rng.randint(1, 3)
        s = [a]; inc = d
        for _ in range(4): s.append(s[-1] + inc); inc += k
        prox = s[-1] + inc; regra = f'as diferenças crescem {k} a cada passo ({", ".join(str(s[i + 1] - s[i]) for i in range(4))}, {inc})'
        arm = [(s[-1] + (s[-1] - s[-2]), 'Repetiu a última diferença; ela cresce a cada passo.'), (prox + k, 'Somou um passo a mais.'), (prox - 1, 'Errou a conta.'), (s[-1] * 2, 'Achou que dobrava.')]
    p.num('seq', (t, tuple(s)), T_SEQ, f'Na sequência {", ".join(map(str, s))}, …, o próximo termo é', prox, arm, mil,
          [f'Regra: {regra}.', f'Próximo: {prox}.'], C[T_SEQ], E[T_SEQ], 'interpretar')

# ---------- associação lógica (conferida por força bruta) ----------
NOMES = ['Ana', 'Bia', 'Caio']
CARGOS = ['caixa', 'gerente', 'analista']
CIDADES = ['Vitória', 'Serra', 'Vila Velha']
def m_assoc(p):
    sol_c = p.rng.sample(CARGOS, 3); sol_d = p.rng.sample(CIDADES, 3)
    # pistas candidatas (verdadeiras na solução)
    pistas = []
    for k, n in enumerate(NOMES):
        for c in CARGOS:
            if c != sol_c[k]: pistas.append((f'{n} não é {c}.', lambda pc, pd, k=k, c=c: pc[k] != c))
        for dd in CIDADES:
            if dd != sol_d[k]: pistas.append((f'{n} não mora em {dd}.', lambda pc, pd, k=k, dd=dd: pd[k] != dd))
    for k in range(3):
        pistas.append((f'Quem é {sol_c[k]} mora em {sol_d[k]}.', lambda pc, pd, c=sol_c[k], dd=sol_d[k]: pd[pc.index(c)] == dd))
    p.rng.shuffle(pistas)
    escolhidas = []
    def solucoes(ps):
        return [(pc, pd) for pc in itertools.permutations(CARGOS) for pd in itertools.permutations(CIDADES) if all(f(pc, pd) for _, f in ps)]
    for pi in pistas:
        escolhidas.append(pi)
        if len(solucoes(escolhidas)) == 1: break
    if len(solucoes(escolhidas)) != 1 or len(escolhidas) > 6: return
    # tira as pistas que sobram (mínimo)
    for pi in list(escolhidas):
        teste = [x for x in escolhidas if x is not pi]
        if len(solucoes(teste)) == 1: escolhidas = teste
    k = p.rng.randrange(3)
    pergunta = p.rng.choice(['cargo', 'cidade'])
    certa = f'{NOMES[k]} é {sol_c[k]} e mora em {sol_d[k]}.'
    erradas = []
    for c in CARGOS:
        for dd in CIDADES:
            if (c, dd) != (sol_c[k], sol_d[k]):
                erradas.append((f'{NOMES[k]} é {c} e mora em {dd}.', 'Contradiz uma das pistas (monte a tabela e confira).'))
    p.rng.shuffle(erradas)
    pist_txt = ' '.join(t for t, _ in escolhidas)
    p.txt('assoc', (tuple(sol_c), tuple(sol_d), k), T_ASSOC,
          f'Ana, Bia e Caio trabalham numa agência; cada um tem um cargo diferente (caixa, gerente, analista) e mora numa cidade diferente (Vitória, Serra, Vila Velha). Sabe-se que: {pist_txt} Então, é correto afirmar que',
          certa, erradas[:4],
          ['Monte a tabela nomes × cargos × cidades e risque o que cada pista elimina.', 'Solução única: ' + '; '.join(f'{NOMES[x]}: {sol_c[x]}, {sol_d[x]}' for x in range(3)) + '.'],
          C[T_ASSOC], E[T_ASSOC], 'interpretar')

MODELOS = [m_neg, m_eqv, m_arg, m_quant, m_mult, m_perm, m_comb, m_arranjo, m_seq, m_assoc]

if __name__ == '__main__':
    for seed in range(4040, 4300):
        p = t2.Treino(seed, 'Raciocínio Lógico e Contagem: treino 1')
        t, ok = 0, True
        while not p.cheia():
            t += 1
            if t > 20000: ok = False; break
            p.rng.choice(MODELOS)(p)
        if ok: qs = p.qs; break
    t2.checar(qs)
    rng = random.Random(3)
    while True:
        rng.shuffle(qs)
        if not any(qs[i]['topico'] == qs[i + 1]['topico'] == qs[i + 2]['topico'] for i in range(len(qs) - 2)): break
    for q in qs: del q['_m']
    print(Counter(q['topico'] for q in qs), Counter(q['gabarito'] for q in qs), dict(p.uso))
    json.dump({'tema': 'Raciocínio Lógico e Contagem: treino 1', 'materia': 'Matemática e Raciocínio Lógico', 'banca': 'FCC', 'questoes': qs,
               'fontes': ['Lógica conferida em Python: cada negação/equivalência pela tabela-verdade (só a certa coincide), cada argumento por força bruta (procura valoração com premissas verdadeiras e conclusão falsa), cada associação com solução única por permutações; contagens com math.comb e math.perm']},
              open(CONTEUDO + 'banestes-rl-treino1.json', 'w'), ensure_ascii=False, indent=1)
