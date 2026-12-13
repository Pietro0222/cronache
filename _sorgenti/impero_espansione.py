import pickle,json,numpy as np,cv2,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
exec(open('/tmp/plotsafe.py').read())
from shapely.geometry import Polygon,Point,LineString,box
from shapely.ops import unary_union,polygonize
X0,Y0,STEP,W,H=300,300,1.0,1200,1300
def to_px(x,y): return ((x-X0)/STEP,(y-Y0)/STEP)
def raster(g):
    m=np.zeros((H,W),np.uint8)
    for q in getattr(g,'geoms',[g]):
        if q.geom_type!='Polygon' or q.is_empty: continue
        cv2.fillPoly(m,[np.array([to_px(x,y) for x,y in q.exterior.coords],np.int32)],1)
        for r in q.interiors: cv2.fillPoly(m,[np.array([to_px(x,y) for x,y in r.coords],np.int32)],0)
    return m
def vector(mask):
    cs,hier=cv2.findContours(mask.astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    out=[]
    if hier is None: return Polygon()
    for i,c in enumerate(cs):
        if hier[0][i][3]!=-1 or cv2.contourArea(c)<30: continue
        holes=[];j=hier[0][i][2]
        while j!=-1:
            if cv2.contourArea(cs[j])>30: holes.append([(X0+p[0][0]*STEP,Y0+p[0][1]*STEP) for p in cs[j]])
            j=hier[0][j][0]
        out.append(Polygon([(X0+p[0][0]*STEP,Y0+p[0][1]*STEP) for p in c],holes).buffer(0))
    return unary_union(out).simplify(0.4)
def sdf(m):
    inside=cv2.distanceTransform(m,cv2.DIST_L2,5); outside=cv2.distanceTransform(1-m,cv2.DIST_L2,5)
    return outside-inside
S,R=pickle.load(open('/home/claude/evo/evo3_finale.pkl','rb'))
GG=json.load(open('/home/claude/editor_carte/galassia.json'))
G={x[0]:(x[1],x[2]) for x in GG['sistemi']}
SEC={x['n']:unary_union([Polygon(p[0],p[1:]).buffer(0) for p in x['p']]) for x in GG['settori']}
pre={f:(n,c,g) for f,n,c,g in R['caduta-tyranus']}
REP=pre['rep'][2]; H0=pre['hutt'][2]; M0=pre['misto'][2]; MAND=pre['mand'][2]; CEN=pre['centr'][2]
H1=pickle.load(open('hutt.pkl','rb'))['H1']
ryl=unary_union([g for n,g in SEC.items() if g.buffer(1).contains(Point(*G['Ryloth']))]).intersection(H0)
cisU=[g for f,n,c,g in R['caduta-utapau'] if f=='ev:CIS'][0]
cis_out=cisU.difference(REP).difference(H0).difference(M0)
# sacca sud-ovest: tra la rotta Kinyen-Cerea, la rotta di Eriadu e la rotta Gerrenthum-Eriadu (che restano)
r6=GG['rotte'][6]; r31=GG['rotte'][31]; r49=GG['rotte'][49]
seg31=[tuple(p) for p in r31 if 1190<=p[1]<=G['Eriadu'][1]+0.5]
r49s=[tuple(p) for p in r49]
if r49s[0][0]<r49s[-1][0]: r49s=list(reversed(r49s))   # da Eriadu verso Gerrenthum
ring=[(470,r6[-1][1])]+[tuple(p) for p in reversed(r6)]+seg31+r49s+[(470,r49s[-1][1])]
r32=[tuple(p) for p in GG['rotte'][32]]
ie=min(range(len(r32)),key=lambda i:(r32[i][0]-G['Eriadu'][0])**2+(r32[i][1]-G['Eriadu'][1])**2)
seg32=r32[ie:]
ring=[(470,r6[-1][1])]+[tuple(p) for p in reversed(r6)]+seg31+seg32+[(seg32[-1][0],1600),(470,1600)]
cut=Polygon(ring).buffer(0)
SW=REP.intersection(cut).difference(LineString(r31).buffer(6)).difference(LineString(seg32).buffer(6)).buffer(3).buffer(-3)
SW=unary_union([q for q in getattr(SW,'geoms',[SW]) if q.area>40])
r6p=[tuple(p) for p in r6]
strip=Polygon(r6p+[(x,y-30) for x,y in reversed(r6p)]).buffer(0).intersection(REP)
strip=unary_union([q for q in getattr(strip,'geoms',[strip]) if q.geom_type=='Polygon' and q.area>2])
print('strip',round(strip.area))
SW=SW.union(strip).union(Point(*G['Cerea']).buffer(14).intersection(REP)).union(LineString(r6p).buffer(4).intersection(REP)).buffer(2).buffer(-2)
NP=unary_union([LineString([G[a],G[b]]).buffer(11) for a,b in [('Bimmiel','Argazda'),('Argazda','Ciutric'),('Ciutric','Shaum Hii'),('Shaum Hii','Bimmiel')]]).buffer(4).buffer(-4).intersection(REP)
r4=[tuple(p) for p in GG['rotte'][4]]; r79=[tuple(p) for p in GG['rotte'][79]]
def near(r,pt): return min(range(len(r)),key=lambda i:(r[i][0]-pt[0])**2+(r[i][1]-pt[1])**2)
a4=near(r4,G['Shaum Hii']); b4=near(r4,r79[0])
seg4=r4[a4:b4+1] if a4<b4 else list(reversed(r4[b4:a4+1]))
ringN=seg4+r79+[(G['Tangrene'][0],440),(G['Shaum Hii'][0],440)]
NP=NP.union(Polygon(ringN).buffer(0).intersection(REP)).buffer(2).buffer(-2)
NP=NP.difference(LineString(r4).buffer(5)).difference(LineString(r79).buffer(5)).buffer(2).buffer(-2)
NP=max(getattr(NP,'geoms',[NP]),key=lambda q:q.area)
# Spazio Hutt: conquista settore per settore
HA=H0.difference(ryl).buffer(2).buffer(-2)
L=HA.difference(H1)
WAVE={'36':['Arkanis','Mytaranor','Axion','Dalchon','Hunnoverrs'],
 '37':['Suolriep','Tharin','Calaron','Kessel','Bheriz','Cadma','Bortele','Halla','Elochar','Metatessu'],
 '39':['Lannik Space','Lannik Wilds','Maerdocian','Aida','Indra Su Mar','Ombakond','Cyrillian Protectorate','Daalang','Dohlbani','Endocray','Klina','Grohl','Ferra','Venzeiia','Parcelus','Kastolar','Trax','Teraab'],
 '38':['Baxel','Albanin','Al Nasrl','Zoraster','Galov','Tammuz','Yminis','Quiberon','Herios','Sevetta','Instrop','Bitrose','Arboo']}
order=['36','37','38','39','IV']
stage={n:k for k,v in WAVE.items() for n in v}
lostsec=[n for n,g in SEC.items() if g.intersection(L).area>1]
for n in lostsec: stage.setdefault(n,'IV')
# pezzi fuori settore: allo stadio del settore più vicino
pieces={k:[] for k in order}
for n in lostsec: pieces[stage[n]].append(SEC[n].intersection(L))
rest=L.difference(unary_union([SEC[n] for n in lostsec]))
for q in getattr(rest,'geoms',[rest]):
    if q.is_empty or q.geom_type!='Polygon': continue
    n=min(lostsec,key=lambda n:SEC[n].distance(q)); pieces[stage[n]].append(q)
HT={};acc=Polygon()
for k in order:
    acc=acc.union(unary_union(pieces[k]))
    HT[k]=H1 if k=='IV' else HA.difference(acc.buffer(0.8)).buffer(1.5).buffer(-1.5)
    HT[k]=unary_union([q for q in getattr(HT[k],'geoms',[HT[k]]) if q.area>25])
# pulizia: solo il corpo principale (quello con la forma HOLOMAP), senza buchi, sempre contenuto nel passo prima
prev=HA
for k2 in order:
    g=HT[k2].union(H1)
    g=max(getattr(g,'geoms',[g]),key=lambda q:q.area)
    g=Polygon(g.exterior).intersection(prev).union(H1)
    g=max(getattr(g,'geoms',[g]),key=lambda q:q.area)
    HT[k2]=g.buffer(1).buffer(-1); prev=HT[k2]
SHA=SEC['Shadola'].union(SEC['Jubilar']).buffer(1).buffer(-1)
base_emp=REP.union(cis_out).union(MAND).union(ryl).union(CEN).union(M0)
EMP={}
EMP['36']=base_emp.difference(SW).difference(NP).union(H0.difference(HT['36']))
for k in ['37','38','39']: EMP[k]=base_emp.difference(SW).union(SHA).union(H0.difference(HT[k]))
EMP['IV']=base_emp.union(SHA).union(H0.difference(H1))
def fillbox(g,bx):
    out=[]
    for q in getattr(g,'geoms',[g]):
        if q.geom_type!='Polygon': continue
        keep=[r for r in q.interiors if not Polygon(r).intersects(bx)]
        out.append(Polygon(q.exterior,keep))
    return unary_union(out)
JB=box(1215,690,1285,750)
for kk in EMP: EMP[kk]=fillbox(EMP[kk],JB)
print('buchi jub',{kk:sum(1 for q in getattr(EMP[kk],'geoms',[EMP[kk]]) for r in q.interiors if Polygon(r).intersects(JB)) for kk in EMP})
REP33=REP.difference(SW).difference(NP)
pickle.dump(dict(SW=SW,NP=NP,HT=HT,EMP=EMP,REP33=REP33,cis_out=cis_out,ryl=ryl),open('prova10.pkl','wb'))
fr=[('33–35 · fine guerra (Legends)',None,'33'),('36 · nasce l\'Impero','36','36'),('37','37','37'),('38','38','38'),('39','39','39'),('Vol. IV · 17 BBY','IV','IV')]
fig,axs=plt.subplots(2,3,figsize=(24,22))
for ax,(t,k,_) in zip(axs.flat,fr):
    if k is None:
        plot_polygon(REP33.union(M0),ax=ax,color='#4f8dff',alpha=.85,add_points=False); plot_polygon(H0,ax=ax,color='#3fd46a',add_points=False)
        for g in [SW,NP]: plot_polygon(g,ax=ax,color='#7a2a33',alpha=.9,add_points=False)
        plot_polygon(MAND,ax=ax,color='#c9b458',add_points=False); plot_polygon(CEN,ax=ax,color='#c7b37a',add_points=False)
    else:
        plot_polygon(EMP[k].difference(HT[k]),ax=ax,color='#e8323c',alpha=.85,add_points=False)
        lost=[SW,NP] if k=='36' else [SW] if k in('37','38','39') else []
        for g in lost: plot_polygon(g,ax=ax,color='#7a2a33',alpha=.9,add_points=False)
        plot_polygon(HT[k],ax=ax,color='#3fd46a',alpha=.95,add_points=False)
    for f in ['chiss','hapes','corp']: plot_polygon(pre[f][2],ax=ax,color=pre[f][1],add_points=False)
    for nm in ['Eriadu','Kinyen','Cerea','Bomis Koori','Ciutric','Mandalore','Ryloth','Kessel','Toydaria','Gand','Jubilar','Hoth','Geonosis','Saleucami','Nooli','Kashyyyk']:
        ax.plot(*G[nm],'k.',ms=4);ax.text(G[nm][0]+3,G[nm][1],nm,fontsize=10)
    ax.set_xlim(480,1400);ax.set_ylim(1500,420);ax.set_aspect('equal');ax.axis('off');ax.set_title(t,fontsize=18)
plt.tight_layout();plt.savefig('/tmp/prova_impero10.png',dpi=40)
print(round(SW.area),round(NP.area),{k:round(v.area) for k,v in HT.items()})
