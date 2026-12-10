"""Grava o campo `enganos` nas questões de conteudo/ a partir de enganos/*.json.

`enganos` = { "<letra errada>": "<engano em até 8 palavras>" }. O app mobile
mostra o cartão "Padrão nos seus erros" quando 2+ erros de questões diferentes
têm o MESMO texto (comparado sem acento, caixa e pontuação), então o mesmo
engano tem de ser escrito sempre igual: o vocabulário de cada matéria fica em
enganos/<matéria>.json, junto com o rótulo de cada questão.

Regras checadas aqui (e de novo em test/conteudo.test.ts):
- só letras que existem na questão e nunca o gabarito;
- até 8 palavras;
- todo rótulo está no vocabulário da matéria;
- dois textos diferentes não viram a mesma chave do app.

Chave da questão: "<arquivo sem .json>#<n>", n a partir de 1 (o id do app).
Rodar a partir desta pasta: python3 enganos.py
"""
import json
import re
import unicodedata
from pathlib import Path

from caminhos import CONTEUDO

PASTA = Path(__file__).parent / 'enganos'
LETRAS = 'ABCDE'


def chave(t):
    """a mesma comparação do app (chaveDoEngano)"""
    t = unicodedata.normalize('NFD', t)
    t = ''.join(c for c in t if unicodedata.category(c) != 'Mn').lower()
    return re.sub(r'[^a-z0-9%]+', ' ', t).strip()


def main():
    arquivos = {}
    grafias = {}
    for fonte in sorted(PASTA.glob('*.json')):
        dados = json.loads(fonte.read_text(encoding='utf-8'))
        vocab = {r for lista in dados['vocabulario'].values() for r in lista}
        for id_, rotulos in dados['questoes'].items():
            nome, n = id_.split('#')
            arq = Path(CONTEUDO) / f'{nome}.json'
            if arq not in arquivos:
                texto = arq.read_text(encoding='utf-8')
                arquivos[arq] = (json.loads(texto), texto.endswith('\n'))
            q = arquivos[arq][0]['questoes'][int(n) - 1]
            materia = q.get('materia') or arquivos[arq][0].get('materia')
            assert materia == dados['materia'], (id_, materia)
            for letra, r in rotulos.items():
                assert letra in LETRAS and letra in q['alternativas'], (id_, letra)
                assert letra != q['gabarito'], (id_, 'gabarito')
                assert r == r.strip() and 0 < len(r.split()) <= 8, (id_, r)
                assert r in vocab, (id_, r, 'fora do vocabulário')
                k = chave(r)
                assert grafias.setdefault(k, r) == r, (r, grafias[k])
            novo = {}
            for campo, valor in q.items():
                if campo == 'enganos':
                    continue
                novo[campo] = valor
                if campo == 'comentarios':
                    novo['enganos'] = {l: rotulos[l] for l in LETRAS if l in rotulos}
            q.clear()
            q.update(novo)
    for arq, (dados, fim) in arquivos.items():
        arq.write_text(json.dumps(dados, ensure_ascii=False, indent=1) + ('\n' if fim else ''),
                       encoding='utf-8')
    print(f'{len(arquivos)} arquivos, {len(grafias)} enganos distintos')


if __name__ == '__main__':
    main()
