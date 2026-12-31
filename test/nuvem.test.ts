import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import { mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'fs'
import { tmpdir } from 'os'
import { join } from 'path'
import { DADOS_VAZIOS } from '../src/shared/tipos'

let pasta = ''
type Fetch = (url: string, init?: RequestInit) => Promise<Response>
let responder: Fetch = async () => new Response('[]')
const canais = new Map<string, (...a: unknown[]) => unknown>()
const enviados: { canal: string; dados: unknown }[] = []

vi.mock('electron', () => ({
  app: { getPath: () => pasta, on: () => undefined },
  ipcMain: {
    handle: (c: string, f: (...a: unknown[]) => unknown) => canais.set(c, f),
    on: (c: string, f: (...a: unknown[]) => unknown) => canais.set(c, f)
  },
  net: { fetch: (u: string, i?: RequestInit) => responder(u, i) },
  safeStorage: { isEncryptionAvailable: () => false },
  BrowserWindow: class {}
}))

const json = (v: unknown, status = 200): Response => new Response(JSON.stringify(v), { status })
const sessao = { access_token: 't', refresh_token: 'r', expires_in: 3600, user: { id: 'u' } }
const dados = (nome: string): object => ({
  ...structuredClone(DADOS_VAZIOS),
  materias: [{ id: nome, nome, assuntos: [] }]
})
const chamar = (c: string, ...a: unknown[]): unknown => canais.get(c)!({}, ...a)
const conectado = (extra: object = {}): void =>
  writeFileSync(
    join(pasta, 'nuvem.json'),
    JSON.stringify({
      email: 'a@b',
      userId: 'u',
      renovar: 'r',
      cifrado: false,
      base: 5,
      alterado: false,
      mudouEm: 0,
      ultimaSync: 0,
      ...extra
    })
  )

beforeEach(() => {
  vi.useFakeTimers({ toFake: ['setInterval'] })
  pasta = mkdtempSync(join(tmpdir(), 'estudaai-nuvem-'))
  canais.clear()
  enviados.length = 0
  vi.resetModules()
})
afterEach(() => {
  vi.useRealTimers()
  rmSync(pasta, { recursive: true, force: true })
})

/** a tela aceita as trocas e recusa os conflitos */
async function ligar(): Promise<typeof import('../src/main/nuvem')> {
  const m = await import('../src/main/nuvem')
  const janela = {
    once: () => undefined,
    webContents: {
      send: (canal: string, d: { id: number }) => {
        enviados.push({ canal, dados: d })
        if (canal === 'nuvem:trocar')
          queueMicrotask(() => {
            const e = { returnValue: false }
            canais.get('nuvem:aplicarTroca')!(e)
            chamar('nuvem:resposta', d.id, e.returnValue ? 'aceitou' : 'recusou')
          })
        if (canal === 'nuvem:conflito') queueMicrotask(() => chamar('nuvem:resposta', d.id, null))
      }
    }
  }
  m.iniciarNuvem(() => janela as never)
  return m
}
const situacao = async (): Promise<string> =>
  ((await chamar('nuvem:estado')) as { situacao: string }).situacao

describe('sincronizar', () => {
  it('sair no meio de uma sincronização não trava as próximas', async () => {
    conectado()
    let soltar: (r: Response) => void = () => undefined
    responder = () => new Promise((r) => (soltar = r))
    await ligar()
    const primeira = chamar('nuvem:sincronizar') as Promise<void>
    await vi.waitFor(() => expect(soltar).not.toBe(undefined))
    await new Promise((r) => setTimeout(r, 5))
    const presa = soltar
    responder = async () => json({})
    await chamar('nuvem:sair')
    presa(new Response('{}', { status: 401 })) // a sessão já não vale
    await primeira.catch(() => undefined)
    expect(await situacao()).toBe('desconectado')

    // entra de novo: tem de sincronizar normalmente
    writeFileSync(join(pasta, 'estudaai.json'), JSON.stringify(dados('minha')))
    let gravou = false
    responder = async (u, i) => {
      if (u.includes('/auth/')) return json(sessao)
      if (i?.method === 'POST') return ((gravou = true), json([{ versao: 1 }]))
      return json([])
    }
    await chamar('nuvem:entrar', 'a@b', 'x')
    await (chamar('nuvem:sincronizar') as Promise<void>).catch(() => undefined)
    expect(gravou).toBe(true)
    expect(await situacao()).toBe('ok')
  })

  it('arquivo daqui corrompeu e já estava tudo na nuvem: baixa, não sobe o velho por cima', async () => {
    conectado()
    writeFileSync(join(pasta, 'estudaai.json'), 'lixo')
    writeFileSync(join(pasta, 'estudaai.json.bak'), JSON.stringify(dados('velha')))
    const metodos: string[] = []
    responder = async (u, i) => {
      metodos.push(i?.method ?? 'GET')
      if (u.includes('/auth/')) return json(sessao)
      return json([
        {
          dados: dados('da nuvem'),
          versao: 5,
          aparelho: 'x',
          atualizado_em: new Date().toISOString()
        }
      ])
    }
    const m = await ligar()
    m.lerDadosDaqui()
    await chamar('nuvem:sincronizar')
    expect(metodos).not.toContain('PATCH')
    expect(readFileSync(join(pasta, 'estudaai.json'), 'utf-8')).toContain('da nuvem')
  })

  it('disco cheio de vez: os dados recuperados abrem mesmo sem gravar a memória da nuvem', async () => {
    conectado()
    writeFileSync(join(pasta, 'estudaai.json.bak'), JSON.stringify(dados('minha')))
    mkdirSync(join(pasta, 'estudaai.json.tmp')) // nenhum dos dois arquivos grava
    mkdirSync(join(pasta, 'nuvem.json.tmp'))
    const m = await ligar()
    expect(m.lerDadosDaqui().materias.map((x) => x.nome)).toEqual(['minha'])
  })

  it('recuperou só notas do bloco, com mudança que não subiu: pergunta, não troca calado', async () => {
    conectado({ alterado: true })
    writeFileSync(join(pasta, 'estudaai.json'), 'lixo')
    writeFileSync(
      join(pasta, 'estudaai.json.bak'),
      JSON.stringify({
        ...structuredClone(DADOS_VAZIOS),
        blocoDeNotas: [
          { id: 'n', titulo: 'Dúvida', texto: 'minha nota', criadoEm: 1, atualizadoEm: 1 }
        ]
      })
    )
    responder = async (u) =>
      u.includes('/auth/')
        ? json(sessao)
        : json([
            {
              dados: dados('da nuvem'),
              versao: 5,
              aparelho: 'x',
              atualizado_em: new Date().toISOString()
            }
          ])
    await ligar()
    await chamar('nuvem:sincronizar')
    expect(enviados.map((e) => e.canal)).toContain('nuvem:conflito')
    expect(readFileSync(join(pasta, 'estudaai.json'), 'utf-8')).toContain('minha nota')
  })

  it('internet que não responde: o pedido tem prazo', async () => {
    conectado()
    let sinal: AbortSignal | null | undefined
    responder = async (_u, i) => {
      sinal = i?.signal
      return json(sessao)
    }
    await ligar()
    await (chamar('nuvem:sincronizar') as Promise<void>).catch(() => undefined)
    expect(sinal).toBeInstanceOf(AbortSignal)
  })
})
