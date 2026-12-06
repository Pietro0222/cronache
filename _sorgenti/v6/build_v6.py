# Volume VI (La Nuova Repubblica): eseguito da build_unita.py dopo build_v5.
import json as _j, re as _r, os as _o
_V6='/home/claude/build/v6'
PARTI6=_j.load(open(_V6+'/parti.json'))
_ERA6='#58C08A'

def _load6(sl):
    t=open(f'{_V6}/cap/{sl}.html').read()
    m=_r.match(r'<!--json\n(.*?)\n-->\n',t,_r.S); meta=_j.loads(m.group(1)); body=t[m.end():].rstrip()
    lg=_r.search(r'<!--lgsrc:(.*?)-->',body)
    if lg: meta['lgsrc']=[tuple(p.strip().split('|')) for p in lg.group(1).split(';') if p.strip()]; body=_r.sub(r'<!--lgsrc:.*?-->\n?','',body)
    return meta,body

_seq6=[];_num6={};_n6=0;_ext6={}
for _PP in PARTI6:
    for it in _PP['ch']:
        _n6+=1
        sl=it.get('slug')
        if sl and _o.path.exists(f'{_V6}/cap/{sl}.html'): _seq6.append((sl,_PP['n'])); _num6[sl]=_n6
        elif sl: _ext6[sl]=(_PP['n'],_n6)   # capitoli già nel sito (es. ordine-66)
_M6={sl:_load6(sl) for sl,_ in _seq6}

_last2=_seq5[-1][0] if _seq5 else None
def _pg6(i):
    if i==0:
        pv=f'<a href="#{_last2}">Volume V · Capitolo <data class="cn" data-s="{_last2}"></data><b>{_M5[_last2][0]["title"]}</b></a>' if _last2 else '<span>Volume V</span>'
    else:
        p=_seq6[i-1][0]; pv=f'<a href="#{p}">Capitolo <data class="cn" data-s="{p}"></data><b>{_M6[p][0]["title"]}</b></a>'
    if i+1<len(_seq6):
        q=_seq6[i+1][0]; nx=f'<a class="nx" href="#{q}">Capitolo <data class="cn" data-s="{q}"></data><b>{_M6[q][0]["title"]}</b></a>'
    else: nx='<span class="nx">In preparazione<b>I capitoli successivi</b></span>'
    return pv+'\n      '+nx

_secs6=[]
for i,(sl,pn) in enumerate(_seq6):
    meta,body=_M6[sl]
    w=len(_r.sub(r'<[^>]+>',' ',body).split()); mins=max(2,round(w/200))
    kl=f'Volume VI · Parte {pn} · Capitolo <data class="cn" data-s="{sl}">{_num6[sl]}</data>'
    sec=chap(sl,kl,meta['title'],meta['pres'],meta['data'],meta['luogo'],mins,body,[],[tuple(x) for x in meta['src']],_pg6(i),False,_ERA6,meta.get('datalink'))
    if meta.get('lgsrc'):
        j=sec.index('    <div class="pager">'); k=sec.rindex('</div>',0,j)
        sec=sec[:k]+'<div class="lgsrc lgonly">\n      <h3>Fonte Legends</h3>\n      <p class="src">Le parti in verde si basano su Wookieepedia (Legends): '+src(meta['lgsrc'])+' (CC BY-SA 3.0).</p>\n      </div>\n    '+sec[k:]
    sec=sec.replace('href="TL#','href="'+'https://cambusadelfalcon.it/timeline/cronologia-star-wars.html#')
    _secs6.append(sec)
if _secs6:
    f0=_seq6[0][0]; l5=_seq5[-1][0]
    _a=s.index(f'<section class="view" id="v-{l5}"'); _b=s.index('</section>',_a)
    s=s[:_a]+s[_a:_b].replace('<span class="nx">In preparazione<b>I capitoli successivi</b></span>',f'<a class="nx" href="#{f0}">Volume VI · Capitolo <data class="cn" data-s="{f0}">1</data><b>{_M6[f0][0]["title"]}</b></a>',1)+s[_b:]
    _b=s.index('</section>',_a)+len('</section>')
    s=s[:_b]+'\n'+'\n'.join(_secs6)+s[_b:]

# VOLS
_a=s.index("\n {id:'nuova'"); _b=s.index("\n {id:'ordine'")
_parts=[];_k=0
for _PP in PARTI6:
    it=[]
    for c in _PP['ch']:
        _k+=1
        if c.get('slug') in _M6: it.append(f"[{_k},{_M6[c['slug']][0]['title']!r},'{c['slug']}']")
        elif c.get('slug'): it.append(f"[{_k},{c['t']!r},'{c['slug']}']")
        else: it.append(f"[{_k},{c['t']!r}]")
    _parts.append("\n  {n:'%s',t:%r,a:%r,ch:[%s]}"%(_PP['n'],_PP['t'],_PP['a'],','.join(it)))
s=s[:_a]+"\n {id:'nuova',n:'VI',t:'La Nuova Repubblica',a:'5 – 34 ABY',c:'%s',parts:["%_ERA6+','.join(_parts)+"]},"+s[_b:]

# CH
_a=s.index('const CH={'); _b=s.index('\n};',_a); _cb=s[_a:_b]
for sl,(pn,n) in _ext6.items():
    _cb=_r.sub(r"(\n '?%s'?:\{v:'nuova',p:)'[^']*',n:\d+"%_r.escape(sl),lambda m:m.group(1)+f"'{pn}',n:{n}",_cb)
_cb=_cb.replace('const CH={','const CH={'+''.join(f"\n '{sl}':{{v:'nuova',p:'{pn}',n:{_num6[sl]},t:{_M6[sl][0]['title']!r}}}," for sl,pn in _seq6),1)
s=s[:_a]+_cb+s[_b:]
for sl,(pn,n) in _ext6.items():
    s=_r.sub(r'(Volume VI · Parte )[IVX]+( · Capitolo <data class="cn" data-s="%s">)\d+'%_r.escape(sl),lambda m:m.group(1)+pn+m.group(2)+str(n),s)

# NOTE
_a=s.index('const NOTE={'); _b=s.index('\n};',_a); _nb=s[_a:_b]
_nb=_nb.replace('const NOTE={','const NOTE={'+''.join(f"\n '{sl}':"+_j.dumps(_M6[sl][0].get('notes',{}),ensure_ascii=False)+',' for sl,_ in _seq6),1)
s=s[:_a]+_nb+s[_b:]

# AREAS: Nuova Repubblica (HOLOMAP, eras.json, fase 6–28 ABY)
import holo_areas as _ha6
_nr=_j.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/eras.json'))['eras']['nr']
_AR6={}
for q in 'nwh':
    if q in _nr['ph'][0]:
        e=_ha6.enc_rings(_ha6.union_rings(_ha6.rings_of(_nr['ph'][0][q])))
        if e: _AR6[f'nr1{q}']={'name':_nr['names'][q],'note':'confini di HOLOMAP','col':_nr['cols'][q],'poly':e}
_i=s.index('const AREAS={')+len('const AREAS={')
s=s[:_i]+''.join(f'"{k}":'+_j.dumps(v,ensure_ascii=False,separators=(',',':'))+',' for k,v in _AR6.items())+s[_i:]

# MAPS
_a=s.index('const MAPS={'); _b=s.index('\n};',_a); _mb=s[_a:_b]
_add=''
for sl,_ in _seq6:
    mp=_M6[sl][0]['map']
    _ph6='1'
    def _exp6(m,_ph6=_ph6):
        ks=_r.findall(r"'([^']+)'",m.group(1)); out=[]
        if 'prerep' in ks: out+=['prerep','cw1h']
        if 'cwrep' in ks: out+=[f'cw{_ph6}{q}' for q in 'rnxch']
        if 'gcw' in ks: out+=['gcw1e','gcw1h']
        if 'gcw2' in ks: out+=['gcw2e','gcw2h']
        if 'nr' in ks: out+=[q for q in ('nr1n','nr1w','nr1h') if q in _AR6]
        out+=[x for x in ks if x not in ('prerep','prehutt','cwrep','cwcis','cwx','gcw','gcw2','nr')]
        return 'ar:['+','.join(repr(x) for x in out)+']'
    mp=_r.sub(r"ar:\[([^\]]*)\]",_exp6,mp)
    for x in _r.findall(r"rt:\[([^\]]*)\]",mp):
        for _nrt in _r.findall(r"'([^']+)'",x):
            _ri=s.index('const ROUTES={')+len('const ROUTES={')
            if '"'+_nrt+'":' not in s[_ri:_ri+3000000] and _nrt in _rts:
                s=s[:_ri]+_j.dumps(_nrt,ensure_ascii=False)+':'+_j.dumps({'col':'#e8c766','lines':_rts[_nrt]['lines']},separators=(',',':'))+','+s[_ri:]
    _add+=f"\n '{sl}':{mp},"
_a=s.index('const MAPS={'); _b=s.index('\n};',_a); _mb=s[_a:_b]
_mb=_mb.replace('const MAPS={','const MAPS={'+_add,1)
s=s[:_a]+_mb+s[_b:]
for sl,_ in _seq6:
    if _M6[sl][0].get('lgpts'): s=_lgonly(s,sl,pts=_M6[sl][0]['lgpts'])
s=_r.sub(r"([\]}'0-9])lgm:\{",r"\1,lgm:{",s)
s=_r.sub(r"lgm:\{(pts:\[[^\]]*\]),\},\n",r"lgm:{\1}},\n",s)

# PL per i luoghi nuovi
_used=set(_r.findall(r'class="pl" data-p="([a-z0-9-]+)"','\n'.join(_secs6)))
for sl,_ in _seq6: _used|=set(_r.findall(r"'([a-z0-9-]+)'",_r.search(r"pts:\[([^\]]*)\]",_M6[sl][0]['map']).group(1)))
_pa=s.index('const PL={')
_have=set(_r.findall(r"'([a-z0-9-]+)':\[",s[_pa:_pa+600000]))
_miss=[k for k in sorted(_used-_have) if k in _ids2]
s=s.replace("const PL={","const PL={"+''.join(f"'{k}':[{_j.dumps(_ids2[k]['name'],ensure_ascii=False)},{_ids2[k]['x']},{_ids2[k]['y']},'hr']," for k in _miss),1)
_bad=[k for k in _used if k not in _ids2 and k not in _have]
if _bad: print('V6 luoghi non in HOLOMAP:',_bad)

# WATCH
_wf6=_V6+'/watch.json'
if _o.path.exists(_wf6):
    _W6=_j.load(open(_wf6))
    _a=s.index('const WATCH={'); _b=s.index('\n};',_a); _wb=s[_a:_b]
    for k,v in _W6.items():
        _wb=_r.sub(r"\n '%s':\[[^\n]*"%_r.escape(k),'',_wb)
        _wb=_wb.replace('const WATCH={','const WATCH={'+f"\n '{k}':"+_j.dumps(v,ensure_ascii=False)+',',1)
    s=s[:_a]+_wb+s[_b:]
# INTRO del volume
if " nuova:[" not in s[s.index('const INTRO={'):s.index('const INTRO={')+200000]:
    s=s.replace('const INTRO={',"const INTRO={\n nuova:"+_j.dumps(["Con il Concordato Galattico la guerra civile finì, e la Nuova Repubblica scelse di fidarsi della pace: congedò i suoi soldati e lasciò ai singoli mondi il compito di difendersi. Nel Nucleo fu davvero l'inizio di un'epoca nuova; nell'Orlo Esterno i signori della guerra imperiali, i cartelli e i cacciatori di taglie riempirono il vuoto.","Questo volume segue i trent'anni della Nuova Repubblica: le avventure di un mandaloriano e di un trovatello, la scuola dei Jedi di Luke Skywalker, il ritorno di Thrawn e dei Sith, e la nascita segreta del Primo Ordine nelle Regioni Ignote."],ensure_ascii=False)+",",1)
print('V6 capitoli:',len(_seq6))
