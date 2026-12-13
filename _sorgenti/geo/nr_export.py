# Carte del fronte Nuova Repubblica / Impero per i capitoli dopo Endor (Vol. V parte X-XI, Vol. VI)
import pickle
exec(open('/home/claude/geo/nr_fronte.py').read(),G0:={'__name__':'nr'})
g=G0; EMP=g['EMP'];G=g['G'];SEC=g['SEC'];secof=g['secof'];Point=g['Point'];unary_union=g['unary_union']
nr_at=g['nr_at'];smooth=g['smooth'];smooth_imp=g['smooth_imp'];WLG=g['WLG'];WLEND=g['WLEND'];TS=g['TS'];WLK=g['WLK'];WLALL=g['WLALL']
import json
from shapely.geometry import Polygon
RG=json.load(open('/home/claude/build/regioni.json'));v=RG['core']
CORE=(Polygon(v) if isinstance(v[0][0],(int,float)) else unary_union([Polygon(p) for p in v])).buffer(0)
def stage(m,aby,canon=()):
    wl={k:x for k,x in WLG.items() if WLEND[k]>aby}
    W=unary_union(list(wl.values()))
    if m<=11:
        e=EMP.difference(nr_at(m)).difference(W).buffer(-3).buffer(3)
        e=unary_union([Polygon(q.exterior,[r for r in q.interiors if Polygon(r).area>2500]) for q in getattr(e,'geoms',[e]) if q.geom_type=='Polygon' and q.area>2500])
        emp=e.intersection(EMP)
    elif m<12.3: emp=smooth_imp(EMP.difference(nr_at(11)).difference(WLALL).intersection(CORE)).buffer(-6).buffer(6)
    elif m<12.7: emp=smooth_imp(SEC[secof('Coruscant')])
    else: emp=Polygon()
    ex=[]
    if 'jakku' in canon: ex.append(Point(*G['Jakku']).buffer(18))
    if 'mandalore' in canon: ex.append(SEC['Mandalore'].intersection(EMP))
    if 'corvus' in canon: ex.append(Point(*G['Corvus']).buffer(10))
    emp=unary_union([emp]+ex).difference(W)
    nr=EMP.difference(emp).difference(W)
    nr=unary_union([q for q in getattr(nr,'geoms',[nr]) if q.geom_type=='Polygon' and (q.area>150 or m==0)])
    return {'emp':emp,'nr':nr,'wl':wl}
CH={'ribellione-dopo-endor':(0,4,()),'ribellione-cenere':(4,4,()),'ribellione-alfabeto':(7,4,()),
    'ribellione-kashyyyk':(11,5,()),'ribellione-jakku':(12.5,5,('jakku',)),
    'nuova-concordato':(12.9,5,()),'nuova-fenril':(99,6,()),'nuova-phylanx':(99,6,()),
    'nuova-trovatello':(99,9,('mandalore','corvus')),'nuova-nevarro':(99,9,('mandalore','corvus')),'nuova-ricerca-jedi':(99,9,('mandalore','corvus')),
    'nuova-salvataggio':(99,9,('mandalore',)),'nuova-daimyo':(99,9,('mandalore',)),'nuova-mandalore':(99,9,()),'nuova-hutt':(99,9,()),
    'nuova-thrawn':(99,10,()),'nuova-at-attin':(99,10,())}
OUT={}
for ch,(m,aby,c) in CH.items(): OUT[ch]=stage(m,aby,c)
OUT['_late']=stage(99,13,())
pickle.dump(OUT,open('/home/claude/geo/nr_stadi.pkl','wb'))
print({k:(round(v['emp'].area),round(v['nr'].area),list(v['wl'])) for k,v in OUT.items()})
