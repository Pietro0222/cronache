# Armonizzazione dei confini dopo i ritocchi a mano: bordi smussati, confini che seguono rotte e regioni quando ci passano vicino,
# continuità fra una carta e la successiva (differenze sottili tolte), aree confinanti senza fessure né sovrapposizioni.
import json,re,numpy as np,shapely
P=lambda g: shapely.set_precision(g.buffer(0),0.05)
from shapely.geometry import Polygon,MultiPolygon,LineString,MultiLineString,Point
from shapely.ops import unary_union,nearest_points
TOL=6      # tolleranza fra una carta e l'altra (unità HOLOMAP)
SNAP=4     # distanza entro cui un confine segue una rotta o il bordo di una regione
def G(v):
    d=0;x=v
    while isinstance(x,list): x=x[0];d+=1
    ps=[v] if d==2 else v
    g=Polygon(ps[0]).buffer(0)
    for r in ps[1:]:
        q=Polygon(r).buffer(0)
        g=g.difference(q) if g.contains(q.representative_point()) else g.union(q)
    return g
def E(g):
    R=[]
    for q in (g.geoms if isinstance(g,MultiPolygon) else [g]):
        if q.area<25: continue
        q=q.simplify(0.35)
        R.append([[round(a,1),round(b,1)] for a,b in q.exterior.coords])
        R+=[[[round(a,1),round(b,1)] for a,b in r.coords] for r in q.interiors if Polygon(r).area>25]
    return R[0] if len(R)==1 else R
def parts(g): return [q for q in (g.geoms if isinstance(g,MultiPolygon) else [g]) if not q.is_empty]
def chaikin(c,n=2):
    c=list(c)[:-1]
    for _ in range(n):
        o=[]
        for i in range(len(c)):
            (x0,y0),(x1,y1)=c[i],c[(i+1)%len(c)]
            o+=[(0.75*x0+0.25*x1,0.75*y0+0.25*y1),(0.25*x0+0.75*x1,0.25*y0+0.75*y1)]
        c=o
    return c+[c[0]]
def light(g):
    # smussatura leggera (quella della prima armonizzazione): per le aree che Pietro vuole quasi come le ha disegnate
    g=P(g.union(g.buffer(1.5,join_style=1).buffer(-1.5,join_style=1)))
    out=[]
    for q in parts(g):
        q=q.simplify(0.6)
        if q.area<25: continue
        sh=P(Polygon(chaikin(q.exterior.coords,2)))
        for r in q.interiors:
            if Polygon(r).area>25: sh=P(sh.difference(P(Polygon(chaikin(r.coords,2)))))
        out.append(sh)
    return P(unary_union(out))
LIGHT={'huttemp'}  # Impero Hutt all'epoca di Xim: va bene com'era disegnato
def smooth(g):
    g=P(g.union(g.buffer(3,join_style=1).buffer(-3,join_style=1)))  # chiude tacche e seghettature verso l'interno
    th=P(g.difference(g.buffer(-7,join_style=1).buffer(7,join_style=1)))  # parti più strette di circa 14 unità
    if not th.is_empty: g=P(g.union(th.buffer(6,join_style=1)))  # allargate perché si vedano
    out=[]
    for q in parts(g):
        q=q.simplify(1.2)
        if q.area<25: continue
        sh=P(Polygon(chaikin(q.exterior.coords,3)))
        for r in q.interiors:
            if Polygon(r).area>40: sh=P(sh.difference(P(Polygon(chaikin(r.coords,3)))))
        out.append(sh)
    return P(unary_union(out))
def final(g):
    # passaggio finale: linee pulite e semplici, senza ondine né punte (chiusura e apertura larghe, linea molto semplificata, poi curve morbide)
    g=P(g.buffer(6,join_style=1).buffer(-6,join_style=1))
    g=P(g.buffer(-4,join_style=1).buffer(4,join_style=1).union(g.buffer(-4.5,join_style=1).buffer(4.5,join_style=1)))
    out=[]
    for q in parts(g):
        q=q.simplify(4.0)
        if q.area<40: continue
        sh=P(Polygon(chaikin(q.exterior.coords,4)))
        for r in q.interiors:
            if Polygon(r).area>80: sh=P(sh.difference(P(Polygon(chaikin(Polygon(r).simplify(4.0).exterior.coords,4)))))
        out.append(sh)
    return P(unary_union(out))
def snap(g,L):
    # i tratti di confine (almeno 3 punti di fila) che corrono vicino a una rotta o al bordo di una regione vi si appoggiano
    if L is None: return g
    def ring(c):
        c=list(c)[:-1]; d=[L.distance(Point(p)) for p in c]; near=[x<SNAP for x in d]; n=len(c); out=list(c)
        i=0
        while i<n:
            if near[i]:
                j=i
                while j<n and near[j]: j+=1
                if j-i>=3:
                    for k in range(i,j): q=nearest_points(Point(c[k]),L)[1]; out[k]=(q.x,q.y)
                i=j
            else: i+=1
        return out+[out[0]]
    out=[]
    for q in parts(g):
        try:
            sh=P(shapely.make_valid(Polygon(ring(q.exterior.coords))))
            for r in q.interiors: sh=P(sh.difference(P(shapely.make_valid(Polygon(ring(r.coords))))))
        except Exception: sh=q
        out.append(sh if abs(sh.area-q.area)<0.15*q.area else q)  # se l'aggancio rovina il pezzo, resta com'era
    return P(unary_union(out))
def thin(x,t=TOL):
    if x.is_empty: return x
    return x.difference(x.buffer(-t/2,join_style=1).buffer(t/2,join_style=1))
def follow(a,b):
    # b (carta successiva) riprende il confine di a dove le due differiscono di poco
    a,b=P(a),P(b)
    near=lambda x,ref: unary_union([q for q in parts(x) if q.difference(ref.buffer(TOL)).area<1]) if not x.is_empty else x
    add=P(near(thin(a.difference(b)),b)); rem=P(near(thin(b.difference(a)),a))  # solo le differenze lungo il confine, non i bracci nuovi
    return P(P(b.union(add)).difference(P(rem)).buffer(0.3,join_style=1).buffer(-0.3,join_style=1))
def close(r,n):
    # fessure sottili fra due aree confinanti: vanno a r; poi r non entra in n
    r,n=P(r),P(n)
    gap=r.union(n).buffer(TOL,join_style=1).buffer(-TOL,join_style=1).difference(r).difference(n)
    gs=[q for q in parts(gap) if q.area<4000 and q.intersects(r.buffer(.5)) and q.intersects(n.buffer(.5))]
    return P(P(unary_union([r]+gs)).difference(n))
CHAINS=[['rge1','lgr1','rge2','rge3','rge3a'],['rge3','rcx','rcxh'],['rcx','rge4'],['huttemp','hutt1'],['hutt15','hutt12'],['tion','tion25']]
MAPS=[('rge1',['tion25','hutt1']),('lgr1',['tion','hutt1']),('rge2',['hutt1']),('rge3',['hutt1']),('rge3a',['corel','expl','hutt1']),('expl',['corel']),
      ('rcxh',['corel','expl','hutt15']),('rcx',['hutt12']),('rge4',['hutt12']),('lgr2j',['revan','hutt2'])]
def lines():
    s=open('/home/claude/cronache/index.html').read()
    i=s.index('const REG=')+len('const REG='); REG=json.JSONDecoder().raw_decode(s[i:])[0]
    i=s.index('const ROUTES=')+len('const ROUTES='); RT=json.JSONDecoder().raw_decode(s[i:])[0]
    ls=[LineString(v+[v[0]]) for k,v in REG.items() if k in ('deep','core','col','inn','exp','mid','outer') and len(v)>2]
    for r in RT.values():
        for l in r.get('lines',[]):
            if len(l)>1: ls.append(LineString(l))
    return unary_union(ls)
def run(out,manual):
    keys=set(manual)|{k for c in CHAINS for k in c}|{k for a,b in MAPS for k in [a]+b}
    keys={k for k in keys if k in out}
    try: L=lines()
    except Exception as e: print('armonizza: niente rotte',e); L=None
    g={k:G(out[k]['poly']) for k in keys}
    for k in keys: g[k]=P(light(g[k])) if k in LIGHT else P(snap(smooth(g[k]),L))
    for c in CHAINS:
        for a,b in zip(c,c[1:]):
            if a in g and b in g: g[b]=follow(g[a],g[b])
    for r,ns in MAPS:
        if r not in g: continue
        for n in ns:
            if n in g: g[r]=close(g[r],g[n])
    def inside(rk,base,ck,ek,ck2,ek2,hs):
        if not all(x in g for x in [rk,base,'corel','expl']): return
        o=P(unary_union([g[rk],P(unary_union([g['corel'],g['expl']])).intersection(g[base].buffer(TOL))]).buffer(TOL,join_style=1).buffer(-TOL,join_style=1))
        c=P(g['corel'].intersection(o)); x=P(g['expl'].intersection(o).difference(c))
        for h in hs:
            if h in g: o=P(o.difference(g[h]))
        g[rk]=P(o.difference(c).difference(x)); g[ck2]=c; g[ek2]=x; keys.update([ck2,ek2])
        for kk,src in [(ck2,ck),(ek2,ek)]:
            if kk not in out: out[kk]=dict(out[src])
    inside('rge3a','rge3','corel','expl','corel','expl',['hutt1'])
    inside('rcxh','rcx','corel','expl','corel12','expl12',['hutt15'])
    for k in keys:
        if k not in LIGHT: g[k]=final(g[k])
    if all(x in g for x in ['rge3','rge3a','corel','expl']):
        # guerre di Alsakan: la Repubblica ha la stessa forma del Grande Manifesto; Egemonia e Regione di Sfruttamento sono pezzi staccati al suo interno
        o=g['rge3']; c=P(g['corel'].intersection(o)); x=P(g['expl'].intersection(o).difference(c))
        g['corel'],g['expl']=c,x; r=P(o.difference(c).difference(x))
        if 'hutt1' in g: r=P(r.difference(g['hutt1']))
        g['rge3a']=r
    for r,ns in MAPS+[('rcxh',['corel12','expl12','hutt15']),('expl12',['corel12'])]:
        if r in g:
            for n in ns:
                if n in g: g[r]=P(g[r].difference(g[n]))
    for k in keys:
        if g[k].is_empty or g[k].area<25: print('armonizza: area vuota, resta com era',k); continue
        out[k]['poly']=E(g[k])
        if 'armonizzat' not in out[k].get('note',''): out[k]['note']=out[k].get('note','')+'; bordi smussati e armonizzati con le carte vicine'
    print('armonizza',sorted(keys))
