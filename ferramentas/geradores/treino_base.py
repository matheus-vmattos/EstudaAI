"""Treino da base de matemática: 7 partes x 40 questões, geradas e conferidas.
Cada resposta é calculada aqui com Fraction (sem arredondamento); as erradas
vêm de erros típicos; alternativas numéricas em ordem crescente; a letra certa
gira entre A e E (8 de cada por parte); nenhuma questão se repete."""
from caminhos import CONTEUDO
import json, random
from fractions import Fraction as F
from math import gcd

R = CONTEUDO + ''
N_POR_PARTE = 40
LETRAS = 'ABCDE'

# ---------- formatação brasileira ----------
def mil(n):
    return f'{int(n):,}'.replace(',', '.')

def dec(x):
    x = F(x)
    if x.denominator == 1:
        return mil(x)
    d = x.denominator
    while d % 2 == 0: d //= 2
    while d % 5 == 0: d //= 5
    assert d == 1, f'não é decimal finito: {x}'
    s = f'{float(x):.6f}'.rstrip('0').rstrip('.')
    inteiro, _, frac = s.partition('.')
    return mil(int(inteiro)) + (',' + frac if frac else '')

def fr(x):
    x = F(x)
    return str(x.numerator) if x.denominator == 1 else f'{x.numerator}/{x.denominator}'

def reais(x):
    x = F(x)
    assert (x * 100).denominator == 1, x
    inteiro = int(x); cent = int((x - inteiro) * 100)
    return f'R$ {mil(inteiro)},{cent:02d}'

def num_txt(x):
    try:
        return dec(x)
    except AssertionError:
        return '≈ ' + f'{float(x):.1f}'.replace('.', ',')

def pct(x):
    return dec(x) + '%'

def dstr(s):  # '2,5' -> Fraction
    return F(s.replace(',', '.'))

# ---------- alternativas ----------
def alternativas(certa, erradas, alvo, fmt, passo):
    certa = F(certa)
    def ok(v):
        try:
            return v > 0 and fmt(v) != fmt(certa)
        except AssertionError:
            return False
    pool = sorted({F(e) for e in erradas if ok(F(e))})
    abaixo = [e for e in pool if e < certa]
    acima = [e for e in pool if e > certa]
    k = LETRAS.index(alvo)
    i = 1
    while len(abaixo) < k and certa - passo * i > 0:
        v = certa - passo * i
        if ok(v) and v not in abaixo: abaixo.append(v)
        i += 1
    k = min(k, len(abaixo))
    i = 1
    while len(acima) < 4 - k:
        v = certa + passo * i
        if ok(v) and v not in acima: acima.append(v)
        i += 1
    esc = sorted(abaixo, key=lambda v: certa - v)[:k] + sorted(acima, key=lambda v: v - certa)[:4 - k]
    vals = sorted(esc + [certa])
    textos = [fmt(v) for v in vals]
    if len(set(textos)) != 5:
        return None
    return dict(zip(LETRAS, [t + '.' for t in textos])), LETRAS[vals.index(certa)]

class Parte:
    def __init__(self, seed, tema):
        self.rng = random.Random(seed)
        self.tema = tema
        letras = list(LETRAS) * (N_POR_PARTE // 5)
        self.rng.shuffle(letras)
        self.alvos = letras
        self.qs = []
        self.vistos = set()

    def cheia(self):
        return len(self.qs) >= N_POR_PARTE

    def num(self, topico, enunciado, certa, erradas, fmt, resolucao, conceito, passo, habilidade='calcular'):
        if self.cheia() or enunciado in self.vistos:
            return
        alvo = self.alvos[len(self.qs)]
        r = alternativas(certa, erradas, alvo, fmt, F(passo))
        if r is None:
            return
        alts, gab = r
        self.vistos.add(enunciado)
        self.qs.append({'enunciado': enunciado, 'alternativas': alts, 'gabarito': gab, 'resolucao': resolucao,
                        'topico': topico, 'conceito': conceito, 'habilidade': habilidade})

    def txt(self, topico, enunciado, certa, erradas, resolucao, conceito, habilidade='interpretar'):
        if self.cheia() or enunciado in self.vistos:
            return
        alvo = self.alvos[len(self.qs)]
        unicas = []
        for e in erradas:
            if e != certa and e not in unicas: unicas.append(e)
        if len(unicas) < 4:
            return  # distratores coincidiram: sorteia outra
        erradas = unicas[:4]
        k = LETRAS.index(alvo)
        v = erradas[:k] + [certa] + erradas[k:]
        assert len(set(v)) == 5
        self.vistos.add(enunciado)
        self.qs.append({'enunciado': enunciado, 'alternativas': dict(zip(LETRAS, v)), 'gabarito': alvo, 'resolucao': resolucao,
                        'topico': topico, 'conceito': conceito, 'habilidade': habilidade})

    def encher(self, modelos):
        tentativas = 0
        while not self.cheia():
            tentativas += 1
            assert tentativas < 5000, f'{self.tema}: modelos insuficientes ({len(self.qs)})'
            self.rng.choice(modelos)(self)
        return self.tema, self.qs

# ================= PARTE 1: multiplicação e divisão (inteiros) =================
T_INT = 'Inteiros e racionais'; T_EXP = 'Expressões numéricas'
def m_mult2x2(p):
    a, b = p.rng.randint(12, 99), p.rng.randint(12, 99)
    c = a * b
    p.num(T_INT, f'O produto {a} × {b} é igual a', c, [c - 100, c + 100, c - 10, c + 10, a * (b // 10) + a * (b % 10)], mil,
          f'{a} × {b} = {a} × {b // 10 * 10} + {a} × {b % 10} = {mil(a * (b // 10 * 10))} + {mil(a * (b % 10))} = {mil(c)}.',
          'Multiplicar por dois algarismos: dezenas e unidades separadas, depois some.', 10)
def m_mult3x1(p):
    a = p.rng.choice([p.rng.randint(101, 999), p.rng.choice([105, 208, 307, 405, 506, 609, 1203, 2047, 3008])])
    b = p.rng.randint(3, 9); c = a * b
    sem0 = int(str(a).replace('0', '')) * b
    p.num(T_INT, f'O resultado de {mil(a)} × {b} é', c, [sem0, c - 10 * b, c + 10 * b, c + 100], mil,
          f'{mil(a)} × {b} = {mil(c)}. Multiplique cada algarismo, inclusive o zero, e leve o "vai um" para a casa seguinte.',
          'Zero no meio do número ocupa a casa: não pule.', 10)
def m_div_exata(p):
    q, d = p.rng.randint(12, 250), p.rng.randint(3, 25); n = q * d
    p.num(T_INT, f'O quociente da divisão {mil(n)} ÷ {d} é', q, [q - 10, q + 10, q * 10, q - 1, q + 1], mil,
          f'{mil(n)} ÷ {d} = {mil(q)}. Confira multiplicando: {mil(q)} × {d} = {mil(n)}.',
          'Divisão: confira multiplicando o quociente pelo divisor.', 1)
def m_div_zero(p):
    q = p.rng.choice([105, 108, 203, 207, 304, 406, 509, 702, 1004, 2005]); d = p.rng.randint(3, 15); n = q * d
    sem0 = int(str(q).replace('0', ''))
    p.num(T_INT, f'O resultado de {mil(n)} ÷ {d} é', q, [sem0, q * 10, q - 1, q + 10, q + 1], mil,
          f'{mil(n)} ÷ {d} = {mil(q)}. Quando o divisor não "cabe", escreva 0 no quociente antes de descer o próximo algarismo. Conferindo: {mil(q)} × {d} = {mil(n)}.',
          'Zero no quociente: não cabe, escreve 0 e desce o próximo.', 1)
def m_resto(p):
    d = p.rng.randint(3, 12); q = p.rng.randint(10, 150); r = p.rng.randint(1, d - 1); n = q * d + r
    p.num(T_INT, f'O resto da divisão de {mil(n)} por {d} é', r, [r + 1, r - 1, d - r, r + 2, d], mil,
          f'{mil(n)} = {d} × {q} + {r}. Resto {r}, sempre menor que o divisor ({d}).',
          'Dividendo = divisor × quociente + resto (resto < divisor).', 1)
CTX_MULT = [('Um caixa recebeu {a} maços com {b} cédulas cada um. O total de cédulas é', 'cédulas'),
            ('Uma agência tem {a} caixas de arquivo com {b} pastas em cada. O total de pastas é', 'pastas'),
            ('Um auditório tem {a} fileiras com {b} cadeiras. O total de cadeiras é', 'cadeiras')]
def m_prob_mult(p):
    e, un = p.rng.choice(CTX_MULT); a, b = p.rng.randint(12, 48), p.rng.randint(15, 60); c = a * b
    p.num(T_EXP, e.format(a=a, b=b), c, [a + b, c - b, c + a, c + 100], mil,
          f'Grupos iguais: {a} × {b} = {mil(c)} {un}.', 'Grupos iguais: quantidade de grupos × tamanho de cada grupo.', 10)
def m_prob_parcelas(p):
    n, v = p.rng.randint(6, 24), p.rng.choice(range(45, 400, 5)); c = n * v
    p.num(T_EXP, f'Um cliente pagou {n} parcelas de {reais(v)}. O total pago foi', c, [c - v, c + v, n + v, c + 100], reais,
          f'{n} × {mil(v)} = {mil(c)}.', 'Parcelas iguais: número de parcelas × valor de cada uma.', 50)
def m_prob_div(p):
    d = p.rng.randint(3, 15); q = p.rng.choice(range(20, 400, 5)); n = q * d
    p.num(T_EXP, f'{mil(n)} folhetos foram divididos igualmente entre {d} atendentes. Cada um recebeu', q, [q - 10, q + 10, q * 10, n - d], mil,
          f'Repartir igualmente é dividir: {mil(n)} ÷ {d} = {mil(q)}.', 'Repartir em partes iguais: divisão.', 5)
def m_expr(p):
    a, b, d = p.rng.randint(3, 12), p.rng.randint(3, 12), p.rng.randint(2, 9); c = d * p.rng.randint(2, 12)
    certo = a * b + c // d
    p.num(T_EXP, f'O valor da expressão {a} × {b} + {c} ÷ {d} é', certo, [(a * b + c) // d if (a * b + c) % d == 0 else certo + 5, a * (b + c // d), a * b + c, certo + 1], mil,
          f'Primeiro multiplicação e divisão: {a} × {b} = {a * b} e {c} ÷ {d} = {c // d}. Depois a soma: {a * b} + {c // d} = {certo}.',
          'Ordem: multiplicação e divisão antes de soma e subtração.', 1)
def m_expr2(p):
    a, b, c = p.rng.randint(2, 9), p.rng.randint(2, 9), p.rng.randint(2, 9); certo = (a + b) * c
    p.num(T_EXP, f'O valor de ({a} + {b}) × {c} é', certo, [a + b * c, a * c + b, certo + c, certo - c], mil,
          f'Parênteses primeiro: {a} + {b} = {a + b}; × {c} = {certo}.', 'Parênteses antes de tudo.', 1)

# ================= PARTE 2: decimais =================
DEC1 = ['0,2', '0,3', '0,4', '0,5', '0,6', '0,8', '1,2', '1,5', '2,5', '3,5', '0,25', '0,75', '0,05', '0,04', '1,25']
def m_dec_mult(p):
    a, b = p.rng.choice(DEC1), p.rng.choice(DEC1 + ['12', '24', '40', '48', '8'])
    c = dstr(a) * dstr(b)
    if (c * 10000).denominator != 1: return
    p.num(T_INT, f'O produto {a} × {b} é', c, [c * 10, c / 10, c * 100, c + 1], dec,
          f'Multiplique sem vírgula e conte as casas decimais dos fatores: {a} × {b} = {dec(c)}.',
          'Multiplicação de decimais: casas do resultado = soma das casas dos fatores.', F(1, 10) if c < 1 else 1)
def m_dec_div(p):
    q = p.rng.randint(2, 60); dv = p.rng.choice(['0,2', '0,25', '0,4', '0,5', '0,05', '0,12', '1,2', '1,5', '2,5', '0,03', '0,8'])
    n = q * dstr(dv)
    p.num(T_INT, f'O quociente {dec(n)} ÷ {dv} é', q, [F(q, 10), q * 10, F(q, 100), q + 1, q - 1], dec,
          f'Tire a vírgula do divisor multiplicando os dois termos por 10 ou 100: {dec(n)} ÷ {dv} = {q}. Confira: {q} × {dv} = {dec(n)}.',
          'Dividir por decimal: multiplique os dois por 10, 100… até o divisor ficar inteiro.', 1)
def m_dec_div_int(p):
    q = dstr(p.rng.choice(['2,4', '3,15', '1,8', '0,45', '12,5', '4,75', '0,6'])); d = p.rng.randint(2, 9); n = q * d
    p.num(T_INT, f'O resultado de {dec(n)} ÷ {d} é', q, [q * 10, q / 10, q + 1, q - F(1, 10) if q > 1 else q + 2], dec,
          f'{dec(n)} ÷ {d} = {dec(q)}: a vírgula do quociente fica embaixo da vírgula do dividendo.', 'Decimal ÷ inteiro: a vírgula sobe para o quociente.', F(1, 10))
def m_dec_soma(p):
    a, b = dstr(p.rng.choice(['12,5', '3,75', '0,8', '10,05', '7,3', '2,45', '15,6'])), dstr(p.rng.choice(['3,75', '0,25', '1,8', '4,05', '0,9', '6,35']))
    if p.rng.random() < 0.5:
        c = a + b; e = f'O valor de {dec(a)} + {dec(b)} é'; res = f'Alinhe vírgula com vírgula: {dec(a)} + {dec(b)} = {dec(c)}.'
    else:
        a, b = max(a, b), min(a, b); c = a - b; e = f'O valor de {dec(a)} − {dec(b)} é'; res = f'Alinhe vírgula com vírgula (complete com zeros): {dec(a)} − {dec(b)} = {dec(c)}.'
    if c <= 0: return
    p.num(T_INT, e, c, [c * 10, c / 10, c + 1, c - F(1, 10)], dec, res, 'Soma e subtração de decimais: vírgula embaixo de vírgula.', F(1, 10))
def m_dec_preco(p):
    preco = dstr(p.rng.choice(['2,35', '4,80', '6,40', '1,25', '3,60', '12,50', '0,75'])); qt = p.rng.randint(4, 40); c = preco * qt
    p.num(T_EXP, f'Uma tarifa de {reais(preco)} é cobrada em cada uma de {qt} operações. O total cobrado é', c, [c * 10, c / 10, c + preco, c - preco], reais,
          f'{dec(preco)} × {qt} = {dec(c)}.', 'Valor unitário × quantidade.', 10)
def m_dec_quantos(p):
    preco = dstr(p.rng.choice(['6,40', '2,50', '1,60', '0,80', '3,20', '1,25'])); q = p.rng.randint(5, 80); total = preco * q
    p.num(T_EXP, f'Com {reais(total)} compram-se quantas unidades de um item que custa {reais(preco)} cada?', q, [F(q, 10), q * 10, q + 1, q - 1], mil,
          f'{dec(total)} ÷ {dec(preco)} = {q} (multiplique os dois por 100 e divida).', '"Quantas cabem" é divisão.', 1)

# ================= PARTE 3: frações I =================
T_FR = 'Frações'
IRRED = [F(a, b) for b in range(2, 13) for a in range(1, b) if gcd(a, b) == 1]
def m_simplificar(p):
    c = p.rng.choice(IRRED); k = p.rng.randint(2, 9); n, d = c.numerator * k, c.denominator * k
    p.num(T_FR, f'A fração {n}/{d}, na forma irredutível, é', c, [F(n + 1, d), c + F(1, c.denominator), F(c.numerator, c.denominator + 1), F(c.numerator + 1, c.denominator + 1)], fr,
          f'Divida em cima e embaixo por {k}: {n}/{d} = {fr(c)}.', 'Simplificar: divida numerador e denominador pelo mesmo número.', F(1, 12))
def m_fracao_de(p):
    f_ = p.rng.choice([x for x in IRRED if x.denominator <= 10]); y = f_.denominator * p.rng.randint(3, 60); c = f_ * y
    p.num(T_FR, f'{fr(f_)} de {mil(y)} é', c, [F(y, f_.numerator), F(y, f_.denominator), c + F(y, f_.denominator), F(y) * f_.denominator / f_.numerator], dec,
          f'"De" é vezes: {mil(y)} ÷ {f_.denominator} = {dec(F(y, f_.denominator))}; × {f_.numerator} = {dec(c)}.',
          'Fração de uma quantidade: divida pelo denominador, multiplique pelo numerador.', 1)
def m_que_fracao(p):
    c = p.rng.choice([x for x in IRRED if x.denominator <= 10]); k = p.rng.randint(3, 15); parte, todo = c.numerator * k, c.denominator * k
    p.num(T_FR, f'{parte} representa que fração de {todo}?', c, [F(todo, parte), F(parte, todo + parte), c + F(1, c.denominator), F(c.numerator, c.denominator + 1)], fr,
          f'Parte ÷ todo: {parte}/{todo} = {fr(c)}.', 'Que fração A é de B: A/B simplificada.', F(1, 12))
def m_equivalente(p):
    c = p.rng.choice(IRRED + [F(7, 4), F(5, 3), F(9, 5)]); k = p.rng.randint(2, 7); a, b = c.numerator, c.denominator
    p.txt(T_FR, f'Uma fração equivalente a {fr(c)} é', f'{a * k}/{b * k}.',
          [f'{a + k}/{b + k}.', f'{a * k}/{b * (k + 1)}.', f'{a * (k + 1)}/{b * k}.', f'{a + 1}/{b + 1}.'],
          f'Multiplicar em cima e embaixo pelo mesmo número ({k}) não muda o valor: {fr(c)} = {a * k}/{b * k}. Somar o mesmo número em cima e embaixo muda.',
          'Equivalentes: multiplique ou divida numerador e denominador pelo mesmo número.', 'calcular')
def m_misto(p):
    i, c = p.rng.randint(1, 6), p.rng.choice([x for x in IRRED if x.denominator <= 9]); m = i + c
    p.txt(T_FR, f'O número misto {i} {c.numerator}/{c.denominator} na forma de fração é', f'{m.numerator}/{m.denominator}.',
          [f'{i + c.numerator}/{c.denominator}.', f'{i * c.numerator}/{c.denominator}.', f'{m.numerator + 1}/{m.denominator}.', f'{i * c.denominator}/{c.denominator}.'],
          f'{i} inteiros = {i * c.denominator}/{c.denominator}; + {c.numerator}/{c.denominator} = {m.numerator}/{m.denominator}.',
          'Misto → fração: inteiro × denominador + numerador.', 'calcular')
def m_comparar(p):
    xs = p.rng.sample([x for x in IRRED if x.denominator <= 10 and x > F(1, 5)], 5)
    if len({x for x in xs}) < 5: return
    maior = max(xs)
    p.txt(T_FR, f'Entre as frações {", ".join(fr(x) for x in sorted(xs, key=lambda x: (x.denominator, x.numerator)))}, a maior é', f'{fr(maior)}.',
          [f'{fr(x)}.' for x in xs if x != maior],
          'Para comparar, escreva todas com o mesmo denominador (ou como decimal): ' + '; '.join(f'{fr(x)} = {dec(x) if (x.denominator in (2, 4, 5, 8, 10)) else "≈ " + f"{float(x):.2f}".replace(".", ",")}' for x in sorted(xs)) + f'. A maior é {fr(maior)}.',
          'Comparar frações: mesmo denominador ou decimal.', 'interpretar')

# ================= PARTE 4: frações II =================
def m_fr_soma(p):
    x, y = p.rng.sample([v for v in IRRED if v.denominator <= 10], 2); c = x + y
    errada = F(x.numerator + y.numerator, x.denominator + y.denominator)
    p.num(T_FR, f'O valor de {fr(x)} + {fr(y)} é', c, [errada, F(x.numerator + y.numerator, x.denominator * y.denominator), c + F(1, c.denominator), c - F(1, c.denominator)], fr,
          f'MMC dos denominadores e soma dos numeradores: {fr(x)} + {fr(y)} = {fr(c)}. Somar em cima e embaixo daria {fr(errada)}, errado.',
          'Somar frações: denominadores iguais primeiro (MMC).', F(1, 12))
def m_fr_sub(p):
    x, y = p.rng.sample([v for v in IRRED if v.denominator <= 10], 2)
    if x == y: return
    x, y = max(x, y), min(x, y); c = x - y
    p.num(T_FR, f'O valor de {fr(x)} − {fr(y)} é', c, [x + y, c + F(1, c.denominator), F(abs(x.numerator - y.numerator) or 1, x.denominator), c * 2], fr,
          f'MMC e subtraia os numeradores: {fr(x)} − {fr(y)} = {fr(c)}.', 'Subtrair frações: como na soma, denominadores iguais primeiro.', F(1, 12))
def m_fr_mult(p):
    x, y = p.rng.sample([v for v in IRRED + [F(9, 10), F(15, 16), F(14, 9), F(5, 4)] if v.denominator <= 16], 2); c = x * y
    p.num(T_FR, f'O produto {fr(x)} × {fr(y)} é', c, [x / y, x + y, c * 2, F(x.numerator * y.numerator, x.denominator + y.denominator)], fr,
          f'Em cima com em cima, embaixo com embaixo, e simplifique: {fr(x)} × {fr(y)} = {fr(c)}.', 'Multiplicar frações: numerador × numerador, denominador × denominador.', F(1, 12))
def m_fr_div(p):
    x = p.rng.choice([v for v in IRRED if v.denominator <= 10]); y = p.rng.choice([v for v in IRRED if v.denominator <= 10] + [F(2), F(3), F(4)]); c = x / y
    p.num(T_FR, f'O quociente {fr(x)} ÷ {fr(y)} é', c, [x * y, 1 / c, c / 2, c + 1], fr,
          f'Mantém a primeira e multiplica pelo inverso da segunda: {fr(x)} × {fr(1 / y)} = {fr(c)}.', 'Dividir frações: multiplicar pelo inverso da segunda.', F(1, 12))
def m_fr_sobra(p):
    x, y = p.rng.sample([F(1, 2), F(1, 3), F(1, 4), F(1, 5), F(1, 6), F(2, 5), F(1, 8), F(3, 10)], 2)
    if x + y >= 1: return
    c = 1 - x - y
    p.num(T_FR, f'João gastou {fr(x)} do salário com aluguel e {fr(y)} com alimentação. Que fração do salário sobrou?', c,
          [x + y, F(1, x.denominator + y.denominator), 1 - F(x.numerator + y.numerator, x.denominator + y.denominator), c + F(1, c.denominator)], fr,
          f'Gastou {fr(x)} + {fr(y)} = {fr(x + y)}. Sobrou 1 − {fr(x + y)} = {fr(c)}.', 'Sobra = 1 inteiro menos a soma das partes gastas.', F(1, 12))
def m_fr_de_fr(p):
    x, y = p.rng.sample([F(1, 2), F(2, 3), F(3, 4), F(3, 5), F(2, 5), F(1, 3), F(4, 5)], 2); c = x * y
    p.num(T_FR, f'Dos clientes de uma agência, {fr(x)} têm conta-corrente e, desses, {fr(y)} têm cartão. Que fração do total tem conta-corrente e cartão?', c,
          [x + y, x - y if x > y else y - x, F(x.numerator + y.numerator, x.denominator + y.denominator), c * 2], fr,
          f'"Desses" é fração de fração: {fr(y)} × {fr(x)} = {fr(c)}.', 'Fração de fração: multiplique.', F(1, 12))
def m_fr_cabe(p):
    f_ = p.rng.choice([F(1, 2), F(1, 4), F(3, 4), F(2, 3), F(1, 3), F(1, 5), F(2, 5)]); q = p.rng.randint(4, 40); total = f_ * q
    if total.denominator != 1: return
    p.num(T_FR, f'Quantas garrafas de {fr(f_)} de litro são necessárias para guardar {total} litros?', q, [total * f_, total, q * 2, q - 1], mil,
          f'{total} ÷ {fr(f_)} = {total} × {fr(1 / f_)} = {q} garrafas.', '"Quantas cabem" é divisão; dividir por fração é multiplicar pelo inverso.', 1)

# ================= PARTE 5: fração, decimal e porcentagem =================
T_PCT = 'Porcentagem, acréscimos e descontos'
def m_fr_para_pct(p):
    f_ = p.rng.choice([F(1, 4), F(3, 4), F(1, 5), F(2, 5), F(3, 8), F(7, 20), F(4, 25), F(9, 50), F(1, 8), F(7, 10), F(11, 20)]); c = f_ * 100
    p.num(T_PCT, f'A fração {fr(f_)} corresponde a', c, [F(f_.numerator * 10), c / 10, c + 5, F(f_.denominator) / f_.numerator], pct,
          f'{fr(f_)} = {dec(f_)} = {pct(c)} (divida e multiplique por 100).', 'Fração → porcentagem: divida e multiplique por 100.', 5)
def m_pct_de(p):
    pp = p.rng.choice([F(5), F(10), F(12), F(15), F(20), F(25), F(35), F(5, 2), F(15, 2), F(40)]); v = p.rng.choice(range(80, 3001, 20)); c = pp / 100 * v
    if (c * 100).denominator != 1: return
    p.num(T_PCT, f'{pct(pp)} de {mil(v)} é', c, [c * 10, c / 10, c + pp, F(v) - c], dec,
          f'{pct(pp)} = {dec(pp / 100)}; {dec(pp / 100)} × {mil(v)} = {dec(c)}.', 'p% de um valor = valor × p ÷ 100.', 5)
def m_quantos_pct(p):
    c = p.rng.choice([F(5), F(10), F(12), F(15), F(20), F(25), F(30), F(40), F(45), F(60), F(75)]); b = p.rng.choice(range(20, 801, 20)); a = c / 100 * b
    if a.denominator != 1: return
    p.num(T_PCT, f'{a} representa quantos por cento de {b}?', c, [a, c * 2, c / 2, F(b) / a * 10], pct,
          f'{a} ÷ {b} = {dec(a / b)} = {pct(c)}.', 'Que porcentagem A é de B: A ÷ B × 100.', 5)
def m_desconto(p):
    preco = p.rng.choice(range(50, 2001, 50)); pp = p.rng.choice([5, 10, 15, 20, 25, 30, 40]); c = F(preco) * (1 - F(pp, 100))
    p.num(T_PCT, f'Um produto de {reais(preco)} teve desconto de {pp}%. O novo preço é', c, [F(preco) * F(pp, 100), F(preco) - pp, F(preco) * (1 + F(pp, 100)), c - 10], reais,
          f'Desconto de {pp}%: × {dec(1 - F(pp, 100))}. {reais(preco)} × {dec(1 - F(pp, 100))} = {reais(c)}.', 'Desconto de p%: multiplique por 1 − p/100.', 10)
def m_aumento(p):
    preco = p.rng.choice(range(50, 2001, 50)); pp = p.rng.choice([5, 10, 12, 15, 20, 25, 30]); c = F(preco) * (1 + F(pp, 100))
    if (c * 100).denominator != 1: return
    p.num(T_PCT, f'Uma tarifa de {reais(preco)} teve reajuste de {pp}%. O novo valor é', c, [F(preco) * F(pp, 100), F(preco) + pp, F(preco) * (1 - F(pp, 100)), c + 10], reais,
          f'Aumento de {pp}%: × {dec(1 + F(pp, 100))}. {reais(preco)} × {dec(1 + F(pp, 100))} = {reais(c)}.', 'Aumento de p%: multiplique por 1 + p/100.', 10)
def m_variacao(p):
    antigo = p.rng.choice(range(40, 501, 20)); pp = p.rng.choice([5, 10, 15, 20, 25, 30, 40, 50]); sobe = p.rng.random() < 0.6
    novo = F(antigo) * (1 + F(pp, 100)) if sobe else F(antigo) * (1 - F(pp, 100))
    if novo.denominator != 1: return
    c = F(pp)
    p.num(T_PCT, f'Um valor passou de {mil(antigo)} para {mil(novo)}. A variação percentual foi de', c, [abs(novo - antigo) / novo * 100, abs(novo - antigo), c * 2, c + 5], pct,
          f'Diferença ÷ valor ANTIGO: {mil(abs(novo - antigo))} ÷ {mil(antigo)} = {pct(c)} ({"aumento" if sobe else "redução"}). Dividir pelo novo é o erro comum.',
          'Variação percentual = (novo − antigo) ÷ antigo.', 5)
def m_sucessivos(p):
    a, b = p.rng.choice([(10, 10), (20, 20), (10, 20), (20, 10), (50, 50), (25, 20)])
    tipo = p.rng.choice(['sobe-desce', 'sobe-sobe'])
    if tipo == 'sobe-desce':
        f_ = (1 + F(a, 100)) * (1 - F(b, 100)); e = f'Um preço subiu {a}% e depois caiu {b}%. O preço final corresponde a quantos por cento do inicial?'
    else:
        f_ = (1 + F(a, 100)) * (1 + F(b, 100)); e = f'Um preço subiu {a}% e depois mais {b}%. O preço final corresponde a quantos por cento do inicial?'
    c = f_ * 100
    soma = 100 + a - b if tipo == 'sobe-desce' else 100 + a + b
    p.num(T_PCT, e, c, [F(soma), F(100), c + 1, c - 1], pct,
          f'Fatores sucessivos se multiplicam: {dec(1 + F(a, 100))} × {dec((1 - F(b, 100)) if tipo == "sobe-desce" else (1 + F(b, 100)))} = {dec(f_)} → {pct(c)}. Somar os percentuais daria {soma}%, errado.',
          'Percentuais sucessivos: multiplique os fatores, não some.', 1)

# ================= PARTE 6: divisão avançada e problemas =================
T_DIV = 'Divisão em partes proporcionais'; T_MD = 'Múltiplos e divisores'
def m_prop2(p):
    a, b = p.rng.choice([(1, 2), (2, 3), (3, 5), (1, 4), (2, 5), (3, 4), (1, 3), (4, 5)]); total = (a + b) * p.rng.randint(20, 600)
    parte = F(total, a + b); c = parte * b
    p.num(T_DIV, f'R$ {mil(total)},00 serão divididos entre A e B na razão {a} : {b}. B receberá', c, [F(total, b), F(total, a), F(total, 2), parte * a], reais,
          f'{a} + {b} = {a + b} partes; cada parte = {mil(total)} ÷ {a + b} = {dec(parte)}; B = {b} × {dec(parte)} = {dec(c)}.',
          'Divisão proporcional: some as partes, ache o valor de uma e multiplique.', 50)
def m_prop3(p):
    ps = p.rng.choice([(1, 2, 3), (2, 3, 4), (1, 3, 4), (2, 3, 5), (3, 4, 5)]); total = sum(ps) * p.rng.randint(50, 400); parte = F(total, sum(ps))
    alvo_i = p.rng.randint(0, 2); c = parte * ps[alvo_i]; nome = ['a menor', 'a do meio', 'a maior'][alvo_i]
    p.num(T_DIV, f'Um prêmio de R$ {mil(total)},00 será dividido em partes diretamente proporcionais a {ps[0]}, {ps[1]} e {ps[2]}. Qual é {nome} parte?', c,
          [F(total, 3), F(total, ps[alvo_i]), parte * (ps[alvo_i] + 1), parte], reais,
          f'{" + ".join(map(str, ps))} = {sum(ps)} partes; cada parte = {mil(total)} ÷ {sum(ps)} = {dec(parte)}; {nome}: {ps[alvo_i]} × {dec(parte)} = {dec(c)}.',
          'Diretamente proporcional: some as partes e multiplique.', 50)
def m_pacotes(p):
    pac = p.rng.choice(['0,25', '0,5', '0,2', '0,125', '0,4', '0,75']); q = p.rng.randint(8, 120); kg = q * dstr(pac)
    if kg.denominator != 1 and (kg * 10).denominator != 1: return
    p.num(T_EXP, f'Quantos pacotes de {pac} kg podem ser feitos com {dec(kg)} kg de café?', q, [F(q, 10), q * 10, q - 1, q + 1], mil,
          f'{dec(kg)} ÷ {pac} = {q} pacotes (multiplique os dois por 10, 100 ou 1.000 para tirar a vírgula).', '"Quantos cabem" é divisão.', 1)
def m_onibus(p):
    pessoas = p.rng.randint(90, 600); lug = p.rng.choice([40, 42, 44, 45, 46, 50]); q, r = divmod(pessoas, lug)
    if r == 0: return
    c = q + 1
    p.num(T_EXP, f'Uma empresa vai levar {pessoas} pessoas em ônibus de {lug} lugares. O menor número de ônibus necessário é', c, [q, c + 1, q - 1, c + 2], mil,
          f'{pessoas} ÷ {lug} = {q} e sobram {r} pessoas: elas precisam de mais um ônibus. Total: {c}.',
          'Quando sobra resto e ninguém pode ficar de fora, arredonde para cima.', 1, 'interpretar')
def m_mdc(p):
    g = p.rng.choice([6, 8, 9, 12, 15, 18]); a, b = g * p.rng.choice([2, 3, 4, 5, 7]), g * p.rng.choice([3, 5, 7, 8])
    if a == b or gcd(a, b) != g: return
    p.num(T_MD, f'Duas fitas de {a} cm e {b} cm serão cortadas em pedaços iguais, do maior tamanho possível, sem sobras. Cada pedaço medirá quantos centímetros?', g,
          [g // 2, g // 3 if g % 3 == 0 else g + 3, g * 2, a * b // g // 10], mil,
          f'O maior tamanho que divide os dois é o MDC({a}, {b}) = {g} cm.', 'Pedaços iguais do maior tamanho possível: MDC.', 1)
def m_mmc(p):
    a, b = p.rng.choice([(12, 18), (15, 20), (8, 12), (10, 15), (6, 9), (14, 21), (16, 24), (20, 30)]); c = a * b // gcd(a, b)
    p.num(T_MD, f'Dois ônibus saem juntos de um terminal; um volta a cada {a} minutos e o outro a cada {b}. Eles saem juntos de novo depois de quantos minutos?', c, [a + b, a * b, c // 2, c + a], mil,
          f'Voltar a coincidir é múltiplo comum: MMC({a}, {b}) = {c} minutos.', 'Coincidir de novo: MMC.', 6)
def m_media(p):
    n = p.rng.randint(4, 6); notas = [p.rng.randint(4, 10) for _ in range(n)]; c = F(sum(notas), n)
    if (c * 100).denominator != 1: return
    p.num('Média, moda e mediana', f'A média das notas {", ".join(map(str, notas))} é', c, [F(sum(notas)), c + 1, c - 1, F(sum(notas), n + 1)], dec,
          f'Soma: {sum(notas)}; ÷ {n} notas = {dec(c)}.', 'Média: some tudo e divida pela quantidade.', F(1, 2))

# ================= PARTE 7: regra de três =================
T_R3 = 'Regra de três'
def m_r3_direta(p):
    ctx = p.rng.choice([
        ('Se {a} cadernos custam {va}, {b} cadernos iguais custam', 'reais'),
        ('Uma impressora imprime {va} páginas em {a} minutos. Em {b} minutos, no mesmo ritmo, imprime quantas páginas?', 'mil'),
        ('Um carro percorre {va} km com {a} litros. Com {b} litros, percorre quantos quilômetros?', 'mil'),
        ('Em {a} dias, um caixa atende {va} clientes. No mesmo ritmo, em {b} dias atende quantos clientes?', 'mil'),
    ])
    a, b = p.rng.randint(2, 12), p.rng.randint(2, 20)
    if a == b: return
    unit = p.rng.randint(3, 60); va = unit * a; c = F(unit * b)
    fmt = reais if ctx[1] == 'reais' else mil
    vtxt = reais(va) if ctx[1] == 'reais' else mil(va)
    p.num(T_R3, ctx[0].format(a=a, b=b, va=vtxt), c, [F(va * a, b), F(va), c + unit, c - unit], fmt,
          f'Direta (as duas crescem juntas): valor de 1 = {mil(va)} ÷ {a} = {unit}; × {b} = {mil(c)}.',
          'Regra de três direta: ache o valor de 1 e multiplique.', unit)
def m_r3_inversa(p):
    ctx = p.rng.choice([
        ('{a} operários fazem uma obra em {ta} dias. Com {b} operários, no mesmo ritmo, a obra fica pronta em quantos dias?', 'dias', 'operários'),
        ('Com {a} torneiras iguais, um tanque enche em {ta} horas. Com {b} torneiras, enche em quantas horas?', 'horas', 'torneiras'),
        ('Uma ração dura {ta} dias para {a} animais. Para {b} animais, a mesma ração dura quantos dias?', 'dias', 'animais'),
        ('{a} atendentes atendem uma fila em {ta} minutos. {b} atendentes atendem a mesma fila em quantos minutos?', 'minutos', 'atendentes'),
    ])
    a, b = p.rng.randint(2, 12), p.rng.randint(2, 12)
    if a == b: return
    ta = p.rng.randint(2, 30); prod = a * ta
    if prod % b: return
    c = F(prod, b); direta = F(ta * b, a)
    p.num(T_R3, ctx[0].format(a=a, b=b, ta=ta), c, [direta, c + 1, c - 1, c * 2], dec,
          f'Inversa (mais {ctx[2]}, menos {ctx[1]}; menos {ctx[2]}, mais {ctx[1]}): {a} × {ta} = {prod}; {prod} ÷ {b} = {dec(c)} {ctx[1]}. Fazer como direta daria {num_txt(direta)}, absurdo.',
          'Regra de três inversa: uma sobe, a outra desce; o produto fica constante.', 1)
def m_r3_velocidade(p):
    v1 = p.rng.choice([40, 50, 60, 80, 90, 100]); t1 = p.rng.randint(2, 6); v2 = p.rng.choice([40, 50, 60, 75, 80, 90, 100, 120])
    if v1 == v2 or (v1 * t1) % v2: return
    c = F(v1 * t1, v2)
    p.num(T_R3, f'A {v1} km/h, uma viagem dura {t1} horas. A {v2} km/h, a mesma viagem dura quantas horas?', c, [F(t1 * v2, v1), c + 1, c - F(1, 2), c * 2], dec,
          f'Inversa (mais rápido, menos tempo): distância = {v1} × {t1} = {v1 * t1} km; {v1 * t1} ÷ {v2} = {dec(c)} horas.',
          'Velocidade e tempo (distância fixa) são inversamente proporcionais.', F(1, 2))
TIPOS = [('Número de atendentes e tempo para atender uma fila fixa de clientes.', 'inversamente proporcionais'),
         ('Quantidade de produtos comprados e valor total pago, com preço unitário fixo.', 'diretamente proporcionais'),
         ('Velocidade de um carro e tempo para percorrer uma distância fixa.', 'inversamente proporcionais'),
         ('Horas trabalhadas e valor recebido por quem ganha por hora.', 'diretamente proporcionais'),
         ('Número de impressoras iguais e páginas impressas em uma hora.', 'diretamente proporcionais'),
         ('Número de torneiras iguais abertas e tempo para encher um tanque.', 'inversamente proporcionais'),
         ('Litros de combustível e quilômetros rodados por um carro de consumo constante.', 'diretamente proporcionais'),
         ('Número de pessoas que dividem uma conta fixa e valor pago por cada uma.', 'inversamente proporcionais')]
def m_r3_tipo(p):
    desc, certa = p.rng.choice(TIPOS)
    outras = ['diretamente proporcionais', 'inversamente proporcionais', 'não proporcionais, pois uma não depende da outra', 'proporcionais ao quadrado uma da outra', 'iguais, pois crescem na mesma medida']
    p.txt(T_R3, f'As grandezas a seguir são: {desc}', certa + '.', [o + '.' for o in outras if o != certa],
          f'Pergunte: se uma aumenta, a outra aumenta (direta) ou diminui (inversa)? Aqui: {certa}.', 'Direta: crescem juntas. Inversa: uma cresce, a outra diminui.', 'reconhecer')

PARTES = [
    (101, 'Treino 1: multiplicação e divisão', [m_mult2x2, m_mult3x1, m_div_exata, m_div_zero, m_resto, m_prob_mult, m_prob_parcelas, m_prob_div, m_expr, m_expr2]),
    (202, 'Treino 2: decimais', [m_dec_mult, m_dec_div, m_dec_div_int, m_dec_soma, m_dec_preco, m_dec_quantos]),
    (303, 'Treino 3: frações I', [m_simplificar, m_fracao_de, m_que_fracao, m_equivalente, m_misto, m_comparar]),
    (404, 'Treino 4: frações II', [m_fr_soma, m_fr_sub, m_fr_mult, m_fr_div, m_fr_sobra, m_fr_de_fr, m_fr_cabe]),
    (505, 'Treino 5: fração, decimal e porcentagem', [m_fr_para_pct, m_pct_de, m_quantos_pct, m_desconto, m_aumento, m_variacao, m_sucessivos]),
    (606, 'Treino 6: divisão avançada e problemas', [m_prop2, m_prop3, m_pacotes, m_onibus, m_mdc, m_mmc, m_media]),
    (707, 'Treino 7: regra de três, primeiros passos', [m_r3_direta, m_r3_inversa, m_r3_velocidade, m_r3_tipo]),
]

if __name__ == '__main__':
    itens = []
    for i, (seed, tema, modelos) in enumerate(PARTES, 1):
        tema, qs = Parte(seed, tema).encher(modelos)
        assert len(qs) == N_POR_PARTE
        from collections import Counter
        cont = Counter(q['gabarito'] for q in qs)
        arq = f'banestes-base-treino{i}.json'
        open(R + arq, 'w').write(json.dumps({'tema': tema, 'materia': 'Matemática e Raciocínio Lógico', 'banca': 'FCC', 'questoes': qs,
            'fontes': ['Questões geradas e conferidas em Python (fractions): cada resposta é calculada, as alternativas são únicas, as numéricas em ordem crescente']}, ensure_ascii=False, indent=1) + '\n')
        itens.append({'n': i, 'tema': tema, 'arquivo': arq})
        print(i, tema, dict(sorted(cont.items())), '| tópicos:', dict(Counter(q['topico'] for q in qs)))
    json.dump(itens, open('treino_itens.json', 'w'), ensure_ascii=False)
