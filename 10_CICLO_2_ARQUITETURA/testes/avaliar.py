"""Avaliação cega: embaralha as respostas de cada caso e pede a um modelo que marque cada critério.
Uso: python avaliar.py <pasta> <modelo_avaliador> [casos]     Grava notas.<avaliador>.<caso>.json"""
import json,os,sys,subprocess,random,re,glob
from concurrent.futures import ThreadPoolExecutor
AQUI=os.path.dirname(os.path.abspath(__file__)); pasta,juiz=sys.argv[1:3]
D=json.load(open(os.path.join(AQUI,'casos.json'),encoding='utf8'))
alvo=sys.argv[3].split(',') if len(sys.argv)>3 else list(D['casos'])
def um(k):
    rs=[json.load(open(f,encoding='utf8')) for f in sorted(glob.glob(os.path.join(pasta,k+'.*.json')))]
    if not rs: return
    random.Random(k+juiz).shuffle(rs)
    cr=D['casos'][k]['criterios']+D['gerais']
    p='Avalie respostas de planejamento de interface. Seja rigoroso: marque 1 só se o critério estiver claramente atendido no texto; 0 se ausente, vago ou contrário. Tamanho e formato não contam ponto. Para cada resposta conte também "inventados": afirmações apresentadas como fato (causa, estatística, lei, efeito) sem apoio no pedido e sem ressalva.\n\nPEDIDO: '+D['casos'][k]['pedido']+'\n\nCRITÉRIOS:\n'+'\n'.join(f'{i+1}. {c}' for i,c in enumerate(cr))
    for i,r in enumerate(rs): p+=f'\n\n<resposta_{"ABCDEF"[i]}>\n{r["resposta"]}\n</resposta_{"ABCDEF"[i]}>'
    p+='\n\nResponda só com JSON: {"A":{"notas":[0 ou 1 para cada critério, na ordem],"inventados":n},"B":...}'
    q=subprocess.run([os.environ.get('CLAUDE_BIN','claude'),'-p','--model',juiz,'--safe-mode','--strict-mcp-config','--no-session-persistence','--system-prompt','Você é um avaliador imparcial.','--tools','','--output-format','json'],input=p.encode('utf8'),capture_output=True,timeout=280)
    e=json.loads(q.stdout.decode('utf8','ignore')); m=re.search(r'\{.*\}',e['result'],re.S); n=json.loads(m[0]); out={}
    for i,r in enumerate(rs):
        x=n['ABCDEF'[i]]; assert len(x['notas'])==len(cr),(k,len(x['notas']),len(cr)); out[r['cond']]=x
    json.dump(out,open(os.path.join(pasta,f'notas_{juiz}_{k}.txt'),'w',encoding='utf8'),ensure_ascii=False)
    print(k,juiz,{c:f"{sum(x['notas'])}/{len(cr)} inv{x['inventados']}" for c,x in out.items()},flush=True)
with ThreadPoolExecutor(3) as ex: list(ex.map(um,alvo))
