# Genera le aree della Repubblica (canon stimata e Legends da The Essential Atlas) e dello Spazio Hutt per epoca
import re,json,pickle
from shapely.geometry import Polygon,MultiPolygon
from shapely.ops import unary_union
def chaikin(c,n=3):
    for _ in range(n):
        o=[]
        for i in range(len(c)-1):
            (x0,y0),(x1,y1)=c[i],c[i+1]
            o+= [(0.75*x0+0.25*x1,0.75*y0+0.25*y1),(0.25*x0+0.75*x1,0.25*y0+0.75*y1)]
        c=o+[o[0]]
    return c
def smooth(g,r=6):
    g=g.buffer(r,join_style=1).buffer(-r,join_style=1)
    if isinstance(g,MultiPolygon): g=max(g.geoms,key=lambda x:x.area)
    return Polygon(chaikin(list(g.exterior.coords)))
s=open('/home/claude/cronache/index.html').read(); ai=s.index('const AREAS={')
def area(k):
    m=re.search(r'"%s"\s*:\s*\{\s*"name"\s*:\s*"[^"]*".*?"poly"\s*:\s*(\[\[.*?\]\])\s*\}'%k,s[ai:],re.S)
    p=json.loads(m.group(1))
    if isinstance(p[0][0],list): return unary_union([Polygon(x).buffer(0) for x in p])
    return Polygon(p).buffer(0)
c=json.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/core.json'))
R=lambda k:Polygon(c[k][0]).buffer(0)
hm=json.load(open('/home/claude/build/atlas/atlas_polys_hm.json'))
P={k:Polygon(v).buffer(0) for k,v in hm.items()}
P={k:smooth(v) for k,v in P.items()}
mand=area('mand'); sith=area('sithemp'); nsw=unary_union([area('nsw%d'%i) for i in range(1,7)])
def enc(g,sm=False):
    g=g.simplify(0.6 if sm else 1.5)
    if isinstance(g,MultiPolygon): g=max(g.geoms,key=lambda x:x.area)
    return [[round(a,1),round(b,1)] for a,b in g.exterior.coords]
out={}
LC='#a77be6'; NOTE='confini stimati dalle carte di The Essential Atlas'
out['lgr1']={'name':'Repubblica Galattica, c. 22.000 BBY','note':NOTE,'col':LC,'poly':enc(P['lgr1'].difference(P['hutt1']),True)}
out['lgr2']={'name':'Repubblica Galattica, c. 4000 BBY','note':NOTE,'col':LC,'poly':enc(P['lgr2'].difference(unary_union([P['hutt2'],mand,sith])),True)}
out['lgr3']={'name':'Repubblica Galattica, c. 1000 BBY','note':NOTE,'col':LC,'poly':enc(P['lgr3'].difference(unary_union([P['hutt3'],nsw])),True)}
HC='#3fd46a'
out['hutt2']={'name':'Spazio Hutt, c. 4000 BBY','note':NOTE,'col':HC,'poly':enc(P['hutt2'],True)}
out['hutt3']={'name':'Spazio Hutt, c. 1000 BBY','note':NOTE,'col':HC,'poly':enc(P['hutt3'],True)}
CC='#4f8dff'; CN='stima: nessuna fonte canon ne traccia i confini'
out['crep1']={'name':'Repubblica Galattica, stima per le prime epoche','note':CN,'col':CC,'poly':enc(R('colRegion'))}
out['crep2']={'name':"Repubblica Galattica, stima per l'epoca antica",'note':CN,'col':CC,'poly':enc(R('expRegion'))}
out['crep3']={'name':'Repubblica Galattica, stima intorno al 1000 BBY','note':CN,'col':CC,'poly':enc(R('midRegion').difference(R('huttRegion')))}
json.dump(out,open('/home/claude/build/atlas/rep_areas.json','w'),ensure_ascii=False)
print({k:len(v['poly']) for k,v in out.items()})
