from caminhos import CONTEUDO
import json
R = CONTEUDO + ''

def L(lugar, frente, verso=''):
    return {'lugar': lugar, 'frente': frente, 'verso': verso}

est = [
    L(['Fundamentos', 'População e amostra'], 'População x amostra', '**População**: todos os elementos que interessam ao estudo. **Amostra**: a parte observada, que deve representar a população.'),
    L(['Fundamentos', 'Técnicas de amostragem'], 'Tipos de amostragem probabilística', '**Aleatória simples** (todos com a mesma chance), **sistemática** (de k em k), **estratificada** (sorteio dentro de cada grupo homogêneo) e **por conglomerados** (sorteia grupos inteiros).'),
    L(['Medidas de tendência central', 'Mediana'], 'Como achar a mediana?', 'Ordene os dados. Com n ímpar, é o valor do meio; com n par, a **média dos dois do meio**. Ex.: 2, 4, 7, 9 → (4 + 7)/2 = 5,5.'),
    L(['Medidas de tendência central', 'Moda'], 'Moda', 'O valor que mais se repete. Pode não existir (amodal) ou haver mais de uma (bimodal, multimodal).'),
    L(['Medidas de tendência central', 'Média'], 'Média com valores extremos: o que acontece?', 'A média é **puxada pelos extremos**; a mediana não. Com renda, por exemplo, a mediana representa melhor o "típico".'),
    L(['Medidas de dispersão', 'Amplitude'], 'Amplitude total', '$$A = x_{\\text{máx}} - x_{\\text{mín}}$$ Simples, mas só olha os extremos.'),
    L(['Medidas de dispersão', 'Variância'], 'Variância populacional x amostral', r'$$\sigma^2 = \dfrac{\sum (x - \mu)^2}{N} \qquad s^2 = \dfrac{\sum (x - \bar{x})^2}{n - 1}$$ Na amostra, divide por **n − 1**.'),
    L(['Medidas de dispersão', 'Desvio padrão'], 'Desvio padrão', r'A raiz da variância: $\sigma = \sqrt{\sigma^2}$. Fica **na mesma unidade dos dados**, por isso é mais fácil de interpretar.'),
    L(['Medidas de dispersão', 'Coeficiente de variação'], 'Coeficiente de variação (CV)', r'$$CV = \dfrac{s}{\bar{x}} \times 100\%$$ Dispersão **relativa**: compara séries com médias ou unidades diferentes. Menor CV = mais homogêneo.'),
    L(['Medidas de dispersão', 'Desvio padrão'], 'Somar ou multiplicar todos os dados por uma constante', 'Somar k: a média soma k, o **desvio padrão não muda**. Multiplicar por k: média e desvio padrão ficam ×k, a **variância ×k²**.'),
    L(['Probabilidade', 'Espaço amostral e eventos'], 'Probabilidade clássica e complementar', r'$P(A) = \dfrac{\text{casos favoráveis}}{\text{casos possíveis}}$ (resultados equiprováveis). Complementar: $P(\bar{A}) = 1 - P(A)$.'),
    L(['Probabilidade', 'Espaço amostral e eventos'], 'Probabilidade da união', r'$$P(A \cup B) = P(A) + P(B) - P(A \cap B)$$ Se forem mutuamente exclusivos, $P(A \cap B) = 0$.'),
    L(['Probabilidade', 'Probabilidade condicional'], 'Probabilidade condicional', r'$$P(A \mid B) = \dfrac{P(A \cap B)}{P(B)}$$ A chance de A **sabendo que** B ocorreu.'),
    L(['Probabilidade', 'Eventos independentes'], 'Eventos independentes', r'Um não muda a chance do outro: $P(A \cap B) = P(A) \cdot P(B)$. Ex.: duas caras seguidas = $\tfrac{1}{2} \cdot \tfrac{1}{2} = \tfrac{1}{4}$.'),
    L(['Distribuição normal'], 'Distribuição normal: forma e regra 68–95–99,7', 'Simétrica em sino, com **média = mediana = moda**. Cerca de **68%** dos dados ficam a 1 desvio padrão da média, **95%** a 2 e **99,7%** a 3.'),
    L(['Distribuição normal'], 'Padronização (escore z)', r'$$z = \dfrac{x - \mu}{\sigma}$$ Quantos desvios padrão o valor está acima (+) ou abaixo (−) da média.'),
    L(['Aplicações e indicadores'], 'Média maior que a mediana indica…', 'Distribuição **assimétrica à direita** (positiva): poucos valores altos puxam a média para cima.'),
]

rl = [
    L(['Contagem', 'Princípio multiplicativo e aditivo'], 'Princípio multiplicativo x aditivo', 'Etapas sucessivas ("**e**"): **multiplica** as possibilidades. Casos que se excluem ("**ou**"): **soma**. Ex.: 3 camisas e 2 calças = 6 combinações de roupa.'),
    L(['Contagem', 'Permutações'], 'Permutação simples e com repetição', r'Simples: $P_n = n!$ (ordenar n itens distintos). Com repetição: $\dfrac{n!}{a!\,b!\,\cdots}$. Ex.: anagramas de ARARA = $\dfrac{5!}{3!\,2!} = 10$.'),
    L(['Contagem', 'Combinações simples'], 'Arranjo x combinação: como decidir?', r'**A ordem importa** (pódio, senha): arranjo $A_{n,p} = \dfrac{n!}{(n-p)!}$. **Não importa** (comissão, grupo): combinação $C_{n,p} = \dfrac{n!}{p!\,(n-p)!}$.'),
    L(['Números', 'Múltiplos e divisores'], 'MMC ou MDC no problema?', '**MMC**: quando as coisas **voltam a coincidir** (ônibus que saem juntos de novo). **MDC**: quando é para **dividir no maior pedaço igual** possível.'),
    L(['Números', 'Frações'], 'Divisão de frações', r'Mantém a primeira e multiplica pelo inverso da segunda: $\dfrac{a}{b} \div \dfrac{c}{d} = \dfrac{a}{b} \cdot \dfrac{d}{c}$.'),
    L(['Proporcionalidade', 'Divisão em partes proporcionais'], 'Dividir R$ 900 em partes diretamente proporcionais a 2, 3 e 4', r'Constante: $k = \dfrac{900}{2+3+4} = 100$ → partes de **R$ 200, R$ 300 e R$ 400**.'),
    L(['Proporcionalidade', 'Regra de três'], 'Regra de três: direta ou inversa?', '**Direta**: as duas grandezas crescem juntas (mais horas, mais peças). **Inversa**: uma cresce e a outra cai (mais operários, menos dias). Na inversa, inverta a razão antes de multiplicar em cruz.'),
    L(['Proporcionalidade', 'Porcentagem, acréscimos e descontos'], 'Aumento e desconto pelo fator', r'Aumento de p%: multiplique por $(1 + p)$. Desconto de p%: por $(1 - p)$. Ex.: +20% → ×1,20; −15% → ×0,85.'),
    L(['Raciocínio lógico', 'Hipóteses e conclusões válidas'], 'Negação de "Todo A é B"', '**"Algum A não é B"** (basta um contraexemplo). Errado: "Nenhum A é B".'),
    L(['Raciocínio lógico', 'Hipóteses e conclusões válidas'], 'Negação de "Nenhum A é B"', '**"Algum A é B"**.'),
    L(['Raciocínio lógico', 'Hipóteses e conclusões válidas'], 'Leis de De Morgan', r'$\neg(p \wedge q) \equiv \neg p \vee \neg q$ e $\neg(p \vee q) \equiv \neg p \wedge \neg q$. Ex.: a negação de "estudo **e** trabalho" é "não estudo **ou** não trabalho".'),
    L(['Raciocínio lógico', 'Hipóteses e conclusões válidas'], 'Quando "se p, então q" é falsa?', 'Só quando **p é verdadeira e q é falsa** (V → F). Nos outros três casos, a condicional é verdadeira.'),
    L(['Raciocínio lógico', 'Hipóteses e conclusões válidas'], 'Equivalências e negação da condicional', r'$p \to q \equiv \neg q \to \neg p \equiv \neg p \vee q$. A **negação** de $p \to q$ é $p \wedge \neg q$ ("p e não q").'),
    L(['Raciocínio lógico', 'Relações arbitrárias (pessoas, lugares, objetos)'], 'Como atacar questão de associação lógica (quem é quem)?', 'Monte uma **tabela** pessoas × atributos, marque as afirmações diretas (sim/não), elimine por linha e coluna e só então deduza o que sobrou.'),
    L(['Noções de estatística', 'Média ponderada'], 'Média ponderada', r'$$\bar{x} = \dfrac{\sum x_i\, p_i}{\sum p_i}$$ Ex.: notas 6 (peso 1) e 9 (peso 2) → $\dfrac{6 + 18}{3} = 8$.'),
]

atu = [
    L(['Inovação financeira', 'Pix'], 'Quando o Pix começou e o que é o Pix Automático?', 'O Pix começou a funcionar para todos em **novembro de 2020**. O **Pix Automático** (2025) permite pagamentos recorrentes, como contas e assinaturas, com autorização prévia do pagador.'),
    L(['Inovação financeira', 'Moedas digitais'], 'Drex', 'É o nome do projeto do **Banco Central** para uma plataforma de **real digital**, com operações tokenizadas no sistema financeiro. É diferente das criptomoedas privadas.'),
    L(['Inovação financeira', 'Moedas digitais'], 'Marco legal dos criptoativos', 'A **Lei 14.478/2022** regula os prestadores de serviços de ativos virtuais. O **Banco Central** foi designado o órgão regulador.'),
    L(['Inovação financeira', 'Fintechs e bancos digitais'], 'SCD e SEP (fintechs de crédito)', '**SCD** (Sociedade de Crédito Direto): empresta com **capital próprio**. **SEP** (Sociedade de Empréstimo entre Pessoas): conecta quem empresta a quem toma (*peer-to-peer*). Criadas pela Resolução CMN 4.656/2018.'),
    L(['Inovação financeira', 'Open Finance'], 'Para o cliente, qual a vantagem do Open Finance?', 'Levar seu histórico para outra instituição e conseguir **ofertas melhores** de crédito e investimento, além de iniciar pagamentos por outros apps, sempre com o **seu consentimento**.'),
    L(['Política monetária', 'Inflação'], 'IPCA x IGP-M', '**IPCA** (IBGE): índice **oficial** da inflação, usado na meta. **IGP-M** (FGV): mais sensível a preços no atacado e ao câmbio, usado em muitos contratos de aluguel.'),
    L(['Política monetária', 'Juros e impactos na economia'], 'Como os juros altos afetam o banco e o cliente?', 'Crédito mais caro e menos demanda por empréstimo. Renda fixa paga mais e a inadimplência tende a subir, o que exige mais cuidado na concessão de crédito.'),
    L(['Mercado financeiro e de capitais', 'Principais indicadores'], 'CDI', 'Taxa dos empréstimos de um dia entre bancos, muito próxima da Selic. É a **referência da renda fixa**: um CDB que paga "100% do CDI" acompanha essa taxa.'),
    L(['Mercado financeiro e de capitais', 'Principais indicadores'], 'Ibovespa', 'O principal índice da bolsa brasileira (B3): mostra o desempenho médio das ações mais negociadas.'),
    L(['Cidadania financeira', 'Inclusão financeira'], 'O que é inclusão financeira?', 'Acesso e **uso adequado** de serviços financeiros (conta, pagamento, crédito, seguro), com informação e proteção, por toda a população. O Pix acelerou essa inclusão.'),
    L(['Finanças sustentáveis e ESG'], 'PRSAC (Resolução CMN 4.945/2021)', 'Política de **Responsabilidade Social, Ambiental e Climática** que as instituições financeiras devem ter, integrando esses riscos à gestão e ao negócio.'),
    L(['Finanças sustentáveis e ESG'], 'Títulos verdes (green bonds)', 'Títulos de dívida cujos recursos financiam **projetos com benefício ambiental**, como energia renovável e eficiência energética.'),
]

info = [
    L(['Segurança da informação', 'Malware e vírus'], 'Vírus, worm e cavalo de Troia', '**Vírus**: precisa de um arquivo hospedeiro e de execução. **Worm**: se espalha **sozinho** pela rede. **Cavalo de Troia**: parece legítimo e esconde a função maliciosa.'),
    L(['Segurança da informação', 'Malware e vírus'], 'Ransomware, spyware e keylogger', '**Ransomware**: criptografa os dados e pede **resgate**. **Spyware**: espiona e envia informações. **Keylogger**: grava o que é digitado (senhas).'),
    L(['Segurança da informação', 'Phishing e engenharia social'], 'Phishing e engenharia social', 'Golpe que **engana a pessoa** (não a máquina): e-mail, SMS ou ligação falsa que se passa pelo banco para roubar senha ou dados. O banco **nunca** pede senha ou código por mensagem.'),
    L(['Segurança da informação', 'Senhas e autenticação'], 'Autenticação multifator (MFA)', 'Combina fatores de tipos diferentes: algo que você **sabe** (senha), algo que você **tem** (celular, token) e algo que você **é** (biometria).'),
    L(['Segurança da informação', 'Boas práticas corporativas'], 'Backup completo, incremental e diferencial', '**Completo**: copia tudo. **Incremental**: só o que mudou desde o **último backup de qualquer tipo**. **Diferencial**: o que mudou desde o **último completo**.'),
    L(['Segurança da informação', 'Boas práticas corporativas'], 'Os três pilares da segurança da informação', '**Confidencialidade** (só quem pode vê), **integridade** (não é alterada indevidamente) e **disponibilidade** (está acessível quando precisa).'),
    L(['Fundamentos de informática', 'Computação em nuvem'], 'IaaS, PaaS e SaaS', '**IaaS**: infraestrutura (servidores virtuais). **PaaS**: plataforma para desenvolver. **SaaS**: o software pronto pelo navegador, como o **Google Workspace**.'),
    L(['Fundamentos de informática', 'Internet, intranet e navegadores'], 'Internet, intranet e extranet', '**Internet**: rede pública mundial. **Intranet**: rede **interna** da empresa, com as mesmas tecnologias. **Extranet**: parte da intranet aberta a parceiros autorizados.'),
    L(['Fundamentos de informática', 'Internet, intranet e navegadores'], 'HTTPS e o cadeado', 'O HTTPS **criptografa** a comunicação (TLS) entre o navegador e o site. O cadeado indica conexão cifrada, mas **não garante** que o site seja legítimo.'),
    L(['Google Workspace', 'Drive'], 'Níveis de permissão ao compartilhar no Google Drive', '**Leitor** (só vê), **comentarista** (vê e comenta) e **editor** (altera e pode compartilhar).'),
    L(['Google Workspace', 'Sheets'], 'Google Sheets: SOMA e PROCV', '`=SOMA(A1:A10)` soma o intervalo. `=PROCV(valor; intervalo; coluna; FALSO)` procura o valor na 1ª coluna e devolve o da coluna indicada (FALSO = correspondência exata).'),
    L(['Google Workspace', 'Gemini no Workspace'], 'Gemini no Google Workspace', 'Assistente de IA generativa integrado ao Gmail, Docs, Sheets, Slides e Meet: resume, redige, organiza dados e gera conteúdo a partir de comandos em linguagem natural.'),
    L(['Inteligência artificial', 'Aprendizado de máquina'], 'Aprendizado supervisionado, não supervisionado e por reforço', '**Supervisionado**: aprende com exemplos **rotulados** (crédito aprovado ou não). **Não supervisionado**: acha padrões sem rótulo (segmentar clientes). **Por reforço**: aprende por tentativa, com recompensa.'),
    L(['Inteligência artificial', 'IA generativa e chatbots'], 'O que é "alucinação" em IA generativa?', 'Quando o modelo **inventa** informação com aparência de verdade. Por isso a resposta da IA precisa ser **conferida** antes de ser usada com o cliente.'),
    L(['Inteligência artificial', 'Riscos, vieses e explicabilidade'], 'Viés e explicabilidade na IA do banco', '**Viés**: o modelo repete distorções dos dados (pode discriminar). **Explicabilidade**: conseguir explicar **por que** a IA decidiu, como negar um crédito, o que a LGPD exige ao permitir pedir revisão.'),
]

pacotes = [
    ('banestes-estatistica-cartoes.json', 'Probabilidade e Estatística', est, 'banestes-estatistica-cartoes-v1', 'Flashcards: Probabilidade e Estatística', 'amostragem, média, mediana e moda, dispersão (variância, desvio padrão, CV), probabilidade (união, condicional, independência) e distribuição normal, com as fórmulas montadas.'),
    ('banestes-rl-cartoes.json', 'Matemática e Raciocínio Lógico', rl, 'banestes-rl-cartoes-v1', 'Flashcards: Matemática e Raciocínio Lógico', 'contagem (arranjo x combinação), MMC e MDC, frações, divisão proporcional, regra de três, porcentagem e lógica (negações, De Morgan, condicional).'),
    ('banestes-atualidades-cartoes.json', 'Atualidades do Mercado Financeiro', atu, 'banestes-atualidades-cartoes-v1', 'Flashcards: Atualidades do Mercado Financeiro', 'Pix e Pix Automático, Drex, criptoativos, fintechs (SCD e SEP), Open Finance, IPCA x IGP-M, CDI, Ibovespa, inclusão financeira e finanças sustentáveis. Sem números que mudam toda semana (como a Selic do dia).'),
    ('banestes-informatica-cartoes.json', 'Informática e Comportamentos Digitais', info, 'banestes-informatica-cartoes-v1', 'Flashcards: Informática, segurança digital e IA', 'malware, phishing, MFA, backup, os pilares da segurança, nuvem, intranet, HTTPS, Google Drive e Sheets, Gemini e IA no banco (aprendizado de máquina, alucinação, viés e explicabilidade).'),
]
cx = json.load(open(R + 'caixa.json'))
for arq, materia, cartoes, iid, titulo, desc in pacotes:
    with open(R + arq, 'w') as f:
        f.write(json.dumps({'materia': materia, 'cartoes': cartoes}, ensure_ascii=False, indent=1) + '\n')
    if not any(i['id'] == iid for i in cx['itens']):
        cx['itens'].append({'id': iid, 'tipo': 'cartoes', 'titulo': titulo, 'descricao': f'{len(cartoes)} cartões: {desc} Entram no mapa do edital; o que já existir não duplica.', 'arquivo': arq, 'data': '2026-11-19'})
    print(arq, len(cartoes))
with open(R + 'caixa.json', 'w') as f:
    f.write(json.dumps(cx, ensure_ascii=False, indent=2) + '\n')
