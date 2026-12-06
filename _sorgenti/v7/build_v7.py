# Volume VI (La Nuova Repubblica): eseguito da build_unita.py dopo build_v5.
import json as _j, re as _r, os as _o
_V7='/home/claude/build/v7'
PARTI7=_j.load(open(_V7+'/parti.json'))
_ERA7='#E33161'

def _load7(sl):
    t=open(f'{_V7}/cap/{sl}.html').read()
    m=_r.match(r'<!--json\n(.*?)\n-->\n',t,_r.S); meta=_j.loads(m.group(1)); body=t[m.end():].rstrip()
    lg=_r.search(r'<!--lgsrc:(.*?)-->',body)
    if lg: meta['lgsrc']=[tuple(p.strip().split('|')) for p in lg.group(1).split(';') if p.strip()]; body=_r.sub(r'<!--lgsrc:.*?-->\n?','',body)
    return meta,body

_seq7=[];_num7={};_n7=0;_ext7={}
for _PP in PARTI7:
    for it in _PP['ch']:
        _n7+=1
        sl=it.get('slug')
        if sl and _o.path.exists(f'{_V7}/cap/{sl}.html'): _seq7.append((sl,_PP['n'])); _num7[sl]=_n7
        elif sl: _ext7[sl]=(_PP['n'],_n7)   # capitoli già nel sito (es. ordine-66)
_M7={sl:_load7(sl) for sl,_ in _seq7}

_last2=_seq6[-1][0] if _seq6 else None
def _pg7(i):
    if i==0:
        pv=f'<a href="#{_last2}">Volume VI · Capitolo <data class="cn" data-s="{_last2}"></data><b>{_M6[_last2][0]["title"]}</b></a>' if _last2 else '<span>Volume VI</span>'
    else:
        p=_seq7[i-1][0]; pv=f'<a href="#{p}">Capitolo <data class="cn" data-s="{p}"></data><b>{_M7[p][0]["title"]}</b></a>'
    if i+1<len(_seq7):
        q=_seq7[i+1][0]; nx=f'<a class="nx" href="#{q}">Capitolo <data class="cn" data-s="{q}"></data><b>{_M7[q][0]["title"]}</b></a>'
    else: nx='<span class="nx">In preparazione<b>I capitoli successivi</b></span>'
    return pv+'\n      '+nx

_secs7=[]
for i,(sl,pn) in enumerate(_seq7):
    meta,body=_M7[sl]
    w=len(_r.sub(r'<[^>]+>',' ',body).split()); mins=max(2,round(w/200))
    kl=f'Volume VII · Parte {pn} · Capitolo <data class="cn" data-s="{sl}">{_num7[sl]}</data>'
    sec=chap(sl,kl,meta['title'],meta['pres'],meta['data'],meta['luogo'],mins,body,[],[tuple(x) for x in meta['src']],_pg7(i),False,_ERA7,meta.get('datalink'))
    if meta.get('lgsrc'):
        j=sec.index('    <div class="pager">'); k=sec.rindex('</div>',0,j)
        sec=sec[:k]+'<div class="lgsrc lgonly">\n      <h3>Fonte Legends</h3>\n      <p class="src">Le parti in verde si basano su Wookieepedia (Legends): '+src(meta['lgsrc'])+' (CC BY-SA 3.0).</p>\n      </div>\n    '+sec[k:]
    sec=sec.replace('href="TL#','href="'+'https://cambusadelfalcon.it/timeline/cronologia-star-wars.html#')
    _secs7.append(sec)
if _secs7:
    f0=_seq7[0][0]; l5=_seq6[-1][0]
    _a=s.index(f'<section class="view" id="v-{l5}"'); _b=s.index('</section>',_a)
    s=s[:_a]+s[_a:_b].replace('<span class="nx">In preparazione<b>I capitoli successivi</b></span>',f'<a class="nx" href="#{f0}">Volume VII · Capitolo <data class="cn" data-s="{f0}">1</data><b>{_M7[f0][0]["title"]}</b></a>',1)+s[_b:]
    _b=s.index('</section>',_a)+len('</section>')
    s=s[:_b]+'\n'+'\n'.join(_secs7)+s[_b:]

# VOLS
_a=s.index("\n {id:'ordine'"); _b=s.index("\n {id:'jedi'")
_parts=[];_k=0
for _PP in PARTI7:
    it=[]
    for c in _PP['ch']:
        _k+=1
        if c.get('slug') in _M7: it.append(f"[{_k},{_M7[c['slug']][0]['title']!r},'{c['slug']}']")
        elif c.get('slug'): it.append(f"[{_k},{c['t']!r},'{c['slug']}']")
        else: it.append(f"[{_k},{c['t']!r}]")
    _parts.append("\n  {n:'%s',t:%r,a:%r,ch:[%s]}"%(_PP['n'],_PP['t'],_PP['a'],','.join(it)))
s=s[:_a]+"\n {id:'ordine',n:'VII',t:"+repr("L'Ascesa del Primo Ordine")+",a:'34 – 35 ABY',c:'%s',parts:["%_ERA7+','.join(_parts)+"]},"+s[_b:]

# CH
_a=s.index('const CH={'); _b=s.index('\n};',_a); _cb=s[_a:_b]
for sl,(pn,n) in _ext7.items():
    _cb=_r.sub(r"(\n '?%s'?:\{v:'ordine',p:)'[^']*',n:\d+"%_r.escape(sl),lambda m:m.group(1)+f"'{pn}',n:{n}",_cb)
_cb=_cb.replace('const CH={','const CH={'+''.join(f"\n '{sl}':{{v:'ordine',p:'{pn}',n:{_num7[sl]},t:{_M7[sl][0]['title']!r}}}," for sl,pn in _seq7),1)
s=s[:_a]+_cb+s[_b:]
for sl,(pn,n) in _ext7.items():
    s=_r.sub(r'(Volume VII · Parte )[IVX]+( · Capitolo <data class="cn" data-s="%s">)\d+'%_r.escape(sl),lambda m:m.group(1)+pn+m.group(2)+str(n),s)

# NOTE
_a=s.index('const NOTE={'); _b=s.index('\n};',_a); _nb=s[_a:_b]
_nb=_nb.replace('const NOTE={','const NOTE={'+''.join(f"\n '{sl}':"+_j.dumps(_M7[sl][0].get('notes',{}),ensure_ascii=False)+',' for sl,_ in _seq7),1)
s=s[:_a]+_nb+s[_b:]

# AREAS: Nuova Repubblica (HOLOMAP, eras.json, fase 6–28 ABY)
import holo_areas as _ha7
_nr7=_j.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/eras.json'))['eras']['nr']
_AR7={}
for _k,_qs in ((1,'nwfh'),(2,'h')):
    for q in _qs:
        if q in _nr7['ph'][_k]:
            e=_ha7.enc_rings(_ha7.union_rings(_ha7.rings_of(_nr7['ph'][_k][q])))
            if e: _AR7[f'nr{_k+1}{q}']={'name':_nr7['names'][q],'note':'confini di HOLOMAP','col':_nr7['cols'][q],'poly':e}
_i=s.index('const AREAS={')+len('const AREAS={')
s=s[:_i]+''.join(f'"{k}":'+_j.dumps(v,ensure_ascii=False,separators=(',',':'))+',' for k,v in _AR7.items())+s[_i:]

# MAPS
_a=s.index('const MAPS={'); _b=s.index('\n};',_a); _mb=s[_a:_b]
_add=''
for sl,_ in _seq7:
    mp=_M7[sl][0]['map']
    _ph7='1'
    def _exp7(m,_ph7=_ph7):
        ks=_r.findall(r"'([^']+)'",m.group(1)); out=[]
        if 'prerep' in ks: out+=['prerep','cw1h']
        if 'cwrep' in ks: out+=[f'cw{_ph7}{q}' for q in 'rnxch']
        if 'gcw' in ks: out+=['gcw1e','gcw1h']
        if 'gcw2' in ks: out+=['gcw2e','gcw2h']
        if 'nr2' in ks: out+=[q for q in ('nr2n','nr2w','nr2f','nr2h') if q in _AR7]
        if 'nr3' in ks: out+=[q for q in ('nr3h',) if q in _AR7]
        out+=[x for x in ks if x not in ('prerep','prehutt','cwrep','cwcis','cwx','gcw','gcw2','nr2','nr3')]
        return 'ar:['+','.join(repr(x) for x in out)+']'
    mp=_r.sub(r"ar:\[([^\]]*)\]",_exp7,mp)
    for x in _r.findall(r"rt:\[([^\]]*)\]",mp):
        for _nrt in _r.findall(r"'([^']+)'",x):
            _ri=s.index('const ROUTES={')+len('const ROUTES={')
            if '"'+_nrt+'":' not in s[_ri:_ri+3000000] and _nrt in _rts:
                s=s[:_ri]+_j.dumps(_nrt,ensure_ascii=False)+':'+_j.dumps({'col':'#e8c766','lines':_rts[_nrt]['lines']},separators=(',',':'))+','+s[_ri:]
    _add+=f"\n '{sl}':{mp},"
_a=s.index('const MAPS={'); _b=s.index('\n};',_a); _mb=s[_a:_b]
_mb=_mb.replace('const MAPS={','const MAPS={'+_add,1)
s=s[:_a]+_mb+s[_b:]
for sl,_ in _seq7:
    if _M7[sl][0].get('lgpts'): s=_lgonly(s,sl,pts=_M7[sl][0]['lgpts'])
s=_r.sub(r"([\]}'0-9])lgm:\{",r"\1,lgm:{",s)
s=_r.sub(r"lgm:\{(pts:\[[^\]]*\]),\},\n",r"lgm:{\1}},\n",s)

# PL per i luoghi nuovi
_used=set(_r.findall(r'class="pl" data-p="([a-z0-9-]+)"','\n'.join(_secs7)))
for sl,_ in _seq7: _used|=set(_r.findall(r"'([a-z0-9-]+)'",_r.search(r"pts:\[([^\]]*)\]",_M7[sl][0]['map']).group(1)))
_pa=s.index('const PL={')
_have=set(_r.findall(r"'([a-z0-9-]+)':\[",s[_pa:_pa+600000]))
_miss=[k for k in sorted(_used-_have) if k in _ids2]
s=s.replace("const PL={","const PL={"+''.join(f"'{k}':[{_j.dumps(_ids2[k]['name'],ensure_ascii=False)},{_ids2[k]['x']},{_ids2[k]['y']},'hr']," for k in _miss),1)
_bad=[k for k in _used if k not in _ids2 and k not in _have]
if _bad: print('V7 luoghi non in HOLOMAP:',_bad)

# WATCH
_wf7=_V7+'/watch.json'
if _o.path.exists(_wf7):
    _W7=_j.load(open(_wf7))
    _a=s.index('const WATCH={'); _b=s.index('\n};',_a); _wb=s[_a:_b]
    for k,v in _W7.items():
        _wb=_r.sub(r"\n '%s':\[[^\n]*"%_r.escape(k),'',_wb)
        _wb=_wb.replace('const WATCH={','const WATCH={'+f"\n '{k}':"+_j.dumps(v,ensure_ascii=False)+',',1)
    s=s[:_a]+_wb+s[_b:]
# INTRO del volume
if " ordine:[" not in s[s.index('const INTRO={'):s.index('const INTRO={')+200000]:
    s=s.replace('const INTRO={',"const INTRO={\n ordine:"+_j.dumps(["In un solo giorno il Primo Ordine cancellò il governo della Nuova Repubblica, e la guerra che Leia Organa aveva previsto per anni cominciò davvero. A difendere la galassia rimase la piccola Resistenza, insieme a una rigattiera di Jakku e a un assaltatore che si era rifiutato di sparare.","Questo volume racconta l'ultima guerra fra la Resistenza e il Primo Ordine, dalla caccia a BB-8 alla battaglia di Exegol: la fine di Han, di Luke e di Leia, la caduta di Kylo Ren, il ritorno dell'Imperatore e la sua sconfitta definitiva."],ensure_ascii=False)+",",1)
print('V7 capitoli:',len(_seq7))
