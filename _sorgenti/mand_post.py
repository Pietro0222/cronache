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
blob='Object.assign(AREAS,'+json.dumps(NEW,separators=(',',':'),ensure_ascii=False)+');'
j=s.find('Object.assign(AREAS,')
s=s[:j]+blob+s[j:]
open(P,'w').write(s)
print('mand_post',len(NEW))
