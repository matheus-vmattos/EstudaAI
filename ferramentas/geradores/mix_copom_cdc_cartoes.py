"""Mix de 25 questões (10/12), pedido do dono: Copom, CDC, cartão de crédito e
cartão de débito. Tudo no edital Banestes 2026 (Bancários: "Política monetária,
Comitê de Política Monetária (Copom)", "cartões", "proteção do consumidor de
produtos e serviços financeiros"). Cada fato conferido no texto da norma.
Rodar desta pasta: grava o simulado em conteudo/ e põe o item na caixa."""
import json, random, itertools
from fractions import Fraction as F
from collections import Counter
from caminhos import CONTEUDO

rng = random.Random(1012)
BANC = 'Conhecimentos Bancários'
HOJE = '2026-12-10'
TEMA = 'Mix: Copom, CDC, cartão de crédito e cartão de débito'

def brl(x):
    s = f'{float(F(x)):,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
    return 'R$ ' + s

FONTES = [
 'Resolução BCB 61/2021 (Regulamento do Copom), arts. 1º a 3º, 6º a 8º e 11 — bcb.gov.br, lido em 10/12/2026',
 'Banco Central, páginas "Taxa Selic" e "Copom" (bcb.gov.br): o BC compra e vende títulos públicos federais para manter a Selic na meta; direção (vender = Selic sobe) conferida nos gabaritos oficiais Banestes 2018 (FGV), q. 54 e 55',
 'Banco Central, Glossário de Cidadania Financeira (bcb.gov.br): verbetes Financiamento, Empréstimo, Alienação fiduciária, Custo Efetivo Total e Financeira (SCFI)',
 'Lei 8.078/1990 (Código de Defesa do Consumidor), texto compilado, arts. 52, §§ 1º e 2º, 54-B e 54-C — planalto.gov.br, lido em 10/12/2026',
 'Resolução CMN 3.516/2007, art. 1º (vigente; arts. 2º e 3º revogados pela Res. 5.004) e Resolução CMN 5.004/2022, arts. 2º e 7º — bcb.gov.br',
 'Resolução CMN 4.549/2017, arts. 1º e 2º; Resolução CMN 5.112/2023 (arts. 2º-A a 2º-D da 4.549) — bcb.gov.br',
 'Lei 14.690/2023, art. 28 e §§ — planalto.gov.br, lido em 10/12/2026',
 'Resolução BCB 96/2021, arts. 5º, 6º-A, 11, 11-A e 11-C, com a redação da Resolução BCB 365/2023 — bcb.gov.br',
 'Resolução CMN 3.919/2010 (texto consolidado v7), arts. 2º, I, 10, 11, 14 e 18, e Tabela I — bcb.gov.br',
 'Lei 13.455/2017, art. 1º e parágrafo único, e art. 5º-A da Lei 10.962/2004 — planalto.gov.br, lido em 10/12/2026',
]

QS = []
def Q(topico, video, enun, certa, erradas, resol, conceito):
    vistos, pool = {F(certa)}, []
    for v, c in erradas:
        if F(v) not in vistos: pool.append((F(v), c)); vistos.add(F(v))
    assert len(pool) == 4, enun
    QS.append({'num': True, 'certa': F(certa), 'pool': pool, 'enunciado': enun, 'resolucao': resol,
               'topico': topico, 'conceito': conceito, 'videoaula': video})
def QT(topico, video, enun, alts, resol, conceito):
    assert len(alts) == 5 and len({a for a, _ in alts}) == 5, enun
    QS.append({'texto': True, 'enunciado': enun, 'alts': alts, 'resolucao': resol, 'topico': topico,
               'conceito': conceito, 'videoaula': video})

V_COPOM = {'busca': 'Copom regulamento reuniões ata meta Selic conhecimentos bancários', 'canais': []}
V_MA = {'busca': 'operações de mercado aberto compra e venda de títulos Selic concurso bancário', 'canais': []}
V_CDC = {'busca': 'Código de Defesa do Consumidor para concurso bancário', 'canais': []}
V_CC = {'busca': 'cartão de crédito rotativo parcelamento fatura regras Banco Central concurso', 'canais': []}
V_TAR = {'busca': 'Resolução 3.919 tarifas bancárias serviços essenciais cartão concurso', 'canais': []}

C_COPOM = 'Copom: Presidente e Diretores do BC; 8 reuniões ordinárias por ano; maioria simples com voto de qualidade do Presidente; meta vale a partir do dia útil seguinte; ata em até 4 dias úteis.'
C_MA = 'Copom decide a meta; o BC executa no mercado aberto. Comprar títulos = põe dinheiro = Selic cai. Vender títulos = tira dinheiro = Selic sobe.'
C_ROT = 'Rotativo só até o vencimento da fatura seguinte; depois, parcelamento em condições mais vantajosas. Juros + encargos do rotativo e do parcelamento: no máximo o valor original da dívida (Lei 14.690, art. 28, § 1º).'
C_FAT = 'Fatura (Res. BCB 96): ao menos 3 datas de vencimento com 7 dias de diferença; o valor TOTAL aparece como opção padrão; aviso do vencimento com 2 dias de antecedência.'
C_TAR = 'Res. 3.919: cartão de débito e sua 2ª via (salvo perda, roubo, furto ou dano por culpa do cliente) são gratuitos; o cartão de crédito básico não tem programa de pontos; aumento de tarifa de cartão de crédito: aviso com 45 dias.'

# ================= COPOM (6) =================
QT('Copom: estrutura e reuniões', V_COPOM,
   'De acordo com o Regulamento do Comitê de Política Monetária (Copom), aprovado pela Resolução BCB nº 61/2021, as deliberações do Comitê são tomadas',
   [('por maioria simples de votos, cabendo ao Presidente do Banco Central o voto de qualidade.', 'Certa: art. 6º.'),
    ('por unanimidade dos membros presentes, sob pena de nova reunião extraordinária.', 'Não exige unanimidade: basta maioria simples (art. 6º).'),
    ('por maioria absoluta, cabendo ao Ministro da Fazenda o voto de desempate.', 'O Ministro da Fazenda não integra o Copom; o voto de qualidade é do Presidente do BC.'),
    ('pelo Conselho Monetário Nacional, a partir de proposta aprovada pelo Copom.', 'A meta da Selic é decidida pelo próprio Copom, não pelo CMN.'),
    ('por dois terços dos votos, cabendo ao Diretor de Política Monetária o voto de qualidade.', 'É maioria simples, e o voto de qualidade é do Presidente.')],
   'O Copom é formado pelo Presidente e pelos Diretores do Banco Central (art. 2º) e decide por maioria simples, com votos orais; se empatar, vale o voto de qualidade do Presidente (art. 6º). O comunicado identifica o voto de cada membro (art. 7º, § 1º).', C_COPOM)
QT('Copom: estrutura e reuniões', V_COPOM,
   'Segundo o Regulamento do Copom (Resolução BCB nº 61/2021), o Comitê reúne-se ordinariamente',
   [('oito vezes por ano, e o calendário anual é divulgado até o final do mês de junho do ano anterior.', 'Certa: art. 3º e parágrafo único.'),
    ('doze vezes por ano, uma vez por mês, com calendário divulgado em janeiro do próprio ano.', 'São oito reuniões ordinárias, e o calendário sai até junho do ano anterior.'),
    ('quatro vezes por ano, ao final de cada trimestre, para divulgar o relatório trimestral.', 'São oito reuniões ordinárias por ano.'),
    ('seis vezes por ano, e extraordinariamente apenas por convocação do Conselho Monetário Nacional.', 'São oito; a extraordinária é convocada pelo Presidente do BC.'),
    ('oito vezes por ano, e o calendário anual é divulgado até o final de dezembro do próprio ano das reuniões.', 'O número está certo, mas o calendário sai até o fim de JUNHO do ano ANTERIOR.')],
   'Art. 3º: oito reuniões ordinárias por ano e, extraordinariamente, quando o Presidente convocar. O calendário do ano seguinte é divulgado por Comunicado do Diretor de Política Monetária até o fim de junho (ajustes admitidos até o fim do ano).', C_COPOM)
QT('Copom: estrutura e reuniões', V_COPOM,
   'Definida uma nova meta para a taxa Selic em reunião do Copom, o período de vigência dessa meta tem início',
   [('no dia útil seguinte ao do término da reunião.', 'Certa: art. 1º, § 2º, do Regulamento.'),
    ('no mesmo dia da segunda sessão, a partir das 18h30.', 'Às 18h30 sai o COMUNICADO (art. 7º); a meta vale a partir do dia útil seguinte.'),
    ('na data de publicação da ata da reunião.', 'A ata sai em até 4 dias úteis, mas a meta já vale desde o dia útil seguinte à reunião.'),
    ('no primeiro dia útil do mês seguinte ao da reunião.', 'Não espera o mês seguinte.'),
    ('após a aprovação do Conselho Monetário Nacional.', 'A meta da Selic não passa pelo CMN.')],
   'Três datas que a banca mistura: comunicado no dia da 2ª sessão, a partir das 18h30 (art. 7º); meta valendo no dia útil SEGUINTE ao fim da reunião (art. 1º, § 2º); ata em até 4 dias úteis (art. 8º, parágrafo único).', C_COPOM)
QT('Copom: estrutura e reuniões', V_COPOM,
   'Sobre a divulgação das decisões do Copom, é correto afirmar:',
   [('A ata da reunião é divulgada em até quatro dias úteis contados do término da reunião e contém o registro nominal dos votos.', 'Certa: art. 8º e parágrafo único.'),
    ('A ata é sigilosa e só é divulgada após quatro anos, junto com as apresentações técnicas.', 'A ata é pública, em até 4 dias úteis.'),
    ('O comunicado da decisão não identifica o voto de cada membro, para preservar a independência do Comitê.', 'O comunicado identifica o voto de cada membro (art. 7º, § 1º).'),
    ('A ata é divulgada em até dez dias úteis, e o comunicado, no dia útil seguinte à reunião.', 'Ata em até 4 dias úteis; comunicado no próprio dia da 2ª sessão.'),
    ('A decisão é divulgada exclusivamente no Relatório trimestral, e não há comunicado nem ata.', 'Há comunicado no dia e ata em até 4 dias úteis.')],
   'Comunicado: no dia da segunda sessão, a partir das 18h30, identificando o voto de cada membro (art. 7º). Ata: decisão, registro nominal dos votos e sumário das discussões, em até 4 dias úteis (art. 8º).', C_COPOM)
QT('Copom: estrutura e reuniões', V_COPOM,
   'O Regulamento do Copom prevê um "Período de Silêncio", durante o qual é vedado aos membros do Comitê emitir declarações sobre assuntos do Copom. Esse período vai',
   [('da quarta-feira da semana anterior à da reunião ordinária até a publicação da ata.', 'Certa: art. 11, parágrafo único.'),
    ('da segunda-feira da semana da reunião até a divulgação do comunicado.', 'Começa antes (quarta-feira da semana anterior) e termina na ATA, não no comunicado.'),
    ('dos 30 dias anteriores à reunião até o dia útil seguinte a ela.', 'Não são 30 dias.'),
    ('do início da primeira sessão até o fim da segunda sessão da reunião.', 'É bem mais longo: começa na semana anterior e vai até a ata.'),
    ('da divulgação do calendário anual até a última reunião do ano.', 'Isso proibiria declarações o ano inteiro.')],
   'Art. 11, parágrafo único: começa na quarta-feira da semana ANTERIOR à da reunião ordinária e termina com a publicação da ATA. O Presidente pode afastar a vedação em caso excepcional (art. 15).', C_COPOM)
QT('Mercado aberto: como o BC leva a Selic à meta', V_MA,
   'Após uma reunião do Copom, a taxa Selic efetiva passou a ser negociada ABAIXO da meta. Para levá-la de volta à meta, o Banco Central deve',
   [('vender títulos públicos federais no mercado, retirando recursos e pressionando a taxa para cima.', 'Certa: a taxa precisa SUBIR; vendendo títulos, o BC recolhe dinheiro e o juro do dia sobe.'),
    ('comprar títulos públicos federais no mercado, injetando recursos e pressionando a taxa para cima.', 'Comprar injeta dinheiro e faz a taxa CAIR, não subir.'),
    ('comprar títulos públicos federais no mercado, injetando recursos e pressionando a taxa para baixo.', 'A taxa já está abaixo da meta: baixar mais seria o contrário.'),
    ('reduzir a meta para a taxa Selic até que ela coincida com a taxa efetiva.', 'O ajuste diário é feito no mercado aberto, não mudando a meta.'),
    ('pedir ao Tesouro Nacional que deixe de emitir títulos públicos.', 'A execução da meta é do Banco Central, no mercado aberto.')],
   'Passo 1: a Selic do dia está ABAIXO da meta → precisa SUBIR. Passo 2: juro sobe quando o dinheiro fica escasso. Passo 3: o BC tira dinheiro VENDENDO títulos (os bancos pagam por eles). Na sua última tentativa você marcou "vender" quando a taxa estava ACIMA: aqui é o caso inverso.', C_MA)

# ================= CDC = Crédito Direto ao Consumidor (7) =================
V_CDC = {'busca': 'CDC crédito direto ao consumidor financiamento conhecimentos bancários', 'canais': []}
C_CDC = 'CDC (crédito direto ao consumidor): financiamento de um bem ou serviço específico, que costuma ficar em garantia (alienação fiduciária); muito feito por financeiras (SCFI), que captam com letras de câmbio. Custo real = CET (juros + tarifas + impostos + despesas).'
C_LIQ = 'Quitação antecipada: redução proporcional dos juros (CDC, art. 52, § 2º), sem tarifa (Res. 3.516, art. 1º) e, no prefixado, valor presente calculado pela taxa do contrato (Res. 5.004, art. 7º).'
QT('CDC: o produto', V_CDC,
   'O Crédito Direto ao Consumidor (CDC) é uma operação em que a instituição financeira concede recursos para a aquisição de um bem ou serviço específico. Diferentemente do empréstimo pessoal, no financiamento',
   [('o crédito tem destinação definida, e o bem adquirido normalmente fica como garantia do valor financiado.', 'Certa: é a distinção do Glossário do BC entre financiamento e empréstimo.'),
    ('o dinheiro pode ser usado livremente, sem destinação específica, e não há garantia.', 'Isso descreve o EMPRÉSTIMO, não o financiamento.'),
    ('não há cobrança de juros, apenas de tarifas e impostos.', 'O financiamento inclui juros, tarifas, impostos e outros encargos.'),
    ('o pagamento deve ser feito em parcela única no vencimento.', 'O pagamento costuma ser parcelado (carnê, boleto, débito em conta).'),
    ('a contratação dispensa contrato escrito, por se tratar de compra no varejo.', 'Toda operação de crédito depende de instrumento representativo do crédito (Res. CMN 5.004, art. 2º).')],
   'Glossário de Cidadania Financeira do BC: empréstimo = dinheiro sem destinação específica; financiamento = crédito para comprar um bem específico, que "normalmente fica como garantia do valor financiado". O CDC é financiamento: compra de carro, moto, eletrodoméstico, com o bem em garantia.', C_CDC)
QT('CDC: o produto', V_CDC,
   'As sociedades de crédito, financiamento e investimento (financeiras), muito presentes no Crédito Direto ao Consumidor, são instituições',
   [('privadas não bancárias, que captam recursos especialmente por meio da emissão de letras de câmbio e letras financeiras.', 'Certa: definição do Glossário do BC.'),
    ('públicas, ligadas ao Tesouro Nacional, que captam recursos por meio de títulos da dívida pública.', 'São privadas e captam com letras de câmbio; título público é do Tesouro.'),
    ('bancárias, que captam recursos principalmente por meio de depósitos à vista.', 'São NÃO bancárias; depósito à vista é captação típica de banco comercial.'),
    ('de pagamento, autorizadas apenas a emitir moeda eletrônica.', 'Instituição de pagamento não concede financiamento.'),
    ('não autorizadas pelo Banco Central, por operarem somente no varejo.', 'São regulamentadas pelo Banco Central.')],
   'Financeira (SCFI): instituição privada NÃO bancária, regulada pelo BC, com foco em bens duráveis, veículos e crédito ao consumidor; capta principalmente com letras de câmbio (LC) e letras financeiras (LF).', C_CDC)
QT('CDC: o produto', V_CDC,
   'Um cliente financiou um automóvel por meio de CDC, com alienação fiduciária do veículo. Enquanto a dívida não for paga,',
   [('o veículo fica em nome da instituição financeira, mas o cliente o utiliza normalmente; quitada a dívida, o bem passa para o nome do cliente.', 'Certa: é como o Glossário do BC descreve a alienação fiduciária.'),
    ('o veículo fica guardado com a instituição financeira até o pagamento da última parcela.', 'O devedor fica com o bem e pode usá-lo enquanto paga.'),
    ('o veículo fica em nome do cliente, e a instituição não pode vendê-lo mesmo se ele parar de pagar.', 'O bem fica no nome da instituição, que pode vendê-lo se o cliente parar de pagar.'),
    ('o cliente pode vender livremente o veículo, sem quitar o financiamento.', 'O bem está no nome da instituição até a quitação.'),
    ('a garantia é pessoal, prestada por um fiador, e não recai sobre o veículo.', 'Alienação fiduciária é garantia sobre o próprio bem.')],
   'Alienação fiduciária (Glossário do BC): o bem dado em garantia fica no nome da instituição enquanto a dívida não é paga; o devedor usa normalmente; ao terminar de pagar, o bem volta para o nome dele; se parar de pagar, a instituição pode vender o bem para quitar a dívida.', C_CDC)
QT('CDC: custos e informação', V_CDC,
   'Na oferta de crédito ao consumidor, como no CDC, o Código de Defesa do Consumidor (art. 54-B) exige que o fornecedor informe, entre outros dados,',
   [('o custo efetivo total, a taxa efetiva mensal de juros e o prazo de validade da oferta, que deve ser de, no mínimo, 2 dias.', 'Certa: art. 54-B, I a III.'),
    ('apenas a taxa nominal anual de juros, dispensado o custo efetivo total.', 'O CET é obrigatório (art. 54-B, I).'),
    ('o custo efetivo total, que considera somente a taxa de juros, sem tarifas e impostos.', 'O CET inclui juros, tarifas, impostos e outras despesas.'),
    ('o prazo de validade da oferta, que pode ser de apenas algumas horas.', 'A validade é de no mínimo 2 dias (art. 54-B, III).'),
    ('que a operação poderá ser concluída sem consulta a serviços de proteção ao crédito, para agilizar a venda.', 'Isso é VEDADO na oferta de crédito (art. 54-C, II).')],
   'Art. 54-B (incluído pela Lei 14.181/2021): na oferta, informar o custo efetivo total, a taxa efetiva mensal, os juros de mora e encargos de atraso, as prestações e a validade da oferta (mínimo de 2 dias). O CET, segundo o BC, soma juros, tarifas, impostos e outras despesas: é o número para comparar ofertas. E o art. 54-C proíbe anunciar crédito "sem consulta" ao SPC.', C_CDC)
QT('CDC: quitação antecipada', V_CDC,
   'Uma cliente pessoa física quer quitar antecipadamente um CDC prefixado. De acordo com o Código de Defesa do Consumidor e a regulamentação do Conselho Monetário Nacional,',
   [('ela tem direito à redução proporcional dos juros, sem cobrança de tarifa pela liquidação antecipada, e o valor presente das parcelas é calculado pela taxa de juros pactuada no contrato.', 'Certa: CDC, art. 52, § 2º; Res. 3.516, art. 1º; Res. 5.004, art. 7º.'),
    ('a instituição pode cobrar tarifa de liquidação antecipada de até 2% do saldo devedor.', 'É vedada a tarifa de liquidação antecipada para pessoas físicas (Res. 3.516, art. 1º).'),
    ('a quitação antecipada só é permitida após o pagamento de metade das parcelas.', 'A liquidação antecipada, total ou parcial, é assegurada (CDC, art. 52, § 2º).'),
    ('o valor presente é calculado pela taxa Selic do dia do pedido, qualquer que seja o prazo restante.', 'Hoje vale a taxa pactuada no contrato (Res. 5.004, art. 7º); a regra antiga da Selic foi revogada.'),
    ('ela deve pagar todas as parcelas restantes pelo valor cheio, sem desconto de juros.', 'Há redução proporcional dos juros e demais acréscimos.')],
   'Três regras somadas: (1) CDC, art. 52, § 2º: liquidação antecipada, total ou parcial, com redução proporcional dos juros; (2) Res. 3.516, art. 1º: é proibida tarifa por liquidação antecipada para pessoa física, ME e EPP; (3) Res. 5.004, art. 7º: no prefixado, o valor presente usa a taxa do contrato.', C_LIQ)
pr, i = F(106090, 100), F(3, 100)
vp = pr / (1 + i) + pr / (1 + i) ** 2; assert vp == 2030
Q('CDC: quitação antecipada', V_CDC,
  'Faltam 2 parcelas mensais de R$ 1.060,90 em um CDC prefixado à taxa de 3% ao mês, a primeira vencendo daqui a um mês. Se o cliente quitar hoje, calculando o valor presente pela taxa pactuada (Res. CMN 5.004, art. 7º), pagará',
  vp, [(pr / (1 + i) ** 2 * 2, 'Descontou dois meses das duas parcelas; a primeira vence em um mês só.'),
       (pr / (1 + i) * 2, 'Descontou só um mês das duas parcelas; a segunda vence em dois meses.'),
       (pr * 2, 'Soma cheia: ignorou a redução proporcional dos juros.'),
       (pr * (1 + i) + pr, 'Capitalizou em vez de descontar.')],
  'Traga cada parcela para hoje pela taxa do contrato: 1.060,90 ÷ 1,03 = 1.030,00 (vence em 1 mês) e 1.060,90 ÷ 1,03² = 1.060,90 ÷ 1,0609 = 1.000,00 (vence em 2 meses). Total para quitar: R$ 2.030,00, e sem tarifa de liquidação antecipada.', C_LIQ)
pr = F(850)
Q('CDC: custos e informação', V_CDC,
  'Um consumidor atrasou uma prestação de R$ 850,00 de um CDC. Pelo Código de Defesa do Consumidor (art. 52, § 1º), a multa de mora pelo inadimplemento pode ser de, no máximo,',
  pr * F(2, 100), [(pr * F(1, 100), 'Usou 1%; o teto é 2% do valor da prestação.'),
                   (pr * F(5, 100), 'Usou 5%; o teto é 2%.'),
                   (pr * F(10, 100), 'Usou 10%; o teto é 2%.'),
                   (pr * F(20, 100), 'Usou 20%; o teto é 2%.')],
  'Art. 52, § 1º (redação da Lei 9.298/1996): a multa de mora "não poderá ser superior a dois por cento do valor da prestação". 2% × R$ 850 = R$ 17,00. (Juros de mora são outra coisa e também devem ser informados no contrato.)',
  'Multa de mora no crédito ao consumidor: no máximo 2% do valor da prestação (CDC, art. 52, § 1º).')

# ================= CARTÃO DE CRÉDITO (8) =================
QT('Cartão de crédito: rotativo e parcelamento', V_CC,
   'Nos termos da Resolução CMN nº 4.549/2017, o saldo devedor da fatura de cartão de crédito não liquidado integralmente no vencimento',
   [('somente pode ser financiado na modalidade de crédito rotativo até o vencimento da fatura subsequente.', 'Certa: art. 1º.'),
    ('pode permanecer no crédito rotativo por até doze meses, desde que o cliente pague o valor mínimo.', 'O rotativo só vai até o vencimento da fatura SEGUINTE.'),
    ('deve ser obrigatoriamente quitado à vista no vencimento da fatura seguinte, vedado qualquer parcelamento.', 'Depois do rotativo, o saldo pode ser parcelado em condições mais vantajosas (art. 2º).'),
    ('pode ser financiado no crédito rotativo mesmo quando se tratar de valores que já foram parcelados.', 'É vedado levar ao rotativo valores já parcelados (art. 2º, § 2º).'),
    ('só pode ser financiado no rotativo nos cartões com pagamento consignado em folha.', 'A resolução NÃO se aplica aos cartões consignados (art. 4º).')],
   'Rotativo é ponte curta: vale só até o vencimento da fatura seguinte (art. 1º). Depois disso, o que sobrar pode virar parcelamento, desde que em condições mais vantajosas que o rotativo (art. 2º). O caminho de volta é proibido: valor parcelado não volta para o rotativo (art. 2º, § 2º).', C_ROT)
QT('Cartão de crédito: rotativo e parcelamento', V_CC,
   'De acordo com a Resolução CMN nº 4.549/2017, decorrido o prazo do crédito rotativo, o saldo remanescente da fatura de cartão de crédito',
   [('pode ser financiado por linha de crédito para pagamento parcelado, desde que em condições mais vantajosas para o cliente que as do rotativo.', 'Certa: art. 2º.'),
    ('volta automaticamente para o crédito rotativo, com os mesmos encargos.', 'Não volta ao rotativo: o rotativo só vai até a fatura seguinte.'),
    ('só pode ser parcelado se o contrato de cartão não previr essa linha de crédito.', 'A previsão da linha de parcelamento pode constar no próprio contrato (art. 2º, § 1º).'),
    ('deve ser parcelado com encargos iguais ou superiores aos do rotativo.', 'As condições têm de ser MAIS vantajosas que as do rotativo.'),
    ('não pode ser considerado na definição dos limites de crédito do cartão.', 'Os valores financiados devem entrar na avaliação de risco e nos limites (art. 3º).')],
   'Depois da "ponte" do rotativo (até a fatura seguinte), a saída é o parcelamento, sempre em condições melhores para o cliente, inclusive nos encargos (art. 2º). Antes disso, a instituição pode oferecer a qualquer tempo outra modalidade mais vantajosa (art. 1º, parágrafo único).', C_ROT)
P = F(1500)
Q('Cartão de crédito: rotativo e parcelamento', V_CC,
  'Um cliente deixou R$ 1.500,00 da fatura no crédito rotativo e depois parcelou o saldo. Pela regra do art. 28, § 1º, da Lei nº 14.690/2023, o valor MÁXIMO que pode ser cobrado no total a título de juros e encargos financeiros sobre essa dívida é',
  P, [(P * F(15, 100), 'Esse seria 15% da dívida; o teto da lei é o próprio valor original.'),
      (P / 2, 'Metade da dívida: o teto é 100% do valor original.'),
      (P * 2, 'Esse é o total da dívida mais o teto de juros (R$ 1.500 + R$ 1.500), não o teto dos juros.'),
      (P * 3, 'Não há multiplicação por três.')],
  'O § 1º do art. 28 diz que o total cobrado de juros e encargos financeiros "não poderá exceder o valor original da dívida". Valor original = R$ 1.500 → teto de juros e encargos = R$ 1.500. Somando a dívida, o cliente pagaria no máximo R$ 3.000. (A Res. CMN 5.112/2023 define juros, encargos e valor original para aplicar essa regra.)', C_ROT)
QT('Cartão de crédito: fatura', V_CC,
   'Conforme a Resolução BCB nº 96/2021, com a redação dada pela Resolução BCB nº 365/2023, na contratação de cartão de crédito a instituição deve facultar ao titular',
   [('a opção de pelo menos três datas de vencimento da fatura, com diferença mínima de sete dias entre elas.', 'Certa: art. 6º-A.'),
    ('a escolha livre de qualquer dia do mês para o vencimento, sem limite de opções.', 'A regra é de no mínimo três opções com sete dias de diferença.'),
    ('a opção de pelo menos duas datas de vencimento, com diferença mínima de quinze dias.', 'São três datas, com sete dias de diferença.'),
    ('a opção de pelo menos cinco datas de vencimento, com diferença mínima de cinco dias.', 'São três datas, com sete dias de diferença.'),
    ('uma única data de vencimento, igual à data do pagamento do salário do cliente.', 'Não há vínculo com o salário; são três opções.')],
   'Art. 6º-A da Res. BCB 96 (desde 1º/7/2024): pelo menos 3 datas de vencimento à escolha, com no mínimo 7 dias entre elas. Não vale para cartão com pagamento consignado em folha.', C_FAT)
QT('Cartão de crédito: fatura', V_CC,
   'Sobre a fatura do cartão de crédito, segundo a Resolução BCB nº 96/2021, é correto afirmar:',
   [('O valor total da fatura deve aparecer inicialmente como opção de pagamento padrão.', 'Certa: art. 11-A.'),
    ('O valor mínimo deve aparecer como opção de pagamento padrão, para evitar a inadimplência.', 'O padrão é o valor TOTAL, não o mínimo.'),
    ('A alteração do valor mínimo da fatura pode ser feita sem aviso prévio ao titular.', 'Deve ser comunicada com no mínimo 30 dias de antecedência (art. 11, parágrafo único).'),
    ('O aviso do vencimento da fatura é opcional e pode ser cobrado como tarifa.', 'A notificação é obrigatória, gratuita e com pelo menos 2 dias de antecedência (art. 11-C, I).'),
    ('O encerramento da conta do cartão não pode ser pedido por telefone.', 'Para conta pós-paga, o encerramento por telefone é admitido (art. 5º, § 1º).')],
   'O padrão é pagar TUDO: o valor total aparece primeiro (art. 11-A). Mudança do valor mínimo: aviso com 30 dias (art. 11). Aviso de vencimento: gratuito, por canal eletrônico, com pelo menos 2 dias de antecedência (art. 11-C).', C_FAT)
QT('Cartão de crédito: fatura', V_CC,
   'O valor a ser pago OBRIGATORIAMENTE pelo titular até o vencimento da fatura do cartão de crédito, conforme a Resolução BCB nº 96/2021, é composto pela soma',
   [('do saldo do rotativo com encargos, das prestações de parcelamentos de faturas anteriores e do valor mínimo previsto no contrato.', 'Certa: art. 11, I a III.'),
    ('apenas do valor mínimo de 15% dos lançamentos do período.', 'A norma não fixa 15%; o valor obrigatório soma três parcelas.'),
    ('apenas das compras parceladas sem juros feitas no período.', 'Não é só isso: entram o rotativo, as prestações de parcelamentos e o mínimo do contrato.'),
    ('do valor total da fatura, sem possibilidade de pagamento menor.', 'O total é a opção padrão, mas o obrigatório é a soma do art. 11.'),
    ('apenas dos juros do rotativo do mês anterior.', 'Entram também as prestações e o mínimo contratual.')],
   'Art. 11: (I) saldo do rotativo com seus encargos; (II) prestações de parcelamentos de saldos anteriores; (III) valor mínimo previsto no contrato sobre os lançamentos do período. Qualquer mudança no mínimo: aviso com 30 dias.', C_FAT)
QT('Cartão de crédito: tarifas', V_TAR,
   'De acordo com a Resolução CMN nº 3.919/2010, a instituição que emite cartão de crédito',
   [('é obrigada a ofertar a pessoas naturais cartão de crédito básico, que não pode ser associado a programas de benefícios ou recompensas.', 'Certa: art. 10, caput e § 3º.'),
    ('pode associar o cartão de crédito básico a programas de pontos, desde que cobre anuidade diferenciada.', 'É vedado associar o básico a programas de benefícios (art. 10, § 3º).'),
    ('deve cobrar pela anuidade do cartão básico nacional valor superior ao do básico internacional.', 'O nacional deve ser INFERIOR ao internacional (art. 10, § 4º).'),
    ('pode cobrar anuidade do cartão diferenciado inferior à do cartão básico internacional.', 'A anuidade diferenciada não pode ser igual ou inferior à do básico internacional, salvo cartão híbrido (art. 11, § 1º).'),
    ('pode majorar tarifas de cartão de crédito com aviso de apenas 10 dias.', 'O aviso é de no mínimo 45 dias para serviços de cartão de crédito (art. 18, I).')],
   'Art. 10: quem emite cartão de crédito tem de oferecer o BÁSICO (nacional e/ou internacional), sem programa de pontos, e a anuidade do básico nacional é menor que a do internacional. Art. 11: o diferenciado cobra "Anuidade – cartão diferenciado", maior que a do básico internacional (salvo cartão híbrido).', C_TAR)
QT('Cartão de crédito: tarifas', V_TAR,
   'A majoração do valor de tarifa relacionada a cartão de crédito, aplicável a pessoas naturais, deve ser divulgada, segundo a Resolução CMN nº 3.919/2010, com antecedência mínima de',
   [('45 dias da cobrança.', 'Certa: art. 18, I.'),
    ('30 dias da cobrança.', '30 dias é o prazo dos DEMAIS serviços (art. 18, II).'),
    ('10 dias da cobrança.', 'É bem mais: 45 dias.'),
    ('90 dias da cobrança.', 'Não são 90 dias.'),
    ('180 dias da cobrança.', '180 dias é o intervalo mínimo entre majorações de outros serviços prioritários, não o aviso.')],
   'Art. 18: aumento ou tarifa nova para pessoa natural → aviso de 45 dias para cartão de crédito e 30 dias para os demais serviços. Além disso, o preço dos serviços prioritários de cartão só pode subir 365 dias depois do último valor divulgado (§ 1º).', C_TAR)

# ================= CARTÃO DE DÉBITO (4) =================
QT('Cartão de débito', V_TAR,
   'Conforme a Resolução CMN nº 3.919/2010, é vedada a cobrança de tarifa da pessoa natural titular de conta de depósitos à vista pelo fornecimento',
   [('de cartão com função débito e de sua segunda via, salvo, quanto à segunda via, reposição pedida por perda, roubo, furto, danificação ou outro motivo não imputável à instituição.', 'Certa: art. 2º, I, "a" e "b".'),
    ('apenas do primeiro cartão de débito; a segunda via é sempre cobrada.', 'A segunda via também é gratuita, salvo os casos de perda, roubo, furto ou danificação.'),
    ('de cartão com função débito somente para correntistas com renda de até dois salários mínimos.', 'A gratuidade vale para toda pessoa natural, sem limite de renda.'),
    ('de cartão de crédito básico, inclusive a anuidade.', 'O cartão de crédito básico admite tarifa de anuidade (Tabela I).'),
    ('de qualquer segunda via de cartão, inclusive quando o cliente perde o cartão.', 'Na perda, roubo ou furto, a segunda via do débito pode ser cobrada.')],
   'Serviços essenciais da conta à vista (art. 2º, I): o cartão de débito é gratuito; a segunda via também, EXCETO quando o pedido decorre de perda, roubo, furto, danificação ou outro motivo que não seja culpa do banco. Pegadinha: é justamente na perda que a segunda via pode ser cobrada.', C_TAR)
QT('Cartão de débito', V_TAR,
   'Um correntista pediu a segunda via de um cartão múltiplo, com funções crédito e débito. Segundo a Resolução CMN nº 3.919/2010, nesse caso',
   [('não é admitida a cobrança de mais de uma tarifa pelo fornecimento do cartão, aplicando-se a de menor valor.', 'Certa: art. 14.'),
    ('cobram-se duas tarifas, uma para cada função do cartão.', 'Só se cobra uma tarifa, a de menor valor.'),
    ('cobra-se apenas a tarifa de maior valor entre as duas funções.', 'Aplica-se a de MENOR valor.'),
    ('a segunda via é sempre gratuita, por se tratar de cartão com função débito.', 'Pode haver uma tarifa, a de menor valor.'),
    ('a instituição pode cobrar a tarifa de anuidade diferenciada em dobro.', 'Não há essa previsão.')],
   'Art. 14: segunda via de cartão de crédito com outras funções (débito, poupança) → uma tarifa só, a de MENOR valor.', C_TAR)
QT('Cartão de débito', V_TAR,
   'Uma loja anunciou preços diferentes para o mesmo produto conforme o pagamento: menor em dinheiro e no débito, maior no crédito. À luz da Lei nº 13.455/2017, essa prática é',
   [('permitida, e o desconto oferecido em função do instrumento de pagamento deve ser informado em local e formato visíveis ao consumidor.', 'Certa: art. 1º da Lei 13.455 e art. 5º-A da Lei 10.962/2004.'),
    ('proibida, pois o preço deve ser o mesmo para qualquer meio de pagamento.', 'A lei autoriza expressamente a diferenciação (art. 1º).'),
    ('permitida apenas se o contrato com a credenciadora do cartão autorizar.', 'Cláusula que proíba ou restrinja a diferenciação é NULA (parágrafo único).'),
    ('permitida somente para compras acima de um valor mínimo fixado pelo Banco Central.', 'Não há valor mínimo.'),
    ('proibida no débito e permitida apenas no crédito parcelado.', 'Vale para o prazo e para o instrumento de pagamento, inclusive débito.')],
   'Lei 13.455/2017, art. 1º: fica autorizada a diferenciação de preços em função do PRAZO ou do INSTRUMENTO de pagamento. Parágrafo único: cláusula de arranjo de pagamento que proíba isso é nula. O desconto precisa ser informado de forma visível (Lei 10.962, art. 5º-A).',
   'Diferenciar preço por meio de pagamento (dinheiro, débito, crédito, prazo) é permitido; cláusula que proíba é nula; o desconto deve estar visível ao consumidor.')
QT('Cartão de débito', V_TAR,
   'Comparando o cartão de débito e o cartão de crédito, é correto afirmar, de acordo com a regulamentação do Banco Central:',
   [('O cartão de débito movimenta recursos já existentes na conta de depósitos do titular, enquanto o de crédito usa uma conta de pagamento pós-paga, que independe de aporte prévio de recursos.', 'Certa: Res. BCB 96/2021, art. 3º, II (conta pós-paga), e Res. 3.919, art. 2º, I (débito ligado à conta à vista).'),
    ('O cartão de débito é uma conta de pagamento pós-paga, e o de crédito, uma conta pré-paga.', 'Inverteu: o crédito é que é pós-pago.'),
    ('Ambos exigem aporte prévio de recursos antes de cada compra.', 'O crédito independe de aporte prévio (conta pós-paga).'),
    ('O cartão de débito admite crédito rotativo no vencimento da fatura.', 'Rotativo é do cartão de crédito (Res. 4.549).'),
    ('O fornecimento do cartão de débito a pessoa natural correntista pode ser cobrado como serviço prioritário.', 'É serviço essencial gratuito (art. 2º, I, "a").')],
   'Débito: o dinheiro sai na hora da conta de depósitos à vista do titular; o cartão é serviço essencial, gratuito. Crédito: conta de pagamento PÓS-paga, "destinada a transações que independem do aporte prévio de recursos" (Res. BCB 96, art. 3º, II), com fatura, rotativo e parcelamento.', C_TAR)

# ============================ monta (letras equilibradas) ============================
def escolher(q, L):
    k = 'ABCDE'.index(L)
    ab = [x for x in q['pool'] if x[0] < q['certa']]; ac = [x for x in q['pool'] if x[0] > q['certa']]
    if len(ab) != k: return None  # 4 erradas fixas: a posição da certa sai da ordem crescente
    return sorted(ab + [(q['certa'], 'Certa.')] + ac, key=lambda x: x[0])

assert len(QS) == 25, len(QS)
alvo = Counter({L: 5 for L in 'ABCDE'})
usado = Counter()
for q in sorted(QS, key=lambda q: 0 if q.get('num') else 1):  # numéricas primeiro (letra fixa)
    opcoes = [L for L in 'ABCDE' if q.get('texto') or escolher(q, L)]
    L = max(opcoes, key=lambda L: (alvo[L] - usado[L], rng.random()))
    usado[L] += 1; q['_L'] = L
rng.shuffle(QS)  # misturado: na prova os assuntos não vêm em bloco
for _ in range(2000):
    g = [q['_L'] for q in QS]
    if max(len(list(x)) for _, x in itertools.groupby(g)) <= 2: break
    rng.shuffle(QS)
for q in QS:
    L = q.pop('_L')
    if q.get('num'):
        vals = escolher(q, L)
        q.update({'alternativas': {X: brl(v) + '.' for X, (v, _) in zip('ABCDE', vals)}, 'gabarito': L,
                  'comentarios': {X: (c if c != 'Certa.' else 'Certa: ' + q['resolucao']) for X, (_, c) in zip('ABCDE', vals)}})
        for k in ('num', 'certa', 'pool'): del q[k]
    else:
        certa, erradas = q['alts'][0], q['alts'][1:]; rng.shuffle(erradas)
        pos = 'ABCDE'.index(L); seq = erradas[:pos] + [certa] + erradas[pos:]
        q.update({'alternativas': {X: a[0] for X, a in zip('ABCDE', seq)}, 'gabarito': L,
                  'comentarios': {X: a[1] for X, a in zip('ABCDE', seq)}})
        del q['alts'], q['texto']
    q['materia'] = BANC; q['habilidade'] = 'aplicar regra'
g = [q['gabarito'] for q in QS]
assert max(len(list(x)) for _, x in itertools.groupby(g)) <= 2, g
for q in QS:
    assert q['comentarios'][q['gabarito']].startswith('Certa'), q['enunciado'][:50]
    assert len(set(q['alternativas'].values())) == 5, q['enunciado'][:50]
print(len(QS), Counter(g), ''.join(g), Counter(q['topico'].split(':')[0] for q in QS))

ARQ = 'banestes-mix-copom-cdc-cartoes.json'
with open(CONTEUDO + ARQ, 'w') as f:
    f.write(json.dumps({'tema': TEMA, 'banca': 'FCC', 'materia': BANC, 'questoes': QS, 'fontes': FONTES},
                       ensure_ascii=False, indent=1) + '\n')
cx = json.load(open(CONTEUDO + 'caixa.json'))
iid = 'banestes-mix-copom-cdc-cartoes-v1'
if iid not in {i['id'] for i in cx['itens']}:
    cx['itens'].append({'id': iid, 'tipo': 'simulado', 'titulo': TEMA,
        'descricao': '25 questões FCC (Bancários, peso 2): Copom (6), Crédito Direto ao Consumidor (7), cartão de crédito (8) e cartão de débito (4), cada uma com resolução passo a passo, o porquê de cada alternativa e a norma conferida.',
        'arquivo': ARQ, 'data': HOJE})
with open(CONTEUDO + 'caixa.json', 'w') as f:
    f.write(json.dumps(cx, ensure_ascii=False, indent=2))
