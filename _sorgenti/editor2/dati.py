# Dati per l'editor delle carte a step: per ogni carta diversa (nell'ordine di lettura, col Legends acceso) le aree come multipoligoni
import re,json
from shapely.geometry import Polygon,MultiPolygon,mapping
from shapely.ops import unary_union
s=open('/home/claude/cronache/index.html').read()
i=s.find('const AREAS=')+12; A,_=json.JSONDecoder().raw_decode(s[i:])
for m in re.finditer(r'Object\.assign\(AREAS,',s):
    o,_=json.JSONDecoder().raw_decode(s[m.end():]); A.update(o)
def geo(p):
    if isinstance(p[0][0],list):
        g=Polygon(p[0]).buffer(0)
        for r in p[1:]: g=g.symmetric_difference(Polygon(r).buffer(0))
        return g
    return Polygon(p).buffer(0)
def mp(g):
    g=g.simplify(0.25)
    ps=g.geoms if hasattr(g,'geoms') else [g]
    out=[]
    for q in ps:
        if q.is_empty or q.area<3: continue
        out.append([[[round(x,1),round(y,1)] for x,y in q.exterior.coords]]+[[[round(x,1),round(y,1)] for x,y in h.coords] for h in q.interiors if Polygon(h).area>3])
    return out
_html=re.findall(r'<section class="view" id="v-([a-z0-9-]+)"',s)
ORD=['origini','notron','primi-viaggiatori','architetti','impero-infinito','via-stelle','primi-voli','xim','primo-tempio','mondo-cristalli','mondi-fondatori','scisma-tion','iperspazio','mondi-forza','ordu-aspectu','schiavisti','grande-manifesto','alsakan','cataclismi-hutt','pius-dea','tapani','mandalore-grande','crociate-mandaloriane','ascendenza','centanni-oscurita','tempio-coruscant','qel-droma','guerre-jedi-sith','restaurazione','guerre-mandaloriane','guerra-civile-jedi','purga-jedi','naboo','hydian','grande-guerra','pace-fredda','guerra-galattica','impero-eterno','terza-guerra','frontiera','nuove-guerre-sith','spada-oscura','sacco-tempio','caduta-coruscant','ultimo-sith','rinascita','grande-pace','alta-frontiera','alta-guerra-eterna','alta-sentiero','crisi-di-jedha','alta-esploratori','alta-notte-dolore','alta-predoni','alta-grandi-lavori','alta-disastro','alta-starlight-drengir','alta-fiera','alta-frontiera-guerra','alta-caduta-starlight','alta-galassia-mia','alta-dentro-zona','alta-piaga','alta-fine-nihil','alta-dopo-tempesta','alta-brendok','alta-omicidi','alta-fine-eta']
_i0=_html.index('alta-fine-eta')+1 if 'alta-fine-eta' in _html else len(_html)
order=[c for c in ORD if c in _html]+[c for c in _html[_i0:] if c not in ORD]+[c for c in _html[:_i0] if c not in ORD]
steps=[];last=None;need=set()
for ch in order:
    m=re.search(r"\n '?%s'?:\{c:[^\n]*"%re.escape(ch),s)
    if not m: continue
    ars=[re.findall(r"'([^']+)'",a) for a in re.findall(r"ar:\[([^\]]*)\]",m.group(0))]
    if not ars or not ars[-1]: continue
    ks=[k for k in ars[-1] if k in A and A[k].get('poly')]
    if not ks: continue
    i0=s.find('id="v-%s"'%ch); hm=re.search(r'<h1>(.*?)</h1>',s[i0:i0+3000]); tit=re.sub('<[^>]+>','',hm.group(1)) if hm else ch
    km=re.search(r'<div class="k">(.*?)</div>',s[i0:i0+3000]); lab=re.sub('<[^>]+>','',km.group(1)) if km else ''
    if last and last['keys']==ks: last['ch'].append([ch,tit,lab]); continue
    last={'keys':ks,'ch':[[ch,tit,lab]]}; steps.append(last); need|=set(ks)
AR={}
for k in need:
    try: AR[k]={'n':A[k]['name'],'c':A[k].get('col','#888'),'g':mp(geo(A.get(k+'L',A[k])['poly']))}   # col Legends acceso, come il sito
    except Exception as e: print('salto',k,e)
# sistemi e settori di HOLOMAP, per vedere come confinano
core=json.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/core.json'))
SY=[[round(x['x'],1),round(x['y'],1)] for x in core['systems']]
SE=[]
for sc in core['coreSectors']:
    for part in sc['parts']:
        for ring in (part if isinstance(part[0][0],list) else [part]):
            if len(ring)>=3: SE.append([[round(a,1),round(b,1)] for a,b in Polygon(ring).simplify(0.6).exterior.coords])
RG=[]
def _rings(v):
    d=0;x=v
    while isinstance(x,list): x=x[0];d+=1
    return [v] if d==2 else (v if d==3 else [r for p in v for r in p])
for k in ['region','coreRegion','colRegion','innRegion','expRegion','midRegion','midHole','outerRegion','outerHole','wildRegion','unkRegion']:
    for r in _rings(core.get(k,[])):
        if len(r)>=3: RG.append([[round(a,1),round(b,1)] for a,b in Polygon(r).simplify(0.4).exterior.coords])
json.dump({'steps':steps,'areas':AR,'sys':SY,'sec':SE,'reg':RG},open('dati.json','w'),separators=(',',':'))
print(len(steps),'step',len(AR),'aree')
# carte delle fonti suggerite per ogni step
d=json.load(open('dati.json'))
G=[(r'^(xim|primo-tempio|mondo-cristalli)$',['xim']),(r'^(scisma-tion|iperspazio|mondi-fondatori)$',['er','ge']),(r'^(alsakan)$',['alsakan','ge']),(r'^(cataclismi-hutt|pius-dea)$',['contispex','alsakan','ge']),
 (r'^(mondi-forza|ordu-aspectu|schiavisti|grande-manifesto|tapani|mandalore-grande|crociate-mandaloriane|ascendenza|centanni-oscurita)$',['ge','sith']),
 (r'^(tempio-coruscant|qel-droma|guerre-jedi-sith|restaurazione)$',['gsw','ghw','sith','ge']),(r'^guerre-mandaloriane$',['mw','gsw']),(r'^guerra-civile-jedi$',['jcw','gsw']),(r'^(purga-jedi|naboo|hydian)$',['gsw','ge']),
 (r'^grande-guerra$',['sw3667','gsw']),(r'^pace-fredda$',['sw3652']),(r'^guerra-galattica$',['sw3640']),(r'^(impero-eterno|terza-guerra)$',['sw3630']),
 (r'^(frontiera|nuove-guerre-sith|spada-oscura|sacco-tempio|caduta-coruscant|ultimo-sith|rinascita|grande-pace)$',['nsw','ge']),(r'^(alta|crisi)',['ge','o66']),(r'^(origini|notron|primi-viaggiatori|architetti|impero-infinito|via-stelle|primi-voli)$',['er','ge']),(r'.',['o66'])]
for st in d['steps']:
    for r,u in G:
        if re.search(r,st['ch'][0][0]): st['u']=u; break
json.dump(d,open('dati.json','w'),separators=(',',':'))
# sistemi utili per ogni step: quelli sulla carta del capitolo e quelli nominati nel testo
import html as _h
_S=open('/home/claude/cronache/index.html').read()
_byid={x['id']:x for x in core['systems']}
_nm={x['name']:x['id'] for x in core['systems'] if len(x['name'])>=3}
for x in core['systems']:
    if x.get('alias'): _nm[x['alias']]=x['id']
def _txt(ch):
    i=_S.find('<section class="view" id="v-%s"'%ch)
    if i<0: return ''
    j=_S.find('<section class="view"',i+10)
    x=re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>',' ',_S[i:j if j>0 else None])
    return _h.unescape(re.sub(r'<[^>]+>',' ',x))
def _pts(ch):
    m=re.search(r"\n '?%s'?:\{c:[^\n]*?pts:\[([^\]]*)\]"%re.escape(ch),_S)
    return re.findall(r"'([^']+)'",m.group(1)) if m else []
for st in d['steps']:
    pr={};
    for c in st['ch']:
        ch=c[0]
        for p in _pts(ch):
            if p in _byid: pr[p]=1
        t=_txt(ch)
        w=re.findall(r"[\wÀ-ÿ'’-]+",t); low=set(x for x in w if x.islower())
        cov=set()
        for n in range(4,0,-1):
            for i in range(len(w)-n+1):
                if any(j in cov for j in range(i,i+n)): continue
                k=_nm.get(' '.join(w[i:i+n]))
                if not k or w[i] in ('Braccio','Council'): continue
                if n==1 and w[i].lower() in low: continue
                cov.update(range(i,i+n))
                if k not in pr: pr[k]=0
    st['s']=[[round(_byid[k]['x'],1),round(_byid[k]['y'],1),_byid[k].get('alias') or _byid[k]['name'],v] for k,v in pr.items()]
json.dump(d,open('dati.json','w'),separators=(',',':'))
# sistemi leggibili su ciascuna carta delle fonti (ocr_sys.py)
_fs=json.load(open('fonti_sys.json'))
d['fs']={k:[[round(_byid[i]['x'],1),round(_byid[i]['y'],1),_byid[i].get('alias') or _byid[i]['name']] for i in v if i in _byid] for k,v in _fs.items()}
json.dump(d,open('dati.json','w'),separators=(',',':'))
