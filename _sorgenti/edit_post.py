# Applica le modifiche di Pietro fatte nell'editor a step (_sorgenti/editor2/modifiche/*.json):
# pulizia delle sbavature, aggancio ai confini di settori, regioni e rotte vicini, niente buchi o sovrapposizioni,
# poi continuità: le stesse correzioni passano agli step dopo, finché l'area non cambia o non c'è una nuova modifica.
import re,json,glob,hashlib,sys
from shapely.geometry import Polygon,MultiPolygon,LineString,box
from shapely.ops import unary_union,polygonize
from shapely.prepared import prep
P='/home/claude/cronache/index.html'; s=open(P).read()
i=s.find('const AREAS=')+12; A,_=json.JSONDecoder().raw_decode(s[i:])
for m in re.finditer(r'Object\.assign\(AREAS,',s):
    o,_=json.JSONDecoder().raw_decode(s[m.end():]); A.update(o)
def geo(p):
    if not p: return Polygon()
    if isinstance(p[0][0],list):
        g=Polygon(p[0]).buffer(0)
        for r in p[1:]: g=g.symmetric_difference(Polygon(r).buffer(0))
        return g
    return Polygon(p).buffer(0)
def gmp(m):  # multipoligono dell'editor
    ps=[]
    for p in m:
        if len(p[0])>=3: ps.append(Polygon(p[0],[h for h in p[1:] if len(h)>=3]).buffer(0))
    return unary_union(ps) if ps else Polygon()
def enc(g):
    rings=[]
    for q in (g.geoms if hasattr(g,'geoms') else [g]):
        if q.is_empty or q.area<3: continue
        rings.append([[round(x,1),round(y,1)] for x,y in q.exterior.coords])
        for h in q.interiors:
            if Polygon(h).area>3: rings.append([[round(x,1),round(y,1)] for x,y in h.coords])
    return rings
def parts(g): return [q for q in (g.geoms if hasattr(g,'geoms') else [g]) if not q.is_empty and q.geom_type=='Polygon']
# --- step, come nell'editor (dati.py)
sys.path.insert(0,'/home/claude/build/editor2')
ORD=json.load(open('/home/claude/build/editor2/ordine.json'))
_html=re.findall(r'<section class="view" id="v-([a-z0-9-]+)"',s)
_i0=_html.index('alta-fine-eta')+1 if 'alta-fine-eta' in _html else len(_html)
order=[c for c in ORD if c in _html]+[c for c in _html[_i0:] if c not in ORD]+[c for c in _html[:_i0] if c not in ORD]
def mline(ch): return re.search(r"\n '?%s'?:\{c:[^\n]*"%re.escape(ch),s)
def lists(ch):
    m=mline(ch); return [re.findall(r"'([^']+)'",a) for a in re.findall(r"ar:\[([^\]]*)\]",m.group(0))] if m else []
steps=[];last=None
for ch in order:
    ars=lists(ch)
    if not ars or not ars[-1]: continue
    ks=[k for k in ars[-1] if k in A and A[k].get('poly')]
    if not ks: continue
    if last and last['keys']==ks: last['ch'].append(ch); continue
    last={'keys':ks,'ch':[ch]}; steps.append(last)
sidx={st['ch'][0]:i for i,st in enumerate(steps)}
# --- modifiche (le più recenti valgono)
ED={}
for f in sorted(glob.glob('/home/claude/cronache/_sorgenti/editor2/modifiche/applicate/*.json')):
    for k,v in json.load(open(f))['edits'].items(): ED[k]=v
# --- celle: settori, regioni e rotte di HOLOMAP
core=json.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/core.json'))
L=[]
for sc in core['coreSectors']:
    for part in sc['parts']:
        for ring in (part if isinstance(part[0][0],list) else [part]):
            if len(ring)>=3: L.append(LineString(list(ring)+[ring[0]]))
def _rings(v):
    d=0;x=v
    while isinstance(x,list): x=x[0];d+=1
    return [v] if d==2 else (v if d==3 else [r for p in v for r in p])
for k in ['region','coreRegion','colRegion','innRegion','expRegion','midRegion','midHole','outerRegion','outerHole','wildRegion','unkRegion','huttRegion']:
    for r in _rings(core.get(k,[])):
        if len(r)>=3: L.append(LineString(list(r)+[r[0]]))
for r in core['routes']:
    for ln in r['lines']:
        if len(ln)>=2: L.append(LineString(ln))
L.append(box(-500,-500,2600,2600).exterior)
CELLS=list(polygonize(unary_union(L)))
from shapely.strtree import STRtree
TREE=STRtree(CELLS)
print('celle',len(CELLS))
def nm(k): return A[k]['name'].split(',')[0].strip().lower()
def thin(g,w): return g.buffer(-w).is_empty
def clean(G,E,band):
    """G: dict key->geom (tutte le aree dello step); E: chiavi modificate; band: zona dove guardare"""
    K=list(G)
    # 1. sovrapposizioni: le aree modificate hanno la precedenza
    pri=sorted(K,key=lambda k:(k not in E,G[k].area)); acc=Polygon()
    for k in pri:
        G[k]=G[k].buffer(0).difference(acc); acc=unary_union([acc,G[k]])
    # 2. sbavature: piccoli dentini e strisce sottili lungo i bordi disegnati, solo nella fascia modificata
    bp=prep(band); PG={k:prep(G[k]) for k in K}
    import time; t0=time.time()
    for k in E:
        g=G[k]; loc=g.intersection(band).simplify(0.3)
        sm=loc.buffer(1.0,join_style=1).buffer(-1.8,join_style=1).buffer(0.8,join_style=1)   # chiusura poi apertura
        G[k]=unary_union([g.difference(band),sm.intersection(band)]).buffer(0)
    # 3. buchi sottili tra aree e piccoli buchi dentro un'area: al vicino col confine più lungo
    bb=band.buffer(6)
    U=unary_union([G[k].intersection(bb) for k in K])
    gaps=U.buffer(3,join_style=2).buffer(-3,join_style=2).difference(U).intersection(band.buffer(3))
    for gp in parts(gaps):
        if not (thin(gp,1.6) or gp.area<25): continue
        g2=gp.buffer(0.3); cand=[k for k in K if PG[k].intersects(g2)]
        if not cand: continue
        best=max(cand,key=lambda k:G[k].intersection(g2).area)
        G[best]=unary_union([G[best],gp])
    # 3b. sacche vuote rimaste dentro la fascia (per esempio dove un'area è stata ritirata): a chi le circonda di più
    U=unary_union([G[k].intersection(bb) for k in K])
    pock=band.difference(U)
    for gp in parts(pock):
        if gp.area<2: continue
        ring=gp.boundary; L0=ring.length
        cont={k:G[k].buffer(0.4).intersection(ring).length for k in K if PG[k].intersects(gp.buffer(0.5))}
        if not cont or sum(cont.values())<0.6*L0: continue
        best=max(cont,key=cont.get); G[best]=unary_union([G[best],gp])
    for k in K:
        ps=parts(G[k]); out=[]
        for q in ps:
            out.append(Polygon(q.exterior,[h for h in q.interiors if Polygon(h).area>=25]))
        G[k]=unary_union(out) if out else Polygon()
    print('   buchi',round(time.time()-t0,1),flush=True)
    # 4. pezzetti staccati
    for k in E:
        for q in parts(G[k]):
            if q.area<6:
                G[k]=G[k].difference(q.buffer(0.01))
                nb=[x for x in K if x!=k and G[x].distance(q)<0.5]
                if nb: G[nb[0]]=unary_union([G[nb[0]],q])
    print('   pezzi',round(time.time()-t0,1),flush=True)
    # 4b. strisce sottili che costeggiano un'area vicina (es. un filo di Spazio Hutt lungo il bordo della Repubblica): via
    for k in K:
        g=G[k]
        if not band.intersects(g): continue
        th=g.difference(g.buffer(-2.5).buffer(2.5)).intersection(band)
        oth=unary_union([G[x] for x in K if x!=k and PG[x].intersects(th.buffer(3))]) if not th.is_empty else Polygon()
        for q in parts(th):
            if q.area<3 or q.area>250 or oth.is_empty: continue
            if oth.buffer(1.2).intersection(q.boundary).length>=0.4*q.boundary.length:
                G[k]=G[k].difference(q.buffer(0.05))
    # 4c. rami staccati per un soffio: si ricollegano (solo attraverso spazio vuoto)
    Uall=unary_union(list(G.values()))
    for k in K:
        ps=parts(G[k])
        if len(ps)<2: continue
        cl=G[k].buffer(3,join_style=1).buffer(-3,join_style=1)
        for q in parts(cl.difference(G[k])):
            if q.area<0.2: continue
            if sum(1 for p in ps if p.distance(q)<0.3)>=2:
                q2=q.difference(Uall.difference(G[k]))
                G[k]=unary_union([G[k],q2])
    # 4d. filamenti sottili staccati (sbavature di matita): via
    for k in K:
        for q in parts(G[k]):
            if q.area<120 and q.buffer(-2).is_empty and len(parts(G[k]))>1:
                G[k]=G[k].difference(q.buffer(0.05))
    # pezzetti staccati appoggiati al bordo di un'altra area (sbavature): via
    for k in K:
        ps=parts(G[k])
        if len(ps)<2: continue
        big=max(ps,key=lambda q:q.area)
        for q in ps:
            if q is big or q.area>=400 or q.distance(big)<5: continue
            if any(unary_union([Polygon(p.exterior) for p in parts(G[x])]).buffer(0.5).contains(q) for x in K if x!=k): continue   # enclave dentro un'altra area: si tiene
            if any(G[x].distance(q)<1.5 for x in K if x!=k):
                G[k]=G[k].difference(q.buffer(0.05))
    # 4e. fili e crepe sottilissime (larghe meno di 2): via i fili, chiuse le crepe
    for k in K:
        out=[]
        for q in parts(G[k]):
            if q.buffer(-1.0).is_empty: continue
            hs=[h for h in q.interiors if not Polygon(h).buffer(-1.0).is_empty]
            out.append(Polygon(q.exterior,hs))
        G[k]=unary_union(out) if out else Polygon()
    # 5. di nuovo partizione pulita
    acc=Polygon()
    for k in pri:
        G[k]=G[k].buffer(0).simplify(0.25).buffer(0).difference(acc); acc=unary_union([acc,G[k]])
    return G
NEW={}; REPL={}   # REPL[ch] = {vecchia_chiave: nuova}
# cache: stesso index di partenza e stesse modifiche -> stesso risultato
H=hashlib.md5((s+json.dumps(ED,sort_keys=True)+open(__file__).read()).encode()).hexdigest()
CF='/home/claude/build/edit_post_cache.json'
try:
    _c=json.load(open(CF))
    if _c['h']==H: NEW,REPL=_c['new'],_c['repl']
except Exception: pass
CACHED=bool(NEW)
def tag(ch): return hashlib.md5(ch.encode()).hexdigest()[:5]
RES={}
def commit(i,G,keys):
    RES[i]=dict(G)
    st=steps[i]; t='_p'+tag(st['ch'][0])
    for k in keys:
        pe=enc(G[k])
        nk=(k+t) if pe else None   # area sparita: si toglie dalla carta
        if nk: NEW[nk]=dict(A[k],poly=pe)
        for ch in st['ch']: REPL.setdefault(ch,{})[k]=nk
# --- continuità: per nome di area, l'ultima correzione (vecchia forma, nuova forma)
LASTFIX={}
def sameShape(a,b):
    d=a.symmetric_difference(b).area; return d<=0.1*max(a.area,b.area,1)
V2_END=max(i for i,st in enumerate(steps) if any(c.startswith('alta-') for c in st['ch']))
KEEP_AFTER_V2=set()   # dal Volume III lo Spazio Hutt segue le carte ufficiali
report=[]
import os
TEST=os.environ.get('TEST')
for i,st in enumerate(steps if not CACHED else []):
    if TEST and st['ch'][0]!=TEST: continue
    sid=st['ch'][0]; K=st['keys']; print(i,sid,flush=True)
    G={k:geo(A[k]['poly']) for k in K}; O={k:G[k] for k in K}
    if sid in ED:
        E=[k for k in ED[sid]['a'] if k in G]
        for k in E: G[k]=gmp(ED[sid]['a'][k]).simplify(0.3).buffer(0)
        band=unary_union([G[k].symmetric_difference(O[k]) for k in E]).buffer(5)
        G=clean(G,set(E),band)
        ch=[k for k in K if not G[k].equals_exact(O[k],0.05)]
        commit(i,G,ch)
        for k in E: LASTFIX[nm(k)]=(O[k],G[k],i)
        report.append((i,sid,'modificato',[A[k]['name'] for k in E]))
        continue
    # step non modificato: porta avanti le correzioni recenti delle aree con lo stesso nome
    E=[];band=[]
    for k in K:
        n=nm(k)
        if n not in LASTFIX: continue
        if i>V2_END and n not in KEEP_AFTER_V2: continue
        o,nw,_=LASTFIX[n]; x=G[k]
        if sameShape(x,o):
            nf=unary_union([Polygon(q.exterior) for q in parts(nw)])
            G[k]=unary_union([nw,x.intersection(nf)])   # i buchi lasciati da aree che qui non ci sono vengono riempiti
        else:
            add=nw.difference(o); rem=o.difference(nw)
            addj=unary_union([q for q in parts(add) if q.distance(x)<1.0])
            G[k]=unary_union([x,addj]).difference(rem.buffer(0.01))
        if not G[k].equals_exact(x,0.05): E.append(k); band.append(G[k].symmetric_difference(x))
    # le aree non trovate in questo step interrompono la catena
    present={nm(k) for k in K}
    for n in list(LASTFIX):
        if n not in present: del LASTFIX[n]
    if E:
        G=clean(G,set(E),unary_union(band).buffer(5))
        ch=[k for k in K if not G[k].equals_exact(O[k],0.05)]
        commit(i,G,ch)
        report.append((i,sid,'portato avanti',[A[k]['name'] for k in E]))

# --- correzioni di coerenza storica
# Lo Spazio Hutt aveva un lobo verso Ubrikkia solo dal 5100 al 5000 BBY, poi spariva e tornava con la Grande Guerra Galattica:
# nessuna fonte lo racconta. Lo tolgo dai tre step intermedi (torna alla Repubblica, come prima e dopo):
# così il lobo compare una volta sola, con la guerra contro l'Impero Sith, e resta.
def _fix_flicker(steps_ids,ref_id,name,to):
    if ref_id not in sidx or sidx[ref_id] not in RES: return
    ref=[g for k,g in RES[sidx[ref_id]].items() if nm(k)==name]
    if not ref: return
    ref=ref[0]
    for sid in steps_ids:
        i=sidx.get(sid)
        if i is None or i not in RES: continue
        G=RES[i]; kh=[k for k in G if nm(k)==name]; kt=[k for k in G if nm(k)==to]
        if not kh or not kt: continue
        lobe=G[kh[0]].difference(ref.buffer(0.5))
        lobe=unary_union([q for q in parts(lobe) if q.area>30])
        if lobe.is_empty: continue
        G[kh[0]]=G[kh[0]].difference(lobe); G[kt[0]]=unary_union([G[kt[0]],lobe])
        commit(i,G,[kh[0],kt[0]]); print('lobo tolto',sid,round(lobe.area))
if not TEST and not CACHED:
    pass   # il lobo verso Ubrikkia del 5100-5000 BBY resta: Fry lo spiega come voluto nelle note dell'Essential Atlas

# Spazio Hutt, parte bassa: tra la Guerra Galattica e la Frontiera (Impero eterno e Terza guerra) la forma passa
# gradualmente dall'una all'altra (interpolazione delle distanze dal bordo), così fa da passaggio.
def _ras(g,bb,res):
    import numpy as np,cv2
    x0,y0,x1,y1=bb; W=int((x1-x0)/res)+1; H=int((y1-y0)/res)+1
    im=np.zeros((H,W),np.uint8)
    for q in parts(g):
        cv2.fillPoly(im,[np.round((np.array(q.exterior.coords)-[x0,y0])/res).astype(np.int32)],1)
        for h in q.interiors: cv2.fillPoly(im,[np.round((np.array(h.coords)-[x0,y0])/res).astype(np.int32)],0)
    return im
def _sdf(g,bb,res):
    from scipy.ndimage import distance_transform_edt as edt
    m=_ras(g,bb,res); return (edt(1-m)-edt(m))*res
def _vec(f,bb,res):
    import numpy as np,cv2
    x0,y0,_,_=bb; m=(f<0).astype(np.uint8)
    cs,hi=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    out=Polygon()
    for c in cs:
        if len(c)>=3: out=out.symmetric_difference(Polygon(c[:,0,:]*res+[x0,y0]).buffer(0))
    return out.buffer(0.6).buffer(-0.6).simplify(0.35)
def _hutt_passaggio():
    import numpy as np
    ia,ib=sidx.get('guerra-galattica'),sidx.get('frontiera')
    if ia is None or ib is None: return
    def GG(i): return dict(RES.get(i) or {k:geo(A[k]['poly']) for k in steps[i]['keys']})
    def H(G): return [k for k in G if nm(k)=='spazio hutt'][0]
    GA,GB=GG(ia),GG(ib); hA,hB=GA[H(GA)],GB[H(GB)]
    res=1.0
    prevh=None
    for sid,t in (('impero-eterno',1/3),('terza-guerra',None)):   # nella Terza guerra lo Spazio Hutt resta come nell'Impero eterno
        i=sidx.get(sid)
        if i is None: continue
        G=GG(i); kh=H(G); cur=G[kh]
        bb=tuple(np.round(unary_union([hA,hB,cur]).buffer(30).bounds))
        fA,fB,fC=_sdf(hA,bb,res),_sdf(hB,bb,res),_sdf(cur,bb,res)
        ys=np.arange(fA.shape[0])*res+bb[1]
        w=np.clip((ys-1000)/150,0,1); w=(w*w*(3-2*w))[:,None]     # 0 sopra y=1000, 1 sotto y=1150, raccordo morbido
        if t is None: nh=prevh
        else:
            f=(1-w)*fC+w*((1-t)*fA+t*fB)
            nh=_vec(f,bb,res); nh=unary_union([q for q in parts(nh) if q.area>30])
        old=cur; G[kh]=nh
        for k in G:
            if k!=kh: G[k]=G[k].difference(nh)
        # dove lo Spazio Hutt si ritira: la parte a ovest del nuovo confine va al vicino a ovest, il resto (sud e est) torna spazio libero
        m=_ras(nh,bb,res); has_east=np.flip(np.maximum.accumulate(np.flip(m,1),1),1)>0   # c'è Spazio Hutt più a est sulla stessa riga
        west=_vec(np.where(has_east&(m==0),-1.0,1.0),bb,res)
        for q in parts(old.difference(nh).intersection(west).buffer(-6,join_style=1).buffer(6,join_style=1)):
            if q.area<1: continue
            cont={k:G[k].buffer(0.6).intersection(q.boundary).length for k in G if k!=kh}
            if cont and max(cont.values())>0:
                kb=max(cont,key=cont.get); G[kb]=unary_union([G[kb],q])
        G=clean(G,{kh},old.symmetric_difference(nh).buffer(5))
        nh=G[kh]
        # niente spigoli: il bordo del vicino attorno alla striscia ricevuta viene arrotondato (lo Spazio Hutt non si tocca)
        zona=old.difference(nh).buffer(25)
        for k in G:
            if k==kh or not G[k].intersects(zona): continue
            loc=G[k].intersection(zona.buffer(15))
            sm=loc.buffer(30,join_style=1).buffer(-44,join_style=1).buffer(14,join_style=1)   # chiusura larga (riempie il gradino), apertura (arrotonda)
            sm=sm.intersection(zona).difference(G[kh].buffer(0.05))
            altri=unary_union([G[x] for x in G if x not in (k,kh)])
            G[k]=unary_union([G[k].difference(zona),sm.difference(altri)])
        prevh=G[kh]
        RES[i]=G; commit(i,G,list(G)); print('passaggio hutt',sid,round(old.area),'->',round(G[kh].area))
if not TEST and not CACHED:
    _hutt_passaggio()

# Spazio Sith delle Nuove Guerre Sith: aderisce al lato alto dello Spazio mandaloriano (niente striscia di Repubblica in mezzo)
def _aderisci(sids,a,b,r=7):
    for sid in sids:
        i=sidx.get(sid)
        if i is None: continue
        G=dict(RES.get(i) or {k:geo(A[k]['poly']) for k in steps[i]['keys']})
        ka=[k for k in G if nm(k)==a]; kb=[k for k in G if nm(k)==b]
        if not ka or not kb: continue
        ka,kb=ka[0],kb[0]
        for pa in parts(G[ka]):
            if pa.distance(G[kb])>r*2: continue
            br=unary_union([pa,G[kb]]).buffer(r,join_style=1).buffer(-r,join_style=1).difference(G[kb]).difference(G[ka])
            br=br.intersection(G[kb].buffer(r*2))
            if br.is_empty: continue
            for k in G:
                if k not in (ka,kb): G[k]=G[k].difference(br)
            G[ka]=unary_union([G[ka],br])
        G=clean(G,{ka},G[kb].buffer(r*3))
        RES[i]=G; commit(i,G,list(G)); print('aderisce',sid,a,'->',b)
if not TEST and not CACHED:
    _aderisci(['nuove-guerre-sith'],'spazio sith','spazio mandaloriano')

# Nuove Guerre Sith e Spada Oscura: lucidatura di tutta la carta (sbavature, buchini lungo i confini, anello attorno a Hapes)
# e le tre isole in alto a sinistra passano allo spazio conteso (non erano Sith).
def _lucida(sid,mods=(),isole=None):
    i=sidx.get(sid)
    if i is None: return
    G=dict(RES.get(i) or {k:geo(A[k]['poly']) for k in steps[i]['keys']})
    if isole:
        src,dst,bx=isole; ks=[k for k in G if nm(k)==src]; kd=[k for k in G if nm(k)==dst]
        if ks and kd:
            for q in parts(G[ks[0]]):
                if box(*bx).contains(q.centroid) and q.area<3000:
                    G[ks[0]]=G[ks[0]].difference(q.buffer(0.05)); G[kd[0]]=unary_union([G[kd[0]],q])
    E={k for k in G if nm(k) in mods}
    tot=unary_union(list(G.values())).buffer(30)
    G=clean(G,E,tot)
    # buchi bianchi chiusi o quasi: a chi li circonda di più (anche grandi fino a 600)
    U=unary_union(list(G.values()))
    for gp in parts(U.buffer(4,join_style=1).buffer(-4,join_style=1).difference(U)):
        if gp.area>600: continue
        cont={k:G[k].buffer(0.6).intersection(gp.boundary).length for k in G}
        if max(cont.values())>0: kb=max(cont,key=cont.get); G[kb]=unary_union([G[kb],gp])
    for k in list(G):
        out=[]
        for q in parts(G[k]):
            hs=[h for h in q.interiors if Polygon(h).area>600 or not unary_union([G[x] for x in G if x!=k]).contains(Polygon(h).buffer(-0.5)) and Polygon(h).area>600]
            out.append(Polygon(q.exterior,hs))
        G[k]=unary_union(out) if out else Polygon()
    acc=Polygon()
    for k in sorted(G,key=lambda k:G[k].area):
        G[k]=G[k].difference(acc); acc=unary_union([acc,G[k]])
    RES[i]=G; commit(i,G,list(G)); print('lucidata',sid)
if not TEST and not CACHED:
    _lucida('nuove-guerre-sith',('spazio sith','repubblica galattica'))
    _lucida('spada-oscura',('spazio sith','repubblica galattica','spazio conteso'),('spazio sith','spazio conteso',(650,420,860,540)))
if TEST:
    import pickle; pickle.dump({k:geo(v['poly']) for k,v in NEW.items()},open('/tmp/test_%s.pkl'%TEST,'wb')); sys.exit()
if not CACHED: json.dump({'h':H,'new':NEW,'repl':REPL},open(CF,'w'))
# --- scrittura: sostituisci le chiavi nelle liste delle carte (canon e Legends)
for ch,rp in REPL.items():
    m=mline(ch); t=m.group(0)
    t2=re.sub(r"ar:\[([^\]]*)\]",lambda a:"ar:["+",".join("'%s'"%rp.get(k,k) for k in re.findall(r"'([^']+)'",a.group(1)) if rp.get(k,k))+"]",t)
    s=s[:m.start()]+t2+s[m.end():]
blob='Object.assign(AREAS,'+json.dumps(NEW,separators=(',',':'),ensure_ascii=False)+');'
j=s.find('Object.assign(AREAS,'); s=s[:j]+blob+s[j:]
open(P,'w').write(s)
for r in report: print(*r)
print('edit_post',len(NEW),'aree nuove')
