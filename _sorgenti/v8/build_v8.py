# Volume VI (La Nuova Repubblica): eseguito da build_unita.py dopo build_v5.
import json as _j, re as _r, os as _o
_V8='/home/claude/build/v8'
PARTI8=_j.load(open(_V8+'/parti.json'))
_ERA8='#E7D9A6'

def _load8(sl):
    t=open(f'{_V8}/cap/{sl}.html').read()
    m=_r.match(r'<!--json\n(.*?)\n-->\n',t,_r.S); meta=_j.loads(m.group(1)); body=t[m.end():].rstrip()
    lg=_r.search(r'<!--lgsrc:(.*?)-->',body)
    if lg: meta['lgsrc']=[tuple(p.strip().split('|')) for p in lg.group(1).split(';') if p.strip()]; body=_r.sub(r'<!--lgsrc:.*?-->\n?','',body)
    return meta,body

_seq8=[];_num8={};_n8=0;_ext8={}
for _PP in PARTI8:
    for it in _PP['ch']:
        _n8+=1
        sl=it.get('slug')
        if sl and _o.path.exists(f'{_V8}/cap/{sl}.html'): _seq8.append((sl,_PP['n'])); _num8[sl]=_n8
        elif sl: _ext8[sl]=(_PP['n'],_n8)   # capitoli già nel sito (es. ordine-66)
_M8={sl:_load8(sl) for sl,_ in _seq8}

_last2=_seq7[-1][0] if _seq7 else None
def _pg8(i):
    if i==0:
        pv=f'<a href="#{_last2}">Volume VII · Capitolo <data class="cn" data-s="{_last2}"></data><b>{_M7[_last2][0]["title"]}</b></a>' if _last2 else '<span>Volume VII</span>'
    else:
        p=_seq8[i-1][0]; pv=f'<a href="#{p}">Capitolo <data class="cn" data-s="{p}"></data><b>{_M8[p][0]["title"]}</b></a>'
    if i+1<len(_seq8):
        q=_seq8[i+1][0]; nx=f'<a class="nx" href="#{q}">Capitolo <data class="cn" data-s="{q}"></data><b>{_M8[q][0]["title"]}</b></a>'
    else: nx='<span class="nx">In preparazione<b>I capitoli successivi</b></span>'
    return pv+'\n      '+nx

_secs8=[]
for i,(sl,pn) in enumerate(_seq8):
    meta,body=_M8[sl]
    w=len(_r.sub(r'<[^>]+>',' ',body).split()); mins=max(2,round(w/200))
    kl=f'Volume VIII · Parte {pn} · Capitolo <data class="cn" data-s="{sl}">{_num8[sl]}</data>'
    sec=chap(sl,kl,meta['title'],meta['pres'],meta['data'],meta['luogo'],mins,body,[],[tuple(x) for x in meta['src']],_pg8(i),False,_ERA8,meta.get('datalink'))
    if meta.get('lgsrc'):
        j=sec.index('    <div class="pager">'); k=sec.rindex('</div>',0,j)
        sec=sec[:k]+'<div class="lgsrc lgonly">\n      <h3>Fonte Legends</h3>\n      <p class="src">Le parti in verde si basano su Wookieepedia (Legends): '+src(meta['lgsrc'])+' (CC BY-SA 3.0).</p>\n      </div>\n    '+sec[k:]
    sec=sec.replace('href="TL#','href="'+'https://cambusadelfalcon.it/timeline/cronologia-star-wars.html#')
    _secs8.append(sec)
if _secs8:
    f0=_seq8[0][0]; l5=_seq7[-1][0]
    _a=s.index(f'<section class="view" id="v-{l5}"'); _b=s.index('</section>',_a)
    s=s[:_a]+s[_a:_b].replace('<span class="nx">In preparazione<b>I capitoli successivi</b></span>',f'<a class="nx" href="#{f0}">Volume VIII · Capitolo <data class="cn" data-s="{f0}">1</data><b>{_M8[f0][0]["title"]}</b></a>',1)+s[_b:]
    _b=s.index('</section>',_a)+len('</section>')
    s=s[:_b]+'\n'+'\n'.join(_secs8)+s[_b:]

# VOLS
_a=s.index("\n {id:'jedi'"); _b=s.index("\n];",_a)
_parts=[];_k=0
for _PP in PARTI8:
    it=[]
    for c in _PP['ch']:
        _k+=1
        if c.get('slug') in _M8: it.append(f"[{_k},{_M8[c['slug']][0]['title']!r},'{c['slug']}']")
        elif c.get('slug'): it.append(f"[{_k},{c['t']!r},'{c['slug']}']")
        else: it.append(f"[{_k},{c['t']!r}]")
    _parts.append("\n  {n:'%s',t:%r,a:%r,ch:[%s]}"%(_PP['n'],_PP['t'],_PP['a'],','.join(it)))
s=s[:_a]+"\n {id:'jedi',n:'VIII',t:'Il Nuovo Ordine Jedi',a:'Dal 35 ABY',c:'%s',parts:["%_ERA8+','.join(_parts)+"]}"+s[_b:]

# CH
_a=s.index('const CH={'); _b=s.index('\n};',_a); _cb=s[_a:_b]
for sl,(pn,n) in _ext8.items():
    _cb=_r.sub(r"(\n '?%s'?:\{v:'jedi',p:)'[^']*',n:\d+"%_r.escape(sl),lambda m:m.group(1)+f"'{pn}',n:{n}",_cb)
_cb=_cb.replace('const CH={','const CH={'+''.join(f"\n '{sl}':{{v:'jedi',p:'{pn}',n:{_num8[sl]},t:{_M8[sl][0]['title']!r}}}," for sl,pn in _seq8),1)
s=s[:_a]+_cb+s[_b:]
for sl,(pn,n) in _ext8.items():
    s=_r.sub(r'(Volume VIII · Parte )[IVX]+( · Capitolo <data class="cn" data-s="%s">)\d+'%_r.escape(sl),lambda m:m.group(1)+pn+m.group(2)+str(n),s)

# NOTE
_a=s.index('const NOTE={'); _b=s.index('\n};',_a); _nb=s[_a:_b]
_nb=_nb.replace('const NOTE={','const NOTE={'+''.join(f"\n '{sl}':"+_j.dumps(_M8[sl][0].get('notes',{}),ensure_ascii=False)+',' for sl,_ in _seq8),1)
s=s[:_a]+_nb+s[_b:]

_AR8={}
# MAPS
_a=s.index('const MAPS={'); _b=s.index('\n};',_a); _mb=s[_a:_b]
_add=''
for sl,_ in _seq8:
    mp=_M8[sl][0]['map']
    _ph8='1'
    def _exp8(m,_ph8=_ph8):
        ks=_r.findall(r"'([^']+)'",m.group(1)); out=[]
        if 'prerep' in ks: out+=['prerep','cw1h']
        if 'cwrep' in ks: out+=[f'cw{_ph8}{q}' for q in 'rnxch']
        if 'gcw' in ks: out+=['gcw1e','gcw1h']
        if 'gcw2' in ks: out+=['gcw2e','gcw2h']
        if 'nr2' in ks: out+=[q for q in ('nr2n','nr2w','nr2f','nr2h') if q in _AR8]
        if 'nr3' in ks: out+=[q for q in ('nr3h',) if q in _AR8]
        out+=[x for x in ks if x not in ('prerep','prehutt','cwrep','cwcis','cwx','gcw','gcw2','nr2','nr3')]
        return 'ar:['+','.join(repr(x) for x in out)+']'
    mp=_r.sub(r"ar:\[([^\]]*)\]",_exp8,mp)
    for x in _r.findall(r"rt:\[([^\]]*)\]",mp):
        for _nrt in _r.findall(r"'([^']+)'",x):
            _ri=s.index('const ROUTES={')+len('const ROUTES={')
            if '"'+_nrt+'":' not in s[_ri:_ri+3000000] and _nrt in _rts:
                s=s[:_ri]+_j.dumps(_nrt,ensure_ascii=False)+':'+_j.dumps({'col':'#e8c766','lines':_rts[_nrt]['lines']},separators=(',',':'))+','+s[_ri:]
    _add+=f"\n '{sl}':{mp},"
_a=s.index('const MAPS={'); _b=s.index('\n};',_a); _mb=s[_a:_b]
_mb=_mb.replace('const MAPS={','const MAPS={'+_add,1)
s=s[:_a]+_mb+s[_b:]
for sl,_ in _seq8:
    if _M8[sl][0].get('lgpts'): s=_lgonly(s,sl,pts=_M8[sl][0]['lgpts'])
s=_r.sub(r"([\]}'0-9])lgm:\{",r"\1,lgm:{",s)
s=_r.sub(r"lgm:\{(pts:\[[^\]]*\]),\},\n",r"lgm:{\1}},\n",s)

# PL per i luoghi nuovi
_used=set(_r.findall(r'class="pl" data-p="([a-z0-9-]+)"','\n'.join(_secs8)))
for sl,_ in _seq8: _used|=set(_r.findall(r"'([a-z0-9-]+)'",_r.search(r"pts:\[([^\]]*)\]",_M8[sl][0]['map']).group(1)))
_pa=s.index('const PL={')
_have=set(_r.findall(r"'([a-z0-9-]+)':\[",s[_pa:_pa+600000]))
_miss=[k for k in sorted(_used-_have) if k in _ids2]
s=s.replace("const PL={","const PL={"+''.join(f"'{k}':[{_j.dumps(_ids2[k]['name'],ensure_ascii=False)},{_ids2[k]['x']},{_ids2[k]['y']},'hr']," for k in _miss),1)
_bad=[k for k in _used if k not in _ids2 and k not in _have]
if _bad: print('V8 luoghi non in HOLOMAP:',_bad)

# WATCH
_wf8=_V8+'/watch.json'
if _o.path.exists(_wf8):
    _W8=_j.load(open(_wf8))
    _a=s.index('const WATCH={'); _b=s.index('\n};',_a); _wb=s[_a:_b]
    for k,v in _W8.items():
        _wb=_r.sub(r"\n '%s':\[[^\n]*"%_r.escape(k),'',_wb)
        _wb=_wb.replace('const WATCH={','const WATCH={'+f"\n '{k}':"+_j.dumps(v,ensure_ascii=False)+',',1)
    s=s[:_a]+_wb+s[_b:]
# INTRO del volume
if " jedi:[" not in s[s.index('const INTRO={'):s.index('const INTRO={')+200000]:
    s=s.replace('const INTRO={',"const INTRO={\n jedi:"+_j.dumps(["Con la distruzione dell'Imperatore su Exegol finiva l'ultima guerra dei Sith. La galassia, liberata dalla gente comune che si era sollevata, doveva ora ricostruire tutto: un governo, una pace, e un Ordine Jedi di cui restava una sola maestra.","Questo volume raccoglie quello che sappiamo degli anni successivi alla battaglia di Exegol. È il volume più breve delle Cronache, perché la storia di quest'epoca è ancora in gran parte da scrivere."],ensure_ascii=False)+",",1)
print('V8 capitoli:',len(_seq8))
