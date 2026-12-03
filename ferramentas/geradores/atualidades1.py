"""Atualidades do Mercado Financeiro (10): Sistema Financeiro Aberto (Open
Finance), ativos virtuais e educação financeira, conferidos no texto da norma."""
from caminhos import CONTEUDO
import json
from collections import Counter
L = 'ABCDE'
Q = []
def q(topico, enunciado, certa, erradas, gab, resolucao, conceito, explicar):
    k = L.index(gab)
    alts = erradas[:k] + [(certa, None)] + erradas[k:]
    assert len(alts) == 5 and len({a for a, _ in alts}) == 5, enunciado
    Q.append({'enunciado': enunciado, 'alternativas': {l: a for l, (a, _) in zip(L, alts)}, 'gabarito': gab, 'resolucao': resolucao,
              'comentarios': {l: c for l, (_, c) in zip(L, alts) if c}, 'topico': topico, 'conceito': conceito, 'explicar': explicar, 'habilidade': 'reconhecer'})

OF = 'Open Finance (Sistema Financeiro Aberto)'; AV = 'Ativos virtuais (criptoativos)'; EF = 'Educação financeira (ENEF)'
RC = 'Resolução Conjunta BCB/CMN nº 1/2020'
E_OF = 'Explique o Open Finance para um cliente: o que é compartilhado, com qual autorização dele, e como ele desiste.'
E_AV = 'O que a Lei 14.478/2022 considera ativo virtual, o que fica de fora, e quem autoriza e supervisiona as corretoras de cripto?'
E_EF = 'Qual a finalidade da Estratégia Nacional de Educação Financeira e por que ela importa para quem atende clientes no banco?'

q(OF, f'Segundo a {RC}, que trata do Sistema Financeiro Aberto, constituem seus objetivos, entre outros,',
  'incentivar a inovação, promover a concorrência e promover a cidadania financeira.',
  [('garantir os depósitos dos clientes e fixar as taxas de juros.', 'Garantia de depósitos é do FGC; juros não são objetivo do art. 3º.'),
   ('substituir o Pix e unificar os bancos públicos.', 'Não está no art. 3º.'),
   ('dispensar o consentimento do cliente para agilizar o crédito.', 'O consentimento é exigido (art. 5º, § 3º).'),
   ('eliminar a concorrência entre as instituições participantes.', 'É o contrário: promover a concorrência.')], 'C',
  f'{RC}, art. 3º: "Constituem objetivos do Open Banking: I - incentivar a inovação; II - promover a concorrência; III - aumentar a eficiência do Sistema Financeiro Nacional e do Sistema de Pagamentos Brasileiro; e IV - promover a cidadania financeira." (O texto original usa o nome Open Banking.)',
  'Objetivos: inovação, concorrência, eficiência (SFN e SPB) e cidadania financeira.', E_OF)

q(OF, f'Para a {RC}, o consentimento do cliente para o compartilhamento de dados é a manifestação',
  'livre, informada, prévia e inequívoca de vontade, feita por meio eletrônico, para finalidades determinadas.',
  [('tácita, presumida pela abertura da conta.', 'Tem de ser prévia e inequívoca, não presumida.'),
   ('verbal, feita ao gerente na agência.', 'É feita por meio eletrônico.'),
   ('genérica, válida para qualquer finalidade futura.', 'É para finalidades determinadas.'),
   ('posterior ao compartilhamento, para regularizá-lo.', 'É PRÉVIA ao compartilhamento.')], 'A',
  f'{RC}, art. 2º, VIII: "consentimento: manifestação livre, informada, prévia e inequívoca de vontade, feita por meio eletrônico, pela qual o cliente concorda com o compartilhamento de dados ou de serviços para finalidades determinadas".',
  'Consentimento: livre, informado, prévio, inequívoco, eletrônico e com finalidade definida.', E_OF)

q(OF, f'De acordo com a {RC}, o cliente que deu consentimento para compartilhar seus dados',
  'pode revogá-lo a qualquer tempo, ao menos pelo mesmo canal em que o concedeu, caso ainda exista.',
  [('só pode revogá-lo após 12 meses.', 'A revogação é a qualquer tempo.'),
   ('não pode revogá-lo, pois o consentimento é irrevogável.', 'O art. 15 assegura a revogação a qualquer tempo.'),
   ('só pode revogá-lo por escrito, na agência de origem.', 'Deve haver ao menos o mesmo canal em que foi concedido.'),
   ('deve ser estimulado pela instituição transmissora a revogá-lo.', 'É vedado à transmissora propor a revogação (salvo suspeita, nas hipóteses da norma).')], 'E',
  f'{RC}, art. 15: as instituições "devem assegurar a possibilidade da revogação do respectivo consentimento, a qualquer tempo, mediante solicitação do cliente"; § 1º: "ao menos pelo mesmo canal de atendimento no qual foi concedido, caso ainda existente"; § 2º: "É vedado à instituição transmissora de dados ou detentora de conta propor ao cliente a revogação de consentimento", salvo exceção da norma.',
  'Revogar: quando quiser, pelo mesmo canal. E o banco não pode ficar pedindo para revogar.', E_OF)

q(OF, f'Entre os princípios que as instituições devem observar no Sistema Financeiro Aberto, segundo a {RC}, estão',
  'transparência, segurança e privacidade dos dados, qualidade dos dados, tratamento não discriminatório, reciprocidade e interoperabilidade.',
  [('sigilo absoluto, exclusividade e livre fixação de tarifas.', 'Não são os princípios do art. 4º.'),
   ('legalidade, impessoalidade, moralidade e publicidade.', 'São os princípios da administração pública (CF, art. 37).'),
   ('lucratividade, exclusividade e confidencialidade comercial.', 'Não são os princípios do art. 4º.'),
   ('anonimato, irreversibilidade e descentralização.', 'Não são os princípios do art. 4º.')], 'B',
  f'{RC}, art. 4º: as instituições devem observar os princípios de "I - transparência; II - segurança e privacidade de dados e de informações sobre serviços compartilhados (...); III - qualidade dos dados; IV - tratamento não discriminatório; V - reciprocidade; e VI - interoperabilidade."',
  'Princípios: transparência, segurança/privacidade, qualidade, não discriminação, reciprocidade, interoperabilidade.', E_OF)

q(AV, 'Nos termos da Lei nº 14.478/2022, considera-se ativo virtual',
  'a representação digital de valor que pode ser negociada ou transferida por meios eletrônicos e utilizada para pagamentos ou com propósito de investimento.',
  [('qualquer saldo em conta corrente movimentado pelo aplicativo do banco.', 'Moeda nacional está fora do conceito (art. 3º, I).'),
   ('a moeda eletrônica das contas de pagamento pré-pagas.', 'Moeda eletrônica (Lei 12.865) está fora (art. 3º, II).'),
   ('os pontos de programas de fidelidade de cartões.', 'Pontos de fidelidade estão fora (art. 3º, III).'),
   ('as ações negociadas em bolsa.', 'Valores mobiliários estão fora (art. 3º, IV).')], 'D',
  'Lei 14.478/2022, art. 3º: "considera-se ativo virtual a representação digital de valor que pode ser negociada ou transferida por meios eletrônicos e utilizada para realização de pagamentos ou com propósito de investimento, não incluídos: I - moeda nacional e moedas estrangeiras; II - moeda eletrônica (...); III - (...) pontos e recompensas de programas de fidelidade; e IV - (...) valores mobiliários e (...) ativos financeiros."',
  'Ativo virtual: valor digital para pagar ou investir. Fora: moeda oficial, moeda eletrônica, pontos de fidelidade, valores mobiliários.', E_AV)

q(AV, 'A Lei nº 14.478/2022 NÃO inclui no conceito de ativo virtual',
  'a moeda nacional e as moedas estrangeiras.',
  [('a representação digital de valor usada para investimento.', 'Isso está DENTRO do conceito.'),
   ('a representação digital de valor usada para pagamentos.', 'Isso está DENTRO do conceito.'),
   ('o valor digital transferido por meios eletrônicos.', 'Isso está DENTRO do conceito.'),
   ('o valor digital negociado em plataforma eletrônica.', 'Isso está DENTRO do conceito.')], 'C',
  'Lei 14.478/2022, art. 3º, I: não se incluem "moeda nacional e moedas estrangeiras". Também ficam fora a moeda eletrônica, os pontos de fidelidade e os valores mobiliários e ativos financeiros (incisos II a IV).',
  'Real e dólar não são ativo virtual, mesmo digitais.', E_AV)

q(AV, 'Segundo a Lei nº 14.478/2022, as prestadoras de serviços de ativos virtuais',
  'somente podem funcionar no País mediante prévia autorização de órgão ou entidade da Administração Pública federal.',
  [('podem funcionar livremente, sem autorização.', 'Exige-se prévia autorização (art. 2º).'),
   ('dependem apenas de registro na junta comercial.', 'Exige-se autorização de órgão/entidade federal.'),
   ('só podem ser pessoas físicas.', 'São pessoas jurídicas (art. 5º).'),
   ('são autorizadas pelos Procons estaduais.', 'A autorização é federal.')], 'A',
  'Lei 14.478/2022, art. 2º: "As prestadoras de serviços de ativos virtuais somente poderão funcionar no País mediante prévia autorização de órgão ou entidade da Administração Pública federal." Art. 5º: prestadora é "a pessoa jurídica que executa, em nome de terceiros, pelo menos um dos serviços de ativos virtuais" (troca, transferência, custódia etc.).',
  'Corretora de cripto: pessoa jurídica, só funciona com autorização federal prévia.', E_AV)

q(AV, 'O Decreto nº 11.563/2023, ao regulamentar a Lei nº 14.478/2022, atribuiu a disciplina do funcionamento e a supervisão das prestadoras de serviços de ativos virtuais',
  'ao Banco Central do Brasil.',
  [('à Comissão de Valores Mobiliários.', 'O Decreto designou o Banco Central.'),
   ('à Receita Federal do Brasil.', 'O Decreto designou o Banco Central.'),
   ('ao Conselho de Controle de Atividades Financeiras (Coaf).', 'O Decreto designou o Banco Central.'),
   ('à Superintendência de Seguros Privados.', 'O Decreto designou o Banco Central.')], 'E',
  'Decreto 11.563/2023, art. 2º: "Para fins do disposto no art. 6º da Lei nº 14.478, de 2022, o Banco Central do Brasil disciplinará o funcionamento das prestadoras de serviços de ativos virtuais e será responsável pela supervisão das referidas prestadoras."',
  'Prestadoras de ativos virtuais: disciplina e supervisão do Banco Central.', E_AV)

q(EF, 'O Decreto nº 10.393/2020 instituiu a nova Estratégia Nacional de Educação Financeira (ENEF), com a finalidade de promover',
  'a educação financeira, securitária, previdenciária e fiscal no País.',
  [('a venda de produtos de investimento pelos bancos públicos.', 'Não é a finalidade do art. 1º.'),
   ('apenas a educação financeira nas escolas de ensino médio.', 'A finalidade é mais ampla: financeira, securitária, previdenciária e fiscal.'),
   ('a fiscalização das instituições financeiras.', 'Fiscalização não é finalidade da ENEF.'),
   ('o controle da inflação.', 'Isso é objetivo do Banco Central (LC 179/2021), não da ENEF.')], 'B',
  'Decreto 10.393/2020, art. 1º: "Ficam instituídos: I - a nova Estratégia Nacional de Educação Financeira - ENEF, com a finalidade de promover a educação financeira, securitária, previdenciária e fiscal no País; e II - o Fórum Brasileiro de Educação Financeira - FBEF."',
  'ENEF: educação financeira, securitária, previdenciária e fiscal. Quem a coordena é o FBEF.', E_EF)

q(EF, 'Nos termos do Decreto nº 10.393/2020, o Fórum Brasileiro de Educação Financeira (FBEF) é um colegiado de articulação ao qual compete, entre outras atribuições,',
  'implementar e estabelecer os princípios da ENEF e divulgar as ações de educação financeira, securitária, previdenciária e fiscal.',
  [('autorizar o funcionamento de instituições financeiras.', 'Não está no art. 2º.'),
   ('fixar a meta da taxa Selic.', 'Não está no art. 2º.'),
   ('aplicar multas a bancos que não ofereçam educação financeira.', 'Não está no art. 2º.'),
   ('julgar reclamações de clientes contra instituições financeiras.', 'Não está no art. 2º.')], 'D',
  'Decreto 10.393/2020, art. 2º: "O FBEF é colegiado de articulação, ao qual compete: I - implementar e estabelecer os princípios da ENEF; II - divulgar as ações de educação financeira, securitária, previdenciária e fiscal (...); III - compartilhar as informações (...); e IV - promover a interlocução entre os órgãos ou as entidades públicas e as instituições privadas". Integram o FBEF, entre outros, Banco Central, CVM, Susep e Previc (art. 3º).',
  'FBEF articula a ENEF; não fiscaliza nem pune.', E_EF)

c = Counter(x['gabarito'] for x in Q)
assert len(Q) == 10 and set(c.values()) == {2}, c
for x in Q: assert set(x['comentarios']) == set(L) - {x['gabarito']}
json.dump({'tema': 'Atualidades: Open Finance, ativos virtuais e educação financeira', 'materia': 'Atualidades do Mercado Financeiro', 'banca': 'FCC', 'questoes': Q,
  'fontes': ['Resolução Conjunta BCB/CMN nº 1/2020, arts. 2º, 3º, 4º, 5º e 15 — bcb.gov.br (busca de normas), lida em 25/11/2026',
             'Lei 14.478/2022, arts. 2º, 3º e 5º; Decreto 11.563/2023, art. 2º; Decreto 10.393/2020, arts. 1º a 3º — planalto.gov.br, lidos em 25/11/2026',
             'Sem números que mudam (Selic do dia, cotações): fica de fora de propósito']},
  open(CONTEUDO + 'banestes-atualidades1.json', 'w'), ensure_ascii=False, indent=1)
print('ok', dict(c))
