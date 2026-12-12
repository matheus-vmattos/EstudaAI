"""Prova Banestes TB 2026 · modelo 3 (12/12): o resto do edital. Pedido do dono
depois da modelo 2 ("faltou algo do edital?" → "modelo 3"): uma questão por item
do edital que a modelo 2 não mediu, nas proporções da prova (FCC, 70 questões).
Fatos de norma conferidos no texto (fontes abaixo); contas em Python. Rodar desta
pasta."""
import json, random, itertools, datetime as dt, math
from fractions import Fraction as F
from collections import Counter
from caminhos import CONTEUDO

rng = random.Random(1213)
HOJE = '2026-12-12'
TEMA = 'Prova Banestes TB 2026 · modelo 3 (70 questões)'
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


def QO(materia, topico, enun, alts, resol, conceito):
    """alternativas com números: [(chave de ordem, texto, comentário)], a primeira é a certa"""
    m = {F(k): t for k, t, _ in alts}
    Q(materia, topico, enun, F(alts[0][0]), [(F(k), c) for k, _, c in alts[1:]], resol, conceito, fmt=lambda v, m=m: m[v])

# =====================================================================
# PORTUGUÊS (10) — texto original + norma-padrão + Acordo Ortográfico
# =====================================================================
TEXTO = """No meio do caminho tinha uma fatura. Tinha uma fatura no meio do caminho. Quem nunca levou um susto ao abrir o aplicativo do banco no fim do mês? Ninguém planeja ficar devendo; a dívida chega devagar, parcela por parcela, até ocupar a estrada inteira.
Conversei sobre isso com uma gerente de agência. Ela me disse: — O cliente quase nunca chega aqui por causa de uma compra grande. Chega por causa de dez compras pequenas que ele esqueceu.
A observação é simples, mas certeira. O crédito não é vilão: bem usado, antecipa sonhos e resolve emergências. O problema começa quando a soma das parcelas deixa de caber no orçamento e o pagamento mínimo vira hábito."""
APOIO = 'Leia o texto:\n\n' + TEXTO + '\n\n'
QT(PORT, 'Intertextualidade', APOIO + 'As duas primeiras frases do texto estabelecem intertextualidade com',
   [('o poema "No meio do caminho", de Carlos Drummond de Andrade, cujo verso sobre a pedra no caminho é retomado com a troca de "pedra" por "fatura".', 'Certa: o texto imita o verso e a repetição invertida do poema de Drummond.'),
    ('a "Canção do exílio", de Gonçalves Dias, que exalta as belezas da terra natal.', 'A "Canção do exílio" é o poema de "Minha terra tem palmeiras".'),
    ('o soneto de Camões que define o amor como "fogo que arde sem se ver".', 'Não há referência ao soneto de Camões.'),
    ('a letra do Hino Nacional Brasileiro.', 'Não há referência ao Hino.'),
    ('um provérbio popular sobre a economia doméstica, citado entre aspas.', 'Não há provérbio citado; a referência é a um poema.')],
   'Intertextualidade = um texto retoma outro. "No meio do caminho tinha uma pedra / tinha uma pedra no meio do caminho" é o poema de Drummond; o cronista troca "pedra" por "fatura" (paródia) para falar do obstáculo das dívidas.', 'Intertextualidade: reconheça o texto-fonte retomado (citação, alusão, paródia) e o efeito da troca.')
QT(PORT, 'Discurso direto e indireto', APOIO + 'Transpondo para o discurso indireto a primeira frase da fala da gerente (2º parágrafo), obtém-se, de acordo com a norma-padrão:',
   [('Ela me disse que o cliente quase nunca chegava ali por causa de uma compra grande.', 'Certa: "chega" (presente) → "chegava" (pretérito imperfeito) e "aqui" → "ali".'),
    ('Ela me disse que o cliente quase nunca chega aqui por causa de uma compra grande.', 'Manteve o presente e o "aqui" da fala original; no indireto, o tempo recua e o advérbio muda.'),
    ('Ela me disse: o cliente quase nunca chegará ali por causa de uma compra grande.', 'Pôs o futuro, e os dois-pontos mantêm a estrutura de discurso direto.'),
    ('Ela me disse que o cliente quase nunca chegou ali por causa de uma compra grande.', 'O presente habitual ("chega") vira imperfeito ("chegava"), não pretérito perfeito.'),
    ('Ela me disse se o cliente quase nunca chegava ali por causa de uma compra grande.', '"Se" introduz pergunta indireta; a fala é uma afirmação ("que").')],
   'Discurso direto → indireto: a fala vira oração com "que" depois do verbo dizer; o presente vira pretérito imperfeito (chega → chegava) e os dêiticos mudam (aqui → ali, hoje → naquele dia, amanhã → no dia seguinte).', 'Direto → indireto: "disse que…", presente → imperfeito, aqui → ali, amanhã → no dia seguinte.')
QT(PORT, 'Sinonímia e antonímia', APOIO + 'Em "A observação é simples, mas certeira" (3º parágrafo), a palavra "certeira" pode ser substituída, sem alteração do sentido, por',
   [('acertada.', 'Certa: certeira = que acerta, precisa.'),
    ('duvidosa.', 'É quase um antônimo.'),
    ('arriscada.', 'Mudaria o sentido.'),
    ('exagerada.', 'Mudaria o sentido.'),
    ('superficial.', 'O "mas" opõe "simples" a uma qualidade positiva; "superficial" não faz essa oposição.')],
   '"Simples, mas certeira": o "mas" mostra que, apesar de simples, a observação acerta o ponto. Sinônimos: acertada, precisa, exata.', 'Sinonímia: troque a palavra no contexto e veja se o sentido da frase se mantém.')
QT(PORT, 'Elementos estruturais e formação de palavras', 'A palavra formada por derivação parassintética (prefixo e sufixo acrescentados ao mesmo tempo, sem que exista a forma só com um deles) é:',
   [('endividar', 'Certa: en- + dívida + -ar; não existem "endívida" nem "dividar".'),
    ('infelizmente', 'Prefixal e sufixal: existem "infeliz" e "felizmente".'),
    ('desleal', 'Só prefixo (des- + leal).'),
    ('planalto', 'Composição por aglutinação (plano + alto).'),
    ('pontapé', 'Composição por justaposição (ponta + pé).')],
   'Parassíntese: prefixo e sufixo entram juntos; tirando um deles, a palavra não existe (endividar, entardecer, emagrecer). Na derivação prefixal e sufixal, as duas formas intermediárias existem (infeliz, felizmente).', 'Parassintética: prefixo + sufixo ao mesmo tempo (en-dívid-ar); teste se existe a palavra só com um deles.')
QT(PORT, 'Ortografia e acentuação', 'Considerando o Acordo Ortográfico da Língua Portuguesa (promulgado pelo Decreto nº 6.583/2008), todas as palavras estão grafadas corretamente em:',
   [('ideia, voo, papéis', 'Certa: ditongo aberto "ei" em paroxítona perdeu o acento (ideia); "oo" perdeu o circunflexo (voo); oxítona com ditongo aberto mantém o acento (papéis).'),
    ('idéia, vôo, papéis', '"Idéia" e "vôo" perderam o acento.'),
    ('ideia, vôo, papeis', '"Vôo" perdeu o circunflexo, e "papéis" (oxítona) mantém o acento.'),
    ('heróico, creem, herói', '"Heroico" (paroxítona) perdeu o acento; "herói" (oxítona) mantém.'),
    ('assembléia, lêem, céu', '"Assembleia" e "leem" perderam o acento.')],
   'Acordo Ortográfico: Base IX, 3º — sem acento nos ditongos "ei" e "oi" de paroxítonas (ideia, assembleia, heroico); Base VIII, 1º, d — oxítonas com ditongo aberto mantêm o acento (papéis, herói, céu); Base IX, 7º e 8º — sem circunflexo em "creem, leem, deem, veem" e "voo, enjoo".', 'Acentuação: ideia/heroico sem acento (paroxítonas); papéis/herói com acento (oxítonas); voo, enjoo, leem, creem sem circunflexo.')
QT(PORT, 'Flexão nominal', 'A flexão de número está de acordo com a norma-padrão em:',
   [('Os cidadãos aguardavam a abertura da agência.', 'Certa: cidadão → cidadãos.'),
    ('Os escrivões registraram os contratos.', 'O plural de escrivão é escrivães.'),
    ('Os capitões do time abriram conta salário.', 'O plural de capitão é capitães.'),
    ('Os pãos da padaria foram pagos com Pix.', 'O plural de pão é pães.'),
    ('Os alemões abriram conta na agência.', 'O plural de alemão é alemães.')],
   'Palavras em -ão têm três plurais possíveis: -ãos (cidadãos, cristãos, irmãos), -ães (pães, capitães, escrivães, alemães) e -ões (leões, botões). É preciso conhecer as formas mais usadas.', 'Plural de -ão: cidadãos, irmãos; pães, capitães, alemães, escrivães; leões, botões.')
QT(PORT, 'Flexão verbal e correlação de tempos', 'A forma verbal está de acordo com a norma-padrão em:',
   [('Quando o cliente vir o extrato, entenderá a cobrança.', 'Certa: futuro do subjuntivo de "ver" é "vir" (quando eu vir, quando ele vir).'),
    ('Quando o cliente ver o extrato, entenderá a cobrança.', 'O futuro do subjuntivo de "ver" é "vir".'),
    ('Se o gerente intervir, o problema será resolvido.', '"Intervir" segue "vir": se ele intervier.'),
    ('Se o cliente manter a conta, terá desconto.', '"Manter" segue "ter": se ele mantiver.'),
    ('Quando eles proporem um acordo, o banco analisará.', '"Propor" segue "pôr": quando eles propuserem.')],
   'Futuro do subjuntivo de verbos irregulares: ver → vir; vir → vier (intervir → intervier); ter → tiver (manter → mantiver); pôr → puser (propor → propuser). E ele combina com o futuro na outra oração ("quando vir..., entenderá").', 'Futuro do subjuntivo: quando eu vir (ver), vier (vir), tiver/mantiver, puser/propuser.')
QT(PORT, 'Coordenação e subordinação', 'No período "<u>Como a taxa subiu muito</u>, o cliente desistiu do financiamento", a oração sublinhada exprime',
   [('causa.', 'Certa: "como", no início do período, equivale a "porque" (a taxa subiu → o cliente desistiu).'),
    ('comparação.', '"Como" é comparativo quando compara termos ("forte como um touro").'),
    ('conformidade.', 'Conformativo é "como" = "conforme" ("como combinado").'),
    ('concessão.', 'Concessão seria "embora a taxa tivesse subido".'),
    ('condição.', 'Condição seria "se a taxa subir".')],
   'O "como" tem vários sentidos: causal (no início, = porque), comparativo (= tal qual) e conformativo (= conforme). Aqui a oração dá o motivo da desistência: subordinada adverbial causal.', '"Como" no início = porque (causa); "como" = conforme (conformidade); "como" = tal qual (comparação).')
QT(PORT, 'Redação: reescrita e equivalência', 'A frase "Os clientes que pagam a fatura em dia têm desconto na anuidade" terá o sentido ALTERADO se for reescrita como:',
   [('Os clientes, que pagam a fatura em dia, têm desconto na anuidade.', 'Certa: com vírgulas, a oração vira explicativa e passa a dizer que TODOS os clientes pagam em dia e têm desconto.'),
    ('Têm desconto na anuidade os clientes que pagam a fatura em dia.', 'Só inverteu a ordem: o sentido se mantém.'),
    ('Os clientes que pagam em dia a fatura têm desconto na anuidade.', 'Só mudou a posição de "em dia".'),
    ('Os clientes que quitam a fatura em dia têm desconto na anuidade.', '"Quitam" e "pagam" são equivalentes aqui.'),
    ('Na anuidade, os clientes que pagam a fatura em dia têm desconto.', 'Só deslocou o adjunto.')],
   'Oração adjetiva restritiva (sem vírgulas) separa uma parte do grupo: só os clientes que pagam em dia. A explicativa (entre vírgulas) fala do grupo inteiro: os clientes (todos), que pagam em dia. Colocar ou tirar as vírgulas muda o sentido.', 'Restritiva (sem vírgula) = só uma parte; explicativa (com vírgulas) = todos.')
QT(PORT, 'Concordância nominal', 'A concordância nominal está de acordo com a norma-padrão em:',
   [('Seguem anexas as cópias dos contratos.', 'Certa: "anexo" é adjetivo e concorda com "as cópias".'),
    ('Segue anexo as cópias dos contratos.', '"Anexas" deve concordar com "as cópias" (e o verbo, "seguem").'),
    ('A cliente ficou meia preocupada com a fatura.', '"Meio" (= um pouco) é advérbio e não varia: "meio preocupada".'),
    ('É proibida entrada de pessoas sem crachá.', 'Sem artigo, a expressão fica invariável: "É proibido entrada"; com artigo, "É proibida a entrada".'),
    ('Elas mesmo assinaram os documentos.', '"Mesmo" (= próprias) concorda: "Elas mesmas".')],
   'Anexo, incluso, obrigado e mesmo são adjetivos: concordam com o substantivo (anexas as cópias; elas mesmas). Meio, como advérbio (= um pouco), não varia (meio preocupada). "É proibido/necessário/bom" fica invariável sem artigo e concorda com artigo (é proibida A entrada).', 'Anexo e mesmo concordam; meio (advérbio) não varia; "é proibido" sem artigo não varia.')

# =====================================================================
# MATEMÁTICA E RACIOCÍNIO LÓGICO (10)
# =====================================================================
D = [(0, 1), (-1, 0), (0, -1), (1, 0)]  # norte, oeste, sul, leste (virar à esquerda = +1)
x = y = 0; h = 0
for passo, vira in [(3, None), (2, 'E'), (3, 'E')]:
    if vira == 'E': h = (h + 1) % 4
    x += D[h][0] * passo; y += D[h][1] * passo
assert (x, y) == (-2, 0)
QT(MRL, 'Orientação espacial', 'Saindo da agência, uma pessoa anda 3 quadras para o norte, vira à esquerda e anda 2 quadras, vira à esquerda novamente e anda 3 quadras. Ao final, em relação à agência, ela está',
   [('2 quadras a oeste.', 'Certa: norte 3, esquerda (oeste) 2, esquerda de novo (sul) 3: o norte e o sul se anulam e sobram 2 a oeste.'),
    ('2 quadras a leste.', 'Virar à esquerda indo para o norte leva para o OESTE.'),
    ('3 quadras ao norte.', 'As 3 quadras para o sul anulam as 3 para o norte.'),
    ('8 quadras a oeste.', 'Somou todas as quadras, sem considerar as direções.'),
    ('no mesmo ponto de partida.', 'Sobram as 2 quadras andadas para oeste.')],
   'Desenhe: de frente para o norte, a esquerda é oeste; de frente para o oeste, a esquerda é sul. Norte 3 e sul 3 se anulam; fica o deslocamento de 2 quadras para oeste.', 'Orientação: indo para o norte, esquerda = oeste e direita = leste. Some as direções opostas com sinal.')
GR = {2: '2 – 4 – 6', 3: '3 – 6 – 9', 4: '4 – 8 – 12', 5: '5 – 10 – 16', 6: '6 – 12 – 18'}
assert all([int(t) for t in GR[k].split(' – ')] == [k, 2 * k, 3 * k] for k in (2, 3, 4, 6)) and GR[5].split(' – ')[2] != '15'
Q(MRL, 'Discriminação de elementos', 'Quatro dos cinco grupos de números abaixo seguem a mesma regra de formação. O grupo que NÃO segue essa regra é:',
  5, [(2, 'Segue a regra: n, 2n, 3n.'), (3, 'Segue a regra: n, 2n, 3n.'), (4, 'Segue a regra: n, 2n, 3n.'), (6, 'Segue a regra: n, 2n, 3n.')],
  'Regra: cada grupo é n, 2n, 3n (2-4-6, 3-6-9, 4-8-12, 6-12-18). No grupo do 5, o terceiro número deveria ser 15, e não 16.', 'Discriminação de elementos: ache a regra comum e o elemento que foge dela.', fmt=lambda v: GR[int(v)])
QT(MRL, 'Raciocínio verbal: negação', 'A negação lógica da afirmação "Todos os clientes pagaram a fatura em dia" é:',
   [('Algum cliente não pagou a fatura em dia.', 'Certa: para negar "todos", basta UM que não.'),
    ('Nenhum cliente pagou a fatura em dia.', 'Isso é o contrário extremo, não a negação.'),
    ('Todos os clientes não pagaram a fatura em dia.', 'Equivale a "nenhum pagou": forte demais.'),
    ('Algum cliente pagou a fatura em dia.', 'Isso não contradiz a afirmação original.'),
    ('Todos os clientes pagaram a fatura atrasada.', 'Não é a negação.')],
   'Negação de "todo A é B" = "algum A não é B" (existe pelo menos um que não). Negação de "algum A é B" = "nenhum A é B". Você errou negação de "algum" e de "ou" no nível 2: é a mesma família.', 'Negações: todo → algum… não; algum → nenhum; nenhum → algum.')
SUP = str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')
P = {20: '2' + '20'.translate(SUP), 21: '2' + '21'.translate(SUP), 40: '2' + '40'.translate(SUP), 42: '2' + '42'.translate(SUP), 80: '2' + '80'.translate(SUP)}
assert 2 ** 20 + 2 ** 20 == 2 ** 21
Q(MRL, 'Potenciação', 'O valor de 2²⁰ + 2²⁰ é igual a',
  21, [(20, 'Somar duas potências iguais dobra o valor: 2 × 2²⁰ = 2²¹.'), (40, 'Somou os expoentes: isso vale na MULTIPLICAÇÃO (2²⁰ × 2²⁰ = 2⁴⁰).'),
       (42, 'Somou expoentes e ainda acrescentou 2.'), (80, 'Multiplicou os expoentes por 4.')],
  '2²⁰ + 2²⁰ = 2 × 2²⁰ = 2¹ × 2²⁰ = 2²¹. Somar expoentes só vale para multiplicar potências de mesma base.', 'Potências: aᵐ × aⁿ = aᵐ⁺ⁿ; mas aⁿ + aⁿ = 2·aⁿ.', fmt=lambda v: P[int(v)])
ex = -3 ** 2 + F((-2) ** 3, 4) - (-5); assert ex == -6
Q(MRL, 'Expressões numéricas e números inteiros', 'O valor da expressão −3² + (−2)³ ÷ 4 − (−5) é',
  ex, [(F(-16), 'Somou o −5 em vez de subtrair (menos com menos = mais).'), (F(12), 'Tratou −3² como (−3)² = 9.'), (F(4), 'Errou os sinais de −3² e de (−2)³.'), (F(-2), 'Errou o sinal de (−2)³.'), (F(-8), 'Esqueceu de dividir por 4.')],
  '−3² = −9 (a potência vem antes do sinal). (−2)³ = −8; −8 ÷ 4 = −2. −(−5) = +5. Total: −9 − 2 + 5 = −6.', 'Ordem: potências, depois × e ÷, depois + e −. −3² = −9, mas (−3)² = 9.', fmt=lambda v: num(v).replace('-', '−'))
g16 = F(1, 6); assert g16 + F(1, 3) == F(1, 2)
Q(MRL, 'Números racionais', 'O resultado de 0,1666… + 1/3 é igual a',
  F(1, 2), [(F(1, 6), 'Esse é só o valor de 0,1666….'), (F(4, 9), 'Usou 1/9 em vez de 1/6 para a dízima.'), (F(7, 12), 'Errou a geratriz.'), (F(2, 3), 'Somou 1/3 duas vezes.')],
  'Geratriz de 0,1666…: (16 − 1)/90 = 15/90 = 1/6. Então 1/6 + 1/3 = 1/6 + 2/6 = 3/6 = 1/2.', 'Dízima com parte não periódica: (número sem vírgula até o período − parte que não repete) ÷ (9 por algarismo do período e 0 por algarismo não periódico).', fmt=lambda v: f'{v.numerator}/{v.denominator}')
an = math.factorial(5) // math.factorial(2); assert an == 60
Q(MRL, 'Contagem: permutações', 'O número de anagramas (todas as ordens possíveis das letras) da palavra PAGAR é',
  an, [(120, 'Usou 5!, mas há duas letras A iguais: divida por 2!.'), (24, 'Usou 4!.'), (30, 'Dividiu por 2 duas vezes.'), (240, 'Multiplicou por 2 em vez de dividir.')],
  'PAGAR tem 5 letras, com o A repetido 2 vezes. Permutação com repetição: 5! ÷ 2! = 120 ÷ 2 = 60.', 'Permutação com repetição: n! dividido pelo fatorial de cada letra repetida.', fmt=lambda v: num(v))
Q(MRL, 'Contagem: princípios aditivo e multiplicativo', 'Um cliente vai escolher uma aplicação entre 3 CDBs ou 2 LCIs diferentes e, depois, um prazo entre 4 opções. O número de escolhas possíveis é',
  20, [(9, 'Somou tudo (3 + 2 + 4).'), (24, 'Multiplicou tudo (3 × 2 × 4): CDB OU LCI se soma.'), (10, 'Contou só os produtos e dobrou.'), (14, 'Fez 3 × 2 + 4 + 4.')],
  'Produto: 3 CDBs OU 2 LCIs → 3 + 2 = 5 opções (princípio aditivo). E depois o prazo: 5 × 4 = 20 (princípio multiplicativo).', '"Ou" entre casos que se excluem: soma; "e" (etapas): multiplica.', fmt=lambda v: num(v))
sec = F(540) * F(120, 360); assert sec == 180
Q(MRL, 'Gráficos de setores', 'Em uma pesquisa com 540 clientes, representada em gráfico de setores, o setor correspondente à opção "cartão de crédito" tem ângulo central de 120°. O número de clientes que escolheram essa opção é',
  sec, [(F(120), 'Usou o ângulo como número de clientes.'), (F(135), 'Usou 90° (um quarto).'), (F(216), 'Usou 40% do total.'), (F(270), 'Usou metade do total.')],
  'O círculo inteiro (360°) representa os 540 clientes. 120° é 120/360 = 1/3 do círculo → 540 ÷ 3 = 180 clientes.', 'Setores: ângulo ÷ 360° = fração do total.', fmt=lambda v: num(v) + ' clientes')
mu = F(64) * F(5, 8); assert mu == 40
Q(MRL, 'Razões e proporções', 'Em uma equipe de 64 pessoas, a razão entre o número de homens e o de mulheres é 3/5. O número de mulheres é',
  mu, [(F(24), 'Esse é o número de homens.'), (F(32), 'Dividiu ao meio.'), (F(48), 'Usou 3/4.'), (F(38), 'Calculou 3/5 de 64 (≈ 38,4): a razão é entre homens e mulheres, não do total.')],
  'Razão 3 para 5 → 3 + 5 = 8 partes. Cada parte = 64 ÷ 8 = 8 pessoas. Mulheres: 5 × 8 = 40 (homens: 24).', 'Razão a/b num total: total ÷ (a + b) = valor de cada parte.', fmt=lambda v: num(v))

# =====================================================================
# ATUALIDADES DO MERCADO FINANCEIRO (5)
# =====================================================================
QT(ATU, 'Open Finance', 'Entre os objetivos do Open Finance (Sistema Financeiro Aberto), previstos na Resolução Conjunta BCB/CMN nº 1/2020, está',
   [('promover a concorrência e incentivar a inovação no sistema financeiro.', 'Certa: art. 3º (inovação, concorrência, eficiência do SFN e do SPB, cidadania financeira).'),
    ('permitir o compartilhamento de dados dos clientes sem o seu consentimento.', 'O compartilhamento depende sempre de consentimento.'),
    ('substituir o Pix como meio de pagamento oficial.', 'Não é objetivo do Open Finance.'),
    ('obrigar o cliente a manter conta em todas as instituições participantes.', 'Não há essa obrigação.'),
    ('centralizar no Banco Central os saldos de todos os correntistas.', 'Não é isso: é compartilhamento padronizado entre instituições.')],
   'Res. Conjunta 1/2020: Open Finance = compartilhamento padronizado de dados e serviços entre instituições, sempre com consentimento do cliente. Objetivos (art. 3º): inovação, concorrência, eficiência do SFN e do SPB, cidadania financeira. Princípios (art. 4º): transparência, segurança e privacidade, qualidade dos dados, tratamento não discriminatório, reciprocidade e interoperabilidade.', 'Open Finance: compartilhamento com consentimento; objetivos = inovação, concorrência, eficiência, cidadania financeira.')
QT(ATU, 'Fintechs, bancos digitais e instituições de pagamento', 'Segundo a página oficial do Banco Central sobre o Sistema Financeiro Nacional, as instituições de pagamento',
   [('não compõem o Sistema Financeiro Nacional, mas são reguladas e fiscalizadas pelo Banco Central, conforme as diretrizes do CMN.', 'Certa.'),
    ('compõem o Sistema Financeiro Nacional como instituições financeiras e podem conceder empréstimos.', 'Não são instituições financeiras e não podem fazer atividade privativa delas.'),
    ('são reguladas pela CVM, por emitirem valores mobiliários.', 'Quem regula e fiscaliza é o Banco Central.'),
    ('não estão sujeitas a nenhuma regulação, por operarem apenas pela internet.', 'São reguladas e fiscalizadas pelo BC.'),
    ('são supervisionadas pela Susep, junto com as seguradoras.', 'A Susep supervisiona seguros, previdência aberta e capitalização.')],
   'Página do SFN no site do BCB: as instituições de pagamento não compõem o SFN, mas são reguladas e fiscalizadas pelo BC, segundo diretrizes do CMN. E pela Lei 12.865/2013 (art. 6º, § 2º), não podem fazer atividades privativas de instituição financeira.', 'IP: fora do SFN, mas regulada e fiscalizada pelo BC; não empresta como banco.')
QT(ATU, 'Moedas digitais e ativos virtuais', 'De acordo com a Lei nº 14.478/2022, NÃO se inclui no conceito de ativo virtual',
   [('a moeda eletrônica de que trata a Lei nº 12.865/2013.', 'Certa: está expressamente fora do conceito (art. 3º).'),
    ('a representação digital de valor usada para realizar pagamentos.', 'Isso é justamente o conceito de ativo virtual.'),
    ('a representação digital de valor usada com propósito de investimento.', 'Também está no conceito.'),
    ('a representação digital de valor negociada por meios eletrônicos.', 'Está no conceito.'),
    ('a representação digital de valor transferida por meios eletrônicos.', 'Está no conceito.')],
   'Lei 14.478/2022, art. 3º: ativo virtual é a representação digital de valor negociada ou transferida por meios eletrônicos, para pagamentos ou investimento. Fora do conceito: moeda nacional e estrangeiras, moeda eletrônica (Lei 12.865), pontos de fidelidade, valores mobiliários e ativos financeiros regulados.', 'Ativo virtual: valor digital para pagar ou investir; fora: moeda nacional/estrangeira, moeda eletrônica, pontos de fidelidade, valores mobiliários.')
QT(ATU, 'Inclusão financeira e papel social dos bancos', 'De acordo com o Guia de Conduta Ética do Sistema Financeiro Banestes, a função social do Banestes inclui',
   [('colaborar com a democratização do crédito e a inclusão financeira no Espírito Santo.', 'Certa: item 3.4 do Guia.'),
    ('atender exclusivamente grandes empresas, para garantir a solidez do banco.', 'O Guia fala em inclusão financeira e democratização do crédito.'),
    ('substituir o Banco Central na execução da política monetária no estado.', 'Não é papel do Banestes.'),
    ('fixar as taxas de juros praticadas pelos demais bancos do estado.', 'Não é papel do Banestes.'),
    ('restringir o crédito a quem já possui investimentos no banco.', 'Contraria a democratização do crédito.')],
   'Guia Banestes, 3.4 (Função social): gerar valor à sociedade com as atividades bancárias, contribuindo para o desenvolvimento econômico sustentável do Espírito Santo e colaborando com a democratização do crédito e a inclusão financeira.', 'Banestes: democratização do crédito e inclusão financeira no ES.')
QT(ATU, 'Sustentabilidade e ESG no mercado financeiro', 'A Resolução CMN nº 4.945/2021 lista as partes interessadas que a instituição deve considerar na sua Política de Responsabilidade Social, Ambiental e Climática (PRSAC). NÃO consta dessa lista:',
   [('o governo federal e os órgãos reguladores.', 'Certa: governo e reguladores não estão na lista do art. 3º, § 1º, V.'),
    ('os clientes e usuários dos produtos e serviços.', 'Estão na lista.'),
    ('a comunidade interna da instituição.', 'Está na lista.'),
    ('os fornecedores e prestadores de serviços terceirizados relevantes.', 'Estão na lista.'),
    ('os investidores em títulos emitidos pela instituição.', 'Estão na lista.')],
   'Res. CMN 4.945/2021, art. 3º, § 1º, V: partes interessadas = clientes e usuários; comunidade interna; fornecedores e terceirizados relevantes; investidores em títulos da instituição; e demais pessoas impactadas, conforme critérios da instituição. A PRSAC vale para as instituições do S1 ao S5 (art. 2º).', 'PRSAC: partes interessadas = clientes, comunidade interna, fornecedores, investidores (não governo/reguladores).')

# =====================================================================
# ÉTICA, COMPLIANCE E ESG (5)
# =====================================================================
QT(ETI, 'Ética e moral; ética no serviço público', 'Segundo as regras deontológicas do Código de Ética Profissional do Servidor Público Civil do Poder Executivo Federal (Decreto nº 1.171/1994), o servidor',
   [('deve decidir não somente entre o legal e o ilegal, mas principalmente entre o honesto e o desonesto.', 'Certa: Seção I, II.'),
    ('deve observar a moralidade apenas no exercício do cargo, sendo livre a conduta fora dele.', 'Dignidade e decoro valem no cargo ou fora dele (Seção I, I).'),
    ('cumpre seu dever ético apenas obedecendo ao que é legal.', 'O decreto vai além do legal: o honesto e o desonesto.'),
    ('deve ter como fim o interesse da própria repartição.', 'O fim é sempre o bem comum (Seção I, III).'),
    ('pode escolher entre o conveniente e o inconveniente sem considerar a moralidade.', 'A escolha ética é central no decreto.')],
   'Decreto 1.171/1994, regras deontológicas: I dignidade, decoro, zelo e eficácia no cargo ou fora dele; II decidir não só entre legal e ilegal, mas principalmente entre honesto e desonesto; III a moralidade não se limita ao bem e ao mal: o fim é sempre o bem comum.', 'Ética no serviço público: honesto × desonesto, dentro e fora do cargo, com fim no bem comum.')
QT(ETI, 'Governança corporativa', 'Pela Lei nº 13.303/2016 (Lei das Estatais), na estrutura de governança das empresas públicas e sociedades de economia mista,',
   [('a área de conformidade e gestão de riscos vincula-se ao diretor-presidente, e a auditoria interna vincula-se ao Conselho de Administração.', 'Certa: art. 9º, §§ 2º e 3º.'),
    ('a auditoria interna vincula-se ao diretor-presidente, e a área de conformidade, ao Conselho Fiscal.', 'Inverteu as vinculações.'),
    ('a área de conformidade e a auditoria interna formam uma única unidade, subordinada à área comercial.', 'São funções distintas, e nenhuma fica na área comercial.'),
    ('não é obrigatório o Código de Conduta e Integridade.', 'É obrigatório (art. 9º, § 1º).'),
    ('o treinamento sobre o Código de Conduta é facultativo.', 'O treinamento é periódico, no mínimo anual (art. 9º, § 1º).')],
   'Lei 13.303/2016, art. 9º: controle interno do dia a dia, área de conformidade e gestão de riscos (ligada ao diretor-presidente, § 2º, podendo reportar direto ao Conselho de Administração se houver suspeita sobre ele, § 4º) e auditoria interna com Comitê de Auditoria (ligada ao Conselho de Administração, § 3º). § 1º: Código de Conduta e Integridade com canal de denúncia, proteção contra retaliação e treinamento ao menos anual.', 'Estatais: compliance → diretor-presidente; auditoria interna → Conselho de Administração.')
QT(ETI, 'Integridade e transparência', 'Para o Guia de Conduta Ética do Banestes, o princípio da transparência significa',
   [('comprometer-se com a verdade, observando o sigilo onde ele for exigido.', 'Certa: item 4.11.'),
    ('divulgar a qualquer pessoa as informações dos clientes, em nome da verdade.', 'A transparência vem junto com o sigilo exigido.'),
    ('dispensar o sigilo bancário quando o cliente for empregado do banco.', 'Não há essa previsão.'),
    ('informar apenas o que for favorável à instituição.', 'Contraria o compromisso com a verdade.'),
    ('publicar mensalmente a remuneração de cada empregado.', 'Não é a definição do Guia.')],
   'Guia Banestes: Integridade (4.8) = honestidade e retidão; Transparência (4.11) = compromisso com a verdade, observando o sigilo onde exigido, e fornecer aos órgãos apuradores, quando solicitado, comprovantes de bens e rendas; Responsabilidade (4.14) = quanto mais alto o cargo, maior a responsabilidade.', 'Transparência no Guia = verdade + sigilo onde exigido.')
QO(ETI, 'Agenda 2030 e ODS', 'Entre os 17 Objetivos de Desenvolvimento Sustentável (ODS) da Agenda 2030, aquele que trata diretamente da inclusão econômica e social e da redução das diferenças entre pessoas e países é o ODS',
   [(10, '10 – Redução das desigualdades', 'Certa.'),
    (8, '8 – Trabalho decente e crescimento econômico', 'O ODS 8 trata de emprego e crescimento.'),
    (12, '12 – Consumo e produção responsáveis', 'O ODS 12 trata de consumo e produção.'),
    (13, '13 – Ação contra a mudança global do clima', 'O ODS 13 trata do clima.'),
    (16, '16 – Paz, justiça e instituições eficazes', 'O ODS 16 trata de paz e instituições.')],
   'Os 17 ODS (nomes oficiais da ONU Brasil) incluem: 8 Trabalho decente e crescimento econômico; 10 Redução das desigualdades; 12 Consumo e produção responsáveis; 13 Ação contra a mudança global do clima; 16 Paz, justiça e instituições eficazes. A inclusão financeira se liga ao 10.', 'ODS mais ligados a banco: 8 (emprego), 10 (desigualdades/inclusão), 13 (clima), 16 (instituições/corrupção).')
QT(ETI, 'Ética nas instituições financeiras', 'A Resolução CMN nº 4.949/2021 estabelece que, no relacionamento com clientes e usuários, as instituições financeiras devem observar os princípios de',
   [('ética, responsabilidade, transparência e diligência.', 'Certa: art. 2º.'),
    ('lucratividade, celeridade, sigilo e competitividade.', 'Não são os princípios da norma.'),
    ('legalidade, impessoalidade, moralidade e publicidade.', 'São princípios da administração pública, não os do art. 2º.'),
    ('ética, lucratividade, segurança e rapidez.', 'Lucratividade e rapidez não estão no art. 2º.'),
    ('transparência, sigilo, isonomia e economia.', 'Não são os princípios da norma.')],
   'Res. CMN 4.949/2021, art. 2º: ética, responsabilidade, transparência e diligência, propiciando convergência de interesses e imagem de credibilidade, segurança e competência. Art. 3º: tratamento justo e equitativo, considerando perfis e vulnerabilidades.', 'Relacionamento com cliente (Res. 4.949): ética, responsabilidade, transparência e diligência.')

# =====================================================================
# CONHECIMENTOS BANCÁRIOS (15)
# =====================================================================
QT(BANC, 'Sistema Financeiro Nacional: estrutura', 'Na estrutura do Sistema Financeiro Nacional, as sociedades de capitalização e as entidades abertas de previdência complementar são supervisionadas',
   [('pela Susep, sob as normas do CNSP.', 'Certa.'),
    ('pelo Banco Central, sob as normas do CMN.', 'O BC supervisiona bancos, cooperativas, consórcios etc.'),
    ('pela Previc, sob as normas do CNPC.', 'Previc/CNPC cuidam das FECHADAS (fundos de pensão).'),
    ('pela CVM, sob as normas do CMN.', 'A CVM supervisiona o mercado de valores mobiliários.'),
    ('diretamente pelo Ministério da Fazenda, sem órgão supervisor.', 'Há supervisor: a Susep.')],
   'Três "trilhos" (página do SFN do BCB): CMN → Banco Central e CVM; CNSP → Susep (seguros, resseguros, previdência ABERTA e capitalização); CNPC → Previc (previdência FECHADA). Capitalização: DL 261/1967, art. 3º (CNSP normatiza; Susep executa e fiscaliza).', 'SFN: CMN/BC/CVM; CNSP/Susep (seguro, capitalização, previdência aberta); CNPC/Previc (fechada).')
QT(BANC, 'Regulação e supervisão', 'O Conselho de Recursos do Sistema Financeiro Nacional (CRSFN) é o órgão que',
   [('julga, em última instância administrativa, os recursos contra sanções aplicadas pelo Banco Central e pela CVM.', 'Certa.'),
    ('define a meta da taxa Selic.', 'Isso é do Copom.'),
    ('fixa a meta de inflação.', 'Isso é do CMN.'),
    ('fiscaliza as seguradoras e as entidades abertas de previdência.', 'Isso é da Susep.'),
    ('emite moeda e executa a política monetária.', 'Isso é do Banco Central.')],
   'Página do SFN no BCB: o CRSFN, órgão do Ministério da Fazenda, julga em última instância administrativa os recursos contra sanções aplicadas pelo BC e pela CVM.', 'CRSFN: "tribunal" administrativo de recursos contra punições do BC e da CVM.')
QT(BANC, 'Produtos e serviços bancários: contas', 'Pela Resolução CMN nº 4.753/2019, a abertura e o encerramento de conta de depósitos podem ser feitos',
   [('por qualquer canal de atendimento da instituição, inclusive eletrônico, mas não por canal de telefonia por voz.', 'Certa: art. 3º.'),
    ('apenas presencialmente, na agência, com assinatura do titular.', 'Pode ser por qualquer canal, inclusive eletrônico.'),
    ('apenas por telefone, com gravação da ligação.', 'O canal de telefonia por voz é justamente o vedado.'),
    ('somente por correspondente bancário.', 'Pode ser por qualquer canal da instituição (exceto voz).'),
    ('sem identificação do titular, desde que o saldo seja baixo.', 'É preciso identificar e qualificar o titular (art. 2º); pode haver qualificação simplificada, com limites.')],
   'Res. CMN 4.753/2019: identificar e qualificar o titular, checando bancos de dados públicos ou privados (art. 2º; admite qualificação simplificada com limites); abrir e encerrar por qualquer canal, inclusive eletrônico, exceto telefone de voz (art. 3º); encerrar por irregularidade grave nas informações (art. 6º).', 'Conta: qualquer canal, inclusive app, mas nunca por telefone de voz.')
Q(BANC, 'Serviços essenciais (tarifas)', 'Segundo a Resolução CMN nº 3.919/2010, entre os serviços essenciais de conta de depósitos à vista de pessoa natural, gratuitos, está a realização, por mês, de um número de saques em guichê de caixa ou terminal de autoatendimento igual a',
  4, [(2, 'Dois saques é o limite da POUPANÇA (inciso II).'), (3, 'São quatro na conta corrente.'), (5, 'São quatro.'), (10, '10 é o número de folhas de cheque.')],
  'Res. 3.919, art. 2º, I (conta à vista, pessoa natural): cartão de débito; até 4 saques por mês; até 2 transferências entre contas da própria instituição; até 2 extratos dos últimos 30 dias; até 10 folhas de cheque; consultas pela internet. Na poupança (inciso II): 2 saques, 2 transferências para conta do mesmo titular e 2 extratos.', 'Serviços essenciais (conta corrente, por mês): 4 saques, 2 transferências, 2 extratos, 10 folhas de cheque; poupança: 2 saques.', fmt=lambda v: num(v))
Q(BANC, 'Meios de pagamento: cheque', 'Pela Lei nº 7.357/1985, o cheque emitido no mesmo lugar onde deve ser pago tem prazo de apresentação, contado da data de emissão, de',
  30, [(15, 'O prazo é de 30 dias.'), (60, '60 dias é o prazo do cheque emitido em OUTRO lugar do País ou no exterior.'), (90, 'Não é prazo da lei.'), (180, '6 meses é a prescrição da execução, contada do fim do prazo de apresentação.')],
  'Lei 7.357/1985, art. 33: apresentação em 30 dias (mesma praça) ou 60 dias (outro lugar do País ou exterior), contados da emissão. Art. 59: a execução prescreve em 6 meses contados do fim do prazo de apresentação. Art. 32: o cheque é pagável à vista, mesmo "pré-datado".', 'Cheque: 30 dias (mesma praça) / 60 dias (outra praça); prescrição 6 meses após o fim da apresentação; sempre pagável à vista.', fmt=lambda v: num(v) + ' dias')
QT(BANC, 'Meios de pagamento: cheque', 'Um cliente emitiu um cheque com data futura ("pré-datado") e o portador o apresentou ao banco antes dessa data. Pela Lei nº 7.357/1985,',
   [('o cheque é pagável à vista e, havendo fundos, deve ser pago no dia da apresentação.', 'Certa: art. 32.'),
    ('o banco deve recusar o pagamento até a data escrita no cheque.', 'A lei manda pagar no dia da apresentação.'),
    ('o cheque perde a validade por ter data futura.', 'Continua válido e pagável à vista.'),
    ('o portador comete crime ao apresentá-lo antes da data.', 'A Lei do Cheque não prevê isso.'),
    ('o pagamento só pode ocorrer após a compensação do mês seguinte.', 'É pagável à vista.')],
   'Lei 7.357/1985, art. 32: o cheque é pagável à vista; considera-se não escrita qualquer menção em contrário, e o cheque apresentado antes do dia indicado como data de emissão é pagável no dia da apresentação.', 'Cheque é ordem de pagamento à vista: "pré-datado" apresentado antes é pago no dia.')
QT(BANC, 'Crédito: cheque especial', 'Pela Resolução CMN nº 4.765/2019, os juros do cheque especial',
   [('são limitados a 8% ao mês.', 'Certa: art. 3º.'),
    ('são livres, definidos pela instituição sem limite.', 'Há limite de 8% ao mês.'),
    ('são limitados a 100% do valor original da dívida, como no rotativo do cartão.', 'Esse teto é do rotativo/parcelado do cartão (Lei 14.690).'),
    ('são limitados à taxa Selic do mês.', 'O limite é de 8% ao mês.'),
    ('são proibidos para pessoas físicas.', 'São permitidos, com limite.')],
   'Res. CMN 4.765/2019: cheque especial = limite de crédito rotativo vinculado à conta de depósitos à vista (art. 1º); juros limitados a 8% ao mês (art. 3º). Não confundir com o rotativo do cartão (Res. 4.549 e Lei 14.690).', 'Cheque especial: até 8% ao mês (Res. 4.765); cartão: juros+encargos até 100% do valor original.')
QT(BANC, 'Investimentos', 'Para a pessoa física, a Letra de Crédito Imobiliário (LCI) e a Letra de Crédito do Agronegócio (LCA)',
   [('têm rendimento isento de imposto de renda e contam com a garantia do FGC, nos limites do regulamento.', 'Certa: Lei 11.033/2004, art. 3º; Res. CMN 4.222/2013, Anexo II.'),
    ('pagam imposto de renda pela tabela regressiva e não têm garantia do FGC.', 'São isentas para PF e cobertas pelo FGC.'),
    ('são cotas de fundos de investimento, sem garantia do FGC.', 'São títulos de emissão de instituições, cobertos pelo FGC.'),
    ('são títulos públicos emitidos pelo Tesouro Nacional.', 'São títulos privados de instituições financeiras.'),
    ('são isentas de IR apenas para pessoas jurídicas.', 'A isenção é para pessoa física.')],
   'Lei 11.033/2004, art. 3º: rendimentos de LCI e LCA são isentos de IR para pessoa física. Res. CMN 4.222/2013, Anexo II, art. 2º: LCI e LCA estão entre os créditos cobertos pelo FGC (fora: cotas de fundos de investimento).', 'LCI/LCA: isentas de IR para PF e cobertas pelo FGC.')
fgc = min(F(180000) + F(120000), F(250000)); assert fgc == 250000
Q(BANC, 'Fundo Garantidor de Créditos', 'Um cliente tem R$ 180.000,00 em CDB no banco X e R$ 120.000,00 em LCI no banco Y, ambos do mesmo conglomerado financeiro. Em caso de intervenção no conglomerado, a garantia ordinária do FGC alcança, no máximo,',
  fgc, [(F(120000), 'Considerou só a LCI.'), (F(180000), 'Considerou só o CDB.'), (F(300000), 'Somou tudo; o limite é por pessoa no conglomerado.'), (F(500000), 'Contou R$ 250 mil por banco; no mesmo conglomerado, é um limite só.')],
  'Res. CMN 4.222/2013, Anexo II, art. 2º, § 3º: até R$ 250 mil por pessoa, somando tudo na mesma instituição OU no mesmo conglomerado. R$ 180 mil + R$ 120 mil = R$ 300 mil → garantia de R$ 250 mil.', 'FGC: R$ 250 mil por pessoa, por instituição ou conglomerado; fundos de investimento ficam fora.', fmt=brl)
QT(BANC, 'Títulos de capitalização', 'Conforme o Decreto-Lei nº 261/1967, as sociedades de capitalização',
   [('oferecem ao público planos para a formação de um capital mínimo, pago ao titular no prazo máximo do plano, e são fiscalizadas pela Susep.', 'Certa: art. 1º, parágrafo único, e art. 3º.'),
    ('são fiscalizadas pelo Banco Central, por captarem recursos do público.', 'Capitalização é Susep (sob o CNSP).'),
    ('oferecem seguros de vida com cobertura por morte.', 'Seguro de vida é outro produto.'),
    ('são reguladas pela CVM, por emitirem valores mobiliários.', 'Quem fiscaliza é a Susep; as normas são do CNSP.'),
    ('garantem rentabilidade igual à da poupança.', 'Não há essa garantia na lei.')],
   'DL 261/1967: a sociedade de capitalização oferece, por planos aprovados, a formação de um capital mínimo pago em dinheiro ao titular em prazo máximo previsto (art. 1º, parágrafo único). Sistema Nacional de Capitalização (art. 3º): CNSP (fixa, privativamente, as normas) e Susep (executa e fiscaliza).', 'Capitalização: formar capital mínimo; CNSP normatiza, Susep fiscaliza.')
Q(BANC, 'Previdência complementar aberta: tributação', 'Pela Lei nº 11.053/2004, no regime de tributação regressiva dos planos de previdência complementar, os recursos acumulados por prazo superior a 10 anos sofrem incidência de imposto de renda à alíquota de',
  10, [(15, '15% é a alíquota de 8 a 10 anos.'), (20, '20% é a de 6 a 8 anos.'), (25, '25% é a de 4 a 6 anos.'), (35, '35% é a de até 2 anos.')],
  'Lei 11.053/2004, art. 1º (tabela regressiva): até 2 anos 35%; 2 a 4, 30%; 4 a 6, 25%; 6 a 8, 20%; 8 a 10, 15%; mais de 10 anos, 10%. Quanto mais tempo acumulado, menor o imposto.', 'Tabela regressiva: 35% (até 2 anos) caindo 5 pontos a cada 2 anos até 10% (mais de 10 anos).', fmt=lambda v: num(v) + '%')
QT(BANC, 'Meios eletrônicos de pagamento e inovação', 'Segundo a Resolução CMN nº 4.282/2013, a regulação dos arranjos e das instituições de pagamento deve observar objetivos como',
   [('a interoperabilidade dentro do arranjo e entre arranjos diferentes, a inovação e a solidez e eficiência.', 'Certa: art. 3º.'),
    ('a exclusividade de cada instituição em seu arranjo, impedindo a interoperabilidade.', 'O objetivo é justamente a interoperabilidade.'),
    ('a padronização de um único modelo de negócio para todas as instituições.', 'A norma busca diversidade de modelos de negócio.'),
    ('a proibição de novas instituições, para preservar a solidez.', 'A norma busca inovação.'),
    ('a fixação de tarifas iguais para todos os arranjos.', 'Não é objetivo da norma.')],
   'Res. CMN 4.282/2013, art. 3º: entre os objetivos da regulação dos arranjos e das instituições de pagamento estão a interoperabilidade (no arranjo e entre arranjos), a inovação e a diversidade de modelos de negócio, e a solidez e eficiência.', 'Arranjos de pagamento: interoperabilidade, inovação/diversidade, solidez e eficiência.')
QT(BANC, 'Captação, intermediação e aplicação de recursos', 'Pela Lei nº 4.595/1964, a pessoa física que exerça, de forma permanente ou eventual, a coleta, a intermediação ou a aplicação de recursos financeiros de terceiros',
   [('equipara-se às instituições financeiras para os efeitos da lei.', 'Certa: art. 17, parágrafo único.'),
    ('não se sujeita à Lei nº 4.595/1964, que só trata de pessoas jurídicas.', 'O parágrafo único equipara a pessoa física.'),
    ('só se equipara à instituição financeira se exercer a atividade de forma permanente.', 'Vale também para a forma eventual.'),
    ('precisa apenas de registro na CVM.', 'A atividade depende de autorização do BC.'),
    ('é considerada instituição de pagamento.', 'Coletar, intermediar e aplicar recursos é atividade de instituição financeira.')],
   'Lei 4.595/1964, art. 17: instituição financeira é quem tem como atividade principal ou acessória a coleta, intermediação ou aplicação de recursos financeiros próprios ou de terceiros, e a custódia. Parágrafo único: equiparam-se a elas as pessoas físicas que exerçam essas atividades, de forma permanente ou eventual.', 'Até pessoa física que capta e empresta de forma eventual é equiparada a instituição financeira.')
QT(BANC, 'Noções de seguros: seguro de dano', 'Pela Lei nº 15.040/2024 (Marco Legal dos Seguros), no seguro de dano, a garantia e a indenização',
   [('não podem superar o valor do interesse segurado.', 'Certa: art. 89.'),
    ('podem superar o valor do bem, se o segurado pagar prêmio maior.', 'O seguro de dano não pode enriquecer o segurado.'),
    ('são livremente estipuladas, como no seguro de vida.', 'Capital livre é do seguro de VIDA (art. 112).'),
    ('não dependem de aviso do sinistro à seguradora.', 'O segurado deve avisar o sinistro (art. 66, II).'),
    ('são devidas mesmo que o segurado agrave o risco de propósito.', 'Agravar o risco de propósito faz perder a garantia (art. 13).')],
   'Lei 15.040/2024: seguro de dano → garantia e indenização não superam o valor do interesse (art. 89); seguro de vida → capital livremente estipulado (art. 112). Boa-fé (art. 56); aviso do sinistro (art. 66, II); perda da garantia se o segurado agravar o risco de propósito (art. 13).', 'Seguro de dano: indeniza até o valor do interesse; seguro de vida: capital livre.')
QT(BANC, 'Resolução CMN 4.966/2021: categorias', 'Segundo a Resolução CMN nº 4.966/2021, o ativo financeiro mantido em modelo de negócio cujo objetivo é apenas receber os fluxos de caixa contratuais, que sejam só principal e juros, é classificado na categoria',
   [('custo amortizado.', 'Certa: art. 4º.'),
    ('valor justo em outros resultados abrangentes.', 'Essa é para quem quer receber os fluxos E também vender.'),
    ('valor justo no resultado.', 'Essa é a categoria residual ("os demais").'),
    ('perda incorrida.', 'Não é categoria de classificação; e a norma usa perda ESPERADA.'),
    ('ativo problemático.', 'Ativo problemático é conceito de risco (atraso > 90 dias), não categoria contábil.')],
   'Res. CMN 4.966/2021, art. 4º: custo amortizado = manter para receber os fluxos (só principal e juros); valor justo em outros resultados abrangentes = receber e também vender; valor justo no resultado = os demais.', 'Res. 4.966: receber só → custo amortizado; receber e vender → VJORA; o resto → VJR.')

# =====================================================================
# MATEMÁTICA FINANCEIRA (5)
# =====================================================================
J = F(5000) * F(15, 1000) * 8; assert J == 600
Q(MF, 'Juros simples', 'Um capital de R$ 5.000,00 foi aplicado a juros simples de 1,5% ao mês, durante 8 meses. O montante ao final do período é',
  F(5000) + J, [(J, 'Esse é só o juro, não o montante.'), (F(5000) * F(1015, 1000) ** 8, 'Usou juros compostos.'), (F(5000) + F(5000) * F(15, 100), 'Usou 15% em vez de 1,5% ao mês.'), (F(5075), 'Contou um mês só.'), (F(5300), 'Usou 0,75% ao mês (metade da taxa).'), (F(6200), 'Usou 3% ao mês (o dobro da taxa).')],
  'Juros simples: J = C · i · n = 5.000 × 0,015 × 8 = 600. Montante: M = C + J = 5.000 + 600 = R$ 5.600,00.', 'Juros simples: J = C·i·n; M = C + J (juros só sobre o capital inicial).', fmt=brl)
Q(MF, 'Taxas proporcionais', 'No regime de juros simples, a taxa anual proporcional a 2,5% ao mês é',
  F(30, 100), [(F(25, 1000), 'Essa é a taxa mensal.'), (F(25, 100), 'Multiplicou por 10.'), (F(1.025 ** 12 - 1).limit_denominator(100000), 'Calculou a taxa equivalente composta.'), (F(60, 100), 'Multiplicou por 24.')],
  'Taxas proporcionais (juros simples): multiplique pela razão dos prazos. 2,5% × 12 meses = 30% ao ano.', 'Proporcional (simples): multiplica/divide pelo número de períodos; equivalente (composto): (1+i)ⁿ.', fmt=pct)
assert F(12, 10) ** 2 == F(144, 100)
Q(MF, 'Taxas equivalentes', 'No regime de juros compostos, a taxa semestral equivalente a 44% ao ano é',
  F(20, 100), [(F(22, 100), 'Dividiu 44% por 2: isso é proporcional (juros simples).'), (F(12, 100), 'Errou a raiz.'), (F(44, 100), 'Essa é a taxa anual.'), (F(10, 100), 'Errou a raiz.')],
  'Equivalência composta: (1 + i_sem)² = 1 + i_anual → (1 + i)² = 1,44 → 1 + i = √1,44 = 1,2 → i = 20% ao semestre (e não 22%).', 'Taxas equivalentes (compostas): (1 + i₁)^n₁ = (1 + i₂)^n₂.', fmt=pct)
P0, n, i = F(30000), 5, F(2, 100)
am = P0 / n; juros = sum(i * (P0 - k * am) for k in range(n)); assert juros == 1800
Q(MF, 'Sistema de Amortização Constante (SAC)', 'Um financiamento de R$ 30.000,00 será pago em 5 prestações mensais pelo SAC, à taxa de 2% ao mês. O total de juros pago ao longo do financiamento é',
  juros, [(F(3000), 'Calculou juros sobre a dívida inteira em todas as prestações.'), (F(600), 'Esse é só o juro da 1ª prestação.'), (F(1200), 'Usou só as duas primeiras parcelas.'), (F(1680), 'Esqueceu os juros da última parcela.')],
  'Amortização = 30.000 ÷ 5 = 6.000. Saldos antes de cada parcela: 30.000, 24.000, 18.000, 12.000, 6.000. Juros (2%): 600 + 480 + 360 + 240 + 120 = R$ 1.800,00.', 'SAC: juros de cada parcela = taxa × saldo ANTES dela; os juros caem em PA.', fmt=brl)
vp = (F(92) - F(80)) / F(80); assert vp == F(15, 100)
Q(MF, 'Variação percentual', 'O preço de um título passou de R$ 80,00 para R$ 92,00. A variação percentual foi de',
  vp, [(F(12, 100), 'Usou a diferença (12) como se fosse porcentagem.'), (F(1304, 10000), 'Dividiu pela base errada (92).'), (F(115, 100), 'Esse é o fator (1,15), não a variação.'), (F(20, 100), 'Errou a conta.')],
  'Variação = (final − inicial) ÷ inicial = (92 − 80) ÷ 80 = 12 ÷ 80 = 0,15 = 15%. A base é sempre o valor INICIAL.', 'Variação percentual = (novo − antigo) ÷ antigo.', fmt=pct)

# =====================================================================
# PROBABILIDADE E ESTATÍSTICA (5)
# =====================================================================
import statistics as st
dados = [3, 5, 5, 7, 8, 9, 5, 6]
assert st.mean(dados) == 6 and st.median(dados) == 5.5 and st.mode(dados) == 5
QO(EST, 'Medidas de tendência central', 'Os números de atendimentos de um caixa em oito dias foram: 3, 5, 5, 7, 8, 9, 5 e 6. A média, a mediana e a moda desses dados são, respectivamente,',
   [(4, '6; 5,5; 5', 'Certa: média 48/8 = 6; mediana (5 + 6)/2 = 5,5; moda 5.'),
    (1, '5,5; 6; 5', 'Trocou média e mediana.'),
    (2, '6; 5; 5', 'Com 8 valores, a mediana é a média dos dois centrais (5 e 6).'),
    (3, '6; 5,5; 3', 'A moda é o valor que mais se repete (5), não o menor.'),
    (5, '6; 7; 5', 'Tomou a mediana sem ordenar os dados.')],
   'Média: soma 48 ÷ 8 = 6. Mediana: ordene (3, 5, 5, 5, 6, 7, 8, 9); com 8 valores, é a média do 4º e do 5º: (5 + 6)/2 = 5,5. Moda: o que mais aparece = 5.', 'Mediana: ordene antes; quantidade par → média dos dois do meio. Moda: o mais frequente.')
d2 = [2, 4, 6, 8]; amp = max(d2) - min(d2); var = st.pvariance(d2); assert amp == 6 and var == 5
QO(EST, 'Medidas de dispersão: amplitude e variância', 'Para o conjunto de dados 2, 4, 6 e 8, a amplitude total e a variância populacional são, respectivamente,',
   [(3, '6 e 5', 'Certa: amplitude 8 − 2 = 6; variância = média dos quadrados dos desvios = (9 + 1 + 1 + 9)/4 = 5.'),
    (1, '6 e 0', 'Somou os desvios com sinal (que dão zero); é preciso elevar ao quadrado.'),
    (2, '6 e 2,24', 'Esse é o desvio padrão (√5), não a variância.'),
    (4, '6 e 20', 'Esqueceu de dividir a soma dos quadrados por 4.'),
    (5, '8 e 5', 'Amplitude é maior menos menor: 8 − 2 = 6.')],
   'Amplitude = maior − menor = 8 − 2 = 6. Média = 5. Desvios: −3, −1, 1, 3; quadrados: 9, 1, 1, 9; soma 20; variância populacional = 20 ÷ 4 = 5 (desvio padrão = √5 ≈ 2,24).', 'Variância = média dos quadrados dos desvios; desvio padrão = raiz da variância; amplitude = maior − menor.')
pr = F(sum(1 for a in range(1, 7) for b in range(1, 7) if a + b == 7), 36); assert pr == F(1, 6)
Q(EST, 'Probabilidade: espaço amostral', 'Lançando-se dois dados comuns, honestos, a probabilidade de a soma dos resultados ser 7 é',
  pr, [(F(1, 12), 'Contou só metade dos pares (sem a ordem).'), (F(1, 36), 'Contou um par só.'), (F(7, 36), 'Usou o próprio 7 como número de casos.'), (F(1, 11), 'Considerou as 11 somas possíveis como igualmente prováveis.')],
  'Espaço amostral: 6 × 6 = 36 pares ordenados. Soma 7: (1,6), (2,5), (3,4), (4,3), (5,2), (6,1) = 6 casos. P = 6/36 = 1/6.', 'Probabilidade = casos favoráveis ÷ casos possíveis, contando pares ORDENADOS no lançamento de dois dados.', fmt=lambda v: f'{v.numerator}/{v.denominator}')
fa = F(12 + 18, 60); assert fa == F(1, 2)
Q(EST, 'Distribuições de frequência', 'Em uma pesquisa, 60 clientes informaram o número de produtos que têm no banco: 1 produto (12 clientes), 2 produtos (18), 3 produtos (20) e 4 ou mais (10). A frequência relativa acumulada até 2 produtos é',
  fa, [(F(18, 60), 'Essa é só a frequência relativa de "2 produtos", sem acumular.'), (F(12, 60), 'Essa é só a de "1 produto".'), (F(50, 60), 'Acumulou até 3 produtos.'), (F(3, 5), 'Dividiu 30 por 50, tirando do total quem tem 4 ou mais; o total é 60.')],
  'Frequência acumulada até 2 produtos: 12 + 18 = 30 clientes. Relativa: 30 ÷ 60 = 0,5 = 50%.', 'Frequência relativa = frequência ÷ total; acumulada soma as classes até a indicada.', fmt=pct)
QT(EST, 'Análise e interpretação de dados', 'Uma instituição quer medir a satisfação de todos os seus clientes, mas entrevista apenas uma parte deles, escolhida por sorteio. Nesse estudo, o conjunto de todos os clientes e a parte entrevistada são chamados, respectivamente, de',
   [('população e amostra.', 'Certa.'),
    ('amostra e população.', 'Inverteu: população é o todo.'),
    ('variável e parâmetro.', 'Variável é a característica medida.'),
    ('estatística e censo.', 'Censo é pesquisar TODOS os elementos.'),
    ('moda e mediana.', 'São medidas de tendência central.')],
   'População = o conjunto inteiro de interesse (todos os clientes). Amostra = a parte observada. Pesquisar toda a população é um censo. Sorteio dá uma amostra probabilística.', 'População = todos; amostra = parte; censo = pesquisar todos.')

# =====================================================================
# INFORMÁTICA E COMPORTAMENTOS DIGITAIS (5)
# =====================================================================
QT(INF, 'LGPD: direitos do titular', 'Entre os direitos do titular de dados pessoais previstos no art. 18 da LGPD (Lei nº 13.709/2018), está',
   [('a portabilidade dos dados a outro fornecedor de serviço ou produto, mediante requisição expressa.', 'Certa: art. 18.'),
    ('a exclusão imediata de qualquer dado exigido por lei para a manutenção da conta.', 'A eliminação tem exceções, como o cumprimento de obrigação legal.'),
    ('o acesso aos dados pessoais de outros clientes do banco.', 'O titular acessa os PRÓPRIOS dados.'),
    ('a cobrança de indenização automática a cada tratamento.', 'Não há essa previsão.'),
    ('a proibição de qualquer tratamento sem consentimento.', 'Há outras bases legais além do consentimento (art. 7º).')],
   'LGPD, art. 18: confirmação da existência de tratamento; acesso; correção; anonimização, bloqueio ou eliminação de dados desnecessários ou excessivos; portabilidade; eliminação dos dados tratados com consentimento (com exceções); informação sobre compartilhamento; informação sobre a possibilidade de não consentir; revogação do consentimento.', 'Direitos do titular (art. 18): confirmar, acessar, corrigir, eliminar, portar, saber com quem compartilham, revogar consentimento.')
mult = min(F(1500000000) * F(2, 100), F(50000000)); assert mult == 30000000
Q(INF, 'LGPD: sanções', 'Uma empresa com faturamento de R$ 1,5 bilhão no último exercício cometeu infração à LGPD. A multa simples máxima aplicável a essa infração é de',
  mult, [(F(15000000), 'Usou 1% do faturamento.'), (F(50000000), 'O teto de R$ 50 milhões só se aplica se 2% do faturamento passar dele.'), (F(75000000), 'Usou 5%.'), (F(3000000), 'Usou 0,2%.')],
  'LGPD, art. 52, II: multa simples de até 2% do faturamento, limitada a R$ 50 milhões por infração. 2% de R$ 1,5 bilhão = R$ 30 milhões, abaixo do teto → R$ 30 milhões.', 'Multa LGPD: até 2% do faturamento, com teto de R$ 50 milhões por infração.', fmt=brl)
QT(INF, 'Códigos maliciosos', 'Segundo a Cartilha de Segurança para Internet do CERT.br, o código malicioso que, além de executar as funções para as quais foi aparentemente projetado, executa outras, normalmente maliciosas, sem o conhecimento do usuário, é o',
   [('cavalo de troia (trojan).', 'Certa.'),
    ('worm.', 'O worm se propaga sozinho pela rede.'),
    ('ransomware.', 'O ransomware torna os dados inacessíveis e pede resgate.'),
    ('adware.', 'O adware apresenta propagandas.'),
    ('backdoor.', 'O backdoor permite o retorno do invasor ao dispositivo.')],
   'Cartilha CERT.br, "Códigos Maliciosos": trojan = além das funções aparentes, executa outras, maliciosas, sem o usuário saber; worm = propaga-se automaticamente; ransomware = torna os dados inacessíveis e exige resgate; adware = propaganda; backdoor = permite o retorno do invasor.', 'Trojan: parece útil, mas esconde ação maliciosa; worm se espalha sozinho; ransomware sequestra dados.')
QT(INF, 'Sistemas operacionais: Linux', 'Em um terminal Linux, o comando que exibe o nome do diretório de trabalho atual é',
   [('pwd', 'Certa: "print working directory".'),
    ('ls', '"ls" lista o conteúdo do diretório.'),
    ('mkdir', '"mkdir" cria diretórios.'),
    ('cd', '"cd" muda de diretório.'),
    ('rm', '"rm" remove arquivos.')],
   'Comandos básicos (textos de ajuda do próprio sistema): pwd — imprime o nome do diretório de trabalho atual; ls — lista arquivos; mkdir — cria diretórios; cd — muda de diretório; rm — remove arquivos.', 'Linux: pwd (onde estou), ls (listar), cd (mudar), mkdir (criar pasta), rm (apagar).')
QT(INF, 'Google Workspace: Planilhas', 'No Planilhas Google, para contar quantas células do intervalo B2:B50 contêm exatamente o texto "Pago", usa-se a fórmula',
   [('=CONT.SE(B2:B50;"Pago")', 'Certa: CONT.SE(intervalo; critério) retorna a contagem condicional.'),
    ('=SOMASE(B2:B50;"Pago")', 'SOMASE SOMA valores que atendem ao critério; não conta.'),
    ('=CONT.SE("Pago";B2:B50)', 'A ordem dos argumentos está invertida: primeiro o intervalo, depois o critério.'),
    ('=SE(B2:B50;"Pago")', 'SE testa uma expressão lógica e devolve um valor; não conta células.'),
    ('=SOMASE("Pago";B2:B50;B2:B50)', 'Ordem errada e função errada para contar.')],
   'Ajuda do Planilhas Google: CONT.SE(intervalo; critério) retorna uma contagem condicional em um intervalo; SOMASE(intervalo; critério; [intervalo_da_soma]) retorna uma soma condicional; SE(expressão_lógica; valor_se_verdadeiro; valor_se_falso) devolve um valor conforme o teste.', 'Planilhas: CONT.SE conta, SOMASE soma, SE decide; argumentos separados por ponto e vírgula.')

# =====================================================================
# VENDAS, NEGOCIAÇÃO E ATENDIMENTO (10)
# =====================================================================
QT(VEN, 'Comunicação interpessoal e clareza', 'Pela Resolução CMN nº 4.949/2021, contratos, recibos, extratos e comprovantes devem ser redigidos',
   [('de forma clara e objetiva, permitindo identificar prazos, valores, encargos e multas.', 'Certa: art. 4º, IV.'),
    ('em linguagem técnica, para garantir a segurança jurídica.', 'A norma pede redação clara e objetiva.'),
    ('apenas em meio físico, assinados na agência.', 'Não é o que a norma diz.'),
    ('de forma resumida, sem indicar encargos, para não confundir o cliente.', 'Encargos e multas devem ser identificáveis.'),
    ('somente quando o cliente solicitar por escrito.', 'É um dever da instituição.')],
   'Res. CMN 4.949/2021, art. 4º: III informar de forma clara e precisa o necessário à livre escolha (direitos, deveres, custos, penalidades e riscos); IV redação clara e objetiva em contratos, recibos, extratos e comprovantes, permitindo identificar prazos, valores, encargos e multas.', 'Comunicação com o cliente: clara, precisa e objetiva, mostrando custos, encargos e riscos.')
QT(VEN, 'Perfil e comportamento do consumidor', 'Para ampliar os resultados de uma carteira, um gestor divide a base de clientes em grupos com características econômicas e sociais semelhantes e define uma estratégia para cada grupo. Essa prática é a',
   [('segmentação de clientes.', 'Certa: gabarito da Banestes 2023 (FGV), q. 63.'),
    ('venda casada.', 'Venda casada é condicionar um produto a outro, prática abusiva.'),
    ('ouvidoria.', 'A ouvidoria trata reclamações em última instância.'),
    ('padronização total do atendimento.', 'É o oposto: diferenciar por grupo.'),
    ('prospecção aleatória.', 'Não há aleatoriedade: os grupos têm características comuns.')],
   'Segmentar = dividir a base por características comuns (renda, idade, perfil) para definir ofertas e abordagens adequadas a cada grupo. A Res. 4.949 também manda considerar os perfis e as vulnerabilidades dos clientes (art. 3º, II).', 'Segmentação: grupos com características comuns, estratégia para cada grupo.')
QT(VEN, 'Prospecção', 'Além de prospectar novos clientes e manter os ativos, um banco quer reativar clientes que deixaram de usar seus produtos. A ação que mais sustenta esse objetivo é',
   [('manter atualizados os cadastros dos clientes.', 'Certa: gabarito da Banestes 2023 (FGV), q. 56.'),
    ('enviar cartões de crédito sem solicitação a todos os ex-clientes.', 'Enviar cartão sem pedido expresso é vedado (Res. 4.949, art. 4º, VI; CDC, art. 39, III).'),
    ('apagar os dados dos clientes inativos para economizar espaço.', 'Sem cadastro não há como reativar; além disso, a guarda de dados segue regras próprias.'),
    ('concentrar o atendimento apenas nos clientes de maior renda.', 'Não ajuda a reativar os inativos.'),
    ('reduzir os canais de atendimento.', 'Dificulta o contato.')],
   'Prospectar (novos), manter (ativos) e reativar (perdidos) dependem de informação: cadastro atualizado permite contatar e oferecer o produto certo. Limite legal: só enviar ou habilitar cartão com solicitação ou autorização expressa (Res. 4.949, art. 4º, VI).', 'Reativar clientes: cadastro atualizado; nunca enviar cartão sem pedido.')
QT(VEN, 'Fidelização e retenção', 'Sobre as técnicas de vendas, é correto afirmar que',
   [('incluem etapas posteriores ao fechamento, que visam reter e fidelizar os clientes.', 'Certa: gabarito da Banestes 2023 (FGV), q. 64.'),
    ('terminam no fechamento do negócio.', 'O pós-venda faz parte do processo.'),
    ('dispensam conhecer o produto, bastando a simpatia do vendedor.', 'Conhecer o produto dá segurança para responder objeções (Banestes 2018, q. 79).'),
    ('devem priorizar o produto de maior comissão, independentemente da necessidade do cliente.', 'O foco é a necessidade do cliente (Banestes 2018, q. 71).'),
    ('justificam a garantia de resultados futuros para convencer o cliente.', 'É vedado garantir resultado futuro (Guia Banestes, 6.1.2.1).')],
   'O processo de vendas não acaba no fechamento: o pós-venda retém e fideliza. Conhecer o produto ajuda a responder objeções; o foco é a necessidade do cliente; garantir resultado é vedado.', 'Venda bem feita: necessidade do cliente, conhecimento do produto e pós-venda para fidelizar.')
QT(VEN, 'Técnicas de vendas: objeções', 'Ao apresentar um produto, o que mais dá ao técnico bancário segurança e habilidade para responder às objeções do cliente é',
   [('conhecer bem o produto que oferece.', 'Certa: gabarito da Banestes 2018 (FGV), q. 79.'),
    ('falar rapidamente, para não dar tempo de o cliente pensar.', 'Pressionar o cliente fere a boa prática e a ética na oferta.'),
    ('evitar informar os custos do produto.', 'Informar custos é dever (Res. 4.949, art. 4º, III).'),
    ('oferecer sempre o mesmo produto a todos os clientes.', 'O foco é a necessidade de cada cliente.'),
    ('prometer isenção de riscos.', 'Vedado pelo Guia (6.1.2.1).')],
   'Conhecer o produto permite explicar características, custos e riscos e responder às dúvidas com segurança, sempre sem garantir resultado nem omitir risco.', 'Objeção se responde com conhecimento do produto e foco na necessidade, nunca com promessa.')
QT(VEN, 'Marketing: mix de marketing', 'No mix de marketing (4 Ps), o elemento que corresponde à oferta de incentivos e vantagens para aumentar as vendas é',
   [('a promoção.', 'Certa: gabaritos Banestes 2018 (q. 76) e 2023 (q. 65).'),
    ('o produto.', 'Produto é o que se oferece.'),
    ('o preço.', 'Preço é quanto custa.'),
    ('a praça.', 'Praça é a distribuição, onde o produto chega.'),
    ('a pesquisa.', 'Pesquisa não é um dos 4 Ps.')],
   'Os 4 Ps: produto, preço, praça (distribuição) e promoção (comunicação, incentivos e vantagens para aumentar as vendas).', '4 Ps: produto, preço, praça e promoção (incentivos para vender).')
QT(VEN, 'Marketing: variáveis do ambiente', 'Para uma instituição financeira, é exemplo de variável INCONTROLÁVEL de marketing',
   [('a situação social, econômica e cultural do país.', 'Certa: gabarito da Banestes 2018 (FGV), q. 78.'),
    ('o mix de marketing da instituição.', 'É decidido pela empresa: controlável.'),
    ('a localização das agências.', 'A empresa escolhe: controlável.'),
    ('o site da instituição.', 'A empresa controla.'),
    ('o treinamento da equipe de vendas.', 'A empresa controla.')],
   'Variáveis controláveis: o que a empresa decide (mix de marketing, localização, site, equipe). Incontroláveis: o ambiente externo (economia, sociedade, cultura, concorrência). A análise ambiental estuda essas influências (Banestes 2023, q. 70).', 'Controlável = decisão da empresa; incontrolável = ambiente externo (economia, sociedade).')
QT(VEN, 'Ética na oferta de produtos', 'De acordo com o Guia de Conduta Ética do Banestes, ao oferecer um investimento, o profissional',
   [('não deve assegurar ou sugerir garantia de resultados futuros nem isenção de risco.', 'Certa: item 6.1.2.1.'),
    ('pode garantir rentabilidade, desde que o produto seja conservador.', 'Garantir resultado é vedado, mesmo em produto conservador.'),
    ('pode omitir os riscos, para não assustar o cliente.', 'Informar os riscos é dever.'),
    ('deve decidir pelo cliente, sem autorização, quando achar melhor.', 'Decidir em nome do cliente exige autorização formal (6.1.10).'),
    ('pode induzir o cliente a erro se isso ajudar a cumprir a meta.', 'Induzir a erro é vedado; metas não justificam.')],
   'Guia Banestes, 6.1.2.1: vedado induzir o cliente a erro, assegurar ou sugerir garantia de resultados futuros ou isenção de risco. CDC, art. 37: publicidade enganosa inclui a omissão de dado essencial. Res. 4.949, art. 8º: equilibrar metas com a política de relacionamento.', 'Oferta ética: nada de "garantido" ou "sem risco"; metas não justificam.')
QO(VEN, 'Reclamações: prazos do CDC', 'Pelo Código de Defesa do Consumidor (art. 26), o direito de reclamar de vícios aparentes ou de fácil constatação caduca em',
   [(30, '30 dias, para serviço e produto não duráveis, e 90 dias, para serviço e produto duráveis', 'Certa: art. 26, I e II.'),
    (7, '7 dias, para qualquer produto ou serviço', '7 dias é o prazo de arrependimento (art. 49), não o de reclamar de vício.'),
    (90, '90 dias, para não duráveis, e 30 dias, para duráveis', 'Inverteu os prazos.'),
    (365, '1 ano, contado da compra', 'Não é prazo do art. 26.'),
    (1825, '5 anos, para qualquer produto ou serviço', '5 anos é a prescrição da reparação de danos por fato do produto (art. 27).')],
   'CDC, art. 26: 30 dias (serviço e produto não duráveis) e 90 dias (duráveis), contados da entrega ou do fim do serviço (§ 1º); a reclamação comprovada ao fornecedor obsta a decadência até a resposta negativa (§ 2º). Não confundir com: arrependimento, 7 dias (art. 49); reparação de danos, 5 anos (art. 27).', 'CDC: vício 30 dias (não durável) / 90 dias (durável); arrependimento 7 dias; dano 5 anos.')
QT(VEN, 'Metas e incentivos', 'A Resolução CMN nº 4.949/2021 determina, quanto às metas e aos incentivos dos funcionários que vendem produtos,',
   [('que sejam equilibrados com as diretrizes da política institucional de relacionamento com clientes, tratando-se os desvios.', 'Certa: art. 8º.'),
    ('que prevaleçam sobre a adequação do produto ao perfil do cliente.', 'A adequação é dever (art. 4º, I); metas não justificam produto inadequado.'),
    ('que sejam proibidos em qualquer hipótese.', 'Não são proibidos; devem ser equilibrados.'),
    ('que sejam definidos pelos próprios clientes.', 'Não é o que a norma diz.'),
    ('que sejam divulgados aos clientes antes de cada venda.', 'Não é o que a norma diz.')],
   'Res. CMN 4.949/2021, art. 8º: equilibrar as metas e os incentivos dos funcionários com as diretrizes da política de relacionamento e tratar os desvios. Art. 4º, I: adequar os produtos às necessidades, interesses e objetivos dos clientes.', 'Metas de venda: equilibradas com a política de relacionamento; nunca acima da adequação ao cliente.')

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
 'Edital Banestes 2026 (FCC), Anexo IV: os itens que a prova modelo 2 não mediu, uma questão por item, nas proporções da prova (10/10/5/5 · 15/5/5/5/10)',
 'Português: texto original escrito para esta prova; Acordo Ortográfico (Decreto 6.583/2008, Anexo I, Bases VIII, IX, XIV e XVI) — planalto.gov.br, lido em 12/12/2026; demais regras pela norma-padrão',
 'Contas e lógica conferidas em Python (Fraction, itertools, math, statistics; deslocamento da orientação espacial por vetores)',
 'Res. CMN 3.919/2010, art. 2º; 4.222/2013, Anexo II, art. 2º; 4.282/2013, art. 3º; 4.753/2019, arts. 2º, 3º e 6º; 4.765/2019, arts. 1º e 3º; 4.945/2021, art. 3º; 4.949/2021, arts. 2º, 3º, 4º e 8º; 4.966/2021, art. 4º; Res. Conjunta BCB/CMN 1/2020, arts. 3º e 4º; página do SFN do BCB (bcb.gov.br/estabilidadefinanceira/sfn) — bcb.gov.br',
 'Lei 4.595/1964, art. 17; Lei 7.357/1985, arts. 32, 33 e 59; Lei 11.033/2004, art. 3º; Lei 11.053/2004, art. 1º; Lei 12.865/2013, art. 6º; Lei 13.303/2016, art. 9º; Lei 14.478/2022, art. 3º; Lei 15.040/2024, arts. 13, 56, 66, 89 e 112; DL 261/1967, arts. 1º a 3º; Decreto 1.171/1994, Seção I — planalto.gov.br',
 'Lei 13.709/2018 (LGPD), arts. 7º, 18 e 52; Lei 8.078/1990 (CDC), arts. 26, 27, 37, 39 e 49 — planalto.gov.br',
 'Guia de Conduta Ética do Sistema Financeiro Banestes (PDF oficial, OCR): itens 3.4, 4.8, 4.11, 4.14, 6.1.2.1 e 6.1.10; ODS: nomes oficiais da ONU Brasil (brasil.un.org/pt-br/sdgs)',
 'Cartilha de Segurança para Internet (CERT.br), fascículo "Códigos Maliciosos"; Ajuda do Planilhas Google: funções SE, SOMASE e CONT.SE (support.google.com/docs/answer/3093364, 3093583 e 3093480); textos de ajuda dos comandos pwd, ls, mkdir (GNU coreutils/bash)',
 'Vendas: conceitos cobrados nos gabaritos oficiais Banestes 2018 e 2023 (FGV)',
 'Ficou de fora por não ter fonte primária conferida: Gmail (Cc/Cco), Gemini e conceitos gerais de IA, governança pelo IBGC, cenário econômico e geopolítico (muda toda semana)',
]
ARQ = 'banestes-prova3.json'
with open(CONTEUDO + ARQ, 'w') as f:
    f.write(json.dumps({'tema': TEMA, 'banca': 'FCC', 'questoes': QS, 'fontes': FONTES}, ensure_ascii=False, indent=1) + '\n')
cx = json.load(open(CONTEUDO + 'caixa.json'))
iid = 'banestes-prova3-v1'
if iid not in {i['id'] for i in cx['itens']}:
    cx['itens'].append({'id': iid, 'tipo': 'simulado', 'titulo': 'Prova modelo 3: 70 questões com itens do edital fora da modelo 2 (4 h) · diagnóstico',
        'descricao': 'Itens do edital que a modelo 2 não mediu, uma questão por item, nas proporções da prova real. As duas juntas cobrem a maior parte do edital, não tudo: ficam de fora, por exemplo, desconto simples, média ponderada, bancassurance, Gmail, IA em geral e cenário econômico.',
        'arquivo': ARQ, 'data': HOJE})
with open(CONTEUDO + 'caixa.json', 'w') as f:
    f.write(json.dumps(cx, ensure_ascii=False, indent=2))
