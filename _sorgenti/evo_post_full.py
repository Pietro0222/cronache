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
for _ch in ['caduta-cloni-difettosi','caduta-signore-oscuro','caduta-sopravvissuti','caduta-kamino-perduta']:
    for _k,_o in E.get(_ch,{}).get('areas',[]):
        if _o['name'].startswith('Regioni autonome'): _o['col']='#f2a0a4'; _o['note']="Legends: Spazio Bothan (stato cliente), Tapani (autonomia delle casate nobiliari), Egemonia di Tion (indipendenza nominale), Senex e Juvex (presenza imperiale simbolica)"
        if _o['name'].startswith('Centralit'): _o['note']="Legends: alleata dell'Impero ma di fatto indipendente, sotto Rokur Gepta"
for _ch,_d in E.items():
    for _k,_o in _d['areas']:
        if _o['name'].startswith('Ex Confederazione'):
            _o['col']='#d97b2b'; _o['pat']='#e8323c'; _o['note']='finita la guerra, i mondi separatisti si arrendono e passano all\'Impero'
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

# Legends: a fine guerra la Repubblica perde la sacca sud-ovest (Regioni Occidentali) e la sacca nord (Ciutric);
# l'Impero riprende Ciutric al 37 e le Regioni Occidentali nel 17 BBY. Con Legends acceso le carte 33-39 le mostrano (Pietro, 12 dicembre 2026)
import pickle as _pk
_LG=_pk.load(open('/home/claude/build/evo/evo_lg.pkl','rb'))
def _enc(g):
    R=[]
    for q in getattr(g,'geoms',[g]):
        if q.geom_type!='Polygon' or q.area<1.5: continue
        q=q.simplify(0.25,preserve_topology=True)
        R.append([[round(x,1),round(y,1)] for x,y in q.exterior.coords])
        for h in q.interiors: R.append([[round(x,1),round(y,1)] for x,y in h.coords])
    return R
LGAR={}
for _ch,_v in _LG.items():
    if _ch not in E: continue
    _d=E[_ch]; _keys=_d['keep']+[x for x,_ in _d['areas']]; _out=[]
    for _x,_o in _d['areas']:
        _f='rep' if _o['name'] in ('Repubblica Galattica','Impero Galattico') else 'hutt' if _o['name']=='Spazio Hutt' else 'excis' if _o['name'].startswith('Ex Confederazione') else None
        if _f and _f in _v:
            _n=_x+'_lg'; NEWA[_n]=dict(_o,poly=_enc(_v[_f])); _out.append(_n)
        else: _out.append(_x)
    _out=_d['keep']+_out
    for _i,_g in enumerate(_v['pockets']):
        _n=f'ev3_{_ch}_lgp{_i}'
        NEWA[_n]={'name':'Zone senza legge: resti separatisti e pirati','col':'#7a6aa8','pat':'#2d2440','note':'Legends: dopo la guerra resti separatisti in fuga si rifugiano qui fra pirati e schiavisti; l\'Impero ne riprende il controllo con le campagne della Riconquista dell\'Orlo','poly':_enc(_g)}
        _out.append(_n)
    LGAR[_ch]=_out
    _k=s.find(f"\n '{_ch}':{{c:",j); _e=s.index('\n',_k+1); _seg=s[_k+1:_e]
    _arr='ar:['+','.join("'"+x+"'" for x in _out)+']'
    if 'lgm:{' in _seg: _seg=_seg.replace('lgm:{','lgm:{'+_arr+',',1)
    else: _seg=_seg[:-2]+',lgm:{'+_arr+'}},'
    s=s[:_k+1]+_seg+s[_e:]

# Volume IV: l'Impero continua a crescere capitolo per capitolo fino alla forma esatta di HOLOMAP (da «La macchina dell'Impero») (Pietro, 12 dicembre 2026)
_V4=_pk.load(open('/home/claude/geo/impero_finale.pkl','rb'))
_ST=_V4['STG']
_MAP4={'impero-maschera':'37','impero-mon-cala':'37','impero-mercenari':'37','impero-tantiss':'37','impero-stardust':'37','impero-raada':'37','impero-sottomondo':'37',
 'impero-spazio-selvaggio':'wr','impero-thrawn':'wr','impero-ryloth':'wr','impero-castello':'wr','impero-olocron':'wr',
 'impero-corellia':'te','impero-fortezza':'te','impero-gorse':'te','impero-kessel':'ke','impero-kenobi':'ke','impero-koboh':'ke','impero-anni-lunghi':'an',
 **{c:'k_'+c for c in ['impero-macchina','impero-ferrix','impero-spettri','impero-malachor','impero-nozze','impero-alderaan','impero-ghorman','impero-atollon','impero-liberazione','impero-luthen','impero-jedha','impero-scarif']}}   # verso Kafrene settore per settore; Jedha da «L'eredità di Luthen» (Pietro, 13 dicembre 2026)
_SL='Legends: dopo la guerra resti separatisti in fuga si rifugiano qui fra pirati e schiavisti; l\'Impero ne riprende il controllo con le campagne della Riconquista dell\'Orlo'
_MN='convenzione delle Cronache: parte dello Spazio Hutt a ovest della Trax Tube dove convivono Impero e clan hutt'
for _k,_v in _ST.items():
    if _k not in set(_MAP4.values())|{'fin','k_impero-scarif'}: continue
    NEWA['v4e_'+_k]={'name':'Impero Galattico','col':'#e8323c','poly':_enc(_v['emp'])}
    NEWA['v4h_'+_k]={'name':'Spazio Hutt','col':'#3fd46a','poly':_enc(_v['hutt'])}
    if _v['misto'] is not None: NEWA['v4m_'+_k]={'name':'Zona mista Impero/Hutt','col':'#e8323c','pat':'#3fd46a','note':_MN,'poly':_enc(_v['misto'])}
    for _i,_g in enumerate(_v['pockets']): NEWA[f'v4p{_i}_'+_k]={'name':'Zone senza legge: resti separatisti e pirati','col':'#7a6aa8','pat':'#2d2440','note':_SL,'poly':_enc(_g)}
NEWA['holo_e']={'name':'Impero Galattico','col':'#e8323c','note':'confini di HOLOMAP','poly':_enc(_V4['HE'])}
NEWA['holo_h']={'name':'Spazio Hutt','col':'#3fd46a','note':'confini di HOLOMAP','poly':_enc(_V4['HH'])}
_j4=s.index('const MAPS=')
for _m in list(re.finditer(r"\n '(impero-[a-z0-9-]+)':\{c:[^\n]*",s[_j4:])):
    pass
_ids=re.findall(r"\n '((?:impero|ribellione)-[a-z0-9-]+)':\{c:",s[_j4:])
for _ch in _ids:
    if _ch=='impero-eterno': continue
    _k=s.find(f"\n '{_ch}':{{c:",_j4); _e=s.index('\n',_k+1); _seg=s[_k+1:_e]
    _st=_MAP4.get(_ch,'k_impero-scarif' if _ch.startswith('ribellione-') else 'fin')   # Vol. V: stessa configurazione della fine del Vol. IV (Pietro, 13 dicembre 2026)   # da «La macchina dell'Impero» in poi: Spazio Hutt di HOLOMAP, Impero senza l'anello esterno non documentato (Pietro, 13 dicembre 2026)
    def _rep(m):
        it=re.findall(r"'([^']+)'",m.group(1)); out=[]
        for x in it:
            if x.startswith('gcw1e'): out.append('v4e_'+_st if _st else 'holo_e')
            elif x=='gcw1h':
                if _st:
                    out.append('v4h_'+_st)
                    if _ST[_st]['misto'] is not None: out.append('v4m_'+_st)
                    out+= [f'v4p{i}_'+_st for i in range(len(_ST[_st]['pockets']))]
                else: out.append('holo_h')
            else: out.append(x)
        return "ar:["+','.join("'"+x+"'" for x in out)+"]"
    _seg2=re.sub(r"(?<![a-z])ar:\[([^\]]*)\]",_rep,_seg,count=1)
    s=s[:_k+1]+_seg2+s[_e:]
# Dopo Endor: la Nuova Repubblica avanza lungo le rotte dalle battaglie canon; l'Impero si riduce al Nucleo e cede Coruscant con la Concordanza; resti canon (Jakku, Gideon su Mandalore, Elsbeth su Corvus) e feudi Legends dei signori della guerra (Pietro, 13 dicembre 2026)
_NRS=_pk.load(open('/home/claude/geo/nr_stadi.pkl','rb'))
_WLN={'Zsinj':'Legends: feudo del signore della guerra Zsinj (settore Quelii), fino all\'8 ABY',
 'Teradoc':'Legends: Grande Maldrood dell\'ammiraglio Teradoc, fino all\'8 ABY',
 'Lankin':'Legends: feudo del moff Lankin nel settore Lambda, fino all\'8 ABY',
 'Prentioch':'Legends: feudo dell\'ammiraglio Prentioch nel settore Sombure, caduto nel 5 ABY',
 'Ciutric':'Legends: Egemonia di Ciutric, prima di Pestage poi di Krennel, fino al 7-8 ABY',
 'Kaine (Pentastar)':'Legends: Allineamento di Pentastar del gran moff Kaine; diventerà il cuore del Residuo Imperiale',
 'Harrsk':'Legends: Comando Zero dell\'ammiraglio Harrsk nel Nucleo Profondo'}
_EMN={'ribellione-jakku':'canon: resti dell\'Impero; la flotta si raduna a Jakku','nuova-trovatello':'canon: resti imperiali di Gideon (Mandalore) e di Morgan Elsbeth (Corvus)'}
_NRCH=[c for c in re.findall(r"\n '((?:ribellione|nuova)-[a-z0-9-]+)':\{c:",s[s.index('const MAPS='):]) if c in _NRS or c.startswith('nuova-')]
for _ch in _NRCH:
    _d=_NRS.get(_ch,_NRS['_late'])
    _new=[]
    if not _d['nr'].is_empty: NEWA['nrf_'+_ch]={'name':'Nuova Repubblica','col':'#58b4ff','poly':_enc(_d['nr'])}; _new.append('nrf_'+_ch)
    if not _d['emp'].is_empty: NEWA['nre_'+_ch]={'name':'Impero Galattico','col':'#e8323c','note':_EMN.get(_ch,''),'poly':_enc(_d['emp'])}; _new.append('nre_'+_ch)
    for _w,_g in _d['wl'].items():
        _key='nrw_'+re.sub(r'[^a-z]','',_w.lower())+'_'+_ch
        NEWA[_key]={'name':'Signori della guerra imperiali','col':'#e8323c','pat':'#6a0d12','note':_WLN[_w],'poly':_enc(_g)}; _new.append(_key)
    _new.append('v4h_k_impero-scarif')
    _k=s.find(f"\n '{_ch}':{{c:",s.index('const MAPS=')); _e=s.index('\n',_k+1); _seg=s[_k+1:_e]
    def _rep2(m):
        it=re.findall(r"'([^']+)'",m.group(1))
        keep=[x for x in it if not x.startswith(('v4e_','v4h_','v4m_','v4p','nr1n','nr1w','nr1h','auto_','holo_'))]
        return "ar:["+','.join("'"+x+"'" for x in _new+keep)+"]"
    _seg=re.sub(r"(?<![a-z])ar:\[([^\]]*)\]",_rep2,_seg,count=1)
    s=s[:_k+1]+_seg+s[_e:]

for _x,_o in list(NEWA.items()):
    if _o.get('name','').startswith('Zone senza legge'): _o['col']='#7a6aa8'; _o['pat']='#2d2440'; _o['note']=_SL

# Con Legends acceso le carte mostrano anche i sistemi citati nei paragrafi Legends sull'espansione dell'Impero (Pietro, 13 dicembre 2026)
_GAL={x[0]:(x[1],x[2]) for x in json.load(open('/home/claude/editor_carte/galassia.json'))['sistemi']}
_LGP={'caduta-nuovo-ordine':['Muunilinst','Mygeeto','Ciutric','Bomis Koori'],
 'caduta-signore-oscuro':['Vinsoth','Bimmiel','Binquaros','Vardoss','Sy Myrth','Metalorn','Diado','Trasemene','Kessel','Honoghr','Vaathkree','Farstine'],
 'impero-spazio-selvaggio':['Sagma','Sikurd','Zygerria','Nooli','Galboron','Eriadu','Kelrodo-Ai','Pendaxa','Ord Vaug','Halm','Ichtor','Fanha','Tosste','Ogoth Tiir','Bryndar'],
 'impero-corellia':['Tervissis'],'impero-anni-lunghi':['Asation'],
 'caduta-kamino-perduta':['Caamas'],'impero-maschera':['Tion','Bothawui','Tund','Cron']}
_pl0=s.index('const PL={')+10
_add=[]
def _pid(nm): return re.sub(r'[^a-z0-9]+','-',nm.lower()).strip('-')
for _ch,_ns in _LGP.items():
    _ids=[]
    for _nm in _ns:
        _id=_pid(_nm)
        if f"'{_id}':[" not in s[_pl0:_pl0+300000] and _nm in _GAL and _id not in [a for a,_ in _add]:
            _x,_y=_GAL[_nm]; _add.append((_id,f"'{_id}':[\"{_nm}\",{_x},{_y},'hr'],"))
        if f"'{_id}':[" in s[_pl0:_pl0+300000] or _nm in _GAL: _ids.append(_id)
    _k=s.find(f"\n '{_ch}':{{c:",s.index('const MAPS=')); _e=s.index('\n',_k+1); _seg=s[_k+1:_e]
    _pts=re.findall(r"'([^']+)'",re.search(r"pts:\[([^\]]*)\]",_seg).group(1))
    _all=_pts+[x for x in _ids if x not in _pts]
    _arr='pts:['+','.join("'"+x+"'" for x in _all)+']'
    if 'lgm:{' in _seg:
        _g=re.search(r"lgm:\{([^{}]*)\}",_seg)
        _in=re.sub(r"pts:\[[^\]]*\],?","",_g.group(1)).strip(',')
        _seg=_seg[:_g.start()]+'lgm:{'+_arr+(','+_in if _in else '')+'}'+_seg[_g.end():]
    else: _seg=_seg[:-2]+',lgm:{'+_arr+'}},'
    s=s[:_k+1]+_seg+s[_e:]
_pl0=s.index('const PL={')+10
s=s[:_pl0]+''.join(v for _,v in _add)+s[_pl0:]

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
        if 'ordine-66' in LGAR and 'o66:{ar:[' in s:
            _k=s.find('o66:{ar:['); _e=s.index(']',_k+9)+1
            s=s[:_e]+',lgm:{ar:['+','.join("'"+x+"'" for x in LGAR['ordine-66'])+']}'+s[_e:]
_CENTR=_enc(_pk.load(open('/home/claude/geo/centrality.pkl','rb')))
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
    for _k2,_v2 in o2.items():
        if isinstance(_v2,dict) and _v2.get('name','').startswith('Centralit'): _v2['poly']=_CENTR   # forma del settore Centrality di HOLOMAP in tutte le carte (Pietro, 13 dicembre 2026)
    tolti+=len(o)-len(o2)
    s=s[:b]+json.dumps(o2,separators=(',',':'),ensure_ascii=False)+s[c:]
open(P,'w').write(s); print('carte riviste',len(E),'capitoli,',len(NEWA),'aree; tolte',tolti,'aree inutilizzate')
