import json, sys
N = []
def nota(lugar, texto): N.append({'lugar': lugar, 'texto': texto.strip()})
B18 = 'Banestes 2018 (FGV)'
B23 = 'Banestes 2023 (FGV)'

nota(['Atendimento'], f'''
## Serviço tem 4 características (cai sempre)

| Característica | O que quer dizer | Consequência no banco |
|---|---|---|
| **Intangibilidade** (imaterialidade) | não se vê nem se toca | o cliente julga a qualidade pelo que é tangível: agência, pessoas, equipamentos |
| **Inseparabilidade** | é produzido e consumido ao mesmo tempo, com quem presta e muitas vezes com o cliente presente | o atendente **faz parte** do serviço |
| **Variabilidade** | depende de quem presta, onde e quando | não é padronizado |
| **Perecibilidade** | não pode ser estocado | se não acontece na hora certa, perde a finalidade |

**Como a banca cobrou:**
- {B18}, q. 77, gabarito E: a alternativa errada chamava de "imaterialidade" o que é **inseparabilidade** (produzido e consumido ao mesmo tempo, com o cliente participando).
- {B18}, q. 80, gabarito B: por ser intangível, **o serviço não pode ser experimentado antes da compra**. Erradas: "o cliente não julga os aspectos físicos", "pode ser armazenado", "é uniforme".

> **PEGADINHA** Trocar uma característica pela definição de outra é o erro mais cobrado.
''')

nota(['Atendimento', 'Qualidade e excelência'], f'''
## Excelência no atendimento, pelo Guia Banestes

- **Visão do Banestes (3.2):** ser o melhor banco de varejo do ES, reconhecido por solidez, segurança, capilaridade, **excelência de atendimento** e profissionalismo.
- **Atender (6.1.2):** com **dignidade, cortesia, eficiência e respeito**, com informações **claras, precisas, transparentes e em linguagem simples**.
- **Responder sempre (6.1.3):** mesmo que a resposta seja negativa, de maneira **adequada e tempestiva**.
- **Ouvir o cliente (6.1.5):** levar as opiniões às áreas certas para melhorar produtos e serviços.
- **Excelência como princípio (4.24):** elevar a qualidade dos produtos e serviços de forma contínua.

**Como a banca cobrou:** {B23}, q. 57, gabarito C. A boa prática que vale "tanto no passado quanto hoje" é **ter um projeto bem estruturado de atendimento**. Concentrar a atenção em indecisos ou só nos de maior potencial **não** foi aceito.
''')

nota(['Atendimento', 'Satisfação do cliente'], f'''
## Satisfação e valor: as duas definições que a banca usa

**Satisfação = percebido × esperado.** {B18}, q. 74, gabarito E: satisfação é **a relação entre o que o cliente percebeu do serviço e o que ele esperava**.
- Erradas: "julgamento do colaborador", "criar expectativa alta", "encantamento".

**Valor = benefícios > custos.** {B18}, q. 75, gabarito D: o serviço tem valor quando **o somatório de benefícios é maior que os custos financeiros e emocionais**.
- Errada: "benefícios percebidos como satisfatórios", porque não compara com os custos.

**Valor gera vantagem.** {B23}, q. 69, gabarito A: quando a empresa direciona a estratégia para criar valor, conquista **vantagem competitiva**.

> **PEGADINHA** Satisfação compara com a EXPECTATIVA; valor compara com os CUSTOS (financeiros e emocionais).
''')

nota(['Atendimento', 'Comunicação interpessoal'], f'''
## Comunicar com clareza (regra, não só técnica)

**Res. CMN 4.949/2021, art. 4º:**
- III: informar de forma **clara e precisa** o necessário à **livre escolha**: direitos e deveres, custos, penalidades e **riscos**.
- IV: **redação clara e objetiva** em contratos, recibos, extratos e comprovantes, permitindo identificar prazos, valores, encargos e multas.

**Guia Banestes (6.1.2):** informações claras, precisas, transparentes e **em linguagem simples**. **Tolerância (4.6):** ser paciente frente a críticas de clientes e do público.

**Como a banca cobrou:** {B23}, q. 59, gabarito E. As normas de conduta no trato com pares, sociedade e clientes, registradas em códigos, foram chamadas de **etiqueta empresarial**.
''')

nota(['Atendimento', 'Canais e transformação digital'], '''
## Digital não substitui o presencial

**Res. CMN 4.949/2021, art. 5º:** é **vedado** impedir, recusar, dificultar ou restringir o **atendimento presencial**, inclusive no **guichê de caixa**, **mesmo quando houver atendimento em outros canais**. Exceções (§ 1º), entre outras: arrecadação e cobrança de terceiros sem convênio que preveja o recebimento no guichê, boleto fora do padrão e **pagamento com cheque**.

**Guia Banestes (6.1.4):** direcionar o cliente ao canal mais adequado, sendo **vedado bloquear ou dificultar** o acesso aos setores de atendimento.

**Res. 4.949, art. 4º, VII:** sem barreiras nem procedimentos desarrazoados para atender demandas, **cancelar contratos** e **transferir o relacionamento** para outra instituição.

> **PEGADINHA** "O banco pode exigir que o cliente use o app se o serviço estiver disponível nele": ERRADO.
''')

nota(['Atendimento', 'Presencial e digital'], '''
## SAC: o decreto novo (Decreto 13.135/2026, que revogou o 11.034/2022)

**Quem está sujeito (art. 1º, parágrafo único):** fornecedores regulados pelo Executivo federal que atendam aos critérios do órgão regulador, e quem oferece **por plataforma digital serviços financeiros, de pagamento ou de crédito regulados pelo Banco Central**.

- **Canal eletrônico 24 h, 7 dias** (art. 12); atendimento **humano** no eletrônico e no telefone **das 8h às 20h, todos os dias** (arts. 12, § 1º, e 14, § 1º).
- **Espera:** até **20 segundos** em pelo menos 80% das demandas e até **300 segundos** nas demais (art. 15, I).
- **Caiu a ligação** com o atendente? Retorno em até **300 segundos** (art. 14, § 3º).
- **Resposta:** até **7 dias corridos** do registro (art. 21). Cobrança indevida ou serviço não pedido: **suspender na hora** e concluir em até **48 horas** (§ 3º).
- **Cancelamento:** em todos os níveis do atendimento, com **efeito imediato** (art. 20).
- **Protocolo** para acompanhar a demanda (art. 18).
- **Gravações guardadas por 90 dias** (art. 19); **histórico por 6 meses** após a resolução (art. 18, § 4º).

> **PEGADINHA** Prova antiga usa o decreto de 2022 (2 anos de histórico, atendente humano por 8 h por dia). O vigente é o 13.135/2026.
''')

nota(['Comportamento do consumidor', 'Perfil e necessidades'], f'''
## Conhecer o perfil é obrigação

**Res. CMN 4.949/2021:**
- **Art. 3º, II:** tratamento **justo e equitativo**, considerando os **perfis** de relacionamento e as **vulnerabilidades** dos clientes.
- **Art. 7º, § 1º:** para conceber e ofertar produtos, a instituição define o **perfil dos clientes do público-alvo** de cada produto, considerando suas características e complexidade.

**Como a banca cobrou:**
- {B18}, q. 71, gabarito A: ao apresentar um produto, o técnico deve **focar na necessidade do cliente**.
- {B23}, q. 63, gabarito D: para ampliar resultados na carteira, o gestor **segmenta a base de clientes** por características comuns (econômicas, sociais etc.).
''')

nota(['Comportamento do consumidor', 'Adequação de produtos ao perfil'], '''
## Adequação (suitability) na regra do BCB

**Res. CMN 4.949/2021:**
- **Art. 4º, I:** assegurar a **adequação dos produtos e serviços ofertados ou recomendados às necessidades, aos interesses e aos objetivos** dos clientes.
- **Art. 8º:** **equilibrar as metas e os incentivos** dos funcionários com as diretrizes da política de relacionamento, e tratar os desvios.

**CDC (Lei 8.078/1990, art. 39):** é prática abusiva:
- I: **venda casada** (condicionar um produto a outro);
- IV: **prevalecer-se da fraqueza ou ignorância** do consumidor, pela idade, saúde, conhecimento ou condição social, para vender.

**Guia Banestes (6.1.2.1):** é vedado **induzir a erro**, **garantir resultado futuro** ou sugerir **isenção de risco**. Caiu na Banestes 2023 (FGV), q. 51, gabarito E: as três afirmativas sobre o relacionamento com o cliente no Guia (esta entre elas) estavam corretas.

> **PEGADINHA** Meta comercial não justifica oferecer produto inadequado: a norma manda equilibrar metas com a política de relacionamento.
''')

nota(['Vendas', 'Técnicas de vendas'], f'''
## O que a banca considera técnica de venda

- **Conhecer o produto** dá **segurança e habilidade para responder objeções** ({B18}, q. 79, gabarito C).
- **Focar na necessidade do cliente** ao apresentar o produto ({B18}, q. 71, gabarito A).
- **O processo não acaba no fechamento:** as etapas posteriores visam **reter e fidelizar** ({B23}, q. 64, gabarito A).
- **Promoção** é o "P" do mix de marketing que oferece **incentivos e vantagens** para aumentar as vendas ({B18}, q. 76, gabarito A; {B23}, q. 65, gabarito A).
- **Metas** são **valores a atingir em um espaço de tempo definido** ({B23}, q. 67, gabarito D).
- **Motivação da equipe:** estimular **competições sadias**; potencializar conflitos internos NÃO ({B23}, q. 68, gabarito B).

**Limite legal:** venda casada é prática abusiva (CDC, art. 39, I).
''')

nota(['Vendas', 'Prospecção'], f'''
## Prospectar, manter e reativar

**Como a banca cobrou:** {B23}, q. 56, gabarito C. Além de prospectar novos clientes e manter os ativos, a empresa tenta **reativar clientes perdidos**. A ação que sustenta isso é **manter atualizados os cadastros de clientes**.

**Segmentar antes de abordar:** {B23}, q. 63, gabarito D. Dividir a base por características comuns (econômicas, sociais etc.) para definir a estratégia de cada grupo.

**Limite legal (Res. CMN 4.949/2021, art. 4º, VI):** só enviar ou habilitar **cartão ou outro instrumento de pagamento** com **solicitação ou autorização expressa** do cliente. O CDC também proíbe enviar produto ou serviço não solicitado (art. 39, III).
''')

nota(['Vendas', 'Fidelização e retenção'], f'''
## Fidelizar é etapa da venda

- {B23}, q. 64, gabarito A: as técnicas de vendas incluem etapas **posteriores ao fechamento**, que visam **reter e fidelizar** os clientes.
- {B23}, q. 58, gabarito E: bancos de dados com o histórico de contatos e transações viram informação para um planejamento comercial **voltado a cada cliente**, base do **marketing de relacionamento**.
- {B23}, q. 66, gabarito E: a **reclamação**, usada corretamente, é **oportunidade de melhoria** e de manter o cliente.

**Guia Banestes (6.1.8):** evitar transferir contas de clientes quando gerentes mudam de agência, para não quebrar o relacionamento.
''')

nota(['Vendas', 'Pós-venda'], '''
## Depois da venda: direitos do cliente

- **Arrependimento (CDC, art. 49):** contratação **fora do estabelecimento** (telefone, internet, em casa) pode ser desfeita em **7 dias** da assinatura ou do recebimento, com devolução imediata e corrigida do que foi pago.
- **Sair e levar o relacionamento (Res. CMN 4.949/2021, art. 4º, VII):** sem barreiras para **cancelar contratos** e para **transferir o relacionamento** a outra instituição.
- **Cancelamento pelo SAC (Decreto 13.135/2026, art. 20):** com **efeito imediato**.
- **Oferta e publicidade obrigam (CDC, art. 30):** o que foi anunciado com precisão integra o contrato.

> **PEGADINHA** Os 7 dias valem para contratação FORA do estabelecimento. Na agência não há esse prazo legal.
''')

nota(['Negociação', 'Conceitos e etapas'], '''
## Negociação por princípios (Harvard)

Fisher, Ury e Patton (*Getting to Yes*), segundo o Program on Negotiation da Harvard Law School:
- **Interesses, não posições:** a negociação integrativa olha os **interesses por trás** das posições fixas.
- **Critérios objetivos:** resolver as diferenças com **padrões objetivos**, tratando cada ponto como uma **busca conjunta** desses critérios.

**BATNA**: *Best Alternative to a Negotiated Agreement*, a **melhor alternativa a um acordo negociado**, ou seja, o que você fará se não houver acordo.
''')

nota(['Negociação', 'Estratégias e técnicas'], '''
## Na prática do atendimento

- **Comece pelos interesses:** pergunte o que o cliente precisa resolver (por exemplo, parcela que caiba no orçamento) antes de discutir a posição ("quero isenção de juros").
- **Use critério objetivo:** tabela de tarifas, regra do produto, simulação no sistema. Assim a conversa sai do "eu quero × você não pode".
- **Tenha alternativas:** saber o que oferecer se a primeira proposta não servir, como outro prazo ou outro produto adequado ao perfil.

**Limite das normas:** não garantir resultado nem omitir risco (Guia Banestes, 6.1.2.1); só decidir em nome do cliente com **autorização formal** dele (6.1.10).

> As três ideias vêm do método de negociação por princípios (Program on Negotiation, Harvard). Os exemplos são ilustrativos.
''')

nota(['Relacionamento com o cliente', 'CRM'], f'''
## CRM: dados do cliente a serviço do relacionamento

**Como a banca cobrou:** {B23}, q. 58, gabarito E. Bancos de dados com **registros de contatos, assuntos tratados e histórico de transações** viram informação para um planejamento comercial **voltado a cada cliente**, o **marketing de relacionamento**.

**Os limites da regra:**
- **Res. CMN 4.949/2021, art. 7º, VII:** coleta, tratamento e manutenção de dados dos clientes seguem a política de relacionamento.
- **LGPD (Lei 13.709/2018, art. 6º):** os dados são usados para **finalidade** informada, de forma **adequada** e **necessária**.
- **Guia Banestes (4.13):** não consultar cadastro e contas **sem necessidade do serviço**; garantir a privacidade **mesmo depois** que a pessoa deixa de ser cliente (4.13.2).
''')

nota(['Relacionamento com o cliente', 'Marketing de relacionamento'], f'''
## Marketing no banco: o que a FGV cobrou

- **Mix de marketing (4 Ps):** produto, preço, praça, **promoção**. A **promoção** é a oferta de incentivos e vantagens para aumentar as vendas ({B18}, q. 76; {B23}, q. 65; gabarito A nas duas).
- **Variável incontrolável:** a **situação social, econômica e cultural do país** ({B18}, q. 78, gabarito E). Mix de marketing, localização das filiais e site são controláveis.
- **Análise ambiental:** estudar a concorrência e as influências externas (oportunidades e ameaças) para conhecer os pontos fortes e fracos ({B23}, q. 70, gabarito D).
- **Produto** = bem + serviço; serviços também são produtos, e o que o banco vende é um **produto financeiro** ({B23}, q. 60, gabarito D).
- **Marketing de relacionamento:** usar o histórico de cada cliente para planejar a abordagem ({B23}, q. 58, gabarito E).
''')

nota(['Relacionamento com o cliente', 'Experiência do cliente'], f'''
## Momentos da verdade

São **todos os contatos** entre o cliente e a empresa: atendimento, ações comerciais, dúvidas, reclamações.

**Como a banca cobrou:**
- {B23}, q. 61, gabarito B: nesses momentos, os clientes **julgam a qualidade** dos produtos e serviços.
- {B18}, q. 72, gabarito C: são preciosos porque **podem favorecer uma venda, se forem de boa qualidade**. Erradas: "só os primeiros momentos contam", "só o atendente constrói", "podem ser uniformizados".

**Ligação com o Guia Banestes:** "Em cada gesto, em cada atitude e em cada silêncio desenhamos a imagem do Sistema Financeiro Banestes" (Apresentação).
''')

nota(['Conflitos e reclamações'], f'''
## Ouvidoria (Res. CMN 4.860/2020)

- **Finalidade (art. 3º):** atender **em última instância** o que não foi resolvido no **atendimento primário** (agência, correspondente, **SAC**) e **mediar conflitos**.
- **Prazo (art. 6º, § 2º):** resposta em até **10 dias úteis**, prorrogável **uma vez**, por igual período, de forma justificada, limitado a **10% das demandas do mês**.
- **Independência (art. 4º, parágrafo único):** não pode estar vinculada a negociação de produtos, riscos, auditoria interna ou compliance.
- **Compartilhamento (art. 5º, I):** conglomerado com pelo menos duas instituições pode ter **ouvidoria única**.
- **Acesso gratuito**, inclusive por telefone (art. 7º, III).

**Reclamação é oportunidade:** {B23}, q. 66, gabarito E. Usadas corretamente, as reclamações são **oportunidade de melhoria dos processos comerciais**.

> **PEGADINHA** Primeiro o SAC ou a agência; a ouvidoria é a ÚLTIMA instância. Prazo: 10 dias ÚTEIS (o SAC tem 7 dias corridos).
''')

nota(['Ética e educação financeira no atendimento'], '''
## Ética na oferta

- **Guia Banestes (6.1.2.1):** é vedado **induzir o cliente a erro**, **assegurar ou sugerir garantia de resultados futuros** ou **isenção de risco**.
- **CDC (Lei 8.078/1990):** **informação adequada e clara**, inclusive sobre riscos (art. 6º, III); oferta precisa **vincula** o fornecedor (art. 30); **publicidade enganosa** é a que induz a erro, inclusive **por omissão** de dado essencial (art. 37, §§ 1º e 3º).
- **Res. CMN 4.949/2021, art. 4º, III:** informar custos, penalidades e **riscos** para a livre escolha.

## Educação financeira
**Decreto 10.393/2020, art. 1º:** institui a nova **ENEF** (Estratégia Nacional de Educação Financeira), para promover a educação **financeira, securitária, previdenciária e fiscal**, e o **FBEF** (Fórum Brasileiro de Educação Financeira).

**No Guia (4.26):** o próprio profissional deve respeitar sua capacidade de endividamento.

> **PEGADINHA** "Esta aplicação não tem risco" ou "o retorno é garantido" na fala do atendente é infração ao Guia, mesmo que o produto seja conservador.
''')

pacote = {
  'materia': 'Vendas, Negociação e Atendimento',
  'notas': N,
  'fontes': [
    'Res. CMN 4.949/2021, arts. 2º a 9º; Res. CMN 4.860/2020, arts. 3º a 7º — bcb.gov.br (busca de normas, redação vigente)',
    'Lei 8.078/1990 (CDC), arts. 6º, 30, 31, 37, 39 e 49; Decreto 13.135/2026 (SAC), arts. 1º, 12, 14, 15, 18 a 21 e 24; Decreto 10.393/2020, art. 1º; Lei 13.709/2018, art. 6º — planalto.gov.br',
    'Guia de Conduta Ética do Sistema Financeiro Banestes (OCR do PDF oficial): Apresentação e itens 3.2, 4.6, 4.13, 4.24, 4.26, 6.1.2 a 6.1.10',
    'Program on Negotiation, Harvard Law School (pon.harvard.edu): artigos sobre negociação por princípios e BATNA',
    'Gabaritos oficiais das provas Banestes 2018 (FGV, q. 71, 72, 74 a 80) e Banestes 2023 (FGV, q. 51, 56 a 61, 63 a 70). A banca desta prova é a FCC, mas os conceitos são os mesmos.',
    'Ficou de fora por não ter sido conferido em fonte primária: suitability da CVM (Res. CVM 30), definições de cidadania financeira do BCB (página não carregou) e técnicas de venda de manual (SPIN, AIDA)'
  ]
}
json.dump(pacote, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
print(len(N), 'notas')
