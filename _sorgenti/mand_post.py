# dopo centr_post: (1) L37 = le stesse aree del L32 con il settore Tapani nella Repubblica;
# (2) Spazio mandaloriano indipendente (settore di Mandalore di HOLOMAP) da L14 a L39, tranne L22 (conquiste) e L34-L36 (conteso nell'Atlas)
import re,json,hashlib
from shapely.geometry import Polygon,MultiPolygon
from shapely.ops import unary_union
P='/home/claude/cronache/index.html'; s=open(P).read()
i=s.find('const AREAS=')+12; A,_=json.JSONDecoder().raw_decode(s[i:])
for m in re.finditer(r'Object\.assign\(AREAS,',s):
    o,_=json.JSONDecoder().raw_decode(s[m.end():]); A.update(o)
def geo(p):
    if isinstance(p[0][0],list):
        g=Polygon(p[0]).buffer(0)
        for r in p[1:]: g=g.symmetric_difference(Polygon(r).buffer(0))
        return g
    return Polygon(p).buffer(0)
def enc(g):
    rings=[]
    for q in (g.geoms if hasattr(g,'geoms') else [g]):
        if q.is_empty or q.area<4: continue
        rings.append([[round(x,1),round(y,1)] for x,y in q.exterior.coords])
        for h in q.interiors:
            if Polygon(h).area>4: rings.append([[round(x,1),round(y,1)] for x,y in h.coords])
    return rings
NEW={}
def mapline(ch):
    return re.search(r"\n '%s':\{c:[^\n]*"%re.escape(ch),s)
def setlists(ch,fn):
    global s
    m=mapline(ch)
    if not m: return
    t=m.group(0)
    t2=re.sub(r"ar:\[([^\]]*)\]",lambda a:"ar:["+",".join("'%s'"%k for k in fn(re.findall(r"'([^']+)'",a.group(1))))+"]",t)
    s=s[:m.start()]+t2+s[m.end():]
# (1) L37
m=mapline('frontiera'); fl=[re.findall(r"'([^']+)'",a) for a in re.findall(r"ar:\[([^\]]*)\]",m.group(0))]
tap=geo(A['tapemp']['poly'])
lst37=[]
for j,l in enumerate(fl):
    rk=[k for k in l if k.startswith('lgr3f')][0]
    nk='lgr37'+('c' if j==0 else 'l')
    NEW[nk]=dict(A[rk],name='Repubblica Galattica, dopo Ruusan',poly=enc(unary_union([geo(A[rk]['poly']),tap.buffer(1.5)]).buffer(2,join_style=1).buffer(-2,join_style=1)))
    lst37.append([nk if k==rk else k for k in l if k!='tapemp'])
m=mapline('ultimo-sith'); t=m.group(0); arr=list(re.finditer(r"ar:\[[^\]]*\]",t))
for j,a in reversed(list(enumerate(arr))):
    t=t[:a.start()]+"ar:["+",".join("'%s'"%k for k in lst37[min(j,len(lst37)-1)])+"]"+t[a.end():]
s=s[:m.start()]+t+s[m.end():]
# (2) Spazio mandaloriano
core=json.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/core.json'))
sc=[x for x in core['coreSectors'] if x['id']=='mandalore'][0]; ps=[]
for part in sc['parts']:
    for ring in (part if isinstance(part[0][0],list) else [part]):
        if len(ring)>=3: ps.append(Polygon(ring).buffer(0))
MAND=unary_union(ps).buffer(1.5,join_style=1).buffer(-1.5,join_style=1)
NEW['mandsp']={'name':'Spazio mandaloriano','note':"indipendente: il settore di Mandalore (HOLOMAP); i Mandaloriani non entrano nella Repubblica né vengono conquistati, al più sono alleati dei Sith",'col':'#c9b458','poly':enc(MAND)}
ALL=dict(A); ALL.update(NEW)
CH=['mandalore-grande','crociate-mandaloriane','ascendenza','centanni-oscurita','tempio-coruscant','qel-droma','guerre-jedi-sith','restaurazione','guerra-civile-jedi','purga-jedi','naboo','hydian','grande-guerra','pace-fredda','guerra-galattica','impero-eterno','terza-guerra','frontiera','nuove-guerre-sith','ultimo-sith','rinascita','grande-pace']
def clip(lst):
    out=[]
    for k in lst:
        if k in ALL and ALL[k].get('poly'):
            try: g=geo(ALL[k]['poly'])
            except Exception: out.append(k); continue
            if g.intersects(MAND) and g.intersection(MAND).area>1:
                nk=k+'_m'
                if nk not in NEW: NEW[nk]=dict(ALL[k],poly=enc(g.difference(MAND.buffer(0.2))))
                out.append(nk); continue
        out.append(k)
    return out+['mandsp']
for ch in CH: setlists(ch,clip)
# L38-L39: la stessa carta del L37 (Pietro)
m37=mapline('ultimo-sith'); l37=[a for a in re.findall(r"ar:\[[^\]]*\]",m37.group(0))]
for ch in ['rinascita','grande-pace']:
    m=mapline(ch); t=m.group(0); arr=list(re.finditer(r"ar:\[[^\]]*\]",t))
    for j,a in reversed(list(enumerate(arr))): t=t[:a.start()]+l37[min(j,len(l37)-1)]+t[a.end():]
    s=s[:m.start()]+t+s[m.end():]
# inizio del volume II (Pietro): la Repubblica del L39 senza la punta dei Mondi Sith e con l'ovest del Nucleo di HOLOMAP;
# in azzurro la Frontiera: l'ultima fascia di «Galactic Explorations» (fino al 25 BBY) più la Frontiera canon di HOLOMAP
from shapely.geometry import box
def _G(p):
    d=0;x=p
    while isinstance(x,list): x=x[0];d+=1
    return unary_union([Polygon(q).buffer(0) for q in ([p] if d==2 else p)])
_rt=json.load(open('/home/claude/build/atlas/retrace.json'))
_band=_G(_rt['rep8']['poly']).difference(_G(_rt['rep7']['poly']))
_hy=geo(ALL['hr0y']['poly']); _hf=geo(ALL['hr0f']['poly']); _hh=geo(ALL['hr0h']['poly']); _ch=geo(ALL['chiss']['poly'])
_r39=geo(NEW['lgr37c']['poly'])
_r39=unary_union([_r39,geo(ALL['hutt3']['poly']).difference(geo(ALL['hr0h']['poly']))]).buffer(1,join_style=1).buffer(-1,join_style=1)  # ciò che non è più Spazio Hutt torna Repubblica
_S0={x['id']:(x['x'],x['y']) for x in core['systems']}
from shapely.geometry import Point as _Pt
# i Mondi Sith (Moraband, Ziost, Dromund Kaas) passano alla Frontiera: le celle dei sistemi vicini, così il confine passa fra un sistema e l'altro
from shapely.geometry import MultiPoint as _MP
from shapely.ops import voronoi_diagram as _vd
_sw=[_Pt(_S0[w]) for w in ['moraband','ziost','dromund-kaas'] if w in _S0]
_pp=[(x['x'],x['y']) for x in core['systems'] if 950<x['x']<1400 and 350<x['y']<800]
_V=_vd(_MP(_pp),envelope=box(900,300,1450,850))
_cells=[c for c in _V.geoms if any(c.distance(w)<70 for w in _sw) and min(Polygon(c).centroid.distance(w) for w in _sw)<80]
_tip=unary_union(_cells).buffer(4,join_style=1).buffer(-4,join_style=1).intersection(_r39)
_rv2=_r39.difference(_tip).buffer(3,join_style=1).buffer(-3,join_style=1)  # senza l'ovest del Nucleo di HOLOMAP (Pietro)
_rv2=_rv2.difference(_hh).difference(_ch)
_rv2=_rv2.buffer(-9,join_style=1).buffer(9,join_style=1).intersection(_r39)  # niente strisce sottili
_rv2=max((_rv2.geoms if hasattr(_rv2,'geoms') else [_rv2]),key=lambda q:q.area)  # un solo corpo; i ritagli vanno alla Frontiera
_fv2=unary_union([_band,_hf,_tip,_r39.difference(_rv2)]).buffer(2,join_style=1).buffer(-2,join_style=1).difference(_rv2).difference(_hh).difference(_ch)
_fv2=unary_union([q for q in (_fv2.geoms if hasattr(_fv2,'geoms') else [_fv2]) if q.area>150])
_U=unary_union([_rv2,_hh,_fv2]); _gap=_U.buffer(20,join_style=1).buffer(-20,join_style=1).difference(_U).difference(_ch)
_fv2=unary_union([_fv2,_gap]).buffer(0.3).buffer(-0.3).difference(_rv2).difference(_hh)  # niente vuoti fra Repubblica, Hutt e Frontiera
NEW['v2rep']=dict(ALL['hr0y'],poly=enc(_rv2),note="la Repubblica del volume precedente, senza i Mondi Sith")
NEW['v2fro']=dict(ALL['hr0f'],poly=enc(_fv2),col='#7fd6e0',note="l'ultima fascia della carta «Galactic Explorations» (The Essential Atlas, fino al 25 BBY) più la Frontiera di HOLOMAP")
m=mapline('alta-frontiera'); t=m.group(0)
t2=re.sub(r"ar:\[[^\]]*\]","ar:['v2rep','hr0h','v2fro','chiss']",t)
s=s[:m.start()]+t2+s[m.end():]
# tutto il volume II (Pietro): Repubblica, Spazio Hutt e Frontiera del primo capitolo; restano le aggiunte (annessi, colonizzati)
# e le Zone di Occlusione tali e quali a HOLOMAP, che ritagliano Repubblica, Hutt e Frontiera
V2=['alta-frontiera','alta-guerra-eterna','alta-sentiero','crisi-di-jedha','alta-esploratori','alta-notte-dolore','alta-predoni','alta-grandi-lavori','alta-disastro','alta-starlight-drengir','alta-fiera','alta-frontiera-guerra','alta-caduta-starlight','alta-galassia-mia','alta-dentro-zona','alta-piaga','alta-fine-nihil','alta-dopo-tempesta','alta-brendok','alta-omicidi','alta-fine-eta']
_base={'rep':geo(NEW['v2rep']['poly']),'hutt':_hh,'fro':geo(NEW['v2fro']['poly'])}
_bk={'rep':'v2rep','hutt':'hr0h','fro':'v2fro'}
for ch in V2:
    m=mapline(ch)
    if not m: continue
    t=m.group(0)
    def _f(a):
        ks=re.findall(r"'([^']+)'",a.group(1))
        extra=[k for k in ks if ALL.get(k,{}).get('name','') in ('Annessi alla Repubblica','Territori colonizzati') or ALL.get(k,{}).get('name','').startswith('Zona di Occlusione')]
        cut=unary_union([geo(ALL[k]['poly']) for k in extra]) if extra else None
        sig=hashlib.md5(','.join(sorted(extra)).encode()).hexdigest()[:5]
        lst=[]
        for role in ['rep','hutt']:
            if cut is None: lst.append(_bk[role]); continue
            nk=_bk[role]+'_v'+sig
            if nk not in NEW: NEW[nk]=dict((NEW.get(_bk[role]) or ALL[_bk[role]]),poly=enc(_base[role].difference(cut.buffer(0.2))))
            lst.append(nk)
        lst+= [k for k in extra if not ALL[k]['name'].startswith('Zona')]
        if cut is None: lst.append('v2fro')
        else:
            nk='v2fro_v'+sig
            if nk not in NEW: NEW[nk]=dict(NEW['v2fro'],poly=enc(_base['fro'].difference(cut.buffer(0.2))))
            lst.append(nk)
        lst+= [k for k in extra if ALL[k]['name'].startswith('Zona')]+['chiss']
        return "ar:["+",".join("'%s'"%k for k in lst)+"]"
    t2=re.sub(r"ar:\[([^\]]*)\]",_f,t)
    s=s[:m.start()]+t2+s[m.end():]
blob='Object.assign(AREAS,'+json.dumps(NEW,separators=(',',':'),ensure_ascii=False)+');'
j=s.find('Object.assign(AREAS,')
s=s[:j]+blob+s[j:]
open(P,'w').write(s)
print('mand_post',len(NEW))
