# Operazioni strutturali sui capitoli dopo unisci.py: rinomina e inserimento di capitoli nuovi.
# uso: python3 struttura.py base_in base_out
import re,json,sys,html
s=open(sys.argv[1]).read()

def rename(ch,new):
    global s
    q=json.dumps(new,ensure_ascii=False) if "'" in new else "'"+new+"'"
    T=r"(?:\"[^\"]*\"|'(?:[^'\\]|\\.)*')"
    s=re.sub(r"(\n '"+re.escape(ch)+r"':\{v:'[^']+',p:'[^']*',n:[^,]+,t:)"+T,lambda m:m.group(1)+q,s,count=1)
    s=re.sub(T+r"(,'"+re.escape(ch)+r"'[\],])",lambda m:q+m.group(1),s)
    k=s.index(f'id="v-{ch}"')
    sec_end=s.index('</section>',k)
    sec=s[k:sec_end]
    sec=re.sub(r'<h1>.*?</h1>',f'<h1>{new}</h1>',sec,count=1)
    sec=re.sub(r'<div class="aur">.*?</div>',f'<div class="aur">{new}</div>',sec,count=1)
    s=s[:k]+sec+s[sec_end:]
    s=re.sub(r'(data-s="'+re.escape(ch)+r'">\d*</data>)<b>[^<]*</b>',lambda m:m.group(1)+f'<b>{new}</b>',s)

def insert(after,new,f,date,watch):
    global s
    x=open(f).read()
    g=lambda t:re.search(f'<{t}>(.*?)</{t}>',x,re.S).group(1)
    title=re.search(r'titolo: ([^>]*?) -->',x).group(1).strip()
    luoghi=[a.strip() for a in re.search(r'luoghi: ([^>]*?) -->',x).group(1).split(',')]
    pres,testo,fonti,note=g('pres'),g('testo'),g('fonti'),json.loads(g('note'))
    # dizionario dei capitoli
    m=re.search(r"\n '"+re.escape(after)+r"':\{v:'([^']+)',p:'([^']*)',n:(\d+),t:[^\n]*\},",s)
    v,p,n=m.group(1),m.group(2),int(m.group(3))
    def bump(mm):
        return mm.group(1)+str(int(mm.group(2))+1)+mm.group(3)
    s=re.sub(r"(\n '[a-z0-9-]+':\{v:'"+v+r"',p:'[^']*',n:)(\d+)(,)",lambda mm: bump(mm) if int(mm.group(2))>n else mm.group(0),s)
    tq=json.dumps(title,ensure_ascii=False) if "'" in title else "'"+title+"'"
    s=s[:m.end()]+f"\n '{new}':{{v:'{v}',p:'{p}',n:{n+1},t:{tq}}},"+s[m.end():]
    # indice delle parti del volume
    a=s.index(f",'{after}']")
    vb=s.rfind("{id:'"+v+"'",0,a); ve=s.find("{id:",a)
    blk=s[vb:ve]
    blk=re.sub(r"\[(\d+),((?:\"[^\"]*\"|'(?:[^'\\]|\\.)*'),'[a-z0-9-]+')\]",lambda mm:f"[{int(mm.group(1))+1 if int(mm.group(1))>n else mm.group(1)},{mm.group(2)}]",blk)
    blk=blk.replace(f",'{after}']",f",'{after}'],[{n+1},{tq},'{new}']",1)
    s=s[:vb]+blk+s[ve:]
    # sezione html
    k=s.index(f'<section class="view" id="v-{after}"');ke=s.index('</section>',k)+len('</section>')
    sec=s[k:ke]
    nxt=re.search(r'<a class="nx[^"]*" href="#([a-z0-9-]+)">(.*?)</a>',sec,re.S)
    ns=sec.replace(f'id="v-{after}"',f'id="v-{new}"').replace(f'data-s="{after}">{n}</data>',f'data-s="{new}">{n+1}</data>')
    ns=ns.replace(f'data-map="{after}"',f'data-map="{new}"').replace(f'data-ch="{after}"',f'data-ch="{new}"').replace(f'data-watch="{after}"',f'data-watch="{new}"')
    ns=re.sub(r'<h1>.*?</h1>',f'<h1>{title}</h1>',ns,count=1)
    ns=re.sub(r'<div class="aur">.*?</div>',f'<div class="aur">{title}</div>',ns,count=1)
    ns=re.sub(r'<p class="pres">.*?</p>',lambda mm:f'<p class="pres">{pres}</p>',ns,count=1,flags=re.S)
    if watch and watch[0][0]: ns=re.sub(r'#opera-[^"]*','#opera-'+watch[0][0],ns,count=1)
    ns=re.sub(r'(<dt>Data</dt><dd><a class="yr"[^>]*>)[^<]*(</a>)',lambda mm:mm.group(1)+date+mm.group(2),ns,count=1)
    PL=dict(re.findall(r"(?:'([a-z0-9-]+)'|\b[a-z][a-z0-9]*):\[\"([^\"]+)\"",s[s.index('const PL={'):s.index('};',s.index('const PL={'))]))
    names=[]
    j=s.index('const PL={');blk2=s[j:s.index('};',j)]
    for l in luoghi:
        mm=re.search(r"(?:'"+re.escape(l)+r"'|\b"+re.escape(l)+r"):\[\"([^\"]+)\"",blk2)
        if mm: names.append(mm.group(1))
    ns=re.sub(r'(<dt>Luogo</dt><dd>)[^<]*(</dd>)',lambda mm:mm.group(1)+', '.join(names[:4])+mm.group(2),ns,count=1)
    w=len(re.sub('<[^>]+>',' ',testo).split())
    ns=re.sub(r'(<dt>Lettura</dt><dd>)[^<]*(</dd>)',lambda mm:mm.group(1)+f'{max(1,round(w/200))} minuti'+mm.group(2),ns,count=1)
    ns=re.sub(r'(<div class="body" data-ch="[^"]+">)(.*?)(\n\s*<div class="oob">)',lambda mm:mm.group(1)+testo.rstrip()+'\n'+mm.group(3),ns,count=1,flags=re.S)
    ns=re.sub(r'(<h3>Fonte</h3>)(.*?)(</div>\s*<div class="pager">)',lambda mm:mm.group(1)+fonti.strip()+'\n    '+mm.group(3),ns,count=1,flags=re.S)
    prevlink=f'<a href="#{after}">Capitolo <data class="cn" data-s="{after}"></data><b>{re.search(r"<h1>(.*?)</h1>",sec).group(1)}</b></a>'
    ns=re.sub(r'<div class="pager">.*?</div>',lambda mm:'<div class="pager">\n      '+prevlink+'\n      '+nxt.group(0)+'\n    </div>',ns,count=1,flags=re.S)
    sec2=sec.replace(nxt.group(0),f'<a class="nx" href="#{new}">Capitolo <data class="cn" data-s="{new}"></data><b>{title}</b></a>')
    s=s[:k]+sec2+'\n\n'+ns+s[ke:]
    # il capitolo dopo punta indietro al nuovo
    nid=nxt.group(1);k2=s.index(f'<section class="view" id="v-{nid}"');ke2=s.index('</section>',k2)
    sec3=s[k2:ke2]
    sec3=re.sub(r'<a href="#'+re.escape(after)+r'">Capitolo <data class="cn" data-s="'+re.escape(after)+r'"></data><b>[^<]*</b></a>',f'<a href="#{new}">Capitolo <data class="cn" data-s="{new}"></data><b>{title}</b></a>',sec3,count=1)
    s=s[:k2]+sec3+s[ke2:]
    # numeri fissi dei capitoli successivi dello stesso volume
    for mm in re.finditer(r"\n '([a-z0-9-]+)':\{v:'"+v+r"',p:'[^']*',n:(\d+),",s):
        cid,nn=mm.group(1),int(mm.group(2))
        if nn>n+1: s=s.replace(f'data-s="{cid}">{nn-1}</data>',f'data-s="{cid}">{nn}</data>')
    # carta
    mm=re.search(r"\n '"+re.escape(after)+r"':\{c:'[^']*'[^\n]*",s)
    seg=mm.group(0)
    nseg=seg.replace(f"'{after}':",f"'{new}':",1)
    nseg=re.sub(r"c:'[^']*'",f"c:'{luoghi[0]}'",nseg,count=1)
    nseg=re.sub(r"pts:\[[^\]]*\]","pts:["+','.join(f"'{l}'" for l in luoghi)+"]",nseg,count=1)
    s=s[:mm.end()]+nseg+s[mm.end():]
    # note e watch
    j=s.index('const NOTE={')+len('const NOTE={')
    s=s[:j]+f"\n '{new}':{json.dumps(note,ensure_ascii=False)},"+s[j:]
    i=s.find(f"\n '{after}':[[")
    s=s[:i]+f"\n '{new}':{json.dumps(watch,ensure_ascii=False)},"+s[i:]

for op in json.load(open('/home/claude/rev/struttura.json')):
    if op[0]=='rename': rename(op[1],op[2])
    elif op[0]=='insert': insert(*op[1:])
    elif op[0]=='mapdrop':
        pid=op[1]
        def _f(m):
            seg=m.group(0)
            seg=re.sub(r"pts:\[([^\]]*)\]",lambda q:"pts:["+','.join(x for x in q.group(1).split(',') if x.strip()!=f"'{pid}'")+"]",seg)
            if f"c:'{pid}'" in seg:
                p=re.search(r"pts:\['([^']+)'",seg)
                seg=seg.replace(f"c:'{pid}'",f"c:'{p.group(1)}'" if p else "c:'coruscant'")
            return seg
        j=s.index('const MAPS=')
        s=s[:j]+re.sub(r"\n '[a-z0-9-]+':\{c:[^\n]*",lambda m:_f(m) if f"'{pid}'" in m.group(0) else m.group(0),s[j:])
    elif op[0]=='watch':
        ch,lst=op[1],op[2]
        s=re.sub(r"\n '"+re.escape(ch)+r"':\[\[.*?\]\],",lambda m:f"\n '{ch}':{json.dumps(lst,ensure_ascii=False)},",s,count=1)
open(sys.argv[2],'w').write(s)
print('ok')

# ---- operazioni di riordino (aggiunte) ----
ROM=['','I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII','XIII','XIV','XV']
TQ=lambda t: json.dumps(t,ensure_ascii=False) if "'" in t else "'"+t+"'"
def _volblock(v):
    a=s.index("{id:'"+v+"'");b=s.find("\n {id:",a+5)
    if b<0: b=s.index(']',s.rfind("ch:[",a,s.index("};",a) if "};" in s[a:] else len(s)))
    return a,b
def _parse_vol(v):
    a,b=_volblock(v);blk=s[a:b]
    parts=[]
    for pm in re.finditer(r"\{n:'([^']*)',t:((?:\"[^\"]*\"|'(?:[^'\\]|\\.)*')),a:'([^']*)',ch:\[(.*?)\]\]\}",blk):
        chs=re.findall(r"\[(\d+),((?:\"[^\"]*\"|'(?:[^'\\]|\\.)*')),'([a-z0-9-]+)'\]",pm.group(4)+']')
        parts.append({'t':pm.group(2),'a':pm.group(3),'ch':[(c[2],c[1]) for c in chs]})
    head=re.match(r"\{id:'[^']+',n:'([^']+)',t:(?:\"[^\"]*\"|'(?:[^'\\]|\\.)*'),a:'[^']*',c:'([^']+)'",blk)
    return parts,head.group(1),head.group(2)
def _write_vol(v,parts):
    global s
    a,b=_volblock(v);blk=s[a:b]
    i=blk.index('parts:[')+len('parts:[')
    body=',\n'.join("  {n:'"+ROM[k+1]+"',t:"+p['t']+",a:'"+p['a']+"',ch:["+','.join(f"[{0},{t},'{c}']" for c,t in p['ch'])+"]}" for k,p in enumerate(parts))
    j=blk.rindex(']}')
    s=s[:a]+blk[:i]+'\n'+body+blk[j:]+s[b:]
def _sec(ch):
    k=s.index(f'<section class="view" id="v-{ch}"');return k,s.index('</section>',k)
def _title(ch):
    k,e=_sec(ch);return re.search(r'<h1>(.*?)</h1>',s[k:e]).group(1)
def riallinea(vols):
    global s
    info={}
    for v in vols:
        parts,VN,col=_parse_vol(v);n=0
        for pi,p in enumerate(parts):
            for c,t in p['ch']:
                n+=1;info[c]=(v,VN,ROM[pi+1],n,col)
        # numeri nel sommario
        a,b=_volblock(v);blk=s[a:b]
        cnt=iter(range(1,10000))
        blk=re.sub(r"\[\d+,((?:\"[^\"]*\"|'(?:[^'\\]|\\.)*')),'([a-z0-9-]+)'\]",lambda m:f"[{info[m.group(2)][3]},{m.group(1)},'{m.group(2)}']" if m.group(2) in info else m.group(0),blk)
        s=s[:a]+blk+s[b:]
    for c,(v,VN,P,n,col) in info.items():
        s=re.sub(r"(\n '"+re.escape(c)+r"':\{)v:'[^']+',p:'[^']*',n:\d+,",lambda m:m.group(1)+f"v:'{v}',p:'{P}',n:{n},",s,count=1)
        k,e=_sec(c);sec=s[k:e]
        sec=re.sub(r'style="--era:[^"]*"',f'style="--era:{col}"',sec,count=1)
        sec=re.sub(r'<div class="k">Volume [IVX]+ · Parte [IVX]+ · Capitolo <data class="cn" data-s="'+re.escape(c)+r'">\d*</data></div>',f'<div class="k">Volume {VN} · Parte {P} · Capitolo <data class="cn" data-s="{c}">{n}</data></div>',sec,count=1)
        s=s[:k]+sec+s[e:]
    # etichette dei link del pager verso/da questi capitoli
    for m in list(re.finditer(r'<section class="view" id="v-([a-z0-9-]+)"',s)):
        cur=m.group(1)
        k,e=_sec(cur);sec=s[k:e]
        if '<div class="pager">' not in sec: continue
        def fix(lm):
            cls,tgt=lm.group(1) or '',lm.group(2)
            if tgt not in info and cur not in info: return lm.group(0)
            if tgt not in info: return lm.group(0)
            tv=info[tgt];cv=info.get(cur)
            curv=cv[0] if cv else None
            pre='' if curv==tv[0] else f'Volume {tv[1]} · '
            num=str(tv[3]) if pre else ''
            return f'<a{cls} href="#{tgt}">{pre}Capitolo <data class="cn" data-s="{tgt}">{num}</data><b>{_title(tgt)}</b></a>'
        pg0=sec.index('<div class="pager">');pg1=sec.index('</div>',pg0)
        pg=re.sub(r'<a((?: class="[^"]*")?) href="#([a-z0-9-]+)">.*?</a>',fix,sec[pg0:pg1],flags=re.S)
        sec=sec[:pg0]+pg+sec[pg1:]
        s=s[:k]+sec+s[e:]
def partmove(src,dst):
    ps,_,_=_parse_vol(src);pd,_,_=_parse_vol(dst)
    last=ps.pop();pd.insert(0,last)
    _write_vol(src,ps);_write_vol(dst,pd);riallinea([src,dst])
def _link(cls,tgt): return f'<a{cls} href="#{tgt}">Capitolo <data class="cn" data-s="{tgt}"></data><b>{_title(tgt)}</b></a>'
def _setpager(ch,prev=None,nxt=None):
    global s
    k,e=_sec(ch);sec=s[k:e]
    if prev: sec=re.sub(r'<a( class="(?:nolg|lgonly)")? href="#[a-z0-9-]+">(?:(?!</a>).)*</a>',lambda m:_link('',prev) if not m.group(1) else m.group(0),sec,count=1,flags=re.S) if re.search(r'<div class="pager">\s*<a href',sec) else sec
    if nxt: sec=re.sub(r'<a class="nx" href="#[a-z0-9-]+">.*?</a>',_link(' class="nx"',nxt),sec,count=1,flags=re.S)
    s=s[:k]+sec+s[e:]
def _pg(ch):
    k,e=_sec(ch);sec=s[k:e]
    p=re.search(r'<div class="pager">\s*<a href="#([a-z0-9-]+)"',sec);n=re.search(r'<a class="nx" href="#([a-z0-9-]+)"',sec)
    return (p.group(1) if p else None),(n.group(1) if n else None)
def move(ch,after):
    v=re.search(r"\n '"+re.escape(ch)+r"':\{v:'([^']+)'",s).group(1)
    parts,_,_=_parse_vol(v)
    ent=None
    for p in parts:
        for x in p['ch']:
            if x[0]==ch: ent=x;p['ch'].remove(x);break
    for p in parts:
        for i,x in enumerate(p['ch']):
            if x[0]==after: p['ch'].insert(i+1,ent);break
    _write_vol(v,parts)
    P,N=_pg(ch);_,D=_pg(after)
    _setpager(P,nxt=N);_setpager(N,prev=P)
    _setpager(after,nxt=ch);_setpager(ch,prev=after,nxt=D);_setpager(D,prev=ch)
    riallinea([v])
def movebefore(ch,before):
    v=re.search(r"\n '"+re.escape(ch)+r"':\{v:'([^']+)'",s).group(1)
    parts,_,_=_parse_vol(v)
    ent=None
    for p in parts:
        for x in p['ch']:
            if x[0]==ch: ent=x;p['ch'].remove(x);break
    for p in parts:
        for i,x in enumerate(p['ch']):
            if x[0]==before: p['ch'].insert(i,ent);break
    _write_vol(v,parts)
    P,N=_pg(ch);B,_=_pg(before)
    _setpager(P,nxt=N);_setpager(N,prev=P)
    B,_=_pg(before)
    _setpager(B,nxt=ch);_setpager(ch,prev=B,nxt=before);_setpager(before,prev=ch)
    riallinea([v])
for op in json.load(open('/home/claude/rev/struttura2.json')):
    if op[0]=='movebefore': movebefore(op[1],op[2])
    elif op[0]=='riallinea': riallinea(op[1])
    elif op[0]=='testo':
        assert s.count(op[1])==1,op[1][:60]
        s=s.replace(op[1],op[2])
    if op[0]=='partmove': partmove(op[1],op[2])
    elif op[0]=='move': move(op[1],op[2])
open(sys.argv[2],'w').write(s)
print('ok riordino')
