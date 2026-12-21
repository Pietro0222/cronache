# ===== Correzioni dal controllo carte ↔ testo (CHECK_MAPPE_2, Pietro 17 dic) =====
# Eseguito alla fine di fix_alta_giallo.py, prima della pulizia finale. Usa: s, _get, _put, _geo, _rings, _arkeys, _setar,
# _uu, _Pg, _SG, _j, re.
import math as _mq
from shapely.geometry import Point as _Pq, Polygon as _Polq
from shapely.ops import nearest_points as _npq
_vsQ=s[s.find('VOLS=['):];_vsQ=_vsQ[:_vsQ.find('\n];')]
_allQ=[];[_allQ.append(c) for c in re.findall(r"'([a-z0-9-]+)'(?:,1)?\]",_vsQ) if c not in _allQ]
def _rng(a,b): return _allQ[_allQ.index(a):_allQ.index(b)+1]
_XY={'geonosis':(1144.63,1219.83),'tatooine':(1142.9,1219.0),'kamino':(1308,1165),'onderon':(987.74,818.52),'anaxes':(1146.56,665.37),
     'zygerria':(1183.6,506.12),'saleucami':(1200,729),'yavin':(1038.59,596.81),'mizra':(971.1,737.97),'zakuul':(333.67,1031.68),
     'sterdic':(1012.27,1249.14),'beltire':(672.28,1239.93),'kuat':(877.39,861.14),'serenno':(1014.83,557.22),'coruscant':(771.84,826.62),
     'ajan-kloss':(811.9,587.0),'ahch-to':(462.0,1018.0),'tevel':(689.65,558.43)}
def _ok(c):
  try: _arkeys(c);return True
  except Exception: return False
def _usageq():
  cnt={}
  for m in re.finditer(r"\bar:\[([^\]]*)\]",s):
    for k in re.findall(r"'([^']+)'",m.group(1)): cnt[k]=cnt.get(k,0)+1
  return cnt
def _newq(key,o):
  global s
  if '"'+key+'":{' in s: _put(key,o)
  else:
    _i2=s.index('const AREAS={')+len('const AREAS={');s=s[:_i2]+'"'+key+'":'+_j.dumps(o,ensure_ascii=False,separators=(',',':'))+','+s[_i2:]
def _own(c,k):
  """chiave propria del capitolo c (copia se la chiave è usata anche da altre carte)"""
  if k.endswith('__'+c) or _usageq().get(k,0)<=1: return k
  nk=k+'__'+c;_newq(nk,dict(_get(k)[2]));_setar(c,[nk if x==k else x for x in _arkeys(c)]);return nk
def _blob(x,y,r=7,k=0.0):
  """macchia irregolare (non un cerchio) attorno a un luogo"""
  pts=[]
  for i in range(18):
    t=2*_mq.pi*i/18;rr=r*(1+0.16*_mq.sin(3*t+k)+0.09*_mq.sin(5*t+2.3*k))
    pts.append((x+rr*_mq.cos(t),y+rr*_mq.sin(t)))
  return _Polq(pts).buffer(0)
def _keyby(c,names):
  for k in _arkeys(c):
    if _get(k)[2]['name'] in names: return k
def _setg(c,k,g):
  k2=_own(c,k);o=dict(_get(k2)[2]);o['poly']=_rings(g.buffer(0));_put(k2,o);return k2
def _move(c,geom,to=None,src=None,add='taken'):
  """sposta geom nel capitolo c: tolta alle aree (tutte, o quelle coi nomi in src) e data all'area di nome in to"""
  ks=_arkeys(c);tk=_keyby(c,to) if to else None;taken=None
  for k in ks:
    if k==tk: continue
    o=_get(k)[2]
    if src and o['name'] not in src: continue
    g=_geo(o)
    if g is None or g.is_empty: continue
    part=g.intersection(geom)
    if part.area<0.3: continue
    _setg(c,k,g.difference(geom.buffer(0.2)));taken=part if taken is None else taken.union(part)
  if tk:
    gt=_geo(_get(tk)[2]);extra=taken if add=='taken' else geom
    if extra is not None:
      if add=='all':
        oth=_uu([_geo(_get(k)[2]) for k in _arkeys(c) if k!=tk and _geo(_get(k)[2]) is not None])
        extra=extra.difference(oth.buffer(0.2))
      _setg(c,tk,gt.union(extra.buffer(0.2)).buffer(0.3).buffer(-0.3))
  return taken
def _addk(c,k):
  ks=_arkeys(c)
  if k not in ks: _setar(c,ks+[k])
def _inside(c,p,names):
  pt=_Pq(*p)
  for k in _arkeys(c):
    if _get(k)[2]['name'] in names and _geo(_get(k)[2]) is not None and _geo(_get(k)[2]).buffer(0.01).contains(pt): return k
_nq=0
# --- Geonosis: nella Confederazione da quando questa compare fino a «Geonosis», poi alla Repubblica (occupata)
_CSI=['Confederazione dei Sistemi Indipendenti']
_REP=['Repubblica Galattica']
_gx,_gy=_XY['geonosis'];_tx,_ty=_XY['tatooine']
from shapely.ops import voronoi_diagram as _vdq
from shapely.geometry import MultiPoint as _MPq
_vgt=list(_vdq(_MPq([(_gx,_gy),(_tx,_ty)]),envelope=_Pq(_gx,_gy).buffer(40)).geoms)
_cG=[c_ for c_ in _vgt if c_.contains(_Pq(_gx,_gy))][0];_cT=[c_ for c_ in _vgt if c_.contains(_Pq(_tx,_ty))][0]
_GEO=_blob(_gx+2.5,_gy+1.2,6,0.4).intersection(_cG).buffer(0)
_TAT=_blob(_tx-2.5,_ty-1.2,6,1.1).intersection(_cT).buffer(0)
for _c in _rng('caduta-senatore','caduta-geonosis'):
  if _ok(_c) and _keyby(_c,_CSI): _move(_c,_GEO,to=_CSI);_nq+=1
for _c in _rng('caduta-mille-fronti','caduta-malevolence'):
  if _ok(_c) and not _inside(_c,_XY['geonosis'],_REP+_CSI): _move(_c,_GEO,to=_REP,add='all');_nq+=1
# --- Tatooine resta degli Hutt per tutte le Guerre dei Cloni
for _c in _rng('caduta-cacciatori','caduta-cancelliere'):
  if _ok(_c) and _keyby(_c,['Spazio Hutt']) and _inside(_c,_XY['tatooine'],_REP+_CSI): _move(_c,_TAT,to=['Spazio Hutt']);_nq+=1
# --- Anaxes: i cantieri restano della Repubblica
for _c in _rng('caduta-geonosis','caduta-cancelliere'):
  if _ok(_c) and _inside(_c,_XY['anaxes'],_CSI): _move(_c,_blob(*_XY['anaxes'],7,0.8),to=_REP);_nq+=1
# --- Kamino: mondo dei cloni della Repubblica (poi dell'Impero), sulla carta dentro l'area di Coruscant
_KAM=_blob(*_XY['kamino'],8,2.0)
for _c in _rng('caduta-kamino','caduta-kamino-perduta'):
  if not _ok(_c): continue
  _kc=[k for k in _arkeys(_c) if _geo(_get(k)[2]) is not None and _geo(_get(k)[2]).contains(_Pq(*_XY['coruscant']))]
  if _kc and not any(_geo(_get(k)[2]) is not None and _geo(_get(k)[2]).contains(_Pq(*_XY['kamino'])) for k in _arkeys(_c)):
    _move(_c,_KAM,to=[_get(_kc[0])[2]['name']],add='all');_nq+=1
# --- Zygerria con i separatisti in «Umbara e Zygerria»
if _keyby('caduta-umbara',_CSI): _move('caduta-umbara',_blob(*_XY['zygerria'],7,1.5),to=_CSI);_nq+=1
print('controllo carte, Guerre dei Cloni:',_nq)
# --- Vol. I: Impero Tapani già in 023 e in 034; niente Ascendenza nel 7000 BBY; Spazio Sith anche in 030
def _withkey(c,k,src=None):
  _addk(c,k);_move(c,_geo(_get(k)[2]),to=[_get(k)[2]['name']],src=src,add='all')
_withkey('tapani','ev3_mandalore-grande_3')
_withkey('guerra-civile-jedi','ev3_guerre-mandaloriane_7')
# 040 Saleucami nella Repubblica; 041 Zakuul nell'Impero Eterno; 044 Yavin e Mizra nello Spazio Sith
_move('guerra-galattica',_blob(*_XY['saleucami'],7,0.3),to=['Repubblica Galattica'])
_newq('zakuul_eterno',{'name':'Impero Eterno','col':'#c9a227','note':'Zakuul, capitale dell\'Impero Eterno','poly':_rings(_blob(*_XY['zakuul'],13,0.7))})
_addk('impero-eterno','zakuul_eterno')
for _p in ('yavin','mizra'):
  _move('nuove-guerre-sith',_blob(*_XY[_p],7,0.5),to=['Spazio Sith'])
# 014: didascalia con la data del capitolo
for _k in _arkeys('mondi-fondatori'):
  _o=_get(_k)[2]
  if _o['name']=='Spazio Hutt, c. 22.000 BBY':
    _k2=_own('mondi-fondatori',_k);_o=dict(_get(_k2)[2]);_o['name']='Spazio Hutt, c. 25.000 BBY';_put(_k2,_o)
print('controllo carte, Vol. I fatto')
# --- Ex Confederazione in resa: dura due anni (fino a «Nell'ombra del sottomondo»), poi torna all'Impero
for _c in _allQ[_allQ.index('impero-sottomondo')+1:_allQ.index('impero-kenobi')+1]:
  if not _ok(_c): continue
  _ex=[k for k in _arkeys(_c) if _get(k)[2]['name'].startswith('Ex Confederazione')]
  if not _ex: continue
  _setar(_c,[k for k in _arkeys(_c) if k not in _ex])
# --- Dopo Endor: Lothal, Sterdic e Beltire alla Nuova Repubblica; Spazio mandaloriano fino alla Purga
_NR=['Nuova Repubblica'];_IMP=['Impero Galattico']
_cen=_arkeys('ribellione-cenere');_nr156=_geo(_get(_keyby('ribellione-cenere',_NR))[2])
_libs=[]
for _p in ('sterdic','beltire'):
  _comp=[q for q in getattr(_nr156,'geoms',[_nr156]) if q.buffer(0.5).contains(_Pq(*_XY[_p]))]
  if _comp:
    _cp=_comp[0];_sec=[g_ for g_ in _SG.values() if g_ is not None and not g_.is_empty and g_.buffer(0.5).contains(_Pq(*_XY[_p]))]
    _libs.append(_cp.intersection(_sec[0]).buffer(0) if _sec and _cp.area>2*_sec[0].area else _cp)
_libs.append(_geo(_get('lothal_lib')[2]))
_MANDk=[k for k in _arkeys('ribellione-endor') if _get(k)[2]['name']=='Spazio mandaloriano']
for _c in _rng('ribellione-dopo-endor','ribellione-cenere'):
  if not _ok(_c): continue
  if _keyby(_c,_NR):
    for _g in _libs: _move(_c,_g,to=_NR,src=_IMP)
  for _k in _MANDk:
    _addk(_c,_k);_move(_c,_geo(_get(_k)[2]),to=['Spazio mandaloriano'],src=_IMP)
# --- Kuat alla Nuova Repubblica da «L'avanzata della Repubblica» in poi
_KS=_SG.get('kuat')
if _KS is not None:
  for _c in _allQ[_allQ.index('ribellione-avanzata'):_allQ.index('nuova-vigilia')+1]:
    if not _ok(_c) or not _keyby(_c,_NR): continue
    if any(_get(k)[2]['name'] in ('Impero Galattico','Resti imperiali') and _geo(_get(k)[2]).intersection(_KS).area>1 for k in _arkeys(_c)):
      _move(_c,_KS,to=_NR,src=['Impero Galattico','Resti imperiali'])
# --- Serenno base di Zsinj (Legends) finché Zsinj compare
for _c in _allQ:
  if not _ok(_c): continue
  _zk=[k for k in _arkeys(_c) if k.startswith('nrw_zsinj')]
  if _zk:
    _gz=_blob(*_XY['serenno'],7,2.2);_move(_c,_gz,src=_NR)
    _setg(_c,_zk[0],_geo(_get(_zk[0])[2]).union(_gz))
print('controllo carte, Vol. V-VI fatto')
# --- Primo Ordine: Castilon (da 34 ABY) e Atterra occupati già nel Vol. VI e nella caccia a BB-8
_FOn=['Primo Ordine']
_CAS=_SG.get('tashtor');_ATT=_SG.get('kanz')
for _c,_gs in (('nuova-colossus-castilon',[_CAS]),('nuova-colossus',[_CAS,_ATT]),('nuova-vigilia',[_CAS,_ATT]),('ordine-bb8',[_CAS,_ATT])):
  if not _ok(_c) or not _keyby(_c,_FOn): continue
  for _g in _gs:
    if _g is not None: _move(_c,_g,to=_FOn,src=['Nuova Repubblica','Borderlands Trans-Hydiane'])
# --- tacche (mai buchi): un luogo tolto a un'area con un passaggio verso lo spazio vuoto o verso l'area che lo riceve
_FOALL=('Primo Ordine','Resti imperiali','Ordine Finale')
def _notch(c,k,p,r,toward):
  g=_geo(_get(k)[2]);pt=_Pq(*p)
  if g is None or not g.buffer(0.01).contains(pt): return None
  b=_blob(p[0],p[1],r,1.3)
  if toward is None:
    allg=_uu([_geo(_get(x)[2]) for x in _arkeys(c) if _geo(_get(x)[2]) is not None]).buffer(0)
    q=_npq(allg.exterior if allg.geom_type=='Polygon' else _uu([pp.exterior for pp in allg.geoms if pp.buffer(0.01).contains(pt)] or [pp.exterior for pp in allg.geoms]),pt)[0]
  else: q=_npq(toward,pt)[0]
  cut=_uu([b,_uu([b,q.buffer(r*0.7)]).convex_hull]).buffer(0)
  taken=g.intersection(cut);_setg(c,k,g.difference(cut));return taken
_nn=0
for _c in _allQ:
  if not _ok(_c): continue
  for _k in _arkeys(_c):
    if _get(_k)[2]['name'] in _FOALL and _notch(_c,_k,_XY['ahch-to'],6,None) is not None: _nn+=1
  # Tatooine resta degli Hutt (Kylo prigioniero di Gardulla): una macchia verde dello Spazio Hutt, non una tacca
  if _inside(_c,_XY['tatooine'],_FOALL) and _keyby(_c,['Spazio Hutt']):
    _move(_c,_blob(*_XY['tatooine'],6,1.1),to=['Spazio Hutt'],src=list(_FOALL));_nn+=1
for _c,_p in [(c,'tevel') for c in _rng('ordine-batuu','ordine-exegol')]:
  _fk=[k for k in _arkeys(_c) if k.startswith('fo7_'+_c)];_nk=[k for k in _arkeys(_c) if k.startswith('nr7_'+_c)]
  if not _fk or not _nk: continue
  _fk,_nk=_fk[0],_nk[0]
  _t=_notch(_c,_fk,_XY[_p],7,_geo(_get(_nk)[2]))
  _nk=[k for k in _arkeys(_c) if k.startswith('nr7_'+_c)][0]
  if _t is not None: _setg(_c,_nk,_geo(_get(_nk)[2]).union(_t.buffer(0.3)).buffer(0.3).buffer(-0.3));_nn+=1
print('controllo carte, tacche:',_nn)
# --- 033 Guerre Mandaloriane: Onderon (con Dxun) e Iridonia nelle Conquiste mandaloriane (Pietro, 17 dic)
for _p,_xy in (('onderon',_XY['onderon']),('iridonia',(704,656))):
  _move('guerre-mandaloriane',_blob(*_xy,8,0.9),to=['Conquiste mandaloriane'],add='all')
print('controllo carte, Onderon e Iridonia mandaloriani')
# --- Le carte non cambiano fra Legends acceso e spento: le aree della versione Legends valgono per entrambe (Pietro, 17 dic)
def _unifq(s):
  out=[];n=0
  for line in s.split('\n'):
    m=re.match(r" '?[a-z0-9-]+'?:\{(?:nc:1,|rgl:1,)?c:'",line)
    lg=re.search(r",?lgm:\{([^{}]*)\}",line) if m else None
    if lg and re.search(r"(^|,)ar:\[",lg.group(1)):
      lar=re.search(r"(?:^|,)ar:\[([^\]]*)\]",lg.group(1)).group(1)
      rest=re.sub(r"(^|,)ar:\[[^\]]*\]","",lg.group(1)).strip(',')
      line=line[:lg.start()]+(',lgm:{'+rest+'}' if rest else '')+line[lg.end():]
      if re.search(r"\bar:\[",line): line=re.sub(r"\bar:\[[^\]]*\]","ar:["+lar+"]",line,1)
      else: line=re.sub(r"\}\s*(,?)\s*$","",line.rstrip())+",ar:["+lar+"]}"+("," if line.rstrip().endswith(',') else "")
      n+=1
    out.append(line)
  return '\n'.join(out),n
s,_nu=_unifq(s);print('carte uguali in canon e Legends:',_nu)
# --- Pestilenza e fine dell'Impero Infinito spostate in «I primi voli»: Tatooine e Belsavis passano a quella carta (Pietro, 18 dic)
def _mvpts(s,src,dst,ids):
  for c,add in ((src,False),(dst,True)):
    m=re.search(r"(\n '?"+re.escape(c)+r"'?:\{(?:nc:1,|rgl:1,)?c:'[^\n]*?\bpts:\[)([^\]]*)(\])",s)
    if not m: print('pts non trovati',c);continue
    l=re.findall(r"'([^']+)'",m.group(2))
    l=(l+[x for x in ids if x not in l]) if add else [x for x in l if x not in ids]
    s=s[:m.start(2)]+','.join("'"+x+"'" for x in l)+s[m.end(2):]
  return s
s=_mvpts(s,'impero-infinito','caduta-rakata',['tatooine','belsavis'])
# --- «I primi voli» diviso: la caduta dei Rakata è un capitolo a sé dopo «La tempesta della Forza» (Pietro, 18 dic)
def _mline(s,c):
  return re.search(r"\n '?"+re.escape(c)+r"'?:\{(?:nc:1,|rgl:1,)?c:'[^\n]*",s)
def _secp(s,c):
  i=s.find('id="v-'+c+'"');e=s.find('</section>',i)
  return list(dict.fromkeys(re.findall(r'data-p="([^"]+)"',s[i:e])))
_pv=_mline(s,'primi-voli');_cr=_mline(s,'caduta-rakata');_vs=_mline(s,'via-stelle')
if _pv and _cr and _vs:
  pvl,crl,vsl=_pv.group(0),_cr.group(0),_vs.group(0)
  pv_pts=re.findall(r"'([^']+)'",re.search(r"pts:\[([^\]]*)\]",pvl).group(1))
  cr_pts=re.findall(r"'([^']+)'",re.search(r"pts:\[([^\]]*)\]",crl).group(1))
  in_cr=set(_secp(s,'caduta-rakata'));in_pv=set(_secp(s,'primi-voli'))
  new_cr=cr_pts+[x for x in pv_pts if x in in_cr and x not in cr_pts]
  new_pv=[x for x in pv_pts if x in in_pv or x not in in_cr]
  pv_ar=re.search(r"\bar:\[[^\]]*\]",pvl).group(0);pv_rt=re.search(r"rt:\[[^\]]*\]",pvl)
  vs_ar=re.search(r"\bar:\[[^\]]*\]",vsl).group(0);vs_dots=re.search(r",dots:RAKD,dl:'(?:[^'\\]|\\.)*',dc:'[^']*'",vsl).group(0)
  ncr=re.sub(r",dots:RAKD,dl:'(?:[^'\\]|\\.)*',dc:'[^']*'","",crl)
  ncr=re.sub(r"\bar:\[[^\]]*\]",pv_ar,ncr,1);ncr=re.sub(r"pts:\[[^\]]*\]","pts:["+','.join("'"+x+"'" for x in new_cr)+"]",ncr,1)
  if pv_rt and 'rt:[' not in ncr: ncr=ncr.replace(',lv:',','+pv_rt.group(0)+',lv:',1)
  npv=re.sub(r"\bar:\[[^\]]*\]",vs_ar+vs_dots,pvl,1);npv=re.sub(r"pts:\[[^\]]*\]","pts:["+','.join("'"+x+"'" for x in new_pv)+"]",npv,1)
  s=s.replace(crl,ncr).replace(pvl,npv);print('carte primi voli / caduta rakata',len(new_pv),len(new_cr))
else: print('ATTENZIONE: carte primi-voli/caduta-rakata non trovate')
s=_mvpts(s,'primi-voli','caduta-rakata',['neimoidia','byblos','commenor','loronar','new-plympto','ginn-jump','balmorra'])
_m=_mline(s,'primi-voli')
if _m: s=s.replace(_m.group(0),_m.group(0).replace("rt:['Rotta Commerciale Perlemiana','Linea Principale di Koros']","rt:['Linea Principale di Koros']",1))
# --- Lo Spazio mandaloriano nasce con le crociate (Pietro, 18 dic): non ancora in «Mandalore il Grande»
_setar('mandalore-grande',[k for k in _arkeys('mandalore-grande') if _get(k)[2]['name']!='Spazio mandaloriano'])
# --- Qel-Droma: Krath e Onderon dei Sith dentro lo Spazio Sith (commento di Pietro, 18 dic)
def _mergesith(s):
  import json as _jj,re as _rr
  _d=_jj.JSONDecoder()
  def g(k):
    st=s.index('"'+k+'":{')+len(k)+3;o,e=_d.raw_decode(s[st:]);return st,e,o
  st,e,o=g('sithseq_qel-droma')
  _ws=isinstance(o['poly'],str);P=_jj.loads(o['poly']) if _ws else o['poly']
  for k in ['ev3_qel-droma_6','ev3_qel-droma_7']:
    q=g(k)[2]['poly'];q=_jj.loads(q) if isinstance(q,str) else q;P+=q if q and isinstance(q[0][0],list) else [q]
  o['poly']=_jj.dumps(P,separators=(',',':')) if _ws else P
  s=s[:st]+_jj.dumps(o,ensure_ascii=False,separators=(',',':'))+s[st+e:]
  m=_rr.search(r"(\n 'qel-droma':\{c:'[^\n]*?\bar:\[)([^\]]*)(\])",s)
  ks=[k for k in _rr.findall(r"'([^']+)'",m.group(2)) if k not in('ev3_qel-droma_6','ev3_qel-droma_7')]
  return s[:m.start(2)]+','.join("'"+k+"'" for k in ks)+s[m.end(2):]
s=_mergesith(s)
# --- 20 e 21: «Antico Impero Sith» come nei capitoli prima (commento di Pietro, 18 dic)
for _k in ['sithseq_qel-droma','sithseq_guerre-jedi-sith']:
  _i=s.index('"'+_k+'":{"name":"Spazio Sith"');s=s[:_i]+s[_i:].replace('"name":"Spazio Sith"','"name":"Antico Impero Sith"',1)
# --- Ossus mai preso dai Sith (Pietro, 18 dic): i settori a est dello Spazio Sith escono dall'area sith in 18-20;
#     quelli che nel 17 erano della Repubblica tornano alla Repubblica, gli altri restano vuoti; lo Spazio Sith resta
def _ossus2(s):
  import json as _jj
  from shapely.geometry import Polygon as _P
  from shapely.ops import unary_union as _U
  _d=_jj.JSONDecoder()
  def g(k):
    st=s.index('"'+k+'":{')+len(k)+3;o,e=_d.raw_decode(s[st:]);return st,e,o
  def geo(o):
    P=_jj.loads(o['poly']) if isinstance(o['poly'],str) else o['poly'];R=P if P and isinstance(P[0][0],list) else [P];G=None
    for r in R:
      if len(r)<3: continue
      q=_P(r).buffer(0);G=q if G is None else G.symmetric_difference(q)
    return G
  def rings(G):
    gs=G.geoms if hasattr(G,'geoms') else [G]
    return [[[round(x,1),round(y,1)] for x,y in r.coords] for p in gs if p.area>1 for r in [p.exterior,*p.interiors]]
  def put(k,o,G):
    nonlocal s
    st,e,_=g(k);ws=isinstance(o['poly'],str);R=rings(G);o['poly']=_jj.dumps(R,separators=(',',':')) if ws else R
    s=s[:st]+_jj.dumps(o,ensure_ascii=False,separators=(',',':'))+s[st+e:]
  c=_jj.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/core.json'))
  SG={x['id']:_U([_P(p[0]).buffer(0) for p in x['parts'] if len(p[0])>2]) for x in c['coreSectors'] if x['parts'] and x['parts'][0]}
  S17=geo(g('ev3_centanni-oscurita_0')[2]);R17=geo(g('ev3_centanni-oscurita_2')[2])
  for sk,rk in [('sithseq_tempio-coruscant','ev3_tempio-coruscant_2'),('sithseq_qel-droma','ev3_qel-droma_2')]:
    so=g(sk)[2];sg=geo(so)
    rem=[q for q in SG.values() if q.intersects(sg) and q.representative_point().x>1090 and not q.intersects(S17.buffer(2))
         and (q.intersection(R17).area>0.5*q.area or q.representative_point().x>1190)]
    from shapely.geometry import box as _bx
    E=_U(rem+[_bx(1205,0,4000,4000)]).buffer(0.5).buffer(-0.5)
    ro=g(rk)[2];rg=geo(ro).union(sg.intersection(E).intersection(R17)).buffer(0.3).buffer(-0.3)
    sd=sg.difference(E).buffer(0);sd=_U([q for q in getattr(sd,'geoms',[sd]) if q.representative_point().x<1190 or q.area>2000]).buffer(0)
    W=_bx(1040,440,1215,730)
    rg=_U([rg,rg.intersection(W).buffer(4).buffer(-4).intersection(W)]).buffer(0.3).buffer(-0.3)
    sd=_U([sd.difference(W),sd.intersection(W).buffer(-2).buffer(2).intersection(W)]).buffer(0.2).buffer(-0.2)
    UU=sd.union(rg);gap=UU.buffer(8).buffer(-8).difference(UU).intersection(W)
    sd=sd.union(gap).buffer(0.3).buffer(-0.3).difference(rg).buffer(0)
    hk=rk[:-1]+'1';hg=geo(g(hk)[2]);sd=sd.difference(hg.buffer(6).intersection(W)).buffer(0)
    sd=_U([q for q in getattr(sd,'geoms',[sd]) if q.area>60]).buffer(0)
    put(sk,so,sd);put(rk,ro,rg)
  return s
s=_ossus2(s)
# --- Il Grande Flagello di Malachor (3966) letto dopo la Restaurazione: stessa carta della Restaurazione, più Exegol (Pietro, 18 dic)
_setar('guerre-jedi-sith',[k for k in _arkeys('restaurazione') if k!='sith_exegol']+['sith_exegol'])
# --- 20 La Grande Guerra Sith: niente blocco nord, solo l'impero di Exar Kun (Krath a Empress Teta, Onderon, Yavin 4) (Pietro, 18 dic)
def _exarkun(s):
  import json as _jj
  from shapely.geometry import Polygon as _P,Point as _Pt
  from shapely.ops import unary_union as _U
  _d=_jj.JSONDecoder()
  def g(k):
    st=s.index('"'+k+'":{')+len(k)+3;o,e=_d.raw_decode(s[st:]);return st,e,o
  def geo(o):
    P=_jj.loads(o['poly']) if isinstance(o['poly'],str) else o['poly'];R=P if P and isinstance(P[0][0],list) else [P];G=None
    for r in R:
      if len(r)<3: continue
      q=_P(r).buffer(0);G=q if G is None else G.symmetric_difference(q)
    return G
  def rings(G):
    gs=G.geoms if hasattr(G,'geoms') else [G]
    return [[[round(x,1),round(y,1)] for x,y in r.coords] for p in gs if p.area>1 for r in [p.exterior,*p.interiors]]
  def put(k,o,G):
    nonlocal s
    st,e,_=g(k);ws=isinstance(o['poly'],str);R=rings(G);o['poly']=_jj.dumps(R,separators=(',',':')) if ws else R
    s=s[:st]+_jj.dumps(o,ensure_ascii=False,separators=(',',':'))+s[st+e:]
  so=g('sithseq_qel-droma')[2];sg=geo(so)
  small=[q for q in getattr(sg,'geoms',[sg]) if q.area<1000]
  yav=_Pt(1038.59,596.81).buffer(9,resolution=8)
  ng=_U(small+[yav]).buffer(0)
  put('sithseq_qel-droma',so,ng)
  R17=geo(g('ev3_centanni-oscurita_2')[2])
  ro=g('ev3_qel-droma_2')[2];rg=geo(ro).union(sg.difference(ng).intersection(R17)).buffer(0.3).buffer(-0.3).difference(ng).buffer(0)
  put('ev3_qel-droma_2',ro,rg)
  return s
s=_exarkun(s)
# --- Sith Eterni (Exegol) sulla carta da quando il testo li nomina (cap. 18) (Pietro, 18 dic)
for _c in ['tempio-coruscant','tribu-perduta','qel-droma','restaurazione']:
  _k=_arkeys(_c)
  if 'sith_exegol' not in _k: _setar(_c,_k+['sith_exegol'])
# --- L'Ascendenza dopo i Cent'anni di Oscurità: i Chiss compaiono con l'Ascendenza, lo Spazio Sith resta (Pietro, 18 dic)
_setar('centanni-oscurita',[k for k in _arkeys('centanni-oscurita') if _get(k)[2]['name']!='Ascendenza Chiss'])
_k=_arkeys('ascendenza')
if 'ev3_centanni-oscurita_0' not in _k: _setar('ascendenza',['ev3_centanni-oscurita_0']+_k)
# --- L'Ascendenza (dopo i Cent'anni): stessa Repubblica dei Cent'anni, senza perdere territorio (Pietro, 18 dic)
_setar('ascendenza',[('ev3_centanni-oscurita_2' if _get(k)[2]['name'].startswith('Repubblica') else k) for k in _arkeys('ascendenza')])
_setar('ascendenza',_arkeys('centanni-oscurita')+[k for k in _arkeys('ascendenza') if _get(k)[2]['name']=='Ascendenza Chiss'])
# --- 18 e L19: lo Spazio Hutt tiene l'estensione verso ovest che ha nell'Ascendenza (Pietro, 18 dic)
_hk=[k for k in _arkeys('ascendenza') if _get(k)[2]['name'].startswith('Spazio Hutt')][0]
_hg=_geo(_get(_hk)[2])
for _c in ['tempio-coruscant','tribu-perduta']:
  _ks=_arkeys(_c)
  _ks=[(_hk if _get(k)[2]['name'].startswith('Spazio Hutt') else k) for k in _ks]
  _setar(_c,_ks)
for _k in set(k for c in ['tempio-coruscant','tribu-perduta'] for k in _arkeys(c) if _get(k)[2]['name'].startswith('Repubblica')):
  _o=_get(_k)[2];_g=_geo(_o).difference(_hg).buffer(0);_ws=isinstance(_o['poly'],str);_R=_rings(_g)
  _o['poly']=_j.dumps(_R,separators=(',',':')) if _ws else _R;_put(_k,_o)
# --- 18 e L19: solo lo Spazio Sith dei Cent'anni (come l'Atlas nella Guerra Iperspaziale); il resto torna alla Repubblica del 17 (Pietro, 19 dic)
_S17k='ev3_centanni-oscurita_0';_S17=_geo(_get(_S17k)[2]);_R17=_geo(_get('ev3_centanni-oscurita_2')[2])
for _c in ['tempio-coruscant','tribu-perduta']:
  _setar(_c,[(_S17k if k=='sithseq_tempio-coruscant' else k) for k in _arkeys(_c)])
_o=_get('ev3_tempio-coruscant_2')[2]
_g=_geo(_o).union(_R17).difference(_hg).difference(_S17).buffer(0.3).buffer(-0.3)
_ws=isinstance(_o['poly'],str);_R=_rings(_g);_o['poly']=_j.dumps(_R,separators=(',',':')) if _ws else _R;_put('ev3_tempio-coruscant_2',_o)
# --- Battaglie sulle carte (Pietro, 19 dic): anello rosso sui mondi in cui si combatte nel capitolo
def _battaglie(s):
  import re as _r,json as _jj
  i=s.index('const PL={');blk=s[i:s.index('};',i)]
  PL={m.group(1):m.group(2) for m in _r.finditer(r"'([a-z0-9-]+)':\[\"([^\"]+)\",[\d.]+,[\d.]+",blk)}
  nm={}
  for k,n in PL.items():
    if len(n)>=4: nm.setdefault(n,k)
    for suf in [' 4',' IV',' Prime',' Major',' Minor']:
      if n.endswith(suf) and len(n)-len(suf)>=4: nm.setdefault(n[:-len(suf)],k)
  nm.update({'Korriban':'moraband','Malachor V':'malachor','Koros Major':'empress-teta'})
  rx='(?:'+'|'.join(_r.escape(n) for n in sorted(nm,key=len,reverse=True))+')'
  KW=r"(?:battagli[ae]|assedi[oi]|assediat[aoie]|assalt[oi]|assaltarono|assaltò|attacc(?:o|hi)|attaccarono|attaccò|invasion[ei]|invase(?:ro)?|scontr[oi]|bombardament[oi]|bombardarono|bombardò|si combatté|si combatterono|combattut[aoie]|riconquist(?:a|ò|arono)|sbarc(?:o|arono|ò)|massacr[oi]|campagn[ae]|difesa|caduta|liberazione|occupazione)"
  PREP=r"(?:di|d'|su|sul|sulla|sullo|a|ad|al|alla|per|contro|presso|in|nel|nella|nello|sopra|tra|fra|verso)"
  RX=_r.compile(r"\b"+KW+r"\b((?: [\w'’-]+){0,3}? "+PREP+r"(?: (?:il|lo|la|i|gli|le|l'))? ?)("+rx+r")((?:(?:,| e| ed) (?:su |a |di )?(?:"+rx+r"))*)",_r.I)
  def text(sec,lg):
    h=_r.search(r'<h1>(.*?)</h1>',sec);b=sec.find('<div class="body"');o=sec.find('<div class="oob">',b)
    body=sec[b:o if o>0 else len(sec)]
    body=_r.sub(r'<(p|span|h2|h3|div|li)[^>]*class="[^"]*\b'+('nolg' if lg else 'lgonly')+r'\b[^"]*"[^>]*>.*?</\1>','',body,flags=_r.S)
    body=_r.sub(r'<blockquote.*?</blockquote>','',body,flags=_r.S)
    t=(h.group(1) if h else '')+'. '+_r.sub(r'<[^>]+>',' ',body);return _r.sub(r'\s+',' ',t)
  def bat(t):
    out=[]
    for m in RX.finditer(t):
      pre=t[max(0,m.start()-45):m.start()].lower();kw=t[m.start():m.start()+30].lower()
      if _r.search(r"(prima|dopo|dalla|dalle|della|fine) (?:la |della |delle )?(?:\w+ )?$",pre) and kw.startswith('battagli'): continue
      if _r.search(r"(prima|dopo) (?:la |della |l')$|(?:sopravvissut\w*|reduc\w*|veteran\w*|partecipato|ricordo|memoria) (?:a|al|alla|all'|dell\w*|di)? ?$",pre): continue
      if _r.search(r"(?:aveva|avevano|aver|avesse|avessero) (?:\w+ )?$",pre): continue
      if _r.search(r"truppe d'|navi d'|nave d'|da $|d'$",pre) and kw.startswith('assalt'): continue
      for n in [m.group(2)]+_r.findall(rx,m.group(3) or ''):
        k=nm.get(n)
        if k and k not in out: out.append(k)
    return out
  EXCL={('caduta-padawan-prescelto','naboo'),('caduta-umbara','coruscant'),('caduta-segreti','naboo'),('impero-maschera','onderon'),('impero-ryloth','geonosis'),('impero-scarif','mon-cala'),('impero-atollon','mon-cala'),('nuova-thrawn','lothal'),('nuova-thrawn','mandalore'),('nuova-accademia','mandalore'),('nuova-guerra-fredda','jakku'),('ordine-alleati','endor'),('alta-dentro-zona','naboo'),('alta-piaga','coruscant')}
  ADD={'tempio-coruscant':(['coruscant','empress-teta'],['coruscant','empress-teta']),
       'qel-droma':(['malachor'],['empress-teta','deneba','onderon','kuar','foerost','iridonia','haruun-kal','toprawa','kemplex-nove','coruscant','ossus','yavin']),
       'guerre-jedi-sith':(['malachor'],['malachor']),
       'restaurazione':([],['malachor']),
       'centanni-oscurita':([],['corbos'])}
  res={}
  for m in _r.finditer(r'<section class="view" id="v-([a-z0-9-]+)"',s):
    cid=m.group(1);e=s.index('</section>',m.start());sec=s[m.start():e]
    if '<div class="body"' not in sec: continue
    a=[k for k in bat(text(sec,False)) if (cid,k) not in EXCL];b=[k for k in bat(text(sec,True)) if (cid,k) not in EXCL]
    if cid in ADD:
      for k in ADD[cid][0]:
        if k not in a: a.append(k)
      for k in ADD[cid][1]:
        if k not in b: b.append(k)
    a=[k for k in a if k in PL];b=[k for k in b if k in PL]
    if a or b: res[cid]=(a,b)
  for cid,(a,b) in res.items():
    m=_r.search(r"(\n '"+_r.escape(cid)+r"':\{(?:nc:1,|rgl:1,)?c:'[^\n]*?)(\},?\n)",s)
    if not m: continue
    line=m.group(1)
    def addpts(l,keys,field='pts'):
      pm=_r.search(r"\b"+field+r":\[([^\]]*)\]",l)
      if not pm: return l
      cur=_r.findall(r"'([^']+)'",pm.group(1));new=cur+[k for k in keys if k not in cur]
      return l[:pm.start(1)]+','.join("'"+k+"'" for k in new)+l[pm.end(1):]
    # canonico
    if a:
      line=addpts(line,a)
      line=line.replace(",lgm:",",bt:["+','.join("'"+k+"'" for k in a)+"],lgm:",1) if ",lgm:" in line else line+",bt:["+','.join("'"+k+"'" for k in a)+"]"
    # legends
    lm=_r.search(r",lgm:\{(.*)\}$",line)
    btl="bt:["+','.join("'"+k+"'" for k in b)+"]"
    if lm:
      inner=lm.group(1)
      if 'pts:[' in inner:
        pm=_r.search(r"pts:\[([^\]]*)\]",inner);cur=_r.findall(r"'([^']+)'",pm.group(1));inner=inner[:pm.start(1)]+','.join("'"+k+"'" for k in cur+[k for k in b if k not in cur])+inner[pm.end(1):]
      inner=(inner+',' if inner.strip() else '')+btl
      line=line[:lm.start()]+",lgm:{"+inner+"}"
    else:
      line=line+",lgm:{"+btl+"}"
    if b and not lm:
      line=addpts(line,[k for k in b if k not in a])
    s=s[:m.start(1)]+line+s[m.end(1):]
  # disegno e legenda: punto e nome in rosso (Pietro, 21 dic)
  o="g+=P.map((p,i)=>`<a href=\"${HM}${PL[p.k][4]||p.k}/${PL[p.k][3]}\" target=\"_blank\" rel=\"noopener\"><title>${esc(p.n)} su HOLOMAP</title><circle class=\"pin\" cx=\"${p.xy[0].toFixed(1)}\" cy=\"${p.xy[1].toFixed(1)}\" r=\"${p.c?5:4}\" fill=\"${p.c?'#ffb85c':'#d9f3ff'}\"/><text x=\"${lab[i].x.toFixed(1)}\" y=\"${lab[i].y.toFixed(1)}\" text-anchor=\"${lab[i].an}\">${esc(p.n)}</text></a>`).join('');"
  if o in s:
    n="const BTS=new Set(M.bt||[]);g+=P.map((p,i)=>{const B=BTS.has(p.k);return `<a href=\"${HM}${PL[p.k][4]||p.k}/${PL[p.k][3]}\" target=\"_blank\" rel=\"noopener\"><title>${esc(p.n)}${B?' (battaglia)':''} su HOLOMAP</title><circle class=\"pin${B?' btp':''}\" cx=\"${p.xy[0].toFixed(1)}\" cy=\"${p.xy[1].toFixed(1)}\" r=\"${B?4.5:(p.c?5:4)}\" fill=\"${B?'#ff6b5a':(p.c?'#ffb85c':'#d9f3ff')}\"${B?' stroke=\"#fff\" stroke-width=\"1\"':''}/><text x=\"${lab[i].x.toFixed(1)}\" y=\"${lab[i].y.toFixed(1)}\" text-anchor=\"${lab[i].an}\"${B?' style=\"fill:#ff9a8c\"':''}>${esc(p.n)}</text></a>`}).join('');"
    s=s.replace(o,n,1)
  o2="...(M.rt||[]).map(k=>`<li><i style=\"background:${ROUTES[k].col};height:3px\"></i>${esc(k)}</li>`)]"
  if o2 in s and 'Battaglie</li>' not in s:
    s=s.replace(o2,o2[:-1]+",...((M.bt||[]).length?['<li><i style=\"background:#ff6b5a;border:1px solid #fff;border-radius:50%;width:8px;height:8px\"></i>Battaglie</li>']:[])]",1)
  return s
s=_battaglie(s)
# --- Rotte: ogni rotta nominata nel testo del capitolo compare sulla carta (Pietro, 19 dic)
def _rotte(s):
  import re as _r,json as _jj
  core=_jj.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/core.json'))
  CR={r['name']:r for r in core['routes'] if r.get('lines')}
  AL={'Rotta Perlemiana':'Rotta Commerciale Perlemiana','Rotta di Rimma':'Rotta Commerciale di Rimma'}
  SKIP={"L'Anello",'Sy-Y','Strada Dead','The Throat','Nightroad'}
  i=s.index('const ROUTES=')+len('const ROUTES=');R,end=_jj.JSONDecoder().raw_decode(s[i:])
  names=sorted([n for n in list(CR)+list(AL) if n not in SKIP],key=len,reverse=True)
  RX=[(n,_r.compile(r'(?<![\w])'+_r.escape(n)+r'(?![\w])')) for n in names]
  def text(sec,lg):
    b=sec.find('<div class="body"');o=sec.find('<div class="oob">',b)
    body=sec[b:o if o>0 else len(sec)]
    body=_r.sub(r'<(p|span|h2|h3|div|li)[^>]*class="[^"]*\b'+('nolg' if lg else 'lgonly')+r'\b[^"]*"[^>]*>.*?</\1>','',body,flags=_r.S)
    return _r.sub(r'\s+',' ',_r.sub(r'<[^>]+>',' ',body))
  def found(t):
    f=[]
    for n,rx in RX:
      if rx.search(t) and not any(n!=g and n in g for g in f): f.append(AL.get(n,n))
    return f
  added=0
  for m in _r.finditer(r'<section class="view" id="v-([a-z0-9-]+)"',s):
    cid=m.group(1);e=s.index('</section>',m.start());sec=s[m.start():e]
    if '<div class="body"' not in sec: continue
    fc=found(text(sec,False));fl=found(text(sec,True))
    if not fc and not fl: continue
    lm=_r.search(r"(\n '"+_r.escape(cid)+r"':\{(?:nc:1,|rgl:1,)?c:'[^\n]*?)(\},?\n)",s)
    if not lm: continue
    line=lm.group(1)
    rm=_r.search(r"\brt:\[([^\]]*)\]",line);cur=_r.findall(r"'([^']+)'",rm.group(1)) if rm else []
    newc=cur+[n for n in fc if n not in cur]
    for n in fc+fl:
      if n not in R and n in CR: R[n]={'col':CR[n].get('color','#e8c766'),'lines':CR[n]['lines']}
    newc=[n for n in newc if n in R]
    if newc!=cur:
      added+=len(newc)-len(cur)
      lst="rt:["+','.join(_jj.dumps(n,ensure_ascii=False) if "'" in n else "'"+n+"'" for n in newc)+"]"
      line=line[:rm.start()]+lst+line[rm.end():] if rm else line.replace(",lv:",","+lst+",lv:",1) if ",lv:" in line else line+","+lst
    extra=[n for n in fl if n not in newc and n in R]
    if extra:
      lg_rt=newc+extra;lst="rt:["+','.join("'"+n+"'" for n in lg_rt)+"]"
      mm=_r.search(r",lgm:\{(.*)\}$",line)
      if mm:
        inner=mm.group(1);inner=_r.sub(r"\brt:\[[^\]]*\],?","",inner).rstrip(',');inner=(inner+',' if inner else '')+lst
        line=line[:mm.start()]+",lgm:{"+inner+"}"
      else: line+=",lgm:{"+lst+"}"
    s=s[:lm.start(1)]+line+s[lm.end(1):]
  s=s[:i]+_jj.dumps(R,ensure_ascii=False,separators=(',',':'))+s[i+end:]
  print('rotte aggiunte',added)
  return s
s=_rotte(s)
# --- Rotta Corelliana e Spina Commerciale Corelliana: si allungano con la Repubblica (Pietro, 21 dic)
def _rotteprog(s):
  import re as _r,json as _jj
  from shapely.geometry import Point as _Pt
  core=_jj.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/core.json'))
  CR={r['name']:r for r in core['routes']}
  i=s.index('const ROUTES=')+len('const ROUTES=');R,end=_jj.JSONDecoder().raw_decode(s[i:])
  NAMES=['Rotta Corelliana','Spina Commerciale Corelliana']
  full={n:CR[n]['lines'][0] for n in NAMES}
  base={}
  for n in NAMES:
    e=R[n]['lines'][0][-1];F=full[n]
    base[n]=min(range(len(F)),key=lambda j:(F[j][0]-e[0])**2+(F[j][1]-e[1])**2)
  # ordine di lettura (Legends acceso) dai pager
  nxt={}
  for sm in _r.finditer(r'<section class="view" id="v-([a-z0-9-]+)"',s):
    e=s.index('</section>',sm.start());pg=_r.search(r'<div class="pager">(.*?)</div>',s[sm.start():e],_r.S)
    if not pg: continue
    links=_r.findall(r'<a class="nx( [a-z]+)?" href="#([a-z0-9-]+)"',pg.group(1))
    lg=[h for c,h in links if c.strip()=='lgonly'];pl=[h for c,h in links if c.strip()=='']
    if lg or pl: nxt[sm.group(1)]=(lg or pl)[0]
  order=[];cur='forza-mondi';seen=set()
  while cur and cur not in seen: order.append(cur);seen.add(cur);cur=nxt.get(cur)
  pos={c:i for i,c in enumerate(order)}
  maxcut={n:0 for n in NAMES}
  lines=sorted([m for m in _r.finditer(r"\n '([a-z0-9-]+)':\{(?:nc:1,|rgl:1,)?c:'[^\n]*",s) if any("'"+x+"'" in m.group(0) for x in NAMES)],key=lambda m:pos.get(m.group(1),10**6))
  for m in lines:
    cid=m.group(1);line=m.group(0)
    rep=None
    am=_r.search(r"\bar:\[([^\]]*)\]",line)
    for k in _r.findall(r"'([^']+)'",am.group(1)) if am else []:
      o=_get(k)[2]
      if o['name'].startswith('Repubblica'): rep=_geo(o);break
    if rep is None: continue
    RB=rep.buffer(20)
    newline=line
    for n in NAMES:
      if "'"+n+"'" not in line: continue
      F=full[n];last=0;out=0
      for j,(x,y) in enumerate(F):
        if RB.contains(_Pt(x,y)): last=j;out=0
        else:
          out+=1
          if out>25: break
      cut=max(base[n],last+1,maxcut[n]);maxcut[n]=cut
      key=n+'@'+cid
      R[key]={'col':R[n]['col'],'lines':[F[:cut]]}
      newline=newline.replace("'"+n+"'","'"+key+"'")
    s=s.replace(line,newline,1)
  s=s[:i]+_jj.dumps(R,ensure_ascii=False,separators=(',',':'))+s[i+end:]
  s=s.replace("<li><i style=\"background:${ROUTES[k].col};height:3px\"></i>${esc(k)}</li>","<li><i style=\"background:${ROUTES[k].col};height:3px\"></i>${esc(k.split('@')[0])}</li>")
  return s
s=_rotteprog(s)



# --- Concordato di Hapes solo da «I mondi di frontiera» (dove il testo lo racconta); prima torna alla Repubblica, o ai Sith dove la Grande Guerra lo tocca (Pietro, 21 dic)
_HPC=['restaurazione','guerre-mandaloriane','guerra-civile-jedi','purga-jedi','naboo','hydian','grande-guerra','pace-fredda','guerra-galattica','impero-eterno','terza-guerra']
_hpn=0
for _c in _HPC:
  _ks=_arkeys(_c);_hp=[k for k in _ks if _get(k)[2].get('name','').startswith('Concordato di Hapes')]
  if not _hp: continue
  _hg=None
  for _k in _hp:
    _g=_geo(_get(_k)[2]);_hg=_g if _hg is None else _hg.union(_g)
  _cand=[k for k in _ks if k not in _hp and (_get(k)[2].get('name','').startswith(('Repubblica Galattica','Impero Sith','Soggiogati')))]
  if not _cand: continue
  _best=max(_cand,key=lambda k:_geo(_get(k)[2]).buffer(3).intersection(_hg.boundary).length)
  _k2=_own(_c,_best);_o=dict(_get(_k2)[2]);_o['poly']=_rings(_geo(_o).union(_hg.buffer(0.4)).buffer(0.6).buffer(-0.6))
  _put(_k2,_o);_setar(_c,[k for k in _arkeys(_c) if k not in _hp]);_hpn+=1
  print('hapes',_c,'->',_o.get('name'))
# --- L24: il settore Tapani, conquistato da Revan, entra nell'Impero Sith di Revan (Pietro, 21 dic)
_c='guerra-civile-jedi';_ks=_arkeys(_c);_rv=[k for k in _ks if _get(k)[2].get('name')=='Impero Sith di Revan'];_tp=[k for k in _ks if _get(k)[2].get('name')=='Impero Tapani']
if _rv and _tp:
  _k2=_own(_c,_rv[0]);_o=dict(_get(_k2)[2]);_g=_geo(_o)
  for _k in _tp: _g=_g.union(_geo(_get(_k)[2]))
  _o['poly']=_rings(_g.buffer(0.6).buffer(-0.6));_put(_k2,_o);_setar(_c,[k for k in _arkeys(_c) if k not in _tp])
print('tapani in revan',len(_tp))

# --- Via Hydiana (L26): Brentaal sulla carta Legends, dove la Hydiana incrocia la Perlemiana (Pietro, 21 dic)
_m=re.search(r"(\n 'hydian':\{c:[^\n]*?lgm:\{[^\n]*?pts:\[)([^\]]*)\]",s)
if _m and "'brentaal'" not in _m.group(2): s=s[:_m.end(2)]+",'brentaal'"+s[_m.end(2):]
_m=re.search(r"(\n 'hydian':\{c:[^\n]*?lgm:\{[^\n]*?rt:\[)([^\]]*)\]",s)
if _m and 'Perlemiana' not in _m.group(2): s=s[:_m.end(2)]+",'Rotta Commerciale Perlemiana'"+s[_m.end(2):]
# --- colori delle rotte come in HOLOMAP, in tutto il sito (Pietro, 21 dic)
def _colrotte(s):
  import json as _jj
  _core=_jj.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/core.json'))
  _C={r['name']:r.get('color') for r in _core['routes']}
  _AL={'Strada Mandaloriana':'Strada Mandalorian'}
  a=s.index('const ROUTES=')+len('const ROUTES=');R,e=_jj.JSONDecoder().raw_decode(s[a:]);n=0
  for k,v in R.items():
    b=k.split('@')[0];c=_C.get(_AL.get(b,b))
    if c and v.get('col')!=c: v['col']=c;n+=1
  print('colori rotte',n,len(R))
  return s[:a]+_jj.dumps(R,ensure_ascii=False,separators=(',',':'))+s[a+e:]
s=_colrotte(s)

# --- un solo Resto imperiale e un solo Primo Ordine per carta; zone di uno stesso stato che si toccano diventano un solo territorio (Pietro, 21 dic)
_CAN={'Resto Imperiale':'Resti imperiali','Resti imperiali':'Resti imperiali','Primo Ordine':'Primo Ordine'}
_allc=re.findall(r"\n '?([a-z0-9-]+)'?:\{(?:nc:1,|rgl:1,)?c:'",s);_nm=0
for _c in _allc:
  try: _ks=_arkeys(_c)
  except Exception: continue
  _gr={}
  for _k in _ks:
    try: _n=_get(_k)[2].get('name','')
    except Exception: continue
    if _n in _CAN: _gr.setdefault(_CAN[_n],[]).append(_k)
  for _n,_g in _gr.items():
    if len(_g)<2: continue
    _gs=[_geo(_get(k)[2]) for k in _g];_big=max(range(len(_g)),key=lambda i:_gs[i].area)
    _k2=_own(_c,_g[_big]);_o=dict(_get(_k2)[2]);_u=_gs[0]
    for _x in _gs[1:]: _u=_u.union(_x)
    _o['poly']=_rings(_u.buffer(0.6).buffer(-0.6));_o['name']=_n;_put(_k2,_o)
    _setar(_c,[k for k in _arkeys(_c) if k==_k2 or k not in _g]);_nm+=1
print('stati uniti',_nm)
_fx=0
for _k in sorted(set(re.findall(r'"([^"]+)":\{"name":',s))):
  try: _o=dict(_get(_k)[2])
  except Exception: continue
  if _o.get('zona') or not isinstance(_o.get('poly'),list) or not _o['poly']: continue
  _P=_o['poly'];_R=_P if isinstance(_P[0][0],list) else [_P]
  if len(_R)<2: continue
  try:
    _g=_geo(_o);_n=_g.buffer(0.5).buffer(-0.5)
  except Exception: continue
  _r=_rings(_n)
  if len(_r)<len(_R) and abs(_n.area-_g.area)<0.01*max(_g.area,1):
    _o['poly']=_r if isinstance(_P[0][0],list) else _r[0] if len(_r)==1 else _r;_put(_k,_o);_fx+=1
print('territori fusi',_fx)
# --- Il Grande Flagello di Malachor non è più un capitolo: sta in fondo al 20 (Legends spento) e nella Restaurazione (Legends acceso) (Pietro, 21 dic)
def _via_malachor(s):
  import re as _r
  C='guerre-jedi-sith'
  k=s.index('<section class="view" id="v-'+C+'"');e=s.index('</section>',k)+len('</section>')
  if s[e:e+1]=='\n': e+=1
  s=s[:k]+s[e:]
  s=_r.sub(r",\[\d+,'[^']*','"+C+r"'\]","",s,count=1)
  s=_r.sub(r"\n '"+C+r"':\{v:[^\n]*","",s,count=1)
  s=_r.sub(r"\n '"+C+r"':\{(?:nc:1,|rgl:1,)?c:'[^\n]*","",s,count=1)
  T={'qel-droma':'naboo','restaurazione':'guerre-mandaloriane','guerre-mandaloriane':'restaurazione','naboo':'qel-droma'}
  def title(c):
    return _r.search(r"\n '"+_r.escape(c)+r"':\{v:'[^']*',p:'[^']*',n:(?:\d+|'[^']*'),t:(\"[^\"]*\"|'(?:[^'\\]|\\.)*')",s).group(1)[1:-1].replace("\\'","'")
  for sec,tg in T.items():
    a=s.index('<section class="view" id="v-'+sec+'"');b=s.index('</section>',a)
    blk=s[a:b]
    blk=_r.sub(r'href="#'+C+r'">([^<]*)<data class="cn" data-s="'+C+r'">\d*</data>(?: · Legends)?<b>[^<]*</b>',lambda m:'href="#'+tg+'">'+m.group(1)+'<data class="cn" data-s="'+tg+'"></data><b>'+title(tg)+'</b>',blk)
    s=s[:a]+blk+s[b:]
  s=_r.sub(r"\n '"+C+r"':\{\"tanis\"[^\n]*","",s,count=1)
  s=_r.sub(r"\n '"+C+r"':\[\[[^\n]*","",s,count=1)
  _rb='["star-wars-rebels-271", "Star Wars Rebels – Stagione 2", "serie · il tempio di Malachor e i Jedi e i Sith pietrificati"]'
  for _c in ('qel-droma','restaurazione'):
    m=_r.search(r"\n '"+_c+r"':\[(\[[^\n]*)\],?",s)
    if m and 'star-wars-rebels-271' not in m.group(0):
      s=s[:m.start(1)]+_rb+', '+s[m.start(1):]
    elif not m:
      a=s.index('const WATCH={')+len('const WATCH={')
      s=s[:a]+"\n '"+_c+"':["+_rb+"],"+s[a:]
  s=s.replace('"guerre-jedi-sith", "Il Grande Flagello di Malachor"]','"qel-droma", "La Grande Guerra Sith"]')
  return s
s=_via_malachor(s)
