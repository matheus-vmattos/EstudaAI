from caminhos import CONTEUDO
import json
R = CONTEUDO + ''

def L(lugar, frente, verso=''):
    return {'lugar': lugar, 'frente': frente, 'verso': verso}

G = ['Guia de Conduta Ética do Banestes']
etica = [
    # Guia de Conduta Ética do Sistema Financeiro Banestes (versão publicada no site)
    L(G, 'A quem se aplica o Guia de Conduta Ética do Sistema Financeiro Banestes (SFB)?', 'Administradores, membros dos Conselhos e Comitês, empregados, **estagiários** e **prestadores de serviço** do SFB, que aderem formalmente ao guia (Termo de Adesão).'),
    L(G, 'Quais empresas formam o Sistema Financeiro Banestes (SFB), segundo o Guia?', 'Banestes S.A., Banestes DTVM, Banestes Seguros S.A. e Banestes Administradora e Corretora de Seguros, Previdência e Capitalização.'),
    L(G, 'Missão do Banestes S.A.', 'Gerar valor aos acionistas e contribuir para o **desenvolvimento sustentável do Espírito Santo**, por meio de soluções financeiras que garantam a satisfação dos clientes e usuários.'),
    L(G, 'Visão do Banestes S.A.', 'Ser o **melhor banco de varejo do Espírito Santo**, reconhecido por solidez, segurança, capilaridade, excelência de atendimento e profissionalismo.'),
    L(G, 'Princípios e valores do Banestes S.A. (6)', 'Foco no cliente · Inovação · Comprometimento · Rentabilidade · Ética · Respeito e valorização dos colaboradores.'),
    L(G, 'No Guia, o princípio da {{c1::probidade}} é agir com integridade de caráter, retidão e honradez, descartando toda vantagem para si ou para terceiros.'),
    L(G, 'No Guia, ser {{c1::idôneo}} é ter competência técnica, legal e moral, condição essencial para exercer o cargo.'),
    L(G, 'No Guia, {{c1::temperança}} é desempenhar as atribuições com moderação e sobriedade, usando as prerrogativas do cargo só para cumprir os deveres.'),
    L(G, 'Sigilo no Guia: o profissional pode consultar o cadastro e as contas de um correntista por curiosidade?', '**Não.** Deve abster-se de consultar cadastro, contas e aplicações de colaboradores e correntistas sem necessidade do serviço. A privacidade do consumidor vale **mesmo depois que ele deixa de ser cliente**.'),
    L(G, 'Segundo o Guia, quanto mais alto o cargo…', '…**maior a responsabilidade** em observar, divulgar e propagar as diretrizes do Guia.'),
    L(G, 'O Guia permite assumir uma função para a qual o profissional não se sente preparado?', 'Não (princípio da **aptidão**): ninguém deve aceitar função para a qual não tenha aptidão, nem se sinta preparado e habilitado.'),
    L(G, 'Assédio moral, no Guia', 'Exposição do profissional a situações **humilhantes e constrangedoras, repetitivas e prolongadas**, durante a jornada e no exercício das funções.'),
    L(G, 'Conflito de interesse, no Guia', 'Qualquer situação em que a capacidade de **julgamento e decisão** do profissional possa ser afetada, quebrando a imparcialidade e favorecendo interesses pessoais, de terceiros ou políticos em detrimento do SFB.'),
    L(G, 'O empregado pode pedir dinheiro emprestado a um cliente ou fornecedor?', '**Não.** O Guia veda usar a condição de empregado para obter empréstimo junto a cliente, fornecedor ou prestador de serviços.'),
    L(G, 'Nepotismo no Guia: até que grau de parentesco é vedado manter sob a sua subordinação?', 'Cônjuge, companheiro ou parente, consanguíneo ou afim, em linha reta ou colateral, **até o terceiro grau, inclusive**.'),
    L(G, 'Atendimento, no Guia: o que é vedado dizer ao cliente sobre um investimento?', 'É vedado induzir o cliente a erro, **assegurar ou sugerir garantia de resultados futuros ou isenção de risco**.'),
    L(G, 'Regime de presentes: qual o limite para presente por amizade em datas comemorativas?', '**R$ 100,00**, somando no mesmo **ano civil** todos os itens enviados pela mesma pessoa física ou jurídica. Acima disso: informar por escrito e entregar ao Conselho de Conduta Ética, que destina a instituição filantrópica.'),
    L(G, 'Que brindes ficam fora da proibição de presentes?', 'Itens promocionais de uso cotidiano (**caneta, agenda, calendário**) e refeições ou eventos com objetivo estritamente comercial, desde que não sejam frequentes.'),
    L(G, 'Composição do Conselho de Conduta Ética do SFB', '**3 titulares e 3 suplentes indicados pela Diretoria + 3 titulares e 3 suplentes eleitos pelos empregados.** Mandato dos eleitos: 2 anos, uma reeleição.'),
    L(G, 'Canais para falar com o Conselho de Conduta Ética', 'E-mail **etica@banestes.com.br**, carta a um membro, "Fale com o Conselho" na intranet (**anônimo**), canal de denúncias externas no site (**anônimo**) e reunião presencial.'),
    L(G, 'O Guia protege quem denuncia?', 'Sim: é garantido o **relato anônimo** e a **proteção contra retaliação** por parte do denunciado.'),
    L(G, 'No Conselho de Conduta Ética, quando não há consenso…', '…registram-se as discordâncias em ata e o **Coordenador tem o voto de qualidade**. A aprovação exige maioria da totalidade dos membros.'),
    # Ética, compliance e ESG gerais
    L(['Ética e moral', 'Conceitos e princípios'], 'Ética x moral', '**Moral**: conjunto de normas e costumes de um grupo, que orienta a conduta. **Ética**: a reflexão crítica sobre a moral, que busca fundamentar o que é certo e errado.'),
    L(['Governança corporativa', 'Conceitos e princípios'], 'Princípios de governança corporativa (IBGC)', 'Código do IBGC, 6ª edição (2023): **integridade, transparência, equidade, responsabilização (accountability) e sustentabilidade**. Edições anteriores traziam quatro: transparência, equidade, prestação de contas e responsabilidade corporativa.'),
    L(['Compliance', 'Conceito e objetivos'], 'O que é compliance?', 'Estar em conformidade com **leis, normas externas e regras internas**, prevenindo, detectando e corrigindo desvios. Vem de *to comply* (cumprir).'),
    L(['Compliance', 'Controles internos'], 'Modelo das Três Linhas (IIA, 2020)', '**1ª linha**: gestão do negócio, dona dos riscos. **2ª linha**: gestão de riscos e compliance (apoio e supervisão). **3ª linha**: auditoria interna, avaliação independente.'),
    L(['Prevenção a ilícitos', 'Corrupção'], 'Lei Anticorrupção (Lei 12.846/2013): como a empresa responde?', '**Responsabilidade objetiva** da pessoa jurídica (não precisa provar culpa) por atos lesivos à administração pública. Multa de **0,1% a 20% do faturamento bruto**; prevê **acordo de leniência**.'),
    L(['Prevenção a ilícitos', 'Lavagem de dinheiro'], 'As três fases da lavagem de dinheiro', '**Colocação** (o dinheiro entra no sistema) → **ocultação** ou estratificação (operações para apagar o rastro) → **integração** (volta com aparência lícita).'),
    L(['ESG e sustentabilidade', 'Conceitos e fundamentos'], 'O que significa ESG?', '**E**nvironmental (ambiental), **S**ocial e **G**overnance (governança): critérios para avaliar a sustentabilidade e a responsabilidade de uma organização além do lucro.'),
    L(['ESG e sustentabilidade', 'Agenda 2030 e ODS'], 'Agenda 2030 da ONU: quantos ODS e metas?', '**17** Objetivos de Desenvolvimento Sustentável e **169 metas**, adotados em 2015.'),
]

B = 'Conhecimentos Bancários'
SFN = ['Sistema Financeiro Nacional']
bancarios = [
    L(SFN + ['Órgãos normativos (CMN, CNSP, CNPC)'], 'Quem compõe o Conselho Monetário Nacional (CMN)?', '**Ministro da Fazenda** (presidente), **Ministro do Planejamento e Orçamento** e **Presidente do Banco Central**. É o órgão normativo máximo do SFN.'),
    L(SFN + ['Órgãos normativos (CMN, CNSP, CNPC)'], 'CNSP e CNPC: o que cada um normatiza?', '**CNSP**: seguros privados, previdência complementar **aberta** e capitalização (supervisor: **Susep**). **CNPC**: previdência complementar **fechada**, os fundos de pensão (supervisor: **Previc**).'),
    L(SFN + ['Supervisores (Bacen, CVM, Susep, Previc)'], 'Bacen x CVM: quem supervisiona o quê?', '**Bacen**: instituições financeiras e de pagamento, e executa a política monetária. **CVM**: mercado de valores mobiliários (ações, debêntures, fundos), protegendo o investidor.'),
    L(['Mercado financeiro e de capitais', 'Política monetária e Copom'], 'O que o Copom decide e quantas vezes por ano se reúne?', 'Define a **meta da taxa Selic**, em **8 reuniões ordinárias por ano** (cerca de 45 em 45 dias). É formado pela diretoria colegiada do Banco Central.'),
    L(['Mercado financeiro e de capitais', 'Juros, inflação e indicadores'], 'Quem fixa a meta de inflação e qual o índice?', 'O **CMN** fixa a meta; o índice é o **IPCA** (IBGE). Desde 2025 a meta é **contínua de 3%**, com tolerância de 1,5 ponto; ela é descumprida se a inflação ficar fora do intervalo por **6 meses seguidos**.'),
    L(['Mercado financeiro e de capitais', 'Política monetária e Copom'], 'Instrumentos clássicos de política monetária', '**Open market** (compra e venda de títulos públicos), **recolhimento compulsório** e **redesconto**. Exemplo: aumentar o compulsório tira dinheiro de circulação, uma política **contracionista**.'),
    L(['Mercado financeiro e de capitais', 'Política monetária e Copom'], 'Subir a Selic esfria ou aquece a economia?', '**Esfria**: crédito mais caro, menos consumo e investimento, menos pressão sobre os preços. É usado para **conter a inflação**.'),
    L(['Instituições financeiras e de pagamento', 'Instituições de pagamento'], 'Instituição de pagamento (Lei 12.865/2013) pode conceder empréstimo?', '**Não**: ela não é instituição financeira. Oferece contas de pagamento, cartões e credenciamento, sob regulação do **Bacen**. Tipos: emissor de moeda eletrônica, emissor de instrumento pós-pago, credenciador.'),
    L(['Inovação nos pagamentos', 'Pix'], 'Pix: chaves possíveis e quantas por conta', 'CPF/CNPJ, e-mail, celular ou chave aleatória. Até **5 chaves por conta** para pessoa física e **20** para pessoa jurídica.'),
    L(['Inovação nos pagamentos', 'Pix'], 'O que é o MED do Pix?', '**Mecanismo Especial de Devolução**: permite bloquear e devolver valores em caso de **fraude** ou falha operacional, a pedido do pagador à sua instituição.'),
    L(['Inovação nos pagamentos', 'Open Finance'], 'Open Finance: o que é e o que exige?', 'Compartilhamento padronizado de **dados e serviços** entre instituições, **sempre com o consentimento do cliente**, que pode revogar a qualquer momento. Regulado pelo Bacen e pelo CMN.'),
    L(['Prevenção à lavagem de dinheiro (PLD/FT)', 'COAF'], 'O que é o COAF e a quem está vinculado?', 'Unidade de inteligência financeira do Brasil: recebe e analisa as comunicações de operações suspeitas. Está **vinculado administrativamente ao Banco Central** (Lei 13.974/2020).'),
    L(['Prevenção à lavagem de dinheiro (PLD/FT)', 'Lavagem de dinheiro e financiamento do terrorismo'], 'Lei de lavagem de dinheiro e a política "Conheça seu cliente"', 'A **Lei 9.613/1998** obriga as instituições a identificar clientes, manter registros e **comunicar ao COAF** operações suspeitas, **sem avisar o cliente**. O "Conheça seu cliente" (KYC) é a base disso.'),
    L(['Prevenção à lavagem de dinheiro (PLD/FT)', 'Lavagem de dinheiro e financiamento do terrorismo'], 'Operação em espécie de R$ 50 mil ou mais (Circular Bacen 3.978/2020)', 'Deve ser **comunicada ao COAF**, independentemente de suspeita. O saque desse valor precisa de **provisionamento** com antecedência.'),
    L(['Seguros, previdência e capitalização', 'Previdência complementar aberta'], 'PGBL x VGBL', '**PGBL**: as contribuições podem ser deduzidas do IR até **12% da renda bruta** (declaração completa); o IR do resgate incide sobre o **total**. **VGBL**: não deduz; o IR incide só sobre os **rendimentos**.'),
    L(['Seguros, previdência e capitalização', 'Previdência complementar aberta'], 'Tabela regressiva de IR na previdência', 'Começa em **35%** (até 2 anos) e cai 5 pontos a cada 2 anos, até **10% após 10 anos**. É boa para prazo longo; a progressiva segue a tabela do IR.'),
    L(['Seguros, previdência e capitalização', 'Noções de seguros'], 'Prêmio, indenização e franquia', '**Prêmio**: o que o segurado paga. **Indenização**: o que a seguradora paga no sinistro. **Franquia**: a parte do prejuízo que fica com o segurado.'),
    L(['Seguros, previdência e capitalização', 'Títulos de capitalização'], 'Título de capitalização é investimento?', 'Não deve ser tratado como investimento: parte do pagamento forma a **provisão para resgate**, e o resto paga **sorteios** e despesas. Regulado pelo **CNSP/Susep**.'),
    L(['Seguros, previdência e capitalização', 'Consórcio'], 'Consórcio: quem regula e como se recebe o bem?', 'Regulado pelo **Banco Central** (Lei 11.795/2008). Não tem juros, mas tem **taxa de administração**. A contemplação é por **sorteio ou lance**.'),
    L(['Seguros, previdência e capitalização', 'Bancassurance'], 'O que é bancassurance?', 'Venda de **seguros, previdência e capitalização pela rede do banco**, integrando os serviços bancários e securitários (no SFB, via Banestes Seguros e corretora).'),
    L(['Produtos e serviços bancários', 'Portabilidade'], 'Portabilidade de crédito: o que o cliente paga?', 'Nada: a transferência da dívida para outra instituição é **sem tarifa**. O banco original pode fazer uma **contraproposta** antes de liquidar a operação.'),
    L(['Produtos e serviços bancários', 'Investimentos'], 'Garantia do FGC', 'Até **R$ 250 mil por CPF/CNPJ por instituição** (ou conglomerado), com teto de **R$ 1 milhão a cada 4 anos**. Cobre poupança, CDB, LCI, LCA, entre outros. **Não** cobre fundos, ações nem títulos públicos.'),
    L(['Regulação e consumidor', 'Adequação ao perfil do cliente'], 'O que é suitability (Resolução CVM 30/2021)?', 'O dever de **verificar se o produto é adequado ao perfil do cliente** (objetivos, situação financeira e conhecimento) antes de recomendar.'),
    L(['Resolução CMN 4.966/2021'], 'Resolução CMN 4.966/2021: do que trata e desde quando vale?', 'Critérios contábeis para **instrumentos financeiros**, alinhados à **IFRS 9**. Vigora desde **1º/01/2025**. Troca a perda incorrida pela **perda esperada** de crédito, em 3 estágios.'),
    L(['Resolução CMN 4.966/2021'], 'Pela 4.966, em quais categorias se classificam os ativos financeiros?', '**Custo amortizado**, **valor justo em outros resultados abrangentes** e **valor justo no resultado**, conforme o modelo de negócios e as características do fluxo de caixa.'),
]

I = 'Informática e Comportamentos Digitais'
lgpd = [
    L(['LGPD', 'Fundamentos e princípios'], 'LGPD: número da lei e o que protege', '**Lei 13.709/2018.** Protege os direitos fundamentais de liberdade e privacidade no tratamento de **dados pessoais**, inclusive nos meios digitais, por pessoa natural ou jurídica.'),
    L(['LGPD', 'Dados sensíveis'], 'O que é dado pessoal sensível na LGPD?', 'Origem racial ou étnica, convicção religiosa, opinião política, filiação a sindicato ou organização religiosa, filosófica ou política, dado de **saúde ou vida sexual**, **genético ou biométrico**.'),
    L(['LGPD', 'Agentes de tratamento e encarregado'], 'Controlador, operador e encarregado', '**Controlador**: decide sobre o tratamento. **Operador**: trata em nome do controlador. **Encarregado (DPO)**: canal entre controlador, titulares e ANPD.'),
    L(['LGPD', 'Bases legais'], 'Consentimento é a única base legal da LGPD?', '**Não.** São 10 hipóteses (art. 7º), entre elas: cumprimento de obrigação legal, execução de contrato, exercício de direitos, **proteção do crédito**, legítimo interesse e consentimento.'),
    L(['LGPD', 'Direitos dos titulares'], 'Direitos do titular (exemplos do art. 18)', 'Confirmação e **acesso**, **correção**, anonimização, bloqueio ou eliminação, **portabilidade**, informação sobre compartilhamento, revogação do consentimento.'),
    L(['LGPD', 'Segurança, responsabilidade e sanções'], 'Multa máxima da LGPD', '**2% do faturamento** no Brasil no último exercício, limitada a **R$ 50 milhões por infração**. Quem aplica é a **ANPD**.'),
    L(['LGPD', 'LGPD no setor bancário'], 'Decisão automatizada (ex.: análise de crédito por algoritmo): o que a LGPD garante?', 'O direito de **solicitar a revisão** de decisões tomadas só com base em tratamento automatizado que afetem os interesses do titular, e de receber informações sobre os critérios usados (art. 20).'),
    L(['LGPD', 'Fundamentos e princípios'], 'Princípios da LGPD (art. 6º)', 'Finalidade, adequação, **necessidade**, livre acesso, qualidade dos dados, transparência, segurança, prevenção, não discriminação e **responsabilização e prestação de contas**.'),
]

pacotes = [
    ('banestes-etica-cartoes.json', 'Ética, Compliance e ESG', etica, 'banestes-etica-cartoes-v1', 'Flashcards: Guia de Conduta do Banestes e Ética/Compliance/ESG', 'Cartões do Guia de Conduta Ética do Sistema Financeiro Banestes (lido do PDF publicado no site do banco) e de ética, governança, compliance, anticorrupção e ESG.'),
    ('banestes-bancarios-cartoes.json', 'Conhecimentos Bancários', bancarios, 'banestes-bancarios-cartoes-v1', 'Flashcards: Conhecimentos Bancários (25% da nota)', 'SFN, Copom e meta de inflação, Pix, Open Finance, PLD/COAF, previdência, seguros, consórcio, FGC, portabilidade, suitability e Resolução CMN 4.966/2021.'),
    ('banestes-lgpd-cartoes.json', 'Informática e Comportamentos Digitais', lgpd, 'banestes-lgpd-cartoes-v1', 'Flashcards: LGPD', 'Conceitos, dados sensíveis, agentes, bases legais, direitos do titular, sanções e decisões automatizadas no banco.'),
]
cx = json.load(open(R + 'caixa.json'))
for arq, materia, cartoes, iid, titulo, desc in pacotes:
    with open(R + arq, 'w') as f:
        f.write(json.dumps({'materia': materia, 'cartoes': cartoes}, ensure_ascii=False, indent=1) + '\n')
    if not any(i['id'] == iid for i in cx['itens']):
        cx['itens'].append({'id': iid, 'tipo': 'cartoes', 'titulo': titulo, 'descricao': f'{len(cartoes)} cartões. {desc} Entram no mapa do edital; o que já existir não duplica.', 'arquivo': arq, 'data': '2026-11-18'})
    print(arq, len(cartoes))
with open(R + 'caixa.json', 'w') as f:
    f.write(json.dumps(cx, ensure_ascii=False, indent=2) + '\n')
