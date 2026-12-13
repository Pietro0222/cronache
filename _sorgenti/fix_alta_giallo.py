# Vol II: l'area «Repubblica e Frontiera» torna gialla (#ffd21f); la persero nell'esportazione del commit 72ccccb
import re,sys
f=sys.argv[1];s=open(f).read()
pat=re.compile(r'("ev3_(?:alta-[a-z\-]+|crisi-di-jedha)_\d+":\{"name":"Repubblica e Frontiera"(?:,"note":"[^"]*")?,"col":")#7fd6e0"')
s,n=pat.subn(r'\1#ffd21f"',s);open(f,'w').write(s);print('aree Vol II ricolorate:',n)
# Vol II: anche la zona mista con gli hutt passa dall'azzurro al giallo della Repubblica (righe giallo e verde)
s=open(f).read()
pat2=re.compile(r'("ev3_(?:alta-[a-z\-]+|crisi-di-jedha)_\d+":\{"name":"Zona mista Repubblica/Hutt","col":")#7fd6e0"')
s,n2=pat2.subn(r'\1#ffd21f"',s);open(f,'w').write(s);print('zone miste Vol II ricolorate:',n2)
# Etichetta delle zone miste: «Zona d'influenza hutt» (richiesta di Pietro, 13 dicembre)
s=open(f).read()
s=s.replace('"Zona mista Repubblica/Hutt"','"Zona d\'influenza hutt"').replace('"Zona mista Impero/Hutt"','"Zona d\'influenza hutt"')
open(f,'w').write(s);print('zone miste rinominate')
# Vol I cap. L33 «Le Nuove Guerre Sith»: rosso solo il blocco Sith di destra; gli altri due tornano alla Repubblica (viola);
# il frammento viola chiuso nel blocco di destra passa ai Sith (richiesta di Pietro, 13 dicembre)
import json as _j
from shapely.geometry import Polygon as _P,MultiPolygon as _MP
from shapely.ops import unary_union as _U
s=open(f).read()
def _get(k):
    key=f'"{k}":';i=s.index(key);o,e=_j.JSONDecoder().raw_decode(s,i+len(key));return o,i+len(key),e
def _eo(rings):
    g=None
    for r in rings:
        p=_P(r).buffer(0)
        g=p if g is None else g.symmetric_difference(p)
    return g
def _rings(g):
    out=[]
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        if p.area<5: continue
        out.append([[round(x,1),round(y,1)] for x,y in p.exterior.coords])
        for h in p.interiors:
            if _P(h).area>5: out.append([[round(x,1),round(y,1)] for x,y in h.coords])
    return out
SK,RK='ev3_nuove-guerre-sith_0','ev3_nuove-guerre-sith_3'
S,_,_=_get(SK);R,_,_=_get(RK)
if len(S['poly'])==6:
    sp=[_P(r).buffer(0) for r in S['poly']]
    dx=[p for p in sp if p.bounds[0]>1030]                 # blocco di destra (S0, S1)
    sx=[p for p in sp if p.bounds[0]<=1030]                # blocchi centrale e sinistro
    rep=_eo(R['poly'])
    micro=[_P(r).buffer(0) for r in R["poly"] if _P(r).area<400 and _P(r).distance(_U(dx))<1]
    sith=_U(dx+micro).buffer(.8).buffer(-.8)
    rep=_U([rep]+[_P(p.exterior) for p in sx]).buffer(.8).buffer(-.8).difference(sith)
    S['poly']=_rings(sith);R['poly']=_rings(rep)
    for k,o in ((SK,S),(RK,R)):
        _,a,e=_get(k);s=s[:a]+_j.dumps(o,ensure_ascii=False,separators=(',',':'))+s[e:]
    open(f,'w').write(s);print('L33: Sith solo a destra, micro frammenti:',len(micro))
# Legends in oro anche dove il verde era scritto direttamente (capitoli Legends, mappe, variabile --lg)
s=open(f).read();n=s.count('#7ee0b5');s=s.replace('#7ee0b5','#e6b84a');open(f,'w').write(s);print('verde Legends sostituito:',n)
# «Pace Fredda» si chiama ovunque «Guerra Fredda» (richiesta di Pietro, 13 dicembre)
s=open(f).read();n=s.count('La Pace Fredda');s=s.replace('La Pace Fredda','La Guerra Fredda');open(f,'w').write(s);print('Pace Fredda rinominata:',n)
# Vol VI: «Il figlio di Jabba» (circa 14 ABY) spostato dopo «Oltre la barriera»: prende la carta di quel momento,
# cioè le aree del capitolo precedente nell'ordine (niente più signore della guerra Harrsk), con i propri luoghi
s=open(f).read()
_m=re.search(r"(\n 'nuova-hutt':\{c:'[^']*',col:'[^']*',pts:\[[^\]]*\],lab:\{[^}]*\},lv:\d+,ar:\[)([^\]]*)(\])",s)
_a=re.search(r"\n 'nuova-at-attin':\{c:'[^']*',col:'[^']*',pts:\[[^\]]*\],lab:\{[^}]*\},lv:\d+,ar:\[([^\]]*)\]",s)
if _m and _a: s=s[:_m.start(2)]+_a.group(1)+s[_m.end(2):];open(f,'w').write(s);print('carta di nuova-hutt allineata a nuova-at-attin')
# Carte: i confini delle regioni sotto le aree sempre tutti attivi, anche l'Orlo Esterno (richiesta di Pietro, 13 dicembre)
s=open(f).read();_a="REGC.filter(x=>x[0]=='hutt'?false:x[1]<=lv)";n=s.count(_a);s=s.replace(_a,"REGC.filter(x=>x[0]!=='hutt')");open(f,'w').write(s);print('regioni sempre attive:',n)

# 13 dicembre, sera: richieste di Pietro
s=open(f).read()
# timeline: 0 al posto della P per il Prologo
a="${v.pro?'P':v.n}";print('timeline 0:',s.count(a));s=s.replace(a,"${v.pro?'0':v.n}")
# capitolo 1 (La Forza e i mondi): regioni non colorate
a="'forza-mondi':{c:'ilum',";print('cap1 nc:',s.count(a));s=s.replace(a,"'forza-mondi':{nc:1,c:'ilum',",1)
for x in ["fill-opacity=\"${(M.ar||[]).length?0:.13}\"","stroke=\"${(M.ar||[]).length?'#9fb0c8':c}\"","stroke-opacity=\"${(M.ar||[]).length?.22:.55}\""]:
  y=x.replace('(M.ar||[]).length','((M.ar||[]).length||M.nc)');print('nc',s.count(x));s=s.replace(x,y)
# carta per La Madre e gli Antichi (Legends): Killik di Alderaan, Centerpoint nel sistema corelliano, il Maw; Gree e Kwa
a="\n architetti:{"
if "\n 'madre-antichi':{c:" not in s and a in s:
  s=s.replace(a,"\n 'madre-antichi':{c:'maw-cluster',col:'#e6b84a',pts:['maw-cluster','alderaan','corellia'],lab:{},lv:0,ar:['gree','kwa']},"+a,1);print('carta madre-antichi aggiunta')
open(f,'w').write(s)

# 13 dicembre, sera: aree continue Prologo/Vol I (solo aggiunte o tolte, forme invariate)
s=open(f).read()
def addar(cid,keys,extra=''):
    global s
    m=re.search(r"(\n '?"+re.escape(cid)+r"'?:\{(?:nc:1,)?c:'[^\n]*?\bar:\[)([^\]]*)(\])",s)
    if not m: print('!! carta non trovata',cid);return
    cur=m.group(2);add=''.join(f",'{k}'" for k in keys if f"'{k}'" not in cur)
    s=s[:m.start(3)]+add+m.group(3)+(extra if extra and 'dots:' not in m.group(0) else '')+s[m.end(3):]
addar('tempesta-forza',['herglic'],",dots:RAKD,dl:'Mondi dell\\'Impero Infinito',dc:'#e8d27a'")
addar('primi-voli',['huttemp'])
for c in ['primo-tempio','mondo-cristalli']: addar(c,['humancore','herglic','rakresti','ev3_mondi-fondatori_2'])
for c in ['mondi-fondatori','scisma-tion','iperspazio','mondi-forza','ordu-aspectu','schiavisti','grande-manifesto','alsakan','cataclismi-hutt']: addar(c,['herglic'])
open(f,'w').write(s);print('aree continue applicate')

# continuità Prologo → Vol I (13 dicembre, sera)
s=open(f).read()
# 25.800 BBY: gli Hutt sono ancora sudditi dei Rakata (cap. Xim), niente Impero Hutt
s=s.replace("'tempesta-forza':{c:'tython',col:\"#8D79C6\",pts:['tython'],lab:{'ahch-to':[18,8,'start']},lv:0,ar:['huttemp','herglic']","'tempesta-forza':{c:'tython',col:\"#8D79C6\",pts:['tython'],lab:{'ahch-to':[18,8,'start']},lv:0,ar:['herglic']")
# La via delle stelle (c. 30.000-27.000 BBY): Rakata al culmine, Herglic già in viaggio, Kwa ormai decaduti
a="'via-stelle':{c:'devaron',col:'#9fb7d6',pts:['devaron','felucia','empress-teta','castell','coruscant'],lab:{},rt:['Linea Principale di Koros'],lv:0,ar:['gree','kwa'],lgm:{dots:RAKD,dl:'Mondi dell\\'Impero Infinito',dc:'#e8d27a'}}"
b="'via-stelle':{c:'devaron',col:'#9fb7d6',pts:['devaron','felucia','empress-teta','castell','coruscant'],lab:{},rt:['Linea Principale di Koros'],lv:0,ar:['gree','herglic'],dots:RAKD,dl:'Mondi dell\\'Impero Infinito',dc:'#e8d27a'}"
print('via-stelle:',s.count(a));s=s.replace(a,b)
open(f,'w').write(s)

# La tempesta della Forza spostata nel Prologo dopo La via delle stelle: carta coerente con la sequenza
s=open(f).read()
_m=re.search(r"\n 'tempesta-forza':\{c:[^\n]*",s)
if _m:
  s=s[:_m.start()]+"\n 'tempesta-forza':{c:'tython',col:'#e6b84a',pts:['tython'],lab:{},lv:0,ar:['gree','herglic'],dots:RAKD,dl:'Mondi dell\\'Impero Infinito',dc:'#e8d27a'},"+s[_m.end():];print('carta tempesta-forza riscritta')
open(f,'w').write(s)

# didascalia «Nella storia»: data del capitolo senza doppioni canon/Legends
s=open(f).read()
a="const dt=dd?dd.textContent.trim():''"
b="const dt=dd?(()=>{const c=dd.cloneNode(true);c.querySelectorAll(document.body.classList.contains('lg')?'.nolg':'.lgonly').forEach(x=>x.remove());return c.textContent.trim()})():''"
print('data didascalia:',s.count(a));s=s.replace(a,b);open(f,'w').write(s)
