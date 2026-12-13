# Verso Kafrene: prima il triangolo fra Biox Detour, Grande Rotta Gran e confine, poi la parte in alto fino alle Colonie (Pietro, 13 dicembre 2026)
import json,pickle
from shapely.geometry import Polygon,LineString,box,Point
from shapely.ops import unary_union,polygonize
C=json.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/core.json'))
GG=json.load(open('/home/claude/editor_carte/galassia.json'));SEC={x['n']:unary_union([Polygon(p[0],p[1:]).buffer(0) for p in x['p']]) for x in GG['settori']}
P=pickle.load(open('/home/claude/geo/impero_finale.pkl','rb')); ST=P['STG']; HE=P['HE']; HH=P['HH']
OTH=unary_union([g for *_,g in P['OTH']])
RG=json.load(open('/home/claude/build/regioni.json'))
def rg(k):
    v=RG[k]; return Polygon(v).buffer(0) if isinstance(v[0][0],(int,float)) else unary_union([Polygon(p).buffer(0) for p in v])
B=box(560,880,900,1260); emp=ST['fin']['emp']
lines=[emp.boundary.intersection(B),HE.boundary.intersection(B),B.boundary]
for r in C['routes']:
    if r['name'] in ('Biox Detour','Grande Rotta Gran',"Burke's Trailing"):
        for ln in r['lines']: lines.append(LineString([(p[0],p[1]) for p in ln]).intersection(B))
for k in ['core','col','inn','exp']: lines.append(rg(k).boundary.intersection(B))
faces=[f for f in polygonize(unary_union(lines)) if f.area>5 and HE.buffer(1).contains(f.representative_point()) and not emp.buffer(0.5).contains(f.representative_point())]
def face_at(x,y): return [f for f in faces if f.buffer(0.01).contains(Point(x,y))]
def smooth(g):
    g=g.buffer(8).buffer(-8).buffer(-2).buffer(2)
    return unary_union([q for q in getattr(g,'geoms',[g]) if q.area>=40])
def grow(e,add): return smooth(e.union(add.difference(HH).difference(OTH))).difference(HH).difference(OTH)
tri=unary_union(face_at(705,1172)+face_at(675,1180))
MASK=Point(690,1195).buffer(85)        # solo la zona sotto, che sale fino a Kafrene; niente a sinistra di Tapani
def ring(e,d): return e.buffer(d).intersection(HE).intersection(MASK)
def fillholes(g,mx=3000):
    out=[]
    for q in getattr(g,'geoms',[g]):
        if q.geom_type!='Polygon': continue
        out.append(Polygon(q.exterior,[r for r in q.interiors if Polygon(r).area>mx or Polygon(r).intersection(HH.union(OTH)).area>0.3*Polygon(r).area]))
    return unary_union(out)
S1=['Thand','Montitian Grant','Extorin','Great Agash','Chitarghar','Itopol','Andirma']
S2=['Jidlor Marches','Marzoon','Semagi','Kalakan','Chrenthoa','Thuldin S Grant','Trailing Grant']
S3=['Almak','Corbett','Elbaran','Graador','Aldino']
def secs(l): return unary_union([SEC[n] for n in l]).intersection(HE)
plan=[('impero-macchina','tri'),('impero-ferrix',None),('impero-spettri',secs(S1)),('impero-malachor',None),('impero-nozze',secs(S2)),('impero-alderaan',None),('impero-ghorman',secs(S3)),('impero-atollon',None),('impero-liberazione',None)]
e=emp
out=[]
for ch,add in plan:
    if add=='tri': e=grow(e,tri)
    elif add is not None:
        e=fillholes(grow(e,add))
        e=e.union(e.buffer(10).buffer(-10).intersection(Point(690,1190).buffer(110)).intersection(HE)).buffer(-3).buffer(3).difference(HH).difference(OTH)   # chiude insenature e dentelli
    e=fillholes(e)
    out.append((ch,e))
J=SEC['Terrabe'].difference(HH).difference(OTH); eJ=unary_union([e,J])
out+=[('impero-luthen',eJ),('impero-jedha',eJ),('impero-scarif',eJ)]
for ch,g in out:
    ST['k_'+ch]=dict(emp=g,hutt=HH,misto=None,pockets=[],excis=None); print(ch,round(g.area),len(getattr(g,'geoms',[g])))
pickle.dump(P,open('/home/claude/geo/impero_finale.pkl','wb'))
pickle.dump(faces,open('/tmp/faces.pkl','wb'))
