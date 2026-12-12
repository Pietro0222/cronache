# Carte riviste, ripulite da isole e schegge con evo/pulizia.py (11 dicembre 2026). Carte riviste (revisione finale, dicembre 2026): le aree dei capitoli vengono da evo/evo_aree.json (generato da evo/evo_export.py).
# Una sola carta per capitolo, uguale con Legends acceso o spento (decisione di Pietro, 6 dicembre 2026).
import json,re
P='/home/claude/cronache/index.html'; s=open(P).read()
E=json.load(open('/home/claude/build/evo/evo_aree.json'))
# Volume II: niente sfumature, Repubblica e Frontiera piena come nelle tavole; via il contorno della Repubblica sovrapposto (Pietro, 11 dicembre 2026)
for _ch,_d in E.items():
    if any(_o.get('zona') for _k,_o in _d['areas']):
        _d['keep']=[]
        for _k,_o in _d['areas']:
            if _o.get('zona'):
                _o['col']=_o.get('col0','#ffd21f')
                for _x in ('zona','la','ly','col0'): _o.pop(_x,None)
# capitoli della Spada oscura: Repubblica viola come nelle altre carte (Pietro, 11 dicembre 2026)
for _ch in ['spada-oscura','sacco-tempio','caduta-coruscant']:
    for _k,_o in E.get(_ch,{}).get('areas',[]):
        if _o['name']=='Repubblica Galattica': _o['col']='#a77be6'
NEWA={}
j=s.index('const MAPS=')
for ch,d in E.items():
    k=s.find(f"\n '{ch}':{{c:",j)
    if k<0: continue
    e=s.index('\n',k+1); seg=s[k+1:e]
    keys=d['keep']+[x for x,_ in d['areas']]
    for x,ob in d['areas']: NEWA[x]=ob
    arr='['+','.join("'"+x+"'" for x in keys)+']'
    seg2=re.sub(r"(?<![a-z])ar:\[[^\]]*\]","ar:"+arr,seg,count=1)
    seg2=re.sub(r"(lgm:\{[^{}]*?),?\bar:\[[^\]]*\]",r"\1",seg2)
    seg2=seg2.replace('lgm:{,','lgm:{')
    s=s[:k+1]+seg2+s[e:]

# Sfondo delle carte: mai la forma dello Spazio Hutt nelle linee delle regioni, solo le regioni con l'Orlo Intermedio interpolato (Pietro, 12 dicembre 2026)
s=s.replace("x[0]=='hutt'?HU:x[1]<=lv","x[0]=='hutt'?false:x[1]<=lv").replace("k=='mid'&&HU?(HA?'midHA':'midH'):k","k").replace("k=='hutt'&&HA?'huttA':","")

# Volume III: dalla carta di «I ragazzi del Tempio» fino alla Minaccia fantasma nessun cambio di confini;
# Naboo occupata dalla Federazione dei Mercanti segnata come luogo nei capitoli 6 e 7 (Pietro, 12 dicembre 2026)
import re as _re
_j=s.index('const MAPS=')
_m=_re.search(r"'naboo':\[\"Naboo\",([\d.]+),([\d.]+)",s); _nx,_ny=float(_m.group(1)),float(_m.group(2))
import math as _math
NEW_NABOO={'name':'Naboo occupata dalla Federazione dei Mercanti','col':'#c8823a','poly':[[[round(_nx+32*_math.cos(a*_math.pi/12),1),round(_ny+32*_math.sin(a*_math.pi/12),1)] for a in range(24)]]}
# Volume III: ogni capitolo ha la sua carta, dall'editor delle carte (Pietro, 12 dicembre 2026); Naboo occupata nei capitoli 6 e 7
for _ch in ('caduta-blocco-naboo','caduta-battaglia-naboo'):
    _k=s.find(f"\n '{_ch}':{{c:",_j); _e=s.index('\n',_k+1)
    s=s[:_k+1]+_re.sub(r"(?<![a-z])ar:\[([^\]]*)\]",lambda m:"ar:["+m.group(1)+",'naboo_occ']",s[_k+1:_e],count=1)+s[_e:]
NEWA['naboo_occ']=NEW_NABOO
blob='Object.assign(AREAS,'+json.dumps(NEWA,separators=(',',':'),ensure_ascii=False)+');'
i=s.find('Object.assign(AREAS,'); s=s[:i]+blob+s[i:]
# capitolo 34 (L'Ordine 66): la sua carta 'o66' usa le stesse aree del capitolo ordine-66
_m=_re.search(r"\n 'ordine-66':\{c:[^\n]*?ar:\[([^\]]*)\]",s)
if _m:
    _k=s.find('o66:{hu:1,ar:[')
    if _k>=0:
        _e=s.index(']',_k+14); s=s[:_k]+'o66:{ar:['+_m.group(1)+s[_e:]
# aree non più usate da nessuna carta: fuori dal file
D=json.JSONDecoder(); spans=[]
a0=s.index('const AREAS=')+12; o,end=D.raw_decode(s[a0:]); spans.append((a0,a0+end,o))
for m in re.finditer(r'Object\.assign\(AREAS,',s):
    o,end=D.raw_decode(s[m.end():]); spans.append((m.end(),m.end()+end,o))
rest=''.join(s[b:c] for (b,c) in zip([0]+[x[1] for x in spans],[x[0] for x in spans]+[len(s)]))
used=set(re.findall(r"'([^'\n]{2,})'",rest))|set(re.findall(r'"([^"\n]{2,})"',rest))
tolti=0
for b,c,o in reversed(spans):
    o2={k:v for k,v in o.items() if k in used or (k.endswith('L') and k[:-1] in used)}
    tolti+=len(o)-len(o2)
    s=s[:b]+json.dumps(o2,separators=(',',':'),ensure_ascii=False)+s[c:]
open(P,'w').write(s); print('carte riviste',len(E),'capitoli,',len(NEWA),'aree; tolte',tolti,'aree inutilizzate')
