# Volume II (Alta Repubblica): eseguito da build_unita.py prima della scrittura finale.
# Usa s (html), gen.chap, gen.src. Capitoli in /home/claude/build/v2/cap/<slug>.html
import json as _j, re as _r, os as _o
_V2='/home/claude/build/v2'
PARTI2=_j.load(open(_V2+'/parti.json'))
_core=_j.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/core.json'))
_ids2={x['id']:x for x in _core['systems']}
_rts={x['name']:x for x in _core['routes']}

def _load(sl):
    t=open(f'{_V2}/cap/{sl}.html').read()
    m=_r.match(r'<!--json\n(.*?)\n-->\n',t,_r.S); meta=_j.loads(m.group(1)); body=t[m.end():].rstrip()
    lg=_r.search(r'<!--lgsrc:(.*?)-->',body)
    if lg: meta['lgsrc']=[tuple(p.strip().split('|')) for p in lg.group(1).split(';') if p.strip()]; body=_r.sub(r'<!--lgsrc:.*?-->\n?','',body)
    return meta,body

# sequenza dei capitoli scritti
_seq=[];_num={};_n=0
for _PP in PARTI2:
    for it in _PP["ch"]:
        _n+=1
        if it.get('slug') and _o.path.exists(f"{_V2}/cap/{it['slug']}.html"): _seq.append((it["slug"],_PP["n"])); _num[it['slug']]=_n
_M={sl:_load(sl) for sl,_ in _seq}

# rimuove la vecchia sezione prototipo
_a=s.index('<section class="view" id="v-crisi-di-jedha"'); _b=s.index('</section>',_a)+len('</section>')
s=s[:_a]+'@@V2@@'+s[_b:]

def _pg(i):
    sl,pn=_seq[i]
    if i==0: pv='<a href="#grande-pace">Volume I · Capitolo <data class="cn" data-s="grande-pace"></data><b>La Grande Pace</b></a>'
    else:
        p=_seq[i-1][0]; pv=f'<a href="#{p}">Capitolo <data class="cn" data-s="{p}"></data><b>{_M[p][0]["title"]}</b></a>'
    if i+1<len(_seq):
        q=_seq[i+1][0]; nx=f'<a class="nx" href="#{q}">Capitolo <data class="cn" data-s="{q}"></data><b>{_M[q][0]["title"]}</b></a>'
    else: nx='<span class="nx">In preparazione<b>I capitoli successivi</b></span>'
    return pv+'\n      '+nx

_secs=[]
for i,(sl,pn) in enumerate(_seq):
    meta,body=_M[sl]
    w=len(_r.sub(r'<[^>]+>',' ',body).split()); mins=max(2,round(w/200))
    kl=f'Volume II · Parte {pn} · Capitolo <data class="cn" data-s="{sl}">{_num[sl]}</data>'
    sec=chap(sl,kl,meta['title'],meta['pres'],meta['data'],meta['luogo'],mins,body,[],[tuple(x) for x in meta['src']],_pg(i),False,'#F0C05A',meta.get('datalink'))
    if meta.get('lgsrc'):
        j=sec.index('    <div class="pager">'); k=sec.rindex('</div>',0,j)
        sec=sec[:k]+'<div class="lgsrc lgonly">\n      <h3>Fonte Legends</h3>\n      <p class="src">Le parti in verde si basano su Wookieepedia (Legends): '+src(meta['lgsrc'])+' (CC BY-SA 3.0).</p>\n      </div>\n    '+sec[k:]
    sec=sec.replace('href="TL#','href="'+'https://cambusadelfalcon.it/timeline/cronologia-star-wars.html#')
    _secs.append(sec)
s=s.replace('@@V2@@','\n'.join(_secs))
# pager dell'ultimo capitolo del Volume I
if _seq:
    f0=_seq[0][0]
    s=s.replace('<a class="nx" href="#crisi-di-jedha">Volume II · Capitolo <data class="cn" data-s="crisi-di-jedha">4</data><b>La crisi di Jedha</b></a>',
                f'<a class="nx" href="#{f0}">Volume II · Capitolo <data class="cn" data-s="{f0}">1</data><b>{_M[f0][0]["title"]}</b></a>')

# VOLS
_a=s.index("\n {id:'alta'"); _b=s.index("\n {id:'caduta'")
_parts=[]
_k=0
for _PP in PARTI2:
    it=[]
    for c in _PP['ch']:
        _k+=1
        if c.get('slug') in _M: it.append(f"[{_k},{_M[c['slug']][0]['title']!r},'{c['slug']}']")
        else: it.append(f"[{_k},{c['t']!r}]")
    _parts.append("\n  {n:'%s',t:%r,a:%r,ch:[%s]}"%(_PP['n'],_PP['t'],_PP['a'],','.join(it)))
s=s[:_a]+"\n {id:'alta',n:'II',t:\"L'Alta Repubblica\",a:'c. 500 – 100 BBY',c:'#F0C05A',parts:["+','.join(_parts)+"]},"+s[_b:]

# CH
_a=s.index('const CH={'); _b=s.index('\n};',_a); _cb=s[_a:_b]
_cb=_r.sub(r"\n '[^']+':\{v:'alta'[^\n]*",'',_cb)
_cb=_cb.replace('const CH={','const CH={'+''.join(f"\n '{sl}':{{v:'alta',p:'{pn}',n:{_num[sl]},t:{_M[sl][0]['title']!r}}}," for sl,pn in _seq),1)
s=s[:_a]+_cb+s[_b:]

# NOTE
_a=s.index('const NOTE={'); _b=s.index('\n};',_a); _nb=s[_a:_b]
_nb=_r.sub(r"\n 'crisi-di-jedha':\{\n.*?\n \},",'',_nb,flags=_r.S)
_nb=_nb.replace('const NOTE={','const NOTE={'+''.join(f"\n '{sl}':"+_j.dumps(_M[sl][0].get('notes',{}),ensure_ascii=False)+',' for sl,_ in _seq),1)
s=s[:_a]+_nb+s[_b:]

# AREAS dell'Alta Repubblica (da HOLOMAP, eras.json)
_e=_j.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/eras.json'))['eras']
_hr=[x for x in _e.values() if isinstance(x,dict) and x.get('name')=='Alta Repubblica'][0]
def _simp(poly,d=4.0):
    out=[poly[0]]
    for p in poly[1:]:
        if (p[0]-out[-1][0])**2+(p[1]-out[-1][1])**2>=d*d: out.append(p)
    return [[round(x,1),round(y,1)] for x,y in out]
def _polys(mp):
    return [pg[0] for pg in mp['polys']] if isinstance(mp,dict) else []
_AR={}
def _addar(key,name,col,polys,minpts=6):
    try:
        from shapely.geometry import Polygon as _Pg
        from shapely.ops import unary_union as _uu
        _g=_uu([_Pg(p).buffer(1.5) for p in polys if len(p)>=3]).buffer(-1.5)
        polys=[[list(c) for c in x.exterior.coords] for x in (_g.geoms if hasattr(_g,'geoms') else [_g]) if x.area>40]
    except Exception as _ex: print('merge fallito',key,_ex)
    k=0
    for pg in sorted(polys,key=len,reverse=True):
        sp=_simp(pg)
        if len(sp)<minpts: continue
        _AR[f'{key}{"" if k==0 else k}']={'name':name,'note':'confini stimati','col':col,'poly':sp}; k+=1
    return [f'{key}{"" if i==0 else i}' for i in range(k)]
_ph0=_hr['rep']['ph'][0]
_AK={}
_AK['hrrep']=_addar('hrrep','Repubblica Galattica',_hr['hrCol'],_polys(_ph0['y']))
_AK['hrfr']=_addar('hrfr','Frontiera Galattica',_hr['frCol'],_polys(_ph0['f']),8)
_AK['hrann']=_addar('hrann','Annessi alla Repubblica',_hr['cols']['a'],_polys(_ph0['a']))
_AK['hrhutt']=_addar('hrhutt','Spazio Hutt',_hr['cols']['h'],_polys(_ph0['h']))
for _i,_bk in enumerate(_hr['oz']['blocks']):
    _AK[f'oz{_bk["k"]}']=_addar(f'oz{_bk["k"]}','Zona di Occlusione, '+_bk['year'],_bk['color'],[pg[0] for pg in _bk['polys']])
_i=s.index('const AREAS={')+len('const AREAS={')
s=s[:_i]+''.join(f'"{k}":'+_j.dumps(v,ensure_ascii=False,separators=(',',':'))+',' for k,v in _AR.items())+s[_i:]

# MAPS (la chiave è lo slug; ar con chiavi di gruppo espanse)
_a=s.index('const MAPS={'); _b=s.index('\n};',_a); _mb=s[_a:_b]
_mb=_r.sub(r"\n jedha:\{c:'jedha'[^\n]*",'',_mb)
_need_rt=set()
_add=''
for sl,_ in _seq:
    mp=_M[sl][0]['map']
    def _exp(m):
        ks=_r.findall(r"'([^']+)'",m.group(1)); out=[]
        for x in ks: out+= _AK.get(x,[x])
        return 'ar:['+','.join(repr(x) for x in out)+']'
    mp=_r.sub(r"ar:\[([^\]]*)\]",_exp,mp)
    for x in _r.findall(r"rt:\[([^\]]*)\]",mp):
        _need_rt|=set(_r.findall(r"'([^']+)'",x))
    _add+=f"\n '{sl}':{mp},"
_mb=_mb.replace('const MAPS={','const MAPS={'+_add,1)
s=s[:_a]+_mb+s[_b:]
# ROUTES mancanti
_ri=s.index('const ROUTES={')+len('const ROUTES={')
for _nrt in _need_rt:
    if '"'+_nrt+'":' not in s[_ri:_ri+3000000] and _nrt in _rts:
        s=s[:_ri]+_j.dumps(_nrt,ensure_ascii=False)+':'+_j.dumps({'col':'#e8c766','lines':_rts[_nrt]['lines']},separators=(',',':'))+','+s[_ri:]

# luoghi assenti in HOLOMAP, posti nel loro sistema (stesso quadrante della griglia)
_EXTRA={'eronoh':("E'ronoh",'eiram',3,-3),'gloam':('Gloam','aubadas',3,3),'wevo':('Wevo','haileap',-3,3)}
for _k,(_nm,_ref,_dx,_dy) in _EXTRA.items():
    if _ref in _ids2: _ids2[_k]={'name':_nm,'x':round(_ids2[_ref]['x']+_dx,2),'y':round(_ids2[_ref]['y']+_dy,2)}
s=s.replace("t:'Prologo',a:'Prima della Repubblica'","t:'Prologo',a:'Le origini della galassia e le prime civiltà'")
# introduzione del prologo: una versione canon e una Legends
_oi="prologo:['Prima della Repubblica e prima dei Jedi la galassia aveva già avuto padroni, guerre e imperi. Le fonti canoniche ne tacciono; le fonti Legends ne conservano frammenti.','Questo prologo raccoglie quei frammenti, dalla guerra che decise il destino di Coruscant alla caduta dell\\'ultimo grande impero prima della Repubblica.']"
_ni="prologo:[{c:'Prima della Repubblica e prima dei Jedi la galassia aveva già una lunga storia: mondi in cui la Forza era più forte che altrove, popoli scomparsi, i primi viaggi fra le stelle. Di quei tempi restano pochi frammenti.',l:'Prima della Repubblica e prima dei Jedi la galassia aveva già avuto padroni, guerre e imperi. Le fonti canoniche ne conservano pochi frammenti; le fonti Legends ne raccontano molto di più.'},{c:'Questo prologo li raccoglie, dalla nascita dei mondi della Forza alle prime rotte che avrebbero unito la galassia.',l:'Questo prologo li raccoglie, dalla guerra che decise il destino di Coruscant alla caduta dell\\'ultimo grande impero prima della Repubblica.'}]"
if _oi in s: s=s.replace(_oi,_ni,1)
else: print('INTRO prologo non trovato')
s=s.replace("INTRO[v.id]||[]).map(t=>`<p class=\"lead\">${esc(t)}</p>`)","INTRO[v.id]||[]).map(t=>typeof t==='string'?`<p class=\"lead\">${esc(t)}</p>`:`<p class=\"lead nolg\">${esc(t.c)}</p><p class=\"lead lgonly\">${esc(t.l)}</p>`)")
# PL per i luoghi nuovi
_used=set(_r.findall(r'class="pl" data-p="([a-z0-9-]+)"','\n'.join(_secs)))
for sl,_ in _seq: _used|=set(_r.findall(r"'([a-z0-9-]+)'",_r.search(r"pts:\[([^\]]*)\]",_M[sl][0]['map']).group(1)))
_pa=s.index('const PL={'); _pb=s.index('\n};',_pa) if '\n};' in s[_pa:_pa+2000000] else None
_have=set(_r.findall(r"'([a-z0-9-]+)':\[",s[_pa:_pa+600000]))
_miss=[k for k in sorted(_used-_have) if k in _ids2]
s=s.replace("const PL={","const PL={"+''.join(f"'{k}':[{_j.dumps(_ids2[k]['name'],ensure_ascii=False)},{_ids2[k]['x']},{_ids2[k]['y']},'hr']," for k in _miss),1)
_bad=[k for k in _used if k not in _ids2]
if _bad: print('V2 luoghi non in HOLOMAP:',_bad)

# WATCH
_wf=_V2+'/watch.json'
if _o.path.exists(_wf):
    _W=_j.load(open(_wf))
    _a=s.index('const WATCH={'); _b=s.index('\n};',_a); _wb=s[_a:_b]
    for k,v in _W.items():
        _wb=_r.sub(r"\n '%s':\[[^\n]*"%_r.escape(k),'',_wb)
        _wb=_wb.replace('const WATCH={','const WATCH={'+f"\n '{k}':"+_j.dumps(v,ensure_ascii=False)+',',1)
    s=s[:_a]+_wb+s[_b:]
_js_old="map(w=>`<li><a href=\"${TL}#opera-${w[0]}\" target=\"_blank\" rel=\"noopener\">${esc(w[1])}</a></li>`)"
_js_new="map(w=>w[0]?`<li><a href=\"${TL}#opera-${w[0]}\" target=\"_blank\" rel=\"noopener\">${esc(w[1])}</a></li>`:`<li>${esc(w[1])}${w[2]?' <span class=\"wnote\">· '+esc(w[2])+'</span>':''}</li>`)"
if _js_old in s: s=s.replace(_js_old,_js_new)
else: print('WATCH JS non trovato')
for sl,_ in _seq:
    if _M[sl][0].get('lgpts'): s=_lgonly(s,sl,pts=_M[sl][0]['lgpts'])
s=_r.sub(r"([\]}'0-9])lgm:\{",r"\1,lgm:{",s)
s=_r.sub(r"lgm:\{(pts:\[[^\]]*\]),\},\n",r"lgm:{\1}},\n",s)
exec(open(_V2+'/tline.py').read())
print('V2 capitoli:',len(_seq))
