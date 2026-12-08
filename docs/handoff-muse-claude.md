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

## Áudio nas questões — a discutir

**Status:** o Matheus pediu para registrar que o modelo de áudio para ouvir as questões ainda precisa ser discutido. Nada decidido ainda.

Opções levantadas pela Muse em 2026-12-03:

1. **TTS nativo do celular (recomendação inicial para o MVP)**
   - Android TextToSpeech / iOS AVSpeechSynthesizer, voz em português já no aparelho.
   - Grátis, offline, sem custo por uso e sem servidor. No React Native / Expo: `expo-speech`; no Flutter: `flutter_tts`.
   - Voz mais robótica que as neurais da nuvem, mas suficiente para ler enunciado e alternativas.

2. **Kokoro-82M no aparelho (segunda versão)**
   - Modelo open-source, Apache 2.0, roda localmente no iOS/Android, fala português, sem custo de API e offline.
   - Voz mais natural que o TTS nativo, mas dá mais trabalho para integrar.

3. **Nuvem, com plano gratuito**
   - Google Cloud TTS: 4M caracteres/mês grátis (Standard/WaveNet), 1M (Neural2/Chirp 3); precisa ativar faturamento.
   - Amazon Polly: 5M caracteres Standard/mês, só nos primeiros 12 meses.
   - ElevenLabs: só 10 mil caracteres grátis — insuficiente para questões.

4. **Nuvem, pago (para referência)**
   - Google Standard: US$ 4 por 1M de caracteres.
   - OpenAI tts-1: US$ 15 por 1M de caracteres — e será desligado em 06/01/2027, não construir em cima dele.
   - Estimativa: uma questão tem ~800 caracteres (enunciado + alternativas); um simulado de 70 questões tem ~56 mil caracteres. No Google Standard, ~US$ 0,22 por simulado — e só na primeira vez, se gerar o áudio uma vez e guardar o MP3 para todos ouvirem depois.

**Ponto de atenção:** TTS tropeça em "art. 3º", "R$ 4.552,43" e fórmulas. Antes de ler, limpar o texto: expandir abreviações ("artigo terceiro"), valores por extenso quando fizer sentido, e ler as alternativas como "Alternativa A: ...", com pausa entre elas.

**Decisão pendente:** qual modelo usar no MVP — nativo de graça ou nuvem pré-gerada — e se o áudio cobre só a questão ou também a resolução.

## Para depois do MVP — não fazer agora

- Pipeline multi-modelo: um modelo barato gera a questão, outro corrige, outro aprimora.
- Função de log de custo por lote no gerador.
- Estimativa feita em 2026-12-03, para referência futura: um simulado de 70 questões com aprimoramento 1x e dicas de estudo sairia entre ~US$ 0,09 (nano gera + mini aprimora) e ~US$ 0,42 (Haiku/Ember gera + Sonnet aprimora). Tudo Sonnet seria ~US$ 0,87.
- O Matheus deixou claro: isso é interessante, mas é para depois do MVP.

## Próximo passo sugerido

Transformar os 3 pontos acima num fluxo de MVP simples, tela por tela, antes de codar o app.
