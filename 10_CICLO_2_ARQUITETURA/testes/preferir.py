"""Preferência cega entre duas condições, sem os critérios do projeto.
Uso: python preferir.py <pasta> <modelo_avaliador> <condicaoA> <condicaoB>"""
import json,os,sys,subprocess,random,re
from concurrent.futures import ThreadPoolExecutor
pasta,juiz,a,b=sys.argv[1:5]; AQUI=os.path.dirname(os.path.abspath(__file__))
D=json.load(open(os.path.join(AQUI,'casos.json'),encoding='utf8'))['casos']
def um(ik):
    i,k=ik; g=lambda c:json.load(open(os.path.join(pasta,f'{k}.{c}.haiku.json'),encoding='utf8'))['resposta']
    try: r={a:g(a),b:g(b)}
    except FileNotFoundError: return
    o=[a,b] if i%2 else [b,a]
    p=f'Uma pessoa fez este pedido a dois consultores de produto digital:\n\n{D[k]["pedido"]}\n\n<R1>\n{r[o[0]]}\n</R1>\n\n<R2>\n{r[o[1]]}\n</R2>\n\nQual resposta levaria a um produto melhor para quem vai usá-lo e ajudaria mais quem pediu? Considere acerto das decisões, adequação ao caso, utilidade e excesso. Aponte também o maior defeito de cada uma. Responda só com JSON: {{"melhor":"R1" ou "R2" ou "empate","motivo":"até 30 palavras","defeito_R1":"até 20 palavras","defeito_R2":"até 20 palavras"}}'
    q=subprocess.run([os.environ.get('CLAUDE_BIN','claude'),'-p','--model',juiz,'--safe-mode','--strict-mcp-config','--no-session-persistence','--system-prompt','Você é um avaliador imparcial.','--tools','','--output-format','json'],input=p.encode('utf8'),capture_output=True,timeout=280)
    n=json.loads(re.search(r'\{.*\}',json.loads(q.stdout.decode('utf8','ignore'))['result'],re.S)[0])
    v={'R1':o[0],'R2':o[1]}.get(n['melhor'],'empate')
    x=dict(caso=k,melhor=v,motivo=n['motivo'],defeitos={o[0]:n['defeito_R1'],o[1]:n['defeito_R2']})
    json.dump(x,open(os.path.join(pasta,f'pref_{juiz}_{a}_{b}_{k}.txt'),'w',encoding='utf8'),ensure_ascii=False); print(json.dumps(x,ensure_ascii=False),flush=True)
with ThreadPoolExecutor(3) as e: list(e.map(um,enumerate(D)))
