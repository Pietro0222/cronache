import json
from shapely.geometry import Polygon,MultiPolygon,LineString,Point
from shapely.ops import unary_union
D='/home/claude/editor_carte/'
IDX=json.load(open(D+'indice.json'));C=json.load(open(D+'carte.json'));G=json.load(open(D+'galassia.json'))
caps=[c['id'] for c in IDX['capitoli']];ci={c:i for i,c in enumerate(caps)}
def poly(P): 
    ps=[Polygon(p[0],p[1:]).buffer(0) for p in P if len(p[0])>2]
    return unary_union(ps) if ps else Polygon()
SEC=[poly(s['p']) for s in G['settori']]
def loadE():
    E=[]
    for i,(id_,ch,f,m,sid,p) in enumerate(json.load(open('settori.json'))): E.append(dict(id=id_,ch=ch,k='settore',f=f,m=m,sid=sid,p=bool(p),t=i))
    for i,(id_,ch,k,f,m,p,r,g) in enumerate(json.load(open('tratti.json'))): E.append(dict(id=id_,ch=ch,k=k,f=f,m=m,p=bool(p),r=r,g=g,t=1000+i))
    for ch in json.load(open('reset.json')): E.append(dict(id='reset-'+ch,ch=ch,k='reset'))
    return E
def shape(e):
    if e['k']=='settore': return SEC[e['sid']]
    g=e['g'];pts=list(zip(g[::2],g[1::2]))
    if e['k']=='lazo': return Polygon(pts).buffer(0) if len(pts)>2 else Polygon()
    return (Point(pts[0]) if len(pts)==1 else LineString(pts)).buffer(e['r'])
def stato(i,E):
    r=max([ci[e['ch']] for e in E if e['k']=='reset' and ci[e['ch']]<=i] or [0])
    eds=[e for e in E if e['k']!='reset' and r<=ci[e['ch']]<=i and (e['p'] or ci[e['ch']]==i)]
    eds.sort(key=lambda e:(ci[e['ch']],e['t']))
    lay={};col={};ordr=[]
    for f in reversed(C[caps[i]]):
        lay[f['f']]=lay.get(f['f'],Polygon()).union(poly(f['p']));col[f['f']]=f['c']
        if f['f'] not in ordr: ordr.append(f['f'])
    for e in eds:
        s=shape(e)
        if e['m']=='out' or e['f']=='vuoto':
            for f in ordr:
                if e['f']=='vuoto' or f==e['f']: lay[f]=lay[f].difference(s)
        else:
            for f in ordr:
                if f!=e['f']: lay[f]=lay[f].difference(s)
            if e['f'] not in lay: lay[e['f']]=Polygon();ordr.append(e['f']);col[e['f']]=IDX['fazioni'].get(e['f'],{}).get('c','#f0f')
            lay[e['f']]=lay[e['f']].union(s)
    return [(f,col[f],lay[f]) for f in ordr]
