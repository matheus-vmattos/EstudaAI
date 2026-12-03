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

