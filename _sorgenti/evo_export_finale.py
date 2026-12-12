# Converte le carte riviste (evo3.pkl) in aree del sito: /home/claude/build/evo/evo_aree.json
exec(open('/home/claude/frecce/match.py').read().replace('/home/claude/evo/evo3.pkl','/home/claude/evo/evo3_finale.pkl'))
from shapely.geometry import Polygon,MultiPolygon,mapping
from shapely.ops import unary_union
import copy
exec(open('/home/claude/build/evo/chiusura.py').read())
import hashlib,pickle as _pk,os as _os
_CF='/home/claude/build/evo/evo_cache.pkl'
CACHE=_pk.load(open(_CF,'rb')) if _os.path.exists(_CF) else {}
def _h(ch):
    m=hashlib.sha1(open('/home/claude/build/evo/chiusura.py','rb').read()+open(__file__ if '__file__' in dir() else '/home/claude/build/evo/evo_export_finale.py','rb').read())
    m.update(repr(mapline(ch)).encode())
    for f,n,c,g in RES[ch]: m.update(f'{f}|{n}|{c}|'.encode()+g.wkb)
    return m.hexdigest()
HSH={ch:_h(ch) for ch in RES}
LOG=[]
for _ch in list(RES):
    if _ch in CACHE and CACHE[_ch][0]==HSH[_ch]: continue
    RES[_ch]=pulisci_capitolo(RES[_ch],LOG)
print(len(LOG),'isole riassegnate')
def clean(g):
    g=g.buffer(0)
    parts=[q for q in getattr(g,'geoms',[g]) if q.geom_type=='Polygon' and q.area>1.5]
    if not parts: return None
    g=MultiPolygon(parts).simplify(0.25,preserve_topology=True).buffer(0)
    return g
def enc(g):
    R=[]
    for q in getattr(g,'geoms',[g]):
        if q.geom_type!='Polygon' or q.area<1.5: continue
        R.append([[round(x,1),round(y,1)] for x,y in q.exterior.coords])
        for h in q.interiors:
            if Polygon(h).area>0.8: R.append([[round(x,1),round(y,1)] for x,y in h.coords])
    return R
def geo2(p): 
    try: return geo(p)
    except Exception: return None
OUT={}
NEWC={}
for ch in SEQ:
    if ch in CACHE and CACHE[ch][0]==HSH.get(ch):
        if CACHE[ch][1] is not None: OUT[ch]=CACHE[ch][1]
        NEWC[ch]=CACHE[ch]; continue
    seg=mapline(ch)
    NEWC[ch]=(HSH.get(ch),None)
    if not seg: continue
    a,l=ars(seg); site=[k for k in dict.fromkeys(a+(l or [])) if k in A]
    byname={}
    for k in site: byname.setdefault(A[k]['name'],k)
    keep=[k for k in a if k in A and A[k].get('nf')]   # contorni senza riempimento (es. la Repubblica del volume precedente)
    repcol=next((c for f,n,c,g in RES[ch] if f=='rep'),'#a77be6')
    L=[]
    for i,(f,n,c,g) in enumerate(RES[ch]):
        g=clean(g)
        if g is None: continue
        src=byname.get(n)
        if src: ob={x:copy.deepcopy(v) for x,v in A[src].items() if x!='poly'}
        else:
            o2=next((A[k] for k in A if A[k]['name']==n and not A[k].get('zona')),None)
            ob=({x:copy.deepcopy(v) for x,v in o2.items() if x not in('poly','col')}|{'col':c}) if o2 else {'name':n,'col':c}
        if f=='misto': ob={'name':n,'col':repcol,'pat':'#3fd46a','note':'convenzione delle Cronache: parte dello Spazio Hutt a ovest della Trax Tube dove convivono '+('Impero' if 'Impero' in n else 'Repubblica')+' e clan hutt'}
        ob['name']=n
        if f=='rep': ob['col']=c
        if n=='Spazio mandaloriano': ob['col']='#c9b458'
        if ob.get('zona'):
            old=unary_union([geo2(p) for p in ob['la'] if p and geo2(p) is not None]) if ob.get('la') else None
            nuovo=g.difference(old) if old is not None else g
            if not nuovo.is_empty and nuovo.area>2:
                ob['la']=[(lay+enc(nuovo)) if lay else enc(nuovo) for lay in ob['la']]
        ob['poly']=enc(g)
        L.append([f'ev3_{ch}_{i}',ob])
    OUT[ch]={'keep':keep,'areas':L}
    NEWC[ch]=(HSH.get(ch),OUT[ch])
_pk.dump(NEWC,open(_CF,'wb'))
print(sum(1 for ch in SEQ if not (ch in CACHE and CACHE[ch][0]==HSH.get(ch))),'capitoli ricalcolati')
json.dump(OUT,open('/home/claude/build/evo/evo_aree.json','w'),ensure_ascii=False,separators=(',',':'))
import os; print(len(OUT),'capitoli', os.path.getsize('/home/claude/build/evo/evo_aree.json')//1024,'KB')
