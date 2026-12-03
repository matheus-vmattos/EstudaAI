"""Bancários parte 3: produtos e serviços que mais caem em prova de nível
médio (crédito, meios de pagamento, investimentos, previdência). Cada fato
conferido no texto da norma."""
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

CRED = 'Crédito: cheque especial e cartão'; PAG = 'Meios de pagamento: Pix'
E_CRED = 'Explique as regras do cheque especial e do rotativo do cartão que protegem o cliente: o que é limitado e por quanto tempo o rotativo pode durar?'
E_PIX = 'O que torna o Pix um "pagamento instantâneo"? Explique com as palavras do regulamento.'

q(CRED, 'Nos termos da Resolução CMN nº 4.765/2019, as taxas de juros remuneratórios cobradas sobre o valor utilizado do cheque especial estão limitadas a, no máximo,',
  '8% ao mês.', [('2% ao mês.', 'O limite da norma é 8% ao mês.'), ('4% ao mês.', 'O limite da norma é 8% ao mês.'),
                 ('12% ao mês.', 'Acima do limite: a norma fixa no máximo 8% ao mês.'), ('8% ao ano.', 'É 8% ao MÊS, não ao ano.')], 'C',
  'Resolução CMN 4.765/2019, art. 3º: "As taxas de juros remuneratórios cobradas sobre o valor utilizado do cheque especial estão limitadas a, no máximo, 8% (oito por cento) ao mês." Art. 1º, parágrafo único: cheque especial é "a concessão de limite de crédito rotativo vinculado a conta de depósitos à vista".',
  'Cheque especial: crédito rotativo ligado à conta corrente, com juros de no máximo 8% ao mês.', E_CRED)

q(CRED, 'Segundo a Resolução CMN nº 4.765/2019, cheque especial é',
  'a concessão de limite de crédito rotativo vinculado a conta de depósitos à vista.',
  [('o cheque emitido com data futura, para desconto posterior.', 'Isso é o chamado cheque "pré-datado"; a norma define cheque especial como limite de crédito rotativo.'),
   ('o cheque garantido por aval de terceiro.', 'Não é a definição do art. 1º.'),
   ('um empréstimo com parcelas fixas descontadas em folha.', 'Isso descreve consignado, não cheque especial.'),
   ('a conta de poupança vinculada à conta corrente.', 'Não é a definição do art. 1º.')], 'A',
  'Resolução CMN 4.765/2019, art. 1º, parágrafo único: "define-se como cheque especial a concessão de limite de crédito rotativo vinculado a conta de depósitos à vista."',
  'Cheque especial = limite de crédito rotativo na conta corrente.', E_CRED)

q(CRED, 'De acordo com a Resolução CMN nº 4.549/2017, o saldo devedor da fatura do cartão de crédito não liquidado integralmente no vencimento',
  'somente pode ser financiado no crédito rotativo até o vencimento da fatura subsequente.',
  [('pode ficar no crédito rotativo por até 12 meses.', 'O rotativo só vale até o vencimento da fatura SEGUINTE.'),
   ('pode ficar no crédito rotativo por prazo indeterminado, a critério do cliente.', 'Há prazo: até o vencimento da fatura seguinte.'),
   ('deve ser cobrado integralmente na fatura seguinte, sem possibilidade de parcelamento.', 'Depois do prazo, a norma permite parcelamento em condições mais vantajosas (art. 2º).'),
   ('é transferido automaticamente para o cheque especial.', 'Não há essa previsão.')], 'E',
  'Resolução CMN 4.549/2017, art. 1º: o saldo devedor da fatura, "quando não liquidado integralmente no vencimento, somente pode ser objeto de financiamento na modalidade de crédito rotativo até o vencimento da fatura subsequente." Art. 2º: depois disso, o saldo pode ser financiado em linha de pagamento parcelado, "desde que em condições mais vantajosas para o cliente".',
  'Rotativo do cartão: no máximo até a próxima fatura; depois, só parcelamento em condições mais vantajosas.', E_CRED)

q(CRED, 'Conforme a Resolução CMN nº 4.549/2017, após o prazo do crédito rotativo, o saldo remanescente da fatura do cartão pode ser financiado mediante',
  'linha de crédito para pagamento parcelado, em condições mais vantajosas para o cliente do que as do rotativo.',
  [('nova contratação de crédito rotativo, nas mesmas condições.', 'É vedado financiar no rotativo valores já parcelados (art. 2º, § 2º), e o rotativo tem prazo.'),
   ('débito automático na conta poupança do cliente.', 'Não há essa previsão.'),
   ('linha parcelada com encargos maiores que os do rotativo.', 'As condições têm de ser MAIS vantajosas que as do rotativo.'),
   ('cobrança judicial imediata, vedado qualquer parcelamento.', 'A norma prevê o parcelamento.')], 'B',
  'Resolução CMN 4.549/2017, art. 2º: "o saldo remanescente do crédito rotativo pode ser financiado mediante linha de crédito para pagamento parcelado, desde que em condições mais vantajosas para o cliente em relação àquelas praticadas na modalidade de crédito rotativo". § 2º: é vedado o rotativo de valores já parcelados.',
  'Depois do rotativo, só parcelado e mais barato.', E_CRED)

q(PAG, 'De acordo com o Regulamento do Pix (anexo à Resolução BCB nº 1/2020), pagamento instantâneo é a transferência eletrônica de fundos na qual a transmissão da ordem e a disponibilidade dos fundos ao recebedor ocorrem em tempo real e cujo serviço está disponível',
  'durante 24 horas por dia e em todos os dias do ano.',
  [('somente em dias úteis, das 6h às 22h.', 'O serviço é 24 horas, todos os dias do ano.'),
   ('em dias úteis, durante o horário de funcionamento das agências.', 'O serviço é 24 horas, todos os dias do ano.'),
   ('24 horas por dia, exceto em feriados nacionais.', 'Não há exceção para feriados: "todos os dias no ano".'),
   ('somente quando o recebedor estiver com o aplicativo aberto.', 'Não há essa condição na definição.')], 'D',
  'Regulamento anexo à Resolução BCB 1/2020, definição de pagamento instantâneo: "transferência eletrônica de fundos, na qual a transmissão da ordem de pagamento e a disponibilidade de fundos para o usuário recebedor ocorrem em tempo real e cujo serviço está disponível durante 24 (vinte e quatro) horas por dia e em todos os dias no ano".',
  'Pix: tempo real, 24 horas por dia, todos os dias do ano.', E_PIX)

POUP = 'Poupança'; INV = 'Investimentos: LCI, LCA e ações'; PREV = 'Previdência: dedução e tabela regressiva'
E_POUP = 'Como a poupança rende: qual parte depende da meta Selic, qual é a regra quando a Selic está acima e abaixo de 8,5% ao ano, e sobre qual saldo se calcula?'
E_INV = 'Por que LCI e LCA atraem a pessoa física? E qual a diferença entre ação ordinária e preferencial?'
E_PREV = 'Explique para um cliente a dedução de até 12% das contribuições à previdência privada e como a tabela regressiva premia quem deixa o dinheiro mais tempo.'

q(POUP, 'Nos termos da Lei nº 8.177/1991, com redação da Lei nº 12.703/2012, enquanto a meta da taxa Selic ao ano for superior a 8,5%, a remuneração adicional dos depósitos de poupança corresponde a juros de',
  '0,5% ao mês.', [('0,5% ao ano.', 'É 0,5% ao MÊS.'), ('70% da meta Selic, mensalizada.', 'Essa regra vale quando a meta Selic é igual ou inferior a 8,5% ao ano.'),
                   ('100% da meta Selic, mensalizada.', 'Não há essa regra na lei.'), ('8,5% ao ano.', '8,5% é o gatilho da meta Selic, não a remuneração.')], 'A',
  'Lei 8.177/1991, art. 12, II (redação da Lei 12.703/2012): remuneração adicional por juros de "a) 0,5% (cinco décimos por cento) ao mês, enquanto a meta da taxa Selic ao ano, definida pelo Banco Central do Brasil, for superior a 8,5% (...); ou b) 70% (setenta por cento) da meta da taxa Selic ao ano (...) mensalizada, vigente na data de início do período de rendimento, nos demais casos."',
  'Poupança (parte adicional): Selic acima de 8,5% a.a. → 0,5% ao mês; Selic até 8,5% → 70% da Selic.', E_POUP)

q(POUP, 'Pela Lei nº 8.177/1991, quando a meta da taxa Selic ao ano for igual ou inferior a 8,5%, a remuneração adicional da poupança passa a ser de',
  '70% da meta da taxa Selic ao ano, mensalizada, vigente no início do período de rendimento.',
  [('0,5% ao mês, fixos, em qualquer cenário.', 'O 0,5% ao mês só vale com a meta Selic acima de 8,5% ao ano.'),
   ('50% da meta da taxa Selic, mensalizada.', 'O percentual é 70%.'),
   ('100% da meta da taxa Selic, sem mensalizar.', 'São 70%, mensalizados.'),
   ('70% da taxa de inflação do período.', 'A referência é a meta Selic, não a inflação.')], 'E',
  'Lei 8.177/1991, art. 12, II, b (redação da Lei 12.703/2012): "70% (setenta por cento) da meta da taxa Selic ao ano, definida pelo Banco Central do Brasil, mensalizada, vigente na data de início do período de rendimento, nos demais casos."',
  'Selic baixa (até 8,5% a.a.): a poupança paga 70% dela (mais a remuneração básica).', E_POUP)

q(POUP, 'Segundo a Lei nº 8.177/1991, a remuneração da poupança de pessoa física é calculada',
  'sobre o menor saldo apresentado em cada período de rendimento, e creditada mensalmente na data de aniversário da conta.',
  [('sobre o maior saldo do mês, e creditada no último dia útil do mês.', 'É sobre o MENOR saldo, na data de aniversário.'),
   ('sobre o saldo médio diário, e creditada a cada trimestre.', 'É sobre o menor saldo, e o crédito é mensal.'),
   ('sobre o saldo do primeiro dia do mês, e creditada no dia 1º.', 'O período conta da data de aniversário da conta.'),
   ('sobre o saldo de cada dia, e creditada diariamente.', 'O crédito é mensal, no aniversário.')], 'B',
  'Lei 8.177/1991, art. 12, § 1º: "A remuneração será calculada sobre o menor saldo apresentado em cada período de rendimento." § 2º, I: o período é "o mês corrido, a partir da data de aniversário da conta". § 4º, I: crédito "mensalmente, na data de aniversário da conta, para os depósitos de pessoa física".',
  'Sacou antes do aniversário? Perde o rendimento daquele dinheiro no período (conta o menor saldo).', E_POUP)

q(INV, 'Nos termos da Lei nº 11.033/2004, a remuneração produzida por letras de crédito imobiliário (LCI) e por letras de crédito do agronegócio (LCA), para a pessoa física,',
  'é isenta do imposto de renda.',
  [('sofre imposto de renda pela tabela regressiva, de 22,5% a 15%.', 'Para a pessoa física, a lei isenta LCI e LCA.'),
   ('sofre imposto de renda à alíquota fixa de 15%.', 'Para a pessoa física, a lei isenta LCI e LCA.'),
   ('só é isenta se o investidor tiver mais de 65 anos.', 'Não há essa condição.'),
   ('é isenta apenas na LCA; a LCI é tributada.', 'As duas estão no art. 3º (incisos II e IV).')], 'C',
  'Lei 11.033/2004, art. 3º: "Ficam isentos do imposto de renda: (...) II - na fonte e na declaração de ajuste anual das pessoas físicas, a remuneração produzida por letras hipotecárias, certificados de recebíveis imobiliários e letras de crédito imobiliário"; IV - a remuneração produzida por (...) "Letra de Crédito do Agronegócio - LCA" e CRA. (No texto compilado, a referência à MP 1.303/2025 aparece com \u201cvigência encerrada\u201d.)',
  'LCI e LCA: isentas de IR para pessoa física; e são cobertas pelo FGC (Res. CMN 4.222).', E_INV)

q(INV, 'Segundo a Lei nº 6.404/1976, conforme a natureza dos direitos ou vantagens que conferem aos titulares, as ações são',
  'ordinárias, preferenciais ou de fruição.',
  [('ordinárias, preferenciais ou debêntures.', 'Debênture não é espécie de ação: é outro valor mobiliário.'),
   ('nominativas, ao portador ou escriturais.', 'Essas não são as espécies do art. 15.'),
   ('ordinárias e preferenciais, apenas.', 'Falta a de fruição.'),
   ('de controle, de mercado ou de tesouraria.', 'Não são as espécies do art. 15.')], 'D',
  'Lei 6.404/1976, art. 15: "As ações, conforme a natureza dos direitos ou vantagens que confiram a seus titulares, são ordinárias, preferenciais, ou de fruição."',
  'Espécies de ação: ordinária (voto), preferencial (vantagem, pode não ter voto) e de fruição.', E_INV)

q(INV, 'Conforme a Lei nº 6.404/1976, com redação da Lei nº 10.303/2001, o número de ações preferenciais sem direito a voto, ou com restrição a esse direito, não pode ultrapassar',
  '50% do total das ações emitidas.',
  [('2/3 do total das ações emitidas.', 'Era a regra antiga; a redação atual (Lei 10.303/2001) é 50%.'),
   ('1/3 do total das ações emitidas.', 'O limite é 50%.'),
   ('25% do total das ações emitidas.', 'O limite é 50%.'),
   ('o número de ações ordinárias com voto, sem outro limite.', 'O limite é 50% do total.')], 'D',
  'Lei 6.404/1976, art. 15, § 2º (redação da Lei 10.303/2001): "O número de ações preferenciais sem direito a voto, ou sujeitas a restrição no exercício desse direito, não pode ultrapassar 50% (cinquenta por cento) do total das ações emitidas." (Antes era 2/3: pegadinha clássica.)',
  'Preferenciais sem voto: no máximo 50% do total (era 2/3 antes de 2001).', E_INV)

q(PREV, 'Pela Lei nº 9.532/1997, as deduções relativas às contribuições para entidades de previdência privada, cujo ônus seja da própria pessoa física, ficam',
  'limitadas a 12% do total dos rendimentos computados na base de cálculo do imposto, e condicionadas a contribuir também para o regime geral (ou o próprio) de previdência.',
  [('limitadas a 20% da renda bruta, sem outra condição.', 'O limite é 12% e há a condição de contribuir para a previdência oficial.'),
   ('ilimitadas, desde que o plano seja de longo prazo.', 'Há limite: 12%.'),
   ('limitadas a 12%, sem necessidade de contribuir para a previdência oficial.', 'A lei condiciona ao recolhimento também para o regime geral (ou próprio).'),
   ('vedadas para quem faz a declaração completa.', 'A lei permite a dedução, com limite.')], 'B',
  'Lei 9.532/1997, art. 11 (redação da Lei 10.887/2004): as deduções das contribuições para entidades de previdência privada cujo ônus seja da própria pessoa física "ficam condicionadas ao recolhimento, também, de contribuições para o regime geral de previdência social" (ou regime próprio) e "limitadas a 12% (doze por cento) do total dos rendimentos computados na determinação da base de cálculo do imposto devido na declaração de rendimentos".',
  'Dedução de contribuições à previdência privada: até 12% da renda tributável, e só para quem também contribui para o regime geral ou o próprio.', E_PREV)

q(PREV, 'No regime de tributação regressivo da Lei nº 11.053/2004, recursos de previdência com prazo de acumulação superior a 10 anos sofrem imposto de renda na fonte de',
  '10%.', [('15%.', '15% é para prazo de 8 a 10 anos.'), ('20%.', '20% é para prazo de 6 a 8 anos.'), ('22,5%.', '22,5% não é faixa da tabela da Lei 11.053.'), ('35%.', '35% é para até 2 anos: o mais caro.')], 'A',
  'Lei 11.053/2004, art. 1º: alíquotas de 35% (até 2 anos), 30% (2 a 4), 25% (4 a 6), 20% (6 a 8), 15% (8 a 10) e "10% (dez por cento), para recursos com prazo de acumulação superior a 10 (dez) anos".',
  'Tabela regressiva: começa em 35% e cai 5 pontos a cada 2 anos, até 10% depois de 10 anos.', E_PREV)

q(PREV, 'Um participante que optou pelo regime regressivo da Lei nº 11.053/2004 resgata recursos acumulados há 3 anos. A alíquota do imposto de renda na fonte é de',
  '30%.', [('10%.', 'Só depois de 10 anos.'), ('15%.', 'De 8 a 10 anos.'), ('25%.', 'De 4 a 6 anos.'), ('35%.', 'Até 2 anos; 3 anos já passou dessa faixa.')], 'E',
  'Lei 11.053/2004, art. 1º, II: "30% (trinta por cento), para recursos com prazo de acumulação superior a 2 (dois) anos e inferior ou igual a 4 (quatro) anos". 3 anos está nessa faixa.',
  'Faixas de 2 em 2 anos: 35, 30, 25, 20, 15, 10.', E_PREV)

q(CRED, 'Segundo a Lei nº 14.690/2023, se os limites de juros e encargos do crédito rotativo e do parcelado do cartão não fossem aprovados pelo CMN em 90 dias, o total cobrado a título de juros e encargos financeiros',
  'não poderia exceder o valor original da dívida.',
  [('não poderia exceder 8% ao mês.', '8% ao mês é o teto do cheque especial (Res. CMN 4.765), não do cartão.'),
   ('ficaria livre, a critério de cada instituição.', 'A lei fixou um teto supletivo.'),
   ('não poderia exceder 50% do valor original da dívida.', 'O teto é o valor original da dívida (100%).'),
   ('seria fixado pelo Procon de cada estado.', 'Não há essa previsão.')], 'C',
  'Lei 14.690/2023, art. 28, § 1º: "Se os limites referidos no caput deste artigo não forem aprovados no prazo máximo de 90 (noventa) dias, contado da data da publicação desta Lei, o total cobrado em cada caso a título de juros e encargos financeiros não poderá exceder o valor original da dívida."',
  'Cartão: juros e encargos do rotativo/parcelado limitados ao valor original da dívida (não dobra mais).', E_CRED)

c = Counter(x['gabarito'] for x in Q)
print(len(Q), dict(c))

assert len(Q) == 15 and set(c.values()) == {3}, c
for x in Q: assert set(x['comentarios']) == set(L) - {x['gabarito']}
json.dump({'tema': 'Bancários parte 3: crédito, Pix, poupança, investimentos e previdência', 'materia': 'Conhecimentos Bancários', 'banca': 'FCC', 'questoes': Q,
  'fontes': ['Resolução CMN 4.765/2019, arts. 1º e 3º; Resolução CMN 4.549/2017, arts. 1º e 2º; Regulamento do Pix (anexo à Resolução BCB 1/2020), definição de pagamento instantâneo — bcb.gov.br (busca de normas), lidos em 25/11/2026',
             'Lei 8.177/1991, art. 12 (redação da Lei 12.703/2012); Lei 11.033/2004, art. 3º; Lei 6.404/1976, art. 15; Lei 9.532/1997, art. 11; Lei 11.053/2004, art. 1º; Lei 14.690/2023, art. 28 — planalto.gov.br, lidos em 25/11/2026',
             'Fora deste simulado por não terem sido conferidos no texto: debêntures (Lei 6.404, art. 52) e as siglas PGBL/VGBL, que não aparecem nas leis lidas']},
  open(CONTEUDO + 'banestes-bancarios-p3.json', 'w'), ensure_ascii=False, indent=1)
print('salvo')
