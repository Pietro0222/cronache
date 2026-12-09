# Fa aderire un'area al bordo esterno dell'Orlo Esterno (HOLOMAP outerRegion): riempie la fascia fra l'area e il bordo.
import json
from shapely.geometry import Polygon
from shapely.ops import unary_union, nearest_points
_core=json.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/core.json'))
_o=_core['outerRegion']
_OP=unary_union([Polygon(r).buffer(0) for r in _o])
_OP=_OP if _OP.geom_type=='Polygon' else max(_OP.geoms,key=lambda g:g.area)
EXT=_OP.exterior; OUTER=Polygon(EXT)
def aderisci_orlo(g,others=None,d=4,step=0.7,ext=None,outer=None):
    EXT_=ext if ext is not None else EXT; OUTER_=outer if outer is not None else OUTER
    if g.is_empty or g.distance(EXT_)>d: return g
    quads=[]
    for q in (g.geoms if hasattr(g,'geoms') else [g]):
        b=q.exterior; n=max(int(b.length/step),8)
        P=[b.interpolate(i*b.length/n) for i in range(n+1)]
        Q=[EXT_.interpolate(EXT_.project(p)) for p in P]
        for i in range(n):
            if P[i].distance(EXT_)<d and P[i+1].distance(EXT_)<d:
                pq=Polygon([P[i].coords[0],Q[i].coords[0],Q[i+1].coords[0],P[i+1].coords[0]]).buffer(0)
                if not pq.is_empty and pq.area<d*step*6: quads.append(pq)
    if not quads: return g
    add=unary_union(quads).buffer(0.15).intersection(OUTER_)
    if others is not None and not others.is_empty: add=add.difference(others)
    return unary_union([g,add]).buffer(0.2).buffer(-0.2).intersection(OUTER_).buffer(0)
