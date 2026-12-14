# Rimette nella pagina base i testi rivisti in /home/claude/rev/vol*/ e controlla la marcatura.
# uso: python3 unisci.py [base_in] [base_out] [vol...]
import re,json,sys,glob,html.parser
BASE=sys.argv[1] if len(sys.argv)>1 else '/home/claude/rev/base_pre_revisione.html'
OUT=sys.argv[2] if len(sys.argv)>2 else '/home/claude/rev/base_rivista.html'
VOLS=sys.argv[3:] or sorted(glob.glob('/home/claude/rev/vol*'))
s=open(BASE).read()
j=s.index('const PL={');_b=s[j:s.index('};',j)]
PLID={a or b for a,b in re.findall(r"(?:'([a-z0-9-]+)'|\b([a-z][a-z0-9]*)):\[\"",_b)}|set(re.findall(r"PL\['([a-z0-9-]+)'\]=",s))
for _f in ('/home/claude/build/pl_prologo.json','/home/claude/build/pl_vol1.json'):
    try: PLID|=set(json.load(open(_f)))
    except FileNotFoundError: pass
GLID=set(json.loads(re.search(r'const GLOSS=(\{.*?\});\n',s,re.S).group(1)).keys()) if re.search(r'const GLOSS=(\{.*?\});\n',s,re.S) else set()
class Chk(html.parser.HTMLParser):
    VOID={'br','img','hr','meta','link','input','wbr'}
    def __init__(s):super().__init__();s.st=[];s.err=[]
    def handle_starttag(s,t,a):
        if t not in s.VOID: s.st.append(t)
    def handle_endtag(s,t):
        if t in s.VOID: return
        if not s.st or s.st[-1]!=t: s.err.append(f'chiusura </{t}> inattesa (aperti: {s.st[-3:]})')
        else: s.st.pop()
def check(ch,testo,fonti,note):
    e=[]
    for t,lab in ((testo,'testo'),(fonti,'fonti')):
        c=Chk();c.feed(t);c.close()
        if c.err or c.st: e.append(f'{lab}: {c.err[:2]} aperti {c.st[-3:]}')
    for p in re.findall(r'data-p="([^"]+)"',testo):
        if p not in PLID: e.append(f'luogo sconosciuto {p}')
    for n in re.findall(r'data-n="([^"]+)"',testo):
        if n not in note and n not in GLID: e.append(f'nota mancante {n}')
    if testo.count('class="first"')!=1: e.append(f'p.first x{testo.count(chr(34)+"first"+chr(34))}')
    return e
NOTEJS={}
errs={};stat=[]
for v in VOLS:
    for fn in sorted(glob.glob(v+'/[0-9]*_*.html')):
        x=open(fn).read()
        ch=re.search(r'capitolo: ([a-z0-9-]+)',x).group(1)
        g=lambda t:re.search(f'<{t}>(.*?)</{t}>',x,re.S).group(1)
        pres,testo,fonti=g('pres'),g('testo'),g('fonti')
        try: note=json.loads(g('note'))
        except Exception as ex: errs.setdefault(ch,[]).append(f'note JSON: {ex}');continue
        e=check(ch,testo,fonti,note)
        if e: errs[ch]=e;continue
        k=s.index(f'<section class="view" id="v-{ch}"');kend=s.index('</section>',k)
        sec=s[k:kend]
        old=len(re.sub('<[^>]+>',' ',re.search(r'<div class="body" data-ch="[^"]+">(.*?)\n\s*<div class="oob">',sec,re.S).group(1)).split())
        sec=re.sub(r'<p class="pres">.*?</p>',lambda m:f'<p class="pres">{pres}</p>',sec,count=1,flags=re.S)
        sec=re.sub(r'(<div class="body" data-ch="[^"]+">)(.*?)(\n\s*<div class="oob">)',lambda m:m.group(1)+testo.rstrip()+'\n'+m.group(3),sec,count=1,flags=re.S)
        sec=re.sub(r'(<h3>Fonte</h3>)(.*?)(</div>\s*<div class="pager">)',lambda m:m.group(1)+fonti.strip()+'\n    '+m.group(3),sec,count=1,flags=re.S)
        w=len(re.sub('<[^>]+>',' ',testo).split())
        sec=re.sub(r'(<dt>Lettura</dt><dd>)\d+ minut[oi](</dd>)',lambda m:m.group(1)+(f'{max(1,round(w/200))} minuti' if round(w/200)!=1 else '1 minuto')+m.group(2),sec,count=1)
        s=s[:k]+sec+s[kend:]
        NOTEJS[ch]=note;stat.append((ch,old,w))
# note a margine
j=s.index('const NOTE={')
for ch,note in NOTEJS.items():
    m=re.search(r"'"+re.escape(ch)+r"':\{",s[j:])
    blob=json.dumps(note,ensure_ascii=False)
    if not m:
        s=s[:j+12]+f"  '{ch}':{blob},"+s[j+12:];continue
    st=j+m.end()-1;depth=0;i=st
    while True:
        c=s[i]
        if c=='"':
            i+=1
            while s[i]!='"':
                if s[i]=='\\': i+=1
                i+=1
        elif c=='{': depth+=1
        elif c=='}':
            depth-=1
            if depth==0: break
        i+=1
    s=s[:st]+blob+s[i+1:]
open(OUT,'w').write(s)
print('capitoli uniti',len(stat),'parole',sum(a for _,a,_ in stat),'->',sum(b for *_,b in stat))
for ch,e in errs.items(): print('ERRORE',ch,e[:4])
