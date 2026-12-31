import { useCallback, useEffect, useRef, useState } from 'react'
import { mesclarRetornos } from '../../shared/explicar'
import { aplicarOps } from '../../shared/bloco'
import { Icone, type NomeDoIcone } from './Icone'
import { useDados } from './useDados'
import { Bloco } from './telas/Bloco'
import { Atualizacao } from './Atualizacao'
import { Configuracoes } from './Configuracoes'
import { OndeEstaSalvo } from './Sincronizar'
import { Anotacoes } from './telas/Anotacoes'
import { Links } from './telas/Links'
import { Questoes } from './telas/Questoes'
import { Simulado } from './telas/Simulado'
import { Flashcards } from './telas/Flashcards'
import { Revisao } from './telas/Revisao'
import { Mapa } from './telas/Mapa'
import { Caixa, type EstadoDaCaixa } from './telas/Caixa'
import { diasAte } from '../../shared/edital'
import { estadoDaResposta } from '../../shared/explicar'
import { MeuEdital } from './telas/MeuEdital'
import type { Id } from '../../shared/tipos'

export type Tela =
  'edital' | 'anotacoes' | 'flashcards' | 'mapa' | 'links' | 'questoes' | 'caixa' | 'bloco'

const MENU: { tela: Tela; nome: string; icone: NomeDoIcone }[] = [
  { tela: 'edital', nome: 'Meu edital', icone: 'alvo' },
  { tela: 'anotacoes', nome: 'Anotações', icone: 'nota' },
  { tela: 'flashcards', nome: 'Flashcards', icone: 'cartas' },
  { tela: 'mapa', nome: 'Mapa mental', icone: 'mapa' },
  { tela: 'links', nome: 'Links', icone: 'link' },
  { tela: 'questoes', nome: 'Questões', icone: 'relogio' },
  { tela: 'caixa', nome: 'Do Claude', icone: 'enviar' },
  { tela: 'bloco', nome: 'Bloco de notas', icone: 'lapis' }
]

/** quais assuntos a revisão cobre (null = todos) */
export type AlvoDaRevisao = {
  assuntos: Id[] | null
  titulo: string
  /** só os cartões com estas frentes (os de um pacote da missão) */
  frentes?: string[]
}

export function App() {
  const { dados, mudar, erroAoSalvar, erroAoLer } = useDados()
  const [tela, setTela] = useState<Tela>('anotacoes')
  const [assuntoAberto, setAssuntoAberto] = useState<Id | null>(null)
  const [simuladoAberto, setSimuladoAberto] = useState<Id | null>(null)
  const [adaptarDe, setAdaptarDe] = useState<Id | null>(null)
  // "Gerar 1º simulado" do Meu edital: o gerador abre já com a matéria
  const [pedidoDeSimulado, setPedidoDeSimulado] = useState<{
    materiaId: Id
    chave: number
    curto?: boolean
  } | null>(null)
  const [revisao, setRevisao] = useState<AlvoDaRevisao | null>(null)
  const [config, setConfig] = useState(false)
  // a contagem "para hoje" do menu acompanha o relógio (cartão em
  // aprendizado vence em minutos)
  const [agora, setAgora] = useState(() => new Date())
  useEffect(() => {
    const id = window.setInterval(() => setAgora(new Date()), 60000)
    return () => window.clearInterval(id)
  }, [])

  // caixa "Do Claude": busca ao abrir e a cada 30 min
  const [caixa, setCaixa] = useState<EstadoDaCaixa>({ carregando: false, itens: [], erro: '' })
  const buscarCaixa = useCallback(() => {
    setCaixa((c) => ({ ...c, carregando: true }))
    void window.api
      .caixaListar()
      .then((r) =>
        setCaixa(
          'erro' in r
            ? { carregando: false, itens: [], erro: r.erro }
            : { carregando: false, itens: r.itens, erro: '' }
        )
      )
  }, [])
  useEffect(() => {
    buscarCaixa()
    const id = window.setInterval(buscarCaixa, 30 * 60000)
    return () => window.clearInterval(id)
  }, [buscarCaixa])

  // o retorno do Claude às suas explicações: ao abrir, a cada 30 min e ao
  // voltar para a janela (é uma leitura pequena). Só grava se chegou algo novo.
  const dadosAtuais = useRef(dados)
  dadosAtuais.current = dados
  useEffect(() => {
    const buscar = (): void =>
      void window.api.nuvemRetornos().then((r) => {
        const atual = dadosAtuais.current
        if (!r?.length || !atual) return
        if (!mesclarRetornos(structuredClone(atual), r)) return
        mudar((d) => void mesclarRetornos(d, r))
      })
    const primeira = window.setTimeout(buscar, 5000) // depois de a nuvem entrar
    const id = window.setInterval(buscar, 30 * 60000)
    window.addEventListener('focus', buscar)
    return () => {
      window.clearTimeout(primeira)
      window.clearInterval(id)
      window.removeEventListener('focus', buscar)
    }
  }, [mudar])

  // bloco de notas flutuante: a janelinha manda operações (salvar/apagar uma
  // nota), a principal aplica sobre o que vale agora e devolve a lista
  useEffect(
    () =>
      window.api.bloco.aoAplicar((ops) =>
        mudar((d) => {
          d.blocoDeNotas = aplicarOps(d.blocoDeNotas ?? [], ops)
        })
      ),
    [mudar]
  )
  // com os dados carregados, publica sempre, até a lista vazia (dados da nuvem
  // sem notas também limpam a janelinha)
  const carregou = dados !== null
  const notasDoBloco = dados?.blocoDeNotas
  useEffect(() => {
    if (carregou) window.api.bloco.publicar(notasDoBloco ?? [])
  }, [carregou, notasDoBloco])

  // com edital, o app abre nele: é o "por onde começo hoje"
  const abriuNoEdital = useRef(false)
  useEffect(() => {
    if (!dados || abriuNoEdital.current) return
    abriuNoEdital.current = true
    if (dados.edital) setTela('edital')
  }, [dados])

  if (!dados)
    return erroAoLer ? (
      <div className="vazio" role="alert">
        <p>Outro programa está usando o arquivo dos seus dados. Tentando abrir de novo…</p>
      </div>
    ) : null

  const simulado = dados.simulados.find((s) => s.id === simuladoAberto)
  // simulado e revisão ocupam a tela toda: modo foco, sem menu
  if (simulado) {
    return (
      <Simulado
        simulado={simulado}
        dados={dados}
        mudar={mudar}
        sair={() => setSimuladoAberto(null)}
        abrir={setSimuladoAberto}
        adaptar={() => {
          setAdaptarDe(simulado.id)
          setSimuladoAberto(null)
          setTela('questoes')
        }}
        abrirAnotacao={(id) => {
          setSimuladoAberto(null)
          setAssuntoAberto(id)
          setTela('anotacoes')
        }}
      />
    )
  }
  if (revisao) {
    return <Revisao dados={dados} mudar={mudar} alvo={revisao} sair={() => setRevisao(null)} />
  }

  const novidades =
    caixa.itens.filter((i) => !(dados.caixaImportados ?? []).includes(i.id)).length +
    (dados.explicacoes ?? []).filter((x) => x.texto.trim() && estadoDaResposta(dados, x) === 'nova')
      .length
  const diasParaProva = dados.edital ? diasAte(dados.edital.dataProva, agora) : null
  const abrirAnotacao = (assuntoId: Id): void => {
    setAssuntoAberto(assuntoId)
    setTela('anotacoes')
  }

  return (
    <div className="app">
      <nav className="menu" aria-label="Módulos">
        <div className="marca">
          <span style={{ color: 'var(--ciano)', display: 'flex' }}>
            <Icone nome="marca" tamanho={22} />
          </span>
          <span>
            ESTUDA<b>AI</b>
          </span>
        </div>
        {MENU.map((m) => (
          <button
            key={m.nome}
            type="button"
            className="item-menu"
            aria-current={m.tela === tela ? 'page' : undefined}
            onClick={() => setTela(m.tela)}
          >
            <Icone nome={m.icone} />
            {m.nome.toUpperCase()}
            {m.tela === 'caixa' && novidades > 0 && (
              <span className="contador" aria-label={`${novidades} novidades`}>
                {novidades}
              </span>
            )}
            {m.tela === 'edital' && diasParaProva !== null && diasParaProva >= 0 && (
              <span className="dias-menu" aria-label={`${diasParaProva} dias para a prova`}>
                {diasParaProva} D
              </span>
            )}
            {/* sem número aceso no menu (dono, 27/11): o que revisar hoje já está
                no Hoje do edital e no botão Estudar agora */}
          </button>
        ))}
        <div className="rodape-menu">
          <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
            <div style={{ flex: 1 }}>
              <OndeEstaSalvo erroAoSalvar={erroAoSalvar} />
              <Atualizacao />
            </div>
            <button
              type="button"
              className="botao-icone"
              aria-label="Configurações"
              title="Configurações"
              onClick={() => setConfig(true)}
            >
              <Icone nome="engrenagem" />
            </button>
          </div>
        </div>
      </nav>

      {tela === 'anotacoes' && (
        <Anotacoes
          dados={dados}
          mudar={mudar}
          assuntoId={assuntoAberto}
          abrirAssunto={setAssuntoAberto}
        />
      )}
      {tela === 'flashcards' && (
        <Flashcards dados={dados} mudar={mudar} agora={agora} estudar={setRevisao} />
      )}
      {tela === 'mapa' && (
        <Mapa dados={dados} mudar={mudar} abrirAnotacao={abrirAnotacao} estudar={setRevisao} />
      )}
      {tela === 'links' && <Links dados={dados} mudar={mudar} />}
      {tela === 'bloco' && <Bloco dados={dados} mudar={mudar} />}
      {tela === 'edital' && (
        <MeuEdital
          dados={dados}
          mudar={mudar}
          agora={agora}
          estudar={setRevisao}
          gerarSimulado={(materiaId, curto) => {
            setPedidoDeSimulado({ materiaId, chave: Date.now(), curto })
            setAdaptarDe(null)
            setTela('questoes')
          }}
          adaptar={(id) => {
            setAdaptarDe(id)
            setTela('questoes')
          }}
          abrirCaixa={() => setTela('caixa')}
          abrirSimulado={setSimuladoAberto}
          abrirAnotacao={abrirAnotacao}
          caixa={caixa.itens}
        />
      )}
      {tela === 'caixa' && (
        <Caixa
          dados={dados}
          mudar={mudar}
          caixa={caixa}
          atualizar={buscarCaixa}
          abrirMapa={() => setTela('mapa')}
          abrirSimulado={setSimuladoAberto}
          abrirFlashcards={() => setTela('flashcards')}
          abrirEdital={() => setTela('edital')}
          abrirAnotacao={abrirAnotacao}
        />
      )}
      {tela === 'questoes' && (
        <Questoes
          dados={dados}
          mudar={mudar}
          abrirSimulado={setSimuladoAberto}
          adaptarDe={adaptarDe}
          adaptar={setAdaptarDe}
          pedido={pedidoDeSimulado}
        />
      )}

      {config && <Configuracoes dados={dados} mudar={mudar} fechar={() => setConfig(false)} />}
    </div>
  )
}
