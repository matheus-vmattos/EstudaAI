"""Informática e Comportamentos Digitais: segurança (15), conferido nos
fascículos da Cartilha de Segurança para Internet do CERT.br/NIC.br."""
from caminhos import CONTEUDO
import json
from collections import Counter
L = 'ABCDE'
Q = []
def q(topico, enunciado, certa, erradas, gab, resolucao, conceito, explicar):
    k = L.index(gab)
    alts = erradas[:k] + [(certa, None)] + erradas[k:]
    assert len(alts) == 5 and len({a for a, _ in alts}) == 5, enunciado
    Q.append({'enunciado': enunciado, 'alternativas': {l: a for l, (a, _) in zip(L, alts)}, 'gabarito': gab, 'resolucao': resolucao,
              'comentarios': {l: c for l, (_, c) in zip(L, alts) if c}, 'topico': topico, 'conceito': conceito, 'explicar': explicar, 'habilidade': 'reconhecer'})

MAL = 'Códigos maliciosos'; GOL = 'Golpes e engenharia social'; AUT = 'Senhas e verificação em duas etapas'; BKP = 'Backup e boas práticas'
CM = 'Cartilha CERT.br, fascículo "Códigos Maliciosos"'
E_MAL = 'Explique a diferença entre vírus, worm e ransomware: como cada um se espalha ou age, e o que o ransomware exige.'
E_GOL = 'O que é engenharia social e quais sinais numa mensagem indicam que pode ser golpe? Dê um exemplo de golpe bancário.'
E_AUT = 'Por que a verificação em duas etapas protege mesmo quando a senha vaza? Qual método a cartilha considera mais seguro, e qual usar só em último caso?'
E_BKP = 'Como você faria o backup dos seus arquivos de estudo seguindo a cartilha: quantas cópias, onde, e por que não deixar o disco conectado o tempo todo?'
TIPOS = {
 'worm': 'propaga-se automaticamente pelas redes, explorando vulnerabilidades nos sistemas e enviando cópias de si mesmo de dispositivo para dispositivo.',
 'vírus': 'torna-se parte de programas e arquivos e propaga-se enviando cópias de si mesmo por e-mails e mensagens.',
 'ransomware': 'torna inacessíveis os dados do dispositivo, geralmente usando criptografia, e exige pagamento de resgate para restabelecer o acesso.',
 'keylogger': 'captura e armazena as teclas digitadas pelo usuário.',
 'screenlogger': 'armazena a posição do cursor e a tela apresentada nos momentos em que o mouse é clicado.',
 'trojan': 'além de executar as funções para as quais foi aparentemente projetado, executa outras, normalmente maliciosas, sem o conhecimento do usuário.',
 'backdoor': 'permite o retorno de um invasor a um dispositivo comprometido, por meio de serviços criados ou modificados para esse fim.',
 'adware': 'é projetado para apresentar propagandas.',
}
def tipo(nome, gab, quais):
    certa = TIPOS[nome]
    erradas = [(TIPOS[o], f'Essa é a descrição do {o}.') for o in quais]
    q(MAL, f'Segundo a Cartilha de Segurança para Internet (CERT.br), o código malicioso do tipo {nome}', certa, erradas, gab,
      f'{CM}: {nome.upper()} — "{certa[0].upper() + certa[1:]}" (resumo fiel do texto da cartilha).',
      'Vírus se anexa a arquivos; worm se espalha sozinho pela rede; ransomware sequestra os dados; spyware (keylogger, screenlogger) espiona; trojan se disfarça; backdoor deixa a porta aberta.', E_MAL)

tipo('worm', 'C', ['vírus', 'trojan', 'adware', 'backdoor'])
tipo('ransomware', 'A', ['keylogger', 'worm', 'adware', 'vírus'])
tipo('keylogger', 'E', ['screenlogger', 'backdoor', 'ransomware', 'trojan'])
tipo('trojan', 'B', ['worm', 'keylogger', 'backdoor', 'adware'])

q(MAL, 'Um usuário acessa o internet banking digitando a senha em um teclado virtual na tela. Segundo a Cartilha do CERT.br, o tipo de spyware usado para capturar as teclas digitadas nesse teclado virtual é o',
  'screenlogger.', [('adware.', 'Adware apresenta propagandas.'), ('worm.', 'Worm se propaga pela rede; não é spyware.'),
                    ('ransomware.', 'Ransomware sequestra dados e pede resgate.'), ('backdoor.', 'Backdoor permite o retorno do invasor.')], 'D',
  f'{CM}: SCREENLOGGER "armazena a posição do cursor e a tela apresentada no monitor (...) nos momentos em que o mouse é clicado. Usado para capturar teclas digitadas em teclados virtuais." O keylogger captura as teclas do teclado físico.',
  'Teclado virtual: screenlogger (a tela e o clique). Teclado físico: keylogger.', E_MAL)

q(MAL, 'De acordo com a Cartilha do CERT.br, o programa popularmente chamado de "antivírus"',
  'é nome popular para ferramentas antimalware, que atuam sobre diversos tipos de códigos maliciosos, não exclusivamente sobre vírus.',
  [('atua exclusivamente sobre vírus, sendo inútil contra worms e trojans.', 'A cartilha diz o contrário: atua sobre diversos tipos, não só vírus.'),
   ('dispensa atualização depois de instalado.', 'Precisa de atualização contínua para ser efetivo.'),
   ('substitui a necessidade de backup.', 'A cartilha recomenda backup à parte (ex.: contra ransomware).'),
   ('deve ser desativado para não deixar o computador lento.', 'A cartilha recomenda manter e configurar a verificação automática.')], 'A',
  f'{CM}: "Antivírus é nome popular para ferramentas antimalware, que atuam sobre diversos tipos de códigos maliciosos (não exclusivamente sobre vírus)." E "precisam de atualização contínua".',
  'Antivírus = antimalware: vários tipos de ameaça, sempre atualizado.', E_MAL)

q(MAL, 'Segundo a Cartilha do CERT.br, usar no dia a dia uma conta padrão, e a conta de administrador apenas quando necessário, ajuda a limitar as ações dos códigos maliciosos. Essa recomendação baseia-se no princípio de segurança conhecido como',
  'privilégio mínimo.', [('defesa em profundidade.', 'É outro princípio; a cartilha cita o "privilégio mínimo".'),
                         ('segregação de funções.', 'Princípio de controle interno, não o citado.'),
                         ('autenticação forte.', 'Autenticação forte é sobre verificar quem acessa (senha + segundo fator).'),
                         ('disponibilidade.', 'Disponibilidade é um atributo da informação, não esse princípio.')], 'B',
  f'{CM}: um malware "consegue fazer no dispositivo o mesmo que o usuário que o ativou e terá acesso irrestrito se a conta usada for de administrador". A recomendação "baseia-se em um princípio de segurança conhecido como “privilégio mínimo”".',
  'Privilégio mínimo: cada um usa só o acesso de que precisa.', E_MAL)

q(MAL, 'Segundo a Cartilha do CERT.br, botnet é',
  'uma rede formada por inúmeros dispositivos zumbis (infectados por bot), que potencializa as ações danosas.',
  [('um antivírus que funciona em rede.', 'Não: botnet é rede de dispositivos infectados.'),
   ('um tipo de backup distribuído na nuvem.', 'Não tem relação com backup.'),
   ('um código que captura as teclas digitadas.', 'Isso é keylogger.'),
   ('a chave física usada na verificação em duas etapas.', 'Isso é a chave de segurança (U2F/FIDO).')], 'D',
  f'{CM}: BOT "similar ao worm, possui mecanismos de comunicação com o invasor que permitem que ele seja remotamente controlado"; ZUMBI: "outro nome dado ao dispositivo infectado por bot"; BOTNET: "rede formada por inúmeros dispositivos zumbis. Permite potencializar as ações danosas executadas pelos bots."',
  'Bot = worm com controle remoto; zumbi = máquina infectada; botnet = rede de zumbis.', E_MAL)

q(GOL, 'A Cartilha do CERT.br define engenharia social como',
  'a tentativa de enganar outra pessoa explorando sentimentos como medo, obediência, confiança, ganância, curiosidade e vontade de ajudar.',
  [('o uso de programas que exploram vulnerabilidades técnicas dos sistemas.', 'Isso descreve exploração técnica (ex.: worm), não engenharia social.'),
   ('a criação de redes de computadores infectados controlados remotamente.', 'Isso é uma botnet.'),
   ('a análise do comportamento de usuários para melhorar o atendimento.', 'Não é o sentido de segurança usado pela cartilha.'),
   ('a cópia de dados para outro local, como proteção contra perdas.', 'Isso é backup.')], 'C',
  'Cartilha CERT.br, fascículo "Golpes: Não se Deixe Enganar": "Engenharia social é quando alguém tenta enganar outra pessoa explorando sentimentos, como medo, obediência, confiança, carência, ganância, curiosidade e vontade de ajudar. É uma técnica muito usada por golpistas para levar as pessoas a agir sem pensar."',
  'Engenharia social ataca a pessoa, não a máquina: emoção para fazer agir sem pensar.', E_GOL)

q(GOL, 'Um cliente recebe mensagem dizendo que seu "token será bloqueado hoje" e que ele deve atualizar o cadastro por um link. Segundo a Cartilha do CERT.br, a atitude recomendada é',
  'não fazer o que a mensagem pede e, na dúvida, contatar a instituição pelos canais oficiais.',
  [('clicar no link rapidamente, para evitar o bloqueio.', 'Pressa é sinal típico de golpe; a cartilha manda não fazer o que o golpista pede.'),
   ('responder a mensagem pedindo mais informações ao remetente.', 'Contato deve ser por canais oficiais, não pela própria mensagem.'),
   ('confirmar o cadastro informando apenas a senha do cartão.', 'Nunca se repassam senhas ou códigos.'),
   ('acreditar na mensagem se ela trouxer seu nome e CPF corretos.', 'Golpistas usam dados vazados: suspeite mesmo que saibam seus dados.')], 'E',
  'Cartilha CERT.br, "Golpes: Não se Deixe Enganar": suspeite de mensagens sobre "recadastramento de token", "CPF cancelado", "pagamento pendente" etc. "Não faça o que o golpista pede • na dúvida, contate a instituição pelos canais oficiais." E "suspeite, mesmo que saibam seus dados".',
  'Mensagem com pressa, ameaça ou dinheiro: pare, não clique, ligue no canal oficial.', E_GOL)

q(AUT, 'Segundo a Cartilha do CERT.br, entre os métodos de verificação em duas etapas, é atualmente a opção mais segura',
  'a chave de segurança física (token físico, também chamada chave U2F/FIDO).',
  [('o código recebido por SMS.', 'A cartilha recomenda usar SMS apenas se não houver outras opções.'),
   ('a pergunta secreta de recuperação.', 'Pergunta de segurança não é método de verificação em duas etapas da lista.'),
   ('a senha repetida duas vezes.', 'Repetir a senha não é um segundo fator.'),
   ('o código recebido por e-mail.', 'Não é o que a cartilha aponta como mais seguro.')], 'D',
  'Cartilha CERT.br, fascículo "Autenticação": "A chave de segurança física (ou token físico), também chamada chave U2F, FIDO ou FIDO2, é atualmente a opção mais segura de verificação." E: "Prefira chave de segurança física ou geradores de códigos de verificação por aplicativo de celular • use SMS apenas se não houver outras opções".',
  'Segundo fator: chave física > app gerador de código > SMS (só se não houver outro).', E_AUT)

q(AUT, 'De acordo com a Cartilha do CERT.br, a verificação em duas etapas protege a conta porque',
  'mesmo que o atacante descubra a senha, ele precisará de outras informações para invadi-la.',
  [('dispensa o uso de senha.', 'Ela é uma SEGUNDA camada, além da senha.'),
   ('impede que a senha seja vazada.', 'A senha pode vazar; o segundo fator é que protege depois disso.'),
   ('permite repetir a mesma senha em vários serviços com segurança.', 'A cartilha manda usar uma senha diferente para cada conta.'),
   ('torna desnecessário trocar a senha após um vazamento.', 'Senha exposta deve ser trocada imediatamente.')], 'A',
  'Cartilha CERT.br, "Autenticação": "A verificação em duas etapas adiciona uma segunda camada de proteção no acesso às suas contas. Com ela ativada, mesmo que o atacante descubra sua senha, ele precisará de outras informações para invadir sua conta."',
  'Senha vazou? Sem o segundo fator, o atacante não entra.', E_AUT)

q(AUT, 'Sobre senhas, a Cartilha do CERT.br recomenda',
  'usar uma senha diferente para cada conta, criar senhas longas e guardá-las de forma segura, por exemplo em aplicativo gerenciador de senhas.',
  [('usar a mesma senha forte em todos os serviços, para não esquecê-la.', 'Reusar é arriscado: descoberta uma, o atacante acessa as demais.'),
   ('usar datas e nomes de familiares, por serem fáceis de lembrar.', 'Não use informações pessoais.'),
   ('salvar no navegador as senhas do banco e do e-mail.', 'A cartilha recomenda evitar salvar no navegador as senhas de contas importantes.'),
   ('usar sequências de teclado, como "qwerty", por serem longas.', 'Evite sequências de teclado.')], 'B',
  'Cartilha CERT.br, "Autenticação": "Use uma senha diferente para cada conta"; "Crie senhas longas • escolha, por exemplo, três palavras aleatórias"; "Evite usar sequências de teclado"; "Não use informações pessoais"; para guardar: "usar aplicativos gerenciadores de senhas", papel em local seguro ou arquivo criptografado; "Evite salvar senhas de contas importantes em navegadores web".',
  'Senha boa: única, longa, sem dado pessoal, bem guardada.', E_AUT)

q(BKP, 'Segundo a Cartilha do CERT.br (fascículo "Backup"), uma boa prática é',
  'ter pelo menos 2 cópias dos dados, armazenadas em locais diferentes, como uma na nuvem e outra em pen drive.',
  [('manter uma única cópia, para não ocupar espaço.', '"Quem tem 1 não tem nenhum": tenha pelo menos 2 cópias.'),
   ('deixar o disco externo de backup conectado o tempo todo.', 'A cartilha manda não deixar as mídias conectadas o tempo todo.'),
   ('nunca testar o backup, para não corromper os arquivos.', 'A cartilha manda acessar e testar as cópias de tempos em tempos.'),
   ('guardar todas as cópias no mesmo equipamento dos dados originais.', 'As cópias devem ficar em locais diferentes.')], 'C',
  'Cartilha CERT.br, "Backup": "A expressão “Quem tem 1 não tem nenhum” reforça a importância de ter várias cópias (...) Tenha pelo menos 2 cópias dos dados. Armazene as cópias em locais diferentes • por exemplo: uma na nuvem e outra em pen drive." E: "Não deixe as mídias conectadas o tempo todo".',
  'Backup: 2 ou mais cópias, em lugares diferentes, desconectadas e testadas.', E_BKP)

q(BKP, 'De acordo com a Cartilha do CERT.br, sobre o ransomware é correto afirmar que',
  'manter backups atualizados permite recuperar os dados, e o pagamento do resgate não garante o restabelecimento do acesso.',
  [('o pagamento do resgate garante a devolução dos dados.', 'A cartilha diz que o pagamento NÃO garante.'),
   ('basta reiniciar o computador para recuperar os dados cifrados.', 'Reiniciar não decifra os dados; a proteção é ter backup.'),
   ('ele só ataca celulares, nunca computadores.', 'Não há essa restrição na cartilha.'),
   ('ele se limita a exibir propagandas.', 'Isso é adware.')], 'E',
  'Cartilha CERT.br (página "Ransomware"): se o equipamento for infectado, "a única garantia de que você conseguirá acessá-los novamente é possuir backups atualizados"; "O pagamento do resgate não garante que você conseguirá restabelecer o acesso aos dados." E o fascículo "Backup" lembra que o ransomware "cifra os dados e apaga os backups" quando pode: por isso a mídia não fica sempre conectada.',
  'Contra ransomware: backup atualizado e desconectado; pagar não garante nada.', E_BKP)

c = Counter(x['gabarito'] for x in Q)
assert len(Q) == 15 and set(c.values()) == {3}, c
for x in Q: assert set(x['comentarios']) == set(L) - {x['gabarito']}
json.dump({'tema': 'Informática: segurança digital, golpes, senhas e backup', 'materia': 'Informática e Comportamentos Digitais', 'banca': 'FCC', 'questoes': Q,
  'fontes': ['Cartilha de Segurança para Internet, CERT.br/NIC.br — fascículos "Códigos Maliciosos", "Golpes: Não se Deixe Enganar", "Autenticação" e "Backup" (cartilha.cert.br/fasciculos), e página "Ransomware" (cartilha.cert.br/ransomware), lidos em 25/11/2026',
             'Fora deste simulado por não ter sido conferido no texto: definição de phishing']},
  open(CONTEUDO + 'banestes-informatica-seguranca.json', 'w'), ensure_ascii=False, indent=1)
print('ok', dict(c))
