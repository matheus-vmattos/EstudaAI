"""Respostas do Claude em partes (lição + teste) para as explicações do Matheus.
Cada fato conferido na fonte primária (ver FONTES de cada lição); contas em Python."""
import json, sys
from fractions import Fraction as F

def q(enunciado, alts, gab, resolucao, coment):
    assert len(alts) == 5 and gab in 'ABCDE'
    assert set(coment) == set('ABCDE')
    return {"enunciado": enunciado, "alternativas": dict(zip('ABCDE', alts)), "gabarito": gab,
            "resolucao": resolucao, "comentarios": coment}

L = {}

# ---------- Regra de três: direta ou inversa (errou 39 e 40 do Treino 8) ----------
# 4 impressoras 600 pág/min -> 6 impressoras: direta (por minuto fixo) = 900
assert F(600, 4) * 6 == 900
# 4 impressoras um lote em 30 min -> 6: inversa (lote fixo) = 20
assert F(4 * 30, 6) == 20
L['60041d88'] = dict(veredito='quase', licao=dict(
    acertou='A definição está certa: direta é quando as duas grandezas andam no mesmo sentido; inversa, em sentidos opostos.',
    pontos=[
        dict(titulo='Quem decide é o que fica FIXO, não as palavras da questão',
             texto='Antes de montar a conta, pergunte: o que não muda? Na 39 do Treino 8 era o LOTE (o mesmo trabalho): mais máquinas terminam antes, então máquinas e tempo são inversas (6 máquinas em 162 min → 3 máquinas em 324 min). Na 40 era a HORA (caixas POR hora): o tempo está fixo, então mais máquinas fazem mais caixas: direta (2 máquinas, 364 caixas → 4 máquinas, 728). Você marcou A nas duas: a mesma conta para situações opostas.'),
        dict(titulo='As palavras que viram o jogo',
             texto='"por hora", "por dia", "por minuto" = o tempo está fixo, e você compara quantidades (costuma ser direta). "o mesmo lote", "a mesma obra", "o mesmo estoque" = o trabalho está fixo, e você compara tempo (costuma ser inversa).'),
        dict(titulo='Teste do absurdo (5 segundos)',
             texto='Com a resposta na mão, leia em voz alta: "dobrei as máquinas e o lote demorou o dobro?" Se soa absurdo, inverteu o tipo. Esse teste pega o erro mesmo quando a conta está certa.'),
    ],
    teste=[
        q('Quatro impressoras iguais imprimem, juntas, 600 páginas por minuto. Mantido o mesmo ritmo de cada impressora, seis dessas impressoras imprimem, por minuto,',
          ['400 páginas.', '600 páginas.', '800 páginas.', '900 páginas.', '1.000 páginas.'], 'D',
          'O minuto está fixo: mais impressoras, mais páginas (direta). Cada uma faz 600 ÷ 4 = 150 por minuto; seis fazem 6 × 150 = 900.',
          {'A': 'Seria o caso se fosse inversa: com mais impressoras, imprimir menos por minuto não faz sentido.',
           'B': 'Manteria o total, como se o número de impressoras não importasse.',
           'C': 'Soma 200 a cada impressora a mais; não é proporcional (cada uma faz 150).',
           'D': 'Certa: direta, 150 por impressora × 6.',
           'E': 'Passa do proporcional: 6 impressoras fariam 1.000 só se cada uma fizesse cerca de 167.'}),
        q('Quatro impressoras iguais imprimem um lote de relatórios em 30 minutos. Seis dessas impressoras, no mesmo ritmo, imprimem o mesmo lote em',
          ['15 minutos.', '18 minutos.', '20 minutos.', '30 minutos.', '45 minutos.'], 'C',
          'O lote está fixo: mais impressoras, menos tempo (inversa). Trabalho = 4 × 30 = 120 impressora-minutos; 120 ÷ 6 = 20.',
          {'A': 'Seria com 8 impressoras (o dobro de 4).',
           'B': 'Não sai de nenhuma conta proporcional: 120 ÷ 6 = 20.',
           'C': 'Certa: inversa, 4 × 30 ÷ 6 = 20.',
           'D': 'Manteria o tempo, como se as impressoras a mais não ajudassem.',
           'E': 'É a conta direta (30 × 6 ÷ 4): mais impressoras levariam mais tempo, o que é absurdo.'}),
    ],
    fontes=['Contas conferidas em Python', 'Treino 8 (questões 39 e 40), das suas respostas']))

# ---------- Regra de três inversa: a conta (errou a 31) ----------
assert F(18 * 40, 45) == 16
L['e12b5a7e'] = dict(veredito='quase', licao=dict(
    acertou='O tipo você acertou: com a verba fixa, preço e quantidade são inversos.',
    pontos=[
        dict(titulo='Monte primeiro o que é fixo',
             texto='Verba = quantidade × preço. Na 31: 12 × R$ 6 = R$ 72. Com R$ 3 cada: 72 ÷ 3 = 24 resmas. Achar o fixo primeiro transforma a regra de três numa divisão só.'),
        dict(titulo='A conferência que teria pegado o 26',
             texto='O preço caiu pela METADE, então a quantidade DOBRA: 12 → 24. Antes de marcar, compare com a proporção mais simples que existe na questão. 26 não é o dobro de nada ali.'),
        dict(titulo='Quando a proporção não é redonda',
             texto='Se o preço sobe de 40 para 45, não há "metade" nem "dobro": aí só o produto fixo salva. Faça verba ÷ preço novo e confira se a quantidade caiu (o preço subiu, então tem de cair).'),
    ],
    teste=[
        q('Com a verba de um evento, uma equipe compra 18 kits a R$ 40,00 cada. Se cada kit passar a custar R$ 45,00, a mesma verba compra',
          ['14 kits.', '15 kits.', '16 kits.', '18 kits.', '20 kits.'], 'C',
          'Verba fixa = 18 × 40 = R$ 720. Com R$ 45: 720 ÷ 45 = 16 kits. O preço subiu, então a quantidade cai (inversa).',
          {'A': 'Cai demais: 14 × 45 = 630, sobrariam R$ 90.',
           'B': 'Cai demais: 15 × 45 = 675, sobrariam R$ 45 (dá para mais um kit).',
           'C': 'Certa: 720 ÷ 45 = 16.',
           'D': 'Mantém a quantidade, como se o preço não tivesse subido.',
           'E': 'Aumenta a quantidade com o preço maior: seria direta, e a verba está fixa.'}),
    ],
    fontes=['Contas conferidas em Python', 'Treino 8 (questão 31), da sua resposta']))

# ---------- Média e mediana (errou a 2 do primeiro contato) ----------
v = [5, 6, 6, 7, 8, 9, 9, 9, 10]
assert sorted(v)[4] == 8 and F(sum(v), 9) == F(69, 9)
t = [4, 2, 9, 3, 30, 5, 4]
st = sorted(t); assert st[3] == 4 and F(sum(t), 7) == F(57, 7)
u = [2, 3, 3, 5, 7, 8, 10, 12]
assert F(u[3] + u[4], 2) == 6 and F(sum(u), 8) == F(25, 4)
L['2f5543e9'] = dict(veredito='quase', licao=dict(
    acertou='As definições estão certas: média soma e divide; mediana é o valor do meio, depois de ordenar.',
    pontos=[
        dict(titulo='Mediana não é conta, é posição',
             texto='Na questão das notas (5, 6, 6, 7, 8, 9, 9, 9, 10) você marcou "9 e 7,67". Esse 7,67 é a MÉDIA (69 ÷ 9). A mediana é o 5º valor dos 9 já ordenados: 8. A FCC põe a média entre as alternativas justamente para quem faz conta onde era só contar posições.'),
        dict(titulo='Posição do meio: ímpar e par',
             texto='Com n valores ímpar, a mediana é o de posição (n + 1) ÷ 2: com 9 valores, o 5º. Com n par, é a média dos dois do meio: com 8 valores, a média do 4º e do 5º. Sempre depois de ORDENAR: a lista da questão pode vir fora de ordem.'),
        dict(titulo='Por que a mediana existe',
             texto='Um valor extremo puxa a média e não mexe na mediana. Tempos de atendimento 2, 3, 4, 4, 5, 9 e 30 minutos: a média dá cerca de 8,1 minutos (ninguém foi atendido perto disso); a mediana, 4, descreve o atendimento típico.'),
    ],
    teste=[
        q('Os tempos de atendimento, em minutos, de sete clientes foram: 4, 2, 9, 3, 30, 5 e 4. A mediana desses tempos é',
          ['3.', '4.', '4,5.', '5.', '8,14 (aproximadamente).'], 'B',
          'Ordenando: 2, 3, 4, 4, 5, 9, 30. Com 7 valores, a mediana é o 4º: 4. A média (57 ÷ 7 ≈ 8,14) é puxada pelo 30.',
          {'A': 'É o 2º valor ordenado, não o do meio.',
           'B': 'Certa: o 4º de 7 valores ordenados.',
           'C': 'Média de 4 e 5: seria a conta de uma lista par, e aqui são 7 valores.',
           'D': 'É o 5º valor ordenado: passou do meio (com 7 valores, o meio é o 4º).',
           'E': 'É a média (57 ÷ 7), não a mediana.'}),
        q('Os valores, em milhares de reais, de oito operações foram: 2, 3, 3, 5, 7, 8, 10 e 12. A mediana desses valores é',
          ['5.', '5,5.', '6.', '6,25.', '7.'], 'C',
          'São 8 valores (par): a mediana é a média do 4º e do 5º, (5 + 7) ÷ 2 = 6. A média seria 50 ÷ 8 = 6,25.',
          {'A': 'É só o 4º valor; com quantidade par, entram os dois do meio.',
           'B': 'Não é a média de nenhum par do meio: (5 + 7) ÷ 2 = 6.',
           'C': 'Certa: (5 + 7) ÷ 2 = 6.',
           'D': 'É a média (50 ÷ 8), não a mediana.',
           'E': 'É só o 5º valor; com quantidade par, entram os dois do meio.'}),
    ],
    fontes=['Contas conferidas em Python', 'Primeiro contato com Estatística (questão 2), da sua resposta']))

# ---------- LGPD: dados sensíveis (marcou renda) ----------
LGPD = 'Lei 13.709/2018 (LGPD), arts. 5º, I e II, 6º, VI, 7º e 11 — planalto.gov.br, texto compilado, lido em 25/11/2026'
L['514ec09e'] = dict(veredito='quase', licao=dict(
    acertou='A razão de existir a categoria está certa: são dados que podem gerar discriminação.',
    pontos=[
        dict(titulo='Na prova vale a lista do art. 5º, II, não a ideia',
             texto='Dado pessoal sensível é dado pessoal sobre: origem racial ou étnica, convicção religiosa, opinião política, filiação a sindicato ou a organização de caráter religioso, filosófico ou político, dado referente à saúde ou à vida sexual, dado genético ou biométrico. Decore os blocos: origem, crença/opinião, filiação, saúde/sexo, genético/biométrico.'),
        dict(titulo='Renda é dado pessoal, não sensível',
             texto='Você marcou "renda mensal". Renda identifica a pessoa (art. 5º, I: informação relacionada a pessoa natural identificada ou identificável), então é dado pessoal e está protegida, mas não está na lista do inciso II. O mesmo vale para CPF, endereço, e-mail e saldo: pessoais comuns.'),
        dict(titulo='Por que a diferença importa',
             texto='O sensível tem regras próprias e mais estreitas: o art. 11 diz que o tratamento dele "somente poderá ocorrer" nas hipóteses que lista, separadas das do art. 7º. E atenção ao termo: a lei diz "vida sexual", não "opção sexual".'),
    ],
    teste=[
        q('Nos termos da Lei Geral de Proteção de Dados Pessoais (Lei nº 13.709/2018), constitui dado pessoal sensível',
          ['o saldo da conta corrente do cliente.', 'o número do telefone celular do titular.',
           'a filiação do titular a sindicato.', 'o histórico de compras no cartão de crédito.',
           'o endereço de e-mail pessoal do titular.'], 'C',
          'Filiação a sindicato está no rol do art. 5º, II. As demais são dados pessoais comuns (art. 5º, I).',
          {'A': 'Dado pessoal comum (financeiro), fora do rol do art. 5º, II.',
           'B': 'Dado pessoal comum de contato.',
           'C': 'Certa: "filiação a sindicato" está no art. 5º, II.',
           'D': 'Dado pessoal comum de consumo, fora do rol.',
           'E': 'Dado pessoal comum de contato.'}),
    ],
    fontes=[LGPD, 'Primeiro contato com Informática (questão 1), da sua resposta']))

# ---------- LGPD: bases legais ----------
L['6eaf511f'] = dict(veredito='quase', licao=dict(
    acertou='As duas peças centrais estão certas: todo tratamento precisa de uma base legal, e transparência é princípio.',
    pontos=[
        dict(titulo='"Base legal" quer dizer: uma das hipóteses do art. 7º',
             texto='O art. 7º diz que o tratamento "somente poderá ser realizado" nas hipóteses que lista. Para banco, as que mais aparecem: consentimento (I), cumprimento de obrigação legal ou regulatória (II), execução de contrato ou de procedimentos preliminares a pedido do titular (V) e proteção do crédito (X). "Fundamento profissional" não existe na lei.'),
        dict(titulo='Consentimento é UMA hipótese, não a regra',
             texto='A pegadinha clássica: "o banco só pode tratar dados com consentimento". Falso. Analisar um pedido de empréstimo pode se apoiar na execução de procedimentos preliminares do contrato ou na proteção do crédito, sem um consentimento separado.'),
        dict(titulo='Transparência é princípio, não base legal',
             texto='Art. 6º, VI: garantia ao titular de informações claras, precisas e facilmente acessíveis sobre o tratamento. Vale para todo tratamento, mas não autoriza tratar ninguém: a autorização vem do art. 7º.'),
    ],
    teste=[
        q('Um banco consulta e registra dados de um cliente para analisar o pedido de empréstimo que ele fez, sem colher consentimento específico para isso. À luz da Lei nº 13.709/2018, esse tratamento',
          ['é ilícito, pois todo tratamento depende de consentimento do titular.',
           'é lícito apenas se o cliente for correntista há mais de um ano.',
           'depende de autorização prévia da autoridade nacional.',
           'pode se apoiar em outra hipótese do art. 7º, como a proteção do crédito.',
           'só é admitido se os dados forem anonimizados.'], 'D',
          'O art. 7º lista várias hipóteses além do consentimento; entre elas, a proteção do crédito (X) e a execução de procedimentos preliminares a contrato, a pedido do titular (V).',
          {'A': 'Consentimento é só a hipótese do inciso I; há outras.',
           'B': 'Tempo de relacionamento não é requisito da lei.',
           'C': 'A lei não exige autorização prévia para cada tratamento.',
           'D': 'Certa: proteção do crédito é hipótese do art. 7º, X.',
           'E': 'Anonimizar não é condição para tratar dados com base legal.'}),
    ],
    fontes=[LGPD]))

# ---------- Partes interessadas (marcou auditores) ----------
R4945 = 'Resolução CMN 4.945/2021 (PRSAC), arts. 3º e 10, III, d — bcb.gov.br, lida em 25/11/2026'
L['9f691343'] = dict(veredito='quase', licao=dict(
    acertou='Acionistas, colaboradores, clientes e fornecedores são, sim, partes interessadas.',
    pontos=[
        dict(titulo='Não é quem "faz parte": é quem é impactado',
             texto='A norma do CMN para bancos (Res. 4.945, art. 3º, § 1º, V) lista como partes interessadas: clientes e usuários; a comunidade interna (quem trabalha na instituição); fornecedores e prestadores de serviços terceirizados relevantes; investidores em títulos emitidos pela instituição; e as demais pessoas impactadas pelos produtos, serviços, atividades e processos dela. Cliente e fornecedor estão FORA da empresa e entram. E a comunidade vizinha de uma obra também, mesmo sem contrato nenhum.'),
        dict(titulo='Relação é mão dupla',
             texto='A norma fala em relação com as partes interessadas e manda divulgar os mecanismos usados para promover a PARTICIPAÇÃO delas (art. 10, III, d). Então não é só "transmitir valores": é ouvir. Foi exatamente o cenário da questão: a empresa OUVE empregados, fornecedores, clientes e comunidades.'),
        dict(titulo='O termo e uma correção minha',
             texto='Em inglês: stakeholders (stake + holders, com um "k" só). E corrijo a minha resposta anterior: citei governo e reguladores, mas eles não estão na lista da Res. 4.945. Na prova, fique com a lista da norma.'),
    ],
    teste=[
        q('Segundo a Resolução CMN nº 4.945/2021, NÃO consta expressamente entre as partes interessadas de uma instituição financeira',
          ['a comunidade interna à instituição.', 'os clientes e usuários dos seus produtos e serviços.',
           'os investidores em títulos emitidos pela instituição.',
           'os fornecedores e prestadores de serviços terceirizados relevantes.',
           'o Banco Central do Brasil, na condição de supervisor.'], 'E',
          'O art. 3º, § 1º, V, lista clientes e usuários, comunidade interna, fornecedores e terceirizados relevantes, investidores e as demais pessoas impactadas. O supervisor não está na lista.',
          {'A': 'Consta (alínea b).', 'B': 'Consta (alínea a).', 'C': 'Consta (alínea d).',
           'D': 'Consta (alínea c).', 'E': 'Certa: o supervisor não aparece na lista da norma.'}),
        q('Uma instituição financia uma obra e passa a ouvir os moradores do bairro afetado, que não têm nenhum contrato com ela. Pela Resolução CMN nº 4.945/2021, esses moradores',
          ['não são partes interessadas, pois não são clientes.',
           'podem ser partes interessadas, como pessoas impactadas pelas atividades da instituição.',
           'são partes interessadas apenas se forem acionistas.',
           'equiparam-se à comunidade interna da instituição.',
           'só podem ser ouvidos por meio da ouvidoria.'], 'B',
          'A alínea e do art. 3º, § 1º, V, inclui as demais pessoas impactadas pelos produtos, serviços, atividades e processos da instituição, segundo critérios definidos por ela.',
          {'A': 'Ser cliente não é condição: a lista vai além dos clientes.',
           'B': 'Certa: são pessoas impactadas (alínea e).',
           'C': 'Ser acionista não é condição: a alínea e alcança quem é impactado.',
           'D': 'Comunidade interna é quem está dentro da instituição.',
           'E': 'A norma não restringe o canal de participação à ouvidoria.'}),
    ],
    fontes=[R4945, 'Ética, Compliance e ESG (questão 21), da sua resposta']))

# ---------- Atendimento presencial (Res. 4.949) ----------
R4949 = 'Resolução CMN 4.949/2021, art. 5º — bcb.gov.br, lida em 24/11/2026'
L['300d3cce'] = dict(veredito='quase', licao=dict(
    acertou='A regra está certa: não pode limitar a quantidade de documentos ou de contas por pessoa no caixa.',
    pontos=[
        dict(titulo='A regra-mãe está no caput',
             texto='Art. 5º: é vedado impedir o acesso, recusar, dificultar ou impor restrição ao atendimento presencial, inclusive no guichê de caixa, mesmo quando houver atendimento em outros canais. O "limite de 5 contas" é só um exemplo de restrição; o "isso só pelo app" também é.'),
        dict(titulo='As exceções (§ 1º): onde a FCC monta a pegadinha',
             texto='A vedação NÃO se aplica, entre outros casos: à arrecadação ou cobrança para terceiros sem contrato/convênio, ou cujo convênio não preveja o recebimento no guichê; a boleto emitido fora do padrão do Banco Central; ao recebimento de documentos pagos com cheque; a instituição ou dependência sem guichê de caixa.'),
        dict(titulo='O porquê',
             texto='Proteger quem depende do caixa (idosos, quem não usa o digital): o canal digital existir não autoriza o banco a empurrar o cliente para ele.'),
    ],
    teste=[
        q('Pela Resolução CMN nº 4.949/2021, a vedação de recusar ou restringir o atendimento presencial no guichê de caixa NÃO se aplica',
          ['ao pagamento de contas por cliente idoso, quando houver aplicativo disponível.',
           'ao recebimento de documentos mediante pagamento por meio de cheque.',
           'ao pagamento de mais de cinco contas pela mesma pessoa.',
           'ao saque de valores por cliente que possua cartão de débito.',
           'ao atendimento de usuário que não seja correntista da instituição.'], 'B',
          'O art. 5º, § 1º, III, exclui da vedação o recebimento de documentos mediante pagamento por meio de cheque. As demais situações são justamente as que a regra protege.',
          {'A': 'Ter app não autoriza restringir (caput: "mesmo quando disponível o atendimento em outros canais").',
           'B': 'Certa: exceção do § 1º, III.',
           'C': 'Limitar a quantidade de contas é restrição vedada.',
           'D': 'Ter cartão não autoriza recusar o atendimento presencial.',
           'E': 'O caput protege clientes OU usuários de produtos e serviços.'}),
    ],
    fontes=[R4949]))

# ---------- Ouvidoria (marcou diretor responsável) ----------
R4860 = 'Resolução CMN 4.860/2020, arts. 4º e 9º — bcb.gov.br, lida em 24/11/2026'
L['da792463'] = dict(veredito='quase', licao=dict(
    acertou='O porquê está certo: a ouvidoria não pode ficar ligada a quem tem interesse no resultado da reclamação.',
    pontos=[
        dict(titulo='Os quatro exemplos da norma, e só eles',
             texto='Art. 4º, parágrafo único: a ouvidoria não pode estar vinculada a componente que configure conflito de interesses ou de atribuições, "a exemplo das" unidades de negociação de produtos e serviços, gestão de riscos, auditoria interna e conformidade (compliance). RH não está na lista: na prova, não acrescente.'),
        dict(titulo='Por que esses quatro',
             texto='Quem vende quer manter a venda; riscos, auditoria e compliance avaliam a própria instituição e podem ser parte do problema reclamado. A ouvidoria precisa olhar a demanda do lado do cliente, sem defender a área.'),
        dict(titulo='A pegadinha em que você caiu: obrigação × vedação',
             texto='Na questão 12 você marcou a "diretoria responsável pela ouvidoria". Ter um diretor responsável não é conflito: é exigência (art. 9º: a instituição designa perante o Banco Central o ouvidor e o diretor responsável). A FCC mistura uma obrigação da norma com a vedação para ver se você separa as duas.'),
    ],
    teste=[
        q('A Resolução CMN nº 4.860/2020 cita expressamente, como exemplo de componente organizacional ao qual a ouvidoria NÃO pode estar vinculada, a unidade responsável por',
          ['gestão de riscos.', 'recursos humanos.', 'tecnologia da informação.',
           'comunicação institucional.', 'infraestrutura e manutenção predial.'], 'A',
          'Art. 4º, parágrafo único: negociação de produtos e serviços, gestão de riscos, auditoria interna e conformidade (compliance).',
          {'A': 'Certa: gestão de riscos está entre os exemplos do art. 4º, parágrafo único.',
           'B': 'Não é citada na norma.', 'C': 'Não é citada na norma.',
           'D': 'Não é citada na norma.', 'E': 'Não é citada na norma.'}),
    ],
    fontes=[R4860, 'Vendas e Atendimento (questão 12), da sua resposta']))

# ---------- Banco Central (marcou "emitir títulos da dívida") ----------
BC = 'Lei Complementar 179/2021, arts. 1º, 4º e 6º; Lei 4.595/1964, art. 10, I e II (texto compilado) — planalto.gov.br, lidos em 25/11/2026'
L['ef1c072c'] = dict(veredito='quase', licao=dict(
    acertou='O fundamental está certo: assegurar a estabilidade de preços (LC 179, art. 1º).',
    pontos=[
        dict(titulo='"Sem prejuízo" não é "quando possível"',
             texto='O parágrafo único do art. 1º diz: sem prejuízo do objetivo fundamental, o BC também tem por objetivos zelar pela estabilidade e pela eficiência do sistema financeiro, suavizar as flutuações do nível de atividade econômica e fomentar o pleno emprego. "Sem prejuízo" quer dizer que esses três não podem atrapalhar o fundamental. São três, e só eles: liquidez e fluxo de moeda estrangeira não estão lá.'),
        dict(titulo='O que é privativo do BC (Lei 4.595, art. 10)',
             texto='I: emitir moeda-papel e moeda metálica, nas condições e limites autorizados pelo CMN; II: executar os serviços do meio circulante. Na questão você marcou "emitir títulos da dívida pública para financiar o orçamento federal": isso não está no art. 10. Moeda é com o BC, dentro dos limites do CMN.'),
        dict(titulo='Autonomia, com os números',
             texto='Autarquia de natureza especial, sem vinculação a Ministério (art. 6º). Presidente e diretores: indicados pelo Presidente da República e nomeados após aprovação do Senado; mandatos de 4 anos, que não coincidem com o do Presidente da República, e uma recondução (art. 4º).'),
    ],
    teste=[
        q('Nos termos da Lei nº 4.595/1964, compete privativamente ao Banco Central do Brasil',
          ['fixar, sem participação do Conselho Monetário Nacional, os limites de emissão de moeda.',
           'emitir títulos da dívida pública para financiar o orçamento federal.',
           'emitir moeda-papel e moeda metálica, nas condições e limites autorizados pelo Conselho Monetário Nacional.',
           'autorizar a emissão de moeda pela Comissão de Valores Mobiliários.',
           'aprovar a nomeação de seus próprios diretores.'], 'C',
          'Art. 10, I: emitir moeda-papel e moeda metálica, nas condições e limites autorizados pelo CMN.',
          {'A': 'Os limites são autorizados pelo CMN: o BC não os fixa sozinho.',
           'B': 'Não está entre as competências do art. 10.',
           'C': 'Certa: art. 10, I.',
           'D': 'A CVM não emite moeda.',
           'E': 'A aprovação dos nomes é do Senado (LC 179, art. 4º).'}),
    ],
    fontes=[BC, 'Bancários parte 2 (questão 6), da sua resposta']))

# ---------- Previdência complementar (marcou E: sociedade civil s/ fins lucrativos aberta a todos) ----------
LC109 = 'Lei Complementar 109/2001, arts. 31 e 36; Lei 9.532/1997, art. 11; Lei 11.053/2004, art. 1º — planalto.gov.br, lidos em 25/11/2026'
L['3020318c'] = dict(veredito='quase', licao=dict(
    acertou='As abertas estão certas: sociedades anônimas, acessíveis a quaisquer pessoas físicas (LC 109, art. 36).',
    pontos=[
        dict(titulo='O quadro 2 × 2 que resolve a questão',
             texto='ABERTA: forma = sociedade anônima (unicamente); público = quaisquer pessoas físicas. FECHADA: forma = fundação ou sociedade civil, sem fins lucrativos (art. 31, § 1º); público = exclusivamente empregados de uma empresa ou grupo (patrocinador) ou associados de pessoa jurídica de caráter profissional, classista ou setorial (instituidor) (art. 31, I e II).'),
        dict(titulo='Como a FCC te pegou',
             texto='Você marcou "sociedades civis sem fins lucrativos, acessíveis a quaisquer pessoas": a forma da FECHADA com o público da ABERTA. A banca monta a alternativa errada trocando uma linha do quadro. Confira as duas colunas, forma e público, antes de marcar.'),
        dict(titulo='PGBL e VGBL na prova',
             texto='Esses nomes não aparecem nas leis que conferi. O que a lei traz, e cai: a dedução das contribuições até 12% da renda tributável (Lei 9.532, art. 11) e a tabela regressiva que cai de 35% para 10% com o prazo de acumulação (Lei 11.053, art. 1º).'),
    ],
    teste=[
        q('Uma entidade de previdência complementar organizada como fundação, sem fins lucrativos, que administra planos apenas para os empregados de uma empresa patrocinadora é, nos termos da Lei Complementar nº 109/2001, entidade',
          ['aberta, porque qualquer empregado pode aderir.', 'aberta, porque administra plano de previdência.',
           'fechada, porque é acessível exclusivamente aos empregados da patrocinadora.',
           'fechada, mas deveria ser constituída como sociedade anônima.',
           'mista, porque reúne patrocinador e participantes.'], 'C',
          'Fundação ou sociedade civil sem fins lucrativos (art. 31, § 1º), acessível exclusivamente aos empregados da patrocinadora (art. 31, I): fechada.',
          {'A': 'Aberta é acessível a quaisquer pessoas físicas, não só a empregados.',
           'B': 'Administrar plano não define o tipo: abertas e fechadas administram.',
           'C': 'Certa: art. 31, I e § 1º.',
           'D': 'Sociedade anônima é a forma das ABERTAS (art. 36).',
           'E': 'A lei não prevê entidade "mista".'}),
        q('Segundo a Lei Complementar nº 109/2001, as entidades abertas de previdência complementar',
          ['organizam-se como fundações sem fins lucrativos.',
           'são acessíveis exclusivamente aos associados de um instituidor.',
           'podem adotar qualquer forma societária.',
           'são constituídas unicamente sob a forma de sociedades anônimas.',
           'são sociedades civis acessíveis a quaisquer pessoas.'], 'D',
          'Art. 36: unicamente sociedades anônimas, com planos acessíveis a quaisquer pessoas físicas.',
          {'A': 'Fundação sem fins lucrativos é forma da fechada.',
           'B': 'Instituidor é figura da fechada (art. 31, II).',
           'C': 'A lei diz "unicamente" sociedade anônima.',
           'D': 'Certa: art. 36.',
           'E': 'Sociedade civil é forma da fechada: troca a forma de uma pelo público da outra.'}),
    ],
    fontes=[LC109, 'Bancários parte 2 (questão 11), da sua resposta']))

# ---------- Poupança (nova) ----------
L8177 = 'Lei 8.177/1991, art. 12 (redação da Lei 12.703/2012) — planalto.gov.br, texto compilado, lido em 25/11/2026'
L['5d0ab9ae'] = dict(veredito='quase', licao=dict(
    acertou='Quase tudo certo: 0,5% ao mês com a Selic acima de 8,5%, 70% da Selic na outra faixa, calculado sobre o menor saldo.',
    pontos=[
        dict(titulo='São duas partes, e a TR está nas duas',
             texto='Art. 12: a poupança rende a remuneração BÁSICA (a TR) mais a remuneração ADICIONAL. O adicional é que muda: 0,5% ao mês enquanto a meta Selic for superior a 8,5% ao ano; 70% da meta Selic, mensalizada, nos demais casos. Então não é "70% + TR da Selic": a TR soma nos dois casos, e os 70% são da Selic.'),
        dict(titulo='A fronteira: 8,5% exato',
             texto='"Superior a 8,5%" é a faixa do 0,5%. Selic de exatamente 8,5% cai em "nos demais casos": 70% da Selic. Seu texto disse "abaixo de 8,5%"; a lei cobre também o igual.'),
        dict(titulo='Mês, aniversário e menor saldo',
             texto='Nas questões você marcou uma vez "0,5% ao ano" e outra "saldo de cada dia, creditado diariamente". A lei: 0,5% ao MÊS; calculado sobre o MENOR saldo de cada período de rendimento (§ 1º); período = o mês corrido a partir do aniversário da conta (§ 2º); crédito mensal, na data de aniversário, para pessoa física (§ 4º).'),
    ],
    teste=[
        q('Pela Lei nº 8.177/1991, se a meta da taxa Selic estiver em exatamente 8,5% ao ano, a remuneração adicional dos depósitos de poupança corresponde a',
          ['juros de 0,5% ao ano.', 'juros de 0,5% ao mês.', '70% da meta da taxa Selic, mensalizada.',
           '100% da meta da taxa Selic, mensalizada.', 'apenas a Taxa Referencial (TR).'], 'C',
          'O 0,5% ao mês vale só enquanto a meta for SUPERIOR a 8,5%. Em 8,5% exato, aplica-se a outra regra: 70% da meta Selic, mensalizada.',
          {'A': 'É ao mês, e nem vale nesta faixa.',
           'B': 'Vale só com a meta superior a 8,5%.',
           'C': 'Certa: 8,5% não é "superior a 8,5%".',
           'D': 'A lei fala em 70%, não 100%.',
           'E': 'A TR é a remuneração básica; o adicional existe nas duas faixas.'}),
        q('Segundo a Lei nº 8.177/1991, para os depósitos de poupança de pessoa física, os rendimentos são',
          ['calculados sobre o saldo médio do mês e creditados no último dia útil.',
           'calculados sobre o saldo de cada dia e creditados diariamente.',
           'calculados sobre o maior saldo do período e creditados a cada trimestre.',
           'calculados sobre o saldo do primeiro dia do mês e creditados no dia 1º.',
           'calculados sobre o menor saldo de cada período de rendimento e creditados mensalmente, na data de aniversário da conta.'], 'E',
          'Art. 12, § 1º (menor saldo do período de rendimento) e § 4º, I (crédito mensal, na data de aniversário, para pessoa física).',
          {'A': 'A lei usa o menor saldo, não o médio, e o crédito é no aniversário.',
           'B': 'Não há crédito diário: o período é o mês a partir do aniversário.',
           'C': 'É o MENOR saldo; o crédito trimestral é para os demais depósitos (não pessoa física).',
           'D': 'O período começa no aniversário da conta, não no dia 1º.',
           'E': 'Certa: § 1º e § 4º, I.'}),
    ],
    fontes=[L8177, 'Bancários parte 3 (questões de poupança), das suas respostas']))

# ---------- Crédito: cheque especial e cartão (nova) ----------
CRED = ('Resolução CMN 4.765/2019, arts. 1º, 2º e 3º; Resolução CMN 4.549/2017, arts. 1º e 2º — bcb.gov.br, lidas em 25/11/2026; '
        'Lei 14.690/2023, art. 28, § 1º — planalto.gov.br, lida em 25/11/2026')
L['22cb888a'] = dict(veredito='revisar', licao=dict(
    acertou='Duas coisas certas: cheque especial é limite de crédito rotativo ligado à conta de depósitos à vista (Res. 4.765, art. 1º), e o rotativo do cartão só vai até o vencimento da fatura seguinte (Res. 4.549, art. 1º).',
    pontos=[
        dict(titulo='Depois do rotativo, NÃO é "pagar tudo"',
             texto='Seu texto disse que na fatura seguinte "terá que pagar de forma integral", e numa questão você marcou exatamente isso. A norma diz o contrário: passado o prazo, o saldo restante PODE ser financiado em linha de crédito para pagamento parcelado, desde que em condições mais vantajosas para o cliente que as do rotativo (Res. 4.549, art. 2º). E é vedado jogar de volta no rotativo o que já foi parcelado (art. 2º, § 2º).'),
        dict(titulo='Rotativo não é inadimplência, e a norma não fala em "entrar em contato"',
             texto='Usar o rotativo é financiar a parte da fatura que não foi paga no vencimento: é crédito, não calote. E a obrigação de "o banco ligar oferecendo opções" não existe na norma: o que ela exige é que o parcelamento, se houver, seja mais vantajoso que o rotativo. Corrijo também o que eu disse no chat: a norma diz que o saldo "pode" ser parcelado, não que o banco seja obrigado a oferecer.'),
        dict(titulo='Os limites que a pergunta pedia',
             texto='Cheque especial: juros de no máximo 8% ao MÊS (Res. 4.765, art. 3º); você marcou 12% numa questão. E tarifa pelo limite: zero até R$ 500; acima, até 0,25% sobre o que passar de R$ 500 (art. 2º). Cartão: pela Lei 14.690/2023 (art. 28, § 1º), juros e encargos do rotativo e do parcelado não podem passar do valor original da dívida, se o CMN não aprovasse outros limites em 90 dias.'),
    ],
    teste=[
        q('Em março, um cliente pagou só parte da fatura do cartão, e o saldo foi financiado no crédito rotativo. No vencimento de abril, ele ainda não consegue quitar o saldo. Pela Resolução CMN nº 4.549/2017, esse saldo remanescente',
          ['continua no crédito rotativo até ser quitado, a critério do cliente.',
           'deve ser pago integralmente na fatura de abril, vedado o parcelamento.',
           'é transferido automaticamente para o cheque especial.',
           'é cobrado com juros limitados a 8% ao mês.',
           'pode ser financiado em linha de crédito parcelada, em condições mais vantajosas que as do rotativo.'], 'E',
          'Res. 4.549: o rotativo vai só até o vencimento da fatura seguinte (art. 1º); depois, o saldo pode ser financiado em linha parcelada mais vantajosa que o rotativo (art. 2º).',
          {'A': 'O rotativo tem prazo: até o vencimento da fatura subsequente (art. 1º).',
           'B': 'É a pegadinha: a norma permite o parcelamento (art. 2º).',
           'C': 'A norma não prevê transferência para o cheque especial.',
           'D': 'O teto de 8% ao mês é do cheque especial (Res. 4.765), não do cartão.',
           'E': 'Certa: art. 2º da Res. 4.549.'}),
        q('Nos termos da Resolução CMN nº 4.765/2019, as taxas de juros remuneratórios cobradas sobre o valor utilizado do cheque especial estão limitadas a, no máximo,',
          ['2% ao mês.', '4% ao mês.', '6% ao mês.', '8% ao mês.', '12% ao mês.'], 'D',
          'Res. 4.765, art. 3º: no máximo 8% ao mês.',
          {'A': 'Abaixo do teto da norma.', 'B': 'Abaixo do teto da norma.', 'C': 'Abaixo do teto da norma.',
           'D': 'Certa: art. 3º.', 'E': 'Acima do teto: a norma fixa 8% ao mês.'}),
    ],
    fontes=[CRED, 'Bancários parte 3 (questões de crédito), das suas respostas']))

# ---------- equilibra as letras (só questões de texto: troca a certa de lugar) ----------
def mover(k, i, letra):
    qq = L[k]['licao']['teste'][i]
    g = qq['gabarito']; a, c = qq['alternativas'], qq['comentarios']
    a[g], a[letra] = a[letra], a[g]; c[g], c[letra] = c[letra], c[g]
    qq['gabarito'] = letra
mover('514ec09e', 0, 'A')   # LGPD sensível
mover('3020318c', 0, 'A')   # previdência 1
mover('ef1c072c', 0, 'E')   # Banco Central

# ---------- checagens ----------
from collections import Counter
gabs = Counter(qq['gabarito'] for x in L.values() for qq in x['licao']['teste'])
print('questões:', sum(gabs.values()), dict(sorted(gabs.items())))
for k, x in L.items():
    for qq in x['licao']['teste']:
        nums = []
        for a in qq['alternativas'].values():
            s = a.split(' ')[0].replace('.', '').replace(',', '.').rstrip('%')
            try: nums.append(float(s))
            except ValueError: break
        else:
            assert nums == sorted(nums), (k, nums)
json.dump(L, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
