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
