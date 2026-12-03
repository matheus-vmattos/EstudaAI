from caminhos import CONTEUDO
import json
R = CONTEUDO + ''

def L(lugar, frente, verso=''):
    return {'lugar': lugar, 'frente': frente, 'verso': verso}

AT = 'Atendimento'
CO = 'Comportamento do consumidor'
VE = 'Vendas'
NE = 'Negociação'
RE = 'Relacionamento com o cliente'
c = [
    L([AT, 'Qualidade e excelência'], 'As 4 características dos serviços (e por que o atendimento importa)', '**Intangibilidade** (não se toca), **inseparabilidade** (produzido e consumido ao mesmo tempo, com o atendente), **variabilidade** (depende de quem atende) e **perecibilidade** (não se estoca).'),
    L([AT, 'Qualidade e excelência'], 'As 5 dimensões da qualidade em serviços (SERVQUAL)', '**Confiabilidade** (fazer o prometido), **responsividade** (presteza), **segurança** (competência e cortesia que passam confiança), **empatia** (atenção individual) e **tangíveis** (instalações, aparência, materiais).'),
    L([AT, 'Qualidade e excelência'], 'O que é "momento da verdade" no atendimento?', 'Cada contato do cliente com a empresa em que ele forma uma impressão do serviço (Jan Carlzon, SAS). Somados, definem a imagem da empresa.'),
    L([AT, 'Satisfação do cliente'], 'Satisfação do cliente, segundo Kotler', 'É a comparação entre o **desempenho percebido** e as **expectativas**: abaixo, insatisfeito; igual, satisfeito; acima, encantado.'),
    L([AT, 'Satisfação do cliente'], 'Valor percebido pelo cliente', 'A diferença entre os **benefícios** que ele percebe (produto, serviço, imagem, atendimento) e os **custos** totais (dinheiro, tempo, esforço, desgaste).'),
    L([AT, 'Comunicação interpessoal'], 'O que é escuta ativa?', 'Ouvir com atenção total, sem interromper, **confirmando o que entendeu** (parafrasear, perguntar) antes de responder. Mostra interesse real e evita mal-entendidos.'),
    L([AT, 'Comunicação interpessoal'], 'Comunicação assertiva x passiva x agressiva', '**Assertiva**: expressa opiniões e limites com clareza e respeito. **Passiva**: evita se posicionar. **Agressiva**: impõe sem respeitar o outro.'),
    L([AT, 'Comunicação interpessoal'], 'O que é rapport?', 'Sintonia e confiança criadas com o cliente (atenção, linguagem próxima, empatia), que facilita a conversa e a venda.'),
    L([AT, 'Canais e transformação digital'], 'Multicanal x omnichannel', '**Multicanal**: vários canais que funcionam separados. **Omnichannel**: canais integrados; o cliente começa no app e termina na agência sem repetir a história.'),
    L([CO, 'Perfil e necessidades'], 'Etapas do processo de decisão de compra (Kotler)', 'Reconhecimento da necessidade → busca de informações → avaliação de alternativas → decisão de compra → **comportamento pós-compra**.'),
    L([CO, 'Perfil e necessidades'], 'Fatores que influenciam o comportamento do consumidor (Kotler)', '**Culturais**, **sociais** (grupos, família, papéis), **pessoais** (idade, ocupação, situação financeira, estilo de vida) e **psicológicos** (motivação, percepção, aprendizagem, crenças).'),
    L([CO, 'Perfil e necessidades'], 'O que é dissonância cognitiva no pós-compra?', 'O desconforto do cliente que duvida se fez a escolha certa. O pós-venda reduz a dissonância confirmando o valor do que ele comprou.'),
    L([CO, 'Adequação de produtos ao perfil'], 'Por que oferecer produto adequado ao perfil?', 'É dever de **suitability** e de conduta: a oferta deve casar com objetivos, situação financeira e tolerância a risco do cliente. Vender o que não serve gera reclamação e perda do cliente.'),
    L([VE, 'Técnicas de vendas'], 'Etapas do processo de venda pessoal (Kotler)', '**Prospecção e qualificação** → pré-abordagem → abordagem → apresentação e demonstração → **superação de objeções** → fechamento → **acompanhamento** (pós-venda).'),
    L([VE, 'Técnicas de vendas'], 'Venda consultiva', 'O vendedor atua como consultor: primeiro **entende a necessidade** do cliente com perguntas, depois oferece a solução certa. Foco no relacionamento, não na venda única.'),
    L([VE, 'Técnicas de vendas'], 'SPIN Selling: o que cada letra pergunta?', '**S**ituação (o contexto), **P**roblema (a dificuldade), **I**mplicação (as consequências do problema), **N**ecessidade de solução (o valor de resolvê-lo).'),
    L([VE, 'Técnicas de vendas'], 'Cross-selling x up-selling', '**Cross-selling**: oferecer produto complementar (quem abre conta leva um seguro). **Up-selling**: oferecer versão superior do mesmo produto (cartão de categoria mais alta).'),
    L([VE, 'Prospecção'], 'Prospecção e qualificação', 'Identificar clientes potenciais (*leads*) e **qualificar** quem tem necessidade, capacidade de compra e poder de decisão, para não gastar esforço com quem não vai comprar.'),
    L([VE, 'Fidelização e retenção'], 'Por que reter clientes compensa?', 'Conquistar um cliente novo custa **bem mais** (Kotler fala em até 5 vezes) do que manter um atual, e o cliente fiel compra mais e indica.'),
    L([VE, 'Fidelização e retenção'], 'NPS (Net Promoter Score)', 'Pergunta: "de 0 a 10, quanto recomendaria?". **NPS = % promotores (9–10) − % detratores (0–6)**; quem dá 7–8 é neutro.'),
    L([VE, 'Pós-venda'], 'Para que serve o pós-venda?', 'Acompanhar a satisfação, resolver problemas, reduzir a dissonância e abrir caminho para **recompra e indicação**. Fecha o ciclo da venda.'),
    L([NE, 'Conceitos e etapas'], 'Negociação distributiva x integrativa', '**Distributiva**: disputa por um valor fixo, ganha-perde. **Integrativa**: busca ampliar o valor e atender aos interesses dos dois lados, ganha-ganha.'),
    L([NE, 'Conceitos e etapas'], 'Etapas de uma negociação', '**Preparação** (a mais importante) → abertura → exploração das necessidades → apresentação das propostas → clarificação e concessões → **fechamento** → controle e avaliação.'),
    L([NE, 'Estratégias e técnicas'], 'Os 4 princípios do método de Harvard ("Como chegar ao sim")', 'Separar **as pessoas do problema**; focar nos **interesses, não nas posições**; criar **opções de ganho mútuo**; usar **critérios objetivos**.'),
    L([NE, 'Estratégias e técnicas'], 'O que é BATNA (MAPAN)?', '**Melhor Alternativa à Negociação de um Acordo**: o que você faz se não fechar. Conhecê-la dá poder e mostra até onde ceder.'),
    L([NE, 'Estratégias e técnicas'], 'O que é ZOPA?', '**Zona de Possível Acordo**: a faixa entre o mínimo que um lado aceita e o máximo que o outro topa. Sem ZOPA, não há acordo possível.'),
    L([RE, 'CRM'], 'O que é CRM e seus tipos', 'Gestão do relacionamento com o cliente (estratégia + tecnologia + processos). **Operacional** (atendimento, vendas), **analítico** (dados para entender o cliente) e **colaborativo** (integra canais e áreas).'),
    L([RE, 'Marketing de relacionamento'], 'Marketing de relacionamento', 'Foco em construir **relações de longo prazo** e lucrativas com o cliente, em vez de só vender uma vez: conhecer, personalizar, fidelizar.'),
    L([RE, 'Experiência do cliente'], 'O que é jornada do cliente?', 'O caminho inteiro do cliente com a empresa (descoberta, contratação, uso, suporte, renovação), com todos os pontos de contato. Melhorar a experiência é cuidar de cada etapa.'),
    L(['Conflitos e reclamações'], 'Reclamação: ameaça ou oportunidade?', '**Oportunidade**: cliente que reclama e é bem atendido tende a ficar mais fiel. Ouvir com empatia, pedir desculpas, resolver rápido e acompanhar (**recuperação do serviço**).'),
    L(['Conflitos e reclamações'], 'Ouvidoria bancária: qual o papel e o prazo?', 'É a **2ª instância**: atua quando o atendimento habitual (agência, SAC) não resolveu. Regida pela Resolução CMN 4.860/2020, responde em até **10 dias úteis**.'),
    L(['Ética e educação financeira no atendimento'], 'O Código de Defesa do Consumidor vale para bancos?', '**Sim** (Súmula 297 do STJ). E **venda casada** é proibida: condicionar um produto à compra de outro (CDC, art. 39, I).'),
    L(['Ética e educação financeira no atendimento'], 'Princípios no relacionamento com clientes (Resolução CMN 4.949/2021)', 'Ética, responsabilidade, **transparência** e **diligência**: informação clara, oferta adequada ao perfil, tratamento justo e sem práticas abusivas.'),
]
pac = {'materia': 'Vendas, Negociação e Atendimento', 'cartoes': c}
with open(R + 'banestes-vendas-cartoes.json', 'w') as f:
    f.write(json.dumps(pac, ensure_ascii=False, indent=1) + '\n')
cx = json.load(open(R + 'caixa.json'))
iid = 'banestes-vendas-cartoes-v1'
if not any(i['id'] == iid for i in cx['itens']):
    cx['itens'].append({'id': iid, 'tipo': 'cartoes', 'titulo': 'Flashcards: Vendas, Negociação e Atendimento (17% da nota)', 'descricao': f'{len(c)} cartões: qualidade em serviços, satisfação e valor, comunicação, comportamento do consumidor, etapas de venda, SPIN, negociação (Harvard, BATNA, ZOPA), CRM, NPS, reclamações e ouvidoria. Entram no mapa do edital; o que já existir não duplica.', 'arquivo': 'banestes-vendas-cartoes.json', 'data': '2026-11-18'})
with open(R + 'caixa.json', 'w') as f:
    f.write(json.dumps(cx, ensure_ascii=False, indent=2) + '\n')
print(len(c))
