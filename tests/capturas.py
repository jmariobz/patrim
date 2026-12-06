"""Gera as imagens de docs/img com dados fictícios (Município Exemplo).
Uso: python3 tests/capturas.py   (CHROME=/caminho/do/chrome é opcional)"""
import json, os, tempfile, shutil, random, datetime
from playwright.sync_api import sync_playwright

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARQ = 'file://' + os.path.join(RAIZ, 'index.html')
IMG = os.path.join(RAIZ, 'docs', 'img')
CHROME = os.environ.get('CHROME')
os.makedirs(IMG, exist_ok=True)
random.seed(7)

def logo_svg(texto, cor):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="440" height="120" viewBox="0 0 440 120">'
            '<rect x="6" y="10" width="100" height="100" rx="22" fill="%s"/>'
            '<path d="M56 32 30 44v18c0 15 10 26 26 30 16-4 26-15 26-30V44z" fill="#fff"/>'
            '<text x="124" y="58" font-family="Arial" font-weight="700" font-size="30" fill="#1e293b">%s</text>'
            '<text x="124" y="92" font-family="Arial" font-size="20" fill="#475569">Município Exemplo · UF</text></svg>') % (cor, texto)

L = [('l1','Secretaria Municipal de Saúde (sede)','Sede do órgão','1234567'), ('l2','Almoxarifado Central','Almoxarifado',''),
     ('l3','Hospital Municipal','Hospital','2222222'), ('l4','UBS Centro','UBS — Unidade Básica de Saúde','7654321'),
     ('l5','UBS Vila Nova','UBS — Unidade Básica de Saúde','7654322'), ('l6','CAPS I','CAPS','3333333')]
P = [('p1','Ana Souza','Enfermeira','l4'), ('p2','Carlos Lima','Coordenador administrativo','l1'), ('p3','Beatriz Rocha','Diretora','l3')]
ITENS = [('Autoclave horizontal 21 L','Cristófoli','Vitale 21','1.2.3.1.1.01.03',12890.00,'l4','p1','Sala de esterilização'),
 ('Monitor multiparamétrico','Mindray','uMEC 10','1.2.3.1.1.01.03',18500.00,'l3','p3','Sala vermelha'),
 ('Cadeira odontológica completa','Gnatus','G3','1.2.3.1.1.01.03',24300.00,'l4','p1','Consultório odontológico'),
 ('Computador desktop','Dell','OptiPlex 3000','1.2.3.1.1.02.01',4350.00,'l1','p2','Recepção'),
 ('Impressora multifuncional laser','Brother','DCP-L5652','1.2.3.1.1.02.01',3190.00,'l1','p2','Administrativo'),
 ('Refrigerador para vacinas 280 L','Indrel','RVV 22D','1.2.3.1.1.01.03',16750.00,'l5','p1','Sala de vacina'),
 ('Mesa de escritório 1,20 m','Pandin','Linha Pratika','1.2.3.1.1.03.03',689.00,'l1','p2','Administrativo'),
 ('Cadeira giratória','Cavaletti','Start','1.2.3.1.1.03.03',845.00,'l1','p2','Administrativo'),
 ('Ar-condicionado split 12.000 BTU','Elgin','Eco Inverter','1.2.3.1.1.01.24',2790.00,'l6','p2','Sala de grupo'),
 ('Balança antropométrica adulto','Welmy','W200A','1.2.3.1.1.01.01',1480.00,'l5','p1','Triagem'),
 ('Detector fetal portátil','MedPej','DF-4001','1.2.3.1.1.01.03',690.00,'l5','p1','Consultório de enfermagem'),
 ('Notebook','Lenovo','IdeaPad 3','1.2.3.1.1.02.01',3890.00,'l2','p2','Almoxarifado')]
CL = {'1.2.3.1.1.01.03':(15,20), '1.2.3.1.1.02.01':(5,10), '1.2.3.1.1.03.03':(10,10), '1.2.3.1.1.01.24':(10,10), '1.2.3.1.1.01.01':(15,10)}
AQ = ['Doação — Ministério da Saúde','Compra / licitação','Emenda parlamentar','Convênio / repasse fundo a fundo']
bens, emit = [], []
for i, (nome, marca, mod, cl, val, loc, resp, setor) in enumerate(ITENS, 1):
    t = 'PAT-2026-%05d' % i; emit.append(t)
    d = datetime.date(2025, 3, 10) + datetime.timedelta(days=37 * i)
    bens.append({'id':'b%d' % i, 'tombo':t, 'nome':nome, 'descricao':'', 'marca':marca, 'modelo':mod, 'serie':'SN%07d' % random.randint(1, 9999999),
      'aquisicao':AQ[i % 4], 'documento':'NF %d' % (1000 + i * 13), 'fornecedor':'Fornecedor Exemplo Ltda.' if i % 4 else 'Ministério da Saúde',
      'classe':cl, 'valor':val, 'vidaUtil':CL[cl][0], 'residual':CL[cl][1], 'dataRec':d.isoformat(), 'localId':loc, 'setor':setor, 'respId':resp,
      'estado':'Novo' if i % 3 else 'Bom', 'situacao':'Em manutenção' if i == 9 else 'Em uso', 'obs':'', 'etiquetado':'sim' if i <= 8 else 'nao',
      'criadoEm':d.isoformat() + 'T10:00:00.000Z',
      'historico':[{'data':d.isoformat(), 'tipo':'Tombamento', 'texto':'Bem incorporado ao patrimônio sob o nº %s. Valor de incorporação: R$ %.2f.' % (t, val)}]})
db = {'versao':2, 'config':{'orgao':'Secretaria Municipal de Saúde', 'sigla':'SMS', 'municipio':'Município Exemplo / UF', 'cnpj':'00.000.000/0001-00',
      'prefeitura':'Prefeitura Municipal de Município Exemplo', 'setor':'Setor de Patrimônio', 'endereco':'Rua Exemplo, 100, Centro',
      'logoPref':'', 'logoSaude':'', 'prefixo':'PAT', 'usarAno':'sim', 'digitos':5, 'seq':13, 'sep':'-', 'entNome':'Carlos Lima', 'entCargo':'Coordenador administrativo',
      'encNome':'Encarregado de Dados', 'encContato':'lgpd@exemplo.gov.br', 'lembrete':'nao'},
      'locais':[{'id':a, 'nome':b, 'tipo':c, 'cnes':d, 'respId':''} for a, b, c, d in L],
      'pessoas':[{'id':a, 'nome':b, 'cargo':c, 'localId':d} for a, b, c, d in P],
      'bens':bens, 'termos':[], 'log':[], 'emitidos':emit, 'inventarios':[]}
db['locais'][3]['respId'] = 'p1'

with sync_playwright() as p:
    perfil = tempfile.mkdtemp(prefix='patrim_capt_')
    opc = {'headless':True, 'viewport':{'width':1366, 'height':820}, 'device_scale_factor':1.5, 'locale':'pt-BR'}
    if CHROME: opc['executable_path'] = CHROME
    ctx = p.chromium.launch_persistent_context(perfil, **opc)
    ctx.add_init_script("window.print = function(){};")
    pg = ctx.new_page()
    pg.goto(ARQ); pg.wait_for_timeout(900)
    pg.fill('#inOrgao', 'Secretaria Municipal de Saúde'); pg.fill('#inSigla', 'SMS')
    pg.fill('#inPrefeitura', 'Prefeitura Municipal de Município Exemplo'); pg.fill('#inMunicipio', 'Município Exemplo / UF')
    pg.fill('#inUnidades', 'Secretaria Municipal de Saúde (sede); 1234567\nAlmoxarifado Central\nUBS Centro; 7654321\nHospital Municipal; 2222222')
    pg.screenshot(path=os.path.join(IMG, 'primeira-configuracao.png'))
    # carrega os dados fictícios como um backup
    arq = os.path.join(perfil, 'exemplo.json'); json.dump(db, open(arq, 'w', encoding='utf-8'), ensure_ascii=False)
    pg.set_input_files('#arqBackup', arq); pg.wait_for_timeout(300); pg.click('#confBtn'); pg.wait_for_timeout(900)
    # logotipos fictícios
    for campo, txt, cor in [('#cfLogoPref', 'Prefeitura', '#0f766e'), ('#cfLogoSaude', 'Saúde', '#0369a1')]:
        svg = os.path.join(perfil, campo[1:] + '.svg'); open(svg, 'w').write(logo_svg(txt, cor))
        pg.evaluate("irPara('config')"); pg.set_input_files(campo, svg); pg.wait_for_timeout(500)
    pg.evaluate("document.querySelectorAll('#toasts .toast').forEach(t=>t.remove())")
    pg.evaluate("irPara('bens')"); pg.wait_for_timeout(500)
    pg.screenshot(path=os.path.join(IMG, 'bens.png'))
    pg.evaluate("abrirBem('b2')"); pg.wait_for_timeout(300)
    pg.evaluate("document.querySelector('#modalBem .modal-corpo').scrollTop = 260"); pg.wait_for_timeout(200)
    pg.screenshot(path=os.path.join(IMG, 'cadastro.png'))
    pg.evaluate("fechar('modalBem', true)")
    pg.evaluate("verFicha('b1')"); pg.wait_for_timeout(300)
    pg.screenshot(path=os.path.join(IMG, 'ficha.png'))
    pg.evaluate("fechar('modalFicha')")
    pg.evaluate("irPara('adesivos')"); pg.select_option('#etqFonte', 'todos'); pg.wait_for_timeout(600)
    pg.locator('#prevEtiquetas').scroll_into_view_if_needed(); pg.wait_for_timeout(200)
    pg.screenshot(path=os.path.join(IMG, 'etiquetas.png'))
    pg.evaluate("irPara('termos')"); pg.wait_for_timeout(200)
    pg.select_option('#docFiltro', 'l4'); pg.select_option('#docResp', 'p1'); pg.wait_for_timeout(500)
    pg.select_option('#docZoom', '1'); pg.wait_for_timeout(300)
    pg.locator('#prevDocumento .folha').screenshot(path=os.path.join(IMG, 'termo.png'))
    pg.select_option('#docTipo', 'inv'); pg.wait_for_timeout(200); pg.select_option('#docFiltro', 'l5'); pg.wait_for_timeout(200)
    pg.click('#btnRegInv'); pg.wait_for_timeout(200)
    sels = pg.locator('#tabInvent .inv-enc'); sels.nth(0).select_option('sim'); sels.nth(1).select_option('sim'); sels.nth(2).select_option('nao')
    pg.screenshot(path=os.path.join(IMG, 'inventario.png'))
    pg.evaluate("fechar('modalInvent')")
    pg.evaluate("irPara('livro')"); pg.wait_for_timeout(900); pg.select_option('#lvZoom', '1'); pg.wait_for_timeout(300)
    pg.locator('#prevLivro .folha').nth(2).screenshot(path=os.path.join(IMG, 'livro.png'))
    pg.evaluate("abrirPrivacidade()"); pg.wait_for_timeout(300)
    pg.screenshot(path=os.path.join(IMG, 'privacidade.png'))
    ctx.close(); shutil.rmtree(perfil, ignore_errors=True)
print('capturas em', IMG)
