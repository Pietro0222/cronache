# Buchi fra aree confinanti: i vuoti chiusi (racchiusi dalle aree per più dell'80% del bordo) e non troppo grandi
# vanno all'area con cui condividono il confine più lungo. Restano i vuoti aperti verso l'esterno e quelli grandi (spazio non rivendicato).
import re,json,hashlib
from shapely.geometry import Polygon,MultiPolygon
from shapely.ops import unary_union
P='/home/claude/cronache/index.html'
s=open(P).read()
a=s.index('const AREAS=')+len('const AREAS=');A,end=json.JSONDecoder().raw_decode(s[a:])
AX=dict(A)
for m in re.finditer(r'Object\.assign\(AREAS,',s):
    o,_=json.JSONDecoder().raw_decode(s[m.end():]); AX.update(o)
def geo(p):
    if isinstance(p[0][0],list):
        g=Polygon(p[0]).buffer(0)
        for r in p[1:]: g=g.symmetric_difference(Polygon(r).buffer(0))
        return g
    return Polygon(p).buffer(0)
G={}
def g(k):
    if k not in G: G[k]=geo(AX[k]['poly'])
    return G[k]
def enc(g):
    R=[]
    for q in (g.geoms if isinstance(g,MultiPolygon) else [g]):
        if q.area<30: continue
        q=q.simplify(0.3)
        R.append([[round(x,1),round(y,1)] for x,y in q.exterior.coords])
        R+=[[[round(x,1),round(y,1)] for x,y in r.coords] for r in q.interiors if Polygon(r).area>30]
    return None if not R else (R[0] if len(R)==1 else R)
bg=lambda k:AX[k]['name'].startswith('Galassia esplorata')
MAXGAP=12000; MAXHOLE=3000
NEW={}
def fills(ks):
    ks=[k for k in ks if k in AX and AX[k].get('poly') and not bg(k)]
    if not ks: return {}
    U=unary_union([g(k) for k in ks])
    C=U.buffer(25,join_style=1).buffer(-25,join_style=1).difference(U)
    gaps=[q for q in (C.geoms if isinstance(C,MultiPolygon) else [C]) if q.area>=20 and q.area<=MAXGAP and q.exterior.intersection(U.buffer(1.5)).length>0.8*q.exterior.length]
    for q in (U.geoms if isinstance(U,MultiPolygon) else [U]):
        for r in q.interiors:
            h=Polygon(r)
            nb=[k for k in ks if g(k).distance(h)<1.5]
            if 20<=h.area<=(MAXHOLE if len(nb)<2 else MAXGAP):
                hd=h.difference(U)
                gaps+=[x for x in (hd.geoms if isinstance(hd,MultiPolygon) else [hd]) if x.area>=20 and x.geom_type=='Polygon']
    add={}
    for q in gaps:
        best=max(ks,key=lambda k:q.exterior.intersection(g(k).buffer(1.5)).length)
        add.setdefault(best,[]).append(q)
    out={}
    for k,qs in add.items():
        others=unary_union([g(x) for x in ks if x!=k]) if len(ks)>1 else Polygon()
        addg=unary_union([q.buffer(1.2,join_style=1) for q in qs]).difference(others)
        ng=unary_union([g(k),addg]).buffer(0.6,join_style=1).buffer(-0.6,join_style=1)
        out[k]=ng
    return out
def newkey(k,ks,ng):
    base=k[:-1] if k.endswith('L') and k[:-1] in AX else k
    nk=base+'_f'+hashlib.md5((','.join(ks)).encode()).hexdigest()[:5]
    return nk
mi=s.index('const MAPS={'); me=s.index('\n};',mi); lines=s[mi:me].split('\n')
nfill=0
for i,l in enumerate(lines):
    m=re.match(r"( '?[\w-]+'?:\{)(.*)(\},?)$",l)
    if not m: continue
    body=m.group(2); head=body.split('lgm:')[0]; tail=body[len(head):]
    ca=re.search(r"(?<![\w])ar:\[([^\]]*)\]",head)
    cn=re.findall(r"'([\w-]+)'",ca.group(1)) if ca else []
    lm=re.search(r"lgm:\{([^{}]*)\}",tail); la=re.search(r"ar:\[([^\]]*)\]",lm.group(1)) if lm else None
    # canon (e Legends per sostituzione k+'L' quando la carta non ha un elenco Legends proprio)
    fc=fills(cn); ren={}
    for k,ng in fc.items():
        nk=newkey(k,cn,ng); e=enc(ng)
        if e: NEW[nk]=dict(AX[k],poly=e); ren[k]=nk; nfill+=1
    if not la:
        ksl=[k+'L' if k+'L' in AX else k for k in cn]
        fl=fills(ksl)
        for kl,ng in fl.items():
            k=kl[:-1] if kl.endswith('L') and kl[:-1] in AX else kl
            nk=ren.get(k) or newkey(k,cn,ng)
            if nk not in NEW: NEW[nk]=dict(AX[k])  # stessa area in canon
            ren[k]=nk
            e=enc(ng)
            if e: NEW[nk+'L']=dict(AX[k],poly=e); nfill+=1
        # aree rinominate senza variante Legends propria ma con L originale: copia la L
        for k,nk in ren.items():
            if nk+'L' not in NEW and k+'L' in AX: NEW[nk+'L']=AX[k+'L']
    newhead=head.replace(ca.group(0),'ar:['+','.join("'%s'"%ren.get(k,k) for k in cn)+']',1) if ca else head
    if la:
        lg=re.findall(r"'([\w-]+)'",la.group(1)); fl=fills(lg); rl={}
        for k,ng in fl.items():
            nk=newkey(k,lg,ng); e=enc(ng)
            if e: NEW[nk]=dict(AX[k],poly=e); rl[k]=nk; nfill+=1
        tail=tail.replace(la.group(0),'ar:['+','.join("'%s'"%rl.get(k,k) for k in lg)+']',1)
    lines[i]=m.group(1)+newhead+tail+m.group(3)
s=s[:mi]+'\n'.join(lines)+s[me:]
a=s.index('const AREAS=')+len('const AREAS=');A,end=json.JSONDecoder().raw_decode(s[a:])
A.update(NEW); s=s[:a]+json.dumps(A,ensure_ascii=False,separators=(',',':'))+s[a+end:]
open(P,'w').write(s)
print('vuoti riempiti:',nfill,'aree nuove:',len(NEW))
