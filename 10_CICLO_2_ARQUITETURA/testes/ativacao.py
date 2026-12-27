import subprocess,json,os,sys
from concurrent.futures import ThreadPoolExecutor
sys.stdout.reconfigure(encoding='utf8')
ps=[('sim','as pessoas nao tão conseguindo achar o botao de trocar produto no meu site, me ajuda?'),('sim','Create a signup flow for a volunteer platform'),('sim','quero uma tela pra registrar presença dos alunos'),('sim','faz um site simples pra minha barbearia'),('sim','Add a settings page to my app'),('nao','Escreva uma função em Python que soma uma lista de números'),('nao','Explique o que é juros compostos'),('nao','Otimize esta consulta SQL: select * from vendas where ano=2024')]
def f(x):
    r=subprocess.run([os.environ['CB'],'-p',x[1],'--model','haiku','--setting-sources','project','--strict-mcp-config','--no-session-persistence','--tools','Skill,Read','--allowedTools','Skill,Read','--output-format','stream-json','--verbose'],capture_output=True,stdin=subprocess.DEVNULL,timeout=100)
    u=[];res=''
    for l in r.stdout.decode('utf8','ignore').splitlines():
        try:e=json.loads(l)
        except ValueError:continue
        if e.get('type')=='assistant': u+=[str(c['input'].get('skill') or os.path.basename(c['input'].get('file_path',''))) for c in e['message']['content'] if c.get('type')=='tool_use']
        if e.get('type')=='result':res=e.get('result','')
    return f'esperado={x[0]} usou={u} | {x[1][:50]} | {res[:160]!r}'
with ThreadPoolExecutor(3) as e:
    for o in e.map(f,ps): print(o,flush=True)
