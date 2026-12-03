"""Treino curto: equivalências e negações (20). Mira o erro dele de 25/11:
marcar a recíproca (se q, então p) ou a inversa (se não p, então não q) como
equivalentes. Cada alternativa é conferida por tabela-verdade (ou por força
bruta em conjuntos, nos quantificadores): só a certa coincide."""
import json, random, itertools, sys
from collections import Counter

rng = random.Random(2511)
T_EQV, T_NEG, T_QUANT = 'Equivalências lógicas', 'Negação de proposições', 'Quantificadores'
EXPLICAR = {
 T_NEG: 'Como se nega "p e q", "p ou q" e "se p, então q"? Explique por que a negação de "se p, então q" não é outro "se… então".',
 T_EQV: 'Por que "se p, então q" equivale a "se não q, então não p", mas NÃO equivale a "se q, então p"? Use um exemplo do dia a dia.',
 T_QUANT: 'Qual é a negação de "todo A é B" e de "nenhum A é B"? Por que "todo A não é B" não serve?',
}
CONCEITO = {
 T_NEG: 'Negações: ~(p ∧ q) ≡ ~p ∨ ~q; ~(p ∨ q) ≡ ~p ∧ ~q; ~(p → q) ≡ p ∧ ~q. "Se p, então q" só é falsa quando p é verdadeira e q é falsa.',
 T_EQV: 'p → q ≡ ~q → ~p (contrapositiva) ≡ ~p ∨ q. A recíproca (q → p) e a inversa (~p → ~q) NÃO são equivalentes. p ↔ q ≡ (p → q) ∧ (q → p).',
 T_QUANT: '~(todo A é B) = algum A não é B. ~(algum A é B) = nenhum A é B. ~(nenhum A é B) = algum A é B. ~(algum A não é B) = todo A é B.',
}
PARES = [
 (('a meta é batida', 'a meta não é batida'), ('a equipe recebe bônus', 'a equipe não recebe bônus')),
 (('o sistema cai', 'o sistema não cai'), ('a agência atende no caixa', 'a agência não atende no caixa')),
 (('o cliente paga em dia', 'o cliente não paga em dia'), ('o cliente recebe desconto', 'o cliente não recebe desconto')),
 (('chove', 'não chove'), ('o evento é adiado', 'o evento não é adiado')),
 (('Paula é aprovada', 'Paula não é aprovada'), ('Paula toma posse', 'Paula não toma posse')),
 (('a Selic sobe', 'a Selic não sobe'), ('o crédito fica mais caro', 'o crédito não fica mais caro')),
 (('o contrato é assinado', 'o contrato não é assinado'), ('o crédito é liberado', 'o crédito não é liberado')),
 (('Rui estuda', 'Rui não estuda'), ('Rui passa na prova', 'Rui não passa na prova')),
 (('a taxa cai', 'a taxa não cai'), ('as vendas aumentam', 'as vendas não aumentam')),
 (('o gerente aprova', 'o gerente não aprova'), ('a proposta segue', 'a proposta não segue')),
]
rng.shuffle(PARES)
pares = iter(PARES * 3)
VALS = list(itertools.product([True, False], repeat=2))
tabela = lambda f: [f(p, q) for p, q in VALS]
cap = lambda s: s[0].upper() + s[1:]

# formas: (texto(P,Q), função, tipo). P = (afirm, neg)
def F(P, Q):
    return {
     'cond':  (f'se {P[0]}, então {Q[0]}', lambda p, q: (not p) or q),
     'contra': (f'se {Q[1]}, então {P[1]}', lambda p, q: q or (not p)),
     'ou':    (f'{P[1]} ou {Q[0]}', lambda p, q: (not p) or q),
     'naoe':  (f'não é verdade que {P[0]} e {Q[1]}', lambda p, q: not (p and not q)),
     'sempre': (f'{Q[0]} sempre que {P[0]}', lambda p, q: (not p) or q),
     'recip': (f'se {Q[0]}, então {P[0]}', lambda p, q: (not q) or p),
     'inv':   (f'se {P[1]}, então {Q[1]}', lambda p, q: p or (not q)),
     'peq':   (f'{P[0]} e {Q[0]}', lambda p, q: p and q),
     'pnq':   (f'{P[0]} e {Q[1]}', lambda p, q: p and not q),
     'npq':   (f'{P[1]} e {Q[0]}', lambda p, q: (not p) and q),
     'pcondnq': (f'se {P[0]}, então {Q[1]}', lambda p, q: (not p) or (not q)),
     'npounq': (f'{P[1]} ou {Q[1]}', lambda p, q: (not p) or (not q)),
     'npenq': (f'{P[1]} e {Q[1]}', lambda p, q: (not p) and (not q)),
     'pounq': (f'{P[0]} ou {Q[1]}', lambda p, q: p or (not q)),
     'poq':   (f'{P[0]} ou {Q[0]}', lambda p, q: p or q),
     'sse':   (f'{P[0]} se, e somente se, {Q[0]}', lambda p, q: p == q),
     'condcond': (f'se {P[0]}, então {Q[0]}, e se {Q[0]}, então {P[0]}', lambda p, q: p == q),
     'ncondq': (f'se {P[1]}, então {Q[0]}', lambda p, q: p or q),
    }

COMENT = {  # por tipo de alternativa, conforme o que a questão pede
 'eqv': {'contra': 'Certa: é a contrapositiva (troca de lugar e nega as duas).',
         'ou': 'Certa: "se p, então q" ≡ "não p ou q".',
         'naoe': 'Equivale: a condicional só é falsa com p verdadeira e q falsa, e esta frase nega exatamente isso.',
         'sempre': 'Equivale: "q sempre que p" é outra forma de dizer "se p, então q".',
         'recip': 'É a RECÍPROCA (troca de lugar sem negar): NÃO equivale. Com p falsa e q verdadeira, a original é verdadeira e esta é falsa.',
         'inv': 'É a INVERSA (nega sem trocar de lugar): NÃO equivale. Com p falsa e q verdadeira, a original é verdadeira e esta é falsa.',
         'peq': '"p e q" exige as duas verdadeiras; a condicional também é verdadeira quando p é falsa.',
         'pnq': 'Isso é a NEGAÇÃO da condicional (p e não q), o oposto do pedido.',
         'npq': 'Só um dos casos em que a condicional é verdadeira; não equivale.'},
 'neg': {'pnq': 'Certa: ~(p → q) ≡ p ∧ ~q — a única situação em que a condicional é falsa.',
         'inv': 'É a INVERSA, não a negação: a negação de um "se… então" não é outro "se… então".',
         'pcondnq': 'Não é a negação: a negação de um "se… então" é um "e" (p e não q).',
         'npq': 'Com p falsa a condicional é verdadeira; isso não a nega.',
         'ou': 'Isso é EQUIVALENTE à original (não p ou q), não a negação.',
         'contra': 'Isso é a contrapositiva: EQUIVALE à original, não a nega.',
         'recip': 'É a recíproca; não é a negação.',
         'npounq': 'Certa: ~(p ∧ q) ≡ ~p ∨ ~q (troca o "e" por "ou" e nega as duas).',
         'npenq': 'Negou as duas mas manteve o "e": De Morgan troca o conectivo.',
         'pounq': 'Negou só uma das partes.',
         'peq': 'É a própria afirmação, não a negação.',
         'poq': 'Trocou o conectivo sem negar as partes.',
         'npenq_ou': 'Certa: ~(p ∨ q) ≡ ~p ∧ ~q (troca o "ou" por "e" e nega as duas).',
         'npounq_ou': 'Negou as duas mas manteve o "ou": De Morgan troca o conectivo.',
         'pnq_ou': 'Negou só uma das partes; com p verdadeira a original continua verdadeira.',
         'npq_ou': 'Negou só uma das partes.'},
}

qs = []
def questao(enun, alts, topico, resol, hab='aplicar regra'):
    """alts: lista de (texto, certa?, comentário); confere que só uma é certa"""
    assert sum(c for _, c, _ in alts) == 1 and len(alts) == 5
    assert len({t for t, _, _ in alts}) == 5
    qs.append(dict(enun=enun, alts=alts, topico=topico, resol=resol, hab=hab))

def mesma(f, g): return tabela(f) == tabela(g)

# T1: equivalente a "se p, então q" (3 com contrapositiva, 2 com "ou")
for certo in ['contra', 'contra', 'ou', 'contra', 'ou']:
    P, Q = next(pares); fs = F(P, Q); orig = fs['cond']
    erradas = ['recip', 'inv', 'peq', 'pnq']
    alts = []
    for k in [certo] + erradas:
        ok = mesma(fs[k][1], orig[1]); assert ok == (k == certo), k
        alts.append((cap(fs[k][0]) + '.', ok, COMENT['eqv'][k]))
    questao(f'Uma proposição logicamente equivalente a "{cap(orig[0])}" é:', alts, T_EQV,
            f'p → q ≡ ~q → ~p (contrapositiva) ≡ ~p ∨ q. Aqui: "{cap(fs[certo][0])}". A recíproca e a inversa não são equivalentes.')

# T2: NÃO é equivalente (a errada é a recíproca numa, a inversa na outra)
for intrusa in ['recip', 'inv']:
    P, Q = next(pares); fs = F(P, Q); orig = fs['cond']
    alts = []
    for k in ['contra', 'ou', 'naoe', 'sempre', intrusa]:
        eq = mesma(fs[k][1], orig[1]); assert eq == (k != intrusa), k
        c = COMENT['eqv'][k] if k == intrusa else 'Equivale à original.' if k in ('contra', 'ou') else COMENT['eqv'][k]
        if k == intrusa: c = 'Certa (é a que NÃO equivale): ' + c
        alts.append((cap(fs[k][0]) + '.', not eq, c))
    questao(f'Considere a proposição "{cap(orig[0])}". NÃO é logicamente equivalente a ela:', alts, T_EQV,
            f'Equivalem à original: a contrapositiva, "não p ou q", "não é verdade que p e não q" e "q sempre que p". '
            f'A {"recíproca (se q, então p)" if intrusa == "recip" else "inversa (se não p, então não q)"} não equivale.',
            'identificar exceção ou pegadinha')

# T3: negação de "se p, então q"
for _ in range(3):
    P, Q = next(pares); fs = F(P, Q); orig = fs['cond']
    alts = []
    for k in ['pnq', 'inv', 'pcondnq', 'npq', 'ou']:
        ok = tabela(fs[k][1]) == [not x for x in tabela(orig[1])]; assert ok == (k == 'pnq'), k
        alts.append((cap(fs[k][0]) + '.', ok, COMENT['neg'][k]))
    questao(f'A negação lógica da proposição "{cap(orig[0])}" é:', alts, T_NEG,
            f'~(p → q) ≡ p ∧ ~q: a condicional só é falsa quando a primeira parte acontece e a segunda não. Aqui: "{cap(fs["pnq"][0])}".')

# T4: De Morgan (2 de "e", 1 de "ou")
for conect in ['e', 'e', 'ou']:
    P, Q = next(pares); fs = F(P, Q)
    if conect == 'e':
        orig = fs['peq']; ks = ['npounq', 'npenq', 'pounq', 'peq', 'poq']; certa = 'npounq'
        com = {k: COMENT['neg'][k] for k in ks}
    else:
        orig = fs['poq']; ks = ['npenq', 'npounq', 'pnq', 'npq', 'peq']; certa = 'npenq'
        com = {'npenq': COMENT['neg']['npenq_ou'], 'npounq': COMENT['neg']['npounq_ou'], 'pnq': COMENT['neg']['pnq_ou'],
               'npq': COMENT['neg']['npq_ou'], 'peq': 'Trocou o conectivo sem negar as partes.'}
    alts = []
    for k in ks:
        ok = tabela(fs[k][1]) == [not x for x in tabela(orig[1])]; assert ok == (k == certa), k
        alts.append((cap(fs[k][0]) + '.', ok, com[k]))
    questao(f'A negação lógica da proposição "{cap(orig[0])}" é:', alts, T_NEG,
            ('~(p ∧ q) ≡ ~p ∨ ~q' if conect == 'e' else '~(p ∨ q) ≡ ~p ∧ ~q') + f' (De Morgan: troca o conectivo e nega as duas). Aqui: "{cap(fs[certa][0])}".')

# T5: quantificadores (conferidos por força bruta em subconjuntos de {0,1,2})
U = range(3)
SUB = [set(s) for r in range(4) for s in itertools.combinations(U, r)]
Q_ = {
 'todo': lambda A, B: A <= B, 'algum': lambda A, B: bool(A & B), 'nenhum': lambda A, B: not (A & B),
 'algumnao': lambda A, B: bool(A - B), 'todoBA': lambda A, B: B <= A, 'algumBnaoA': lambda A, B: bool(B - A),
}
def qtxt(k, a, b):
    return {'todo': f'Todo {a} é {b}', 'algum': f'Algum {a} é {b}', 'nenhum': f'Nenhum {a} é {b}',
            'algumnao': f'Algum {a} não é {b}', 'todoBA': f'Todo {b} é {a}', 'algumBnaoA': f'Algum {b} não é {a}'}[k]
QC = {'algumnao': 'a negação de "todo" é "algum… não" (basta um que não seja).',
      'nenhum': 'a negação de "algum" é "nenhum".', 'algum': 'a negação de "nenhum" é "algum… é" (basta um).',
      'todo': 'a negação de "algum… não" é "todo".'}
NOMES = [('cliente', 'investidor'), ('gerente', 'economista'), ('contrato', 'renegociado'), ('caixa', 'treinado')]
for (orig, certa, erradas), (a, b) in zip([
        ('todo', 'algumnao', ['nenhum', 'algum', 'todoBA', 'algumBnaoA']),
        ('algum', 'nenhum', ['algumnao', 'todo', 'algumBnaoA', 'todoBA']),
        ('nenhum', 'algum', ['algumnao', 'todo', 'todoBA', 'algumBnaoA']),
        ('algumnao', 'todo', ['nenhum', 'algum', 'todoBA', 'algumBnaoA'])], NOMES):
    if orig in ('algum', 'algumnao', 'nenhum') and b == 'economista': pass
    alvo = [not Q_[orig](A, B) for A in SUB for B in SUB]
    alts = []
    for k in [certa] + erradas:
        ok = [Q_[k](A, B) for A in SUB for B in SUB] == alvo; assert ok == (k == certa), (orig, k)
        com = ('Certa: ' + QC[certa]) if ok else (
            'Troca a ordem dos termos; isso muda o sentido, não nega.' if k in ('todoBA', 'algumBnaoA')
            else 'É a própria afirmação ou uma consequência dela; não é a negação.' if Q_[k] is Q_[orig]
            else f'Não é a negação: {QC[certa]}')
        alts.append((qtxt(k, a, b) + '.', ok, com))
    questao(f'A negação lógica de "{qtxt(orig, a, b)}" é:', alts, T_QUANT,
            f'{cap(QC[certa])} Aqui: "{qtxt(certa, a, b)}".')

# T6: valor lógico (condicional falsa; disjunção falsa)
P, Q = next(pares); fs = F(P, Q)
v = [(p, q) for p, q in VALS if not fs['cond'][1](p, q)]; assert v == [(True, False)]
cands = [('pnq', True), ('npq', False), ('npenq', False), ('peq', False), ('sse', None)]
alts = []
for k, _ in cands:
    val = fs[k][1](True, False)
    alts.append((cap(fs[k][0]) + '.', val, 'Certa: a condicional só é falsa com a 1ª parte verdadeira e a 2ª falsa.' if val
                 else 'Falsa nessa situação: com a condicional falsa, a 1ª parte é verdadeira e a 2ª é falsa.'))
questao(f'Sabe-se que a proposição "{cap(fs["cond"][0])}" é FALSA. Então, é necessariamente verdadeira a proposição:', alts, T_NEG,
        '"Se p, então q" só é falsa em um caso: p verdadeira e q falsa. Logo vale "p e não q".')
P, Q = next(pares); fs = F(P, Q)
v = [(p, q) for p, q in VALS if not fs['poq'][1](p, q)]; assert v == [(False, False)]
alts = []
for k in ['npenq', 'pnq', 'npq', 'peq', 'pcondnq']:
    val = fs[k][1](False, False)
    if k == 'pcondnq': val = fs[k][1](False, False)  # "se p, então não q" é verdadeira com p falsa → seria 2ª certa
    alts.append([cap(fs[k][0]) + '.', val, ''])
# "se p, então não q" é verdadeira quando p é falsa: troca por uma falsa ("p ou q" já é falsa)
alts[4] = [cap(fs['poq'][0]) + '.', False, '']
for a_ in alts:
    a_[2] = 'Certa: "p ou q" só é falsa quando as duas são falsas.' if a_[1] else 'Falsa nessa situação: com "p ou q" falsa, as duas partes são falsas.'
assert sum(a_[1] for a_ in alts) == 1
questao(f'Sabe-se que a proposição "{cap(fs["poq"][0])}" é FALSA. Então, é necessariamente verdadeira a proposição:', [tuple(a_) for a_ in alts], T_NEG,
        '"p ou q" só é falsa quando as duas partes são falsas. Logo vale "não p e não q".')

# T7: bicondicional
P, Q = next(pares); fs = F(P, Q); orig = fs['sse']
alts = []
for k, c in [('condcond', 'Certa: p ↔ q ≡ (p → q) ∧ (q → p): vale nos dois sentidos.'),
             ('cond', 'Só um dos sentidos; o "somente se" exige também a volta.'),
             ('peq', 'Exige as duas verdadeiras; o bicondicional também é verdadeiro com as duas falsas.'),
             ('poq', 'Basta uma verdadeira; o bicondicional exige que as duas tenham o mesmo valor.'),
             ('ncondq', 'Não equivale: com as duas falsas o bicondicional é verdadeiro e esta é falsa.')]:
    ok = mesma(fs[k][1], orig[1]); assert ok == (k == 'condcond'), k
    alts.append((cap(fs[k][0]) + '.', ok, c))
questao(f'A proposição "{cap(orig[0])}" é logicamente equivalente a:', alts, T_EQV,
        'p ↔ q ≡ (p → q) ∧ (q → p): é verdadeira quando as duas partes têm o mesmo valor.')

# ---------- monta: letras equilibradas, ordem embaralhada ----------
assert len(qs) == 20, len(qs)
ordem = list(range(20)); rng.shuffle(ordem)
letras = list('ABCDE' * 4); rng.shuffle(letras)
saida = []
for n, i in enumerate(ordem):
    x = qs[i]; gab = letras[n]
    certa = [a for a in x['alts'] if a[1]][0]; outras = [a for a in x['alts'] if not a[1]]; rng.shuffle(outras)
    pos = 'ABCDE'.index(gab); seq = outras[:pos] + [certa] + outras[pos:]
    saida.append({
        'enunciado': x['enun'], 'alternativas': {L: a[0] for L, a in zip('ABCDE', seq)}, 'gabarito': gab,
        'resolucao': x['resol'], 'comentarios': {L: a[2] for L, a in zip('ABCDE', seq)},
        'topico': x['topico'], 'conceito': CONCEITO[x['topico']], 'explicar': EXPLICAR[x['topico']], 'habilidade': x['hab']})
# sem 3 gabaritos iguais seguidos
g = [s['gabarito'] for s in saida]
assert all(not (g[i] == g[i+1] == g[i+2]) for i in range(len(g) - 2)), g
print(Counter(g), Counter(s['topico'] for s in saida))
json.dump({'tema': 'Raciocínio Lógico: equivalências e negações (treino 2)', 'materia': 'Matemática e Raciocínio Lógico', 'banca': 'FCC',
           'questoes': saida,
           'fontes': ['Lógica conferida em Python: cada alternativa pela tabela-verdade (só a certa coincide com a equivalência ou a negação pedida); '
                      'quantificadores por força bruta em todos os pares de subconjuntos de um universo de 3 elementos']},
          open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
