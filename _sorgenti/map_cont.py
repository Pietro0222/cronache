# Continuità delle aree sulle carte: ogni area resta visibile dal primo all'ultimo capitolo
# in cui compare (in ordine di lettura), separatamente per la lettura canon e per quella Legends.
# Eseguito da build_unita.py dopo build_v3.
import re as _r
_ORD=[(sl,lg) for sl,_,_,lg in SEQ if sl!='crisi-di-jedha']+[(sl,False) for sl,_ in _seq]+[(sl,False) for sl,_ in _seq3]+[(sl,False) for sl,_ in globals().get('_seq4',[])]
_a=s.index('const MAPS={'); _b=s.index('\n};',_a); _mb=s[_a:_b]
_ai=s.index('const AREAS={'); _ae=s.index('\n};',_ai) if '\n};' in s[_ai:_ai+5000000] else len(s)
_NM={m.group(1):m.group(2).split(',')[0].strip() for m in _r.finditer(r'"?([A-Za-z0-9_-]+)"?\s*:\s*\{\s*"?name"?\s*:\s*"([^"]*)"',s[_ai:_ae])}
_ent={}
for m in _r.finditer(r"\n '?([a-z0-9-]+)'?:(\{c:[^\n]*\}),?(?=\n|$)",_mb): _ent[m.group(1)]=m
def _arr(txt,key):
    m=_r.search(key+r":\[([^\]]*)\]",txt)
    return _r.findall(r"'([^']+)'",m.group(1)) if m else None
_base={};_lg={}
for sl,m in _ent.items():
    body=m.group(2); lgm=_r.search(r"lgm:\{(.*)\}\}$",body)
    main=body[:lgm.start()] if lgm else body
    _base[sl]=_arr(main,'ar') or []
    la=_arr(lgm.group(1),'ar') if lgm else None
    _lg[sl]=la if la is not None else _base[sl]
def _span(seq,getar):
    first={};last={}
    for i,sl in enumerate(seq):
        for k in getar(sl): first.setdefault(k,i); last[k]=i
    out={}
    for i,sl in enumerate(seq):
        own=list(getar(sl))
        if 'mandcon' in own and 'mand' in own: own.remove('mand')
        names={_NM.get(k,k) for k in own}
        cand=[k for k in first if first[k]<i<last[k] and k not in own and _NM.get(k,k) not in names]
        best={}
        for k in cand: best[_NM.get(k,k)]=max(best.get(_NM.get(k,k),-1),first[k])
        out[sl]=own+[k for k in cand if first[k]==best[_NM.get(k,k)]]
    return out
_canon=[sl for sl,lg in _ORD if not lg and sl in _ent]
_leg=[sl for sl,lg in _ORD if sl in _ent]
_C=_span(_canon,lambda x:_base[x]); _L=_span(_leg,lambda x:_lg[x])
_new=_mb; _nadd=0
for sl,m in _ent.items():
    body=m.group(2)
    lgm=_r.search(r"lgm:\{(.*)\}\}$",body)
    main=body[:lgm.start()] if lgm else body[:-1]
    lgbody=lgm.group(1) if lgm else ''
    ca=_C.get(sl,_base[sl]); la=_L.get(sl,_lg[sl])
    def _set(txt,arr):
        lit='ar:['+','.join(repr(x) for x in arr)+']'
        if 'ar:[' in txt: return _r.sub(r"ar:\[[^\]]*\]",lambda m:lit,txt,count=1)
        t2=txt.rstrip().rstrip(',')
        return t2+(',' if t2 and t2[-1]!='{' else '')+lit
    if sl in _canon and ca!=_base[sl]: main=_set(main,ca); _nadd+=1
    if lgm or la!=ca:
        lgbody=_set(lgbody,la) if lgbody.strip() else 'ar:['+','.join(repr(x) for x in la)+']'
    nb=main.rstrip(',')+(',lgm:{'+lgbody+'}' if lgbody else '')+'}'
    _new=_new.replace(m.group(0),m.group(0).replace(body,nb),1)
s=s[:_a]+_new+s[_b:]
# il Volume I finisce con «La grande pace»: il capitolo successivo è il primo del Volume II
if _seq:
    _f=_seq[0][0]; _i=s.index('id="v-grande-pace"'); _j=s.index('<div class="pager">',_i); _k=s.index('</div>',_j)
    _pg=s[_j:_k]
    _pg2=_r.sub(r'<a class="nx" href="#[^"]*">.*?</a>',f'<a class="nx" href="#{_f}">Volume II · Capitolo <data class="cn" data-s="{_f}">1</data><b>{_M[_f][0]["title"]}</b></a>',_pg,flags=_r.S)
    s=s[:_j]+_pg2+s[_k:]
print('continuità aree: capitoli modificati',_nadd)
