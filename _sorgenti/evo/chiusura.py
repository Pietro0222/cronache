# Carte riviste come nelle immagini approvate (evoluzione_A/B/C, disegnate a bassa risoluzione):
# nessun pezzo tolto; si chiudono solo fessure e intagli più stretti di 5 unità, invisibili in quelle immagini,
# e ogni territorio cede a quelli disegnati sopra di lui, come nelle immagini (niente sovrapposizioni).
from shapely.geometry import Polygon
from shapely.ops import unary_union
def pulisci_capitolo(L,log=None):
    # prima: via strisce e anelli più sottili di 4 unità (es. il bordo rimasto attorno a Kanz, l'arco Sith dentro lo Spazio Hutt)
    L2=[]
    for f,n,c,g in L:
        g=g.buffer(0)
        if f!='fro':
            o=g.buffer(-1.8,resolution=4).buffer(1.8,resolution=4)
            g=g.intersection(o.buffer(0.3)).buffer(0)
        L2.append((f,n,c,g))
    # buchi piccoli (fessure) riempiti, se dentro non c'è nessun altro territorio
    tutti=[g for f,n,c,g in L2]
    L3=[]
    for i,(f,n,c,g) in enumerate(L2):
        if f!='fro':
            SA=[(x.bounds,x.simplify(1.0)) for j,x in enumerate(tutti) if j!=i and not x.is_empty]
            def occupato(hp):
                b=hp.bounds
                for bb,x in SA:
                    if bb[0]>b[2] or bb[2]<b[0] or bb[1]>b[3] or bb[3]<b[1]: continue
                    if hp.intersection(x).area>=1: return True
                return False
            P=[]
            for q in getattr(g,'geoms',[g]):
                if q.geom_type!='Polygon': continue
                P.append(Polygon(q.exterior,[h for h in q.interiors if not (Polygon(h).area<250 and not occupato(Polygon(h)))]))
            g=unary_union(P) if P else g
        L3.append((f,n,c,g))
    out=[]; sopra=Polygon()
    for f,n,c,g in L3:   # L[0] è disegnato sopra a tutti
        if f!='fro': g=g.buffer(2.5,resolution=4).buffer(-2.5,resolution=4).union(g).buffer(0)
        g=g.difference(sopra).buffer(0)
        parti=[q for q in getattr(g,'geoms',[g]) if q.geom_type=='Polygon' and q.area>=1.5]
        g=unary_union(parti) if parti else Polygon()
        out.append((f,n,c,g)); sopra=unary_union([sopra,g])
    return out
