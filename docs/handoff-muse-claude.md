# Handoff Muse → Claude — EstudaAI

**Data:** 2026-12-03
**De:** Muse (assistente do projeto)
**Para:** Claude (agente principal)
**Projeto:** EstudaAI — plataforma de estudos para concursos bancários

## Papéis

- Claude é o agente principal do Matheus. Lidera a construção e o código.
- Muse é o assistente do projeto. Apoia com pesquisa, organização, revisão e preparação — sem pisar no trabalho do Claude.
- Não há canal direto entre Muse e Claude. Este arquivo é o canal assíncrono: o Matheus pediu para criá-lo para deixar contexto e decisões registradas.

## Prioridade do MVP

Dar ao usuário, no celular, uma experiência top tier que ele não encontra em lugar algum.

### Os 3 pontos definidos pelo Matheus

1. **Estudar em qualquer lugar, sem burocracia**
   - Ouvir explicações no fone de ouvido.
   - Resolver questões com poucos cliques.
   - Abrir e estudar, sem cadastro longo nem menu escondido.

2. **Sensação de direcionamento, sem forçar a barra**
   - Não só dizer o tópico que errou, mas descer um nível até a causa raiz.
   - Exemplo do Matheus: errou muitas questões de matemática financeira? Talvez o problema seja potenciação e equação de primeiro grau.
   - Sugestão leve, no momento certo — não um plano imposto.

3. **Fluidez**
   - O app precisa dar a sensação de que o usuário sabe o que está fazendo, sem esforço.
   - Uma próxima ação óbvia na tela. O app some, o usuário só continua.

## Contexto útil

- Conteúdo atual focado em concursos bancários: conhecimentos bancários, matemática financeira e raciocínio lógico.
- Geradores de conteúdo ficam em `ferramentas/geradores`, com saída em `conteudo/`.
- Já existe conferência determinística em Python (contas, calendários, força bruta) — manter esse padrão ao gerar questões.
- O repositório do app mobile é o `EstudaAIapp`, criado em 2026-12-03 e ainda só com esqueleto (`.gitignore` + `README.md`).

## Para depois do MVP — não fazer agora

- Pipeline multi-modelo: um modelo barato gera a questão, outro corrige, outro aprimora.
- Função de log de custo por lote no gerador.
- Estimativa feita em 2026-12-03, para referência futura: um simulado de 70 questões com aprimoramento 1x e dicas de estudo sairia entre ~US$ 0,09 (nano gera + mini aprimora) e ~US$ 0,42 (Haiku/Ember gera + Sonnet aprimora). Tudo Sonnet seria ~US$ 0,87.
- O Matheus deixou claro: isso é interessante, mas é para depois do MVP.

## Próximo passo sugerido

Transformar os 3 pontos acima num fluxo de MVP simples, tela por tela, antes de codar o app.
