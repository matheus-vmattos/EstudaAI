"""Missão 5: simulado de Conhecimentos Bancários, só com fatos conferidos no texto
da lei ou da norma (citados na resolução de cada questão)."""
from caminhos import CONTEUDO
import json
from collections import Counter
L = 'ABCDE'
Q = []
def q(topico, enunciado, certa, erradas, gab, resolucao, conceito, explicar):
    """erradas: [(texto, comentário)] na ordem em que entram; gab: letra da certa"""
    k = L.index(gab)
    alts = erradas[:k] + [(certa, None)] + erradas[k:]
    assert len(alts) == 5 and len({a for a, _ in alts}) == 5
    Q.append({'enunciado': enunciado, 'alternativas': {l: a for l, (a, _) in zip(L, alts)}, 'gabarito': gab,
              'resolucao': resolucao, 'comentarios': {l: c for l, (_, c) in zip(L, alts) if c},
              'topico': topico, 'conceito': conceito, 'explicar': explicar, 'habilidade': 'reconhecer'})

SFN = 'SFN: estrutura e órgãos'; PLD = 'Lavagem de dinheiro e COAF'; FGC = 'FGC: garantia de depósitos'; CHQ = 'Cheque'; GAR = 'Garantias do crédito'

q(SFN, 'Nos termos da Lei nº 9.069/1995, com a redação vigente, o Conselho Monetário Nacional é integrado pelo',
  'Ministro da Fazenda, que o preside, pelo Ministro do Planejamento e Orçamento e pelo Presidente do Banco Central do Brasil.',
  [('Presidente do Banco Central do Brasil, que o preside, pelo Ministro da Fazenda e pelo Presidente da CVM.', 'Quem preside é o Ministro da Fazenda, e a CVM não integra o CMN.'),
   ('Ministro da Fazenda, que o preside, pelo Presidente do Banco Central do Brasil e pelo Presidente da CVM.', 'A CVM é supervisora do mercado de capitais, não membro do CMN; falta o Ministro do Planejamento e Orçamento.'),
   ('Ministro da Fazenda, que o preside, pelo Presidente do Banco Central do Brasil e pelo Presidente do BNDES.', 'O BNDES é operador do sistema, não membro do CMN.'),
   ('Presidente da República, que o preside, pelo Ministro da Fazenda e pelo Presidente do Banco Central do Brasil.', 'O Presidente da República não integra o CMN; quem preside é o Ministro da Fazenda.')], 'B',
  'Lei 9.069/1995, art. 8º (redação da Lei 14.600/2023): o CMN é integrado pelo Ministro de Estado da Fazenda, que o presidirá (I), pelo Ministro de Estado do Planejamento e Orçamento (II) e pelo Presidente do Banco Central do Brasil (III). São três membros; nenhum órgão supervisor além do BCB.',
  'O CMN é o órgão normativo máximo do SFN: três membros, presidido pelo Ministro da Fazenda.',
  'Explique quem compõe o CMN e por que a CVM, mesmo sendo importante, não está nele.')

q(PLD, 'Segundo a Lei nº 9.613/1998, a instituição financeira que identificar proposta de operação com sérios indícios de lavagem de dinheiro deverá comunicá-la ao Coaf',
  'no prazo de 24 horas, abstendo-se de dar ciência do ato a qualquer pessoa, inclusive ao cliente a quem a informação se refere.',
  [('no prazo de 24 horas, informando previamente o cliente, para que ele possa apresentar justificativa.', 'Avisar o cliente é justamente o proibido: a lei manda se abster de dar ciência a qualquer pessoa, inclusive a ele.'),
   ('até o dia útil seguinte, depois de concluída a operação, informando o cliente.', 'O prazo do art. 11, II é de 24 horas, alcança também a PROPOSTA, e o cliente não pode ser avisado.'),
   ('no prazo de 5 dias úteis, somente se a operação for efetivamente realizada.', 'A comunicação vale para a proposta ou a realização, em 24 horas.'),
   ('no prazo de 24 horas, desde que o cliente autorize por escrito a comunicação.', 'A comunicação não depende de autorização do cliente; ele nem pode saber dela.')], 'A',
  'Lei 9.613/1998, art. 11, II: as instituições "deverão comunicar ao Coaf, abstendo-se de dar ciência de tal ato a qualquer pessoa, inclusive àquela à qual se refira a informação, no prazo de 24 (vinte e quatro) horas, a proposta ou realização" das operações do inciso I.',
  'Comunicação de suspeita ao Coaf: em 24 horas, vale para a proposta e para a operação feita, e em sigilo (o cliente não é avisado).',
  'Explique por que o banco não pode avisar o cliente de que comunicou a operação ao Coaf.')

q(PLD, 'De acordo com a Lei nº 9.613/1998, os cadastros de clientes e os registros de transações mantidos pelas instituições sujeitas à lei devem ser conservados',
  'por no mínimo cinco anos a partir do encerramento da conta ou da conclusão da transação, prazo que pode ser ampliado pela autoridade competente.',
  [('por no mínimo dois anos a partir da abertura da conta, prazo que não pode ser alterado.', 'O mínimo é de cinco anos, contados do ENCERRAMENTO da conta ou da conclusão da transação, e pode ser ampliado.'),
   ('por no mínimo cinco anos a partir da abertura da conta, prazo que não pode ser alterado.', 'O marco inicial é o encerramento da conta ou a conclusão da transação, não a abertura; e o prazo pode ser ampliado.'),
   ('por no máximo cinco anos a partir da conclusão da transação, devendo ser destruídos depois disso.', 'Cinco anos é o MÍNIMO, não o máximo; a lei não manda destruir.'),
   ('enquanto a conta estiver ativa, podendo ser descartados no dia do encerramento.', 'A guarda continua por pelo menos cinco anos DEPOIS do encerramento.')], 'D',
  'Lei 9.613/1998, art. 10, § 2º: "Os cadastros e registros referidos nos incisos I e II deste artigo deverão ser conservados durante o período mínimo de cinco anos a partir do encerramento da conta ou da conclusão da transação, prazo este que poderá ser ampliado pela autoridade competente."',
  'Guarda de cadastro e registros: mínimo de 5 anos, contados do fim da relação (encerramento da conta ou conclusão da transação).',
  'Explique de quando se contam os cinco anos de guarda dos registros e por que faz sentido contar a partir daí.')

q(PLD, 'Um cliente saca, em espécie, R$ 60.000,00 de sua conta. Pela Circular BCB nº 3.978/2020, a instituição deve',
  'comunicar a operação ao Coaf até o dia útil seguinte ao da sua ocorrência.',
  [('comunicar a operação ao Coaf apenas se o saque superar R$ 100.000,00.', 'O valor de referência é igual ou superior a R$ 50.000,00, e o saque foi de R$ 60.000,00.'),
   ('comunicar a operação ao Coaf no prazo de 30 dias, por meio de relatório mensal.', 'O prazo é até o dia útil seguinte ao da operação.'),
   ('dispensar a comunicação, porque saque de conta própria não é operação suspeita.', 'A comunicação de espécie de R$ 50 mil ou mais é obrigatória pelo valor, sem depender de suspeita.'),
   ('comunicar a operação ao cliente e ao Coaf, no prazo de 24 horas.', 'O cliente não recebe essa comunicação; e o prazo da Circular é até o dia útil seguinte.')], 'E',
  'Circular BCB 3.978/2020, art. 49: as instituições devem comunicar ao Coaf "I - as operações de depósito ou aporte em espécie ou saque em espécie de valor igual ou superior a R$50.000,00". Parágrafo único: "A comunicação mencionada no caput deve ser realizada até o dia útil seguinte ao da ocorrência da operação ou do provisionamento." R$ 60.000 ≥ R$ 50.000: comunica.',
  'Espécie de R$ 50 mil ou mais (depósito, aporte, saque): comunicação ao Coaf pelo valor, até o dia útil seguinte.',
  'Explique a diferença entre a comunicação por valor (espécie ≥ R$ 50 mil) e a comunicação por suspeita da Lei 9.613.')

q(PLD, 'Pela Circular BCB nº 3.978/2020, também deve ser comunicada ao Coaf',
  'a solicitação de provisionamento de saque em espécie de valor igual ou superior a R$ 50.000,00.',
  [('toda transferência por Pix de valor igual ou superior a R$ 5.000,00.', 'O art. 49 trata de operações EM ESPÉCIE de R$ 50 mil ou mais, não de Pix de R$ 5 mil.'),
   ('a abertura de qualquer conta de depósito por pessoa física.', 'Abrir conta não é, por si, operação a comunicar pelo art. 49.'),
   ('a solicitação de provisionamento de saque em espécie de qualquer valor.', 'Só a partir de R$ 50.000,00.'),
   ('o saque em espécie de valor igual ou superior a R$ 10.000,00.', 'O valor de referência do art. 49 é R$ 50.000,00, não R$ 10.000,00.')], 'C',
  'Circular BCB 3.978/2020, art. 49, III: deve ser comunicada ao Coaf "a solicitação de provisionamento de saques em espécie de valor igual ou superior a R$50.000,00". O PEDIDO de provisionamento já é comunicado, antes mesmo do saque.',
  'O provisionamento (aviso antecipado de saque grande em espécie) de R$ 50 mil ou mais também vai ao Coaf.',
  'Explique por que o simples pedido de provisionamento de saque já é comunicado ao Coaf.')

q(FGC, 'Pelo regulamento do Fundo Garantidor de Créditos (Resolução CMN nº 4.222/2013), o total de créditos de cada pessoa contra a mesma instituição associada, ou contra todas as do mesmo conglomerado financeiro, é garantido até',
  'R$ 250.000,00.', [('R$ 50.000,00.', 'R$ 50 mil é o valor da comunicação de espécie ao Coaf, não o limite do FGC.'),
                     ('R$ 100.000,00.', 'O limite por pessoa e por instituição (ou conglomerado) é R$ 250 mil.'),
                     ('R$ 500.000,00.', 'O dobro do limite: o FGC garante até R$ 250 mil.'),
                     ('R$ 1.000.000,00.', 'Não é o limite por instituição ou conglomerado, que é R$ 250 mil.')], 'B',
  'Res. CMN 4.222/2013, Anexo II, art. 2º, § 3º: "O total de créditos de cada pessoa contra a mesma instituição associada, ou contra todas as instituições associadas do mesmo conglomerado financeiro, será garantido até o valor de R$ 250.000,00".',
  'FGC: até R$ 250 mil por pessoa, somando tudo o que ela tem na mesma instituição ou no mesmo conglomerado.',
  'Explique por que ter dinheiro em dois bancos do mesmo conglomerado não dobra a garantia do FGC.')

q(FGC, 'Ana tem R$ 180.000,00 em CDB no Banco X e R$ 120.000,00 em LCI no Banco Y. Os dois bancos são associados ao FGC e pertencem ao mesmo conglomerado financeiro. Se ambos sofrerem intervenção, a garantia ordinária do FGC cobrirá, no total,',
  'R$ 250.000,00.', [('R$ 120.000,00.', 'A LCI também é coberta, mas o CDB entra junto: soma-se tudo no conglomerado e aplica-se o limite.'),
                     ('R$ 180.000,00.', 'A LCI é coberta (art. 2º, VIII); a soma dos créditos é limitada a R$ 250 mil.'),
                     ('R$ 300.000,00.', 'Seria a soma integral, mas o limite vale para o CONGLOMERADO inteiro: R$ 250 mil.'),
                     ('R$ 500.000,00.', 'Contou R$ 250 mil por banco; no mesmo conglomerado o limite é um só.')], 'A',
  'Os dois créditos são cobertos: depósito a prazo (CDB, art. 2º, III) e letra de crédito imobiliário (art. 2º, VIII). Soma: 180.000 + 120.000 = 300.000. Como os bancos são do mesmo conglomerado, o limite é único (§ 3º): R$ 250.000,00.',
  'No mesmo conglomerado, some tudo e aplique UM limite de R$ 250 mil.',
  'Explique, com os números de Ana, por que o FGC paga R$ 250 mil e não R$ 300 mil.')

q(FGC, 'Entre os créditos abaixo, NÃO é coberto pela garantia ordinária do FGC',
  'cotas de fundos de investimento administrados por instituição associada.',
  [('depósitos de poupança.', 'Poupança é coberta (art. 2º, II).'),
   ('letras de crédito do agronegócio (LCA).', 'LCA é coberta (art. 2º, IX).'),
   ('depósitos à vista.', 'Depósitos à vista são cobertos (art. 2º, I).'),
   ('depósitos a prazo, com ou sem emissão de certificado (CDB).', 'Depósito a prazo, como o CDB, é coberto (art. 2º, III).')], 'D',
  'Res. CMN 4.222/2013, Anexo II, art. 2º, § 2º: "Não são cobertos pela garantia ordinária os créditos por cotas de fundos de investimento administrados por instituições associadas." Poupança, depósitos à vista e a prazo e LCA estão no rol do caput (incisos I, II, III e IX).',
  'Fundo de investimento não é depósito no banco: o dinheiro é do fundo, e por isso fica fora do FGC.',
  'Explique por que a cota de um fundo de investimento não tem garantia do FGC, e a poupança tem.')

q(FGC, 'Pela Resolução CMN nº 4.222/2013, estão fora da garantia ordinária do FGC, entre outros,',
  'os depósitos judiciais.',
  [('os depósitos de poupança.', 'Poupança é coberta (art. 2º, II).'),
   ('as letras de crédito imobiliário.', 'LCI é coberta (art. 2º, VIII).'),
   ('as letras de câmbio.', 'Letras de câmbio são cobertas (art. 2º, V).'),
   ('os depósitos em conta-salário.', 'São cobertos: o inciso IV inclui as contas não movimentáveis por cheque para pagamento de salários.')], 'E',
  'Res. CMN 4.222/2013, Anexo II, art. 2º, § 1º: não são cobertos, entre outros, os recursos captados no exterior (I), as operações de programas governamentais instituídos por lei (II), os depósitos judiciais (III) e os instrumentos com cláusula de subordinação (IV).',
  'FGC cobre depósitos e letras do rol do art. 2º; ficam fora, por exemplo, depósitos judiciais, recursos captados no exterior e cotas de fundos.',
  'Explique com suas palavras o que entra e o que fica fora da garantia do FGC.')

q(CHQ, 'Um cheque emitido em Vitória para ser pago por agência de Vitória deve ser apresentado para pagamento, nos termos da Lei nº 7.357/1985, no prazo de',
  '30 dias, contados do dia da emissão.',
  [('8 dias, contados do dia da emissão.', '8 dias não aparece na lei; para o mesmo lugar o prazo é de 30 dias.'),
   ('60 dias, contados do dia da emissão.', '60 dias é para cheque emitido em OUTRO lugar do País ou no exterior.'),
   ('6 meses, contados do dia da emissão.', '6 meses é a prescrição da execução, contada do fim do prazo de apresentação.'),
   ('30 dias, contados do dia em que o portador o recebeu.', 'O prazo conta da data de emissão, não do recebimento.')], 'B',
  'Lei 7.357/1985, art. 33: o cheque deve ser apresentado "no prazo de 30 (trinta) dias, quando emitido no lugar onde houver de ser pago; e de 60 (sessenta) dias, quando emitido em outro lugar do País ou no exterior". Emitido e pagável em Vitória: mesmo lugar, 30 dias.',
  'Apresentação do cheque: 30 dias (mesma praça) ou 60 dias (outra praça ou exterior), contados da emissão.',
  'Explique quando o prazo é de 30 e quando é de 60 dias, com um exemplo de cidades do Espírito Santo.')

q(CHQ, 'Nos termos da Lei nº 7.357/1985, a ação de execução do cheque prescreve em',
  '6 meses, contados da expiração do prazo de apresentação.',
  [('6 meses, contados da data de emissão.', 'O marco é o FIM do prazo de apresentação, não a emissão.'),
   ('30 dias, contados da expiração do prazo de apresentação.', '30 dias é prazo de apresentação (mesma praça), não de prescrição.'),
   ('2 anos, contados da data de emissão.', 'A execução prescreve em 6 meses, contados do fim do prazo de apresentação.'),
   ('5 anos, contados da data de emissão.', 'A execução prescreve em 6 meses, contados do fim do prazo de apresentação.')], 'C',
  'Lei 7.357/1985, art. 59: "Prescrevem em 6 (seis) meses, contados da expiração do prazo de apresentação, a ação que o art. 47 desta Lei assegura ao portador." Ex.: cheque da mesma praça emitido em 1º/3: apresentação até 31/3; execução até 6 meses depois disso.',
  'Prescrição da execução do cheque: 6 meses DEPOIS do fim do prazo de apresentação (30 ou 60 dias).',
  'Explique, com uma data de exemplo, até quando o portador pode executar um cheque da mesma praça.')

q(CHQ, 'Um cheque com data de emissão futura ("pré-datado") é apresentado ao banco antes da data nele indicada. Segundo a Lei nº 7.357/1985, esse cheque',
  'é pagável no dia da apresentação, porque o cheque é ordem de pagamento à vista.',
  [('só pode ser pago na data indicada, e o banco deve devolvê-lo ao portador.', 'A lei diz o contrário: apresentado antes da data, é pagável no dia da apresentação.'),
   ('é nulo, porque o cheque não admite data futura.', 'O cheque não é nulo: a lei apenas manda pagar no dia da apresentação.'),
   ('só pode ser pago se o emitente autorizar por escrito.', 'Não há exigência de autorização: ele é pagável à vista.'),
   ('é pagável somente 30 dias após a data indicada.', 'Não há esse adiamento; é pagável no dia da apresentação.')], 'A',
  'Lei 7.357/1985, art. 32: "O cheque é pagável à vista." Parágrafo único: "O cheque apresentado para pagamento antes do dia indicado como data de emissão é pagável no dia da apresentação."',
  'Para o banco, cheque é à vista: a data futura não impede o pagamento quando ele é apresentado.',
  'Explique por que o banco paga o cheque "pré-datado" se ele for apresentado antes da data.')

q(CHQ, 'O portador que não apresenta o cheque no prazo legal, pela Lei nº 7.357/1985, perde o direito de execução contra o emitente',
  'se o emitente tinha fundos disponíveis durante o prazo de apresentação e os deixou de ter por fato que não lhe seja imputável.',
  [('em qualquer caso, pois a apresentação fora do prazo extingue o cheque.', 'A perda contra o emitente só ocorre na hipótese do art. 47, § 3º; a regra não é "em qualquer caso".'),
   ('somente se o cheque tiver sido emitido em outro lugar do País.', 'O lugar de emissão muda o prazo (30 ou 60 dias), não a regra do § 3º.'),
   ('se o emitente não tinha fundos em nenhum momento do prazo de apresentação.', 'É o oposto: o portador perde a execução quando o emitente TINHA fundos no prazo e os perdeu sem culpa dele.'),
   ('se o cheque for nominal, mas não se for ao portador.', 'A lei não distingue cheque nominal e ao portador nessa regra.')], 'E',
  'Lei 7.357/1985, art. 47, § 3º: o portador que não apresentar o cheque em tempo hábil "perde o direito de execução contra o emitente, se este tinha fundos disponíveis durante o prazo de apresentação e os deixou de ter, em razão de fato que não lhe seja imputável."',
  'Atraso na apresentação só tira a execução contra o emitente se ele tinha saldo no prazo e o perdeu sem culpa dele.',
  'Explique em que situação o atraso do portador faz ele perder a execução contra o emitente.')

q(GAR, 'Sobre as garantias pessoais, de acordo com o Código Civil, é correto afirmar:',
  'pela fiança, uma pessoa garante satisfazer ao credor uma obrigação assumida pelo devedor, caso este não a cumpra.',
  [('o cônjuge pode prestar fiança sem autorização do outro em qualquer regime de bens.', 'O art. 1.647, III exige autorização do outro cônjuge, exceto no regime da separação absoluta.'),
   ('é permitido o aval parcial em título de crédito, por regra geral do Código Civil.', 'O art. 897, parágrafo único, do Código Civil veda o aval parcial.'),
   ('a fiança é garantia real, porque recai sobre um bem do fiador.', 'Fiança é garantia PESSOAL: o fiador responde com o seu patrimônio, sem um bem específico vinculado.'),
   ('o aval só pode ser prestado com autorização do credor.', 'A regra de autorização do Código Civil é a do cônjuge (art. 1.647, III), não a do credor.')], 'C',
  'Código Civil, art. 818: "Pelo contrato de fiança, uma pessoa garante satisfazer ao credor uma obrigação assumida pelo devedor, caso este não a cumpra." Art. 1.647, III: nenhum dos cônjuges pode, sem autorização do outro, "prestar fiança ou aval", exceto no regime da separação absoluta. Art. 897, parágrafo único: "É vedado o aval parcial."',
  'Fiança = contrato acessório de garantia pessoal; aval = garantia de título de crédito. Os dois exigem autorização do cônjuge, salvo separação absoluta.',
  'Explique a diferença entre fiança e aval e por que o cônjuge precisa autorizar.')

q(PLD, 'Em relação à comunicação ao Coaf de operações em espécie, conforme a Circular BCB nº 3.978/2020, considere um depósito em espécie de R$ 50.000,00. Esse depósito',
  'deve ser comunicado, porque o valor de referência é igual ou superior a R$ 50.000,00.',
  [('não precisa ser comunicado, porque só é comunicado o que for superior a R$ 50.000,00.', 'A norma diz "igual ou superior": R$ 50.000,00 exatos já obriga.'),
   ('só deve ser comunicado se for feito por terceiro.', 'Não há essa condição no art. 49, I.'),
   ('só deve ser comunicado se o cliente não comprovar a origem.', 'A comunicação por valor não depende de comprovação de origem.'),
   ('deve ser comunicado ao Banco Central, e não ao Coaf.', 'O destinatário da comunicação do art. 49 é o Coaf.')], 'D',
  'Circular BCB 3.978/2020, art. 49, I: devem ser comunicadas ao Coaf as operações "de depósito ou aporte em espécie ou saque em espécie de valor igual ou superior a R$50.000,00". Igual já basta: pegadinha clássica de "superior" x "igual ou superior".',
  'Leia sempre "igual ou superior": o limite exato já está dentro da regra.',
  'Explique a diferença entre "superior a R$ 50 mil" e "igual ou superior a R$ 50 mil" com um exemplo.')

c = Counter(x['gabarito'] for x in Q)
assert len(Q) == 15 and set(c.values()) == {3}, c
for x in Q: assert set(x['comentarios']) == set(L) - {x['gabarito']}
json.dump({'tema': 'Conhecimentos Bancários: SFN, lavagem, FGC e cheque', 'materia': 'Conhecimentos Bancários', 'banca': 'FCC', 'questoes': Q,
  'fontes': ['Lei 9.069/1995, art. 8º (redação da Lei 14.600/2023) — planalto.gov.br, lida em 23/11/2026',
             'Lei 9.613/1998, arts. 10, § 2º e 11, II — planalto.gov.br, texto compilado, lida em 23/11/2026',
             'Circular BCB 3.978/2020, art. 49 — bcb.gov.br (busca de normas), lida em 23/11/2026',
             'Resolução CMN 4.222/2013, Anexo II (regulamento do FGC), art. 2º — bcb.gov.br (busca de normas), lida em 23/11/2026',
             'Lei 7.357/1985, arts. 32, 33, 47 § 3º e 59 — planalto.gov.br, lida em 23/11/2026',
             'Código Civil (Lei 10.406/2002), arts. 818, 897 parágrafo único e 1.647, III — planalto.gov.br, texto compilado, lida em 23/11/2026',
             'Fora deste simulado por não ter sido conferido: limite de chaves Pix e teto global do FGC']},
  open(CONTEUDO + 'banestes-missao5-bancarios.json', 'w'), ensure_ascii=False, indent=1)
print('ok', dict(c))
