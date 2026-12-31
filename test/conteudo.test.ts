import { describe, expect, it } from 'vitest'
import { readFileSync, readdirSync } from 'node:fs'
import katex from 'katex'
import { separarFormulas } from '../src/shared/formulas'
import { lerPacoteDeCartoes } from '../src/shared/pacoteDeCartoes'
import { lerPacoteDeAnotacoes } from '../src/shared/anotacoesDoClaude'
import { lerPacoteDeMissao } from '../src/shared/missao'
import { lerRespostaDaIa } from '../src/shared/questoes'

/** Portão de qualidade do que vai para a caixa "Do Claude": todo arquivo
 *  publicado lê sem erro no app, toda fórmula renderiza no KaTeX em modo
 *  estrito, todo item aponta para um arquivo que existe e toda tarefa de
 *  missão aponta para um item que existe. */
const PASTA = 'conteudo/'
const caixa = JSON.parse(readFileSync(PASTA + 'caixa.json', 'utf-8')) as {
  itens: { id: string; tipo: string; arquivo: string }[]
}
const ler = (arquivo: string): string => readFileSync(PASTA + arquivo, 'utf-8')

const formulasDe = (texto: string): string[] =>
  separarFormulas(texto).flatMap((p) => (typeof p === 'string' ? [] : [p.tex]))
const renderiza = (tex: string): void => {
  katex.renderToString(tex, {
    throwOnError: true,
    strict: (codigo: string) => {
      throw new Error(`KaTeX (${codigo}): ${tex}`)
    }
  })
}

describe('conteúdo publicado na caixa', () => {
  it('ids únicos e arquivos que existem', () => {
    const ids = caixa.itens.map((i) => i.id)
    expect(new Set(ids).size).toBe(ids.length)
    const arquivos = new Set(readdirSync(PASTA))
    for (const i of caixa.itens) expect(arquivos.has(i.arquivo), i.arquivo).toBe(true)
  })

  for (const item of caixa.itens) {
    it(`${item.id}: lê no app e as fórmulas renderizam`, () => {
      const texto = ler(item.arquivo)
      const textos: string[] = []
      if (item.tipo === 'cartoes') {
        const r = lerPacoteDeCartoes(texto)
        if (!r.ok) throw new Error(r.erro)
        for (const c of r.pacote.cartoes) textos.push(c.frente, c.verso)
      } else if (item.tipo === 'anotacoes') {
        const r = lerPacoteDeAnotacoes(texto)
        if (!r.ok) throw new Error(r.erro)
        for (const n of r.pacote.notas) textos.push(n.texto)
      } else if (item.tipo === 'simulado') {
        const r = lerRespostaDaIa(texto)
        if (!r.ok) throw new Error(r.erro)
        for (const q of r.questoes)
          textos.push(
            q.enunciado,
            q.resolucao,
            q.conceito ?? '',
            ...q.alternativas.map((a) => a.texto)
          )
      } else if (item.tipo === 'missao') {
        const r = lerPacoteDeMissao(texto, item.id, 0)
        if (!r.ok) throw new Error(r.erro)
        const existentes = new Set(caixa.itens.map((i) => i.id))
        for (const t of r.missao.tarefas)
          if ('item' in t) expect(existentes.has(t.item), `${t.id} → ${t.item}`).toBe(true)
        // missão sem versão mínima é lida por todo app instalado: só os tipos
        // de tarefa que existem desde a v0.1.18 (tipo novo recusa a missão lá)
        const comVersao = caixa.itens.find((i) => i.id === item.id) as { versaoMinima?: string }
        if (!comVersao.versaoMinima)
          for (const t of r.missao.tarefas)
            expect(
              ['simulado', 'cartoes', 'atrasados', 'explicar'],
              `${t.id}: ${t.tipo}`
            ).toContain(t.tipo)
      }
      for (const t of textos) for (const tex of formulasDe(t)) renderiza(tex)
    })
  }
})

/** `enganos` (o propósito de cada letra errada) alimenta o cartão "Padrão nos
 *  seus erros" do app mobile, que junta erros com o MESMO texto (sem acento,
 *  caixa e pontuação). Aqui: só letras erradas, até 8 palavras e cada engano
 *  com uma grafia só em toda a caixa. */
const chaveDoEngano = (t: string): string =>
  t
    .normalize('NFD')
    .replace(/\p{Mn}/gu, '')
    .toLowerCase()
    .replace(/[^a-z0-9%]+/g, ' ')
    .trim()

describe('enganos das questões', () => {
  const grafias = new Map<string, string>()
  for (const item of caixa.itens.filter((i) => i.tipo === 'simulado')) {
    it(`${item.id}: enganos só nas letras erradas, curtos e com grafia única`, () => {
      const dados = JSON.parse(ler(item.arquivo)) as {
        questoes: { gabarito: string; alternativas: Record<string, string>; enganos?: unknown }[]
      }
      dados.questoes.forEach((q, n) => {
        if (q.enganos === undefined) return
        const onde = `${item.arquivo}#${n + 1}`
        expect(typeof q.enganos === 'object' && !Array.isArray(q.enganos), onde).toBe(true)
        for (const [letra, texto] of Object.entries(q.enganos as Record<string, unknown>)) {
          expect(Object.keys(q.alternativas), `${onde} ${letra}`).toContain(letra)
          expect(letra, `${onde}: engano no gabarito`).not.toBe(q.gabarito)
          expect(typeof texto, `${onde} ${letra}`).toBe('string')
          const t = (texto as string).trim()
          expect(t.length, `${onde} ${letra}`).toBeGreaterThan(0)
          expect(t.split(/\s+/).length, `${onde} ${letra}: ${t}`).toBeLessThanOrEqual(8)
          const k = chaveDoEngano(t)
          const antes = grafias.get(k) ?? t
          grafias.set(k, antes)
          expect(t, `${onde} ${letra}: mesma chave que "${antes}"`).toBe(antes)
        }
      })
    })
  }
})
