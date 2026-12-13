# Ritocchi puntuali alle carte del Prologo e del Volume I (controllo testo-carte del 9 dicembre 2026):
# mondi neutrali in bianco, Ossus nella Repubblica, Spazio mandaloriano nell'età oscura, luoghi e rotte citati nel testo,
# legenda senza date.
import re,json,hashlib,math
from shapely.geometry import box, Polygon,Point
from shapely.ops import unary_union
P='/home/claude/cronache/index.html'; s=open(P).read()
i=s.find('const AREAS=')+12; A,_=json.JSONDecoder().raw_decode(s[i:])
for m in re.finditer(r'Object\.assign\(AREAS,',s):
    o,_=json.JSONDecoder().raw_decode(s[m.end():]); A.update(o)
PL={m.group(1) or m.group(2):(float(m.group(4)),float(m.group(5))) for m in re.finditer(r"(?:'([a-z0-9-]+)'|\b([a-z][a-z0-9]*)):\[\"([^\"]+)\",(-?[\d.]+),(-?[\d.]+)",s[s.find('const PL='):s.find('const PL=')+2000000])}
def geo(p):
    if not p: return Polygon()
    if isinstance(p[0][0],list):
        g=Polygon(p[0]).buffer(0)
        for r in p[1:]: g=g.symmetric_difference(Polygon(r).buffer(0))
        return g
    return Polygon(p).buffer(0)
def enc(g):
    rings=[]
    for q in (g.geoms if hasattr(g,'geoms') else [g]):
        if q.is_empty or q.area<2: continue
        rings.append([[round(x,1),round(y,1)] for x,y in q.exterior.coords])
        for h in q.interiors: rings.append([[round(x,1),round(y,1)] for x,y in h.coords])
    return rings
NEW={}
# Centralità: aderisce al bordo esterno dell'Orlo Esterno (vale in tutto il sito)
import sys as _sys; _sys.path.insert(0,'/home/claude/build')
from aderisci_orlo import aderisci_orlo, OUTER as _OUTER, EXT as _EXT
A['centr']=dict(A['centr'],poly=enc(aderisci_orlo(geo(A['centr']['poly']))))
CORE=json.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/core.json'))
def sector(*names):
    ps=[]
    for sc in CORE['coreSectors']:
        if sc['name'] in names:
            for part in sc['parts']:
                rings=part if isinstance(part[0][0],list) else [part]
                ps.append(Polygon(rings[0],[r for r in rings[1:] if len(r)>=3]).buffer(0))
    return unary_union(ps).buffer(0.8).buffer(-0.8)
def line(ch):
    m=re.search(r"\n '?%s'?:\{c:[^\n]*"%re.escape(ch),s); return m
def setline(m,t):
    global s; s=s[:m.start()]+t+s[m.end():]
def getlist(t,key,lgm=False):
    if lgm:
        g=re.search(r"lgm:\{([^}]*)\}",t)
        if not g: return None
        mm=re.search(r"\b%s:\[([^\]]*)\]"%key,g.group(1))
    else:
        mm=re.search(r"[{,]%s:\[([^\]]*)\]"%key,t[:t.find('lgm:') if 'lgm:' in t else len(t)])
    return re.findall(r"'([^']+)'",mm.group(1)) if mm else None
def putlist(t,key,vals,lgm=False):
    v="%s:[%s]"%(key,",".join("'%s'"%x for x in vals))
    if lgm:
        g=re.search(r"lgm:\{([^}]*)\}",t)
        if not g: return t[:-2]+",lgm:{%s}},"%v if t.endswith('},') else t
        inner=g.group(1)
        inner=re.sub(r"\b%s:\[[^\]]*\]"%key,v,inner) if re.search(r"\b%s:\["%key,inner) else (inner+','+v if inner else v)
        return t[:g.start(1)]+inner+t[g.end(1):]
    cut=t.find('lgm:') if 'lgm:' in t else len(t)
    head=t[:cut]
    head=re.sub(r"([{,])%s:\[[^\]]*\]"%key,lambda a:a.group(1)+v,head) if re.search(r"[{,]%s:\["%key,head) else head.replace("lab:{}","lab:{},"+v,1)
    return head+t[cut:]
def modes(t):
    """liste di aree per modalità: ('ar',False) canon/base, ('ar',True) Legends se c'è lgm.ar"""
    out=[('ar',False)]
    if getlist(t,'ar',True) is not None: out.append(('ar',True))
    return out
def gk(k,lg):
    if lg and (k+'L') in A: return A[k+'L']
    return NEW.get(k) or A[k]
def tagk(k,ch): return k+'_r'+hashlib.md5(ch.encode()).hexdigest()[:4]
def circ(p,r): x,y=PL[p]; return Point(x,y).buffer(r,32)
LGONLY=set(re.findall(r"\[(?:\d+|'L'),(?:'[^']*'|\"[^\"]*\"),'([a-z0-9-]+)',1\]",s[s.find('const VOLS='):s.find('const VOLS=')+200000]))
def edit_areas(ch,fn):
    """fn(geometrie, lg) -> (chiavi cambiate -> geometria nuova o None, aree da aggiungere)"""
    m=line(ch); t=m.group(0)
    for key,lgm in modes(t):
        ks=getlist(t,key,lgm) or []
        # la lista base vale per il canon e, con le varianti ...L, per il Legends: si fanno tutte e due
        runs=[True] if (lgm or ch in LGONLY) else [False,True]
        out=list(ks); done={}
        for lg in runs:
            G={k:geo(gk(k,lg)['poly']) for k in ks if k in A or k in NEW}
            ch_new,add=fn(G,lg)
            for k,g in ch_new.items():
                nk=tagk(k,ch+str(len(NEW)))
                suffix='L' if (lg and not lgm and ch not in LGONLY) else ''
                if suffix and (k+'L') not in A: continue   # nessuna variante Legends: vale quella base
                if g is None or g.is_empty: done[k]=None; continue
                NEW[nk+suffix]=dict(gk(k,lg),poly=enc(g)); done[k]=nk
            for nk,(base,g) in add.items():
                if not (lg and not lgm and ch not in LGONLY): NEW[nk]=dict(base,poly=enc(g)); done.setdefault('+'+nk,nk)
        out=[done.get(k,k) for k in ks if done.get(k,k)]+[v for k,v in done.items() if k.startswith('+')]
        t=putlist(t,key,out,lgm)
    setline(m,t)
NEUTR={'name':'Spazio neutrale','col':'#eef1f5'}
def neutrali(ch,places,r=5):
    def fn(G,lg):
        c=unary_union([sector('Bothan') if p=='bothawui' else circ(p,r) for p in places])
        new={k:g.difference(c) for k,g in G.items() if g.intersects(c)}
        return new,{'neutr_'+ch:(NEUTR,c)}
    edit_areas(ch,fn)
# 1. Pace fredda: Alderaan si dichiara indipendente; Bothawui e Rodia escono dalla Repubblica per il trattato
neutrali('pace-fredda',['alderaan','bothawui'],6)
# 4. Mondi di frontiera: Bardotta neutrale
neutrali('frontiera',['bardotta'],6)
# 2. Terza guerra: Ossus (colonia Jedi) è della Repubblica, non dell'Impero
def ossus(G,lg):
    c=circ('ossus',8); kr=[k for k in G if A[k]['name'].startswith('Repubblica')]
    new={k:g.difference(c) for k,g in G.items() if g.intersects(c) and k not in kr}
    if kr: new[kr[0]]=unary_union([G[kr[0]],c])
    return new,{}
edit_areas('terza-guerra',ossus)
# 3. Età oscura: lo Spazio mandaloriano resta con la sua forma solita
for ch in ('spada-oscura','sacco-tempio','caduta-coruscant'):
    def fn(G,lg,ch=ch):
        md=geo(A['mandsp']['poly'])
        new={k:g.difference(md) for k,g in G.items() if g.intersects(md)}
        return new,{'mandsp_'+ch:(A['mandsp'],md)}
    edit_areas(ch,fn)
# 6. Mondi di frontiera: la Via Hydiana citata nel testo va sulla carta
m=line('frontiera'); t=m.group(0)
for lg in (False,True):
    rt=getlist(t,'rt',lg)
    if rt is None and lg: continue
    rt=rt or []
    if 'Via Hydiana' not in rt: t=putlist(t,'rt',rt+['Via Hydiana'],lg)
setline(m,t)
# 9. luoghi citati nel testo che mancavano sulla carta (e due punti senza riscontro nel testo)
PTS={'pace-fredda':(['alderaan'],[]),'via-stelle':(['coruscant'],[]),'primi-voli':(['metellos','tepasi','humbarine'],[]),'iperspazio':(['thisspias'],[]),
     'mandalore-grande':(['coruscant'],[]),'frontiera':(['coruscant'],[]),'grande-pace':([],['nal-hutta']),'grande-manifesto':([],[])}
for ch,(add,rem) in PTS.items():
    m=line(ch); t=m.group(0)
    for lg in (False,True):
        p=getlist(t,'pts',lg)
        if p is None: continue
        p=[x for x in p if x not in rem]+[x for x in add if x not in p and x in PL]
        t=putlist(t,'pts',p,lg)
    setline(m,t)
# Ord Mantell nella carta Legends del Grande Manifesto: il testo Legends non lo cita
m=line('grande-manifesto'); t=m.group(0); p=getlist(t,'pts',True) or getlist(t,'pts')
t=putlist(t,'pts',[x for x in p if x!='ord-mantell'],True); setline(m,t)

# ---- continuità degli stati minori e dei mondi neutrali (verifica sulle fonti del 9 dicembre 2026) ----
VOL2=[c for c in re.findall(r"<section class=\"view\" id=\"v-([a-z0-9-]+)\"",s) if c.startswith('alta-') or c=='crisi-di-jedha']
def add_area(ch,key,geom,base,mode='both',cut=True):
    """aggiunge un'area alla carta del capitolo; le altre aree le fanno posto. mode: both, L (solo Legends)"""
    m=line(ch)
    if not m: return
    t=m.group(0)
    targets=[]
    if mode=='both': targets=[(False,)] + ([(True,)] if getlist(t,'ar',True) is not None else [])
    else:
        if getlist(t,'ar',True) is not None or ch not in LGONLY: targets=[(True,)]
        else: targets=[(False,)]
    for (lgm,) in targets:
        ks=getlist(t,'ar',lgm)
        if ks is None: ks=list(getlist(t,'ar') or [])   # nuova lista Legends a partire da quella base
        same=[k for k in ks if (NEW.get(k) or A.get(k) or {}).get('name','').split(',')[0]==base['name'].split(',')[0]]
        if same:
            if base is not NEUTR: continue
            k0=same[0]; g0=geo((NEW.get(k0) or A[k0])['poly']); geom=unary_union([g0,geom]); ks=[k for k in ks if k!=k0]
        out=[]
        for k in ks:
            src=NEW.get(k) or A.get(k)
            if cut and src and src.get('poly'):
                lgv=(lgm or ch in LGONLY) and (k+'L') in A
                g=geo((A[k+'L'] if lgv else src)['poly'])
                if g.intersects(geom):
                    nk=tagk(k,ch+key+str(len(NEW))); NEW[nk]=dict(A[k+'L'] if lgv else src,poly=enc(g.difference(geom))); out.append(nk); continue
            out.append(k)
        key2=key+str(len(NEW)) if key in NEW else key
        NEW[key2]=dict(base,poly=enc(geom)); out.append(key2)
        t=putlist(t,'ar',out,lgm)
    setline(m,t)
def neutral(chs,places,r=6):
    for ch in chs:
        g=unary_union([sector('Bothan') if p=='bothawui' else circ(p,r) for p in places])
        add_area(ch,'neutr_'+'_'.join(places)[:20]+'_'+ch,g,NEUTR)
def enclave(chs,place,name_start,r=6):
    for ch in chs:
        def fn(G,lg):
            c=circ(place,r); kk=[k for k in G if (NEW.get(k) or A[k])['name'].startswith(name_start)]
            new={k:g.difference(c) for k,g in G.items() if g.intersects(c) and k not in kk}
            if kk: new[kk[0]]=unary_union([G[kk[0]],c])
            return new,{}
        edit_areas(ch,fn)
CW=['pace-fredda','guerra-galattica','terza-guerra']
# Alderaan indipendente e in guerra civile dal Trattato di Coruscant fino all'invasione dell'Impero Eterno
neutral(['guerra-galattica','terza-guerra'],['alderaan'])
# Bothawui espulsa dal trattato: fuori dalla Repubblica (e mai sotto i Sith) fino alle Guerre dei Cloni
BOTH=['guerra-galattica','terza-guerra','frontiera','nuove-guerre-sith','spada-oscura','sacco-tempio','caduta-coruscant','ultimo-sith','rinascita','grande-pace']+VOL2
neutral(BOTH,['bothawui'])
# Rodia annessa all'Impero Sith dal trattato: enclave sith (nella Pace fredda era stata messa neutrale: si corregge sotto)
enclave(CW,'rodia','Impero Sith')
# Bardotta neutrale dal 2000 BBY circa alla fine delle Guerre dei Cloni
neutral(['nuove-guerre-sith','spada-oscura','sacco-tempio','caduta-coruscant','ultimo-sith','rinascita','grande-pace']+VOL2,['bardotta'])
# Impero Tapani: 7328 - 1582 BBY
for ch in ['nuove-guerre-sith']: add_area(ch,'tapemp_'+ch,geo(A['tapemp']['poly']),A['tapemp'])
# Ridotta Argazdana: 3970 - 3670 BBY
add_area('grande-guerra','argaz_grande-guerra',geo(A['argaz']['poly']),A['argaz'])
# Concordato di Hapes (Legends): dal 4050 BBY circa, isolato fino all'8 ABY
HAP=['guerre-jedi-sith','restaurazione','guerre-mandaloriane','guerra-civile-jedi','purga-jedi','naboo','hydian','grande-guerra','pace-fredda','guerra-galattica','impero-eterno','terza-guerra','spada-oscura','sacco-tempio','caduta-coruscant']+VOL2
for ch in HAP: add_area(ch,'hapes_'+ch,geo(A['hapes']['poly']),A['hapes'])
# Centralità (Legends): dal 3350 BBY, ancora in piedi in epoca imperiale
for ch in ['spada-oscura','sacco-tempio','caduta-coruscant']+VOL2: add_area(ch,'centr_'+ch,geo(A['centr']['poly']),A['centr'])
# Spazio mandaloriano nel Volume II (indipendenza garantita da un trattato)
for ch in VOL2: add_area(ch,'mandsp_'+ch,geo(A['mandsp']['poly']),A['mandsp'])

# ---- stati minori in tutto il sito (decisioni di Pietro, 9 dicembre 2026) ----
# indipendenti: area col proprio colore; neutrali: spazio neutrale bianco; autonomi dentro l'Impero: un solo colore,
# sottotono dell'Impero; occupati: nessuna area. Hapes e Centralità valgono anche nel canon (il canon non li smentisce).
_vs=s[s.find('VOLS=['):]; _vs=_vs[:_vs.find('\n];')]
IDS=[]
for _c in re.findall(r"\[[^\[\],]*,(?:'[^']*'|\"[^\"]*\"),'([a-z0-9-]+)'(?:,1)?\]",_vs):
    if _c not in IDS: IDS.append(_c)
def span(a,b): return IDS[IDS.index(a):IDS.index(b)+1]
V3PRE=span('caduta-ragazzi-tempio','caduta-separatisti'); V3CW=span('caduta-kamino','ordine-66')
V4=span('caduta-nuovo-ordine','ribellione-jakku'); V6=span('nuova-concordato','ordine-hosnian'); V8=span('ordine-starkiller','ordine-exegol')
CORP={'name':'Settore Corporativo','col':'#d9a441'}
AUTO={'name':"Regioni autonome dell'Impero",'col':'#f2a0a4','note':"Legends: Spazio Bothan (stato cliente), Tapani (autonomia delle casate nobiliari), Egemonia di Tion (indipendenza nominale), Senex e Juvex (presenza imperiale simbolica)"}
BOTHAN=sector('Bothan')
# Hapes e Centralità anche nel canon: dove c'erano solo nella lista Legends, vanno anche in quella base
for ch in IDS:
    m=line(ch)
    if not m: continue
    t=m.group(0); lgl=getlist(t,'ar',True)
    if not lgl: continue
    for nm_,src in (('Concordato di Hapes','hapes'),('Centralità','centr')):
        if any((NEW.get(k) or A.get(k) or {}).get('name','').startswith(nm_) for k in lgl):
            add_area(ch,src+'_c_'+ch,geo(A[src]['poly']),A[src])
ALL3=V3PRE+V3CW
# Settore Corporativo: indipendente dalla Repubblica almeno dal 132 BBY, mai annesso dall'Impero, esiste ancora con la Nuova Repubblica
for ch in ['alta-fine-eta']+ALL3+V4+V6+V8: add_area(ch,'corp_'+ch,sector('Settore Corporativo'),CORP)
# Volume II: per continuità la Repubblica ha la stessa area che ha alla fine del Volume I, dopo Ruusan;
# ciò che prima era Repubblica fuori da quell'area passa alla Frontiera
_t=line('grande-pace').group(0)
_vk=[k for k in getlist(_t,'ar') if (NEW.get(k) or A.get(k) or {}).get('name','').startswith('Repubblica Galattica')][0]
_VIOLA=geo((NEW.get(_vk) or A.get(_vk))['poly'])
def _rep_come_39(G,lg):
    nm=lambda k:(gk(k,lg) or {}).get('name','')
    rk=[k for k in G if nm(k)=='Repubblica Galattica']; fk=[k for k in G if nm(k)=='Frontiera Galattica']
    if not rk: return {},{}
    rk=rk[0]; altri=unary_union([g for k,g in G.items() if k!=rk and k not in fk and g is not None])
    nr=_VIOLA.difference(altri).buffer(0)
    out={rk:nr}
    if fk:
        fk=fk[0]; out[fk]=unary_union([G[fk],G[rk]]).difference(nr).difference(altri).buffer(-0.4).buffer(0.4)
    return out,{}
for ch in VOL2: edit_areas(ch,_rep_come_39)
# e la Frontiera si estende ai pezzi di Orlo Esterno che nessuna area copre
def _ring(x): return x if isinstance(x[0][0],(int,float)) else x[0]
_OR=Polygon(_ring(CORE['outerRegion'][0])).buffer(0).difference(Polygon(_ring(CORE['outerHole'][0])).buffer(0))
def _frontiera_orlo(G,lg):
    fk=[k for k in G if (gk(k,lg) or {}).get('name')=='Frontiera Galattica']
    if not fk: return {},{}
    fk=fk[0]; tutte=unary_union([g for g in G.values() if g is not None])
    libero=_OR.difference(tutte).buffer(-0.5).buffer(0.5)
    pezzi=[p for p in getattr(libero,'geoms',[libero]) if p.area>3]
    if not pezzi: return {},{}
    return {fk:unary_union([G[fk]]+[p.buffer(0.3) for p in pezzi]).difference(unary_union([g for k,g in G.items() if k!=fk and g is not None])).buffer(0)},{}
for ch in VOL2: edit_areas(ch,_frontiera_orlo)
# pulizia: briciole di Frontiera staccate dentro la Repubblica passano alla Repubblica
def _briciole(G,lg):
    nm=lambda k:(gk(k,lg) or {}).get('name','')
    rk=[k for k in G if nm(k)=='Repubblica Galattica']; fk=[k for k in G if nm(k)=='Frontiera Galattica']
    if not rk or not fk: return {},{}
    rk,fk=rk[0],fk[0]; f=G[fk]; ps=sorted(getattr(f,'geoms',[f]),key=lambda p:-p.area)
    br=[p for p in ps[1:] if p.area<25 and p.buffer(1).difference(G[rk]).difference(p).area<p.buffer(1).difference(p).area*0.5]
    if not br: return {},{}
    b=unary_union(br)
    return {fk:f.difference(b.buffer(0.2)).buffer(0),rk:unary_union([G[rk],b.buffer(0.2)]).buffer(0)},{}
for ch in VOL2: edit_areas(ch,_briciole)
# il Settore Corporativo è l'ultimo spazio esplorato a nord-est: nessun'altra area sopra o a destra di esso,
# e in quella zona nulla oltre il confine esterno dell'Orlo Esterno
_CS=sector('Settore Corporativo'); _x0,_y0,_x1,_y1=_CS.bounds
_LIM=unary_union([Polygon(CORE['outerRegion'][0]).buffer(0),Polygon(CORE['huttRegion'][0]).buffer(0)]).buffer(0)
_Z=unary_union([box(_x0,-1000,3000,_y1),box(1080,-1000,3000,720).difference(_LIM)]).difference(_CS)
def _taglia_ne(G,lg):
    return {k:g.difference(_Z) for k,g in G.items() if g is not None and not k.startswith('corp_') and g.intersects(_Z) and g.intersection(_Z).area>0.5},{}
for ch in ['alta-fine-eta']+ALL3+V4+V6+V8: edit_areas(ch,_taglia_ne)
# 21 del Volume II: la Frontiera Galattica aderisce al Settore Corporativo e alle aree vicine, senza fessure
def _aderisci_frontiera(G,lg):
    fk=[k for k in G if (gk(k,lg) or {}).get('name')=='Frontiera Galattica']
    if not fk: return {},{}
    f=fk[0]; tutte=unary_union([g for g in G.values() if g is not None])
    chiuso=tutte.buffer(9,join_style=2).buffer(-9,join_style=2)
    buchi=chiuso.difference(tutte)
    pezzi=[p for p in getattr(buchi,'geoms',[buchi]) if not p.is_empty and p.distance(G[f])<0.6]
    if not pezzi: return {},{}
    nf=unary_union([G[f]]+[p.buffer(0.3) for p in pezzi]).difference(unary_union([g for k,g in G.items() if k!=f and g is not None])).buffer(0)
    return {f:nf},{}
edit_areas('alta-fine-eta',_aderisci_frontiera)
# Hapes e Centralità: indipendenti in tutte le epoche successive
for ch in ALL3+V4+V6+V8:
    add_area(ch,'hapes_'+ch,geo(A['hapes']['poly']),A['hapes'])
    add_area(ch,'centr_'+ch,geo(A['centr']['poly']),dict(A['centr'],note="Legends: alleata dell'Impero ma di fatto indipendente, sotto Rokur Gepta") if ch in V4 else A['centr'])
# Spazio mandaloriano indipendente prima delle Guerre dei Cloni (nelle Guerre dei Cloni sta nel Consiglio dei Sistemi Neutrali)
for ch in V3PRE: add_area(ch,'mandsp_'+ch,geo(A['mandsp']['poly']),A['mandsp'])
# Spazio Bothan neutrale (tutto il settore) dal Trattato di Coruscant alla fine delle Guerre dei Cloni
for ch in ALL3: neutral([ch],['bothawui'])
# Bardotta neutrale fino alla fine delle Guerre dei Cloni
for ch in ALL3: neutral([ch],['bardotta'])
# sotto l'Impero: Spazio Bothan, Tapani, Egemonia di Tion (indipendenza nominale), Senex e Juvex (presenza simbolica)
# Legends: Spazio Bothan stato cliente, Tapani autonomo, Egemonia di Tion ridotta con indipendenza nominale, Senex e Juvex con presenza imperiale simbolica (Pietro, 13 dicembre 2026)
AUTOG=unary_union([BOTHAN,sector('Tapani'),sector('Egemonia di Tion'),sector('Senex','Juvex')])
for ch in V4: add_area(ch,'auto_'+ch,AUTOG,AUTO)
# Senex e Juvex non entrano mai nella Nuova Repubblica: indipendenti
for ch in V6: add_area(ch,'senex_'+ch,sector('Senex','Juvex'),{'name':'Settori di Senex e Juvex','col':'#b7a6d9'})
# primo capitolo del Volume II: sopra lo Spazio Hutt torna Repubblica, e in Legends il giallo combacia col viola in basso a destra
def _nm(k): return (NEW.get(k) or A.get(k) or {}).get('name','')
def _prima_v2():
    m=line('alta-frontiera'); t=m.group(0); ks=getlist(t,'ar')
    rk=[k for k in ks if _nm(k)=='Repubblica Galattica'][0]; fk=[k for k in ks if _nm(k)=='Frontiera Galattica'][0]
    hk=[k for k in ks if _nm(k).startswith('Spazio Hutt')][0]
    R,F,H=[geo(gk(k,False)['poly']) for k in (rk,fk,hk)]
    t39=line('grande-pace').group(0); l39=getlist(t39,'ar'); l39L=getlist(t39,'ar',True) or l39
    H39=geo(gk([k for k in l39 if _nm(k).startswith('Spazio Hutt')][0],False)['poly'])
    VC=geo(gk([k for k in l39 if _nm(k).startswith('Repubblica')][0],False)['poly'])
    VL=geo(gk([k for k in l39L if _nm(k).startswith('Repubblica')][0],True)['poly'])
    top=H39.difference(H).intersection(box(0,0,3000,900)).intersection(F).buffer(-0.3).buffer(0.3)
    # eccezione voluta da Pietro: la zona sopra lo Spazio Hutt, Hutt nel 39, diventa Repubblica
    R2=unary_union([R.intersection(VC),top.buffer(0.3)]).difference(H).buffer(0); F2=F.difference(R2).buffer(0)
    _d=VL.difference(R2).buffer(-0.3).buffer(0.3)
    extra=unary_union([p for p in getattr(_d,'geoms',[_d]) if p.area>5 and p.centroid.x>1000 and p.centroid.y>900])
    R2L=unary_union([R2.intersection(VL),top.buffer(0.3),extra.buffer(0.3)]).intersection(unary_union([VL,top.buffer(0.3)])).difference(geo(gk(hk,True)['poly'])).buffer(0)
    # lo Spazio Hutt non si tocca: il giallo prende solo ciò che non è Hutt
    HL=geo(gk(hk,True)['poly']); R2L=R2L.difference(HL).buffer(0); FL=F2.difference(R2L).buffer(0)
    _ps=sorted(getattr(FL,'geoms',[FL]),key=lambda p:-p.area); _isole=[p for p in _ps[1:] if p.area<3000 and p.centroid.x>1000 and p.centroid.y>900]
    if _isole: R2L=unary_union([R2L]+[p.buffer(0.3) for p in _isole]).difference(HL).intersection(unary_union([VL,top.buffer(0.3)])).buffer(0); FL=FL.difference(R2L).buffer(0)
    # in basso, come nell'Essential Atlas: la Repubblica arriva al lato sinistro della Rotta Corelliana e confina con lo Spazio Hutt fino a Ryloth
    _rc=[x for x in CORE['routes'] if x['name']=='Rotta Corelliana'][0]
    _pts=[p for ln in _rc['lines'] for p in ln if 1040<=p[0]<=1163 and 1120<=p[1]<=1274]
    _pts=sorted(_pts,key=lambda p:p[0])
    _Q=Polygon([(1000,1080),(1040,_pts[0][1]-25)]+[tuple(p) for p in _pts]+[(1163,1273.3),(1158,1284),(1148,1290),(1132,1289),(1112,1283),(1090,1276),(1065,1272),(1035,1266),(1000,1262)]).buffer(0)
    _add=_Q.intersection(F2).difference(H).buffer(-2).buffer(2)
    R2=unary_union([R2,_add.buffer(0.3)]).difference(H).buffer(0); F2=F2.difference(R2).buffer(0)
    _addL=_Q.intersection(FL).difference(HL).buffer(-0.3).buffer(0.3)
    R2L=unary_union([R2L,_addL.buffer(0.3),_add.buffer(0.3)]).difference(HL).buffer(0); FL=FL.difference(R2L).buffer(0)
    _keep=lambda g:unary_union([p for p in getattr(g,'geoms',[g]) if p.area>20])
    R2=_keep(R2); R2L=_keep(R2L)
    for _F,_R in ((F2,'R2'),(FL,'R2L')):
        _sm=[p for p in getattr(_F,'geoms',[_F]) if p.area<20]
        if _sm:
            if _R=='R2': R2=unary_union([R2]+[p.buffer(0.3) for p in _sm]).difference(H).buffer(0); F2=F2.difference(R2).buffer(0)
            else: R2L=unary_union([R2L]+[p.buffer(0.3) for p in _sm]).difference(HL).buffer(0); FL=FL.difference(R2L).buffer(0)
    nr,nf,nh=[tagk(k,'v2c1') for k in (rk,fk,hk)]
    NEW[nr]=dict(gk(rk,False),poly=enc(R2)); NEW[nf]=dict(gk(fk,False),poly=enc(F2)); NEW[nh]=dict(gk(hk,False))
    NEW[nr+'L']=dict(gk(rk,False),poly=enc(R2L)); NEW[nf+'L']=dict(gk(fk,False),poly=enc(FL)); NEW[nh+'L']=dict(gk(hk,True))
    t=putlist(t,'ar',[{rk:nr,fk:nf,hk:nh}.get(k,k) for k in ks]); setline(m,t)
_prima_v2()
# ---- modifiche di Pietro nell'editor al Volume II (9 dicembre 2026), con tolleranza sulle sbavature ----
def _gmp(m):
    ps=[Polygon(p[0],[h for h in p[1:] if len(h)>=3]).buffer(0) for p in m if p and len(p[0])>=3]
    return unary_union(ps).buffer(0) if ps else Polygon()
def _pulisci(g,amin=20,hmin=30,e=0.45):
    g=g.buffer(0).buffer(-e,join_style=2).buffer(e,join_style=2).buffer(0)
    out=[]
    for q in getattr(g,'geoms',[g]):
        if q.geom_type!='Polygon' or q.area<amin: continue
        out.append(Polygon(q.exterior,[h for h in q.interiors if Polygon(h).area>=hmin]))
    return unary_union(out).buffer(0) if out else Polygon()
def _prio(k):
    for i,p in enumerate(('centr','hapes','neutr','mandsp','chiss','oz','hr0a','hr0c','hr2a','hr2c','hr0h','v2fro','v2rep')):
        if k.startswith(p): return i
    return 5
_ED=json.load(open('/home/claude/cronache/_sorgenti/editor2/modifiche/v2/2026-12-09-pietro.json'))['edits']
def _applica_v2():
    for sid,e in _ED.items():
        for ch in e['ch']:
            m=line(ch)
            if not m: continue
            t=m.group(0); ks=getlist(t,'ar') or []
            old={k:geo(gk(k,True)['poly']) for k in ks}
            G=dict(old)
            _rad=lambda k:re.sub(r'(_r[0-9a-f]{4})+$','',k)
            for k,v in e['a'].items():
                kk=[x for x in G if _rad(x)==_rad(k)]
                if kk and v: G[kk[0]]=_pulisci(_gmp(v))
                elif v: print('   chiave non trovata',ch,k)
            # sovrapposizioni: vince l'area più specifica
            ordk=sorted(G,key=_prio); sopra=Polygon()
            for k in ordk:
                G[k]=_pulisci(G[k].difference(sopra),amin=30); sopra=unary_union([sopra,G[k]])
            # fessure fra aree vicine: vanno all'area con cui confinano di più
            U=unary_union(list(G.values()))
            gaps=U.buffer(1.6,join_style=2).buffer(-1.6,join_style=2).difference(U)
            gaps=unary_union([gaps]+[Polygon(h) for q in getattr(U,'geoms',[U]) for h in q.interiors if Polygon(h).area<40]).difference(U)
            for q in getattr(gaps,'geoms',[gaps]):
                if q.is_empty or q.area>60: continue
                best=max(G,key=lambda k:G[k].intersection(q.buffer(0.4)).area)
                if G[best].intersection(q.buffer(0.4)).area>0: G[best]=unary_union([G[best],q.buffer(0.05)]).buffer(0)
            for k in G:
                if k.startswith('centr'):
                    G[k]=_pulisci(aderisci_orlo(G[k]))
                    for kk in G:
                        if kk!=k: G[kk]=_pulisci(G[kk].difference(G[k]),amin=30)
            # brandelli: pezzi piccoli di Repubblica, Frontiera e Hutt incastrati fra altre aree vanno al vicino
            for k in [x for x in G if x.startswith(('v2fro','v2rep','hr0h'))]:
                for q in list(getattr(G[k],'geoms',[G[k]])):
                    if q.area>=250: continue
                    rim=q.exterior.buffer(0.8)
                    sh={kk:G[kk].intersection(rim).area for kk in G if kk!=k}
                    best=max(sh,key=sh.get)
                    if sum(sh.values())>0.3*rim.area or (q.distance(_EXT)<1.5 and sum(sh.values())>0.12*rim.area):
                        G[k]=_pulisci(G[k].difference(q.buffer(0.05)),amin=30)
                        G[best]=unary_union([G[best],q.buffer(0.3)]).difference(unary_union([G[x] for x in G if x not in (k,best)])).buffer(0)
            rep={}
            for k in ks:
                if G[k].symmetric_difference(old[k]).area<1: continue
                nk=tagk(k,'ed1209'); base=geo(gk(k,False)['poly'])
                if (k+'L') in A:
                    nb=base.union(G[k].difference(old[k])).difference(old[k].difference(G[k]))
                    nb=nb.difference(unary_union([G[x] for x in G if x!=k and _prio(x)<_prio(k)]))
                    NEW[nk]=dict(gk(k,False),poly=enc(_pulisci(nb))); NEW[nk+'L']=dict(gk(k,True),poly=enc(G[k]))
                else: NEW[nk]=dict(gk(k,False),poly=enc(G[k]))
                rep[k]=nk
            if rep: setline(m,putlist(t,'ar',[rep.get(k,k) for k in ks])); print('editor V2',ch,len(rep))
_applica_v2()
# isole viola in alto del capitolo 39 (Legends) anche nel giallo del primo capitolo del Volume II
def _isole_39():
    m39=line('grande-pace'); V=geo(gk(getlist(m39.group(0),'ar',True)[0],True)['poly'])
    isole=unary_union([q for q in getattr(V,'geoms',[V]) if q.area<5000 and q.centroid.y<600])
    m=line('alta-frontiera'); t=m.group(0); ks=getlist(t,'ar'); rk=[k for k in ks if k.startswith('v2rep')][0]
    alt=unary_union([geo(gk(k,False)['poly']) for k in ks if k!=rk and not k.startswith('v2fro')])
    nk=tagk(rk,'isole39'); rep={rk:nk}
    NEW[nk]=dict(gk(rk,False),poly=enc(unary_union([geo(gk(rk,False)['poly']),isole.difference(alt)]).buffer(0)))
    for k in ks:
        if k.startswith('v2fro'):
            nf=tagk(k,'isole39'); rep[k]=nf; NEW[nf]=dict(gk(k,False),poly=enc(geo(gk(k,False)['poly']).difference(isole.buffer(0.2)).buffer(0)))
    setline(m,putlist(t,'ar',[rep.get(k,k) for k in ks])); print('isole 39',round(isole.area))
_isole_39()
# Volume II: la carta del capitolo 1 vale per tutto il volume; gli eventi (annessioni, Zona di Occlusione,
# Settore Corporativo) si disegnano sopra e le aree di base fanno loro posto (decisione di Pietro, 9 dicembre 2026)
def _base_v2():
    fam=lambda k:k.split('_')[0]
    def gl(k,lg):
        if lg: return NEW.get(k+'L') or A.get(k+'L') or NEW.get(k) or A[k]
        return NEW.get(k) or A[k]
    t1=line('alta-frontiera').group(0); B={fam(k):k for k in getlist(t1,'ar')}
    for ch in VOL2:
        if ch=='alta-frontiera': continue
        m=line(ch); t=m.group(0); ks=getlist(t,'ar') or []
        ev=[k for k in ks if fam(k) not in B]
        E={lg:unary_union([geo(gl(k,lg)['poly']) for k in ev]) if ev else Polygon() for lg in (False,True)}
        rep={}
        for k in ks:
            f=fam(k)
            if f not in B: continue
            gc=geo(gl(B[f],False)['poly']).difference(E[False]).buffer(0)
            gL=geo(gl(B[f],True)['poly']).difference(E[True]).buffer(0)
            nk=tagk(k,'base1'); rep[k]=nk
            NEW[nk]=dict(gl(k,False),poly=enc(gc))
            if gc.symmetric_difference(gL).area>1: NEW[nk+'L']=dict(gl(k,False),poly=enc(gL))
        setline(m,putlist(t,'ar',[rep.get(k,k) for k in ks]))
    print('base V2 dal capitolo 1')
# Zona di Occlusione 230 BBY = i dieci settori delle fonti (Wookieepedia), bordi arrotondati, estesa fino al bordo
# dell'Orlo Esterno (anche nelle parti senza settore); 229–228 BBY per ora come HOLOMAP (Pietro, 9 dicembre 2026)
import json as _json
_CORE=_json.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/core.json'))
_SEC={sc['id']:unary_union([Polygon((q if not isinstance(q[0][0],list) else q[0])).buffer(0) for q in sc['parts']]) for sc in _CORE['coreSectors']}
_S1=['kathol','minos-cluster','rseik','svivreni','sujimis','samix','merel','lol','tolonda','pelgrin']
_U1=unary_union([_SEC[i] for i in _S1+['skine']])   # Skine: dentro la Muraglia nella mappa di THRA (2023) 1 (Pietro)
_TUTTI=unary_union(list(_SEC.values()))
def _oz1_forma():
    z=_U1.buffer(6,join_style=1).buffer(-6,join_style=1).buffer(-3,join_style=1).buffer(3,join_style=1)
    vuoto=_OUTER.difference(_TUTTI.buffer(0.5))
    vz=vuoto.intersection(z.buffer(40))
    pz=[q for q in getattr(vz,'geoms',[vz]) if q.distance(z)<2 and q.area>3]
    z=unary_union([z]+[q.buffer(0.6) for q in pz])
    # il bordo è quello esterno della carta (Orlo Esterno più la Frontiera che lo supera)
    _t1=line('alta-frontiera').group(0); _fk=[k for k in getlist(_t1,'ar') if k.startswith('v2fro')][0]
    LIM=unary_union([_OUTER,geo(gk(_fk,True)['poly']),geo(gk(_fk,False)['poly'])]).buffer(0.3).buffer(-0.3)
    LIMP=_OUTER   # la Frontiera oltre il bordo dell'Orlo Esterno è tolta (Pietro): il limite è il bordo dell'Orlo
    z=unary_union([z,vuoto.intersection(LIMP)]).intersection(z.buffer(40)) if False else z
    z=aderisci_orlo(z,d=30,ext=LIMP.exterior,outer=LIMP)
    z=z.buffer(2,join_style=1).buffer(-2,join_style=1).intersection(LIMP).buffer(-1.8,join_style=1).buffer(1.8,join_style=1)
    return unary_union([q for q in getattr(z,'geoms',[z]) if q.area>200]).buffer(0)
# Prima espansione della Zona (capitoli 15–17), dai testi (Pietro, 9 dicembre 2026): i due settori interi Mayagil e Danjar,
# metà del Seswenna fermandosi prima di Eriadu, e i settori dei pianeti presi secondo The Eye of Darkness (ed. digitale):
# Sluis (Sluis Van), Tarabba (Utapau), Elrood (Elrood), Gaulus (Ryloth)
_SESW_META=None
def _meta_seswenna():
    import math
    Sw=_SEC['seswenna'].intersection(_OUTER); er=Point(PL['eriadu'])
    c0=Sw.centroid; c1=unary_union([_SEC['mayagil'],_SEC['danjar']]).centroid
    ang=math.atan2(c1.y-c0.y,c1.x-c0.x); ux,uy=math.cos(ang),math.sin(ang)
    pe=(er.x-c0.x)*ux+(er.y-c0.y)*uy+4; cx,cy=c0.x+ux*pe,c0.y+uy*pe; L=400
    half=Polygon([(cx-uy*L,cy+ux*L),(cx+uy*L,cy-ux*L),(cx+uy*L+ux*L,cy-ux*L+uy*L),(cx-uy*L+ux*L,cy+ux*L+uy*L)])
    return Sw.intersection(half).buffer(0)
def _meta_verso(G,verso,frac=.5):
    import math
    c0=G.centroid; c1=verso.centroid
    a=math.atan2(c1.y-c0.y,c1.x-c0.x); ux,uy=math.cos(a),math.sin(a)
    pr=[(x-c0.x)*ux+(y-c0.y)*uy for q in getattr(G,'geoms',[G]) for x,y in q.exterior.coords]
    t=max(pr)-(max(pr)-min(pr))*frac; L=500; cx,cy=c0.x+ux*t,c0.y+uy*t
    return G.intersection(Polygon([(cx-uy*L,cy+ux*L),(cx+uy*L,cy-ux*L),(cx+uy*L+ux*L,cy-ux*L+uy*L),(cx-uy*L+ux*L,cy+ux*L+uy*L)])).buffer(0)
def _oz2_forma():
    # più la metà di Kibilini verso Tolonda e Lol (The Eye of Darkness: nel 229 parte del settore è nella Zona)
    kib=_meta_verso(_SEC['kibilini'],unary_union([_SEC['tolonda'],_SEC['lol']]),.5)
    return unary_union([_SEC[i] for i in ('mayagil','danjar','sluis','tarabba','elrood','gaulus')]+[_meta_seswenna(),kib]).intersection(_OUTER).buffer(0)
# Espansioni successive (dopo la fuga di Avar), capitoli 15–16: fino all'area della mappa di The Acolyte, senza Savareen,
# Arkanis e Tatooine; Chommell tagliato all'altezza della parte alta di Alui, con Naboo (Pietro, 9 dicembre 2026)
def _oz3_forma():
    yA=_SEC['alui'].bounds[1]
    ch=_SEC['chommell'].intersection(box(0,yA,5000,5000))
    return unary_union([_SEC[i] for i in ('parmel','tamarin','khuiumin','toblain','sanbra','alui')]+[ch]).buffer(1.3,join_style=2).buffer(-1.3,join_style=2)   # chiuso il corridoio della rotta fra Sanbra e Alui
_OZ3_CAP=('alta-dentro-zona','alta-piaga','alta-fine-nihil')
def _oz_holomap():
    _oz=json.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/eras.json'))['eras']['hr']['oz']['blocks']
    def mk(polys):
        return unary_union([(Polygon(p) if isinstance(p[0][0],(int,float)) else Polygon(p[0],p[1:])).buffer(0) for p in polys]).buffer(0)
    B1=_oz1_forma(); B2=_oz2_forma().difference(B1.buffer(0.3)).buffer(0)
    B3=_oz3_forma().difference(unary_union([B1,B2]).buffer(0.3)).buffer(0)
    for ch in VOL2:
        m=line(ch); t=m.group(0); ks=getlist(t,'ar') or []; rep={}
        for k in ks:
            f=k.split('_')[0]
            if f in ('oz1','oz2'):
                nk=tagk(k,'ozsett'); NEW[nk]=dict(gk(k,False),note='settori delle fonti',poly=enc(B1 if f=='oz1' else B2)); rep[k]=nk
        nks=[rep.get(k,k) for k in ks]
        if ch in _OZ3_CAP and any(k.startswith('oz2') for k in ks):
            k2=[k for k in ks if k.startswith('oz2')][0]; nk3='oz3_succ'
            NEW[nk3]=dict(gk(k2,False),name='Zona di Occlusione, espansioni successive (228 BBY)',note='settori delle fonti',col='#c2306a',poly=enc(B3))
            nks.insert(nks.index(rep.get(k2,k2))+1,nk3); rep[k2]=rep.get(k2,k2)
        if rep: setline(m,putlist(t,'ar',nks))
_oz_holomap()
# Volume II, carta di base (capitolo 1): dove la Repubblica tocca la Zona, il suo bordo segue i confini dei settori
def _rep_sui_settori():
    S=unary_union([_SEC[i] for i in ('minos-cluster','rseik','tolonda','pelgrin')])
    m=line('alta-frontiera'); t=m.group(0); ks=getlist(t,'ar')
    rk=[k for k in ks if k.startswith('v2rep')][0]; fk=[k for k in ks if k.startswith('v2fro')][0]; hk=[k for k in ks if k.startswith('hr0h')][0]
    nr=tagk(rk,'settori'); nf=tagk(fk,'settori'); nh=tagk(hk,'settori')
    # Spazio Hutt sui settori (Pietro): Gaulus e Arkanis agli Hutt; Dalchon diviso dalla Rotta Corelliana,
    # la parte verso la Repubblica alla Repubblica, la rotta e il resto agli Hutt
    from shapely.geometry import LineString
    _cr=[r for r in _CORE['routes'] if r['name']=='Rotta Corelliana'][0]
    _CR=unary_union([LineString(l) for l in _cr['lines'] if len(l)>1])
    D=_SEC['dalchon']; band=_CR.buffer(0.8).intersection(D)
    pezzi=D.difference(band); pezzi=list(getattr(pezzi,'geoms',[pezzi]))
    R1=geo(gk(rk,True)['poly'])
    dalR=unary_union([q for q in pezzi if q.intersection(R1).area>q.intersection(geo(gk(hk,True)['poly'])).area])
    HUT=unary_union([_SEC['gaulus'],_SEC['arkanis'],_SEC['bitrose'],D.difference(dalR)])   # anche Bitrose; Arboo resta fuori
    for lg,suf in ((False,''),(True,'L')):
        H=geo(gk(hk,lg)['poly'])
        NEW[nh+suf]=dict(gk(hk,False),poly=enc(_pulisci(unary_union([H,HUT]).difference(dalR).intersection(_OUTER).buffer(0),amin=30)))   # niente oltre l'Orlo Esterno
    for lg,suf in ((False,''),(True,'L')):
        R=geo(gk(rk,lg)['poly']); F=geo(gk(fk,lg)['poly'])
        R=unary_union([R,dalR]).difference(HUT).buffer(0); F=F.difference(HUT).difference(dalR).buffer(0)
        R0=R.difference(S)
        chiuso=unary_union([R0,S]).buffer(5,join_style=1).buffer(-5,join_style=1)
        add=chiuso.difference(S).difference(R0).intersection(R.buffer(8))
        R2=unary_union([R0]+[q for q in getattr(add,'geoms',[add]) if q.distance(S)<0.5 and q.distance(R0)<0.5]).buffer(0)
        R2=_pulisci(R2.buffer(-0.8).buffer(0.8),amin=30)
        F2=unary_union([F,R.difference(R2)]).difference(R2.buffer(0.2)).intersection(_OUTER).buffer(0)   # niente Frontiera oltre l'Orlo Esterno
        NEW[nr+suf]=dict(gk(rk,False),poly=enc(R2.intersection(_OUTER).buffer(0))); NEW[nf+suf]=dict(gk(fk,False),poly=enc(F2))
    setline(m,putlist(t,'ar',[nr if k==rk else nf if k==fk else nh if k==hk else k for k in ks]))
_rep_sui_settori()
_base_v2()
# L28 e L29: chiusa la fessura in basso a sinistra fra il braccio e il corpo della Repubblica, come nel L30
def _fessura_l28():
    m30=line('impero-eterno'); t30=m30.group(0)
    u30=unary_union([geo(gk(k,True)['poly']) for k in (getlist(t30,'ar',True) or getlist(t30,'ar'))])
    for ch in ('pace-fredda','guerra-galattica'):
        m=line(ch); t=m.group(0); lgm=getlist(t,'ar',True) is not None
        ks=getlist(t,'ar',lgm); rk=[k for k in ks if gk(k,True)['name'].startswith('Repubblica')][0]
        U=unary_union([geo(gk(k,True)['poly']) for k in ks])
        d=u30.difference(U).buffer(-0.5).buffer(0.5)
        pz=[q for q in getattr(d,'geoms',[d]) if q.area>30 and 760<q.centroid.x<850 and 1130<q.centroid.y<1230]
        if not pz: continue
        altre=unary_union([geo(gk(k,True)['poly']) for k in ks if k!=rk])
        g=unary_union([geo(gk(rk,True)['poly'])]+[q.buffer(0.6) for q in pz]).difference(altre).buffer(0)
        nk=tagk(rk,'fessura'); NEW[nk]=dict(gk(rk,True),poly=enc(g))
        setline(m,putlist(t,'ar',[nk if k==rk else k for k in ks],lgm)); print('fessura',ch,round(sum(q.area for q in pz)))
_fessura_l28()
# Volume II: «Repubblica e Frontiera», la fascia dove la Repubblica arrivò fra il L26 e il L32 (Essential Atlas),
# a righe gialle e azzurre dentro la Repubblica (decisione di Pietro, 9 dicembre 2026)
from valle import livelli
_VALLE={}
def _intersezione_v2():
    def rep(ch):
        t=line(ch).group(0); ks=getlist(t,'ar',True) or getlist(t,'ar')
        return geo(gk([k for k in ks if gk(k,True)['name'].startswith('Repubblica')][0],True)['poly'])
    Z=rep('frontiera').difference(rep('hydian')).buffer(-1).buffer(1)
    Z=unary_union([Polygon(q.exterior,[h for h in q.interiors if Polygon(h).area>400]) for q in getattr(Z,'geoms',[Z]) if q.area>1000])
    # annessi alla Repubblica (dal Grande Disastro in poi): entrano nel territorio della Repubblica, nella zona mista;
    # i territori colonizzati tornano Frontiera (decisione di Pietro, 9 dicembre 2026)
    fam=lambda k:k.split('_')[0]
    # annessi = settori interi: Parmel, Danjar (HOLOMAP: il settore faceva parte della Repubblica) e Corva (Jaresh; tutto il settore per scelta di Pietro)
    _A=unary_union([_SEC['parmel'],_SEC['danjar'],_SEC['corva']]).intersection(_OUTER).buffer(0)
    ANN={False:_A,True:_A}
    i9=VOL2.index('alta-disastro')
    for ch in VOL2:
        m=line(ch); t=m.group(0); ks=getlist(t,'ar')
        rk=[k for k in ks if k.startswith('v2rep')][0]; fk=[k for k in ks if k.startswith('v2fro')][0]
        nr=tagk(rk,'interz'); ni='v2int_'+ch; G={}
        dopo=VOL2.index(ch)>=i9
        if dopo:
            ann=[k for k in ks if fam(k) in ('hr0a','hr2a')]; col=[k for k in ks if fam(k) in ('hr0c','hr2c')]
            ks=[k for k in ks if k not in ann and k not in col]
            nf=tagk(fk,'annessi')
            for lg,suf in ((False,''),(True,'L')):
                oz=unary_union([geo(gk(k,lg)['poly']) for k in ks if fam(k) in ('oz1','oz2','oz3')])
                altri=unary_union([geo(gk(k,lg)['poly']) for k in ks if fam(k) not in ('v2rep','v2fro')])
                AX=ANN[lg].difference(altri).buffer(0)
                Rr=unary_union([geo(gk(rk,lg)['poly']),AX]).buffer(3).buffer(-3)
                Fg=unary_union([geo(gk(fk,lg)['poly'])]+[geo(gk(k,lg)['poly']) for k in col]).difference(Rr.buffer(0.2)).difference(altri).buffer(0)
                if lg and Fg.symmetric_difference(geo(NEW[nf]['poly'])).area<1: continue
                NEW[nf+suf]=dict(gk(fk,False),poly=enc(Fg))
            ks=[nf if k==fk else k for k in ks]; fk_new=nf
        for lg in (False,True):
            R=geo(gk(rk,lg)['poly'])
            if dopo:
                altri=unary_union([geo(gk(k,lg)['poly']) for k in ks if fam(k) not in ('v2rep','v2fro')])
                R=unary_union([R,ANN[lg].difference(altri)]).buffer(3).buffer(-3).difference(altri).buffer(0)
            I=_pulisci(unary_union([R.intersection(Z),R.intersection(box(600,430,900,700))]+([ANN[lg].intersection(R)] if dopo else [])).buffer(1.5).buffer(-1.5).intersection(R),amin=40)   # con la fascia gialla in alto a sinistra (Pietro)
            # la zona arriva fino al bordo della Repubblica verso la Frontiera: si aggiunge la fascia fra la zona e il bordo
            C=R.difference(I).buffer(0)
            # la zona come una valle: l'azzurro entra dal lato della Frontiera e si spegne salendo verso il giallo pieno
            _key=(round(R.area,1),round(I.area,1))
            if _key not in _VALLE: _VALLE[_key]=livelli(I,C,R)
            ya,az=_VALLE[_key]
            G[lg]=dict(core=C,zona=I,ya=ya,az=az,R=R)
        for lg,suf in ((False,''),(True,'L')):
            g=G[lg]
            if lg and all(G[True][x].symmetric_difference(G[False][x]).area<1 for x in ('R','zona')): continue
            NEW[nr+suf]=dict(gk(rk,False),poly=enc(g['core']),ns=1,nf=1)
            NEW[ni+suf]={'name':'Repubblica e Frontiera','col':gk(fk,False)['col'],'col0':gk(rk,False)['col'],'poly':enc(g['R']),'zona':enc(g['zona']),'ly':[enc(x) for x in g['ya']],'la':[enc(x) for x in g['az']]}
        nks=[]
        for k in ks:
            nks.append(nr if k==rk else k)
            if k==rk: nks.append(ni)
        setline(m,putlist(t,'ar',nks))
    print('Repubblica e Frontiera',round(Z.area))
# Volume II, zona sud-est (Zona di Occlusione, Spazio Hutt, Frontiera): ogni settore va per intero all'area che ne
# copre la parte maggiore, così tutti i confini sono confini di settore (Pietro, 9 dicembre 2026)
_WSE=box(800,1020,1360,1500)
_SEC_SE=[n for n,g in _SEC.items() if _WSE.contains(g.representative_point()) and n not in ('seswenna','kibilini','chommell')]   # divisi dalle espansioni   # il Seswenna è diviso dall'espansione
def _settori_v2():
    FAM=('v2rep','v2fro','hr0h','oz1','oz2','oz3')
    for ch in VOL2:
        m=line(ch); t=m.group(0); ks=getlist(t,'ar'); rep={}
        fk=[k for k in ks if k.split('_')[0] in FAM]
        fk=sorted(fk,key=lambda k:0 if k.startswith('oz3') else 1)   # le espansioni successive per prime
        res={}
        for lg in (False,True):
            G={k:geo(gk(k,lg)['poly']) for k in fk}
            altri=unary_union([geo(gk(k,lg)['poly']) for k in ks if k not in fk])
            _o3=[k for k in fk if k.startswith('oz3')]
            if _o3: altri=altri.difference(G[_o3[0]]).buffer(0)   # le espansioni successive prevalgono sugli annessi (Parmel)
            out={k:[] for k in fk}; usati=[]
            for n in _SEC_SE:
                g=_SEC[n].intersection(_OUTER).difference(altri)
                if g.area<1: continue
                best=max(fk,key=lambda k:G[k].intersection(g).area)
                if G[best].intersection(g).area<0.15*g.area: continue
                out[best].append(g); usati.append(g)
            U=unary_union(usati).buffer(0.8,join_style=2)
            r={}; preso=Polygon()
            for k in fk:
                gg=unary_union([G[k].difference(U)]+[x.buffer(0.8,join_style=2) for x in out[k]]).intersection(_OUTER).difference(altri).difference(preso)
                gg=_pulisci(gg,amin=40); r[k]=gg; preso=unary_union([preso,gg])
            res[lg]=r
        for k in fk:
            nk=tagk(k,'settse'); rep[k]=nk
            NEW[nk]=dict(gk(k,False),poly=enc(res[False][k]))
            if res[True][k].symmetric_difference(res[False][k]).area>1: NEW[nk+'L']=dict(gk(k,False),poly=enc(res[True][k]))
        setline(m,putlist(t,'ar',[rep.get(k,k) for k in ks]))
_settori_v2()
_intersezione_v2()

# Volume III, capitoli 1–10 (prima della guerra): lo Spazio Hutt è quello della fine del Volume II; quel che era Hutt
# solo nel Volume III torna alla Repubblica, dentro l'Orlo Esterno (Pietro, 9 dicembre 2026)
def _hutt_v3():
    def gl(k,lg):
        if lg: return NEW.get(k+'L') or A.get(k+'L') or NEW.get(k) or A[k]
        return NEW.get(k) or A[k]
    tv=line('alta-fine-eta').group(0); hv=[k for k in getlist(tv,'ar') if gl(k,False)['name']=='Spazio Hutt'][0]
    PRE=['caduta-ragazzi-tempio','caduta-jedi-perduto','caduta-senatore','caduta-maestro-apprendista','caduta-guardiani',
         'caduta-forza-vivente','caduta-blocco-naboo','caduta-battaglia-naboo','caduta-tyranus','caduta-separatisti']
    for ch in PRE:
        m=line(ch); t=m.group(0); ks=getlist(t,'ar')
        hk=[k for k in ks if gl(k,False)['name']=='Spazio Hutt'][0]; rk=[k for k in ks if gl(k,False)['name']=='Repubblica Galattica'][0]
        nh=tagk(hk,'huttv2'); nr=tagk(rk,'huttv2')
        for lg,suf in ((False,''),(True,'L')):
            H2=geo(gl(hv,lg)['poly']); H3=geo(gl(hk,lg)['poly']); R=geo(gl(rk,lg)['poly'])
            altri=unary_union([geo(gl(k,lg)['poly']) for k in ks if k not in (hk,rk)])
            Rn=unary_union([R,H3.difference(H2).intersection(_OUTER)]).difference(H2).difference(altri)
            Rn=_pulisci(Rn.buffer(0),amin=30); Hn=H2.difference(altri).buffer(0)
            if lg and Hn.symmetric_difference(geo(NEW[nh]['poly'])).area<1 and Rn.symmetric_difference(geo(NEW[nr]['poly'])).area<1: continue
            NEW[nh+suf]=dict(gl(hk,False),poly=enc(Hn)); NEW[nr+suf]=dict(gl(rk,False),poly=enc(Rn))
        setline(m,putlist(t,'ar',[nh if k==hk else nr if k==rk else k for k in ks]))
    print('Hutt V3 dal Volume II',len(PRE))
_hutt_v3()
# righe alternate per le aree con due colori (pat)
_old='const A=AREAS[LG()&&AREAS[k+\'L\']?k+\'L\':k];return `<path d="${(Array.isArray(A.poly[0][0])?A.poly:[A.poly]).map(q=>\'M\'+ps(q)+\'Z\').join(\' \')}" fill-rule="evenodd" fill="${A.col}"'
_new='const A=AREAS[LG()&&AREAS[k+\'L\']?k+\'L\':k];const pid=\'pt-\'+svg.dataset.map+\'-\'+k;return (A.pat?`<defs><pattern id="${pid}" patternUnits="userSpaceOnUse" width="9" height="9" patternTransform="rotate(45)"><rect width="4.5" height="9" fill="${A.col}"/><rect x="4.5" width="4.5" height="9" fill="${A.pat}"/></pattern></defs>`:\'\')+`<path d="${(Array.isArray(A.poly[0][0])?A.poly:[A.poly]).map(q=>\'M\'+ps(q)+\'Z\').join(\' \')}" fill-rule="evenodd" fill="${A.pat?\'url(#\'+pid+\')\':A.col}"'
assert _old in s, 'drawMap'
s=s.replace(_old,_new,1)
_o1='return (A.pat?`<defs>'
_n1='const dd=(Array.isArray(A.poly[0][0])?A.poly:[A.poly]).map(q=>\'M\'+ps(q)+\'Z\').join(\' \');const DD=P=>(Array.isArray(P[0][0])?P:[P]).map(q=>\'M\'+ps(q)+\'Z\').join(\' \');if(A.zona){const a=(1-Math.pow(.8,1/A.la.length)).toFixed(4),aa=(1-Math.pow(.62,1/A.la.length)).toFixed(4);const L=(arr,c,o)=>arr.filter(p=>p.length).map(p=>`<path d="${DD(p)}" fill-rule="evenodd" fill="${c}" fill-opacity="${o}"/>`).join(\'\');return `<defs><clipPath id="${pid}c"><path d="${dd}" clip-rule="evenodd"/></clipPath><filter id="${pid}f" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="9"/></filter></defs><g clip-path="url(#${pid}c)"><g filter="url(#${pid}f)">${L(A.ly,A.col0,a)}${L(A.la,A.col,aa)}</g></g><path d="${dd}" fill-rule="evenodd" fill="none" stroke="${A.col0}" stroke-opacity=".95" stroke-width="1.5" stroke-linejoin="round"/>`}return (A.pat?`<defs>'
assert _o1 in s
s=s.replace(_o1,_n1,1)
_o4='fill-opacity="${/^rep\\d/.test(k)?.06:.2}"'
assert _o4 in s
s=s.replace(_o4,'fill-opacity="${A.nf?0:/^rep\\d/.test(k)?.06:.2}"',1)
_o3='stroke-opacity="${/^rep\\d/.test(k)?.7:.95}"'
assert _o3 in s
s=s.replace(_o3,'stroke-opacity="${A.ns?0:/^rep\\d/.test(k)?.7:.95}"',1)
_old2='`<li><i style="background:${AREAS[k].col};opacity:.6;border:1px solid ${AREAS[k].col}"></i>'
_new2='`<li><i style="background:${AREAS[k].pat?`repeating-linear-gradient(45deg,${AREAS[k].col} 0 3px,${AREAS[k].pat} 3px 6px)`:AREAS[k].zona?`linear-gradient(90deg,${AREAS[k].col0},${AREAS[k].col})`:AREAS[k].col};opacity:.6;border:1px solid ${AREAS[k].col}"></i>'
assert _old2 in s, 'legenda'
s=s.replace(_old2,_new2,1)
# 5. legenda: solo il nome dell'area, senza date e precisazioni
LGN="const LGN=n=>String(n).split(',')[0].replace(/\\s+(dopo|prima|nella|nel|durante|alla vigilia)\\s.*$/,'').trim();\nconst LGX=(ar,k)=>{const n=LGN(AREAS[k].name);return ar.some(x=>AREAS[x]&&x!==k&&AREAS[x].col!==AREAS[k].col&&LGN(AREAS[x].name)===n)?AREAS[k].name:n};\n"
if 'const LGN=' not in s:
    s=s.replace("const drawMap=svg=>{",LGN+"const drawMap=svg=>{",1)
    s=s.replace("${esc(AREAS[k].name)}</li>`))]","${esc(LGX(M.ar||[],k))}</li>`))]",1)
# aree di passaggio non più usate da nessuna carta: fuori dal file
_usate=set(re.findall(r"'([^'\n]+)'",s[s.find('const MAPS='):]))
for _k in list(NEW):
    _b=_k[:-1] if _k.endswith('L') and _k[:-1] in NEW else _k
    if _b not in _usate: del NEW[_k]
blob='Object.assign(AREAS,'+json.dumps(NEW,separators=(',',':'),ensure_ascii=False)+');'
j=s.find('Object.assign(AREAS,'); s=s[:j]+blob+s[j:]
open(P,'w').write(s); print('ritocchi',len(NEW),'aree')
exec(open('/home/claude/build/evo_post_full.py').read())
