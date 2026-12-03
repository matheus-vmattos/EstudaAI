from caminhos import CONTEUDO
import json, math
from fractions import Fraction as F
R = CONTEUDO + ''

# ---------- contas conferidas ----------
assert F(3, 4) + F(1, 6) == F(11, 12)
assert F(2, 3) * F(9, 10) == F(3, 5)
assert F(3, 4) / F(3, 8) == 2
assert F(15, 100) * 240 == 36
assert F(92 - 80, 80) == F(15, 100)
assert F(110, 100) * F(90, 100) == F(99, 100)
assert (2 ** 3) ** 2 // 2 ** 4 == 4
assert math.isclose(math.sqrt(0.09), 0.3)
assert F(1, 10 ** 2) == F(1, 100)
assert F(3, 5) * 1500 == 900
assert F(90, 6) * 10 == 150
assert F(1 + 4 + 9, 3) == F(14, 3)
assert F(2, 5) * F(1, 4) == F(1, 10)  # "2/5 de 1/4"
assert F(120, 100) * F(120, 100) == F(144, 100)  # dois aumentos de 20% = 44%
assert F(3, 8) == F(375, 1000)
assert 12 * 6 == 8 * 9  # regra de três inversa: 8 operários, 9 dias -> 12 operários, 6 dias
assert F(1, 2) + F(1, 3) == F(5, 6) and F(1, 2) * F(1, 3) == F(1, 6)
assert 2 ** -3 == F(1, 8) and 5 ** 0 == 1
assert (F(1, 2)) ** 2 + F(1, 4) == F(1, 2)

NOTAS = [
 (['Números'], r'''## A base que sustenta Estatística, Financeira e Raciocínio Lógico

Quase todo erro de conta em prova vem de 4 coisas: **frações**, **porcentagem**, **potência e raiz** e **montar a conta a partir do enunciado**.

| Onde aparece | O que você usa |
|---|---|
| Probabilidade | multiplicar e somar **frações** |
| Variância e desvio padrão | **potência** (quadrado), divisão e **raiz** |
| Juros, descontos, reajustes | **porcentagem** como fator (×1,10; ×0,85) |
| Regra de três e proporção | **montar a conta** certa |

Estatística (5), Matemática Financeira (5) e Raciocínio Lógico (10) somam **20 questões**. Firmar esta base ajuda as três de uma vez.'''),
 (['Números', 'Frações'], r'''## Frações sem medo

**Somar ou subtrair:** igualar os denominadores (MMC).
$$\frac{3}{4} + \frac{1}{6} = \frac{9}{12} + \frac{2}{12} = \frac{11}{12}$$

**Multiplicar:** em cima com em cima, embaixo com embaixo (e simplificar).
$$\frac{2}{3} \cdot \frac{9}{10} = \frac{18}{30} = \frac{3}{5}$$

**Dividir:** mantém a primeira e multiplica pelo **inverso** da segunda.
$$\frac{3}{4} \div \frac{3}{8} = \frac{3}{4} \cdot \frac{8}{3} = 2$$

**"De" é vezes:** $\frac{2}{5}$ de $\frac{1}{4}$ $= \frac{2}{5} \cdot \frac{1}{4} = \frac{1}{10}$.

Na probabilidade, "um **e** depois o outro" também é vezes, mas a **segunda** chance já considera que a primeira aconteceu: sem reposição, duas azuis de uma urna com 5 azuis em 10 é $\frac{5}{10} \cdot \frac{4}{9}$ (não $\frac{5}{10} \cdot \frac{5}{10}$).

> **PEGADINHA** Somar frações somando em cima e embaixo: $\frac{1}{2} + \frac{1}{3}$ **não** é $\frac{2}{5}$. É $\frac{5}{6}$.

**Fração, decimal e porcentagem são a mesma coisa:** $\frac{3}{8} = 0{,}375 = 37{,}5\%$.'''),
 (['Números', 'Expressões numéricas'], r'''## Potência, raiz e a ordem das contas

**Ordem:** parênteses → potência e raiz → multiplicação e divisão → soma e subtração.

**Regras de potência** (mesma base):
- multiplicar soma os expoentes: $2^3 \cdot 2^2 = 2^5$;
- dividir subtrai: $2^6 \div 2^4 = 2^2 = 4$;
- potência de potência multiplica: $(2^3)^2 = 2^6$;
- expoente zero: $5^0 = 1$;
- expoente negativo inverte: $2^{-3} = \frac{1}{8}$; $10^{-2} = 0{,}01$.

**Raiz de decimal:** conte as casas.
$\sqrt{0{,}09} = 0{,}3$ (porque $0{,}3 \cdot 0{,}3 = 0{,}09$).

> **PEGADINHA** $\sqrt{0{,}09}$ não é 0,03: confira multiplicando de volta.

**Na variância** você usa tudo isso: elevar cada desvio ao quadrado, somar, **dividir** por n (ou n − 1) e, no desvio padrão, tirar a **raiz**.'''),
 (['Proporcionalidade', 'Porcentagem, acréscimos e descontos'], r'''## Porcentagem pelo fator (o atalho da FCC)

- $p\%$ de um valor: multiplique por $\frac{p}{100}$. 15% de 240 = 0,15 × 240 = **36**.
- **Aumento** de p%: multiplique por $1 + \frac{p}{100}$. +10% → ×1,10.
- **Desconto** de p%: multiplique por $1 - \frac{p}{100}$. −15% → ×0,85.
- **Quanto subiu?** $\frac{\text{novo} - \text{antigo}}{\text{antigo}}$: de 80 para 92 → $\frac{12}{80} = 15\%$.

**Sucessivos multiplicam (não somam):**
- +10% e depois −10% → $1{,}10 \cdot 0{,}90 = 0{,}99$ → **perdeu 1%**;
- dois aumentos de 20% → $1{,}2 \cdot 1{,}2 = 1{,}44$ → **+44%** (não 40%).

> **PEGADINHA** Aumento e desconto do mesmo percentual **não** voltam ao valor original.'''),
 (['Proporcionalidade', 'Regra de três'], r'''## Regra de três: monte antes de calcular

1. Coloque as grandezas em colunas, com a incógnita na mesma linha da situação nova.
2. Pergunte: **se uma aumenta, a outra aumenta?** Sim → direta. Não → inversa.
3. Direta: multiplica cruzado. Inversa: inverte uma das razões antes.

**Direta:** 6 atendentes atendem 90 clientes por hora; 10 atendentes atendem $90 \cdot \frac{10}{6} =$ **150**.

**Inversa:** 8 operários fazem em 9 dias; 12 operários fazem em $9 \cdot \frac{8}{12} =$ **6 dias** (mais gente, menos dias).

> **PEGADINHA** Fazer "direta" no automático em problema de tempo × trabalhadores: o resultado sai maior quando deveria sair menor. Confira se faz sentido.'''),
 (['Proporcionalidade', 'Divisão em partes proporcionais'], r'''## Dividir em partes proporcionais

Some as partes, ache o valor de **uma parte** e multiplique.

R$ 1.500 divididos na razão 2 : 3 entre A e B → 5 partes → cada parte vale 300 → A = **600**, B = **900**.

**Inversamente proporcional** a 2 e 3: divida na razão $\frac{1}{2} : \frac{1}{3}$ = 3 : 2 (quem tem o número menor recebe mais).'''),
 (['Proporcionalidade', 'Razão e proporção'], r'''## Razão e proporção

- **Razão** é uma divisão que compara: 12 aprovados em 48 → $\frac{12}{48} = \frac{1}{4}$ (1 em cada 4, 25%).
- **Proporção** é uma igualdade de razões: $\frac{a}{b} = \frac{c}{d} \Rightarrow a \cdot d = b \cdot c$.

Toda probabilidade, porcentagem e regra de três é uma razão. Ler "a cada", "para cada", "está para" como **divisão** resolve metade das questões.'''),
]

def Q(topico, enunciado, alts, gab, resolucao, conceito, habilidade='calcular'):
    assert gab in 'ABCDE' and len(alts) == 5
    return {'enunciado': enunciado, 'alternativas': dict(zip('ABCDE', alts)), 'gabarito': gab, 'resolucao': resolucao,
            'topico': topico, 'conceito': conceito, 'habilidade': habilidade}

SIM = [
 Q('Frações', 'O valor de 3/4 + 1/6 é', ['4/10.', '2/3.', '5/6.', '11/12.', '13/12.'], 'D',
   'MMC(4, 6) = 12: 3/4 = 9/12 e 1/6 = 2/12. Soma: 11/12. Somar em cima e embaixo (4/10) é o erro clássico.', 'Somar frações: igualar os denominadores pelo MMC.'),
 Q('Frações', 'O produto 2/3 × 9/10 é igual a', ['3/10.', '2/5.', '3/5.', '2/3.', '27/20.'], 'C',
   'Em cima com em cima, embaixo com embaixo: 18/30 = 3/5.', 'Multiplicar frações: numerador com numerador, denominador com denominador.'),
 Q('Frações', 'O quociente (3/4) ÷ (3/8) é igual a', ['9/32.', '1/2.', '1.', '3/2.', '2.'], 'E',
   'Mantém a primeira e multiplica pelo inverso da segunda: 3/4 × 8/3 = 24/12 = 2.', 'Dividir frações: multiplicar pelo inverso da segunda.'),
 Q('Porcentagem, acréscimos e descontos', '15% de 240 é igual a', ['36.', '40.', '48.', '54.', '60.'], 'A',
   '0,15 × 240 = 36 (ou 10% = 24 e 5% = 12; 24 + 12 = 36).', 'p% de um valor = valor × p/100.'),
 Q('Porcentagem, acréscimos e descontos', 'Uma tarifa passou de R$ 80,00 para R$ 92,00. O aumento percentual foi de',
   ['10%.', '12%.', '12,5%.', '13%.', '15%.'], 'E',
   'Aumento: 92 − 80 = 12. Sobre o valor ANTIGO: 12 ÷ 80 = 0,15 = 15%. Dividir pelo novo (12 ÷ 92) é o erro comum.', 'Variação percentual = (novo − antigo) ÷ antigo.'),
 Q('Porcentagem, acréscimos e descontos', 'Um produto teve aumento de 10% e, em seguida, desconto de 10%. Em relação ao preço inicial, o preço final é',
   ['1% menor.', '1% maior.', 'igual, pois os percentuais se anulam.', '10% menor.', '2% menor.'], 'A',
   'Fatores sucessivos se multiplicam: 1,10 × 0,90 = 0,99. O preço final é 99% do inicial: 1% menor.', 'Percentuais sucessivos: multiplique os fatores, não some os percentuais.', 'interpretar'),
 Q('Expressões numéricas', 'O valor de (2³)² ÷ 2⁴ é', ['2.', '4.', '8.', '16.', '32.'], 'B',
   '(2³)² = 2⁶ (potência de potência multiplica os expoentes). 2⁶ ÷ 2⁴ = 2² = 4 (divisão subtrai).', 'Mesma base: multiplicar soma expoentes, dividir subtrai, potência de potência multiplica.'),
 Q('Expressões numéricas', 'A raiz quadrada de 0,09 é', ['0,03.', '0,3.', '0,81.', '3.', '9.'], 'B',
   '0,3 × 0,3 = 0,09. Confira sempre multiplicando de volta: 0,03 × 0,03 = 0,0009.', 'Raiz de decimal: confira multiplicando o resultado por ele mesmo.'),
 Q('Expressões numéricas', 'O valor de (1/2)² + 1/4 é', ['1/16.', '1/8.', '1/4.', '1/2.', '1.'], 'D',
   '(1/2)² = 1/4. 1/4 + 1/4 = 2/4 = 1/2.', 'Potência de fração: eleva em cima e embaixo.'),
 Q('Divisão em partes proporcionais', 'Uma comissão de R$ 1.500,00 será dividida entre A e B na razão 2 : 3. B receberá',
   ['R$ 500,00.', 'R$ 600,00.', 'R$ 750,00.', 'R$ 900,00.', 'R$ 1.000,00.'], 'D',
   '2 + 3 = 5 partes; cada parte = 1.500 ÷ 5 = 300. B = 3 × 300 = 900 (A = 600).', 'Divisão proporcional: some as partes, ache o valor de uma e multiplique.'),
 Q('Regra de três', 'Oito operários fazem uma obra em 9 dias. Mantido o ritmo, 12 operários fariam a mesma obra em',
   ['4 dias.', '6 dias.', '9 dias.', '12 dias.', '13,5 dias.'], 'B',
   'Mais operários, menos dias: inversa. 8 × 9 = 12 × d → d = 72 ÷ 12 = 6. A conta direta daria 13,5 (absurdo: mais gente levando mais tempo).',
   'Regra de três inversa: se uma grandeza sobe e a outra desce, o produto se mantém.', 'interpretar'),
 Q('Média, moda e mediana', 'A média dos quadrados dos números 1, 2 e 3 é',
   ['2.', '3.', '4.', '13/3.', '14/3.'], 'E',
   'Quadrados: 1, 4 e 9. Soma: 14. Média: 14 ÷ 3 = 14/3 (≈ 4,67). É o mesmo passo da variância: elevar ao quadrado, somar e dividir.',
   'Variância usa exatamente isto: quadrados, soma e divisão pela quantidade.'),
]

def num(t):
    t = t.rstrip('.').replace('R$ ', '').replace(' dias', '')
    if '/' in t: a, b = t.split('/'); return float(a) / float(b)
    return float(t.replace('.', '').replace(',', '.').rstrip('%'))
for q in SIM:
    v = list(q['alternativas'].values())
    try:
        ns = [num(x) for x in v]
        assert ns == sorted(ns), (q['enunciado'][:40], ns)
    except ValueError:
        pass
print('gabaritos', ''.join(q['gabarito'] for q in SIM))

def L(lugar, frente, verso):
    return {'lugar': lugar, 'frente': frente, 'verso': verso}
CARTOES = [
 L(['Números', 'Frações'], 'Soma de frações: $\\frac{1}{2} + \\frac{1}{3}$', '$\\frac{3}{6} + \\frac{2}{6} = \\frac{5}{6}$. Iguala os denominadores (MMC); **nunca** some em cima e embaixo.'),
 L(['Números', 'Frações'], 'Multiplicação de frações', 'Em cima com em cima, embaixo com embaixo: $\\frac{2}{3} \\cdot \\frac{9}{10} = \\frac{18}{30} = \\frac{3}{5}$. "De" é vezes. Na probabilidade, "e" também é vezes, com a segunda chance já contando a primeira (sem reposição: $\\frac{5}{10} \\cdot \\frac{4}{9}$).'),
 L(['Números', 'Frações'], 'Fração, decimal e porcentagem de 3/8', '$\\frac{3}{8} = 0{,}375 = 37{,}5\\%$ (divida 3 por 8).'),
 L(['Números', 'Expressões numéricas'], 'Potências de mesma base: multiplicar, dividir e potência de potência', 'Multiplicar **soma** os expoentes; dividir **subtrai**; potência de potência **multiplica**: $(2^3)^2 \\div 2^4 = 2^6 \\div 2^4 = 4$.'),
 L(['Números', 'Expressões numéricas'], 'Expoente zero e expoente negativo', '$a^0 = 1$ (a ≠ 0). Negativo inverte: $2^{-3} = \\frac{1}{8}$; $10^{-2} = 0{,}01$.'),
 L(['Números', 'Expressões numéricas'], 'Raiz quadrada de 0,09', '**0,3**, porque $0{,}3 \\cdot 0{,}3 = 0{,}09$. Confira sempre multiplicando de volta.'),
 L(['Proporcionalidade', 'Porcentagem, acréscimos e descontos'], 'Variação percentual: de 80 para 92', '$\\frac{92 - 80}{80} = \\frac{12}{80} = 15\\%$. Divide pelo valor **antigo**.'),
 L(['Proporcionalidade', 'Porcentagem, acréscimos e descontos'], 'Aumento de 10% e depois desconto de 10%', '$1{,}10 \\cdot 0{,}90 = 0{,}99$: o preço final é **1% menor**. Percentuais sucessivos se **multiplicam**.'),
 L(['Proporcionalidade', 'Porcentagem, acréscimos e descontos'], 'Dois aumentos seguidos de 20%', '$1{,}2 \\cdot 1{,}2 = 1{,}44$: aumento total de **44%** (não 40%).'),
 L(['Proporcionalidade', 'Regra de três'], 'Regra de três inversa: 8 operários em 9 dias; 12 operários em quantos?', 'Mais gente, menos dias → inversa: o produto se mantém. $8 \\cdot 9 = 12 \\cdot d \\Rightarrow d = 6$.'),
]

# ---------- grava ----------
FONTE_CONTAS = ['Todas as contas conferidas em Python (fractions, math); regras de potência, frações e porcentagem são aritmética elementar verificada por cálculo']
open(R + 'banestes-matematica-base-anotacoes.json', 'w').write(json.dumps({'materia': 'Matemática e Raciocínio Lógico', 'notas': [{'lugar': l, 'texto': t} for l, t in NOTAS], 'fontes': FONTE_CONTAS}, ensure_ascii=False, indent=1) + '\n')
open(R + 'banestes-missao3-base.json', 'w').write(json.dumps({'tema': 'Base de matemática: diagnóstico', 'materia': 'Matemática e Raciocínio Lógico', 'banca': 'FCC', 'questoes': SIM, 'fontes': FONTE_CONTAS}, ensure_ascii=False, indent=1) + '\n')
open(R + 'banestes-matematica-base-cartoes.json', 'w').write(json.dumps({'materia': 'Matemática e Raciocínio Lógico', 'cartoes': CARTOES, 'fontes': FONTE_CONTAS}, ensure_ascii=False, indent=1) + '\n')

MISSAO = {
 'de': '2026-11-21', 'ate': '2026-11-28',
 'frase': 'A lacuna não é de Estatística: é da base (frações, porcentagem, potência e raiz). Primeiro um diagnóstico de 12 questões para achar onde trava, depois a base em anotações e cartões. Ela sustenta 20 questões da prova (Estatística, Financeira e Raciocínio Lógico).',
 'tarefas': [
  {'id': 'diag', 'tipo': 'simulado', 'titulo': 'Diagnóstico: base de matemática', 'detalhe': 'Pronto, feito pelo Claude · 12 questões, sem pressa: é para achar onde trava', 'pontos': 120, 'item': 'banestes-missao3-base-v1', 'tema': 'Base de matemática: diagnóstico'},
  {'id': 'ler-base', 'tipo': 'anotacoes', 'titulo': 'Ler: a base de matemática', 'detalhe': '7 anotações: frações, potência e raiz, porcentagem, regra de três, proporção', 'pontos': 60, 'item': 'banestes-matematica-base-anotacoes-v1'},
  {'id': 'cartoes-base', 'tipo': 'cartoes', 'titulo': 'Fixar: cartões da base', 'detalhe': '10 cartões novos, só de matemática básica', 'pontos': 80, 'item': 'banestes-matematica-base-cartoes-v1'},
  {'id': 'cartoes-rl', 'tipo': 'cartoes', 'titulo': 'Revisar os cartões de Raciocínio Lógico', 'detalhe': '15 cartões, nunca revisados · um corrigido (porcentagem)', 'pontos': 60, 'item': 'banestes-rl-cartoes-v2'},
  {'id': 'explicar-pct', 'tipo': 'explicar', 'titulo': 'Explique: +10% e depois −10%', 'detalhe': 'A pegadinha de porcentagem que a FCC mais usa', 'pontos': 20, 'topico': 'Porcentagem, acréscimos e descontos', 'pergunta': 'Por que um aumento de 10% seguido de um desconto de 10% não volta ao preço original? Explique com suas palavras, como se fosse para um cliente.'},
  {'id': 'cartoes-est', 'tipo': 'cartoes', 'titulo': 'Revisar os cartões de Estatística', 'detalhe': 'Ainda nenhum revisado · agora a tarefa abre só os de Estatística', 'pontos': 60, 'item': 'banestes-estatistica-cartoes-v2'},
  {'id': 'atrasados', 'tipo': 'atrasados', 'titulo': 'Zerar os cartões de hoje', 'detalhe': 'Uma matéria por vez', 'pontos': 60},
 ],
 'fontes': ['Dados de estudo do Matheus até 20/11 (Estatística 4/13 e 6/13; erros de conta em variância e probabilidade) e simulado Caixa 2024 (Matemática Financeira 1/4, Estatística 2/5)']
}
open(R + 'banestes-missao3.json', 'w').write(json.dumps(MISSAO, ensure_ascii=False, indent=1) + '\n')

cx = json.load(open(R + 'caixa.json'))
novos = [
 {'id': 'banestes-matematica-base-anotacoes-v1', 'tipo': 'anotacoes', 'titulo': 'Anotações: a base de matemática', 'descricao': f'{len(NOTAS)} anotações de frações, potência e raiz, porcentagem, regra de três e proporção: a base que sustenta Estatística, Matemática Financeira e Raciocínio Lógico. Só entram onde a anotação está vazia.', 'arquivo': 'banestes-matematica-base-anotacoes.json', 'data': '2026-11-21', 'versaoMinima': '0.1.19'},
 {'id': 'banestes-matematica-base-cartoes-v1', 'tipo': 'cartoes', 'titulo': 'Flashcards: a base de matemática', 'descricao': f'{len(CARTOES)} cartões de frações, potências, raiz de decimal, porcentagem sucessiva e regra de três inversa.', 'arquivo': 'banestes-matematica-base-cartoes.json', 'data': '2026-11-21'},
 {'id': 'banestes-missao3-base-v1', 'tipo': 'simulado', 'titulo': 'Simulado: diagnóstico da base de matemática', 'descricao': f'{len(SIM)} questões curtas para achar onde trava: frações, porcentagem, potência e raiz, proporção e regra de três. Com a resolução de cada uma.', 'arquivo': 'banestes-missao3-base.json', 'data': '2026-11-21'},
 {'id': 'banestes-missao3-v1', 'tipo': 'missao', 'titulo': 'Missão da semana: 21 a 28/11', 'descricao': 'A base de matemática que sustenta 20 questões da prova: diagnóstico, anotações, cartões e Raciocínio Lógico. Aparece no Meu edital.', 'arquivo': 'banestes-missao3.json', 'data': '2026-11-21', 'versaoMinima': '0.1.19'},
]
for n in novos:
    if not any(i['id'] == n['id'] for i in cx['itens']): cx['itens'].append(n)
open(R + 'caixa.json', 'w').write(json.dumps(cx, ensure_ascii=False, indent=2) + '\n')
print('notas', len(NOTAS), '| questões', len(SIM), '| cartões', len(CARTOES), '| pontos', sum(t['pontos'] for t in MISSAO['tarefas']))
