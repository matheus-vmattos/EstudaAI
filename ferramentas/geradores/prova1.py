"""Prova Banestes TB no formato 2026 (FCC, 70 questões, 4 h), com os temas que
caíram no TB Banestes 2023 (FGV) em Bancários e Vendas. Questões originais.
Cada fato conferido na fonte (ver FONTES); contas em Python (fractions)."""
import json, random, sys, itertools
from fractions import Fraction as F
from collections import Counter

rng = random.Random(2611)
PT, MAT, ATU, ETI = 'Português', 'Matemática e Raciocínio Lógico', 'Atualidades do Mercado Financeiro', 'Ética, Compliance e ESG'
BAN, MF, EST, INF, VEN = 'Conhecimentos Bancários', 'Matemática Financeira', 'Probabilidade e Estatística', 'Informática e Comportamentos Digitais', 'Vendas, Negociação e Atendimento'
QS = []

def Q(materia, topico, enunciado, alts, resolucao, conceito=None, numerica=False, hab='aplicar regra'):
    """alts: [(texto, comentário)], a primeira é a certa. numerica: já em ordem
    crescente, a certa marcada com '*' no início do texto."""
    assert len(alts) == 5 and len({a[0] for a in alts}) == 5
    QS.append(dict(materia=materia, topico=topico, enunciado=enunciado, alts=alts, resolucao=resolucao,
                   conceito=conceito, numerica=numerica, hab=hab))

def brl(x):
    s = f'{float(x):,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
    return 'R$ ' + s

TEXTO = ('O caixa eletrônico já foi o símbolo da modernidade bancária. Hoje, boa parte dos clientes resolve a vida '
 'financeira pelo celular: paga contas, transfere dinheiro em segundos e contrata empréstimos sem sair de casa. A mudança '
 'trouxe conforto, mas também um desafio que os bancos ainda não venceram: a confiança. Golpistas exploram justamente a '
 'pressa e a familiaridade com as telas, imitando mensagens oficiais para obter senhas e códigos. Por isso, especialistas '
 'insistem que a tecnologia, sozinha, não protege ninguém. É preciso que o cliente desconfie de pedidos urgentes, confira '
 'os canais oficiais e jamais compartilhe códigos de verificação. Os bancos, por sua vez, investem em educação financeira, '
 'pois sabem que um cliente bem informado é a primeira barreira contra a fraude. Assim, a agência física não desapareceu: '
 'transformou-se em espaço de orientação, onde o atendimento humano ganha novo valor.')
T = f'Leia o texto para responder à questão.\n\n"{TEXTO}"\n\n'

# ============================ PORTUGUÊS (10) ============================
Q(PT, 'Interpretação de texto', T + 'De acordo com o texto, a digitalização dos serviços bancários', [
  ('trouxe comodidade, mas exige do cliente atenção redobrada contra golpes.', 'Certa: "trouxe conforto, mas também um desafio […] a confiança"; o cliente deve desconfiar e conferir.'),
  ('eliminou a necessidade de agências físicas.', 'O texto diz o contrário: a agência "não desapareceu".'),
  ('tornou os golpes impossíveis, graças à tecnologia.', 'Contradiz: "a tecnologia, sozinha, não protege ninguém".'),
  ('reduziu o interesse dos bancos pela educação financeira.', 'Contradiz: os bancos "investem em educação financeira".'),
  ('substituiu por completo o atendimento humano.', 'Contradiz: o atendimento humano "ganha novo valor".')],
  'A ideia central reúne o ganho (conforto) e o desafio (golpes, confiança). As demais contradizem trechos do texto.', hab='interpretar texto')
Q(PT, 'Interpretação de texto', T + 'Infere-se do texto que a educação financeira é vista pelos bancos como', [
  ('uma forma de prevenção contra fraudes.', 'Certa: "um cliente bem informado é a primeira barreira contra a fraude".'),
  ('uma estratégia para vender mais empréstimos.', 'O texto não relaciona educação financeira a vendas.'),
  ('um substituto dos sistemas de segurança.', 'O texto não diz que ela substitui a tecnologia; diz que a tecnologia sozinha não basta.'),
  ('uma atividade restrita às agências físicas.', 'O texto não restringe a educação financeira à agência.'),
  ('uma medida que dispensa a desconfiança do cliente.', 'Contradiz: o cliente deve desconfiar de pedidos urgentes.')],
  'O trecho "pois sabem que um cliente bem informado é a primeira barreira contra a fraude" dá o motivo do investimento.', hab='interpretar texto')
Q(PT, 'Sentido das palavras', T + 'No trecho "um desafio que os bancos ainda não venceram", o verbo "venceram" pode ser substituído, sem alteração do sentido, por', [
  ('superaram.', 'Certa: vencer um desafio = superá-lo.'),
  ('criaram.', 'Criar o desafio muda o sentido.'),
  ('admitiram.', 'Admitir é reconhecer, não superar.'),
  ('identificaram.', 'Identificar é perceber, não superar.'),
  ('financiaram.', 'Sem relação com o sentido do trecho.')],
  'Vencer um desafio é superá-lo.', hab='interpretar texto')
Q(PT, 'Coesão e conectores', T + 'No trecho "Por isso, especialistas insistem que a tecnologia, sozinha, não protege ninguém", a expressão "Por isso" introduz ideia de', [
  ('conclusão, retomando o que foi dito antes.', 'Certa: "por isso" retoma a ação dos golpistas e tira dela uma conclusão.'),
  ('concessão.', 'Concessão seria "embora", "ainda que".'),
  ('condição.', 'Condição seria "se", "caso".'),
  ('finalidade.', 'Finalidade seria "para que", "a fim de que".'),
  ('comparação.', 'Comparação seria "como", "assim como".')],
  '"Por isso" = "por esse motivo": conclui a partir da frase anterior (os golpistas exploram a pressa).', hab='interpretar texto')
Q(PT, 'Coesão e conectores', T + 'No trecho "onde o atendimento humano ganha novo valor", o termo "onde" refere-se a', [
  ('"espaço de orientação", isto é, à agência física.', 'Certa: "transformou-se em espaço de orientação, onde…".'),
  ('"o celular".', 'O celular aparece no início do texto, longe desse trecho.'),
  ('"a tecnologia".', 'Não é a tecnologia que ganha atendimento humano.'),
  ('"a fraude".', 'A fraude não é lugar de atendimento.'),
  ('"um cliente bem informado".', '"Onde" retoma lugar; o cliente não é lugar.')],
  '"Onde" retoma o lugar mencionado antes dele: o espaço de orientação em que a agência se transformou.', hab='interpretar texto')
Q(PT, 'Coesão e conectores', T + 'No trecho "investem em educação financeira, pois sabem que um cliente bem informado é a primeira barreira contra a fraude", a palavra "pois" pode ser substituída, sem prejuízo do sentido, por', [
  ('porque.', 'Certa: "pois", antes da oração, explica o motivo (= porque).'),
  ('portanto.', '"Portanto" é conclusivo; inverteria a relação.'),
  ('embora.', '"Embora" é concessivo.'),
  ('contudo.', '"Contudo" é adversativo.'),
  ('caso.', '"Caso" é condicional.')],
  'O "pois" introduz a razão do investimento: equivale a "porque".', hab='interpretar texto')
Q(PT, 'Ortografia (Acordo Ortográfico)', 'Está grafada de acordo com o Acordo Ortográfico vigente a palavra', [
  ('ideia.', 'Certa: paroxítona com ditongo tônico "ei" não leva acento (Base IX, 3).'),
  ('heróico.', 'Pela Base IX, 3, o ditongo "oi" tônico de paroxítona perdeu o acento: heroico.'),
  ('vôo.', 'Pela Base IX, 8, perdeu o circunflexo: voo.'),
  ('lêem.', 'Pela Base IX, 7, perdeu o circunflexo: leem.'),
  ('assembléia.', 'Pela Base IX, 3, perdeu o acento: assembleia.')],
  'Acordo Ortográfico, Base IX: sem acento nos ditongos tônicos "ei"/"oi" das paroxítonas (ideia, assembleia, heroico) e sem circunflexo em "oo" (voo) e em creem, deem, leem, veem.', hab='lembrar conceito')
Q(PT, 'Ortografia (Acordo Ortográfico)', 'Assinale a alternativa em que todas as palavras estão grafadas de acordo com o Acordo Ortográfico quanto ao uso do hífen.', [
  ('antirreligioso, micro-ondas, autoestrada', 'Certa: prefixo em vogal + "r" dobra o r; mesma vogal leva hífen; vogais diferentes juntam (Base XVI).'),
  ('anti-religioso, microondas, auto-estrada', 'As três estão erradas: antirreligioso, micro-ondas, autoestrada.'),
  ('antireligioso, micro-ondas, autoestrada', 'Antes de "r", o prefixo em vogal junta e DOBRA a consoante: antirreligioso.'),
  ('antirreligioso, microondas, autoestrada', 'Prefixo terminado na mesma vogal do segundo elemento leva hífen: micro-ondas.'),
  ('antirreligioso, micro-ondas, auto-estrada', 'Vogais diferentes se juntam sem hífen: autoestrada.')],
  'Base XVI: (1.b) mesma vogal → hífen (micro-onda, anti-ibérico); (2.a) prefixo em vogal + r/s → junta e dobra (antirreligioso, minissaia); (2.b) vogais diferentes → junta (autoestrada, extraescolar).', hab='lembrar conceito')
Q(PT, 'Ortografia (Acordo Ortográfico)', 'De acordo com o Acordo Ortográfico, o trema', [
  ('foi suprimido em palavras portuguesas ou aportuguesadas, mantendo-se em derivados de nomes próprios estrangeiros, como "mülleriano".', 'Certa: Base XIV e sua observação.'),
  ('continua obrigatório em palavras como "linguiça" e "frequente".', 'Foi suprimido nas palavras portuguesas: linguiça, frequente.'),
  ('passou a ser facultativo.', 'Não é facultativo: foi suprimido (Base XIV).'),
  ('foi suprimido também em nomes próprios estrangeiros e seus derivados.', 'A observação da Base XIV mantém o trema nesses casos (Müller, mülleriano).'),
  ('permanece nas palavras em que o "u" é pronunciado, como "tranquilo".', 'Mesmo com o "u" pronunciado, o trema caiu: tranquilo.')],
  'Base XIV: o trema é inteiramente suprimido em palavras portuguesas ou aportuguesadas; fica só em derivados de nomes próprios estrangeiros (hübneriano, mülleriano).', hab='lembrar conceito')
Q(PT, 'Ortografia (Acordo Ortográfico)', 'Assinale a frase escrita de acordo com o Acordo Ortográfico vigente.', [
  ('Os clientes leem o contrato e creem nas condições oferecidas.', 'Certa: leem e creem sem circunflexo (Base IX, 7).'),
  ('Os clientes lêem o contrato antes de assinar.', 'Lêem perdeu o circunflexo: leem.'),
  ('O vôo para Vitória atrasou uma hora.', 'Vôo perdeu o circunflexo: voo.'),
  ('A assembléia dos acionistas aprovou as contas.', 'Assembléia perdeu o acento: assembleia.'),
  ('O atendente foi heróico durante a pane do sistema.', 'Heróico perdeu o acento: heroico.')],
  'Base IX, 7: sem circunflexo em creem, deem, leem, veem; Base IX, 3 e 8: assembleia, heroico, voo.', hab='lembrar conceito')

# ============================ MATEMÁTICA E RL (10) ============================
assert F(120, 100) * F(80, 100) == F(96, 100)
Q(MAT, 'Porcentagem', 'O preço de um serviço subiu 20% e, no mês seguinte, o novo preço teve desconto de 20%. Em relação ao preço inicial, o preço final ficou', [
  ('*4% menor.', 'Certa: 1,20 × 0,80 = 0,96 → 4% a menos.'),
  ('2% menor.', 'Não sai da conta: 1,20 × 0,80 = 0,96.'),
  ('igual.', 'Os 20% de desconto incidem sobre um valor maior; não se anulam.'),
  ('2% maior.', 'O resultado é menor que o inicial.'),
  ('4% maior.', 'O sinal está trocado: 0,96 é 4% a MENOS.')],
  'Aumentos e descontos sucessivos se MULTIPLICAM: 1,20 × 0,80 = 0,96, ou seja, 4% abaixo do preço inicial.', 'Fator de aumento 1 + p; de desconto 1 − p; sucessivos multiplicam.', numerica=True)
partes = [F(9000 * k, 9) for k in (2, 3, 4)]; assert partes == [2000, 3000, 4000]
Q(MAT, 'Razão e proporção', 'Uma bonificação de R$ 9.000,00 será dividida entre três equipes em partes diretamente proporcionais a 2, 3 e 4. A maior parte será de', [
  ('R$ 3.000,00.', 'É a parte proporcional a 3.'),
  ('R$ 3.500,00.', 'Não corresponde a nenhuma parte: 9.000 ÷ 9 = 1.000 por unidade.'),
  ('*R$ 4.000,00.', 'Certa: 9.000 ÷ (2 + 3 + 4) = 1.000; 4 × 1.000 = 4.000.'),
  ('R$ 4.500,00.', 'É a metade do total, não a parte proporcional a 4.'),
  ('R$ 6.000,00.', 'Seria 2/3 do total.')],
  'Some as partes (2 + 3 + 4 = 9), ache o valor de 1 parte (1.000) e multiplique: a maior é 4 × 1.000.', numerica=True)
assert F(3, 4) * F(2, 3) * 2400 == 1200
Q(MAT, 'Problemas com frações', 'Um cliente pagou 1/4 de uma dívida e, depois, 1/3 do que restava, ficando ainda com R$ 1.200,00 a pagar. O valor inicial da dívida era', [
  ('R$ 1.800,00.', 'Seria se o que resta fosse 2/3 da dívida.'),
  ('R$ 2.000,00.', 'Não fecha: 2.000 × 3/4 × 2/3 = 1.000.'),
  ('*R$ 2.400,00.', 'Certa: resta 3/4 × 2/3 = 1/2 da dívida; 1.200 × 2 = 2.400.'),
  ('R$ 2.700,00.', 'Não fecha: 2.700 × 1/2 = 1.350.'),
  ('R$ 3.600,00.', 'Tirou 1/3 da dívida inteira, e não do que restava.')],
  'Depois de pagar 1/4, restam 3/4; pagando 1/3 disso, restam 2/3 de 3/4 = 1/2 da dívida. Se 1/2 = 1.200, a dívida era 2.400.', numerica=True)
r = F(480) * F(4, 6) * F(6, 8) * F(9, 5); assert r == 432
assert F(480) * F(4, 6) * F(6, 8) == 240 and F(480) * F(4, 6) * F(9, 5) == 576 and F(480) * F(6, 8) * F(9, 5) == 648 and F(480) * F(9, 5) == 864
Q(MAT, 'Regra de três composta', 'Seis atendentes, trabalhando 8 horas por dia, atendem 480 clientes em 5 dias. Mantido o mesmo ritmo, quatro atendentes, trabalhando 6 horas por dia, atendem em 9 dias', [
  ('240 clientes.', 'Esqueceu de aumentar pelos dias (de 5 para 9).'),
  ('*432 clientes.', 'Certa: 480 × 4/6 × 6/8 × 9/5 = 432.'),
  ('576 clientes.', 'Esqueceu de reduzir pelas horas (de 8 para 6).'),
  ('648 clientes.', 'Esqueceu de reduzir pelos atendentes (de 6 para 4).'),
  ('864 clientes.', 'Só aplicou os dias; menos atendentes e menos horas atendem MENOS.')],
  'Todas as grandezas são diretas com o número de clientes: menos atendentes (×4/6), menos horas (×6/8), mais dias (×9/5). 480 × 4/6 × 6/8 × 9/5 = 432.', 'Na composta, decida o sentido de cada grandeza em relação à pedida, uma por vez.', numerica=True)
Q(MAT, 'Negação e quantificadores', 'A negação lógica de "Todos os clientes leram o contrato" é', [
  ('Algum cliente não leu o contrato.', 'Certa: basta um que não tenha lido para negar o "todos".'),
  ('Nenhum cliente leu o contrato.', '"Nenhum" é forte demais: nega mais do que o necessário.'),
  ('Todos os clientes não leram o contrato.', 'Equivale a "nenhum"; não é a negação.'),
  ('Algum cliente leu o contrato.', 'É compatível com a frase original; não a nega.'),
  ('Todos os contratos foram lidos por algum cliente.', 'Muda o sentido; não é negação.')],
  'A negação de "todo A é B" é "algum A não é B".', '~(todo A é B) = algum A não é B; ~(algum A é B) = nenhum A é B.', hab='identificar exceção ou pegadinha')
# argumento: p→q, ~q ⊢ ~p (verifica por força bruta)
val = lambda f: all(f(p, q) for p, q in itertools.product([True, False], repeat=2) if ((not p) or q) and not q)
assert val(lambda p, q: not p) and not val(lambda p, q: p) and not val(lambda p, q: q)
Q(MAT, 'Argumentos válidos', 'Considere as premissas: "Se o pagamento foi aprovado, então o produto foi enviado" e "O produto não foi enviado". Conclui-se corretamente que', [
  ('o pagamento não foi aprovado.', 'Certa: modus tollens (se p → q e não q, então não p).'),
  ('o pagamento foi aprovado.', 'Se fosse aprovado, o produto teria sido enviado: contradiz a 2ª premissa.'),
  ('o produto será enviado amanhã.', 'Nada nas premissas permite concluir isso.'),
  ('o pagamento foi aprovado, mas o produto se perdeu.', 'Contradiz a 1ª premissa.'),
  ('nada se pode concluir sobre o pagamento.', 'Com "não q", conclui-se "não p" (modus tollens).')],
  'p → q e ~q: se p fosse verdadeira, q também seria. Logo ~p.', 'Válidos: modus ponens (p → q, p ⊢ q) e modus tollens (p → q, ~q ⊢ ~p).')
from math import comb
assert comb(7, 3) == 35 and 7 * 6 * 5 == 210 and comb(7, 2) == 21
Q(MAT, 'Contagem', 'De um grupo de 7 funcionários, serão escolhidos 3 para formar uma comissão, sem cargos distintos. O número de comissões diferentes é', [
  ('21.', 'É C(7, 2): escolheu 2, e não 3.'),
  ('*35.', 'Certa: a ordem não importa: C(7, 3) = 7 × 6 × 5 ÷ 6 = 35.'),
  ('42.', 'Não sai de combinação nem de arranjo de 7 tomados 3 a 3.'),
  ('120.', 'Seria 5!, sem relação com a escolha.'),
  ('210.', 'É o arranjo 7 × 6 × 5: contaria a ordem, que aqui não importa.')],
  'Comissão sem cargos: a ordem não importa → combinação. C(7,3) = (7 × 6 × 5) ÷ (3 × 2 × 1) = 35.', 'Ordem importa → arranjo; não importa → combinação.', numerica=True)
seq = [3]; [seq.append(seq[-1] * 2 + 1) for _ in range(5)]; assert seq == [3, 7, 15, 31, 63, 127]
Q(MAT, 'Sequências', 'Na sequência 3, 7, 15, 31, 63, …, o próximo termo é', [
  ('95.', 'Somou 32 (a última diferença); as diferenças dobram.'),
  ('115.', 'Não segue a regra.'),
  ('126.', 'Dobrou, mas esqueceu de somar 1.'),
  ('*127.', 'Certa: cada termo é o anterior × 2 + 1 (63 × 2 + 1 = 127).'),
  ('128.', 'Dobrou e somou 2.')],
  'Regra: dobrar e somar 1 (as diferenças 4, 8, 16, 32 dobram; a próxima é 64: 63 + 64 = 127).', numerica=True)
from math import lcm
assert lcm(12, 18, 30) == 180
Q(MAT, 'MDC e MMC', 'Três máquinas de uma agência passam por revisão a cada 12, 18 e 30 dias, respectivamente. Se as três foram revisadas hoje, voltarão a ser revisadas juntas, pela primeira vez, daqui a', [
  ('60 dias.', 'É o MMC de 12 e 30 apenas; 60 não é múltiplo de 18.'),
  ('90 dias.', 'É o MMC de 18 e 30; 90 não é múltiplo de 12.'),
  ('120 dias.', 'Não é múltiplo de 18.'),
  ('*180 dias.', 'Certa: MMC(12, 18, 30) = 2² × 3² × 5 = 180.'),
  ('360 dias.', 'É múltiplo comum, mas não o MENOR.')],
  'Encontro de ciclos = MMC. 12 = 2²·3; 18 = 2·3²; 30 = 2·3·5 → MMC = 2²·3²·5 = 180.', '"Voltar a coincidir" pede MMC; "dividir em partes iguais, o maior possível" pede MDC.', numerica=True)
assert F(40, 100) * F(25, 100) == F(10, 100)
Q(MAT, 'Porcentagem', 'Em uma agência, 40% dos clientes têm cartão de crédito e, desses, 25% usaram o crédito rotativo no último mês. Em relação ao total de clientes da agência, os que usaram o rotativo correspondem a', [
  ('*10%.', 'Certa: 25% de 40% = 0,25 × 0,40 = 0,10.'),
  ('15%.', 'Subtraiu 25 de 40.'),
  ('25%.', 'É a parte dos que têm cartão, não do total.'),
  ('40%.', 'É a parte que tem cartão.'),
  ('65%.', 'Somou as porcentagens.')],
  'Porcentagem de porcentagem multiplica: 25% × 40% = 10% do total.', numerica=True)

# ============================ ATUALIDADES (5) ============================
Q(ATU, 'Fintechs de crédito', 'Conforme a Resolução CMN nº 5.050/2022, as sociedades de crédito direto (SCD)', [
  ('realizam empréstimos e financiamentos exclusivamente por meio de plataforma eletrônica, com recursos de capital próprio ou de repasses do BNDES.', 'Certa: art. 7º, com a redação da Res. CMN 5.159/2024.'),
  ('podem captar depósitos à vista do público.', 'O art. 7º limita a origem dos recursos a capital próprio ou repasses do BNDES.'),
  ('funcionam sem autorização do Banco Central do Brasil.', 'O funcionamento depende de autorização do BCB (art. 5º).'),
  ('podem ser constituídas como sociedades limitadas.', 'Devem ser sociedades anônimas (art. 3º).'),
  ('não são instituições financeiras.', 'O art. 3º diz que SÃO instituições financeiras.')],
  'SCD: instituição financeira, S.A., autorizada pelo BCB; empresta por plataforma eletrônica com capital próprio (ou repasses do BNDES).', 'SCD empresta dinheiro próprio; SEP só aproxima credores e devedores (peer-to-peer).')
Q(ATU, 'Fintechs de crédito', 'Sobre a sociedade de empréstimo entre pessoas (SEP), regulada pela Resolução CMN nº 5.050/2022, é correto afirmar que', [
  ('é vedado a ela realizar operações de empréstimo e de financiamento com recursos próprios.', 'Certa: art. 22, I.'),
  ('não é considerada instituição financeira.', 'A SEP é instituição financeira, constituída como S.A. (art. 11).'),
  ('funciona sem autorização do Banco Central do Brasil.', 'Depende de autorização do BCB (art. 13).'),
  ('pode transferir recursos aos devedores antes de os credores disponibilizarem esses recursos.', 'É vedado (art. 22, V).'),
  ('pode remunerar-se aplicando, em seu benefício, os recursos das operações que intermedeia.', 'É vedado remunerar ou utilizar em seu benefício esses recursos (art. 22, IV).')],
  'A SEP é a plataforma peer-to-peer: aproxima credores e devedores e não empresta dinheiro próprio.', 'SCD empresta dinheiro próprio; SEP só aproxima credores e devedores.', hab='lembrar conceito')
Q(ATU, 'Pix', 'Segundo o Regulamento do Pix (anexo à Resolução BCB nº 1/2020, com a redação da Resolução BCB nº 402/2024), o Pix Automático consiste no serviço de pagamento em que', [
  ('o prestador de serviços do usuário pagador inicia um Pix a partir da conta desse usuário, em razão do recebimento periódico de instruções de pagamento do recebedor, com autorização prévia e específica do pagador.', 'Certa: art. 11-Q.'),
  ('o usuário recebedor saca recursos diretamente da conta do pagador, sem autorização.', 'O Pix Automático depende da autorização do pagador (jornada de autorização).'),
  ('o pagamento é feito em espécie em estabelecimento comercial.', 'Isso descreve o Pix Saque/Troco, não o Pix Automático.'),
  ('o usuário agenda manualmente cada pagamento, mês a mês.', 'Isso é o Pix Agendado comum, produto diferente.'),
  ('a transação só pode ocorrer em dias úteis, no horário bancário.', 'Nada no produto limita a dias úteis.')],
  'Pix Automático (art. 11-Q): pagamentos recorrentes iniciados pelo prestador do pagador, a partir de instruções periódicas do recebedor, depois de o pagador autorizar.', hab='lembrar conceito')
Q(ATU, 'Open Finance', 'No Open Finance (Resolução Conjunta BCB/CMN nº 1/2020), a revogação do consentimento dado pelo cliente para o compartilhamento de dados', [
  ('deve ser possível a qualquer tempo, mediante solicitação do cliente, ao menos pelo mesmo canal em que foi concedido, se ainda existente.', 'Certa: art. 15, caput e § 1º.'),
  ('só pode ocorrer ao final do prazo do compartilhamento.', 'O art. 15 garante a revogação "a qualquer tempo".'),
  ('depende de autorização da instituição que detém os dados.', 'Depende só da solicitação do cliente.'),
  ('pode ser proposta livremente ao cliente pela instituição transmissora, para reter seus dados.', 'É vedado propor a revogação, salvo suspeita justificada de fraude (§ 2º).'),
  ('exige o comparecimento do cliente a uma agência.', 'O procedimento deve ser seguro, ágil e conveniente, ao menos pelo canal onde foi dado.')],
  'O cliente é dono da decisão: consente (manifestação livre, informada, prévia e inequívoca) e revoga quando quiser.', hab='lembrar conceito')
Q(ATU, 'Open Finance', 'Para os fins da Resolução Conjunta BCB/CMN nº 1/2020 (Open Finance), o consentimento é definido como a manifestação', [
  ('livre, informada, prévia e inequívoca de vontade, feita por meio eletrônico, pela qual o cliente concorda com o compartilhamento para finalidades determinadas.', 'Certa: art. 2º, VIII.'),
  ('tácita do cliente, presumida quando ele não se opõe ao compartilhamento.', 'Não há consentimento tácito: deve ser prévio e inequívoco.'),
  ('verbal do cliente ao gerente, registrada em ata.', 'É feita por meio eletrônico.'),
  ('genérica, válida para qualquer finalidade futura.', 'É para finalidades determinadas.'),
  ('da instituição receptora, dispensada a do cliente.', 'Quem consente é o cliente.')],
  'Art. 2º, VIII: livre, informada, prévia e inequívoca, por meio eletrônico, para finalidades determinadas.', hab='lembrar conceito')

# ============================ ÉTICA, COMPLIANCE E ESG (5) ============================
Q(ETI, 'Compliance (Res. CMN 4.595)', 'Nos termos da Resolução CMN nº 4.595/2017, a política de conformidade (compliance) das instituições financeiras deve ser aprovada', [
  ('pelo conselho de administração.', 'Certa: art. 4º.'),
  ('pela auditoria interna.', 'A auditoria interna nem pode abrigar a função de conformidade (art. 6º).'),
  ('previamente pelo Banco Central do Brasil.', 'A norma não exige aprovação prévia do BCB.'),
  ('pela ouvidoria.', 'A ouvidoria não aprova a política.'),
  ('pelos gerentes de cada agência.', 'A aprovação é do conselho de administração.')],
  'Art. 4º: a política de conformidade deve ser aprovada pelo conselho de administração (nas cooperativas, também pela assembleia geral).', hab='lembrar conceito')
Q(ETI, 'Compliance (Res. CMN 4.595)', 'De acordo com a Resolução CMN nº 4.595/2017, a unidade responsável pela função de conformidade, quando constituída, deve', [
  ('estar integralmente segregada da atividade de auditoria interna.', 'Certa: art. 6º.'),
  ('ser subordinada à auditoria interna.', 'O art. 6º exige segregação integral da auditoria interna.'),
  ('ser obrigatoriamente terceirizada.', 'A norma não obriga terceirizar.'),
  ('acumular a função de ouvidoria.', 'A norma não prevê essa acumulação.'),
  ('atuar apenas quando provocada pelo Banco Central.', 'Ela testa e avalia a aderência de forma permanente (art. 7º).')],
  'Art. 6º: unidade de conformidade integralmente segregada da auditoria interna. Quem testa a regra não pode ser quem audita.', hab='lembrar conceito')
Q(ETI, 'Compliance (Res. CMN 4.595)', 'A Resolução CMN nº 4.595/2017, que trata da política de conformidade, NÃO se aplica', [
  ('às administradoras de consórcio.', 'Certa: art. 1º, parágrafo único (também as instituições de pagamento).'),
  ('aos bancos múltiplos.', 'São instituições financeiras: a norma se aplica.'),
  ('aos bancos comerciais.', 'São instituições financeiras: a norma se aplica.'),
  ('às caixas econômicas.', 'São instituições financeiras: a norma se aplica.'),
  ('às sociedades de crédito, financiamento e investimento.', 'São instituições financeiras: a norma se aplica.')],
  'Art. 1º, parágrafo único: a norma não se aplica às administradoras de consórcio e às instituições de pagamento.', hab='identificar exceção ou pegadinha')
Q(ETI, 'Anticorrupção (Lei 12.846)', 'A Lei nº 12.846/2013 (Lei Anticorrupção) dispõe sobre a responsabilização de pessoas jurídicas por atos contra a administração pública, nacional ou estrangeira, de natureza', [
  ('objetiva, nos âmbitos administrativo e civil.', 'Certa: arts. 1º e 2º.'),
  ('subjetiva, dependendo de prova de dolo dos dirigentes.', 'A responsabilidade é OBJETIVA.'),
  ('exclusivamente penal.', 'É administrativa e civil.'),
  ('objetiva, mas apenas por atos contra a administração pública nacional.', 'Alcança também a administração pública estrangeira.'),
  ('subjetiva e limitada às pessoas físicas.', 'A lei trata de pessoas JURÍDICAS, de forma objetiva.')],
  'Arts. 1º e 2º: pessoas jurídicas respondem objetivamente, nos âmbitos administrativo e civil, por atos lesivos praticados em seu interesse ou benefício.', hab='lembrar conceito')
Q(ETI, 'Anticorrupção (Lei 12.846)', 'Na aplicação das sanções previstas na Lei nº 12.846/2013, será levada em consideração, entre outros fatores,', [
  ('a existência de mecanismos e procedimentos internos de integridade, auditoria e incentivo à denúncia de irregularidades.', 'Certa: art. 7º, VIII (o programa de integridade).'),
  ('a filiação partidária dos dirigentes.', 'Não está entre os fatores do art. 7º.'),
  ('o faturamento das empresas concorrentes.', 'Não está entre os fatores do art. 7º.'),
  ('a localização da sede da pessoa jurídica.', 'Não está entre os fatores do art. 7º.'),
  ('a opinião pública sobre o caso.', 'Não está entre os fatores do art. 7º.')],
  'Art. 7º, VIII: integridade, auditoria, canal de denúncia e aplicação efetiva de códigos de ética e de conduta pesam na dosagem da sanção.', 'Programa de integridade (compliance) não afasta a responsabilidade, mas pesa na sanção.', hab='lembrar conceito')

# ============================ CONHECIMENTOS BANCÁRIOS (15) ============================
Q(BAN, 'Sistema Financeiro Nacional', 'Nos termos da Lei nº 4.595/1964, consideram-se instituições financeiras as pessoas jurídicas', [
  ('públicas ou privadas que tenham como atividade principal ou acessória a coleta, intermediação ou aplicação de recursos financeiros próprios ou de terceiros.', 'Certa: art. 17, caput.'),
  ('exclusivamente privadas que captem depósitos à vista.', 'O art. 17 inclui públicas e privadas, e não exige depósito à vista.'),
  ('públicas federais que emitam moeda.', 'Emitir moeda é competência do BCB; não define instituição financeira.'),
  ('cuja única atividade seja a concessão de crédito rural.', 'O art. 17 fala em atividade principal OU acessória, de forma ampla.'),
  ('que mantenham conta em banco para pagar fornecedores.', 'Manter conta não é atividade de intermediação financeira.')],
  'Art. 17: coleta, intermediação ou aplicação de recursos financeiros próprios ou de terceiros, como atividade principal ou acessória (e a custódia de valor de propriedade de terceiros).', hab='lembrar conceito')
Q(BAN, 'Sistema Financeiro Nacional', 'O Conselho Monetário Nacional (CMN) é integrado, nos termos da Lei nº 9.069/1995, por', [
  ('Ministro da Fazenda, que o preside, Ministro do Planejamento e Orçamento e Presidente do Banco Central do Brasil.', 'Certa: art. 8º (redação da Lei 14.600/2023).'),
  ('Presidente da República, Ministro da Fazenda e Presidente do Banco Central do Brasil.', 'O Presidente da República não integra o CMN.'),
  ('Ministro da Fazenda, Presidente do Banco Central do Brasil e Presidente da CVM.', 'A CVM não integra o CMN.'),
  ('Ministro da Fazenda, Presidente do BNDES e Presidente do Banco do Brasil.', 'BNDES e Banco do Brasil não integram o CMN.'),
  ('Presidente do Banco Central do Brasil, que o preside, e os diretores do Banco Central.', 'Quem preside é o Ministro da Fazenda.')],
  'CMN = Fazenda (preside) + Planejamento e Orçamento + Presidente do BCB.', hab='lembrar conceito')
Q(BAN, 'Mercado de capitais', 'Segundo a Lei nº 6.385/1976, NÃO são valores mobiliários sujeitos ao regime dessa lei', [
  ('os títulos da dívida pública federal, estadual ou municipal.', 'Certa: art. 2º, § 1º, I (excluídos do regime).'),
  ('as ações.', 'São valores mobiliários (art. 2º, I).'),
  ('as debêntures.', 'São valores mobiliários (art. 2º, I).'),
  ('as notas comerciais.', 'São valores mobiliários (art. 2º, VI).'),
  ('as cotas de fundos de investimento em valores mobiliários.', 'São valores mobiliários (art. 2º, V).')],
  'Art. 2º, § 1º: ficam fora do regime da Lei 6.385 os títulos da dívida pública e os títulos cambiais de responsabilidade de instituição financeira (exceto debêntures).', hab='identificar exceção ou pegadinha')
Q(BAN, 'Mercado de capitais', 'Entre as atividades que a Lei nº 6.385/1976 disciplina e fiscaliza, está', [
  ('a auditoria das companhias abertas.', 'Certa: art. 1º, VII.'),
  ('a emissão de papel-moeda.', 'Não está no art. 1º; emitir moeda é com o BCB (Lei 4.595, art. 10).'),
  ('a concessão de crédito rural.', 'Não está no art. 1º da Lei 6.385.'),
  ('a fiscalização das seguradoras.', 'Não está no art. 1º da Lei 6.385.'),
  ('a fixação da remuneração da poupança.', 'Não está no art. 1º; a poupança segue a Lei 8.177.')],
  'Art. 1º da Lei 6.385 (a lei da CVM): emissão e distribuição, negociação e intermediação de valores mobiliários e derivativos, bolsas, administração de carteiras e custódia, auditoria das companhias abertas, consultoria e análise.', hab='lembrar conceito')
Q(BAN, 'Fundo Garantidor de Créditos', 'Um cliente quer aplicar recursos apenas em produtos cobertos pela garantia ordinária do Fundo Garantidor de Créditos (FGC). Segundo o regulamento do FGC (Anexo II da Resolução nº 4.222/2013), NÃO atende a essa exigência', [
  ('a aplicação em cotas de fundo de investimento.', 'Certa: § 2º do art. 2º exclui as cotas de fundos de investimento.'),
  ('o depósito de poupança.', 'Coberto (art. 2º, II).'),
  ('o CDB, que é depósito a prazo.', 'Coberto: depósitos a prazo, com ou sem certificado (art. 2º, III).'),
  ('a letra de crédito imobiliário (LCI).', 'Coberta (art. 2º, VIII).'),
  ('a letra de câmbio.', 'Coberta (art. 2º, V).')],
  'Cobertos (art. 2º): depósitos à vista e a prazo (CDB/RDB), poupança, letras de câmbio, imobiliárias, hipotecárias, LCI, LCA e certas compromissadas. Cotas de fundos ficam fora (§ 2º).', hab='identificar exceção ou pegadinha')
g = F(min(250000, 600000), 3); assert round(float(g), 2) == 83333.33
Q(BAN, 'Fundo Garantidor de Créditos', 'Uma conta conjunta com três titulares tem saldo de R$ 600.000,00 em uma instituição que sofreu intervenção. Pelo regulamento do FGC (Anexo II da Resolução nº 4.222/2013), a garantia devida a cada titular, considerada apenas essa conta, é de', [
  ('R$ 50.000,00.', 'Não sai da regra.'),
  ('*R$ 83.333,33.', 'Certa: limite de R$ 250.000 ÷ 3 titulares.'),
  ('R$ 200.000,00.', 'É o saldo dividido por 3, sem aplicar o limite.'),
  ('R$ 250.000,00.', 'É o limite inteiro; na conta conjunta ele é dividido entre os titulares.'),
  ('R$ 600.000,00.', 'O FGC não garante o saldo inteiro: há limite.')],
  'Art. 2º, § 4º, V: na conta conjunta, a garantia é de R$ 250.000 (ou o saldo, se menor), dividida pelo número de titulares: 250.000 ÷ 3 = 83.333,33.', numerica=True)
Q(BAN, 'Prevenção à lavagem de dinheiro', 'Pela Circular BCB nº 3.978/2020, é considerado pessoa exposta politicamente (PEP)', [
  ('o prefeito de um município.', 'Certa: art. 27, § 1º, VIII.'),
  ('o diretor-presidente de uma grande empresa privada nacional.', 'Cargo privado não está no rol do art. 27.'),
  ('o médico de um hospital público municipal.', 'Não está no rol do art. 27.'),
  ('o advogado de um partido político.', 'O rol inclui presidentes e tesoureiros nacionais de partidos, não advogados.'),
  ('o professor de uma universidade federal.', 'Não está no rol do art. 27.')],
  'Art. 27, § 1º, VIII: prefeitos, vereadores, secretários municipais e presidentes de entidades da administração indireta municipal, entre outros. Cargo de direção em empresa PRIVADA não torna ninguém PEP.', hab='identificar exceção ou pegadinha')
Q(BAN, 'Prevenção à lavagem de dinheiro', 'Às instituições que deixarem de cumprir as obrigações dos arts. 10 e 11 da Lei nº 9.613/1998 (cadastro, registros e comunicações) poderão ser aplicadas, cumulativamente ou não, as sanções de', [
  ('advertência; multa; inabilitação temporária de administradores; e cassação ou suspensão da autorização para funcionamento.', 'Certa: art. 12, I a IV.'),
  ('advertência, apenas.', 'O art. 12 prevê quatro sanções, não só advertência.'),
  ('multa sem qualquer limite de valor.', 'A multa tem limites (art. 12, II).'),
  ('prisão dos administradores, decretada pelo Banco Central.', 'O art. 12 trata de sanções administrativas; não prevê prisão.'),
  ('intervenção automática do Coaf na instituição.', 'Não há essa sanção no art. 12.')],
  'Art. 12 da Lei 9.613: advertência; multa (limitada); inabilitação temporária de até 10 anos para administradores; cassação ou suspensão da autorização.', hab='lembrar conceito')
Q(BAN, 'Prevenção à lavagem de dinheiro', 'Ao identificar uma operação com sérios indícios de lavagem de dinheiro, a instituição financeira, nos termos do art. 11 da Lei nº 9.613/1998, deve comunicá-la ao Coaf', [
  ('abstendo-se de dar ciência do ato a qualquer pessoa, inclusive ao cliente a que se refira a informação.', 'Certa: art. 11, II.'),
  ('e avisar o cliente, para que ele se defenda.', 'É vedado dar ciência a qualquer pessoa, inclusive ao cliente.'),
  ('somente depois de concluída a operação e com autorização do cliente.', 'Comunica-se a proposta ou a realização, sem autorização do cliente.'),
  ('apenas se o valor superar R$ 1.000.000,00.', 'A comunicação por suspeita não depende de valor mínimo.'),
  ('por meio de publicação em jornal de grande circulação.', 'A comunicação é sigilosa.')],
  'Art. 11, II: comunicar ao Coaf, sem dar ciência a ninguém, nem ao cliente.', hab='lembrar conceito')
Q(BAN, 'Garantias', 'Sobre as garantias nas operações de crédito, segundo o Código Civil, é correto afirmar que', [
  ('a fiança pode ser de valor inferior ao da obrigação principal e contraída em condições menos onerosas.', 'Certa: art. 823.'),
  ('é permitido o aval parcial em título de crédito.', 'É vedado o aval parcial (art. 897, parágrafo único).'),
  ('a fiança deve ser sempre do mesmo valor da obrigação principal.', 'Pode ser inferior (art. 823).'),
  ('a propriedade fiduciária do Código Civil recai sobre coisa imóvel fungível.', 'Recai sobre coisa MÓVEL INFUNGÍVEL (art. 1.361).'),
  ('a cessão de crédito vale perante o devedor mesmo sem notificação.', 'Sem notificação, não tem eficácia em relação ao devedor (art. 290).')],
  'Fiança pode ser menor (CC 823); aval parcial é vedado (CC 897, p.u.); propriedade fiduciária do CC = coisa móvel infungível (CC 1.361); cessão só vale para o devedor depois de notificada (CC 290).', hab='identificar exceção ou pegadinha')
Q(BAN, 'Garantias', 'Um banco cedeu a outra instituição um crédito que tinha contra um cliente. Antes de saber da cessão, o cliente pagou a dívida ao banco (credor primitivo). Pelo Código Civil, o cliente', [
  ('fica desobrigado.', 'Certa: art. 292.'),
  ('deve pagar novamente ao novo credor.', 'O art. 292 desobriga quem pagou antes de conhecer a cessão.'),
  ('responde solidariamente com o banco cedente.', 'Não há essa solidariedade.'),
  ('tem o pagamento anulado de pleno direito.', 'O pagamento vale e o desobriga.'),
  ('só se libera com autorização judicial.', 'A liberação decorre da lei, sem juiz.')],
  'Art. 292: fica desobrigado o devedor que, antes de ter conhecimento da cessão, paga ao credor primitivo. O novo credor acerta com o cedente.', hab='aplicar regra')
Q(BAN, 'Produtos bancários', 'Pela Lei nº 4.829/1965, os financiamentos rurais classificam-se, quanto à finalidade, em crédito de', [
  ('custeio, investimento, comercialização e industrialização de produtos agropecuários.', 'Certa: art. 9º, I a IV.'),
  ('custeio, consumo pessoal do produtor, exportação e seguro.', 'Consumo pessoal, exportação e seguro não estão no art. 9º.'),
  ('investimento e comercialização, apenas.', 'Faltam custeio e industrialização.'),
  ('custeio e capital de giro de empresas urbanas.', 'Empresas urbanas não são objeto do crédito rural.'),
  ('habitação rural, apenas.', 'Não é uma das finalidades do art. 9º.')],
  'Art. 9º: custeio (despesas do ciclo), investimento (bens de vários ciclos), comercialização (pós-colheita) e industrialização (por cooperativas ou pelo produtor no imóvel rural).', hab='lembrar conceito')
Q(BAN, 'Instituições de pagamento', 'Sobre as instituições de pagamento, nos termos da Lei nº 12.865/2013, é correto afirmar que', [
  ('é vedada a elas a realização de atividades privativas de instituições financeiras.', 'Certa: art. 6º, § 2º.'),
  ('são instituições financeiras por definição legal.', 'A lei as define à parte e veda atividades privativas de IFs.'),
  ('não podem emitir instrumentos de pagamento.', 'Emitir instrumento de pagamento está entre suas atividades (art. 6º, III).'),
  ('não podem manter recursos em conta de pagamento.', 'Gerir conta de pagamento está entre suas atividades (art. 6º, III).'),
  ('não integram arranjos de pagamento.', 'Por definição, aderem a um ou mais arranjos (art. 6º, III).')],
  'IP (art. 6º, III): adere a arranjos e presta serviços de pagamento (conta de pagamento, emissão de instrumento, moeda eletrônica…). O § 2º veda atividades privativas de instituições financeiras.', hab='lembrar conceito')
Q(BAN, 'Sigilo bancário', 'Nos termos da Lei Complementar nº 105/2001, NÃO constitui violação do dever de sigilo a revelação de informações sigilosas', [
  ('com o consentimento expresso dos interessados.', 'Certa: art. 1º, § 3º.'),
  ('com o consentimento tácito do cliente, presumido pelo silêncio.', 'O consentimento tem de ser EXPRESSO.'),
  ('a pedido de qualquer pessoa que comprove interesse comercial.', 'Não é hipótese do § 3º.'),
  ('em redes sociais, quando o cliente for figura pública.', 'Não é hipótese do § 3º.'),
  ('a empresas de marketing, para oferta de produtos.', 'Não é hipótese do § 3º.')],
  'Art. 1º, § 3º: não viola o sigilo, entre outros, a troca de informações entre instituições para cadastro, o fornecimento de cadastro de inadimplentes a entidades de proteção ao crédito, a comunicação de ilícitos às autoridades e a revelação com consentimento EXPRESSO.', hab='identificar exceção ou pegadinha')
Q(BAN, 'Pix', 'Segundo o Regulamento do Pix (anexo à Resolução BCB nº 1/2020), as tarifas relacionadas às transações com finalidade de compra podem ser cobradas pelos participantes provedores de conta', [
  ('apenas dos usuários recebedores.', 'Certa: art. 87-D.'),
  ('apenas dos usuários pagadores.', 'Essa é a regra das transações com finalidade de TRANSFERÊNCIA (art. 87-C).'),
  ('igualmente de pagadores e recebedores.', 'O regulamento atribui a tarifa a um lado só.'),
  ('somente de pessoas naturais.', 'O art. 87-D não faz essa distinção.'),
  ('de nenhum usuário, porque o regulamento proíbe qualquer tarifa.', 'O regulamento admite tarifas, com regras de quem paga.')],
  'Compra: tarifa só do recebedor (art. 87-D). Transferência: só do pagador (art. 87-C). Observadas as vedações de regulamentação específica.', hab='lembrar conceito')

# ============================ MATEMÁTICA FINANCEIRA (5) ============================
Js = F(8000) * F(15, 1000) * 10; assert Js == 1200
Mc = 8000 * 1.015 ** 10; assert round(Mc, 2) == 9284.33
Q(MF, 'Juros simples', 'Um capital de R$ 8.000,00 foi aplicado a juros simples de 1,5% ao mês, durante 10 meses. O montante ao final do período foi de', [
  ('R$ 8.120,00.', 'Aplicou 1,5% só uma vez.'),
  ('*R$ 9.200,00.', 'Certa: J = 8.000 × 0,015 × 10 = 1.200; M = 9.200.'),
  ('R$ 9.284,33.', 'É o montante a juros COMPOSTOS.'),
  ('R$ 9.600,00.', 'Usou 2% ao mês.'),
  ('R$ 12.000,00.', 'Sem relação com a taxa dada.')],
  'Juros simples: J = C · i · n = 8.000 × 0,015 × 10 = 1.200. M = C + J = 9.200.', 'Simples: juros só sobre o capital inicial; composto: juros sobre juros.', numerica=True)
M2 = 10000 * 1.02 ** 3; assert round(M2, 2) == 10612.08 and round(10000 * 1.02 ** 4, 2) == 10824.32
Q(MF, 'Juros compostos', 'Um capital de R$ 10.000,00 foi aplicado a juros compostos de 2% ao mês, durante 3 meses. O montante obtido foi de', [
  ('R$ 10.200,00.', 'Aplicou a taxa de um mês só.'),
  ('R$ 10.600,00.', 'É o montante a juros SIMPLES.'),
  ('*R$ 10.612,08.', 'Certa: 10.000 × 1,02³ = 10.612,08.'),
  ('R$ 10.824,32.', 'São 4 meses de capitalização.'),
  ('R$ 11.200,00.', 'Usou 2% × 6.')],
  'M = C · (1 + i)ⁿ = 10.000 × 1,02³ = 10.000 × 1,061208 = 10.612,08.', numerica=True)
assert F(11, 10) ** 2 == F(121, 100)
Q(MF, 'Taxas equivalentes', 'No regime de juros compostos, a taxa anual equivalente a uma taxa de 10% ao semestre é de', [
  ('5%.', 'Dividiu por 2: o ano tem 2 semestres, a taxa anual é MAIOR.'),
  ('10%.', 'Repetiu a taxa semestral.'),
  ('20%.', 'Multiplicou por 2: isso é juros simples (taxa proporcional).'),
  ('*21%.', 'Certa: (1,10)² − 1 = 0,21.'),
  ('22%.', 'Não sai da conta.')],
  'Composto: (1 + i_ano) = (1 + i_sem)² → 1,10² = 1,21 → 21% ao ano.', 'Taxas equivalentes (compostos) vêm da potência; proporcionais (simples), da multiplicação.', numerica=True)
d = F(5000) * F(2, 100) * 3; assert d == 300
Q(MF, 'Desconto', 'Um título de R$ 5.000,00 foi descontado 3 meses antes do vencimento, com desconto comercial simples à taxa de 2% ao mês. O valor recebido foi de', [
  ('R$ 4.400,00.', 'Usou 4% ao mês.'),
  ('*R$ 4.700,00.', 'Certa: d = 5.000 × 0,02 × 3 = 300; 5.000 − 300 = 4.700.'),
  ('R$ 4.800,00.', 'Descontou só 2 meses.'),
  ('R$ 4.900,00.', 'Descontou só 1 mês.'),
  ('R$ 5.300,00.', 'Somou o desconto em vez de subtrair.')],
  'Desconto comercial (por fora): d = N · i · n = 5.000 × 0,02 × 3 = 300; valor líquido = 5.000 − 300 = 4.700.', numerica=True)
A = F(12000, 4); p1 = A + F(12000) * F(2, 100); assert A == 3000 and p1 == 3240
Q(MF, 'Sistemas de amortização', 'Um empréstimo de R$ 12.000,00 será pago em 4 prestações mensais pelo Sistema de Amortização Constante (SAC), com juros de 2% ao mês. O valor da primeira prestação é de', [
  ('R$ 3.000,00.', 'É só a amortização; faltaram os juros.'),
  ('R$ 3.060,00.', 'São os juros sobre a amortização, não sobre o saldo devedor.'),
  ('*R$ 3.240,00.', 'Certa: 3.000 de amortização + 240 de juros (2% de 12.000).'),
  ('R$ 3.360,00.', 'Juros de 3%.'),
  ('R$ 3.480,00.', 'Juros de 4%.')],
  'SAC: amortização constante = 12.000 ÷ 4 = 3.000; juros do 1º mês = 2% × 12.000 = 240; prestação = 3.240 (as seguintes caem).', 'SAC: amortização fixa, prestações decrescentes. Price: prestações fixas.', numerica=True)

# ============================ PROBABILIDADE E ESTATÍSTICA (5) ============================
mp = F(6 * 2 + 8 * 3 + 5 * 5, 10); assert mp == F(61, 10)
Q(EST, 'Média', 'Em uma avaliação, um funcionário obteve nota 6 (peso 2), nota 8 (peso 3) e nota 5 (peso 5). Sua média ponderada foi', [
  ('5,9.', 'Não sai da conta.'),
  ('*6,1.', 'Certa: (6·2 + 8·3 + 5·5) ÷ 10 = 61 ÷ 10.'),
  ('6,33 (aproximadamente).', 'É a média SIMPLES (19 ÷ 3), sem os pesos.'),
  ('6,5.', 'Não sai da conta.'),
  ('7,0.', 'Média de 6 e 8, ignorando a nota 5.')],
  'Média ponderada = soma (nota × peso) ÷ soma dos pesos = (12 + 24 + 25) ÷ 10 = 6,1.', numerica=True)
v = [12, 5, 9, 15, 7, 9, 20, 3]; sv = sorted(v); assert F(sv[3] + sv[4], 2) == 9 and F(sum(v), 8) == 10 and F(v[3] + v[4], 2) == 11
Q(EST, 'Mediana', 'Os valores, em milhares de reais, de oito contratos foram: 12, 5, 9, 15, 7, 9, 20 e 3. A mediana desses valores é', [
  ('7.', 'É o 3º valor ordenado: parou antes do meio.'),
  ('8.', 'Média de 7 e 9 (3º e 4º): pegou o par errado.'),
  ('*9.', 'Certa: ordenando (3, 5, 7, 9, 9, 12, 15, 20), os dois do meio são 9 e 9.'),
  ('10.', 'É a média (80 ÷ 8).'),
  ('11.', 'Média dos dois do meio da lista SEM ordenar (15 e 7).')],
  'Ordene e risque das pontas: sobram 9 e 9 → mediana (9 + 9) ÷ 2 = 9.', 'Mediana: ordenar SEMPRE; com quantidade par, média dos dois do meio.', numerica=True)
p = F(5, 10) * F(4, 9); assert p == F(2, 9)
Q(EST, 'Probabilidade', 'Uma urna tem 5 bolas azuis, 3 vermelhas e 2 brancas. Retiram-se 2 bolas, sem reposição. A probabilidade de as duas serem azuis é', [
  ('1/5.', 'Não sai da conta.'),
  ('*2/9.', 'Certa: 5/10 × 4/9 = 20/90 = 2/9.'),
  ('1/4.', 'É com reposição (5/10 × 5/10).'),
  ('4/9.', 'É só a segunda retirada.'),
  ('1/2.', 'É só a primeira retirada.')],
  'Sem reposição, a 2ª retirada tem uma bola a menos: 5/10 × 4/9 = 2/9.', 'Eventos sucessivos: multiplique; sem reposição, atualize o total.', numerica=True)
assert F(60 + 30 - 20) == 70
Q(EST, 'Probabilidade', 'Em uma agência, 60% dos clientes têm cartão, 30% têm investimentos e 20% têm as duas coisas. Sorteando-se um cliente, a probabilidade de ele ter cartão ou investimento é', [
  ('50%.', 'Subtraiu 20 de 70 de novo.'),
  ('60%.', 'É só o cartão.'),
  ('*70%.', 'Certa: 60% + 30% − 20% = 70%.'),
  ('80%.', 'Não sai da conta.'),
  ('90%.', 'Somou sem descontar quem tem as duas coisas.')],
  'P(A ou B) = P(A) + P(B) − P(A e B) = 60% + 30% − 20% = 70%.', 'Na união, desconte a interseção (senão ela é contada duas vezes).', numerica=True)
saques = [50, 100, 50, 200, 100, 50, 300]; assert Counter(saques).most_common(1)[0][0] == 50 and max(saques) - min(saques) == 250
Q(EST, 'Moda e amplitude', 'Os valores, em reais, de sete saques foram: 50, 100, 50, 200, 100, 50 e 300. A moda e a amplitude desses valores são, respectivamente,', [
  ('50 e 200.', 'Amplitude = maior − menor = 300 − 50 = 250.'),
  ('*50 e 250.', 'Certa: 50 aparece 3 vezes; 300 − 50 = 250.'),
  ('50 e 300.', '300 é o maior valor, não a amplitude.'),
  ('100 e 250.', '100 aparece 2 vezes; 50 aparece 3.'),
  ('100 e 300.', 'Moda e amplitude erradas.')],
  'Moda = valor mais frequente (50, três vezes). Amplitude = maior − menor = 300 − 50 = 250.', numerica=True)

# ============================ INFORMÁTICA (5) — Cartilha CERT.br ============================
Q(INF, 'Autenticação', 'Segundo a Cartilha de Segurança para Internet do CERT.br, entre os métodos de verificação em duas etapas, o recebimento de códigos por SMS deve ser', [
  ('usado apenas se não houver outras opções, preferindo-se chave de segurança física ou aplicativo gerador de códigos.', 'Certa: fascículo "Autenticação".'),
  ('o método preferencial, por ser o mais seguro.', 'O mais seguro, segundo a Cartilha, é a chave física.'),
  ('evitado sempre, mesmo que seja a única opção.', 'Se for a única opção, vale usar; a Cartilha diz "apenas se não houver outras".'),
  ('combinado com o envio da senha por e-mail.', 'Não há essa recomendação.'),
  ('substituído pelo reuso da mesma senha em vários serviços.', 'Reusar senhas é arriscado, segundo a Cartilha.')],
  'Fascículo "Autenticação": prefira chave de segurança física (FIDO/U2F) ou aplicativo gerador de códigos; use SMS apenas se não houver outras opções.', hab='lembrar conceito')
Q(INF, 'Senhas', 'Para criar senhas fortes, a Cartilha de Segurança para Internet do CERT.br recomenda', [
  ('criar senhas longas, como três palavras aleatórias, misturando diferentes caracteres.', 'Certa: fascículo "Autenticação".'),
  ('usar a data de nascimento combinada com o próprio nome.', 'Evite informações pessoais, como nomes e datas.'),
  ('usar sequências de teclado, como "qwerty123".', 'A Cartilha manda evitar sequências de teclado.'),
  ('usar a mesma senha forte em todas as contas.', 'Reusar é arriscado: descoberta uma, abre as outras.'),
  ('preferir senhas curtas, que são mais fáceis de lembrar.', 'A recomendação é de senhas longas.')],
  'Senha forte: longa (ex.: três palavras aleatórias), com caracteres variados, sem sequências de teclado nem dados pessoais, e uma diferente para cada conta.', hab='lembrar conceito')
Q(INF, 'Senhas', 'Entre as formas de guardar senhas com segurança sugeridas pela Cartilha de Segurança para Internet do CERT.br, está', [
  ('anotá-las em papel guardado em local seguro.', 'Certa: o fascículo cita gerenciador de senhas, papel em local seguro ou arquivo criptografado.'),
  ('salvá-las em arquivo de texto sem criptografia na área de trabalho.', 'A Cartilha fala em arquivo CRIPTOGRAFADO.'),
  ('compartilhá-las com um colega de confiança.', 'Não está entre as formas sugeridas.'),
  ('enviá-las por e-mail para si mesmo.', 'Não está entre as formas sugeridas.'),
  ('usar a mesma senha em todos os serviços, para não precisar guardá-las.', 'Reusar senhas é arriscado.')],
  'Fascículo "Autenticação": aplicativo gerenciador de senhas, papel guardado em local seguro ou arquivo criptografado.', hab='identificar exceção ou pegadinha')
Q(INF, 'Backup', 'Em situações de risco, como viagem, atualização do sistema ou envio do aparelho para manutenção, a Cartilha de Segurança para Internet do CERT.br recomenda', [
  ('complementar os backups automáticos com cópias manuais.', 'Certa: fascículo "Backup".'),
  ('desativar os backups automáticos.', 'Os automáticos continuam; os manuais complementam.'),
  ('apagar os backups antigos antes da viagem.', 'Não há essa recomendação.'),
  ('manter uma única cópia, para evitar confusão.', '"Quem tem 1 não tem nenhum": tenha pelo menos 2 cópias.'),
  ('guardar todas as cópias no próprio aparelho.', 'As cópias devem ficar em locais diferentes.')],
  'Fascículo "Backup": automáticos (menos erros e esquecimentos) + manuais nas situações de risco; pelo menos 2 cópias, em locais diferentes.', hab='lembrar conceito')
Q(INF, 'Golpes e engenharia social', 'Um cliente recebe uma ligação em que o interlocutor informa corretamente seu nome, CPF e agência e pede um código recebido por SMS para "cancelar uma compra suspeita". Segundo a Cartilha de Segurança para Internet do CERT.br, o cliente deve', [
  ('suspeitar mesmo assim, pois golpistas usam dados vazados e públicos, e confirmar a história por um contato oficial.', 'Certa: "Suspeite, mesmo que saibam seus dados" (fascículo "Golpes").'),
  ('fornecer o código, pois só o banco teria seus dados.', 'Golpistas usam informações vazadas e públicas.'),
  ('fornecer o código apenas se a ligação vier de número fixo.', 'Não há essa regra; confirme pelo canal oficial.'),
  ('agir rápido, para não perder o prazo de cancelamento.', 'Pressa é sinal de golpe.'),
  ('pedir que o atendente repita os dados e, se estiverem certos, seguir as instruções.', 'Saber os dados não prova nada.')],
  'Fascículo "Golpes": sinais de golpe (pressa, ameaça, autoridade); suspeite mesmo que saibam seus dados; confirme por contato oficial ou já conhecido.', hab='aplicar regra')

# ============================ VENDAS, NEGOCIAÇÃO E ATENDIMENTO (10) ============================
Q(VEN, 'Relacionamento com o cliente (Res. CMN 4.949)', 'Pela Resolução CMN nº 4.949/2021, no relacionamento com clientes e usuários, as instituições devem conduzir suas atividades com observância de princípios de', [
  ('ética, responsabilidade, transparência e diligência.', 'Certa: art. 2º.'),
  ('lucratividade, agilidade e sigilo absoluto.', 'Não são os princípios do art. 2º.'),
  ('rentabilidade, competitividade e fidelização.', 'Não são os princípios do art. 2º.'),
  ('padronização, impessoalidade e rapidez.', 'Não são os princípios do art. 2º.'),
  ('eficiência, metas e resultados.', 'Não são os princípios do art. 2º.')],
  'Art. 2º: ética, responsabilidade, transparência e diligência, buscando convergência de interesses e imagem de credibilidade, segurança e competência.', hab='lembrar conceito')
Q(VEN, 'Relacionamento com o cliente (Res. CMN 4.949)', 'Para cumprir os princípios de relacionamento, a Resolução CMN nº 4.949/2021 exige, entre outras ações, que a instituição', [
  ('dispense tratamento justo e equitativo a clientes e usuários, considerando seus perfis de relacionamento e vulnerabilidades associadas.', 'Certa: art. 3º, II.'),
  ('atenda primeiro os clientes de maior renda.', 'Contraria o tratamento justo e equitativo.'),
  ('ofereça os mesmos produtos a todos, sem considerar o perfil.', 'O art. 3º manda considerar perfis e vulnerabilidades.'),
  ('priorize a venda dos produtos mais rentáveis para a instituição.', 'Não está no art. 3º; contraria a adequação do art. 4º.'),
  ('restrinja o atendimento de clientes idosos ao canal digital.', 'Contraria o tratamento justo e a vedação de restringir o presencial (art. 5º).')],
  'Art. 3º: cultura de relacionamento cooperativo e equilibrado e tratamento justo e equitativo, considerando perfis e vulnerabilidades.', hab='aplicar regra')
Q(VEN, 'Adequação dos produtos (Res. CMN 4.949)', 'Um cliente de perfil conservador, que precisa do dinheiro em três meses para dar entrada em um imóvel, pede uma aplicação. O gerente oferece um produto de alto risco e longo prazo de carência, porque paga comissão maior. Pela Resolução CMN nº 4.949/2021, a conduta do gerente', [
  ('viola o dever de assegurar a adequação dos produtos ofertados às necessidades, aos interesses e aos objetivos do cliente.', 'Certa: art. 4º, I.'),
  ('é correta, pois cabe ao cliente avaliar o risco sozinho.', 'A instituição deve assegurar a adequação (art. 4º, I).'),
  ('é correta, desde que o cliente assine o contrato.', 'A assinatura não afasta o dever de adequação.'),
  ('só seria irregular se o cliente fosse pessoa jurídica.', 'A norma vale para clientes e usuários em geral.'),
  ('é correta, pois a comissão é legítima.', 'A comissão não justifica produto inadequado.')],
  'Art. 4º, I: na contratação, a instituição deve assegurar adequação dos produtos e serviços às necessidades, interesses e objetivos do cliente.', hab='aplicar regra')
Q(VEN, 'Oferta de crédito (CDC)', 'Pelo Código de Defesa do Consumidor (art. 54-B), no fornecimento de crédito, o fornecedor deve informar ao consumidor, no momento da oferta, o prazo de validade da oferta, que deve ser de, no mínimo,', [
  ('1 dia.', 'O mínimo é de 2 dias (art. 54-B, III).'),
  ('*2 dias.', 'Certa: art. 54-B, III.'),
  ('5 dias.', 'O mínimo é de 2 dias.'),
  ('7 dias.', '7 dias é o prazo de arrependimento (art. 49), outra regra.'),
  ('30 dias.', 'O mínimo é de 2 dias.')],
  'Art. 54-B, III: o montante das prestações e o prazo de validade da oferta, de no mínimo 2 dias.', numerica=True, hab='lembrar conceito')
Q(VEN, 'Oferta de crédito (CDC)', 'Pelo art. 54-B do Código de Defesa do Consumidor, no fornecimento de crédito, o fornecedor deve informar ao consumidor, prévia e adequadamente, no momento da oferta,', [
  ('o custo efetivo total e a descrição dos elementos que o compõem.', 'Certa: art. 54-B, I.'),
  ('a margem de lucro da instituição na operação.', 'Não está entre as informações do art. 54-B.'),
  ('a remuneração do gerente que fez a venda.', 'Não está entre as informações do art. 54-B.'),
  ('o score do consumidor nos birôs de crédito.', 'Não está entre as informações do art. 54-B.'),
  ('a taxa Selic vigente no dia.', 'Não está entre as informações do art. 54-B.')],
  'Art. 54-B: CET e seus elementos; taxa efetiva mensal, juros de mora e encargos do atraso; prestações e validade da oferta (mín. 2 dias); nome e endereço do fornecedor; direito à liquidação antecipada não onerosa.', hab='lembrar conceito')
Q(VEN, 'Oferta de crédito (CDC)', 'Um correspondente bancário oferece crédito consignado a um cliente idoso por telefone, insistindo várias vezes no mesmo dia e afirmando que "a oferta acaba hoje". Pelo Código de Defesa do Consumidor, essa conduta', [
  ('é vedada, pois não se pode assediar ou pressionar o consumidor para contratar crédito, principalmente se idoso.', 'Certa: art. 54-C, IV.'),
  ('é permitida, pois a oferta por telefone é livre.', 'O art. 54-C, IV veda assédio e pressão.'),
  ('só seria vedada se o cliente tivesse mais de 80 anos.', 'O CDC não fixa essa idade; protege especialmente o idoso.'),
  ('é permitida, desde que o contrato traga o custo efetivo total.', 'Informar o CET não autoriza o assédio.'),
  ('é vedada apenas se o crédito for superior a um salário mínimo.', 'Não há limite de valor na vedação.')],
  'Art. 54-C, IV: é vedado assediar ou pressionar o consumidor, principalmente idoso, analfabeto, doente ou em vulnerabilidade agravada.', hab='aplicar regra')
Q(VEN, 'Oferta de crédito (CDC)', 'Uma peça publicitária anuncia: "Empréstimo na hora, sem consulta ao SPC/Serasa e sem análise da sua situação financeira!". À luz do Código de Defesa do Consumidor, o anúncio', [
  ('é vedado, pois não se pode indicar que a operação poderá ser concluída sem consulta a serviços de proteção ao crédito ou sem avaliação da situação financeira do consumidor.', 'Certa: art. 54-C, II.'),
  ('é permitido, pois amplia o acesso ao crédito.', 'O art. 54-C, II veda essa indicação.'),
  ('é permitido para clientes antigos da instituição.', 'A vedação vale para a oferta em geral.'),
  ('só é vedado se o anúncio for em televisão.', 'A vedação vale para a oferta publicitária ou não.'),
  ('é permitido se a taxa de juros for informada.', 'Informar a taxa não afasta a vedação.')],
  'Art. 54-C, II: é vedado indicar que o crédito poderá ser concluído sem consulta a serviços de proteção ao crédito ou sem avaliação da situação financeira.', hab='aplicar regra')
Q(VEN, 'Práticas abusivas (CDC)', 'Constitui prática abusiva, nos termos do art. 39 do Código de Defesa do Consumidor,', [
  ('prevalecer-se da fraqueza ou ignorância do consumidor, tendo em vista sua idade, saúde, conhecimento ou condição social, para impingir-lhe produtos ou serviços.', 'Certa: art. 39, IV.'),
  ('oferecer ao cliente mais de um produto para que ele escolha.', 'Oferecer opções não é abusivo.'),
  ('informar ao cliente o custo efetivo total da operação.', 'É dever do fornecedor (art. 54-B), não abuso.'),
  ('atender o cliente com prioridade, quando ele é idoso.', 'É obrigação legal (Lei 10.048).'),
  ('recusar operação incompatível com o perfil do cliente.', 'Recusar o inadequado protege o cliente.')],
  'Art. 39, IV: aproveitar-se da fraqueza ou ignorância do consumidor (idade, saúde, conhecimento, condição social) para impingir produto ou serviço é prática abusiva.', hab='aplicar regra')
Q(VEN, 'Atendimento prioritário', 'Pela Lei nº 10.048/2000, têm atendimento prioritário, assegurado em todas as instituições financeiras, entre outros,', [
  ('as pessoas idosas com idade igual ou superior a 60 anos, as gestantes, as lactantes e as pessoas com criança de colo.', 'Certa: art. 1º e art. 2º, parágrafo único.'),
  ('as pessoas idosas com 65 anos ou mais e as gestantes.', 'A idade é 60 anos.'),
  ('apenas as pessoas com deficiência.', 'O art. 1º lista vários grupos.'),
  ('os clientes com maior volume de investimentos.', 'Prioridade legal não depende de renda.'),
  ('as pessoas idosas com 70 anos ou mais, apenas.', 'A idade é 60 anos, e há outros grupos.')],
  'Art. 1º: pessoas com deficiência, com TEA, idosos (60+), gestantes, lactantes, pessoas com criança de colo, obesos, pessoas com mobilidade reduzida e doadores de sangue. Art. 2º, p.u.: assegurada em todas as instituições financeiras.', hab='lembrar conceito')
Q(VEN, 'Crédito responsável (CDC)', 'A Lei nº 14.181/2021 acrescentou ao Código de Defesa do Consumidor, como direito básico do consumidor,', [
  ('a garantia de práticas de crédito responsável, de educação financeira e de prevenção e tratamento do superendividamento, preservado o mínimo existencial.', 'Certa: art. 6º, XI.'),
  ('o perdão automático das dívidas após cinco anos.', 'Não existe esse direito.'),
  ('a proibição de qualquer cobrança de juros de consumidores idosos.', 'Não existe essa proibição.'),
  ('o direito de contratar crédito sem consulta a cadastros.', 'Ao contrário: o art. 54-C veda anunciar crédito sem consulta.'),
  ('a isenção de tarifas bancárias para todos os consumidores.', 'Não é direito básico do art. 6º.')],
  'Art. 6º, XI e XII: crédito responsável, educação financeira, prevenção e tratamento do superendividamento e preservação do mínimo existencial.', hab='lembrar conceito')

ORDEM = [PT, MAT, ATU, ETI, BAN, MF, EST, INF, VEN]
CONTA = {PT: 10, MAT: 10, ATU: 5, ETI: 5, BAN: 15, MF: 5, EST: 5, INF: 5, VEN: 10}
assert Counter(q['materia'] for q in QS) == Counter(CONTA), Counter(q['materia'] for q in QS)
QS.sort(key=lambda q: ORDEM.index(q['materia']))  # estável: mantém a ordem dentro da matéria

# ---------- letras: numéricas fixas pela ordem; as de texto equilibram (14 por letra) ----------
fixas = Counter()
for q in QS:
    if q['numerica']:
        i = [k for k, a in enumerate(q['alts']) if a[0].startswith('*')]; assert len(i) == 1
        q['gab'] = 'ABCDE'[i[0]]; fixas[q['gab']] += 1
falta = {L: 14 - fixas[L] for L in 'ABCDE'}
assert all(v >= 0 for v in falta.values()), (fixas, falta)
textos = [q for q in QS if not q['numerica']]
pool = [L for L in 'ABCDE' for _ in range(falta[L])]; assert len(pool) == len(textos)
for tentativa in range(2000):
    rng.shuffle(pool)
    for q, L in zip(textos, pool): q['gab'] = L
    g = [q['gab'] for q in QS]
    if all(not (g[i] == g[i + 1] == g[i + 2]) for i in range(len(g) - 2)): break
else: raise SystemExit('sem distribuição boa')

saida = []
for n, q in enumerate(QS, 1):
    if q['numerica']:
        seq = [(a[0].lstrip('*'), a[1]) for a in q['alts']]
        # confere a ordem crescente pelo primeiro número de cada alternativa
        def num(t):
            import re
            fr = re.match(r'(\d+)/(\d+)', t)
            if fr: return int(fr.group(1)) / int(fr.group(2))
            m = re.search(r'-?\d[\d.]*(,\d+)?', t.replace('R$ ', ''))
            return float(m.group(0).replace('.', '').replace(',', '.')) if m else None
        ns = [num(a[0]) for a in seq]
        if None not in ns: assert ns == sorted(ns), (n, ns)
    else:
        certa, erradas = q['alts'][0], q['alts'][1:]
        erradas = erradas[:]; rng.shuffle(erradas)
        pos = 'ABCDE'.index(q['gab']); seq = erradas[:pos] + [certa] + erradas[pos:]
    item = {'enunciado': q['enunciado'], 'alternativas': {L: a[0] for L, a in zip('ABCDE', seq)}, 'gabarito': q['gab'],
            'resolucao': q['resolucao'], 'comentarios': {L: a[1] for L, a in zip('ABCDE', seq)},
            'topico': q['topico'], 'habilidade': q['hab'], 'materia': q['materia']}
    if q['conceito']: item['conceito'] = q['conceito']
    assert item['comentarios'][q['gab']].startswith('Certa'), (n, q['enunciado'][:60])
    saida.append(item)

g = Counter(x['gabarito'] for x in saida)
print('questões:', len(saida), dict(sorted(g.items())), '| numéricas:', sum(q['numerica'] for q in QS))
FONTES = [
 'Formato: Edital Banestes 2026 (FCC), itens 9 e 11 — 70 questões, 4 h, Gerais ×1 e Específicos ×2; temas de Bancários e Vendas a partir da prova de Técnico Bancário do Banestes 2023 (FGV, Edital 01/2022), conhecimento.fgv.br — questões originais, nenhuma copiada',
 'Português: texto original; Acordo Ortográfico (Decreto 6.583/2008, Anexo I, Bases IX, XIV e XVI) — planalto.gov.br, lido em 26/11/2026',
 'Lei 4.595/1964, art. 17; Lei 9.069/1995, art. 8º; Lei 6.385/1976, arts. 1º e 2º; Lei 9.613/1998, arts. 11 e 12; Código Civil, arts. 290, 292, 823, 897 e 1.361; Lei 4.829/1965, art. 9º; Lei 12.865/2013, art. 6º; LC 105/2001, art. 1º, § 3º — planalto.gov.br, textos compilados, lidos em 23 a 26/11/2026',
 'Resolução nº 4.222/2013, Anexo II (FGC), art. 2º; Circular BCB 3.978/2020, art. 27; Resolução CMN 5.050/2022 (redação da 5.159/2024); Regulamento do Pix (Res. BCB 1/2020, com a Res. BCB 402/2024), arts. 2º, 11-Q e 87-C/87-D; Resolução Conjunta BCB/CMN 1/2020, arts. 2º e 15; Resolução CMN 4.595/2017; Resolução CMN 4.949/2021 — bcb.gov.br (busca de normas), lidos em 23 a 26/11/2026',
 'Lei 12.846/2013, arts. 1º, 2º e 7º; CDC (Lei 8.078/1990), arts. 6º, 39, 54-B e 54-C; Lei 10.048/2000, arts. 1º e 2º — planalto.gov.br, lidos em 26/11/2026',
 'Cartilha de Segurança para Internet (CERT.br/NIC.br), fascículos "Autenticação", "Backup" e "Golpes"',
 'Contas de Matemática, Matemática Financeira e Estatística conferidas em Python (fractions, math); argumento lógico por força bruta',
 'Fora da prova por não ter sido conferido no texto: alienação fiduciária de imóvel (Lei 9.514/1997, página indisponível)',
]
json.dump({'tema': 'Prova Banestes TB 2026 · modelo 1 (70 questões)', 'banca': 'FCC', 'questoes': saida, 'fontes': FONTES},
          open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
