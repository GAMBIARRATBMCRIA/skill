"""Gera os mockups com Claude Haiku. Uso: python gerar.py <sem|com> <pasta_de_trabalho> [outro_pedido.txt]. Requer CLAUDE_BIN."""
import os,sys,json,subprocess,time
A=os.path.dirname(os.path.abspath(__file__)); cond,saida=sys.argv[1:3]
SK=os.path.normpath(os.path.join(A,'..','..','human-centered-design-intelligence'))
L=lambda *p:open(os.path.join(*p),encoding='utf8').read()
os.makedirs(saida,exist_ok=True)
p=L(sys.argv[3]) if len(sys.argv)>3 else L(A,'..','prompt_clinica.md')+L(A,'pedido_do_mockup.txt')
cmd=[os.environ['CLAUDE_BIN'],'-p','--model','haiku','--safe-mode','--strict-mcp-config','--no-session-persistence','--tools','Read,Write,Edit','--allowedTools','Read,Write,Edit','--permission-mode','acceptEdits','--output-format','stream-json','--verbose']
if cond=='com':
    f=os.path.join(saida,'..',os.path.basename(saida)+'_sistema.txt')
    open(f,'w',encoding='utf8').write('A skill abaixo está ativa. Siga-a.\nPasta da skill: '+SK.replace('\\','/')+'\n\n'+L(SK,'SKILL.md'))
    cmd+=['--append-system-prompt-file',f,'--add-dir',SK]
t=time.time(); r=subprocess.run(cmd,input=p.encode('utf8'),capture_output=True,cwd=saida)
open(os.path.join(saida,'..',os.path.basename(saida)+'_bruto.jsonl'),'wb').write(r.stdout)
usos,res=[],{}
for l in r.stdout.decode('utf8','ignore').splitlines():
    try:e=json.loads(l)
    except ValueError:continue
    if e.get('type')=='assistant': usos+=[c['name']+':'+os.path.basename(str(c['input'].get('file_path',''))) for c in e['message']['content'] if c.get('type')=='tool_use']
    if e.get('type')=='result':res=e
d=dict(cond=cond,usos=usos,seg=round(time.time()-t),custo=res.get('total_cost_usd'),saida=res.get('usage',{}).get('output_tokens'),modelos=list(res.get('modelUsage',{})),consumo=res.get('modelUsage'),turnos=res.get('num_turns'),explicacao=res.get('result') or r.stderr.decode('utf8','ignore')[:500])
json.dump(d,open(os.path.join(saida,'registro.json'),'w',encoding='utf8'),ensure_ascii=False,indent=1); print(json.dumps(d,ensure_ascii=False)[:1800])
