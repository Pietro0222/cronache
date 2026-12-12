import json,pickle
exec(open('rend.py').read().split('def loadE')[0])
exec(open('/home/claude/build/evo/chiusura.py').read())
from shapely.geometry import Polygon,LineString,Point
def loadE():
    E=[]
    for i,(id_,ch,f,m,sid,p) in enumerate(json.load(open('settori_fix.json'))): E.append(dict(id=id_,ch=ch,k='settore',f=f,m=m,sid=sid,p=bool(p),t=i))
    T=json.load(open('tratti.json'))+json.load(open('tratti2.json'))
    for i,(id_,ch,k,f,m,p,r,g) in enumerate(T): E.append(dict(id=id_,ch=ch,k=k,f=f,m=m,p=bool(p),r=r,g=g,t=1000+i))
    for ch in ['mandalore-grande','guerra-civile-jedi','frontiera']: E.append(dict(id='reset-'+ch,ch=ch,k='reset'))
    return E
def shape(e):
    if e['k']=='settore': return SEC[e['sid']]
    g=e['g'];pts=list(zip(g[::2],g[1::2]))
    if e['k']=='lazo': return Polygon(pts).buffer(0) if len(pts)>2 else Polygon()
    return (Point(pts[0]) if len(pts)==1 else LineString(pts)).buffer(e['r'])
fam=lambda f: ' '.join(f.replace(',',' ').split()[:2]) if f.startswith('ev:') else f
FZ=IDX['fazioni']
def stato(i,E):
    r=max([ci[e['ch']] for e in E if e['k']=='reset' and ci[e['ch']]<=i] or [0])
    eds=[e for e in E if e['k']!='reset' and r<=ci[e['ch']]<=i and (e['p'] or ci[e['ch']]==i)]
    eds.sort(key=lambda e:(ci[e['ch']],e['t']))
    lay={};meta={};ordr=[]
    for f in reversed(C[caps[i]]):
        lay[f['f']]=lay.get(f['f'],Polygon()).union(poly(f['p']));meta[f['f']]=(f['n'],f['c'])
        if f['f'] not in ordr: ordr.append(f['f'])
    D=Polygon()
    for e in eds:
        s=shape(e); D=D.union(s)
        f0=e['f']; f=f0 if f0 in lay else next((k for k in ordr if fam(k)==fam(f0)),f0)
        if e['m']=='out':
            if f in lay: lay[f]=lay[f].difference(s)
        else:
            for k in ordr:
                if k!=f: lay[k]=lay[k].difference(s)
            if f not in lay:
                lay[f]=Polygon();ordr.append(f);meta[f]=(FZ.get(f,{}).get('n',e.get('f')),FZ.get(f,{}).get('c','#888'))
            lay[f]=lay[f].union(s)
    return ordr,lay,meta,D
import shapely
def sdiff(a,b):
    try: return a.difference(b)
    except Exception:
        return shapely.set_precision(a.buffer(0),0.01).difference(shapely.set_precision(b.buffer(0),0.01))
def smooth(lay,ordr,D):
    if D.is_empty: return lay
    Z=D.buffer(6); Zb=Z.buffer(10)
    allg={f:lay[f].intersection(Zb) for f in ordr}
    out={}
    for f in ordr:
        g=lay[f]; gz=allg[f]
        others=unary_union([allg[k] for k in ordr if k!=f])
        cl=gz.buffer(4).buffer(-4)                 # chiude tagli e buchi stretti lasciati dal pennello
        add=sdiff(sdiff(cl,gz),others)              # ma solo nello spazio vuoto
        sm=gz.union(add).buffer(-2).buffer(2)       # e toglie righe sottili
        out[f]=sdiff(g,Z).union(sm.intersection(Z)).buffer(0)
    for a in range(len(ordr)):
        for b in range(a+1,len(ordr)): out[ordr[a]]=sdiff(out[ordr[a]],out[ordr[b]].intersection(Z))
    return out
