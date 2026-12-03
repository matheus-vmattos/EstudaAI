import json, sys
from fractions import Fraction as F
N = []
def nota(lugar, texto): N.append({'lugar': lugar, 'texto': texto.strip()})
r2 = lambda x: round(float(x) + 1e-12, 2)

# ---- Fundamentos
assert F(1200) * F(2, 5) == 480 and F(1200) * F(3, 5) == 720
nota(['Fundamentos', 'Razão e proporção'], r'''
## Razão, proporção e divisão proporcional

**Razão** é um quociente: $\frac{a}{b}$. **Proporção** é a igualdade de duas razões: $\frac{a}{b} = \frac{c}{d}$.
**Propriedade fundamental:** o produto dos meios é igual ao dos extremos, $a \cdot d = b \cdot c$.

**Divisão proporcional:** some as partes e divida o total.
Exemplo: dividir R$ 1.200,00 entre duas pessoas na razão 2 : 3. São 5 partes de 240: uma recebe **R$ 480,00** e a outra **R$ 720,00**.

> **PEGADINHA** "Inversamente proporcional" a 2 e 3 é diretamente proporcional a $\frac{1}{2}$ e $\frac{1}{3}$: quem tem o número MENOR recebe MAIS.
''')

assert F(80) * F(125, 100) == 100 and F(100) * F(80, 100) == 80
nota(['Fundamentos', 'Porcentagem'], r'''
## Porcentagem é multiplicar pelo fator

- Aumento de $p\%$: multiplique por $(1 + \frac{p}{100})$. Desconto de $p\%$: por $(1 - \frac{p}{100})$.
- **"x% de quê?"** A base é sempre o valor ANTES da mudança.

Exemplo: um produto de R$ 80,00 subiu 25% e foi para R$ 100,00. Para voltar a R$ 80,00, o desconto é **20%**, não 25%, porque agora a base é 100.

> **PEGADINHA** Subir 25% e depois descer 25% não volta ao preço inicial: $1{,}25 \times 0{,}75 = 0{,}9375$, ou seja, cai 6,25%.
''')

assert F(6 * 162, 3) == 324
nota(['Fundamentos', 'Regra de três'], r'''
## Direta ou inversa: o que fica fixo decide

1. Monte a tabela com as grandezas lado a lado.
2. Pergunte: se uma **aumenta**, a outra aumenta (**direta**) ou diminui (**inversa**)?
3. Direta: multiplique em cruz. Inversa: inverta uma das razões antes (ou multiplique na mesma linha).

Exemplo (inversa): 6 máquinas embalam um lote em 162 min. Com 3 máquinas, o mesmo lote leva $\frac{6 \times 162}{3} = 324$ min.

**Composta:** compare cada grandeza com a que se procura, uma de cada vez, mantendo as outras fixas.

> **PEGADINHA** "O mesmo lote" ou "a mesma obra" indica inversa entre trabalhadores e tempo. "Por hora" ou "por dia" costuma indicar direta.
''')

assert F(12, 10) * F(8, 10) == F(96, 100)
assert (F(150) - F(120)) / F(120) == F(1, 4)
nota(['Fundamentos', 'Variação percentual'], r'''
## Variação percentual

$$\text{variação} = \frac{\text{valor final} - \text{valor inicial}}{\text{valor inicial}}$$

Exemplo: de R$ 120 para R$ 150, a variação é $\frac{30}{120} = 25\%$.

**Variações sucessivas multiplicam os fatores, não somam:** +20% e depois −20% dá $1{,}2 \times 0{,}8 = 0{,}96$, ou seja, **−4%**.

> **PEGADINHA** Ponto percentual não é porcentagem: uma taxa que sobe de 10% para 12% subiu **2 pontos percentuais**, que são **20%** de aumento.
''')

# ---- Juros comercial e exato
assert F(10000) * F(36, 100) * 73 / 360 == 730 and F(10000) * F(36, 100) * 73 / 365 == 720
nota(['Juros simples', 'Juros comercial e exato'], r'''
## Comercial (ano de 360 dias) × exato (ano civil)

- **Juro comercial (ordinário):** mês de 30 dias e **ano de 360 dias**.
- **Juro exato:** dias do calendário e **ano de 365 dias** (366 no bissexto).

$$J = C \cdot i \cdot \frac{\text{dias}}{360} \quad \text{ou} \quad J = C \cdot i \cdot \frac{\text{dias}}{365}$$

Exemplo: R$ 10.000,00 a 36% ao ano por 73 dias.
- Comercial: $10.000 \times 0{,}36 \times \frac{73}{360} = 730$.
- Exato: $10.000 \times 0{,}36 \times \frac{73}{365} = 720$.

> **PEGADINHA** Para o mesmo prazo em dias, o juro comercial é MAIOR que o exato, porque divide por um ano menor.
''')

# ---- Desconto composto
N0, i, n = F(10000), F(1, 10), 2
A_rac = N0 / (1 + i) ** n; A_com = N0 * (1 - i) ** n
assert r2(A_rac) == 8264.46 and A_com == 8100
nota(['Descontos', 'Desconto composto'], rf'''
## Desconto composto: racional × comercial

- **Racional composto (por dentro):** é o mais cobrado. Trazer o nominal para hoje com juros compostos: $A = \frac{{N}}{{(1+i)^n}}$.
- **Comercial composto (por fora):** $A = N \cdot (1-i)^n$.
- Em ambos, o desconto é $D = N - A$.

Exemplo: título de R$ 10.000,00, 2 meses antes do vencimento, a 10% ao mês.
- Racional: $A = \frac{{10.000}}{{1{{,}}1^2}} \approx 8.264{{,}}46$; desconto de **R$ 1.735,54**.
- Comercial: $A = 10.000 \times 0{{,}}9^2 = 8.100$; desconto de **R$ 1.900,00**.

> **PEGADINHA** Como no simples, o comercial desconta MAIS. Se a questão diz só "desconto composto", em geral é o racional.
''')

# ---- Séries
pmt, i, n = F(1000), F(2, 100), 3
pv_post = sum(pmt / (1 + i) ** k for k in range(1, n + 1))
pv_ant = pv_post * (1 + i)
fv_post = sum(pmt * (1 + i) ** (n - k) for k in range(1, n + 1))
assert r2(pv_post) == 2883.88 and r2(pv_ant) == 2941.56 and r2(fv_post) == 3060.40
nota(['Séries de pagamentos', 'Valor presente e futuro'], rf'''
## Série uniforme (n parcelas iguais)

**Valor presente** (parcelas no fim de cada período):
$$PV = PMT \cdot \frac{{1 - (1+i)^{{-n}}}}{{i}}$$

**Valor futuro** (na data da última parcela):
$$FV = PMT \cdot \frac{{(1+i)^n - 1}}{{i}}$$

Exemplo: 3 parcelas de R$ 1.000,00 a 2% ao mês.
- Hoje valem $\frac{{1.000}}{{1{{,}}02}} + \frac{{1.000}}{{1{{,}}02^2}} + \frac{{1.000}}{{1{{,}}02^3}} \approx$ **R$ 2.883,88**.
- Na data da 3ª parcela: $1.000 \times 1{{,}}02^2 + 1.000 \times 1{{,}}02 + 1.000 =$ **R$ 3.060,40**.

> Se esquecer a fórmula, some parcela por parcela, levando cada uma para a mesma data. É o mesmo raciocínio da equivalência de capitais.
''')

nota(['Séries de pagamentos', 'Antecipada e postecipada'], rf'''
## Com entrada ou sem entrada

- **Postecipada:** a 1ª parcela vem **1 período depois** (ex.: "em 3 vezes, a primeira em 30 dias").
- **Antecipada:** a 1ª parcela é **na hora** (ex.: "1 + 2", "com entrada").

A antecipada vale a postecipada multiplicada por $(1+i)$, porque cada parcela chega um período antes.

Exemplo: 3 parcelas de R$ 1.000,00 a 2% ao mês.
- Postecipada: **R$ 2.883,88** hoje.
- Antecipada: $2.883{{,}}88 \times 1{{,}}02 \approx$ **R$ 2.941,56** hoje, porque a 1ª parcela não é descontada.

> **PEGADINHA** "1 + 2" são 3 parcelas, sendo a primeira à vista: antecipada.
''')

assert F(500) / F(1, 100) == 50000
nota(['Séries de pagamentos', 'Perpetuidade'], r'''
## Perpetuidade: parcelas para sempre

$$PV = \frac{PMT}{i}$$

Exemplo: um aluguel de R$ 500,00 por mês, para sempre, com o dinheiro rendendo 1% ao mês, vale hoje $\frac{500}{0{,}01} =$ **R$ 50.000,00**.

Leitura ao contrário: quem tem R$ 50.000,00 a 1% ao mês retira R$ 500,00 por mês sem nunca tocar no principal.
''')

# ---- SAM
P, i = F(10000), F(1, 10)
pmt_price = P * i / (1 - (1 + i) ** -2)
sac1 = P / 2 + P * i
sam1 = (sac1 + pmt_price) / 2
assert r2(pmt_price) == 5761.90 and sac1 == 6000 and r2(sam1) == 5880.95
nota(['Amortização', 'SAM'], rf'''
## SAM: o meio-termo entre SAC e Price

No **Sistema de Amortização Misto**, cada prestação é a **média aritmética** das prestações do SAC e da Price no mesmo período:
$$P_{{SAM}} = \frac{{P_{{SAC}} + P_{{Price}}}}{{2}}$$

Exemplo: R$ 10.000,00 em 2 meses a 10% ao mês.
- 1ª do SAC: $5.000 + 1.000 = 6.000$.
- Price: $\frac{{10.000 \times 0{{,}}1}}{{1 - 1{{,}}1^{{-2}}}} \approx 5.761{{,}}90$.
- 1ª do SAM: $\frac{{6.000 + 5.761{{,}}90}}{{2}} \approx$ **R$ 5.880,95**.

> Os juros e as amortizações do SAM também são a média dos dois sistemas.
''')

# ---- VPL, TIR, Payback
vpl = -1000 + F(600) / F(11, 10) + F(600) / F(11, 10) ** 2
assert r2(vpl) == 41.32
def npv(r): return -1000 + 600 / (1 + r) + 600 / (1 + r) ** 2
lo, hi = 0.0, 1.0
for _ in range(100):
    mid = (lo + hi) / 2
    (lo, hi) = (mid, hi) if npv(mid) > 0 else (lo, mid)
tir = (lo + hi) / 2
assert abs(tir - 0.1307) < 0.0005
nota(['Análise de investimentos', 'VPL'], rf'''
## VPL: traga tudo para hoje e subtraia o investimento

$$VPL = -I_0 + \sum_{{t=1}}^{{n}} \frac{{FC_t}}{{(1+i)^t}}$$

- **VPL > 0:** o projeto rende mais que a taxa mínima de atratividade (TMA): **aceita**.
- **VPL < 0:** rende menos: **rejeita**.

Exemplo: investir R$ 1.000,00 para receber R$ 600,00 em 1 ano e R$ 600,00 em 2 anos, com TMA de 10% ao ano:
$$VPL = -1.000 + \frac{{600}}{{1{{,}}1}} + \frac{{600}}{{1{{,}}21}} \approx 41{{,}}32$$
Positivo: vale a pena.

> **PEGADINHA** Somar 600 + 600 = 1.200 e dizer "lucro de 200" ignora o tempo. O ganho real, em valor de hoje, é R$ 41,32.
''')

nota(['Análise de investimentos', 'TIR'], rf'''
## TIR: a taxa que zera o VPL

A **taxa interna de retorno** é a taxa $i$ que faz $VPL = 0$.
- **TIR > TMA:** aceita (equivale a VPL > 0).
- **TIR < TMA:** rejeita.

Exemplo (o mesmo do VPL): investir 1.000 para receber 600 e 600. A taxa que zera o VPL é **≈ 13,07% ao ano**, maior que a TMA de 10%: aceita.

Na prova a TIR costuma vir pronta ou ser testada por substituição: coloque cada alternativa na fórmula do VPL e veja qual dá zero.

> **PEGADINHA** VPL positivo e TIR acima da TMA dizem a mesma coisa para um projeto só.
''')

nota(['Análise de investimentos', 'Payback'], r'''
## Payback: em quanto tempo o dinheiro volta

**Simples:** soma os fluxos, sem descontar, até cobrir o investimento.
Exemplo: investir 1.000 e receber 600 por ano. Depois do 1º ano faltam 400; no 2º ano entram 600. Payback $= 1 + \frac{400}{600} \approx$ **1,67 ano** (1 ano e 8 meses).

**Descontado:** faz o mesmo com os fluxos trazidos a valor presente pela TMA, então é sempre **maior ou igual** ao simples.

> **PEGADINHA** O payback não olha o que acontece DEPOIS que o dinheiro volta. Por isso pode escolher um projeto pior que o indicado pelo VPL.
''')


# ---- Investimentos (IR regressivo)
bruto = F(1000); ir = bruto * F(175, 1000)
assert ir == 175 and bruto - ir == 825
nota(['Aplicações bancárias', 'Investimentos'], r"""
## Rendimento bruto × líquido: o IR da renda fixa

**Tabela regressiva (Lei 11.033/2004, art. 1º),** pelo prazo da aplicação:
| Prazo | IR sobre o rendimento |
|---|---|
| até 180 dias | **22,5%** |
| de 181 a 360 dias | **20%** |
| de 361 a 720 dias | **17,5%** |
| acima de 720 dias | **15%** |

O imposto incide **só sobre o rendimento**, não sobre o valor aplicado.

Exemplo: CDB de R$ 10.000,00 resgatado em 400 dias com rendimento bruto de R$ 1.000,00. IR de 17,5%: R$ 175,00. Rendimento líquido: **R$ 825,00**.

**Isentos para pessoa física (art. 3º):** **LCI** (inciso II) e **LCA** (inciso IV), entre outros títulos imobiliários e do agronegócio.

> **PEGADINHA** Para comparar um CDB com uma LCI, compare o rendimento LÍQUIDO: 10% bruto em CDB por 400 dias vira 8,25% líquido.
""")

pacote = {
  'materia': 'Matemática Financeira',
  'notas': N,
  'fontes': ['Contas de todos os exemplos conferidas em Python (frações exatas; TIR por bisseção)',
             'Lei 11.033/2004, arts. 1º e 3º — planalto.gov.br (tabela regressiva do IR e isenção de LCI e LCA)',
             'Notas sem fato de lei: são conceitos e fórmulas da matemática financeira'],
}
json.dump(pacote, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
print(len(N), 'notas; TIR', round(tir * 100, 2))
