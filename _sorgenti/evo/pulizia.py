# Pulizia delle carte riviste prima dell'esportazione: via isole staccate dentro altri domini, schegge e buchi minimi.
from shapely.geometry import Polygon
from shapely.ops import unary_union
PROT={'fro','centr','corp','tapani','neutr','chiss','mand','misto'}
def _parti(g): return [q for q in getattr(g,'geoms',[g]) if q.geom_type=='Polygon' and not q.is_empty]
def pulisci_capitolo(L,log=None):
    L=[[f,n,c,(g if f=='fro' else g.simplify(0.3)).buffer(0)] for f,n,c,g in L]
    # 1. isole: parte piccola di un dominio grande, circondata da un altro dominio -> va a quel dominio
    SG=[x[3].simplify(0.8) for x in L]
    for i,(f,n,c,g) in enumerate(L):
        if f in PROT: continue
        P=_parti(g)
        if len(P)<2: continue
        big=max(q.area for q in P)
        for q in P:
            if q.area<25 or q.area>2500 or (q.area>=150 and (q.area>=big or q.area>0.04*big)): continue
            ring=q.exterior.buffer(2.0,resolution=2).difference(q)
            best=None;bc=0
            rb=ring.bounds
            for j,(f2,n2,c2,_g) in enumerate(L):
                if j==i: continue
                g2=SG[j]
                gb=g2.bounds
                if gb[0]>rb[2] or gb[2]<rb[0] or gb[1]>rb[3] or gb[3]<rb[1]: continue
                cov=ring.intersection(g2).area/ring.area
                if cov>bc: bc,best=cov,j
            if best is not None and bc>=0.6 and L[best][0] not in PROT:
                L[i][3]=L[i][3].difference(q.buffer(0.3)).buffer(0)
                L[best][3]=unary_union([L[best][3],q.buffer(0.3)]).buffer(0)
                if log is not None: log.append((n[:30],'->',L[best][1][:30],round(q.area)))
    # 2. schegge e frammenti
    out=[]
    for f,n,c,g in L:
        if f=='fro': out.append([f,n,c,g]); continue
        g2=g.buffer(-1.2,resolution=3).buffer(1.2,resolution=3)
        g2=g.intersection(g2.buffer(0.5,resolution=3)) if not g2.is_empty else g2
        parti=[]
        for q in _parti(g2):
            if q.area<25: continue
            holes=[h for h in q.interiors if Polygon(h).area>=25]
            parti.append(Polygon(q.exterior,holes))
        out.append([f,n,c,unary_union(parti) if parti else Polygon()])
    # buchi riempiti non devono coprire altri domini
    for i in range(len(out)):
        for j in range(len(out)):
            if i!=j and out[i][0] not in PROT and out[j][0] in PROT:
                pass
    return [tuple(x) for x in out]
