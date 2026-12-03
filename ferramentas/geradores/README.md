# Geradores de conteúdo

Scripts em Python que geraram os arquivos de `conteudo/`. Não vão para o app
(o instalador só leva `out/` e `package.json`).

- Contas feitas aqui (Fraction, itertools), não de cabeça; as letras do
  gabarito são distribuídas pelo próprio script.
- Fatos de lei e norma ficam no texto do script com a fonte conferida; o
  campo `fontes` do arquivo gerado diz qual.
- Rodar a partir desta pasta. Os que gravam direto em `conteudo/` usam
  `caminhos.py`; os mais novos pedem o destino: `python3 macetes.py
  ../../conteudo/banestes-macetes-logica.json`.
- `mrl_base_cab.py` + questões + `mrl_base_mont.py` = esqueleto dos níveis de
  Matemática/RL (`mrl1.py`, `mrl2.py`, `macetes.py` já montados).
- Arquivo de conteúdo que o dono já recebeu não se regera por cima sem
  seguir a regra de errata do `CLAUDE.md`.
- Provas reais (texto de banca) nunca entram aqui.
