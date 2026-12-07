# Ricalco dei confini Legends dalle carte di The Essential Atlas (segmentazione dei colori + registrazione su HOLOMAP)
import cv2,numpy as np,json,pickle,sys
from shapely.geometry import Polygon,MultiPolygon
from shapely.ops import unary_union
sys.path.insert(0,'/home/claude/build/atlas/seg'); from reg import fit
SEG='/home/claude/build/atlas/seg/'
GSW={'coruscant':(390,712),'ryloth':(958,1350),'ossus':(983,447),'nal-hutta':(985,887),'sullust':(515,1366),'corellia':(521,872),'dantooine':(391,241),'mandalore':(697,484),'iridonia':(293,462),'elrood':(517,1555)}
ER={'coruscant':(497,248),'duro':(548,398),'ossus':(850,104),'devaron':(557,440),'allanteen':(667,458),'nouane':(602,163),'abhean':(796,140),'varl':(887,338)}
Mg,_=fit(GSW); sys.path.insert(0,'/home/claude/build/atlas'); from tps import fwd as _tf; Tg=_tf('gsw'); Me,_=fit(ER); Te=_tf('er'); Mn=pickle.load(open('/home/claude/build/atlas/M_nsw.pkl','rb')); Tn=_tf('nsw')
def toG(A):  # pixel di un'altra carta della stessa serie -> pixel della Grande Guerra Sith
    return lambda p: (A@np.array([p[0],p[1],1.0]))
def chaikin(c,n=3):
    c=list(c)
    for _ in range(n):
        o=[]
        for i in range(len(c)-1):
            (x0,y0),(x1,y1)=c[i],c[i+1]
            o+=[(0.75*x0+0.25*x1,0.75*y0+0.25*y1),(0.25*x0+0.75*x1,0.25*y0+0.75*y1)]
        c=o+[o[0]]
    return c
def geom(mask,M,pre=None,minarea=400,eps=1.2):
    m=cv2.imread(SEG+mask,0) if isinstance(mask,str) else mask
    cs,hier=cv2.findContours((m>0).astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    polys=[]
    for i,c in enumerate(cs):
        if hier[0][i][3]!=-1 or cv2.contourArea(c)<minarea: continue
        def tr(cc):
            cc=cv2.approxPolyDP(cc,eps,True).reshape(-1,2).astype(float)
            if pre: cc=np.array([pre(p) for p in cc])
            if callable(M): return [tuple(v) for v in M(np.array(cc,float))]
            return [tuple(np.array([x,y,1.0])@M) for x,y in cc]
        holes=[tr(cs[j]) for j in range(len(cs)) if hier[0][j][3]==i and cv2.contourArea(cs[j])>minarea]
        sh=tr(c)
        if len(sh)>=3: polys.append(Polygon(sh,[h for h in holes if len(h)>=3]).buffer(0))
    return unary_union(polys)
def tidy(g,r=3,minarea=120):
    # niente frammenti, schegge e spigoli: apertura/chiusura morfologica, poi arrotondamento
    g=g.buffer(-r,join_style=1).buffer(2*r,join_style=1).buffer(-r,join_style=1)
    ps=[]
    for q in (g.geoms if isinstance(g,MultiPolygon) else [g]):
        if q.area<minarea: continue
        holes=[chaikin(h.coords) for h in q.interiors if Polygon(h).area>=minarea]
        ps.append(Polygon(chaikin(q.exterior.coords),holes).buffer(0))
    return unary_union(ps)
def big(g): return max(g.geoms,key=lambda q:q.area) if isinstance(g,MultiPolygon) else g
def enc(g,r=3,minarea=120):
    g=tidy(g,r,minarea)
    gs=[x for x in (g.geoms if isinstance(g,MultiPolygon) else [g]) if x.area>20]
    R=[]
    for q in gs:
        q=q.simplify(0.5)
        R.append([[round(a,1),round(b,1)] for a,b in q.exterior.coords])
        R+=[[[round(a,1),round(b,1)] for a,b in r.coords] for r in q.interiors if Polygon(r).area>20]
    return R[0] if len(R)==1 else R
NOTE='confini ricalcati da The Essential Atlas'
out={}
# Repubblica, Tion e Hutt intorno al 22.000 BBY
er_rep=geom('er_rep.png',Te); er_hutt=geom('er_hutt.png',Te); er_tion=geom('er_tion.png',Te)
out['lgr1']={'name':'Repubblica Galattica, c. 22.000 BBY','note':NOTE,'col':'#a77be6','poly':enc(er_rep)}
from shapely.geometry import LineString as _LS, Point as _Pt
from shapely.ops import nearest_points as _np2
_S0={x['id']:(x['x'],x['y']) for x in json.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/core.json'))['systems']}
_os=_Pt(_S0['ossus']); _a=_np2(er_rep,_os)[0]; _b=_np2(er_tion,_os)[0]
er_rep=unary_union([er_rep,_LS([_a,_os,_b]).buffer(5,cap_style=1)]).difference(er_tion)  # la punta della Perlemiana arriva a Ossus, al confine del Tion
_tg=unary_union([er_rep,er_tion]).buffer(10,join_style=1).buffer(-10,join_style=1).difference(er_rep).intersection(er_tion.buffer(12))
er_tion=unary_union([er_tion,_tg]).buffer(0.5).buffer(-0.5)  # la Confederazione tocca la Repubblica a Ossus, come nella carta
out['tion']={'name':'Confederazione tionese','note':NOTE,'col':'#d9b44a','poly':enc(er_tion)}
out['lgr1']={'name':'Repubblica Galattica, c. 22.000 BBY','note':NOTE,'col':'#a77be6','poly':enc(er_rep)}
out['lgr1t']={'name':'Repubblica Galattica, c. 22.000 BBY','note':NOTE+'; comprende l\'Ammasso di Tion, entrato nella Repubblica c. 23.900 BBY','col':'#a77be6','poly':enc(unary_union([er_rep,er_tion]).buffer(1).buffer(-1))}
out['hutt1']={'name':'Spazio Hutt, c. 22.000 BBY','note':NOTE,'col':'#3fd46a','poly':enc(er_hutt)}
# Grande Guerra Sith, guerre mandaloriane, guerra civile jedi (stessa base cartografica)
h2=geom('gsw_hutt.png',Tg)
out['hutt2']={'name':'Spazio Hutt, c. 4000 BBY','note':NOTE,'col':'#3fd46a','poly':enc(h2)}
hm=json.load(open('/home/claude/build/atlas/atlas_polys_hm.json'))
# Repubblica e galassia civilizzata: contorno rosso della carta della Grande Guerra Sith (maschera chiusa e riempita), senza Spazio Hutt
_R0=json.load(open(SEG+'reg_regions.json'))
l2=geom('gsw_civ_na.png',Tg,minarea=3000).difference(h2.buffer(0.5))  # con la parte del Nucleo Profondo che la carta include
l2=unary_union([l2,er_rep.intersection(Polygon(_R0['deep']).buffer(0))]).buffer(2,join_style=1).buffer(-2,join_style=1)  # i mondi del Nucleo Profondo già della Repubblica nel 22.000 BBY restano suoi
l2=l2.buffer(3,join_style=1).buffer(-3,join_style=1)
out['lgr2']={'name':'Repubblica e galassia civilizzata, c. 4000 BBY','note':NOTE+': «aree ampiamente esplorate dalla Repubblica»','col':'#a77be6','poly':enc(l2)}
Amw=np.load(SEG+'A_TEA_MandWars_Map.npy'); Ajc=np.load(SEG+'A_TEA_JediCivilWar.npy')
_mp=json.load(open(SEG+'mand.json'))['mand']; _mand=Polygon(_mp if not isinstance(_mp[0][0],list) else _mp[0]).buffer(0)
out['mandcon']={'name':'Conquiste mandaloriane','note':NOTE,'col':'#c9b458','poly':enc(geom('mw_olive_clean.png',Tg,toG(Amw)))}
out['revan']={'name':'Impero Sith di Revan','note':NOTE+'; esclusi i tratti delle frecce delle campagne','col':'#b8c24a','poly':enc(geom('jcw_olive_clean.png',Tg,toG(Ajc)))}
# Guerra civile jedi: la galassia civilizzata finisce dove finisce l'Impero di Revan (contorno rosso della carta della guerra)
_jciv=geom('jcw_civ.png',Tg,toG(Ajc),minarea=800)
_rv=geom('jcw_olive_clean.png',Tg,toG(Ajc))
_l2j=l2.intersection(_jciv.buffer(6)).difference(_rv).difference(h2.buffer(0.5))
_l2j=unary_union([q for q in (_l2j.geoms if isinstance(_l2j,MultiPolygon) else [_l2j]) if q.area>300])
out['lgr2j']=dict(out['lgr2'],poly=enc(_l2j))
# Nuove Guerre Sith, 1004-1000 BBY
red=cv2.imread(SEG+'nsw_red.png',0)>0; hut=cv2.imread(SEG+'nsw_hutt.png',0)>0; blue=cv2.imread(SEG+'nsw_blue.png',0)>0; env=cv2.imread(SEG+'nsw_purp.png',0)>0
from scipy import ndimage as ndi
lab,n=ndi.label(hut); sz=ndi.sum(hut,lab,range(1,n+1))
# Spazio Hutt: la grande componente orientale
cx=np.array(ndi.center_of_mass(hut,lab,range(1,n+1)))
hidx=[i+1 for i in range(n) if sz[i]>20000 and cx[i][1]>1250]
hutt=cv2.imread(SEG+'nsw_hutt_only.png',0)>0
envf=ndi.binary_fill_holes(env)
contest=envf&~red&~hutt
contest=cv2.morphologyEx(contest.astype(np.uint8)*255,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
g_h3=geom(hutt.astype(np.uint8)*255,Tn,minarea=800); g_red=geom(red.astype(np.uint8)*255,Tn,minarea=600)
g_blue=geom(blue.astype(np.uint8)*255,Tn,minarea=600); g_con=geom(contest,Tn,minarea=600)
out['hutt3']={'name':'Spazio Hutt, c. 1000 BBY','note':NOTE,'col':'#3fd46a','poly':enc(g_h3)}
# lo Spazio Hutt e' occupato dai Sith: un'unica area rossa
g_sith=unary_union([g_red,g_h3.buffer(2)]).buffer(6,join_style=1).buffer(-6,join_style=1)
def _fill(g,amax=10000,amin=1000):
    return unary_union([Polygon(q.exterior,[h for h in q.interiors if Polygon(h).area>amax]) for q in (g.geoms if isinstance(g,MultiPolygon) else [g]) if q.area>=amin])
g_env0=geom(envf.astype(np.uint8)*255,Tn,minarea=600)
from shapely.geometry import box as _bx
g_sith=unary_union([g_sith,g_env0.intersection(g_h3.buffer(40)).intersection(_bx(g_h3.centroid.x,0,5000,5000))]).buffer(4,join_style=1).buffer(-4,join_style=1)  # lo Spazio Hutt occupato arriva al bordo dello spazio noto
g_rep=_fill(g_blue.buffer(4,join_style=1).buffer(-4,join_style=1)).difference(g_sith)
g_env=geom(envf.astype(np.uint8)*255,Tn,minarea=600)
out['nsw1']={'name':'Spazio Sith','note':NOTE,'col':'#e04848','poly':enc(g_sith,r=5,minarea=600)}
out['lgr3']={'name':'Repubblica Galattica, c. 1000 BBY','note':NOTE,'col':'#a77be6','poly':enc(g_rep,r=5,minarea=600)}
out['nswx']={'name':'Spazio conteso o non allineato','note':NOTE+'; il resto della galassia conosciuta, fra Repubblica e Sith','col':'#9aa3b5','poly':enc(g_env,r=5,minarea=600)}

# Galassia esplorata per epoca (carta «Galactic Explorations»)
Age=np.load(SEG+'A_GE.npy')
_REPN={1:'c. 25.000 BBY',2:'c. 20.000 BBY',3:'c. 15.000 BBY',4:'c. 8000 BBY',5:'c. 5500 BBY',6:'c. 3000 BBY',7:'c. 1000 BBY',8:'c. 25 BBY'}
for i in range(1,9):
    out['rep%d'%i]={'name':'Galassia esplorata, '+_REPN[i],'note':NOTE,'col':'#b08a4a','poly':enc(geom('ge_rep%d.png'%i,Tg,toG(Age),minarea=60,eps=0.8))}

# Canon: dove il canon tace si usa la forma dell'Atlas, ritagliata ai confini canon della Repubblica dell'Alta Repubblica (c. 382 BBY)
_hc=json.load(open(SEG+'hr_canon.json'))
def _g(p):
    if isinstance(p[0][0],list):
        G=Polygon(p[0]).buffer(0)
        for r in p[1:]: G=G.symmetric_difference(Polygon(r).buffer(0))
        return G
    return Polygon(p).buffer(0)
HRREP=unary_union([_g(_hc['hr0y']),_g(_hc['hr0a'])]).difference(_g(_hc['hr0h']))
CN='forma di The Essential Atlas, ritagliata ai confini canon della Repubblica nell\'Alta Repubblica'
out['crep1']={'name':'Repubblica Galattica','note':CN,'col':'#4f8dff','poly':enc(er_rep.intersection(HRREP),r=7,minarea=900)}
out['crep2']={'name':'Repubblica Galattica','note':CN,'col':'#4f8dff','poly':enc(l2.intersection(unary_union([HRREP,h2.buffer(45)])).difference(h2),r=7,minarea=900)}
out['crep3']={'name':'Repubblica Galattica','note':CN,'col':'#4f8dff','poly':enc(big(geom('ge_rep7.png',Tg,toG(Age),minarea=60,eps=0.8).intersection(unary_union([HRREP,g_h3.buffer(45)])).difference(g_h3).buffer(-3).buffer(3)),r=7,minarea=900)}
_old=json.load(open('/home/claude/build/lg_areas.json'))
for k in out:
    if k in _old and not k.startswith('crep'): out[k]['col']=_old[k]['col']
out['lgr3p']={'name':'Repubblica Galattica, dopo Ruusan','note':'stima: i territori della Repubblica e quelli contesi o sottratti ai Sith alla fine delle Nuove Guerre Sith, da The Essential Atlas','col':'#a77be6','poly':enc(unary_union([g_blue,g_con,g_red]).buffer(3).buffer(-3).difference(g_h3))}
json.dump(out,open('/home/claude/build/atlas/retrace.json','w'),ensure_ascii=False)
print({k:(len(v['poly']) if not isinstance(v['poly'][0][0],list) else 'multi%d'%len(v['poly'])) for k,v in out.items()})
# Spazio Sith (c. 5000 BBY): contorno tracciato a mano lungo l'anello della Caldera Stigia sulla carta dell'Impero Sith
Ts=_tf('sith')
out['sithemp']={'name':'Spazio Sith','note':"ricalcato a mano lungo la Caldera Stigia, The Essential Atlas",'col':'#e05050','poly':enc(geom('sith_space2.png',Ts,minarea=2000),r=1,minarea=20)}
# Impero di Xim: area dorata e vie di conquista verso lo Spazio Hutt (Kiirium Reaches e guerra con gli Hutt), carta delle conquiste di Xim
Tx=_tf('xim')
out['xim']={'name':'Impero di Xim','note':NOTE+'; comprende le vie di conquista verso lo Spazio Hutt','col':'#d9b44a','poly':enc(geom('xim_con.png',Tx,minarea=2000),r=1,minarea=20)}
# Impero Hutt (c. 25.100 BBY): confine verde della carta di Xim; oltre il bordo della carta prosegue con lo Spazio Hutt della carta della Repubblica antica
_hm=cv2.imread(SEG+'xim_hutt.png',0); _H=1514
_cap=geom(np.where(np.arange(_hm.shape[0])[:,None]<_H,_hm,0).astype(np.uint8),Tx,minarea=2000)
_pad=geom(np.where(np.arange(_hm.shape[0])[:,None]>=_H-5,_hm,0).astype(np.uint8),Tx,minarea=500)
_he=unary_union([_cap,_pad.intersection(er_hutt)]).buffer(2,join_style=1).buffer(-2,join_style=1)
out['huttemp']={'name':'Impero Hutt','note':NOTE+': confine dalla carta delle conquiste di Xim; la parte a sud del bordo della carta segue lo Spazio Hutt di c. 22.000 BBY','col':'#58b368','poly':enc(_he,r=1,minarea=20)}
# Ascendenza Chiss e Impero zygerriano: settori di HOLOMAP (Spazio Chiss; Chorlian, il settore di Zygerria: i confini dell'impero non sono descritti da nessuna fonte)
_core=json.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/core.json'))
def _sect(i):
    sc=[x for x in _core['coreSectors'] if x['id']==i][0]
    ps=[]
    for part in sc['parts']:
        for ring in (part if isinstance(part[0][0],list) else [part]):
            if len(ring)>=3: ps.append(Polygon(ring).buffer(0))
    return unary_union(ps)
out['chiss']={'name':'Ascendenza Chiss','note':'confini dello Spazio Chiss di HOLOMAP','col':'#5fa8d3','poly':enc(_sect('chiss-space'),r=1,minarea=20)}
out['zyg']={'name':'Impero Schiavista Zygerriano, nucleo','note':'settore Chorlian di HOLOMAP, con la capitale Zygerria, e Kadavo, i due luoghi dell\'impero citati dalle fonti; le fonti dicono che l\'impero si estendeva su molti settori ma non ne indicano i confini','col':'#e0607a','poly':enc(unary_union([_sect('chorlian'),_Pt(_S0['kadavo']).buffer(6)]).convex_hull,r=1,minarea=20)}
# Impero Sith dell'epoca di The Old Republic: nessuna carta dei confini. Pianeti della categoria «Reconstituted Sith Empire planets» di Wookieepedia
# (piccolo intorno di ciascuno) + settori che le fonti danno all'Impero (Spazio Sith, Sluis, Seswenna, Ammasso di Minos, Spazio Bothan, Rodia); i vicini si fondono
_RSE=json.load(open('/home/claude/build/atlas/rse_ids.json'))
_SG=['esstran','sluis','seswenna','minos-cluster','bothan','savareen']
def _emp(ids):
    g=unary_union([_sect(i) for i in _SG]+[_Pt(_S0[w]).buffer(9) for w in ids if w in _S0])
    return g.buffer(10,join_style=1).buffer(-10,join_style=1)
_NOTEG='nessuna carta dei confini per questa epoca: pianeti dell\'Impero Sith secondo Wookieepedia (categoria dei pianeti dell\'Impero Sith ricostituito) e settori che le fonti gli assegnano: Spazio Sith, Sluis, Seswenna, Ammasso di Minos, Spazio Bothan, Rodia'
out['sithgg']={'name':'Impero Sith, mondi noti','note':_NOTEG,'col':'#e05050','poly':enc(_emp(_RSE),r=1,minarea=20)}
out['sithcw']={'name':'Impero Sith, mondi noti','note':_NOTEG+'; Taris, tornata alla Repubblica dopo il Trattato, esclusa','col':'#e05050','poly':enc(_emp([w for w in _RSE if w!='taris']),r=1,minarea=20)}
# Spazio Hutt dalle carte delle Guerre dei Cloni (Essential Atlas): stessa forma dall'Alta Repubblica alla fine delle Guerre dei Cloni
sys.path.insert(0,'/home/claude/build/atlas'); from o66reg import make as _mk
_rb=_mk(20)
_m=cv2.imread(SEG+'o66_hutt.png',0)
_cs,_=cv2.findContours((_m>0).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
_c=max(_cs,key=cv2.contourArea); _c=cv2.approxPolyDP(_c,1.0,True).reshape(-1,2).astype(float)
_full=Polygon(_rb(_c)).buffer(0)
_full=_full.buffer(6,join_style=1).buffer(-6,join_style=1)
_R=json.load(open(SEG+'reg_regions.json'))
_exp=Polygon(_R['exp']).buffer(0)
_can=_full  # stessa forma in canon e Legends (nessuna contraddizione esplicita)
_can=max(_can.geoms,key=lambda q:q.area) if isinstance(_can,MultiPolygon) else _can
_can=_can.buffer(-4,join_style=1).buffer(4,join_style=1)
_NT='confini da The Essential Atlas, Guerre dei Cloni'
for _k in ['hr0h','hr1h','hr2h','cw1h','cw2h']:
    out[_k]={'name':'Spazio Hutt','note':_NT,'col':'#3fd46a','poly':enc(_can,r=3,minarea=600)}
    out[_k+'L']={'name':'Spazio Hutt','note':_NT,'col':'#3fd46a','poly':enc(_full,r=3,minarea=600)}
# epoca imperiale e successiva: confini delle carte canon, con Sriluur (canon: dentro lo Spazio Hutt)
from shapely.geometry import Point
_S={x['id']:(x['x'],x['y']) for x in json.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/core.json'))['systems']}
_old=Polygon(_R['hutt']).buffer(0); _sp=Point(_S['sriluur'])
_np=_old.boundary.interpolate(_old.boundary.project(_sp))
_small=unary_union([_old,_sp.buffer(9),_np.buffer(9),unary_union([_sp.buffer(9),_np.buffer(9)]).convex_hull]).buffer(5,join_style=1).buffer(-5,join_style=1)
_d=json.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/eras.json'))['eras']
def _G(p): return unary_union([Polygon(r[0],r[1:]).buffer(0) for r in p['polys']])
for _e,_ks in [('gcw',['gcw1h','gcw2h']),('nr',['nr1h','nr2h','nr3h'])]:
    for _n,_k in enumerate(_ks):
        _g=_G(_d[_e]['ph'][_n]['h']); _g=unary_union([_g,_sp.buffer(9),unary_union([_sp.buffer(9),_np.buffer(9)]).convex_hull]).buffer(5,join_style=1).buffer(-5,join_style=1)
        out[_k]={'name':'Spazio Hutt','note':'confini di HOLOMAP, con Sriluur','col':'#3fd46a','poly':enc(_g,r=2,minarea=600)}
# regioni in sottoimpressione: due versioni dello Spazio Hutt (fino alle Guerre dei Cloni / dall'Impero)
_mid=Polygon(_R['mid']).buffer(0)
def _ring(g): g=max(g.geoms,key=lambda q:q.area) if isinstance(g,MultiPolygon) else g; return [[round(a,1),round(b,1)] for a,b in g.exterior.coords]
_regx={'huttA':_ring(_can),'midHA':_ring(unary_union([_mid,_can]).buffer(8,join_style=1).buffer(-8,join_style=1)),
       'hutt':_ring(_small),'midH':_ring(unary_union([_mid,_small]).buffer(8,join_style=1).buffer(-8,join_style=1))}
json.dump(_regx,open('/home/claude/build/atlas/reg_hutt.json','w'))
# ritocchi a mano di Pietro (editor delle carte): sostituiscono il contorno dell'area e lo dichiarano nella nota
import os
_MF='/home/claude/build/atlas/manual.json'
if os.path.exists(_MF):
    _drop=[]
    for _k,_p in json.load(open(_MF)).items():
        if not _p: _drop.append(_k); continue
        _base=out.get(_k) or json.load(open('/home/claude/build/atlas/manual_base.json')).get(_k)
        if not _base: print('manuale: area sconosciuta',_k); continue
        out[_k]=dict(_base,poly=_p if len(_p)>1 else _p[0],note=_base.get('note','')+'; ritoccato a mano da Pietro')
# mondi che Wookieepedia assegna all'impero (categorie dei pianeti) ma che stanno fuori dal ricalco: piccolo intorno di ciascuno, fuso con l'area
def _GP(v):
    d=0;t=v
    while isinstance(t,list): t=t[0];d+=1
    return unary_union([Polygon(p).buffer(0) for p in ([v] if d==2 else v)])
def _EP(g):
    R=[[[round(a,1),round(b,1)] for a,b in q.exterior.coords] for q in (g.geoms if isinstance(g,MultiPolygon) else [g]) if q.area>20]
    return R[0] if len(R)==1 else R
def _addw(k,names,why):
    if 'ritoccato' in out[k].get('note',''): return  # il ritocco a mano di Pietro vale già come confine
    pts=[_Pt(_S0[n]).buffer(9) for n in names if n in _S0]
    g=unary_union([_GP(out[k]['poly'])]+pts).buffer(6,join_style=1).buffer(-6,join_style=1)
    out[k]['poly']=_EP(g); out[k]['note']=out[k].get('note','')+'; '+why
_addw('revan',['axxila','botajef','dantooine','iridonia','ord-cestus','ruuria','taris','vinsoth'],"aggiunti i mondi che Wookieepedia dà all'Impero di Revan fuori dall'area dell'Atlas")
_addw('huttemp',['bimmisaari','boonta','kintan','klatooine','sriluur','vodran'],"aggiunti i mondi che Wookieepedia dà all'Impero Hutt fuori dall'area ricalcata")
# dopo i ritocchi: la Repubblica della guerra civile jedi non entra nell'Impero di Revan né nello Spazio Hutt
def _G(v):
    d=0;x=v
    while isinstance(x,list): x=x[0];d+=1
    return unary_union([Polygon(p).buffer(0) for p in ([v] if d==2 else v)])
def _E(g):
    R=[[[round(a,1),round(b,1)] for a,b in q.exterior.coords] for q in (g.geoms if isinstance(g,MultiPolygon) else [g]) if q.area>20]
    return R[0] if len(R)==1 else R
out['lgr2j']['poly']=_E(_G(out['lgr2j']['poly']).difference(_G(out['revan']['poly'])).difference(_G(out['hutt2']['poly'])))
# Repubblica dopo il Trattato di Coruscant: forma del 4000 BBY senza i territori dell'Impero (anche dopo i ritocchi)
out['lgr2gg']=dict(out['lgr2'],name='Repubblica Galattica',poly=_E(_G(out['lgr2']['poly']).difference(_G(out['sithgg']['poly'])).difference(_G(out['hutt2']['poly']))))
out['lgr2cw']=dict(out['lgr2'],name='Repubblica Galattica, dopo il Trattato di Coruscant',poly=_E(_G(out['lgr2']['poly']).difference(_G(out['sithcw']['poly'])).difference(_G(out['hutt2']['poly']))))
from shapely.geometry import box as _bx2
_h2g=_G(out['hutt2']['poly']); _cx2=_h2g.centroid.x
_b2=_h2g.bounds
_l3f=_G(out['lgr3p']['poly']).union(_G(out['hutt3']['poly']).difference(_h2g).intersection(_bx2(0,_b2[1],_cx2,_b2[3]))).difference(_h2g)  # la Repubblica prende solo la fascia a ovest lasciata libera dallo Spazio Hutt più piccolo
_b2=_h2g.bounds
_l3f=_l3f.difference(_bx2(_cx2,_b2[1],5000,_b2[3]))  # niente Repubblica a est dello Spazio Hutt
_l3f=max(_l3f.geoms,key=lambda q:q.area) if isinstance(_l3f,MultiPolygon) and False else _l3f
out['lgr3f']=dict(out['lgr3p'],poly=_E(_l3f.buffer(1).buffer(-1)),name='Repubblica Galattica, prima delle Nuove Guerre Sith',note='stima: stessa estensione della Repubblica e dello spazio conteso della carta delle Nuove Guerre Sith (The Essential Atlas)')
# ---- Parte II della Vecchia Repubblica: una carta per periodo (Galactic Explorations dell'Atlas; The Essential Guide to Warfare per Alsakan e Contispex)
Tal=_tf('alsakan'); Tcx=_tf('contispex')
NW='confini ricalcati da The Essential Guide to Warfare'
def _ge(i): return geom('ge_rep%d.png'%i,Tg,toG(Age),minarea=60,eps=0.8)
_t=_G(out['tion']['poly']); _h1=_G(out['hutt1']['poly']); _l1t=_G(out['lgr1t']['poly'])
_cor=geom('al_corel.png',Tal,minarea=2000); _exp=geom('al_expl.png',Tal,minarea=2000)
_h15=geom('al_hutt.png',Tal,minarea=1500).buffer(3,join_style=1).buffer(-3,join_style=1)
_cxr=geom('cx_rep.png',Tcx,minarea=500); _h12=geom('cx_hutt.png',Tcx,minarea=1500)
_r1=_ge(1).difference(_t).difference(_h1)
_r2=unary_union([_ge(2),_l1t]).difference(_h1)
_r3=unary_union([_ge(3),_l1t]).difference(_h1)
_r12=unary_union([_cxr,_l1t.intersection(Polygon(_R0['deep']).buffer(0))]).difference(_h12)
_dc=_cxr.intersection(Polygon(_R0['deep']).buffer(0))  # il Nucleo Profondo vicino a Coruscant, già della Repubblica
_r2=unary_union([_r2,_dc]).difference(_h1).buffer(2,join_style=1).buffer(-2,join_style=1); _r3=unary_union([_r3,_dc]).difference(_h1).buffer(2,join_style=1).buffer(-2,join_style=1)
_r8=unary_union([_ge(4),_r12]).difference(_h12)
R='#a77be6'
out['rge1']={'name':'Repubblica Galattica, c. 25.000 BBY','note':NOTE+': carta «Galactic Explorations», area esplorata entro il 25.000 BBY','col':R,'poly':_E(_r1)}
out['rge2']={'name':'Repubblica Galattica, c. 20.000 BBY','note':NOTE+': carta «Galactic Explorations», area esplorata entro il 20.000 BBY, e confini del 22.000 BBY','col':R,'poly':_E(_r2)}
out['rge3']={'name':'Repubblica Galattica, c. 17.000 BBY','note':NOTE+': carta «Galactic Explorations», area esplorata entro il 15.000 BBY, la stessa della carta delle guerre di Alsakan','col':R,'poly':_E(_r3)}
out['rge3a']=dict(out['rge3'],poly=_E(_r3.difference(_cor).difference(_exp)))
out['corel']={'name':'Egemonia Corelliana','note':NW+': carta delle guerre di Alsakan','col':'#3fb7a0','poly':_E(_cor.difference(_exp))}
out['expl']={'name':'Regione di Sfruttamento','note':NW+": carta delle guerre di Alsakan, l'area controllata dalle compagnie della Spina (c. 17.000 BBY)",'col':'#d98c4a','poly':_E(_exp)}
out['hutt15']={'name':'Spazio Hutt, dopo i Cataclismi Hutt','note':NW+': carta delle guerre di Alsakan (c. 15.000 BBY), ricalcato a mano','col':'#3fd46a','poly':_E(_h15)}
out['rcx']={'name':'Repubblica Galattica, c. 12.000 BBY','note':NW+': carta delle crociate di Contispex','col':R,'poly':_E(_r12)}
out['rcxh']=dict(out['rcx'],poly=_E(_r12.difference(_cor).difference(_exp).difference(_h15)))
out['hutt12']={'name':'Spazio Hutt, c. 12.000 BBY','note':NW+': carta delle crociate di Contispex','col':'#3fd46a','poly':_E(_h12)}
_HM=json.load(open(SEG+'al_hutt_mano.json'))  # Spazio Hutt della carta di Alsakan, ricalcato a mano: dopo i Cataclismi (c. 15.000) e c. 12.000 BBY
_h15=Polygon(_HM['small']).buffer(0); out['hutt15']['poly']=_E(_h15)
out['hutt12w']={'name':'Spazio Hutt, c. 12.000 BBY','note':NW+': carta delle guerre di Alsakan, confine del 12.000 BBY, ricalcato a mano','col':'#3fd46a','poly':_E(Polygon(_HM['big']).buffer(0))}
out['gecyan']={'name':'Fascia azzurra (5000-3000 BBY)','note':NOTE+': carta «Galactic Explorations», fascia azzurra del nord','col':'#7fd6e0','poly':_E(geom('ge_cyan_n.png',Tg,toG(Age),minarea=30,eps=0.8))}
out['gecyan_e']={'name':'Fascia azzurra est (5000-3000 BBY)','note':NOTE+': carta «Galactic Explorations», fascia azzurra a est','col':'#7fd6e0','poly':_E(geom('ge_cyan_e.png',Tg,toG(Age),minarea=30,eps=0.8))}
out['rge4']={'name':'Repubblica Galattica, c. 8000 BBY','note':NOTE+': carta «Galactic Explorations», area esplorata entro l\'8000 BBY','col':R,'poly':_E(_r8)}
out['tion25']=dict(out['tion'],poly=_E(_t.difference(_h1)))
# ---- ritocchi a mano sulle aree create dopo il primo passaggio, poi armonizzazione dei confini
import armonizza
_man=json.load(open(_MF)) if os.path.exists(_MF) else {}
for _k,_p in _man.items():
    if _p and _k in out and 'ritoccato' not in out[_k].get('note',''):
        out[_k]=dict(out[_k],poly=_p if len(_p)>1 else _p[0],note=out[_k].get('note','')+'; ritoccato a mano da Pietro')
# Impero Sith di The Old Republic dai fotogrammi del video (fonti/swtor, fuori dal repo), registrati con cp/swtor.json.
# Dove ci sono i settori di HOLOMAP il confine segue i settori: entra ogni settore coperto per almeno metà dal rosso del video;
# fuori dai settori resta il disegno del video. In più i settori dei mondi che Wookieepedia dà all'Impero e che il video non colora.
# L'Impero si prende anche la parte nord dello Spazio Hutt: lo Spazio Hutt di ogni capitolo è quello del 4000 BBY meno l'Impero
from shapely.geometry import shape as _shp
_SWP=json.load(open(SEG+'swtor_polys.json')); _h2s=_G(out['hutt2']['poly'])
_core=json.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/core.json'))
def _secg(sc):
    ps=[]
    for part in sc['parts']:
        for ring in (part if isinstance(part[0][0],list) else [part]):
            if len(ring)>=3: ps.append(Polygon(ring).buffer(0))
    return unary_union(ps)
_SECS=[g for g in (_secg(x) for x in _core['coreSectors']) if not g.is_empty]; _SU=unary_union(_SECS)
def _secof(pt):
    for g in _SECS:
        if g.contains(pt): return g
    return pt.buffer(9)
for _k,_y,_n in [('sw27','3667','Impero Sith, massima espansione'),('sw28','3652','Impero Sith dopo il Trattato di Coruscant'),('sw29','3640','Impero Sith nella Guerra Galattica'),('sw30','3630','Impero Sith, c. 3630 BBY')]:
    _r=_shp(_SWP[_y]['red']).buffer(0)
    _in=[g for g in _SECS if g.intersection(_r).area>=0.5*g.area]
    _out=_r.difference(_SU.buffer(2))
    _out=unary_union([q for q in (_out.geoms if hasattr(_out,'geoms') else [_out]) if q.area>40])
    _isl=[_secof(_Pt(_S0[w])) for w in _RSE if w in _S0 and not _r.buffer(4).contains(_Pt(_S0[w]))]
    _e=unary_union(_in+[_out]+_isl).buffer(2.5,join_style=1).buffer(-2.5,join_style=1)
    out[_k]={'name':_n,'note':"confini approssimati da una carta animata di un video YouTube, ricondotti ai settori di HOLOMAP e incrociati con i pianeti dell'Impero secondo Wookieepedia",'col':'#e05050','poly':enc(_e,r=1,minarea=20)}
    _hh=_h2s.difference(_e.buffer(0.5))
    out['h'+_k[2:]]=dict(out['hutt2'],name='Spazio Hutt',poly=enc(unary_union([q for q in (_hh.geoms if hasattr(_hh,'geoms') else [_hh]) if q.area>60]),r=1,minarea=20))
armonizza.run(out,set(k for k,v in _man.items() if v))
json.dump(_drop if os.path.exists(_MF) else [],open('/home/claude/build/atlas/manual_drop.json','w'))
json.dump(out,open('/home/claude/build/atlas/retrace.json','w'),ensure_ascii=False)
print('hutt ok',round(_full.area),round(_can.area),round(_small.area))