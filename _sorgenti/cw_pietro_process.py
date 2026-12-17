import json
from shapely.geometry import Polygon,Point,MultiPolygon
from shapely.ops import unary_union
d=json.load(open('/tmp/edcw/dati.json'));E=json.load(open('edits.json'))['edits']
c=json.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/core.json'))
SY={s['name']:s for s in c['systems']}
SEC={s['id']:s for s in c['sectors']}
def mp(g):
    ps=[]
    for p in g:
        try:ps.append(Polygon(p[0],p[1:]).buffer(0))
        except Exception:pass
    return unary_union(ps) if ps else Polygon()
def secg(planet):
    sid=SY[planet]['sector']
    if sid in SEC: return unary_union([Polygon(l).buffer(0) for l in SEC[sid]['loops']])
    p=Point(SY[planet]['x'],SY[planet]['y'])
    rs=[Polygon(r).buffer(0) for r in d['sec'] if len(r)>2]
    rs=[r for r in rs if r.contains(p)]
    print('settore da editor per',planet);return min(rs,key=lambda r:r.area)
N=len(d['steps'])
cid=[st['ch'][0][0] for st in d['steps']]
# geometrie per nome
def load(n,ed=True):
    out={};keyof={}
    for k in d['steps'][n]['keys']:
        g=E[cid[n]]['a'][k] if ed and cid[n] in E and k in E[cid[n]]['a'] else d['areas'][k]['g']
        nm=d['areas'][k]['n'];out[nm]=mp(g);keyof[nm]=k
    return out,keyof
R='Repubblica Galattica';C='Confederazione dei Sistemi Indipendenti';H='Spazio Hutt';Z="Zona d'influenza hutt";M='Spazio mandaloriano'
SEQ=list(range(0,24))   # step 1..24 (il 18, Assedi dell'Orlo, ora con la stessa legenda del 19)
G={};K={};BASE={}
for n in range(37):
    G[n],K[n]=load(n,True);BASE[n],_=load(n,False)
G[17]={k:v for k,v in G[18].items()};BASE[17]={k:v for k,v in BASE[18].items()};K[17]={nm:'cwa_'+k for nm,k in K[18].items()}
def give(n,nm,reg):
    reg=reg.buffer(0)
    if reg.is_empty or reg.area<1e-6:return 0
    for o in G[n]:
        if o!=nm:G[n][o]=G[n][o].difference(reg).buffer(0)
    G[n][nm]=G[n].get(nm,Polygon()).union(reg).buffer(0);return reg.area
log=[]
# 1) buchi: spazio colorato nella carta pubblica rimasto di nessuno
for i,n in enumerate(SEQ[1:]):
    land=unary_union(list(BASE[n].values())+list(G[SEQ[i]].values())).buffer(0)
    hole=land.difference(unary_union(list(G[n].values()))).buffer(0)
    parts=[p for p in getattr(hole,'geoms',[hole]) if p.area>0.05]
    for p in parts:
        own=None
        for m in [x for x in SEQ if x>n]+[x for x in reversed(SEQ) if x<n]:
            best=max(G[m].items(),key=lambda kv:kv[1].intersection(p).area if kv[0] in G[n] and kv[0] not in (H,Z) else -1)
            if best[1].intersection(p).area>p.area*0.5: own=best[0];break
        if own is None:
            own=max([kv for kv in G[n].items() if kv[0] not in (H,Z)],key=lambda kv:kv[1].buffer(0.5).intersection(p.buffer(0.5)).area)[0]
        give(n,own,p);log.append(('buco',n+1,own,round(p.area,1)))
# 2) niente andata e ritorno: se un punto è di A prima e dopo, lo è anche in mezzo (fino a 9 step)
for nm in [R,C,M,'Spazio neutrale']:
    for i,n in enumerate(SEQ):
        for j in range(i+2,min(i+11,len(SEQ))):
            m=SEQ[j]
            if nm not in G[n] or nm not in G[m]:continue
            both=G[n][nm].intersection(G[m][nm]).buffer(0)
            for k in SEQ[i+1:j]:
                if nm not in G[k]:continue
                miss=both.difference(G[k][nm]).buffer(0)
                if miss.area>0.5: a=give(k,nm,miss);log.append(('ritorno',k+1,nm,round(a,1)))
# 4) lo Spazio Hutt non si riprende mai i territori persi: da un capitolo al successivo può solo restare uguale o ridursi
prev=0
for n in SEQ[1:]:
    hz=G[prev].get(H,Polygon()).union(G[prev].get(Z,Polygon())).buffer(0)
    for nm in (H,Z):
        if nm not in G[n]:continue
        extra=G[n][nm].difference(hz).buffer(0)
        for p in getattr(extra,'geoms',[extra]):
            if p.area<0.05:continue
            cand=[kv for kv in G[prev].items() if kv[0] not in (H,Z) and kv[0] in G[n]]
            own=max(cand,key=lambda kv:kv[1].intersection(p).area)
            own=own[0] if own[1].intersection(p).area>0 else R
            give(n,own,p);log.append(('hutt',n+1,own,round(p.area,1)))
    prev=n
# 2b) conquista per cerchi: dal Nucleo verso l'Orlo Esterno, con il raggio che cresce seguendo la storia;
# i pezzi di Confederazione rimasti chiusi dentro la Repubblica passano alla Repubblica (salvo le fortezze del testo)
CO=Point(SY['Coruscant']['x'],SY['Coruscant']['y'])
SECS=[]
for r_ in d['sec']:
    if len(r_)<3:continue
    sp=Polygon(r_).buffer(0)
    if sp.area>1: SECS.append((sp,sp.centroid.distance(CO)))
def secs_on(geom): return unary_union([sp for sp,_ in SECS if sp.intersects(geom)])
# meta: al cap. 29 (Assedi dell'Orlo Esterno) la vecchia carta di fine guerra, basata sull'Essential Atlas (The Outer Rim Sieges, 20-19 BBY) la Confederazione è quella dell'atlante;
# prima di allora quei territori restano separatisti, il resto cade per settori dal centro verso l'esterno
ATL=unary_union([mp(d['areas'][k]['g']) for k in d['steps'][18]['keys'] if d['areas'][k]['n']=='Confederazione dei Sistemi Indipendenti']).buffer(0)   # carta pubblica di fine guerra (Essential Atlas)
def protect(steps):
    for n in steps:
        if C in G[n] and R in G[n]:
            a=ATL.intersection(G[n][R]).buffer(0)
            if a.area>0.05: give(n,C,a);log.append(('atlante',n+1,round(a.area)))
RAD={4:240,5:260,6:275,7:290,8:300,9:315,10:330,11:340,12:350,13:380,14:420,15:460,16:500,17:560,18:99999}
protect(range(1,18))
for n in SEQ:
    r=RAD.get(n+1)
    if r is None or C not in G[n]:continue
    inner=unary_union([sp for sp,dc in SECS if dc<r])
    lost=G[n][C].intersection(inner).difference(ATL).buffer(0)
    if lost.area>0.05: a=give(n,R,lost);log.append(('settori',n+1,round(a)))
# niente andata e ritorno per la Confederazione dopo i cerchi: da un capitolo all'altro può solo ridursi (salvo il testo, sotto)
prev=SEQ[3]
for n in SEQ[4:]:
    extra=G[n][C].difference(G[prev][C]).buffer(0)
    if extra.area>0.05: give(n,R,extra)
    prev=n
# 3) cambiamenti raccontati nel testo (hanno la precedenza)
CF={}
def force(steps,planet,nm,only_from=None,link=False):
    sg=secg(planet)
    for n in steps:
        n-=1
        if nm==C: CF.setdefault(n,[]).append(Point(SY[planet]['x'],SY[planet]['y']))
        if nm not in G[n]:continue
        reg=sg.intersection(unary_union(list(BASE[n].values())+list(G[n].values()))).buffer(0)
        if only_from:reg=reg.intersection(unary_union([G[n][o] for o in only_from if o in G[n]])).buffer(0)
        reg=reg.difference(G[n][nm])
        if reg.area>0.05: a=give(n,nm,reg);log.append(('testo',n+1,planet,nm,round(a,1)))
        if link and nm==R:
            from shapely.ops import nearest_points
            from shapely.geometry import LineString
            ps=sorted(getattr(G[n][R],'geoms',[G[n][R]]),key=lambda p:-p.area);main=ps[0]
            pt=Point(SY[planet]['x'],SY[planet]['y'])
            if main.distance(pt)>0:
                a_,b_=nearest_points(pt,main);path=secs_on(LineString([a_,b_]).buffer(2))
                cor=path.intersection(G[n][C]).buffer(0)
                if cor.area>0.05: give(n,R,cor);log.append(('via',n+1,planet,round(cor.area)))
force([3],'Ryloth',C,[R])                                   # cap.14: Ryloth occupato
force(range(4,25),'Ryloth',R,[C],link=True)                            # cap.15: Ryloth liberato
force(range(2,25),'Hissrich',R,[C])                          # cap.13: missione di Windu
force(range(2,25),'Jabiim',C,[R])                            # cap.13: Jabiim passa alla Confederazione
force(range(5,25),'Malastare',R,[C],link=True); force(range(5,25),'Geonosis',R,[H,Z,C])   # cap.16
force(range(10,25),'Umbara',R,[C],link=True); force(range(10,25),'Kiros',R,[C],link=True)         # cap.21
force(range(15,25),'Scipio',R,[C],link=True)
# conquiste separatiste raccontate nel testo
force(range(2,10),'Umbara',C,[R])                            # Umbara separatista fino alla campagna del cap.21
force([8,9],'Kiros',C,[R])                                   # colonia togruta occupata, liberata nel cap.21
force(range(5,25),'Vallt',C,[R])                             # cap.16: il governo di Vallt passa alla Confederazione
force(range(7,12),'Japrael',C,[R]); force(range(12,25),'Japrael',R,[C],link=True)  # Onderon (settore Japrael): separatista dal cap.18, liberato nel cap.23                           # cap.26: controffensiva su Scipio
# fortezze separatiste degli Assedi dell'Orlo (il testo le dà ancora in mano ai separatisti)
for p in ('Mygeeto','Felucia','Saleucami','Serenno','Raxus','Boz Pity','Mustafar'): force(range(2,25),p,C,[R])
force(range(2,24),'Kaller',C,[R]); force([24],'Kaller',R,[C])   # vittoria a Kaller all'Ordine 66
force([21,22],'Utapau',C,[R]); force([23,24],'Utapau',R,[C])  # occupato senza combattere, poi la battaglia
# enclavi: Confederazione chiusa dentro la Repubblica e lontana dalle fortezze del testo -> Repubblica
FORT=[Point(SY[p]['x'],SY[p]['y']) for p in ('Mygeeto','Felucia','Saleucami','Serenno','Raxus','Boz Pity','Mustafar','Kaller','Utapau','Jabiim')]
for n in SEQ[3:]:
    oth=unary_union([g for k,g in G[n].items() if k not in (C,R)])
    for p in list(getattr(G[n][C],'geoms',[G[n][C]])):
        if p.is_empty:continue
        ring=p.buffer(2).difference(p)
        if ring.difference(G[n][R]).area<ring.area*0.03 and p.intersection(ATL).area<p.area*0.3 and not any(p.buffer(3).contains(f) for f in FORT+CF.get(n,[])):
            give(n,R,p);log.append(('enclave',n+1,round(p.area)))
# corridoi: un'isola di Repubblica vicina al grosso (entro 60) si collega prendendo il territorio separatista in mezzo
for n in SEQ[3:]:
    ps=sorted(getattr(G[n][R],'geoms',[G[n][R]]),key=lambda p:-p.area)
    if len(ps)<2:continue
    main=ps[0]
    for p in ps[1:]:
        dd=p.distance(main)
        if 0<dd<60 and p.area>50:
            from shapely.ops import nearest_points
            a_,b_=nearest_points(p,main)
            from shapely.geometry import LineString
            cor=secs_on(LineString([a_,b_]).buffer(2)).intersection(G[n][C]).buffer(0)
            if cor.area>0: give(n,R,cor);log.append(('corridoio',n+1,round(cor.area)))
protect(range(1,18))
# dopo l'assedio di Mandalore (cap. 31) lo Spazio mandaloriano entra nella Repubblica (decisione di Pietro, 15 dic)
MANDSH0=G[18][M].union(G[17].get(M,Polygon())).buffer(0)
for n in range(19,24):
    if M in G[n]:
        a=give(n,R,G[n][M]);G[n][M]=Polygon();log.append(('testo',n+1,'Mandalore',R,round(a,1)))
force(range(10,25),'Umbara',R,[C],link=True); force(range(10,25),'Kiros',R,[C],link=True)


# tondini separatisti della carta pubblica (Colla, Castell, Skako, Molavar, Cato Neimoidia): restano tondini,
# rossi finché la carta pubblica li dà alla Confederazione, poi blu
CIRC={}
for n in range(24):
    for k in d['steps'][n]['keys']:
        if 'Confederazione' in d['areas'][k]['n']:
            g=mp(d['areas'][k]['g'])
            for p in getattr(g,'geoms',[g]):
                if p.area<200: CIRC.setdefault(n,[]).append(p)
CIRC[17]=CIRC.get(18,[])
for n,ps in CIRC.items():
    for p in ps:
        if n in G and C in G[n]: give(n,C,p);log.append(('tondino',n+1,round(p.area)))
# 9) dopo la guerra: il Nuovo Ordine parte dall'Ordine 66 (Ex Confederazione = Confederazione, Hutt e altri uguali);
# nei capitoli dopo (fino allo Spazio Selvaggio) Hutt ed Ex Confederazione non vanno mai oltre quella forma: il resto è Impero
X='Ex Confederazione in resa';I='Impero Galattico'
XN=[nm for nm in G[24] if nm.startswith('Ex Confederazione')][0]
new={}
for nm in G[24]:
    if nm in G[23] and nm not in (I,): new[nm]=G[23][nm]
new[XN]=G[23][C]
others=unary_union(list(new.values()))
new[I]=unary_union([G[23][R]]+[G[24][x] for x in G[24]]).difference(others).buffer(0)
for nm in G[24]: G[24][nm]=new.get(nm,G[24][nm].difference(others).buffer(0))
# dopo il Nuovo Ordine: si parte sempre dalla carta del capitolo prima. L'Impero prende l'ex Confederazione per settori,
# dal centro verso l'esterno, e i settori che la storia racconta; gli Hutt perdono solo ciò che il testo dice.
# Regioni autonome, Chiss, Settore Corporativo, Hapes, Centralità: come nella carta pubblica di ogni capitolo.
RADP={26:340,27:400,28:450,29:490,30:530,31:560,32:590,33:620,34:645,35:670,36:690}
def fsec(planets): return unary_union([secg(p) for p in planets])
CIUTRIC=fsec(['Vinsoth','Bimmiel','Binquaros','Vardoss']);FOUNDRY=fsec(['Sy Myrth','Metalorn','Diado','Trasemene'])
KREETAN=fsec(['Kessel','Honoghr','Vaathkree']);DESIX=Point(SY['Desix']['x'],SY['Desix']['y']).buffer(5,64);SALIENT=fsec(['Salient'])
HOLD={26:[CIUTRIC,FOUNDRY]}   # Desix tolta su richiesta di Pietro (15 dic)
HOLDP={26:[Point(SY[p]['x'],SY[p]['y']) for p in ('Vinsoth','Bimmiel','Binquaros','Vardoss','Sy Myrth','Metalorn','Diado','Trasemene')]}
FIX=('Regioni autonome',"Ascendenza Chiss",'Settore Corporativo','Concordato di Hapes','Centralità')
for n in range(25,37):
    st=n+1;prev=G[n-1]
    XNn=[nm for nm in G[n] if nm.startswith('Ex Confederazione')]
    land=unary_union(list(prev.values())).buffer(0)
    pub={nm:g for nm,g in G[n].items()}
    new={}
    for nm in pub:
        if nm.startswith(FIX): new[nm]=pub[nm]
    fixed=unary_union(list(new.values())) if new else Polygon()
    # Hutt e zona d'influenza: quelli del capitolo prima, meno le annessioni raccontate
    hp=prev.get(H,Polygon());zp=prev.get(Z,Polygon())
    if st==27: hp=hp.difference(KREETAN).buffer(0);zp=zp.difference(KREETAN).buffer(0)
    if st>=27 and H in pub: hp=hp.intersection(pub[H].union(pub.get(Z,Polygon()))).buffer(0)
    if st>=37: land=land.union(unary_union(list(pub.values()))).buffer(0)
    if H in pub: new[H]=hp.difference(fixed).buffer(0)
    if Z in pub: new[Z]=zp.difference(fixed).buffer(0)
    # ex Confederazione
    xp=unary_union([g for k,g in prev.items() if k.startswith('Ex Confederazione')]) if any(k.startswith('Ex Confederazione') for k in prev) else Polygon()
    if st in RADP:
        xp=xp.difference(unary_union([sp for sp,dc in SECS if dc<RADP[st]])).buffer(0)
    else: xp=Polygon()
    for hg in HOLD.get(st,[]): xp=xp.union(hg.intersection(land).difference(new.get(H,Polygon())).difference(new.get(Z,Polygon()))).buffer(0)
    if st>=27: xp=xp.difference(CIUTRIC).difference(FOUNDRY).buffer(0)
    if st>=33: xp=xp.difference(DESIX).buffer(0)
    # isole di ex Confederazione chiuse nell'Impero e senza fortezze raccontate: all'Impero
    keep=[]
    for p in getattr(xp,'geoms',[xp]):
        if p.is_empty:continue
        if p.area<200 and not any(p.buffer(3).contains(q) for q in HOLDP.get(st,[])): continue
        keep.append(p)
    xp=unary_union(keep).difference(fixed).buffer(0) if keep else Polygon()
    if XNn: new[XNn[0]]=xp
    others=unary_union(list(new.values()))
    new[I]=land.difference(others).buffer(0)
    if st>=34 and 'Settore Corporativo' in new:   # Salient occupato dall'Impero
        sal=new['Settore Corporativo'].intersection(SALIENT);new['Settore Corporativo']=new['Settore Corporativo'].difference(SALIENT).buffer(0);new[I]=new[I].union(sal).buffer(0)
    G[n]={nm:new.get(nm,Polygon()) for nm in pub}
    # chiavi proprie per capitolo (le chiavi pubbliche sono condivise fra più capitoli)
    K[n]={nm:'cwp_'+cid[n]+'_'+k for nm,k in K[n].items()}

# Volume IV dopo lo Spazio Selvaggio: carte pubbliche come base solo per le aree fisse; Impero, Hutt, ex Confederazione
# e Mandalore seguono la storia partendo dal capitolo prima
import re as _re
PUB=open('/tmp/edcw/pub.html').read();_dec=json.JSONDecoder()
def _pa(k):
    i=PUB.index('"'+k+'":{')+len(k)+3;o,_=_dec.raw_decode(PUB[i:]);return o
def _pg(o):
    P=o['poly'];P=json.loads(P) if isinstance(P,str) else P;Rr=P if P and isinstance(P[0][0],list) else [P]
    g=Polygon()
    for r in Rr:
        if len(r)<3:continue
        g=g.symmetric_difference(Polygon(r).buffer(0))
    return g.buffer(0)
LATER=['impero-ascendenza','impero-thrawn','impero-ryloth','impero-castello','impero-olocron','impero-corellia','impero-fortezza','impero-gorse','impero-kessel','impero-kenobi','impero-koboh','impero-anni-lunghi','impero-macchina','impero-ferrix','impero-narkina','impero-spettri','impero-nozze','impero-malachor','impero-alderaan','impero-ghorman','impero-atollon','impero-liberazione','impero-luthen','impero-jedha','impero-scarif']
def circ(p,r=5): return Point(SY[p]['x'],SY[p]['y']).buffer(r,64)
TERV=circ('Tervissis')
_v5=json.load(open('/home/claude/cwedit/v5.json'))
V5LAND=unary_union([_pg(o) for o in _v5.values()]).buffer(0)
_L37=unary_union(list(G[36].values())).buffer(0)
_ZZ=V5LAND.difference(_L37).buffer(0)
_ZZ=unary_union([p for p in getattr(_ZZ,'geoms',[_ZZ]) if p.area>500])   # zone conquistate della carta del Volume V (Rellnas, Gree, Ord Dalet, Jedha...)
_ZZ=unary_union([_ZZ,fsec(['Endor']).difference(_L37)]).buffer(0)   # Pietro, 16 dic: l'espansione imperiale arriva fino a Endor (settore Zuma)
# Endor collegato al resto dell'Impero: i settori sulla via più breve fra Zuma e il territorio imperiale
from shapely.geometry import LineString as _LSe
from shapely.ops import nearest_points as _npe
_pe=Point(SY['Endor']['x'],SY['Endor']['y']);_ln=_LSe([_pe,_npe(_L37,_pe)[0]])
_ZZ=unary_union([_ZZ]+[sp.difference(_L37) for sp,_ in SECS if sp.intersects(_ln.buffer(4))]).buffer(0)
_pieces=[]
for sp,_ in SECS:
    x=_ZZ.intersection(sp).buffer(0)
    if x.area>5: _pieces.append(x)
_rest=_ZZ.difference(unary_union([sp for sp,_ in SECS])).buffer(0)
if _rest.area>5: _pieces+= [p for p in getattr(_rest,'geoms',[_rest]) if p.area>5]
_pieces.sort(key=lambda p:p.distance(_L37))
_i0,_i1=1,len(LATER)-1   # da Thrawn a Scarif
_dead={'Jedha':LATER.index('impero-macchina'),'Kafrene':LATER.index('impero-jedha'),'Endor':LATER.index('impero-scarif')}
CONQ=[]
CONQU=_ZZ
for k,p in enumerate(_pieces):
    ci=_i0+int(k*(_i1-_i0+1)/len(_pieces))
    for pl,dl in _dead.items():
        if p.buffer(1).contains(Point(SY[pl]['x'],SY[pl]['y'])): ci=min(ci,dl)
    CONQ.append((p,ci))
MANDSH=MANDSH0
XKEY=[nm for nm in G[36] if nm.startswith('Ex Confederazione')]
XNAME=XKEY[0] if XKEY else "Ex Confederazione in resa all'Impero"
# Tervissis resta separatista (tondino) dalla fine della guerra fino alla caduta (cap. Corellia, 13 BBY)
for n in range(24,37):
    if XNAME not in G[n] and n>=25:
        G[n][XNAME]=Polygon();K[n][XNAME]='cwp_'+cid[n]+'_excis_H17'
    if XNAME in G[n]:
        G[n][XNAME]=G[n][XNAME].union(TERV).buffer(0)
        for o in G[n]:
            if o!=XNAME:G[n][o]=G[n][o].difference(TERV).buffer(0)
EXTRA={XNAME:'excis_H17',Z:'v4m_wr',M:'ev3_caduta-nuovo-ordine_11'}
for j,c_ in enumerate(LATER):
    n=37+j;prev=G[n-1]
    m_=_re.search(r"\n '?"+_re.escape(c_)+r"'?:\{(?:nc:1,|rgl:1,)?c:'[^\n]*",PUB)
    ks=_re.findall(r"'([^']+)'",_re.search(r"\bar:\[([^\]]*)\]",m_.group(0)).group(1))
    pub={};src={}
    for k in ks:
        o=_pa(k);pub[o['name']]=_pg(o);src[o['name']]=k
    new={nm:g for nm,g in pub.items() if nm.startswith(FIX)}
    fixed=unary_union(list(new.values()))
    land=unary_union(list(prev.values())).buffer(0)
    hp=prev.get(H,Polygon())
    if c_!='impero-ascendenza':   # capitolo fuori sequenza: non cambia confini
        land=land.union(unary_union(list(pub.values()))).buffer(0)   # espansione imperiale come nella carta pubblica
        if H in pub: hp=hp.intersection(pub[H]).buffer(0)             # conquista dello Spazio Hutt come nella carta pubblica
    new[H]=hp.difference(fixed).buffer(0)
    new[Z]=prev.get(Z,Polygon()).difference(fixed).buffer(0)
    new[XNAME]=TERV if c_ in LATER[:LATER.index('impero-corellia')] else Polygon()
    if LATER.index(c_)>=LATER.index('impero-anni-lunghi'):   # annessioni di Jelucan e di Asation
        ann=fsec(['Jelucan','Asation']).difference(land).buffer(0);land=land.union(ann).buffer(0)
    # zone conquistate che comparivano nella carta del Volume V: entrano a poco a poco, settore per settore
    for _pc,_ci in CONQ:
        if LATER.index(c_)>=_ci: land=land.union(_pc).buffer(0)
    new[M]=MANDSH if LATER.index(c_)>=LATER.index('impero-liberazione') else Polygon()   # Mandalore libera
    new['Impero Galattico']=land.difference(unary_union([g for k,g in new.items()])).buffer(0)
    G[n]={};K[n]={}
    for nm in ['Impero Galattico',H,Z]+[x for x in pub if x not in ('Impero Galattico',H,Z)]+[XNAME,M]:
        if nm in G[n] or nm not in new:continue
        G[n][nm]=new[nm];K[n][nm]='cwp_'+c_+'_'+(src.get(nm) or EXTRA[nm])
    cid.append(c_)
NALL=37+len(LATER)
_TP=Point(SY['Tervissis']['x'],SY['Tervissis']['y'])
print('DBG prima',[(n+1,[k[:8] for k,g in G[n].items() if g.contains(_TP)]) for n in (25,26,27,30,37,40)],flush=True)

# Volume IV, pulizia mirata: la zona d'influenza hutt dentro l'Impero non ha più senso (diventa Impero);
# dell'ex Confederazione restano solo i pezzi consistenti o con una roccaforte raccontata; lo Spazio Hutt perde le dita sottili
IMP='Impero Galattico'
HPTS=[Point(SY[p]['x'],SY[p]['y']) for p in ('Tervissis',)]
for n in range(25,NALL):
    if IMP not in G[n]:continue
    if Z in G[n] and not G[n][Z].is_empty:
        G[n][IMP]=G[n][IMP].union(G[n][Z]).buffer(0);G[n][Z]=Polygon()
    for xn in [k for k in G[n] if k.startswith('Ex Confederazione')]:
        keep=[];lost=[]
        for p in getattr(G[n][xn],'geoms',[G[n][xn]]):
            if p.is_empty:continue
            hold=any(p.buffer(1).contains(q) for q in HPTS) and p.area<400
            if hold or p.area>=1500: keep.append(p)
            else: lost.append(p)
        if lost:
            G[n][xn]=unary_union(keep).buffer(0) if keep else Polygon()
            G[n][IMP]=G[n][IMP].union(unary_union(lost)).buffer(0)
    for xn in [k for k in G[n] if k.startswith('Ex Confederazione')]:
        xg=G[n][xn]
        if xg.is_empty:continue
        o=xg.buffer(-10).buffer(10).intersection(xg).buffer(0)
        o=unary_union([o,xg.intersection(unary_union([q.buffer(6) for q in HPTS]))]).buffer(0)
        cut=xg.difference(o).buffer(0)
        if cut.area>0: G[n][xn]=o;G[n][IMP]=G[n][IMP].union(cut).buffer(0)
    if n>=26:   # l'ex Confederazione non ricresce
        for xn in [k for k in G[n] if k.startswith('Ex Confederazione')]:
            px=unary_union([g for k,g in G[n-1].items() if k.startswith('Ex Confederazione')])
            extra=G[n][xn].difference(px).buffer(0)
            if extra.area>0: G[n][xn]=G[n][xn].intersection(px).buffer(0);G[n][IMP]=G[n][IMP].union(extra).buffer(0)
    # spuntoni del bordo esterno dell'Impero e isolette imperiali nuove: via
    land=unary_union([g.buffer(0) for g in G[n].values()]).buffer(0.01).buffer(-0.01)
    import shapely as _sh
    try: sp=land.difference(land.buffer(-6).buffer(6)).intersection(G[n][IMP]).buffer(0)
    except Exception:
        l2=_sh.set_precision(land,0.05);sp=_sh.set_precision(l2.difference(l2.buffer(-6).buffer(6)),0.05).intersection(_sh.set_precision(G[n][IMP],0.05)).buffer(0)
    old25=unary_union(list(G[24].values())).buffer(0)
    sp=unary_union([p for p in getattr(sp,'geoms',[sp]) if not p.is_empty and p.intersection(old25).area<p.area*0.5]) if not sp.is_empty else sp
    if not sp.is_empty:   # nelle zone conquistate si tolgono solo gli spuntoni piccoli
        _big=sp.intersection(CONQU).buffer(0)
        _big=unary_union([p for p in getattr(_big,'geoms',[_big]) if p.area>=300]) if not _big.is_empty else _big
        sp=sp.difference(_big).buffer(0) if not _big.is_empty else sp
    # nelle zone conquistate si chiudono le tacche del bordo
    try:
        _cl=land.buffer(4,join_style=1).buffer(-4,join_style=1).difference(land).intersection(CONQU.buffer(6)).buffer(0)
        if not _cl.is_empty: G[n][IMP]=G[n][IMP].union(_cl).buffer(0)
    except Exception: pass
    if not sp.is_empty: G[n][IMP]=G[n][IMP].difference(sp).buffer(0)
    isl=[p for p in getattr(G[n][IMP],'geoms',[G[n][IMP]]) if 0<p.area<1500 and p.intersection(old25).area<p.area*0.5 and p.intersection(CONQU).area<p.area*0.5]
    if isl: G[n][IMP]=G[n][IMP].difference(unary_union(isl)).buffer(0)
    # frammenti minuscoli delle aree fisse
    for fk in [k for k in G[n] if k.startswith(FIX) and not k.startswith('Ascendenza')]:
        g=G[n][fk];small=[p for p in getattr(g,'geoms',[g]) if 0<p.area<300]
        if small: G[n][fk]=g.difference(unary_union(small)).buffer(0);G[n][IMP]=G[n][IMP].union(unary_union(small)).buffer(0)
    if H in G[n] and not G[n][H].is_empty:
        h=G[n][H];o=h.buffer(-6).buffer(6).intersection(h).buffer(0)
        cut=h.difference(o).buffer(0)
        if cut.area>0: G[n][H]=o;G[n][IMP]=G[n][IMP].union(cut).buffer(0)
# 6) pulizia dei confini: via spuntoni, strisce sottili, segmenti fantasma e pezzetti vuoti.
# Ogni area tiene il suo "nucleo" (apertura di raggio 2,5); quello che avanza va all'area vicina con cui confina di più
# (mai allo Spazio Hutt se non era suo); i pezzetti senza sistemi dentro sotto 400 unità vanno al vicino; buchi vuoti chiusi.
from shapely.geometry import Polygon as _PP, MultiPoint
from shapely.strtree import STRtree
SYSP=[Point(x,y) for x,y in d['sys']];_tree=STRtree(SYSP)
def nsys(g): return sum(1 for i in _tree.query(g) if g.contains(SYSP[i]))
RR=2.5
for n in list(range(1,24))+list(range(24,NALL)):
    orig={k:v for k,v in G[n].items()}
    land=unary_union(list(orig.values())).buffer(0)
    core={}
    for nm,g in orig.items():
        out=[]
        for p in getattr(g,'geoms',[g]):
            if p.is_empty:continue
            q=p.buffer(-RR).buffer(RR).intersection(p)
            if q.is_empty:
                if p.area>=60 and p.area/(p.length**2)>0.03: out.append(p)
            else: out.append(q)
        core[nm]=unary_union(out).buffer(0) if out else Polygon()
    # sovrapposizioni impossibili, ma per sicurezza
    left=land.difference(unary_union(list(core.values()))).buffer(0)
    for p in getattr(left,'geoms',[left]):
        if p.area<1e-4:continue
        was=max(orig.items(),key=lambda kv:kv[1].intersection(p).area)[0]
        cand=[k for k in core if k not in (H,Z) or k==was]
        nb=max(cand,key=lambda k:core[k].intersection(p.buffer(0.8)).area)
        if core[nb].intersection(p.buffer(0.8)).area<=0: nb=was
        core[nb]=core[nb].union(p).buffer(0)
    # pezzetti senza sistemi
    for nm in list(core):
        for p in list(getattr(core[nm],'geoms',[core[nm]])):
            if p.is_empty or p.area>=400 or nsys(p)>0:continue
            cand=[k for k in core if k!=nm and (k not in (H,Z))]
            if not cand:continue
            nb=max(cand,key=lambda k:core[k].intersection(p.buffer(1)).area)
            if core[nb].intersection(p.buffer(1)).area<=0:continue
            core[nm]=core[nm].difference(p).buffer(0);core[nb]=core[nb].union(p.buffer(0.05)).buffer(0)
    # buchi senza nulla dentro e fessure fra pezzi della stessa area
    placed=Polygon()
    for nm in sorted(core,key=lambda k:-core[k].area):
        g=core[nm].buffer(0.3,join_style=2).buffer(-0.3,join_style=2).buffer(0)
        oth=unary_union([core[o] for o in core if o!=nm])
        out=[]
        for p in getattr(g,'geoms',[g]):
            if p.is_empty:continue
            keep=[i for i in p.interiors if _PP(i).difference(oth).area<_PP(i).area*0.5 or _PP(i).area>200]
            out.append(_PP(p.exterior,keep))
        try: g=unary_union(out).difference(placed).buffer(0)
        except Exception:
            import shapely
            parts=[]
            for q in out:
                try: parts.append(shapely.set_precision(q,0.05).difference(shapely.set_precision(placed,0.05)).buffer(0))
                except Exception:
                    try: parts.append(q.buffer(0.01).difference(placed.buffer(0.01)).buffer(0))
                    except Exception: parts.append(q)
            g=unary_union(parts).buffer(0)
        G[n][nm]=g
        try: placed=placed.union(g)
        except Exception: placed=unary_union([placed.buffer(0.01),g.buffer(0.01)])
print('DBG dopo',[(n+1,[k[:8] for k,g in G[n].items() if g.contains(_TP)]) for n in (25,26,27,30,37,40)],flush=True)
json.dump(log,open('log.json','w'),ensure_ascii=False)
import pickle;pickle.dump((G,K,cid),open('G.pkl','wb'))
from collections import Counter
print(Counter((l[0]) for l in log));print([l for l in log if l[0]=='testo'])
