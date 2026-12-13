# Evoluzione dell'Impero dal 35 al Vol. IV, una sola carta per capitolo (canon + Legends che riempie i vuoti). Pietro, 12 dicembre 2026
import pickle,json
from shapely.geometry import Point,Polygon
from shapely.ops import unary_union
d=pickle.load(open('/home/claude/geo/prova11.pkl','rb'))
S,R=pickle.load(open('/home/claude/evo/evo3_finale.pkl','rb'))
GG=json.load(open('/home/claude/editor_carte/galassia.json'));G={x[0]:(x[1],x[2]) for x in GG['sistemi']}
SEC={x['n']:unary_union([Polygon(p[0],p[1:]).buffer(0) for p in x['p']]) for x in GG['settori']}
E=json.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/eras.json'))['eras']
def gp(mp): return unary_union([Polygon(p[0],[h for h in p[1:] if len(h)>=3]).buffer(0) for p in mp['polys']])
HE,HH=gp(E['gcw']['ph'][0]['e']),gp(E['gcw']['ph'][0]['h'])
SW,NP,MAND,M0,H0,ryl,SHA=d['SW'],d['NP'],d['MAND'],d['M0'],d['H0'],d['ryl'],d['SHA']
U={f:(n,c,g) for f,n,c,g in R['caduta-utapau']}
REPu,CISu=U['rep'][2],U['ev:CIS'][2]
OTH=[(f,n,c,g) for f,n,c,g in R['caduta-utapau'] if f in('chiss','corp','hapes','neutr','centr')]
others=unary_union([g for *_,g in OTH])
def big(g,mn=5): return unary_union([q for q in getattr(g,'geoms',[g]) if q.geom_type=='Polygon' and q.area>=mn])
def fix(e,occ):
    out=[]
    for q in getattr(e,'geoms',[e]):
        if q.geom_type!='Polygon' or q.area<5: continue
        keep=[r for r in q.interiors if Polygon(r).area>=25 or Polygon(r).intersection(occ).area>0.5*Polygon(r).area]
        out.append(Polygon(q.exterior,keep))
    return unary_union(out).difference(occ)
# Spazio Hutt: settori a ondate, fino alla forma HOLOMAP esatta
HA=H0.difference(ryl).buffer(2).buffer(-2)
L=HA.difference(HH)
W={'36':['Arkanis','Mytaranor','Axion','Dalchon','Hunnoverrs'],
 '37':['Suolriep','Tharin','Calaron','Kessel','Bheriz','Cadma','Bortele','Halla','Elochar','Metatessu'],
 'kessel':['Lannik Space','Lannik Wilds','Maerdocian','Aida','Indra Su Mar','Ombakond','Cyrillian Protectorate','Daalang','Dohlbani','Endocray','Klina','Grohl','Ferra','Venzeiia','Parcelus','Kastolar','Trax','Teraab','Circarpous'],
 'anni':['Baxel','Albanin','Al Nasrl','Zoraster','Galov','Tammuz','Yminis','Quiberon','Herios','Sevetta','Instrop','Bitrose','Arboo']}
order=['36','37','kessel','anni','fine']
st={n:k for k,v in W.items() for n in v}
lost=[n for n,g in SEC.items() if g.intersection(L).area>1]
for n in lost: st.setdefault(n,'fine')
pcs={k:[] for k in order}
for n in lost: pcs[st[n]].append(SEC[n].intersection(L))
rest=L.difference(unary_union([SEC[n] for n in lost]))
for q in getattr(rest,'geoms',[rest]):
    if q.geom_type=='Polygon' and not q.is_empty:
        n=min(lost,key=lambda n:SEC[n].distance(q)); pcs[st[n]].append(q)
HT={};acc=Polygon();prev=HA
for k in order:
    acc=acc.union(unary_union(pcs[k]))
    if k=='fine': HT[k]=HH; break
    h=HA.difference(acc.buffer(0.8)).union(HH)
    h=h.buffer(-6).buffer(6).buffer(5).buffer(-5)   # niente punte e dentelli lungo i tagli di settore
    h=max(getattr(h,'geoms',[h]),key=lambda q:q.area); h=Polygon(h.exterior).intersection(prev)
    h=max(getattr(h,'geoms',[h]),key=lambda q:q.area).buffer(1).buffer(-1)
    h=max(getattr(h,'geoms',[h]),key=lambda q:q.area)
    HT[k]=h; prev=h
# territori oltre i vecchi confini, presi a pezzi di settore attorno ai luoghi delle campagne
def chunk(names,base,rad=40):
    Dd=HE.difference(base)
    sel=[g for n,g in SEC.items() if any(g.buffer(0.5).contains(Point(*G[s])) or g.centroid.distance(Point(*G[s]))<rad for s in names)]
    return big(unary_union(sel).intersection(Dd).buffer(1).buffer(-1),20)
core=unary_union([REPu,CISu,MAND,ryl,SHA,H0,M0])
C37=chunk(['Vardoss','Bimmiel'],core)
CWR=chunk(['Pendaxa','Fanha','Bryndar','Tosste','Ogoth Tiir','Kelrodo-Ai'],core.union(C37),45)
CTE=chunk(['Tervissis','Zygerria'],core.union(C37).union(CWR),40)
CAS=chunk(['Asation','Jelucan'],core.union(C37).union(CWR).union(CTE),45)
STG={}
def mk(name,emp,hutt,misto,pockets,excis=None):
    occ=others.union(hutt).union(unary_union(pockets) if pockets else Polygon())
    if misto is not None: occ=occ.union(misto)
    if excis is not None: occ=occ.union(excis)
    STG[name]=dict(emp=fix(emp.buffer(0.3).buffer(-0.3),occ),hutt=hutt,misto=misto,pockets=pockets,excis=excis)
HUc=H0.difference(ryl)
mk('35',REPu,H0,M0,[SW,NP],excis=CISu.difference(SW).difference(NP))
e36=unary_union([REPu,CISu,MAND,ryl,HUc.difference(HT['36'])]); mk('36',e36,HT['36'],M0,[SW,NP])
e37=unary_union([e36,SHA,C37,NP,HUc.difference(HT['37'])]); mk('37',e37,HT['37'],M0,[SW])
eWR=unary_union([e37,SW,CWR]); mk('wr',eWR,HT['37'],M0,[])
eTE=unary_union([eWR,CTE]); mk('te',eTE,HT['37'],M0,[])
eKE=unary_union([eTE,M0,HUc.difference(HT['kessel'])]); mk('ke',eKE,HT['kessel'],None,[])
eAN=unary_union([eKE,CAS,HUc.difference(HT['anni'])]); mk('an',eAN,HT['anni'],None,[])
for k,v in STG.items(): print(k,round(v['emp'].area),round(v['hutt'].area),[round(p.area) for p in v['pockets']])
print('chunks',round(C37.area),round(CWR.area),round(CTE.area),round(CAS.area),'HE',round(HE.area))
pickle.dump(dict(STG=STG,HE=HE,HH=HH,OTH=OTH),open('/home/claude/geo/impero_finale.pkl','wb'))
