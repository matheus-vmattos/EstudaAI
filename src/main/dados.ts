import { app } from 'electron'
import {
  copyFileSync,
  existsSync,
  mkdirSync,
  readdirSync,
  readFileSync,
  renameSync,
  unlinkSync,
  writeFileSync
} from 'fs'
import { join } from 'path'
import { DADOS_VAZIOS, type Dados } from '../shared/tipos'

/** Tudo fica num arquivo só, no PC: %APPDATA%/EstudaAI/estudaai.json.
 *  ponytail: um JSON basta para um uso individual (milhares de anotações e
 *  questões cabem em poucos MB). Limite: se passar de ~50 MB, trocar por
 *  SQLite (better-sqlite3). */
const pasta = (): string => app.getPath('userData')
const arquivo = (): string => join(pasta(), 'estudaai.json')

const copia = (): string => `${arquivo()}.bak`

/** antivírus ou backup podem prender o arquivo por um instante: tenta de
 *  novo antes de desistir. Falha de LEITURA não é arquivo corrompido. */
function lerTexto(caminho: string): string {
  for (let tentativa = 1; ; tentativa++) {
    try {
      return readFileSync(caminho, 'utf-8')
    } catch (e) {
      if (tentativa === 5) throw e
      Atomics.wait(new Int32Array(new SharedArrayBuffer(4)), 0, 0, 100)
    }
  }
}
const lerJson = (texto: string): Dados => {
  const d = JSON.parse(texto) as unknown
  if (!d || typeof d !== 'object' || Array.isArray(d)) throw new Error('formato')
  return { ...structuredClone(DADOS_VAZIOS), ...(d as Dados) }
}

let recuperou = false
/** o arquivo sumiu ou corrompeu e estes dados vieram da cópia (ou vazios):
 *  a nuvem não pode tratá-los como os que ela conhecia. Avisa uma vez só. */
export function precisouRecuperar(): boolean {
  const r = recuperou
  recuperou = false
  return r
}

function recuperar(): Dados {
  recuperou = true
  if (!existsSync(copia())) return structuredClone(DADOS_VAZIOS)
  // cópia presa por outro programa: o erro sobe e a tela tenta de novo.
  // Começar vazio aqui faria a próxima edição passar por cima dela.
  const texto = lerTexto(copia())
  let dados: Dados
  try {
    dados = lerJson(texto)
  } catch {
    return structuredClone(DADOS_VAZIOS)
  }
  try {
    salvarDados(dados) // volta para o lugar
  } catch {
    // disco cheio: a cópia continua lá e a próxima leitura tenta de novo
  }
  return dados
}

export function lerDados(): Dados {
  const caminho = arquivo()
  if (!existsSync(caminho)) return recuperar()
  const texto = lerTexto(caminho)
  let dados: Dados
  try {
    dados = lerJson(texto)
  } catch {
    // nunca sobrescreve um arquivo que não conseguiu entender: guarda à parte
    renameSync(caminho, `${caminho}.ilegivel-${Date.now()}`)
    return recuperar()
  }
  try {
    // cópia do último arquivo que abriu bem, para o dia em que o principal corromper
    copyFileSync(caminho, copia())
  } catch {
    // disco cheio ou cópia presa: o arquivo principal está bom, segue com ele
  }
  return dados
}

/** grava num temporário e troca o nome: desligar no meio nunca deixa o
 *  arquivo pela metade */
export function salvarDados(dados: Dados): void {
  gravarArquivoSeguro(arquivo(), JSON.stringify(dados))
}

export function gravarArquivoSeguro(caminho: string, texto: string): void {
  mkdirSync(pasta(), { recursive: true })
  writeFileSync(`${caminho}.tmp`, texto, 'utf-8')
  renameSync(`${caminho}.tmp`, caminho)
}

export const pastaDosDados = pasta

const BACKUPS_GUARDADOS = 30

const carimbo = (agora: Date): string => agora.toISOString().slice(0, 19).replace(/[:T]/g, '-')

/** guarda uma versão que vai ser trocada (a deste PC ou a da nuvem) junto
 *  dos backups, com um rótulo dizendo de onde veio */
export function guardarCopia(dados: Dados, rotulo: string): void {
  const destino = join(pasta(), 'backups')
  mkdirSync(destino, { recursive: true })
  writeFileSync(
    join(destino, `estudaai-${carimbo(new Date())}-${rotulo}.json`),
    JSON.stringify(dados),
    'utf-8'
  )
}

/** cópia datada do arquivo em userData/backups; guarda as 30 mais novas */
export function fazerBackup(): number {
  const destino = join(pasta(), 'backups')
  mkdirSync(destino, { recursive: true })
  const agora = new Date()
  copyFileSync(arquivo(), join(destino, `estudaai-${carimbo(agora)}.json`))
  const antigos = readdirSync(destino)
    .filter((n) => /^estudaai-.*\.json$/.test(n))
    .sort()
    .reverse()
    .slice(BACKUPS_GUARDADOS)
  for (const n of antigos) unlinkSync(join(destino, n))
  return agora.getTime()
}
