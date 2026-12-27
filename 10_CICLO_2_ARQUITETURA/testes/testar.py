"""Executa os casos em Claude Code (linha de comando).
Uso: python testar.py <condicao> <modelo> <pasta_saida> [casos separados por virgula]
condicao: sem | nucleo | completa      variavel CLAUDE_BIN: caminho do executavel"""
import json,os,sys,subprocess,time
from concurrent.futures import ThreadPoolExecutor
AQUI=os.path.dirname(os.path.abspath(__file__))
SK=os.environ.get('SKILL_DIR') or os.path.normpath(os.path.join(AQUI,'..','..','human-centered-design-intelligence'))
cond,modelo,saida=sys.argv[1:4]
casos=json.load(open(os.path.join(AQUI,'casos.json'),encoding='utf8'))['casos']
if len(sys.argv)>4: casos={k:v for k,v in casos.items() if k in sys.argv[4].split(',')}
os.makedirs(saida,exist_ok=True)
base='Você ajuda pessoas a planejar interfaces digitais. Responda em português.'
if cond!='sem':
    s=open(os.path.join(SK,'SKILL.md'),encoding='utf8').read()
    base+='\n\nA skill abaixo está ativa. Siga-a.\nPasta da skill: '+SK.replace('\\','/')+'\n\n'+s
    if cond=='nucleo': base+='\n\nNesta instalação os arquivos de references/ não estão disponíveis.'
def um(k):
    cmd=[os.environ.get('CLAUDE_BIN','claude'),'-p',casos[k]['pedido'],'--model',modelo,'--safe-mode','--strict-mcp-config','--no-session-persistence','--system-prompt',base,'--output-format','stream-json','--verbose','--tools','Read' if cond=='completa' else '']
    if cond=='completa': cmd+=['--add-dir',SK,'--allowedTools','Read']
    t=time.time(); r=subprocess.run(cmd,capture_output=True,stdin=subprocess.DEVNULL,cwd=os.path.abspath(saida),timeout=280)
    lidos,res=[],{}
    for l in r.stdout.decode('utf8','ignore').splitlines():
        try:e=json.loads(l)
        except ValueError: continue
        if e.get('type')=='assistant':
            for c in e['message']['content']:
                if c.get('type')=='tool_use': lidos.append(os.path.basename(str(c['input'].get('file_path','?'))))
        if e.get('type')=='result': res=e
    u=res.get('usage',{})
    d=dict(caso=k,cond=cond,modelo=modelo,lidos=lidos,seg=round(time.time()-t),entrada=u.get('input_tokens',0)+u.get('cache_creation_input_tokens',0)+u.get('cache_read_input_tokens',0),saida=u.get('output_tokens'),custo=res.get('total_cost_usd'),resposta=res.get('result') or 'ERRO '+r.stderr.decode('utf8','ignore')[:300])
    json.dump(d,open(os.path.join(saida,f'{k}.{cond}.{modelo}.json'),'w',encoding='utf8'),ensure_ascii=False,indent=1)
    print(k,cond,'lidos',lidos,d['seg'],'s entrada',d['entrada'],'saida',d['saida'],flush=True)
with ThreadPoolExecutor(3) as p: list(p.map(um,casos))
