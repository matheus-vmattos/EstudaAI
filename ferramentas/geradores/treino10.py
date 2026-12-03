"""Treino 10: direta ou inversa? Tudo misturado, para treinar a DECISÃO antes da
conta. As mesmas grandezas aparecem nos dois tipos (operários com a obra fixa x
operários com o prazo fixo): só o que fica fixo decide. Ordem embaralhada sem
blocos (no máximo 3 do mesmo tipo seguidas, nunca o mesmo contexto colado)."""
from caminhos import CONTEUDO
import sys, json, random
from fractions import Fraction as F
from collections import Counter
import treino2 as t2
from treino_base import dec, mil, reais, LETRAS
t2.CAP = 2

T_DIR, T_INV, T_FIXO, T_MONTA = 'Regra de três direta', 'Regra de três inversa', 'O que fica fixo', 'Montar a conta'
E_TIPO = 'Como você decide, antes de qualquer conta, se uma regra de três é direta ou inversa? Dê um exemplo de cada com as mesmas grandezas (por exemplo, operários).'
E_FIXO = 'Por que descobrir o que fica fixo no enunciado decide se a proporção é direta ou inversa? Explique com um exemplo seu.'
E_MONTA = 'Por que a conta da inversa é diferente da conta da direta? Explique usando a ideia de que, na inversa, o produto das duas grandezas fica constante.'
C_TIPO = 'Antes da conta, ache o que fica FIXO. Serviço/total fixo e se pergunta o tempo ou a parte de cada um → inversa (o produto é constante). Tempo/preço unitário fixo e se pergunta a produção ou o total → direta (a razão é constante).'

# (id, tipo, enunciado com {a} {b} {x}, o que fica fixo, g1 plural, g1 singular, unidade de g2, sentido, faixas a/b, faixa x, formato)
CTX = [
 ('muro', 'inv', '{a} operários levantam um muro em {x} dias. Com {b} operários, no mesmo ritmo, o mesmo muro fica pronto em quantos dias?', 'o muro (o serviço é o mesmo)', 'operários', 'operário', 'dias', 'mais operários terminam o mesmo muro em MENOS dias', (2, 12), (4, 40), 'n'),
 ('piso', 'dir', 'Em 10 dias de trabalho, {a} operários assentam {x} m² de piso. No mesmo prazo e no mesmo ritmo, {b} operários assentam quantos m²?', 'o prazo (10 dias)', 'operários', 'operário', 'm²', 'no mesmo prazo, mais operários assentam MAIS piso', (2, 12), (40, 600), 'n'),
 ('lote', 'inv', '{a} máquinas iguais embalam um lote de pedidos em {x} minutos. Em quantos minutos {b} dessas máquinas embalam o mesmo lote?', 'o lote (o serviço é o mesmo)', 'máquinas', 'máquina', 'minutos', 'mais máquinas terminam o mesmo lote em MENOS tempo', (2, 10), (30, 400), 'n'),
 ('cxhora', 'dir', '{a} máquinas iguais embalam {x} caixas por hora. Quantas caixas por hora embalam {b} dessas máquinas?', 'o tempo (1 hora)', 'máquinas', 'máquina', 'caixas', 'na mesma hora, mais máquinas embalam MAIS caixas', (2, 10), (60, 900), 'n'),
 ('trajeto', 'inv', 'A {a} km/h, um ônibus faz um trajeto em {x} minutos. A {b} km/h, o mesmo trajeto leva quantos minutos?', 'a distância (o trajeto é o mesmo)', 'km/h de velocidade', 'km/h', 'minutos', 'mais rápido, o mesmo trajeto leva MENOS tempo', (30, 120), (20, 240), 'n'),
 ('distancia', 'dir', 'Em um mesmo intervalo de tempo, um carro a {a} km/h percorre {x} km. No mesmo intervalo, a {b} km/h, percorre quantos km?', 'o tempo de viagem', 'km/h de velocidade', 'km/h', 'km', 'no mesmo tempo, mais rápido percorre MAIS distância', (30, 120), (30, 400), 'n'),
 ('tanque', 'inv', 'Com {a} torneiras iguais abertas, um tanque enche em {x} minutos. Com {b} dessas torneiras, o mesmo tanque enche em quantos minutos?', 'o tanque (o volume é o mesmo)', 'torneiras', 'torneira', 'minutos', 'mais torneiras enchem o mesmo tanque em MENOS tempo', (2, 8), (20, 300), 'n'),
 ('litros', 'dir', 'Em 1 hora, {a} torneiras iguais despejam {x} litros de água. Em 1 hora, {b} dessas torneiras despejam quantos litros?', 'o tempo (1 hora)', 'torneiras', 'torneira', 'litros', 'na mesma hora, mais torneiras despejam MAIS água', (2, 8), (60, 900), 'n'),
 ('estoque', 'inv', 'Um estoque de ração alimenta {a} cavalos durante {x} dias. O mesmo estoque alimentaria {b} cavalos durante quantos dias?', 'o estoque de ração', 'cavalos', 'cavalo', 'dias', 'mais cavalos comem o mesmo estoque em MENOS dias', (2, 12), (6, 90), 'n'),
 ('consumo', 'dir', '{a} cavalos comem, juntos, {x} kg de ração por dia. Quantos kg por dia comem {b} cavalos iguais?', 'o tempo (1 dia) e o quanto cada cavalo come', 'cavalos', 'cavalo', 'kg', 'mais cavalos comem MAIS ração por dia', (2, 12), (12, 240), 'n'),
 ('presente', 'inv', 'O presente de um colega custou um valor fixo. Dividido entre {a} amigos, cada um pagou R$ {x},00. Se fosse dividido entre {b} amigos, cada um pagaria', 'o preço do presente', 'amigos', 'amigo', 'reais', 'mais amigos dividindo o mesmo valor, cada um paga MENOS', (2, 12), (10, 120), 'r'),
 ('ingresso', 'dir', 'Todos os ingressos de um show custam o mesmo. {a} ingressos custam R$ {x},00. Quanto custam {b} ingressos?', 'o preço de cada ingresso', 'ingressos', 'ingresso', 'reais', 'mais ingressos custam MAIS no total', (2, 12), (40, 900), 'r'),
 ('fila', 'inv', '{a} atendentes, no mesmo ritmo, zeram uma fila de clientes em {x} minutos. {b} atendentes zeram a mesma fila em quantos minutos?', 'a fila (o número de clientes é o mesmo)', 'atendentes', 'atendente', 'minutos', 'mais atendentes zeram a mesma fila em MENOS tempo', (2, 10), (20, 300), 'n'),
 ('clientes', 'dir', 'Em uma hora, {a} atendentes atendem {x} clientes. No mesmo ritmo, em uma hora, {b} atendentes atendem quantos clientes?', 'o tempo (1 hora)', 'atendentes', 'atendente', 'clientes', 'na mesma hora, mais atendentes atendem MAIS clientes', (2, 10), (12, 240), 'n'),
 ('verba', 'inv', 'Com a verba do mês, um setor compra {x} pastas a R$ {a},00 cada. Se a pasta custar R$ {b},00, a mesma verba compra quantas pastas?', 'a verba', 'reais de preço', 'real', 'pastas', 'mais cara a pasta, a mesma verba compra MENOS pastas', (2, 15), (10, 120), 'n'),
 ('salario', 'dir', 'Um técnico ganha por hora trabalhada. Em {a} horas, recebe R$ {x},00. Em {b} horas, recebe', 'o valor de cada hora', 'horas', 'hora', 'reais', 'mais horas trabalhadas rendem MAIS dinheiro', (2, 12), (40, 900), 'r'),
 ('caixas', 'inv', 'Uma carga é embalada em {x} caixas com {a} kg cada. Se cada caixa levar {b} kg, a mesma carga precisará de quantas caixas?', 'a carga total (o peso é o mesmo)', 'kg por caixa', 'kg', 'caixas', 'caixas mais pesadas: a mesma carga precisa de MENOS caixas', (2, 15), (6, 120), 'n'),
 ('km', 'dir', 'Um carro de consumo constante roda {x} km com {a} litros de gasolina. Com {b} litros, roda quantos km?', 'o consumo do carro (km por litro)', 'litros', 'litro', 'km', 'mais combustível roda MAIS quilômetros', (2, 12), (20, 600), 'n'),
]
TWIN = {'muro': 'piso', 'piso': 'muro', 'lote': 'cxhora', 'cxhora': 'lote', 'trajeto': 'distancia', 'distancia': 'trajeto', 'tanque': 'litros', 'litros': 'tanque',
        'estoque': 'consumo', 'consumo': 'estoque', 'presente': 'ingresso', 'ingresso': 'presente', 'fila': 'clientes', 'clientes': 'fila', 'verba': 'salario', 'salario': 'verba', 'caixas': 'km', 'km': 'caixas'}
POR_ID = {c[0]: c for c in CTX}
RESUMO = {'muro': 'operários levantando o MESMO muro', 'piso': 'operários trabalhando no MESMO prazo de 10 dias',
          'lote': 'máquinas embalando o MESMO lote', 'cxhora': 'máquinas embalando caixas POR HORA',
          'trajeto': 'velocidade num MESMO trajeto', 'distancia': 'velocidade num MESMO tempo de viagem',
          'tanque': 'torneiras enchendo o MESMO tanque', 'litros': 'torneiras despejando água em 1 HORA',
          'estoque': 'cavalos e o MESMO estoque de ração', 'consumo': 'cavalos e a ração POR DIA',
          'presente': 'amigos dividindo o MESMO presente', 'ingresso': 'ingressos de MESMO preço cada',
          'fila': 'atendentes zerando a MESMA fila', 'clientes': 'atendentes atendendo clientes EM 1 HORA',
          'verba': 'preço e quantidade com a MESMA verba', 'salario': 'horas trabalhadas com o MESMO valor por hora',
          'caixas': 'kg por caixa com a MESMA carga', 'km': 'litros e km com o MESMO consumo'}
NOME = {'dir': 'DIRETA', 'inv': 'INVERSA'}

def numeros(p, c):
    _, tipo, _, _, _, _, _, _, (lo, hi), (xlo, xhi), _ = c
    passo = 10 if lo >= 30 else 1  # velocidades de 10 em 10 km/h
    a, b = p.rng.sample(range(lo, hi + 1, passo), 2)
    x = p.rng.randint(xlo, xhi)
    y = F(x * b, a) if tipo == 'dir' else F(x * a, b)
    oposta = F(x * a, b) if tipo == 'dir' else F(x * b, a)
    if y.denominator != 1 or oposta.denominator != 1 or y == x: return None
    return a, b, x, y, oposta

def fmt_de(c):
    return t2.imil if c[10] == 'n' else reais

def k1(p, c):
    cid, tipo, enun, fixo, g1, g1s, u, sentido, *_ = c
    r = numeros(p, c)
    if not r: return
    a, b, x, y, op = r
    fmt = fmt_de(c)
    um = F(x, a)
    if tipo == 'dir':
        arm = [(op, f'{x} × {a} ÷ {b}: é a conta da regra INVERSA. Mas aqui o que fica fixo é {fixo}: {sentido}.'),
               (um, f'{x} ÷ {a} = {dec(um) if (um * 100).denominator == 1 else um} é o valor de 1 {g1s}; faltou multiplicar por {b}.'),
               (x * b, f'{x} × {b}: esqueceu de dividir por {a} (o dado é de {a} {g1}, não de 1).'),
               (x + (b - a), f'{x} {"+" if b > a else "−"} {abs(b - a)}: proporção é multiplicação, não soma da diferença.'),
               (x, f'{fmt(x)} é a situação inicial; com {b} {g1} o valor muda.')]
        conta = [f'Direta: valor de 1 {g1s} = {x} ÷ {a} = {dec(um) if (um * 100).denominator == 1 else f"{x}/{a}"}; com {b}: × {b} = {fmt(y)}.',
                 f'(Atalho: {x} × {b} ÷ {a} = {fmt(y)}.)']
    else:
        arm = [(op, f'{x} × {b} ÷ {a}: é a conta da regra DIRETA. Mas aqui o que fica fixo é {fixo}: {sentido}.'),
               (x * a, f'{a} × {x} = {mil(x * a)} é o total fixo (o produto), não a resposta: falta dividir por {b}.'),
               (x + (a - b), f'{x} {"+" if a > b else "−"} {abs(a - b)}: proporção é multiplicação, não soma da diferença.'),
               (x, f'{fmt(x)} é a situação inicial; com {b} {g1} o valor muda.'),
               (F(x, b), f'{x} ÷ {b}: dividiu pela nova quantidade, mas esqueceu o total fixo ({a} × {x}); multiplique por {a} antes.')]
        conta = [f'Inversa: o produto fica constante. {a} × {x} = {mil(x * a)}.',
                 f'Com {b}: {mil(x * a)} ÷ {b} = {fmt(y)}.']
    p.num(f'k1-{cid}', (a, b, x), T_DIR if tipo == 'dir' else T_INV, enun.format(a=a, b=b, x=x), y, arm, fmt,
          [f'1. O que fica fixo? {fixo[0].upper() + fixo[1:]}.',
           f'2. Então {sentido}: regra {NOME[tipo]}.'] + [f'3. {conta[0]}'] + ([f'   {conta[1]}'] if len(conta) > 1 else []) +
          [f'4. Teste do absurdo: {"mais" if b > a else "menos"} {g1} ({a} → {b}) deu {"mais" if (y > x) else "menos"} {u} ({fmt(x)} → {fmt(y)}). Faz sentido. ✔',
           f'Compare: com {RESUMO[TWIN[cid]]}, o fixo é {POR_ID[TWIN[cid]][3]}, e a regra é {NOME[POR_ID[TWIN[cid]][1]]}. Mesmas grandezas, outro fixo, outra regra.'],
          C_TIPO, E_TIPO, 'interpretar')

def pergunta(enun):
    return enun if enun.endswith('?') else enun + ' quanto?'

def k2(p, c):
    cid, tipo, enun, fixo, g1, g1s, u, sentido, *_ = c
    enun = pergunta(enun)
    r = numeros(p, c)
    if not r: return
    a, b, x, y, op = r
    tw = POR_ID[TWIN[cid]]
    outro = 'inversa' if tipo == 'dir' else 'direta'
    certa = f'{fixo[0].upper() + fixo[1:]}; por isso a proporção é {"direta" if tipo == "dir" else "inversa"}.'
    erradas = [(f'{fixo[0].upper() + fixo[1:]}; por isso a proporção é {outro}.', f'O fixo está certo, mas o tipo não: {sentido}.'),
               (f'{tw[3][0].upper() + tw[3][1:]}; por isso a proporção é {"direta" if tw[1] == "dir" else "inversa"}.', f'Isso vale para {RESUMO[TWIN[cid]]}. Aqui o que não muda é {fixo}.'),
               (f'O número de {g1}; por isso a proporção é direta.', f'O número de {g1} MUDA ({a} → {b}): é justamente a grandeza que varia.'),
               ('Nada fica fixo; por isso não é regra de três.', f'Fica, sim: {fixo}. É ele que permite a regra de três.'),
               (f'A resposta ({u}); por isso a proporção é {outro}.', f'A resposta é o que se procura, e ela muda; o fixo é {fixo}.')]
    p.txt(f'k2-{cid}', (a, b, x), T_FIXO, enun.format(a=a, b=b, x=x) + ' Antes de calcular: o que permanece fixo nessa situação e qual é o tipo de proporção?',
          certa, erradas,
          [f'Leia o que NÃO muda entre as duas situações: {fixo}.',
           f'Com isso fixo, {sentido}: proporção {"direta" if tipo == "dir" else "inversa"}.',
           f'Só depois disso vem a conta (dá {fmt_de(c)(y)}).'],
          C_TIPO, E_FIXO, 'interpretar')

def k3(p, c):
    cid, tipo, enun, fixo, g1, g1s, u, sentido, *_ = c
    enun = pergunta(enun)
    r = numeros(p, c)
    if not r: return
    a, b, x, y, op = r
    certa = f'{x} × {b} ÷ {a}' if tipo == 'dir' else f'{x} × {a} ÷ {b}'
    oposta = f'{x} × {a} ÷ {b}' if tipo == 'dir' else f'{x} × {b} ÷ {a}'
    erradas = [(oposta, f'É a conta da regra {"INVERSA" if tipo == "dir" else "DIRETA"}. Aqui o fixo é {fixo}: {sentido}.'),
               (f'{x} × {a} × {b}', 'Multiplicar tudo não é regra de três: uma das grandezas divide.'),
               (f'{x} + {b} − {a}', 'Somar a diferença não é proporção.'),
               (f'({x} + {a}) ÷ {b}', 'Mistura valores de grandezas diferentes numa soma; não é proporção.')]
    p.txt(f'k3-{cid}', (a, b, x), T_MONTA, enun.format(a=a, b=b, x=x) + ' Sem fazer a conta: qual expressão dá a resposta?',
          certa, erradas,
          [f'O fixo é {fixo}: {sentido}, regra {NOME[tipo]}.',
           ('Direta: a RAZÃO é constante. Valor de 1 = ' + f'{x} ÷ {a}; para {b}: {x} ÷ {a} × {b} = {x} × {b} ÷ {a}.') if tipo == 'dir' else
           ('Inversa: o PRODUTO é constante. ' + f'{a} × {x} = {b} × ?, então ? = {x} × {a} ÷ {b}.'),
           f'Resultado: {fmt_de(c)(y)}.'],
          C_TIPO, E_MONTA, 'interpretar')

if __name__ == '__main__':
    p = t2.Treino(1010, 'Treino 10: direta ou inversa?')
    cota = {k1: 26, k2: 8, k3: 6}
    feitas = Counter()
    t = 0
    while not p.cheia():
        t += 1; assert t < 200000, (len(p.qs), feitas)
        k = p.rng.choice([k for k in cota if feitas[k] < cota[k]])
        tipos_ok = [tp for tp in ('dir', 'inv') if feitas[(k, tp)] < (cota[k] + 1) // 2]
        c = p.rng.choice([c for c in CTX if c[1] in tipos_ok])
        n0 = len(p.qs); k(p, c)
        if len(p.qs) > n0:
            feitas[k] += 1; feitas[(k, c[1])] += 1
            p.qs[-1]['_tipo'] = c[1]; p.qs[-1]['_ctx'] = c[0]
    qs = p.qs
    t2.checar(qs)
    # ordem: embaralha até não ter bloco (máx. 3 do mesmo tipo seguidas, nunca o mesmo contexto colado,
    # e também não alternar certinho mais de 3 vezes)
    rng = random.Random(77)
    while True:
        rng.shuffle(qs)
        tipos = [q['_tipo'] for q in qs]
        run = max(len(s) for s in ''.join('d' if x == 'dir' else 'i' for x in tipos).replace('di', 'd i').replace('id', 'i d').split())
        colado = any(qs[i]['_ctx'] == qs[i + 1]['_ctx'] for i in range(len(qs) - 1))
        alterna = any(all(tipos[j] != tipos[j + 1] for j in range(i, i + 4)) for i in range(len(qs) - 4))
        if run <= 3 and not colado and not alterna: break
    for q in qs: del q['_m'], q['_tipo'], q['_ctx']
    print(Counter(q['topico'] for q in qs), Counter(q['gabarito'] for q in qs))
    print(''.join('D' if q['topico'] == T_DIR else 'I' if q['topico'] == T_INV else 'f' if q['topico'] == T_FIXO else 'm' for q in qs))
    json.dump({'tema': 'Treino 10: direta ou inversa?', 'materia': 'Matemática e Raciocínio Lógico', 'banca': 'FCC', 'questoes': qs,
               'fontes': ['Questões geradas e conferidas em Python (fractions): cada resposta e cada armadilha são calculadas; os mesmos tipos de grandeza aparecem nos dois sentidos, e a ordem foi sorteada sem blocos (no máximo 3 do mesmo tipo seguidas)']},
              open(CONTEUDO + 'banestes-base-treino10.json', 'w'), ensure_ascii=False, indent=1)
