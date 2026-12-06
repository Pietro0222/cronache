# Volume III (La Caduta della Repubblica): eseguito da build_unita.py dopo build_v2.
import json as _j, re as _r, os as _o
_V3='/home/claude/build/v3'
PARTI3=_j.load(open(_V3+'/parti.json'))
_ERA3='#3B6FE0'

def _load3(sl):
    t=open(f'{_V3}/cap/{sl}.html').read()
    m=_r.match(r'<!--json\n(.*?)\n-->\n',t,_r.S); meta=_j.loads(m.group(1)); body=t[m.end():].rstrip()
    lg=_r.search(r'<!--lgsrc:(.*?)-->',body)
    if lg: meta['lgsrc']=[tuple(p.strip().split('|')) for p in lg.group(1).split(';') if p.strip()]; body=_r.sub(r'<!--lgsrc:.*?-->\n?','',body)
    return meta,body

_seq3=[];_num3={};_n3=0;_ext3={}
for _PP in PARTI3:
    for it in _PP['ch']:
        _n3+=1
        sl=it.get('slug')
        if sl and _o.path.exists(f'{_V3}/cap/{sl}.html'): _seq3.append((sl,_PP['n'])); _num3[sl]=_n3
        elif sl: _ext3[sl]=(_PP['n'],_n3)   # capitoli già nel sito (es. ordine-66)
_M3={sl:_load3(sl) for sl,_ in _seq3}

_last2=_seq[-1][0] if _seq else None
def _pg3(i):
    if i==0:
        pv=f'<a href="#{_last2}">Volume II · Capitolo <data class="cn" data-s="{_last2}"></data><b>{_M[_last2][0]["title"]}</b></a>' if _last2 else '<span>Volume II</span>'
    else:
        p=_seq3[i-1][0]; pv=f'<a href="#{p}">Capitolo <data class="cn" data-s="{p}"></data><b>{_M3[p][0]["title"]}</b></a>'
    if i+1<len(_seq3):
        q=_seq3[i+1][0]; nx=f'<a class="nx" href="#{q}">Capitolo <data class="cn" data-s="{q}"></data><b>{_M3[q][0]["title"]}</b></a>'
    else: nx='<span class="nx">In preparazione<b>I capitoli successivi</b></span>'
    return pv+'\n      '+nx

_secs3=[]
for i,(sl,pn) in enumerate(_seq3):
    meta,body=_M3[sl]
    w=len(_r.sub(r'<[^>]+>',' ',body).split()); mins=max(2,round(w/200))
    kl=f'Volume III · Parte {pn} · Capitolo <data class="cn" data-s="{sl}">{_num3[sl]}</data>'
    sec=chap(sl,kl,meta['title'],meta['pres'],meta['data'],meta['luogo'],mins,body,[],[tuple(x) for x in meta['src']],_pg3(i),False,_ERA3,meta.get('datalink'))
    if meta.get('lgsrc'):
        j=sec.index('    <div class="pager">'); k=sec.rindex('</div>',0,j)
        sec=sec[:k]+'<div class="lgsrc lgonly">\n      <h3>Fonte Legends</h3>\n      <p class="src">Le parti in verde si basano su Wookieepedia (Legends): '+src(meta['lgsrc'])+' (CC BY-SA 3.0).</p>\n      </div>\n    '+sec[k:]
    sec=sec.replace('href="TL#','href="'+'https://cambusadelfalcon.it/timeline/cronologia-star-wars.html#')
    _secs3.append(sec)
if _secs3:
    # ultimo capitolo del Volume II -> primo del Volume III
    f0=_seq3[0][0]
    s=s.replace('<span class="nx">In preparazione<b>I capitoli successivi</b></span>',
                f'<a class="nx" href="#{f0}">Volume III · Capitolo <data class="cn" data-s="{f0}">1</data><b>{_M3[f0][0]["title"]}</b></a>',1)
    _a=s.index('<section class="view" id="v-ordine-66"')
    s=s[:_a]+'\n'.join(_secs3)+'\n'+s[_a:]

# VOLS
_a=s.index("\n {id:'caduta'"); _b=s.index("\n {id:'impero'")
_parts=[];_k=0
for _PP in PARTI3:
    it=[]
    for c in _PP['ch']:
        _k+=1
        if c.get('slug') in _M3: it.append(f"[{_k},{_M3[c['slug']][0]['title']!r},'{c['slug']}']")
        elif c.get('slug'): it.append(f"[{_k},{c['t']!r},'{c['slug']}']")
        else: it.append(f"[{_k},{c['t']!r}]")
    _parts.append("\n  {n:'%s',t:%r,a:%r,ch:[%s]}"%(_PP['n'],_PP['t'],_PP['a'],','.join(it)))
s=s[:_a]+"\n {id:'caduta',n:'III',t:'La Caduta della Repubblica',a:'100 – 19 BBY',c:'%s',parts:["%_ERA3+','.join(_parts)+"]},"+s[_b:]

# CH
_a=s.index('const CH={'); _b=s.index('\n};',_a); _cb=s[_a:_b]
for sl,(pn,n) in _ext3.items():
    _cb=_r.sub(r"(\n '?%s'?:\{v:'caduta',p:)'[^']*',n:\d+"%_r.escape(sl),lambda m:m.group(1)+f"'{pn}',n:{n}",_cb)
_cb=_cb.replace('const CH={','const CH={'+''.join(f"\n '{sl}':{{v:'caduta',p:'{pn}',n:{_num3[sl]},t:{_M3[sl][0]['title']!r}}}," for sl,pn in _seq3),1)
s=s[:_a]+_cb+s[_b:]
for sl,(pn,n) in _ext3.items():
    s=_r.sub(r'(Volume III · Parte )[IVX]+( · Capitolo <data class="cn" data-s="%s">)\d+'%_r.escape(sl),lambda m:m.group(1)+pn+m.group(2)+str(n),s)

# NOTE
_a=s.index('const NOTE={'); _b=s.index('\n};',_a); _nb=s[_a:_b]
_nb=_nb.replace('const NOTE={','const NOTE={'+''.join(f"\n '{sl}':"+_j.dumps(_M3[sl][0].get('notes',{}),ensure_ascii=False)+',' for sl,_ in _seq3),1)
s=s[:_a]+_nb+s[_b:]

# AREAS: Repubblica prima della secessione (unione di Repubblica, Confederazione, settori contesi e neutrali della carta delle Guerre dei Cloni) e Spazio Hutt
_AK3={}
# le aree canon (Repubblica prima della secessione, Guerre dei Cloni, Spazio Hutt) vengono da holo_areas, già inserite da build_v2

# MAPS
_a=s.index('const MAPS={'); _b=s.index('\n};',_a); _mb=s[_a:_b]
_add=''
for sl,_ in _seq3:
    mp=_M3[sl][0]['map']
    _ph3='2' if _r.search(r'(^|[^0-9])19 BBY',_M3[sl][0].get('data','')) else '1'
    def _exp3(m,_ph3=_ph3):
        ks=_r.findall(r"'([^']+)'",m.group(1)); out=[]
        if 'prerep' in ks: out+=['prerep','cw1h']
        if 'cwrep' in ks: out+=[f'cw{_ph3}{q}' for q in 'rnxch']
        if 'gcw' in ks: out+=['gcw1e','gcw1h']
        out+=[x for x in ks if x not in ('prerep','prehutt','cwrep','cwcis','cwx','gcw')]
        return 'ar:['+','.join(repr(x) for x in out)+']'
    mp=_r.sub(r"ar:\[([^\]]*)\]",_exp3,mp)
    for x in _r.findall(r"rt:\[([^\]]*)\]",mp):
        for _nrt in _r.findall(r"'([^']+)'",x):
            _ri=s.index('const ROUTES={')+len('const ROUTES={')
            if '"'+_nrt+'":' not in s[_ri:_ri+3000000] and _nrt in _rts:
                s=s[:_ri]+_j.dumps(_nrt,ensure_ascii=False)+':'+_j.dumps({'col':'#e8c766','lines':_rts[_nrt]['lines']},separators=(',',':'))+','+s[_ri:]
    _add+=f"\n '{sl}':{mp},"
_a=s.index('const MAPS={'); _b=s.index('\n};',_a); _mb=s[_a:_b]
_mb=_mb.replace('const MAPS={','const MAPS={'+_add,1)
s=s[:_a]+_mb+s[_b:]
for sl,_ in _seq3:
    if _M3[sl][0].get('lgpts'): s=_lgonly(s,sl,pts=_M3[sl][0]['lgpts'])
s=_r.sub(r"([\]}'0-9])lgm:\{",r"\1,lgm:{",s)
s=_r.sub(r"lgm:\{(pts:\[[^\]]*\]),\},\n",r"lgm:{\1}},\n",s)

# PL per i luoghi nuovi
_used=set(_r.findall(r'class="pl" data-p="([a-z0-9-]+)"','\n'.join(_secs3)))
for sl,_ in _seq3: _used|=set(_r.findall(r"'([a-z0-9-]+)'",_r.search(r"pts:\[([^\]]*)\]",_M3[sl][0]['map']).group(1)))
_pa=s.index('const PL={')
_have=set(_r.findall(r"'([a-z0-9-]+)':\[",s[_pa:_pa+600000]))
_miss=[k for k in sorted(_used-_have) if k in _ids2]
s=s.replace("const PL={","const PL={"+''.join(f"'{k}':[{_j.dumps(_ids2[k]['name'],ensure_ascii=False)},{_ids2[k]['x']},{_ids2[k]['y']},'hr']," for k in _miss),1)
_bad=[k for k in _used if k not in _ids2 and k not in _have]
if _bad: print('V3 luoghi non in HOLOMAP:',_bad)

# WATCH
_wf=_V3+'/watch.json'
if _o.path.exists(_wf):
    _W=_j.load(open(_wf))
    _a=s.index('const WATCH={'); _b=s.index('\n};',_a); _wb=s[_a:_b]
    for k,v in _W.items():
        _wb=_r.sub(r"\n '%s':\[[^\n]*"%_r.escape(k),'',_wb)
        _wb=_wb.replace('const WATCH={','const WATCH={'+f"\n '{k}':"+_j.dumps(v,ensure_ascii=False)+',',1)
    s=s[:_a]+_wb+s[_b:]
s=s.replace("o66:{hu:1,c:'coruscant'","o66:{hu:1,ar:['cw2r','cw2n','cw2x','cw2c','cw2h'],c:'coruscant'",1)
s=s.replace("Questo volume segue la sua caduta in quattro parti: la lenta crisi delle istituzioni, la secessione di migliaia di sistemi, la guerra che ne seguì e la notte in cui tutto finì, con la nascita dell\\'Impero.","Questo volume segue la sua caduta in sei parti: la lenta crisi delle istituzioni, il ritorno dei Sith a Naboo, la secessione di migliaia di sistemi, la guerra che ne seguì, la notte in cui tutto finì con la nascita dell\\'Impero, e i primi mesi di una galassia nell\\'ombra.",1)
print('V3 capitoli:',len(_seq3))
_a=s.index('<section class="view" id="v-ordine-66"'); _b=s.index('</section>',_a)
_seg=s[_a:_b]
_pi=_seg.index('<div class="pager">'); _pj=_seg.index('</div>',_pi)
_sl=[c.get('slug') for _PP in PARTI3 for c in _PP['ch']]; _ix=_sl.index('ordine-66')
_pv,_nx=_sl[_ix-1],_sl[_ix+1]
_t=lambda x:_M3[x][0]['title'] if x in _M3 else x
_seg=_seg[:_pi]+f'<div class="pager">\n      <a href="#{_pv}">Capitolo <data class="cn" data-s="{_pv}"></data><b>{_t(_pv)}</b></a>\n      <a class="nx" href="#{_nx}">Capitolo <data class="cn" data-s="{_nx}"></data><b>{_t(_nx)}</b></a>\n    '+_seg[_pj:]
s=s[:_a]+_seg+s[_b:]
# i capitoli vicini a ordine-66 devono puntare a lui
for _x,_old,_cls in [(_pv,_nx,'nx'),(_nx,_pv,'')]:
    _a=s.index(f'<section class="view" id="v-{_x}"'); _b=s.index('</section>',_a); _seg=s[_a:_b]
    _o=(f'<a class="nx" href="#{_old}">' if _cls else f'<a href="#{_old}">')+f'Capitolo <data class="cn" data-s="{_old}"></data><b>{_t(_old)}</b></a>'
    _n=(f'<a class="nx" href="#ordine-66">' if _cls else '<a href="#ordine-66">')+"Capitolo <data class=\"cn\" data-s=\"ordine-66\"></data><b>L'Ordine 66</b></a>"
    if _o not in _seg: print('PAGER66 MANCA',_x)
    s=s[:_a]+_seg.replace(_o,_n,1)+s[_b:]
