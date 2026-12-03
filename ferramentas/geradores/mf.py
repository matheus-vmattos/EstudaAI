from caminhos import CONTEUDO
import json

def L(lugar, frente, verso):
    return {'lugar': lugar, 'frente': frente, 'verso': verso}

JS = ['Juros simples', 'Juros e montante']
JC = ['Juros compostos', 'Montante']
c = [
    L(['Fundamentos', 'Porcentagem'], 'Aumentos sucessivos de 10% e 20% equivalem a quanto?', r'$1{,}10 \cdot 1{,}20 = 1{,}32$ → aumento de **32%** (não 30%): multiplique os fatores.'),
    L(['Fundamentos', 'Porcentagem'], 'Aumento de 25% seguido de desconto de 20%: o que acontece com o preço?', r'$1{,}25 \cdot 0{,}80 = 1$ → volta ao valor inicial.'),
    L(JS, 'Juros simples: fórmula dos juros', r'$$J = C \cdot i \cdot n$$ C = capital · i = taxa em decimal · n = tempo **na mesma unidade da taxa**.'),
    L(JS, 'Juros simples: montante', r'$$M = C\,(1 + i \cdot n)$$'),
    L(JS, 'Juros simples: como cresce o montante?', 'Em linha reta (progressão aritmética): os juros de todo período são iguais, sempre sobre o capital inicial.'),
    L(['Juros simples', 'Taxas proporcionais'], 'Juros simples: 12% a.a. equivale a quanto ao mês?', r'**1% a.m.** No regime simples, a taxa é proporcional: $i_m = \dfrac{i_a}{12}$.'),
    L(['Juros simples', 'Juros comercial e exato'], 'Juros comercial x juros exato', 'Comercial (ordinário): ano de **360** dias, mês de 30. Exato: ano civil, **365** dias (366 no bissexto).'),
    L(JC, 'Juros compostos: montante', r'$$M = C\,(1+i)^n$$ Juros: $J = M - C$.'),
    L(JC, 'Juros compostos: como cresce o montante?', r'Em progressão geométrica de razão $(1+i)$: juros sobre juros.'),
    L(JC, 'Em quanto tempo o capital dobra a juros compostos?', r'$(1+i)^n = 2 \Rightarrow n = \dfrac{\ln 2}{\ln(1+i)}$. Regra prática: $n \approx \dfrac{70}{\text{taxa em \%}}$.'),
    L(['Juros compostos', 'Simples x compostos'], 'Simples x compostos: qual rende mais?', r'$n < 1$ período: **simples** rende mais · $n = 1$: iguais · $n > 1$: **compostos** rendem mais.'),
    L(['Taxas', 'Taxas equivalentes'], 'Juros compostos: taxa mensal → anual equivalente', r'$$(1+i_a) = (1+i_m)^{12}$$ Ex.: 1% a.m. → $1{,}01^{12} - 1 \approx 12{,}68\%$ a.a.'),
    L(['Taxas', 'Nominal e efetiva'], 'Taxa nominal x taxa efetiva', r'Nominal: o período da taxa é diferente do da capitalização (ex.: 12% a.a. capitalizados mês a mês). Para a efetiva: divida pelo número de períodos e capitalize — $1{,}01^{12} - 1 \approx 12{,}68\%$ a.a.'),
    L(['Taxas', 'Taxa real e inflação'], 'Taxa real (equação de Fisher)', r'$$(1 + i_{ap}) = (1 + i_r)\,(1 + i_{inf})$$ Ex.: rendeu 10% com inflação de 5% → $i_r = \dfrac{1{,}10}{1{,}05} - 1 \approx 4{,}76\%$.'),
    L(['Taxas', 'Taxa real e inflação'], 'Rendeu 10% com inflação de 5%. A taxa real é 5%?', r'**Não.** Subtrair é o erro clássico; divida os fatores: $\dfrac{1{,}10}{1{,}05} - 1 \approx 4{,}76\%$.'),
    L(['Descontos', 'Desconto simples'], 'Desconto comercial simples (por fora)', r'$$D_c = N \cdot d \cdot n \qquad A = N\,(1 - d \cdot n)$$ Incide sobre o valor **nominal** (N).'),
    L(['Descontos', 'Desconto simples'], 'Desconto racional simples (por dentro)', r'$$A = \dfrac{N}{1 + i \cdot n} \qquad D_r = \dfrac{N \cdot i \cdot n}{1 + i \cdot n}$$ Incide sobre o valor **atual** (A).'),
    L(['Descontos', 'Desconto simples'], 'Desconto comercial x racional simples: qual é maior?', r'O **comercial** (por fora), sempre: $D_c = D_r\,(1 + i \cdot n)$.'),
    L(['Descontos', 'Desconto simples'], 'Taxa efetiva de um desconto comercial simples', r'$$i_{ef} = \dfrac{d}{1 - d \cdot n}$$ Sempre maior que a taxa de desconto $d$.'),
    L(['Descontos', 'Desconto composto'], 'Desconto racional composto', r'$$A = \dfrac{N}{(1+i)^n} \qquad D = N - A$$'),
    L(['Descontos', 'Desconto composto'], 'Desconto comercial composto', r'$$A = N\,(1 - d)^n \qquad D = N - A$$'),
    L(['Séries de pagamentos', 'Valor presente e futuro'], 'Valor presente de uma série uniforme (postecipada)', r'$$PV = PMT \cdot \dfrac{1 - (1+i)^{-n}}{i}$$ 1ª parcela um período depois.'),
    L(['Séries de pagamentos', 'Valor presente e futuro'], 'Valor futuro de uma série uniforme', r'$$FV = PMT \cdot \dfrac{(1+i)^n - 1}{i}$$'),
    L(['Séries de pagamentos', 'Antecipada e postecipada'], 'Série antecipada (1ª parcela no ato): como calcular?', r'A postecipada vezes $(1+i)$: $PV_{ant} = PV_{post} \cdot (1+i)$.'),
    L(['Séries de pagamentos', 'Perpetuidade'], 'Valor presente de uma perpetuidade', r'$$PV = \dfrac{PMT}{i}$$'),
    L(['Amortização', 'SAC'], 'SAC: o que é constante?', r'A **amortização**: $A = \dfrac{SD_0}{n}$. Juros e prestações caem (prestações em PA decrescente).'),
    L(['Amortização', 'SAC'], 'SAC: prestação do período k', r'$P_k = A + J_k$, com $J_k = i \cdot SD_{k-1}$. Cada prestação cai $A \cdot i$ em relação à anterior.'),
    L(['Amortização', 'Price'], 'Price (francês): o que é constante?', r'A **prestação**: $$P = SD_0 \cdot \dfrac{i}{1 - (1+i)^{-n}}$$ Juros caem e amortizações crescem (em PG de razão $1+i$).'),
    L(['Amortização'], 'SAC x Price: 1ª prestação e total de juros', 'SAC: 1ª prestação **maior** e **menos juros** no total. Price: prestações iguais e mais juros no total.'),
    L(['Amortização', 'SAM'], 'Sistema de Amortização Misto (SAM)', 'A prestação é a **média aritmética** das prestações do SAC e da Price no mesmo período.'),
    L(['Análise de investimentos', 'VPL'], 'Valor presente líquido (VPL)', r'$$VPL = -I_0 + \sum_{t=1}^{n} \dfrac{FC_t}{(1+i)^t}$$ VPL > 0 com a taxa mínima (TMA): o projeto vale a pena.'),
    L(['Análise de investimentos', 'TIR'], 'Taxa interna de retorno (TIR)', 'A taxa que **zera o VPL**. TIR > TMA: aceitar o projeto.'),
    L(['Análise de investimentos', 'Payback'], 'Payback simples x descontado', 'Simples: tempo para os fluxos somados pagarem o investimento. Descontado: o mesmo, com os fluxos trazidos a valor presente — é sempre maior ou igual ao simples.'),
]
pac = {'materia': 'Matemática Financeira', 'cartoes': c}
with open(CONTEUDO + 'matematica-financeira-cartoes-piloto.json', 'w') as f:
    f.write(json.dumps(pac, ensure_ascii=False, indent=1) + '\n')
cx = json.load(open(CONTEUDO + 'caixa.json'))
novos = [
    {'id': 'matematica-financeira-estrutura-v1', 'tipo': 'estrutura', 'titulo': 'Mapa de Matemática Financeira', 'descricao': 'Juros, taxas, descontos, séries, amortização (SAC, Price, SAM) e análise de investimentos, pelo que os editais bancários cobram.', 'arquivo': 'matematica-financeira-estrutura.txt', 'data': '2026-11-16'},
    {'id': 'matematica-financeira-cartoes-v1', 'tipo': 'cartoes', 'titulo': 'Flashcards: fórmulas de Matemática Financeira', 'descricao': f'{len(c)} cartões: a fórmula montada no verso e quando usar. Entram no mapa de Matemática Financeira; o que já existir não duplica.', 'arquivo': 'matematica-financeira-cartoes-piloto.json', 'data': '2026-11-16'},
]
ids = {i['id'] for i in cx['itens']}
cx['itens'] += [n for n in novos if n['id'] not in ids]  # rodar de novo não duplica
with open(CONTEUDO + 'caixa.json', 'w') as f:
    f.write(json.dumps(cx, ensure_ascii=False, indent=2))
print(len(c))
