# Armonizzazione dei confini dopo i ritocchi a mano: bordi smussati, confini che seguono rotte e regioni quando ci passano vicino,
# continuità fra una carta e la successiva (differenze sottili tolte), aree confinanti senza fessure né sovrapposizioni.
import json,re,sys,numpy as np,shapely
P=lambda g: shapely.set_precision(g.buffer(0),0.05)
from shapely.geometry import Polygon,MultiPolygon,LineString,MultiLineString,Point
from shapely.ops import unary_union,nearest_points
TOL=6      # tolleranza fra una carta e l'altra (unità HOLOMAP)
SNAP=4     # distanza entro cui un confine segue una rotta o il bordo di una regione
def G(v):
    d=0;x=v
    while isinstance(x,list): x=x[0];d+=1
    ps=[v] if d==2 else v
    g=Polygon(ps[0]).buffer(0)
    for r in ps[1:]:
        q=Polygon(r).buffer(0)
        g=g.difference(q) if g.contains(q.representative_point()) else g.union(q)
    return g
def E(g):
    R=[]
    for q in (g.geoms if isinstance(g,MultiPolygon) else [g]):
        if q.area<4: continue
        q=q.simplify(0.35)
        R.append([[round(a,1),round(b,1)] for a,b in q.exterior.coords])
        R+=[[[round(a,1),round(b,1)] for a,b in r.coords] for r in q.interiors if Polygon(r).area>25]
    return R[0] if len(R)==1 else R
def parts(g): return [q for q in (g.geoms if isinstance(g,MultiPolygon) else [g]) if not q.is_empty]
def chaikin(c,n=2):
    c=list(c)[:-1]
    for _ in range(n):
        o=[]
        for i in range(len(c)):
            (x0,y0),(x1,y1)=c[i],c[(i+1)%len(c)]
            o+=[(0.75*x0+0.25*x1,0.75*y0+0.25*y1),(0.25*x0+0.75*x1,0.25*y0+0.75*y1)]
        c=o
    return c+[c[0]]
def light(g):
    # smussatura leggera (quella della prima armonizzazione): per le aree che Pietro vuole quasi come le ha disegnate
    g=P(g.union(g.buffer(1.5,join_style=1).buffer(-1.5,join_style=1)))
    out=[]
    for q in parts(g):
        q=q.simplify(0.6)
        if q.area<25: continue
        sh=P(Polygon(chaikin(q.exterior.coords,2)))
        for r in q.interiors:
            if Polygon(r).area>25: sh=P(sh.difference(P(Polygon(chaikin(r.coords,2)))))
        out.append(sh)
    return P(unary_union(out))
LIGHT={'huttemp'}  # Impero Hutt all'epoca di Xim: va bene com'era disegnato
def smooth(g):
    g=P(g.union(g.buffer(3,join_style=1).buffer(-3,join_style=1)))  # chiude tacche e seghettature verso l'interno
    th=P(g.difference(g.buffer(-7,join_style=1).buffer(7,join_style=1)))  # parti più strette di circa 14 unità
    if not th.is_empty: g=P(g.union(th.buffer(6,join_style=1)))  # allargate perché si vedano
    out=[]
    for q in parts(g):
        q=q.simplify(1.2)
        if q.area<25: continue
        sh=P(Polygon(chaikin(q.exterior.coords,3)))
        for r in q.interiors:
            if Polygon(r).area>40: sh=P(sh.difference(P(Polygon(chaikin(r.coords,3)))))
        out.append(sh)
    return P(unary_union(out))
def final(g):
    # passaggio finale: linee pulite e semplici, senza ondine né punte (chiusura e apertura larghe, linea molto semplificata, poi curve morbide)
    g=P(g.buffer(6,join_style=1).buffer(-6,join_style=1))
    g=P(g.buffer(-4,join_style=1).buffer(4,join_style=1).union(g.buffer(-4.5,join_style=1).buffer(4.5,join_style=1)))
    out=[]
    for q in parts(g):
        q=q.simplify(4.0)
        if q.area<40: continue
        sh=P(Polygon(chaikin(q.exterior.coords,4)))
        for r in q.interiors:
            if Polygon(r).area>80: sh=P(sh.difference(P(Polygon(chaikin(Polygon(r).simplify(4.0).exterior.coords,4)))))
        out.append(sh)
    return P(unary_union(out))
def strong(g,r=2.5,tol=2.2):
    # smussatura forte per i bordi pieni di ondine (Repubblica dei Cancellieri Jedi e dei Tapani)
    g=P(g.buffer(r,join_style=1).buffer(-r,join_style=1))
    g=P(g.buffer(-r*0.6,join_style=1).buffer(r*0.6,join_style=1).union(g.buffer(-r*0.7,join_style=1).buffer(r*0.7,join_style=1)))
    out=[]
    for q in parts(g):
        q=q.simplify(tol)
        if q.area<60: continue
        out.append(P(Polygon(chaikin(q.exterior.coords,4))))
    return P(unary_union(out))
def snap(g,L):
    # i tratti di confine (almeno 3 punti di fila) che corrono vicino a una rotta o al bordo di una regione vi si appoggiano
    if L is None: return g
    def ring(c):
        c=list(c)[:-1]; d=[L.distance(Point(p)) for p in c]; near=[x<SNAP for x in d]; n=len(c); out=list(c)
        i=0
        while i<n:
            if near[i]:
                j=i
                while j<n and near[j]: j+=1
                if j-i>=3:
                    for k in range(i,j): q=nearest_points(Point(c[k]),L)[1]; out[k]=(q.x,q.y)
                i=j
            else: i+=1
        return out+[out[0]]
    out=[]
    for q in parts(g):
        try:
            sh=P(shapely.make_valid(Polygon(ring(q.exterior.coords))))
            for r in q.interiors: sh=P(sh.difference(P(shapely.make_valid(Polygon(ring(r.coords))))))
        except Exception: sh=q
        out.append(sh if abs(sh.area-q.area)<0.15*q.area else q)  # se l'aggancio rovina il pezzo, resta com'era
    return P(unary_union(out))
def thin(x,t=TOL):
    if x.is_empty: return x
    return x.difference(x.buffer(-t/2,join_style=1).buffer(t/2,join_style=1))
def follow(a,b):
    # b (carta successiva) riprende il confine di a dove le due differiscono di poco
    a,b=P(a),P(b)
    near=lambda x,ref: unary_union([q for q in parts(x) if q.difference(ref.buffer(TOL)).area<1]) if not x.is_empty else x
    add=P(near(thin(a.difference(b)),b)); rem=P(near(thin(b.difference(a)),a))  # solo le differenze lungo il confine, non i bracci nuovi
    return P(P(b.union(add)).difference(P(rem)).buffer(0.3,join_style=1).buffer(-0.3,join_style=1))
def close(r,n):
    # fessure sottili fra due aree confinanti: vanno a r; poi r non entra in n
    r,n=P(r),P(n)
    gap=r.union(n).buffer(TOL,join_style=1).buffer(-TOL,join_style=1).difference(r).difference(n)
    gs=[q for q in parts(gap) if q.area<4000 and q.intersects(r.buffer(.5)) and q.intersects(n.buffer(.5))]
    return P(P(unary_union([r]+gs)).difference(n))
CHAINS=[['rge1','lgr1','rge2','rge3','rge3a'],['rge3','rcx','rcxh'],['rcx','rge4'],['huttemp','hutt1'],['hutt15','hutt12w','hutt12'],['tion','tion25']]
MAPS=[('rge1',['tion25','hutt1']),('lgr1',['tion','hutt1']),('rge2',['hutt1']),('rge3',['hutt1']),('rge3a',['corel','expl','hutt1']),('expl',['corel']),
      ('rcxh',['corel','expl','hutt15']),('rcx',['hutt12w']),('rge4',['hutt12']),('lgr2j',['revan','hutt2'])]
def lines():
    s=open('/home/claude/cronache/index.html').read()
    i=s.index('const REG=')+len('const REG='); REG=json.JSONDecoder().raw_decode(s[i:])[0]
    i=s.index('const ROUTES=')+len('const ROUTES='); RT=json.JSONDecoder().raw_decode(s[i:])[0]
    ls=[LineString(v+[v[0]]) for k,v in REG.items() if k in ('deep','core','col','inn','exp','mid','outer') and len(v)>2]
    for r in RT.values():
        for l in r.get('lines',[]):
            if len(l)>1: ls.append(LineString(l))
    return unary_union(ls)
def run(out,manual):
    keys=set(manual)|{k for c in CHAINS for k in c}|{k for a,b in MAPS for k in [a]+b}
    keys={k for k in keys if k in out}
    try: L=lines()
    except Exception as e: print('armonizza: niente rotte',e); L=None
    g={k:G(out[k]['poly']) for k in keys}
    for k in keys: g[k]=P(light(g[k])) if k in LIGHT else P(snap(smooth(g[k]),L))
    for c in CHAINS:
        for a,b in zip(c,c[1:]):
            if a in g and b in g: g[b]=follow(g[a],g[b])
    for r,ns in MAPS:
        if r not in g: continue
        for n in ns:
            if n in g: g[r]=close(g[r],g[n])
    def inside(rk,base,ck,ek,ck2,ek2,hs):
        if not all(x in g for x in [rk,base,'corel','expl']): return
        o=P(unary_union([g[rk],P(unary_union([g['corel'],g['expl']])).intersection(g[base].buffer(TOL))]).buffer(TOL,join_style=1).buffer(-TOL,join_style=1))
        c=P(g['corel'].intersection(o)); x=P(g['expl'].intersection(o).difference(c))
        for h in hs:
            if h in g: o=P(o.difference(g[h]))
        g[rk]=P(o.difference(c).difference(x)); g[ck2]=c; g[ek2]=x; keys.update([ck2,ek2])
        for kk,src in [(ck2,ck),(ek2,ek)]:
            if kk not in out: out[kk]=dict(out[src])
    inside('rge3a','rge3','corel','expl','corel','expl',['hutt1'])
    inside('rcxh','rcx','corel','expl','corel12','expl12',['hutt15'])
    for k in keys:
        if k not in LIGHT: g[k]=final(g[k])
    def alsakan_split(o,hs):
        # guerre di Alsakan (Pietro): l'Egemonia Corelliana tiene tutto ciò che sta sotto Corellia e a ovest della Rotta Corelliana;
        # la Regione di Sfruttamento tutto ciò che sta a est delle Colonie e sotto il bordo alto ricalcato dalla carta Warfare, tranne lo Spazio Bothan
        src=open('/home/claude/cronache/index.html').read()
        RT=json.JSONDecoder().raw_decode(src[src.index('const ROUTES=')+13:])[0]
        REG=json.JSONDecoder().raw_decode(src[src.index('const REG=')+10:])[0]
        cy=933.49
        run=[p for p in RT['Rotta Corelliana']['lines'][0] if p[1]>=cy-1]
        west=P(Polygon([(-5000,cy)]+[tuple(p) for p in run]+[(run[-1][0],5000),(-5000,5000)]))
        c=P(o.intersection(west))
        ex=OLDX
        xs=np.linspace(o.bounds[0]-5,o.bounds[2]+5,300); top=[]
        for xx in xs:
            seg=ex.intersection(LineString([(xx,-5000),(xx,5000)]))
            top.append(seg.bounds[1] if not seg.is_empty else -5000)
        below=P(Polygon([(xx,t) for xx,t in zip(xs,top)]+[(xs[-1],5000),(xs[0],5000)]))  # sotto il bordo alto ricalcato dalla carta Warfare
        core=json.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/core.json'))
        def sect(sc):
            ps=[]
            for part in sc['parts']:
                for ring in (part if isinstance(part[0][0],list) else [part]):
                    if len(ring)>=3: ps.append(Polygon(ring).buffer(0))
            return P(unary_union(ps))
        bot=sect([z for z in core['coreSectors'] if z['id']=='bothan'][0])
        exr=P(Polygon(REG['exp'])); col=P(Polygon(REG['col']))
        up=P(o.intersection(exr).intersection(below).difference(col))  # in alto: solo dentro la Regione d'Espansione
        up=P(unary_union([q for q in parts(up) if q.intersection(ex).area>0.3*q.area]))  # solo i pezzi della regione ricalcata
        south=[]  # in basso: dallo Spazio Bothan fino al confine est, seguendo i confini dei settori
        for sc in core['coreSectors']:
            if sc['id']=='bothan': continue
            q=sect(sc)
            if q.is_empty or not q.intersects(o): continue
            if q.centroid.y>=bot.centroid.y-3: south.append(q.intersection(o))  # alla latitudine dello Spazio Bothan e più a sud, non più in alto
        x=P(unary_union([up]+south).difference(c).difference(bot).buffer(1.5,join_style=1).buffer(-1.5,join_style=1))
        c=P(final(c).intersection(o)) if not c.is_empty else c
        x=P(final(x).intersection(o).difference(c).difference(bot)) if not x.is_empty else x
        r=P(o.difference(c).difference(x))
        for h in hs:
            if h in g: r=P(r.difference(g[h]))
        return c,x,r
    OLDX=P(g['expl']) if 'expl' in g else None
    MANX=None
    try:
        _m=json.load(open('/home/claude/build/atlas/manual.json')).get('expl12')
        if _m: MANX=P(unary_union([G(r) for r in _m]) if isinstance(_m[0][0],list) else G(_m))
    except Exception as e: print('armonizza: expl12',e)
    if OLDX is not None and all(x in g for x in ['rge3','rge3a','corel']):
        c,x,r=alsakan_split(g['rge3'],['hutt1'])
        if MANX is not None:  # la Regione di Sfruttamento disegnata a mano da Pietro vale per Alsakan e per i Cataclismi
            x=P(final(MANX).intersection(g['rge3']).difference(c)); r=P(g['rge3'].difference(c).difference(x))
            if 'hutt1' in g: r=P(r.difference(g['hutt1']))
        g['corel'],g['expl']=c,P(x.difference(c)); g['rge3a']=P(r.difference(g['corel']).difference(g['expl']))
    if all(x in g for x in ['rcx','rcxh','rge3','corel','expl']):
        # Cataclismi Hutt (Pietro): la stessa carta delle guerre di Alsakan, più le terre a nord che la Repubblica ha già sulla carta di Contispex; cambia solo lo Spazio Hutt
        add=[q for q in parts(P(g['rcx'].difference(g['rge3'].buffer(2)))) if q.centroid.y<900 and q.area>200]
        o=P(unary_union([g['rge3']]+add).buffer(2,join_style=1).buffer(-2,join_style=1))
        h=g.get('hutt15'); c=P(g['corel'].difference(h)) if h is not None else g['corel']; x=P(g['expl'].difference(h)) if h is not None else g['expl']
        r=P(o.difference(c).difference(x)); r=P(r.difference(h)) if h is not None else r
        g['corel12'],g['expl12'],g['rcxh']=c,x,r; keys.update(['corel12','expl12'])
    def absorb(rk,nks,w=7,amax=600):
        # strisce e pezzetti di Repubblica rimasti fra il bordo e le aree indipendenti: vanno all'area vicina con cui confinano di più
        if rk not in g: return
        r=g[rk]; thin=P(r.difference(r.buffer(-w,join_style=1).buffer(w,join_style=1)))
        small=[q for q in parts(r) if q.area<amax]
        for q in [q for q in parts(thin) if q.area>1]+small:
            best=None;bl=0
            for n in nks:
                if n not in g: continue
                l=q.boundary.intersection(g[n].buffer(1.0)).length
                if l>bl: best,bl=n,l
            if best and bl>0.15*q.boundary.length:
                g[best]=P(g[best].union(q.buffer(0.3))); r=P(r.difference(q.buffer(0.3)))
        g[rk]=r
        for n in nks:
            if n in g: g[rk]=P(g[rk].difference(g[n]))
    if all(k in g for k in ['rcxh','expl12','rge3']):
        # Cataclismi: la lingua di Repubblica aggiunta dalla carta di Contispex lungo il bordo della Regione di Sfruttamento va alla Regione
        from shapely.geometry import box
        t=P(g['rcxh'].difference(g['rge3'].buffer(1)).intersection(box(0,850,5000,5000)))
        ts=[q for q in parts(t) if q.intersects(g['expl12'].buffer(1.5))]
        if ts:
            g['expl12']=P(P(unary_union([g['expl12']]+[q.buffer(0.5) for q in ts])).buffer(4,join_style=1).buffer(-4,join_style=1).intersection(g['rcxh'].union(g['expl12'])))
            g['rcxh']=P(g['rcxh'].difference(g['expl12']))
    absorb('rge3a',['expl','corel'],w=12)
    absorb('rcxh',['expl12','corel12'],w=12)
    for r,ns in MAPS+[('rcxh',['corel12','expl12','hutt15']),('expl12',['corel12'])]:
        if r in g:
            for n in ns:
                if n in g: g[r]=P(g[r].difference(g[n]))
    if all(k in g for k in ['expl','corel','rge3a','rge3','rcx','rcxh']):
        # Cataclismi (Pietro): Repubblica, Egemonia e Regione identiche alle guerre di Alsakan; cambiano solo lo Spazio Hutt e l'isola in alto della carta di Contispex
        h=g.get('hutt15')
        isl=[q for q in parts(g['rcx']) if not q.intersects(g['rge3'].buffer(5)) and q.centroid.y<800]
        r=P(unary_union([g['rge3a']]+isl))
        c,x=g['corel'],g['expl']
        if h is not None: r,c,x=P(r.difference(h)),P(c.difference(h)),P(x.difference(h))
        g['rcxh'],g['corel12'],g['expl12']=r,c,x; keys.update(['corel12','expl12'])
    if 'rge4' in g:
        g['rge4']=strong(g['rge4'])
        if 'hutt12' in g: g['rge4']=P(g['rge4'].difference(g['hutt12']))
        if 'hutt12w' in g:  # crociate di Pius Dea: la Repubblica dei Tapani e lo Spazio Hutt grande del 12.000 BBY
            g['rge4p']=P(strong(g['rge4'].union(g['hutt12']) if 'hutt12' in g else g['rge4']).difference(g['hutt12w']))
            if 'rge4p' not in out: out['rge4p']=dict(out['rge4'],name='Repubblica Galattica, crociate di Pius Dea')
            keys.add('rge4p')
            # Tapani: stessa Repubblica delle crociate, più le zone che le crociate tolsero agli Hutt (lo Spazio Hutt della carta di Contispex è quello rimasto)
            if 'hutt12' in g:
                ht=P(g['hutt12w'].intersection(g['hutt12'].buffer(2)))
                g['hutt12t']=ht
                if 'hutt12t' not in out: out['hutt12t']=dict(out['hutt12w'],name='Spazio Hutt, dopo le crociate di Pius Dea',note=out['hutt12w'].get('note','')+'; senza i territori conquistati dalle crociate di Pius Dea (Spazio Hutt della carta di Contispex)')
                g['rge4']=P(g['rge4p'].union(g['hutt12w'].difference(ht)).difference(ht))
                keys.add('hutt12t')
    if 'rge4' in g and all(k in out for k in ['rep4','rep5','rep6']):
        # dopo i Tapani: la Repubblica resta ferma e si aggiungono solo le fasce di Galactic Explorations (verde 8000-5500, azzurra 5000-3000)
        r4,r5,r6=[P(G(out[k]['poly'])) for k in ['rep4','rep5','rep6']]
        def addband(base,band,minus):
            a=P(band.difference(base.buffer(1)))
            for m in minus: a=P(a.difference(m))
            a=P(unary_union([q for q in parts(a) if q.area>40]))
            if a.is_empty: return base
            a=final(a)
            for m in minus: a=P(a.difference(m))
            return P(unary_union([base,a]).buffer(1.5,join_style=1).buffer(-1.5,join_style=1).union(base))
        hs=[g[k] for k in ['hutt12t'] if k in g]
        g['rge5']=addband(g['rge4'],P(r5.difference(r4)),hs)
        if 'lgr2' in g:  # il braccio in basso a sinistra (verso Takodana e Mustafar) della Repubblica del 4000 BBY è già fascia verde: vale da L13
            arm=[q for q in parts(P(g['lgr2'].difference(g['rge5'].buffer(1)))) if q.centroid.y>1080 and q.centroid.x<960 and q.area>30]
            if arm: g['rge5']=P(unary_union([g['rge5']]+[q.buffer(0.6) for q in arm]).buffer(1.5,join_style=1).buffer(-1.5,join_style=1))
        sith=[P(G(out['sithemp']['poly']))] if 'sithemp' in out else []
        chiss=[P(G(out['chiss']['poly']))] if 'chiss' in out else []
        # fascia azzurra (5000-3000 BBY): sono i due tratti della Via Hydiana, Telos-Bonadan a nord e Imynusoph-Eriadu a sud
        from shapely.ops import substring
        sys.path.insert(0,'/home/claude/build/atlas/seg'); from reg import S as _S
        src=open('/home/claude/cronache/index.html').read(); RT=json.JSONDecoder().raw_decode(src[src.index('const ROUTES=')+13:])[0]
        hyd=max([LineString(l) for l in RT['Via Hydiana']['lines'] if len(l)>1],key=lambda l:l.length)
        cors=[]
        sys.path.insert(0,'/home/claude/build/atlas/seg'); from reg import S as _S
        if 'gecyan' in out: cors.append(final(P(G(out['gecyan']['poly'])).buffer(1.5,join_style=1)))  # a nord: la fascia azzurra ricalcata dalla carta
        CYE=final(P(G(out['gecyan_e']['poly'])).buffer(1.5,join_style=1)) if 'gecyan_e' in out else None  # a est: Iego e Mon Calamari, e la striscia da Gamorr a Naos (aggiunta dopo il taglio)
        HYD=None
        for a,b in [('imynusoph','eriadu')]:
            pa,pb=hyd.project(Point(_S[a][:2])),hyd.project(Point(_S[b][:2]))
            step=-2 if pa<pb else 2; t=pa  # dal primo mondo si risale la rotta fino al confine della Repubblica, così il corridoio vi si attacca
            while 0<t<hyd.length and not g['rge5'].contains(hyd.interpolate(t)) and abs(t-pa)<400: t+=step
            if g['rge5'].contains(hyd.interpolate(t)): pa=t
            da,db=sorted([pa,pb])
            HYD=P(substring(hyd,da,db).buffer(7,cap_style=1,join_style=1))  # la Via Hydiana a sud: compare con la sua creazione (L26)
        add=P(unary_union(cors))
        for m in sith+chiss: add=P(add.difference(m))
        g['rge6']=P(unary_union([g['rge5'],add]).buffer(2,join_style=1).buffer(-2,join_style=1).union(g['rge5']))
        if 'hutt2' in g:  # da Mandalore il Grande lo Spazio Hutt è già quello del 4000 BBY
            g['rge5h']=P(g['rge5'].difference(g['hutt2'])); g['rge6']=P(g['rge6'].difference(g['hutt2']))
            from shapely.geometry import box as _bx
            from shapely import affinity as _af
            hh=g['hutt2']; cx=hh.centroid.x
            sweep=P(unary_union([_af.translate(hh,dx,0) for dx in range(0,420,3)]))  # tutto ciò che sta a destra dello Spazio Hutt, alla stessa altezza (bordo curvo come lo Spazio Hutt)
            east=P(sweep.difference(hh).intersection(_bx(cx,-5000,5000,5000)))
            if 'lgr2' in g: east=P(east.difference(g['lgr2'].buffer(1)))
            for k in ['rge5h','rge6']:  # niente Repubblica a est dello Spazio Hutt, come nella carta del 4000 BBY
                r=P(g[k].difference(east)); g[k]=P(unary_union([q for q in parts(r) if q.area>40]))
            if CYE is not None: g['rge6']=P(unary_union([g['rge6'],CYE.difference(g['hutt2'])]).buffer(1.5,join_style=1).buffer(-1.5,join_style=1).union(g['rge6']))
            out['rge5h']=dict(out['rge4'],name='Repubblica Galattica, c. 7000 BBY',note=out['rep5']['note']+': fasce di «Galactic Explorations» aggiunte alla Repubblica dei Tapani'); keys.add('rge5h')
        if 'hutt2' in g:  # L15-L17: lo Spazio Hutt della carta della Grande Guerra Sith col lobo a ovest (Sneeve, Randon, Ubrikkia, Nanth'ri, Nixor)
            lobe=P(Polygon([(1165,795),(1130,810),(1095,822),(1070,835),(1052,850),(1050,880),(1055,920),(1062,955),(1068,975),(1080,983),(1100,978),(1130,972),(1160,968),(1175,960),(1180,880)]))
            rng=np.random.default_rng(7); lb=lobe.buffer(0).exterior; L=lb.length; n=int(L/2)
            nz=np.convolve(rng.normal(0,1,n+20),np.ones(5)/5,'same')[10:10+n]*2.6  # rumore morbido: un bordo frastagliato come quelli disegnati
            pts=[]
            for i in range(n):
                p0=lb.interpolate(i*L/n); p1=lb.interpolate(((i+1)%n)*L/n); dx,dy=p1.x-p0.x,p1.y-p0.y; d=(dx*dx+dy*dy)**0.5 or 1
                pts.append((p0.x-dy/d*nz[i],p0.y+dx/d*nz[i]))
            lobe=P(Polygon(pts))
            g['hutt2w']=P(unary_union([g['hutt2'],lobe]).buffer(1,join_style=1).buffer(-1,join_style=1))
            out['hutt2w']=dict(out['hutt2'],name=out['hutt2']['name'],note=out['hutt2'].get('note','')+"; col lobo a ovest della carta della Grande Guerra Sith (Sneeve, Randon, Ubrikkia, Nanth'ri, Nixor)"); keys.add('hutt2w')
            if CYE is not None: g['rge6e']=P(g['rge6'].difference(P(CYE.difference(g['rge5h'].buffer(1)))))
            for a,b in [('rge5h','rge5w'),('rge6e','rge6w')]:
                g[b]=P(g[a].difference(g['hutt2w'])); out[b]=dict(out['rge4'],name='Repubblica Galattica, c. 7000 BBY' if b=='rge5w' else 'Repubblica Galattica, c. 5000 BBY',note=out['rep5']['note']+': fasce di «Galactic Explorations» aggiunte alla Repubblica dei Tapani'); keys.add(b)
        for k,n in [('rge5','Repubblica Galattica, c. 7000 BBY'),('rge6','Repubblica Galattica, c. 5000 BBY')]:
            out[k]=dict(out['rge4'],name=n,note=out['rep5']['note']+': fasce di «Galactic Explorations» aggiunte alla Repubblica dei Tapani'); keys.add(k)
    # da L16 a L31 la Repubblica ha sempre il contorno esterno dell'Ascendenza; in ogni carta ne restano fuori solo le aree degli altri (Sith, Mandaloriani, Revan, Hutt, Chiss)
    CH31={'tempio-coruscant':['sithemp','hutt2','chiss'],'qel-droma':['sithemp','hutt2','chiss'],'guerre-jedi-sith':['hutt2','sithemp','chiss'],'restaurazione':['hutt2','sithemp','chiss'],
     'guerre-mandaloriane':['mandcon','hutt2','chiss'],'guerra-civile-jedi':['revan','hutt2','chiss'],'purga-jedi':['h24','chiss'],'naboo':['h25','sithemp','chiss'],'hydian':['h26','chiss'],
     'grande-guerra':['sw27','h27','chiss'],'pace-fredda':['sw28','h28','chiss'],'guerra-galattica':['sw29','h29','chiss'],'impero-eterno':['sw30','h30','chiss'],'terza-guerra':['sw31','h31','chiss']}
    if all(k in g for k in ['rge6','hutt2','hutt2w','revan']):
        # L23: l'Impero di Revan prende anche la Repubblica in alto a destra (a nord dello Spazio Hutt), ma non entra nello Spazio Hutt
        from shapely.geometry import box as _bx3
        R0=P(unary_union([g['rge6'],P(g['hutt2w'].difference(g['hutt2']))]))
        CYEx=P(CYE.difference(g['rge5h'].buffer(1))) if CYE is not None else None  # azzurro a est (Iego, Mon Calamari, Tund): Repubblica solo da L25
        if CYEx is not None: R0=P(R0.difference(CYEx))
        ne=P(R0.difference(g['revan']).intersection(_bx3(1100,0,5000,780)))
        g['revan']=P(unary_union([g['revan']]+[q for q in parts(ne) if q.intersects(g['revan'].buffer(3))]).buffer(1,join_style=1).buffer(-1,join_style=1).difference(g['hutt2']))
        keys.add('revan')
    if all(k in g for k in ['rge6','hutt2','hutt2w']):
        RMAX=P(unary_union([g['rge6'],P(g['hutt2w'].difference(g['hutt2']))]).buffer(1,join_style=1).buffer(-1,join_style=1))
        ORD31=list(CH31)
        from shapely.geometry import box as _bx5
        # Impero Sith di The Old Republic (L27-L30), dai fotogrammi del video (fonti/swtor, fuori dal repo; seg/swtor_polys.json):
        # l'Impero è lo Spazio Sith più ciò che conquista della Repubblica (i settori di HOLOMAP coperti per almeno metà dal rosso del video)
        # più le isole dei mondi che Wookieepedia gli dà; nelle guerre prende anche lo Spazio Hutt a nord, finché resta la forma con le due guglie di HOLOMAP
        try:
            from shapely.geometry import shape as _shp, Point as _Pt, box as _bx4
            SWP=json.load(open('/home/claude/build/atlas/seg/swtor_polys.json'))
            core=json.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/core.json'))
            def _sg(sc):
                ps=[]
                for part in sc['parts']:
                    for ring in (part if isinstance(part[0][0],list) else [part]):
                        if len(ring)>=3: ps.append(Polygon(ring).buffer(0))
                return unary_union(ps)
            SECS=[x for x in (_sg(c) for c in core['coreSectors']) if not x.is_empty]; SU=unary_union(SECS)
            S0={x['id']:(x['x'],x['y']) for x in core['systems']}
            RSE=json.load(open('/home/claude/build/atlas/rse_ids.json'))
            SYS=json.load(open('/home/claude/build/atlas/seg/swtor_sys.json'))
            from shapely.geometry import MultiPoint as _MP
            from shapely.ops import voronoi_diagram as _vd
            _ids=[x['id'] for x in core['systems']]; _pts=_MP([(x['x'],x['y']) for x in core['systems']])
            _V=_vd(_pts,envelope=_MP([(-100,-100),(2100,2100)]).envelope)
            VOR={}
            _tree=__import__('shapely.strtree',fromlist=['STRtree']).STRtree(list(_V.geoms))
            for i_,(sid,pt) in enumerate(zip(_ids,_pts.geoms)):
                for c_ in _tree.query(pt):
                    cg=_V.geoms[c_]
                    if cg.contains(pt): VOR[sid]=cg.buffer(0.05); break
            hr=core['huttRegion'][0]; HR=Polygon(hr[0] if isinstance(hr[0][0],list) else hr).buffer(0)
            H2=g['hutt2']; HW=P(H2.difference(P(H2.intersection(_bx4(0,0,5000,870)).difference(HR))))  # Spazio Hutt con le due guglie
            HW=P(max(parts(HW),key=lambda q:q.area))  # solo il corpo principale con le due guglie, niente strisce rimaste
            SE=P(G(out['sithemp']['poly']))
            # lo Spazio Hutt cresce un passo alla volta verso la forma del 1000 BBY (L37): prima verso sud, poi, quando l'Impero cade, verso ovest
            # Spazio Hutt (Pietro): dal 3956 al 3700 BBY cresce verso sud fino all'estensione del cap. 37 (1000 BBY);
            # a ovest tiene il confine dell'epoca imperiale (HOLOMAP) fino al 2500 BBY, poi prende la forma completa del cap. 37 (già in L32)
            H3=P(G(out['hutt3']['poly']))
            CLIP=P(unary_union([HR,H2]).buffer(1).union(_bx4(1140,990,5000,5000)))
            S3=P(H3.intersection(CLIP).difference(unary_union([H2,HR])))
            SC=(1230,1050); RS=max(_Pt(*SC).distance(_Pt(c)) for q in parts(S3) for c in q.exterior.coords)+5
            def _south(base,f):
                if f<=0: return base
                a=S3 if f>=1 else P(S3.intersection(_Pt(*SC).buffer(f*RS,resolution=64)))
                return P(unary_union([base,a]).buffer(3,join_style=1).buffer(-3,join_style=1))
            def _hh(base,k):
                h=_south(P(unary_union([base,HR]).buffer(2,join_style=1).buffer(-2,join_style=1)),1)
                h=P(unary_union([h,P(h.buffer(9,join_style=1).buffer(-9,join_style=1).intersection(unary_union([H3,H2,HR]).buffer(1)).intersection(_bx4(0,880,5000,5000)))]))  # lato sinistro pulito, senza tasche; le guglie in alto restano come sono
                h=P(h.buffer(-2.5,join_style=1).buffer(2.5,join_style=1)); return P(max(parts(h),key=lambda q:q.area))  # niente strisce verdi staccate
            hh=_hh(H2,'31'); g['h31']=hh; out['h31']=dict(out['hutt2'],name='Spazio Hutt'); keys.add('h31')
            # Pietro: dal L23 al L25 lo Spazio Hutt resta quello del 4000 BBY; nel L26 ha già la forma che terrà fino al L31
            for k,hv in [('24',H2),('25',H2),('26',_hh(H2,'26'))]: g['h'+k]=hv; out['h'+k]=dict(out['hutt2'],name='Spazio Hutt'); keys.add('h'+k)
            # dal L32 (Pietro): lo Spazio Hutt del cap. 37 più l'estensione in basso a sinistra fino a Tatooine delle carte dell'Alta Repubblica
            HR0=P(G(json.load(open('/home/claude/build/atlas/hr0h.json'))))
            _HC=P(G(json.load(open('/home/claude/build/atlas/hutt3_chris.json'))))  # vecchio disegno che arrivava fino a Christophsis
            _N=P(unary_union([H3,P(HR0.intersection(_bx4(0,1040,1200,5000))),P(_HC.intersection(_bx4(0,1040,1200,5000)))]).buffer(6,join_style=1).buffer(-6,join_style=1))
            # il lato sud-ovest scende senza strozzature dal lobo ovest fino a Christophsis, con un bordo che passa fra i sistemi
            _N=P(unary_union([_N,P(_N.buffer(30,join_style=1).buffer(-30,join_style=1).intersection(_bx4(0,990,1200,1160)))]))
            _ll=_Pt(*[ (x['x'],x['y']) for x in core['systems'] if x['id']=='llanic'][0])  # fino a Llanic (Pietro)
            _bot=P(_N.intersection(_bx4(0,1120,1200,1300)))
            _N=P(unary_union([_N,P(unary_union([_bot,_ll.buffer(12)]).convex_hull.intersection(_bx4(0,1120,1200,1300)))]).buffer(4,join_style=1).buffer(-4,join_style=1))
            from shapely.geometry import MultiPoint as _MPh
            from shapely.ops import voronoi_diagram as _vdh
            from shapely.strtree import STRtree as _STh
            _B=_bx4(0,990,1200,1320); _pts=[(x['x'],x['y']) for x in core['systems'] if 1000<x['x']<1260 and 960<x['y']<1340]
            _V=_vdh(_MPh(_pts),envelope=_bx4(950,900,1300,1400)); _tr=_STh(list(_V.geoms)); _cl=[]
            for q in _pts:
                if _N.contains(_Pt(q)) and _B.contains(_Pt(q)):
                    for c_ in _tr.query(_Pt(q)):
                        if _V.geoms[c_].contains(_Pt(q)): _cl.append(_V.geoms[c_]); break
            _N=P(unary_union([_N.difference(_B),P(unary_union(_cl).intersection(_B)),P(_N.intersection(_B).buffer(-6))]).buffer(2,join_style=1).buffer(-2,join_style=1))
            g['hutt3']=P(Polygon(max(parts(_N),key=lambda q:q.area).exterior)); keys.add('hutt3')  # senza buchi
            for k,y,n,war in [('27','3667','Impero Sith, massima espansione',1),('28','3652','Impero Sith dopo il Trattato di Coruscant',1),('29','3640','Impero Sith nella Guerra Galattica',1),('30','3630','Impero Sith, c. 3630 BBY',0),('31','3630','Impero Sith, c. 3630 BBY',0)]:
                red=_shp(SWP[y]['red']).buffer(0); hh=_hh(HW if war else H2,k)
                base=P(RMAX.difference(hh))
                # territorio dei sistemi: celle di Voronoi dei sistemi di HOLOMAP che nel fotogramma cadono nel rosso, più i mondi dell'Impero per Wookieepedia
                rs=set(SYS[y])|{w for w in RSE}
                cells=[VOR[i] for i in rs if i in VOR]
                cells_isl=[VOR[w].buffer(2) for w in RSE if w in VOR]  # i mondi dell'Impero restano anche se isolati
                dom=P(unary_union([RMAX,P(red.buffer(12)),SE,H2]))
                e=P(unary_union(cells).intersection(dom))
                e=P(unary_union([e,SE]+([P(H2.difference(HW))] if war else [])).difference(hh))
                e=P(e.buffer(7,join_style=1).buffer(-7,join_style=1)); e=P(e.buffer(-5,join_style=1).buffer(5,join_style=1).union(P(unary_union([SE]+cells_isl))))
                e=P(e.simplify(2.2).buffer(2.5,join_style=1).buffer(-2.5,join_style=1))  # bordi meno seghettati
                e=P(unary_union([q for q in parts(e) if q.area>40]).intersection(dom).difference(hh))
                rest=P(base.difference(e)); e=P(unary_union([e]+[q for q in parts(rest) if q.area<400 and q.buffer(1).intersects(e)]).difference(hh))  # niente schegge di Repubblica lungo il confine
                if k=='27':  # Grande Guerra (Pietro): l'Impero prende tutto il ramo viola in basso a sinistra fino a Bespin e Hoth, e tutto il ramo in basso
                    thin=P(RMAX.difference(RMAX.buffer(-22,join_style=1).buffer(22,join_style=1)))
                    br=[q for q in parts(thin) if q.area>200 and q.centroid.y>1140 and q.centroid.x<900]
                    if br: e=P(unary_union([e,P(unary_union(br).buffer(1.5).intersection(base))]).buffer(1,join_style=1).buffer(-1,join_style=1).difference(hh))
                    if HYD is not None: e=P(unary_union([e,P(HYD.intersection(_bx4(0,1250,905,5000)))]).difference(hh))  # e la coda della Via Hydiana fino a Imynusoph
                    from shapely.geometry import LineString as _LS4
                    _ho=_Pt(*S0['hoth']); _np=nearest_points(e,_ho)[0]
                    e=P(unary_union([e,_ho.buffer(11),_LS4([_np,_ho]).buffer(9,cap_style=1)]).buffer(3,join_style=1).buffer(-3,join_style=1).difference(hh))  # fino a Hoth e Bespin
                _U=unary_union([e,hh,P(RMAX.difference(e).difference(hh))]); _gap=P(_U.buffer(10,join_style=1).buffer(-10,join_style=1).difference(_U))
                e=P(unary_union([e]+[q for q in parts(_gap) if q.buffer(1).intersects(e) and q.buffer(1).intersects(hh)]))  # niente vuoti fra Impero e Spazio Hutt
                _band=P(hh.buffer(12,join_style=1).difference(hh).difference(e))  # lungo lo Spazio Hutt: le strisce sottili fra Impero e Hutt passano all'Impero
                _thin=P(_band.difference(_band.buffer(-5,join_style=1).buffer(5,join_style=1)))
                e=P(unary_union([e]+[q for q in parts(_thin) if q.buffer(1).intersects(e) and q.buffer(1).intersects(hh) and q.area<600]).buffer(1,join_style=1).buffer(-1,join_style=1).difference(hh))
                e=P(unary_union([Polygon(q.exterior,[r_ for r_ in q.interiors if Polygon(r_).area>400]) for q in parts(e)]).difference(hh))  # niente buchetti dentro l'Impero
                _rest=P(base.difference(e).difference(hh)); _eh=unary_union([e,hh]).buffer(1.5)
                _abs=[q for q in parts(_rest) if q.area<1500 and q.exterior.intersection(_eh).length>0.6*q.exterior.length]
                if _abs: e=P(unary_union([e]+_abs).buffer(0.5,join_style=1).buffer(-0.5,join_style=1).difference(hh))  # tasche di Repubblica chiuse fra Impero e Hutt: all'Impero
                g['sw'+k]=e; out['sw'+k]={'name':n,'note':"Spazio Sith e territori conquistati: settori di HOLOMAP indicati da una carta animata di un video YouTube, con i mondi dell'Impero secondo Wookieepedia",'col':'#e05050'}; keys.add('sw'+k)
                g['h'+k]=hh; out['h'+k]=dict(out['hutt2'],name='Spazio Hutt'); keys.add('h'+k)
        except Exception as _ex: print('swtor',_ex)
        for ch,oth in CH31.items():
            r=RMAX
            if CYEx is not None and ch in ['tempio-coruscant','qel-droma','guerre-jedi-sith','restaurazione','guerre-mandaloriane','guerra-civile-jedi','purga-jedi']: r=P(r.difference(CYEx))
            for o in oth:
                gg=g.get(o) if o in g else (P(G(out[o]['poly'])) if o in out else None)
                if gg is not None: r=P(r.difference(gg))
            if HYD is not None and ch in ['hydian','grande-guerra','pace-fredda','guerra-galattica','impero-eterno','terza-guerra']:
                h=HYD
                for o in oth:
                    gg=g.get(o) if o in g else (P(G(out[o]['poly'])) if o in out else None)
                    if gg is not None: h=P(h.difference(gg))
                r=P(unary_union([r,h]).buffer(1.5,join_style=1).buffer(-1.5,join_style=1).union(r))
            for o in oth:
                gg=g.get(o) if o in g else (P(G(out[o]['poly'])) if o in out else None)
                if gg is not None: r=P(r.difference(gg))
            if CYEx is not None and ch in ['grande-guerra','pace-fredda','guerra-galattica','impero-eterno','terza-guerra']: r=P(r.difference(CYEx))  # la fascia a est (Mon Calamari, Tund, Gamorr-Naos) resta di nessuno fino alla Centralità
            if ch=='hydian' and CYEx is not None: r=P(r.difference(CYEx.intersection(_bx5(0,880,5000,5000)).buffer(1)))  # L26: la striscia Gamorr-Naos accanto allo Spazio Hutt non è Repubblica
            _hk={'hydian':'h26','grande-guerra':'h27','pace-fredda':'h28','guerra-galattica':'h29','impero-eterno':'h30','terza-guerra':'h31'}.get(ch)
            if _hk and _hk in g:  # niente striscia viola a est e sotto lo Spazio Hutt
                _h=g[_hk]; _th=P(r.difference(r.buffer(-7,join_style=1).buffer(7,join_style=1)))
                r=P(r.difference(unary_union([q for q in parts(_th) if q.buffer(1.5).intersects(_h) and q.centroid.x>_h.centroid.x-10]+[Polygon()])))
            k='r16'+ch.replace('-',''); g[k]=P(unary_union([q for q in parts(r) if q.area>30]))
            out[k]=dict(out['rge4'],name='Repubblica Galattica',note=out['rep5']['note']+": contorno della Repubblica dell'Ascendenza, senza i territori degli altri"); keys.add(k)
    if 'r16imperoeterno' in g and 'sw30' in g:  # L30 (Pietro): Repubblica e Impero Sith pagano tributo a Zakuul, un solo colore; lo Spazio Hutt no (Wookieepedia non lo dà soggiogato)
        g['eter']=P(unary_union([g['r16imperoeterno'],g['sw30']]).buffer(0.5,join_style=1).buffer(-0.5,join_style=1))
        out['eter']={'name':"Soggiogati all'Impero Eterno",'note':"Repubblica e Impero Sith, costretti da Zakuul a pagare tributo e a limitare gli armamenti (Wookieepedia, Eternal Empire)",'col':'#e8c66a'}; keys.add('eter')
    # stati indipendenti, dai settori di HOLOMAP: Ridotta Argazdana (3970-3670 BBY), Impero Tapani (7328-1486 BBY), Concordato di Hapes (dal 3100 BBY), Centralità (dal 3350 BBY)
    core=json.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/core.json'))
    def _sec(i):
        sc=[x for x in core['coreSectors'] if x['id']==i][0]; ps=[]
        for part in sc['parts']:
            for ring in (part if isinstance(part[0][0],list) else [part]):
                if len(ring)>=3: ps.append(Polygon(ring).buffer(0))
        return P(unary_union(ps))
    IND={'argaz':('kanz','Ridotta Argazdana',"settore di Kanz di HOLOMAP: il governatore Myrial lo dichiarò indipendente nel 3970 BBY; i Jedi posero fine ai Disordini di Kanz nel 3670 BBY",'#3fbfbf',
           ['r16restaurazione','r16guerremandaloriane','r16guerracivilejedi','r16purgajedi','r16naboo','r16hydian']),
         'tapemp':('tapani','Impero Tapani',"settore Tapani di HOLOMAP: impero indipendente dal 7328 BBY; il settore entrò nella Repubblica nel 1486 BBY",'#d9a54a',
           ['rge5','rge5h','rge5w','rge6w','rge6','lgr3f']+[k for k in list(g) if k.startswith('r16')]),
         'hapes':('hapes-cluster','Concordato di Hapes',"Ammasso di Hapes di HOLOMAP: confini chiusi dal 3100 BBY fino all'8 ABY",'#e07ab8',[]),
         'centr':('centrality','Centralità',"settore Centralità di HOLOMAP: coalizione indipendente dal 3350 BBY",'#c7b37a',[])}
    for k,(sid,nm,nt,col,reps) in IND.items():
        try: a=_sec(sid)
        except Exception as e: print('armonizza: settore',sid,e); continue
        g[k]=a; out[k]={'name':nm,'note':nt,'col':col,'poly':None}; keys.add(k)
        for r in reps:
            if r in g: g[r]=P(g[r].difference(a))
        if k=='tapemp' and 'revan' in g:  # L23: il settore Tapani è un'isola dell'Impero di Revan (Wookieepedia, Darth Revan's Sith Empire)
            g['revan']=P(unary_union([g['revan'],a]).buffer(1,join_style=1).buffer(-1,join_style=1))
            if 'r16guerracivilejedi' in g: g['r16guerracivilejedi']=P(g['r16guerracivilejedi'].difference(g['revan']))
    for r in ['lgr3f','lgr3','lgr3p']:  # solo col Legends acceso: la Repubblica senza Hapes e senza la Centralità
        if r not in g and r in out: g[r]=P(G(out[r]['poly'])); keys.add(r)
        if r=='lgr3f' and 'r16hydian' in g and 'rep7' in out:  # L32 (Pietro): la Repubblica del L26 più le zone blu della carta dell'Atlas
            _blu=P(P(G(out['rep7']['poly'])).difference(P(G(out['rep6']['poly']))))  # fascia blu (3000-1000 BBY) di «Galactic Explorations»
            g[r]=P(unary_union([g['r16hydian'],_blu]).buffer(2,join_style=1).buffer(-2,join_style=1)); keys.add(r)
            from shapely.geometry import box as _bx5
            if 'hutt3' in g and ('centr' in g or 'centr' in out):  # L32 (Pietro): niente Repubblica a est dello Spazio Hutt né sotto la Centralità, che è l'ultimo pezzo di Repubblica lì
                _h3=g['hutt3']; _ce=g['centr'] if 'centr' in g else P(G(out['centr']['poly']))
                g[r]=P(g[r].difference(_bx5(_h3.centroid.x,_ce.bounds[1],5000,5000)).difference(_ce.buffer(1)).difference(_h3))
                _th=P(g[r].difference(g[r].buffer(-6,join_style=1).buffer(6,join_style=1)))
                g[r]=P(g[r].difference(unary_union([q for q in parts(_th) if q.buffer(1.5).intersects(_h3)]+[Polygon()])))
                g[r]=P(unary_union([q for q in parts(g[r]) if q.area>40]))
            out[r]['note']="la Repubblica del L26 più la fascia blu (3000-1000 BBY) della carta «Galactic Explorations» (The Essential Atlas)"
        if r in ('lgr3f','lgr3p') and r in g and 'hutt3' in g: g[r]=P(g[r].difference(g['hutt3']))  # dal L32: lo Spazio Hutt non è Repubblica
        if r in g and 'hapes' in g and 'centr' in g:
            g[r+'L']=P(g[r].difference(g['hapes']).difference(g['centr'])); out[r+'L']=dict(out[r]); keys.add(r+'L')
    # L33 (Pietro): dentro i confini massimi del L32 (Repubblica, Spazio Hutt, Centralità) lo Spazio Sith dell'Atlas più tutto lo Spazio Hutt e la Centralità,
    # la Repubblica dell'Atlas in blu, il resto conteso
    if all(k in g for k in ['lgr3f','hutt3','centr']) and 'nsw1' in out and 'lgr3' in out:
        _lim=P(unary_union([g['lgr3f'],g['hutt3'],g['centr']]).buffer(0.5,join_style=1).buffer(-0.5,join_style=1))
        if 'hapes' in g: _lim=P(_lim.difference(g['hapes']))
        if 'hapes' in g: _lim=P(unary_union([_lim,g['hapes'].buffer(10)]).difference(g['hapes']))  # aderisce a Hapes
        _lim=P(unary_union([Polygon(q.exterior) for q in parts(_lim)]).difference(g['hapes']) if 'hapes' in g else unary_union([Polygon(q.exterior) for q in parts(_lim)]))
        _s=P(unary_union([P(P(G(out['nsw1']['poly'])).intersection(_lim)),g['hutt3'],g['centr']]).intersection(_lim))
        _s=P(_s.buffer(4,join_style=1).buffer(-4,join_style=1).intersection(_lim))
        _s=P(unary_union([Polygon(q.exterior,[h for h in q.interiors if Polygon(h).area>300]) for q in parts(_s) if q.area>60]).intersection(_lim))
        # Ogni sistema di HOLOMAP dentro i confini prende il colore della carta (Repubblica = contorno giallo di Pietro, Sith = rosso dell'Atlas,
        # Spazio Hutt e Centralità sempre Sith), poi un voto fra i vicini toglie i puntini isolati; il territorio è fatto dalle celle dei sistemi,
        # così i confini passano fra un sistema e l'altro e Repubblica e Sith confinano davvero
        import numpy as _np
        from shapely.geometry import MultiPoint as _MP
        from shapely.ops import voronoi_diagram as _vd
        from shapely.strtree import STRtree as _ST
        _core=json.load(open('/home/claude/pietro0222/pietro0222.github.io/holomap/data/core.json'))
        _BL=P(G(out['lgr3s']['poly'])); _HC=unary_union([g['hutt3'],g['centr']])
        from shapely.prepared import prep as _prep
        _limb=_prep(_lim.buffer(3)); _HCp=_prep(_HC); _BLp=_prep(_BL); _Sp=_prep(_s)
        _pts=[(x['x'],x['y']) for x in _core['systems'] if _limb.contains(Point(x['x'],x['y']))]
        _inhc=_np.array([_HCp.contains(Point(q)) for q in _pts])
        _lab=_np.array([2 if _inhc[i_] else (1 if _BLp.contains(Point(q)) else (2 if _Sp.contains(Point(q)) else 0)) for i_,q in enumerate(_pts)])
        _A=_np.array(_pts); _new=_lab.copy()
        for i_ in range(len(_A)):
            if _inhc[i_]: continue
            d=((_A-_A[i_])**2).sum(1); nn=_np.argsort(d)[:9]; cnt=_np.bincount(_lab[nn],minlength=3)
            if cnt.max()>=6: _new[i_]=cnt.argmax()
        _V=_vd(_MP(_pts),envelope=_lim.envelope.buffer(60)); _tr=_ST(list(_V.geoms)); _cel={0:[],1:[],2:[]}
        for i_,q in enumerate(_pts):
            for c_ in _tr.query(Point(q)):
                if _V.geoms[c_].contains(Point(q)): _cel[int(_new[i_])].append(_V.geoms[c_].buffer(0.05)); break
        def _reg(c): 
            u=P(unary_union(c).intersection(_lim)); u=P(u.buffer(9,join_style=1).buffer(-9,join_style=1)); u=P(u.buffer(-6,join_style=1).buffer(6,join_style=1)); u=P(u.simplify(3.0))
            def _ch(c,it=3):
                c=list(c)[:-1]
                for _ in range(it):
                    n=[]; L=len(c)
                    for j in range(L):
                        a_=c[j]; b_=c[(j+1)%L]; n+= [(0.75*a_[0]+0.25*b_[0],0.75*a_[1]+0.25*b_[1]),(0.25*a_[0]+0.75*b_[0],0.25*a_[1]+0.75*b_[1])]
                    c=n
                return c+[c[0]]
            u=P(unary_union([Polygon(_ch(q.exterior.coords),[_ch(h.coords) for h in q.interiors]).buffer(0) for q in parts(u) if len(q.exterior.coords)>3]))
            return P(u.intersection(_lim))  # bordi morbidi
        _s=P(unary_union([_reg(_cel[2]),P(_HC.intersection(_lim))]).intersection(_lim))
        _r=P(_reg(_cel[1]).difference(_s))
        _s=P(unary_union([q for q in parts(_s) if q.area>40])); _r=P(unary_union([q for q in parts(_r) if q.area>40]))
        _x=P(_lim.difference(_s).difference(_r))
        # dove Repubblica e Sith quasi si toccano, la striscia di conteso in mezzo si divide a metà fra i due (confine comune)
        _th=P(_x.difference(_x.buffer(-5,join_style=1).buffer(5,join_style=1)))
        for q in parts(_th):
            if q.buffer(1).intersects(_r) and q.buffer(1).intersects(_s):
                qr=P(q.intersection(_r.buffer(5.5))); qs=P(q.difference(qr))
                _r=P(_r.union(qr)); _s=P(_s.union(qs))
        _r=P(_r.buffer(0.3).buffer(-0.3)); _s=P(_s.buffer(0.3).buffer(-0.3).difference(_r))
        _x=P(_lim.difference(_s).difference(_r))
        # pezzetti di spazio conteso chiusi dentro Repubblica o Sith: a chi li circonda
        for q in parts(_x):
            if q.area<400:
                lr=q.exterior.intersection(_r.buffer(1)).length; ls=q.exterior.intersection(_s.buffer(1)).length
                if max(lr,ls)>0.6*q.exterior.length:
                    if lr>=ls: _r=P(_r.union(q))
                    else: _s=P(_s.union(q))
        _x=P(_lim.difference(_s).difference(_r)); _x=P(unary_union([q for q in parts(_x) if q.area>20]))
        # L33 (Pietro): solo i primi nuclei sith, cioè i blocchi rossi più esterni (ramo Korriban-Ziost, Iridonia, Dathomir); il resto è Repubblica,
        # Spazio Hutt e Centralità non ancora toccati
        _S0={x['id']:(x['x'],x['y']) for x in _core['systems']}
        _seed=[Point(_S0[w]) for w in ['moraband','ziost','dromund-kaas','iridonia','dathomir'] if w in _S0]
        _sn=P(_s.difference(_HC.buffer(0.5)))
        _nuc=P(unary_union([q for q in parts(_sn) if any(q.buffer(6).contains(pt) for pt in _seed)]))
        _rep33=P(_lim.difference(_nuc).difference(_HC))
        for k,v,n,c in [('n33a',_nuc,'Spazio Sith','#e04848'),('n33b',_rep33,'Repubblica Galattica','#a77be6')]:
            g[k]=v; out[k]={'name':n,'note':"primi nuclei sith: i blocchi più esterni dello Spazio Sith della carta delle Nuove Guerre Sith (The Essential Atlas), dentro i confini del capitolo precedente",'col':c}; keys.add(k)
        if 'tapemp' in g: g['lgr37']=P(unary_union([g['lgr3f'],g['tapemp']]).buffer(0.5,join_style=1).buffer(-0.5,join_style=1).difference(g['hutt3'])); g['lgr37']=P(unary_union([Polygon(q.exterior,[h for h in q.interiors if Polygon(h).area>800]) for q in parts(g['lgr37']) if q.area>300]).difference(g['hutt3'])); out['lgr37']=dict(out['lgr3f'],name='Repubblica Galattica, dopo Ruusan',note="i confini massimi del L32, con il settore Tapani rientrato nella Repubblica nel 1486 BBY"); keys.add('lgr37')
        for k,v,n,c in [('n33s',_s,'Spazio Sith','#e04848'),('n33r',_r,'Repubblica Galattica','#5b8def'),('n33x',_x,'Spazio conteso','#9aa3b5')]:
            g[k]=v; out[k]={'name':n,'note':"dentro i confini massimi della Repubblica e dello Spazio Hutt del capitolo precedente: Spazio Sith e Repubblica dalla carta delle Nuove Guerre Sith (The Essential Atlas); lo Spazio Hutt e la Centralità sono conquistati dai Sith",'col':c}; keys.add(k)
    if 'hutt3' in g and 'centr' in g: g['hutt3L']=P(g['hutt3'].difference(g['centr'])); out['hutt3L']=dict(out['hutt3']); keys.add('hutt3L')  # col Legends acceso la Centralità non si sovrappone
    for k in keys:
        if g[k].is_empty or g[k].area<25: print('armonizza: area vuota, resta com era',k); continue
        out[k]['poly']=E(g[k])
        if 'armonizzat' not in out[k].get('note',''): out[k]['note']=out[k].get('note','')+'; bordi smussati e armonizzati con le carte vicine'
    print('armonizza',sorted(keys))
