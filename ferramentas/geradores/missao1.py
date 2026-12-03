from caminhos import CONTEUDO
import json
R = CONTEUDO + ''

def Q(topico, enunciado, alts, gabarito, resolucao, conceito, habilidade='aplicar regra'):
    assert gabarito in 'ABCDE' and len(alts) == 5
    return {'enunciado': enunciado, 'alternativas': dict(zip('ABCDE', alts)), 'gabarito': gabarito,
            'resolucao': resolucao, 'topico': topico, 'conceito': conceito, 'habilidade': habilidade}

info = [
    Q('LGPD: dados sensíveis', 'Nos termos da Lei Geral de Proteção de Dados Pessoais (Lei nº 13.709/2018), é considerado dado pessoal sensível o dado',
      ['do número de inscrição no CPF.', 'do endereço residencial do titular.', 'referente à saúde ou à vida sexual.', 'da renda mensal declarada ao banco.', 'do e-mail corporativo do empregado.'],
      'C', 'O art. 5º, II, lista como sensíveis: origem racial ou étnica, convicção religiosa, opinião política, filiação a sindicato ou a organização religiosa, filosófica ou política, dado referente à saúde ou à vida sexual, dado genético ou biométrico. CPF, endereço, renda e e-mail são dados pessoais comuns.',
      'Dado sensível é o que pode gerar discriminação: raça, religião, política, sindicato, saúde, vida sexual, genético e biométrico.', 'lembrar'),
    Q('LGPD: bases legais', 'Para decidir sobre um empréstimo, um banco consulta o histórico de pagamentos do cliente em birôs de crédito. Entre as hipóteses do art. 7º da LGPD, a que ampara diretamente esse tratamento, mesmo sem consentimento, é a',
      ['proteção do crédito.', 'tutela da saúde.', 'realização de estudos por órgão de pesquisa.', 'proteção da vida do titular.', 'execução de políticas públicas pela administração.'],
      'A', 'O art. 7º, X, prevê a "proteção do crédito" como base legal autônoma. É ela que permite consultas e análises de crédito sem depender do consentimento do titular.',
      'Proteção do crédito é base legal própria (art. 7º, X): a análise de crédito não depende de consentimento.'),
    Q('LGPD: decisões automatizadas', 'Um cliente teve o limite de crédito negado por um sistema que decide sozinho, sem participação humana. De acordo com a LGPD, esse cliente tem direito a',
      ['receber o código-fonte do algoritmo utilizado.', 'solicitar a revisão da decisão tomada unicamente com base em tratamento automatizado.', 'indenização automática, independentemente de dano.', 'que todos os seus dados sejam apagados do banco imediatamente.', 'que a decisão seja refeita, obrigatoriamente, pela diretoria do banco.'],
      'B', 'O art. 20 garante ao titular o direito de solicitar a revisão de decisões tomadas unicamente com base em tratamento automatizado. O controlador deve informar os critérios usados, mas respeitando os segredos comercial e industrial (não precisa entregar o código).',
      'Decisão só da máquina: o titular pode pedir revisão e saber os critérios, sem direito ao código-fonte.', 'interpretar'),
    Q('LGPD: agentes e encarregado', 'Na LGPD, a pessoa indicada pelo controlador e pelo operador para atuar como canal de comunicação entre o controlador, os titulares dos dados e a Agência Nacional de Proteção de Dados (ANPD) é o',
      ['operador.', 'encarregado.', 'controlador conjunto.', 'titular.', 'auditor independente.'],
      'B', 'Art. 5º, VIII: o encarregado (DPO) é o canal de comunicação entre controlador, titulares e ANPD. Controlador decide sobre o tratamento; operador trata em nome do controlador.',
      'Controlador decide, operador executa, encarregado (DPO) é o canal com titulares e ANPD.', 'lembrar'),
    Q('Segurança: phishing e engenharia social', 'Um empregado recebe e-mail com a logomarca do banco, avisando que sua senha "expira hoje" e pedindo que clique em um link para "revalidar o acesso". O link leva a uma página idêntica à do banco, em outro endereço. Trata-se de',
      ['ransomware.', 'worm.', 'phishing.', 'ataque de negação de serviço (DDoS).', 'spyware instalado por pendrive.'],
      'C', 'Phishing é a fraude que imita uma fonte confiável para enganar a pessoa e capturar dados (senha, cartão). Usa urgência e página falsa. É engenharia social: o ataque mira a pessoa, não a máquina.',
      'Phishing: mensagem falsa com urgência e link para página clonada. A defesa é conferir o endereço e nunca digitar senha por link.', 'interpretar'),
    Q('Segurança: autenticação', 'Ao acessar o sistema do banco, o empregado digita a senha e, em seguida, um código de seis dígitos gerado por aplicativo no celular. Esse procedimento caracteriza autenticação',
      ['de fator único, por combinar duas senhas.', 'de dois fatores, combinando algo que o usuário sabe com algo que ele possui.', 'biométrica, pois o celular é pessoal.', 'por certificado digital do tipo A3.', 'de dois fatores, combinando algo que o usuário é com algo que ele sabe.'],
      'B', 'Senha = algo que você sabe; código do aplicativo no celular = algo que você possui. Dois fatores de tipos diferentes: autenticação de dois fatores (MFA). Biometria seria "algo que você é".',
      'MFA combina tipos diferentes: sabe (senha), possui (celular, token), é (biometria).', 'aplicar regra'),
    Q('Segurança: backup', 'Uma empresa faz backup completo no domingo e, nos demais dias, copia apenas os arquivos alterados desde o último backup completo. Para restaurar os dados na quinta-feira, ela precisará do backup completo de domingo e',
      ['de todos os backups de segunda a quarta.', 'apenas do backup da quarta-feira.', 'do backup da segunda-feira.', 'de nenhum outro backup.', 'do backup incremental de cada dia, na ordem inversa.'],
      'B', 'Copiar o que mudou desde o último COMPLETO é o backup diferencial: cada dia acumula as mudanças desde domingo. Basta o completo + o diferencial mais recente (quarta). No incremental (desde o último backup de qualquer tipo), seriam necessários todos.',
      'Diferencial: desde o último completo (restaura com 2 arquivos). Incremental: desde o último backup qualquer (restaura com todos).', 'aplicar regra'),
    Q('Google Workspace: Drive', 'Ao compartilhar um arquivo do Google Drive com a permissão de "Comentarista", o destinatário poderá',
      ['editar o conteúdo e compartilhar com outras pessoas.', 'ver o arquivo e adicionar comentários, sem alterar o conteúdo.', 'apenas ver o nome do arquivo na lista.', 'excluir o arquivo da pasta compartilhada.', 'alterar o conteúdo, mas sem comentar.'],
      'B', 'No Drive há três níveis: Leitor (só vê), Comentarista (vê e comenta/sugere) e Editor (altera e pode compartilhar, se o proprietário permitir).',
      'Drive: Leitor vê, Comentarista vê e comenta, Editor altera.', 'lembrar'),
    Q('Google Workspace: Sheets', 'Em uma planilha do Google Sheets, a fórmula =PROCV(A2;D2:F100;3;FALSO) retorna',
      ['a soma dos valores da coluna F.', 'o valor da coluna F na linha em que o conteúdo de A2 for encontrado exatamente na coluna D.', 'o valor da coluna C correspondente a A2.', 'o terceiro maior valor do intervalo D2:F100.', 'o valor da coluna D na terceira linha do intervalo.'],
      'B', 'PROCV procura o valor (A2) na PRIMEIRA coluna do intervalo (D) e devolve o da coluna indicada pelo índice: 3ª coluna de D:F = F. FALSO pede correspondência exata.',
      'PROCV(valor; intervalo; índice; FALSO): procura na 1ª coluna do intervalo e devolve a coluna do índice, com correspondência exata.', 'aplicar regra'),
    Q('Inteligência artificial: aprendizado de máquina', 'Um banco treina um modelo de análise de crédito com o histórico de milhares de clientes, cada um marcado como "pagou" ou "não pagou". Esse tipo de aprendizado de máquina é chamado de',
      ['aprendizado por reforço.', 'aprendizado não supervisionado.', 'aprendizado supervisionado.', 'IA generativa.', 'processamento de linguagem natural.'],
      'C', 'Aprender com exemplos ROTULADOS (cada cliente com a resposta certa) é aprendizado supervisionado. Não supervisionado acha grupos sem rótulo; por reforço aprende por tentativa e recompensa.',
      'Supervisionado = dados com rótulo (a resposta certa); não supervisionado = acha padrões sem rótulo; reforço = tentativa e recompensa.', 'interpretar'),
]

est = [
    Q('Medidas de tendência central', 'Os valores, em milhares de reais, de seis operações de crédito foram: 3, 7, 8, 12, 15 e 20. A mediana desses valores é',
      ['9.', '10.', '10,8.', '11.', '12.'],
      'B', 'Com n = 6 (par), a mediana é a média dos dois valores centrais da lista ordenada: (8 + 12) ÷ 2 = 10. A média seria 65 ÷ 6 ≈ 10,8 (cuidado com essa alternativa).',
      'Mediana com n par: média dos dois do meio, com os dados ordenados.', 'calcular'),
    Q('Medidas de tendência central', 'As notas de nove candidatos foram: 5, 6, 6, 7, 8, 9, 9, 9 e 10. A moda e a mediana dessas notas são, respectivamente,',
      ['9 e 8.', '6 e 8.', '9 e 7,67.', '8 e 9.', '9 e 9.'],
      'A', 'Moda = valor que mais aparece: 9 (três vezes). Mediana com n = 9: o 5º valor ordenado = 8. A média seria 69 ÷ 9 ≈ 7,67.',
      'Moda é o mais frequente; mediana com n ímpar é o valor da posição (n + 1)/2.', 'calcular'),
    Q('Medidas de dispersão', 'Considerando os valores 2, 4, 6 e 8 como uma população, a variância populacional é igual a',
      ['4.', '5.', '6,67.', '20.', '2,24.'],
      'B', 'Média = 20 ÷ 4 = 5. Desvios ao quadrado: 9, 1, 1, 9 → soma 20. Variância populacional = 20 ÷ N = 20 ÷ 4 = 5. Dividindo por n − 1 = 3 (amostral) daria 6,67; a raiz de 5 (≈ 2,24) é o desvio padrão.',
      'Variância populacional: média dos quadrados dos desvios (divide por N); amostral divide por n − 1.', 'calcular'),
    Q('Medidas de dispersão', 'Na agência A, o saldo médio das contas é R$ 2.000,00, com desvio padrão de R$ 400,00. Na agência B, o saldo médio é R$ 5.000,00, com desvio padrão de R$ 750,00. Com base no coeficiente de variação, é correto afirmar que',
      ['A é mais homogênea, pois tem menor desvio padrão.', 'B é mais homogênea, com CV de 15% contra 20% de A.', 'as duas têm a mesma dispersão relativa.', 'B é mais dispersa, pois tem maior desvio padrão.', 'A tem CV de 15% e B, de 20%.'],
      'B', 'CV = desvio ÷ média. A: 400 ÷ 2.000 = 20%. B: 750 ÷ 5.000 = 15%. Menor CV = mais homogênea. O desvio padrão sozinho engana quando as médias são diferentes.',
      'Para comparar séries com médias diferentes, use o CV (desvio ÷ média): menor CV, mais homogênea.', 'interpretar'),
    Q('Medidas de dispersão', 'Os salários de uma equipe têm desvio padrão de R$ 300,00. Todos recebem reajuste de 10% e, depois, um bônus fixo de R$ 100,00. O novo desvio padrão dos salários será',
      ['R$ 300,00.', 'R$ 310,00.', 'R$ 330,00.', 'R$ 430,00.', 'R$ 400,00.'],
      'C', 'Multiplicar todos por 1,10 multiplica o desvio padrão por 1,10: 300 × 1,1 = 330. Somar a mesma constante (R$ 100) a todos não altera a dispersão. Resultado: R$ 330,00.',
      'Somar constante não muda o desvio padrão; multiplicar por k multiplica o desvio por k.', 'aplicar regra'),
    Q('Probabilidade', 'Uma urna tem 5 bolas azuis, 3 vermelhas e 2 brancas. Retirando-se duas bolas, sucessivamente e sem reposição, a probabilidade de ambas serem azuis é',
      ['1/4.', '2/9.', '1/5.', '5/18.', '4/9.'],
      'B', 'Primeira azul: 5/10. Segunda azul, sem reposição: 4/9. P = 5/10 × 4/9 = 20/90 = 2/9. Com reposição seria 1/2 × 1/2 = 1/4.',
      'Sem reposição, o total e os favoráveis diminuem a cada retirada; multiplica as probabilidades sucessivas.', 'calcular'),
    Q('Probabilidade', 'Em um banco, 60% dos clientes têm conta-corrente, 40% têm poupança e 25% têm os dois produtos. Escolhendo-se um cliente ao acaso, a probabilidade de ele não ter nenhum dos dois produtos é',
      ['0%.', '15%.', '25%.', '35%.', '75%.'],
      'C', 'P(corrente ou poupança) = 60% + 40% − 25% = 75%. Nenhum dos dois = 100% − 75% = 25%. Sem descontar a interseção, a soma passaria de 100%.',
      'União: P(A ∪ B) = P(A) + P(B) − P(A ∩ B); "nenhum" é o complementar da união.', 'calcular'),
    Q('Probabilidade condicional e independência', 'De 200 clientes, 80 têm cartão de crédito, e 20 deles estão inadimplentes. Dos 120 sem cartão, 12 estão inadimplentes. Sorteando-se um cliente inadimplente, a probabilidade de ele ter cartão é',
      ['10%.', '16%.', '25%.', '40%.', '62,5%.'],
      'E', 'A condição é "é inadimplente": o novo total são os 32 inadimplentes (20 + 12). Desses, 20 têm cartão: 20 ÷ 32 = 62,5%. Os 25% (20 ÷ 80) respondem outra pergunta: a chance de inadimplência entre quem tem cartão.',
      'Na condicional, o "sabendo que" vira o novo total: P(A | B) = casos de A dentro de B ÷ casos de B.', 'interpretar'),
    Q('Probabilidade condicional e independência', 'Os eventos A e B são independentes, com P(A) = 0,3 e P(B) = 0,5. A probabilidade de ocorrer A ou B é',
      ['0,15.', '0,20.', '0,35.', '0,50.', '0,65.'],
      'E', 'Independentes: P(A ∩ B) = 0,3 × 0,5 = 0,15. União: 0,3 + 0,5 − 0,15 = 0,65. Somar direto daria 0,80, que nem está entre as opções: a interseção precisa ser descontada.',
      'Independência: P(A ∩ B) = P(A) · P(B); depois aplica a regra da união.', 'calcular'),
    Q('Distribuição normal', 'O tempo de atendimento em uma agência segue distribuição normal com média de 12 minutos e desvio padrão de 2 minutos. O percentual aproximado de atendimentos que duram entre 8 e 16 minutos é',
      ['34%.', '50%.', '68%.', '95%.', '99,7%.'],
      'D', 'De 8 a 16 é média ± 2 desvios (12 ± 4). Pela regra empírica: ±1σ ≈ 68%, ±2σ ≈ 95%, ±3σ ≈ 99,7%.',
      'Normal: ±1 desvio ≈ 68%, ±2 ≈ 95%, ±3 ≈ 99,7% dos dados.', 'aplicar regra'),
]

def L(lugar, frente, verso):
    return {'lugar': lugar, 'frente': frente, 'verso': verso}

lacunas = [
    L(['Produtos e serviços bancários', 'Meios de pagamento'], 'Cheque: prazo de apresentação', '**30 dias** se for da mesma praça de pagamento; **60 dias** se for de outra praça, contados da emissão (Lei 7.357/1985, art. 33).'),
    L(['Produtos e serviços bancários', 'Meios de pagamento'], 'Cheque: prazo de prescrição', '**6 meses** contados do **fim do prazo de apresentação** (art. 59). Depois disso, o credor ainda pode cobrar por outras ações, como a de enriquecimento sem causa.'),
    L(['Produtos e serviços bancários', 'Meios de pagamento'], 'Cheque pré-datado (pós-datado): o banco pode pagar antes da data?', 'Sim. O cheque é **ordem de pagamento à vista**: apresentado antes da data indicada, é pago no dia da apresentação (art. 32). Apresentar antes pode gerar dano moral (Súmula 370 do STJ), mas o banco paga.'),
    L(['Produtos e serviços bancários', 'Meios de pagamento'], 'Cheque cruzado', 'Dois traços paralelos na frente. **Geral** (traços em branco): só pode ser pago a um banco ou a cliente do banco sacado, **mediante crédito em conta**. **Especial** (nome de um banco entre os traços): só ao banco indicado ou, se o indicado for o próprio sacado, a cliente dele, mediante crédito em conta (Lei 7.357/1985, arts. 44 e 45).'),
    L(['Produtos e serviços bancários', 'Crédito'], 'Aval x fiança', '**Aval**: garantia de **título de crédito** (cheque, nota promissória); o avalista responde **solidariamente**, sem benefício de ordem. **Fiança**: **contrato** acessório; o fiador pode exigir que primeiro se executem os bens do devedor (**benefício de ordem**, Código Civil, art. 827). Perde esse benefício se renunciou, se se obrigou como principal pagador ou devedor solidário, ou se o devedor é insolvente ou falido (art. 828).'),
    L(['Produtos e serviços bancários', 'Crédito'], 'Aval e fiança: precisa da autorização do cônjuge?', 'Sim, nos dois casos (**outorga conjugal**, Código Civil, art. 1.647, III), exceto no regime de **separação absoluta** de bens.'),
    L(['Produtos e serviços bancários', 'Crédito'], 'Garantias reais: hipoteca, penhor e alienação fiduciária', '**Hipoteca**: imóvel (o bem fica com o devedor). **Penhor**: bem móvel, em regra entregue ao credor. **Alienação fiduciária**: a propriedade fica com o credor até a quitação (comum em veículos e imóveis financiados).'),
]

def mover(q, alvo):
    letras = 'ABCDE'
    i, j = letras.index(q['gabarito']), letras.index(alvo)
    v = [q['alternativas'][x] for x in letras]
    v[i], v[j] = v[j], v[i]
    q['alternativas'] = dict(zip(letras, v)); q['gabarito'] = alvo

def crescente(q):
    import re
    letras = 'ABCDE'
    certa = q['alternativas'][q['gabarito']]
    def num(t):
        t = t.replace('R$ ', '').replace('.', '').rstrip('%').rstrip('.').replace(',', '.').rstrip('%')
        if '/' in t: a, b = t.split('/'); return float(a) / float(b)
        return float(re.sub('[^0-9.]', '', t))
    v = sorted(q['alternativas'].values(), key=num)
    q['alternativas'] = dict(zip(letras, v)); q['gabarito'] = letras[v.index(certa)]

for q, alvo in zip(info, 'CABDEBADEC'):
    mover(q, alvo)
mover(est[1], 'D'); mover(est[3], 'A')
for k in (0, 2, 4, 5, 6, 8, 9):
    crescente(est[k])

sims = [
    ('banestes-missao1-informatica.json', 'banestes-missao1-informatica-v1', 'Simulado: primeiro contato com Informática',
     'Informática e Comportamentos Digitais', info,
     '10 questões no estilo FCC para medir a matéria pela primeira vez (peso 2): LGPD (sensíveis, bases legais, decisões automatizadas, encarregado), phishing, MFA, backup, Drive, Sheets e aprendizado de máquina.'),
    ('banestes-missao1-estatistica.json', 'banestes-missao1-estatistica-v1', 'Simulado: primeiro contato com Estatística',
     'Probabilidade e Estatística', est,
     '10 questões no estilo FCC para medir a matéria pela primeira vez (peso 2): mediana, moda, variância, coeficiente de variação, probabilidade (sem reposição, união, condicional, independência) e distribuição normal.'),
]

cx = json.load(open(R + 'caixa.json'))
for arq, iid, titulo, materia, qs, desc in sims:
    with open(R + arq, 'w') as f:
        f.write(json.dumps({'tema': titulo.replace('Simulado: ', '').capitalize(), 'materia': materia, 'banca': 'FCC', 'questoes': qs}, ensure_ascii=False, indent=1) + '\n')
    if not any(i['id'] == iid for i in cx['itens']):
        cx['itens'].append({'id': iid, 'tipo': 'simulado', 'titulo': titulo, 'descricao': desc, 'arquivo': arq, 'data': '2026-11-20'})
    print(arq, len(qs), 'gabaritos', ''.join(q['gabarito'] for q in qs))

arq, iid = 'banestes-missao1-lacunas-cartoes.json', 'banestes-missao1-lacunas-v1'
with open(R + arq, 'w') as f:
    f.write(json.dumps({'materia': 'Conhecimentos Bancários', 'cartoes': lacunas}, ensure_ascii=False, indent=1) + '\n')
if not any(i['id'] == iid for i in cx['itens']):
    cx['itens'].append({'id': iid, 'tipo': 'cartoes', 'titulo': 'Flashcards: as lacunas do seu simulado de Bancários', 'descricao': f'{len(lacunas)} cartões sobre o que você errou ou acertou com dúvida em 19/11: cheque (prazos, pré-datado, cruzado), aval x fiança, e garantias reais. (Títulos públicos ficam para quando der para conferir no Tesouro.)', 'arquivo': arq, 'data': '2026-11-20'})
print(arq, len(lacunas))
with open(R + 'caixa.json', 'w') as f:
    f.write(json.dumps(cx, ensure_ascii=False, indent=2) + '\n')
