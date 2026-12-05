# Niente sovrapposizioni fra aree politiche nella stessa carta: la potenza con priorità più alta (chi conquista) toglie territorio alle altre.
# «Galassia esplorata» (rep1-8) resta sfondo e non viene ritagliata.
import re,json,hashlib
from shapely.geometry import Polygon,MultiPolygon
from shapely.ops import unary_union
P='/home/claude/cronache/index.html'
s=open(P).read()
a=s.index('const AREAS=')+len('const AREAS=')
A,end=json.JSONDecoder().raw_decode(s[a:])
def geo(p):
    if isinstance(p[0][0],list): return unary_union([Polygon(x).buffer(0) for x in p])
    return Polygon(p).buffer(0)
AX=dict(A)
for m in re.finditer(r'Object\.assign\(AREAS,',s):
    o,_=json.JSONDecoder().raw_decode(s[m.end():]); AX.update(o)
G={k:geo(v['poly']) for k,v in AX.items() if v.get('poly')}
ORD=[r'nsw\d+',r'hutt\d|huttemp|prehutt|hrhutt',r'revan',r'sithemp',r'mandcon',r'mand',r'oz\d*',r'cwcis\d*',r'cwx\d*',r'tion|chiss|xim|zyg|kwa|gree|proto',r'hrann',r'hrfr\d*']
def rank(k):
    for i,p in enumerate(ORD):
        if re.fullmatch(p,k): return i
    return len(ORD)  # Repubblica e il resto: priorità più bassa
def bg(k): return AX.get(k,{}).get('name','').startswith('Galassia esplorata')
def enc(g):
    gs=[x for x in (g.geoms if isinstance(g,MultiPolygon) else [g]) if x.area>30]
    gs=[[[round(x,1),round(y,1)] for x,y in q.simplify(0.4).exterior.coords] for q in gs]
    return gs[0] if len(gs)==1 else gs
NEW={}
def clip(ks):
    out=[]; ks2=[k for k in ks]
    for k in ks2:
        if k not in G or bg(k): out.append(k); continue
        hi=[h for h in ks2 if h in G and not bg(h) and h!=k and rank(h)<rank(k)]
        hi=[h for h in hi if G[h].intersects(G[k]) and G[h].intersection(G[k]).area>150]
        if not hi: out.append(k); continue
        g=G[k].difference(unary_union([G[h] for h in hi]))
        if g.is_empty or g.area<30: continue
        nk=k+'_'+hashlib.md5(','.join(sorted(hi)).encode()).hexdigest()[:5]
        if nk not in NEW: NEW[nk]=dict(AX[k],poly=enc(g))
        out.append(nk)
    return out
mi=s.index('const MAPS={'); me=s.index('\n};',mi); mb=s[mi:me]
def fix(part):
    def r(m):
        ks=[x.strip(" '\"") for x in m.group(1).split(',') if x.strip()]
        return 'ar:['+','.join("'%s'"%k for k in clip(ks))+']'
    return re.sub(r"(?<![\w])ar:\[([^\]]*)\]",r,part)
lines=mb.split('\n')
for i,l in enumerate(lines):
    if re.match(r" '?[\w-]+'?:\{",l): lines[i]=fix(l)
mb='\n'.join(lines)
s=s[:mi]+mb+s[me:]
A.update(NEW)
a=s.index('const AREAS=')+len('const AREAS=')
_,end=json.JSONDecoder().raw_decode(s[a:])
s=s[:a]+json.dumps(A,ensure_ascii=False,separators=(',',':'))+s[a+end:]
open(P,'w').write(s)
print('aree ritagliate:',len(NEW))
