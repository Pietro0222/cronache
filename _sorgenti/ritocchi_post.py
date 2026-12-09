# Ritocchi puntuali alle carte del Prologo e del Volume I (controllo testo-carte del 9 dicembre 2026):
# mondi neutrali in bianco, Ossus nella Repubblica, Spazio mandaloriano nell'età oscura, luoghi e rotte citati nel testo,
# legenda senza date.
import re,json,hashlib,math
from shapely.geometry import Polygon,Point
from shapely.ops import unary_union
P='/home/claude/cronache/index.html'; s=open(P).read()
i=s.find('const AREAS=')+12; A,_=json.JSONDecoder().raw_decode(s[i:])
for m in re.finditer(r'Object\.assign\(AREAS,',s):
    o,_=json.JSONDecoder().raw_decode(s[m.end():]); A.update(o)
PL={m.group(1) or m.group(2):(float(m.group(4)),float(m.group(5))) for m in re.finditer(r"(?:'([a-z0-9-]+)'|\b([a-z][a-z0-9]*)):\[\"([^\"]+)\",(-?[\d.]+),(-?[\d.]+)",s[s.find('const PL='):s.find('const PL=')+2000000])}
def geo(p):
    if not p: return Polygon()
    if isinstance(p[0][0],list):
        g=Polygon(p[0]).buffer(0)
        for r in p[1:]: g=g.symmetric_difference(Polygon(r).buffer(0))
        return g
    return Polygon(p).buffer(0)
def enc(g):
    rings=[]
    for q in (g.geoms if hasattr(g,'geoms') else [g]):
        if q.is_empty or q.area<2: continue
        rings.append([[round(x,1),round(y,1)] for x,y in q.exterior.coords])
        for h in q.interiors: rings.append([[round(x,1),round(y,1)] for x,y in h.coords])
    return rings
NEW={}
def line(ch):
    m=re.search(r"\n '?%s'?:\{c:[^\n]*"%re.escape(ch),s); return m
def setline(m,t):
    global s; s=s[:m.start()]+t+s[m.end():]
def getlist(t,key,lgm=False):
    if lgm:
        g=re.search(r"lgm:\{([^}]*)\}",t)
        if not g: return None
        mm=re.search(r"\b%s:\[([^\]]*)\]"%key,g.group(1))
    else:
        mm=re.search(r"[{,]%s:\[([^\]]*)\]"%key,t[:t.find('lgm:') if 'lgm:' in t else len(t)])
    return re.findall(r"'([^']+)'",mm.group(1)) if mm else None
def putlist(t,key,vals,lgm=False):
    v="%s:[%s]"%(key,",".join("'%s'"%x for x in vals))
    if lgm:
        g=re.search(r"lgm:\{([^}]*)\}",t)
        if not g: return t[:-2]+",lgm:{%s}},"%v if t.endswith('},') else t
        inner=g.group(1)
        inner=re.sub(r"\b%s:\[[^\]]*\]"%key,v,inner) if re.search(r"\b%s:\["%key,inner) else (inner+','+v if inner else v)
        return t[:g.start(1)]+inner+t[g.end(1):]
    cut=t.find('lgm:') if 'lgm:' in t else len(t)
    head=t[:cut]
    head=re.sub(r"([{,])%s:\[[^\]]*\]"%key,lambda a:a.group(1)+v,head) if re.search(r"[{,]%s:\["%key,head) else head.replace("lab:{}","lab:{},"+v,1)
    return head+t[cut:]
def modes(t):
    """liste di aree per modalità: ('ar',False) canon/base, ('ar',True) Legends se c'è lgm.ar"""
    out=[('ar',False)]
    if getlist(t,'ar',True) is not None: out.append(('ar',True))
    return out
def gk(k,lg): return A[k+'L'] if lg and (k+'L') in A else A[k]
def tagk(k,ch): return k+'_r'+hashlib.md5(ch.encode()).hexdigest()[:4]
def circ(p,r): x,y=PL[p]; return Point(x,y).buffer(r,32)
LGONLY=set(re.findall(r"\[(?:\d+|'L'),(?:'[^']*'|\"[^\"]*\"),'([a-z0-9-]+)',1\]",s[s.find('const VOLS='):s.find('const VOLS=')+200000]))
def edit_areas(ch,fn):
    """fn(geometrie, lg) -> (chiavi cambiate -> geometria nuova o None, aree da aggiungere)"""
    m=line(ch); t=m.group(0)
    for key,lgm in modes(t):
        ks=getlist(t,key,lgm) or []
        # la lista base vale per il canon e, con le varianti ...L, per il Legends: si fanno tutte e due
        runs=[True] if (lgm or ch in LGONLY) else [False,True]
        out=list(ks); done={}
        for lg in runs:
            G={k:geo(gk(k,lg)['poly']) for k in ks if k in A}
            ch_new,add=fn(G,lg)
            for k,g in ch_new.items():
                nk=tagk(k,ch)
                suffix='L' if (lg and not lgm and ch not in LGONLY) else ''
                if suffix and (k+'L') not in A: continue   # nessuna variante Legends: vale quella base
                if g is None or g.is_empty: done[k]=None; continue
                NEW[nk+suffix]=dict(gk(k,lg),poly=enc(g)); done[k]=nk
            for nk,(base,g) in add.items():
                if not (lg and not lgm and ch not in LGONLY): NEW[nk]=dict(base,poly=enc(g)); done.setdefault('+'+nk,nk)
        out=[done.get(k,k) for k in ks if done.get(k,k)]+[v for k,v in done.items() if k.startswith('+')]
        t=putlist(t,key,out,lgm)
    setline(m,t)
NEUTR={'name':'Spazio neutrale','col':'#eef1f5'}
def neutrali(ch,places,r=5):
    def fn(G,lg):
        c=unary_union([circ(p,r) for p in places])
        new={k:g.difference(c) for k,g in G.items() if g.intersects(c)}
        return new,{'neutr_'+ch:(NEUTR,c)}
    edit_areas(ch,fn)
# 1. Pace fredda: Alderaan si dichiara indipendente; Bothawui e Rodia escono dalla Repubblica per il trattato
neutrali('pace-fredda',['alderaan','bothawui','rodia'],6)
# 4. Mondi di frontiera: Bardotta neutrale
neutrali('frontiera',['bardotta'],6)
# 2. Terza guerra: Ossus (colonia Jedi) è della Repubblica, non dell'Impero
def ossus(G,lg):
    c=circ('ossus',8); kr=[k for k in G if A[k]['name'].startswith('Repubblica')]
    new={k:g.difference(c) for k,g in G.items() if g.intersects(c) and k not in kr}
    if kr: new[kr[0]]=unary_union([G[kr[0]],c])
    return new,{}
edit_areas('terza-guerra',ossus)
# 3. Età oscura: lo Spazio mandaloriano resta con la sua forma solita
for ch in ('spada-oscura','sacco-tempio','caduta-coruscant'):
    def fn(G,lg,ch=ch):
        md=geo(A['mandsp']['poly'])
        new={k:g.difference(md) for k,g in G.items() if g.intersects(md)}
        return new,{'mandsp_'+ch:(A['mandsp'],md)}
    edit_areas(ch,fn)
# 6. Mondi di frontiera: la Via Hydiana citata nel testo va sulla carta
m=line('frontiera'); t=m.group(0)
for lg in (False,True):
    rt=getlist(t,'rt',lg)
    if rt is None and lg: continue
    rt=rt or []
    if 'Via Hydiana' not in rt: t=putlist(t,'rt',rt+['Via Hydiana'],lg)
setline(m,t)
# 9. luoghi citati nel testo che mancavano sulla carta (e due punti senza riscontro nel testo)
PTS={'pace-fredda':(['alderaan'],[]),'via-stelle':(['coruscant'],[]),'primi-voli':(['metellos','tepasi','humbarine'],[]),'iperspazio':(['thisspias'],[]),
     'mandalore-grande':(['coruscant'],[]),'frontiera':(['coruscant'],[]),'grande-pace':([],['nal-hutta']),'grande-manifesto':([],[])}
for ch,(add,rem) in PTS.items():
    m=line(ch); t=m.group(0)
    for lg in (False,True):
        p=getlist(t,'pts',lg)
        if p is None: continue
        p=[x for x in p if x not in rem]+[x for x in add if x not in p and x in PL]
        t=putlist(t,'pts',p,lg)
    setline(m,t)
# Ord Mantell nella carta Legends del Grande Manifesto: il testo Legends non lo cita
m=line('grande-manifesto'); t=m.group(0); p=getlist(t,'pts',True) or getlist(t,'pts')
t=putlist(t,'pts',[x for x in p if x!='ord-mantell'],True); setline(m,t)
# 5. legenda: solo il nome dell'area, senza date e precisazioni
LGN="const LGN=n=>String(n).split(',')[0].replace(/\\s+(dopo|prima|nella|nel|durante|alla vigilia)\\s.*$/,'').trim();\n"
if 'const LGN=' not in s:
    s=s.replace("const drawMap=svg=>{",LGN+"const drawMap=svg=>{",1)
    s=s.replace("${esc(AREAS[k].name)}</li>`))]","${esc(LGN(AREAS[k].name))}</li>`))]",1)
blob='Object.assign(AREAS,'+json.dumps(NEW,separators=(',',':'),ensure_ascii=False)+');'
j=s.find('Object.assign(AREAS,'); s=s[:j]+blob+s[j:]
open(P,'w').write(s); print('ritocchi',len(NEW),'aree')
