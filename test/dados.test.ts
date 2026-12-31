import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import { existsSync, mkdirSync, mkdtempSync, readdirSync, rmSync, writeFileSync } from 'fs'
import { tmpdir } from 'os'
import { join } from 'path'
import { DADOS_VAZIOS, type Dados } from '../src/shared/tipos'

let pasta = ''
vi.mock('electron', () => ({ app: { getPath: () => pasta } }))

const comMateria = (nome: string): Dados => ({
  ...structuredClone(DADOS_VAZIOS),
  materias: [{ id: nome, nome, assuntos: [] }] as unknown as Dados['materias']
})
const arquivo = (): string => join(pasta, 'estudaai.json')

beforeEach(() => {
  pasta = mkdtempSync(join(tmpdir(), 'estudaai-'))
  vi.resetModules()
})
afterEach(() => rmSync(pasta, { recursive: true, force: true }))

describe('ler os dados do PC', () => {
  it('a cópia .bak falhar (disco cheio, antivírus) não esconde o arquivo bom', async () => {
    writeFileSync(arquivo(), JSON.stringify(comMateria('Português')))
    mkdirSync(`${arquivo()}.bak`) // copyFileSync para uma pasta sempre falha
    const { lerDados } = await import('../src/main/dados')
    expect(lerDados().materias.map((m) => m.nome)).toEqual(['Português'])
    expect(existsSync(arquivo())).toBe(true)
  })

  it('arquivo corrompido: volta da última cópia boa e guarda o ilegível à parte', async () => {
    writeFileSync(arquivo(), '{"materias": [')
    writeFileSync(`${arquivo()}.bak`, JSON.stringify(comMateria('Bancários')))
    const { lerDados } = await import('../src/main/dados')
    expect(lerDados().materias.map((m) => m.nome)).toEqual(['Bancários'])
    expect(readdirSync(pasta).some((n) => n.includes('.ilegivel-'))).toBe(true)
  })

  it('recuperou da cópia: o arquivo volta para o lugar (a leitura seguinte também acha)', async () => {
    writeFileSync(arquivo(), 'lixo')
    writeFileSync(`${arquivo()}.bak`, JSON.stringify(comMateria('Bancários')))
    const { lerDados, precisouRecuperar } = await import('../src/main/dados')
    lerDados()
    expect(precisouRecuperar()).toBe(true)
    expect(precisouRecuperar()).toBe(false) // avisa uma vez só
    expect(lerDados().materias.map((m) => m.nome)).toEqual(['Bancários'])
    expect(precisouRecuperar()).toBe(false)
  })

  it('recuperou, mas não dá para gravar (disco cheio): mostra os dados assim mesmo', async () => {
    writeFileSync(`${arquivo()}.bak`, JSON.stringify(comMateria('Ética')))
    mkdirSync(`${arquivo()}.tmp`) // gravar o temporário falha
    const { lerDados } = await import('../src/main/dados')
    expect(lerDados().materias.map((m) => m.nome)).toEqual(['Ética'])
  })

  it('arquivo sumiu, mas há cópia: recupera; sem nada (primeira vez), começa vazio', async () => {
    const { lerDados } = await import('../src/main/dados')
    expect(lerDados().materias).toEqual([])
    writeFileSync(`${arquivo()}.bak`, JSON.stringify(comMateria('Vendas')))
    expect(lerDados().materias.map((m) => m.nome)).toEqual(['Vendas'])
  })

  it('a CÓPIA está presa: avisa com erro para tentar de novo, nunca começa vazio', async () => {
    writeFileSync(arquivo(), 'lixo')
    mkdirSync(`${arquivo()}.bak`) // ler uma pasta como arquivo sempre falha
    const { lerDados } = await import('../src/main/dados')
    expect(() => lerDados()).toThrow()
    // soltou: a tentativa seguinte acha tudo
    rmSync(`${arquivo()}.bak`, { recursive: true })
    writeFileSync(`${arquivo()}.bak`, JSON.stringify(comMateria('Bancários')))
    expect(lerDados().materias.map((m) => m.nome)).toEqual(['Bancários'])
  })

  it('cópia também corrompida: começa vazio, sem travar', async () => {
    writeFileSync(arquivo(), 'lixo')
    writeFileSync(`${arquivo()}.bak`, 'lixo também')
    const { lerDados } = await import('../src/main/dados')
    expect(lerDados().materias).toEqual([])
  })

  it('não conseguiu LER (arquivo preso): avisa com erro, nunca renomeia nem mostra vazio', async () => {
    mkdirSync(arquivo()) // ler uma pasta como arquivo sempre falha
    const { lerDados } = await import('../src/main/dados')
    expect(() => lerDados()).toThrow()
    expect(existsSync(arquivo())).toBe(true)
  })
})
