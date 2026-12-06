# Volume V (L'Era della Ribellione): eseguito da build_unita.py dopo build_v4.
import json as _j, re as _r, os as _o
_V5='/home/claude/build/v5'
PARTI5=_j.load(open(_V5+'/parti.json'))
_ERA5='#E86F4B'

def _load5(sl):
    t=open(f'{_V5}/cap/{sl}.html').read()
    m=_r.match(r'<!--json\n(.*?)\n-->\n',t,_r.S); meta=_j.loads(m.group(1)); body=t[m.end():].rstrip()
    lg=_r.search(r'<!--lgsrc:(.*?)-->',body)
    if lg: meta['lgsrc']=[tuple(p.strip().split('|')) for p in lg.group(1).split(';') if p.strip()]; body=_r.sub(r'<!--lgsrc:.*?-->\n?','',body)
    return meta,body

_seq5=[];_num5={};_n5=0;_ext5={}
for _PP in PARTI5:
    for it in _PP['ch']:
        _n5+=1
        sl=it.get('slug')
        if sl and _o.path.exists(f'{_V5}/cap/{sl}.html'): _seq5.append((sl,_PP['n'])); _num5[sl]=_n5
        elif sl: _ext5[sl]=(_PP['n'],_n5)   # capitoli già nel sito (es. ordine-66)
_M5={sl:_load5(sl) for sl,_ in _seq5}

_last2=_seq4[-1][0] if _seq4 else None
def _pg5(i):
    if i==0:
        pv=f'<a href="#{_last2}">Volume IV · Capitolo <data class="cn" data-s="{_last2}"></data><b>{_M4[_last2][0]["title"]}</b></a>' if _last2 else '<span>Volume IV</span>'
    else:
        p=_seq5[i-1][0]; pv=f'<a href="#{p}">Capitolo <data class="cn" data-s="{p}"></data><b>{_M5[p][0]["title"]}</b></a>'
    if i+1<len(_seq5):
        q=_seq5[i+1][0]; nx=f'<a class="nx" href="#{q}">Capitolo <data class="cn" data-s="{q}"></data><b>{_M5[q][0]["title"]}</b></a>'
    else: nx='<span class="nx">In preparazione<b>I capitoli successivi</b></span>'
    return pv+'\n      '+nx

_secs5=[]
for i,(sl,pn) in enumerate(_seq5):
    meta,body=_M5[sl]
    w=len(_r.sub(r'<[^>]+>',' ',body).split()); mins=max(2,round(w/200))
    kl=f'Volume V · Parte {pn} · Capitolo <data class="cn" data-s="{sl}">{_num5[sl]}</data>'
    sec=chap(sl,kl,meta['title'],meta['pres'],meta['data'],meta['luogo'],mins,body,[],[tuple(x) for x in meta['src']],_pg5(i),False,_ERA5,meta.get('datalink'))
    if meta.get('lgsrc'):
        j=sec.index('    <div class="pager">'); k=sec.rindex('</div>',0,j)
        sec=sec[:k]+'<div class="lgsrc lgonly">\n      <h3>Fonte Legends</h3>\n      <p class="src">Le parti in verde si basano su Wookieepedia (Legends): '+src(meta['lgsrc'])+' (CC BY-SA 3.0).</p>\n      </div>\n    '+sec[k:]
    sec=sec.replace('href="TL#','href="'+'https://cambusadelfalcon.it/timeline/cronologia-star-wars.html#')
    _secs5.append(sec)
if _secs5:
    f0=_seq5[0][0]; l3=_seq4[-1][0]
    _a=s.index(f'<section class="view" id="v-{l3}"'); _b=s.index('</section>',_a)
    s=s[:_a]+s[_a:_b].replace('<span class="nx">In preparazione<b>I capitoli successivi</b></span>',f'<a class="nx" href="#{f0}">Volume V · Capitolo <data class="cn" data-s="{f0}">1</data><b>{_M5[f0][0]["title"]}</b></a>',1)+s[_b:]
    _a=s.index('<section class="view" id="v-ordine-66"')
    s=s[:_a]+'\n'.join(_secs5)+'\n'+s[_a:]

# VOLS
_a=s.index("\n {id:'ribellione'"); _b=s.index("\n {id:'nuova'")
_parts=[];_k=0
for _PP in PARTI5:
    it=[]
    for c in _PP['ch']:
        _k+=1
        if c.get('slug') in _M5: it.append(f"[{_k},{_M5[c['slug']][0]['title']!r},'{c['slug']}']")
        elif c.get('slug'): it.append(f"[{_k},{c['t']!r},'{c['slug']}']")
        else: it.append(f"[{_k},{c['t']!r}]")
    _parts.append("\n  {n:'%s',t:%r,a:%r,ch:[%s]}"%(_PP['n'],_PP['t'],_PP['a'],','.join(it)))
s=s.replace("{id:'nuova',n:'VI',t:'La Nuova Repubblica',a:'4 – 34 ABY'","{id:'nuova',n:'VI',t:'La Nuova Repubblica',a:'5 – 34 ABY'")
s=s[:_a]+"\n {id:'ribellione',n:'V',t:"+repr("L'Era della Ribellione")+",a:'0 – 5 ABY',c:'%s',parts:["%_ERA5+','.join(_parts)+"]},"+s[_b:]

# CH
_a=s.index('const CH={'); _b=s.index('\n};',_a); _cb=s[_a:_b]
for sl,(pn,n) in _ext5.items():
    _cb=_r.sub(r"(\n '?%s'?:\{v:'ribellione',p:)'[^']*',n:\d+"%_r.escape(sl),lambda m:m.group(1)+f"'{pn}',n:{n}",_cb)
_cb=_cb.replace('const CH={','const CH={'+''.join(f"\n '{sl}':{{v:'ribellione',p:'{pn}',n:{_num5[sl]},t:{_M5[sl][0]['title']!r}}}," for sl,pn in _seq5),1)
s=s[:_a]+_cb+s[_b:]
for sl,(pn,n) in _ext5.items():
    s=_r.sub(r'(Volume V · Parte )[IVX]+( · Capitolo <data class="cn" data-s="%s">)\d+'%_r.escape(sl),lambda m:m.group(1)+pn+m.group(2)+str(n),s)

# NOTE
_a=s.index('const NOTE={'); _b=s.index('\n};',_a); _nb=s[_a:_b]
_nb=_nb.replace('const NOTE={','const NOTE={'+''.join(f"\n '{sl}':"+_j.dumps(_M5[sl][0].get('notes',{}),ensure_ascii=False)+',' for sl,_ in _seq5),1)
s=s[:_a]+_nb+s[_b:]

# AREAS: Repubblica prima della secessione (unione di Repubblica, Confederazione, settori contesi e neutrali della carta delle Guerre dei Cloni) e Spazio Hutt
_AK5={}
# le aree canon (Repubblica prima della secessione, Guerre dei Cloni, Spazio Hutt) vengono da holo_areas, già inserite da build_v2

# MAPS
_a=s.index('const MAPS={'); _b=s.index('\n};',_a); _mb=s[_a:_b]
_add=''
for sl,_ in _seq5:
    mp=_M5[sl][0]['map']
    _ph5='1'
    def _exp5(m,_ph5=_ph5):
        ks=_r.findall(r"'([^']+)'",m.group(1)); out=[]
        if 'prerep' in ks: out+=['prerep','cw1h']
        if 'cwrep' in ks: out+=[f'cw{_ph5}{q}' for q in 'rnxch']
        if 'gcw' in ks: out+=['gcw1e','gcw1h']
        if 'gcw2' in ks: out+=['gcw2e','gcw2h']
        out+=[x for x in ks if x not in ('prerep','prehutt','cwrep','cwcis','cwx','gcw','gcw2')]
        return 'ar:['+','.join(repr(x) for x in out)+']'
    mp=_r.sub(r"ar:\[([^\]]*)\]",_exp5,mp)
    for x in _r.findall(r"rt:\[([^\]]*)\]",mp):
        for _nrt in _r.findall(r"'([^']+)'",x):
            _ri=s.index('const ROUTES={')+len('const ROUTES={')
            if '"'+_nrt+'":' not in s[_ri:_ri+3000000] and _nrt in _rts:
                s=s[:_ri]+_j.dumps(_nrt,ensure_ascii=False)+':'+_j.dumps({'col':'#e8c766','lines':_rts[_nrt]['lines']},separators=(',',':'))+','+s[_ri:]
    _add+=f"\n '{sl}':{mp},"
_a=s.index('const MAPS={'); _b=s.index('\n};',_a); _mb=s[_a:_b]
_mb=_mb.replace('const MAPS={','const MAPS={'+_add,1)
s=s[:_a]+_mb+s[_b:]
for sl,_ in _seq5:
    if _M5[sl][0].get('lgpts'): s=_lgonly(s,sl,pts=_M5[sl][0]['lgpts'])
s=_r.sub(r"([\]}'0-9])lgm:\{",r"\1,lgm:{",s)
s=_r.sub(r"lgm:\{(pts:\[[^\]]*\]),\},\n",r"lgm:{\1}},\n",s)

# PL per i luoghi nuovi
_used=set(_r.findall(r'class="pl" data-p="([a-z0-9-]+)"','\n'.join(_secs5)))
for sl,_ in _seq5: _used|=set(_r.findall(r"'([a-z0-9-]+)'",_r.search(r"pts:\[([^\]]*)\]",_M5[sl][0]['map']).group(1)))
_pa=s.index('const PL={')
_have=set(_r.findall(r"'([a-z0-9-]+)':\[",s[_pa:_pa+600000]))
_miss=[k for k in sorted(_used-_have) if k in _ids2]
s=s.replace("const PL={","const PL={"+''.join(f"'{k}':[{_j.dumps(_ids2[k]['name'],ensure_ascii=False)},{_ids2[k]['x']},{_ids2[k]['y']},'hr']," for k in _miss),1)
_bad=[k for k in _used if k not in _ids2 and k not in _have]
if _bad: print('V5 luoghi non in HOLOMAP:',_bad)

# WATCH
_wf5=_V5+'/watch.json'
if _o.path.exists(_wf5):
    _W5=_j.load(open(_wf5))
    _a=s.index('const WATCH={'); _b=s.index('\n};',_a); _wb=s[_a:_b]
    for k,v in _W5.items():
        _wb=_r.sub(r"\n '%s':\[[^\n]*"%_r.escape(k),'',_wb)
        _wb=_wb.replace('const WATCH={','const WATCH={'+f"\n '{k}':"+_j.dumps(v,ensure_ascii=False)+',',1)
    s=s[:_a]+_wb+s[_b:]
# INTRO del volume
if " ribellione:[" not in s[s.index('const INTRO={'):s.index('const INTRO={')+200000]:
    s=s.replace('const INTRO={',"const INTRO={\n ribellione:"+_j.dumps(["La Morte Nera esplose sopra Yavin, e per la prima volta l'Impero sembrò vulnerabile. Ma una battaglia non era una guerra: per cinque anni l'Alleanza Ribelle dovette fuggire di base in base, mentre Vader cercava il pilota che aveva distrutto la stazione e scopriva che era suo figlio.","Questo volume segue la guerra civile galattica dalla battaglia di Yavin a quella di Jakku: le missioni dei ribelli, gli intrighi della malavita e della corte imperiale, la caduta dell'Imperatore su Endor e la lunga fine dell'Impero."],ensure_ascii=False)+",",1)
print('V5 capitoli:',len(_seq5))
