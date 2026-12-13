"""Testa o addon "Controle por IA" e o núcleo do editor com a engine de verdade (abre uma janela).

    python tools/criador/teste_editor.py --editor C:/caminho/AnastacioEngine.exe [--scripts <pasta com addons/>]

Sem --scripts usa o addon instalado na engine (2.79/scripts/addons). Usa uma pasta de sessão própria
(ANASTACIO_CRIADOR_SESSAO_DIR), então não mexe no editor que você tenha aberto.
Cobre: observar bloqueia escrita e troca de layout; liberar; operadores de código e `definir` fora do projeto
bloqueados; cliente que aborta; conexão travada substituída pela nova; `fechar` só desliga; arquivo de sessão
de PID reaproveitado ignorado; segundo editor recusado.
"""
import json, os, socket, subprocess, sys, tempfile, time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parent))
import sessao  # noqa: E402


def arg(nome):
    return sys.argv[sys.argv.index(nome) + 1] if nome in sys.argv else None


EDITOR = arg('--editor') or os.environ.get('ANASTACIO_EDITOR')
if not EDITOR:
    sys.exit('informe --editor ou ANASTACIO_EDITOR')
TMP = Path(tempfile.mkdtemp(prefix='teste_controle_ia_'))
os.environ['ANASTACIO_CRIADOR_SESSAO_DIR'] = str(TMP / 'sessao')
import anastacio_criador_mcp as m  # noqa: E402  (lê o ambiente acima)

FLAG = TMP / 'liberar.flag'
BOOT = TMP / 'boot.py'
BOOT.write_text(f'''
import bpy, addon_utils, os
n = [0]

class Clique(bpy.types.Operator):
    """Aciona Desfazer IA de dentro do tratamento de eventos, como um clique."""
    bl_idname = 'wm.teste_clique'
    bl_label = 'clique de teste'
    def invoke(self, context, event):
        self.t = context.window_manager.event_timer_add(0.1, context.window)
        context.window_manager.modal_handler_add(self)
        return {{'RUNNING_MODAL'}}
    def modal(self, context, event):
        f = {str(TMP)!r} + '/desfazer.flag'
        if event.type == 'TIMER' and os.path.exists(f):
            os.remove(f)
            bpy.ops.wm.anastacio_ia_desfazer()
        return {{'PASS_THROUGH'}}

bpy.utils.register_class(Clique)
def f(_c):
    n[0] += 1
    if n[0] == 3:
        addon_utils.enable('anastacio_controle_ia', default_set=True)
        bpy.ops.wm.anastacio_ia_ligar()
    for nome, perm in (('permitir', True), ('negar', False)):
        f = {str(TMP)!r} + '/' + nome + '.flag'
        if n[0] > 3 and os.path.exists(f):
            os.remove(f)
            bpy.ops.wm.anastacio_ia_responder(permitir=perm)
    if n[0] == 4:
        bpy.ops.wm.teste_clique({{'window': bpy.context.window_manager.windows[0]}}, 'INVOKE_DEFAULT')
    for nome in ('com_py', 'liberado'):
        f = {str(TMP)!r} + '/' + nome + '.flag'
        if n[0] > 3 and os.path.exists(f):
            os.remove(f)
            prefs = bpy.context.user_preferences.addons['anastacio_controle_ia'].preferences
            if nome == 'com_py':
                prefs.permitir_python = True
            else:
                prefs.comecar_liberado = True
                bpy.ops.wm.anastacio_ia_ligar()  # desliga
                bpy.ops.wm.anastacio_ia_ligar()
    if n[0] > 3 and os.path.exists({str(FLAG)!r}):
        os.remove({str(FLAG)!r})
        bpy.ops.wm.anastacio_ia_liberar()
bpy.app.handlers.scene_update_post.append(f)
''')

falhas = []


def ok(cond, nome):
    print(('ok   ' if cond else 'FALHOU ') + nome)
    if not cond:
        falhas.append(nome)


def recusa(fn, trecho):
    try:
        fn()
    except Exception as e:
        return trecho in str(e)
    return False


def abrir(extra_env=None):
    env = dict(os.environ, ANASTACIO_EVENT_SIMULATE='1', ANASTACIO_CRIADOR_ESPERA_NEGADO='2')
    env.pop('ANASTACIO_CRIADOR_PY', None)
    if arg('--scripts'):
        env['BLENDER_USER_SCRIPTS'] = arg('--scripts')
    return subprocess.Popen([EDITOR, '--window-geometry', '0', '0', '1200', '700', '--python', str(BOOT)],
                            env=env, stdout=(TMP / 'editor.log').open('a'), stderr=subprocess.STDOUT)


def esperar(cond, segundos, msg):
    fim = time.time() + segundos
    while time.time() < fim:
        if cond():
            return True
        time.sleep(0.3)
    print('tempo esgotado:', msg)
    return False


proc = abrir()
try:
    arq = sessao.sessao_usuario()
    ok(esperar(lambda: sessao.ler(arq), 90, 'sessão do editor'), 'liga e escreve a sessão na pasta do usuário')
    c = m.Conexao(arq)
    ok(c.pedir('ping')['modo'] == 'observar', 'começa em só observar')
    ok(c.pedir('ping')['clientes'] == ['IA'], 'cliente sem nome aparece como IA')
    m.CLIENTE['nome'] = 'codex-mcp-client'
    ok(c.pedir('ping')['clientes'] == ['Codex'], 'o nome do cliente (Codex) é identificado')
    ok(c.pedir('cena')['cena'], 'observar permite ler a cena')
    ok(recusa(lambda: c.pedir('op', nome='object.select_all', args={'action': 'DESELECT'}), 'observar'), 'observar recusa op')
    ok(recusa(lambda: c.pedir('evento', tipo='MOUSEMOVE', valor='NOTHING', x=10, y=10), 'observar'), 'observar recusa evento')
    ok(recusa(lambda: c.pedir('fechar'), 'observar'), 'observar recusa fechar')
    ok(recusa(lambda: c.pedir('tela', arquivo=str(TMP / 'x.png'), editor='NODE_EDITOR'), 'layout'),
       'observar não troca o layout para a tela')
    ok(os.path.exists(c.pedir('tela', arquivo=str(TMP / 't.png'))), 'observar permite a tela da área já aberta')

    # pedido de liberação: só o clique do usuário libera
    ok(recusa(lambda: c.pedir('pedir_liberacao'), 'motivo'), 'pedido sem motivo recusado')
    r = c.pedir('pedir_liberacao', motivo='x' * 300)
    ok(r['estado'] == 'pendente' and len(c.pedir('ping')['pedido']['motivo']) == 200, 'pedir_liberacao mostra o aviso (motivo cortado em 200)')
    ok(recusa(lambda: c.pedir('op', nome='wm.anastacio_ia_responder', args={'permitir': True}), 'observar'),
       'a IA não aprova o próprio pedido por op')
    ok(recusa(lambda: c.pedir('evento', tipo='LEFTMOUSE', valor='PRESS', x=10, y=10), 'observar'), 'nem clicando')
    ok(c.pedir('ping')['modo'] == 'observar', 'pedido pendente não libera')
    (TMP / 'negar.flag').write_text('1')
    ok(esperar(lambda: c.pedir('resposta_pedido')['estado'] == 'negado', 20, 'negar'), 'usuário nega: resposta negado')
    ok(c.pedir('pedir_liberacao', motivo='de novo')['estado'] == 'negado', 'novo pedido logo após negar é segurado')
    ok(c.pedir('ping')['modo'] == 'observar' and c.pedir('ping')['pedido'] is None, 'negado continua observando, sem aviso')
    time.sleep(3)  # ESPERA_NEGADO do teste é 2 s
    ok(c.pedir('pedir_liberacao', motivo='criar o script')['estado'] == 'pendente', 'depois da espera o pedido volta a valer')
    (TMP / 'permitir.flag').write_text('1')
    ok(esperar(lambda: c.pedir('ping')['modo'] == 'controle', 30, 'permitir'), 'usuário permite: muda para controle')
    ok(c.pedir('ping')['pedido'] is None, 'aviso some depois de permitir')
    ok(c.pedir('pedir_liberacao', motivo='y')['estado'] == 'permitido', 'pedir com edição liberada só informa')
    ok(c.pedir('op', nome='object.select_all', args={'action': 'DESELECT'})['estado'] == ['FINISHED'], 'controle permite op')
    ok(recusa(lambda: c.pedir('op', nome='script.python_file_run', args={'filepath': 'x.py'}), 'ANASTACIO_CRIADOR_PY'),
       'operador que roda código bloqueado')
    ok(recusa(lambda: c.pedir('op', nome='wm.addon_install'), 'ANASTACIO_CRIADOR_PY'), 'wm.addon_install bloqueado')
    ok(recusa(lambda: c.pedir('definir', caminho='bpy.context.user_preferences.filepaths.script_directory', valor='C:/x'),
              'dados do projeto'), 'definir em preferências bloqueado')
    ok(c.pedir('definir', caminho='bpy.context.scene.frame_current', valor=7) == 7, 'definir em dados da cena passa')
    ok(recusa(lambda: c.pedir('py', codigo='resultado = 1'), 'ANASTACIO_CRIADOR_PY'), 'py continua desligado')

    # scripts: criar, não sobrescrever, ligar, e text.* do editor nunca
    r = c.pedir('script_gravar', nome='andar.py', conteudo='print("oi")\n')
    ok(r['criado'] and r['script'] == 'andar.py', 'script_gravar cria o script')
    ok(c.pedir('script_gravar', nome='andar.py', conteudo='print("v2")\n')['criado'] is False,
       'script_gravar regrava sem pedir um script que a IA criou na sessão')
    c.pedir('op', nome='text.new', editor='TEXT_EDITOR')
    nome_alheio = [n for n in c.pedir('ler', caminho='bpy.data.texts') if n != 'andar.py'][0]
    ok(recusa(lambda: c.pedir('script_gravar', nome=nome_alheio, conteudo='x'), 'não foi criado por você'),
       'script_gravar não sobrescreve script alheio sem autorização')
    ok(c.pedir('script_gravar', nome=nome_alheio, conteudo='x', sobrescrever=True)['criado'] is False,
       'script_gravar sobrescreve alheio quando autorizado')
    ok(recusa(lambda: c.pedir('script_gravar', nome='../x', conteudo='x'), 'inválido'), 'nome de script inválido recusado')
    ok(recusa(lambda: c.pedir('op', nome='text.insert', args={'text': 'x'}), 'script_gravar'), 'text.insert bloqueado')
    obj = c.pedir('cena')['objetos'][0]['nome']
    lig = c.pedir('script_ligar', objeto=obj, script='andar.py')
    ok(lig.get('controlador'), 'script_ligar cria sensor e controlador')
    ok(c.pedir('script_ligar', objeto=obj, script='andar.py').get('aviso'), 'script_ligar não duplica')

    copia = TMP / 'copia.range'
    c.pedir('copia_para_jogo', arquivo=str(copia))
    ok(copia.exists() and copia.stat().st_size > 0, 'copia_para_jogo grava a cena atual sem trocar o arquivo aberto')

    # desfazer: um clique por ação da IA
    quadro = lambda: c.pedir('ler', caminho='bpy.context.scene.frame_current')
    c.pedir('definir', caminho='bpy.context.scene.frame_current', valor=11)
    c.pedir('definir', caminho='bpy.context.scene.frame_current', valor=22)
    for esperado in (11, 7):
        (TMP / 'desfazer.flag').write_text('1')
        ok(esperar(lambda: quadro() == esperado, 10, 'desfazer'), 'Desfazer IA volta para %d' % esperado)

    # backup antes da primeira alteração num projeto salvo
    projeto = TMP / 'projeto.range'
    (TMP / 'com_py.flag').write_text('1')
    ok(esperar(lambda: c.pedir('ping')['py_liberado'], 10, 'py'), 'a opção das preferências libera o Python')
    ok(c.pedir('py', codigo='resultado = 1') == 1, 'py roda com a opção marcada')
    c.pedir('py', codigo='bpy.ops.wm.save_as_mainfile(filepath=%r)' % str(projeto))
    ok(esperar(lambda: c.pedir('ping')['arquivo'], 10, 'salvo'), 'projeto salvo pelo teste')
    c.pedir('definir', caminho='bpy.context.scene.frame_current', valor=5)
    copias = list((TMP / 'projeto.backups').glob('*.range'))
    ok(len(copias) == 1, 'primeira alteração do projeto salvo grava uma cópia')
    c.pedir('definir', caminho='bpy.context.scene.frame_current', valor=6)
    ok(len(list((TMP / 'projeto.backups').glob('*.range'))) == 1, 'a segunda não repete a cópia')
    (TMP / 'liberado.flag').write_text('1')
    time.sleep(3)
    c = m.Conexao(arq)
    ok(c.pedir('ping')['modo'] == 'controle', '"já começar liberado" liga podendo editar')

    # cliente que pede e some sem ler
    info = json.loads(arq.read_text())
    s = socket.create_connection(('127.0.0.1', info['porta']))
    s.sendall((json.dumps({'cmd': 'cena', 'token': info['token']}) + '\n').encode())
    s.close()
    time.sleep(1)
    c2 = m.Conexao(arq)
    ok(c2.pedir('ping')['modo'] == 'controle', 'servidor segue depois de cliente que aborta (nova conexão assume)')
    # conexão parada (sem fechar) não prende a vaga: a nova assume
    parada = socket.create_connection(('127.0.0.1', info['porta']))
    time.sleep(0.5)
    c3 = m.Conexao(arq)
    ok(c3.pedir('ping')['arquivo'] is not None, 'conexão travada não prende a vaga')
    parada.close()
    ok(c2.pedir('ping')['modo'] == 'controle' and c3.pedir('ping')['modo'] == 'controle'
       and c2.pedir('ping')['modo'] == 'controle', 'dois clientes ao mesmo tempo, sem derrubar um ao outro')
    m.CLIENTE['nome'] = 'claude-code'
    c3.pedir('ping')
    ok(c2.pedir('ping')['clientes'] == ['Claude Code', 'Codex'] or c2.pedir('ping')['clientes'] == ['Claude Code'],
       'os nomes de quem está conectado aparecem juntos')

    # fechar num editor do usuário só desliga o controle
    try:
        c3.pedir('fechar')
    except ConnectionError:  # desligar fecha a conexão antes de responder
        pass
    esperar(lambda: not arq.exists(), 10, 'sessão apagada')
    ok(proc.poll() is None, 'fechar não mata o editor do usuário')
    ok(not arq.exists(), 'desligar apaga a sessão')

    # PID reaproveitado: sessão com pid vivo (este processo) mas nome de programa diferente é velha
    falso = TMP / 'falso.json'
    falso.write_text(json.dumps({'porta': 1, 'token': 'x', 'pid': os.getpid(), 'programa': 'outro-programa.exe'}))
    ok(sessao.ler(falso) is None, 'sessão de PID reaproveitado é ignorada')
    falso.write_text(json.dumps({'porta': 1, 'token': 'x', 'pid': os.getpid(),
                                 'programa': sessao.nome_processo(os.getpid())}))
    ok(sessao.ler(falso) is not None, 'sessão do próprio programa vale')
finally:
    proc.kill()

# segundo editor recusa ligar quando o primeiro está ligado
proc1 = abrir()
try:
    ok(esperar(lambda: sessao.ler(sessao.sessao_usuario()), 90, 'sessão do primeiro'), 'primeiro editor liga de novo')
    antes = json.loads(sessao.sessao_usuario().read_text())
    proc2 = abrir()
    time.sleep(25)
    depois = json.loads(sessao.sessao_usuario().read_text())
    ok(antes == depois, 'segundo editor não sobrescreve a sessão do primeiro')
    proc2.kill()
finally:
    proc1.kill()

print('\n%s' % ('FALHAS: ' + ', '.join(falhas) if falhas else 'todas as verificações passaram'))
sys.exit(1 if falhas else 0)
