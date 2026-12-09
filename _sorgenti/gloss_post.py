# Note di glossario: avvolge la prima comparsa di ogni termine nell'ordine di lettura (canon e Legends)
import re,json
P='/home/claude/cronache/index.html'
s=open(P).read()
G=json.load(open('/home/claude/build/glossario.json'))
TERMS=json.load(open('/home/claude/build/glossario_termini.json'))  # key -> regex
v0=s.index('const VOLS=['); v1=s.index("{id:'vecchia'",v0); v2=s.index("{id:'",v1+5)
order=[(m.group(1),bool(m.group(2))) for m in re.finditer(r"\[[^\[\]]*?(?:'(?:[^'\\]|\\.)*'|\"[^\"]*\"),'([a-z0-9-]+)'(,1)?\]",s[v0:v2])]
def body_span(sl):
    m=re.search(r'<div class="body" data-ch="%s">'%re.escape(sl),s)
    if not m: return None
    b=m.end(); e=s.index('<div class="oob">',b); return b,e
SKIP=('a','h2','h3','blockquote','span')
def find_occ(html,rx,want_canon):
    # returns (start,end) of first match in text nodes inside <p>, not inside skipped tags; respects lgonly
    pos=0; stack=[]
    for m in re.finditer(r'<(/?)([a-z0-9]+)([^>]*)>|([^<]+)',html):
        if m.group(4) is None:
            tag=m.group(2); attrs=m.group(3) or ''
            if m.group(1):
                for k in range(len(stack)-1,-1,-1):
                    if stack[k][0]==tag: del stack[k:]; break
            elif tag not in ('br','img','hr'):
                stack.append((tag,attrs))
            continue
        txt=m.group(4)
        tags=[t for t,_ in stack]
        if 'p' not in tags: continue
        if any(t in SKIP for t in tags): continue
        if want_canon and any('lgonly' in a for _,a in stack): continue
        if not want_canon and any('nolg' in a for _,a in stack): continue
        mm=re.search(rx,txt)
        if mm: return m.start(4)+mm.start(), m.start(4)+mm.end()
    return None
edits={}
for key,rx in TERMS.items():
    rx=r'(?<![\w-])'+rx+r'(?![\w-])'
    for want_canon in (True,False):
        for sl,lg in order:
            if want_canon and lg: continue
            sp=body_span(sl)
            if not sp: continue
            if f'data-n="{key}"' in s[sp[0]:sp[1]]: break
            o=find_occ(s[sp[0]:sp[1]],rx,want_canon)
            if o:
                edits[(sp[0]+o[0],sp[0]+o[1])]=key; break
for (a,b),key in sorted(edits.items(),reverse=True):
    s=s[:a]+f'<span class="nm" data-n="{key}">'+s[a:b]+'</span>'+s[b:]
open(P,'w').write(s); print('glossario:',len(edits))

# traduzioni verificate (traduzioni.tsv)
exec(open('/home/claude/build/trad_post.py').read())
exec(open('/home/claude/build/rev_post.py').read())
exec(open('/home/claude/build/area_clip.py').read())
exec(open('/home/claude/build/scaffold_post.py').read())
import subprocess; subprocess.run(['python3','/home/claude/build/final_post.py'],check=True)
subprocess.run(['python3','/home/claude/build/riordino_post.py'],check=True)
subprocess.run(['python3','/home/claude/build/fill_gaps.py'],check=True)
subprocess.run(['python3','/home/claude/build/centr_post.py'],check=True)
subprocess.run(['python3','/home/claude/build/mand_post.py'],check=True)
subprocess.run(['python3','/home/claude/build/edit_post.py'],check=True)
subprocess.run(['python3','/home/claude/build/ritocchi_post.py'],check=True)
