import json,pickle,heapq,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
exec(open('/tmp/plotsafe.py').read())
from shapely.geometry import Point,Polygon,LineString
from shapely.ops import unary_union
from scipy.spatial import cKDTree
GG=json.load(open('/home/claude/editor_carte/galassia.json'));G={x[0]:(x[1],x[2]) for x in GG['sistemi']}
SEC={x['n']:unary_union([Polygon(p[0],p[1:]).buffer(0) for p in x['p']]) for x in GG['settori']}
P=pickle.load(open('impero_finale.pkl','rb'));EMP=P['STG']['k_impero-scarif']['emp'];HH=P['STG']['k_impero-scarif']['hutt'];OTH=P['OTH']
def secof(n):
    p=Point(*G[n]); return next((k for k,g in SEC.items() if g.buffer(.5).contains(p)),None)
# --- grafo delle rotte
pts=[];edges=[]
for r in GG['rotte']:
    base=len(pts);pts+= [tuple(q) for q in r]
    edges+=[(base+i,base+i+1) for i in range(len(r)-1)]
pts=np.array(pts);T=cKDTree(pts)
for i,j in T.query_pairs(4): edges.append((i,j))
adj=[[] for _ in pts]
for i,j in edges:
    d=float(np.hypot(*(pts[i]-pts[j])));adj[i].append((j,d));adj[j].append((i,d))
OFF=2.5  # fuori rotta costa di più
def dijkstra(src):  # src: list of (node,t0)
    D=np.full(len(pts),np.inf);h=[]
    for n,t in src:
        if t<D[n]: D[n]=t;heapq.heappush(h,(t,n))
    while h:
        t,n=heapq.heappop(h)
        if t>D[n]: continue
        for m,d in adj[n]:
            if t+d<D[m]: D[m]=t+d;heapq.heappush(h,(t+d,m))
    return D
V=38.0  # unità di mappa al mese lungo le rotte
SEEDS={'Chandrila':0,'Mon Calamari':0,'Bothawui':0,'Sullust':0,'Naboo':0,'Elom':0,'Endor':0,
       'Akiva':2,'Cerberon':4,'Chadawa':5,'Malastare':6,'Geonosis':6,'Sevarcos':6,'Arkanis':9,'Kuat':11,'Kashyyyk':11}
src=[]
for n,t in SEEDS.items():
    d,i=T.query(G[n]);src.append((i,t*V+d*OFF))
D=dijkstra(src)/V
# corridoio della ritirata: Coruscant -> Byss/Kalist -> Jakku -> Regioni Ignote
COR=LineString([G['Coruscant'],(700,930),G['Jakku'],(470,1010)])
def tsec(g):
    c=g.representative_point()
    best=np.inf
    for k in T.query_ball_point((c.x,c.y),60) or [T.query((c.x,c.y))[1]]:
        best=min(best,D[k]+np.hypot(*(pts[k]-(c.x,c.y)))*OFF/V)
    dc=COR.distance(c)
    if dc<80: best=max(best,11.2+(80-dc)/80*1.6)   # il corridoio si assottiglia per ultimo
    return best
TS={k:tsec(g) for k,g in SEC.items() if g.intersects(EMP)}
FORCE={secof('Hoth'):10.5,'Velcar':12.2,'Mytaranor':11.0}  # Iron Blockade, Ecressys, Tolruck
FORCE[secof('Coruscant')]=12.0
FORCE={k:v for k,v in FORCE.items() if k}
print(FORCE)
TS.update({k:v for k,v in FORCE.items()})
for n,t in SEEDS.items():
    k=secof(n)
    if k and k not in FORCE: TS[k]=min(TS.get(k,99),t)
WL={'Zsinj':['Quelii'],'Teradoc':['Maldrood'],'Lankin':['Lambda'],'Prentioch':['Sombure'],'Ciutric':['Ciutric'],
    'Kaine (Pentastar)':[secof('Entralla'),secof('Bastion')]}
WLEND={'Zsinj':8,'Teradoc':8,'Lankin':8,'Prentioch':5,'Ciutric':12,'Kaine (Pentastar)':99,'Harrsk':10}  # anni ABY
WLG={k:unary_union([SEC[s] for s in v]).intersection(EMP) for k,v in WL.items()}
WLG['Harrsk']=Point(*G['Kalist']).buffer(28).intersection(EMP)
WLK={x for v in WL.values() for x in v}
WLALL=unary_union(list(WLG.values()))
def smooth(g):
    g=g.intersection(EMP).buffer(4).buffer(-4)
    out=[]
    for q in getattr(g,'geoms',[g]):
        if q.geom_type!='Polygon': continue
        if q.area<900 and not any(q.buffer(3).contains(Point(*G[n])) for n in SEEDS): continue
        out.append(Polygon(q.exterior,[r for r in q.interiors if Polygon(r).area>3000]))
    return unary_union(out)
def smooth_imp(g):
    g=g.intersection(EMP).buffer(5).buffer(-5)
    return unary_union([Polygon(q.exterior) for q in getattr(g,'geoms',[g]) if q.geom_type=='Polygon' and q.area>40])
def nr_at(m):
    return smooth(unary_union([SEC[k] for k,t in TS.items() if t<=m]).difference(WLALL))
def wl_at(aby):
    return {k:g for k,g in WLG.items() if WLEND[k]>aby}
if __name__=='__main__':
    ST=[('Endor (4 ABY)',0,4,[]),
        ('Pochi mesi dopo: Akiva, Cerberon',4,4,['Akiva','Cerberon','Naboo']),
        ('Fine 4 ABY: Chadawa, Malastare, Geonosis',7,4,['Chadawa','Malastare','Geonosis','Sevarcos']),
        ('Inizio 5 ABY: Kuat, Kashyyyk, crollo del blocco di Anoat',11,5,['Kuat','Kashyyyk','Hoth']),
        ('Metà 5 ABY: l’Impero ridotto al Nucleo, flotta a Jakku',12.2,5,['Jakku','Coruscant']),
        ('Battaglia di Jakku (5 ABY)',12.5,5,['Jakku','Coruscant']),
        ('Concordanza (5 ABY): Coruscant ceduta',12.9,5,['Jakku','Coruscant']),
        ('Dopo il 9 ABY: Gideon su Mandalore, Elsbeth su Corvus',99,9,['Mandalore','Corvus'])]
    fig,axs=plt.subplots(2,4,figsize=(32,22))
    for ax,(t,m,aby,lab) in zip(axs.flat,ST):
        wl=wl_at(aby)
        nr=nr_at(m) if m<99 else smooth(EMP.difference(unary_union(list(wl.values()))))
        if m>=99: imp=unary_union([SEC[secof('Mandalore')].intersection(EMP) if secof('Mandalore') else Point(*G['Mandalore']).buffer(14),Point(*G['Corvus']).buffer(10)])
        elif m>12.6: imp=Point(*G['Jakku']).buffer(22)
        elif m>12 and m<12.3:
            pk=EMP.difference(nr_at(11)).difference(WLALL)
            RG=json.load(open('/home/claude/build/regioni.json'));v=RG['core']
            tube=(Polygon(v) if isinstance(v[0][0],(int,float)) else unary_union([Polygon(p) for p in v])).buffer(0)
            imp=unary_union([smooth_imp(pk.intersection(tube)).buffer(-6).buffer(6),Point(*G['Jakku']).buffer(22)])
        elif m>12: imp=unary_union([smooth_imp(unary_union([SEC[k] for k,t in TS.items() if t>m and k not in WLK]).union(SEC[secof('Coruscant')])),Point(*G['Jakku']).buffer(22)])
        else: imp=EMP
        plot_polygon(EMP,ax=ax,color='#e8323c',alpha=1,add_points=False)
        plot_polygon(HH,ax=ax,color='#3fd46a',alpha=1,add_points=False)
        for f,n,c,g in OTH:
            if f in('chiss','corp','hapes','centr'): plot_polygon(g,ax=ax,color=c,alpha=1,add_points=False)
        plot_polygon(nr,ax=ax,color='#3a7bd5',alpha=1,add_points=False)
        if m>12:
            plot_polygon(EMP,ax=ax,color='#3a7bd5',alpha=1,add_points=False)
            plot_polygon(imp,ax=ax,color='#e8323c',alpha=1,add_points=False)
        for k,g in wl.items():
            plot_polygon(g,ax=ax,facecolor='#e8323c',edgecolor='#5a0a0e',hatch='///',linewidth=.8,alpha=1,add_points=False)
            p=g.representative_point();ax.text(p.x,p.y,k,fontsize=10,weight='bold',color='#2a0004')
        for n in ['Coruscant','Chandrila','Jakku','Csilla']+lab:
            ax.plot(*G[n],'ko',ms=4);ax.text(G[n][0]+4,G[n][1]+4,n,fontsize=11)
        ax.set_xlim(380,1520);ax.set_ylim(1560,330);ax.set_aspect('equal');ax.axis('off');ax.set_title(t,fontsize=19,loc='left')
    plt.tight_layout();plt.savefig('/tmp/nr_fronte.png',dpi=40)
    print(sorted(TS.items(),key=lambda x:-x[1])[:15])
    