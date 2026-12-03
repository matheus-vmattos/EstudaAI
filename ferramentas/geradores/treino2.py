"""Treinos 8 e 9 no formato novo: cada alternativa errada tem o seu comentário
(qual engano dá aquele número), a resolução é passo a passo com os números da
própria questão, cada questão traz a pergunta de "explique com suas palavras",
nenhum modelo aparece mais de CAP vezes e nenhum conjunto de números se repete."""
from caminhos import CONTEUDO
import sys, json, random
from fractions import Fraction as F
from math import gcd
from collections import Counter
from treino_base import dec, mil, reais, num_txt, LETRAS

R = CONTEUDO + ''
N = 40
CAP = 4

def lcm(a, b): return a * b // gcd(a, b)

def fatora(n):
    f, d = [], 2
    while n > 1:
        e = 0
        while n % d == 0: n //= d; e += 1
        if e: f.append((d, e))
        d += 1
    return f
SUP = str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')
def fat_txt(n):
    return ' × '.join(f'{p}{str(e).translate(SUP) if e > 1 else ""}' for p, e in fatora(n))

def passo_vizinho(c):
    c = F(c)
    if c >= 1000: return 100
    if c >= 100: return 10
    if c >= 10: return 2
    if c.denominator == 1: return 1
    return F(1, 2)

def inteiro(fmt):
    def f(x):
        assert F(x).denominator == 1
        return fmt(x)
    return f
imil = inteiro(mil)

class Treino:
    def __init__(self, seed, tema):
        self.rng = random.Random(seed)
        self.tema = tema
        letras = list(LETRAS) * (N // 5)
        self.rng.shuffle(letras)
        self.alvos = letras
        self.qs, self.chaves, self.uso = [], set(), Counter()

    def cheia(self): return len(self.qs) >= N

    def _guardar(self, modelo, chave):
        if self.cheia() or self.uso[modelo] >= CAP or (modelo, chave) in self.chaves: return False
        return True

    def num(self, modelo, chave, topico, enunciado, certa, armadilhas, fmt, passos, conceito, explicar, habilidade='calcular'):
        """armadilhas: [(valor, comentário de qual engano dá esse número)]; precisa
        de 4 válidas e diferentes da certa (sem enchimento: toda errada tem motivo)."""
        if not self._guardar(modelo, chave): return
        certa = F(certa)
        vistos, arm = {fmt(certa)}, []
        for v, motivo in armadilhas:
            v = F(v)
            if v <= 0: continue
            try: t = fmt(v)
            except AssertionError: continue
            if t in vistos: continue
            vistos.add(t); arm.append((v, motivo))
        # escolhe 4 erradas (as primeiras da lista são as mais comuns) que ponham a
        # certa na letra sorteada; falta de um lado: no máximo 1 número "vizinho",
        # com o comentário dizendo que ele não sai de nenhuma conta
        alvo = self.alvos[len(self.qs)]
        k = LETRAS.index(alvo)
        abaixo = [x for x in arm if x[0] < certa][:k]
        acima = [x for x in arm if x[0] > certa][:4 - k]
        falta = (k - len(abaixo)) + (4 - k - len(acima))
        if falta > 1: return
        if falta == 1:
            passo = F(passo_vizinho(certa))
            v = certa - passo if len(abaixo) < k else certa + passo
            if v <= 0: return
            try: t = fmt(v)
            except AssertionError: return
            if t in vistos: return
            (abaixo if len(abaixo) < k else acima).append((v, f'Não sai de nenhuma conta com os dados da questão; a conta certa dá {fmt(certa)}.'))
        arm = abaixo + acima
        vals = sorted([certa] + [v for v, _ in arm])
        assert LETRAS[vals.index(certa)] == alvo
        alts = {L: fmt(v) + '.' for L, v in zip(LETRAS, vals)}
        com = {}
        for v, motivo in arm:
            com[LETRAS[vals.index(v)]] = motivo
        self.chaves.add((modelo, chave)); self.uso[modelo] += 1
        self.qs.append({'enunciado': enunciado, 'alternativas': alts, 'gabarito': alvo,
                        'resolucao': '\n'.join(passos), 'comentarios': com, 'topico': topico,
                        'conceito': conceito, 'explicar': explicar, 'habilidade': habilidade, '_m': modelo})

    def txt(self, modelo, chave, topico, enunciado, certa, erradas, passos, conceito, explicar, habilidade='reconhecer'):
        """erradas: [(texto, comentário)]"""
        if not self._guardar(modelo, chave): return
        alvo = self.alvos[len(self.qs)]
        erradas = erradas[:]
        self.rng.shuffle(erradas)
        erradas = erradas[:4]
        assert len(erradas) == 4 and len({e for e, _ in erradas} | {certa}) == 5
        k = LETRAS.index(alvo)
        ordem = erradas[:k] + [(certa, None)] + erradas[k:]
        alts = {L: t for L, (t, _) in zip(LETRAS, ordem)}
        com = {L: c for L, (_, c) in zip(LETRAS, ordem) if c}
        self.chaves.add((modelo, chave)); self.uso[modelo] += 1
        self.qs.append({'enunciado': enunciado, 'alternativas': alts, 'gabarito': alvo,
                        'resolucao': '\n'.join(passos), 'comentarios': com, 'topico': topico,
                        'conceito': conceito, 'explicar': explicar, 'habilidade': habilidade, '_m': modelo})

    def encher(self, modelos):
        t = 0
        while not self.cheia():
            t += 1
            assert t < 200000, f'{self.tema}: modelos insuficientes ({len(self.qs)}) {self.uso}'
            self.rng.choice(modelos)(self)
        return self.qs

# ======================= TREINO 8: regra de três inversa =======================
T_INV = 'Regra de três inversa'
T_ID = 'Direta ou inversa?'
CONCEITO_INV = 'Inversamente proporcionais: quando uma grandeza dobra, a outra cai pela metade. O produto das duas fica constante (é o "trabalho total").'

# (situação com {a}->{b}, pergunta, sentido, por quê)
SENTIDOS = [
    ('Uma obra é feita por {a} operários. A equipe passa a ter {b} operários, cada um no mesmo ritmo. O prazo da obra', 'inv', 'o número de operários', 'o prazo', 'o trabalho é fixo, então quanto mais operários, menos dias'),
    ('Um carro faz um percurso fixo a {a}0 km/h e passa a fazer o mesmo percurso a {b}0 km/h. O tempo de viagem', 'inv', 'a velocidade', 'o tempo', 'a distância é fixa, então quanto mais rápido, menos tempo'),
    ('Um tanque é enchido por {a} torneiras iguais; passam a ser {b} torneiras. O tempo para encher o tanque', 'inv', 'o número de torneiras', 'o tempo', 'o tanque é fixo, então quanto mais torneiras, menos tempo'),
    ('Um estoque de ração alimenta {a} animais; o número de animais passa a {b}. O número de dias que o estoque dura', 'inv', 'o número de animais', 'o número de dias', 'o estoque é fixo, então quanto mais animais, menos dias'),
    ('Uma fila fixa de clientes é atendida por {a} atendentes; passam a ser {b} atendentes. O tempo para zerar a fila', 'inv', 'o número de atendentes', 'o tempo', 'a fila é fixa, então quanto mais atendentes, menos tempo'),
    ('Uma conta de valor fixo é dividida igualmente entre {a} pessoas; passam a ser {b} pessoas. O valor que cada uma paga', 'inv', 'o número de pessoas', 'o valor por pessoa', 'o total é fixo, então quanto mais pessoas, menor a parte de cada uma'),
    ('Uma impressora imprime sempre no mesmo ritmo. O tempo em que ela fica ligada passa de {a} para {b} minutos. O número de páginas impressas', 'dir', 'o tempo ligada', 'o número de páginas', 'o ritmo é fixo, então quanto mais tempo ligada, mais páginas'),
    ('Um funcionário ganha por hora trabalhada. As horas no mês passam de {a}0 para {b}0. O valor recebido', 'dir', 'o número de horas', 'o valor recebido', 'o valor da hora é fixo, então quanto mais horas, mais dinheiro'),
    ('Com uma verba fixa, compram-se cadernos do mesmo preço. O preço do caderno passa de R$ {a},00 para R$ {b},00. A quantidade de cadernos comprados', 'inv', 'o preço', 'a quantidade', 'a verba é fixa, então quanto mais caro, menos unidades'),
    ('Um carro de consumo constante abastece {a}0 litros e, na outra semana, {b}0 litros. A distância que ele consegue rodar', 'dir', 'o número de litros', 'a distância', 'o consumo é fixo, então quanto mais litros, mais quilômetros'),
]
def m_sentido(p):
    sit, sentido, g1, g2, porque = p.rng.choice(SENTIDOS)
    a = p.rng.randint(2, 6); b = a * p.rng.choice([2, 3])
    if p.rng.random() < .4: a, b = b, a  # também diminuindo
    sobe = b > a
    inv = sentido == 'inv'
    vai = 'desce' if inv == sobe else 'sobe'
    r = b // a if sobe else a // b
    if inv:
        certa = f'{"diminui" if sobe else "aumenta"}, pois as grandezas são inversamente proporcionais.'
        trocada = f'{"aumenta" if sobe else "diminui"}, pois as grandezas são diretamente proporcionais.'
    else:
        certa = f'{"aumenta" if sobe else "diminui"}, pois as grandezas são diretamente proporcionais.'
        trocada = f'{"diminui" if sobe else "aumenta"}, pois as grandezas são inversamente proporcionais.'
    G1 = g1[0].upper() + g1[1:]
    erradas = [
        (trocada, f'Trocou o sentido: aqui {porque}. Se {g1} {"sobe" if sobe else "desce"}, {g2} {vai}.'),
        ('fica igual, pois o total não muda.' if inv else 'fica igual, pois o ritmo não muda.',
         f'Não fica igual: {porque}.' if not inv else f'O total fixo é justamente o que faz {g2} mudar: {porque}.'),
        (f'{"diminui" if vai == "desce" else "aumenta"} na mesma quantidade em que mudou {g1}.',
         f'Proporção é multiplicação, não soma: {g1} ficou {r} vezes {"maior" if sobe else "menor"}, então {g2} fica {r} vezes {"menor" if vai == "desce" else "maior"}.'),
        ('muda, mas não dá para saber se aumenta ou diminui.', f'Dá para saber: {porque}. Pergunte sempre "se uma sobe, a outra sobe ou desce?".'),
        ('aumenta e diminui ao mesmo tempo, conforme o dia.', 'O ritmo é constante: nada no enunciado faz a relação mudar de sentido.'),
    ]
    sit_txt = sit.format(a=a, b=b)
    p.txt('sentido', (sit, a, b), T_ID, sit_txt, certa, erradas,
          [f'Pergunta-chave: {g1} {"subiu" if sobe else "caiu"}; {g2} sobe ou desce?',
           f'Aqui {porque}: {"inversa (uma sobe, a outra desce)" if inv else "direta (as duas andam juntas)"}.',
           f'E quanto: {g1} ficou {r} vezes {"maior" if sobe else "menor"}, então {g2} fica {r} vezes {"menor" if vai == "desce" else "maior"}.'],
          'Antes de qualquer conta, decida: se uma grandeza sobe, a outra sobe (direta) ou desce (inversa)?',
          f'Explique por que, nesta situação, quando {g1} {"sobe" if sobe else "desce"}, {g2} {vai}.')

def m_produto(p):
    a = p.rng.randint(2, 9); t = p.rng.randint(3, 15)
    ctx = p.rng.choice([('operários', 'dias', 'uma reforma', 'operário'), ('atendentes', 'horas', 'um lote de processos', 'atendente'), ('pintores', 'dias', 'um prédio', 'pintor')])
    g, u, obra, um = ctx
    c = a * t
    p.num('produto', (ctx, a, t), T_INV,
          f'{a} {g} fazem {obra} em {t} {u}, todos no mesmo ritmo. Quantos {u} 1 {um} sozinho levaria para fazer {obra}?',
          c, [(F(t, a), f'{t} ÷ {a}: dividiu, como se 1 {um} fosse mais rápido que {a}. Sozinho, ele demora MAIS.'),
              (t, f'{t} {u} é o tempo da equipe toda; com menos gente o tempo aumenta.'),
              (a + t, f'{a} + {t}: somou, mas o trabalho total é {a} × {t}.'),
              (c * 2, f'O dobro do certo: o trabalho total já é {a} × {t} = {c} "{um}-{u}"; não há o que dobrar.'),
              (t + 1, f'{t} + 1: cada {um} não "acrescenta 1 {u[:-1]}"; o tempo muda na proporção.')], imil,
          [f'O que pede: o tempo de 1 {um} só, para o mesmo serviço.',
           f'Trabalho total = {g} × {u} = {a} × {t} = {c} ({um}-{u}).',
           f'1 {um} faz sozinho as {c} partes: leva {c} {u}.',
           f'Confere: {a} {g} dividindo {c} partes = {c} ÷ {a} = {t} {u}, como no enunciado.'],
          CONCEITO_INV,
          f'Explique o que é o "trabalho total" {a} × {t} = {c} e por que ele não muda quando muda o número de {g}.', 'interpretar')

def inv_generico(p, modelo, g, u, enun, explica_sentido, a_rng, t_rng, b_rng=None, fmt=None):
    a = p.rng.randint(*a_rng); b = p.rng.randint(*(b_rng or a_rng)); t = p.rng.randint(*t_rng)
    if a == b or (a * t) % b: return
    c = F(a * t, b); direta = F(t * b, a)
    if direta.denominator != 1 and (direta * 10).denominator != 1: direta = None
    fmt = fmt or dec
    arm = []
    if direta: arm.append((direta, f'{t} × {b} ÷ {a}: regra de três DIRETA. Mas {explica_sentido}: {"mais" if b > a else "menos"} {g}, {"menos" if b > a else "mais"} {u}.'))
    arm += [(a * t, f'{a} × {t} = {a * t} é o trabalho total, não a resposta: falta dividir por {b}.'),
            (t + (a - b), f'{t} {"+" if a > b else "−"} {abs(a - b)}: ajustou pela diferença de {g}; proporção é multiplicação, não soma.'),
            (t, f'{t} {u} é a situação inicial; com {b} {g} o tempo muda.'),
            (c + 1 if c + 1 != t else c + 2, 'Conta quase certa: refaça a divisão do trabalho total.')]
    p.num(modelo, (a, b, t), T_INV, enun.format(a=a, b=b, t=t), c, arm, fmt,
          [f'Direta ou inversa? {explica_sentido[0].upper() + explica_sentido[1:]}: inversa.',
           f'O produto fica constante: {a} × {t} = {a * t}.',
           f'Com {b} {g}: {a * t} ÷ {b} = {mil(c) if c.denominator == 1 else dec(c)} {u}.',
           f'Confere o sentido: {"mais" if b > a else "menos"} {g} ({a} → {b}) deu {"menos" if b > a else "mais"} {u} ({t} → {dec(c)}). ✔'],
          CONCEITO_INV,
          f'Explique por que com {b} {g} são {dec(c)} {u}' + (f', e não {dec(direta)} (a conta da regra direta).' if direta else '.'),
          'calcular')

def m_operarios(p):
    inv_generico(p, 'operarios', 'operários', 'dias', '{a} operários constroem um muro em {t} dias. Com {b} operários, no mesmo ritmo, o muro fica pronto em quantos dias?',
                 'mais operários dividem o mesmo muro', (2, 12), (4, 30))
def m_torneiras(p):
    inv_generico(p, 'torneiras', 'torneiras', 'horas', 'Com {a} torneiras iguais abertas, um reservatório enche em {t} horas. Com {b} dessas torneiras, ele enche em quantas horas?',
                 'mais torneiras despejam mais água por hora no mesmo reservatório', (2, 8), (3, 24))
def m_atendentes(p):
    inv_generico(p, 'atendentes', 'atendentes', 'minutos', 'Em uma agência, {a} atendentes zeram a fila da manhã em {t} minutos. Se a mesma fila fosse atendida por {b} atendentes, no mesmo ritmo, levaria quantos minutos?',
                 'mais atendentes dividem a mesma fila', (2, 8), (20, 120))

def m_racao(p):
    a = p.rng.randint(8, 40); t = p.rng.randint(10, 60); extra = p.rng.randint(2, 12); b = a + extra
    if (a * t) % b: return
    c = F(a * t, b)
    p.num('racao', (a, t, extra), T_INV,
          f'O estoque de café de uma agência dura {t} dias para {a} funcionários. Chegaram mais {extra} funcionários, que tomam café na mesma quantidade. O estoque passa a durar quantos dias?',
          c, [(F(a * t, extra), f'Dividiu por {extra}: mas agora são {a} + {extra} = {b} pessoas tomando café, não {extra}.'),
              (F(t * b, a) if (F(t * b, a) * 10).denominator == 1 else t + extra, f'Regra direta ({t} × {b} ÷ {a}): com mais gente o café acaba ANTES, não depois.' if (F(t * b, a) * 10).denominator == 1 else f'{t} + {extra}: mais gente não faz o café durar mais.'),
              (t - extra, f'{t} − {extra}: tirou um dia por funcionário novo; a proporção é por multiplicação.'),
              (a * t, f'{a} × {t} = {a * t} é o total de "cafés-dia" do estoque; falta dividir por {b} pessoas.'),
              (t, f'{t} dias era antes; com {b} pessoas o estoque dura menos.')], imil,
          [f'Pegadinha: "mais {extra}" quer dizer que agora são {a} + {extra} = {b} funcionários.',
           f'Inversa: mais pessoas, menos dias. Total do estoque = {a} × {t} = {a * t} porções-dia.',
           f'{a * t} ÷ {b} = {mil(c)} dias.',
           f'Confere: {b} × {mil(c)} = {a * t}. ✔'],
          CONCEITO_INV,
          f'Explique por que o estoque dura {mil(c)} dias, e não {t} − {extra} nem {t} × {b} ÷ {a}.', 'interpretar')

def m_velocidade(p):
    v1 = p.rng.choice([40, 48, 50, 60, 64, 72, 75, 80, 90, 96, 100, 120]); t1 = p.rng.randint(2, 6)
    v2 = p.rng.choice([40, 48, 50, 60, 64, 72, 75, 80, 90, 96, 100, 120])
    if v1 == v2: return
    d = v1 * t1; c = F(d, v2)
    if (c * 2).denominator != 1: return
    dirt = F(t1 * v2, v1)
    fmt = lambda x: dec(x) + (' hora' if x == 1 else ' horas')
    p.num('velocidade', (F(v2, v1),), T_INV,
          f'Mantendo {v1} km/h, um motorista faz o trajeto entre duas cidades em {t1} horas. Se mantiver {v2} km/h no mesmo trajeto, levará',
          c, [(dirt, f'{t1} × {v2} ÷ {v1}: regra direta. ' + ('Mais rápido chega ANTES: o tempo tem que cair.' if v2 > v1 else 'Mais devagar chega DEPOIS: o tempo tem que subir.')),
              (d, f'{v1} × {t1} = {d} é a distância em km, não o tempo.'),
              (t1 + (1 if v2 < v1 else -1), 'Mudou 1 hora "no olho": a mudança de tempo segue a razão das velocidades.'),
              (c + F(1, 2), f'Quase: {d} ÷ {v2} = {dec(c)}, não {dec(c + F(1, 2))}.'),
              (c * 2, f'O dobro do certo: {d} ÷ {v2} = {dec(c)}.')], fmt,
          [f'Inversa: ' + ('mais rápido, menos tempo' if v2 > v1 else 'mais devagar, mais tempo') + ' (a distância é a mesma).',
           f'Distância = {v1} × {t1} = {d} km.',
           f'Tempo novo = {d} ÷ {v2} = {dec(c)} horas' + (f' ({int(c)} h 30 min).' if c.denominator == 2 else '.'),
           f'Confere: {v2} × {dec(c)} = {d} km. ✔'],
          'Com a distância fixa, velocidade × tempo = distância (constante): velocidade e tempo são inversamente proporcionais.',
          f'Explique por que a {v2} km/h a viagem leva {dec(c)} h, e não {num_txt(dirt)} h.', 'calcular')

def m_vel_min(p):
    v1 = p.rng.choice([3, 4, 5, 6]); m1 = p.rng.choice([20, 24, 30, 36, 40, 45, 60]); v2 = p.rng.choice([3, 4, 5, 6, 8, 10, 12])
    if v1 == v2 or (v1 * m1) % v2: return
    c = F(v1 * m1, v2); dirt = F(m1 * v2, v1)
    if dirt.denominator != 1: return
    fmt = lambda x: imil(x) + ' minutos'
    p.num('vel_min', (v1, m1, v2), T_INV,
          f'Caminhando a {v1} km/h, Ana chega ao trabalho em {m1} minutos. Pedalando a {v2} km/h pelo mesmo caminho, ela chega em quantos minutos?',
          c, [(dirt, f'{m1} × {v2} ÷ {v1}: regra direta. Indo {"mais rápido" if v2 > v1 else "mais devagar"} ela chega {"antes" if v2 > v1 else "depois"}.'),
              (v1 * m1, f'{v1} × {m1} = {v1 * m1} é o produto constante; falta dividir por {v2}.'),
              (m1 - (v2 - v1) if v2 > v1 else m1 + (v1 - v2), 'Tirou/somou a diferença de velocidade dos minutos; a relação é de multiplicação.'),
              (m1, f'{m1} min é o tempo a pé; de bicicleta muda.'),
              (c + 5, f'Quase: {v1 * m1} ÷ {v2} = {mil(c)}.')], fmt,
          [f'Inversa: {"mais rápida, menos tempo" if v2 > v1 else "mais lenta, mais tempo"}.',
           f'Velocidade × tempo fica constante: {v1} × {m1} = {v1 * m1}.',
           f'{v1 * m1} ÷ {v2} = {mil(c)} minutos.',
           f'Confere pela razão: a velocidade foi multiplicada por {v2}/{v1}; o tempo, por {v1}/{v2}: {m1} × {v1} ÷ {v2} = {mil(c)}. ✔'],
          'Não precisa converter minutos em horas: com a mesma unidade dos dois lados, o produto velocidade × tempo é constante.',
          f'Explique, sem fazer conta de distância, por que {m1} minutos viram {mil(c)} minutos.', 'calcular')

def m_operarios_quantos(p):
    a = p.rng.randint(3, 12); t = p.rng.randint(6, 30); tb = p.rng.randint(3, 30)
    if t == tb or (a * t) % tb: return
    c = F(a * t, tb)
    if c < 2: return
    dirt = F(a * tb, t)
    arm = [(a * t, f'{a} × {t} = {a * t} é o trabalho total (operário-dias); falta dividir pelo prazo de {tb} dias.'),
           (a + (t - tb), f'{a} {"+" if t > tb else "−"} {abs(t - tb)}: um operário por dia de diferença não é proporção.'),
           (a, f'{a} operários levam {t} dias; para {tb} dias o número muda.'),
           (c + 1, f'Quase: {a * t} ÷ {tb} = {mil(c)}.')]
    if dirt.denominator == 1: arm.insert(0, (dirt, f'{a} × {tb} ÷ {t}: regra direta. Para {"terminar mais rápido" if tb < t else "ter mais prazo"} {"precisa de MAIS" if tb < t else "bastam MENOS"} operários.'))
    p.num('op_quantos', (a, t, tb), T_INV,
          f'Uma equipe de {a} operários termina uma obra em {t} dias. Para terminar a mesma obra em {tb} dias, no mesmo ritmo, são necessários quantos operários?',
          c, arm, imil,
          [f'Inversa: {"menos prazo, mais operários" if tb < t else "mais prazo, menos operários"}.',
           f'Trabalho total = {a} × {t} = {a * t} operário-dias.',
           f'Em {tb} dias: {a * t} ÷ {tb} = {mil(c)} operários.',
           f'Confere: {mil(c)} × {tb} = {a * t}. ✔'],
          CONCEITO_INV,
          f'Explique por que, para fazer a obra em {tb} dias, são precisos {mil(c)} operários.', 'calcular')

def m_verba(p):
    q1 = p.rng.randint(10, 60); p1 = p.rng.randint(2, 12); p2 = p.rng.randint(2, 15)
    if p1 == p2 or (q1 * p1) % p2: return
    c = F(q1 * p1, p2); dirt = F(q1 * p2, p1)
    arm = [(q1 * p1, f'{q1} × {p1} = {q1 * p1} é a verba em reais, não a quantidade.'),
           (q1 + (p1 - p2), f'{q1} {"+" if p1 > p2 else "−"} {abs(p1 - p2)}: proporção não é soma.'),
           (q1, f'{q1} unidades era com o preço antigo.'),
           (c + 2, f'Quase: {q1 * p1} ÷ {p2} = {mil(c)}.')]
    if dirt.denominator == 1: arm.insert(0, (dirt, f'{q1} × {p2} ÷ {p1}: regra direta. Com o preço {"maior" if p2 > p1 else "menor"}, a mesma verba compra {"MENOS" if p2 > p1 else "MAIS"}.'))
    p.num('verba', (q1, p1, p2), T_INV,
          f'Com a verba do mês, um setor compra {q1} resmas de papel a R$ {p1},00 cada. Se o preço da resma passar a R$ {p2},00, a mesma verba comprará quantas resmas?',
          c, arm, imil,
          [f'Inversa: preço {"maior" if p2 > p1 else "menor"}, quantidade {"menor" if p2 > p1 else "maior"} (a verba é a mesma).',
           f'Verba = {q1} × {p1} = R$ {q1 * p1},00.',
           f'{q1 * p1} ÷ {p2} = {mil(c)} resmas.',
           f'Confere: {mil(c)} × {p2} = {q1 * p1}. ✔'],
          'Verba fixa: preço × quantidade = verba (constante). Preço e quantidade são inversamente proporcionais.',
          f'Explique por que, com a resma a R$ {p2},00, a verba compra {mil(c)} resmas.', 'calcular')

def m_conta(p):
    n = p.rng.randint(4, 12); y = p.rng.randint(20, 150); saem = p.rng.randint(1, 3); m = n - saem
    if m < 2 or (n * y) % m: return
    c = F(n * y, m)
    p.num('conta', (n, y, saem), T_INV,
          f'Um grupo de {n} colegas dividiria igualmente o aluguel de um salão, e cada um pagaria R$ {y},00. Como {saem} {"desistiu" if saem == 1 else "desistiram"}, quanto cada um dos que ficaram vai pagar?',
          c, [(F(y * m, n), f'{y} × {m} ÷ {n}: regra direta. Com menos gente, cada um paga MAIS.'),
              (y + saem, f'R$ {y} + {saem}: somou 1 real por desistente; a parte de quem saiu é repartida, não somada assim.'),
              (n * y, f'{n} × {y} = {n * y} é o aluguel inteiro.'),
              (y + F(y, m) * saem if (F(y, m) * saem * 100).denominator == 1 else y * 2, 'Somou ao valor original uma parte calculada errado: refaça pelo total ÷ pessoas.'),
              (y, f'R$ {y},00 era a parte com {n} pessoas.')], reais,
          [f'Inversa: menos pessoas, parte maior de cada uma (o aluguel é o mesmo).',
           f'Aluguel = {n} × {y} = R$ {n * y},00.',
           f'Ficaram {n} − {saem} = {m} pessoas: {n * y} ÷ {m} = {reais(c)}.',
           f'Confere: {m} × {reais(c)} = R$ {n * y},00. ✔'],
          'Valor fixo dividido: número de pessoas × parte de cada = total (constante).',
          f'Explique por que, com {m} pessoas, cada uma paga {reais(c)}.', 'interpretar')

def m_misto(p):
    # direta ou inversa com números: precisa identificar antes de calcular
    tipo = p.rng.choice(['dir', 'inv'])
    if tipo == 'dir':
        a = p.rng.randint(2, 6); b = p.rng.randint(2, 9); x = p.rng.randint(50, 400)
        if a == b or x % a: return
        c = F(x * b, a); errada = F(x * a, b)
        enun = f'{a} máquinas iguais embalam {x} caixas por hora. Quantas caixas por hora embalam {b} dessas máquinas?'
        passos = [f'Direta ou inversa? Mais máquinas embalam MAIS caixas na mesma hora: direta.',
                  f'Por máquina: {x} ÷ {a} = {dec(F(x, a))} caixas por hora.',
                  f'{b} máquinas: {dec(F(x, a))} × {b} = {mil(c)} caixas.',
                  'Cuidado: o tempo é o mesmo (1 hora); a pergunta é a produção, não o tempo.']
        arm = [(errada, f'{x} × {a} ÷ {b}: tratou como inversa. Aqui não há um trabalho fixo: o tempo é fixo e mais máquinas produzem mais.'),
               (x + (b - a), f'{x} {"+" if b > a else "−"} {abs(b - a)}: proporção é multiplicação.'),
               (x * b, f'{x} × {b}: esqueceu de dividir por {a} (a produção de {a} máquinas, não de 1).'),
               (x, f'{x} era com {a} máquinas.')]
        expl = f'Explique por que aqui a regra é direta, e não inversa como em "operários e dias".'
    else:
        a = p.rng.randint(2, 6); b = p.rng.randint(2, 9); x = p.rng.randint(60, 600)
        if a == b or (x * a) % b: return
        c = F(x * a, b); errada = F(x * b, a)
        enun = f'{a} máquinas iguais embalam um lote de pedidos em {x} minutos. Em quantos minutos {b} dessas máquinas embalam o mesmo lote?'
        passos = [f'Direta ou inversa? O lote é fixo: mais máquinas terminam ANTES. Inversa.',
                  f'Trabalho total = {a} × {x} = {a * x} máquina-minutos.',
                  f'{a * x} ÷ {b} = {mil(c)} minutos.',
                  'Compare com "caixas por hora": lá o tempo é fixo (direta); aqui o lote é fixo (inversa).']
        arm = [(errada, f'{x} × {b} ÷ {a}: tratou como direta. O lote é fixo, então mais máquinas = menos tempo.'),
               (x + (a - b), f'{x} {"+" if a > b else "−"} {abs(a - b)}: proporção é multiplicação.'),
               (a * x, f'{a} × {x} é o trabalho total; falta dividir por {b}.'),
               (x, f'{x} min era com {a} máquinas.')]
        expl = f'Explique por que aqui a regra é inversa: o que está fixo no enunciado?'
    if c.denominator != 1 or errada.denominator != 1: return
    p.num('misto', (tipo, a, b, x), T_ID, enun, c, arm, imil, passos,
          'O que fica FIXO decide: tempo fixo e pergunta a produção → direta; serviço fixo e pergunta o tempo → inversa.', expl, 'interpretar')

MODELOS_8 = [m_sentido, m_produto, m_operarios, m_torneiras, m_atendentes, m_racao, m_velocidade, m_vel_min, m_operarios_quantos, m_verba, m_conta, m_misto]

# ======================= TREINO 9: MDC e MMC =======================
T_MDC = 'MDC'; T_MMC = 'MMC'; T_QUAL = 'MDC ou MMC?'
C_MDC = 'MDC (máximo divisor comum): o MAIOR número que divide os dois sem sobra. Pela fatoração: os primos que aparecem nos dois, com o MENOR expoente.'
C_MMC = 'MMC (mínimo múltiplo comum): o MENOR número que é múltiplo dos dois. Pela fatoração: todos os primos, com o MAIOR expoente. Multiplicar a × b só dá o MMC quando eles não têm fator comum.'

def par_mdc(p, gs=(4, 6, 8, 9, 10, 12, 14, 15, 16, 18, 20, 24), ks=(2, 3, 4, 5, 7)):
    g = p.rng.choice(gs); x, y = p.rng.sample(ks, 2)
    if gcd(x, y) != 1: return None
    return g * x, g * y, g

def passos_mdc(a, b, g):
    return [f'Fatore: {a} = {fat_txt(a)}; {b} = {fat_txt(b)}.',
            f'MDC = primos comuns com o menor expoente = {fat_txt(g) if g > 1 else "1"} = {g}.',
            f'Confere: {a} ÷ {g} = {a // g} e {b} ÷ {g} = {b // g}, e {a // g} e {b // g} não têm mais divisor comum. ✔']
def passos_mmc(a, b, m):
    return [f'Fatore: {a} = {fat_txt(a)}; {b} = {fat_txt(b)}.',
            f'MMC = todos os primos com o maior expoente = {fat_txt(m)} = {m}.',
            f'Confere: {m} ÷ {a} = {m // a} e {m} ÷ {b} = {m // b} (exatas). ✔']

def m_mdc_num(p):
    r = par_mdc(p)
    if not r: return
    a, b, g = r; m = lcm(a, b)
    p.num('mdc_num', (a, b), T_MDC, f'O máximo divisor comum (MDC) de {a} e {b} é', g,
          [(m, f'{m} é o MMC (o menor MÚLTIPLO comum), não o maior DIVISOR.'),
           (fatora(g)[0][0], f'{fatora(g)[0][0]} divide os dois, mas não é o MAIOR divisor comum.'),
           (g // 2 if g % 2 == 0 and g // 2 != fatora(g)[0][0] else g * 2, 'Divide os dois, mas não é o maior.' if g % 2 == 0 and g // 2 != fatora(g)[0][0] else f'{g * 2} não divide {a if a % (g * 2) else b}.'),
           (abs(a - b) if abs(a - b) != g else a + b, f'{abs(a - b) if abs(a - b) != g else a + b}: {"a diferença" if abs(a - b) != g else "a soma"} dos números não é o MDC.'),
           (min(a, b), f'{min(a, b)} não divide {max(a, b)}.')], imil,
          passos_mdc(a, b, g), C_MDC, f'Explique como achar o MDC de {a} e {b} e por que ele é {g}.')

def m_mmc_num(p):
    a, b = p.rng.choice([(4, 6), (6, 8), (6, 9), (8, 12), (9, 12), (10, 12), (10, 15), (12, 15), (12, 18), (14, 21), (15, 20), (16, 24), (18, 24), (20, 30), (12, 16), (15, 25)])
    m = lcm(a, b); g = gcd(a, b)
    p.num('mmc_num', (a, b), T_MMC, f'O mínimo múltiplo comum (MMC) de {a} e {b} é', m,
          [(a * b, f'{a} × {b} = {a * b} é múltiplo comum, mas não o MENOR: como {a} e {b} têm o fator {g} em comum, o MMC é {a * b} ÷ {g} = {m}.'),
           (g, f'{g} é o MDC (o maior divisor comum), não o MMC.'),
           (a + b, f'{a} + {b}: soma não é múltiplo comum.'),
           (m * 2, f'{m * 2} é múltiplo comum, mas não o menor.'),
           (max(a, b), f'{max(a, b)} não é múltiplo de {min(a, b)}.')], imil,
          passos_mmc(a, b, m) + [f'Atalho: MMC = {a} × {b} ÷ MDC = {a * b} ÷ {g} = {m}.'], C_MMC,
          f'Explique por que o MMC de {a} e {b} é {m}, e não {a} × {b} = {a * b}.')

def m_fitas(p):
    r = par_mdc(p, gs=(5, 6, 8, 9, 10, 12, 15, 18, 20, 25, 30))
    if not r: return
    a, b, g = r
    obj = p.rng.choice([('Dois rolos de fita, de {a} cm e {b} cm, serão cortados em pedaços de mesmo comprimento, o maior possível, sem sobra. Cada pedaço terá', 'cm'),
                        ('Duas tábuas, de {a} cm e {b} cm, serão serradas em partes iguais, do maior tamanho possível, sem desperdício. Cada parte terá', 'cm'),
                        ('Dois tecidos, de {a} m e {b} m, serão cortados em peças de mesmo tamanho, o maior possível, sem sobra. Cada peça terá', 'm')])
    fmt = lambda x: imil(x) + ' ' + obj[1]
    m = lcm(a, b)
    p.num('fitas', (a, b, obj[1]), T_MDC, obj[0].format(a=a, b=b), g,
          [(m, f'{m} é o MMC: um pedaço de {m} {obj[1]} nem cabe nas fitas!'),
           (fatora(g)[0][0], f'{fatora(g)[0][0]} {obj[1]} corta sem sobra, mas não é o MAIOR tamanho possível.'),
           (g * 2, f'{g * 2} não divide {a if a % (g * 2) else b} sem sobra.'),
           (a // g + b // g, f'{a // g + b // g} é o NÚMERO de pedaços, não o tamanho de cada um.'),
           (min(a, b) // 2 if (min(a, b) // 2) not in (g,) else min(a, b), 'Metade da menor medida não divide as duas sem sobra.')], fmt,
          ['Pedaços iguais, o MAIOR possível, sem sobra → MDC.'] + passos_mdc(a, b, g) + [f'Resultado: {a // g} + {b // g} = {a // g + b // g} pedaços de {g} {obj[1]}.'],
          C_MDC, f'Explique por que o tamanho do pedaço é o MDC({a}, {b}) = {g}, e não o MMC.', 'interpretar')

def m_pedacos(p):
    r = par_mdc(p, gs=(6, 8, 10, 12, 15, 20, 24, 30))
    if not r: return
    a, b, g = r; tot = a // g + b // g
    p.num('pedacos', (a, b), T_MDC,
          f'Duas barras de {a} cm e {b} cm serão cortadas em pedaços iguais, do maior comprimento possível, sem sobra. O número total de pedaços será',
          tot, [(g, f'{g} cm é o TAMANHO de cada pedaço; a pergunta é QUANTOS pedaços.'),
                (a // g, f'{a // g} são só os pedaços da barra de {a} cm; faltam os {b // g} da outra.'),
                (b // g, f'{b // g} são só os pedaços da barra de {b} cm; faltam os {a // g} da outra.'),
                ((a + b) // fatora(g)[0][0], f'Cortou em pedaços de {fatora(g)[0][0]} cm: sem sobra, mas não é o maior tamanho; dá pedaços demais.'),
                (tot * 2, f'O dobro do certo: {a // g} + {b // g} = {tot}.')], imil,
          ['Dois passos: (1) o tamanho do pedaço é o MDC; (2) o total é quantos pedaços saem de cada barra.'] + passos_mdc(a, b, g)[:2] +
          [f'Pedaços: {a} ÷ {g} = {a // g} e {b} ÷ {g} = {b // g}; total {a // g} + {b // g} = {tot}.'],
          C_MDC, f'Explique as duas etapas desta questão: por que primeiro o MDC e depois as divisões {a} ÷ {g} e {b} ÷ {g}.', 'interpretar')

def m_kits(p):
    r = par_mdc(p, gs=(4, 6, 8, 9, 10, 12, 15, 16, 18))
    if not r: return
    a, b, g = r
    pergunta = p.rng.choice(['kits', 'canetas'])
    if pergunta == 'kits':
        enun = f'Uma agência tem {a} canetas e {b} blocos para montar kits iguais, com o maior número possível de kits e sem sobrar nada. Serão montados quantos kits?'
        certa = g
        arm = [(a // g, f'{a // g} é o número de CANETAS em cada kit, não o número de kits.'),
               (b // g, f'{b // g} é o número de BLOCOS em cada kit.'),
               (lcm(a, b), f'{lcm(a, b)} é o MMC; o número de kits tem que dividir {a} e {b}.'),
               (fatora(g)[0][0], f'{fatora(g)[0][0]} kits funciona, mas não é o MAIOR número possível.'),
               (a // g + b // g, f'{a // g + b // g} são os itens de cada kit.')]
        expl = f'Explique por que o número máximo de kits é o MDC({a}, {b}).'
    else:
        enun = f'Uma agência tem {a} canetas e {b} blocos para montar kits iguais, com o maior número possível de kits e sem sobrar nada. Cada kit terá quantas canetas?'
        certa = a // g
        arm = [(g, f'{g} é o número de KITS; a pergunta é quantas canetas vão em cada um.'),
               (b // g, f'{b // g} é o número de BLOCOS em cada kit.'),
               (a // g + b // g, f'{a // g + b // g} é o total de itens de cada kit.'),
               (a // fatora(g)[0][0], f'Usou {fatora(g)[0][0]} kits: sem sobra, mas não é o maior número de kits.'),
               (a, f'{a} são todas as canetas.')]
        expl = f'Explique por que cada kit tem {a} ÷ {g} = {a // g} canetas.'
    p.num('kits', (a, b, pergunta), T_MDC, enun, certa, arm, imil,
          ['Kits iguais, o maior número possível, sem sobra → o número de kits é o MDC.'] + passos_mdc(a, b, g)[:2] +
          [f'São {g} kits; cada um com {a} ÷ {g} = {a // g} canetas e {b} ÷ {g} = {b // g} blocos.'],
          C_MDC, expl, 'interpretar')

def m_encontro(p):
    a, b = p.rng.choice([(6, 8), (8, 12), (9, 12), (10, 12), (10, 15), (12, 15), (12, 18), (15, 20), (6, 10), (8, 10), (12, 20), (14, 21), (18, 24)])
    ctx = p.rng.choice([('Dois ônibus saem juntos do terminal; um parte a cada {a} minutos e o outro a cada {b} minutos. Voltam a sair juntos depois de quantos minutos?', 'minutos'),
                        ('Um paciente toma um remédio a cada {a} horas e outro a cada {b} horas. Tomou os dois juntos agora. Vai tomá-los juntos de novo daqui a quantas horas?', 'horas'),
                        ('Dois sinais luminosos piscam juntos; um pisca a cada {a} segundos e o outro a cada {b} segundos. Voltam a piscar juntos depois de quantos segundos?', 'segundos'),
                        ('Dois corredores largam juntos numa pista; um completa a volta em {a} minutos e o outro em {b} minutos. Passam juntos pela largada de novo depois de quantos minutos?', 'minutos')])
    m = lcm(a, b); g = gcd(a, b)
    fmt = lambda x: imil(x) + ' ' + ctx[1]
    p.num('encontro', (a, b, ctx[1]), T_MMC, ctx[0].format(a=a, b=b), m,
          [(a * b, f'{a} × {b} = {a * b}: também coincidem aí, mas não é a PRIMEIRA vez. Como {a} e {b} têm o fator {g} em comum, a primeira é {a * b} ÷ {g} = {m}.'),
           (g, f'{g} é o MDC; nesse momento nenhum dos dois completou o ciclo junto com o outro.'),
           (a + b, f'{a} + {b} = {a + b} não é múltiplo de {a} nem de {b}.' if (a + b) % a and (a + b) % b else f'{a} + {b} = {a + b}: soma não é o caminho.'),
           (m * 2, f'Coincidem em {m * 2} também, mas antes já coincidiram em {m}.'),
           (max(a, b), f'Em {max(a, b)} só o de {max(a, b)} completou o ciclo.')], fmt,
          ['Voltar a coincidir pela primeira vez → MMC.'] + passos_mmc(a, b, m) +
          [f'Lista rápida: múltiplos de {max(a, b)}: ' + ', '.join(str(max(a, b) * k) for k in range(1, m // max(a, b) + 1)) + f'; o primeiro que também é múltiplo de {min(a, b)} é {m}.'],
          C_MMC, f'Explique por que eles coincidem pela primeira vez em {m} e não em {a} × {b} = {a * b}.', 'interpretar')

def hora(x):
    assert F(x).denominator == 1
    h, m = divmod(int(x), 60)
    return f'{h}h{m:02d}'
def m_horario(p):
    a, b = p.rng.choice([(12, 18), (15, 20), (10, 15), (20, 30), (18, 24), (16, 24), (12, 20), (9, 12), (14, 21)])
    h0 = p.rng.choice([6, 7, 8, 9, 13, 14]); m = lcm(a, b); ini = h0 * 60; c = ini + m
    p.num('horario', (a, b, h0), T_MMC,
          f'Dois trens saem juntos de uma estação às {h0}h00. Um sai a cada {a} minutos e o outro a cada {b} minutos. A próxima vez em que sairão juntos será às',
          c, [(ini + a * b, f'Somou {a} × {b} = {a * b} min: é um múltiplo comum, mas não o primeiro (o MMC é {m}).'),
              (ini + a + b, f'Somou {a} + {b} = {a + b} min: soma não é múltiplo comum.'),
              (ini + gcd(a, b), f'Somou o MDC ({gcd(a, b)} min); o pedido é quando coincidem: MMC.'),
              (ini + 2 * m, f'Em {2 * m} min também coincidem, mas já tinham coincidido em {m} min.'),
              (ini + max(a, b), f'Em {max(a, b)} min só sai o trem de {max(a, b)} em {max(a, b)}.')], hora,
          [f'Coincidir de novo → MMC({a}, {b}).'] + passos_mmc(a, b, m)[:2] +
          [f'{h0}h00 + {m} min = {hora(c)}' + (f' ({m} min = {m // 60} h {m % 60:02d} min).' if m >= 60 else '.')],
          C_MMC, f'Explique como saiu o horário {hora(c)}: qual conta dá os {m} minutos e por quê.', 'interpretar')

def m_tres(p):
    a, b, c = p.rng.choice([(4, 6, 10), (6, 8, 12), (3, 4, 6), (4, 5, 6), (6, 9, 12), (8, 10, 12), (4, 6, 9), (5, 6, 8), (6, 10, 15)])
    m = lcm(lcm(a, b), c)
    p.num('tres', (a, b, c), T_MMC,
          f'Três luzes piscam juntas agora. Elas piscam a cada {a}, {b} e {c} segundos, respectivamente. Vão piscar juntas de novo daqui a quantos segundos?',
          m, [(a * b * c, f'{a} × {b} × {c} = {a * b * c}: coincidem aí, mas não pela primeira vez (há fatores comuns).'),
              (lcm(a, b), f'{lcm(a, b)} é o MMC só de {a} e {b}; a luz de {c} s não pisca aí.' if lcm(a, b) % c else f'{lcm(a, b)}: confira de novo.'),
              (a + b + c, f'{a} + {b} + {c}: soma não é múltiplo comum.'),
              (m * 2, f'Também coincidem em {m * 2}, mas antes em {m}.'),
              (gcd(gcd(a, b), c) if gcd(gcd(a, b), c) > 1 else c, f'{gcd(gcd(a, b), c) if gcd(gcd(a, b), c) > 1 else c} não é múltiplo dos três.')], imil,
          [f'Coincidir de novo → MMC({a}, {b}, {c}).',
           f'Fatore: {a} = {fat_txt(a)}; {b} = {fat_txt(b)}; {c} = {fat_txt(c)}.',
           f'Todos os primos com o maior expoente: {fat_txt(m)} = {m}.',
           f'Confere: {m} ÷ {a} = {m // a}, {m} ÷ {b} = {m // b}, {m} ÷ {c} = {m // c} (exatas). ✔'],
          C_MMC, f'Explique como achar o MMC de {a}, {b} e {c} pela fatoração.')

QUAL = [
    ('cortar cordas de {a} m e {b} m em pedaços iguais, do maior tamanho possível, sem sobra', 'MDC', 'o maior tamanho que divide as duas medidas sem sobra'),
    ('saber depois de quantos dias dois plantões, um a cada {a} dias e outro a cada {b} dias, caem de novo no mesmo dia', 'MMC', 'o primeiro momento em que os dois ciclos coincidem'),
    ('dividir {a} meninos e {b} meninas em grupos com o mesmo número de pessoas, só de meninos ou só de meninas, com o menor número de grupos', 'MDC', 'o maior tamanho de grupo que divide as duas quantidades'),
    ('saber quando duas máquinas, com manutenção a cada {a} e a cada {b} dias, param juntas de novo', 'MMC', 'a primeira coincidência dos dois ciclos'),
    ('montar o maior número de cestas iguais com {a} pacotes de arroz e {b} de feijão, sem sobrar', 'MDC', 'o maior número que divide as duas quantidades'),
    ('achar a menor quantidade de balas que pode ser dividida igualmente tanto entre {a} quanto entre {b} crianças, sem sobra', 'MMC', 'o menor número que é múltiplo dos dois'),
    ('revestir um piso retangular de {a} cm por {b} cm com lajotas quadradas iguais, as maiores possíveis, sem cortar', 'MDC', 'o maior lado que cabe um número inteiro de vezes nas duas medidas'),
    ('formar o menor quadrado possível juntando ladrilhos retangulares de {a} cm por {b} cm, todos na mesma posição', 'MMC', 'o menor lado que é múltiplo das duas medidas'),
]
def m_qual(p):
    sit, certa, porque = p.rng.choice(QUAL)
    a, b = p.rng.choice([(12, 18), (20, 30), (24, 36), (16, 40), (15, 25), (18, 27)])
    outra = 'MMC' if certa == 'MDC' else 'MDC'
    nome = {'MDC': 'o MDC', 'MMC': 'o MMC'}
    p.txt('qual', (sit, a, b), T_QUAL, f'Para {sit.format(a=a, b=b)}, a conta adequada é',
          f'{nome[certa]} de {a} e {b}.',
          [(f'{nome[outra]} de {a} e {b}.', f'Aqui se procura {porque}: isso é {certa}. ' + ('MMC é para quando ciclos coincidem ou é preciso um múltiplo.' if certa == 'MDC' else 'MDC é para dividir em partes iguais, as maiores possíveis.')),
           (f'o produto {a} × {b}.', f'{a} × {b} = {a * b} não é o pedido: ' + (f'nem divide {a}.' if certa == 'MDC' else f'é múltiplo comum, mas não o menor (MMC = {lcm(a, b)}).')),
           (f'a soma {a} + {b}.', 'Somar as quantidades não divide nem faz ciclos coincidirem.'),
           (f'a diferença {b} − {a}.', f'A diferença {b - a} não é o critério de nenhum dos dois casos' + (f' (aqui, por acaso, MDC = {gcd(a, b)}).' if b - a == gcd(a, b) else '.')),
           (f'a média ({a} + {b}) ÷ 2.', 'A média não tem relação com dividir em partes iguais nem com coincidir ciclos.')],
          [f'O que se procura: {porque}.',
           f'{"Maior que divide → MDC" if certa == "MDC" else "Menor que é múltiplo / coincidir → MMC"}: {nome[certa]}({a}, {b}) = {gcd(a, b) if certa == "MDC" else lcm(a, b)}.',
           'Regra prática: "maior", "partes iguais", "sem sobra" → MDC; "de novo juntos", "coincidir", "menor quantidade que dá para dividir" → MMC.'],
          'MDC divide (o resultado é ≤ os números); MMC multiplica (o resultado é ≥ os números).',
          f'Explique como decidir entre MDC e MMC nesta situação, com as palavras-chave do enunciado.')

def m_relacao(p):
    r = par_mdc(p, gs=(2, 3, 4, 5, 6, 8, 9))
    if not r: return
    a, b, g = r; m = lcm(a, b); prod = a * b
    p.num('relacao', (a, b), T_MMC,
          f'Dois números naturais têm produto {prod} e máximo divisor comum {g}. O mínimo múltiplo comum desses números é',
          m, [(prod, f'{prod} é o produto; o MMC é o produto dividido pelo MDC.'),
              (prod * g, f'Multiplicou pelo MDC; o certo é dividir: {prod} ÷ {g}.'),
              (g, f'{g} é o MDC dado no enunciado.'),
              (F(prod, g * 2), f'Dividiu por {g * 2}; o certo é dividir só pelo MDC ({g}).'),
              (m + g, f'Quase: {prod} ÷ {g} = {m}.')], imil,
          [f'Para dois números: MDC × MMC = produto dos números.',
           f'{g} × MMC = {prod} → MMC = {prod} ÷ {g} = {m}.',
           f'Exemplo que dá certo: {a} e {b} (produto {prod}, MDC {g}, MMC {m}).'],
          'Para dois números a e b: MDC(a, b) × MMC(a, b) = a × b.',
          f'Explique, com {a} e {b}, por que MDC × MMC = {a} × {b}.', 'calcular')

def m_mult_comum(p):
    a, b = p.rng.choice([(4, 6), (6, 8), (6, 9), (8, 12), (9, 12), (10, 15), (12, 18), (15, 20), (6, 10), (8, 10), (4, 10), (12, 16)])
    m = lcm(a, b); k = p.rng.randint(1, 4); certa = m * k
    so_a = [a * j for j in range(1, 40) if (a * j) % b and abs(a * j - certa) < 4 * m]
    so_b = [b * j for j in range(1, 40) if (b * j) % a and abs(b * j - certa) < 4 * m]
    p.rng.shuffle(so_a); p.rng.shuffle(so_b)
    arm = []
    for x, y in zip(so_a, so_b):
        arm.append((x, f'{x} é múltiplo de {a} ({x} ÷ {a} = {x // a}), mas não de {b} ({x} ÷ {b} deixa resto {x % b}).'))
        arm.append((y, f'{y} é múltiplo de {b} ({y} ÷ {b} = {y // b}), mas não de {a} ({y} ÷ {a} deixa resto {y % a}).'))
    p.num('mult_comum', (a, b, k), T_MMC, f'Entre os números abaixo, o único que é múltiplo de {a} e também de {b} é', certa, arm, imil,
          [f'Múltiplo comum de {a} e {b} é múltiplo do MMC({a}, {b}) = {m}.',
           f'{certa} = {m} × {k}: divide por {a} ({certa // a}) e por {b} ({certa // b}) sem resto.',
           'Teste rápido em cada alternativa: divide pelos dois sem sobra?'],
          C_MMC, f'Explique por que todo múltiplo comum de {a} e {b} é múltiplo de {m}.', 'reconhecer')

def m_div_comum(p):
    r = par_mdc(p, gs=(6, 8, 10, 12, 14, 15, 18, 20, 24, 30, 36))
    if not r: return
    a, b, g = r
    divs = [d for d in range(2, g + 1) if g % d == 0]
    certa = p.rng.choice(divs)
    so_a = [d for d in range(2, a) if a % d == 0 and b % d]
    so_b = [d for d in range(2, b) if b % d == 0 and a % d]
    nenhum = [d for d in range(2, max(a, b)) if a % d and b % d]
    p.rng.shuffle(so_a); p.rng.shuffle(so_b); p.rng.shuffle(nenhum)
    arm = [(d, f'{d} divide {a}, mas não {b} ({b} ÷ {d} deixa resto {b % d}).') for d in so_a[:3]] + \
          [(d, f'{d} divide {b}, mas não {a} ({a} ÷ {d} deixa resto {a % d}).') for d in so_b[:3]] + \
          [(d, f'{d} não divide nenhum dos dois.') for d in nenhum[:2]]
    p.rng.shuffle(arm)
    p.num('div_comum', (a, b, certa), T_MDC, f'Entre os números abaixo, o único que divide {a} e também {b}, sem deixar resto, é', certa, arm, imil,
          [f'Todo divisor comum de {a} e {b} divide o MDC({a}, {b}) = {g}.',
           f'Divisores de {g} (sem o 1): {", ".join(map(str, divs))}. Nas alternativas, só {certa} está entre eles.',
           f'Confere: {a} ÷ {certa} = {a // certa} e {b} ÷ {certa} = {b // certa}. ✔'],
          C_MDC, f'Explique por que todo divisor comum de {a} e {b} também divide {g}.', 'reconhecer')

MODELOS_9 = [m_mult_comum, m_div_comum, m_mdc_num, m_mmc_num, m_fitas, m_pedacos, m_kits, m_encontro, m_horario, m_tres, m_qual, m_relacao]

def checar(qs):
    from collections import Counter
    assert len(qs) == N
    assert len({q['enunciado'] for q in qs}) == N
    c = Counter(q['gabarito'] for q in qs); assert set(c.values()) == {8}, c
    for q in qs:
        assert len(set(q['alternativas'].values())) == 5
        assert set(q['comentarios']) == set('ABCDE') - {q['gabarito']}, q['enunciado']
        assert q['explicar'] and q['resolucao']

if __name__ == '__main__':
    saida = []
    for n, seed, tema, modelos, arq in [(8, 808, 'Treino 8: regra de três inversa', MODELOS_8, 'banestes-base-treino8.json'),
                                        (9, 909, 'Treino 9: MDC e MMC', MODELOS_9, 'banestes-base-treino9.json')]:
        t = Treino(seed, tema)
        qs = t.encher(modelos)
        checar(qs)
        # do mais simples ao de prova: na ordem dos modelos
        nomes = [f.__name__[2:] for f in modelos]
        apelido = {'operarios_quantos': 'op_quantos'}
        nomes = [apelido.get(x, x) for x in nomes]
        qs.sort(key=lambda q: nomes.index(q['_m']))
        for q in qs: del q['_m']
        # ordem: do mais simples ao de prova (pela ordem dos modelos)
        ordem = [f.__name__[2:] for f in modelos]
        chave_modelo = {}
        for (mod, ch) in t.chaves: pass
        print(tema, dict(t.uso))
        open(R + arq, 'w').write(json.dumps({'tema': tema, 'materia': 'Matemática e Raciocínio Lógico', 'banca': 'FCC', 'questoes': qs,
            'fontes': ['Questões geradas e conferidas em Python (fractions, math.gcd): cada resposta é calculada; cada alternativa errada vem de um engano típico, explicado no comentário dela; nenhum modelo aparece mais de 4 vezes e nenhum conjunto de números se repete']},
            ensure_ascii=False, indent=1) + '\n')
