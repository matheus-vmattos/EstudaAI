"""Bancários parte 2 (15): Banco Central (LC 179 e Lei 4.595), consórcio (Lei
11.795), previdência complementar (LC 109), seguros (DL 73) e sigilo (LC 105).
Cada fato conferido no texto da lei em planalto.gov.br."""
from caminhos import CONTEUDO
import json
from collections import Counter
L = 'ABCDE'
Q = []
def q(topico, enunciado, certa, erradas, gab, resolucao, conceito, explicar):
    k = L.index(gab)
    alts = erradas[:k] + [(certa, None)] + erradas[k:]
    assert len(alts) == 5 and len({a for a, _ in alts}) == 5
    Q.append({'enunciado': enunciado, 'alternativas': {l: a for l, (a, _) in zip(L, alts)}, 'gabarito': gab, 'resolucao': resolucao,
              'comentarios': {l: c for l, (_, c) in zip(L, alts) if c}, 'topico': topico, 'conceito': conceito, 'explicar': explicar, 'habilidade': 'reconhecer'})

BC = 'Banco Central: objetivos e competências'; CONS = 'Consórcio'; PREV = 'Previdência complementar'; SEG = 'Seguros: Sistema Nacional de Seguros Privados'; SIG = 'Sigilo bancário'
E_BC = 'Qual é o objetivo fundamental do Banco Central e quais são os objetivos "sem prejuízo" dele? Explique o que significa o Banco Central ser autônomo.'
E_CONS = 'Explique como funciona um consórcio: o que é autofinanciamento, como se é contemplado e como a administradora é remunerada.'
E_PREV = 'Qual a diferença entre entidade aberta e fechada de previdência complementar: quem pode entrar, qual a forma jurídica e se tem fim lucrativo?'
E_SEG = 'Quem compõe o Sistema Nacional de Seguros Privados e qual o papel do CNSP e da Susep?'
E_SIG = 'O que é o sigilo bancário e em que situações a lei diz que NÃO há violação dele? Dê dois exemplos.'

q(BC, 'Nos termos da Lei Complementar nº 179/2021, o objetivo fundamental do Banco Central do Brasil é',
  'assegurar a estabilidade de preços.',
  [('fomentar o pleno emprego.', 'Fomentar o pleno emprego é objetivo "sem prejuízo" do fundamental (parágrafo único), não o fundamental.'),
   ('financiar o Tesouro Nacional.', 'Não está entre os objetivos do art. 1º.'),
   ('fixar a meta da taxa de câmbio.', 'Não está entre os objetivos do art. 1º.'),
   ('zelar pela eficiência do sistema financeiro.', 'É objetivo "sem prejuízo" do fundamental (parágrafo único), não o fundamental.')], 'C',
  'LC 179/2021, art. 1º: "O Banco Central do Brasil tem por objetivo fundamental assegurar a estabilidade de preços." Parágrafo único: sem prejuízo dele, também zelar pela estabilidade e eficiência do sistema financeiro, suavizar as flutuações do nível de atividade econômica e fomentar o pleno emprego.',
  'Objetivo fundamental do BCB: estabilidade de preços. Os demais (sistema financeiro, atividade econômica, emprego) vêm "sem prejuízo" dele.', E_BC)

q(BC, 'Segundo a Lei Complementar nº 179/2021, são objetivos do Banco Central do Brasil, sem prejuízo de seu objetivo fundamental, entre outros,',
  'suavizar as flutuações do nível de atividade econômica e fomentar o pleno emprego.',
  [('fixar a taxa de juros dos empréstimos ao consumidor e controlar preços de bens.', 'O BCB não fixa juros de empréstimos ao consumidor nem controla preços de bens; não está no art. 1º.'),
   ('assegurar a estabilidade de preços e a arrecadação de tributos federais.', 'Estabilidade de preços é o objetivo FUNDAMENTAL; arrecadação de tributos não é objetivo do BCB.'),
   ('regular o mercado de valores mobiliários e as companhias abertas.', 'Não está entre os objetivos do art. 1º.'),
   ('supervisionar seguradoras e entidades de previdência aberta.', 'Não está entre os objetivos do art. 1º.')], 'A',
  'LC 179/2021, art. 1º, parágrafo único: "Sem prejuízo de seu objetivo fundamental, o Banco Central do Brasil também tem por objetivos zelar pela estabilidade e pela eficiência do sistema financeiro, suavizar as flutuações do nível de atividade econômica e fomentar o pleno emprego."',
  'Três objetivos "sem prejuízo": sistema financeiro (estabilidade e eficiência), atividade econômica (suavizar flutuações) e pleno emprego.', E_BC)

q(BC, 'De acordo com a Lei Complementar nº 179/2021, o mandato do Presidente do Banco Central do Brasil',
  'tem duração de 4 anos, com início em 1º de janeiro do terceiro ano de mandato do Presidente da República.',
  [('coincide com o mandato do Presidente da República, começando e terminando junto com ele.', 'A lei descasa os mandatos: o do Presidente do BCB começa no 3º ano do mandato presidencial.'),
   ('tem duração de 5 anos, com início em 1º de janeiro do primeiro ano de mandato do Presidente da República.', 'São 4 anos, começando no 3º ano do mandato presidencial.'),
   ('é por prazo indeterminado, até a exoneração pelo Ministro da Fazenda.', 'O mandato é fixo (4 anos) e o BCB não é vinculado a Ministério.'),
   ('tem duração de 4 anos, com início em 1º de janeiro do segundo ano de mandato do Presidente da República.', 'O início é no TERCEIRO ano do mandato presidencial.')], 'B',
  'LC 179/2021, art. 4º, § 1º: "O mandato do Presidente do Banco Central do Brasil terá duração de 4 (quatro) anos, com início no dia 1º de janeiro do terceiro ano de mandato do Presidente da República." Caput: indicados pelo Presidente da República e nomeados após aprovação do Senado Federal.',
  'Mandato do Presidente do BCB: 4 anos, começando no 3º ano do governo, para não coincidir com o mandato presidencial.', E_BC)

q(BC, 'Conforme a Lei Complementar nº 179/2021, o Presidente e os Diretores do Banco Central do Brasil são',
  'indicados pelo Presidente da República e por ele nomeados, após aprovação de seus nomes pelo Senado Federal.',
  [('eleitos pelo Conselho Monetário Nacional, sem participação do Senado.', 'São indicados pelo Presidente da República e aprovados pelo Senado.'),
   ('nomeados pelo Ministro da Fazenda, após aprovação da Câmara dos Deputados.', 'Quem indica e nomeia é o Presidente da República; quem aprova é o Senado.'),
   ('escolhidos entre servidores de carreira do Banco Central, por concurso interno.', 'Não há essa regra no art. 4º.'),
   ('indicados pelo Senado Federal e nomeados pelo Presidente da República.', 'Quem INDICA é o Presidente da República; o Senado aprova.')], 'D',
  'LC 179/2021, art. 4º, caput: "O Presidente e os Diretores do Banco Central do Brasil serão indicados pelo Presidente da República e por ele nomeados, após aprovação de seus nomes pelo Senado Federal."',
  'Indicação e nomeação: Presidente da República. Aprovação: Senado Federal.', E_BC)

q(BC, 'A Lei Complementar nº 179/2021 caracteriza o Banco Central do Brasil como',
  'autarquia de natureza especial, sem vinculação a Ministério, de tutela ou de subordinação hierárquica.',
  [('órgão da administração direta, subordinado ao Ministério da Fazenda.', 'O BCB é autarquia de natureza especial, sem vinculação a Ministério.'),
   ('empresa pública vinculada ao Conselho Monetário Nacional.', 'Não é empresa pública; é autarquia de natureza especial.'),
   ('sociedade de economia mista, com ações negociadas em bolsa.', 'Não é sociedade de economia mista.'),
   ('autarquia comum, vinculada ao Ministério do Planejamento e Orçamento.', 'É de natureza ESPECIAL e sem vinculação a Ministério.')], 'E',
  'LC 179/2021, art. 6º: "O Banco Central do Brasil é autarquia de natureza especial caracterizada pela ausência de vinculação a Ministério, de tutela ou de subordinação hierárquica, pela autonomia técnica, operacional, administrativa e financeira, pela investidura a termo de seus dirigentes e pela estabilidade durante seus mandatos (...)".',
  'Autonomia do BCB: autarquia especial, sem vínculo a Ministério, com mandatos fixos e autonomia técnica, operacional, administrativa e financeira.', E_BC)

q(BC, 'Nos termos da Lei nº 4.595/1964, compete privativamente ao Banco Central do Brasil',
  'emitir moeda-papel e moeda metálica, nas condições e limites autorizados pelo Conselho Monetário Nacional.',
  [('fixar a meta de inflação, sem participação do Conselho Monetário Nacional.', 'A emissão é que é competência privativa do BCB (art. 10, I), e nos limites autorizados pelo CMN.'),
   ('emitir moeda nos limites fixados pela Comissão de Valores Mobiliários.', 'Os limites da emissão são autorizados pelo CMN, não pela CVM.'),
   ('emitir títulos da dívida pública para financiar o orçamento federal.', 'Não é o que diz o art. 10, I.'),
   ('autorizar o funcionamento de seguradoras.', 'Seguradoras estão no Sistema Nacional de Seguros Privados (CNSP/Susep).')], 'B',
  'Lei 4.595/1964, art. 10: "Compete privativamente ao Banco Central da República do Brasil: I - Emitir moeda-papel e moeda metálica, nas condições e limites autorizados pelo Conselho Monetário Nacional". Também é competência do BCB (inciso V, redação da LC 179/2021) "realizar operações de redesconto e empréstimo com instituições financeiras".',
  'BCB emite a moeda; o CMN autoriza as condições e os limites. O BCB também faz o redesconto (empréstimo de última instância aos bancos).', E_BC)

q(CONS, 'Segundo a Lei nº 11.795/2008, consórcio é a reunião de pessoas naturais e jurídicas em grupo, com prazo de duração e número de cotas previamente determinados, promovida por administradora, com a finalidade de propiciar a seus integrantes, de forma isonômica, a aquisição de bens ou serviços por meio de',
  'autofinanciamento.',
  [('financiamento bancário com juros prefixados.', 'No consórcio, o próprio grupo financia seus membros (autofinanciamento); não é empréstimo bancário com juros.'),
   ('arrendamento mercantil (leasing).', 'Leasing é outra operação; a lei fala em autofinanciamento.'),
   ('capitalização com sorteio de prêmios em dinheiro.', 'Isso descreve título de capitalização, não consórcio.'),
   ('crédito consignado em folha de pagamento.', 'Consignado é empréstimo; o consórcio é autofinanciamento.')], 'A',
  'Lei 11.795/2008, art. 2º: "Consórcio é a reunião de pessoas naturais e jurídicas em grupo, com prazo de duração e número de cotas previamente determinados, promovida por administradora de consórcio, com a finalidade de propiciar a seus integrantes, de forma isonômica, a aquisição de bens ou serviços, por meio de autofinanciamento."',
  'Consórcio = autofinanciamento: as parcelas do grupo pagam os bens de quem é contemplado.', E_CONS)

q(CONS, 'Conforme a Lei nº 11.795/2008, a contemplação no consórcio ocorre por meio de',
  'sorteio ou de lance, na forma prevista no contrato de participação.',
  [('sorteio, apenas, sendo vedado o lance.', 'O lance é expressamente previsto: sorteio OU lance.'),
   ('lance, apenas, vencendo sempre quem oferecer o maior valor em dinheiro.', 'Também há sorteio; e a forma do lance segue o contrato.'),
   ('ordem de adesão ao grupo, do primeiro ao último consorciado.', 'Não há contemplação por ordem de chegada na lei.'),
   ('decisão do Banco Central, que escolhe os contemplados de cada mês.', 'O BCB fiscaliza o sistema; não escolhe contemplados.')], 'D',
  'Lei 11.795/2008, art. 22, § 1º: "A contemplação ocorre por meio de sorteio ou de lance, na forma prevista no contrato de participação em grupo de consórcio, por adesão."',
  'Contemplação: sorteio ou lance.', E_CONS)

q(CONS, 'Nos termos da Lei nº 11.795/2008, a normatização, coordenação, supervisão, fiscalização e controle das atividades do sistema de consórcios são realizados',
  'pelo Banco Central do Brasil.',
  [('pela Comissão de Valores Mobiliários.', 'A lei atribui ao Banco Central, não à CVM.'),
   ('pela Superintendência de Seguros Privados.', 'A lei atribui o sistema de consórcios ao Banco Central, não à Susep.'),
   ('pelo Procon de cada estado.', 'O Procon protege o consumidor, mas a lei põe o sistema de consórcios sob o Banco Central.'),
   ('pela própria administradora de consórcio.', 'A administradora é fiscalizada; quem fiscaliza é o Banco Central.')], 'C',
  'Lei 11.795/2008, art. 6º: "A normatização, coordenação, supervisão, fiscalização e controle das atividades do sistema de consórcios serão realizados pelo Banco Central do Brasil."',
  'Consórcio: Banco Central (não Susep, não CVM).', E_CONS)

q(CONS, 'De acordo com a Lei nº 11.795/2008, a administradora de consórcio é remunerada pela formação, organização e administração do grupo por meio da',
  'taxa de administração.',
  [('cobrança de juros sobre o crédito concedido ao contemplado.', 'Consórcio não tem juros: a remuneração é a taxa de administração.'),
   ('participação nos lucros das aplicações financeiras do grupo.', 'A lei prevê a taxa de administração como remuneração.'),
   ('comissão paga pelo Banco Central a cada grupo encerrado.', 'Quem paga a taxa é o consorciado, conforme o contrato.'),
   ('venda das cotas não contempladas ao final do grupo.', 'Não é a forma de remuneração prevista.')], 'E',
  'Lei 11.795/2008, art. 5º, § 3º: "A administradora de consórcio tem direito à taxa de administração, a título de remuneração pela formação, organização e administração do grupo de consórcio até o encerramento deste (...)". Caput: é sociedade limitada ou anônima.',
  'A administradora ganha com a taxa de administração, não com juros.', E_CONS)

q(PREV, 'Segundo a Lei Complementar nº 109/2001, as entidades abertas de previdência complementar',
  'são constituídas unicamente sob a forma de sociedades anônimas e operam planos acessíveis a quaisquer pessoas físicas.',
  [('são fundações sem fins lucrativos, acessíveis apenas aos empregados de uma empresa.', 'Essa é a descrição das entidades FECHADAS (art. 31).'),
   ('são cooperativas, acessíveis apenas a associados de entidades de classe.', 'Abertas são sociedades anônimas, acessíveis a qualquer pessoa física.'),
   ('são constituídas sob qualquer forma societária e só aceitam pessoas jurídicas.', 'A forma é UNICAMENTE sociedade anônima, e os planos são para pessoas físicas.'),
   ('são sociedades civis sem fins lucrativos, acessíveis a quaisquer pessoas.', 'Sem fins lucrativos é característica das fechadas; as abertas são sociedades anônimas.')], 'B',
  'LC 109/2001, art. 36: "As entidades abertas são constituídas unicamente sob a forma de sociedades anônimas e têm por objetivo instituir e operar planos de benefícios de caráter previdenciário (...) acessíveis a quaisquer pessoas físicas." Art. 4º: as entidades são classificadas em fechadas e abertas.',
  'Aberta = sociedade anônima, qualquer pessoa física pode entrar. Fechada = fundo de pensão de empresa, ente público ou categoria, sem fins lucrativos.', E_PREV)

q(PREV, 'Nos termos da Lei Complementar nº 109/2001, as entidades fechadas de previdência complementar',
  'são acessíveis exclusivamente aos empregados de uma empresa ou grupo de empresas, aos servidores públicos ou aos associados de pessoas jurídicas de caráter profissional, classista ou setorial, e organizam-se como fundação ou sociedade civil, sem fins lucrativos.',
  [('são acessíveis a quaisquer pessoas físicas e constituídas como sociedades anônimas.', 'Essa é a descrição das ABERTAS (art. 36).'),
   ('são acessíveis apenas a servidores públicos e constituídas como autarquias.', 'Também atendem empregados de empresas e associados de instituidores; e são fundação ou sociedade civil.'),
   ('têm fins lucrativos e distribuem lucros aos patrocinadores.', 'São SEM fins lucrativos (art. 31, § 1º).'),
   ('são acessíveis a qualquer pessoa, desde que indicada por um banco.', 'O acesso é exclusivo a empregados/servidores (patrocinadores) e associados (instituidores).')], 'A',
  'LC 109/2001, art. 31: as entidades fechadas são acessíveis exclusivamente "aos empregados de uma empresa ou grupo de empresas e aos servidores da União, dos Estados, do Distrito Federal e dos Municípios, entes denominados patrocinadores; e aos associados ou membros de pessoas jurídicas de caráter profissional, classista ou setorial, denominadas instituidores". § 1º: "organizar-se-ão sob a forma de fundação ou sociedade civil, sem fins lucrativos."',
  'Fechada = fundo de pensão: patrocinador (empresa/ente público) ou instituidor (associação de classe), sem fins lucrativos.', E_PREV)

q(SEG, 'Nos termos do Decreto-Lei nº 73/1966, integram o Sistema Nacional de Seguros Privados, entre outros,',
  'o Conselho Nacional de Seguros Privados (CNSP), a Superintendência de Seguros Privados (Susep) e os resseguradores.',
  [('o Conselho Monetário Nacional, o Banco Central e a CVM.', 'Esses compõem a estrutura do mercado financeiro e de capitais, não o SNSP do art. 8º.'),
   ('a Previc, o CNPC e as entidades fechadas de previdência.', 'Previc, CNPC e entidades fechadas não estão na lista do art. 8º do DL 73.'),
   ('o Banco Central, a Susep e as administradoras de consórcio.', 'Consórcio é do Banco Central; não integra o SNSP.'),
   ('a CVM, o CNSP e as bolsas de valores.', 'CVM e bolsas não integram o SNSP.')], 'D',
  'Decreto-Lei 73/1966, art. 8º: "Fica instituído o Sistema Nacional de Seguros Privados (...) constituído: a) do Conselho Nacional de Seguros Privados - CNSP; b) da Superintendência de Seguros Privados - SUSEP; c) dos resseguradores (redação da LC 126/2007); d) das instituições autorizadas a operar nos mercados de seguros privados e de proteção patrimonial mutualista (redação da LC 213/2025)".',
  'SNSP: CNSP (normativo), Susep (supervisor), resseguradores e as instituições autorizadas a operar seguros.', E_SEG)

q(SIG, 'Segundo a Lei Complementar nº 105/2001, NÃO constitui violação do dever de sigilo bancário',
  'a troca de informações entre instituições financeiras, para fins cadastrais, inclusive por intermédio de centrais de risco, observadas as normas do CMN e do Banco Central.',
  [('o fornecimento do extrato da conta do cliente ao empregador dele, a pedido do empregador.', 'Não está entre as hipóteses do § 3º; sem consentimento expresso do cliente, viola o sigilo.'),
   ('a divulgação do saldo do cliente a um parente que se apresente na agência.', 'Não está entre as hipóteses do § 3º.'),
   ('a entrega dos dados das aplicações do cliente a um vendedor de seguros parceiro.', 'Não está entre as hipóteses do § 3º.'),
   ('a publicação da lista dos maiores depositantes da agência.', 'Não está entre as hipóteses do § 3º.')], 'C',
  'LC 105/2001, art. 1º: "As instituições financeiras conservarão sigilo em suas operações ativas e passivas e serviços prestados." § 3º: não constitui violação, entre outros, "I - a troca de informações entre instituições financeiras, para fins cadastrais, inclusive por intermédio de centrais de risco (...)"; II - informações de cadastro de emitentes de cheques sem fundos e devedores inadimplentes a entidades de proteção ao crédito; IV - a comunicação de ilícitos às autoridades; V - a revelação com o consentimento expresso dos interessados.',
  'Sigilo: operações ativas, passivas e serviços. Exceções do § 3º: cadastro entre bancos, proteção ao crédito, comunicação de ilícitos e consentimento expresso.', E_SIG)

q(SIG, 'De acordo com a Lei Complementar nº 105/2001, a revelação de informações sigilosas de um cliente',
  'não viola o dever de sigilo quando feita com o consentimento expresso dos interessados.',
  [('é sempre crime, mesmo com o consentimento do cliente.', 'Com consentimento EXPRESSO dos interessados, não há violação (art. 1º, § 3º, V).'),
   ('só é permitida com autorização do Banco Central, mesmo que o cliente consinta.', 'A lei não exige autorização do BCB quando há consentimento expresso.'),
   ('é permitida a qualquer pessoa que comprove parentesco com o cliente.', 'Parentesco não é hipótese de exceção.'),
   ('é permitida se o cliente apenas deixar de se opor, de forma tácita.', 'O consentimento tem de ser EXPRESSO, não tácito.')], 'E',
  'LC 105/2001, art. 1º, § 3º, V: não constitui violação do dever de sigilo "a revelação de informações sigilosas com o consentimento expresso dos interessados".',
  'Consentimento tem de ser expresso: silêncio não autoriza.', E_SIG)

c = Counter(x['gabarito'] for x in Q)
assert len(Q) == 15 and set(c.values()) == {3}, c
for x in Q: assert set(x['comentarios']) == set(L) - {x['gabarito']}
json.dump({'tema': 'Bancários parte 2: Banco Central, consórcio, previdência, seguros e sigilo', 'materia': 'Conhecimentos Bancários', 'banca': 'FCC', 'questoes': Q,
  'fontes': ['Lei Complementar 179/2021, arts. 1º, 4º e 6º — planalto.gov.br, lida em 24/11/2026',
             'Lei 4.595/1964, art. 10, I, e V (redação da LC 179/2021) — planalto.gov.br, lida em 24/11/2026',
             'Lei 11.795/2008, arts. 2º, 5º, 6º e 22 — planalto.gov.br, lida em 24/11/2026',
             'Lei Complementar 109/2001, arts. 4º, 31 e 36 — planalto.gov.br, lida em 24/11/2026',
             'Decreto-Lei 73/1966, art. 8º (redações da LC 126/2007 e da LC 213/2025) — planalto.gov.br, lida em 24/11/2026',
             'Lei Complementar 105/2001, art. 1º, caput e § 3º — planalto.gov.br, lida em 24/11/2026',
             'Fora deste simulado por não terem sido conferidos no texto: definição de instituição financeira (Lei 4.595, art. 17) e os corretores no SNSP (alínea com marcas de revogação por medidas provisórias)']},
  open(CONTEUDO + 'banestes-bancarios-p2.json', 'w'), ensure_ascii=False, indent=1)
print('ok', dict(c))
