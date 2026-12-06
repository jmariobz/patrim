"""Teste de ponta a ponta do PaTriM num Chrome de verdade, só com dados fictícios.
Uso: python3 tests/e2e.py   (defina CHROME=/caminho/do/chrome para usar o navegador instalado)"""
import json, os, sys, tempfile, shutil
from playwright.sync_api import sync_playwright

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARQ = 'file://' + os.path.join(RAIZ, 'index.html')
CHROME = os.environ.get('CHROME')
erros = []
ok = []
def check(cond, msg):
    (ok if cond else erros).append(msg)
    print(('OK   ' if cond else 'FALHA ') + msg)

LER_DB = """()=>new Promise(r=>{ var q=indexedDB.open('patrim'); q.onsuccess=()=>{ var g=q.result.transaction('kv').objectStore('kv').get('db'); g.onsuccess=()=>r(g.result); }; })"""

with sync_playwright() as p:
    perfil = tempfile.mkdtemp(prefix='patrim_teste_')
    opc = {'headless': True, 'accept_downloads': True}
    if CHROME: opc['executable_path'] = CHROME
    ctx = p.chromium.launch_persistent_context(perfil, **opc)
    ctx.add_init_script("window.print = function(){ window.__impressoes = (window.__impressoes||0)+1; };")
    pg = ctx.new_page()
    consola = []
    pg.on('console', lambda m: consola.append(m.type + ': ' + m.text))
    pg.on('pageerror', lambda e: consola.append('PAGEERROR: ' + str(e)))

    # ---------- 1. primeira configuração (white label) ----------
    pg.goto(ARQ); pg.wait_for_timeout(1000)
    check(pg.evaluate("document.getElementById('modalInicio').classList.contains('on')"), 'sem órgão configurado, abre a primeira configuração')
    pg.keyboard.press('Escape'); pg.wait_for_timeout(150)
    check(pg.evaluate("document.getElementById('modalInicio').classList.contains('on')"), 'primeira configuração não fecha com Esc')
    pg.click('#inicioOk'); pg.wait_for_timeout(150)
    check(pg.evaluate("document.getElementById('modalInicio').classList.contains('on')"), 'exige o nome do órgão')
    pg.fill('#inOrgao', 'Secretaria Municipal de Saúde'); pg.fill('#inSigla', 'SMS')
    pg.fill('#inPrefeitura', 'Prefeitura Municipal de Município Exemplo'); pg.fill('#inMunicipio', 'Município Exemplo / UF')
    pg.fill('#inPrefixo', 'pat')
    pg.fill('#inUnidades', 'Secretaria Municipal de Saúde (sede); 1234567\nAlmoxarifado Central\nUBS Centro; 7654321\nUBS Vila Nova; 7654322\nHospital Municipal; 2222222\nUBS Centro')
    pg.click('#inicioOk'); pg.wait_for_timeout(600)
    check(not pg.evaluate("document.getElementById('modalInicio').classList.contains('on')"), 'primeira configuração concluída')
    dados = pg.evaluate(LER_DB)
    nomes = {l['nome']: l for l in dados['locais']}
    check(len(dados['locais']) == 5, 'unidades importadas sem repetir (%d)' % len(dados['locais']))
    check(nomes['UBS Centro']['tipo'].startswith('UBS') and nomes['Hospital Municipal']['tipo'] == 'Hospital' and nomes['UBS Centro']['cnes'] == '7654321', 'tipo sugerido pelo nome e CNES lido da lista')
    check(dados['config']['prefixo'] == 'PAT' and dados['config']['orgao'] == 'Secretaria Municipal de Saúde', 'dados do órgão gravados')
    U1, U2 = nomes['UBS Centro']['id'], nomes['UBS Vila Nova']['id']
    check(pg.evaluate("Object.keys(localStorage).length") == 0, 'nada gravado no localStorage')
    lat = pg.evaluate("document.getElementById('sidebar').textContent")
    check('Município Exemplo' in lat and 'PaTriM' in lat, 'marca e órgão aparecem na lateral')

    # responsável e primeiro bem
    pg.evaluate("irPara('cadastros')"); pg.evaluate("abrirPessoa()")
    pg.fill('#pNome', 'Maria Teste'); pg.fill('#pCargo', 'Enfermeira'); pg.select_option('#pLocal', U1)
    pg.click('#modalPessoa .btn.pri'); pg.wait_for_timeout(300)
    pg.wait_for_timeout(500)
    PID = [x for x in pg.evaluate(LER_DB)['pessoas'] if x['nome'] == 'Maria Teste'][0]['id']
    pg.evaluate("irPara('bens')")
    pg.click('button.btn.pri:has-text("Novo bem")')
    pg.fill('#bNome', 'Autoclave 21 L'); pg.select_option('#bLocal', U1); pg.select_option('#bResponsavel', PID); pg.select_option('#bEstado', 'Bom')
    pg.click('#btnSalvarBem'); pg.wait_for_timeout(900)
    pg.reload(); pg.wait_for_timeout(1200)
    check(pg.evaluate("document.getElementById('contBens').textContent") == '1', 'dados continuam depois de recarregar (IndexedDB)')
    check(not pg.evaluate("document.getElementById('modalInicio').classList.contains('on')"), 'primeira configuração não volta depois de feita')
    check(not pg.evaluate("document.getElementById('avisoAba').classList.contains('on')"), 'primeira aba não é bloqueada')

    # ---------- 2. segunda aba bloqueada ----------
    pg2 = ctx.new_page(); pg2.goto(ARQ); pg2.wait_for_timeout(1200)
    check(pg2.evaluate("document.getElementById('avisoAba').classList.contains('on')"), 'segunda aba é bloqueada (Web Locks/BroadcastChannel)')
    pg2.close()

    # ---------- 3. cadastro com valor e conta contábil ----------
    pg.click('button.btn.pri:has-text("Novo bem")')
    pg.fill('#bNome', 'Monitor multiparamétrico')
    pg.fill('#bMarca', 'Mindray'); pg.fill('#bModelo', 'uMEC 10'); pg.fill('#bSerie', 'SN-123')
    pg.select_option('#bClasse', '1.2.3.1.1.01.03')
    check(pg.input_value('#bVida') == '15' and pg.input_value('#bResidual') == '20', 'conta contábil preenche vida útil 15 anos e residual 20%')
    pg.fill('#bValor', '10.000,00')
    pg.fill('#bDataRec', '2024-01-15')
    pg.select_option('#bLocal', U1)
    pg.click('#btnSalvarBem'); pg.wait_for_timeout(1200); 
    dados = pg.evaluate(LER_DB)
    mon = [x for x in dados['bens'] if x['nome'] == 'Monitor multiparamétrico'][0]
    check(mon['valor'] == 10000 and mon['classe'] == '1.2.3.1.1.01.03' and mon['vidaUtil'] == 15 and mon['residual'] == 20, 'valor e conta gravados: %s %s' % (mon['valor'], mon['classe']))
    check(mon['tombo'].startswith('PAT-') and mon['tombo'].endswith('-00002'), 'tombo segue o prefixo do órgão: %s' % mon['tombo'])
    check(dados['config']['entNome'] == '', 'nenhum nome de pessoa vem pronto no código')
    # ficha e depreciação
    pg.fill('#buscaGlobal', mon['tombo']); pg.press('#buscaGlobal', 'Enter'); pg.wait_for_timeout(300)
    ficha = pg.inner_text('#corpoFicha').replace('\xa0',' ')
    check('R$ 1.555,56' in ficha and 'R$ 8.444,44' in ficha, 'depreciação acumulada 1.555,56 e líquido 8.444,44 (35 de 180 meses)')
    pg.click('#modalFicha .modal-pe button:has-text("Fechar")')

    # sem valor -> pendência
    pg.click('button.btn.pri:has-text("Novo bem")')
    pg.fill('#bNome', 'Cadeira de rodas'); pg.select_option('#bLocal', U1); pg.fill('#bQtd', '3')
    check(pg.is_disabled('#bSerie'), 'nº de série desabilitado no cadastro em lote')
    pg.click('#btnSalvarBem'); pg.wait_for_timeout(400)
    kp = pg.inner_text('#kpis').replace('\xa0',' ').lower()
    check('cadastro incompleto' in kp, 'KPI de cadastro incompleto aparece para bens sem valor')
    check('valor contábil líquido' in kp and '8.444,44' in kp, 'KPI de valor contábil líquido')

    # valor inválido
    pg.click('button.btn.pri:has-text("Novo bem")')
    pg.fill('#bNome', 'Teste'); pg.select_option('#bLocal', U1); pg.fill('#bValor', 'abc')
    pg.click('#btnSalvarBem'); pg.wait_for_timeout(200)
    check(pg.evaluate("document.getElementById('modalBem').classList.contains('on')"), 'valor inválido não salva')
    pg.evaluate("fechar('modalBem', true)")

    # situação "Baixado" não aparece na edição
    pg.evaluate("abrirBem(%s)" % json.dumps(mon['id']))
    opts = pg.evaluate("Array.from(document.querySelectorAll('#bSituacao option')).map(o=>o.value)")
    check('Baixado' not in opts and 'Não localizado' not in opts, 'edição não permite marcar como Baixado (%s)' % opts)
    pg.evaluate("fechar('modalBem', true)")

    # ---------- 4. movimentações ----------
    pg.evaluate("verFicha(%s)" % json.dumps(mon['id'])); pg.wait_for_timeout(200)
    pg.click('#modalFicha button:has-text("Registrar movimentação")')
    pg.select_option('#mvTipo', 'transferencia')
    pg.select_option('#mvLocal', U2)
    pg.click('#modalMov button:has-text("Registrar")'); pg.wait_for_timeout(200)
    check(pg.evaluate("document.getElementById('modalMov').classList.contains('on')"), 'transferência sem documento é recusada')
    pg.fill('#mvDoc', 'Memorando 12/2026')
    pg.click('#modalMov button:has-text("Registrar")'); pg.wait_for_timeout(300)
    check(not pg.evaluate("document.getElementById('modalMov').classList.contains('on')"), 'transferência com documento é registrada')
    pg.evaluate("fechar('modalFicha')")
    # reavaliação
    pg.evaluate("verFicha(%s)" % json.dumps(mon['id'])); pg.click('#modalFicha button:has-text("Registrar movimentação")')
    pg.select_option('#mvTipo', 'reavaliacao'); pg.fill('#mvValor', '9.000,00'); pg.fill('#mvVida', '12'); pg.fill('#mvDoc', 'Laudo 3/2026')
    pg.click('#modalMov button:has-text("Registrar")'); pg.wait_for_timeout(300)
    ficha = pg.inner_text('#corpoFicha').replace('\xa0',' ')
    check('reavaliado para R$ 9.000,00' in ficha, 'reavaliação registrada na ficha')
    pg.evaluate("fechar('modalFicha')")

    # ---------- 5. senha + backup cifrado ----------
    pg.evaluate("irPara('config')"); pg.wait_for_timeout(300)
    check('Defina a senha dos backups' in pg.inner_text('#boxSenha'), 'aviso para definir senha aparece')
    pg.fill('#cfEncNome', 'Encarregado Teste'); pg.fill('#cfEncContato', 'lgpd@exemplo.gov.br')
    pg.click('#pg-config .card:has-text("Privacidade e LGPD") button:has-text("Salvar")'); pg.wait_for_timeout(200)
    pg.click('#boxSenha button:has-text("Definir senha")')
    pg.fill('#senha1', 'curta'); pg.fill('#senha2', 'curta'); pg.click('#btnSenhaOk'); pg.wait_for_timeout(200)
    check(pg.evaluate("document.getElementById('modalSenha').classList.contains('on')"), 'senha curta é recusada')
    SENHA = 'Patrimonio#2026 ok'
    pg.fill('#senha1', SENHA); pg.fill('#senha2', SENHA); pg.click('#btnSenhaOk'); pg.wait_for_timeout(2500)
    check('protegidos com senha' in pg.inner_text('#boxSenha'), 'senha definida')
    guardado = pg.evaluate("""()=>new Promise(r=>{ var q=indexedDB.open('patrim'); q.onsuccess=()=>{ var g=q.result.transaction('kv').objectStore('kv').get('chaveBackup'); g.onsuccess=()=>{ var k=g.result; r({tipo: k.chave.constructor.name, extraivel: k.chave.extractable, temSenha: JSON.stringify(Object.keys(k))}); }; }; })""")
    check(guardado['tipo'] == 'CryptoKey' and guardado['extraivel'] is False and 'senha' not in guardado['temSenha'], 'só a chave não exportável fica guardada, sem a senha: %s' % guardado)
    with pg.expect_download() as dl:
        pg.click('#pg-config button:has-text("Baixar backup agora")')
    caminho = dl.value.path(); txt = open(caminho, encoding='utf-8').read()
    env = json.loads(txt)
    check(env.get('formato') == 'patrim-cifrado' and 'Maria Teste' not in txt and 'Monitor' not in txt, 'backup baixado sai cifrado, sem nomes legíveis')
    BKP = os.path.join(perfil, 'backup_cifrado.json'); shutil.copy(caminho, BKP)

    # restaurar com senha errada e certa
    pg.set_input_files('#arqBackup', BKP); pg.wait_for_timeout(300)
    check(pg.evaluate("document.getElementById('confCampo').type") == 'password', 'campo da senha de restauração é do tipo senha')
    pg.fill('#confCampo', 'errada123456'); pg.click('#confBtn'); pg.wait_for_timeout(2500)
    check('Senha errada' in pg.inner_text('#toasts'), 'senha errada não abre o backup')
    pg.set_input_files('#arqBackup', BKP); pg.wait_for_timeout(300)
    pg.fill('#confCampo', SENHA); pg.click('#confBtn'); pg.wait_for_timeout(2500)
    check(pg.evaluate("document.getElementById('modalConfirma').classList.contains('on')") and 'Restaurar backup' in pg.inner_text('#confTitulo'), 'senha certa abre o backup e pede confirmação para restaurar')
    pg.click('#confBtn'); pg.wait_for_timeout(600)
    check('Backup restaurado' in pg.inner_text('#toasts'), 'restauração concluída')

    # ---------- 6. baixa ----------
    pg.evaluate("verFicha(%s)" % json.dumps(mon['id'])); pg.click('#modalFicha button:has-text("Registrar movimentação")')
    pg.select_option('#mvTipo', 'baixa'); pg.select_option('#mvMotivo', 'inutilizacao'); pg.fill('#mvDoc', 'Proc. 45/2026')
    pg.click('#modalMov button:has-text("Registrar")'); pg.wait_for_timeout(200)
    check(not pg.evaluate("document.getElementById('modalConfirma').classList.contains('on')"), 'baixa sem classificação é recusada')
    pg.select_option('#mvClasseInserv', 'irrecuperavel')
    pg.click('#modalMov button:has-text("Registrar")'); pg.wait_for_timeout(200)
    check(pg.evaluate("document.getElementById('modalConfirma').classList.contains('on')"), 'baixa pede confirmação')
    pg.click('#confBtn'); pg.wait_for_timeout(400)
    ficha = pg.inner_text('#corpoFicha').replace('\xa0',' ')
    check('Baixado' in ficha and 'Proc. 45/2026' in ficha, 'baixa registrada com processo')
    pg.evaluate("fechar('modalFicha')")

    # ---------- 7. termo com valores ----------
    pg.evaluate("irPara('termos')"); pg.wait_for_timeout(300)
    pg.select_option('#docFiltro', U1); pg.wait_for_timeout(300)
    prev = pg.inner_text('#prevDocumento')
    check('VALOR (R$)' in prev.upper() and 'Lei nº 13.709/2018' in prev and 'Encarregado Teste' in prev, 'termo mostra coluna de valor e nota LGPD com encarregado')

    # ---------- 8. inventário ----------
    pg.select_option('#docTipo', 'inv'); pg.wait_for_timeout(200)
    pg.select_option('#docFiltro', U1); pg.wait_for_timeout(200)
    check(pg.is_visible('#btnRegInv') and pg.is_visible('#docComissao'), 'inventário mostra comissão e botão de registrar resultado')
    pg.fill('#docComissao', 'Ana Lima; Assistente\nBeto Reis; Agente'); pg.wait_for_timeout(200)
    check('Ana Lima' in pg.inner_text('#prevDocumento'), 'comissão assina a folha de inventário')
    pg.click('#btnRegInv'); pg.wait_for_timeout(300)
    n = pg.evaluate("document.querySelectorAll('#tabInvent tbody tr').length")
    pg.evaluate("invMarcarTodos('sim')")
    pg.select_option('#tabInvent tbody tr:first-child .inv-enc', 'nao')
    pg.click('#modalInvent button:has-text("Registrar conferência")'); pg.wait_for_timeout(200)
    pg.click('#confBtn'); pg.wait_for_timeout(500)
    dados = pg.evaluate(LER_DB)
    naoloc = [x for x in dados['bens'] if x['situacao'] == 'Não localizado']
    check(len(dados['inventarios']) == 1 and len(naoloc) == 1 and len(dados['inventarios'][0]['itens']) == n, 'inventário registrado (%d itens, 1 não localizado)' % n)
    check(all(x.get('ultimaConferencia') for x in dados['bens'] if x['localId']==U1 and x['situacao']!='Baixado'), 'bens conferidos ganham data da última conferência')

    # ---------- 9. resumo contábil e relatório do titular ----------
    pg.evaluate("irPara('bens')"); pg.wait_for_timeout(200)
    pg.click('button:has-text("Resumo para a contabilidade")'); pg.wait_for_timeout(300)
    imp = pg.inner_text('#areaImpressao')
    check('Resumo do Ativo Imobilizado' in imp and 'Sem conta contábil' in imp and 'Proc. 45/2026' in imp, 'resumo contábil por conta, com pendências e baixa do ano')
    check('Baixas registradas' in imp, 'resumo lista as baixas do ano')
    pg.evaluate("irPara('cadastros')"); pg.wait_for_timeout(200)
    pg.evaluate("abrirPessoa(%s)" % json.dumps(PID)); pg.wait_for_timeout(200)
    pg.click('#btnTitular'); pg.wait_for_timeout(300)
    imp = pg.inner_text('#areaImpressao')
    check('Relatório de dados pessoais' in imp and 'Maria Teste' in imp, 'relatório do titular gerado')
    pg.evaluate("fechar('modalPessoa', true)")

    # ---------- 10. privacidade, CSV, livro ----------
    pg.evaluate("abrirPrivacidade()"); pg.wait_for_timeout(200)
    check('Encarregado Teste' in pg.inner_text('#corpoPrivacidade') and 'art. 7º, II' in pg.inner_text('#corpoPrivacidade'), 'aviso de privacidade com base legal e encarregado')
    pg.evaluate("fechar('modalPrivacidade')")
    pg.evaluate("irPara('bens')")
    pg.evaluate("exportarCSV(true)"); pg.wait_for_timeout(200)
    check('dados pessoais' in pg.inner_text('#confTitulo'), 'exportar planilha avisa sobre dados pessoais')
    with pg.expect_download() as dl:
        pg.click('#confBtn')
    csv = open(dl.value.path(), encoding='utf-8-sig').read()
    check('Conta contábil' in csv and 'Depreciação acumulada' in csv and 'Processo da baixa' in csv, 'planilha traz colunas contábeis')
    pg.evaluate("irPara('livro')"); pg.wait_for_timeout(800)
    lv = pg.inner_text('#prevLivro')
    check('VALOR (R$)' in lv.upper() and 'valor de incorporação somado' in lv, 'livro de registro com valor e total')

    check(pg.evaluate("Object.keys(localStorage).length") == 0, 'no fim, localStorage continua vazio')
    reais = [c for c in consola if 'PAGEERROR' in c or c.startswith('error')]
    check(not reais, 'sem erros de JavaScript no console %s' % reais[:5])
    ctx.close()
    shutil.rmtree(perfil, ignore_errors=True)

print('\n%d ok, %d falhas' % (len(ok), len(erros)))
for e in erros: print('  - ' + e)
sys.exit(1 if erros else 0)
