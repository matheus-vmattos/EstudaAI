from caminhos import CONTEUDO
import json, statistics as st
from fractions import Fraction as F
R = CONTEUDO + ''

# ---------- contas conferidas antes de escrever ----------
assert st.mean([4, 6, 8, 10, 12]) == 8
assert st.median([3, 9, 1, 7, 5, 17]) == 6 and st.mean([3, 9, 1, 7, 5, 17]) == 7
assert st.multimode([2, 3, 3, 5, 7, 7, 8]) == [3, 7]
assert st.pvariance([F(10), F(12), F(14)]) == F(8, 3) and st.variance([F(10), F(12), F(14)]) == 4
assert st.pvariance([F(2), F(4), F(6), F(8)]) == 5 and st.variance([F(2), F(4), F(6), F(8)]) == F(20, 3)
assert F(2, 10) == F(1, 5) and F(5, 20) == F(1, 4)  # CV A 20%, B 25%
assert (50 + 10) * 2 == 120 and 4 * 2 == 8
assert F(3, 6) == F(1, 2)  # primos no dado: 2, 3, 5
assert 1 - F(1, 8) == F(7, 8)
assert F(90, 150) == F(3, 5) and F(90, 120) == F(3, 4)
assert F(4, 10) * F(5, 10) == F(2, 10) and F(4, 10) + F(5, 10) - F(2, 10) == F(7, 10) and F(2, 10) / F(5, 10) == F(4, 10)
assert st.median([5, 6, 6, 7, 8, 9, 9, 9, 10]) == 8 and F(69, 9) == F(23, 3)
assert F(20, 32) == F(5, 8)
assert sum([4, 16, 36, 64]) / 4 - 25 == 5  # forma de cálculo da variância

NOTAS = [
 (['Medidas de tendência central'], r'''## Média, mediana e moda — o mapa

| | O que é | Puxada por extremos? |
|---|---|---|
| **Média** | a soma ÷ a quantidade | **sim** |
| **Mediana** | o valor do **meio** da lista ordenada | não |
| **Moda** | o valor que **mais se repete** | não |

==Mediana é o meio; média é a conta.==

> **PEGADINHA** A FCC põe a média entre as alternativas de uma questão que pede a mediana (e vice-versa). Leia o que o enunciado pede antes de calcular.

**Assimetria** (cai em prova):
- simétrica: média = mediana = moda;
- **à direita** (positiva, poucos valores muito altos): moda < mediana < **média**;
- **à esquerda** (negativa): **média** < mediana < moda.'''),
 (['Medidas de tendência central', 'Média'], r'''## Média aritmética

$$\bar{x} = \frac{\sum x_i}{n}$$

**Exemplo:** 4, 6, 8, 10, 12 → soma 40 ÷ 5 = **8**.

**Média ponderada** (cada valor com seu peso):
$$\bar{x} = \frac{\sum x_i\,p_i}{\sum p_i}$$
Notas 6 (peso 1) e 9 (peso 2): $\frac{6 + 18}{3} = 8$.

**Propriedades que a FCC cobra:**
- somar uma constante a todos os valores soma essa constante à média;
- multiplicar todos por k multiplica a média por k;
- a soma dos desvios em relação à média é **zero**.

> **PEGADINHA** A média é **puxada pelos extremos**. Com salários (poucos muito altos), a média fica acima do "típico"; a mediana representa melhor.'''),
 (['Medidas de tendência central', 'Mediana'], r'''## Mediana: o valor do meio

1. **Ordene** os dados (sempre!).
2. n **ímpar**: é o valor na posição $\frac{n+1}{2}$.
3. n **par**: é a **média dos dois do meio**.

**Exemplo ímpar** (n = 9): 5, 6, 6, 7, **8**, 9, 9, 9, 10 → posição 5 → **8**.
A média dessa lista é 69 ÷ 9 ≈ 7,67: ==não confunda==.

**Exemplo par** (n = 6): 1, 3, **5, 7**, 9, 17 → $\frac{5 + 7}{2} =$ **6** (a média seria 42 ÷ 6 = 7).

> **PEGADINHA** Esquecer de ordenar. Em 3, 9, 1, 7, 5, 17 o "do meio" não é 1 nem 7: ordene primeiro.

Dados em tabela de frequência: a mediana está na classe que contém a posição n/2 (use a frequência acumulada).'''),
 (['Medidas de tendência central', 'Moda'], r'''## Moda: o que mais se repete

- 2, 3, 3, 5, 7, 7, 8 → o 3 e o 7 aparecem duas vezes: **bimodal** (moda = 3 e 7).
- 1, 2, 3, 4 → ninguém se repete: **amodal** (não há moda).
- Em tabela de frequência: a **classe modal** é a de maior frequência.

> **PEGADINHA** "Não há moda" é diferente de "moda = 0". E pode haver mais de uma moda.'''),
 (['Medidas de dispersão'], r'''## Dispersão: o quanto os dados se espalham

Duas turmas com média 7 podem ser muito diferentes: uma com todos tirando 7, outra com metade 4 e metade 10. A **média é igual**; a **dispersão**, não.

| Medida | Fórmula | Unidade |
|---|---|---|
| Amplitude | máx − mín | a dos dados |
| Variância | média dos quadrados dos desvios | **ao quadrado** |
| Desvio padrão | $\sqrt{\text{variância}}$ | a dos dados |
| Coeficiente de variação | $\frac{s}{\bar{x}}$ | **sem unidade (%)** |

**O que acontece quando muda todo mundo:**
- **somar** k a todos: média + k; variância e desvio padrão **não mudam**;
- **multiplicar** por k: média × k; desvio padrão × |k|; variância × k².

> **PEGADINHA** Bônus fixo para todos os funcionários não muda o desvio padrão dos salários. Reajuste percentual muda.'''),
 (['Medidas de dispersão', 'Amplitude'], r'''## Amplitude total

$$A = x_{\text{máx}} - x_{\text{mín}}$$

10, 12, 15, 30 → 30 − 10 = **20**.

É a medida mais simples, mas só olha os **dois extremos**: um único valor fora da curva muda tudo.'''),
 (['Medidas de dispersão', 'Variância'], r'''## Variância

**População** (todos os dados) e **amostra** (parte deles):
$$\sigma^2 = \frac{\sum (x_i - \mu)^2}{N} \qquad s^2 = \frac{\sum (x_i - \bar{x})^2}{n - 1}$$

**Passo a passo** com 2, 4, 6, 8:
1. média = 20 ÷ 4 = 5;
2. desvios: −3, −1, 1, 3;
3. quadrados: 9, 1, 1, 9 → soma **20**;
4. população: 20 ÷ 4 = **5**; amostra: 20 ÷ 3 ≈ **6,67**.

Atalho (população): $\sigma^2 = \overline{x^2} - \bar{x}^2$ → (4 + 16 + 36 + 64) ÷ 4 − 5² = 30 − 25 = **5**.

> **PEGADINHA** Amostra divide por **n − 1**. Se o enunciado diz "amostra", não use N.'''),
 (['Medidas de dispersão', 'Desvio padrão'], r'''## Desvio padrão

$$\sigma = \sqrt{\sigma^2}$$

É a raiz da variância, e por isso volta para a **unidade dos dados** (reais, minutos, pontos). É a medida de dispersão mais usada.

Na lista 2, 4, 6, 8: variância 5 → desvio padrão $\sqrt{5} \approx 2{,}24$.

**Constantes:**
- salários com desvio de R$ 300; **reajuste de 10%** → desvio R$ 330;
- depois, **bônus de R$ 100** para todos → o desvio continua R$ 330.

No mercado financeiro, o desvio padrão dos retornos é a medida clássica de **risco** (volatilidade).'''),
 (['Medidas de dispersão', 'Coeficiente de variação'], r'''## Coeficiente de variação (CV)

$$CV = \frac{s}{\bar{x}} \times 100\%$$

Dispersão **relativa**: serve para comparar séries com médias (ou unidades) diferentes. **Menor CV = mais homogênea** (ou menos risco por unidade de retorno).

**Exemplo:**
- agência A: média R$ 2.000, desvio R$ 400 → CV = **20%**;
- agência B: média R$ 5.000, desvio R$ 750 → CV = **15%**.

B tem desvio **maior**, mas é **mais homogênea**.

> **PEGADINHA** Comparar o desvio padrão sozinho quando as médias são diferentes. Use o CV.'''),
 (['Probabilidade'], r'''## Probabilidade — o mapa

| Situação | Conta |
|---|---|
| chance de A | favoráveis ÷ possíveis |
| **não** A | $1 - P(A)$ |
| A **ou** B | $P(A) + P(B) - P(A \cap B)$ |
| A **e** B, independentes | $P(A) \cdot P(B)$ |
| A **sabendo que** B | $\frac{P(A \cap B)}{P(B)}$ |
| **pelo menos um** | $1 - P(\text{nenhum})$ |

> **PEGADINHA** "Pelo menos um" quase sempre sai mais fácil pelo complementar: 1 − P(nenhum).

> **PEGADINHA** **Sem reposição**, o total diminui a cada retirada: os eventos deixam de ser independentes.'''),
 (['Probabilidade', 'Espaço amostral e eventos'], r'''## Espaço amostral e eventos

- **Espaço amostral**: todos os resultados possíveis. Um dado: {1, 2, 3, 4, 5, 6}.
- **Evento**: o pedaço que interessa. "Sair primo": {2, 3, 5}.
- Com resultados igualmente prováveis:
$$P(A) = \frac{\text{casos favoráveis}}{\text{casos possíveis}} = \frac{3}{6} = \frac{1}{2}$$
- Sempre $0 \le P \le 1$.

**União** (A ou B): $P(A \cup B) = P(A) + P(B) - P(A \cap B)$.
60% têm conta-corrente, 40% poupança, 25% os dois → pelo menos um: 60 + 40 − 25 = **75%**; nenhum: **25%**.

**Mutuamente exclusivos**: não acontecem juntos ($P(A \cap B) = 0$). Ex.: no mesmo lançamento, sair 2 e sair 5.

**Pelo menos um**: 3 lançamentos de moeda → P(nenhuma cara) = $\left(\frac{1}{2}\right)^3 = \frac{1}{8}$ → pelo menos uma cara = $\frac{7}{8}$.'''),
 (['Probabilidade', 'Probabilidade condicional'], r'''## Probabilidade condicional

$$P(A \mid B) = \frac{P(A \cap B)}{P(B)}$$

==O "sabendo que" vira o novo total.==

**Exemplo com tabela** (o mais cobrado):

| | Inadimplente | Em dia | Total |
|---|---|---|---|
| Com cartão | 20 | 60 | 80 |
| Sem cartão | 12 | 108 | 120 |
| **Total** | **32** | 168 | 200 |

Sorteado um **inadimplente**, a chance de ter cartão: o total agora são os 32 inadimplentes → $\frac{20}{32} =$ **62,5%**.

> **PEGADINHA** $\frac{20}{80} = 25\%$ responde **outra** pergunta: a chance de ser inadimplente **entre quem tem cartão**. Veja qual grupo vem depois do "sabendo que".'''),
 (['Probabilidade', 'Eventos independentes'], r'''## Eventos independentes

Um não muda a chance do outro:
$$P(A \cap B) = P(A) \cdot P(B) \quad\Longleftrightarrow\quad P(A \mid B) = P(A)$$

**Como testar:** P(A) = 0,4, P(B) = 0,5 e P(A ∩ B) = 0,2 → 0,4 × 0,5 = 0,2 → **independentes**. Daí:
- $P(A \cup B) = 0{,}4 + 0{,}5 - 0{,}2 = 0{,}7$;
- $P(A \mid B) = 0{,}2 \div 0{,}5 = 0{,}4$ (igual a P(A), como deve ser).

**Com e sem reposição** (urna com 5 azuis em 10):
- com reposição: duas azuis = $\frac{5}{10} \cdot \frac{5}{10} = \frac{1}{4}$;
- sem reposição: $\frac{5}{10} \cdot \frac{4}{9} = \frac{2}{9}$ (dependentes).

> **PEGADINHA** Mutuamente exclusivos **não** são independentes: se um acontece, o outro fica impossível (a chance mudou).'''),
 (['Distribuição normal'], r'''## Distribuição normal

Curva em **sino**, simétrica: **média = mediana = moda** no centro.

**Regra 68–95–99,7** (cai muito):
- entre μ − σ e μ + σ: cerca de **68%**;
- entre μ − 2σ e μ + 2σ: cerca de **95%**;
- entre μ − 3σ e μ + 3σ: cerca de **99,7%**.

**Escore z** (quantos desvios da média):
$$z = \frac{x - \mu}{\sigma}$$

**Exemplo:** atendimento com média 12 min e desvio 2 min.
- De 8 a 16 min = ±2σ → **95%**.
- Acima de 16 min: o que sobra (5%) se divide nas duas pontas → **2,5%**.

> **PEGADINHA** "Acima de" pega **uma** ponta só: divida o que sobra por 2.'''),
 (['Fundamentos', 'População e amostra'], r'''## População e amostra

- **População**: todos os elementos que interessam (todos os clientes do banco).
- **Amostra**: a parte observada, que precisa **representar** a população.
- **Censo**: pesquisar a população inteira.
- **Parâmetro** descreve a população (μ, σ); **estatística** descreve a amostra ($\bar{x}$, s).

Estatística **descritiva** resume os dados (tabelas, médias); **inferencial** tira conclusões sobre a população a partir da amostra.'''),
 (['Fundamentos', 'Técnicas de amostragem'], r'''## Técnicas de amostragem

**Probabilísticas** (todo elemento tem chance conhecida):
- **aleatória simples**: sorteio, todos com a mesma chance;
- **sistemática**: de k em k (k = N ÷ n), com o início sorteado;
- **estratificada**: divide em grupos **homogêneos** (faixa de renda) e sorteia **dentro de cada** grupo, em geral proporcional ao tamanho;
- **por conglomerados**: sorteia **grupos inteiros** (agências) e pesquisa todos de dentro.

**Não probabilísticas**: por conveniência, por julgamento (intencional), por cotas.

> **PEGADINHA** Estratificada × conglomerados: na estratificada **todos os grupos** entram (sorteia dentro deles); nos conglomerados, **alguns grupos** são sorteados e entram inteiros.'''),
 (['Fundamentos', 'Tabelas e gráficos'], r'''## Tabelas e gráficos: qual usar

- **Colunas ou barras**: comparar categorias (vendas por agência).
- **Setores (pizza)**: partes de um todo, somando 100%.
- **Linhas**: evolução no **tempo** (inflação mês a mês).
- **Histograma**: frequência de **classes de valores contínuos**, barras **encostadas**.
- **Boxplot**: mediana, quartis e valores fora da curva.

> **PEGADINHA** Histograma não é gráfico de barras: no histograma as classes são intervalos contínuos e as barras ficam juntas.'''),
 (['Fundamentos', 'Distribuição de frequências'], r'''## Distribuição de frequências

- **Frequência absoluta** (fᵢ): quantas vezes aparece.
- **Relativa**: $\frac{f_i}{n}$ (em %).
- **Acumulada**: soma das frequências até aquela linha (ajuda a achar a mediana).
- **Classes**: intervalos, como 20 ⊢ 30; amplitude da classe = 30 − 20 = 10; **ponto médio** = 25.

**Média de dados agrupados:** use o ponto médio de cada classe.
$$\bar{x} = \frac{\sum x_i\,f_i}{n}$$
Classes 0 ⊢ 10 (3 pessoas) e 10 ⊢ 20 (1 pessoa): $\frac{5 \cdot 3 + 15 \cdot 1}{4} = 7{,}5$.'''),
 (['Aplicações e indicadores'], r'''## Estatística no banco (como a FCC contextualiza)

- **Risco de um investimento** = desvio padrão dos retornos. Para comparar investimentos com retornos médios diferentes, use o **CV** (risco por unidade de retorno).
- **Renda e salários**: com poucos valores muito altos, a **mediana** representa melhor o cliente típico. Média maior que a mediana indica assimetria **à direita**.
- **Inadimplência** é uma probabilidade: inadimplentes ÷ total da carteira. Recortes ("entre os clientes com cartão") são **probabilidade condicional**.
- **Pesquisa de satisfação** com amostra: precisa ser representativa (amostragem probabilística, de preferência estratificada por perfil).

> **PEGADINHA** Fundo com maior desvio padrão nem sempre é o "mais arriscado" em termos relativos: compare os CVs.'''),
]

def Q(topico, enunciado, alts, gab, resolucao, conceito, habilidade='calcular'):
    assert gab in 'ABCDE' and len(alts) == 5
    return {'enunciado': enunciado, 'alternativas': dict(zip('ABCDE', alts)), 'gabarito': gab, 'resolucao': resolucao,
            'topico': topico, 'conceito': conceito, 'habilidade': habilidade}

SIM = [
 Q('Técnicas de amostragem', 'Um banco divide seus clientes em faixas de renda e sorteia, dentro de cada faixa, uma quantidade de clientes proporcional ao tamanho dela. Essa técnica é a amostragem',
   ['aleatória simples.', 'sistemática.', 'estratificada.', 'por conglomerados.', 'por conveniência.'], 'C',
   'Dividir em grupos homogêneos (faixas de renda) e sortear dentro de CADA grupo é amostragem estratificada (aqui, proporcional). Nos conglomerados, sorteiam-se grupos inteiros; na sistemática, pega-se de k em k.',
   'Estratificada: todos os grupos entram, com sorteio dentro deles. Conglomerados: alguns grupos são sorteados e entram inteiros.', 'reconhecer'),
 Q('Média', 'A média aritmética dos valores 4, 6, 8, 10 e 12 é',
   ['6.', '7.', '8.', '9.', '10.'], 'C',
   'Soma: 4 + 6 + 8 + 10 + 12 = 40. Quantidade: 5. Média = 40 ÷ 5 = 8.', 'Média = soma ÷ quantidade.'),
 Q('Mediana', 'A mediana dos valores 3, 9, 1, 7, 5 e 17 é',
   ['5.', '6.', '7.', '8.', '9.'], 'B',
   'Ordene: 1, 3, 5, 7, 9, 17. Com n = 6 (par), a mediana é a média dos dois do meio: (5 + 7) ÷ 2 = 6. A alternativa 7 é a MÉDIA (42 ÷ 6), não a mediana.',
   'Mediana: ordene; com n par, média dos dois do meio. Não confunda com a média.'),
 Q('Moda', 'Na série 2, 3, 3, 5, 7, 7, 8, a moda é',
   ['3, apenas.', '7, apenas.', '5, que é o valor central.', '3 e 7: a série é bimodal.', 'inexistente, pois há empate.'], 'D',
   '3 e 7 aparecem duas vezes cada; os demais, uma. Há duas modas: a série é bimodal. Empate não elimina a moda; 5 é a mediana.',
   'Moda é o valor mais frequente; com dois valores empatados no topo, a série é bimodal.', 'aplicar regra'),
 Q('Variância', 'Considerando os valores 10, 12 e 14 como uma população, a variância populacional é',
   ['2.', '8/3.', '4.', '8.', '12.'], 'B',
   'Média = 36 ÷ 3 = 12. Desvios: −2, 0, 2. Quadrados: 4, 0, 4 → soma 8. População divide por N = 3: 8/3 (≈ 2,67). Dividindo por n − 1 = 2 (amostra), daria 4.',
   'Variância populacional: soma dos quadrados dos desvios ÷ N; amostral ÷ (n − 1).'),
 Q('Coeficiente de variação', 'O fundo A tem retorno médio de 10% ao ano, com desvio padrão de 2 pontos percentuais; o fundo B, retorno médio de 20%, com desvio de 5 pontos. Pelo coeficiente de variação, é correto afirmar que',
   ['B tem menor risco relativo, pois rende mais.', 'A tem menor risco relativo: CV de 20% contra 25% de B.', 'os dois têm o mesmo risco relativo.', 'A tem maior risco, pois seu CV é 25%.', 'só o desvio padrão importa: A tem menor risco porque 2 < 5.'], 'B',
   'CV = desvio ÷ média. A: 2 ÷ 10 = 20%. B: 5 ÷ 20 = 25%. Menor CV = menor risco por unidade de retorno: A. A alternativa E chega ao fundo certo pelo motivo errado (desvio sozinho não compara médias diferentes).',
   'Para comparar risco com retornos médios diferentes, use o CV (desvio ÷ média).', 'interpretar'),
 Q('Desvio padrão', 'Um conjunto de dados tem média 50 e desvio padrão 4. Soma-se 10 a cada valor e, em seguida, multiplica-se cada resultado por 2. A nova média e o novo desvio padrão são, respectivamente,',
   ['60 e 4.', '60 e 8.', '110 e 8.', '120 e 8.', '120 e 28.'], 'D',
   'Média: (50 + 10) × 2 = 120. Desvio: somar 10 não muda (continua 4); multiplicar por 2 dobra: 8.',
   'Somar constante não muda o desvio padrão; multiplicar por k multiplica o desvio por |k|.', 'aplicar regra'),
 Q('Espaço amostral e eventos', 'Lançando-se um dado comum, a probabilidade de sair um número primo é',
   ['1/6.', '1/3.', '1/2.', '2/3.', '5/6.'], 'C',
   'Primos de 1 a 6: 2, 3 e 5 (o 1 não é primo). Favoráveis 3, possíveis 6: 3/6 = 1/2.',
   'P = favoráveis ÷ possíveis; o 1 não é primo.'),
 Q('Espaço amostral e eventos', 'Uma moeda honesta é lançada três vezes. A probabilidade de sair pelo menos uma cara é',
   ['1/8.', '3/8.', '1/2.', '3/4.', '7/8.'], 'E',
   'Pelo complementar: P(nenhuma cara) = (1/2)³ = 1/8. Pelo menos uma = 1 − 1/8 = 7/8.',
   '"Pelo menos um" = 1 − P(nenhum).'),
 Q('Probabilidade condicional', 'De 300 clientes, 120 investem, e 90 desses têm cartão de crédito. Dos 180 que não investem, 60 têm cartão. Sorteando-se um cliente que tem cartão, a probabilidade de ele investir é',
   ['30%.', '40%.', '50%.', '60%.', '75%.'], 'D',
   'A condição é "tem cartão": o novo total são os 90 + 60 = 150 com cartão. Desses, 90 investem: 90 ÷ 150 = 60%. Os 75% (90 ÷ 120) seriam a chance de ter cartão entre quem investe.',
   'Na condicional, o "sabendo que" vira o novo total.', 'interpretar'),
 Q('Eventos independentes', 'Sabe-se que P(A) = 0,4, P(B) = 0,5 e P(A ∩ B) = 0,2. É correto afirmar que A e B são',
   ['mutuamente exclusivos.', 'dependentes, pois P(A ∩ B) é diferente de zero.', 'independentes, e P(A ∪ B) = 0,9.', 'independentes, e P(A | B) = 0,5.', 'independentes, e P(A ∪ B) = 0,7.'], 'E',
   '0,4 × 0,5 = 0,2 = P(A ∩ B): independentes. União: 0,4 + 0,5 − 0,2 = 0,7. P(A | B) = 0,2 ÷ 0,5 = 0,4 (e não 0,5). Exclusivos teriam P(A ∩ B) = 0.',
   'Independentes: P(A ∩ B) = P(A)·P(B); a união sempre desconta a interseção.', 'interpretar'),
 Q('Distribuição normal', 'Os saldos médios de um grupo de contas seguem distribuição normal com média 100 e desvio padrão 15 (em R$ mil). O percentual aproximado de contas com saldo acima de R$ 130 mil é',
   ['2,5%.', '5%.', '16%.', '34%.', '47,5%.'], 'A',
   '130 = 100 + 2 × 15, ou seja, 2 desvios acima da média. Entre 70 e 130 ficam cerca de 95%; sobram 5%, divididos pelas duas pontas: 2,5% acima de 130.',
   'Normal: ±2σ ≈ 95%; "acima de" é uma ponta só (metade do que sobra).', 'aplicar regra'),
 Q('Aplicações e indicadores', 'Em uma pesquisa de renda dos clientes de uma agência, a média foi R$ 3.200 e a mediana, R$ 2.500. Isso indica que a distribuição',
   ['é simétrica.', 'é assimétrica à esquerda, com valores muito baixos puxando a média.', 'é assimétrica à direita: poucos valores altos puxam a média para cima.', 'tem moda maior que a média.', 'tem metade dos clientes ganhando mais de R$ 3.200.'], 'C',
   'Média > mediana: poucos valores altos puxam a média para cima (assimetria positiva, à direita). Metade ganha mais que a MEDIANA (R$ 2.500), não que a média.',
   'Média > mediana > moda: assimetria à direita (positiva).', 'interpretar'),
]

def num(t):
    t = t.rstrip('.').replace('R$ ', '')
    if '/' in t: a, b = t.split('/'); return float(a) / float(b)
    return float(t.replace('.', '').replace(',', '.').rstrip('%'))

# alternativas numéricas em ordem crescente (confere)
for q in SIM:
    v = list(q['alternativas'].values())
    try:
        ns = [num(x) for x in v]
        assert ns == sorted(ns), q['enunciado'][:40]
    except ValueError:
        pass
print('gabaritos', ''.join(q['gabarito'] for q in SIM))

ERRATA_EST = {'Somar ou multiplicar todos os dados por uma constante': ('Somar k: a média soma k, o **desvio padrão não muda**. Multiplicar por k: a média fica ×k, o desvio padrão ×|k| e a **variância ×k²**.',
  'Somar k: a média soma k, o **desvio padrão não muda**. Multiplicar por k: média e desvio padrão ficam ×k, a **variância ×k²**.')}
ERRATA_INFO = {'Níveis de permissão ao compartilhar no Google Drive': ('**Leitor** (só vê), **Comentador** (vê, comenta e sugere) e **Editor** (altera e, por padrão, pode compartilhar; o proprietário pode tirar isso em "Permitir que os editores mudem as permissões e compartilhem").',
  '**Leitor** (só vê), **comentarista** (vê e comenta) e **editor** (altera e pode compartilhar).')}

def errata(arq, mapa, fontes):
    p = json.load(open(R + arq))
    for c in p['cartoes']:
        if c['frente'] in mapa:
            novo, antigo = mapa[c['frente']]
            assert c['verso'] in (novo, antigo), c['verso']
            c['verso'] = novo; c['antes'] = [antigo]
    p['fontes'] = fontes
    open(R + arq, 'w').write(json.dumps(p, ensure_ascii=False, indent=1) + '\n')

errata('banestes-estatistica-cartoes.json', ERRATA_EST, ['Definições e propriedades conferidas com cálculo (desvio padrão de k·X = |k|·σ)'])
errata('banestes-informatica-cartoes.json', ERRATA_INFO, ['Ajuda do Google: PROCV (support.google.com/docs/answer/3093318) e compartilhamento no Drive (support.google.com/drive/answer/2494822), lidas em 20/11/2026'])

# a questão do Drive na missão 1 (para quem importar daqui para a frente)
p = json.load(open(R + 'banestes-missao1-informatica.json'))
for q in p['questoes']:
    if 'Comentarista' in q['enunciado']:
        q['enunciado'] = q['enunciado'].replace('"Comentarista"', '"Comentador"')
        q['resolucao'] = 'No Drive há três papéis: Leitor (só vê), Comentador (vê, comenta e sugere) e Editor (altera e, por padrão, pode compartilhar). Fonte: Ajuda do Google Drive.'
        q['conceito'] = 'Drive: Leitor vê, Comentador comenta e sugere, Editor altera.'
p['fontes'] = p.get('fontes', []) + ['Ajuda do Google Drive (support.google.com/drive/answer/2494822), lida em 20/11/2026']
open(R + 'banestes-missao1-informatica.json', 'w').write(json.dumps(p, ensure_ascii=False, indent=1) + '\n')

open(R + 'banestes-estatistica-anotacoes.json', 'w').write(json.dumps({'materia': 'Probabilidade e Estatística', 'notas': [{'lugar': l, 'texto': t} for l, t in NOTAS], 'fontes': ['Definições e fórmulas clássicas de estatística descritiva e probabilidade; todos os exemplos calculados e conferidos em Python (statistics, fractions)']}, ensure_ascii=False, indent=1) + '\n')
open(R + 'banestes-missao2-estatistica.json', 'w').write(json.dumps({'tema': 'Estatística do básico ao FCC', 'materia': 'Probabilidade e Estatística', 'banca': 'FCC', 'questoes': SIM, 'fontes': ['Todas as contas conferidas em Python (statistics, fractions); regra empírica 68–95–99,7']}, ensure_ascii=False, indent=1) + '\n')

MISSAO = {
 'de': '2026-11-21', 'ate': '2026-11-27',
 'frase': 'Estatística ficou em 1 de 10: é a lacuna que mais pesa hoje (0,83 ponto da nota). Primeiro entender (anotações), depois fixar (cartões) e só então medir de novo, do básico ao estilo FCC. Informática foi bem (7 de 10): falta revisar os cartões dos 3 enganos.',
 'tarefas': [
  {'id': 'ler-est', 'tipo': 'anotacoes', 'titulo': 'Ler: Estatística do zero', 'detalhe': '19 anotações com fórmula, exemplo resolvido e pegadinha FCC', 'pontos': 60, 'item': 'banestes-estatistica-anotacoes-v1'},
  {'id': 'media-mediana', 'tipo': 'explicar', 'titulo': 'Explique: média × mediana', 'detalhe': 'Você marcou a média numa questão que pedia a mediana', 'pontos': 30, 'topico': 'Medidas de tendência central', 'pergunta': 'Qual a diferença entre média e mediana? Em que situação a mediana representa melhor os dados? Explique com suas palavras, como se fosse para um cliente.'},
  {'id': 'cartoes-est', 'tipo': 'cartoes', 'titulo': 'Revisar os cartões de Estatística', 'detalhe': '17 cartões, nunca revisados · um deles corrigido', 'pontos': 100, 'item': 'banestes-estatistica-cartoes-v2'},
  {'id': 'sim-est', 'tipo': 'simulado', 'titulo': 'Estatística: do básico ao FCC', 'detalhe': 'Pronto, feito pelo Claude · 13 questões, das mais fáceis às de prova', 'pontos': 150, 'item': 'banestes-missao2-estatistica-v1', 'tema': 'Estatística do básico ao FCC'},
  {'id': 'cartoes-info', 'tipo': 'cartoes', 'titulo': 'Fechar os enganos de Informática', 'detalhe': 'PROCV e aprendizado supervisionado · cartão do Drive corrigido', 'pontos': 80, 'item': 'banestes-informatica-cartoes-v2'},
  {'id': 'cartoes-lgpd', 'tipo': 'cartoes', 'titulo': 'Revisar os cartões de LGPD', 'detalhe': 'Dado sensível: você marcou "renda", que não é', 'pontos': 60, 'item': 'banestes-lgpd-cartoes-v1'},
  {'id': 'sensivel', 'tipo': 'explicar', 'titulo': 'Explique: o que é dado sensível na LGPD', 'detalhe': 'Errou em 19 s achando que sabia', 'pontos': 20, 'topico': 'LGPD: dados sensíveis', 'pergunta': 'O que é dado pessoal sensível na LGPD? Por que a renda do cliente não é um deles? Explique com suas palavras.'},
  {'id': 'lacunas', 'tipo': 'cartoes', 'titulo': 'Fechar lacuna: Cheque e Garantias do crédito', 'detalhe': 'Da missão 1 · 7 cartões conferidos na lei', 'pontos': 80, 'item': 'banestes-missao1-lacunas-v1'},
  {'id': 'atrasados', 'tipo': 'atrasados', 'titulo': 'Zerar os cartões de hoje', 'detalhe': 'Os vencidos e os novos do dia', 'pontos': 80},
 ],
 'fontes': ['Dados de estudo do Matheus até 20/11 (Estatística 1/10, Informática 7/10; cartões de Estatística, Informática e LGPD sem revisão)']
}
open(R + 'banestes-missao2.json', 'w').write(json.dumps(MISSAO, ensure_ascii=False, indent=1) + '\n')

cx = json.load(open(R + 'caixa.json'))
novos = [
 {'id': 'banestes-estatistica-anotacoes-v1', 'tipo': 'anotacoes', 'titulo': 'Anotações: Estatística do zero', 'descricao': f'{len(NOTAS)} anotações para o mapa de Estatística: fórmula, exemplo resolvido e a pegadinha da FCC de cada ponto. Entram só onde a anotação está vazia; as suas ficam como estão.', 'arquivo': 'banestes-estatistica-anotacoes.json', 'data': '2026-11-21'},
 {'id': 'banestes-estatistica-cartoes-v2', 'tipo': 'cartoes', 'titulo': 'Flashcards: Estatística (correção)', 'descricao': 'Os mesmos 17 cartões, com o de "multiplicar por uma constante" corrigido (o desvio padrão fica ×|k|). Se você não editou o cartão, ele é corrigido; nada duplica.', 'arquivo': 'banestes-estatistica-cartoes.json', 'data': '2026-11-21'},
 {'id': 'banestes-informatica-cartoes-v2', 'tipo': 'cartoes', 'titulo': 'Flashcards: Informática (correção)', 'descricao': 'Os mesmos 15 cartões, com o do Google Drive corrigido: o papel se chama Comentador. Conferido na Ajuda do Google. Nada duplica.', 'arquivo': 'banestes-informatica-cartoes.json', 'data': '2026-11-21'},
 {'id': 'banestes-missao2-estatistica-v1', 'tipo': 'simulado', 'titulo': 'Simulado: Estatística do básico ao FCC', 'descricao': f'{len(SIM)} questões em ordem de dificuldade, com a resolução passo a passo: amostragem, média, mediana, moda, variância, CV, probabilidade, condicional, independência, normal e assimetria.', 'arquivo': 'banestes-missao2-estatistica.json', 'data': '2026-11-21'},
 {'id': 'banestes-missao2-v1', 'tipo': 'missao', 'titulo': 'Missão da semana: 21 a 27/11', 'descricao': 'Estatística do zero (ler, explicar, fixar e medir), os enganos de Informática e LGPD e as lacunas de Bancários. Aparece no Meu edital.', 'arquivo': 'banestes-missao2.json', 'data': '2026-11-21'},
]
for n in novos:
    if not any(i['id'] == n['id'] for i in cx['itens']): cx['itens'].append(n)
open(R + 'caixa.json', 'w').write(json.dumps(cx, ensure_ascii=False, indent=2) + '\n')
print('notas', len(NOTAS), '| questões', len(SIM), '| tarefas', len(MISSAO['tarefas']), '| pontos', sum(t['pontos'] for t in MISSAO['tarefas']))
