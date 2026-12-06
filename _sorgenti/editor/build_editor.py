import json,re
s=open('/home/claude/cronache/index.html').read()
a=s.index('const AREAS=')+len('const AREAS=');A,_=json.JSONDecoder().raw_decode(s[a:])
for m in re.finditer(r'Object\.assign\(AREAS,',s):
    o,_=json.JSONDecoder().raw_decode(s[m.end():]); A.update(o)
mi=s.index('const MAPS={'); me=s.index('\n};',mi)
use={}; co={}
for l in s[mi:me].split('\n'):
    m=re.match(r" '?([\w-]+)'?:\{(.*)",l)
    if not m: continue
    for grp in re.findall(r"ar:\[([^\]]*)\]",m.group(2)):
        ks={k.split('_')[0] for k in re.findall(r"'([\w-]+)'",grp)}
        ks={k for k in ks if k in A}
        for k in ks:
            use.setdefault(k,set()).add(m.group(1)); co.setdefault(k,set()).update(ks-{k})
def norm(p):
    d=0;x=p
    while isinstance(x,list): x=x[0];d+=1
    return [p] if d==2 else p
AR={k:{'n':A[k]['name'],'c':A[k]['col'],'p':norm(A[k]['poly']),'u':sorted(use[k]),'o':sorted(co.get(k,[]))} for k in use}
i=s.index('const REG=')+len('const REG='); j=s.index(';',i); REG=json.loads(s[i:j])
S=json.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/core.json'))['systems']
SY=[[x['name'],round(x['x'],1),round(x['y'],1)] for x in S]
t=open('/home/claude/build/editor/editor.tpl.html').read()
t=t.replace('/*DATA*/','const AR='+json.dumps(AR,ensure_ascii=False,separators=(',',':'))+';const REG='+json.dumps({k:REG[k] for k in ['deep','core','col','inn','exp','mid','outer']},separators=(',',':'))+';const SY='+json.dumps(SY,ensure_ascii=False,separators=(',',':'))+';')
open('/home/claude/build/editor/editor.html','w').write(t)
print(len(AR),len(t))
