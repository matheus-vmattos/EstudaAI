"""Prova Banestes TB 2026 · modelo 2 (12/12): diagnóstico completo no formato do
edital (FCC, 70 questões, 4 h). Uma questão por item do edital, em ângulos
diferentes da prova modelo 1. Pedido do dono: "uma prova completa de nível
médio FCC para avaliar o que preciso estudar urgentemente; só o que é edital".
Fatos de norma: os mesmos já conferidos no texto da norma para as anotações
publicadas (fontes listadas abaixo) e os conferidos nesta sessão. Contas em
Python (Fraction). Rodar desta pasta."""
import json, random, itertools, datetime as dt, math
from fractions import Fraction as F
from collections import Counter
from caminhos import CONTEUDO

rng = random.Random(1212)
HOJE = '2026-12-12'
TEMA = 'Prova Banestes TB 2026 · modelo 2 (70 questões)'
PORT, MRL, ATU, ETI = 'Português', 'Matemática e Raciocínio Lógico', 'Atualidades do Mercado Financeiro', 'Ética, Compliance e ESG'
BANC, MF, EST, INF, VEN = ('Conhecimentos Bancários', 'Matemática Financeira', 'Probabilidade e Estatística',
                           'Informática e Comportamentos Digitais', 'Vendas, Negociação e Atendimento')

def num(x):
    x = F(x)
    if x.denominator == 1: return f'{x.numerator:,}'.replace(',', '.')
    return f'{float(x):,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.').rstrip('0').rstrip(',')
def brl(x):
    return 'R$ ' + f'{float(F(x)):,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
def pct(x):
    return num(F(x) * 100) + '%'

QS = []
def Q(materia, topico, enun, certa, erradas, resol, conceito, fmt=num):
    """numérica: a certa e as erradas (valor, motivo); a letra sai da ordem crescente"""
    vistos, pool = {F(certa)}, []
    for v, c in erradas:
        if F(v) not in vistos: pool.append((F(v), c)); vistos.add(F(v))
    assert len(pool) >= 4, enun
    QS.append({'num': True, 'certa': F(certa), 'pool': pool, 'fmt': fmt, 'enunciado': enun, 'resolucao': resol,
               'topico': topico, 'conceito': conceito, 'materia': materia})
def QT(materia, topico, enun, alts, resol, conceito):
    """texto: [(alternativa, comentário)], a primeira é a certa"""
    assert len(alts) == 5 and len({a for a, _ in alts}) == 5, enun
    QS.append({'texto': True, 'enunciado': enun, 'alts': alts, 'resolucao': resol, 'topico': topico,
               'conceito': conceito, 'materia': materia})

# =====================================================================
# PORTUGUÊS (10) — texto original + norma-padrão
# =====================================================================
TEXTO = """Minha avó guardava o dinheiro da casa numa lata de biscoitos, no alto do armário. Nos anos de inflação alta, porém, a lata era um mau lugar para economias: o que sobrava no fim do mês valia menos no começo do outro. Os preços mudavam tanto que os funcionários dos supermercados passavam o dia remarcando etiquetas, e quem recebia o salário corria às compras antes que ele encolhesse.
Hoje a lata virou enfeite. O dinheiro, que antes cabia na mão, ganhou asas: atravessa a cidade em segundos, de um celular a outro, a qualquer hora. A mudança trouxe conforto, mas cobra um preço que nem sempre aparece na tela. Quando pagar fica fácil demais, gastar também fica, e muitos só percebem o tamanho da conta quando ela chega.
Não se trata de ter saudade da lata. Ainda assim, ela ensinava uma coisa que os aplicativos raramente ensinam: o dinheiro tem peso. Quem o via diminuir dentro de casa sabia exatamente quanto ainda podia gastar. Recuperar essa noção, agora que as moedas são números numa tela, é tarefa da educação financeira, a qual não depende de tecnologia, mas de hábito."""
APOIO = 'Leia o texto:\n\n' + TEXTO + '\n\n'
C_TXT = 'Na interpretação, responda pelo que o texto diz, não pelo que você acha: cada alternativa tem de caber nas palavras do autor.'
QT(PORT, 'Compreensão e interpretação de textos', APOIO + 'Depreende-se do texto que o autor',
   [('reconhece as vantagens dos pagamentos digitais, mas alerta que a facilidade de pagar pode esconder o quanto se gasta.', 'Certa: "A mudança trouxe conforto, mas cobra um preço" e "Quando pagar fica fácil demais, gastar também fica".'),
    ('defende a volta ao uso do dinheiro em espécie guardado em casa.', 'O autor nega isso: "Não se trata de ter saudade da lata".'),
    ('considera a tecnologia a principal responsável pelo endividamento das famílias.', 'Ele diz que a educação financeira "não depende de tecnologia, mas de hábito"; não culpa a tecnologia.'),
    ('afirma que a inflação alta ajudava as famílias a economizar.', 'É o contrário: na inflação alta a lata "era um mau lugar para economias".'),
    ('sustenta que os aplicativos substituem a educação financeira.', 'Ele diz que os aplicativos "raramente ensinam" a noção de que o dinheiro tem peso.')],
   'O texto compara o tempo da lata de biscoitos ao do dinheiro digital: reconhece o conforto ("A mudança trouxe conforto"), mas aponta o risco ("cobra um preço que nem sempre aparece na tela") e conclui que a solução é educação financeira, que depende de hábito.', C_TXT)
QT(PORT, 'Relação do texto com seu contexto histórico', APOIO + 'A referência aos funcionários que "passavam o dia remarcando etiquetas" (1º parágrafo) remete a um período em que',
   [('os preços subiam com tanta rapidez que o dinheiro perdia valor de um dia para outro.', 'Certa: o parágrafo fala dos "anos de inflação alta", em que o que sobrava "valia menos no começo do outro" mês.'),
    ('os supermercados haviam sido proibidos de exibir preços nas mercadorias.', 'O texto não fala em proibição; fala em preços que mudavam.'),
    ('os salários eram reajustados diariamente, o que tornava as compras desnecessárias.', 'Ao contrário: quem recebia "corria às compras antes que ele encolhesse".'),
    ('os pagamentos digitais tinham substituído o dinheiro em espécie.', 'O pagamento digital é o tempo de "hoje", no 2º parágrafo.'),
    ('o comércio vivia um período de preços congelados e estáveis.', 'Preços estáveis não exigiriam remarcar etiquetas o dia todo.')],
   'O contexto histórico está no próprio parágrafo: "Nos anos de inflação alta (...) o que sobrava no fim do mês valia menos no começo do outro". Remarcar etiquetas o dia inteiro é a imagem da alta rápida dos preços.', C_TXT)
QT(PORT, 'Conectivos', APOIO + 'Sem prejuízo do sentido, a expressão "Ainda assim", que inicia o segundo período do 3º parágrafo, pode ser substituída por',
   [('Mesmo assim', 'Certa: as duas indicam que algo vale apesar do que foi dito antes (concessão).'),
    ('Por isso', '"Por isso" indica conclusão/consequência: o sentido mudaria.'),
    ('Desse modo', '"Desse modo" indica conclusão ou modo, não oposição.'),
    ('Por exemplo', 'Introduziria exemplo, não contraste.'),
    ('Em seguida', 'Indicaria tempo (sequência).')],
   'Antes: "Não se trata de ter saudade da lata." Depois: "Ainda assim, ela ensinava uma coisa...". Apesar de não haver saudade, a lata tinha um mérito: é a ideia de concessão/oposição. Equivalentes: mesmo assim, apesar disso, contudo.', 'Ache a relação de sentido trocando pelo conectivo-modelo: mas (oposição), embora (concessão), portanto (conclusão), porque (causa).')
QT(PORT, 'Pronomes', APOIO + 'No trecho "é tarefa da educação financeira, a qual não depende de tecnologia, mas de hábito" (3º parágrafo), o pronome "a qual" retoma',
   [('"educação financeira".', 'Certa: é a educação financeira que "não depende de tecnologia, mas de hábito".'),
    ('"essa noção".', '"Noção" vem antes, mas o pronome está colado a "educação financeira", o antecedente.'),
    ('"tarefa".', 'Quem não depende de tecnologia é a educação financeira, não a tarefa.'),
    ('"tela".', 'Não faz sentido a tela "não depender de tecnologia".'),
    ('"lata".', 'A lata aparece no período anterior.')],
   'O relativo "a qual" (feminino singular) retoma o termo imediatamente anterior que concorda com ele e completa o sentido: a educação financeira, que depende de hábito.', 'Pronome relativo retoma o antecedente: teste trocando o pronome pelo nome ("a educação financeira não depende de tecnologia").')
QT(PORT, 'Denotação, conotação e figuras de linguagem', APOIO + 'Em "O dinheiro, que antes cabia na mão, ganhou asas" (2º parágrafo), a expressão "ganhou asas" foi empregada em sentido',
   [('conotativo, sugerindo que o dinheiro passou a circular com rapidez e facilidade.', 'Certa: é uma metáfora; o próprio texto explica: "atravessa a cidade em segundos".'),
    ('denotativo, pois o dinheiro digital passou a ser transportado por via aérea.', 'O sentido não é literal.'),
    ('denotativo, indicando que o dinheiro perdeu valor com a inflação.', 'Não é literal e não fala de perda de valor.'),
    ('conotativo, sugerindo que o dinheiro passou a ser guardado em lugares altos.', 'O "alto do armário" era o lugar da lata, no passado.'),
    ('irônico, indicando que o dinheiro digital é menos seguro que o físico.', 'Não há ironia nem comparação de segurança.')],
   'Denotação = sentido literal; conotação = sentido figurado. "Ganhou asas" é metáfora: o dinheiro não voa de verdade, mas circula depressa ("atravessa a cidade em segundos, de um celular a outro").', 'Conotação é o sentido figurado (metáfora, comparação implícita); denotação é o sentido do dicionário.')
QT(PORT, 'Emprego do sinal indicativo de crase', 'O sinal indicativo de crase está empregado corretamente em:',
   [('O gerente referiu-se às metas do trimestre na reunião.', 'Certa: "referir-se A" + "AS metas" = às.'),
    ('O cliente começou à pagar as parcelas em dia.', 'Não há crase antes de verbo ("a pagar").'),
    ('A agência fica à duas quadras da praça.', 'Antes de numeral sem artigo não há crase: "a duas quadras".'),
    ('Entregou o relatório à ele no fim do dia.', 'Não há crase antes de pronome pessoal ("a ele").'),
    ('O atendimento vai de segunda à sexta-feira.', 'Com "de... a" sem artigo, não há crase ("de segunda a sexta"); com artigo seria "da segunda à sexta".')],
   'Crase = preposição "a" + artigo "a(s)". Exige um termo que peça a preposição (referir-se a) e uma palavra feminina com artigo (as metas). Não há crase antes de verbo, de pronome pessoal e de numeral sem artigo; em "de... a" sem artigo também não.', 'Crase: preposição "a" + artigo "a". Nunca antes de verbo, pronome pessoal (ele, ela) e masculino; em "de... a" sem artigo, não há crase.')
QT(PORT, 'Concordância nominal e verbal', 'A frase em que a concordância verbal está de acordo com a norma-padrão é:',
   [('Fazia dois anos que a agência não reformava o salão.', 'Certa: "fazer" indicando tempo decorrido é impessoal e fica no singular.'),
    ('Haviam muitas reclamações sobre o novo aplicativo.', '"Haver" no sentido de existir é impessoal: "Havia muitas reclamações".'),
    ('Existe, entre os clientes, opiniões diferentes sobre a tarifa.', '"Existir" concorda com o sujeito: "Existem opiniões".'),
    ('Fazem três meses que o cartão foi bloqueado.', '"Fazer" (tempo) é impessoal: "Faz três meses".'),
    ('Os relatórios que foi enviado ontem estavam incompletos.', '"Que" retoma "os relatórios": "foram enviados".')],
   'Verbos impessoais ficam na 3ª pessoa do singular: "haver" no sentido de existir e "fazer" indicando tempo decorrido. Já "existir" é pessoal e concorda com o sujeito ("existem opiniões").', 'Haver (= existir) e fazer (tempo) são impessoais: singular. Existir concorda com o sujeito.')
QT(PORT, 'Regência nominal e verbal', 'A regência verbal está de acordo com a norma-padrão em:',
   [('O cliente preferiu o débito automático ao boleto.', 'Certa: "preferir uma coisa A outra".'),
    ('O cliente prefere mais o aplicativo do que a agência.', '"Preferir" não admite "mais" nem "do que": "prefere o aplicativo à agência".'),
    ('Os funcionários assistiram o treinamento sobre fraudes.', 'No sentido de ver, "assistir" pede "a": "assistiram ao treinamento".'),
    ('O banco informou aos clientes de que a tarifa mudaria.', 'Informar algo a alguém ("informou aos clientes que") ou alguém de algo ("informou os clientes de que"); não as duas preposições.'),
    ('Ele aspira o cargo de gerente desde o ano passado.', 'No sentido de desejar, "aspirar" pede "a": "aspira ao cargo".')],
   'Preferir: preferir X A Y (sem "mais", sem "do que"). Assistir (ver) e aspirar (desejar) pedem a preposição "a". Informar: algo A alguém ou alguém DE algo.', 'Regência: preferir algo A outra coisa; assistir A (ver); aspirar A (desejar); informar algo a alguém ou alguém de algo.')
QT(PORT, 'Pontuação', 'A frase corretamente pontuada é:',
   [('Os clientes que usam o aplicativo recebem os avisos de vencimento por mensagem.', 'Certa: oração restritiva sem vírgulas e nenhuma vírgula entre sujeito e verbo.'),
    ('Os clientes, recebem os avisos de vencimento por mensagem.', 'Não se separa o sujeito do verbo por vírgula.'),
    ('O gerente explicou, aos clientes as novas regras do cartão.', 'Não se separa o verbo do complemento; o "aos clientes" não está deslocado.'),
    ('Ontem à tarde o banco, divulgou o novo calendário.', 'A vírgula separa o sujeito ("o banco") do verbo.'),
    ('A educação financeira depende de hábito e, de informação clara.', 'Não há motivo para vírgula depois de "e" aqui.')],
   'Regra de ouro: não se põe vírgula entre sujeito e verbo nem entre verbo e complemento na ordem direta. "Que usam o aplicativo" restringe quais clientes; por isso fica sem vírgulas.', 'Na ordem direta (sujeito + verbo + complemento) não há vírgula; oração adjetiva restritiva fica sem vírgulas.')
QT(PORT, 'Vozes do verbo', 'Transpondo-se para a voz passiva analítica a frase "O banco renovou os contratos dos clientes", a forma verbal resultante é:',
   [('foram renovados', 'Certa: "Os contratos dos clientes foram renovados pelo banco".'),
    ('foi renovado', 'O novo sujeito é "os contratos" (plural): "foram renovados".'),
    ('renovaram-se', 'Essa é a passiva SINTÉTICA (com o pronome se); a questão pede a analítica (ser + particípio).'),
    ('eram renovados', 'Mudou o tempo: "renovou" (pretérito perfeito) vira "foram", não "eram" (imperfeito).'),
    ('serão renovados', 'Mudou o tempo para o futuro.')],
   'Na passiva analítica, o objeto ("os contratos dos clientes") vira sujeito; o verbo vira ser + particípio, no MESMO tempo do original: "renovou" (pretérito perfeito) → "foram renovados". O sujeito antigo vira agente: "pelo banco".', 'Voz passiva analítica: ser (no tempo do verbo original) + particípio, concordando com o novo sujeito.')

# =====================================================================
# MATEMÁTICA E RACIOCÍNIO LÓGICO (10)
# =====================================================================
# M1 associação: verifica solução única por força bruta
P_ = ['Ana', 'Bruno', 'Carla']; PROD = ['CDB', 'LCI', 'poupança']; CID = ['Vitória', 'Serra', 'Vila Velha']
sols = []
for pr in itertools.permutations(PROD):
    for ci in itertools.permutations(CID):
        d = {p: (pr[i], ci[i]) for i, p in enumerate(P_)}
        if not all(d[p][1] == 'Serra' for p in P_ if d[p][0] == 'LCI'): continue
        if d['Bruno'][1] == 'Serra' or d['Bruno'][0] == 'poupança': continue
        if d['Carla'][1] != 'Vila Velha': continue
        sols.append(d)
assert len(sols) == 1 and sols[0]['Carla'] == ('poupança', 'Vila Velha') and sols[0]['Ana'] == ('LCI', 'Serra')
QT(MRL, 'Estrutura lógica de relações', 'Ana, Bruno e Carla moram em cidades diferentes (Vitória, Serra e Vila Velha) e cada um aplicou em um produto diferente (CDB, LCI e poupança). Sabe-se que:\n• quem aplicou em LCI mora na Serra;\n• Bruno não mora na Serra e não aplicou em poupança;\n• Carla mora em Vila Velha.\nÉ correto concluir que',
   [('Carla aplicou em poupança.', 'Certa: Carla em Vila Velha; Bruno, sem ser da Serra, fica em Vitória; Ana na Serra, com LCI; Bruno não pode poupança → CDB; sobra poupança para Carla.'),
    ('Bruno aplicou em LCI.', 'Quem aplicou em LCI mora na Serra, e Bruno não mora lá.'),
    ('Ana mora em Vitória.', 'Ana mora na Serra (é a única cidade que sobra para ela).'),
    ('Carla aplicou em CDB.', 'O CDB é de Bruno.'),
    ('Ana aplicou em poupança.', 'Ana mora na Serra; quem mora na Serra aplicou em LCI.')],
   'Monte a tabela: Carla = Vila Velha (dado). Bruno não é da Serra → Vitória. Sobra Serra para Ana; quem é da Serra aplicou em LCI → Ana = LCI. Bruno não aplicou em poupança → CDB. Sobra poupança para Carla.', 'Associação lógica: comece pelas certezas, preencha a tabela e use a eliminação.')
seq = [2]
for _ in range(5): seq.append(seq[-1] * 2 + 1)
assert seq == [2, 5, 11, 23, 47, 95]
Q(MRL, 'Sequências (raciocínio sequencial)', 'Na sequência 2, 5, 11, 23, 47, …, mantida a mesma lei de formação, o próximo termo é',
  95, [(71, 'Somou 24 (a diferença anterior); as diferenças dobram: 3, 6, 12, 24, 48.'), (94, 'Só dobrou o 47; falta somar 1.'),
       (96, 'Somou 49; cada termo é o anterior × 2 + 1.'), (141, 'Multiplicou por 3.'), (93, 'Fez 47 × 2 − 1.')],
  'Cada termo é o anterior vezes 2, mais 1: 2→5→11→23→47→47×2+1 = 95. Outro jeito: as diferenças dobram (3, 6, 12, 24), então a próxima é 48 e 47 + 48 = 95.', 'Sequência: teste diferenças e razões; aqui é ×2 + 1.')
# M3 argumento: confere por força bruta em universos pequenos
def vale(conc):
    for n in range(1, 5):
        for G in itertools.product([0, 1], repeat=n):
            for E in itertools.product([0, 1], repeat=n):
                for S in itertools.product([0, 1], repeat=n):
                    if all((not G[i]) or E[i] for i in range(n)) and not any(E[i] and S[i] for i in range(n)):
                        if not conc(G, E, S, n): return False
    return True
assert vale(lambda G, E, S, n: not any(G[i] and S[i] for i in range(n)))
for c in [lambda G, E, S, n: any(S[i] and G[i] for i in range(n)), lambda G, E, S, n: all((not E[i]) or G[i] for i in range(n)),
          lambda G, E, S, n: any(E[i] and S[i] for i in range(n)), lambda G, E, S, n: all((not S[i]) or E[i] for i in range(n))]:
    assert not vale(c)
QT(MRL, 'Argumentação lógica (conclusões válidas)', 'Considere verdadeiras as afirmações:\n• Todo gerente é economista.\n• Nenhum economista é estagiário.\nA partir delas, conclui-se corretamente que',
   [('nenhum gerente é estagiário.', 'Certa: todo gerente está dentro do conjunto dos economistas, que não tem ponto em comum com os estagiários.'),
    ('algum estagiário é gerente.', 'Impossível: gerente é economista, e nenhum economista é estagiário.'),
    ('todo economista é gerente.', 'A primeira afirmação não pode ser invertida: pode haver economista que não é gerente.'),
    ('algum economista é estagiário.', 'Contraria a segunda afirmação.'),
    ('todo estagiário é economista.', 'Contraria a segunda afirmação: nenhum estagiário é economista.')],
   'Diagrama: o círculo dos gerentes fica dentro do dos economistas; o dos estagiários fica fora do dos economistas. Logo, gerentes e estagiários não se tocam: "nenhum gerente é estagiário".', 'Silogismo: desenhe os conjuntos. "Todo A é B" põe A dentro de B; "nenhum B é C" separa B e C.')
d0 = dt.date(2024, 3, 10); d1 = dt.date(2024, 4, 20)
assert d0.weekday() == 6 and d1.weekday() == 5 and (d1 - d0).days == 41
QT(MRL, 'Orientação temporal', 'Em determinado ano, o dia 10 de março caiu em um domingo. Nesse mesmo ano, o dia 20 de abril caiu em',
   [('um sábado.', 'Certa: de 10/3 a 20/4 são 41 dias; 41 = 5 semanas + 6 dias; domingo + 6 = sábado.'),
    ('um domingo.', 'Só seria domingo se a distância fosse múltiplo de 7.'),
    ('uma sexta-feira.', 'Contou 40 dias; março tem 31 dias: de 10 a 31 são 21, mais 20 de abril = 41.'),
    ('uma segunda-feira.', 'Andou 1 dia em vez de 6.'),
    ('uma quinta-feira.', 'Andou 4 dias em vez de 6.')],
   'Conte os dias: de 10 a 31 de março = 21 dias; mais 20 dias de abril = 41 dias. 41 ÷ 7 = 5 semanas e resto 6. Domingo + 6 dias = sábado. (Conferido no calendário de 2024.)', 'Calendário: conte os dias entre as datas, divida por 7 e ande o resto a partir do dia conhecido.')
S = F(1200) / (1 - F(2, 5) - F(1, 3) * (1 - F(2, 5))); assert S == 3000
Q(MRL, 'Frações e operações com frações', 'Uma pessoa gastou 2/5 do salário com aluguel e 1/3 do que restou com alimentação, sobrando R$ 1.200,00. O salário dessa pessoa é',
  S, [(F(1200) / (1 - F(2, 5) - F(1, 3)), 'Tirou 1/3 do salário inteiro; é 1/3 do RESTANTE.'),
      (F(1800), 'Esse é o que restou após o aluguel (3/5 de 3.000), não o salário.'),
      (F(2000), 'Considerou que R$ 1.200 eram 3/5 do salário.'), (F(3600), 'Tratou R$ 1.200 como 1/3 do salário.'), (F(6000), 'Tratou R$ 1.200 como 1/5 do salário.')],
  'Aluguel: 2/5 → restam 3/5. Alimentação: 1/3 de 3/5 = 1/5. Sobra: 3/5 − 1/5 = 2/5 do salário = R$ 1.200 → salário = 1.200 ÷ 2/5 = R$ 3.000,00.', 'Fração "do restante": aplique sobre o que sobrou, não sobre o total.', fmt=brl)
lucro = F(36000); caps = [20, 30, 40]; partes = [lucro * c / sum(caps) for c in caps]; assert partes == [8000, 12000, 16000]
Q(MRL, 'Divisão em partes proporcionais', 'Três sócios investiram R$ 20.000,00, R$ 30.000,00 e R$ 40.000,00 em um negócio e vão dividir um lucro de R$ 36.000,00 em partes diretamente proporcionais ao valor investido. O sócio que investiu mais receberá',
  partes[2], [(F(12000), 'Dividiu igualmente entre os três.'), (F(18000), 'Usou 40/80, esquecendo um dos sócios.'), (F(9000), 'Dividiu por 4.'), (F(14400), 'Usou 40% do lucro.'), (F(24000), 'Dividiu só entre os dois maiores (40/60).')],
  'Soma dos investimentos: 90.000. Constante: 36.000 ÷ 90.000 = 0,4 por real investido. Maior sócio: 40.000 × 0,4 = R$ 16.000,00. (Os outros: 8.000 e 12.000.)', 'Partes diretamente proporcionais: total ÷ soma dos pesos = constante; multiplique cada peso por ela.', fmt=brl)
r = F(240) * F(9, 6) * F(6, 4); assert r == 540
Q(MRL, 'Regra de três composta', 'Em uma agência, 6 caixas atendem 240 clientes em 4 horas. Mantido o mesmo ritmo de cada caixa, 9 caixas atenderão, em 6 horas,',
  r, [(F(360), 'Considerou só uma das grandezas (caixas ou horas).'), (F(160), 'Tratou caixas como inversamente proporcionais.'),
      (F(810), 'Multiplicou por 1,5 três vezes.'), (F(480), 'Somou os aumentos (50% + 50%) em vez de multiplicar.')],
  'Mais caixas → mais clientes (direta); mais horas → mais clientes (direta). 240 × (9/6) × (6/4) = 240 × 1,5 × 1,5 = 540 clientes.', 'Regra de três composta: compare cada grandeza com a incógnita (direta ou inversa) e multiplique as razões.', fmt=lambda v: num(v) + ' clientes')
pf = F(250) * F(12, 10) * F(8, 10); assert pf == 240
Q(MRL, 'Porcentagem: acréscimos e descontos', 'Um produto custava R$ 250,00. Sofreu um aumento de 20% e, depois, um desconto de 20% sobre o novo preço. O preço final é',
  pf, [(F(250), 'Achou que +20% e −20% se anulam; o desconto incide sobre um valor maior.'), (F(200), 'Aplicou só o desconto.'), (F(300), 'Aplicou só o aumento.'),
       (F(245), 'Descontou só 2%.'), (F(260), 'Aumentou 4% em vez de diminuir.')],
  'Fatores: aumento de 20% = × 1,2; desconto de 20% = × 0,8. 250 × 1,2 × 0,8 = 250 × 0,96 = R$ 240,00 (queda de 4%).', 'Variações sucessivas: multiplique os fatores (1 + taxa) ou (1 − taxa); +x% e −x% não se anulam.', fmt=brl)
g = math.gcd(84, 120); assert g == 12 and 84 // g + 120 // g == 17
Q(MRL, 'Múltiplos e divisores', 'Duas fitas, de 84 cm e de 120 cm, serão cortadas em pedaços todos do mesmo tamanho, o maior possível, sem sobra. O número total de pedaços obtidos é',
  17, [(12, 'Esse é o tamanho de cada pedaço (MDC), não a quantidade.'), (34, 'Usou pedaços de 6 cm.'), (10, 'Contou só os pedaços da fita maior.'), (7, 'Contou só os pedaços da fita menor.'), (51, 'Usou pedaços de 4 cm, que não são o maior possível.')],
  'O maior tamanho comum que divide 84 e 120 é o MDC(84, 120) = 12 cm. Pedaços: 84 ÷ 12 = 7 e 120 ÷ 12 = 10 → 17 pedaços.', '"Maior pedaço possível, sem sobra" = MDC; "próximo encontro" = MMC.', fmt=lambda v: num(v) + ' pedaços')
n_c = math.comb(9, 3) - math.comb(5, 3); assert n_c == 74
Q(MRL, 'Contagem: combinações', 'Uma comissão de 3 pessoas será formada a partir de 5 homens e 4 mulheres. O número de comissões com pelo menos uma mulher é',
  n_c, [(84, 'Esse é o total de comissões, sem tirar as só de homens.'), (10, 'Esse é o número de comissões só de homens.'), (40, 'Contou só as comissões com exatamente 1 mulher.'),
        (80, 'Tirou 4 (só mulheres) em vez de 10 (só homens).'), (504, 'Contou a ordem (arranjo).')],
  'Total sem restrição: C(9, 3) = 84. Comissões sem nenhuma mulher (só homens): C(5, 3) = 10. Pelo menos uma mulher = 84 − 10 = 74.', '"Pelo menos um": total menos os casos com nenhum. Comissão: a ordem não importa (combinação).', fmt=lambda v: num(v))

# =====================================================================
# ATUALIDADES DO MERCADO FINANCEIRO (5)
# =====================================================================
QT(ATU, 'Moedas digitais e ativos virtuais', 'Nos termos da Lei nº 14.478/2022 e do Decreto nº 11.563/2023, as prestadoras de serviços de ativos virtuais',
   [('só podem funcionar no País mediante prévia autorização e são disciplinadas e supervisionadas pelo Banco Central do Brasil.', 'Certa: Lei 14.478, art. 2º; Decreto 11.563, art. 2º.'),
    ('dispensam autorização, por operarem exclusivamente pela internet.', 'Dependem de prévia autorização (art. 2º).'),
    ('são supervisionadas pela Susep, por equipararem ativos virtuais a seguros.', 'Quem disciplina e supervisiona é o Banco Central.'),
    ('emitem moeda nacional em formato digital.', 'Moeda nacional não é ativo virtual (art. 3º).'),
    ('negociam apenas pontos de programas de fidelidade.', 'Pontos de fidelidade estão FORA do conceito de ativo virtual.')],
   'Ativo virtual (art. 3º): representação digital de valor negociada ou transferida eletronicamente, para pagamento ou investimento (fora: moeda nacional e estrangeira, moeda eletrônica, pontos de fidelidade, valores mobiliários). Prestadora (art. 5º) só funciona com prévia autorização (art. 2º); o Decreto 11.563/2023 deu ao Banco Central a disciplina e a supervisão.', 'Ativos virtuais: autorização prévia; Banco Central regula e supervisiona as prestadoras (Decreto 11.563/2023).')
QT(ATU, 'Pix e pagamentos instantâneos', 'Segundo o Regulamento do Pix (anexo à Resolução BCB nº 1/2020), pagamento instantâneo é a transferência eletrônica de fundos na qual',
   [('a transmissão da ordem e a disponibilidade dos fundos para o recebedor ocorrem em tempo real, com o serviço disponível 24 horas por dia, em todos os dias do ano.', 'Certa: definição do Regulamento.'),
    ('os fundos ficam disponíveis no dia útil seguinte ao da ordem.', 'Essa seria uma liquidação diferida; no Pix é em tempo real.'),
    ('o serviço funciona apenas em dias úteis, em horário bancário.', 'Funciona 24 horas, todos os dias do ano.'),
    ('a ordem só pode ser iniciada por cartão de crédito.', 'Não há essa restrição na definição.'),
    ('o recebedor precisa ter conta na mesma instituição do pagador.', 'O Pix liga instituições diferentes.')],
   'Regulamento do Pix: pagamento instantâneo é a transferência em que a ordem e a disponibilidade dos fundos ao recebedor ocorrem em tempo real, e o serviço fica disponível 24 horas por dia, todos os dias do ano.', 'Pix: tempo real, 24 horas, 7 dias, o ano todo.')
QT(ATU, 'Educação e inclusão financeira', 'A Estratégia Nacional de Educação Financeira (ENEF), nos termos do Decreto nº 10.393/2020, tem a finalidade de promover a educação',
   [('financeira, securitária, previdenciária e fiscal no País.', 'Certa: art. 1º.'),
    ('apenas financeira, nas escolas públicas de ensino médio.', 'Não é só financeira nem só em escolas.'),
    ('financeira e tributária, exclusivamente para servidores públicos.', 'Não é exclusiva para servidores; e inclui securitária e previdenciária.'),
    ('bancária, sob coordenação exclusiva da Febraban.', 'É política pública; o Fórum (FBEF) reúne órgãos como BCB, CVM, Susep e Previc.'),
    ('previdenciária, sob coordenação exclusiva do INSS.', 'Não é só previdenciária.')],
   'Decreto 10.393/2020, art. 1º: a ENEF promove a educação financeira, securitária, previdenciária e fiscal. O Fórum Brasileiro de Educação Financeira (FBEF) implementa a ENEF e reúne, entre outros, Banco Central, CVM, Susep e Previc (arts. 2º e 3º).', 'ENEF: educação financeira, securitária, previdenciária e fiscal (Decreto 10.393/2020).')
QT(ATU, 'Selic e indicadores', 'A taxa Selic, conforme o Regulamento do Copom (Resolução BCB nº 61/2021), é',
   [('a taxa média ajustada dos financiamentos diários apurados no Sistema Especial de Liquidação e de Custódia para títulos públicos federais.', 'Certa: art. 1º, § 1º.'),
    ('a taxa média dos empréstimos pessoais concedidos pelos bancos comerciais.', 'Não é taxa de empréstimo ao consumidor.'),
    ('o índice oficial de inflação usado no sistema de metas.', 'Isso é o índice de preços (escolhido pelo CMN), não a Selic.'),
    ('a taxa de remuneração mínima garantida da caderneta de poupança.', 'A poupança tem regra própria, que usa a META da Selic como parâmetro.'),
    ('a taxa dos depósitos interbancários entre bancos privados (CDI).', 'O CDI é outra taxa.')],
   'Selic: "taxa média ajustada dos financiamentos diários apurados no Sistema Especial de Liquidação e de Custódia (Selic) para títulos públicos federais" (Res. BCB 61, art. 1º, § 1º). O Copom define a META dessa taxa.', 'Selic = média ajustada dos financiamentos diários com títulos públicos federais no sistema Selic; o Copom define a meta.')
QT(ATU, 'Finanças sustentáveis e ESG', 'A Resolução CMN nº 4.945/2021 trata da Política de Responsabilidade Social, Ambiental e Climática (PRSAC) das instituições financeiras. Para essa norma, considera-se de natureza climática',
   [('a contribuição positiva da instituição para a transição para uma economia de baixo carbono e para a redução dos impactos de eventos climáticos frequentes e severos.', 'Certa: art. 3º, § 1º.'),
    ('o respeito, a proteção e a promoção de direitos e garantias fundamentais e de interesse comum.', 'Essa é a definição de natureza SOCIAL.'),
    ('a preservação e a reparação do meio ambiente, incluindo sua recuperação, quando possível.', 'Essa é a definição de natureza AMBIENTAL.'),
    ('a maximização do lucro da instituição em períodos de seca.', 'Não há essa definição.'),
    ('a previsão do tempo usada na concessão de crédito rural.', 'Não é isso que a norma define.')],
   'Res. CMN 4.945/2021, art. 3º, § 1º: social = direitos e garantias fundamentais e interesse comum; ambiental = preservação e reparação do meio ambiente; climática = transição para economia de baixo carbono e redução dos impactos de eventos climáticos.', 'PRSAC: social (direitos fundamentais), ambiental (preservar e reparar), climático (baixo carbono e eventos extremos).')

# =====================================================================
# ÉTICA, COMPLIANCE E ESG (5)
# =====================================================================
QT(ETI, 'Guia de Conduta Ética do Banestes: presentes', 'Segundo o Guia de Conduta Ética do Sistema Financeiro Banestes, um empregado pode aceitar, por amizade, presentes em datas comemorativas desde que',
   [('o valor não ultrapasse R$ 100,00, somados no mesmo ano civil, por pessoa que envia.', 'Certa: item 7.2 do Guia.'),
    ('cada presente isoladamente não ultrapasse R$ 100,00, sem limite anual.', 'O limite é a SOMA no ano civil, por remetente.'),
    ('o valor não ultrapasse R$ 500,00 por presente.', 'O limite do Guia é R$ 100,00 somados no ano.'),
    ('o presente seja entregue diretamente ao gerente da agência.', 'Não é isso que o Guia exige; passando do limite, entrega-se ao Conselho de Conduta Ética.'),
    ('o cliente tenha conta há mais de cinco anos.', 'O Guia não traz esse critério.')],
   'Guia Banestes, cap. VII: recusar o que possa influenciar decisão. Exceções (7.2): brindes de uso cotidiano; eventos e refeições estritamente comerciais e não frequentes; presentes por amizade em datas comemorativas até R$ 100,00, somados no mesmo ano civil, por pessoa que envia. Acima disso: informar por escrito e entregar, mediante recibo, ao Conselho de Conduta Ética, que destina a instituições filantrópicas.', 'Presentes no Guia Banestes: até R$ 100 somados no ano civil por remetente; acima, entrega ao Conselho de Conduta Ética.')
QT(ETI, 'Conflito de interesses', 'De acordo com o Guia de Conduta Ética do Banestes, constitui situação que o profissional deve recusar, por caracterizar conflito de interesses,',
   [('usar a condição de empregado para obter empréstimo com cliente, fornecedor ou prestador de serviço.', 'Certa: item 5.2.2.'),
    ('oferecer a todos os clientes em situação semelhante a mesma condição comercial.', 'O tratamento igual para todos é o correto; o vedado é o preferencial.'),
    ('comunicar ao superior imediato uma dúvida sobre possível conflito.', 'Isso é o que o Guia manda fazer (8.9.1).'),
    ('recusar brinde de valor elevado oferecido por fornecedor.', 'Recusar é a conduta correta.'),
    ('participar de treinamento obrigatório sobre prevenção à lavagem de dinheiro.', 'Não há conflito nisso.')],
   'Guia Banestes, 5.2: conflito de interesse é situação em que o julgamento pode ser afetado para favorecer interesses pessoais, de terceiros ou políticos. Entre as condutas a recusar (5.2.2): tratamento preferencial e usar a condição de empregado para pegar empréstimo com cliente, fornecedor ou prestador. Na dúvida, comunicar o superior (8.9.1).', 'Conflito de interesse: usar o cargo para benefício próprio ou de terceiros; na dúvida, comunicar o superior.')
QT(ETI, 'Controles internos', 'Nos termos da Resolução CMN nº 4.968/2021, o sistema de controles internos das instituições financeiras deve ter como objetivos',
   [('desempenho, informação e conformidade.', 'Certa: art. 3º.'),
    ('lucro, crescimento e participação de mercado.', 'Objetivos comerciais não são os objetivos do sistema de controles internos.'),
    ('sigilo, discrição e lealdade.', 'São valores de conduta, não os objetivos da norma.'),
    ('auditoria externa, tributação e publicidade.', 'Não são os objetivos definidos no art. 3º.'),
    ('fiscalização, punição e indenização.', 'Não são os objetivos definidos no art. 3º.')],
   'Res. CMN 4.968/2021, art. 3º: (1) desempenho: eficiência e efetividade no uso dos recursos; (2) informação: informações financeiras, operacionais e gerenciais úteis; (3) conformidade: cumprimento de leis, regulamentos e políticas internas. Os controles devem ser contínuos, cobrir todos os riscos e ser revisados periodicamente (art. 4º).', 'Controles internos: desempenho, informação e conformidade.')
QT(ETI, 'Programas de integridade', 'Entre os parâmetros de avaliação de um programa de integridade previstos no Decreto nº 11.129/2022, que regulamenta a Lei Anticorrupção, está',
   [('o comprometimento da alta direção da pessoa jurídica com o programa.', 'Certa: art. 57, I.'),
    ('a garantia de que nenhum empregado será treinado, para preservar o sigilo das regras.', 'Treinamentos periódicos são parâmetro (art. 57, IV).'),
    ('a proibição de canais de denúncia, para evitar acusações infundadas.', 'Canais de denúncia são parâmetro (art. 57, X).'),
    ('a dispensa de diligências sobre terceiros contratados.', 'Diligências sobre terceiros são parâmetro (art. 57, XIII).'),
    ('a avaliação única dos riscos, feita apenas na criação do programa.', 'A gestão de riscos deve ter reavaliação periódica (art. 57, V).')],
   'Decreto 11.129/2022, art. 56: o programa de integridade reúne mecanismos de integridade, auditoria e incentivo à denúncia e aplica códigos de ética. Art. 57 (parâmetros): I comprometimento da alta direção; IV treinamentos; V gestão de riscos com reavaliação periódica; X canais de denúncia e proteção ao denunciante de boa-fé; XIII diligência sobre terceiros; XV monitoramento contínuo.', 'Programa de integridade: alta direção comprometida, treinamento, gestão de riscos, canal de denúncia, diligência sobre terceiros, monitoramento.')
QT(ETI, 'Proteção de dados e LGPD', 'Sobre a Lei Geral de Proteção de Dados Pessoais (Lei nº 13.709/2018), é correto afirmar que',
   [('o consentimento do titular não é a única base legal para o tratamento de dados, que pode ocorrer também, por exemplo, para cumprir obrigação legal ou para a proteção do crédito.', 'Certa: art. 7º.'),
    ('o tratamento de dados pessoais só é permitido com o consentimento por escrito do titular.', 'Há várias bases legais além do consentimento (art. 7º).'),
    ('a autoridade nacional de proteção de dados é órgão da Presidência da República sem autonomia.', 'É a Agência Nacional de Proteção de Dados, autarquia de natureza especial (art. 55-A, redação da Lei 15.352/2026).'),
    ('o titular não tem direito de acessar os dados que a instituição mantém sobre ele.', 'O acesso é direito do titular (art. 18).'),
    ('a multa simples por infração é ilimitada, podendo alcançar todo o faturamento da empresa.', 'A multa simples é de até 2% do faturamento, limitada a R$ 50 milhões por infração (art. 52, II).')],
   'LGPD, art. 7º: bases legais incluem consentimento, cumprimento de obrigação legal, execução de contrato, exercício de direitos, proteção da vida, legítimo interesse e proteção do crédito. Banco trata muitos dados sem consentimento, com base legal própria.', 'LGPD: consentimento é uma das bases legais, não a única; banco usa muito obrigação legal e proteção do crédito.')

# =====================================================================
# CONHECIMENTOS BANCÁRIOS (15)
# =====================================================================
QT(BANC, 'Banco Central: objetivo e autonomia', 'Nos termos da Lei Complementar nº 179/2021, o Banco Central do Brasil tem por objetivo fundamental',
   [('assegurar a estabilidade de preços.', 'Certa: art. 1º.'),
    ('fomentar o pleno emprego, objetivo ao qual se subordina a estabilidade de preços.', 'O pleno emprego é objetivo "sem prejuízo" do fundamental, não o principal.'),
    ('financiar diretamente o Tesouro Nacional.', 'Não é objetivo do BC.'),
    ('fixar a meta de inflação, como órgão normativo do sistema.', 'A meta de inflação é fixada pelo CMN.'),
    ('fiscalizar as seguradoras e as entidades abertas de previdência.', 'Isso é da Susep.')],
   'LC 179/2021, art. 1º: objetivo fundamental = estabilidade de preços. Sem prejuízo dele: zelar pela estabilidade e eficiência do sistema financeiro, suavizar flutuações da atividade econômica e fomentar o pleno emprego. Art. 6º: autarquia de natureza especial, sem vinculação a Ministério.', 'BC: objetivo fundamental = estabilidade de preços; pleno emprego vem "sem prejuízo".')
QT(BANC, 'Instituições financeiras: autorização', 'De acordo com a Lei nº 4.595/1964, as instituições financeiras',
   [('somente podem funcionar no País mediante prévia autorização do Banco Central ou, quando estrangeiras, por decreto do Poder Executivo.', 'Certa: art. 18.'),
    ('podem funcionar livremente, bastando o registro na Junta Comercial.', 'Dependem de prévia autorização (art. 18).'),
    ('dependem de autorização da CVM para captar depósitos à vista.', 'Quem autoriza é o Banco Central.'),
    ('são exclusivamente pessoas jurídicas públicas.', 'Podem ser públicas ou privadas (art. 17).'),
    ('não podem custodiar valores de terceiros.', 'A custódia de valor de terceiros está no conceito (art. 17).')],
   'Lei 4.595, art. 17: IF é a pessoa jurídica pública ou privada que tem como atividade a coleta, intermediação ou aplicação de recursos financeiros e a custódia de valor de terceiros. Art. 18: só funciona com prévia autorização do BC; estrangeira, por decreto do Poder Executivo.', 'IF funciona só com autorização do BC; estrangeira, por decreto do Executivo.')
QT(BANC, 'Instituições de pagamento', 'Nos termos da Lei nº 12.865/2013, os recursos mantidos pelos usuários em contas de pagamento de uma instituição de pagamento',
   [('constituem patrimônio separado, que não se confunde com o da instituição e não responde por suas dívidas.', 'Certa: art. 12.'),
    ('integram o patrimônio da instituição e entram na massa falida.', 'Não entram na falência nem na liquidação (art. 12).'),
    ('podem ser dados em garantia de empréstimos da própria instituição.', 'Não podem ser dados em garantia (art. 12).'),
    ('podem ser penhorados por credores da instituição de pagamento.', 'Não podem ser penhorados por dívidas da IP (art. 12).'),
    ('são garantidos pelo FGC como depósitos à vista.', 'Conta de pagamento não é depósito à vista; a proteção é o patrimônio separado.')],
   'Lei 12.865/2013, art. 12: os recursos em conta de pagamento são patrimônio separado: não respondem por dívidas da IP, não podem ser penhorados por elas, não entram na falência nem na liquidação e não podem ser dados em garantia. E a IP não pode fazer atividade privativa de instituição financeira (art. 6º, § 2º).', 'Conta de pagamento: patrimônio separado do da instituição de pagamento.')
QT(BANC, 'Arranjos de pagamento', 'Para a Lei nº 12.865/2013, arranjo de pagamento é',
   [('o conjunto de regras e procedimentos que disciplina a prestação de determinado serviço de pagamento ao público, aceito por mais de um recebedor.', 'Certa: art. 6º, I.'),
    ('a instituição que executa a transferência dos recursos entre pagador e recebedor.', 'Essa é a instituição de pagamento (ou a IF participante), não o arranjo.'),
    ('o equipamento usado pelo lojista para aceitar cartões.', 'Arranjo é conjunto de regras, não equipamento.'),
    ('a conta de registro em nome do usuário usada para pagamentos.', 'Essa é a conta de pagamento (art. 6º, IV).'),
    ('a pessoa jurídica responsável pela marca do cartão.', 'Esse é o instituidor do arranjo (art. 6º, II).')],
   'Lei 12.865, art. 6º: I arranjo = conjunto de REGRAS de um serviço de pagamento ao público aceito por mais de um recebedor; II instituidor = quem responde pelo arranjo e pela marca; III instituição de pagamento = quem executa; IV conta de pagamento = conta de registro do usuário.', 'Arranjo = regras; instituidor = dono das regras/marca; IP = quem executa; conta de pagamento = onde registra.')
QT(BANC, 'Mercado de capitais: ações', 'Segundo a Lei nº 6.404/1976, o número de ações preferenciais sem direito a voto, ou sujeitas a restrição no exercício desse direito,',
   [('não pode ultrapassar 50% do total das ações emitidas.', 'Certa: art. 15, § 2º (redação da Lei 10.303/2001).'),
    ('não pode ultrapassar dois terços do total das ações emitidas.', 'Esse era o limite anterior a 2001.'),
    ('não tem limite, desde que aprovado em assembleia.', 'Há limite de 50%.'),
    ('deve ser igual ao número de ações ordinárias.', 'Não há essa exigência.'),
    ('não pode ultrapassar 25% do total das ações emitidas.', 'O limite é 50%.')],
   'Lei 6.404, art. 15: as ações são ordinárias, preferenciais ou de fruição. § 2º: as preferenciais sem voto (ou com voto restrito) não podem passar de 50% do total emitido (até 2001 eram 2/3).', 'Ações: ordinárias, preferenciais ou de fruição; preferenciais sem voto até 50% do total.')
QT(BANC, 'Copom: funcionamento', 'Conforme o Regulamento do Copom (Resolução BCB nº 61/2021), as reuniões do Comitê realizam-se com a presença de, no mínimo,',
   [('o Presidente do Banco Central, ou seu substituto, e metade do número de Diretores.', 'Certa: art. 4º.'),
    ('todos os Diretores, sendo dispensável a presença do Presidente.', 'O Presidente (ou substituto) é obrigatório; dos Diretores, basta metade.'),
    ('o Ministro da Fazenda e o Presidente do Banco Central.', 'O Ministro da Fazenda não integra o Copom.'),
    ('dois terços dos membros do Conselho Monetário Nacional.', 'O CMN é outro órgão.'),
    ('o Diretor de Política Monetária e um representante da CVM.', 'A CVM não integra o Copom.')],
   'Res. BCB 61, art. 4º: quórum = Presidente (ou substituto) + metade dos Diretores. Art. 2º: membros = Presidente e Diretores do BC. Art. 6º: decisão por maioria simples, com voto de qualidade do Presidente.', 'Copom: Presidente e Diretores do BC; quórum = Presidente + metade dos Diretores.')
QT(BANC, 'Sistema de metas para a inflação', 'Pelo Decreto nº 12.079/2024, que disciplina o sistema de metas para a inflação, considera-se descumprida a meta quando',
   [('a inflação acumulada em 12 meses permanecer fora do intervalo de tolerância por seis meses consecutivos.', 'Certa: art. 2º.'),
    ('a inflação do ano-calendário, apurada em dezembro, ficar acima do centro da meta.', 'A meta agora é contínua, olhada mês a mês sobre 12 meses; e o critério é ficar fora do intervalo por 6 meses seguidos.'),
    ('a inflação de um único mês ficar acima do intervalo de tolerância.', 'Precisa de seis meses consecutivos fora do intervalo.'),
    ('o Copom alterar a meta da taxa Selic duas vezes seguidas.', 'Não tem relação com o descumprimento da meta de inflação.'),
    ('a inflação ficar abaixo do centro da meta em qualquer mês.', 'Ficar abaixo do centro, dentro do intervalo, não é descumprimento.')],
   'Decreto 12.079/2024: a meta vale para a inflação acumulada em 12 meses, apurada mês a mês (art. 1º). Descumprimento: fora do intervalo de tolerância por 6 meses consecutivos (art. 2º). Aí o BC explica em nota no Relatório de Política Monetária e em carta aberta ao Ministro da Fazenda (art. 6º).', 'Meta contínua: 12 meses, mês a mês; descumpre com 6 meses seguidos fora do intervalo.')
QT(BANC, 'Comunicações ao Coaf', 'Pela Circular BCB nº 3.978/2020, as instituições devem comunicar ao Coaf, independentemente de análise, o depósito em espécie de valor',
   [('igual ou superior a R$ 50.000,00, até o dia útil seguinte ao da operação.', 'Certa: art. 49.'),
    ('superior a R$ 50.000,00, em até 30 dias.', 'É igual OU superior, e o prazo é até o dia útil seguinte.'),
    ('igual ou superior a R$ 10.000,00, no mesmo dia.', 'O valor é R$ 50 mil.'),
    ('igual ou superior a R$ 100.000,00, até o fim do mês.', 'O valor é R$ 50 mil e o prazo é o dia útil seguinte.'),
    ('qualquer, desde que o cliente autorize a comunicação.', 'A comunicação não depende de autorização nem de ciência do cliente.')],
   'Circular 3.978, art. 49: comunicar ao Coaf, até o dia útil seguinte, depósito, aporte ou saque em espécie igual ou superior a R$ 50.000,00 (e o pedido de provisionamento de saque nesse valor). Por suspeita, a comunicação é em 24 horas (Lei 9.613, art. 11).', 'Espécie a partir de R$ 50 mil: comunicar ao Coaf até o dia útil seguinte; suspeita: 24 horas, sem avisar o cliente.')
QT(BANC, 'Crime de lavagem de dinheiro', 'Segundo a Lei nº 9.613/1998, com as alterações da Lei nº 12.683/2012, configura crime de lavagem ocultar ou dissimular a origem de bens provenientes',
   [('de qualquer infração penal, e a pena é aumentada quando o crime for cometido por meio da utilização de ativo virtual.', 'Certa: art. 1º, caput e § 4º.'),
    ('somente de tráfico de drogas, terrorismo e contrabando, previstos em lista fechada.', 'A lista fechada acabou em 2012: vale qualquer infração penal.'),
    ('apenas de crimes contra a administração pública.', 'Vale qualquer infração penal.'),
    ('de qualquer infração penal, e a pena é reduzida quando o crime for cometido por organização criminosa.', 'Organização criminosa AUMENTA a pena (§ 4º).'),
    ('de infração penal, punida apenas com multa.', 'A pena é de reclusão de 3 a 10 anos e multa.')],
   'Lei 9.613, art. 1º: ocultar ou dissimular natureza, origem, localização, disposição, movimentação ou propriedade de bens provenientes de infração penal (qualquer uma, desde a Lei 12.683/2012). Pena: reclusão de 3 a 10 anos e multa. § 4º: aumento de 1/3 a 2/3 se reiterado, por organização criminosa ou por meio de ativo virtual.', 'Lavagem: antecedente = qualquer infração penal; aumento por reiteração, organização criminosa ou ativo virtual.')
QT(BANC, 'Atendimento e proteção do consumidor', 'De acordo com a Resolução CMN nº 4.949/2021, que trata do relacionamento com clientes e usuários, é vedado às instituições',
   [('recusar ou dificultar o atendimento presencial, inclusive no caixa, mesmo que o serviço esteja disponível em outro canal.', 'Certa: art. 5º.'),
    ('informar ao cliente os riscos dos produtos oferecidos.', 'Informar riscos é dever (art. 4º, III).'),
    ('redigir contratos de forma clara e objetiva.', 'Clareza é dever (art. 4º, IV).'),
    ('adequar os produtos às necessidades e objetivos dos clientes.', 'Adequação é dever (art. 4º, I).'),
    ('observar os princípios de ética, responsabilidade, transparência e diligência.', 'São os princípios do art. 2º.')],
   'Res. CMN 4.949/2021: princípios (art. 2º) de ética, responsabilidade, transparência e diligência; deveres (art. 4º) de adequação, informação clara e redação objetiva; e o art. 5º veda impedir, recusar ou dificultar o atendimento presencial, inclusive no caixa.', 'Res. 4.949: o canal digital não pode tomar o lugar do presencial; é vedado recusar atendimento no caixa.')
QT(BANC, 'Noções de seguros', 'Pela Lei nº 15.040/2024 (Marco Legal dos Seguros), no seguro de vida, em caso de suicídio do segurado',
   [('nos dois primeiros anos de vigência, o beneficiário não tem direito ao capital, mas tem direito à reserva matemática formada.', 'Certa: art. 120.'),
    ('em qualquer época, o capital nunca é pago, por ser ato voluntário.', 'Depois de 2 anos é nula a cláusula que exclua o suicídio.'),
    ('nos cinco primeiros anos de vigência, o capital é pago em dobro.', 'Não há essa regra.'),
    ('o capital é sempre pago, inclusive no primeiro ano de vigência.', 'Nos 2 primeiros anos não há direito ao capital.'),
    ('nos dois primeiros anos de vigência, o beneficiário perde também a reserva matemática.', 'A reserva matemática é devolvida.')],
   'Lei 15.040/2024 (que revogou o capítulo do seguro do Código Civil), art. 120: suicídio nos 2 primeiros anos de vigência → sem capital, mas com a reserva matemática; depois disso, é nula a cláusula que exclua o suicídio. E o capital por morte não é herança (art. 116) e é impenhorável (art. 122).', 'Seguro de vida: suicídio nos 2 primeiros anos → só a reserva matemática; capital por morte não é herança.')
QT(BANC, 'Previdência complementar aberta', 'Segundo a Lei Complementar nº 109/2001, as entidades abertas de previdência complementar',
   [('constituem-se unicamente sob a forma de sociedades anônimas e oferecem planos acessíveis a quaisquer pessoas físicas.', 'Certa: art. 36.'),
    ('são fundações sem fins lucrativos, acessíveis apenas aos empregados de uma empresa.', 'Essas são as FECHADAS (art. 31).'),
    ('são cooperativas de crédito autorizadas pela CVM.', 'Não é a forma prevista na lei.'),
    ('atendem exclusivamente associados de entidades de classe.', 'Isso descreve fechadas com instituidor.'),
    ('não podem ter fins lucrativos.', 'São sociedades anônimas, com fins lucrativos.')],
   'LC 109/2001: abertas (art. 36) = unicamente S.A., planos para quaisquer pessoas físicas. Fechadas (art. 31), os fundos de pensão = só empregados (patrocinador) ou associados (instituidor), como fundação ou sociedade civil sem fins lucrativos.', 'Previdência aberta = S.A., para qualquer pessoa; fechada = fundo de pensão, sem fins lucrativos.')
QT(BANC, 'Consórcio', 'Sobre o consórcio, regulado pela Lei nº 11.795/2008, é correto afirmar:',
   [('A contemplação ocorre por sorteio ou por lance, e a fiscalização das administradoras cabe ao Banco Central do Brasil.', 'Certa: arts. 22, § 1º, e 6º.'),
    ('A administradora é remunerada por juros cobrados de cada cota.', 'O custo é a taxa de administração; consórcio não tem juros.'),
    ('As administradoras de consórcio são fiscalizadas pela Susep.', 'Quem fiscaliza é o Banco Central.'),
    ('A contemplação ocorre apenas por ordem de adesão ao grupo.', 'É por sorteio ou lance.'),
    ('O consórcio é uma modalidade de seguro de bens.', 'É autofinanciamento de grupo.')],
   'Lei 11.795/2008: consórcio = grupo com prazo e número de cotas definidos, promovido por administradora, para aquisição de bens ou serviços por autofinanciamento (art. 2º). Contemplação por sorteio ou lance (art. 22, § 1º). Fiscalização: Banco Central (art. 6º). Custo: taxa de administração.', 'Consórcio: autofinanciamento; sorteio ou lance; taxa de administração; fiscaliza o BC.')
QT(BANC, 'Portabilidade de crédito', 'Na portabilidade de operação de crédito, nos termos da Resolução CMN nº 5.057/2022,',
   [('o valor da operação na instituição proponente não pode superar o saldo devedor, e o prazo não pode superar o remanescente, salvo, quanto ao prazo, se a portabilidade for para modalidade de crédito diferente.', 'Certa: art. 6º, caput e § 3º.'),
    ('a instituição credora original pode recusar a portabilidade se não quiser perder o cliente.', 'Ela deve garantir a portabilidade a pedido do devedor (art. 3º).'),
    ('a instituição proponente pode emprestar valor maior que o saldo devedor, como crédito novo.', 'O valor é limitado ao saldo devedor.'),
    ('a portabilidade depende de pedido da instituição credora original.', 'É a pedido do devedor (art. 2º, I).'),
    ('não se aplica ao saldo devedor da fatura de cartão de crédito em nenhuma hipótese.', 'Desde a Res. 5.112/2023, aplica-se ao saldo devedor da fatura e ao cheque especial.')],
   'Res. CMN 5.057/2022: portabilidade = transferência da operação da credora original para a proponente, a pedido do devedor (art. 2º, I); a original deve garanti-la (art. 3º); valor e prazo não podem superar saldo devedor e prazo remanescente (art. 6º), salvo prazo maior quando a portabilidade for para outra modalidade (§ 3º).', 'Portabilidade: a pedido do devedor; valor e prazo limitados ao saldo e ao prazo restantes.')
Q(BANC, 'Resolução CMN 4.966/2021', 'A Resolução CMN nº 4.966/2021, que trata dos instrumentos financeiros, considera ativo com problema de recuperação de crédito (ativo problemático), entre outras hipóteses, aquele com atraso',
  90, [(15, 'O marco é atraso superior a 90 dias.'), (30, 'O marco é atraso superior a 90 dias.'), (60, 'O marco é atraso superior a 90 dias.'), (180, 'O marco é atraso superior a 90 dias.'), (360, 'O marco é atraso superior a 90 dias.')],
  'Res. CMN 4.966/2021, art. 3º: ativo problemático = atraso superior a 90 dias ou indício de que não será pago sem executar garantias. A norma (que revogou a Res. 2.682/1999) usa a perda ESPERADA em 3 estágios (art. 37); vigência a partir de 1º/1/2025.', 'Res. 4.966: perda esperada em 3 estágios; ativo problemático = atraso acima de 90 dias.', fmt=lambda v: f'superior a {num(v)} dias')

# =====================================================================
# MATEMÁTICA FINANCEIRA (5)
# =====================================================================
real = F(1122, 1000) / F(102, 100) - 1; assert real == F(1, 10)
Q(MF, 'Taxa real e inflação', 'Uma aplicação rendeu 12,2% em um ano, período em que a inflação foi de 2%. A taxa real de rendimento no período foi de',
  real, [(F(102, 1000), 'Subtraiu as taxas (12,2 − 2): isso só vale aproximadamente.'), (F(122, 1000), 'Essa é a taxa aparente, sem descontar a inflação.'),
         (F(1444, 10000), 'Somou as taxas multiplicando os fatores.'), (F(98, 1000), 'Errou o sentido da divisão.'), (F(61, 1000), 'Dividiu a taxa aparente por 2.')],
  'Fórmula de Fisher: (1 + aparente) = (1 + real) × (1 + inflação). 1,122 = (1 + r) × 1,02 → 1 + r = 1,122 ÷ 1,02 = 1,10 → taxa real = 10%.', 'Taxa real: (1 + aparente) ÷ (1 + inflação) − 1; não é a diferença simples.', fmt=pct)
ef = F(106, 100) ** 4 - 1; assert abs(float(ef) - 0.26247696) < 1e-9
Q(MF, 'Taxas nominal e efetiva', 'Uma taxa nominal de 24% ao ano, com capitalização trimestral, corresponde a uma taxa efetiva anual de, aproximadamente,',
  F(2625, 10000), [(F(24, 100), 'Essa é a taxa nominal; com capitalização, a efetiva é maior.'), (F(2682, 10000), 'Capitalizou mensalmente (2% ao mês).'),
                   (F(25, 100), 'Arredondou sem fazer a conta.'), (F(6, 100), 'Essa é a taxa efetiva TRIMESTRAL.'), (F(2400, 10000) * 2, 'Dobrou a nominal.')],
  'Nominal 24% a.a. com capitalização trimestral = 24 ÷ 4 = 6% ao trimestre (efetiva trimestral). Anual efetiva: 1,06⁴ − 1 = 1,2625 − 1 ≈ 26,25%.', 'Nominal → efetiva: divida pela quantidade de capitalizações e capitalize de volta (juros compostos).', fmt=pct)
pv, i, n = F(10000), F(1, 10), 3
pmt = pv * i / (1 - (1 + i) ** -n); assert abs(float(pmt) - 4021.148) < 0.01
Q(MF, 'Séries de pagamentos (Price)', 'Um empréstimo de R$ 10.000,00 será pago em 3 prestações mensais iguais (Tabela Price), à taxa de 10% ao mês, a primeira um mês após a contratação. Considerando 1,1³ = 1,331, o valor de cada prestação é, aproximadamente,',
  F(402115, 100), [(F(10000, 3), 'Dividiu a dívida por 3, sem juros.'), (F(13000, 3), 'Usou juros simples de 30% e dividiu por 3.'), (F(11000, 3), 'Somou 10% a um terço da dívida.'),
                   (F(13310, 3), 'Capitalizou a dívida por 3 meses e dividiu por 3.')],
  'Price: PMT = PV × i ÷ [1 − (1 + i)⁻ⁿ] = 10.000 × 0,1 ÷ (1 − 1/1,331) = 1.000 ÷ (0,331/1,331) = 1.000 × 1,331/0,331 ≈ R$ 4.021,15.', 'Price: prestação constante; PMT = PV · i ÷ [1 − (1 + i)⁻ⁿ].', fmt=brl)
A = F(14520) / F(121, 100); assert A == 12000
Q(MF, 'Desconto composto', 'Um título de valor nominal R$ 14.520,00, com vencimento em 2 meses, é descontado hoje pelo desconto racional composto à taxa de 10% ao mês. O valor atual do título é',
  A, [(F(14520) * F(81, 100), 'Esse é o comercial composto (× 0,9²).'), (F(14520) / F(12, 10), 'Esse é o racional SIMPLES (÷ 1,2).'), (F(14520) * F(8, 10), 'Esse é o comercial simples.'),
      (F(2520), 'Esse é o desconto, não o valor atual.'), (F(13200), 'Descontou só um mês.')],
  'Racional composto = juro composto ao contrário: A = N ÷ (1 + i)ⁿ = 14.520 ÷ 1,1² = 14.520 ÷ 1,21 = R$ 12.000,00. Desconto = 2.520.', 'Racional composto: A = N ÷ (1 + i)ⁿ; comercial composto: A = N · (1 − d)ⁿ.', fmt=brl)
vp = F(11000) / F(11, 10) + F(12100) / F(121, 100); assert vp == 20000
Q(MF, 'Equivalência de capitais', 'Uma dívida será paga em duas parcelas: R$ 11.000,00 em 1 mês e R$ 12.100,00 em 2 meses. À taxa de juros compostos de 10% ao mês, o valor que quita essa dívida hoje, em um único pagamento, é',
  vp, [(F(23100), 'Somou as parcelas sem descontar os juros.'), (F(21000), 'Descontou as duas parcelas por um mês só.'), (F(11000) / F(121, 100) + 10000, 'Descontou as duas parcelas por 2 meses.'),
       (F(22100), 'Descontou só a primeira parcela.')],
  'Traga cada parcela para a data zero: 11.000 ÷ 1,1 = 10.000; 12.100 ÷ 1,1² = 12.100 ÷ 1,21 = 10.000. Total hoje: R$ 20.000,00.', 'Equivalência: leve todos os valores para a mesma data, descontando (÷) ou capitalizando (×) por (1 + i)ⁿ.', fmt=brl)

# =====================================================================
# PROBABILIDADE E ESTATÍSTICA (5)
# =====================================================================
QT(EST, 'População, amostra e amostragem', 'Para uma pesquisa de satisfação, um banco dividiu seus clientes por faixa de renda e sorteou, dentro de cada faixa, uma quantidade de clientes proporcional ao tamanho dela. Essa técnica é chamada de amostragem',
   [('estratificada.', 'Certa: a população é dividida em grupos (estratos) e sorteia-se dentro de cada um.'),
    ('por conveniência.', 'Conveniência é pegar quem está mais à mão, sem sorteio.'),
    ('sistemática.', 'Sistemática é escolher de k em k a partir de uma lista.'),
    ('por conglomerados.', 'Em conglomerados, sorteiam-se grupos inteiros (por exemplo, agências) e pesquisam-se todos deles.'),
    ('por cotas.', 'Por cotas é não probabilística: o entrevistador escolhe até preencher cotas.')],
   'Estratificada: divide-se a população em estratos homogêneos (faixas de renda) e sorteia-se dentro de CADA estrato, em geral proporcionalmente. Conglomerados: sorteiam-se grupos inteiros. Sistemática: de k em k. Conveniência e cotas: não probabilísticas.', 'Estratificada = sorteio dentro de cada grupo; conglomerado = sorteio de grupos inteiros; sistemática = de k em k.')
cvA, cvB = F(10, 50), F(30, 200); assert cvA == F(1, 5) and cvB == F(3, 20)
QT(EST, 'Medidas de dispersão (coeficiente de variação)', 'Os saldos médios de dois grupos de clientes têm: grupo A, média de R$ 50 mil e desvio padrão de R$ 10 mil; grupo B, média de R$ 200 mil e desvio padrão de R$ 30 mil. Pelo coeficiente de variação, é correto afirmar que',
   [('o grupo B é relativamente mais homogêneo, com CV de 15%, contra 20% do grupo A.', 'Certa: CV = desvio ÷ média: A = 10/50 = 20%; B = 30/200 = 15%.'),
    ('o grupo A é mais homogêneo, por ter o menor desvio padrão.', 'O desvio sozinho não compara grupos com médias diferentes; é preciso o CV.'),
    ('os dois grupos têm a mesma dispersão relativa.', '20% ≠ 15%.'),
    ('o grupo A é mais homogêneo, com CV de 5%, contra 6,67% do grupo B.', 'Inverteu a divisão (média ÷ desvio).'),
    ('o grupo B tem CV de 30%, por ter o maior desvio padrão.', 'CV de B = 30 ÷ 200 = 15%.')],
   'Coeficiente de variação = desvio padrão ÷ média. A: 10 ÷ 50 = 0,20 = 20%. B: 30 ÷ 200 = 0,15 = 15%. Menor CV = menor dispersão relativa = mais homogêneo: grupo B.', 'CV = desvio padrão ÷ média: compara a dispersão de grupos com médias diferentes; menor CV, mais homogêneo.')
p_cond = F(30, 30 + 10); assert p_cond == F(3, 4)
Q(EST, 'Probabilidade condicional', 'De 200 clientes de uma agência, 120 têm cartão de crédito. Entre os que têm cartão, 30 estão inadimplentes; entre os que não têm cartão, 10 estão inadimplentes. Sorteado um cliente inadimplente, a probabilidade de que ele tenha cartão de crédito é',
  p_cond, [(F(30, 120), 'Calculou P(inadimplente | cartão), a condição ao contrário.'), (F(30, 200), 'Dividiu pelo total de clientes; a condição é ser inadimplente.'),
           (F(120, 200), 'Essa é a proporção de quem tem cartão, sem a condição.'), (F(1, 2), 'Supôs chances iguais.'), (F(1, 5), 'Dividiu 40 por 200.')],
  'Condição: o cliente é inadimplente → o novo total é 30 + 10 = 40 inadimplentes. Desses, 30 têm cartão. P = 30/40 = 3/4 = 75%.', 'Probabilidade condicional: o "dado que" vira o novo total (o espaço amostral encolhe).', fmt=pct)
pu = F(4, 10) + F(5, 10) - F(4, 10) * F(5, 10); assert pu == F(7, 10)
Q(EST, 'Independência de eventos', 'A probabilidade de um cliente usar o Pix em um dia é 0,4, e a de usar o cartão de débito é 0,5. Supondo os eventos independentes, a probabilidade de o cliente usar o Pix OU o cartão de débito nesse dia é',
  pu, [(F(9, 10), 'Somou sem tirar a interseção.'), (F(2, 10), 'Essa é a probabilidade de usar os DOIS.'), (F(1, 10), 'Subtraiu as probabilidades.'),
       (F(45, 100), 'Tirou a média.'), (F(3, 10), 'Essa é a probabilidade de não usar nenhum dos dois.')],
  'Independentes: P(A e B) = 0,4 × 0,5 = 0,2. União: P(A ou B) = 0,4 + 0,5 − 0,2 = 0,7 (70%). Conferência pelo complementar: não usar nenhum = 0,6 × 0,5 = 0,3 → 1 − 0,3 = 0,7.', 'Independência: P(A e B) = P(A) · P(B); união: P(A) + P(B) − P(A e B).', fmt=lambda v: num(v).replace('.', ','))
Z = 0.5 * (1 + math.erf(1 / math.sqrt(2))) - 0.5 * (1 + math.erf(-1 / math.sqrt(2))); assert abs(Z - 0.6827) < 1e-4
QT(EST, 'Distribuição normal', 'Em uma distribuição normal de probabilidades, é correto afirmar que',
   [('a média, a mediana e a moda coincidem, e cerca de 68% dos valores ficam a até um desvio padrão da média.', 'Certa: a curva é simétrica em torno da média; entre μ − σ e μ + σ ficam ≈ 68,27%.'),
    ('a média é sempre maior que a mediana, pois a curva é assimétrica à direita.', 'A normal é simétrica.'),
    ('cerca de 50% dos valores ficam a até um desvio padrão da média.', 'São cerca de 68%.'),
    ('a moda fica afastada da média em dois desvios padrão.', 'Média, mediana e moda coincidem no centro.'),
    ('todos os valores ficam a até um desvio padrão da média.', 'Só cerca de 68%; a curva se estende além.')],
   'A curva normal é simétrica em forma de sino: média = mediana = moda, no centro. Regra empírica (conferida pela função de erro): ≈ 68,27% a até 1 desvio padrão, ≈ 95,45% a até 2, ≈ 99,73% a até 3.', 'Normal: simétrica; média = mediana = moda; ~68% a 1σ, ~95% a 2σ, ~99,7% a 3σ.')

# =====================================================================
# INFORMÁTICA E COMPORTAMENTOS DIGITAIS (5) — LGPD, CERT.br, Google Workspace
# =====================================================================
QT(INF, 'LGPD: conceitos (dado sensível)', 'Nos termos da Lei Geral de Proteção de Dados Pessoais (Lei nº 13.709/2018), é exemplo de dado pessoal sensível',
   [('o dado biométrico, como a impressão digital usada para acessar o aplicativo do banco.', 'Certa: dado genético ou biométrico é sensível (art. 5º, II).'),
    ('o número da conta corrente do cliente.', 'É dado pessoal, mas não está na lista de sensíveis.'),
    ('o endereço residencial do cliente.', 'Dado pessoal comum.'),
    ('a renda mensal informada no cadastro.', 'Dado pessoal comum; não está na lista do art. 5º, II.'),
    ('o e-mail profissional do cliente.', 'Dado pessoal comum.')],
   'LGPD, art. 5º, II: dado sensível = origem racial ou étnica, convicção religiosa, opinião política, filiação a sindicato ou a organização de caráter religioso, filosófico ou político, dado referente à saúde ou à vida sexual, dado genético ou biométrico. Renda e conta são dados pessoais, mas não sensíveis.', 'Dado sensível (LGPD): raça/etnia, religião, opinião política, sindicato, saúde, vida sexual, genético, biométrico.')
QT(INF, 'LGPD: agentes de tratamento', 'Um banco contratou uma empresa de tecnologia para armazenar e processar os dados cadastrais dos clientes, seguindo as instruções do banco. Pela LGPD, nessa relação,',
   [('o banco é o controlador, e a empresa contratada é a operadora.', 'Certa: controlador decide; operador trata em nome do controlador (art. 5º, VI e VII).'),
    ('a empresa contratada é a controladora, por armazenar os dados.', 'Quem decide sobre o tratamento é o banco.'),
    ('o banco é o operador, e o cliente é o controlador.', 'O cliente é o titular dos dados.'),
    ('a empresa contratada é a encarregada, por ser o canal com a autoridade.', 'O encarregado é o canal de comunicação entre controlador, titulares e a autoridade; não é quem processa os dados.'),
    ('ambos são titulares dos dados dos clientes.', 'Titular é a pessoa natural a quem os dados se referem.')],
   'LGPD, art. 5º: titular = pessoa a quem os dados se referem; controlador = quem toma as decisões sobre o tratamento; operador = quem realiza o tratamento em nome do controlador; encarregado = canal de comunicação entre controlador, titulares e a autoridade nacional.', 'LGPD: controlador decide; operador executa em nome dele; encarregado é o canal; titular é o dono dos dados.')
QT(INF, 'Segurança da informação: autenticação', 'Segundo a Cartilha de Segurança para Internet do CERT.br, entre os métodos de verificação em duas etapas, deve-se usar o código recebido por SMS',
   [('apenas se não houver outras opções, preferindo-se chave de segurança física ou aplicativo gerador de códigos.', 'Certa: fascículo "Autenticação".'),
    ('sempre, por ser o método mais seguro de verificação.', 'O mais seguro é a chave de segurança física.'),
    ('somente junto com a mesma senha usada em todas as contas.', 'A cartilha manda usar senha diferente para cada conta.'),
    ('no lugar da senha, que se torna dispensável.', 'O segundo fator é ADICIONAL à senha.'),
    ('apenas em computadores públicos, onde é mais seguro.', 'Não há essa recomendação.')],
   'Cartilha CERT.br, "Autenticação": a verificação em duas etapas adiciona uma segunda camada; mesmo que o atacante descubra a senha, precisará de outras informações. A chave de segurança física é a opção mais segura; prefira ela ou aplicativo gerador de códigos e use SMS apenas se não houver outras opções.', 'Segundo fator: chave física > app gerador de código > SMS (só se não houver outro).')
QT(INF, 'IA e decisões automatizadas (LGPD)', 'Um banco usa um modelo de inteligência artificial que aprova ou recusa pedidos de crédito sem intervenção humana. Pela LGPD (art. 20), o cliente que teve o crédito recusado por essa decisão',
   [('pode solicitar a revisão da decisão tomada unicamente com base em tratamento automatizado e pedir informações claras sobre os critérios e procedimentos utilizados, observados os segredos comercial e industrial.', 'Certa: art. 20, caput e § 1º.'),
    ('não tem direito a revisão, pois a análise de crédito é atividade privativa do banco.', 'O art. 20 garante a revisão, citando expressamente o perfil de crédito.'),
    ('tem direito de conhecer o código-fonte completo do modelo, sem nenhuma ressalva.', 'As informações sobre critérios ressalvam os segredos comercial e industrial (§ 1º).'),
    ('só pode contestar a decisão perante o Poder Judiciário.', 'O direito de revisão é exercido perante o controlador.'),
    ('deve consentir previamente com o uso de inteligência artificial, sob pena de nulidade de todo contrato de crédito.', 'O art. 20 trata de revisão e informação, não de nulidade.')],
   'LGPD, art. 20: o titular pode solicitar a revisão de decisões tomadas unicamente com base em tratamento automatizado que afetem seus interesses, inclusive as que definem seu perfil pessoal, profissional, de consumo e de CRÉDITO. § 1º: o controlador fornece, quando solicitado, informações claras e adequadas sobre critérios e procedimentos, observados os segredos comercial e industrial. § 2º: se negar com base no segredo, a autoridade pode fazer auditoria para verificar discriminação.', 'Decisão automatizada (IA) que afeta o titular, como a de crédito: direito de pedir revisão e de saber os critérios (LGPD, art. 20).')
QT(INF, 'Google Workspace: compartilhamento no Drive', 'Ao compartilhar um documento no Google Drive, um gerente quer que o colega possa fazer comentários e sugestões, mas não alterar o conteúdo nem compartilhar o arquivo com outras pessoas. Deve atribuir ao colega o papel de',
   [('Comentador.', 'Certa: o comentador pode fazer comentários e sugestões, sem editar nem compartilhar.'),
    ('Editor.', 'O editor pode alterar o conteúdo e, por padrão, compartilhar.'),
    ('Leitor.', 'O leitor só vê; não pode comentar.'),
    ('Proprietário.', 'O proprietário tem controle total do arquivo.'),
    ('Administrador.', 'Não é um dos níveis de acesso ao compartilhar arquivos.')],
   'Ajuda do Google Drive ("Compartilhar e gerenciar o acesso a arquivos e pastas"): Leitor pode ver e abrir, sem alterar, comentar ou compartilhar; Comentador pode fazer comentários e sugestões; Editor pode abrir, editar, excluir, mover e, por padrão, mudar permissões e compartilhar.', 'Drive: Leitor vê; Comentador comenta e sugere; Editor altera e (por padrão) compartilha.')


# =====================================================================
# VENDAS, NEGOCIAÇÃO E ATENDIMENTO (10)
# =====================================================================
QT(VEN, 'Características dos serviços', 'Entre as características dos serviços, a inseparabilidade significa que',
   [('o serviço é produzido e consumido ao mesmo tempo, e quem o presta faz parte dele.', 'Certa.'),
    ('o serviço não pode ser visto nem tocado antes da compra.', 'Essa é a intangibilidade.'),
    ('o serviço não pode ser estocado para uso posterior.', 'Essa é a perecibilidade.'),
    ('a qualidade do serviço depende de quem o presta, de onde e de quando.', 'Essa é a variabilidade.'),
    ('o serviço pode ser padronizado e repetido sem variação.', 'Serviços são variáveis, não padronizados.')],
   'Quatro características: intangibilidade (não se vê nem se toca), inseparabilidade (produzido e consumido ao mesmo tempo, com o prestador presente), variabilidade (depende de quem, onde e quando) e perecibilidade (não se estoca). A banca troca as definições: foi o erro cobrado na Banestes 2018.', 'Serviço: intangível, inseparável, variável e perecível; não troque as definições.')
QT(VEN, 'Satisfação e valor', 'No atendimento, a satisfação do cliente é melhor definida como',
   [('a relação entre o que o cliente percebeu do serviço e o que ele esperava.', 'Certa: satisfação compara percepção com expectativa.'),
    ('o julgamento do atendente sobre a qualidade do próprio trabalho.', 'Quem julga é o cliente.'),
    ('a soma dos benefícios recebidos, independentemente do que se esperava.', 'Sem comparar com a expectativa, não há satisfação.'),
    ('a criação de expectativas sempre mais altas que o serviço entregue.', 'Expectativa maior que a entrega gera INSATISFAÇÃO.'),
    ('a relação entre o preço pago e os custos da empresa.', 'Isso não mede a satisfação do cliente.')],
   'Satisfação = percebido × esperado (gabarito da Banestes 2018, FGV, q. 74). Valor é outra coisa: benefícios maiores que os custos financeiros e emocionais (q. 75).', 'Satisfação compara com a EXPECTATIVA; valor compara com os CUSTOS.')
QT(VEN, 'Experiência do cliente: momentos da verdade', 'Os chamados "momentos da verdade" no atendimento bancário são',
   [('todos os contatos entre o cliente e a instituição, nos quais ele julga a qualidade dos produtos e serviços.', 'Certa.'),
    ('apenas o primeiro contato do cliente com a agência.', 'São TODOS os contatos.'),
    ('as reuniões internas em que os gerentes definem metas.', 'Não envolvem o cliente.'),
    ('os contatos que só o gerente pode construir.', 'Qualquer pessoa ou canal que o cliente encontra forma um momento da verdade.'),
    ('os contatos que podem ser totalmente uniformizados.', 'Por envolverem pessoas, variam.')],
   'Momentos da verdade = todos os contatos do cliente com a empresa (atendimento, ofertas, dúvidas, reclamações). Neles o cliente julga a qualidade (Banestes 2023, FGV, q. 61) e, se forem bons, podem favorecer a venda (Banestes 2018, q. 72).', 'Momento da verdade: todo contato do cliente com a empresa; é ali que ele julga a qualidade.')
QT(VEN, 'Serviço de Atendimento ao Consumidor (SAC)', 'Pelo Decreto nº 13.135/2026, que disciplina o Serviço de Atendimento ao Consumidor (SAC), o pedido de cancelamento feito pelo consumidor',
   [('deve ser aceito em todos os níveis do atendimento, com efeito imediato.', 'Certa: art. 20.'),
    ('só pode ser feito presencialmente, na agência.', 'Pode ser feito em todos os níveis do atendimento.'),
    ('produz efeito apenas após 30 dias da solicitação.', 'O efeito é imediato.'),
    ('depende de o consumidor ser transferido para a ouvidoria.', 'A ouvidoria é a última instância; o cancelamento se resolve no SAC.'),
    ('deve ser respondido em até 10 dias úteis, como as reclamações à ouvidoria.', 'O prazo de 10 dias úteis é da ouvidoria; o cancelamento é imediato.')],
   'Decreto 13.135/2026 (que revogou o 11.034/2022): cancelamento em todos os níveis do atendimento, com efeito imediato (art. 20); resposta às demandas em até 7 dias corridos (art. 21); canal eletrônico 24 h e atendimento humano das 8h às 20h, todos os dias (arts. 12 e 14).', 'SAC (Decreto 13.135/2026): cancelamento imediato em qualquer nível; resposta em até 7 dias corridos.')
QT(VEN, 'Ouvidoria e tratamento de reclamações', 'Nos termos da Resolução CMN nº 4.860/2020, a ouvidoria das instituições financeiras',
   [('atende em última instância as demandas não solucionadas nos canais de atendimento primário e responde em até 10 dias úteis, prorrogáveis uma vez, de forma justificada.', 'Certa: arts. 3º e 6º, § 2º.'),
    ('é o primeiro canal que o cliente deve procurar, antes da agência e do SAC.', 'É a ÚLTIMA instância.'),
    ('pode ficar vinculada à área de negociação de produtos, para agilizar as soluções.', 'É vedado vincular a ouvidoria a negociação de produtos, riscos, auditoria ou compliance (art. 4º).'),
    ('responde em até 30 dias corridos, sem possibilidade de prorrogação.', 'São 10 dias úteis, prorrogáveis uma vez.'),
    ('cobra tarifa pelo atendimento telefônico.', 'O acesso é gratuito (art. 7º).')],
   'Res. CMN 4.860/2020: ouvidoria = última instância para o que não se resolveu na agência, correspondente ou SAC, e media conflitos (art. 3º). Prazo: 10 dias úteis, prorrogável uma vez por igual período, justificadamente, limitado a 10% das demandas do mês (art. 6º, § 2º). Independente das áreas de produto, riscos, auditoria e compliance (art. 4º). Acesso gratuito (art. 7º).', 'Ouvidoria: última instância; 10 dias úteis (prorrogável uma vez); gratuita e independente.')
QT(VEN, 'Negociação', 'Na negociação baseada em princípios, a sigla BATNA (Best Alternative to a Negotiated Agreement) corresponde',
   [('à melhor alternativa disponível caso não se chegue a um acordo na negociação.', 'Certa.'),
    ('ao preço mínimo que o vendedor aceitaria no acordo.', 'Isso é o preço de reserva; a BATNA é o que você faz FORA do acordo.'),
    ('à faixa de valores em que os dois lados podem fechar o acordo.', 'Essa é a zona de possível acordo (ZOPA).'),
    ('à primeira proposta apresentada pelo cliente.', 'Não é a definição.'),
    ('à concessão que se faz para encerrar a negociação rapidamente.', 'Não é a definição.')],
   'Negociação por princípios (Fisher, Ury e Patton, Harvard): separar pessoas do problema, focar em interesses e não em posições, gerar opções e usar critérios objetivos. BATNA = melhor alternativa a um acordo negociado: o que você fará se não houver acordo. Quem conhece a própria BATNA sabe quando vale a pena fechar.', 'BATNA: o seu plano B se o acordo não sair; negociação por princípios = interesses, não posições.')
QT(VEN, 'CRM e marketing de relacionamento', 'O uso de bancos de dados com o histórico de contatos, assuntos tratados e transações de cada cliente, para planejar ações comerciais voltadas a ele, caracteriza',
   [('o marketing de relacionamento apoiado em CRM, observados os limites da LGPD quanto à finalidade e à necessidade dos dados.', 'Certa.'),
    ('o marketing de massa, que trata todos os clientes da mesma forma.', 'O CRM faz o oposto: personaliza por cliente.'),
    ('uma prática vedada, pois o banco não pode guardar o histórico do cliente.', 'Pode guardar, com finalidade legítima e dentro da LGPD.'),
    ('a venda casada, por oferecer produtos com base no histórico.', 'Venda casada é condicionar um produto a outro.'),
    ('a ouvidoria, por registrar os contatos do cliente.', 'A ouvidoria trata reclamações em última instância.')],
   'CRM (gestão do relacionamento com o cliente): transformar o histórico de contatos e transações em planejamento comercial voltado a cada cliente, o marketing de relacionamento (Banestes 2023, FGV, q. 58). Limites: a LGPD exige finalidade, adequação e necessidade (art. 6º).', 'CRM: dados do cliente → relacionamento personalizado, com finalidade e necessidade (LGPD).')
QT(VEN, 'Adequação de produtos ao perfil do cliente', 'Pela Resolução CVM nº 30/2021 (dever de verificação da adequação, ou suitability), se o cliente quiser fazer um investimento inadequado ao seu perfil, a instituição deve',
   [('alertá-lo, antes da primeira operação, e obter dele declaração expressa de que está ciente da ausência de adequação.', 'Certa: art. 7º.'),
    ('executar a operação sem qualquer registro, por respeito à vontade do cliente.', 'Precisa alertar e obter declaração expressa.'),
    ('recusar a operação em qualquer hipótese.', 'A norma permite a operação, com alerta e declaração expressa.'),
    ('alterar o perfil do cliente para que a operação se torne adequada.', 'O perfil é apurado pelo questionário, não ajustado à operação.'),
    ('cobrar tarifa adicional pela operação fora do perfil.', 'Não há essa previsão.')],
   'Res. CVM 30/2021: não se recomenda produto sem verificar a adequação (art. 2º), com base em objetivos, situação financeira e conhecimento (art. 3º). Inadequado, sem perfil ou com perfil desatualizado: vedado recomendar (art. 6º). Se o cliente insistir: alerta e declaração expressa antes da 1ª operação (art. 7º). Perfil atualizado em até 5 anos (art. 9º).', 'Suitability: verificar perfil; se o cliente insistir no inadequado, alerta + declaração expressa.')
ARREP = {F(0): 'nenhum, pois a contratação por telefone não admite arrependimento',
         F(7): '7 dias, contados da assinatura ou do recebimento do produto ou serviço, com devolução imediata dos valores pagos, atualizados',
         F(71, 10): '7 dias úteis, desde que pague multa de 2%',
         F(30): '30 dias, contados do primeiro pagamento, sem devolução dos valores',
         F(90): '90 dias, por se tratar de serviço durável'}
Q(VEN, 'Direitos do consumidor no pós-venda', 'Um cliente contratou um seguro pelo telefone, oferecido pelo banco. Pelo Código de Defesa do Consumidor, ele pode desistir do contrato no prazo de',
  F(7), [(F(0), 'A contratação fora do estabelecimento, como por telefone, é justamente o caso do art. 49.'),
         (F(71, 10), 'São 7 dias (corridos), sem multa.'),
         (F(30), 'O prazo é de 7 dias, com devolução imediata e atualizada.'),
         (F(90), '90 dias é prazo para reclamar de vício (art. 26), não para desistir.')],
  'CDC, art. 49: contratação fora do estabelecimento comercial (especialmente por telefone ou a domicílio) → desistência em 7 dias da assinatura ou do recebimento; os valores pagos no prazo de reflexão são devolvidos de imediato, monetariamente atualizados. Não confundir com os prazos para reclamar de vício (30/90 dias, art. 26).', 'Arrependimento: 7 dias, fora do estabelecimento (telefone, internet, domicílio), com devolução imediata.', fmt=lambda v: ARREP[v])
QT(VEN, 'Práticas abusivas na oferta', 'Constitui prática abusiva vedada pelo Código de Defesa do Consumidor (art. 39), no atendimento bancário,',
   [('condicionar a concessão de um empréstimo à contratação de um título de capitalização.', 'Certa: venda casada (art. 39, I).'),
    ('oferecer ao cliente informações claras sobre o custo efetivo total do empréstimo.', 'Informar é dever, não abuso.'),
    ('apresentar ao cliente mais de uma opção de produto adequada ao seu perfil.', 'Oferecer opções é boa prática.'),
    ('registrar a reclamação do cliente e fornecer número de protocolo.', 'É obrigação do atendimento.'),
    ('recusar, com justa causa, a venda de quantidade acima do limite razoável de um produto em promoção.', 'O CDC veda limitar quantidade SEM justa causa; com justa causa, não é abuso.')],
   'CDC, art. 39, I: é vedado condicionar o fornecimento de produto ou serviço ao fornecimento de outro (venda casada) e, sem justa causa, a limites quantitativos. Exemplo clássico no banco: empréstimo condicionado a seguro, capitalização ou outro produto.', 'Venda casada: condicionar um produto a outro; é prática abusiva (CDC, art. 39, I).')

# =====================================================================
# monta: ordem da prova real; letras 14 de cada, sem 3 iguais seguidas
# =====================================================================
def escolher(q, L):
    k = 'ABCDE'.index(L)
    ab = sorted([x for x in q['pool'] if x[0] < q['certa']], key=lambda x: -x[0])
    ac = sorted([x for x in q['pool'] if x[0] > q['certa']], key=lambda x: x[0])
    if len(ab) < k or len(ac) < 4 - k: return None
    return sorted(ab[:k] + [(q['certa'], 'Certa.')] + ac[:4 - k], key=lambda x: x[0])

ORDEM = [PORT, MRL, ATU, ETI, BANC, MF, EST, INF, VEN]
QS.sort(key=lambda q: ORDEM.index(q['materia']))  # sort estável: mantém a ordem dentro da matéria
assert Counter(q['materia'] for q in QS) == Counter({PORT: 10, MRL: 10, ATU: 5, ETI: 5, BANC: 15, MF: 5, EST: 5, INF: 5, VEN: 10})
for tentativa in range(5000):
    usado = Counter(); letras = []
    ok = True
    for q in QS:
        opc = [L for L in 'ABCDE' if (q.get('texto') or escolher(q, L)) and usado[L] < 14
               and not (len(letras) >= 2 and letras[-1] == letras[-2] == L)]
        if not opc: ok = False; break
        L = max(opc, key=lambda L: (14 - usado[L]) + rng.random() * 3)
        usado[L] += 1; letras.append(L)
    if ok: break
assert ok
for q, L in zip(QS, letras):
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
    q['habilidade'] = 'aplicar regra'
g = [q['gabarito'] for q in QS]
assert Counter(g) == Counter({L: 14 for L in 'ABCDE'}), Counter(g)
assert max(len(list(x)) for _, x in itertools.groupby(g)) <= 2, g
for q in QS:
    assert q['comentarios'][q['gabarito']].startswith('Certa'), q['enunciado'][:60]
    assert len(set(q['alternativas'].values())) == 5, q['enunciado'][:60]
print(len(QS), ''.join(g))

FONTES = [
 'Edital Banestes 2026 (FCC), Anexo IV: uma questão por item, nas proporções da prova (10/10/5/5 · 15/5/5/5/10)',
 'Português: texto original escrito para esta prova; gramática pela norma-padrão (crase, concordância, regência, pontuação, vozes verbais)',
 'Contas e lógica conferidas em Python (Fraction, itertools, math.comb/gcd, datetime para o calendário de 2024, math.erf para a regra empírica da normal)',
 'Res. BCB 61/2021 (Copom), arts. 1º, 2º, 4º e 6º; Res. BCB 1/2020 (Regulamento do Pix); Circular BCB 3.978/2020, art. 49; Res. CMN 4.945/2021, art. 3º; 4.949/2021, arts. 2º, 4º e 5º; 4.860/2020, arts. 3º, 4º, 6º e 7º; 4.966/2021, arts. 3º e 37; 4.968/2021, arts. 3º e 4º; 5.057/2022, arts. 2º, 3º e 6º — bcb.gov.br',
 'LC 179/2021, arts. 1º e 6º; Lei 4.595/1964, arts. 17 e 18; Lei 12.865/2013, arts. 6º e 12; Lei 6.404/1976, art. 15; Decreto 12.079/2024, arts. 1º, 2º e 6º; Lei 9.613/1998, art. 1º; Lei 15.040/2024, arts. 116, 120 e 122; LC 109/2001, arts. 31 e 36; Lei 11.795/2008, arts. 2º, 6º e 22; Lei 14.478/2022, arts. 2º, 3º e 5º; Decreto 11.563/2023, art. 2º; Decreto 10.393/2020, arts. 1º a 3º — planalto.gov.br',
 'Lei 13.709/2018 (LGPD), arts. 5º, 7º, 18, 20, 52 e 55-A (redação da Lei 15.352/2026); Lei 8.078/1990 (CDC), arts. 26, 39 e 49; Decreto 11.129/2022, arts. 56 e 57; Decreto 13.135/2026 (SAC), arts. 12, 14, 20 e 21 — planalto.gov.br',
 'Res. CVM 30/2021, arts. 2º, 3º, 6º, 7º e 9º — cvm.gov.br',
 'Guia de Conduta Ética do Sistema Financeiro Banestes (PDF oficial, lido por OCR): itens 5.2, 7.2 e 8.9',
 'Cartilha de Segurança para Internet (CERT.br), fascículo "Autenticação"; Ajuda do Google Drive, "Compartilhar e gerenciar o acesso a arquivos e pastas" (support.google.com/drive/answer/2494822)',
 'Vendas: conceitos cobrados nos gabaritos oficiais Banestes 2018 e 2023 (FGV) e Program on Negotiation da Harvard Law School (BATNA)',
 'Ficou de fora por não ter fonte primária conferida: Gmail (Cc/Cco), governança corporativa pelo IBGC e conceitos gerais de IA sem norma',
]
ARQ = 'banestes-prova2.json'
with open(CONTEUDO + ARQ, 'w') as f:
    f.write(json.dumps({'tema': TEMA, 'banca': 'FCC', 'questoes': QS, 'fontes': FONTES}, ensure_ascii=False, indent=1) + '\n')
cx = json.load(open(CONTEUDO + 'caixa.json'))
iid = 'banestes-prova2-v1'
if iid not in {i['id'] for i in cx['itens']}:
    cx['itens'].append({'id': iid, 'tipo': 'simulado', 'titulo': 'Prova modelo 2: 70 questões no formato do edital (4 h) · diagnóstico',
        'descricao': 'Uma questão por item do edital, nas proporções da prova real. Faça de uma vez, sem conferir na hora: o resultado por matéria e por tópico mostra o que estudar primeiro.',
        'arquivo': ARQ, 'data': HOJE})
with open(CONTEUDO + 'caixa.json', 'w') as f:
    f.write(json.dumps(cx, ensure_ascii=False, indent=2))
