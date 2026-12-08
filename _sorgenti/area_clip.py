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
    if isinstance(p[0][0],list):
        g=Polygon(p[0]).buffer(0)
        for r in p[1:]: g=g.symmetric_difference(Polygon(r).buffer(0))
        return g
    return Polygon(p).buffer(0)
AX=dict(A)
for m in re.finditer(r'Object\.assign\(AREAS,',s):
    o,_=json.JSONDecoder().raw_decode(s[m.end():]); AX.update(o)
def chaikin(c,n=5):
    c=list(c)
    for _ in range(n):
        o=[]
        for i in range(len(c)-1):
            (x0,y0),(x1,y1)=c[i],c[i+1]
            o+=[(0.75*x0+0.25*x1,0.75*y0+0.25*y1),(0.25*x0+0.75*x1,0.25*y0+0.75*y1)]
        c=o+[o[0]]
    return c
import numpy as np
def ring_smooth(coords,D):
    L=__import__('shapely.geometry',fromlist=['LineString']).LineString(coords)
    n=max(int(L.length/2),12)
    pts=np.array([L.interpolate(t*L.length/n).coords[0] for t in range(n)])
    w=max(int(D/2),1)
    k=np.exp(-0.5*(np.arange(-2*w,2*w+1)/w)**2); k/=k.sum()
    ext=np.concatenate([pts[-2*w:],pts,pts[:2*w]]) if len(pts)>4*w else pts
    if len(pts)<=4*w: return coords
    xs=np.convolve(ext[:,0],k,'valid'); ys=np.convolve(ext[:,1],k,'valid')
    return list(zip(xs,ys))+[(xs[0],ys[0])]
def smooth(g):
    ps=[]
    for q in (g.geoms if isinstance(g,MultiPolygon) else [g]):
        if q.area<30: continue
        D=min(36,max(4,q.area**0.5/5))
        ps.append(Polygon(ring_smooth(q.exterior.coords,D),[ring_smooth(r.coords,D) for r in q.interiors]).buffer(0))
    return unary_union(ps) if ps else g
HOLO=re.compile(r'(hr\d|cw\d|oz\d|prerep)')
NOSM=re.compile(r'(hr\d|cw\d|oz\d|prerep|crep|lgr\d|hutt\d|nsw|rep\d|mandcon|revan|tion|eter|n33|sw\d\d|h\d\d|r16(grandeguerra|pacefredda|guerragalattica|imperoeterno|terzaguerra))')
def holo(k): return bool(HOLO.match(k))
FIX=lambda k:bool(NOSM.match(k)) or any(w in AX.get(k,{}).get('note','') for w in ('ricalcat','ritoccato'))  # ricalchi e ritocchi a mano: forma esatta, niente arrotondamento
G={k:(geo(v['poly']) if FIX(k) else smooth(geo(v['poly']))) for k,v in AX.items() if v.get('poly')}
ORD=[r'nsw\d+',r'xim',r'hutt\d|huttemp|prehutt|hrhutt|hr\dh|cw\dh|gcw\dh|nr\dh',r'revan',r'mandcon',r'sithemp',r'mand',r'oz\d*',r'cwcis\d*',r'cwx\d*',r'tion|chiss|xim|zyg|kwa|gree|proto',r'hrann',r'hrfr\d*']
def rank(k):
    k=k.split('_')[0]
    if k=='nswx': return len(ORD)+1  # il conteso cede alla Repubblica: confine comune
    for i,p in enumerate(ORD):
        if re.fullmatch(p,k): return i
    return len(ORD)  # Repubblica e il resto: priorità più bassa
def bg(k): return AX.get(k,{}).get('name','').startswith('Galassia esplorata')
def enc(g):
    gs=[x for x in (g.geoms if isinstance(g,MultiPolygon) else [g]) if x.area>30]
    R=[]
    for q in gs:
        q=q.simplify(0.3)
        R.append([[round(x,1),round(y,1)] for x,y in q.exterior.coords])
        R+= [[[round(x,1),round(y,1)] for x,y in r.coords] for r in q.interiors if __import__('shapely.geometry',fromlist=['Polygon']).Polygon(r).area>30]
    gs=R
    if not gs: return None
    return gs[0] if len(gs)==1 else gs
import os
DROP=set(json.load(open('/home/claude/build/atlas/manual_drop.json'))) if os.path.exists('/home/claude/build/atlas/manual_drop.json') else set()
NEW={}
def clip(ks):
    # territori occupati quasi del tutto (resta meno del 30%): spariscono e passano a chi li occupa
    ks2=[k for k in ks if not re.fullmatch(r'mand(_\w+)?',k) and k.split('_')[0] not in DROP]; absorb={}  # Spazio mandaloriano stimato: tolto, non ritaglia nulla
    for k in ks2:
        if k not in G or bg(k) or holo(k): continue
        hi=[h for h in ks2 if h in G and not bg(h) and h!=k and rank(h)<rank(k) and G[h].intersects(G[k])]
        if not hi: continue
        rest=G[k].difference(unary_union([G[h] for h in hi])).area
        if rest<0.3*G[k].area or (k=='hutt3' and any(h.startswith('nsw') for h in hi)):
            h=max(hi,key=lambda h:G[h].intersection(G[k]).area); absorb.setdefault(h,[]).append(k)
    out=[]
    for k in ks2:
        if any(k in v for v in absorb.values()): continue
        if k in absorb:
            nk=k+'_occ'+hashlib.md5(','.join(sorted(absorb[k])).encode()).hexdigest()[:5]
            if nk not in NEW:
                g=unary_union([G[k]]+[G[x] for x in absorb[k]])
                G[nk]=g
                NEW[nk]=dict(AX[k],poly=enc(g),name=AX[k]['name'] if k in ('mandcon','revan') else AX[k]['name']+', con '+' e '.join(sorted({'lo '+AX[x]['name'].split(',')[0] for x in absorb[k]}))+' occupato')
            out.append(nk); continue
        out.append(k)
    ks2=out; out=[]
    for k in ks2:
        if k not in G or bg(k) or '_occ' in k: out.append(k); continue
        if holo(k):
            # aree di HOLOMAP: cedono solo allo Spazio Hutt delle carte dell'Atlas (Alta Repubblica e Guerre dei Cloni)
            if re.fullmatch(r'cw\d[cx]',k): out.append(k); continue  # territori separatisti e contesi: anche dentro lo Spazio Hutt
            if re.fullmatch(r'(hr|cw)\dh',k):
                se=[h for h in ks2 if re.fullmatch(r'cw\d[cx]',h) and h in G and G[h].intersects(G[k])]
                if not se: out.append(k); continue
                cut=unary_union([G[h] for h in se]); nk=k+'_'+hashlib.md5(','.join(sorted(se)).encode()).hexdigest()[:5]
                if nk not in NEW:
                    NEW[nk]=dict(AX[k],poly=enc(G[k].difference(cut))); NEW[nk+'L']=dict(AX[k],poly=enc(G.get(k+'L',G[k]).difference(cut)))
                out.append(nk); continue
            hu=[h for h in ks2 if re.fullmatch(r'(hr|cw)\dh',h) and h in G and G[h].intersects(G[k])]
            if not hu: out.append(k); continue
            g=G[k].difference(unary_union([G[h] for h in hu]))
            nk=k+'_'+hashlib.md5(','.join(sorted(hu)).encode()).hexdigest()[:5]
            if nk not in NEW and not g.is_empty:
                NEW[nk]=dict(AX[k],poly=enc(g))
                gl=G[k].difference(unary_union([G.get(h+'L',G[h]) for h in hu]))
                if not gl.is_empty and enc(gl): NEW[nk+'L']=dict(AX[k],poly=enc(gl))
            out.append(nk if nk in NEW else k); continue
        hi=[h for h in ks2 if h in G and not bg(h) and h!=k and rank(h)<rank(k)]
        hi=[h for h in hi if G[h].intersects(G[k]) and G[h].intersection(G[k]).area>150]
        if not hi: out.append(k); continue
        g=G[k].difference(unary_union([G[h] for h in hi]))
        g=g.buffer(-2,join_style=1).buffer(2,join_style=1)
        if not g.is_empty: g=unary_union([q for q in (g.geoms if isinstance(g,MultiPolygon) else [g]) if q.area>=100])
        if g.is_empty or g.area<30: continue
        nk=k+'_'+hashlib.md5(','.join(sorted(hi)).encode()).hexdigest()[:5]
        if nk not in NEW:
            e=enc(g)
            if not e: continue
            NEW[nk]=dict(AX[k],poly=e)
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
for k in A:
    if k in G and not FIX(k) and enc(G[k]): A[k]['poly']=enc(G[k])
A.update(NEW)
a=s.index('const AREAS=')+len('const AREAS=')
_,end=json.JSONDecoder().raw_decode(s[a:])
s=s[:a]+json.dumps(A,ensure_ascii=False,separators=(',',':'))+s[a+end:]
# blocchi Object.assign
out=[];pos=0
for m in list(re.finditer(r'Object\.assign\(AREAS,',s)):
    st=m.end(); o,ln=json.JSONDecoder().raw_decode(s[st:])
    for k in o:
        if k in G and not FIX(k) and enc(G[k]): o[k]['poly']=enc(G[k])
    out.append(s[pos:st]+json.dumps(o,ensure_ascii=False,separators=(',',':'))); pos=st+ln
s=''.join(out)+s[pos:]
open(P,'w').write(s)
print('aree ritagliate:',len(NEW))
